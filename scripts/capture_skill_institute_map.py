#!/usr/bin/env python3
import asyncio
import json
import time
import subprocess
import urllib.request
import base64
import os
import websockets

PORT = 3008
CHROME_PORT = 9272
OUTPUT_DIR = "/home/mahmud-hasan/.gemini/antigravity/brain/e308c8ac-3042-471b-bfce-47e67225c6c9"

async def capture_map():
    print("Launching headless Chrome for As-Sunnah Sanvalley Sakha Map Capture...")
    chrome_cmd = [
        'google-chrome',
        '--headless=new',
        '--remote-debugging-port=9272',
        '--no-sandbox',
        '--window-size=1600,1000',
        '--user-data-dir=/tmp/chrome_skill_capture',
        f'http://localhost:{PORT}/?v=38'
    ]
    proc = subprocess.Popen(chrome_cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    page_tab = None
    for _ in range(30):
        await asyncio.sleep(0.5)
        try:
            req = urllib.request.urlopen(f'http://localhost:{CHROME_PORT}/json')
            tabs = json.loads(req.read().decode('utf-8'))
            for t in tabs:
                if t.get('type') == 'page':
                    page_tab = t
                    break
            if page_tab:
                break
        except Exception:
            pass

    if not page_tab:
        print("Failed to find page tab on port 9272")
        proc.terminate()
        return

    ws_url = page_tab['webSocketDebuggerUrl']
    print(f"Connected to Chrome WebSocket: {ws_url}")

    async with websockets.connect(ws_url, max_size=30_000_000) as ws:
        msg_id = 1

        async def send_cdp(method, params=None):
            nonlocal msg_id
            payload = {'id': msg_id, 'method': method}
            if params:
                payload['params'] = params
            msg_id += 1
            await ws.send(json.dumps(payload))
            while True:
                resp = json.loads(await ws.recv())
                if resp.get('id') == payload['id']:
                    return resp.get('result', {})

        await send_cdp('Runtime.enable')
        await send_cdp('DOM.enable')
        await send_cdp('Page.enable')

        print("Waiting 5s for 3D map assets and WebGL renderer...")
        await asyncio.sleep(5.0)

        # 1. Fly to As-Sunnah Skill Institute (সানভ্যালি শাখা)
        print("Focusing on As-Sunnah Sanvalley Sakha...")
        await send_cdp('Runtime.evaluate', {
            'expression': """
                (function() {
                    if (window.app && window.ZONES) {
                        window.app.selectZone(window.ZONES.skill_institute);
                    }
                })()
            """
        })
        await asyncio.sleep(2.5)

        # Capture focused zone view with modal details
        res1 = await send_cdp('Page.captureScreenshot', {'format': 'png'})
        p1 = os.path.join(OUTPUT_DIR, "as_sunnah_sanvalley_sakha_map_focus.png")
        with open(p1, 'wb') as f:
            f.write(base64.b64decode(res1['data']))
        print(f"Saved: {p1}")

        # 2. Capture clean 3D isometric architectural view (close-up of the institute building, workshops, and yard)
        print("Positioning camera for clean architectural perspective...")
        await send_cdp('Runtime.evaluate', {
            'expression': """
                (function() {
                    const sheet = document.getElementById('bottom-sheet');
                    if (sheet) sheet.classList.remove('open');
                    if (window.app) {
                        window.app.camera.position.set(-140, 36, 95);
                        window.app.controls.target.set(-185, 8, 135);
                        window.app.controls.update();
                    }
                })()
            """
        })
        await asyncio.sleep(1.8)

        res2 = await send_cdp('Page.captureScreenshot', {'format': 'png'})
        p2 = os.path.join(OUTPUT_DIR, "as_sunnah_sanvalley_sakha_clean_3d.png")
        with open(p2, 'wb') as f:
            f.write(base64.b64decode(res2['data']))
        print(f"Saved: {p2}")

    proc.terminate()
    print("All captures completed successfully!")

if __name__ == "__main__":
    asyncio.run(capture_map())
