#!/usr/bin/env python3
"""
verify_phase25_khelar_math_alignment.py
Automated verification for Phase 25:
Matches Google Maps ground truth:
1. Mosque (East / Right side)
2. Madrasatus Sunnah (Middle / West of Mosque)
3. Swadesh Eidgah & Khelar Math (Far West / Left side)
4. China Field (Locked 127m straight South of Mosque)
"""

import asyncio
import json
import subprocess
import time
import urllib.request
import base64
import os
import shutil
import websockets
from PIL import Image, ImageDraw, ImageFont

ARTIFACTS_DIR = "/home/mahmud-hasan/.gemini/antigravity/brain/e308c8ac-3042-471b-bfce-47e67225c6c9"

async def run_verification():
    print("Launching headless Chrome for Phase 25 alignment verification...")
    chrome_cmd = [
        'google-chrome',
        '--headless=new',
        '--remote-debugging-port=9263',
        '--no-sandbox',
        '--window-size=1600,1000',
        '--user-data-dir=/tmp/chrome_phase25_verify',
        'http://localhost:3000/?v=27'
    ]
    proc = subprocess.Popen(chrome_cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    page_tab = None
    for _ in range(25):
        time.sleep(0.5)
        try:
            req = urllib.request.urlopen('http://localhost:9263/json')
            tabs = json.loads(req.read().decode('utf-8'))
            for t in tabs:
                if t.get('type') == 'page':
                    page_tab = t
                    break
            if page_tab: break
        except:
            pass

    if not page_tab:
        print("Failed to find page tab on port 9263")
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

        await asyncio.sleep(3.5)

        # 1. Default View (North-Up, viewing from South to North, West on Left, East on Right)
        print("Capturing 1: Master Overview (North-Up, West-to-East)...")
        overview_path = os.path.join(ARTIFACTS_DIR, "phase25_master_overview_northup.png")
        await capture(overview_path)

        # 2. Horizontal Strip View matching user's screenshot exactly:
        # Swadesh Khelar Math (Left) -> Madrasa (Middle) -> Mosque (Right)
        print("Capturing 2: Ground Truth Horizontal Alignment Corridor...")
        await eval_js('''(() => {
            window.app.camera.position.set(-50, 75, 115);
            window.app.controls.target.set(-50, 6, -15);
            window.app.controls.update();
        })()''')
        await asyncio.sleep(1.5)
        strip_path = os.path.join(ARTIFACTS_DIR, "phase25_horizontal_strip_mosque_madrasa_field.png")
        await capture(strip_path)

        # 3. Focus on Swadesh Khelar Math directly West of Madrasa
        print("Capturing 3: Swadesh Khelar Math Close-up...")
        await eval_js('''(() => {
            const swZone = window.app.selectZone ? Object.values(ZONES).find(z => z.id === 'swadesh_field') : null;
            if (swZone) window.app.selectZone(swZone);
        })()''')
        await asyncio.sleep(1.5)
        swadesh_path = os.path.join(ARTIFACTS_DIR, "phase25_swadesh_khelar_math_focus.png")
        await capture(swadesh_path)

        # 4. Mobile Viewport (393x852)
        print("Capturing 4: Mobile Viewport (393x852)...")
        await send('Emulation.setDeviceMetricsOverride', {
            'width': 393,
            'height': 852,
            'deviceScaleFactor': 2.5,
            'mobile': True,
            'touch': True
        })
        await eval_js('''(() => {
            window.app.onWindowResize();
            window.app.closeBottomSheet();
            window.app.camera.position.set(-40, 110, 140);
            window.app.controls.target.set(-45, 5, -15);
            window.app.controls.update();
        })()''')
        await asyncio.sleep(1.5)
        mobile_path = os.path.join(ARTIFACTS_DIR, "phase25_mobile_khelar_math_view.png")
        await capture(mobile_path)

        # Audit markers
        audit_info = await eval_js('''(() => {
            return Array.from(document.querySelectorAll('.map-marker-badge')).map(el => el.innerText.trim().replace(/\\n/g, ' '));
        })()''')
        print(f"Live Active Badges ({len(audit_info)}): {json.dumps(audit_info, ensure_ascii=False, indent=2)}")

    proc.terminate()
    print("CDP session ended.")

    # Generate composite
    create_comparison_composite()

def create_comparison_composite():
    user_img_path = os.path.join(ARTIFACTS_DIR, ".user_uploaded/media_1794139349980_ea754d0f.png")
    three_strip_path = os.path.join(ARTIFACTS_DIR, "phase25_horizontal_strip_mosque_madrasa_field.png")
    out_composite = os.path.join(ARTIFACTS_DIR, "khelar_math_ground_truth_side_by_side.png")

    canvas_w, canvas_h = 1600, 1200
    comp = Image.new('RGB', (canvas_w, canvas_h), (15, 23, 42))

    if os.path.exists(user_img_path):
        u = Image.open(user_img_path).convert('RGB')
        # scale to width 1540
        u_w = 1540
        u_h = int(u.height * (u_w / u.width))
        u = u.resize((u_w, u_h), Image.Resampling.LANCZOS)
        comp.paste(u, (30, 80))

    if os.path.exists(three_strip_path):
        t = Image.open(three_strip_path).convert('RGB')
        t_w = 1540
        t_h = 680
        t = t.resize((t_w, t_h), Image.Resampling.LANCZOS)
        comp.paste(t, (30, 80 + u_h + 30))

    comp.save(out_composite, quality=95)
    print(f"Generated comparison composite: {out_composite}")

if __name__ == '__main__':
    asyncio.run(run_verification())
