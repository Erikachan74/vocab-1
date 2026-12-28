"""Bangun halaman Listening-45 (Mandarin HSK 1, Selasa 29 Des 2026): 20 soal."""
import sys, os, re, json, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zhlib
from zhlib import *
import zh1229_l_lex
import zh1229_l_data as D
from zh1229_l_lex import S, auto_tr, rich
ROOT = '/home/claude/vocab-1'
OUT = ROOT + '/listening-45/2026-12/listening-45_selasa_29_12_2026.html'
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
            f = 'audio/l45-zh-%s.mp3' % gid
        else:
            k = int(gid[1]) - 1
            sid, title, desc, ls = D.DIALOGS[k]
            head = 'Bagian B · Dialog %d: %s' % (k + 1, title)
            sub = '%s Dialog 2-4 baris diputar dua kali, lalu satu pertanyaan dibacakan.' % desc
            f = 'audio/l45-zh-%s.mp3' % gid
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
    a1 = art(['V1 + 宾语 + V2', '打开 + 电脑 + 上网', '去 + tempat + V'],
        'Kalimat berantai (连动句, butir HSK 1): dua kata kerja berurutan dengan subjek yang sama, urutannya mengikuti urutan kejadian. 打开电脑，上网学习 = membuka komputer lalu belajar lewat internet; 我一会儿去你家 = aku akan pergi ke rumahmu; 去学校上课 = pergi ke sekolah untuk belajar. 打开 (dǎ kāi) = membuka/menyalakan, 上网 (shàng wǎng) = online (keduanya kata baru HSK 2).',
        [(S('晚上 ， 我 经常 打开 电脑 ， 上网 学习 。'), 'Pada malam hari aku sering membuka komputer dan belajar lewat internet.'), (S('我 一会儿 去 你 家 。'), 'Sebentar lagi aku ke rumahmu.'), (S('我 想 给 朋友 打电话 ， 告诉 她 我 有 新 手机 。'), 'Aku ingin menelepon temanku, memberi tahu dia bahwa aku punya ponsel baru.')],
        fs('请问 ， 我 可以 打开 电脑 吗 ？', '我 可以 打开 电脑 吗 ？', 'Permisi, bolehkah saya membuka komputer?', 'Boleh aku nyalain komputernya?') + ' Salah umum: 我 上网 打开 电脑 (urutan kejadian: 打开 dulu, 上网 kemudian).')
    a2 = art(['请 + 人 + 帮忙', '帮 + 人 + V', '告诉 + 人 + isi'],
        'Meminta dan memberi bantuan: 请 (qǐng) + orang + 帮忙 (bāng máng) = meminta seseorang membantu: 我请哥哥帮忙; 帮 (bāng) + orang + kata kerja = membantu seseorang melakukan sesuatu: 我帮她买了新手机. 告诉 (gào su) + orang + isi = memberi tahu seseorang: 哥哥告诉我怎么上网. 告诉 dan 帮 / 帮忙 adalah kata baru HSK 2.',
        [(S('我 不 会 玩 ， 我 请 哥哥 帮忙 。'), 'Aku belum bisa memakainya, aku minta kakak membantu.'), (S('去年 她 不 会 上网 ， 今年 我 帮 她 买 了 新 手机 。'), 'Tahun lalu ia belum bisa online, tahun ini aku membantunya membeli ponsel baru.'), (S('哥哥 很 会 玩 手机 ， 他 告诉 我 怎么 打电话 ， 怎么 上网 。'), 'Kakak sangat pandai memakai ponsel, ia memberi tahu aku cara menelepon dan cara online.')],
        fs('请问 ， 您 可以 帮 我 一下 吗 ？', '请 你 帮忙 。', 'Permisi, bolehkah Anda membantu saya sebentar?', 'Tolong bantu aku dong.') + ' Salah umum: 我 请 帮忙 哥哥 (urutan benar: 我 请 哥哥 帮忙).')
    a3 = art(['V + 了 + lama waktu', 'V + 完', '一会儿 / 一下'],
        'Partikel 了 (butir HSK 1, 动态助词) sesudah kata kerja + lama waktu = perbuatan sudah berlangsung selama itu: 学了二十分钟, 学了两个小时, 说了三十分钟. V + 完 (wán) = menyelesaikan perbuatan: 学完了十个汉字, 我看完这个. 一会儿 (yí huì r) = sebentar (waktu), 一下 (yí xià) sesudah kata kerja = sebentar/coba: 你等一会儿, 再看一下 (butir HSK 1: 动量补语). 完 dan 一会儿 adalah kata baru HSK 2.',
        [(S('昨天 我 学 了 两 个 小时 ， 学 完 了 十 个 汉字 。'), 'Kemarin aku belajar dua jam, selesai mempelajari sepuluh karakter.'), (S('她 说 ： “ 你 等 一会儿 ， 我 看 完 这个 。 ”'), 'Ia berkata: “Tunggu sebentar, aku selesaikan ini dulu.”'), (S('老师 说 ： “ 你 再 看 一下 ， 想 一 想 。 ”'), 'Guru berkata: “Lihat sekali lagi, coba pikirkan.”')],
        fs('请问 ， 您 可以 等 一会儿 吗 ？', '你 等 一会儿 。', 'Permisi, bolehkah Anda menunggu sebentar?', 'Tunggu bentar ya.') + ' Salah umum: 我 学 二 十 分钟 了 汉语 (untuk lama waktu: 我 学 了 二 十 分钟 汉语).')
    a4 = art(['在 + 网上 + V', 'V + 在 + 手机 + 上', 'tempat + 里'],
        'Tempat kegiatan ditaruh sesudah 在 (butir HSK 1: 介词 在) dan sebelum kata kerja: 在网上买东西 = berbelanja di internet. Kata arah 上 (shàng) dan 里 (lǐ) (butir HSK 1: 方位名词) mengikuti benda: 在手机上看电影 = menonton film di ponsel; 商店里 = di dalam toko; 手里 = di tangan. 网上 (wǎng shàng) = di internet, 手 (shǒu) = tangan (kata baru HSK 2).',
        [(S('她 经常 在 网上 买 水果 和 牛奶 。'), 'Ia sering membeli buah dan susu secara online.'), (S('我 在 手机 上 看 电影 ， 很 有意思 。'), 'Aku menonton film di ponsel, seru sekali.'), (S('我 记得 坐 出租车 的 时候 ， 手机 在 我 手 里 。'), 'Aku ingat saat naik taksi, ponsel ada di tanganku.')],
        fs('请问 ， 您 经常 在 网上 买 东西 吗 ？', '你 经常 在 网上 买 东西 吗 ？', 'Permisi, apakah Anda sering berbelanja online?', 'Kamu sering belanja online?') + ' Salah umum: 我 买 在 网上 水果 (在 + tempat harus sebelum kata kerja).')
    a5 = art(['不要 + V + 了', '有点儿 + 形容词', '记得 / 忘 + 了'],
        '不要 (bú yào) + kata kerja = jangan …; 不要看了 = jangan menonton lagi (了 di akhir = perubahan keadaan, butir 了2). 有点儿 (yǒu diǎn r) + sifat = agak …: 有点儿不高兴 = agak tidak senang (butir HSK 1: 程度副词). 记得 (jì de) = ingat, 忘 (wàng) + 了 = lupa: 我忘了; 我记得坐出租车的时候… (记得 dan 忘 kata baru HSK 2).',
        [(S('不要 看 了 ， 现在 上课 ， 老师 来 了 ！'), 'Jangan menonton lagi, sekarang jam pelajaran, guru datang!'), (S('我 有点儿 不 高兴 。'), 'Aku agak tidak senang.'), (S('对不起 ， 我 忘 了 ， 我 在 家 玩 电脑 。'), 'Maaf, aku lupa, aku di rumah bermain komputer.')],
        fs('请问 ， 您 还 记得 我 的 号 吗 ？', '你 记得 我 的 号 吗 ？', 'Permisi, apakah Anda masih ingat nomor saya?', 'Kamu inget nomorku nggak?') + ' Salah umum: 我 有点儿 很 累 (有点儿 tidak dipakai bersama 很; cukup 我 有点儿 累).')
    return a1 + a2 + a3 + a4 + a5


