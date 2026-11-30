"""Audit: setelah semua soal dijawab (salah & benar), tidak boleh ada markup mentah di teks yang terlihat."""
import sys, re
from playwright.sync_api import sync_playwright
BAD=re.compile(r'<\s*/?\s*(span|div|p|b|br|ul|li|ruby|rt)\b|class\s*=\s*["\']|&nbsp;|&amp;|&lt;|&gt;|&quot;|\{[ぁ-んァ-ン]+\}|\[[a-zāáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜ]+\]')
bad=[]
with sync_playwright() as p:
    b=p.chromium.launch()
    for path in sys.argv[1:]:
        pg=b.new_page(viewport={'width':380,'height':800}); pg.goto('file://'+path); pg.wait_for_timeout(300)
        pg.route('**/*',lambda r: r.continue_() if r.request.url.startswith('file:') else r.abort())
        def scan(tag):
            t=pg.evaluate("document.body.innerText")
            m=BAD.search(t)
            if m: bad.append((path.split('/')[-1],tag,t[max(0,m.start()-40):m.end()+40].replace('\n',' ')))
        tabs=pg.query_selector_all('#tabs a') or [None]
        for ti,t in enumerate(tabs):
            if t: t.evaluate('e=>e.click()'); pg.wait_for_timeout(60)
            for qb in pg.query_selector_all('.pack:not([hidden]) .qb'):
                opts=qb.query_selector_all('.o')
                if opts:
                    ans=qb.get_attribute('data-ans')
                    pick=0
                    if ans is not None and int(ans)==0: pick=1   # sengaja pilih yang salah
                    opts[pick].evaluate('e=>e.click()')
                inp=qb.query_selector('input[type=text]')
                if inp:
                    inp.fill('zzz'); qb.query_selector('button').evaluate('e=>e.click()')
            scan('tab%d'%ti)
            for btn in pg.query_selector_all('.pack:not([hidden]) .peek'):
                btn.evaluate('e=>e.click()')
            scan('tab%d-peek'%ti)
        pg.close()
for x in bad: print('BAD',x)
print('raw-markup audit:', 'GAGAL %d'%len(bad) if bad else 'bersih')
sys.exit(1 if bad else 0)
