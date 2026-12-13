import sys, os, re, json
from playwright.sync_api import sync_playwright
sys.path.insert(0, os.path.dirname(__file__))
import zhlib, zh1214_s
FIX = zhlib.FIX
errs = []
def log(*a): print(*a, flush=True)
with sync_playwright() as p:
    b = p.chromium.launch()
    for path in sys.argv[1:]:
        name = os.path.basename(path); base = os.path.dirname(path)
        ctx = b.new_context(viewport={'width': 380, 'height': 800}); pg = ctx.new_page()
        pg.route('**/*', lambda r: r.continue_() if r.request.url.startswith('file:') else r.abort())
        je = []; pg.on('pageerror', lambda e: je.append(str(e)))
        pg.goto('file://' + path); pg.wait_for_timeout(400)
        # audio
        srcs = pg.eval_on_selector_all('audio[src]', 'e=>e.map(x=>x.getAttribute("src"))')
        miss = [s for s in srcs if not os.path.exists(os.path.join(base, s))]
        log(name, 'audio', len(srcs), 'hilang:', miss)
        tabs = pg.query_selector_all('#tabs a') or [None]
        nq = 0; nright = 0
        for ti, t in enumerate(tabs):
            if t: t.evaluate('e=>e.click()'); pg.wait_for_timeout(80)
            qbs = pg.query_selector_all('.pack:not([hidden]) .qb')
            for qi, qb in enumerate(qbs):
                opts = qb.query_selector_all('.o')
                if opts:
                    ans = qb.get_attribute('data-ans')
                    pick = qi % len(opts)
                    opts[pick].evaluate('e=>e.click()'); nq += 1
                    qa = qb.query_selector('.qa')
                    if not qa.is_visible(): errs.append((name, 'qa tidak muncul', ti, qi))
                    txt = qb.inner_text()
                    if 'Kenapa pilihanmu salah' in txt:
                        pass
                    if ans is not None and pick != int(ans):
                        m = qb.query_selector('.minetx')
                        if not m or not m.inner_text().strip(): errs.append((name, 'minetx kosong', ti, qi))
                inp = qb.query_selector('input[type=text]')
                if inp:
                    inp.fill('zzz'); qb.query_selector('button').evaluate('e=>e.click()'); nq += 1
                    if not qb.query_selector('.qa').is_visible(): errs.append((name, 'fill qa', ti, qi))
            sc = pg.query_selector('#sumscore')
            if sc: log('  tab', ti, sc.inner_text())
            else:
                log('  tab', ti, pg.eval_on_selector('.pack:not([hidden]) .score', 'e=>e.textContent'))
        # peek (Listening)
        pk = pg.query_selector('.peek')
        if pk: pk.evaluate('e=>e.click()')
        # toggles
        for tg in pg.query_selector_all('[data-tog]'):
            c = tg.get_attribute('data-tog'); tg.evaluate('e=>e.click()')
            if not pg.evaluate('c=>document.body.classList.contains(c)', c): errs.append((name, 'toggle gagal', c))
            tg.evaluate('e=>e.click()')
        # tulisan + salin
        tas = pg.query_selector_all('textarea.wr')
        for ta in tas:
            ta.evaluate('e=>{e.value="我昨天生病了，今天去医院看病。我有点儿冷，也有点儿热。医生说我要多休息，多喝水。我今天没上班，现在好一点儿了。你也休息一下吧。";e.dispatchEvent(new Event("input"))}')
        if tas:
            pg.evaluate("[...document.querySelectorAll('button')].filter(b=>/Salin/.test(b.textContent)).forEach(b=>b.click())")
            pg.wait_for_timeout(200)
            log('  writing checks:', pg.eval_on_selector_all('ul.ck li', 'e=>e.map(x=>x.className)'))
        # warna konsisten untuk kata kunci
        data = pg.evaluate("""()=>{const m={};document.querySelectorAll('.g').forEach(g=>{const c=(g.className.match(/w(\\d)/)||[])[1];const k=[...g.querySelectorAll('.h')].map(x=>x.textContent).join('');(m[k]=m[k]||new Set()).add(c||'-')});const o={};for(const k in m)o[k]=[...m[k]];return o}""")
        for k, v in data.items():
            if k in FIX and v != [str(FIX[k])]: errs.append((name, 'warna tidak konsisten', k, v))
        if je: errs.append((name, 'JS error', je))
        log('  soal diuji:', nq, 'kata berwarna unik:', len([k for k in data if data[k] != ['-']]))
        ctx.close()
    b.close()
for e in errs: log('ERR', e)
log('HASIL:', 'GAGAL' if errs else 'lulus')
sys.exit(1 if errs else 0)
