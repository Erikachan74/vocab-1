import sys, json, re
from playwright.sync_api import sync_playwright
path = sys.argv[1]
s = open(path, encoding='utf-8').read()
D = json.loads(re.search(r'<script type="application/json" id="data">(.*?)</script>', s, re.S).group(1))
items = [b for t in D['tabs'] for b in t['blocks'] if b['t'] == 'sent5'][0]['items']
errs = []
with sync_playwright() as p:
    b = p.chromium.launch(); ctx = b.new_context(viewport={'width': 380, 'height': 800}); ctx.grant_permissions(['clipboard-read', 'clipboard-write'])
    pg = ctx.new_page(); je = []; pg.on('pageerror', lambda e: je.append(str(e)))
    pg.goto('file://' + path); pg.wait_for_timeout(300)
    pg.evaluate("location.hash='#kalimat'"); pg.wait_for_timeout(100)
    boxes = pg.query_selector_all('#kalimat .qb'); print('soal', len(boxes))
    assert len(boxes) == 5
    for i, (bx, it) in enumerate(zip(boxes, items)):
        ta = bx.query_selector('textarea')
        ta.fill('x'); lis = bx.query_selector_all('.ck li'); 
        ta.fill(it['model']); ta.dispatch_event('input')
        cl = [li.get_attribute('class') for li in bx.query_selector_all('.ck li')]
        print(i + 1, it['w'], cl)
        if any(c == 'no' for c in cl): errs.append(('model gagal cek', i + 1, cl))
    pg.click('#kalimat .btn:has-text("Salin")'); pg.wait_for_timeout(200)
    clip = pg.evaluate('navigator.clipboard.readText()'); print(clip[:400]); print('...', len(clip))
    if 'Kalimat saya:' not in clip or clip.count('Kata target') != 5: errs.append('salin salah')
    if je: errs.append(je)
print('LULUS' if not errs else errs)
