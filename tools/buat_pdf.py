#!/usr/bin/env python3
"""Buat PDF cetak untuk halaman kelas (Listening / Vocab / Grammar+Writing / Review).

Pakai:  python3 tools/buat_pdf.py <halaman.html> [<halaman2.html> ...]
Hasil:  <halaman>.pdf di folder yang sama.

Isi PDF: judul, transkrip/teks, kosakata, semua soal beserta opsi, KUNCI JAWABAN dan pembahasan tiap opsi,
daftar periksa pelafalan, tugas Writing (garis kosong + contoh jawaban + rubrik), footer sumber.
Audio, tombol, nav, dan skor disembunyikan. Warna (highlight per kata) ikut tercetak (print-color-adjust: exact)
dan teks berwarna dibuat tebal sedang supaya terbaca bila dicetak hitam putih.

Dua tipe halaman:
- bergaya data (script#data berisi JSON tabs/blocks: html, mcq, fill, pron, writing): dirender ulang statis dari JSON;
- bergaya Listening (div.qb[data-ans][data-why]): semua bagian dibuka, kunci dan alasan semua opsi ditambahkan.
Butuh: playwright (python) + Chromium.
"""
import os
import sys
from playwright.sync_api import sync_playwright

PRINT_CSS = r"""
@page{size:A4;margin:14mm 12mm}
*{-webkit-print-color-adjust:exact!important;print-color-adjust:exact!important}
html,body{background:#fff!important;color:#111!important;font-size:12px}
body{font-family:'Noto Sans','Noto Sans CJK SC','Noto Sans CJK JP','DejaVu Sans',sans-serif!important;line-height:1.45}
.wrap{max-width:none!important;padding:0!important;gap:10px!important}
audio,.tools,.tabs,nav,.btn,button.btn,.bar,.peek,.reset,.dl,a[download],p>a[download],.res,.mine,.how .no-print,.noprint{display:none!important}
.pack,.shared,.qa,.det>*{display:block}
.pack[hidden],.shared[hidden],.qa[hidden]{display:flex!important}
.card{box-shadow:none!important;border:1px solid #bbb!important;background:#fff!important;break-inside:auto;padding:10px 12px!important}
h1{font-size:20px!important;color:#111!important}h2{font-size:16px!important;color:#111!important}h3{font-size:14px!important;color:#111!important}h4{font-size:13px!important;color:#111!important}
.qb,.vc,.vc2,.prow,.gp,.exl,.turn,.pq{break-inside:avoid}
.o{background:#fff!important;border:1px solid #aaa!important;color:#111!important}
.o.key,.o.good{background:#e1f3e7!important;border:2px solid #17724a!important;color:#0b4a2d!important;font-weight:700}
.tw{overflow:visible!important}
table{font-size:11px!important}th{background:#1C3275!important;color:#fff!important}
tbody tr:nth-child(even){background:#f1f3f7!important}
.pk{display:inline!important}
.pack.ja-r .pk{display:inline!important}
.pack:not(.ja-r) .pr{display:none!important}
.tr{display:block!important}
.p{color:#444!important}
.g .h,.g .p{font-weight:600}
.g.w1 .h,.g.w1 .p,.hw.w1,.rw.w1 b,.rw.w1 .rdr,.rw.w1 .rda{color:var(--hl1)!important}
.g.w2 .h,.g.w2 .p,.hw.w2,.rw.w2 b,.rw.w2 .rdr,.rw.w2 .rda{color:var(--hl2)!important}
.g.w3 .h,.g.w3 .p,.hw.w3,.rw.w3 b,.rw.w3 .rdr,.rw.w3 .rda{color:var(--hl3)!important}
.g.w4 .h,.g.w4 .p,.hw.w4,.rw.w4 b,.rw.w4 .rdr,.rw.w4 .rda{color:var(--hl4)!important}
.g.w5 .h,.g.w5 .p,.hw.w5,.rw.w5 b,.rw.w5 .rdr,.rw.w5 .rda{color:var(--hl5)!important}
.g.w6 .h,.g.w6 .p,.hw.w6,.rw.w6 b,.rw.w6 .rdr,.rw.w6 .rda{color:var(--hl6)!important}
.g.w7 .h,.g.w7 .p,.hw.w7,.rw.w7 b,.rw.w7 .rdr,.rw.w7 .rda{color:var(--hl7)!important}
.g[class*=' w'] .h{font-weight:700!important}.g[class*=' w'] .p{font-weight:600!important}.hw{font-weight:700}
.kunci{font-weight:700;color:#0b4a2d;margin:4px 0}
.pdfsec{margin:8px 0 2px;font-size:15px;color:#111;border-bottom:2px solid #1C3275;padding-bottom:2px}
.pdfwhy{margin:4px 0 0 0;padding-left:1.1rem}
.pdfwhy li{margin:2px 0}
.lines{display:flex;flex-direction:column;gap:20px;margin:8px 0 10px}
.lines div{border-bottom:1px solid #777;height:18px}
.box{border:1px dashed #999;padding:6px 8px;margin:4px 0}
.ck li{list-style:none}
footer.ft,.ft{display:block!important;color:#333!important;font-size:10px;margin-top:10px;border-top:1px solid #999;padding-top:6px}
"""

