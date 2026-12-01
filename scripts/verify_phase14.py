import asyncio
import json
import subprocess
import time
import urllib.request
import base64
import websockets
import os

def run_phase14_verification():
    chrome_cmd = [
        'google-chrome',
        '--headless=new',
        '--remote-debugging-port=9222',
        '--no-sandbox',
        '--use-gl=angle',
        '--use-angle=swiftshader',
        '--enable-unsafe-swiftshader',
        '--window-size=1440,900',
        '--user-data-dir=/tmp/chrome_phase14_test',
        'http://localhost:3000'
    ]
    
    proc = subprocess.Popen(chrome_cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print("Launched Headless Chrome for Phase 14 verification...")
    
    # Wait for chrome debug port to become ready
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
                await capture('web_live_phase14_master.png')

                # 2. Test Cricket Tournament Scoreboard Modal
                print("Testing China Field Cricket Tournament Scoreboard Modal...")
                await eval_js("document.getElementById('btn-cricket').click()")
                await asyncio.sleep(0.8)
                await capture('web_live_phase14_cricket.png')

                # Focus on Cricket Pitch
                print("Focusing camera on Cricket Pitch in China Field...")
                await eval_js("document.getElementById('btn-focus-cricket-pitch').click()")
                await asyncio.sleep(1.6)
                await capture('web_live_phase14_cricket_pitch.png')

                # 3. Test Bengali Voice Audio Guide Modal
                print("Testing Bengali Voice Audio Guide Modal...")
                await eval_js("document.getElementById('btn-audioguide').click()")
                await asyncio.sleep(0.8)
                await capture('web_live_phase14_audioguide.png')

                # Test next stop on Audio Guide
                print("Switching to next Audio Guide stop...")
                await eval_js("document.getElementById('btn-ag-next').click()")
                await asyncio.sleep(1.2)
                await capture('web_live_phase14_audioguide_stop2.png')

                # Close audio guide modal
                await eval_js("const closeBtn = document.querySelector('#modal-audioguide .modal-close'); if (closeBtn) closeBtn.click();")
                await asyncio.sleep(0.5)

                # 4. Test Fireworks Show Particle System
                print("Testing Fireworks Celebration Show...")
                await eval_js("document.getElementById('btn-fireworks').click()")
                await asyncio.sleep(1.2)
                await capture('web_live_phase14_fireworks.png')

                # 5. Test Language Switcher (Bangla <-> English)
                print("Testing Language Switcher...")
                await eval_js("document.getElementById('btn-lang').click()")
                await asyncio.sleep(0.6)
                await capture('web_live_phase14_lang_en.png')

                print("Phase 14 verification completed successfully!")

        finally:
            proc.terminate()
            proc.wait()

    asyncio.run(verify())

if __name__ == '__main__':
    run_phase14_verification()
