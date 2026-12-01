#!/usr/bin/env python3
"""
verify_phase21_surroundings.py
Automated headless Chrome CDP verification script for Phase 21:
- Verifies West Grand Portal & Security Checkpost
- Verifies 4-Way Intersection Overhead Wayfinding Gantry & Modern Streetlights
- Verifies Sunvalley Eastern Lake Waterfront Promenade
- Verifies Road 4 & North Parking connection
- Verifies Master Campus Overview with surrounding urban infrastructure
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
    print("Launching headless Chrome for Phase 21 Google Maps Surrounding Infrastructure verification...")
    chrome_cmd = [
        'google-chrome',
        '--headless=new',
        '--remote-debugging-port=9288',
        '--no-sandbox',
        '--window-size=1600,1000',
        '--user-data-dir=/tmp/chrome_phase21_user',
        'http://localhost:3000/?v=23'
    ]
    proc = subprocess.Popen(chrome_cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    
    page_tab = None
    for _ in range(25):
        time.sleep(0.5)
        try:
            req = urllib.request.urlopen('http://localhost:9288/json')
            tabs = json.loads(req.read().decode('utf-8'))
            for t in tabs:
                if t.get('type') == 'page':
                    page_tab = t
                    break
            if page_tab: break
        except:
            pass

    if not page_tab:
        print("Failed to find page tab on port 9288")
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
        await asyncio.sleep(3.0)

        # 1. Capture West Grand Portal & Security Checkpost view
        print("1. Capturing West Grand Portal & Security Checkpost...")
        await eval_js("window.app.flyCamera(new THREE.Vector3(-125, 20, 58), new THREE.Vector3(-95, 4, 35), 800);")
        await asyncio.sleep(2.0)
        await capture('web_live_west_portal_checkpost.png')

        # 2. Capture 4-Way Intersection Overhead Gantry & Modern Streetlights
        print("2. Capturing 4-Way Intersection Gantry & Streetlights...")
        await eval_js("window.app.flyCamera(new THREE.Vector3(-28, 22, 65), new THREE.Vector3(-28, 4, 35), 800);")
        await asyncio.sleep(2.0)
        await capture('web_live_wayfinding_gantry_streetlights.png')

        # 3. Focus and select Sunvalley Eastern Lake Zone
        print("3. Focusing on Sunvalley Eastern Lake & Boardwalk...")
        await eval_js("window.app.selectZone(window.ZONES.sunvalley_lake);")
        await asyncio.sleep(2.2)
        await capture('web_live_sunvalley_lake_waterfront.png')

        # 4. Capture Road 4 North Boundary Road & North Parking
        print("4. Capturing Road 4 & North Parking Corridor...")
        await eval_js("window.app.flyCamera(new THREE.Vector3(-44, 42, -15), new THREE.Vector3(-20, 2, -58), 800);")
        await asyncio.sleep(2.0)
        await capture('web_live_road4_north_parking_corridor.png')

        # 5. Full Campus High-Elevation Master Overview
        print("5. Capturing Master Campus Overview with surrounding urban context...")
        await eval_js("window.app.flyCamera(new THREE.Vector3(15, 125, 135), new THREE.Vector3(15, 0, 0), 1000);")
        await asyncio.sleep(2.5)
        await capture('web_live_surroundings_master_campus_overview.png')

    proc.terminate()
    print("CDP verification complete!")

    # Copy files to artifacts directory
    artifact_dir = '/home/mahmud-hasan/.gemini/antigravity/brain/e308c8ac-3042-471b-bfce-47e67225c6c9'
    files_to_copy = [
        'web_live_west_portal_checkpost.png',
        'web_live_wayfinding_gantry_streetlights.png',
        'web_live_sunvalley_lake_waterfront.png',
        'web_live_road4_north_parking_corridor.png',
        'web_live_surroundings_master_campus_overview.png',
        'renders/west_entrance_portal_showcase.png',
        'renders/sunvalley_lake_waterfront_showcase.png'
    ]
    for f in files_to_copy:
        if os.path.exists(f):
            dest = os.path.join(artifact_dir, os.path.basename(f))
            shutil.copy(f, dest)
            print(f"Copied {f} to {dest}")

    # Generate composite comparison
    print("Generating comprehensive visual showcase comparison...")
    img1 = Image.open('web_live_west_portal_checkpost.png').resize((800, 500))
    img2 = Image.open('web_live_wayfinding_gantry_streetlights.png').resize((800, 500))
    img3 = Image.open('web_live_sunvalley_lake_waterfront.png').resize((800, 500))
    img4 = Image.open('web_live_surroundings_master_campus_overview.png').resize((800, 500))

    comp = Image.new('RGB', (1600, 1000))
    comp.paste(img1, (0, 0))
    comp.paste(img2, (800, 0))
    comp.paste(img3, (0, 500))
    comp.paste(img4, (800, 500))
    comp_path = 'gmaps_surroundings_master_quad_showcase.png'
    comp.save(comp_path)
    shutil.copy(comp_path, os.path.join(artifact_dir, comp_path))
    print(f"Composite showcase saved: {comp_path}")

asyncio.run(run_verification())
