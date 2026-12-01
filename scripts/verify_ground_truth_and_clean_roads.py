import asyncio
import json
import subprocess
import time
import urllib.request
import base64
import os
import websockets
from PIL import Image

def run_verification():
    chrome_cmd = [
        'google-chrome',
        '--headless=new',
        '--remote-debugging-port=9225',
        '--no-sandbox',
        '--use-gl=angle',
        '--use-angle=swiftshader',
        '--enable-unsafe-swiftshader',
        '--window-size=1600,1000',
        '--user-data-dir=/tmp/chrome_clean_road_verify',
        'http://localhost:3000/?v=19'
    ]
    proc = subprocess.Popen(chrome_cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    
    for attempt in range(20):
        time.sleep(1.0)
        try:
            req = urllib.request.urlopen('http://localhost:9225/json')
            tabs = json.loads(req.read().decode('utf-8'))
            if tabs:
                print(f"Chrome debugging port ready on attempt {attempt+1}")
                break
        except Exception:
            continue

    async def verify():
        try:
            req = urllib.request.urlopen('http://localhost:9225/json')
            tabs = json.loads(req.read().decode('utf-8'))
            page_tab = next(t for t in tabs if t.get('type') == 'page')
            ws_url = page_tab['webSocketDebuggerUrl']
            
            async with websockets.connect(ws_url, max_size=25_000_000) as ws:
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

                print("Waiting for venue 3D model to load on http://localhost:3000/?v=19...")
                for _ in range(35):
                    ready = await eval_js("window.app && window.app.isLoaded")
                    if ready:
                        print("Three.js app and GLB model fully loaded!")
                        break
                    await asyncio.sleep(0.5)

                await asyncio.sleep(2.0)

                async def capture(filename):
                    mid = await send('Page.captureScreenshot', {'format': 'png'})
                    while True:
                        res = json.loads(await ws.recv())
                        if res.get('id') == mid:
                            if 'result' in res and 'data' in res['result']:
                                data = base64.b64decode(res['result']['data'])
                                with open(filename, 'wb') as f:
                                    f.write(data)
                                print(f"Saved screenshot: {filename} ({len(data)} bytes)")
                            return

                # View 1: Complete Master Overview with realigned campus
                print("1. Capturing Venue Master Overview (realigned layout)...")
                await eval_js("window.app.flyCamera(new THREE.Vector3(25, 120, -130), new THREE.Vector3(20, 0, 10), 1200);")
                await asyncio.sleep(2.0)
                await capture('web_live_master_ground_truth_aligned.png')

                # View 2: Road 3/B Ground Truth Corridor (Mosque & Madrasatus Sunnah adjacent at 33m)
                print("2. Capturing Road 3/B Corridor and clean road surface...")
                await eval_js("window.app.flyCamera(new THREE.Vector3(-44.5, 42, -50), new THREE.Vector3(-44.5, 8, 15), 1200);")
                await asyncio.sleep(2.0)
                await capture('web_live_road3b_madrasa_corridor_clean.png')

                # View 3: Open Madrasatus Sunnah Zone Card to verify 33m distance metadata
                print("3. Focusing Madrasatus Sunnah zone and displaying card...")
                await eval_js("window.app.focusZone('madrasa');")
                await asyncio.sleep(2.0)
                await capture('web_live_madrasa_card_33m_verified.png')

                # View 4: Create Side-by-Side Composite: Google Maps Ground Truth vs Our 3D Map
                print("4. Generating side-by-side verification composite...")
                gmaps_path = 'real_gmaps_directions_mosque_to_madrasa.png'
                view_3d_path = 'web_live_road3b_madrasa_corridor_clean.png'
                
                if os.path.exists(gmaps_path) and os.path.exists(view_3d_path):
                    im_gmaps = Image.open(gmaps_path)
                    im_3d = Image.open(view_3d_path)

                    target_h = 900
                    w_g = int(im_gmaps.width * (target_h / im_gmaps.height))
                    w_3 = int(im_3d.width * (target_h / im_3d.height))
                    im_g_resized = im_gmaps.resize((w_g, target_h), Image.Resampling.LANCZOS)
                    im_3_resized = im_3d.resize((w_3, target_h), Image.Resampling.LANCZOS)

                    total_w = w_g + w_3
                    comp = Image.new('RGB', (total_w, target_h), (15, 23, 42))
                    comp.paste(im_g_resized, (0, 0))
                    comp.paste(im_3_resized, (w_g, 0))

                    comp_path = 'gmaps_vs_3d_realignment_comparison.png'
                    comp.save(comp_path)
                    print(f"Generated side-by-side composite: {comp_path} ({total_w}x{target_h})")

                    # Copy to brain artifact directory
                    brain_dir = '/home/mahmud-hasan/.gemini/antigravity/brain/e308c8ac-3042-471b-bfce-47e67225c6c9'
                    if os.path.isdir(brain_dir):
                        import shutil
                        shutil.copy(comp_path, os.path.join(brain_dir, comp_path))
                        shutil.copy('web_live_road3b_madrasa_corridor_clean.png', os.path.join(brain_dir, 'web_live_road3b_madrasa_corridor_clean.png'))
                        shutil.copy('web_live_master_ground_truth_aligned.png', os.path.join(brain_dir, 'web_live_master_ground_truth_aligned.png'))
                        shutil.copy('web_live_madrasa_card_33m_verified.png', os.path.join(brain_dir, 'web_live_madrasa_card_33m_verified.png'))
                        print("Copied all verification screenshots to artifacts directory!")

                print("Verification process completed successfully!")

        finally:
            proc.terminate()
            proc.wait()

    asyncio.run(verify())

if __name__ == '__main__':
    run_verification()
