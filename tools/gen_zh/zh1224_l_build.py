"""Bangun halaman Listening-39 (Mandarin HSK 1, Kamis 24 Des 2026): 20 soal."""
import sys, os, re, json, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zhlib
from zhlib import *
import zh1224_l_lex
import zh1224_l_data as D
from zh1224_l_lex import S, auto_tr, rich
ROOT = '/home/claude/work-zh'
OUT = ROOT + '/listening-39/2026-12/listening-39_kamis_24_12_2026.html'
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
            f = 'audio/l39-zh-%s.mp3' % gid
        else:
            k = int(gid[1]) - 1
            sid, title, desc, ls = D.DIALOGS[k]
            head = 'Bagian B · Dialog %d: %s' % (k + 1, title)
            sub = '%s Dialog 2-4 baris diputar dua kali, lalu satu pertanyaan dibacakan.' % desc
            f = 'audio/l39-zh-%s.mp3' % gid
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
    a1 = art(['想 + 动词', '要 + 名词 / 动词', '请给我 + 名词'],
        'Memesan makanan memakai tiga pola. 想 (xiǎng) + kata kerja = ingin (lebih lembut): 我想吃面. 要 (yào) + benda = mau / memesan: 我要一个面, 要了 = sudah memesan. 请给我 (qǐng gěi wǒ) + benda = tolong beri saya, sopan untuk meminta: 请给我一杯茶 (butir HSK 1: 能愿动词 想、要; 动词 给). Salah umum: 我要吃一个面 terdengar janggal; cukup 我要一个面.',
        [(S('我 想 吃 面 。'), 'Aku ingin makan mi.'), (S('我 要 一 个 面 。'), 'Aku mau satu mi.'), (S('请 给 我 一 杯 茶 。'), 'Tolong beri aku segelas teh.')],
        fs('请问 ， 您 想 吃 什么 ？', '你 要 吃 什么 ？', 'Permisi, Anda ingin makan apa?', 'Kamu mau makan apa?') + ' Salah umum: 我想一个面 (想 butuh kata kerja: 我想吃面; untuk benda pakai 要).')
    a2 = art(['数 + 量词 + 名词', '两 / 二', '位 (orang)'],
        'Angka + penggolong + benda: 一个面 (satu mi), 两个包子 (dua bakpao), 一杯茶 (segelas teh). 杯 (bēi) = gelas untuk minuman. 位 (wèi) = penggolong sopan untuk orang: 三位 = tiga orang (kata baru HSK 2). Angka dua dibaca 两 (liǎng) sebelum penggolong (两个, 两杯), tetapi 二 (èr) dalam hitungan dan nomor: 十二块, 二十块. Menanyakan harga: 多少钱？ jawabannya angka + 块 (butir HSK 1: 数词, 量词 个、位, 借用名量词 杯).',
        [(S('我们 要 两 个 包子 。'), 'Kami memesan dua bakpao.'), (S('请给我 两 杯 咖啡 。'.replace('请给我','请 给 我')), 'Tolong beri aku dua kopi.'), (S('我们 三 位 ， 请 坐 。'), 'Kami bertiga, silakan duduk.')],
        fs('请问 ， 几 位 ？', '几 个 人 ？', 'Permisi, berapa orang?', 'Berapa orang?') + ' Salah umum: 二个包子 (dua sebelum penggolong dibaca 两: 两个包子).')
    a3 = art(['最 + 形容词 / 动词', '太 … 了', '就 (jiù) “kalau begitu”'],
        '最 (zuì) = paling, kata baru HSK 2: 这个鱼最好吃 (ikan ini paling enak), 我最喜欢吃肉. 太…了 (tài … le) = sekali / terlalu: 太好吃了 (enak sekali), 太贵了 (terlalu mahal). 就 (jiù) di kalimat 那我就吃面吧 menandai keputusan sesudah pilihan pertama tidak ada: kata baru HSK 2 (butir HSK 1: 程度副词 太; HSK 2 tambahan: 最, 就). Salah umum: 最很好吃 (pilih salah satu: 最好吃 atau 很好吃).',
        [(S('这 个 鱼 最 好吃 。'), 'Ikan ini paling enak.'), (S('这 个 面 太 好吃 了 。'), 'Mi ini enak sekali.'), (S('没有 包子 ， 我 就 吃 面 吧 。'), 'Tidak ada bakpao, aku makan mi saja.')],
        fs('这 个 菜 非常 好吃 。', '这 个 菜 太 好吃 了 ！', 'Hidangan ini sangat enak.', 'Hidangan ini enak banget!') + ' Salah umum: 太好吃 tanpa 了 (太…了 berpasangan).')
    a4 = art(['没有 + 名词', '动词 不 动词 ？', '吗 / 吧'],
        '没有 (méi yǒu) = tidak ada: 这里没有咖啡. Pertanyaan pilihan memakai kata kerja ulang: 喝不喝咖啡？ (minum kopi atau tidak?), jawabannya 喝 atau 不喝. 吗 (ma) di akhir kalimat menjadikan kalimat pertanyaan ya/tidak: 你吃肉吗？ 吧 (ba) mengajak atau memberi keputusan lembut: 我喝奶茶吧 (butir HSK 1: 动词 有, 正反问句, 语气助词 吗、吧). Salah umum: 你喝不喝咖啡吗 (pertanyaan 喝不喝 tidak ditambah 吗).',
        [(S('这里 没有 咖啡 。'), 'Di sini tidak ada kopi.'), (S('你 喝 不 喝 茶 ？'), 'Kamu minum teh atau tidak?'), (S('你 吃 肉 吗 ？'), 'Apakah kamu makan daging?')],
        fs('请问 ， 您 喝 不 喝 咖啡 ？', '你 喝 咖啡 吗 ？', 'Permisi, Anda minum kopi atau tidak?', 'Kamu minum kopi nggak?') + ' Salah umum: 我没有喝了 (negatif: 我没有喝).')
    a5 = art(['不好意思 / 请问 / 对不起', '请 + 动词', '早 一点儿'],
        'Kalimat sopan di restoran. 不好意思 (bù hǎo yì si) = permisi / maaf, dipakai untuk memanggil pelayan atau lewat (kata baru HSK 2). 请问 (qǐng wèn) = permisi, boleh tanya. 对不起 = maaf untuk menolak atau salah. 请 + kata kerja = tolong …: 请坐, 请早一点儿做. 一点儿 (yì diǎn r) sesudah sifat = sedikit lebih: 早一点儿 = sedikit lebih awal (butir HSK 1: 动词 请; 数量词 一点儿). Salah umum: 请你不好意思 (pakai 不好意思 sendirian di awal).',
        [(S('不好意思 ， 洗手间 在 哪里 ？'), 'Permisi, toilet ada di mana?'), (S('请 早 一点儿 做 。'), 'Tolong dibuat lebih awal sedikit.'), (S('对不起 ， 我 今天 不 吃 肉 。'), 'Maaf, hari ini aku tidak makan daging.')],
        fs('不好意思 ， 请问 洗手间 在 哪里 ？', '不好意思 ， 洗手间 在 哪里 ？', 'Permisi, boleh tanya, toilet di mana?', 'Permisi, toilet di mana?') + ' Salah umum: 请早一点 tanpa 儿 sering terdengar tak lengkap di lisan; pakai 一点儿.')
    return a1 + a2 + a3 + a4 + a5


