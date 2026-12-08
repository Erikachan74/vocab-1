"""Pembungkus buat_pdf.py: menambah dukungan blok 'kalimat' (5 soal buat kalimat dari vocab) tanpa mengubah buat_pdf.py. Pakai: python3 pdf_zh1209.py <html> ..."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import buat_pdf
KAL = r"""else if (b.t === 'kalimat') {
        h += '<h3>' + b.title + '</h3><p><b>Tingkat:</b> ' + b.level + '</p><p>' + b.intro + '</p>';
        b.items.forEach((it, i) => {
          h += '<div class="qb pq"><p class="qline"><b>Soal ' + (i + 1) + '.</b> <span class="zhq">' + it.wh + '</span></p><p>Konteks: ' + it.ctx + '</p><div class="lines">' + '<div></div>'.repeat(2) + '</div><h4>Contoh kalimat model</h4><div class="box">' + it.model + '</div><p><b>Catatan pemakaian:</b> ' + it.note + '</p><p><b>Kesalahan umum:</b> ' + it.err + '</p></div>';
        });
      }
      else if (b.t === 'writing') {"""
old = "else if (b.t === 'writing') {"
assert old in buat_pdf.JS_DATA
buat_pdf.JS_DATA = buat_pdf.JS_DATA.replace(old, KAL, 1)
if __name__ == '__main__':
    sys.exit(buat_pdf.main(sys.argv[1:]))
