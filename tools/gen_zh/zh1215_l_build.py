"""Bangun halaman Listening-25 (Mandarin HSK 1, Selasa 15 Des 2026): 20 soal."""
import sys, os, re, json, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zhlib
from zhlib import *
import zh1215_l_lex
import zh1215_l_data as D
from zh1215_l_lex import S, auto_tr, rich
ROOT = '/home/claude/vocab-1'
OUT = ROOT + '/listening-25/2026-12/listening-25_selasa_15_12_2026.html'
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
            f = 'audio/l25-zh-%s.mp3' % gid
        else:
            k = int(gid[1]) - 1
            sid, title, desc, ls = D.DIALOGS[k]
            head = 'Bagian B · Dialog %d: %s' % (k + 1, title)
            sub = '%s Dialog 2-4 baris diputar dua kali, lalu satu pertanyaan dibacakan.' % desc
            f = 'audio/l25-zh-%s.mp3' % gid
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
    a1 = art(['桌子 上 · 房间 里 · 学校 前边'],
        'Kata arah (butir HSK 1: 方位名词 上, 下, 里, 外, 前, 后) ditaruh SETELAH benda atau tempat dan membentuk frasa arah (方位短语): 桌子上 = di atas meja, 房间里 = di dalam kamar, 学校前边 = di depan sekolah (前边/后边 = 前/后 + 边). Berbeda dengan bahasa Indonesia, kata arah dipasang di belakang kata bendanya. Setelah 在, kata arah menunjukkan letak: 在桌子上.',
        [(S('桌子 上 有 一 个 杯子 。'), 'Di atas meja ada satu gelas.'), (S('我 在 房间 里 看 书 。'), 'Aku membaca buku di dalam kamar.'), (S('我 家 住 在 学校 前边 。'), 'Rumahku ada di depan sekolah.')],
        fs('请问 ， 医院 在 学校 后边 吗 ？', '医院 在 学校 后边 吧 ？', 'Permisi, apakah rumah sakit ada di belakang sekolah?', 'Rumah sakit di belakang sekolah, ya?') + ' Salah umum: 在上桌子 (kata arah salah tempat; yang benar 在桌子上).')
    a2 = art(['有 vs 在'],
        'Dua pola letak yang berbeda arah (butir HSK 1: 有 dan 在). (1) Tempat + 有 + benda = “di (tempat) ada (benda)”, memperkenalkan isi tempat: 桌子上有杯子. (2) Benda + 在 + tempat = “(benda) ada di (tempat)”, menunjukkan letak benda yang sudah diketahui: 手机在椅子上. Bila benda sudah jelas (手机, 书), pakai 在; bila ingin menyebut isi sebuah tempat, pakai 有.',
        [(S('房间 里 有 桌子 和 椅子 。'), 'Di dalam kamar ada meja dan kursi.'), (S('我 的 手机 在 椅子 上 。'), 'Ponselku ada di atas kursi.'), (S('手机 不|bú 在 桌子 上 。'), 'Ponsel tidak ada di atas meja.')],
        fs('请问 ， 我 的 书 在 哪里 ？', '我 的 书 在 哪儿 ？', 'Permisi, di manakah bukuku?', 'Bukuku di mana?') + ' Salah umum: 手机有椅子上 (letak benda yang jelas memakai 在: 手机在椅子上).')
    a3 = art(['这里 · 那里 · 哪里', '这边 · 那边'],
        'Kata ganti tempat (butir HSK 1: 指示代词 这里, 那里; 疑问代词 哪里). 这里 = di sini (dekat pembicara), 那里 = di sana (jauh), 哪里 = di mana (pertanyaan). Sama dengan 这儿/那儿/哪儿 yang lebih lisan. 这边 dan 那边 = sebelah sini dan sebelah sana (边 = sisi). Dipakai sebagai tempat, jadi tidak perlu 在 di depannya setelah 去 atau 住: 住这里 = tinggal di sini.',
        [(S('这里 很 好 ， 我 很 喜欢 。'), 'Di sini enak sekali, aku sangat suka.'), (S('你 在 那边 找 一下 吧 。'), 'Carilah sebentar di sebelah sana.'), (S('你 住 在 哪里 ？'), 'Kamu tinggal di mana?')],
        fs('请问 ， 您 住 在 哪里 ？', '你 住 哪儿 ？', 'Permisi, Anda tinggal di mana?', 'Kamu tinggal di mana?') + ' Salah umum: 我住在这里的 (tidak perlu 的); 这里 bukan “ini” sebagai benda, tetapi “di sini” sebagai tempat.')
    a4 = art(['找', '的 (milik)', '有 + 一下'],
        'Tiga pola kecil. 找 (zhǎo) = mencari: 找手机, 找房间. 的 (butir HSK 1: 结构助词 的) menandai kepemilikan: 我的手机 = ponselku, 我妹妹的 = milik adik perempuanku (benda yang sudah jelas boleh tidak disebut ulang). Kata kerja + 一下 = melakukan sebentar: 找一下, 看一下 (nada permintaan yang halus).',
        [(S('我 在 找 我 的 手机 。'), 'Aku sedang mencari ponselku.'), (S('是 我 妹妹 的 。'), 'Itu milik adik perempuanku.'), (S('你 来 看 一下 吧 。'), 'Datanglah melihatnya sebentar.')],
        fs('请 你 在 那边 找 一下 。', '你 在 那边 找 一下 吧 。', 'Silakan mencari sebentar di sebelah sana.', 'Cari dulu di sana, ya.') + ' Salah umum: 我的妹妹的手机 (terlalu bertumpuk); cukup 我妹妹的手机. 找 + benda tidak memakai 在: 在找手机 (sedang mencari ponsel) berbeda dengan 在手机上.')
    return a1 + a2 + a3 + a4


