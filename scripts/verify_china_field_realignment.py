import asyncio
import json
import subprocess
import time
import urllib.request
import base64
import os
import websockets
from PIL import Image

def run_china_field_verification():
    chrome_cmd = [
        'google-chrome',
        '--headless=new',
        '--remote-debugging-port=9231',
        '--no-sandbox',
        '--use-gl=angle',
        '--use-angle=swiftshader',
        '--enable-unsafe-swiftshader',
        '--window-size=1600,1000',
        '--user-data-dir=/tmp/chrome_cf_south_verify',
        'http://localhost:3000/?v=20'
    ]
    proc = subprocess.Popen(chrome_cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    
    for attempt in range(20):
        time.sleep(1.0)
        try:
            req = urllib.request.urlopen('http://localhost:9231/json')
            tabs = json.loads(req.read().decode('utf-8'))
            if tabs:
                print(f"Chrome debugging port ready on attempt {attempt+1}")
                break
        except Exception:
            continue

    async def verify():
        try:
            req = urllib.request.urlopen('http://localhost:9231/json')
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

                print("Waiting for venue 3D model to load on http://localhost:3000/?v=20...")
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

                # View 1: Complete Master Overview capturing the triangle layout
                print("1. Capturing Venue Master Triangle Overview...")
                await eval_js("window.app.flyCamera(new THREE.Vector3(15, 175, -210), new THREE.Vector3(10, 0, -40), 1200);")
                await asyncio.sleep(2.0)
                await capture('web_live_venue_master_triangle_aligned.png')

                # View 2: Focus on China Field 120m South looking North towards Mosque
                print("2. Capturing China Field South view looking North towards Mosque...")
                await eval_js("window.app.flyCamera(new THREE.Vector3(-20, 48, -175), new THREE.Vector3(-20, 4, -115), 1200);")
                await asyncio.sleep(2.0)
                await capture('web_live_china_field_south_realigned.png')

                # View 3: Open China Field Zone Card to verify 120m distance & coordinates
                print("3. Focusing China Field zone card...")
                await eval_js("window.app.focusZone('chinafield');")
                await asyncio.sleep(2.0)
                await capture('web_live_china_field_card_120m_verified.png')

                # View 4: Side-by-side composite comparison
                print("4. Generating side-by-side composite...")
                gmaps_path = 'real_gmaps_china_field_directions_hd.png'
                view_3d_path = 'web_live_china_field_south_realigned.png'
                
                if os.path.exists(gmaps_path) and os.path.exists(view_3d_path):
                    im_g = Image.open(gmaps_path)
                    im_3 = Image.open(view_3d_path)

                    target_h = 900
                    w_g = int(im_g.width * (target_h / im_g.height))
                    w_3 = int(im_3.width * (target_h / im_3.height))
                    im_g_res = im_g.resize((w_g, target_h), Image.Resampling.LANCZOS)
                    im_3_res = im_3.resize((w_3, target_h), Image.Resampling.LANCZOS)

                    total_w = w_g + w_3
                    comp = Image.new('RGB', (total_w, target_h), (15, 23, 42))
                    comp.paste(im_g_res, (0, 0))
                    comp.paste(im_3_res, (w_g, 0))

                    comp_path = 'gmaps_vs_3d_china_field_south_comparison.png'
                    comp.save(comp_path)
                    print(f"Generated side-by-side composite: {comp_path}")

                    # Copy to artifacts directory
                    brain_dir = '/home/mahmud-hasan/.gemini/antigravity/brain/e308c8ac-3042-471b-bfce-47e67225c6c9'
                    if os.path.isdir(brain_dir):
                        import shutil
                        shutil.copy(comp_path, os.path.join(brain_dir, comp_path))
                        shutil.copy('web_live_venue_master_triangle_aligned.png', os.path.join(brain_dir, 'web_live_venue_master_triangle_aligned.png'))
                        shutil.copy('web_live_china_field_south_realigned.png', os.path.join(brain_dir, 'web_live_china_field_south_realigned.png'))
                        shutil.copy('web_live_china_field_card_120m_verified.png', os.path.join(brain_dir, 'web_live_china_field_card_120m_verified.png'))
                        print("All China Field verification screenshots copied to artifacts directory!")

                print("China Field South realignment verification completed successfully!")

        finally:
            proc.terminate()
            proc.wait()

    asyncio.run(verify())

if __name__ == '__main__':
    run_china_field_verification()
