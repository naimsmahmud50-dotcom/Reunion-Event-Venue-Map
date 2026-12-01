#!/usr/bin/env python3
"""
verify_phase26_drone_promo_alignment.py
Automated verification for Drone Promo Ground-Truth Alignment:
1. Swadesh Field = Cricket Field (22-yard clay pitch, wickets, crease, boundary rope, scoreboard)
2. China Field = Football Field (regulation pitch markings, 3D goalposts, netting, corner flags)
3. Indoor Games Ground = Attached Sunvalley green-roof sports shed (TT, carrom, chess)
4. Mosque Complex = Main Prayer Place ("নামাজের স্থান" grand banner board & red carpet)
5. Course Hangout Pavilion = Batch Meetup Marquees ("কোর্স ভিত্তিক আড্ডা দেওয়ার স্থান")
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
    print("Launching headless Chrome for Drone Promo alignment verification...")
    chrome_cmd = [
        'google-chrome',
        '--headless=new',
        '--remote-debugging-port=9264',
        '--no-sandbox',
        '--window-size=1600,1000',
        '--user-data-dir=/tmp/chrome_phase26_verify',
        'http://localhost:3000/?v=30'
    ]
    proc = subprocess.Popen(chrome_cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    page_tab = None
    for _ in range(25):
        time.sleep(0.5)
        try:
            req = urllib.request.urlopen('http://localhost:9264/json')
            tabs = json.loads(req.read().decode('utf-8'))
            for t in tabs:
                if t.get('type') == 'page':
                    page_tab = t
                    break
            if page_tab: break
        except:
            pass

    if not page_tab:
        print("Failed to find page tab on port 9264")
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
        for _ in range(40):
            ready = await eval_js("!!(window.app && window.app.scene)")
            if ready:
                print("App and scene ready!")
                break
            await asyncio.sleep(0.5)

        # Wait an extra 3 seconds for GLB model & textures to load fully
        await asyncio.sleep(4.0)

        # 1. Master Overview (North-Up, viewing from South to North)
        print("Capturing 1: Master Overview...")
        await eval_js('''(() => {
            window.app.camera.position.set(-25, 115, 130);
            window.app.controls.target.set(-25, 4, 15);
            window.app.controls.update();
        })()''')
        await asyncio.sleep(1.5)
        overview_path = os.path.join(ARTIFACTS_DIR, "drone_truth_master_overview.png")
        await capture(overview_path)

        # 2. Swadesh Cricket Field Close-up
        print("Capturing 2: Swadesh Cricket Field (22-yard pitch, wickets, crease, boundary)...")
        await eval_js('''(() => {
            window.app.camera.position.set(-125, 36, 12);
            window.app.controls.target.set(-125, 3, -28);
            window.app.controls.update();
        })()''')
        await asyncio.sleep(1.5)
        cricket_path = os.path.join(ARTIFACTS_DIR, "drone_truth_swadesh_cricket.png")
        await capture(cricket_path)

        # 3. China Field Football Turf & Attached Indoor Games Shed
        print("Capturing 3: China Field Football Pitch & Indoor Games Shed...")
        await eval_js('''(() => {
            window.app.camera.position.set(15, 42, 105);
            window.app.controls.target.set(15, 2, 155);
            window.app.controls.update();
        })()''')
        await asyncio.sleep(1.5)
        football_path = os.path.join(ARTIFACTS_DIR, "drone_truth_china_football_indoor.png")
        await capture(football_path)

        # 4. As-Sunnah Mosque Complex & Prayer Place Banner
        print("Capturing 4: As-Sunnah Mosque (নামাজের স্থান & Main Program Venue)...")
        await eval_js('''(() => {
            window.app.camera.position.set(15, 28, -18);
            window.app.controls.target.set(15, 8, 28);
            window.app.controls.update();
        })()''')
        await asyncio.sleep(1.5)
        mosque_path = os.path.join(ARTIFACTS_DIR, "drone_truth_mosque_prayer_place.png")
        await capture(mosque_path)

        # 5. Course / Batch Networking Pavilion (কোর্স ভিত্তিক আড্ডা দেওয়ার স্থান)
        print("Capturing 5: Course/Batch Hangout Pavilion...")
        await eval_js('''(() => {
            window.app.camera.position.set(65, 26, -24);
            window.app.controls.target.set(65, 3, 10);
            window.app.controls.update();
        })()''')
        await asyncio.sleep(1.5)
        hangout_path = os.path.join(ARTIFACTS_DIR, "drone_truth_batch_hangout.png")
        await capture(hangout_path)

        # 6. Cricket Scoreboard Modal
        print("Capturing 6: Cricket Scoreboard Modal...")
        await eval_js('''(() => {
            document.getElementById('btn-cricket')?.click();
        })()''')
        await asyncio.sleep(1.2)
        modal_path = os.path.join(ARTIFACTS_DIR, "drone_truth_cricket_scoreboard_modal.png")
        await capture(modal_path)

        # Audit markers
        audit_info = await eval_js('''(() => {
            return Array.from(document.querySelectorAll('.map-marker-badge')).map(el => el.innerText.trim().replace(/\\n/g, ' '));
        })()''')
        print(f"Live Active Badges ({len(audit_info)}): {json.dumps(audit_info, ensure_ascii=False, indent=2)}")

    proc.terminate()
    print("CDP session ended.")

    # Create showcase quad image
    create_showcase_quad(overview_path, cricket_path, football_path, mosque_path)

def create_showcase_quad(p1, p2, p3, p4):
    out_quad = os.path.join(ARTIFACTS_DIR, "drone_promo_ground_truth_showcase.png")
    canvas_w, canvas_h = 1920, 1080
    bg = Image.new('RGB', (canvas_w, canvas_h), (11, 15, 25))

    quad_w = 930
    quad_h = 500
    margin_x = 20
    margin_y = 25

    coords = [
        (margin_x, margin_y),
        (margin_x + quad_w + 20, margin_y),
        (margin_x, margin_y + quad_h + 20),
        (margin_x + quad_w + 20, margin_y + quad_h + 20)
    ]
    paths = [p1, p2, p3, p4]
    titles = [
        "1. ভেন্যু ওভারভিউ: স্বদেশ ক্রিকেট মাঠ (বামে), মসজিদ ও মাদরাসা (মাঝে), চায়না ফুটবল মাঠ (দক্ষিণে)",
        "2. উন্মুক্ত ক্রিকেট খেলার মাঠ (স্বদেশ): ২২-গজ ক্লে পিচ, উইকেট ও ডিজিটাল স্কোরবোর্ড",
        "3. চায়না ফিল্ড ফুটবল অ্যারেনা (রেগুলেশন পোস্ট, ফেন্স) ও সংলগ্ন ইনডোর গেমস শেড (টিটি, ক্যারম)",
        "4. আস-সুন্নাহ কেন্দ্রীয় মসজিদ: ৪র্থ রিইউনিয়নের প্রধান নামাজের স্থান ও আলোচনা মঞ্চ"
    ]

    draw = ImageDraw.Draw(bg)
    font = None
    for fpath in [
        "/usr/share/fonts/truetype/noto/NotoSansBengali-Bold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
    ]:
        if os.path.exists(fpath):
            try:
                font = ImageFont.truetype(fpath, 18)
                break
            except:
                pass
    if not font:
        font = ImageFont.load_default()

    for i, path in enumerate(paths):
        if os.path.exists(path):
            img = Image.open(path).convert('RGB')
            img = img.resize((quad_w, quad_h), Image.Resampling.LANCZOS)
            bg.paste(img, coords[i])
            # Draw title banner
            cx, cy = coords[i]
            draw.rectangle([cx, cy, cx + quad_w, cy + 32], fill=(15, 23, 42, 220))
            draw.text((cx + 12, cy + 8), titles[i], fill=(248, 250, 252), font=font)

    bg.save(out_quad, quality=95)
    print(f"Created showcase quad: {out_quad}")

if __name__ == '__main__':
    asyncio.run(run_verification())
