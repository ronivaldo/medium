import os, sys, random
import httpx
if __name__ == '__main__':
    with httpx.Client(base_url=os.getenv('API_URL','http://127.0.0.1:8000')) as client:
        for n in range(1, int(sys.argv[1] if len(sys.argv)>1 else 20)+1):
            r = client.post('/tasks', json={'payload': {'number':n, 'seconds':random.uniform(.2,1)}})
            r.raise_for_status()
            print('Created', r.json()['id'])
