"""Bangun halaman Listening-15 (Mandarin HSK 1, Selasa 8 Des 2026): 20 soal."""
import sys, os, re, json, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zhlib
from zhlib import *
import zh1208_l_lex
import zh1208_l_data as D
from zh1208_l_lex import S, auto_tr, rich
ROOT = '/home/claude/vocab-1'
OUT = ROOT + '/listening-15/2026-12/listening-15_selasa_8_12_2026.html'
LET = 'ABCD'
SPK = {'m': 'm', 'l': 'l'}


def plain_ex(sent, tr): return '%s (%s) = %s' % (sent.hz, sent.py, tr)


def qb(i, q):
    why_h, why_p = [], []
    for reason, es, et in q['why']:
        e = S(es)
        why_p.append('%s Contoh: %s' % (reason, plain_ex(e, et)))
        why_h.append('%s Contoh: %s (%s) = %s' % (rich(reason), e.glyph(), e.py, auto_tr(e, et)))
    ans = q['ans']
    e_ok = S(q['why'][ans][1]); t_ok = q['why'][ans][2]
    e2 = S(q['ex2'][0]); t2 = q['ex2'][1]
    ob = ''.join('<button type="button" class="o" data-i="%d"><span class="L">%s</span><span class="ot zhq">%s</span></button>' % (k, LET[k], S(o).glyph()) for k, o in enumerate(q['opts']))
    return ('<div class="qb" data-why="%s" data-whyh="%s" data-ans="%d"><p class="qline zhq"><span class="qn" lang="id">Soal %d</span><span class="qx">%s</span></p>'
            '<div class="opts" style="padding-left:0">%s</div><span class="res" aria-live="polite" lang="id">Belum dijawab</span>'
            '<div class="qa" lang="id" hidden><span class="chip">Jenis soal: %s</span><div class="blk mine" hidden><p class="pill">Kenapa pilihanmu salah</p><p class="minetx"></p></div>'
            '<div class="blk"><p class="pill">Jawaban benar</p><p>%s</p></div>'
            '<div class="blk"><p class="pill">Contoh</p><ul><li>%s (%s) = %s</li><li>%s (%s) = %s</li></ul></div>'
            '<div class="blk"><p class="pill">Tip</p><ul><li>%s</li><li>%s</li></ul></div></div></div>') % (
        esc_attr(json.dumps(why_p, ensure_ascii=False)), esc_attr(json.dumps(why_h, ensure_ascii=False)), ans, i + 1, S(q['q']).glyph(), ob, q['kind'],
        rich(q['right']), e_ok.glyph(), e_ok.py, auto_tr(e_ok, t_ok), e2.glyph(), e2.py, auto_tr(e2, t2), rich(q['tips'][0]), rich(q['tips'][1]))


def cards():
    h = ''; n = 0
    NAMES = ['Cerita 1', 'Cerita 2', 'Cerita 3']
    for gi, (gid, qs) in enumerate(D.GROUPS):
        if gid.startswith('s'):
            sid, title, spk, desc, ss = D.STORIES[gi]
            head = 'Bagian A · %s: %s' % (NAMES[gi], title)
            sub = '%s Audio: narator membuka, cerita diputar dua kali dengan jeda antarkalimat, lalu lima pertanyaan dibacakan (pilihan jawaban dibacakan 一, 二, 三, 四 = A, B, C, D).' % desc
            f = 'audio/l15-zh-%s.mp3' % gid
        else:
            k = int(gid[1]) - 1
            sid, title, desc, ls = D.DIALOGS[k]
            head = 'Bagian B · Dialog %d: %s' % (k + 1, title)
            sub = '%s Dialog 2-4 baris diputar dua kali, lalu satu pertanyaan dibacakan.' % desc
            f = 'audio/l15-zh-%s.mp3' % gid
        body = ''.join(qb(n + j, q) for j, q in enumerate(qs)); n += len(qs)
        h += ('<div class="card quizbox2"><header><h2 lang="id">%s</h2><p class="sub" lang="id">%s</p></header>'
              '<audio controls preload="metadata" src="%s"></audio><p class="sub" lang="id"><a href="%s" download>Unduh mp3</a></p>%s</div>') % (html.escape(head), html.escape(sub), f, f, body)
    return h


