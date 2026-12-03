"""Generator halaman Mandarin berhighlight (dibuat 4 Des 2026). Kalimat ditulis per kata: 'kata kata|pinyin ...'."""
import re, json, html

PUNCT = set("，。！？、：；“”（）")
PLAIN = set("的了吗呢吧啊")           # partikel: warna teks biasa
LEX = {}                              # hanzi -> pinyin (diisi dari file isi)
FIX = {}                              # kata kunci kelas -> nomor warna 1..7
NCOL = 7

HL_CSS = """
/* highlight warna per kata (Mandarin) */
:root{--hl1:#c0392b;--hl2:#1f62b0;--hl3:#2a7a2f;--hl4:#b05a00;--hl5:#7b3fa0;--hl6:#00756a;--hl7:#ad1457}
@media (prefers-color-scheme: dark){:root:not([data-theme="light"]){--hl1:#ff8a80;--hl2:#82b1ff;--hl3:#8be08f;--hl4:#ffb74d;--hl5:#d7a3e8;--hl6:#4dd0c4;--hl7:#f48fb1}}
:root[data-theme="dark"]{--hl1:#ff8a80;--hl2:#82b1ff;--hl3:#8be08f;--hl4:#ffb74d;--hl5:#d7a3e8;--hl6:#4dd0c4;--hl7:#f48fb1}
.g.w1 .h,.g.w1 .p,.hw.w1{color:var(--hl1)}.g.w2 .h,.g.w2 .p,.hw.w2{color:var(--hl2)}.g.w3 .h,.g.w3 .p,.hw.w3{color:var(--hl3)}
.g.w4 .h,.g.w4 .p,.hw.w4{color:var(--hl4)}.g.w5 .h,.g.w5 .p,.hw.w5{color:var(--hl5)}.g.w6 .h,.g.w6 .p,.hw.w6{color:var(--hl6)}.g.w7 .h,.g.w7 .p,.hw.w7{color:var(--hl7)}
.g[class*=" w"] .h{font-weight:700}.g[class*=" w"] .p{font-weight:600}.hw{font-weight:700}
.rw.w1 b,.rw.w1 .rdr,.rw.w1 .rda{color:var(--hl1)}.rw.w2 b,.rw.w2 .rdr,.rw.w2 .rda{color:var(--hl2)}.rw.w3 b,.rw.w3 .rdr,.rw.w3 .rda{color:var(--hl3)}.rw.w4 b,.rw.w4 .rdr,.rw.w4 .rda{color:var(--hl4)}.rw.w5 b,.rw.w5 .rdr,.rw.w5 .rda{color:var(--hl5)}.rw.w6 b,.rw.w6 .rdr,.rw.w6 .rda{color:var(--hl6)}.rw.w7 b,.rw.w7 .rdr,.rw.w7 .rda{color:var(--hl7)}
.rw[class*=" w"] .rdr,.rw[class*=" w"] .rda{font-weight:600}
.gph .g[class*=" w"] .h{font-weight:700}
@media print{*{-webkit-print-color-adjust:exact;print-color-adjust:exact}}
"""