VOC = [  # (hz, pinyin, arti, catatan)
 ('饭馆', 'fàn guǎn', 'restoran', 'kata baru HSK 2, kata inti Vocab 38'), ('午饭', 'wǔ fàn', 'makan siang', 'kata inti Vocab 38'), ('包子', 'bāo zi', 'bakpao', 'kata inti Vocab 38'),
 ('位', 'wèi', 'penggolong sopan untuk orang', 'kata baru HSK 2, kata inti Vocab 38'), ('咖啡', 'kā fēi', 'kopi', 'kata baru HSK 2, kata inti Vocab 38'), ('奶茶', 'nǎi chá', 'teh susu', 'kata baru HSK 2, kata inti Vocab 38'),
 ('绿茶', 'lǜ chá', 'teh hijau', 'kata baru HSK 2, kata inti Vocab 38'), ('鱼', 'yú', 'ikan', 'kata baru HSK 2, kata inti Vocab 38'), ('肉', 'ròu', 'daging', 'kata baru HSK 2, kata inti Vocab 38'),
 ('面', 'miàn', 'mi', 'kata baru HSK 2, kata inti Vocab 38'), ('最', 'zuì', 'paling', 'kata baru HSK 2, kata inti Vocab 38'), ('就', 'jiù', 'kalau begitu; jadi', 'kata baru HSK 2, kata inti Vocab 38'),
 ('不好意思', 'bù hǎo yì si', 'permisi; maaf', 'kata baru HSK 2, kata inti Vocab 38'), ('洗手间', 'xǐ shǒu jiān', 'toilet', 'kata baru HSK 2, kata inti Vocab 38'), ('菜', 'cài', 'hidangan; sayur', 'kata pendukung'),
 ('要', 'yào', 'mau; memesan', 'kata pendukung'), ('好吃', 'hǎo chī', 'enak (dimakan)', 'kata pendukung'), ('多少', 'duō shao', 'berapa banyak', 'kata pendukung'),
 ('火车', 'huǒ chē', 'kereta api', 'kata pendukung'), ('生日', 'shēng rì', 'ulang tahun', 'kata HSK 2 yang sudah diajarkan'), ('一起', 'yì qǐ', 'bersama', 'kata HSK 2 yang sudah diajarkan'),
 ('请问', 'qǐng wèn', 'permisi, boleh tanya', 'kata pendukung'), ('对不起', 'duì bu qǐ', 'maaf', 'kata pendukung'), ('没关系', 'méi guān xi', 'tidak apa-apa', 'kata pendukung'),
 ('为什么', 'wèi shén me', 'mengapa', 'kata baru HSK 2, hanya dalam soal'), ('孩子', 'hái zi', 'anak', 'kata pendukung'), ('米饭', 'mǐ fàn', 'nasi', 'kata pendukung'), ('睡觉', 'shuì jiào', 'tidur', 'kata pendukung'),
 ('星期六', 'xīng qī liù', 'hari Sabtu', 'kata pendukung'), ('同学', 'tóng xué', 'teman sekelas', 'kata pendukung'),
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
    s = s.replace('l11-zh', 'l39-zh')
    s = re.sub(r'<title>.*?</title>', '<title>Listening 39 Short Conversation · Mandarin HSK 1</title>', s, count=1)
    a = s.index('<main class="wrap">'); b = s.index('</main>')
    sub = 'Fase 1, Kamis 24 Desember 2026. Format baru 20 soal: Bagian A tiga cerita berbeda (lima soal per cerita: tiga tersurat, dua tersirat), Bagian B lima dialog singkat (satu soal per dialog). Tema: Di Restoran: Memesan Makanan (HSK 1). Kata HSK 2 yang baru (饭馆, 位, 咖啡, 奶茶, 绿茶, 鱼, 肉, 面, 最, 就, 不好意思, 洗手间) ditandai sebagai kata baru dan sama dengan Vocab 38.'
    head = ('<main class="wrap">\n  <div style="display:flex;flex-direction:column;gap:10px">\n    <h1>Listening 39: Short Conversation · Mandarin HSK 1</h1>\n    <p class="sub" lang="id">%s</p>\n'
            '    <ol class="how" lang="id">\n      <li>Putar audio tiap kartu (cerita dan dialog diputar dua kali), lalu jawab soalnya. Boleh diputar ulang.</li>\n'
            '      <li>Setelah menjawab, pembahasan terbuka: alasan pilihanmu bila salah, jawaban benar, contoh, dan tip. Skor dihitung dari 20. Transkrip, grammar, dan vocabulary terbuka setelah semua soal dijawab.</li>\n    </ol>\n'
            '    <div class="tools"><button type="button" class="btn" data-tog="nopy" data-l="Pinyin" aria-pressed="true">Pinyin: On</button><button type="button" class="btn" data-tog="notr" data-l="Terjemahan" aria-pressed="true">Terjemahan: On</button></div>\n  </div>\n') % sub
    pack = ('<section class="pack" id="l39-zh" lang="zh-Hans">' + cards() +
            '<div class="card"><div class="bar"><span class="score" aria-live="polite" lang="id">Belum dijawab</span><span style="display:flex;gap:8px;flex-wrap:wrap"><button type="button" class="btn peek" lang="id">Lihat semua pembahasan</button><button type="button" class="btn reset" lang="id">Ulangi</button></span></div></div>'
            '<div class="shared" hidden><div class="card"><h3 lang="id">Transkrip</h3>' + transcript() + '</div>'
            '<div class="card"><h3 lang="id">Grammar</h3><div class="exs" style="gap:12px">' + grammar() + '</div></div>'
            '<div class="card"><h3 lang="id">Vocabulary</h3>' + vocab_table() + '</div></div></section>\n'
            '<p class="sub" lang="id" style="font-size:.85rem">Sumber/acuan: silabus HSK 3.0 (2025), HSK 1 (butir 能愿动词 想、要, 量词 个、位, 借用名量词 杯, 程度副词 太, 动词 有, 正反问句, 语气助词 吗、吧). Semua kata cerita, dialog, dan soal dari daftar HSK 1, kecuali kata HSK 2 yang ditandai sebagai kata baru (饭馆, 位, 咖啡, 奶茶, 绿茶, 鱼, 肉, 面, 最, 就, 不好意思, 洗手间, 为什么) dan kata HSK 2 yang sudah diajarkan di kelas sebelumnya (生日, 一起, 等, 请, 太); nama tokoh dan kota (小红, 小王, 小明, 小李, 大卫, 王先生, 王女士, 上海) bukan kosakata target. Audio: Kokoro TTS v1.1-zh (suara bawaan Mandarin), dicek dengan ASR SenseVoice; kelas dibuat dengan bantuan Claude.</p>\n')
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
