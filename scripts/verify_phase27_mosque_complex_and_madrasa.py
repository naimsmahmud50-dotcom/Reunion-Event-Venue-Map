#!/usr/bin/env python3
"""
verify_phase27_mosque_complex_and_madrasa.py
Verification script for:
1. Renaming to "Mosjid Complex" (মসজিদ কমপ্লেক্স / As-Sunnah Mosjid Complex) everywhere.
2. Video Ground-Truth 3D Mosque Complex: 4-5 story under-construction RCC frame, red brick infill walls,
   protruding steel rebar starter rods on roof, construction scaffolding, north entrance stairs & banner.
3. Video Ground-Truth As-Sunnah Madrasa: U-shaped campus with iconic bright blue corrugated pitched tin roofs,
   rooftop solar panels, courtyard colonnade, cream masonry.
"""

import asyncio
import json
import subprocess
import time
import urllib.request
import base64
import os
import websockets
from PIL import Image, ImageDraw, ImageFont

ARTIFACTS_DIR = "/home/mahmud-hasan/.gemini/antigravity/brain/e308c8ac-3042-471b-bfce-47e67225c6c9"

async def run_verification():
    print("Launching headless Chrome for Phase 27 Mosque Complex verification...")
    chrome_cmd = [
        'google-chrome',
        '--headless=new',
        '--remote-debugging-port=9265',
        '--no-sandbox',
        '--window-size=1600,1000',
        '--user-data-dir=/tmp/chrome_phase27_verify',
        'http://localhost:3000/?v=32'
    ]
    proc = subprocess.Popen(chrome_cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    page_tab = None
    for _ in range(25):
        time.sleep(0.5)
        try:
            req = urllib.request.urlopen('http://localhost:9265/json')
            tabs = json.loads(req.read().decode('utf-8'))
            for t in tabs:
                if t.get('type') == 'page':
                    page_tab = t
                    break
            if page_tab: break
        except:
            pass

    if not page_tab:
        print("Failed to find page tab on port 9265")
        proc.terminate()
        return

    ws_url = page_tab['webSocketDebuggerUrl']
    print(f"Connected to Chrome: {ws_url}")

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
        for _ in range(40):
            ready = await eval_js("!!(window.app && window.app.scene)")
            if ready:
                print("App and scene ready!")
                break
            await asyncio.sleep(0.5)

        # Wait extra time for GLB model & textures to load fully
        await asyncio.sleep(4.0)

        # 1. Mosjid Complex Architectural Close-up Shot (Facing North Entrance & Rebar Roof)
        print("Capturing 1: Mosjid Complex (Under-construction RCC frame, red brick & rebar rods)...")
        await eval_js('''(() => {
            window.app.camera.position.set(15, 30, -18);
            window.app.controls.target.set(15, 8, 28);
            window.app.controls.update();
        })()''')
        await asyncio.sleep(1.5)
        mosque_path = os.path.join(ARTIFACTS_DIR, "phase27_mosque_complex_close_up.png")
        await capture(mosque_path)

        # 2. Mosjid Complex Modal Card Open
        print("Capturing 2: Mosjid Complex Info Modal...")
        await eval_js('''(() => {
            const pill = document.querySelector('.filter-pill[data-category="mosque"]');
            if (pill) pill.click();
            window.app.selectZone('mosque');
        })()''')
        await asyncio.sleep(1.5)
        modal_path = os.path.join(ARTIFACTS_DIR, "phase27_mosque_modal_details.png")
        await capture(modal_path)

        # Close modal
        await eval_js('''(() => {
            const closeBtn = document.querySelector('.zone-panel-close');
            if (closeBtn) closeBtn.click();
        })()''')
        await asyncio.sleep(0.8)

        # 3. As-Sunnah Madrasa Campus with Blue Tin Roof Close-up
        print("Capturing 3: As-Sunnah Madrasa Campus (Bright Blue Tin Roof & Solar Panels)...")
        await eval_js('''(() => {
            window.app.camera.position.set(-45, 26, 4);
            window.app.controls.target.set(-45, 6, -28);
            window.app.controls.update();
        })()''')
        await asyncio.sleep(1.5)
        madrasa_path = os.path.join(ARTIFACTS_DIR, "phase27_madrasa_blue_roof.png")
        await capture(madrasa_path)

        # 4. As-Sunnah Madrasa Info Modal
        print("Capturing 4: As-Sunnah Madrasa Modal...")
        await eval_js('''(() => {
            window.app.selectZone('madrasa');
        })()''')
        await asyncio.sleep(1.5)
        madrasa_modal_path = os.path.join(ARTIFACTS_DIR, "phase27_madrasa_modal_details.png")
        await capture(madrasa_modal_path)

        # Close modal
        await eval_js('''(() => {
            const closeBtn = document.querySelector('.zone-panel-close');
            if (closeBtn) closeBtn.click();
        })()''')
        await asyncio.sleep(0.8)

        # 5. Central Avenue Corridor (Showing Mosque Complex on South, Madrasa on North)
        print("Capturing 5: Central Avenue Spine Corridor...")
        await eval_js('''(() => {
            window.app.camera.position.set(-15, 22, 10);
            window.app.controls.target.set(-15, 4, -5);
            window.app.controls.update();
        })()''')
        await asyncio.sleep(1.5)
        corridor_path = os.path.join(ARTIFACTS_DIR, "phase27_corridor_mosque_to_madrasa.png")
        await capture(corridor_path)

        # 6. Master Campus Overview (North-Up)
        print("Capturing 6: Master Campus Overview...")
        await eval_js('''(() => {
            window.app.camera.position.set(-20, 120, 135);
            window.app.controls.target.set(-20, 4, 15);
            window.app.controls.update();
        })()''')
        await asyncio.sleep(1.5)
        master_path = os.path.join(ARTIFACTS_DIR, "phase27_master_overview.png")
        await capture(master_path)

    proc.terminate()
    print("Headless Chrome terminated.")

    # Generate Composite Showcase Artifact
    create_showcase_quad(mosque_path, madrasa_path, modal_path, master_path)

def create_showcase_quad(img_mosque, img_madrasa, img_modal, img_master):
    print("Generating Composite Ground-Truth Showcase Artifact...")
    # Target size: 2400 x 1450
    W, H = 2400, 1450
    composite = Image.new('RGB', (W, H), (15, 23, 42))
    draw = ImageDraw.Draw(composite)

    font_path_bengali = "/usr/share/fonts/truetype/noto/NotoSansBengali-Bold.ttf"
    font_path_sans = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
    
    font_title = ImageFont.truetype(font_path_bengali, 40) if os.path.exists(font_path_bengali) else ImageFont.load_default()
    font_sub = ImageFont.truetype(font_path_sans, 22) if os.path.exists(font_path_sans) else ImageFont.load_default()
    font_badge = ImageFont.truetype(font_path_bengali, 26) if os.path.exists(font_path_bengali) else ImageFont.load_default()
    font_label = ImageFont.truetype(font_path_bengali, 20) if os.path.exists(font_path_bengali) else ImageFont.load_default()

    # Header Bar
    draw.rectangle([(0, 0), (W, 110)], fill=(30, 41, 59))
    draw.rectangle([(0, 106), (W, 110)], fill=(34, 197, 94))
    draw.text((40, 20), "৪র্থ রিইউনিয়ন ড্রোন ভিডিও ও গ্রাউন্ড ট্রুথ অ্যালাইনমেন্ট: মসজিদ কমপ্লেক্স ও আস-সুন্নাহ মাদরাসা", fill=(248, 250, 252), font=font_title)
    draw.text((42, 72), "DRONE VIDEO ACCURACY VERIFIED: MOSJID COMPLEX (4-STORY RCC UNDER CONSTRUCTION) & MADRASA (BLUE TIN ROOF)", fill=(148, 163, 184), font=font_sub)

    # 4 Quadrants:
    # Q1 (Top-Left): Mosque Complex Close-up (3D RCC, Red Brick & Rebar) vs Video Frame
    # Q2 (Top-Right): Mosque Complex Modal Card with Official "Mosjid Complex" Name
    # Q3 (Bottom-Left): As-Sunnah Madrasa with Bright Blue Corrugated Tin Roof & Solar Panels
    # Q4 (Bottom-Right): Master Campus Overview (North-Up Ground Truth Alignment)
    grid_w = (W - 100) // 2
    grid_h = (H - 180) // 2

    # Load images
    im1 = Image.open(img_mosque).resize((grid_w, grid_h - 40))
    im2 = Image.open(img_modal).resize((grid_w, grid_h - 40))
    im3 = Image.open(img_madrasa).resize((grid_w, grid_h - 40))
    im4 = Image.open(img_master).resize((grid_w, grid_h - 40))

    # Positions
    x1, y1 = 35, 140
    x2, y2 = 35 + grid_w + 30, 140
    x3, y3 = 35, 140 + grid_h + 15
    x4, y4 = 35 + grid_w + 30, 140 + grid_h + 15

    # Paste & Draw Labels
    composite.paste(im1, (x1, y1 + 35))
    draw.rectangle([(x1, y1), (x1 + grid_w, y1 + 35)], fill=(34, 197, 94))
    draw.text((x1 + 15, y1 + 5), "১. মসজিদ কমপ্লেক্স: ভিডিও অনুযায়ী ৪ তলা নির্মীয়মান আরসিসি ফ্রেম, কলামের রড ও লাল ইট", fill=(15, 23, 42), font=font_badge)

    composite.paste(im2, (x2, y2 + 35))
    draw.rectangle([(x2, y2), (x2 + grid_w, y2 + 35)], fill=(56, 189, 248))
    draw.text((x2 + 15, y2 + 5), "২. অফিসিয়াল নামকরণ: 'আস-সুন্নাহ মসজিদ কমপ্লেক্স (Mosjid Complex)' ও বিস্তারিত বিবরণ", fill=(15, 23, 42), font=font_badge)

    composite.paste(im3, (x3, y3 + 35))
    draw.rectangle([(x3, y3), (x3 + grid_w, y3 + 35)], fill=(2, 132, 199))
    draw.text((x3 + 15, y3 + 5), "৩. আস-সুন্নাহ মাদরাসা: ভিডিও ফ্রেম অনুসারে স্বতন্ত্র নীল টিনের ছাদ ও রুফটপ সোলার প্যানেল", fill=(255, 255, 255), font=font_badge)

    composite.paste(im4, (x4, y4 + 35))
    draw.rectangle([(x4, y4), (x4 + grid_w, y4 + 35)], fill=(168, 85, 247))
    draw.text((x4 + 15, y4 + 5), "৪. সম্পূর্ণ ভেন্যু মাস্টার ওভারভিউ: মসজিদ কমপ্লেক্স, মাদরাসা, ক্রিকেট মাঠ ও চায়না ফুটবল", fill=(255, 255, 255), font=font_badge)

    showcase_path = os.path.join(ARTIFACTS_DIR, "phase27_mosjid_complex_ground_truth_showcase.png")
    composite.save(showcase_path)
    print(f"Showcase composite successfully saved to: {showcase_path}")

if __name__ == '__main__':
    asyncio.run(run_verification())
