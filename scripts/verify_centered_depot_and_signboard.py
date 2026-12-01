import asyncio
import json
import subprocess
import time
import urllib.request
import base64
import os
import websockets

def run_verification():
    port = 9230
    user_data = f"/tmp/chrome_depot_verify_{int(time.time())}"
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
        'http://localhost:3008/?v=46'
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

    async def verify():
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
                    if params:
                        payload['params'] = params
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
                            path = os.path.join('/home/mahmud-hasan/Naims Project/Reunion Event Vanue Map/scratch', filename)
                            with open(path, 'wb') as f:
                                f.write(data)
                            art_path = os.path.join('/home/mahmud-hasan/.gemini/antigravity/brain/e308c8ac-3042-471b-bfce-47e67225c6c9', filename)
                            with open(art_path, 'wb') as f:
                                f.write(data)
                            print(f"Saved screenshot: {filename} ({len(data)} bytes)")
                            return path

                print("Waiting for 3D engine and master GLB model to load...")
                for attempt in range(50):
                    ready = await eval_js("Boolean(window.app && window.app.modelLoaded)")
                    if ready:
                        print(f"3D Model successfully loaded in Three.js on attempt {attempt+1}!")
                        break
                    await asyncio.sleep(0.5)

                await asyncio.sleep(2.0)

                # 1. Close-up Front Perspective of Centered 5 Buses & 3D Signboard
                print("Capturing front view of centered 5 buses & signboard...")
                await eval_js("""
                    if (window.app) {
                        window.app.camera.position.set(-38, 8.5, 8);
                        window.app.controls.target.set(-38, 2.2, 28);
                        window.app.controls.update();
                    }
                """)
                await asyncio.sleep(1.8)
                await capture_screenshot("fixed_centered_buses_and_signboard_front.png")

                # 2. Wide Top-Down Lawn View showing perfect symmetrical spacing (21.5m on left, 21.5m on right)
                print("Capturing wide top-down view showing symmetrical balance...")
                await eval_js("""
                    if (window.app) {
                        window.app.camera.position.set(-38, 80, 28.1);
                        window.app.controls.target.set(-38, 0, 28);
                        window.app.controls.update();
                    }
                """)
                await asyncio.sleep(1.8)
                await capture_screenshot("fixed_centered_depot_balanced_lawn_topdown.png")

                # 3. Close-up of 3D Signboard at entrance corner
                print("Capturing close-up of Option 1 3D signboard...")
                await eval_js("""
                    if (window.app) {
                        window.app.camera.position.set(-26.5, 4.5, 16);
                        window.app.controls.target.set(-26.5, 2.4, 23.0);
                        window.app.controls.update();
                    }
                """)
                await asyncio.sleep(1.8)
                await capture_screenshot("fixed_3d_signboard_close_up.png")

                # 4. Focus zone as_sunnah_buses to verify interactive modal & card
                print("Focusing zone as_sunnah_buses...")
                await eval_js("""
                    if (window.app) {
                        window.app.focusZone('as_sunnah_buses');
                    }
                """)
                await asyncio.sleep(2.0)
                await capture_screenshot("fixed_centered_buses_zone_card.png")

                zone_info = await eval_js("JSON.stringify(window.ZONES.as_sunnah_buses)")
                print(f"Zone info verified: {zone_info}")

        finally:
            proc.terminate()

    asyncio.run(verify())

if __name__ == '__main__':
    run_verification()
