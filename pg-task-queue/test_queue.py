import os
from concurrent.futures import ThreadPoolExecutor
import pytest
from fastapi.testclient import TestClient
from app import app, query

@pytest.fixture(scope='module')
def client(tmp_path_factory):
    # Never truncate an existing production database. Use a disposable database.
    if os.getenv('DATABASE_URL') and os.getenv('ALLOW_TEST_TRUNCATE') != 'yes':
        pytest.fail('Use a disposable database and ALLOW_TEST_TRUNCATE=yes')
    if not os.getenv("DATABASE_URL"):
        os.environ["PGDATA_DIR"] = str(tmp_path_factory.mktemp("pg") / "data")
    with TestClient(app) as c:
        yield c

@pytest.fixture(autouse=True)
def clean(client):
    query('TRUNCATE tasks RESTART IDENTITY')

def create(c):
    return c.post('/tasks',json={'payload':{'number':2}}).json()

def claim(c, name='w1'):
    return c.post('/tasks/claim',json={'worker':name})

def test_concurrent(client):
    for _ in range(40): create(client)
    def consume(name):
        ids=[]
        while True:
            r=claim(client,name)
            if r.status_code==204: return ids
            assert r.status_code==200
            t=r.json(); ids.append(t['id'])
            assert client.post(f"/tasks/{t['id']}/complete",json={'token':t['token']}).status_code==200
    with ThreadPoolExecutor(2) as pool:
        a,b=list(pool.map(consume,['w1','w2']))
    assert len(a+b)==40 and len(set(a+b))==40
    assert client.get('/stats').json()['DONE']==40

def test_skip_locked(client):
    import psycopg
    first=create(client); second=create(client)
    with psycopg.connect(app.state.dsn) as conn:
        conn.execute('SELECT id FROM tasks WHERE id=%s FOR UPDATE',(first['id'],))
        r=claim(client)
        assert r.json()['id']==second['id']

def test_expired(client):
    create(client); a=claim(client).json()
    query("UPDATE tasks SET lease_until=now()-interval '1 second'")
    b=claim(client,'w2').json()
    assert a['id']==b['id'] and a['token']!=b['token']
    assert client.post(f"/tasks/{a['id']}/complete",json={'token':a['token']}).status_code==409
    assert client.post(f"/tasks/{b['id']}/complete",json={'token':b['token']}).status_code==200

def test_retry(client):
    create(client)
    for i in range(5):
        t=claim(client).json()
        r=client.post(f"/tasks/{t['id']}/fail",json={'token':t['token'],'error':'test'})
        assert r.json()['status']==('FAILED' if i==4 else 'PENDING')
    assert claim(client).status_code==204

def test_final_expiry(client):
    create(client)
    query('UPDATE tasks SET attempts=4')
    claim(client)
    query("UPDATE tasks SET lease_until=now()-interval '1 second'")
    assert claim(client).status_code==204
    assert client.get('/stats').json()['FAILED']==1