VOC = [  # (hz, pinyin, arti, catatan)
 ('上网', 'shàng wǎng', 'online; masuk internet', 'kata baru HSK 2, kata inti Vocab 44'), ('网上', 'wǎng shàng', 'di internet; online', 'kata baru HSK 2, kata inti Vocab 44'), ('打开', 'dǎ kāi', 'membuka; menyalakan', 'kata baru HSK 2, kata inti Vocab 44'),
 ('帮', 'bāng', 'membantu', 'kata baru HSK 2, kata inti Vocab 44'), ('帮忙', 'bāng máng', 'membantu; tolong', 'kata baru HSK 2, kata inti Vocab 44'), ('告诉', 'gào su', 'memberi tahu', 'kata baru HSK 2, kata inti Vocab 44'),
 ('忘', 'wàng', 'lupa', 'kata baru HSK 2, kata inti Vocab 44'), ('记得', 'jì de', 'ingat', 'kata baru HSK 2, kata inti Vocab 44'), ('手', 'shǒu', 'tangan', 'kata baru HSK 2, kata inti Vocab 44'),
 ('手表', 'shǒu biǎo', 'jam tangan', 'kata baru HSK 2, kata inti Vocab 44 (hanya dalam pembahasan)'), ('完', 'wán', 'selesai', 'kata baru HSK 2, kata inti Vocab 44'), ('一会儿', 'yí huì r', 'sebentar', 'kata baru HSK 2, kata inti Vocab 44'),
 ('有意思', 'yǒu yì si', 'menarik; seru', 'kata baru HSK 2, kata inti Vocab 44'), ('意思', 'yì si', 'arti; makna', 'kata baru HSK 2, kata inti Vocab 44'),
 ('手机', 'shǒu jī', 'ponsel', 'kata HSK 1'), ('电脑', 'diàn nǎo', 'komputer', 'kata HSK 1'), ('问题', 'wèn tí', 'masalah; pertanyaan', 'kata HSK 1'), ('玩', 'wán', 'bermain; memakai', 'kata HSK 1'),
 ('知道', 'zhī dào', 'tahu', 'kata HSK 1'), ('汉字', 'hàn zì', 'karakter Mandarin', 'kata HSK 1'), ('问', 'wèn', 'bertanya', 'kata HSK 1'), ('学习', 'xué xí', 'belajar', 'kata HSK 1'), ('岁', 'suì', 'tahun (umur)', 'kata HSK 1'),
 ('出租车', 'chū zū chē', 'taksi', 'kata HSK 1'), ('公司', 'gōng sī', 'perusahaan', 'kata HSK 1'), ('对不起', 'duì bu qǐ', 'maaf', 'kata HSK 1'), ('没关系', 'méi guān xi', 'tidak apa-apa', 'kata HSK 1'),
 ('经常', 'jīng cháng', 'sering', 'kata HSK 2 yang sudah diajarkan'), ('一起', 'yì qǐ', 'bersama', 'kata HSK 2 yang sudah diajarkan'), ('等', 'děng', 'menunggu', 'kata HSK 2 yang sudah diajarkan'),
 ('为什么', 'wèi shén me', 'mengapa', 'kata HSK 2, hanya dalam soal'), ('可能', 'kě néng', 'mungkin', 'kata HSK 2, hanya dalam soal'),
]


