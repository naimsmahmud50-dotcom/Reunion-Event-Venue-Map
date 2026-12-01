#!/usr/bin/env python3
"""
audit_google_maps_ground_truth.py
Deep audit of Google Maps around As-Sunnah Complex & Swadesh Sunvalley Block-C:
Extracts exact POIs, nearby places, road labels, and physical features.
"""

import asyncio
import json
import subprocess
import time
import urllib.request
import urllib.parse
import base64
import os
import websockets

async def audit_maps():
    print("Launching headless Chrome for comprehensive Google Maps audit...")
    chrome_cmd = [
        'google-chrome',
        '--headless=new',
        '--remote-debugging-port=9299',
        '--no-sandbox',
        '--window-size=1600,1000',
        '--user-data-dir=/tmp/chrome_gmaps_audit',
        'about:blank'
    ]
    proc = subprocess.Popen(chrome_cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    
    for attempt in range(20):
        time.sleep(0.5)
        try:
            req = urllib.request.urlopen('http://localhost:9299/json')
            tabs = json.loads(req.read().decode('utf-8'))
            if tabs:
                break
        except Exception:
            continue

    req = urllib.request.urlopen('http://localhost:9299/json')
    tabs = json.loads(req.read().decode('utf-8'))
    page_tab = next(t for t in tabs if t.get('type') == 'page')
    ws_url = page_tab['webSocketDebuggerUrl']

    async with websockets.connect(ws_url, max_size=30_000_000) as ws:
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
                        print(f"Captured {filename} ({len(data)} bytes)")
                    return

        # 1. Direct search around As-Sunnah Mosque Complex Sunvalley
        print("1. Searching exact location of As-Sunnah Foundation Mosque Complex...")
        await send('Page.navigate', {'url': 'https://www.google.com/maps/place/23%C2%B047\'25.8%22N+90%C2%B027\'38.3%22E/@23.790513,90.4600887,18z?entry=ttu'})
        await asyncio.sleep(5.0)
        await capture('audit_gmaps_exact_mosque_coords.png')

        # 2. Search nearby places around Sunvalley Block C
        queries = [
            "places near Swadesh Sunvalley Block C Satarkul Dhaka",
            "Swadesh Sunvalley Abashon Project",
            "Sunvalley Road 3/B Block C",
            "China Field Chinese Sports Club Satarkul Sunvalley",
            "As-Sunnah Skill Development Institute Sunvalley"
        ]

        survey_results = {}
        for q in queries:
            print(f"Querying: {q}...")
            url = f"https://www.google.com/maps/search/{urllib.parse.quote(q)}"
            await send('Page.navigate', {'url': url})
            await asyncio.sleep(4.5)
            
            # Extract list of search result cards
            places = await eval_js("""
                (() => {
                    const results = [];
                    const items = document.querySelectorAll('div[role="feed"] > div, div[role="article"]');
                    items.forEach(el => {
                        const titleEl = el.querySelector('.fontHeadlineSmall, .qBF1Pd, h3');
                        const ratingEl = el.querySelector('.MW4etd');
                        const catEl = el.querySelector('.W4Efsd span, .fontBodyMedium');
                        if (titleEl && titleEl.innerText.trim()) {
                            results.push({
                                title: titleEl.innerText.trim(),
                                rating: ratingEl ? ratingEl.innerText.trim() : null,
                                info: el.innerText.split('\\n').slice(0, 4).join(' | ')
                            });
                        }
                    });
                    return results;
                })()
            """)
            survey_results[q] = places or []
            print(f"Found {len(places or [])} places for query '{q}'")

        # 3. Satellite view of Block C
        print("Capturing Google Maps Satellite view of Block C...")
        await send('Page.navigate', {'url': 'https://www.google.com/maps/@23.7905,90.4605,18z/data=!3m1!1e3?entry=ttu'})
        await asyncio.sleep(6.0)
        await capture('audit_gmaps_satellite_block_c.png')

        with open('audit_gmaps_poi_results.json', 'w', encoding='utf-8') as f:
            json.dump(survey_results, f, ensure_ascii=False, indent=2)

    proc.terminate()
    print("Google Maps Audit script finished.")

asyncio.run(audit_maps())
