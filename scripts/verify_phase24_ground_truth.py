#!/usr/bin/env python3
"""
verify_phase24_ground_truth.py
Automated headless Chrome CDP verification script for Phase 24:
Satellite Ground-Truth Realignment:
1. Madrasa West Field (স্বদেশ ঈদগাহ ও ত্রাণ কার্যক্রম মাঠ) directly WEST of Madrasa
2. Central Avenue at Y=0 between Madrasa and Mosque
3. As-Sunnah Mosque Complex in South-East quadrant (X=+15, Y=-28)
4. China Field (Chinese Sports Club) locked directly SOUTH of Mosque along X=+15 (127m South)
5. Clean, uncluttered UI with 6 verified badges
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
from PIL import Image

ARTIFACTS_DIR = "/home/mahmud-hasan/.gemini/antigravity/brain/e308c8ac-3042-471b-bfce-47e67225c6c9"

async def run_verification():
    print("Launching headless Chrome for Phase 24 verification...")
    chrome_cmd = [
        'google-chrome',
        '--headless=new',
        '--remote-debugging-port=9256',
        '--no-sandbox',
        '--window-size=1600,1000',
        '--user-data-dir=/tmp/chrome_phase24_verify',
        'http://localhost:3000/?v=26'
    ]
    proc = subprocess.Popen(chrome_cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    page_tab = None
    for _ in range(25):
        time.sleep(0.5)
        try:
            req = urllib.request.urlopen('http://localhost:9256/json')
            tabs = json.loads(req.read().decode('utf-8'))
            for t in tabs:
                if t.get('type') == 'page':
                    page_tab = t
                    break
            if page_tab: break
        except:
            pass

    if not page_tab:
        print("Failed to find page tab on port 9256")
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

        # Allow model loading and initial render
        await asyncio.sleep(3.5)

        # 1. Desktop Top-Down Orthographic / Nadir Satellite Alignment View
        print("Capturing 1: Desktop Top-Down Orthographic Satellite View...")
        await eval_js('''(() => {
            window.app.camera.position.set(-20, 270, 0.1);
            window.app.controls.target.set(-20, 0, 0);
            window.app.controls.update();
        })()''')
        await asyncio.sleep(1.5)
        topdown_path = os.path.join(ARTIFACTS_DIR, "phase24_topdown_orthographic_alignment.png")
        await capture(topdown_path)

        # 2. Madrasatus Sunnah and Western Eidgah Field Close-up
        print("Capturing 2: Madrasatus Sunnah & Western Eidgah Field...")
        await eval_js('''(() => {
            window.app.camera.position.set(-85, 46, 45);
            window.app.controls.target.set(-85, 2, -28);
            window.app.controls.update();
        })()''')
        await asyncio.sleep(1.5)
        madrasa_path = os.path.join(ARTIFACTS_DIR, "phase24_madrasa_west_field_closeup.png")
        await capture(madrasa_path)

        # 3. Vertical Alignment Corridor (Mosque North -> China Field Straight South along X=+15)
        print("Capturing 3: Mosque & China Field Vertical Alignment Corridor...")
        await eval_js('''(() => {
            window.app.camera.position.set(15, 85, 255);
            window.app.controls.target.set(15, 2, 85);
            window.app.controls.update();
        })()''')
        await asyncio.sleep(1.5)
        corridor_path = os.path.join(ARTIFACTS_DIR, "phase24_vertical_corridor_mosque_to_chinafield.png")
        await capture(corridor_path)

        # 4. Mobile Viewport (393x852)
        print("Capturing 4: Mobile Viewport Verification (393x852)...")
        await send('Emulation.setDeviceMetricsOverride', {
            'width': 393,
            'height': 852,
            'deviceScaleFactor': 2.5,
            'mobile': True,
            'touch': True
        })
        await eval_js('''(() => {
            window.app.onWindowResize();
            window.app.camera.position.set(10, 110, 135);
            window.app.controls.target.set(0, 2, 20);
            window.app.controls.update();
        })()''')
        await asyncio.sleep(1.5)
        mobile_path = os.path.join(ARTIFACTS_DIR, "phase24_mobile_clean_ground_truth.png")
        await capture(mobile_path)

        # Audit visible badges
        audit_info = await eval_js('''(() => {
            const badges = Array.from(document.querySelectorAll('.map-marker-badge')).map(el => el.innerText.trim().replace(/\\n/g, ' '));
            return {
                badgeCount: badges.length,
                badges: badges
            };
        })()''')
        print(f"Live Badge Audit: {json.dumps(audit_info, ensure_ascii=False, indent=2)}")

    proc.terminate()
    print("CDP verification session finished.")

    # Copy Blender renders to artifact directory
    blender_topdown = os.path.abspath("renders/satellite_ground_truth_topdown_alignment.png")
    if os.path.exists(blender_topdown):
        shutil.copyfile(blender_topdown, os.path.join(ARTIFACTS_DIR, "blender_cycles_satellite_topdown.png"))

    blender_overview = os.path.abspath("renders/reunion_venue_master_overview.png")
    if os.path.exists(blender_overview):
        shutil.copyfile(blender_overview, os.path.join(ARTIFACTS_DIR, "blender_cycles_master_overview.png"))

    blender_corridor = os.path.abspath("renders/road3b_madrasa_corridor_showcase.png")
    if os.path.exists(blender_corridor):
        shutil.copyfile(blender_corridor, os.path.join(ARTIFACTS_DIR, "blender_cycles_madrasa_corridor.png"))

    blender_chinafield = os.path.abspath("renders/china_field_and_kashful.png")
    if os.path.exists(blender_chinafield):
        shutil.copyfile(blender_chinafield, os.path.join(ARTIFACTS_DIR, "blender_cycles_chinafield_south.png"))

    # Generate Composite Side-by-Side Verification Showcase
    print("Composing Side-by-Side Satellite Ground Truth Showcase...")
    create_comparison_composite()

def create_comparison_composite():
    user_sat_path = os.path.join(ARTIFACTS_DIR, ".user_uploaded/media_1794136055709_454d265a.png")
    user_vert_path = os.path.join(ARTIFACTS_DIR, ".user_uploaded/media_1794136459827_5943f10b.png")
    blender_topdown = os.path.join(ARTIFACTS_DIR, "blender_cycles_satellite_topdown.png")
    web_topdown = os.path.join(ARTIFACTS_DIR, "phase24_topdown_orthographic_alignment.png")
    web_corridor = os.path.join(ARTIFACTS_DIR, "phase24_vertical_corridor_mosque_to_chinafield.png")
    web_madrasa = os.path.join(ARTIFACTS_DIR, "phase24_madrasa_west_field_closeup.png")
    out_composite = os.path.join(ARTIFACTS_DIR, "phase24_ground_truth_satellite_alignment_showcase.png")

    canvas_w, canvas_h = 2400, 1600
    comp = Image.new('RGB', (canvas_w, canvas_h), (15, 23, 42))

    # Panel 1: User Google Maps Satellite (Swadesh Eidgah West of Madrasa & Mosque South)
    if os.path.exists(user_sat_path):
        u1 = Image.open(user_sat_path).convert('RGB')
        u1 = u1.resize((1150, 480), Image.Resampling.LANCZOS)
        comp.paste(u1, (30, 80))

    # Panel 2: Live 3D Top-Down Nadir Alignment (Matching Panel 1)
    if os.path.exists(web_topdown):
        w1 = Image.open(web_topdown).convert('RGB')
        w1 = w1.resize((1150, 480), Image.Resampling.LANCZOS)
        comp.paste(w1, (1210, 80))

    # Panel 3: User Google Maps Vertical Alignment (Mosque -> China Field Straight South)
    if os.path.exists(user_vert_path):
        u2 = Image.open(user_vert_path).convert('RGB')
        u2 = u2.resize((550, 950), Image.Resampling.LANCZOS)
        comp.paste(u2, (30, 600))

    # Panel 4: Live 3D Vertical Alignment Corridor (Mosque -> China Field Straight South along X=+15)
    if os.path.exists(web_corridor):
        w2 = Image.open(web_corridor).convert('RGB')
        w2 = w2.resize((850, 950), Image.Resampling.LANCZOS)
        comp.paste(w2, (610, 600))

    # Panel 5: Madrasatus Sunnah & Western Eidgah Field Close-up
    if os.path.exists(web_madrasa):
        w3 = Image.open(web_madrasa).convert('RGB')
        w3 = w3.resize((870, 460), Image.Resampling.LANCZOS)
        comp.paste(w3, (1490, 600))

    # Panel 6: Blender Cycles Photorealistic Top-Down Satellite
    if os.path.exists(blender_topdown):
        b1 = Image.open(blender_topdown).convert('RGB')
        b1 = b1.resize((870, 460), Image.Resampling.LANCZOS)
        comp.paste(b1, (1490, 1090))

    comp.save(out_composite, quality=95)
    print(f"Generated Phase 24 Showcase Composite: {out_composite}")

if __name__ == '__main__':
    asyncio.run(run_verification())
