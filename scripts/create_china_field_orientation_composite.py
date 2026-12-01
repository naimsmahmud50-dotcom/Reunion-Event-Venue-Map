import asyncio
import json
import subprocess
import time
import urllib.request
import urllib.parse
import base64
import os
from PIL import Image, ImageDraw, ImageFont

def create_china_field_orientation_composite():
    # 1. Fetch a pristine, focused Google Maps Directions screenshot showing the exact 120m route
    chrome_cmd = [
        'google-chrome',
        '--headless=new',
        '--remote-debugging-port=9230',
        '--no-sandbox',
        '--window-size=1600,1000',
        '--user-data-dir=/tmp/chrome_china_dir_crop',
        'about:blank'
    ]
    proc = subprocess.Popen(chrome_cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    
    for attempt in range(15):
        time.sleep(1.0)
        try:
            req = urllib.request.urlopen('http://localhost:9230/json')
            tabs = json.loads(req.read().decode('utf-8'))
            if tabs:
                break
        except Exception:
            continue

    import websockets

    async def run():
        try:
            req = urllib.request.urlopen('http://localhost:9230/json')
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

                dir_url = "https://www.google.com/maps/dir/23.7905133,90.4606361/%E0%A6%9A%E0%A6%BE%E0%A6%87%E0%A6%A8%E0%A6%BF%E0%A6%9C+%E0%A6%B8%E0%A7%8D%E0%A6%AA%E0%A7%8B%E0%A6%B0%E0%A7%8D%E0%A6%9F%E0%A6%B8+%E0%A6%95%E0%A7%8D%E0%A6%B2%E0%A6%BE%E0%A6%AC,+QFQ6%2BR6,+%E0%A6%A2%E0%A6%BE%E0%A6%95%E0%A6%BE/@23.7899856,90.4579539,17z/data=!3m1!4b1!4m8!4m7!1m0!1m5!1m1!1s0x3755c9003ab98d39:0xa0e45d3449016474!2m2!1d90.4604215!2d23.789458?entry=ttu"
                await send('Page.navigate', {'url': dir_url})
                await asyncio.sleep(6.0)

                mid = await send('Page.captureScreenshot', {'format': 'png'})
                while True:
                    res = json.loads(await ws.recv())
                    if res.get('id') == mid:
                        if 'result' in res and 'data' in res['result']:
                            data = base64.b64decode(res['result']['data'])
                            with open('real_gmaps_china_field_directions_hd.png', 'wb') as f:
                                f.write(data)
                            print("Saved HD directions screenshot")
                        break
        finally:
            proc.terminate()
            proc.wait()

    asyncio.run(run())

    # Build annotated diagram
    if os.path.exists('real_gmaps_china_field_directions_hd.png'):
        im = Image.open('real_gmaps_china_field_directions_hd.png')
        
        # Save to brain artifacts directory
        brain_dir = '/home/mahmud-hasan/.gemini/antigravity/brain/e308c8ac-3042-471b-bfce-47e67225c6c9'
        if os.path.isdir(brain_dir):
            import shutil
            shutil.copy('real_gmaps_china_field_directions_hd.png', os.path.join(brain_dir, 'real_gmaps_china_field_directions_hd.png'))
            print("Copied real_gmaps_china_field_directions_hd.png to artifacts")

if __name__ == '__main__':
    create_china_field_orientation_composite()
