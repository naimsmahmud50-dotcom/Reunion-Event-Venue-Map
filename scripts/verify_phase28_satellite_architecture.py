#!/usr/bin/env python3
"""
verify_phase28_satellite_architecture.py
Verification script for Phase 28:
1. Full Real-World Satellite Architecture Integration (Google Maps Ground Truth):
   - Central Angled High-Rise Tower (৭-তলা অ্যাঙ্গেলড বহুতল টাওয়ার - rot=-28°)
   - GOLPHAGRIHO Pavilion (গল্ফগৃহ)
   - Prime Tower Residential Construction (প্রাইম টাওয়ার)
   - As-Sunnah Central Commercial Kitchen & Catering (আস-সুন্নাহ কিচেন)
   - Rehana Pravin Plot (রেহানা পারভীন প্লট)
   - South Avenue Road Grid & West Connector Sector Road
2. Verification of 2D Minimap rendering of all roads and landmarks.
3. Verification of interactive 3D CSS2D badges and modals.
4. Composite side-by-side visual comparison with the user's uploaded satellite screenshot.
"""

import asyncio
import json
import time
import subprocess
import urllib.request
import base64
import os
import websockets
from PIL import Image, ImageDraw, ImageFont

ARTIFACTS_DIR = "/home/mahmud-hasan/.gemini/antigravity/brain/e308c8ac-3042-471b-bfce-47e67225c6c9"

