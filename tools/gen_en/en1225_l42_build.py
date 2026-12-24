# -*- coding: utf-8 -*-
import sys, os, re, json, html
sys.path.insert(0, os.path.dirname(__file__))
from en1225_l42_data import STORIES, DIALOGS, CLIPS, GRAMMAR, VOCAB

ROOT = '/home/claude/clone-C'
OUT = ROOT + '/listening-42/2026-12/listening-42_jumat_25_12_2026.html'
SRC = ROOT + '/listening-14/2026-12/listening-14_senin_7_12_2026.html'
LET = 'ABCD'
e = html.escape
def ea(s): return html.escape(s, quote=True)

def qb(n, q):
    why = []
    for i, w in enumerate(q['why']): why.append(w)
    opts = ''.join('<button type="button" class="o" data-i="%d"><span class="L">%s</span><span class="ot">%s</span></button>' % (i, LET[i], e(o)) for i, o in enumerate(q['o']))
    ex = ''.join('<li>“%s” = %s</li>' % (e(a), e(b)) for a, b in q['ex'])
    tp = ''.join('<li>%s</li>' % e(t) for t in q['tip'])
    return ('<div class="qb" data-why="%s" data-ans="%d"><p class="qline"><span class="qn" lang="id">Soal %d</span><span class="qx">%s</span></p>'
            '<div class="opts" style="padding-left:0">%s</div><span class="res" aria-live="polite" lang="id">Belum dijawab</span>'
            '<div class="qa" lang="id" hidden><span class="chip">Jenis soal: %s</span><div class="blk mine" hidden><p class="pill">Kenapa pilihanmu salah</p><p class="minetx"></p></div>'
            '<div class="blk"><p class="pill">Jawaban benar</p><p>%s Jawaban benar: %s.</p></div>'
            '<div class="blk"><p class="pill">Contoh</p><ul>%s</ul></div>'
            '<div class="blk"><p class="pill">Tip</p><ul>%s</ul></div></div></div>') % (
        ea(json.dumps(why, ensure_ascii=False)), q['a'], n, e(q['q']), opts, e(q['kind']), e(q['right']), LET[q['a']], ex, tp)

def card(title, desc, aud, qs, start):
    h = '<div class="card quizbox2"><header><h2 lang="id">%s</h2><p class="sub" lang="id">%s</p></header>' % (e(title), e(desc))
    h += '<audio controls preload="metadata" src="audio/%s"></audio><p><a href="audio/%s" download lang="id">Unduh mp3</a></p>' % (aud, aud)
    for i, q in enumerate(qs): h += qb(start + i, q)
    return h + '</div>'

def transcript():
    h = '<div class="card"><h3 lang="id">Transkrip</h3>'
    for k, s in enumerate(STORIES, 1):
        h += '<h4 lang="id">Cerita %d · %s</h4><div class="turns">' % (k, e(s['title'].split(': ', 1)[1]))
        h += '<div class="turn n"><div class="who">Narrator</div><div class="say">%s</div></div>' % e(s['intro'])
        for en, idn in s['paras']:
            h += '<div class="turn m"><div class="who">%s</div><div class="say">%s<div class="gloss tr" lang="id">%s</div></div></div>' % ('Story', e(en), e(idn))
        h += '</div>'
    for k, d in enumerate(DIALOGS, 1):
        h += '<h4 lang="id">Dialog %d · %s</h4><div class="turns">' % (k, e(d['topic']))
        for sp, en, idn in d['lines']:
            h += '<div class="turn %s"><div class="who">%s</div><div class="say">%s<div class="gloss tr" lang="id">%s</div></div></div>' % ('m' if sp == 'f' else 'l', 'Woman' if sp == 'f' else 'Man', e(en), e(idn))
        h += '</div>'
    for k, c in enumerate(CLIPS, 1):
        h += '<h4 lang="id">Klip %d · %s</h4><div class="turns">' % (k, e(c['topic']))
        for sp, en, idn in c['lines']:
            h += '<div class="turn %s"><div class="who">%s</div><div class="say">%s<div class="gloss tr" lang="id">%s</div></div></div>' % ('m' if sp == 'f' else 'l', 'Woman' if sp == 'f' else 'Man', e(en), e(idn))
        h += '</div>'
    return h + '</div>'

def grammar():
    h = '<div class="card"><h3 lang="id">Grammar</h3><div class="exs" style="gap:12px">'
    for g in GRAMMAR:
        exs = ''.join('<div class="exl"><div>%s</div><div class="gloss tr" lang="id">%s</div></div>' % (e(a), e(b)) for a, b in g['ex'])
        h += '<article class="gp"><h4 class="gph">%s</h4><p class="mean" lang="id">%s</p><div class="exs">%s</div><p class="note" lang="id">%s</p></article>' % (e(g['h']), g['mean'], exs, g['note'])
    return h + '</div></div>'

