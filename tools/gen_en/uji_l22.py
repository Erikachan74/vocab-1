"""Uji Listening 22 (Inggris, 25 soal): jawab benar/salah, skor, pembahasan, toggle terjemahan, audio src, error JS, 2 viewport."""
import os, sys
from playwright.sync_api import sync_playwright
P = '/home/claude/vocab-1/listening-22/2026-12/listening-22_jumat_11_12_2026.html'
D = os.path.dirname(P)
errs = []
with sync_playwright() as p:
    b = p.chromium.launch()
    for vw in (380, 1100):
        pg = b.new_page(viewport={'width': vw, 'height': 800})
        pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
        pg.route('**/*', lambda r: r.continue_() if r.request.url.startswith('file:') else r.abort())
        pg.goto('file://' + P); pg.wait_for_timeout(400)
        qbs = pg.query_selector_all('.qb'); assert len(qbs) == 25, len(qbs)
        srcs = pg.eval_on_selector_all('audio', 'a=>a.map(x=>x.getAttribute("src"))'); assert len(srcs) == 13, srcs
        for s in srcs: assert os.path.exists(os.path.join(D, s)), s
        links = pg.eval_on_selector_all('a[download]', 'a=>a.map(x=>x.getAttribute("href"))'); assert len(links) == 13
        ov = pg.evaluate('document.documentElement.scrollWidth - document.documentElement.clientWidth')
        if vw == 380: assert ov <= 4, ('overflow', ov)
        for i, qb in enumerate(qbs):
            ans = int(qb.get_attribute('data-ans')); pick = (ans + 1) % 4 if i < 5 else ans
            qb.query_selector_all('.o')[pick].evaluate('e=>e.click()')
            if i < 5: assert len(qb.query_selector('.minetx').inner_text()) > 20, ('mine kosong', i)
            assert not qb.query_selector('.qa').get_attribute('hidden'), i
            assert 'Contoh' in qb.query_selector('.qa').inner_text()
        sc = pg.inner_text('.score'); assert 'dari 25' in sc and ('20' in sc), sc
        print(vw, sc)
        t = pg.inner_text('.shared'); assert 'Transkrip' in t and 'Grammar' in t and 'Vocabulary' in t
        pg.click('[data-tog=notr]'); assert pg.evaluate("document.body.classList.contains('notr')"); pg.click('[data-tog=notr]')
        pg.click('.reset'); assert 'Belum dijawab' in pg.inner_text('.score')
        pg.click('.peek'); assert pg.query_selector('.shared').is_visible()
        pg.close()
    b.close()
errs = [e for e in errs if 'ERR_FAILED' not in e]
print('errors JS:', errs); print('UJI OK' if not errs else 'UJI ADA ERROR')
