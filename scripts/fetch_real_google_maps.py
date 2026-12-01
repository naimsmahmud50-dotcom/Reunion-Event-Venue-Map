import asyncio
import json
import subprocess
import time
import urllib.request
import urllib.parse
import base64
import os
import websockets

def fetch_google_maps_ground_truth():
    # Start Chrome with remote debugging
    chrome_cmd = [
        'google-chrome',
        '--headless=new',
        '--remote-debugging-port=9224',
        '--no-sandbox',
        '--window-size=1280,900',
        '--user-data-dir=/tmp/chrome_gmaps_fetch',
        'about:blank'
    ]
    proc = subprocess.Popen(chrome_cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    
    for attempt in range(15):
        time.sleep(1.0)
        try:
            req = urllib.request.urlopen('http://localhost:9224/json')
            tabs = json.loads(req.read().decode('utf-8'))
            if tabs:
                print(f"Chrome debugging port ready (attempt {attempt+1})")
                break
        except Exception:
            continue

    async def run():
        try:
            req = urllib.request.urlopen('http://localhost:9224/json')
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

                async def wait_nav():
                    # Wait for navigation
                    await asyncio.sleep(4.0)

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

                # 1. Search As-Sunnah Mosque on Google Maps
                print("1. Searching Google Maps for As-Sunnah Foundation Mosque Complex...")
                url_mosque = "https://www.google.com/maps/search/As-Sunnah+Foundation+Masjid+Complex+Sunvalley+Satarkul"
                await send('Page.navigate', {'url': url_mosque})
                await wait_nav()
                current_url_mosque = await eval_js("window.location.href")
                print(f"Resolved Mosque URL: {current_url_mosque}")
                await capture('real_gmaps_as_sunnah_mosque.png')

                # 2. Search Madrasatus Sunnah on Google Maps
                print("2. Searching Google Maps for Madrasatus Sunnah Sunvalley Satarkul...")
                url_madrasa = "https://www.google.com/maps/search/Madrasatus+Sunnah+Sunvalley+Satarkul"
                await send('Page.navigate', {'url': url_madrasa})
                await wait_nav()
                current_url_madrasa = await eval_js("window.location.href")
                print(f"Resolved Madrasa URL: {current_url_madrasa}")
                await capture('real_gmaps_madrasatus_sunnah.png')

                # 3. Directions from Mosque to Madrasatus Sunnah
                print("3. Getting Google Maps directions from Mosque to Madrasatus Sunnah...")
                url_dir = "https://www.google.com/maps/dir/As-Sunnah+Foundation+Masjid+Complex,+Sunvalley+Abashon,+Dhaka/Madrasatus+Sunnah,+Plot-5,+Road-4,+Block-C,+Sunvalley+Abashon,+Dhaka"
                await send('Page.navigate', {'url': url_dir})
                await asyncio.sleep(5.0)
                current_url_dir = await eval_js("window.location.href")
                print(f"Directions URL: {current_url_dir}")
                dist_text = await eval_js("document.querySelector('.section-directions-trip-description, [data-trip-index=\"0\"]') ? document.querySelector('.section-directions-trip-description, [data-trip-index=\"0\"]').innerText : ''")
                print(f"Distance & time text: {dist_text}")
                await capture('real_gmaps_directions_mosque_to_madrasa.png')

                print("Ground truth fetch complete!")

        finally:
            proc.terminate()
            proc.wait()

    asyncio.run(run())

if __name__ == '__main__':
    fetch_google_maps_ground_truth()
