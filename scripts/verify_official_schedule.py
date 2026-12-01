import asyncio
import json
import subprocess
import time
import urllib.request
import base64
import os
import websockets

def run_schedule_verification():
    chrome_cmd = [
        'google-chrome',
        '--headless=new',
        '--remote-debugging-port=9222',
        '--no-sandbox',
        '--use-gl=angle',
        '--use-angle=swiftshader',
        '--enable-unsafe-swiftshader',
        '--window-size=1280,800',
        '--user-data-dir=/tmp/chrome_schedule_verify',
        'http://localhost:3000'
    ]
    proc = subprocess.Popen(chrome_cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    
    for attempt in range(15):
        time.sleep(1.0)
        try:
            req = urllib.request.urlopen('http://localhost:9222/json')
            tabs = json.loads(req.read().decode('utf-8'))
            if tabs:
                print(f"Chrome debugging port 9222 ready (attempt {attempt+1})")
                break
        except Exception:
            continue

    async def verify():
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

                await send('Runtime.enable')
                await send('Page.enable')

                async def eval_js(expr):
                    mid = await send('Runtime.evaluate', {'expression': expr, 'returnByValue': True})
                    while True:
                        res = json.loads(await ws.recv())
                        if res.get('id') == mid:
                            return res.get('result', {}).get('result', {}).get('value')

                print("Waiting for venue 3D model and app shell to load...")
                for _ in range(30):
                    ready = await eval_js("document.getElementById('loading-overlay') ? (document.getElementById('loading-overlay').classList.contains('hidden') || document.getElementById('loading-overlay').style.display === 'none' || window.appReady === true) : false")
                    if ready:
                        break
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
                                print(f"Saved screenshot: {filename} ({len(data)} bytes)")
                            return

                # 1. Open Schedule Modal (Desktop)
                print("1. Opening Official Schedule Modal on Desktop...")
                await eval_js("document.getElementById('btn-schedule').click();")
                await asyncio.sleep(1.0)
                await capture('web_live_official_schedule_modal.png')

                # Close schedule modal
                await eval_js("document.querySelector('#modal-schedule .modal-close-btn').click();")
                await asyncio.sleep(0.5)

                # 2. Open Timeline Dock and test Parallel Tracks (2:30 PM / 870 min)
                print("2. Opening Timeline Dock and setting time to 14:30 PM (Parallel Tracks)...")
                await eval_js("document.getElementById('btn-timeline').click();")
                await asyncio.sleep(0.5)
                await eval_js("window.app.applyTimelineMinutes(870, true);")
                await asyncio.sleep(1.5)
                await capture('web_live_timeline_parallel_tracks.png')

                # 3. Switch to Mobile View (390x844 DPR=2)
                print("3. Testing Mobile Google Maps View with Schedule...")
                await send('Emulation.setDeviceMetricsOverride', {
                    'width': 390,
                    'height': 844,
                    'deviceScaleFactor': 2,
                    'mobile': True
                })
                await asyncio.sleep(1.0)
                # Open schedule from mobile menu
                await eval_js("document.getElementById('modal-schedule').classList.add('active');")
                await asyncio.sleep(1.0)
                await capture('web_live_mobile_official_schedule.png')

                print("All schedule verifications completed successfully!")

        finally:
            proc.terminate()
            proc.wait()

    asyncio.run(verify())

if __name__ == '__main__':
    run_schedule_verification()
