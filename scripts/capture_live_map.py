import asyncio
import json
import subprocess
import time
import urllib.request
import base64
import websockets

def run_capture():
    # Start headless Chrome
    proc = subprocess.Popen([
        'google-chrome',
        '--headless=new',
        '--remote-debugging-port=9222',
        '--no-sandbox',
        '--disable-gpu',
        '--window-size=1440,900',
        'http://localhost:3000'
    ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    
    time.sleep(2.5) # Wait for page and 3D scene to initialize and GLB to load
    
    async def capture():
        try:
            req = urllib.request.urlopen('http://localhost:9222/json')
            tabs = json.loads(req.read().decode('utf-8'))
            page_tab = next(t for t in tabs if t.get('type') == 'page')
            ws_url = page_tab['webSocketDebuggerUrl']
            
            async with websockets.connect(ws_url) as ws:
                # Wait an extra 1.5 seconds for gltf model to render
                await asyncio.sleep(1.5)
                msg = {
                    'id': 1,
                    'method': 'Page.captureScreenshot',
                    'params': {'format': 'png'}
                }
                await ws.send(json.dumps(msg))
                res = await ws.recv()
                data = json.loads(res)
                if 'result' in data and 'data' in data['result']:
                    img_data = base64.b64decode(data['result']['data'])
                    with open('web_live_view.png', 'wb') as f:
                        f.write(img_data)
                    print('Screenshot saved successfully: web_live_view.png')
                else:
                    print('Error in capture response:', data)
        finally:
            proc.terminate()
            proc.wait()

    asyncio.run(capture())

if __name__ == '__main__':
    run_capture()