JS_DATA = r"""
() => {
  const el = document.getElementById('data');
  if (!el) return 'nodata';
  const D = JSON.parse(el.textContent);
  const L = 'ABCDEFGH';
  const esc = s => String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;');
  const main = document.getElementById('main');
  let h = '';
  D.tabs.forEach(t => {
    h += '<section class="pack" style="display:flex;flex-direction:column;gap:10px"><h2 class="pdfsec">' + t.label + '</h2>';
    t.blocks.forEach(b => {
      if (b.t === 'sumry') return;
      h += '<div class="card">';
      if (b.t === 'html') h += b.html;
      else if (b.t === 'mcq') {
        h += '<h3>' + b.title + '</h3>';
        b.qs.forEach((q, i) => {
          h += '<div class="qb pq"><p class="qline"><b>Soal ' + (i+1) + '.</b> ' + q.q + '</p><div class="opts" style="padding-left:0">';
          q.opts.forEach((o, k) => { h += '<div class="o ' + (k === q.ans ? 'key' : '') + '"><span class="L">' + L[k] + '</span><span class="ot">' + o + (k === q.ans ? ' &nbsp;✓' : '') + '</span></div>'; });
          h += '</div><p class="kunci">Kunci jawaban: ' + L[q.ans] + '</p><ul class="pdfwhy">';
          q.why.forEach((w, k) => { h += '<li><b>' + L[k] + (k === q.ans ? ' (benar)' : ' (salah)') + '.</b> ' + w + '</li>'; });
          h += '</ul>' + (q.tip ? '<p><b>Tip:</b> ' + q.tip + '</p>' : '') + '</div>';
        });
      }
      else if (b.t === 'fill') {
        h += '<h3>' + b.title + '</h3>';
        if (b.bank) h += '<p>' + b.bank.join(' · ') + '</p>';
        b.qs.forEach((q, i) => {
          h += '<div class="qb pq"><p class="qline"><b>Soal ' + (i+1) + '.</b> ' + q.q.replace(/___/g, '________') + (q.hint ? ' <i>(' + q.hint + ')</i>' : '') + '</p>' +
               '<p class="kunci">Jawaban: ' + q.show + '</p><p><b>Alasan dan contoh:</b> ' + q.e + '</p>' + (q.tip ? '<p><b>Tip:</b> ' + q.tip + '</p>' : '') + '</div>';
        });
      }
      else if (b.t === 'pron') {
        h += '<h3>' + b.title + '</h3>';
        (b.items || []).forEach(it => {
          const rd = (it.rd || []).map(x => '<li class="rw' + (x[3] ? ' w' + x[3] : '') + '"><b>' + x[0] + '</b> <span class="rdr">' + x[1] + '</span>' + (x[2] ? ' = <span class="rda">' + x[2] + '</span>' : '') + '</li>').join('');
          h += '<div class="prow pq"><p><b>' + it.w + '</b> · ' + it.m + '</p>' + (rd ? '<ul>' + rd + '</ul>' : '') + (it.n ? '<p>' + it.n + '</p>' : '') + '</div>';
        });
        if (b.check) {
          h += '<h3>Daftar periksa pelafalan (dicentang sendiri)</h3><ul class="ck">' + b.check.map(c => '<li>☐ ' + c + '</li>').join('') + '</ul>';
        }
      }
      else if (b.t === 'kalimat') {
        h += '<h3>' + b.title + '</h3><p><b>Tingkat:</b> ' + b.level + '</p><p>' + b.intro + '</p>';
        (b.items || []).forEach((it, i) => {
          h += '<div class="qb pq"><p class="qline"><b>Soal ' + (i+1) + ' dari ' + b.items.length + '.</b></p><div class="zhq">' + it.wh + '</div>' +
               '<p>Konteks: ' + it.ctx + '</p><div class="lines">' + '<div></div>'.repeat(3) + '</div>' +
               '<h4>Contoh kalimat model</h4><div class="box">' + it.model + '</div>' +
               '<p><b>Catatan:</b> ' + it.note + '</p><p><b>Kesalahan umum:</b> ' + it.err + '</p></div>';
        });
      }
      else if (b.t === 'writing') {
        h += '<h3>' + b.title + '</h3><p><b>Tingkat:</b> ' + b.level + '</p><p><b>Soal:</b> ' + b.prompt + '</p>';
        h += '<div class="lines">' + '<div></div>'.repeat(14) + '</div>';
        h += '<h4>Contoh jawaban model</h4><div class="box">' + b.model + '</div>';
        h += '<h4>Rubrik</h4><ul>' + b.rubric.map(r => '<li>' + r + '</li>').join('') + '</ul>';
        if (b.checks) h += '<h4>Cek mandiri (otomatis di halaman)</h4><ul>' + b.checks.map(c => '<li>' + c.label + '</li>').join('') + '</ul>';
      }
      h += '</div>';
    });
    h += '</section>';
  });
  main.innerHTML = h;
  document.body.classList.remove('nopy', 'notr');
  return 'data';
}
"""

