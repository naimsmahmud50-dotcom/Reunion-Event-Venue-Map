import asyncio
import json
import subprocess
import time
import urllib.request
import base64
import websockets

def run_mobile_verification():
    chrome_cmd = [
        'google-chrome',
        '--headless=new',
        '--remote-debugging-port=9222',
        '--no-sandbox',
        '--use-gl=angle',
        '--use-angle=swiftshader',
        '--enable-unsafe-swiftshader',
        '--window-size=390,844',
        '--user-data-dir=/tmp/chrome_mobile_verify',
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
                await send('Emulation.setDeviceMetricsOverride', {
                    'width': 390,
                    'height': 844,
                    'deviceScaleFactor': 2,
                    'mobile': True
                })

                async def eval_js(expr):
                    mid = await send('Runtime.evaluate', {'expression': expr, 'returnByValue': True})
                    while True:
                        res = json.loads(await ws.recv())
                        if res.get('id') == mid:
                            return res.get('result', {}).get('result', {}).get('value')

                print("Waiting for venue 3D model to load in mobile view...")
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
                                print(f"Saved: {filename} ({len(data)} bytes)")
                            return

                # 1. Main Mobile Google Maps View
                print("1. Capturing Mobile Google Maps shell overview...")
                await capture('web_live_mobile_google_maps_shell.png')

                # 2. Tap on Mosque to open Bottom Sheet Drawer
                print("2. Opening Google Maps Bottom Sheet for Mosque...")
                await eval_js("window.app.openBottomSheet(ZONES.mosque);")
                await asyncio.sleep(1.0)
                await capture('web_live_mobile_bottom_sheet.png')

                # Close bottom sheet
                await eval_js("document.getElementById('close-sheet-btn').click();")
                await asyncio.sleep(0.5)

                # 3. Tap on "সুবিধাসমূহ" Tab 4 in Mobile Bottom Bar
                print("3. Opening Mobile Services Hub...")
                await eval_js("document.getElementById('tab-services').click();")
                await asyncio.sleep(1.0)
                await capture('web_live_mobile_services_drawer.png')

                print("Mobile Google Maps UI verification completed successfully!")

        finally:
            proc.terminate()
            proc.wait()

    asyncio.run(verify())

if __name__ == '__main__':
    run_mobile_verification()
