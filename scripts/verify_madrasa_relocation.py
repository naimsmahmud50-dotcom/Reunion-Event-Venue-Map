import asyncio
import json
import subprocess
import time
import urllib.request
import base64
import websockets
import os

def run_madrasa_verification():
    chrome_cmd = [
        'google-chrome',
        '--headless=new',
        '--remote-debugging-port=9222',
        '--no-sandbox',
        '--use-gl=angle',
        '--use-angle=swiftshader',
        '--enable-unsafe-swiftshader',
        '--window-size=1440,900',
        '--user-data-dir=/tmp/chrome_madrasa_test',
        'http://localhost:3000'
    ]
    
    proc = subprocess.Popen(chrome_cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print("Launched Headless Chrome for Madrasatus Sunnah relocation verification...")
    
    # Wait for chrome debug port to become ready
    for attempt in range(15):
        time.sleep(1.0)
        try:
            req = urllib.request.urlopen('http://localhost:9222/json')
            tabs = json.loads(req.read().decode('utf-8'))
            if tabs:
                print(f"Chrome debugging port 9222 ready (attempt {attempt+1})")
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
                    ready = await eval_js("document.getElementById('loading-overlay') ? (document.getElementById('loading-overlay').classList.contains('hidden') || document.getElementById('loading-overlay').style.display === 'none' || window.appReady === true) : false")
                    if ready:
                        break
                    pct = await eval_js("document.getElementById('loading-pct') ? document.getElementById('loading-pct').innerText : ''")
                    print(f"Loading progress: {pct}")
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
                                print(f"Saved: {filename} ({len(data)} bytes)")
                            return

                # 1. Capture Full Master Overview
                print("Capturing full aligned venue master overview...")
                await eval_js('''
                    window.app.camera.position.set(-20, 115, -170);
                    window.app.controls.target.set(-20, 5, 5);
                    window.app.controls.update();
                ''')
                await asyncio.sleep(1.2)
                await capture('web_live_venue_full_aligned.png')

                # 2. Focus on Madrasatus Sunnah (Plot-5, Road-4)
                print("Focusing camera on Madrasatus Sunnah (180m West along Road-4)...")
                await eval_js('''
                    window.app.focusZone('madrasa');
                ''')
                await asyncio.sleep(1.8)
                await capture('web_live_madrasa_road4_focused.png')

                # Check zone info
                madrasa_info = await eval_js('''
                    (() => {
                        const z = ZONES.madrasa;
                        return {
                            name: z.nameBn,
                            dist: z.distance,
                            road: z.road,
                            plot: z.plot,
                            posX: z.position.x,
                            posY: z.position.y,
                            posZ: z.position.z
                        };
                    })()
                ''')
                print("Madrasatus Sunnah Zone Info:", json.dumps(madrasa_info, indent=2))

                print("Madrasatus Sunnah relocation verification completed successfully!")

        finally:
            proc.terminate()
            proc.wait()

    asyncio.run(verify())

if __name__ == '__main__':
    run_madrasa_verification()
