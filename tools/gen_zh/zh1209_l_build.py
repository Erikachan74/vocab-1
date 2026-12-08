"""Bangun halaman Listening-17 (Mandarin HSK 1, Rabu 9 Des 2026): 20 soal."""
import sys, os, re, json, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zhlib
from zhlib import *
import zh1209_l_lex
import zh1209_l_data as D
from zh1209_l_lex import S, auto_tr, rich
ROOT = '/home/claude/vocab-1'
OUT = ROOT + '/listening-17/2026-12/listening-17_rabu_9_12_2026.html'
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
            f = 'audio/l17-zh-%s.mp3' % gid
        else:
            k = int(gid[1]) - 1
            sid, title, desc, ls = D.DIALOGS[k]
            head = 'Bagian B · Dialog %d: %s' % (k + 1, title)
            sub = '%s Dialog 2-4 baris diputar dua kali, lalu satu pertanyaan dibacakan.' % desc
            f = 'audio/l17-zh-%s.mp3' % gid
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
    a1 = art(['天气 怎么样 ？'],
        'Menanyakan keadaan: 怎么样 (bagaimana) ditaruh di akhir kalimat tanya, tanpa 吗. 今天 天气 怎么样？ = cuaca hari ini bagaimana? Jawaban memakai kata sifat dengan 很 (sangat): 今天天气很好 / 很冷 / 很热. 怎么样 juga dipakai untuk menilai benda: 这件衣服怎么样？',
        [(S('今天 天气 怎么样 ？'), 'Cuaca hari ini bagaimana?'), (S('明天 天气 怎么样 ？'), 'Cuaca besok bagaimana?'), (S('今天 天气 很 好 。'), 'Cuaca hari ini sangat baik.')],
        fs('请问 ， 今天 的 天气 怎么样 ？', '今天 天气 怎么样 ？', 'Permisi, bagaimana cuaca hari ini?', 'Cuaca hari ini gimana?') + ' Jangan menambah 吗: 天气怎么样吗 salah.')
    a2 = art(['太 / 真 / 有点儿 + sifat'],
        'Kata keterangan derajat sebelum kata sifat (butir HSK 1: 程度副词 非常、很、太、真、有(一)点儿). 很/非常 = sangat; 太…了 = terlalu / … sekali; 真 = sungguh (perasaan spontan); 有点儿 = agak (biasanya untuk hal yang kurang enak: 有点儿冷, 有点儿贵). 一点儿 dipakai SESUDAH sifat: 便宜一点儿 = lebih murah sedikit.',
        [(S('今天 太 热 了 。'), 'Hari ini terlalu panas.'), (S('今天 天气 真 好 。'), 'Cuaca hari ini sungguh baik.'), (S('今天 有点儿 冷 。'), 'Hari ini agak dingin.'), (S('便宜 一点儿 ， 好 吗 ？'), 'Murahkan sedikit, boleh?')],
        fs('今天 非常 冷 。', '今天 太 冷 了 ！', 'Hari ini sangat dingin.', 'Dingin banget!') + ' Salah umum: 我一点儿冷 (一点儿 di depan sifat); yang benar 我有点儿冷.')
    a3 = art(['穿 + 衣服 / 一件 衣服'],
        'Memakai pakaian: 穿 + pakaian. Pakaian dihitung dengan penggolong 件 (butir HSK 1: 专用名量词 件): 一件衣服 (satu baju), 三件衣服 (tiga baju). Susunan: angka + 件 + 衣服. Kata sifat sebelum 衣服 memakai 的 bila memakai penguat: 很好看的衣服; sifat satu suku kata boleh langsung: 新衣服.',
        [(S('我 穿 新 衣服 。'), 'Aku memakai baju baru.'), (S('我 买 一|yí 件 衣服 。'), 'Aku membeli satu baju.'), (S('我 穿 了 三 件 衣服 。'), 'Aku memakai tiga baju.')],
        fs('请问 ， 您 想 穿 哪 件 ？', '你 穿 哪 件 ？', 'Permisi, Anda ingin memakai yang mana?', 'Pakai yang mana?') + ' 一 sebelum 件 (nada 4) dibaca yí. Jangan memakai 个 untuk pakaian: 一个衣服 salah.')
    a4 = art(['下雨 / 下 雪'],
        '下 (turun) + hujan/salju. 下雨 = hujan turun, 下雪 = salju turun. 了 di akhir menandakan keadaan baru: 下雨了 = (sekarang) hujan. Hujan deras: 雨很大.',
        [(S('外边 下雨 了 。'), 'Di luar turun hujan.'), (S('雨 很 大 。'), 'Hujannya deras.'), (S('外边 下 雪 了 。'), 'Di luar turun salju.')],
        fs('今天 下雨 了 。', '下雨 了 ！', 'Hari ini turun hujan.', 'Hujan nih!') + ' Negatif: 没下雨 (tidak/belum hujan).')
    return a1 + a2 + a3 + a4