def vocab():
    rows = ''.join('<tr><td class="w">%s</td><td>%s</td><td class="mn" lang="id">%s</td></tr>' % (e(w), e(p), e(m)) for w, p, m in VOCAB)
    return '<div class="card"><h3 lang="id">Vocabulary</h3><div class="tw"><table><thead><tr><th>Word</th><th>IPA</th><th>Arti</th></tr></thead><tbody>%s</tbody></table></div></div>' % rows

def build():
    s = open(SRC, encoding='utf-8').read()
    s = re.sub(r'<title>.*?</title>', '<title>Listening 42 Short Conversation · Inggris B2</title>', s, 1)
    s = s.replace('l14-en', 'l42-en')
    a = s.index('<main class="wrap">'); b = s.index('</main>')
    head = ('<main class="wrap">\n  <div style="display:flex;flex-direction:column;gap:10px">\n    <h1>Listening 42: Short Conversation · Inggris B2</h1>\n'
      '    <p class="sub" lang="id">Fase 1, Jumat 25 Desember 2026. Tema: kesehatan masyarakat, kesehatan mental, dan akses layanan kesehatan (public health, mental wellbeing, and access to healthcare). Format 25 soal. Bagian A: tiga cerita berbeda, masing-masing lima soal (tiga tersurat, dua tersirat). Bagian B: lima dialog singkat, satu soal per dialog. Bagian C: lima klip pendek (10-15 detik), satu soal per klip. Level B2 ke atas. Terjemahan Indonesia ada di transkrip.</p>\n'
      '    <ol class="how" lang="id">\n      <li>Putar audio tiap kartu (cerita dan dialog diputar dua kali), lalu jawab soalnya. Boleh diputar ulang.</li>\n'
      '      <li>Setelah menjawab, pembahasan terbuka: alasan pilihanmu bila salah, jawaban benar, contoh, dan tip. Skor dihitung dari 25. Transkrip, grammar, dan vocabulary terbuka setelah semua soal dijawab.</li>\n    </ol>\n'
      '    <div class="tools"><button type="button" class="btn" data-tog="notr" data-l="Terjemahan" aria-pressed="true">Terjemahan: On</button></div>\n  </div>\n')
    pack = '<section class="pack" id="l42-en" lang="en">'
    n = 1
    for k, st in enumerate(STORIES, 1):
        pack += card('Bagian A · Cerita %d: %s' % (k, st['title'].split(': ', 1)[1]), st['topic'] + ' Audio berisi cerita yang diputar dua kali.', 'l42-en-%s.mp3' % st['id'], st['qs'], n)
        n += 5
    for k, d in enumerate(DIALOGS, 1):
        pack += card('Bagian B · Dialog %d: %s' % (k, d['topic']), 'Dialog singkat diputar dua kali, lalu pertanyaan dan pilihan dibacakan.', 'l42-en-%s.mp3' % d['id'], [d['q']], n)
        n += 1
    for k, c in enumerate(CLIPS, 1):
        pack += card('Bagian C · Klip %d: %s' % (k, c['topic']), 'Klip pendek sekitar 10-15 detik, diputar sekali (boleh diputar ulang). Pertanyaan dan pilihan ada di layar, tidak dibacakan.', 'l42-en-%s.mp3' % c['id'], [c['q']], n)
        n += 1
    pack += ('<div class="card"><div class="bar"><span class="score" aria-live="polite" lang="id">Belum dijawab</span><span style="display:flex;gap:8px;flex-wrap:wrap">'
             '<button type="button" class="btn peek" lang="id">Lihat semua pembahasan</button><button type="button" class="btn reset" lang="id">Ulangi</button></span></div></div>')
    pack += '<div class="shared" hidden>' + transcript() + grammar() + vocab() + '</div></section>\n'
    foot = ('  <footer class="ft" lang="id">Sumber/acuan: CEFR B2 sampai C1 (Cambridge English Profile; topik public health, mental wellbeing, dan access to healthcare; grammar: reporting passives, inversi untuk penekanan, dan klausa konsesi). '
            'Tiga cerita, lima dialog, dan lima klip pendek dibuat sendiri dengan bantuan Claude. Audio: Kokoro TTS, suara bawaan af_heart (narator dan penutur wanita) dan am_adam (penutur pria).</footer>\n')
    s = s[:a] + head + pack + foot + s[b:]
    s = s.replace('</style>', '.blk[hidden]{display:none}\n</style>', 1)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    open(OUT, 'w', encoding='utf-8').write(s)
    print('ok', OUT, len(s))
if __name__ == '__main__':
    build()