VOC = [  # (hz, pinyin, arti, catatan)
 ('房间', 'fáng jiān', 'kamar; ruangan', 'kata inti hari ini'), ('桌子', 'zhuō zi', 'meja', 'kata inti hari ini'), ('椅子', 'yǐ zi', 'kursi', 'kata inti hari ini'), ('手机', 'shǒu jī', 'ponsel', 'kata inti hari ini'),
 ('东西', 'dōng xi', 'barang; benda', 'kata inti hari ini'), ('住', 'zhù', 'tinggal', 'kata inti hari ini'), ('找', 'zhǎo', 'mencari', 'kata inti hari ini'), ('这里', 'zhè lǐ', 'di sini', 'kata inti hari ini'),
 ('那里', 'nà lǐ', 'di sana', 'kata inti hari ini'), ('哪里', 'nǎ lǐ', 'di mana', 'kata inti hari ini'), ('这边', 'zhè bian', 'sebelah sini', 'kata inti hari ini'), ('那边', 'nà bian', 'sebelah sana', 'kata inti hari ini'),
 ('这些', 'zhè xiē', 'ini (jamak)', 'kata inti hari ini'), ('那些', 'nà xiē', 'itu (jamak)', 'kata inti hari ini'), ('有的', 'yǒu de', 'ada yang; sebagian', 'kata inti hari ini'),
 ('杯子', 'bēi zi', 'gelas', 'kata pendukung'), ('电脑', 'diàn nǎo', 'komputer', 'kata pendukung'), ('电视', 'diàn shì', 'TV', 'kata pendukung'), ('书', 'shū', 'buku', 'kata pendukung'),
 ('上', 'shàng', 'atas; di atas', 'kata pendukung'), ('里', 'lǐ', 'dalam; di dalam', 'kata pendukung'), ('前边', 'qián bian', 'di depan', 'kata pendukung'), ('后边', 'hòu bian', 'di belakang', 'kata pendukung'),
 ('下边', 'xià bian', 'di bawah', 'kata pendukung'), ('月', 'yuè', 'bulan', 'kata pendukung'), ('钱', 'qián', 'uang; harga', 'kata pendukung'), ('便宜', 'pián yi', 'murah', 'kata pendukung'), ('贵', 'guì', 'mahal', 'kata pendukung'),
]


