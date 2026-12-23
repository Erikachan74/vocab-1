"""Uji halaman Grammar+Writing-39 Jepang: tiap soal bisa dijawab, skor naik, pembahasan muncul, tombol salin, toggle, tanpa error JS, romaji selalu tampil."""
import sys, json, re
from playwright.sync_api import sync_playwright
path = sys.argv[1]
errs = []
with sync_playwright() as p:
    b = p.chromium.launch()
    ctx = b.new_context(viewport={'width': 380, 'height': 800}, permissions=['clipboard-read', 'clipboard-write'])
    pg = ctx.new_page(); pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
    pg.goto('file://' + path); pg.wait_for_timeout(300)
    data = json.loads(open(path, encoding='utf-8').read().split('id="data">')[1].split('</script>')[0])
    mc = [bk for t in data['tabs'] for bk in t['blocks'] if bk['t'] == 'mcq'][0]
    fl = [bk for t in data['tabs'] for bk in t['blocks'] if bk['t'] == 'fill'][0]
    pg.evaluate("location.hash='#latihan'"); pg.wait_for_timeout(200)
    qbs = pg.query_selector_all('.pack:not([hidden]) .qb')
    print('soal:', len(qbs), 'mcq', len(mc['qs']), 'fill', len(fl['qs']))
    # pilihan ganda: jawab benar semua kecuali soal 0 (salah)
    for i, qb in enumerate(qbs[:len(mc['qs'])]):
        ans = mc['qs'][i]['ans']; pick = (ans + 1) % 4 if i == 0 else ans
        qb.query_selector_all('.o')[pick].evaluate('e=>e.click()')
        assert qb.query_selector('.qa').is_visible() or not qb.query_selector('.qa').get_attribute('hidden'), 'pembahasan tidak muncul %d' % i
        txt = qb.query_selector('.qa').inner_text()
        if i == 0: assert 'Kenapa pilihanmu salah' in txt
        else: assert 'Kenapa benar' in txt
    print('skor mcq:', pg.inner_text('.pack:not([hidden]) .scoreline .sc'))
    # isian
    for i, qb in enumerate(qbs[len(mc['qs']):]):
        inp = qb.query_selector('input'); inp.fill(fl['qs'][i]['ans'][0] if i else 'zzz'); qb.query_selector('button').evaluate('e=>e.click()')
        assert qb.query_selector('.qa').inner_text().strip(), 'isian %d tanpa pembahasan' % i
    print('skor total:', pg.inner_text('#sumscore'))
    assert pg.inner_text('#sumscore') == 'Skor total %d dari %d' % (len(mc['qs']) - 1 + len(fl['qs']) - 1, len(mc['qs']) + len(fl['qs'])), 'skor tidak sesuai'
    # toggle furigana & terjemahan; romaji tidak boleh hilang
    pg.evaluate("location.hash='#pola'"); pg.wait_for_timeout(100)
    pr = pg.query_selector('.pack:not([hidden]) .c .pr:not(:empty)')
    for btn in pg.query_selector_all('[data-tog]'):
        btn.evaluate('e=>e.click()')
    assert pg.evaluate("document.body.classList.contains('nofg') && document.body.classList.contains('notr')")
    assert pr.is_visible(), 'romaji hilang saat toggle off'
    vis = pg.evaluate("(()=>{let n=0,v=0;document.querySelectorAll('.pack:not([hidden]) .c .pr').forEach(e=>{if(e.textContent.trim()){n++;if(e.offsetParent!==null&&getComputedStyle(e).display!=='none')v++}});return [n,v]})()")
    print('baris romaji (ada isi, terlihat):', vis); assert vis[0] == vis[1] and vis[0] > 0
    for btn in pg.query_selector_all('[data-tog]'):
        btn.evaluate('e=>e.click()')
    # writing
    pg.evaluate("location.hash='#writing'"); pg.wait_for_timeout(100)
    ta = pg.query_selector('textarea.wr')
    ta.fill('私の 部屋に ベッドと 机が あります。\n机の 上に 本と 時計が あります。\nベッドの 下に 猫が います。\n部屋に テレビは ありません。\n私の 部屋は 小さいですが、好きです。')
    oks = pg.evaluate("[...document.querySelectorAll('.pack:not([hidden]) ul.ck li')].map(l=>l.className)")
    print('cek mandiri:', oks); assert all(o == 'ok' for o in oks), oks
    ta.fill('hai'); oks = pg.evaluate("[...document.querySelectorAll('.pack:not([hidden]) ul.ck li')].map(l=>l.className)"); print('jawaban jelek:', oks); assert 'no' in oks
    ta.fill('机の 上に 本が あります。')
    pg.query_selector('.pack:not([hidden]) button.btn').evaluate('e=>e.click()'); pg.wait_for_timeout(200)
    clip = pg.evaluate('navigator.clipboard.readText()'); assert 'Jawaban saya:\n机の' in clip, clip[:200]
    print('salin ok,', len(clip), 'karakter')
    # kalimat vocab
    pg.evaluate("location.hash='#kalimat'"); pg.wait_for_timeout(200)
    tas = pg.query_selector_all('.pack:not([hidden]) textarea.wr'); print('soal kalimat:', len(tas)); assert len(tas) == 5
    kw = [it['sf'] for it in [bk for t in data['tabs'] for bk in t['blocks'] if bk['t'] == 'kalimat'][0]['items']]
    samples = {'台所': '母は 台所に います。', '窓': '窓の 外に 公園が あります。', '猫': 'ベッドの 下に 猫が います。', '広い': '私の 家の 庭は 広いです。', '時計': '時計は どこに ありますか。'}
    for ta, k in zip(tas, kw): ta.fill(samples[k])
    oks = pg.evaluate("[...document.querySelectorAll('.pack:not([hidden]) ul.ck li')].map(l=>l.className)"); print('kalimat cek:', oks); assert all(o == 'ok' for o in oks), oks
    pg.query_selector('.pack:not([hidden]) button.btn').evaluate('e=>e.click()'); pg.wait_for_timeout(200)
    clip = pg.evaluate('navigator.clipboard.readText()'); assert '台所' in clip and 'N5' in clip, clip[:300]; print('salin kalimat ok', len(clip))
    pg.query_selector('details.det summary').evaluate('e=>e.click()')
    pg.screenshot(path='/tmp/gw39_writing.png', full_page=False)
    for tab in ['pola', 'latihan']:
        pg.evaluate("location.hash='#%s'" % tab); pg.wait_for_timeout(100); pg.screenshot(path='/tmp/gw39_%s.png' % tab, full_page=True)
    ov = pg.evaluate("document.documentElement.scrollWidth - document.documentElement.clientWidth"); print('overflow horizontal px:', ov)
    b.close()
print('error JS:', errs if errs else 'tidak ada')
sys.exit(1 if errs else 0)
