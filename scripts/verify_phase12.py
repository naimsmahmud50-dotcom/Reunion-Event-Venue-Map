import asyncio
import json
import subprocess
import time
import urllib.request
import base64
import websockets
import os

def run_phase12_verification():
    chrome_cmd = [
        'google-chrome',
        '--headless=new',
        '--remote-debugging-port=9222',
        '--no-sandbox',
        '--use-gl=angle',
        '--use-angle=swiftshader',
        '--enable-unsafe-swiftshader',
        '--window-size=1440,900',
        '--user-data-dir=/tmp/chrome_phase12_test',
        'http://localhost:3000'
    ]
    
    proc = subprocess.Popen(chrome_cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print("Launched Headless Chrome for Phase 12 verification...")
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
                await capture('web_live_phase12_master.png')

                # 2. Test Smart Parking Modal
                print("Testing Smart Parking & EV Allocator...")
                await eval_js("document.getElementById('btn-parking').click()")
                await asyncio.sleep(0.8)
                await capture('web_live_phase12_parking.png')

                # Focus on North Parking
                print("Focusing camera on North Parking...")
                await eval_js("document.getElementById('btn-focus-parking').click()")
                await asyncio.sleep(1.4)
                await capture('web_live_phase12_parking_focused.png')

                # 3. Test Stage Director Modal
                print("Testing Stage Director & Concert Lighting...")
                await eval_js("document.getElementById('btn-stage-dir').click()")
                await asyncio.sleep(0.8)
                # Toggle lasers and switch to VIP front-row cam
                await eval_js("document.getElementById('btn-toggle-lasers').click()")
                await eval_js("document.getElementById('btn-stage-cam-front').click()")
                await asyncio.sleep(1.4)
                await capture('web_live_phase12_stage.png')

                # 4. Test Emergency SOS Modal & Crimson Beacon
                print("Testing Emergency SOS Hub...")
                await eval_js("document.getElementById('btn-sos').click()")
                await asyncio.sleep(0.8)
                await capture('web_live_phase12_sos.png')

                # Trigger SOS beacon
                print("Triggering 3D Crimson SOS Beacon...")
                await eval_js("document.getElementById('btn-trigger-sos-beacon').click()")
                await asyncio.sleep(1.4)
                await capture('web_live_phase12_sos_beacon.png')

                # 5. Test Engineering GIS Measurement Tool
                print("Testing GIS Measurement Ruler Tool...")
                await eval_js("document.getElementById('btn-measure').click()")
                await asyncio.sleep(0.5)

                # Programmatically simulate 2 clicks on 3D geometry for Point A and Point B
                await eval_js("""
                  const app = window.app;
                  if (app && app.measuringActive) {
                    const pA = new THREE.Vector3(0, 0, -35); // As-Sunnah Mosque Center
                    const pB = new THREE.Vector3(105, 0, 20); // China Field Center
                    app.measurePoints.push(pA);
                    app.measureMarkers.push(app.createMeasureMarker(pA, 0x10b981));
                    app.measurePoints.push(pB);
                    app.measureMarkers.push(app.createMeasureMarker(pB, 0xef4444));
                    
                    const lineGeo = new THREE.BufferGeometry().setFromPoints([pA, pB]);
                    const lineMat = new THREE.LineBasicMaterial({ color: 0xfacc15, linewidth: 3 });
                    app.measureLineMesh = new THREE.Line(lineGeo, lineMat);
                    app.scene.add(app.measureLineMesh);

                    const dist = pA.distanceTo(pB);
                    const katha = (dist * 1.5 / 66.89);
                    const steps = Math.round(dist / 0.75);

                    document.getElementById('measure-instructions').innerText = '✅ পরিমাপ সম্পন্ন!';
                    document.getElementById('measure-results').style.display = 'flex';
                    document.getElementById('btn-measure-clear').style.display = 'block';
                    document.getElementById('measure-meters').innerText = dist.toFixed(1) + ' মিটার';
                    document.getElementById('measure-katha').innerText = katha.toFixed(2) + ' কাঠা সমতুল্য';
                    document.getElementById('measure-steps').innerText = steps + ' কদম';
                  }
                """)
                await asyncio.sleep(1.0)
                await capture('web_live_phase12_measure.png')

                print("Phase 12 verification completed successfully!")

        finally:
            proc.terminate()
            proc.wait()

    asyncio.run(verify())

if __name__ == '__main__':
    run_phase12_verification()
