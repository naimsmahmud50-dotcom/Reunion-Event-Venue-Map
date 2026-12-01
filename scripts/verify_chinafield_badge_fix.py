import asyncio
import json
import subprocess
import time
import urllib.request
import base64
import os
import shutil
import websockets

async def run_verification():
    print("Launching headless Chrome for badge fix verification...")
    chrome_cmd = [
        'google-chrome',
        '--headless=new',
        '--remote-debugging-port=9277',
        '--no-sandbox',
        '--window-size=1600,1000',
        '--user-data-dir=/tmp/chrome_badge_fix_user',
        'http://localhost:3000/?v=22'
    ]
    proc = subprocess.Popen(chrome_cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    
    page_tab = None
    for _ in range(25):
        time.sleep(0.5)
        try:
            req = urllib.request.urlopen('http://localhost:9277/json')
            tabs = json.loads(req.read().decode('utf-8'))
            for t in tabs:
                if t.get('type') == 'page':
                    page_tab = t
                    break
            if page_tab: break
        except:
            pass

    if not page_tab:
        print("Failed to find page tab on port 9277")
        proc.terminate()
        return

    ws_url = page_tab['webSocketDebuggerUrl']
    print(f"Connected: {ws_url}")

    async with websockets.connect(ws_url, max_size=30_000_000) as ws:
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

        async def capture(filename):
            mid = await send('Page.captureScreenshot', {'format': 'png'})
            while True:
                res = json.loads(await ws.recv())
                if res.get('id') == mid:
                    if 'result' in res and 'data' in res['result']:
                        data = base64.b64decode(res['result']['data'])
                        with open(filename, 'wb') as f:
                            f.write(data)
                        print(f"Saved {filename} ({len(data)} bytes)")
                    return

        print("Waiting for page load and Three.js initialization...")
        for _ in range(30):
            ready = await eval_js("!!(window.app && window.app.scene)")
            if ready:
                print("App and scene ready!")
                break
            await asyncio.sleep(0.5)

        await asyncio.sleep(2.0)

        # 1. Capture North Parking view (verifying NO China Field badge appears here!)
        print("1. Capturing North Parking view (confirming no rogue badge)...")
        await eval_js("window.app.flyCamera(new THREE.Vector3(5, 35, -20), new THREE.Vector3(5, 2, -58), 800);")
        await asyncio.sleep(1.8)
        await capture('web_live_north_parking_badge_cleared.png')

        # 2. Focus on China Field Zone (Z = +115 South)
        print("2. Focusing on China Field at Z = +115...")
        await eval_js("window.app.selectZone(window.ZONES.chinafield);")
        await asyncio.sleep(2.2)
        await capture('web_live_chinafield_badge_properly_anchored.png')

        # 3. Overview of the full North-South Campus
        print("3. Capturing overview of entire campus...")
        await eval_js("window.app.flyCamera(new THREE.Vector3(-20, 110, -50), new THREE.Vector3(-20, 0, 75), 1000);")
        await asyncio.sleep(2.2)
        await capture('web_live_campus_south_corridor_overview.png')

    proc.terminate()
    print("Verification completed successfully!")

    # Copy screenshots to artifact directory
    artifact_dir = '/home/mahmud-hasan/.gemini/antigravity/brain/e308c8ac-3042-471b-bfce-47e67225c6c9'
    for f in ['web_live_north_parking_badge_cleared.png', 'web_live_chinafield_badge_properly_anchored.png', 'web_live_campus_south_corridor_overview.png']:
        if os.path.exists(f):
            shutil.copy(f, os.path.join(artifact_dir, f))
            print(f"Copied {f} to artifacts directory.")

asyncio.run(run_verification())
