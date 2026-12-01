import asyncio
import json
import subprocess
import time
import urllib.request
import urllib.parse
import websockets

def survey_gmaps():
    chrome_cmd = [
        'google-chrome',
        '--headless=new',
        '--remote-debugging-port=9227',
        '--no-sandbox',
        '--window-size=1600,1000',
        '--user-data-dir=/tmp/chrome_gmaps_survey',
        'about:blank'
    ]
    proc = subprocess.Popen(chrome_cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    
    for attempt in range(15):
        time.sleep(1.0)
        try:
            req = urllib.request.urlopen('http://localhost:9227/json')
            tabs = json.loads(req.read().decode('utf-8'))
            if tabs:
                print(f"Chrome debugging port ready (attempt {attempt+1})")
                break
        except Exception:
            continue

    async def run():
        try:
            req = urllib.request.urlopen('http://localhost:9227/json')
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

                queries = [
                    "Sunvalley Block C Dhaka",
                    "As-Sunnah Foundation Head Office",
                    "Swadesh Sunvalley Abashon Project",
                    "Madrasatus Sunnah Sunvalley",
                    "Sunvalley Lake Dhaka",
                    "Satarkul Dhaka Mosque"
                ]

                survey_findings = {}

                for q in queries:
                    url = f"https://www.google.com/maps/search/{urllib.parse.quote(q)}"
                    print(f"Searching: {q}...")
                    await send('Page.navigate', {'url': url})
                    await asyncio.sleep(4.5)

                    # Extract details
                    data = await eval_js("""
                    (() => {
                        const items = [];
                        // Check if single place
                        const h1 = document.querySelector('h1');
                        if (h1 && h1.innerText && h1.innerText !== 'ফলাফল') {
                            const addr = document.querySelector('[data-item-id="address"]')?.innerText || '';
                            const cat = document.querySelector('.fontBodyMedium')?.innerText || '';
                            items.push({ name: h1.innerText, address: addr, category: cat });
                        }
                        // Check list of places
                        const listElements = document.querySelectorAll('.Nv2PK, [role="article"]');
                        listElements.forEach(el => {
                            const name = el.querySelector('.qBF1Pd, .fontHeadlineSmall')?.innerText || '';
                            const info = el.innerText || '';
                            if (name) items.push({ name: name, snippet: info.split('\\n').slice(0, 4).join(' | ') });
                        });
                        return items;
                    })()
                    """)
                    survey_findings[q] = data
                    print(f"Results for '{q}': {len(data)} items found")
                    for d in data[:3]:
                        print("  -", d)

                with open('gmaps_full_survey_findings.json', 'w', encoding='utf-8') as f:
                    json.dump(survey_findings, f, ensure_ascii=False, indent=2)
                print("Detailed survey written to gmaps_full_survey_findings.json")

        finally:
            proc.terminate()
            proc.wait()

    asyncio.run(run())

if __name__ == '__main__':
    survey_gmaps()