def transcript():
    h = ''
    for gi, (sid, title, spk, desc, ss) in enumerate(D.STORIES):
        h += '<h4 lang="id">Cerita %d · %s</h4><div class="turns">' % (gi + 1, html.escape(title))
        for a, b in ss:
            s = S(a)
            h += '<div class="turn %s"><div class="who"></div><div class="say zhq">%s<br><span class="ir tr" lang="id">%s</span></div></div>' % (spk, s.glyph(), auto_tr(s, b))
        h += '</div>'
    for k, (sid, title, desc, ls) in enumerate(D.DIALOGS):
        h += '<h4 lang="id">Dialog %d · %s</h4><div class="turns">' % (k + 1, html.escape(title))
        for who, name, a, b in ls:
            s = S(a)
            h += '<div class="turn %s"><div class="who">%s</div><div class="say zhq">%s<br><span class="ir tr" lang="id">%s</span></div></div>' % (who, S(name).glyph(), s.glyph(), auto_tr(s, b))
        h += '</div>'
    return h


def head_glyphs(sents): return ' · '.join(x if isinstance(x, str) else x.glyph() for x in sents)


def grammar():
    def art(heads, mean, exs, note):
        e = ''.join('<div class="exl"><div class="zhq">%s</div><div class="gloss" lang="id">%s</div></div>' % (s.glyph(), auto_tr(s, t)) for s, t in exs)
        return '<article class="gp"><h4 class="gph">%s</h4><p class="mean" lang="id">%s</p><div class="exs">%s</div><p class="note" lang="id">%s</p></article>' % (head_glyphs(heads), mean, e, note)
    def fs(f, fs_, fz, ff):
        return 'Formal: %s (%s) = %s. Sehari-hari: %s (%s) = %s.' % (S(f).glyph(), S(f).py, fz, S(fs_).glyph(), S(fs_).py, ff)
    a1 = art(['在 + tempat (zài + …)'],
        'Menyatakan lokasi: Subjek + 在 + tempat = berada di tempat itu. Negatif: 不在 / 没在 (tidak berada di). Di HSK 1, 在 dipakai sebagai preposisi “di” (penunjuk tempat). Susunan: orang/benda + 在 + tempat.',
        [(S('我 在 书店 。'), 'Aku ada di toko buku.'), (S('朋友 没 在 那儿 。'), 'Temanku tidak ada di sana.'), (S('我 的 手机 在 桌子 上 。'), 'Ponselku ada di atas meja.')],
        fs('请问 ， 老师 在 学校 吗 ？', '老师 在 学校 吗 ？', 'Permisi, apakah guru ada di sekolah?', 'Guru ada di sekolah?') + ' Negatif memakai 不在 (tidak berada di) atau 没在 (tidak ada di sana saat ini).')
    a2 = art(['哪儿 (nǎr)'],
        'Kata tanya tempat: 哪儿 = di mana / ke mana. Ia menempati posisi tempat dalam kalimat dan tidak perlu 吗: 你 在 哪儿？ (kamu di mana?), 你 去 哪儿？ (kamu ke mana?). Jawaban: 在 + tempat / 去 + tempat; bisa dengan 这儿 (di sini) atau 那儿 (di sana).',
        [(S('你 在 哪儿 ？'), 'Kamu ada di mana?'), (S('超市 在 哪儿 ？'), 'Supermarket ada di mana?'), (S('我 在 这儿 ， 他 在 那儿 。'), 'Aku di sini, dia di sana.')],
        fs('请问 ， 书店 在 哪里 ？', '书店 在 哪儿 ？', 'Permisi, di manakah toko buku?', 'Toko buku di mana?') + ' 哪儿 dan 哪里 sama artinya; 哪儿 lebih lisan.')
    a3 = art(['去 / 回 + tempat'],
        '去 = pergi (ke), 回 = pulang/kembali (ke). Tempat tujuan langsung mengikuti kata kerja, tanpa kata “ke”: 去 学校, 回 家. Dengan keinginan: 想 + 去 + tempat. Keterangan cara: 坐 出租车 去 …',
        [(S('我 现在 回 家 。'), 'Aku pulang sekarang.'), (S('我们 去 医院 吧 。'), 'Ayo kita pergi ke rumah sakit.'), (S('我 坐 出租车 回 家 。'), 'Aku naik taksi pulang ke rumah.')],
        fs('请问 ， 您 想 去 哪儿 ？', '你 去 哪儿 ？', 'Permisi, Anda ingin pergi ke mana?', 'Mau ke mana?') + ' Jangan menaruh 在 sesudah 去/回: bukan 去 在 学校.')
    a4 = art(['tempat + 里 / 外边 / 前边 / 后边'],
        'Kata arah (kata benda arah) dipasang SESUDAH tempat atau benda: 书店 里 (di dalam toko buku), 电影院 外边 (di luar bioskop), 学校 前边 (di depan sekolah), 商店 后边 (di belakang toko). Letak benda: A + 在 + B + 前边/后边. Untuk “di atas” pakai 上: 桌子 上.',
        [(S('医院 在 我们 家 前边 。'), 'Rumah sakit ada di depan rumah kita.'), (S('电影院 在 商店 后边 。'), 'Bioskop ada di belakang toko.'), (S('我 在 商店 里 。'), 'Aku ada di dalam toko.')],
        fs('书店 在 学校 的 前边 。', '书店 在 学校 前边 。', 'Toko buku berada di depan sekolah.', 'Toko buku di depan sekolah.') + ' 的 sebelum 前边 boleh dihilangkan dalam percakapan.')
    return a1 + a2 + a3 + a4


