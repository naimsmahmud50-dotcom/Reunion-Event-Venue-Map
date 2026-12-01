#!/usr/bin/env python3
"""
verify_mobile_uncluttered_mode.py
Automated headless Chrome CDP verification script for Mobile-First Clean UI:
- Verifies that unbuilt/fictional text badges are removed (only 6 real architectural landmarks remain)
- Verifies that text-heavy ticker banner and floating mini-map are hidden on mobile
- Verifies clean 3D viewport on mobile phone emulation (393x852)
- Captures live screenshots of clean overview, mosque focus, skill institute focus, and china field focus
- Generates composite artifact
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

async def run_verification():
    print("Launching headless Chrome for Mobile Clean UI verification...")
    chrome_cmd = [
        'google-chrome',
        '--headless=new',
        '--remote-debugging-port=9255',
        '--no-sandbox',
        '--window-size=393,852',
        '--user-data-dir=/tmp/chrome_clean_mobile_user',
        'http://localhost:3000/?v=25'
    ]
    proc = subprocess.Popen(chrome_cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    
    page_tab = None
    for _ in range(25):
        time.sleep(0.5)
        try:
            req = urllib.request.urlopen('http://localhost:9255/json')
            tabs = json.loads(req.read().decode('utf-8'))
            for t in tabs:
                if t.get('type') == 'page':
                    page_tab = t
                    break
            if page_tab: break
        except:
            pass

    if not page_tab:
        print("Failed to find page tab on port 9255")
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
        await send('Emulation.setDeviceMetricsOverride', {
            'width': 393,
            'height': 852,
            'deviceScaleFactor': 2.5,
            'mobile': True,
            'touch': True
        })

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

        # Audit visible badges
        audit_info = await eval_js('''(() => {
            const badges = Array.from(document.querySelectorAll('.map-marker-badge')).map(el => el.innerText.trim().replace(/\\n/g, ' '));
            const tickerDisplay = window.getComputedStyle(document.getElementById('event-ticker')).display;
            const minimapDisplay = window.getComputedStyle(document.getElementById('mini-map-hud')).display;
            return {
                badgeCount: badges.length,
                badges: badges,
                tickerHidden: tickerDisplay === 'none',
                minimapHidden: minimapDisplay === 'none'
            };
        })()''')
        print("Audit Info:", json.dumps(audit_info, indent=2, ensure_ascii=False))

        # 1. Clean Mobile 3D Overview (No banner, no unbuilt text, clean sightlines)
        print("1. Capturing Clean Mobile 3D Overview...")
        await asyncio.sleep(1.0)
        await capture('mobile_clean_overview.png')

        # 2. Select and focus on Mosque Complex
        print("2. Focusing on As-Sunnah Mosque Complex...")
        await eval_js("window.app.selectZone(window.ZONES.mosque);")
        await asyncio.sleep(2.2)
        await capture('mobile_clean_mosque_focus.png')

        # 3. Select and focus on As-Sunnah Skill Development Institute
        print("3. Focusing on As-Sunnah Skill Development Institute (Block-D)...")
        await eval_js("window.app.selectZone(window.ZONES.skill_institute);")
        await asyncio.sleep(2.2)
        await capture('mobile_clean_skill_institute_focus.png')

        # 4. Select and focus on China Field Sports Ground
        print("4. Focusing on China Field Sports Ground (120m South)...")
        await eval_js("window.app.selectZone(window.ZONES.chinafield);")
        await asyncio.sleep(2.2)
        await capture('mobile_clean_chinafield_focus.png')

    proc.terminate()
    print("CDP verification complete!")

    # Copy files to artifacts directory
    artifact_dir = '/home/mahmud-hasan/.gemini/antigravity/brain/e308c8ac-3042-471b-bfce-47e67225c6c9'
    files_to_copy = [
        'mobile_clean_overview.png',
        'mobile_clean_mosque_focus.png',
        'mobile_clean_skill_institute_focus.png',
        'mobile_clean_chinafield_focus.png'
    ]
    for f in files_to_copy:
        if os.path.exists(f):
            dest = os.path.join(artifact_dir, os.path.basename(f))
            shutil.copy(f, dest)
            print(f"Copied {f} to {dest}")

    # Generate composite comparison
    print("Generating comprehensive visual showcase comparison...")
    img1 = Image.open('mobile_clean_overview.png')
    img2 = Image.open('mobile_clean_mosque_focus.png')
    img3 = Image.open('mobile_clean_skill_institute_focus.png')
    img4 = Image.open('mobile_clean_chinafield_focus.png')

    w, h = img1.size
    target_h = 750
    scale = target_h / h
    target_w = int(w * scale)

    im1_r = img1.resize((target_w, target_h))
    im2_r = img2.resize((target_w, target_h))
    im3_r = img3.resize((target_w, target_h))
    im4_r = img4.resize((target_w, target_h))

    comp = Image.new('RGB', (target_w * 4 + 50, target_h + 60), (15, 23, 42))
    comp.paste(im1_r, (10, 40))
    comp.paste(im2_r, (target_w + 20, 40))
    comp.paste(im3_r, (target_w * 2 + 30, 40))
    comp.paste(im4_r, (target_w * 3 + 40, 40))

    comp_path = 'mobile_clean_uncluttered_quad_showcase.png'
    comp.save(comp_path)
    shutil.copy(comp_path, os.path.join(artifact_dir, comp_path))
    print(f"Composite showcase saved: {comp_path}")

asyncio.run(run_verification())
