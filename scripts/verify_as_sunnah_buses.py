import asyncio
import json
import subprocess
import time
import urllib.request
import base64
import os
import websockets

def run_verification():
    port = 9229
    user_data = f"/tmp/chrome_bus_verify_{int(time.time())}"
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
        'http://localhost:3008/?v=45'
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

                # 1. Close-up Front Perspective of 5 As-Sunnah Madrasa Minibuses
                print("Capturing front view of 5 As-Sunnah Madrasa Buses...")
                await eval_js("""
                    if (window.app) {
                        window.app.camera.position.set(-52, 7.5, 9);
                        window.app.controls.target.set(-52, 2.2, 28);
                        window.app.controls.update();
                    }
                """)
                await asyncio.sleep(1.8)
                await capture_screenshot("fixed_as_sunnah_buses_front_view.png")

                # 2. Angled View showing Central Tower + 5 Buses in the Yard (Matching Picture 4)
                print("Capturing angled view with Central Tower in background...")
                await eval_js("""
                    if (window.app) {
                        window.app.camera.position.set(-28, 14, 2);
                        window.app.controls.target.set(-68, 8, 34);
                        window.app.controls.update();
                    }
                """)
                await asyncio.sleep(1.8)
                await capture_screenshot("fixed_as_sunnah_buses_with_central_tower.png")

                # 3. Top-down view of Central Tower, Yard, and 5 Buses
                print("Capturing top-down yard view...")
                await eval_js("""
                    if (window.app) {
                        window.app.camera.position.set(-68, 75, 33.1);
                        window.app.controls.target.set(-68, 0, 33);
                        window.app.controls.update();
                    }
                """)
                await asyncio.sleep(1.8)
                await capture_screenshot("fixed_as_sunnah_buses_topdown_yard.png")

                # 4. Focus zone as_sunnah_buses to verify interactive modal & marker
                print("Focusing zone as_sunnah_buses...")
                await eval_js("""
                    if (window.app) {
                        window.app.focusZone('as_sunnah_buses');
                    }
                """)
                await asyncio.sleep(2.0)
                await capture_screenshot("fixed_as_sunnah_buses_zone_card.png")

                zone_info = await eval_js("JSON.stringify(window.ZONES.as_sunnah_buses)")
                print(f"Zone info verified: {zone_info}")

        finally:
            proc.terminate()

    asyncio.run(verify())

if __name__ == '__main__':
    run_verification()