JS_LISTEN = r"""
() => {
  const L = 'ABCDEFGH';
  document.querySelectorAll('.pack').forEach(p => { p.hidden = false; });
  document.querySelectorAll('.shared,.qa').forEach(e => { e.hidden = false; });
  document.querySelectorAll('.qb[data-ans]').forEach(qb => {
    const ans = parseInt(qb.getAttribute('data-ans'), 10);
    const os = qb.querySelectorAll('.o');
    if (os[ans]) os[ans].classList.add('key');
    let why = [];
    try { why = JSON.parse(qb.getAttribute('data-why')); } catch (e) {}
    const qa = qb.querySelector('.qa');
    const d = document.createElement('div');
    d.className = 'blk';
    let h = '<p class="kunci">Kunci jawaban: ' + L[ans] + '</p><p class="pill">Pembahasan semua opsi</p><ul class="pdfwhy">';
    let whyh = null;
    try { if (qb.hasAttribute('data-whyh')) whyh = JSON.parse(qb.getAttribute('data-whyh')); } catch (e) {}
    why.forEach((w, k) => {
      let body;
      if (whyh && whyh[k]) body = whyh[k];
      else { const t = document.createElement('span'); t.textContent = w; body = t.innerHTML; }
      h += '<li><b>' + L[k] + (k === ans ? ' (benar)' : ' (salah)') + '.</b> ' + body + '</li>';
    });
    h += '</ul>';
    d.innerHTML = h;
    if (qa) qa.insertBefore(d, qa.firstChild);
    qb.querySelectorAll('.mine').forEach(m => m.remove());
  });
  return 'listen';
}
"""


def render(page, path):
    page.goto('file://' + os.path.abspath(path))
    page.wait_for_timeout(500)
    page.add_style_tag(content=PRINT_CSS)
    kind = page.evaluate(JS_DATA)
    if kind == 'nodata':
        kind = page.evaluate(JS_LISTEN)
    page.emulate_media(media='print', color_scheme='light')
    page.evaluate("document.documentElement.setAttribute('data-theme','light')")
    page.wait_for_timeout(300)
    out = os.path.splitext(path)[0] + '.pdf'
    page.pdf(path=out, format='A4', print_background=True,
             margin={'top': '14mm', 'bottom': '14mm', 'left': '12mm', 'right': '12mm'})
    return kind, out


def main(paths):
    if not paths:
        print(__doc__)
        return 2
    with sync_playwright() as p:
        b = p.chromium.launch()
        for path in paths:
            ctx = b.new_context(viewport={'width': 820, 'height': 1100}, color_scheme='light')
            pg = ctx.new_page()
            pg.route('**/*', lambda r: r.continue_() if r.request.url.startswith('file:') else r.abort())
            errs = []
            pg.on('pageerror', lambda e: errs.append(str(e)))
            kind, out = render(pg, path)
            print('OK', kind, out, os.path.getsize(out) // 1024, 'KB', ('JS-ERR ' + '; '.join(errs)) if errs else '')
            ctx.close()
        b.close()
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
