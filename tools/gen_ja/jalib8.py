"""Jepang aturan 7 Des 2026 (bacaan selalu di bawah teks): furigana kana di ATAS kata berkanji (bisa dimatikan),
romaji SELALU tampil di BAWAH tiap kata (kanji, hiragana, katakana, romaji). Dibangun di atas jalib.Sent (DSL sama).
Pakai: from jalib8 import Sent8, JA8_CSS ; Sent8(dsl, fix=FIX).glyph()  -> HTML (pakai CSS JA8_CSS + HL_CSS).
DSL: 'surface' (cari LEX/PLAIN/KANAONLY di jalib) | 'surface|romaji' (kana saja) | 'surface|kana|romaji' (berkanji)."""
import re, os, sys
sys.path.insert(0, os.path.dirname(__file__))
import jalib
from jalib import Sent, PUNCT, PLAIN, LEX, KANAONLY, HL_CSS  # noqa

KANJI = re.compile(r'[一-鿿々]')

JA8_CSS = """
/* Jepang: furigana di atas kanji (toggle), romaji selalu di bawah (tidak bisa dimatikan) */
.c .fg{font-size:.55em;line-height:1.1;color:var(--muted);font-weight:500;min-height:1.1em;white-space:nowrap}
.c .h{order:2}.c .fg{order:1}.c .p{order:3}
.nofg .fg{visibility:hidden}
.c .p .pr{display:block!important}
.c .p .pk{display:none!important}
.pack .c .p .pr,body .pack .g .c .p .pr{display:block!important}
.pack .c .p .pk{display:none!important}
.g.w1 .fg,.g.w2 .fg,.g.w3 .fg,.g.w4 .fg,.g.w5 .fg,.g.w6 .fg,.g.w7 .fg{font-weight:600}
.g.w1 .fg{color:var(--hl1)}.g.w2 .fg{color:var(--hl2)}.g.w3 .fg{color:var(--hl3)}.g.w4 .fg{color:var(--hl4)}.g.w5 .fg{color:var(--hl5)}.g.w6 .fg{color:var(--hl6)}.g.w7 .fg{color:var(--hl7)}
.rdc{display:inline-flex;flex-direction:column;align-items:center;vertical-align:top;line-height:1.25;margin-right:.35em}
.rdc .rdr{font-size:.8em}
@media print{*{-webkit-print-color-adjust:exact;print-color-adjust:exact}.nofg .fg{visibility:visible}}
"""


class Sent8(Sent):
    def glyph(self):
        h = []
        for t in self.toks:
            if t['punct']:
                cell = '<span class="c"><span class="fg">&nbsp;</span><span class="h">%s</span><span class="p"><span class="pr">&nbsp;</span></span></span>' % t['sf']
                if h: h[-1] = h[-1][:-len('</span>')] + cell + '</span>'
                else: h.append('<span class="g">' + cell + '</span>')
                continue
            cls = 'g' + (' w%d' % t['col'] if t['col'] else '')
            fg = t['kana'] if (t['kana'] and KANJI.search(t['sf'])) else '&nbsp;'
            h.append('<span class="%s"><span class="c"><span class="fg">%s</span><span class="h">%s</span><span class="p"><span class="pr">%s</span></span></span></span>' % (cls, fg, t['sf'], t['ro']))
        return ''.join(h)
