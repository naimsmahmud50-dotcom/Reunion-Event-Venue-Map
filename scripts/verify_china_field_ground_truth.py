import asyncio
import json
import subprocess
import time
import urllib.request
import urllib.parse
import base64
import os
import math
import websockets

def verify_china_field():
    chrome_cmd = [
        'google-chrome',
        '--headless=new',
        '--remote-debugging-port=9228',
        '--no-sandbox',
        '--window-size=1600,1000',
        '--user-data-dir=/tmp/chrome_china_field_verify',
        'about:blank'
    ]
    proc = subprocess.Popen(chrome_cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    
    for attempt in range(15):
        time.sleep(1.0)
        try:
            req = urllib.request.urlopen('http://localhost:9228/json')
            tabs = json.loads(req.read().decode('utf-8'))
            if tabs:
                print(f"Chrome debugging port ready (attempt {attempt+1})")
                break
        except Exception:
            continue

    async def run():
        try:
            req = urllib.request.urlopen('http://localhost:9228/json')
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

                # Search variants for China Field in Sunvalley / Satarkul
                searches = [
                    "China Field Sunvalley",
                    "China Math Sunvalley",
                    "Chinese Sports Club Dhaka Sunvalley",
                    "China Field Satarkul",
                    "সানভ্যালি চায়না মাঠ"
                ]

                results = {}
                for s in searches:
                    url = f"https://www.google.com/maps/search/{urllib.parse.quote(s)}"
                    print(f"\n--- Searching: {s} ---")
                    await send('Page.navigate', {'url': url})
                    await asyncio.sleep(5.0)
                    curr_url = await eval_js("window.location.href")
                    title = await eval_js("document.querySelector('h1')?.innerText || document.querySelector('.qBF1Pd')?.innerText || ''")
                    address = await eval_js("document.querySelector('[data-item-id=\"address\"]')?.innerText || ''")
                    print(f"Resolved URL: {curr_url}")
                    print(f"Title: {title}")
                    print(f"Address: {address}")
                    results[s] = {'url': curr_url, 'title': title, 'address': address}

                # Directions from As-Sunnah Mosque to China Field
                print("\n--- Getting Directions: As-Sunnah Mosque to China Field ---")
                dir_url = "https://www.google.com/maps/dir/As-Sunnah+Foundation+Masjid+Complex,+Sunvalley+Abashon,+Dhaka/China+Field,+Sunvalley+Abashon,+Dhaka"
                await send('Page.navigate', {'url': dir_url})
                await asyncio.sleep(6.0)
                curr_dir_url = await eval_js("window.location.href")
                trip_text = await eval_js("document.querySelector('.section-directions-trip-description, [data-trip-index=\"0\"], #section-directions-trip-0')?.innerText || document.body.innerText")
                print(f"Directions URL: {curr_dir_url}")
                await capture('real_gmaps_directions_mosque_to_china_field.png')

                # Also search "Sports Ground Sunvalley" / Satellite view around 23.7905, 90.4606
                print("\n--- Capturing Satellite View around As-Sunnah Complex ---")
                sat_url = "https://www.google.com/maps/@23.7905133,90.4606361,500m/data=!3m1!1e3?entry=ttu"
                await send('Page.navigate', {'url': sat_url})
                await asyncio.sleep(6.0)
                await capture('real_gmaps_satellite_view_complex.png')

                with open('china_field_search_results.json', 'w', encoding='utf-8') as f:
                    json.dump({'searches': results, 'directions_url': curr_dir_url, 'trip_text_snippet': trip_text[:1000]}, f, ensure_ascii=False, indent=2)

        finally:
            proc.terminate()
            proc.wait()

    asyncio.run(run())

if __name__ == '__main__':
    verify_china_field()
