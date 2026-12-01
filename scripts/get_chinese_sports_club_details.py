import asyncio
import json
import subprocess
import time
import urllib.request
import urllib.parse
import websockets

def get_chinese_sports_club_details():
    chrome_cmd = [
        'google-chrome',
        '--headless=new',
        '--remote-debugging-port=9229',
        '--no-sandbox',
        '--window-size=1600,1000',
        '--user-data-dir=/tmp/chrome_chinese_club',
        'about:blank'
    ]
    proc = subprocess.Popen(chrome_cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    
    for attempt in range(15):
        time.sleep(1.0)
        try:
            req = urllib.request.urlopen('http://localhost:9229/json')
            tabs = json.loads(req.read().decode('utf-8'))
            if tabs:
                break
        except Exception:
            continue

    async def run():
        try:
            req = urllib.request.urlopen('http://localhost:9229/json')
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

                # Direct search for Chinese Sports Club
                url = "https://www.google.com/maps/search/%E0%A6%9A%E0%A6%BE%E0%A6%87%E0%A6%A8%E0%A6%BF%E0%A6%9C+%E0%A6%B8%E0%A7%8D%E0%A6%AA%E0%A7%8B%E0%A6%B0%E0%A7%8D%E0%A6%9F%E0%A6%B8+%E0%A6%95%E0%A7%8D%E0%A6%B2%E0%A6%BE%E0%A6%AC+Satarkul+Sunvalley"
                await send('Page.navigate', {'url': url})
                await asyncio.sleep(5.0)

                details = await eval_js("""
                (() => {
                    const h1 = document.querySelector('h1')?.innerText || '';
                    const addr = document.querySelector('[data-item-id="address"]')?.innerText || '';
                    const cat = document.querySelector('.fontBodyMedium')?.innerText || '';
                    const plus_code = document.querySelector('[data-item-id="oloc"]')?.innerText || '';
                    const url = window.location.href;
                    return { title: h1, address: addr, category: cat, plus_code: plus_code, url: url };
                })()
                """)
                print("Chinese Sports Club Details:", json.dumps(details, ensure_ascii=False, indent=2))

                # Let's also do directions specifically between Mosque and Chinese Sports Club
                dir_url = f"https://www.google.com/maps/dir/23.7905133,90.4606361/চাইনিজ+স্পোর্টস+ক্লাব+Satarkul"
                await send('Page.navigate', {'url': dir_url})
                await asyncio.sleep(5.0)
                dir_info = await eval_js("""
                (() => {
                    const url = window.location.href;
                    const trip = document.querySelector('.section-directions-trip-description, [data-trip-index="0"]')?.innerText || '';
                    return { url: url, trip: trip };
                })()
                """)
                print("Directions Info:", json.dumps(dir_info, ensure_ascii=False, indent=2))

        finally:
            proc.terminate()
            proc.wait()

    asyncio.run(run())

if __name__ == '__main__':
    get_chinese_sports_club_details()
