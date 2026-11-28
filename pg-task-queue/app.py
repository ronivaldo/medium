import os
from contextlib import asynccontextmanager
from pathlib import Path
from uuid import uuid4, UUID
from fastapi import FastAPI, HTTPException, Response
from pydantic import BaseModel, Field

LEASE = int(os.getenv('LEASE_SECONDS', '30'))
MAX_ATTEMPTS = 5

def query(sql, params=(), many=False):
    import psycopg
    from psycopg.rows import dict_row
    with psycopg.connect(app.state.dsn, row_factory=dict_row) as conn:
        cur = conn.execute(sql, params or None)
        return (cur.fetchall() if many else cur.fetchone()) if cur.description else None

@asynccontextmanager
async def lifespan(app):
    dsn = os.getenv('DATABASE_URL')
    if dsn:
        app.state.dsn = dsn
        query(Path(__file__).with_name('schema.sql').read_text())
        yield
    else:
        import embedded_postgres
        with embedded_postgres.get_server(str(Path(os.getenv('PGDATA_DIR', str(Path(__file__).parent / 'pgdata'))))) as pg:
            app.state.dsn = pg.get_uri()
            query(Path(__file__).with_name('schema.sql').read_text())
            yield

app = FastAPI(title='PostgreSQL Task Queue', lifespan=lifespan)

class Task(BaseModel):
    payload: dict

class Claim(BaseModel):
    worker: str = Field(min_length=1, max_length=100)

class Completion(BaseModel):
    token: UUID
    result: dict = Field(default_factory=dict)

class Failure(BaseModel):
    token: UUID
    error: str

@app.post('/tasks', status_code=201)
def create(task: Task):
    from psycopg.types.json import Jsonb
    return query('INSERT INTO tasks(payload) VALUES (%s) RETURNING *', (Jsonb(task.payload),))

def reap():
    query("""UPDATE tasks SET status='FAILED', token=NULL, lease_until=NULL,
        error='Lease expired on final attempt' WHERE status='PROCESSING'
        AND lease_until <= now() AND attempts >= %s""", (MAX_ATTEMPTS,))

@app.post('/tasks/claim')
def claim(body: Claim):
    reap()
    task = query("""WITH candidate AS (
        SELECT id FROM tasks WHERE attempts < %s AND
        (status='PENDING' OR (status='PROCESSING' AND lease_until <= now()))
        ORDER BY id LIMIT 1 FOR UPDATE SKIP LOCKED
    ) UPDATE tasks t SET status='PROCESSING', worker=%s, token=%s,
        attempts=t.attempts+1, lease_until=now()+%s*interval '1 second', error=NULL
        FROM candidate WHERE t.id=candidate.id RETURNING t.*""",
        (MAX_ATTEMPTS, body.worker, uuid4(), LEASE))
    return task if task else Response(status_code=204)

@app.post('/tasks/{id}/complete')
def complete(id: int, body: Completion):
    from psycopg.types.json import Jsonb
    row = query("""UPDATE tasks SET status='DONE', result=%s, token=NULL, lease_until=NULL,
        done_at=now() WHERE id=%s AND token=%s AND status='PROCESSING'
        AND lease_until > now() RETURNING *""", (Jsonb(body.result), id, body.token))
    if not row: raise HTTPException(409, 'Reservation invalid or expired')
    return row

@app.post('/tasks/{id}/fail')
def fail(id: int, body: Failure):
    row = query("""UPDATE tasks SET status=CASE WHEN attempts >= %s THEN 'FAILED' ELSE 'PENDING' END,
        error=%s, token=NULL, lease_until=NULL WHERE id=%s AND token=%s
        AND status='PROCESSING' AND lease_until > now() RETURNING *""",
        (MAX_ATTEMPTS, body.error, id, body.token))
    if not row: raise HTTPException(409, 'Reservation invalid or expired')
    return row

@app.get('/tasks')
def tasks():
    reap()
    return query('SELECT id,payload,status,attempts,worker,lease_until,result,error,created_at,done_at FROM tasks ORDER BY id', many=True)

@app.get('/stats')
def stats():
    reap()
    counts = dict.fromkeys(['PENDING','PROCESSING','DONE','FAILED'], 0)
    for row in query("""SELECT CASE WHEN status='PROCESSING' AND lease_until<=now()
        THEN 'PENDING' ELSE status END AS state, count(*) AS total FROM tasks GROUP BY 1""", many=True):
        counts[row['state']] = row['total']
    return counts
