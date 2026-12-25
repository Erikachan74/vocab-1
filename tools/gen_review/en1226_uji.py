#!/usr/bin/env python3
"""Uji halaman review (data-shell): jawab semua soal (sebagian benar, sebagian salah), cek skor, pembahasan, ringkasan, tombol, audio, error JS."""
import sys, os, re, json
from playwright.sync_api import sync_playwright

path = sys.argv[1]
base = os.path.dirname(path)
errs = []
def log(*a): print(*a, flush=True)
s = open(path, encoding='utf-8').read()
D = json.loads(re.search(r'<script type="application/json" id="data">(.*?)</script>', s, re.S).group(1))
with sync_playwright() as p:
    b = p.chromium.launch()
    for vw in (380, 1100):
        ctx = b.new_context(viewport={'width': vw, 'height': 800}); ctx.grant_permissions(['clipboard-read', 'clipboard-write'])
        pg = ctx.new_page()
        pg.route('**/*', lambda r: r.continue_() if r.request.url.startswith('file:') else r.abort())
        je = []; pg.on('pageerror', lambda e: je.append(str(e)))
        pg.goto('file://' + path); pg.wait_for_timeout(400)
        srcs = pg.eval_on_selector_all('audio[src]', 'e=>e.map(x=>x.getAttribute("src"))') + pg.eval_on_selector_all('a[download]', 'e=>e.map(x=>x.getAttribute("href"))')
        miss = sorted({x for x in srcs if not os.path.exists(os.path.join(base, x))})
        log('viewport', vw, 'audio/tautan', len(srcs), 'hilang', miss)
        if miss: errs.append(('audio hilang', miss))
        # horizontal overflow
        ov = pg.evaluate('document.documentElement.scrollWidth - document.documentElement.clientWidth')
        if vw == 380 and ov > 4: errs.append(('overflow horizontal px', ov)); log('overflow', ov)
        exp_total = 0; exp_right = 0
        for tab in D['tabs']:
            pg.evaluate("location.hash='#%s'" % tab['id']); pg.wait_for_timeout(80)
            for bi, blk in enumerate(tab['blocks']):
                if blk['t'] == 'mcq':
                    cards = pg.query_selector_all('.pack:not([hidden]) .card')
                    card = cards[bi]
                    qbs = card.query_selector_all('.qb')
                    assert len(qbs) == len(blk['qs']), (tab['id'], bi)
                    for qi, (qb, q) in enumerate(zip(qbs, blk['qs'])):
                        opts = qb.query_selector_all('.o')
                        assert len(opts) == len(q['opts']) == len(q['why']), (tab['id'], bi, qi)
                        wrong = (qi % 3 == 2)
                        pick = (q['ans'] + 1) % len(opts) if wrong else q['ans']
                        opts[pick].evaluate('e=>e.click()')
                        exp_total += 1; exp_right += 0 if wrong else 1
                        qa = qb.query_selector('.qa')
                        if not qa.is_visible(): errs.append(('qa tidak muncul', tab['id'], qi))
                        txt = qa.inner_text()
                        if wrong and 'Kenapa pilihanmu salah' not in txt: errs.append(('pembahasan salah tidak muncul', tab['id'], qi))
                        if (not wrong) and 'Kenapa benar' not in txt: errs.append(('pembahasan benar tidak muncul', tab['id'], qi))
                        if len(q['why'][q['ans']]) < 40: errs.append(('why benar terlalu pendek', tab['id'], qi))
                elif blk['t'] == 'fill':
                    card = pg.query_selector_all('.pack:not([hidden]) .card')[bi]
                    qbs = card.query_selector_all('.qb')
                    for qi, (qb, q) in enumerate(zip(qbs, blk['qs'])):
                        inp = qb.query_selector('input[type=text]')
                        wrong = (qi % 3 == 2)
                        inp.fill('zzz' if wrong else q['ans'][0])
                        qb.query_selector('button').evaluate('e=>e.click()')
                        exp_total += 1; exp_right += 0 if wrong else 1
                        if 'Alasan dan contoh' not in qb.query_selector('.qa').inner_text(): errs.append(('fill pembahasan', tab['id'], qi))
                elif blk['t'] == 'writing':
                    card = pg.query_selector_all('.pack:not([hidden]) .card')[bi]
                    ta = card.query_selector('textarea')
                    model = re.sub(r'<span class="ir tr".*?</span>', '', blk['model'], flags=re.S)
                    model = re.sub(r'<br>', '\n', model).strip().replace('&amp;', '&')
                    import html as H
                    if '<span' in model:   # model Mandarin berhighlight: ambil hanzi (span .h) saja
                        model = ''.join(re.findall(r'<span class="h">(.*?)</span>', model))
                    ta.fill(H.unescape(model))
                    pg.wait_for_timeout(100)
                    cks = card.query_selector_all('.ck li')
                    bad = [c.inner_text() for c in cks if 'ok' not in (c.get_attribute('class') or '')]
                    log('writing cek mandiri gagal pada model:', bad)
                    if bad: errs.append(('model answer tidak lolos cek mandiri', bad))
                    card.query_selector_all('button.btn')[0].evaluate('e=>e.click()'); pg.wait_for_timeout(150)
                    log('copy msg:', card.query_selector_all('p.sub')[-1].inner_text())
                elif blk['t'] == 'sent5':
                    card = pg.query_selector_all('.pack:not([hidden]) .card')[bi]
                    for it, box in zip(blk['items'], card.query_selector_all('.qb')):
                        box.query_selector('textarea').fill(it['model'])
                        pg.wait_for_timeout(50)
                        cks = box.query_selector_all('.ck li')
                        bad = [c.inner_text() for c in cks if 'ok' not in (c.get_attribute('class') or '') and 'Bonus' not in c.inner_text()]
                        log('sent5', it['w'], 'cek gagal:', bad)
                        if bad: errs.append(('sent5 model tidak lolos', it['w'], bad))
                    card.query_selector_all('button.btn')[-1].evaluate('e=>e.click()'); pg.wait_for_timeout(150)
                    log('sent5 copy msg:', card.query_selector_all('p.sub')[-1].inner_text())
                elif blk['t'] == 'pron':
                    card = pg.query_selector_all('.pack:not([hidden]) .card')[bi]
                    for it in blk['items']:
                        pass
                    for cb in card.query_selector_all('.chk input')[:3]: cb.check()
        pg.evaluate("location.hash='#ring'"); pg.wait_for_timeout(100)
        tot = pg.inner_text('#sumscore')
        log('skor total header:', tot, '| diharapkan', exp_right, 'dari', exp_total)
        if ('Skor total %d dari %d' % (exp_right, exp_total)) not in tot: errs.append(('skor total beda', tot, exp_right, exp_total))
        st = pg.inner_text('.pack:not([hidden])')
        log(st[:900].replace('\n', ' | '))
        if 'Yang masih lemah' not in st: errs.append('sumry tidak tampil')
        # Ulangi semua / Ulangi per blok
        if je: errs.append(('JS error', je))
        ctx.close()
for e in errs: print('ERR', e)
print('UJI:', 'GAGAL %d' % len(errs) if errs else 'LULUS')
sys.exit(1 if errs else 0)
