import asyncio
import json
import subprocess
import time
import urllib.request
import base64
import os
import websockets

def run_unobstructed_captures():
    port = 9255
    user_data = f"/tmp/chrome_goals_unobstructed_{int(time.time())}"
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
        'http://localhost:3008/?v=47'
    ]
    proc = subprocess.Popen(chrome_cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    
    for attempt in range(25):
        time.sleep(0.8)
        try:
            req = urllib.request.urlopen(f'http://localhost:{port}/json')
            tabs = json.loads(req.read().decode('utf-8'))
            if tabs:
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
                            print(f"Saved: {filename} ({len(data)} bytes)")
                            return art_path

                print("Waiting for model to load...")
                for attempt in range(50):
                    ready = await eval_js("Boolean(window.app && window.app.modelLoaded)")
                    if ready:
                        break
                    await asyncio.sleep(0.5)

                await asyncio.sleep(2.0)

                # Ensure bottom sheet is completely closed and removed
                await eval_js("""
                    const sheet = document.getElementById('bottom-sheet');
                    if (sheet) sheet.classList.remove('open');
                """)

                # 1. West Goal Close-up (Unobstructed 3D angle)
                await eval_js("""
                    if (window.app) {
                        window.app.controls.target.set(-52, 1.5, 155);
                        window.app.camera.position.set(-36, 4.5, 163);
                        window.app.controls.update();
                    }
                """)
                await asyncio.sleep(1.0)
                await capture_screenshot("fixed_west_goal_pure_3d.png")

                # 2. East Goal Close-up (Unobstructed 3D angle)
                await eval_js("""
                    if (window.app) {
                        window.app.controls.target.set(24, 1.5, 155);
                        window.app.camera.position.set(10, 4.5, 163);
                        window.app.controls.update();
                    }
                """)
                await asyncio.sleep(1.0)
                await capture_screenshot("fixed_east_goal_pure_3d.png")

                # 3. Full Pitch Panoramic Grandstand View (Unobstructed)
                await eval_js("""
                    if (window.app) {
                        window.app.controls.target.set(-14, 2, 155);
                        window.app.camera.position.set(-14, 38, 222);
                        window.app.controls.update();
                    }
                """)
                await asyncio.sleep(1.0)
                await capture_screenshot("fixed_full_pitch_grandstand.png")

                # 4. Top-down Pure Pitch (Unobstructed)
                await eval_js("""
                    if (window.app) {
                        window.app.controls.target.set(-14, 0, 155);
                        window.app.camera.position.set(-14, 88, 156);
                        window.app.controls.update();
                    }
                """)
                await asyncio.sleep(1.0)
                await capture_screenshot("fixed_topdown_pure_pitch.png")

        finally:
            proc.terminate()
            proc.wait()

    asyncio.run(run_cdp())

if __name__ == '__main__':
    run_unobstructed_captures()
