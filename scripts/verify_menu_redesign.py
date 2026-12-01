import asyncio
import json
import subprocess
import time
import urllib.request
import base64
import os
import websockets

def verify_menu():
    port = 9320
    user_data = f"/tmp/chrome_menu_{int(time.time())}"
    chrome_cmd = [
        'google-chrome',
        '--headless=new',
        f'--remote-debugging-port={port}',
        '--no-sandbox',
        '--use-gl=angle',
        '--use-angle=swiftshader',
        '--enable-unsafe-swiftshader',
        '--window-size=1600,1000',
        f'--user-data-dir={user_data}',
        'http://localhost:3008/?v=49'
    ]
    proc = subprocess.Popen(chrome_cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    
    for attempt in range(30):
        time.sleep(0.8)
        try:
            req = urllib.request.urlopen(f'http://localhost:{port}/json')
            tabs = json.loads(req.read().decode('utf-8'))
            if tabs:
                break
        except Exception:
            continue
            
    async def run_cdp():
        try:
            req = urllib.request.urlopen(f'http://localhost:{port}/json')
            tabs = json.loads(req.read().decode('utf-8'))
            page_tab = next(t for t in tabs if t.get('type') == 'page')
            ws_url = page_tab['webSocketDebuggerUrl']
            
            async with websockets.connect(ws_url, max_size=30_000_000) as ws:
                msg_id = 1
                async def send(method, params=None):
                    nonlocal msg_id
                    mid = msg_id
                    msg_id += 1
                    payload = {'id': mid, 'method': method}
                    if params: payload['params'] = params
                    await ws.send(json.dumps(payload))
                    return mid

                await send('Runtime.enable')
                await send('Page.enable')

                async def eval_js(expr):
                    mid = await send('Runtime.evaluate', {'expression': expr, 'returnByValue': True})
                    while True:
                        resp = json.loads(await ws.recv())
                        if resp.get('id') == mid:
                            return resp.get('result', {}).get('result', {}).get('value')

                async def capture_screenshot(filename, clip=None):
                    params = {'format': 'png'}
                    if clip:
                        params['clip'] = clip
                    mid = await send('Page.captureScreenshot', params)
                    while True:
                        resp = json.loads(await ws.recv())
                        if resp.get('id') == mid:
                            data = base64.b64decode(resp['result']['data'])
                            art_path = os.path.join('/home/mahmud-hasan/.gemini/antigravity/brain/e308c8ac-3042-471b-bfce-47e67225c6c9', filename)
                            with open(art_path, 'wb') as f:
                                f.write(data)
                            print(f"Saved: {filename} ({len(data)} bytes)")
                            return art_path

                print("Waiting for model and app to load...")
                for attempt in range(50):
                    ready = await eval_js("Boolean(window.app && window.app.modelLoaded)")
                    if ready:
                        print("3D Model and App loaded successfully!")
                        break
                    await asyncio.sleep(0.5)

                # Close bottom sheet
                await eval_js("document.getElementById('bottom-sheet')?.classList.remove('open')")
                await asyncio.sleep(1.0)

                # 1. Capture Full Overview with Side Dock (Compact) and Top Floating Glass Drone View
                print("1. Capturing compact side dock and floating top drone button...")
                await capture_screenshot('redesigned_ui_overview_compact.png')

                # 2. Capture Top Floating Glass Drone Button Closeup
                print("2. Capturing closeup of floating glass drone button...")
                await capture_screenshot('floating_glass_drone_button_closeup.png', clip={
                    'x': 500, 'y': 0, 'width': 600, 'height': 120, 'scale': 1.0
                })

                # 3. Expand the side menu drawer by clicking the toggle button
                print("3. Toggling side menu drawer open...")
                await eval_js("document.getElementById('btn-toggle-side-menu')?.click()")
                await asyncio.sleep(0.8)
                await capture_screenshot('redesigned_ui_drawer_expanded.png')

                # 4. Capture closeup of the expanded side dock drawer
                print("4. Capturing closeup of the expanded side menu...")
                await capture_screenshot('side_menu_dock_drawer_closeup.png', clip={
                    'x': 0, 'y': 0, 'width': 450, 'height': 850, 'scale': 1.0
                })

                print("All verification screenshots captured successfully!")

        finally:
            proc.terminate()

    asyncio.run(run_cdp())

if __name__ == '__main__':
    verify_menu()
