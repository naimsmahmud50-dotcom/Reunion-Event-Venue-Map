import asyncio
import json
import subprocess
import time
import urllib.request
import base64
import websockets
import os

def run_phase13_verification():
    chrome_cmd = [
        'google-chrome',
        '--headless=new',
        '--remote-debugging-port=9222',
        '--no-sandbox',
        '--use-gl=angle',
        '--use-angle=swiftshader',
        '--enable-unsafe-swiftshader',
        '--window-size=1440,900',
        '--user-data-dir=/tmp/chrome_phase13_test',
        'http://localhost:3000'
    ]
    
    proc = subprocess.Popen(chrome_cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print("Launched Headless Chrome for Phase 13 verification...")
    time.sleep(3.0)
    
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

                print("Waiting for venue 3D model to load...")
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

                # 1. Master live venue shot
                await capture('web_live_phase13_master.png')

                # 2. Test Dining Token Modal
                print("Testing Dining Token & Food Court Queue Tracker...")
                await eval_js("document.getElementById('btn-dining').click()")
                await asyncio.sleep(0.8)
                await capture('web_live_phase13_dining.png')

                # Focus on Dining Marquee
                print("Focusing camera on Dining Marquee...")
                await eval_js("document.getElementById('btn-focus-dining').click()")
                await asyncio.sleep(1.4)
                await capture('web_live_phase13_dining_focused.png')

                # 3. Test Weather HUD Modal
                print("Testing Sunvalley Weather & Solar Track HUD...")
                await eval_js("document.getElementById('btn-weather').click()")
                await asyncio.sleep(0.8)
                await capture('web_live_phase13_weather.png')

                # Close weather modal
                await eval_js("const closeBtn = document.querySelector('#modal-weather .modal-close'); if (closeBtn) closeBtn.click();")
                await asyncio.sleep(0.5)

                # 4. Test Lost & Found Modal
                print("Testing Lost & Found Notice Board...")
                await eval_js("document.getElementById('btn-lostfound').click()")
                await asyncio.sleep(0.8)
                await capture('web_live_phase13_lostfound.png')

                # Submit a test lost item
                print("Submitting test lost item notice...")
                await eval_js("""
                  document.getElementById('lf-title').value = 'আইফোন ১৫ প্রো ম্যাক্স (টাইটানিয়াম গ্রে)';
                  document.getElementById('lf-contact').value = '০১৭০০-১১২২৩৩';
                  const evt = new Event('submit', { bubbles: true, cancelable: true });
                  document.getElementById('lostfound-form').dispatchEvent(evt);
                """)
                await asyncio.sleep(0.5)

                # Close lostfound modal
                await eval_js("const closeBtn = document.querySelector('#modal-lostfound .modal-close'); if (closeBtn) closeBtn.click();")
                await asyncio.sleep(0.5)

                # 5. Test 3D Hyper-Lapse Tour
                print("Testing 3D Hyper-Lapse Tour...")
                await eval_js("document.getElementById('btn-hyperlapse').click()")
                await asyncio.sleep(1.8)
                await capture('web_live_phase13_hyperlapse.png')

                print("Phase 13 verification completed successfully!")

        finally:
            proc.terminate()
            proc.wait()

    asyncio.run(verify())

if __name__ == '__main__':
    run_phase13_verification()
