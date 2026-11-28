import os, sys, time
import httpx

URL = os.getenv('API_URL', 'http://127.0.0.1:8000')

def process(payload):
    time.sleep(float(payload.get('seconds', 0.3)))
    if payload.get('fail'): raise ValueError('Simulated failure')
    return {'square': payload['number'] ** 2}

def run(name):
    with httpx.Client(base_url=URL, timeout=10) as client:
        while True:
            try:
                response = client.post('/tasks/claim', json={'worker': name})
                response.raise_for_status()
                if response.status_code == 204:
                    time.sleep(0.3)
                    continue
                task = response.json()
                print(name, 'claimed', task['id'], flush=True)
                body = {'token': task['token']}
                try:
                    body['result'] = process(task['payload'])
                    action = 'complete'
                except Exception as exc:
                    body['error'] = str(exc)
                    action = 'fail'
                response = client.post(f"/tasks/{task['id']}/{action}", json=body)
                response.raise_for_status()
                print(name, task['id'], response.json()['status'], flush=True)
            except httpx.HTTPError as exc:
                print(name, exc, flush=True)
                time.sleep(1)

if __name__ == '__main__':
    run(sys.argv[1] if len(sys.argv)>1 else 'worker-1')
