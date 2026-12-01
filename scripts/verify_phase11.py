import asyncio
import json
import subprocess
import time
import urllib.request
import base64
import websockets
import os

def run_phase11_verification():
    chrome_cmd = [
        'google-chrome',
        '--headless=new',
        '--remote-debugging-port=9222',
        '--no-sandbox',
        '--use-gl=angle',
        '--use-angle=swiftshader',
        '--enable-unsafe-swiftshader',
        '--window-size=1440,900',
        '--user-data-dir=/tmp/chrome_phase11_test',
        'http://localhost:3000'
    ]
    
    proc = subprocess.Popen(chrome_cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print("Launched Headless Chrome for Phase 11 verification...")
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
                await capture('web_live_phase11_master.png')

                # 2. Test Timeline Dock
                print("Testing Timeline Simulator & Time Travel Dock...")
                await eval_js("document.getElementById('btn-timeline').click()")
                await asyncio.sleep(0.6)
                # Click milestone 11:00 AM (Cricket Tournament at China Field)
                await eval_js("const m = document.querySelector('.milestone-chip[data-time=\"660\"]'); if (m) m.click();")
                await asyncio.sleep(1.0)
                await capture('web_live_phase11_timeline.png')

                # Close timeline dock
                await eval_js("document.getElementById('btn-timeline-close').click()")
                await asyncio.sleep(0.5)

                # 3. Test Proximity Friends Radar
                print("Testing Proximity Friends Radar modal...")
                await eval_js("document.getElementById('btn-friends').click()")
                await asyncio.sleep(0.8)
                await capture('web_live_phase11_friends.png')

                # Click locate friend (Imran Ahmed at Kashful Deck)
                print("Focusing camera on friend in Kashful Deck...")
                await eval_js("const btn = document.querySelector('.btn-locate-friend[data-id=\"1\"]'); if (btn) btn.click();")
                await asyncio.sleep(1.2)
                await capture('web_live_phase11_friend_focus.png')

                # 4. Test Memory Guestbook
                print("Testing Digital Memory Tree & Guestbook Wall...")
                await eval_js("document.getElementById('btn-guestbook').click()")
                await asyncio.sleep(0.8)
                await capture('web_live_phase11_guestbook.png')

                # Submit a memory
                print("Submitting test memory to 3D guestbook...")
                await eval_js("""
                  document.getElementById('gb-name').value = 'ইমতিয়াজ আহমেদ';
                  document.getElementById('gb-batch').value = "Batch '08";
                  document.getElementById('gb-message').value = 'বন্ধুরা সবাই একসাথে সানভ্যালিতে! অসাধারণ মুহূর্ত!';
                  const evt = new Event('submit', { bubbles: true, cancelable: true });
                  document.getElementById('guestbook-form').dispatchEvent(evt);
                """)
                await asyncio.sleep(0.5)

                # Fly to 3D Memory Stars
                print("Flying camera to 3D Memory Stars...")
                await eval_js("document.getElementById('btn-view-memory-stars').click()")
                await asyncio.sleep(1.5)
                await capture('web_live_phase11_stars.png')

                print("Phase 11 verification completed successfully!")

        finally:
            proc.terminate()
            proc.wait()

    asyncio.run(verify())

if __name__ == '__main__':
    run_phase11_verification()
