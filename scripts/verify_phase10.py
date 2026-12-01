import asyncio
import json
import subprocess
import time
import urllib.request
import base64
import websockets
import os

def run_phase10_verification():
    # Chrome flags to ensure WebGL works in Linux headless environment
    chrome_cmd = [
        'google-chrome',
        '--headless=new',
        '--remote-debugging-port=9222',
        '--no-sandbox',
        '--use-gl=angle',
        '--use-angle=swiftshader',
        '--enable-unsafe-swiftshader',
        '--window-size=1440,900',
        '--user-data-dir=/tmp/chrome_phase10_test',
        'http://localhost:3000'
    ]
    
    proc = subprocess.Popen(chrome_cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print("Launched Headless Chrome for Phase 10 verification...")
    time.sleep(3.0)
    
    async def verify():
        console_logs = []
        try:
            req = urllib.request.urlopen('http://localhost:9222/json')
            tabs = json.loads(req.read().decode('utf-8'))
            page_tab = next(t for t in tabs if t.get('type') == 'page')
            ws_url = page_tab['webSocketDebuggerUrl']
            
            async with websockets.connect(ws_url, max_size=20_000_000) as ws:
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

                # Enable events
                await send('Runtime.enable')
                await send('Page.enable')

                async def eval_js(expr):
                    mid = await send('Runtime.evaluate', {'expression': expr, 'returnByValue': True})
                    while True:
                        res = json.loads(await ws.recv())
                        if res.get('id') == mid:
                            return res.get('result', {}).get('result', {}).get('value')

                # Wait for app to be ready and model loaded
                print("Waiting for venue 3D model to load...")
                for _ in range(30):
                    ready = await eval_js("document.getElementById('loading-overlay') ? (document.getElementById('loading-overlay').classList.contains('hidden') || document.getElementById('loading-overlay').style.display === 'none' || window.appReady === true || (window.venueApp && window.venueApp.modelLoaded)) : false")
                    if ready:
                        break
                    # Also check if loading percent reaches 100
                    pct = await eval_js("document.getElementById('loading-pct') ? document.getElementById('loading-pct').innerText : ''")
                    print(f"Loading progress: {pct}")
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
                                print(f"Saved: {filename} ({len(data)} bytes)")
                            return

                # 1. Master live venue shot
                await capture('web_live_phase10_master.png')

                # 2. Open Floorplan Modal
                print("Opening Mosque 5-Level Architectural Floor Cutaway Explorer...")
                await eval_js("document.getElementById('btn-floorplan').click()")
                await asyncio.sleep(0.8)
                await capture('web_live_phase10_floorplan.png')

                # Test floor selector: click Level 2 (প্রধান জামাত হল)
                print("Switching to Level 2 (Main Jamat Hall)...")
                await eval_js("const f2 = document.querySelector('.floor-card[data-level=\"2\"]'); if (f2) f2.click();")
                await asyncio.sleep(0.5)

                # Close floorplan modal
                await eval_js("const closeBtn = document.querySelector('#modal-floorplan .modal-close'); if (closeBtn) closeBtn.click();")
                await asyncio.sleep(0.5)

                # 3. Open Transit Navigator Modal
                print("Opening Real-World Google Maps Transit & Turn-by-Turn Navigator...")
                await eval_js("document.getElementById('btn-transit').click()")
                await asyncio.sleep(0.8)
                await capture('web_live_phase10_transit.png')

                # Close transit modal
                await eval_js("const closeBtn = document.querySelector('#modal-transit .modal-close'); if (closeBtn) closeBtn.click();")
                await asyncio.sleep(0.5)

                # 4. Open Photo Booth Modal
                print("Opening 3D Postcard / Virtual Photo Booth...")
                await eval_js("document.getElementById('btn-selfie').click()")
                await asyncio.sleep(1.0)
                await capture('web_live_phase10_selfie.png')

                # Close photo booth modal
                await eval_js("const closeBtn = document.querySelector('#modal-selfie .modal-close'); if (closeBtn) closeBtn.click();")
                await asyncio.sleep(0.5)

                # 5. Test Wind Toggle
                print("Testing Autumn Kashful Wind toggle...")
                wind_status = await eval_js("const btn = document.getElementById('btn-wind'); btn.click(); btn.getAttribute('data-wind');")
                print(f"Wind intensity state: {wind_status}")

                print("Phase 10 verification completed successfully!")

        finally:
            proc.terminate()
            proc.wait()

    asyncio.run(verify())

if __name__ == '__main__':
    run_phase10_verification()
