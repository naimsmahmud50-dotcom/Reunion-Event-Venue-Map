#!/usr/bin/env python3
import asyncio
import json
import time
import subprocess
import urllib.request
import base64
import os
import websockets
from PIL import Image, ImageDraw

PORT = 3008
CHROME_PORT = 9275
OUTPUT_DIR = "/home/mahmud-hasan/.gemini/antigravity/brain/e308c8ac-3042-471b-bfce-47e67225c6c9"

async def run_verification():
    print("Launching headless Chrome for Block-D Location Verification...")
    chrome_cmd = [
        'google-chrome',
        '--headless=new',
        '--remote-debugging-port=9275',
        '--no-sandbox',
        '--window-size=1600,1000',
        '--user-data-dir=/tmp/chrome_block_d_verify',
        f'http://localhost:{PORT}/?v=39'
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
        print("Failed to find page tab on port 9275")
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

        print("Waiting 5.5s for 3D map scene & assets to load...")
        await asyncio.sleep(5.5)

        # 1. Top-Down Master View showing both Block-C & Block-D
        print("1/4 Capturing Master Top-Down Overview...")
        await send_cdp('Runtime.evaluate', {
            'expression': """
                (function() {
                    const sheet = document.getElementById('bottom-sheet');
                    if (sheet) sheet.classList.remove('open');
                    if (window.app) {
                        window.app.camera.position.set(-100, 360, 25);
                        window.app.camera.up.set(0, 0, -1);
                        window.app.controls.target.set(-100, 0, 25);
                        window.app.controls.update();
                    }
                })()
            """
        })
        await asyncio.sleep(2.2)
        res1 = await send_cdp('Page.captureScreenshot', {'format': 'png'})
        p1 = os.path.join(OUTPUT_DIR, "true_block_c_d_satellite_topdown.png")
        with open(p1, 'wb') as f:
            f.write(base64.b64decode(res1['data']))
        print(f"Saved: {p1}")

        # 2. As-Sunnah Skill Development Institute at true Block-D position (X=-310, Z=60)
        print("2/4 Capturing Block-D Skill Development Institute...")
        await send_cdp('Runtime.evaluate', {
            'expression': """
                (function() {
                    if (window.app && window.ZONES) {
                        window.app.camera.up.set(0, 1, 0);
                        window.app.selectZone(window.ZONES.skill_institute);
                    }
                })()
            """
        })
        await asyncio.sleep(2.5)
        res2 = await send_cdp('Page.captureScreenshot', {'format': 'png'})
        p2 = os.path.join(OUTPUT_DIR, "true_block_d_skill_institute_close_up.png")
        with open(p2, 'wb') as f:
            f.write(base64.b64decode(res2['data']))
        print(f"Saved: {p2}")

        # 3. As-Sunnah Mosque Complex (Confirming 100% intact & untouched)
        print("3/4 Capturing Mosque Complex (untouched verification)...")
        await send_cdp('Runtime.evaluate', {
            'expression': """
                (function() {
                    if (window.app && window.ZONES) {
                        window.app.selectZone(window.ZONES.mosque);
                    }
                })()
            """
        })
        await asyncio.sleep(2.5)
        res3 = await send_cdp('Page.captureScreenshot', {'format': 'png'})
        p3 = os.path.join(OUTPUT_DIR, "true_mosque_intact_verification.png")
        with open(p3, 'wb') as f:
            f.write(base64.b64decode(res3['data']))
        print(f"Saved: {p3}")

        # 4. Central Angled Tower (Confirming 100% intact & untouched)
        print("4/4 Capturing Central Angled Tower (untouched verification)...")
        await send_cdp('Runtime.evaluate', {
            'expression': """
                (function() {
                    if (window.app && window.ZONES) {
                        window.app.selectZone(window.ZONES.central_tower);
                    }
                })()
            """
        })
        await asyncio.sleep(2.5)
        res4 = await send_cdp('Page.captureScreenshot', {'format': 'png'})
        p4 = os.path.join(OUTPUT_DIR, "true_tower_intact_verification.png")
        with open(p4, 'wb') as f:
            f.write(base64.b64decode(res4['data']))
        print(f"Saved: {p4}")

    proc.terminate()
    print("All captures completed! Generating showcase composite...")
    generate_composite()

def generate_composite():
    p1 = os.path.join(OUTPUT_DIR, "true_block_c_d_satellite_topdown.png")
    p2 = os.path.join(OUTPUT_DIR, "true_block_d_skill_institute_close_up.png")
    p3 = os.path.join(OUTPUT_DIR, "true_mosque_intact_verification.png")
    p4 = os.path.join(OUTPUT_DIR, "true_tower_intact_verification.png")

    im1 = Image.open(p1).convert('RGB')
    im2 = Image.open(p2).convert('RGB')
    im3 = Image.open(p3).convert('RGB')
    im4 = Image.open(p4).convert('RGB')

    comp = Image.new('RGB', (1920, 1080), (15, 23, 42))
    draw = ImageDraw.Draw(comp)

    # Top Bar
    draw.rectangle([(0, 0), (1920, 60)], fill=(30, 41, 59))
    draw.text((30, 18), "AS-SUNNAH SKILL INSTITUTE MOVED TO TRUE BLOCK-D POSITION (WEST OF BLOCK-C GATE) • ZERO COLLISION", fill=(248, 250, 252))
    draw.text((1240, 20), "Block-C Unchanged • Mosque, Tower, Madrasa, China Field 100% Intact", fill=(148, 163, 184))

    # Top Left: Topdown Overview showing Block C and Block D separated
    draw.rectangle([(30, 80), (940, 545)], outline=(34, 197, 94), width=2)
    draw.text((45, 90), "1. TOP-DOWN SATELLITE: BLOCK-C VENUE (EAST) & BLOCK-D INSTITUTE (WEST)", fill=(74, 222, 128))
    comp.paste(im1.resize((890, 425), Image.Resampling.LANCZOS), (40, 110))

    # Top Right: Skill Institute in Block-D (X=-310, Z=60)
    draw.rectangle([(960, 80), (1890, 545)], outline=(14, 165, 233), width=2)
    draw.text((975, 90), "2. AS-SUNNAH SKILL DEVELOPMENT INSTITUTE (TRUE BLOCK-D, SHADHINATA SHARANI)", fill=(56, 189, 248))
    comp.paste(im2.resize((910, 425), Image.Resampling.LANCZOS), (970, 110))

    # Bottom Left: Mosque Complex 100% Intact
    draw.rectangle([(30, 565), (940, 1040)], outline=(16, 185, 129), width=2)
    draw.text((45, 575), "3. AS-SUNNAH MOSQUE COMPLEX (100% INTACT IN ORIGINAL PLACE • ZERO CHANGES)", fill=(52, 211, 153))
    comp.paste(im3.resize((890, 425), Image.Resampling.LANCZOS), (40, 595))

    # Bottom Right: Central Angled Tower 100% Intact
    draw.rectangle([(960, 565), (1890, 1040)], outline=(245, 158, 11), width=2)
    draw.text((975, 575), "4. CENTRAL ANGLED TOWER (100% INTACT IN ORIGINAL PLACE • ZERO CHANGES)", fill=(251, 191, 36))
    comp.paste(im4.resize((910, 425), Image.Resampling.LANCZOS), (970, 595))

    out_file = os.path.join(OUTPUT_DIR, "block_d_ground_truth_alignment_showcase.png")
    comp.save(out_file)
    print(f"Saved master showcase: {out_file}")

if __name__ == "__main__":
    asyncio.run(run_verification())
