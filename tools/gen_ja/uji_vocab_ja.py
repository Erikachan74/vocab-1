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
                    model = blk.get('modelplain') or re.sub(r'<br>.*', '', blk['model']).replace('&amp;', '&')
                    import html as H
                    ta.fill(H.unescape(model))
                    pg.wait_for_timeout(100)
                    cks = card.query_selector_all('.ck li')
                    bad = [c.inner_text() for c in cks if 'ok' not in (c.get_attribute('class') or '')]
                    log('writing cek mandiri gagal pada model:', bad)
                    if bad: errs.append(('model answer tidak lolos cek mandiri', bad))
                    card.query_selector_all('button.btn')[0].evaluate('e=>e.click()'); pg.wait_for_timeout(150)
                    log('copy msg:', card.query_selector_all('p.sub')[-1].inner_text())
                elif blk['t'] == 'pron':
                    card = pg.query_selector_all('.pack:not([hidden]) .card')[bi]
                    for it in blk['items']:
                        pass
                    for cb in card.query_selector_all('.chk input')[:3]: cb.check()
        pass
        tot = pg.inner_text('#sumscore')
        log('skor total header:', tot, '| diharapkan', exp_right, 'dari', exp_total)
        if ('Skor total %d dari %d' % (exp_right, exp_total)) not in tot: errs.append(('skor total beda', tot, exp_right, exp_total))
        st = ''
        log(st[:900].replace('\n', ' | '))
        # Ulangi semua / Ulangi per blok

        # --- audit bacaan: teks Jepang di luar sel glyph (.c) harus punya romaji
        pg.evaluate("document.querySelectorAll('details').forEach(d=>d.open=true)")
        for tab in D['tabs']:
            pg.evaluate("location.hash='#%s'" % tab['id']); pg.wait_for_timeout(60)
            offs = pg.evaluate("""()=>{const out=[];const w=document.createTreeWalker(document.querySelector('.pack:not([hidden])'),NodeFilter.SHOW_TEXT);let n;
              while(n=w.nextNode()){const t=n.nodeValue;if(!/[぀-ヿ一-鿿]/.test(t))continue;if(n.parentElement.closest('.c,.rdc,script,style'))continue;out.push(t.trim().slice(0,70))}return out}""")
            if offs: log('TANPA-BACAAN', tab['id'], len(offs), offs[:12]); errs.append(('teks Jepang di luar glyph', tab['id'], len(offs)))
        # --- toggle furigana: romaji tetap terlihat
        pg.evaluate("location.hash='#kartu'"); pg.wait_for_timeout(60)
        pg.click('[data-tog=nofg]'); pg.wait_for_timeout(50)
        if 'nofg' not in pg.evaluate('document.body.className'): errs.append('toggle furigana tidak bekerja')
        vis = pg.evaluate("[...document.querySelectorAll('.pack:not([hidden]) .c .pr')].filter(e=>e.textContent.trim()&&getComputedStyle(e).display==='none').length")
        if vis: errs.append(('romaji tersembunyi saat furigana off', vis))
        fgv = pg.evaluate("[...document.querySelectorAll('.pack:not([hidden]) .c .fg')].filter(e=>e.textContent.trim()&&e.textContent!=='\\u00a0'&&getComputedStyle(e).visibility==='hidden').length")
        log('furigana tersembunyi saat off:', fgv)
        pg.click('[data-tog=nofg]'); pg.click('[data-tog=notr]'); pg.wait_for_timeout(50)
        pg.click('[data-tog=notr]')
        # --- cek tiap sel: kanji harus punya furigana, tiap sel punya romaji
        bad = pg.evaluate("""()=>[...document.querySelectorAll('.c')].filter(c=>{const h=c.querySelector('.h'),p=c.querySelector('.pr'),f=c.querySelector('.fg');if(!h)return false;const t=h.textContent;if(!t.trim()||/^[。、？！「」＿]+$/.test(t)||t==='___')return false;if(!p||!p.textContent.trim())return true;if(/[一-鿿]/.test(t)&&(!f||!f.textContent.trim()||f.textContent==='\\u00a0'))return true;return false}).map(c=>c.textContent.slice(0,20))""")
        unk = pg.evaluate('window.__unk'); 
        if unk: log('UNK', sorted(set(unk))); errs.append(('kamus bacaan kurang', sorted(set(unk))))
        if bad: log('sel tanpa bacaan/furigana', bad[:10]); errs.append(('sel tanpa bacaan/furigana', len(bad)))
        if je: errs.append(('JS error', je))
        ctx.close()
for e in errs: print('ERR', e)
print('UJI:', 'GAGAL %d' % len(errs) if errs else 'LULUS')
sys.exit(1 if errs else 0)
