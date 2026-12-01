import asyncio
import json
import subprocess
import time
import urllib.request
import base64
import os
import websockets

def verify_goals():
    port = 9250
    user_data = f"/tmp/chrome_goals_verify_{int(time.time())}"
    chrome_cmd = [
        'google-chrome',
        '--headless=new',
        f'--remote-debugging-port={port}',
        '--no-sandbox',
        '--use-gl=angle',
        '--use-angle=swiftshader',
        '--enable-unsafe-swiftshader',
        '--window-size=1600,1000',
        f'--user-data-dir={user_data}',
        'http://localhost:3008/?v=47#chinafield'
    ]
    proc = subprocess.Popen(chrome_cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    
    for attempt in range(25):
        time.sleep(0.8)
        try:
            req = urllib.request.urlopen(f'http://localhost:{port}/json')
            tabs = json.loads(req.read().decode('utf-8'))
            if tabs:
                print(f"Chrome debugging port ready on attempt {attempt+1}")
                break
        except Exception:
            continue
            
    async def run_cdp():
        try:
            req = urllib.request.urlopen(f'http://localhost:{port}/json')
            tabs = json.loads(req.read().decode('utf-8'))
            page_tab = next(t for t in tabs if t.get('type') == 'page')
            ws_url = page_tab['webSocketDebuggerUrl']
            
            async with websockets.connect(ws_url, max_size=25_000_000) as ws:
                msg_id = 1
                async def send(method, params=None):
                    nonlocal msg_id
                    mid = msg_id
                    msg_id += 1
                    payload = {'id': mid, 'method': method}
                    if params: payload['params'] = params
                    await ws.send(json.dumps(payload))
                    return mid

                await send('Runtime.enable')
                await send('Page.enable')

                async def eval_js(expr):
                    mid = await send('Runtime.evaluate', {'expression': expr, 'returnByValue': True})
                    while True:
                        resp = json.loads(await ws.recv())
                        if resp.get('id') == mid:
                            return resp.get('result', {}).get('result', {}).get('value')

                async def capture_screenshot(filename):
                    mid = await send('Page.captureScreenshot', {'format': 'png'})
                    while True:
                        resp = json.loads(await ws.recv())
                        if resp.get('id') == mid:
                            data = base64.b64decode(resp['result']['data'])
                            art_path = os.path.join('/home/mahmud-hasan/.gemini/antigravity/brain/e308c8ac-3042-471b-bfce-47e67225c6c9', filename)
                            with open(art_path, 'wb') as f:
                                f.write(data)
                            print(f"Saved screenshot: {filename} ({len(data)} bytes)")
                            return art_path

                print("Waiting for 3D engine to load master GLB (v=47)...")
                for attempt in range(50):
                    ready = await eval_js("Boolean(window.app && window.app.modelLoaded)")
                    if ready:
                        print(f"Model loaded on attempt {attempt+1}")
                        break
                    await asyncio.sleep(0.5)

                await asyncio.sleep(2.5)

                # 1. Close modal card to capture pristine clean overview
                await eval_js("""
                    if (window.app) {
                        const modal = document.getElementById('zone-card');
                        if (modal) modal.classList.remove('active');
                        window.app.controls.target.set(-14, 2, 155);
                        window.app.camera.position.set(-14, 38, 222);
                        window.app.controls.update();
                    }
                """)
                await asyncio.sleep(1.0)
                await capture_screenshot("fixed_football_field_overview.png")

                # 2. Close-up of West Goalpost
                await eval_js("""
                    if (window.app) {
                        window.app.controls.target.set(-52, 2.0, 155);
                        window.app.camera.position.set(-40, 5.0, 163);
                        window.app.controls.update();
                    }
                """)
                await asyncio.sleep(1.0)
                await capture_screenshot("fixed_football_west_goal_closeup.png")

                # 3. Close-up of East Goalpost
                await eval_js("""
                    if (window.app) {
                        window.app.controls.target.set(24, 2.0, 155);
                        window.app.camera.position.set(12, 5.0, 163);
                        window.app.controls.update();
                    }
                """)
                await asyncio.sleep(1.0)
                await capture_screenshot("fixed_football_east_goal_closeup.png")

                # 4. Top-Down Aerial View of Entire Football Pitch
                await eval_js("""
                    if (window.app) {
                        window.app.controls.target.set(-14, 0, 155);
                        window.app.camera.position.set(-14, 88, 156);
                        window.app.controls.update();
                    }
                """)
                await asyncio.sleep(1.0)
                await capture_screenshot("fixed_football_field_topdown.png")

                # 5. Open zone card & test fly-to
                await eval_js("""
                    if (window.app) {
                        window.location.hash = '#chinafield';
                        window.app.handleHashRoute();
                    }
                """)
                await asyncio.sleep(1.5)
                await capture_screenshot("fixed_football_zone_card.png")

        finally:
            proc.terminate()
            proc.wait()

    asyncio.run(run_cdp())

if __name__ == '__main__':
    verify_goals()
