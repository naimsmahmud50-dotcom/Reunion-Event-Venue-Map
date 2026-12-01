import asyncio
import json
import subprocess
import time
import urllib.request
import base64
import os
import websockets
from PIL import Image, ImageDraw, ImageFont

def run_verification():
    port = 9228
    user_data = f"/tmp/chrome_tower_verify_{int(time.time())}"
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
        'http://localhost:3008/?v=44'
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

                print("Waiting for 3D engine and venue master model to load...")
                for attempt in range(50):
                    ready = await eval_js("Boolean(window.app && window.app.modelLoaded)")
                    if ready:
                        print(f"3D Model successfully loaded in Three.js on check {attempt+1}!")
                        break
                    await asyncio.sleep(0.5)

                await asyncio.sleep(2.0)

                # 1. Close-up Top-Down View of Straight Central Tower (proving 0 deg rotation)
                print("Capturing straight Central Tower top-down proof...")
                await eval_js("""
                    if (window.app) {
                        window.app.camera.position.set(-85, 90, 38.05);
                        window.app.controls.target.set(-85, 0, 38);
                        window.app.controls.update();
                    }
                """)
                await asyncio.sleep(1.5)
                await capture_screenshot("fixed_central_tower_straight_topdown_proof.png")

                # 2. Side-by-side Top-Down View of Central Tower and Mosque Complex
                print("Capturing top-down corridor view (Central Tower + Courtyard + Mosque)...")
                await eval_js("""
                    if (window.app) {
                        window.app.camera.position.set(-15, 175, 40.05);
                        window.app.controls.target.set(-15, 0, 40);
                        window.app.controls.update();
                    }
                """)
                await asyncio.sleep(1.5)
                await capture_screenshot("fixed_central_tower_and_mosque_topdown.png")

                # 3. Satellite Angle View (matching media_1794231654454_0f0ec3d3.png perspective from South to North)
                print("Capturing satellite matching angle view...")
                await eval_js("""
                    if (window.app) {
                        window.app.camera.position.set(-15, 130, 160);
                        window.app.controls.target.set(-15, 10, 40);
                        window.app.controls.update();
                    }
                """)
                await asyncio.sleep(1.5)
                await capture_screenshot("fixed_central_tower_satellite_perspective.png")

                # 4. Front View of Straight Tower with Zone Card Info
                print("Focusing zone central_tower...")
                await eval_js("""
                    if (window.app) {
                        window.app.focusZone('central_tower');
                    }
                """)
                await asyncio.sleep(2.0)
                await capture_screenshot("fixed_central_tower_zone_card_front.png")

                # Check zone details in JS
                zone_info = await eval_js("JSON.stringify(window.ZONES.central_tower)")
                print(f"Zone info verified: {zone_info}")

        finally:
            proc.terminate()

    asyncio.run(verify())

if __name__ == '__main__':
    run_verification()
