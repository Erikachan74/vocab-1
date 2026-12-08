#!/usr/bin/env python3
"""Pembungkus buat_pdf.py: menambah render blok 'sent5' (5 kalimat dari vocab hari ini) tanpa mengubah tools/buat_pdf.py. Pakai: python3 en1209_pdf.py <html> ..."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import buat_pdf
BRANCH = r"""
      else if (b.t === 'sent5') {
        h += '<h3>' + b.title + '</h3><p><b>Tingkat:</b> ' + b.level + '</p><p>' + b.instr + '</p>';
        b.items.forEach((it, i) => {
          h += '<div class="qb pq"><p class="qline"><b>Soal ' + (i+1) + '.</b> <b>' + it.w + '</b> <i>' + it.ipa + ' · ' + it.pos + '</i> = ' + it.mean + '</p><p>Konteks: ' + it.ctx + '</p>' +
               '<div class="lines">' + '<div></div>'.repeat(2) + '</div>' +
               '<p><b>Contoh kalimat model:</b> ' + it.model + '<br><i>' + it.tr + '</i></p><p><b>Catatan pemakaian:</b> ' + it.note + '</p><p><b>Kesalahan umum:</b> ' + it.err + '</p></div>';
        });
      }
      else if (b.t === 'writing') {"""
assert "      else if (b.t === 'writing') {" in buat_pdf.JS_DATA
buat_pdf.JS_DATA = buat_pdf.JS_DATA.replace("      else if (b.t === 'writing') {", BRANCH, 1)
if __name__ == '__main__':
    sys.exit(buat_pdf.main(sys.argv[1:]))