VOC = [  # (hz, pinyin, arti, catatan)
 ('在', 'zài', 'di; berada di', 'kata baru hari ini'), ('哪儿', 'nǎ r', 'di mana; ke mana', 'kata baru hari ini'), ('这儿', 'zhè r', 'di sini', 'kata baru hari ini'), ('那儿', 'nà r', 'di sana', 'kata baru hari ini'),
 ('去', 'qù', 'pergi (ke)', 'kata baru hari ini'), ('回', 'huí', 'pulang; kembali (ke)', 'kata baru hari ini'), ('学校', 'xué xiào', 'sekolah', 'kata baru hari ini'), ('医院', 'yī yuàn', 'rumah sakit', 'kata baru hari ini'),
 ('商店', 'shāng diàn', 'toko', 'kata baru hari ini'), ('书店', 'shū diàn', 'toko buku', 'kata baru hari ini'), ('电影院', 'diàn yǐng yuàn', 'bioskop', 'kata baru hari ini'), ('里', 'lǐ', 'di dalam', 'kata baru hari ini'),
 ('外边', 'wài bian', 'di luar', 'kata baru hari ini'), ('前边', 'qián bian', 'di depan', 'kata baru hari ini'), ('后边', 'hòu bian', 'di belakang', 'kata baru hari ini'),
 ('到', 'dào', 'tiba; sampai', 'kata pendukung'), ('坐', 'zuò', 'naik (kendaraan)', 'kata pendukung'), ('出租车', 'chū zū chē', 'taksi', 'kata pendukung'), ('超市', 'chāo shì', 'supermarket', 'kata pendukung'),
 ('手机', 'shǒu jī', 'ponsel', 'kata baru, HSK 1'), ('桌子', 'zhuō zi', 'meja', 'kata baru, HSK 1'), ('生病', 'shēng bìng', 'sakit, jatuh sakit', 'kata baru, HSK 1'), ('医生', 'yī shēng', 'dokter', 'kata baru, HSK 1'),
 ('休息', 'xiū xi', 'beristirahat', 'kata baru, HSK 1'), ('电影', 'diàn yǐng', 'film', 'kata baru, HSK 1'), ('没关系', 'méi guān xi', 'tidak apa-apa', 'kata baru, HSK 1'), ('对不起', 'duì bu qǐ', 'maaf', 'kata baru, HSK 1'),
]


def vocab_table():
    rows = ''
    for hz, py, ar, note in VOC:
        w = word(hz, py.replace('tiáor', 'tiáo r')); c = w.toks[0]['col']
        rows += '<tr><td class="w"><span class="hw w%d">%s</span></td><td><span class="hw w%d">%s</span></td><td class="mn" lang="id">%s (%s)</td></tr>' % (c, hz, c, py, ar, note)
    return '<div class="tw"><table><thead><tr><th>Kata</th><th>Pinyin</th><th>Arti</th></tr></thead><tbody>%s</tbody></table></div>' % rows