class Sent:
    def __init__(self, dsl):
        self.dsl = dsl
        toks = []
        for t in dsl.split():
            if '|' in t:
                hz, py = t.split('|', 1)
                py = py.replace('_', ' ')
            else:
                hz, py = t, None
            if hz in PUNCT:
                toks.append(dict(hz=hz, py=None, col=None, punct=True)); continue
            if py is None:
                if hz not in LEX: raise KeyError('LEX tidak punya: ' + hz + ' dalam ' + dsl)
                py = LEX[hz]
            if len(py.split()) != len(hz) and not (len(hz) == 1):
                raise ValueError('suku kata tidak cocok: %s %s' % (hz, py))
            if len(py.split()) != len(hz): raise ValueError('suku kata tidak cocok: %s %s' % (hz, py))
            toks.append(dict(hz=hz, py=py, col=None, punct=False, plain=(hz in PLAIN)))
        used = {FIX[t['hz']] for t in toks if not t['punct'] and not t.get('plain') and t['hz'] in FIX}
        free = [c for c in range(1, NCOL + 1) if c not in used] or list(range(1, NCOL + 1))
        k = 0
        for t in toks:
            if t['punct'] or t.get('plain'): continue
            if t['hz'] in FIX: t['col'] = FIX[t['hz']]
            else:
                t['col'] = free[k % len(free)]; k += 1
        self.toks = toks

    @property
    def hz(self):
        return ''.join(t['hz'] for t in self.toks)

    @property
    def py(self):
        out = []
        for t in self.toks:
            if t['punct']:
                p = {'，':',','。':'.','！':'!','？':'?','、':',','：':':','；':';','“':'"','”':'"'}.get(t['hz'], t['hz'])
                if out: out[-1] += p
                else: out.append(p)
            else: out.append(t['py'])
        s = ' '.join(out)
        s = s[0].upper() + s[1:] if s else s
        return s

    def glyph(self):
        h = []
        for t in self.toks:
            if t['punct']:
                h.append('<span class="g"><span class="c"><span class="h">%s</span><span class="p">&nbsp;</span></span></span>' % t['hz']); continue
            cls = 'g' + (' w%d' % t['col'] if t['col'] else '')
            cs = ''.join('<span class="c"><span class="h">%s</span><span class="p">%s</span></span>' % (c, p) for c, p in zip(t['hz'], t['py'].split()))
            h.append('<span class="%s">%s</span>' % (cls, cs))
        return ''.join(h)

    def tr(self, text):
        """Terjemahan berwarna: {kata:arti} -> arti diberi warna kata itu."""
        used = set()

        def rep(m):
            key, txt = m.group(1), m.group(2)
            for i, t in enumerate(self.toks):
                if t['hz'] == key and i not in used and t['col']:
                    used.add(i)
                    return '<span class="hw w%d">%s</span>' % (t['col'], txt)
            raise KeyError('kunci terjemahan tidak ketemu: %s dalam %s' % (key, self.dsl))
        return re.sub(r'\{([^:{}]+):([^{}]+)\}', rep, text)

    def tr_plain(self, text):
        return re.sub(r'\{([^:{}]+):([^{}]+)\}', r'\2', text)


def word(hz, py=None):
    """Satu kata saja (kartu/tabel)."""
    return Sent(hz if py is None else hz + '|' + py.replace(' ', '_'))


def hw(hz, text=None, py=None):
    """Teks Indonesia/pinyin berwarna sama dengan kata kunci hz."""
    s = word(hz, py)
    col = s.toks[0]['col']
    return '<span class="hw w%d">%s</span>' % (col, text if text is not None else s.toks[0]['py'])


def ex(sent, trans):
    """' Contoh: <glyph> (pinyin) = terjemahan'  (HTML)"""
    return 'Contoh: %s (%s) = %s' % (sent.glyph(), sent.py, sent.tr(trans))


def ex_plain(sent, trans):
    return 'Contoh: %s (%s) = %s' % (sent.hz, sent.py, sent.tr_plain(trans))


def jdump(o):
    return json.dumps(o, ensure_ascii=False).replace('</', '<\\/')


def esc_attr(s):
    return html.escape(s, quote=True)


def shell_data_page(shell_path, out_path, title, h1, sub, how, footer, data, tools_html=None):
    s = open(shell_path, encoding='utf-8').read()
    s = re.sub(r'<title>.*?</title>', '<title>%s</title>' % html.escape(title), s, 1, flags=re.S)
    # header block
    m = re.search(r'<div class="tools">.*?</div>', s, re.S)
    tools = m.group(0)
    head = ('<main class="wrap">\n  <div style="display:flex;flex-direction:column;gap:10px">\n    <h1>%s</h1>\n    <p class="sub" lang="id">%s</p>\n    <ol class="how" lang="id">%s</ol>\n    %s\n  </div>\n  ' %
            (html.escape(h1), sub, ''.join('<li>%s</li>' % x for x in how), tools))
    a = s.index('<main class="wrap">')
    b = s.index('<nav class="tabs"')
    s = s[:a] + head + s[b:]
    s = re.sub(r'<footer class="ft".*?</footer>', lambda _: '<footer class="ft" lang="id">%s</footer>' % footer, s, 1, flags=re.S)
    s = re.sub(r'<script type="application/json" id="data">.*?</script>', lambda _: '<script type="application/json" id="data">%s</script>' % jdump(data), s, 1, flags=re.S)
    s = s.replace('</style>', HL_CSS + '</style>', 1)
    open(out_path, 'w', encoding='utf-8').write(s)


def kw(text):
    """{hz:teks} -> teks berwarna sesuai warna tetap kata kunci hz (HTML)."""
    def rep(m):
        hz, t = m.group(1), m.group(2)
        c = FIX.get(hz)
        return '<span class="hw w%d">%s</span>' % (c, t) if c else t
    return re.sub(r'\{([^:{}]+):([^{}]+)\}', rep, text)


def kw_plain(text):
    return re.sub(r'\{([^:{}]+):([^{}]+)\}', r'\2', text)


def head_glyphs(sents, sep=' / '):
    return sep.join(s.glyph() for s in sents)