async def run_verification():
    print("Launching headless Chrome for Phase 28 Satellite Architecture verification...")
    chrome_cmd = [
        'google-chrome',
        '--headless=new',
        '--remote-debugging-port=9270',
        '--no-sandbox',
        '--window-size=1600,1000',
        '--user-data-dir=/tmp/chrome_phase28_verify',
        'http://localhost:3008/?v=35'
    ]
    proc = subprocess.Popen(chrome_cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    page_tab = None
    for _ in range(30):
        time.sleep(0.5)
        try:
            req = urllib.request.urlopen('http://localhost:9270/json')
            tabs = json.loads(req.read().decode('utf-8'))
            for t in tabs:
                if t.get('type') == 'page':
                    page_tab = t
                    break
            if page_tab: break
        except:
            pass

    if not page_tab:
        print("Failed to find page tab on port 9270")
        proc.terminate()
        return

    ws_url = page_tab['webSocketDebuggerUrl']
    print(f"Connected to Chrome: {ws_url}")

    async with websockets.connect(ws_url, max_size=30_000_000) as ws:
        msg_id = 1

        async def send_cdp(method, params=None):
            nonlocal msg_id
            payload = {'id': msg_id, 'method': method}
            if params: payload['params'] = params
            msg_id += 1
            await ws.send(json.dumps(payload))
            while True:
                resp = json.loads(await ws.recv())
                if resp.get('id') == payload['id']:
                    return resp.get('result', {})

        await send_cdp('Runtime.enable')
        await send_cdp('DOM.enable')
        await send_cdp('Page.enable')

        print("Waiting 5.0s for Three.js, 4.7MB GLB Model, and CSS2D Badges to load...")
        await asyncio.sleep(5.0)

        # 1. Master Overview Screenshot
        print("Capturing 1/6: Master Venue Overview...")
        res1 = await send_cdp('Page.captureScreenshot', {'format': 'png'})
        img_bytes1 = base64.b64decode(res1['data'])
        p1 = os.path.join(ARTIFACTS_DIR, "phase28_master_overview.png")
        with open(p1, 'wb') as f: f.write(img_bytes1)
        print(f"Saved: {p1}")

        # 2. Focus on Central Angled Tower, Golphagriho & Prime Tower
        print("Capturing 2/6: Central Angled Tower & Middle Tier...")
        await send_cdp('Runtime.evaluate', {
            'expression': """
                (function() {
                    if (window.venueApp && window.venueApp.flyCamera) {
                        window.venueApp.flyCamera(
                            new THREE.Vector3(-45, 48, 120),
                            new THREE.Vector3(-40, 12, 58),
                            800
                        );
                    }
                })()
            """
        })
        await asyncio.sleep(1.8)
        res2 = await send_cdp('Page.captureScreenshot', {'format': 'png'})
        p2 = os.path.join(ARTIFACTS_DIR, "phase28_central_tower_and_middle_tier.png")
        with open(p2, 'wb') as f: f.write(base64.b64decode(res2['data']))
        print(f"Saved: {p2}")

        # 3. Focus on As-Sunnah Kitchen & South Avenue
        print("Capturing 3/6: As-Sunnah Kitchen & South Avenue...")
        await send_cdp('Runtime.evaluate', {
            'expression': """
                (function() {
                    if (window.venueApp && window.venueApp.flyCamera) {
                        window.venueApp.flyCamera(
                            new THREE.Vector3(-55, 38, 205),
                            new THREE.Vector3(-55, 6, 155),
                            800
                        );
                    }
                })()
            """
        })
        await asyncio.sleep(1.8)
        res3 = await send_cdp('Page.captureScreenshot', {'format': 'png'})
        p3 = os.path.join(ARTIFACTS_DIR, "phase28_as_sunnah_kitchen_close_up.png")
        with open(p3, 'wb') as f: f.write(base64.b64decode(res3['data']))
        print(f"Saved: {p3}")

        # 4. Top-Down Satellite Nadir Perspective (matching the user's satellite photo)
        print("Capturing 4/6: Top-Down Satellite Nadir Perspective...")
        await send_cdp('Runtime.evaluate', {
            'expression': """
                (function() {
                    if (window.venueApp && window.venueApp.flyCamera) {
                        window.venueApp.flyCamera(
                            new THREE.Vector3(-25, 230, 48),
                            new THREE.Vector3(-25, 0, 48),
                            800
                        );
                    }
                })()
            """
        })
        await asyncio.sleep(1.8)
        res4 = await send_cdp('Page.captureScreenshot', {'format': 'png'})
        p4 = os.path.join(ARTIFACTS_DIR, "phase28_topdown_satellite_perspective.png")
        with open(p4, 'wb') as f: f.write(base64.b64decode(res4['data']))
        print(f"Saved: {p4}")

        # 5. Click on Central Tower Filter Pill & Inspect Modal
        print("Capturing 5/6: Central Tower Details Modal...")
        await send_cdp('Runtime.evaluate', {
            'expression': """
                (function() {
                    const btn = document.querySelector('.filter-pill[data-category="tower"]');
                    if (btn) btn.click();
                })()
            """
        })
        await asyncio.sleep(1.8)
        res5 = await send_cdp('Page.captureScreenshot', {'format': 'png'})
        p5 = os.path.join(ARTIFACTS_DIR, "phase28_central_tower_modal_details.png")
        with open(p5, 'wb') as f: f.write(base64.b64decode(res5['data']))
        print(f"Saved: {p5}")

        # 6. Click on Kitchen Filter Pill & Inspect Modal
        print("Capturing 6/6: As-Sunnah Kitchen Details Modal...")
        await send_cdp('Runtime.evaluate', {
            'expression': """
                (function() {
                    const btn = document.querySelector('.filter-pill[data-category="kitchen"]');
                    if (btn) btn.click();
                })()
            """
        })
        await asyncio.sleep(1.8)
        res6 = await send_cdp('Page.captureScreenshot', {'format': 'png'})
        p6 = os.path.join(ARTIFACTS_DIR, "phase28_kitchen_modal_details.png")
        with open(p6, 'wb') as f: f.write(base64.b64decode(res6['data']))
        print(f"Saved: {p6}")

    proc.terminate()
    print("\nHeadless Chrome testing complete!")

    # 7. Generate Master Ground-Truth Composite Visual Comparison
    print("\nGenerating Master Ground-Truth Composite Comparison...")
    user_img_path = "/home/mahmud-hasan/.gemini/antigravity/brain/e308c8ac-3042-471b-bfce-47e67225c6c9/.user_uploaded/media_1794184592226_a804abfd.jpg"
    blender_topdown_path = "renders/satellite_ground_truth_topdown_alignment.png"
    threejs_overview_path = os.path.join(ARTIFACTS_DIR, "phase28_master_overview.png")
    central_tower_shot_path = os.path.join(ARTIFACTS_DIR, "phase28_central_tower_and_middle_tier.png")
    kitchen_shot_path = os.path.join(ARTIFACTS_DIR, "phase28_as_sunnah_kitchen_close_up.png")

    target_w, target_h = 1920, 1080
    composite = Image.new("RGB", (target_w, target_h), (15, 23, 42)) # Slate 900 background
    draw = ImageDraw.Draw(composite)

    # Header Bar
    draw.rectangle([(0, 0), (target_w, 75)], fill=(30, 41, 59))
    draw.text((30, 16), "SUNVALLEY GRAND REUNION 2026 - PHASE 28 FULL ARCHITECTURAL SATELLITE GROUND TRUTH", fill=(248, 250, 252))
    draw.text((30, 44), "Real Google Maps Satellite Image vs. 1:1 Metric 3D Digital Twin & WebGL Production App", fill=(148, 163, 184))

    # Panel 1: User's Uploaded Google Maps Satellite Ground Truth (Top Left)
    if os.path.exists(user_img_path):
        u_img = Image.open(user_img_path).resize((930, 465))
        composite.paste(u_img, (20, 95))
        draw.rectangle([(20, 95), (950, 560)], outline=(56, 189, 248), width=3)
        draw.rectangle([(25, 100), (450, 135)], fill=(15, 23, 42, 220))
        draw.text((35, 108), "📷 REAL GOOGLE MAPS SATELLITE (USER REFERENCE)", fill=(56, 189, 248))

    # Panel 2: 1:1 Metric 3D Blender Satellite Nadir Orthographic Render (Top Right)
    if os.path.exists(blender_topdown_path):
        b_img = Image.open(blender_topdown_path).resize((930, 465))
        composite.paste(b_img, (970, 95))
        draw.rectangle([(970, 95), (1900, 560)], outline=(34, 197, 94), width=3)
        draw.rectangle([(975, 100), (1450, 135)], fill=(15, 23, 42, 220))
        draw.text((985, 108), "📐 1:1 METRIC 3D DIGITAL TWIN (TOP-DOWN NADIR)", fill=(34, 197, 94))

    # Bottom Row: 3 Highlight Panels (Width: 610 each)
    bw, bh = 610, 465
    by = 580

    # Panel 3: Live Three.js WebGL Interactive Master Overview (Bottom Left)
    if os.path.exists(threejs_overview_path):
        w_img = Image.open(threejs_overview_path).resize((bw, bh))
        composite.paste(w_img, (20, by))
        draw.rectangle([(20, by), (20 + bw, by + bh)], outline=(245, 158, 11), width=2)
        draw.rectangle([(25, by + 5), (420, by + 35)], fill=(15, 23, 42, 220))
        draw.text((35, by + 12), "🌐 THREE.JS WEBGL APP MASTER VIEW", fill=(245, 158, 11))

    # Panel 4: Central Angled Tower, Golphagriho & Prime Tower (Bottom Middle)
    if os.path.exists(central_tower_shot_path):
        ct_img = Image.open(central_tower_shot_path).resize((bw, bh))
        composite.paste(ct_img, (655, by))
        draw.rectangle([(655, by), (655 + bw, by + bh)], outline=(168, 85, 247), width=2)
        draw.rectangle([(660, by + 5), (1150, by + 35)], fill=(15, 23, 42, 220))
        draw.text((670, by + 12), "🏢 CENTRAL ANGLED TOWER & GOLPHAGRIHO", fill=(168, 85, 247))

    # Panel 5: As-Sunnah Kitchen, South Avenue & Chinese Sports Club (Bottom Right)
    if os.path.exists(kitchen_shot_path):
        kt_img = Image.open(kitchen_shot_path).resize((bw, bh))
        composite.paste(kt_img, (1290, by))
        draw.rectangle([(1290, by), (1290 + bw, by + bh)], outline=(236, 72, 153), width=2)
        draw.rectangle([(1295, by + 5), (1800, by + 35)], fill=(15, 23, 42, 220))
        draw.text((1305, by + 12), "🍳 AS-SUNNAH KITCHEN & SOUTH AVENUE", fill=(236, 72, 153))

    comp_out = os.path.join(ARTIFACTS_DIR, "phase28_satellite_ground_truth_showcase.png")
    composite.save(comp_out, quality=95)
    print(f"Master Showcase Composite saved: {comp_out}")

if __name__ == '__main__':
    asyncio.run(run_verification())
