import asyncio
import json
import subprocess
import time
import urllib.request
import base64
import os
import websockets

def explore_gmaps():
    chrome_cmd = [
        'google-chrome',
        '--headless=new',
        '--remote-debugging-port=9226',
        '--no-sandbox',
        '--window-size=1600,1000',
        '--user-data-dir=/tmp/chrome_gmaps_explore',
        'about:blank'
    ]
    proc = subprocess.Popen(chrome_cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    
    for attempt in range(15):
        time.sleep(1.0)
        try:
            req = urllib.request.urlopen('http://localhost:9226/json')
            tabs = json.loads(req.read().decode('utf-8'))
            if tabs:
                print(f"Chrome debugging port ready (attempt {attempt+1})")
                break
        except Exception:
            continue

    async def run():
        try:
            req = urllib.request.urlopen('http://localhost:9226/json')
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

                # 1. Map View of Sunvalley Block-C centered on Mosque & Madrasa
                print("1. Loading Google Maps zoomed into Block C Sunvalley...")
                url_map = "https://www.google.com/maps/@23.79065,90.4605,18z?entry=ttu"
                await send('Page.navigate', {'url': url_map})
                await asyncio.sleep(6.0)
                await capture('real_gmaps_block_c_zoom18.png')

                # 2. Wider Map View of Sunvalley (Road network, Central Ave, Gate, Lake)
                print("2. Loading Google Maps wider view (Zoom 17z)...")
                url_wider = "https://www.google.com/maps/@23.7906,90.4610,17z?entry=ttu"
                await send('Page.navigate', {'url': url_wider})
                await asyncio.sleep(5.0)
                await capture('real_gmaps_sunvalley_wider_17z.png')

                # 3. Search for nearby POIs in Google Maps (Mosque, Madrasa, Field, Hospital, Lake, Bazar)
                print("3. Querying POIs around Sunvalley Satarkul...")
                pois = [
                    "As-Sunnah Foundation Masjid Complex",
                    "Madrasatus Sunnah",
                    "China Field Sunvalley",
                    "Sunvalley Central Avenue",
                    "Swadesh Sunvalley Abashon Main Gate"
                ]
                
                results = {}
                for poi in pois:
                    search_url = f"https://www.google.com/maps/search/{urllib.parse.quote(poi)}"
                    await send('Page.navigate', {'url': search_url})
                    await asyncio.sleep(4.5)
                    title = await eval_js("document.querySelector('h1') ? document.querySelector('h1').innerText : ''")
                    address = await eval_js("document.querySelector('[data-item-id=\"address\"]') ? document.querySelector('[data-item-id=\"address\"]').innerText : ''")
                    category = await eval_js("document.querySelector('.fontBodyMedium') ? document.querySelector('.fontBodyMedium').innerText : ''")
                    curr_url = await eval_js("window.location.href")
                    results[poi] = {'title': title, 'address': address, 'category': category, 'url': curr_url}
                    print(f"POI Found: {poi} -> {title} | {address}")

                with open('real_gmaps_survey_data.json', 'w', encoding='utf-8') as f:
                    json.dump(results, f, ensure_ascii=False, indent=2)

                print("Ground survey complete!")

        finally:
            proc.terminate()
            proc.wait()

    asyncio.run(run())

if __name__ == '__main__':
    explore_gmaps()
