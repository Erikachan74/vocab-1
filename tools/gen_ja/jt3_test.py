"""Uji Try-out N3: 380 px jawab semua BENAR (skor harus = total), 1100 px jawab semua SALAH (skor 0, pembahasan muncul). Tanpa error JS, audio ada, window.__unk kosong."""
import sys, os, re, json
from playwright.sync_api import sync_playwright
PATH = '/home/claude/vocab-1/tryout-3/2027-01/tryout-3_sabtu_2_01_2027.html'
D = os.path.dirname(PATH)
res = {}
with sync_playwright() as p:
    b = p.chromium.launch()
    for width, mode in ((380, 'benar'), (1100, 'salah')):
        pg = b.new_page(viewport={'width': width, 'height': 900})
        errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' and 'Failed to load resource' not in m.text else None)
        pg.goto('file://' + PATH); pg.wait_for_timeout(500)
        nq = 0; nexp = 0; srcs = set(); ovf = []
        DATA = json.loads(pg.inner_text('#data') if False else pg.evaluate("document.getElementById('data').textContent"))
        tabs = pg.query_selector_all('#tabs a')
        for ti, t in enumerate(tabs):
            answers = [q['ans'] for bl in DATA['tabs'][ti]['blocks'] if bl and bl.get('t') == 'mcq' for q in bl['qs']]
            qi = 0
            t.evaluate('e=>e.click()'); pg.wait_for_timeout(80)
            for a in pg.query_selector_all('.pack:not([hidden]) audio'): srcs.add(a.get_attribute('src'))
            for qb in pg.query_selector_all('.pack:not([hidden]) .qb'):
                opts = qb.query_selector_all('.o')
                if not opts: continue
                ans = answers[qi]; qi += 1; nq += 1
                pick = ans if mode == 'benar' else (ans + 1) % len(opts)
                opts[pick].evaluate('e=>e.click()')
                if qb.query_selector('.blk'): nexp += 1
            sw = pg.evaluate('document.documentElement.scrollWidth')
            if sw > width + 2: ovf.append((t.inner_text(), sw))
        score = pg.inner_text('#sumscore')
        pg.query_selector_all('#tabs a')[0].evaluate('e=>e.click()'); pg.wait_for_timeout(200)
        summ = pg.inner_text('.pack:not([hidden])')
        unk = pg.evaluate('window.__unk||[]')
        miss = [s for s in srcs if not os.path.exists(os.path.join(D, s))]
        body = pg.evaluate('document.body.innerText')
        raw = re.findall(r'<span|class=|&nbsp;', body)
        res[width] = dict(mode=mode, pertanyaan=nq, pembahasan=nexp, skor=score, audio=len(srcs), audio_hilang=miss, unk=unk[:10], js_error=errs[:5], overflow=ovf, raw=raw[:3])
        if width == 1100: print(summ[:700])
        pg.close()
print(json.dumps(res, ensure_ascii=False, indent=1))
