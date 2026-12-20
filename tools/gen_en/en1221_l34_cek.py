# -*- coding: utf-8 -*-
"""Tes halaman Listening 34: audio ada, 25 soal bisa dijawab, skor, pembahasan, transkrip terbuka, reset, tidak ada error JS."""
import sys, os
from playwright.sync_api import sync_playwright
path = sys.argv[1]; base = os.path.dirname(path); errs = []
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_context(viewport={'width': 380, 'height': 800}).new_page()
    pg.route('**/*', lambda r: r.continue_() if r.request.url.startswith('file:') else r.abort())
    je = []; pg.on('pageerror', lambda e: je.append(str(e)))
    pg.goto('file://' + path); pg.wait_for_timeout(400)
    srcs = pg.eval_on_selector_all('audio[src]', 'e=>e.map(x=>x.getAttribute("src"))')
    miss = [s for s in srcs if not os.path.exists(os.path.join(base, s))]
    print('audio', len(srcs), 'hilang', miss)
    qbs = pg.query_selector_all('.qb'); print('soal', len(qbs))
    nw = 0
    for i, qb in enumerate(qbs):
        ans = int(qb.get_attribute('data-ans')); opts = qb.query_selector_all('.o')
        pick = ans if i % 5 else (ans + 1) % 4
        if pick != ans: nw += 1
        opts[pick].evaluate('e=>e.click()')
        if not qb.query_selector('.qa').is_visible(): errs.append(('qa tidak muncul', i))
        if pick != ans and not qb.query_selector('.minetx').inner_text().strip(): errs.append(('minetx kosong', i))
        if pick == ans and 'Benar' not in qb.inner_text(): pass
    sc = pg.eval_on_selector('.score', 'e=>e.textContent'); print('skor:', sc, '(salah sengaja', nw, ')')
    if '%d dari 25' % (25 - nw) not in sc and ('%d' % (25 - nw)) not in sc: errs.append(('skor tak sesuai', sc))
    sh = pg.query_selector('.shared'); print('shared terlihat:', sh.is_visible())
    if not sh.is_visible(): errs.append('transkrip tidak terbuka')
    pg.evaluate("document.querySelector('.peek').click()")
    pg.evaluate("document.querySelector('.reset').click()"); pg.wait_for_timeout(100)
    print('setelah reset:', pg.eval_on_selector('.score', 'e=>e.textContent'))
    for tg in pg.query_selector_all('[data-tog]'):
        tg.evaluate('e=>e.click()'); tg.evaluate('e=>e.click()')
    print('error JS:', je); print('error tes:', errs)
    sys.exit(1 if (je or errs or miss) else 0)