def build():
    s = open(ROOT + '/listening-11/2026-12/listening-11_jumat_4_12_2026.html', encoding='utf-8').read()
    s = s.replace('l11-zh', 'l15-zh')
    s = re.sub(r'<title>.*?</title>', '<title>Listening 15 Short Conversation · Mandarin HSK 1</title>', s, count=1)
    a = s.index('<main class="wrap">'); b = s.index('</main>')
    sub = 'Fase 1, Selasa 8 Desember 2026. Format baru 20 soal: Bagian A tiga cerita berbeda (lima soal per cerita: tiga tersurat, dua tersirat), Bagian B lima dialog singkat (satu soal per dialog). Tema: tempat dan arah (HSK 1).'
    head = ('<main class="wrap">\n  <div style="display:flex;flex-direction:column;gap:10px">\n    <h1>Listening 15: Short Conversation · Mandarin HSK 1</h1>\n    <p class="sub" lang="id">%s</p>\n'
            '    <ol class="how" lang="id">\n      <li>Putar audio tiap kartu (cerita dan dialog diputar dua kali), lalu jawab soalnya. Boleh diputar ulang.</li>\n'
            '      <li>Setelah menjawab, pembahasan terbuka: alasan pilihanmu bila salah, jawaban benar, contoh, dan tip. Skor dihitung dari 20. Transkrip, grammar, dan vocabulary terbuka setelah semua soal dijawab.</li>\n    </ol>\n'
            '    <div class="tools"><button type="button" class="btn" data-tog="nopy" data-l="Pinyin" aria-pressed="true">Pinyin: On</button><button type="button" class="btn" data-tog="notr" data-l="Terjemahan" aria-pressed="true">Terjemahan: On</button></div>\n  </div>\n') % sub
    pack = ('<section class="pack" id="l15-zh" lang="zh-Hans">' + cards() +
            '<div class="card"><div class="bar"><span class="score" aria-live="polite" lang="id">Belum dijawab</span><span style="display:flex;gap:8px;flex-wrap:wrap"><button type="button" class="btn peek" lang="id">Lihat semua pembahasan</button><button type="button" class="btn reset" lang="id">Ulangi</button></span></div></div>'
            '<div class="shared" hidden><div class="card"><h3 lang="id">Transkrip</h3>' + transcript() + '</div>'
            '<div class="card"><h3 lang="id">Grammar</h3><div class="exs" style="gap:12px">' + grammar() + '</div></div>'
            '<div class="card"><h3 lang="id">Vocabulary</h3>' + vocab_table() + '</div></div></section>\n'
            '<p class="sub" lang="id" style="font-size:.85rem">Sumber/acuan: silabus HSK 3.0 (2025), HSK 1 (butir preposisi 在, kata tanya 哪儿, kata tunjuk 这儿/那儿, kata benda arah 里/外/前/后); ide pembahasan dari topik grammar Mandarin Bean. Semua kata cerita dan soal dari daftar HSK 1; nama tokoh (小明, 小红, 小李, 王先生) bukan kosakata target. Audio: Kokoro TTS v1.1-zh (suara bawaan Mandarin), dicek dengan ASR SenseVoice; kelas dibuat dengan bantuan Claude.</p>\n')
    s = s[:a] + head + pack + s[b:]
    s = s.replace('</style>', '.blk[hidden]{display:none}.nopy .p{display:none}.notr .tr{display:none}.tools{display:flex;gap:8px;flex-wrap:wrap}\n</style>', 1)
    tog = ("document.querySelectorAll('[data-tog]').forEach(function(b){b.addEventListener('click',function(){var c=b.getAttribute('data-tog');var on=document.body.classList.toggle(c);b.setAttribute('aria-pressed',on?'false':'true');b.textContent=b.getAttribute('data-l')+': '+(on?'Off':'On');});});\n")
    k = s.rindex('})();')
    s = s[:k] + tog + s[k:]
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    open(OUT, 'w', encoding='utf-8').write(s)
    print('ok', OUT, len(s))


if __name__ == '__main__':
    build()