def vocab_table():
    rows = ''
    for hz, py, ar, note in VOC:
        w = word(hz, py); c = w.toks[0]['col']
        pd = py.replace(' r', 'r') if hz.endswith('儿') else py
        rows += '<tr><td class="w"><span class="hw w%d">%s</span></td><td><span class="hw w%d">%s</span></td><td class="mn" lang="id">%s (%s)</td></tr>' % (c, hz, c, pd, ar, note)
    return '<div class="tw"><table><thead><tr><th>Kata</th><th>Pinyin</th><th>Arti</th></tr></thead><tbody>%s</tbody></table></div>' % rows


def build():
    s = open(ROOT + '/listening-11/2026-12/listening-11_jumat_4_12_2026.html', encoding='utf-8').read()
    s = s.replace('l11-zh', 'l25-zh')
    s = re.sub(r'<title>.*?</title>', '<title>Listening 25 Short Conversation · Mandarin HSK 1</title>', s, count=1)
    a = s.index('<main class="wrap">'); b = s.index('</main>')
    sub = 'Fase 1, Selasa 15 Desember 2026. Format baru 20 soal: Bagian A tiga cerita berbeda (lima soal per cerita: tiga tersurat, dua tersirat), Bagian B lima dialog singkat (satu soal per dialog). Tema: di rumah, kamar dan barang (HSK 1).'
    head = ('<main class="wrap">\n  <div style="display:flex;flex-direction:column;gap:10px">\n    <h1>Listening 25: Short Conversation · Mandarin HSK 1</h1>\n    <p class="sub" lang="id">%s</p>\n'
            '    <ol class="how" lang="id">\n      <li>Putar audio tiap kartu (cerita dan dialog diputar dua kali), lalu jawab soalnya. Boleh diputar ulang.</li>\n'
            '      <li>Setelah menjawab, pembahasan terbuka: alasan pilihanmu bila salah, jawaban benar, contoh, dan tip. Skor dihitung dari 20. Transkrip, grammar, dan vocabulary terbuka setelah semua soal dijawab.</li>\n    </ol>\n'
            '    <div class="tools"><button type="button" class="btn" data-tog="nopy" data-l="Pinyin" aria-pressed="true">Pinyin: On</button><button type="button" class="btn" data-tog="notr" data-l="Terjemahan" aria-pressed="true">Terjemahan: On</button></div>\n  </div>\n') % sub
    pack = ('<section class="pack" id="l25-zh" lang="zh-Hans">' + cards() +
            '<div class="card"><div class="bar"><span class="score" aria-live="polite" lang="id">Belum dijawab</span><span style="display:flex;gap:8px;flex-wrap:wrap"><button type="button" class="btn peek" lang="id">Lihat semua pembahasan</button><button type="button" class="btn reset" lang="id">Ulangi</button></span></div></div>'
            '<div class="shared" hidden><div class="card"><h3 lang="id">Transkrip</h3>' + transcript() + '</div>'
            '<div class="card"><h3 lang="id">Grammar</h3><div class="exs" style="gap:12px">' + grammar() + '</div></div>'
            '<div class="card"><h3 lang="id">Vocabulary</h3>' + vocab_table() + '</div></div></section>\n'
            '<p class="sub" lang="id" style="font-size:.85rem">Sumber/acuan: silabus HSK 3.0 (2025), HSK 1 (butir 方位名词 上/下/里/外/前/后, 有 dan 在, 指示代词 这里/那里/这些/有的, 疑问代词 哪里, 结构助词 的, 一下). Semua kata cerita dan soal dari daftar HSK 1 (前边/后边/上边/下边/里边 = kata HSK 1 + 边); nama tokoh (小红, 小王, 小李, 小明, 大卫) bukan kosakata target. Audio: Kokoro TTS v1.1-zh (suara bawaan Mandarin), dicek dengan ASR SenseVoice; kelas dibuat dengan bantuan Claude.</p>\n')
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
