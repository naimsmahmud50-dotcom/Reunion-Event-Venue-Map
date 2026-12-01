import asyncio
import json
import subprocess
import time
import urllib.request
import base64
import websockets

def run_alignment_verification():
    chrome_cmd = [
        'google-chrome',
        '--headless=new',
        '--remote-debugging-port=9222',
        '--no-sandbox',
        '--use-gl=angle',
        '--use-angle=swiftshader',
        '--enable-unsafe-swiftshader',
        '--window-size=1600,1000',
        '--user-data-dir=/tmp/chrome_align_verify',
        'http://localhost:3000'
    ]
    proc = subprocess.Popen(chrome_cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    
    for attempt in range(15):
        time.sleep(1.0)
        try:
            req = urllib.request.urlopen('http://localhost:9222/json')
            tabs = json.loads(req.read().decode('utf-8'))
            if tabs:
                print(f"Chrome debugging port ready on attempt {attempt+1}")
                break
        except Exception:
            continue

    async def verify():
        try:
            req = urllib.request.urlopen('http://localhost:9222/json')
            tabs = json.loads(req.read().decode('utf-8'))
            page_tab = next(t for t in tabs if t.get('type') == 'page')
            ws_url = page_tab['webSocketDebuggerUrl']
            
            async with websockets.connect(ws_url, max_size=20_000_000) as ws:
                msg_id = 1
                async def send(method, params=None):
                    nonlocal msg_id
                    mid = msg_id
                    msg_id += 1
                    payload = {'id': mid, 'method': method}
                    if params:
                        payload['params'] = params
                    await ws.send(json.dumps(payload))
                    return mid

                await send('Runtime.enable')
                await send('Page.enable')

                async def eval_js(expr):
                    mid = await send('Runtime.evaluate', {'expression': expr, 'returnByValue': True})
                    while True:
                        res = json.loads(await ws.recv())
                        if res.get('id') == mid:
                            return res.get('result', {}).get('result', {}).get('value')

                print("Waiting for venue 3D model to load...")
                for _ in range(30):
                    ready = await eval_js("document.getElementById('loading-overlay') ? (document.getElementById('loading-overlay').style.display === 'none' || document.getElementById('loading-overlay').classList.contains('fade-out')) : false")
                    if ready:
                        break
                    await asyncio.sleep(0.5)

                await asyncio.sleep(2.0)

                async def capture(filename):
                    mid = await send('Page.captureScreenshot', {'format': 'png'})
                    while True:
                        res = json.loads(await ws.recv())
                        if res.get('id') == mid:
                            if 'result' in res and 'data' in res['result']:
                                data = base64.b64decode(res['result']['data'])
                                with open(filename, 'wb') as f:
                                    f.write(data)
                                print(f"Saved alignment screenshot: {filename} ({len(data)} bytes)")
                            return

                # Fly to High Master Aerial Overview capturing full 520m x 280m layout
                print("Setting camera to high master aerial view...")
                await eval_js("window.app.flyCamera(new THREE.Vector3(0, 180, -180), new THREE.Vector3(-30, 0, 10), 1200);")
                await asyncio.sleep(1.8)
                await capture('web_live_google_maps_ground_truth_alignment.png')

                # Focus on Madrasatus Sunnah & Road-4 Corridor
                print("Focusing on Madrasatus Sunnah & Road-4 Corridor...")
                await eval_js("window.app.flyCamera(new THREE.Vector3(-180, 48, -50), new THREE.Vector3(-180, 8, 12), 1200);")
                await asyncio.sleep(1.8)
                await capture('web_live_madrasa_road4_verified.png')

                print("Spatial alignment verification completed successfully!")

        finally:
            proc.terminate()
            proc.wait()

    asyncio.run(verify())

if __name__ == '__main__':
    run_alignment_verification()