VOC = [  # (hz, pinyin, arti, catatan)
 ('天气', 'tiān qì', 'cuaca', 'kata baru hari ini'), ('冷', 'lěng', 'dingin', 'kata baru hari ini'), ('热', 'rè', 'panas', 'kata baru hari ini'), ('雨', 'yǔ', 'hujan', 'kata baru hari ini'),
 ('下雨', 'xià yǔ', 'turun hujan', 'kata baru hari ini'), ('雪', 'xuě', 'salju', 'kata baru hari ini'), ('衣服', 'yī fu', 'pakaian', 'kata baru hari ini'), ('穿', 'chuān', 'memakai (pakaian)', 'kata baru hari ini'),
 ('件', 'jiàn', 'buah (penggolong pakaian)', 'kata baru hari ini'), ('新', 'xīn', 'baru', 'kata baru hari ini'), ('好看', 'hǎo kàn', 'bagus dilihat', 'kata baru hari ini'), ('太', 'tài', 'terlalu', 'kata baru hari ini'),
 ('真', 'zhēn', 'sungguh', 'kata baru hari ini'), ('有点儿', 'yǒu diǎn r', 'agak', 'kata baru hari ini'), ('怎么样', 'zěn me yàng', 'bagaimana', 'kata baru hari ini'),
 ('漂亮', 'piào liang', 'cantik', 'kata pendukung'), ('非常', 'fēi cháng', 'sangat', 'kata pendukung'), ('一点儿', 'yì diǎn r', 'sedikit', 'kata pendukung'),
 ('便宜', 'pián yi', 'murah', 'kata baru, HSK 1'), ('贵', 'guì', 'mahal', 'kata baru, HSK 1'), ('看见', 'kàn jiàn', 'melihat', 'kata baru, HSK 1'), ('中国', 'zhōng guó', 'Tiongkok', 'kata baru, HSK 1'),
 ('汉语', 'hàn yǔ', 'bahasa Mandarin', 'kata baru, HSK 1'), ('生病', 'shēng bìng', 'sakit, jatuh sakit', 'kata baru, HSK 1'), ('休息', 'xiū xi', 'beristirahat', 'kata baru, HSK 1'), ('打电话', 'dǎ diàn huà', 'menelepon', 'kata baru, HSK 1'),
 ('杯', 'bēi', 'gelas (penggolong minuman)', 'kata baru, HSK 1'), ('玩', 'wán', 'bermain', 'kata baru, HSK 1'), ('喂', 'wèi', 'halo (di telepon)', 'kata baru, HSK 1'),
]


def vocab_table():
    rows = ''
    for hz, py, ar, note in VOC:
        w = word(hz, py.replace('tiáor', 'tiáo r')); c = w.toks[0]['col']
        rows += '<tr><td class="w"><span class="hw w%d">%s</span></td><td><span class="hw w%d">%s</span></td><td class="mn" lang="id">%s (%s)</td></tr>' % (c, hz, c, py, ar, note)
    return '<div class="tw"><table><thead><tr><th>Kata</th><th>Pinyin</th><th>Arti</th></tr></thead><tbody>%s</tbody></table></div>' % rows


def build():
    s = open(ROOT + '/listening-11/2026-12/listening-11_jumat_4_12_2026.html', encoding='utf-8').read()
    s = s.replace('l11-zh', 'l17-zh')
    s = re.sub(r'<title>.*?</title>', '<title>Listening 17 Short Conversation · Mandarin HSK 1</title>', s, count=1)
    a = s.index('<main class="wrap">'); b = s.index('</main>')
    sub = 'Fase 1, Rabu 9 Desember 2026. Format baru 20 soal: Bagian A tiga cerita berbeda (lima soal per cerita: tiga tersurat, dua tersirat), Bagian B lima dialog singkat (satu soal per dialog). Tema: cuaca dan pakaian (HSK 1).'
    head = ('<main class="wrap">\n  <div style="display:flex;flex-direction:column;gap:10px">\n    <h1>Listening 17: Short Conversation · Mandarin HSK 1</h1>\n    <p class="sub" lang="id">%s</p>\n'
            '    <ol class="how" lang="id">\n      <li>Putar audio tiap kartu (cerita dan dialog diputar dua kali), lalu jawab soalnya. Boleh diputar ulang.</li>\n'
            '      <li>Setelah menjawab, pembahasan terbuka: alasan pilihanmu bila salah, jawaban benar, contoh, dan tip. Skor dihitung dari 20. Transkrip, grammar, dan vocabulary terbuka setelah semua soal dijawab.</li>\n    </ol>\n'
            '    <div class="tools"><button type="button" class="btn" data-tog="nopy" data-l="Pinyin" aria-pressed="true">Pinyin: On</button><button type="button" class="btn" data-tog="notr" data-l="Terjemahan" aria-pressed="true">Terjemahan: On</button></div>\n  </div>\n') % sub
    pack = ('<section class="pack" id="l17-zh" lang="zh-Hans">' + cards() +
            '<div class="card"><div class="bar"><span class="score" aria-live="polite" lang="id">Belum dijawab</span><span style="display:flex;gap:8px;flex-wrap:wrap"><button type="button" class="btn peek" lang="id">Lihat semua pembahasan</button><button type="button" class="btn reset" lang="id">Ulangi</button></span></div></div>'
            '<div class="shared" hidden><div class="card"><h3 lang="id">Transkrip</h3>' + transcript() + '</div>'
            '<div class="card"><h3 lang="id">Grammar</h3><div class="exs" style="gap:12px">' + grammar() + '</div></div>'
            '<div class="card"><h3 lang="id">Vocabulary</h3>' + vocab_table() + '</div></div></section>\n'
            '<p class="sub" lang="id" style="font-size:.85rem">Sumber/acuan: silabus HSK 3.0 (2025), HSK 1 (butir kata tanya 怎么样, kata keterangan derajat 非常/很/太/真/有(一)点儿, penggolong 件, kata kerja 下 + 雨/雪). Semua kata cerita dan soal dari daftar HSK 1; nama tokoh (小明, 小红, 小王, 大卫, 王先生) bukan kosakata target. Audio: Kokoro TTS v1.1-zh (suara bawaan Mandarin), dicek dengan ASR SenseVoice; kelas dibuat dengan bantuan Claude.</p>\n')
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