def vocab_table():
    rows = ''
    for hz, py, ar, note in VOC:
        w = word(hz, py); c = w.toks[0]['col']
        pd = py.replace(' r', 'r') if hz.endswith('儿') else py
        rows += '<tr><td class="w"><span class="hw w%d">%s</span></td><td><span class="hw w%d">%s</span></td><td class="mn" lang="id">%s (%s)</td></tr>' % (c, hz, c, pd, ar, note)
    return '<div class="tw"><table><thead><tr><th>Kata</th><th>Pinyin</th><th>Arti</th></tr></thead><tbody>%s</tbody></table></div>' % rows


def build():
    s = open('/home/claude/vocab-1/listening-11/2026-12/listening-11_jumat_4_12_2026.html', encoding='utf-8').read()
    s = s.replace('l11-zh', 'l45-zh')
    s = re.sub(r'<title>.*?</title>', '<title>Listening 45 Short Conversation · Mandarin HSK 1</title>', s, count=1)
    a = s.index('<main class="wrap">'); b = s.index('</main>')
    sub = 'Fase 1, Selasa 29 Desember 2026. Format 20 soal: Bagian A tiga cerita berbeda (lima soal per cerita: tiga tersurat, dua tersirat), Bagian B lima dialog singkat (satu soal per dialog). Tema: Teknologi: Ponsel, Komputer, dan Internet (HSK 1). Kata HSK 2 yang baru (上网, 网上, 打开, 帮, 帮忙, 告诉, 忘, 记得, 手, 手表, 完, 一会儿, 有意思, 意思, 准备) ditandai sebagai kata baru dan sama dengan Vocab 44.'
    head = ('<main class="wrap">\n  <div style="display:flex;flex-direction:column;gap:10px">\n    <h1>Listening 45: Short Conversation · Mandarin HSK 1</h1>\n    <p class="sub" lang="id">%s</p>\n'
            '    <ol class="how" lang="id">\n      <li>Putar audio tiap kartu (cerita dan dialog diputar dua kali), lalu jawab soalnya. Boleh diputar ulang.</li>\n'
            '      <li>Setelah menjawab, pembahasan terbuka: alasan pilihanmu bila salah, jawaban benar, contoh, dan tip. Skor dihitung dari 20. Transkrip, grammar, dan vocabulary terbuka setelah semua soal dijawab.</li>\n    </ol>\n'
            '    <div class="tools"><button type="button" class="btn" data-tog="nopy" data-l="Pinyin" aria-pressed="true">Pinyin: On</button><button type="button" class="btn" data-tog="notr" data-l="Terjemahan" aria-pressed="true">Terjemahan: On</button></div>\n  </div>\n') % sub
    pack = ('<section class="pack" id="l45-zh" lang="zh-Hans">' + cards() +
            '<div class="card"><div class="bar"><span class="score" aria-live="polite" lang="id">Belum dijawab</span><span style="display:flex;gap:8px;flex-wrap:wrap"><button type="button" class="btn peek" lang="id">Lihat semua pembahasan</button><button type="button" class="btn reset" lang="id">Ulangi</button></span></div></div>'
            '<div class="shared" hidden><div class="card"><h3 lang="id">Transkrip</h3>' + transcript() + '</div>'
            '<div class="card"><h3 lang="id">Grammar</h3><div class="exs" style="gap:12px">' + grammar() + '</div></div>'
            '<div class="card"><h3 lang="id">Vocabulary</h3>' + vocab_table() + '</div></div></section>\n'
            '<p class="sub" lang="id" style="font-size:.85rem">Sumber/acuan: silabus HSK 3.0 (2025), HSK 1 (butir 连动句, 介词 在, 方位名词 上、里, 动态助词 了, 动量补语 一下, 程度副词 有点儿, 否定副词 不要). Semua kata cerita, dialog, dan soal dari daftar HSK 1, kecuali kata HSK 2 yang ditandai sebagai kata baru (上网, 网上, 打开, 帮, 帮忙, 告诉, 忘, 记得, 手, 手表, 完, 一会儿, 有意思, 意思, 为什么, 可能) dan kata HSK 2 yang sudah diajarkan di kelas sebelumnya (一起, 经常, 等, 累, 游泳, 篮球, 打); nama tokoh (小红, 小王, 小明, 小李, 王老师) bukan kosakata target. Audio: Kokoro TTS v1.1-zh (suara bawaan Mandarin), dicek dengan ASR SenseVoice; kelas dibuat dengan bantuan Claude.</p>\n')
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
