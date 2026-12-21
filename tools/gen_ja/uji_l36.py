"""Uji halaman Listening-36 (Jepang): jawab benar/salah, skor, pembahasan, toggle, audio src, error JS."""
import os, sys, re
from playwright.sync_api import sync_playwright
P = '/home/claude/work-ja/listening-36/2026-12/listening-36_selasa_22_12_2026.html'
D = os.path.dirname(P)
errs = []
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 380, 'height': 800})
    pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
    pg.route('**/*', lambda r: r.continue_() if r.request.url.startswith('file:') else r.abort())
    pg.goto('file://' + P); pg.wait_for_timeout(400)
    qbs = pg.query_selector_all('.qb'); assert len(qbs) == 20, len(qbs)
    srcs = pg.eval_on_selector_all('audio', 'a=>a.map(x=>x.getAttribute("src"))'); assert len(srcs) == 8, srcs
    for s in srcs: assert os.path.exists(os.path.join(D, s)), s
    # jawab salah dulu pada 5 soal, benar pada sisanya
    for i, qb in enumerate(qbs):
        ans = int(qb.get_attribute('data-ans')); pick = (ans + 1) % 4 if i < 5 else ans
        qb.query_selector_all('.o')[pick].evaluate('e=>e.click()')
        mine = qb.query_selector('.minetx').inner_text() if i < 5 else ''
        if i < 5: assert len(mine) > 20, ('mine kosong', i)
        assert not qb.query_selector('.qa').get_attribute('hidden'), i
        assert 'Contoh' in qb.query_selector('.qa').inner_text()
    sc = pg.inner_text('.score'); assert 'Skor 15 dari 20' in sc, sc
    assert pg.query_selector('.shared').is_visible()
    # transkrip, grammar, vocab ada
    t = pg.inner_text('.shared'); assert 'Transkrip' in t and 'Grammar' in t and 'Vocabulary' in t
    # toggle
    pg.click('[data-tog=nofur]'); assert pg.evaluate("document.body.classList.contains('nofur')")
    assert pg.evaluate("getComputedStyle(document.querySelector('.pr')).display") != 'none'  # romaji tetap tampil
    pg.click('[data-tog=nofur]'); pg.click('[data-tog=notr]'); assert pg.evaluate("document.body.classList.contains('notr')")
    pg.click('[data-tog=notr]')
    pg.click('.reset'); assert 'Belum dijawab' in pg.inner_text('.score')
    pg.click('.peek'); assert pg.query_selector('.shared').is_visible()
    # setiap teks Jepang punya baris romaji: semua .h di dalam .g punya .pr
    miss = pg.evaluate("""()=>{let n=0;document.querySelectorAll('.c').forEach(c=>{const h=c.querySelector('.h');const r=c.querySelector('.pr');if(h&&r&&h.textContent.trim()&&!r.textContent.trim().replace(/\\u00a0/g,'')) { if(!/^[。、？！「」]$/.test(h.textContent.trim())) n++; }});return n}""")
    assert miss == 0, ('token tanpa romaji', miss)
    # tidak ada karakter Jepang di luar .g (teks polos tanpa bacaan) pada area soal/pembahasan
    stray = pg.evaluate("""()=>{const out=[];const re=/[\\u3040-\\u30ff\\u4e00-\\u9fff]/;
      document.querySelectorAll('.qb,.shared,.card header').forEach(root=>{const w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT);let n;while(n=w.nextNode()){if(re.test(n.textContent)&&!n.parentElement.closest('.g,.inl,.exj')&&!n.parentElement.closest('.minetx,[hidden]'))out.push(n.textContent.trim().slice(0,40));}});return out.slice(0,10)}""")
    print('JP polos (tanpa romaji) di luar .g:', stray)
    b.close()
errs=[e for e in errs if 'ERR_FAILED' not in e]
print('errors JS:', errs)
print('UJI OK' if not errs else 'UJI ADA ERROR')
