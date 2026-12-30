import sys, os, re, json, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zhlib
from zhlib import *
import zh1214_gw as OLD  # pakai ulang JS Kalimat Vocab dan helper
import zh1231_gw_s
from zh1231_gw_s import S, disp
ROOT = '/tmp/work-zh'
OUT = ROOT + '/grammar-writing-48/2026-12/grammar-writing-48_kamis_31_12_2026.html'
H1 = json.load(open('/tmp/hsk/New HSK (2025)/hsk_all_words.json'))['hsk1']
KALIMAT_JS = OLD.KALIMAT_JS


def head_glyphs(sents, sep=' / '):
    return sep.join(x if isinstance(x, str) else x.glyph() for x in sents)


def fs(s): return s.glyph() + ' (' + s.py + ')'


def art(heads, mean, exs, note):
    e = ''.join('<div class="exl"><div class="zhq">%s</div><div class="gloss" lang="id">%s</div></div>' % (s.glyph(), s.tr(t)) for s, t in exs)
    return '<article class="gp"><h4 class="gph">%s</h4><p class="mean" lang="id">%s</p><div class="exs">%s</div><p class="note" lang="id">%s</p></article>' % (head_glyphs(heads), mean, e, note)


# contoh berkunci: nama -> (kalimat, terjemahan berkunci)
EX = {
 'A1': ('今年 是 二 零 二 六 年 。', '{今年:Tahun ini} {是:adalah} tahun 2026.'),
 'A2': ('明年 是 二 零 二 七 年 。', '{明年:Tahun depan} {是:adalah} tahun 2027.'),
 'A3': ('今天 是 二 零 二 六 年 十 二 月 三 十 一 号 。', '{今天:Hari ini} {是:adalah} tanggal 31 Desember 2026.'),
 'A4': ('明天 是 二 零 二 七 年 一 月 一 号 ， 星期五 。', '{明天:Besok} {是:adalah} 1 Januari 2027, {星期五:hari Jumat}.'),
 'A5': ('二 零 二 七 年 一 月 一 号 是 新年 。', 'Tanggal 1 Januari 2027 adalah {新年:tahun baru}.'),
 'B1': ('一 年 有 十 二 个 月 。', 'Satu {年:tahun} {有:ada} dua belas bulan.'),
 'B2': ('一 年 有 三 百 六 十 五 天 。', 'Satu {年:tahun} {有:ada} 365 hari.'),
 'B3': ('我 学 了 两 年 汉语 。', '{我:Aku} {学:belajar} sudah dua {年:tahun} {汉语:bahasa Mandarin}.'),
 'B4': ('现在 是 二 月 ， 我 工作 了 两 个 月 。', '{现在:Sekarang} bulan Februari, {我:aku} {工作:bekerja} sudah dua bulan.'),
 'B5': ('你 学 了 几 年 汉语 ？', '{你:Kamu} {学:belajar} sudah {几:berapa} {年:tahun} {汉语:bahasa Mandarin}?'),
 'C1': ('三 年 前 我 不 认识 他 。', 'Tiga {年:tahun} {前:lalu} {我:aku} {不:tidak} {认识:mengenal} {他:dia}.'),
 'C2': ('一 年 后 我 想 去 中国 工作 。', 'Satu {年:tahun} {后:lagi} {我:aku} {想:ingin} {去:pergi ke} {中国:Tiongkok} {工作:bekerja}.'),
 'C3': ('两 个 月 后 我 要 买 新 手机 。', 'Dua bulan {后:lagi} {我:aku} {要:akan} {买:membeli} {新:baru} {手机:ponsel}.'),
 'C4': ('现在 我 会 说 汉语 了 。', '{现在:Sekarang} {我:aku} {会:sudah bisa} {说:berbicara} {汉语:bahasa Mandarin}.'),
 'C5': ('三 年 前 我 不 会 说 汉语 ， 现在 会 了 。', 'Tiga {年:tahun} {前:lalu} aku tidak bisa {说:berbicara} {汉语:bahasa Mandarin}, {现在:sekarang} {会:sudah bisa}.'),
 'D1': ('去年 我 学 了 汉语 。', '{去年:Tahun lalu} {我:aku} {学:belajar} {汉语:bahasa Mandarin}.'),
 'D2': ('去年 我 没有 工作 。', '{去年:Tahun lalu} {我:aku} {没有:tidak} {工作:bekerja}.'),
 'D3': ('今年 我 认识 了 很 多 新 朋友 。', '{今年:Tahun ini} {我:aku} {认识:berkenalan dengan} banyak {新:baru} {朋友:teman}.'),
 'D4': ('明年 我 想 去 中国 学习 。', '{明年:Tahun depan} {我:aku} {想:ingin} {去:pergi ke} {中国:Tiongkok} {学习:belajar}.'),
 'D5': ('明年 我 会 有 很 多 时间 。', '{明年:Tahun depan} {我:aku} {会:akan} {有:punya} banyak {时间:waktu}.'),
 'E1': ('明年 再 来 吧 。', '{明年:Tahun depan} {再:lagi} {来:datang} ya.'),
 'E2': ('手机 太 贵 了 ， 我 明年 再 买 。', '{手机:Ponsel} {太:terlalu} {贵:mahal}, {我:aku} {明年:tahun depan} {再:baru} {买:beli}.'),
 'E3': ('我 还 想 学习 汉语 。', '{我:Aku} {还:masih} {想:ingin} {学习:belajar} {汉语:bahasa Mandarin}.'),
 'E4': ('明年 我们 还 要 一起 吃 饺子 。', '{明年:Tahun depan} {我们:kami} {还:tetap} {要:akan} {一起:bersama} {吃:makan} {饺子:pangsit}.'),
 'E5': ('今年 不要 太 忙 。', '{今年:Tahun ini} {不要:jangan} {太:terlalu} {忙:sibuk}.'),
}


def E(k):
    s, t = EX[k]
    return ex(S(s), t)


def EXL(*ks):
    return [(S(EX[k][0]), EX[k][1]) for k in ks]


def pola():
    a1 = art(['二 零 二 七 年', '年 + 月 + 号 + 星期', '几 月 几 号'],
        'Pola utama 1 (butir HSK 1: 年、月、日、星期表示法, 数的表达法). Tahun dibaca ANGKA PER ANGKA lalu ditutup 年: 2026 = 二零二六年 (èr líng èr liù nián), 2027 = 二零二七年; angka 0 dibaca 零 (líng), bukan 千 atau 百. Tanggal selalu dari satuan besar ke kecil: tahun, bulan (angka + 月), tanggal (angka + 号), lalu hari (星期五): 二零二七年一月一号, 星期五. Nama bulan memakai 二 (二月), bukan 两. Pertanyaan: 几月几号？ = tanggal berapa? Kata benda waktu menjadi predikat tanpa 是 dalam bahasa lisan (今天星期四), tetapi dengan tanggal lengkap 是 sering dipakai.',
        EXL('A1', 'A2', 'A3', 'A4', 'A5'),
        'Formal: ' + fs(S('请问 ， 今天 是 几 月 几 号 ？')) + ' = Permisi, hari ini tanggal berapa? Sehari-hari: ' + fs(S('今天 几 号 ？')) + ' = Tanggal berapa hari ini? Salah umum: 今年 是 两 千 零 二 十 六 年 (tahun dibaca angka per angka: 二零二六年), 一 号 一 月 (bulan dulu: 一月一号), 两 月 (nama bulan pakai 二: 二月).')
    a2 = art(['数 + 年 / 个月', '二 vs 两', '有 + angka (多少 / 几)'],
        'Pola utama 2 (butir HSK 1: 时量词 年, 数量短语, 有字句). Durasi dibentuk dari angka + 年 (一年, 两年) atau angka + 个 + 月 (两个月); 年 sendiri sudah penghitung waktu tanpa 个. Sebelum penghitung dipakai 两 (liǎng), bukan 二: 两年, 两个月, 两个小时. Tetapi untuk NAMA bulan atau tanggal, tahun, dan hitungan memakai 二: 二月, 二号, 二零二七年. Kata kerja + 了 + durasi + objek = sudah melakukan selama itu: 我学了两年汉语. “Ada” dengan jumlah memakai 有: 一年有十二个月, 一年有三百六十五天. Tanya durasi dengan 几: 学了几年？',
        EXL('B1', 'B2', 'B3', 'B4', 'B5'),
        'Formal: ' + fs(S('请问 ， 您 学 了 几 年 汉语 ？')) + ' = Permisi, sudah berapa tahun Anda belajar bahasa Mandarin? Sehari-hari: ' + fs(S('你 学 了 几 年 汉语 ？')) + ' = Udah berapa tahun belajar Mandarin? Salah umum: 我 学 了 二 年 汉语 (durasi pakai 两: 两年), 我 学 汉语 了 两 年 (了 sesudah kata kerja: 学了两年汉语), 我 工作 了 两 月 (两个月, bukan 两月).')
    a3 = art(['数 + 年 / 个月 + 前', '数 + 年 / 个月 + 后', '……了 (perubahan)'],
        'Pola pendukung 1 (butir HSK 1: 方位名词 前、后 dan 语气助词 了2). Jarak waktu dari sekarang: durasi + 前 (qián) = … yang lalu, durasi + 后 (hòu) = … lagi / … kemudian. Frasa ini adalah keterangan waktu yang ditaruh SEBELUM kata kerja (atau di awal kalimat): 三年前我不认识他, 一年后我想去中国. Jangan memakai 前 dan 后 di depan angka (前三年 berarti tiga tahun pertama). 了 di akhir kalimat (了2) menandai perubahan keadaan: 三年前我不会说汉语，现在会了 = dulu belum bisa, sekarang sudah bisa.',
        EXL('C1', 'C2', 'C3', 'C4', 'C5'),
        'Formal: ' + fs(S('请问 ， 您 三 年 前 在 哪儿 工作 ？')) + ' = Permisi, tiga tahun lalu Anda bekerja di mana? Sehari-hari: ' + fs(S('三 年 前 你 在 哪儿 工作 ？')) + ' = Tiga tahun lalu kerja di mana? Salah umum: 前 三 年 我 不 认识 他 (durasi sebelum 前: 三年前), 三 年 后 untuk “tiga tahun lalu” (后 = lagi/kemudian), 我 会 说 汉语 了 现在 (kata waktu di depan: 现在我会说汉语了).')
    a4 = art(['去年 / 今年 + V + 了', '没有 + V', '明年 + 想 / 要 / 会 + V'],
        'Pola pendukung 2 (butir HSK 1: 动态助词 了1, 否定副词 没有, 能愿动词 想、要、会). Kilas balik (sudah terjadi): kata kerja + 了, dan penyangkalannya memakai 没有 TANPA 了: 去年我学了汉语 / 去年我没有工作. Rencana dan prediksi (belum terjadi): 想 (ingin), 要 (akan / harus), 会 (akan): 明年我想去中国学习, 明年我会有很多时间. Kata waktu tidak mengubah bentuk kata kerja; 了 dan 想/要/会 yang menunjukkan masa lalu atau masa depan. Jangan memakai 了 untuk rencana.',
        EXL('D1', 'D2', 'D3', 'D4', 'D5'),
        'Formal: ' + fs(S('请问 ， 您 明年 想 做 什么 ？')) + ' = Permisi, apa yang ingin Anda lakukan tahun depan? Sehari-hari: ' + fs(S('明年 你 想 做 什么 ？')) + ' = Tahun depan mau ngapain? Salah umum: 去年 我 没有 工作 了 (penyangkalan 没有 tanpa 了), 明年 我 去 了 中国 untuk rencana (了 untuk yang sudah terjadi: 明年我想去中国), 去年 我 不 工作 untuk kejadian lampau (pakai 没有: 去年我没有工作).')
    a5 = art(['再 + V', '还 + 想 / 要 + V', '不要 + V'],
        'Pola pendukung 3 (butir HSK 1: 频率副词 再1, 关联副词 还1, 否定副词 不要). 再 (zài) + kata kerja = melakukan lagi di waktu yang BELUM tiba, sering untuk menunda: 明年再来吧, 我明年再买. 还 (hái) + 想/要 = masih / tetap ingin atau akan: 我还想学习汉语, 明年我们还要一起吃饺子. 不要 (bú yào) + kata kerja / kata sifat = jangan …: 今年不要太忙. 再 dan 还 sama-sama ditaruh SEBELUM kata kerja atau 想/要, bukan di akhir.',
        EXL('E1', 'E2', 'E3', 'E4', 'E5'),
        'Formal: ' + fs(S('请 您 明年 再 来 。')) + ' = Silakan Anda datang lagi tahun depan. Sehari-hari: ' + fs(S('明年 再 来 吧 。')) + ' = Tahun depan datang lagi ya. Salah umum: 我 明年 还 买 untuk menunda (menunda memakai 再: 我明年再买), 我 想 学习 汉语 还 (还 sebelum 想: 我还想学习汉语), 不要 今年 太 忙 (kata waktu sebelum 不要: 今年不要太忙).')
    return ('<h3 lang="id">Pola utama: tahun, bulan, tanggal (二零二七年一月一号); durasi 一年 / 两年 dan 二 vs 两; pola pendukung: 前 / 后, 了 (perubahan), 了 vs 没有 vs 想/要/会, 再 / 还 / 不要</h3>'
            '<p class="instr" lang="id">Tema sama dengan Listening 49 dan Vocab 48 hari ini: tahun baru, kilas balik, dan rencana. Butir resmi HSK 1 (silabus 2025, acuan krmanik/HSK-3.0 “HSK Grammar/HSK 1.txt”): 年、月、日、星期表示法; 数的表达法; 时量词; 方位名词 前、后; 动态助词 了1; 语气助词 了2; 能愿动词 想、要、会; 否定副词 没有、不要; 频率副词 再; 关联副词 还. Kata baru HSK 2 yang ditandai: 快乐 dan 希望 (kata inti Vocab 48). Tiap pola punya bentuk Formal dan Sehari-hari serta contoh salah umum.</p>'
            '<div class="exs" style="gap:12px">' + a1 + a2 + a3 + a4 + a5 + '</div>')


_RNG = random.Random(1231)


def mcq_g():
    qs = []

    def add(q, items, why, tip):
        """items[0] = jawaban benar; urutan opsi diacak (seed tetap) dan pembahasan ikut diacak."""
        idx = list(range(len(items)))
        _RNG.shuffle(idx)
        opts = [items[i].glyph() for i in idx]
        ans = idx.index(0)
        qs.append(dict(q=q, opts=opts, ans=ans, why=[kw(why[i]) for i in idx], tip=tip))

    add('“Tahun ini adalah tahun 2026.” dalam bahasa Mandarin adalah …',
        [S('今年 是 二 零 二 六 年 。'), S('今年 是 两 千 零 二 十 六 年 。'), S('今年 是 二 十 六 年 。'), S('今年 是 年 二 零 二 六 。')],
        ['Benar. Tahun dibaca angka per angka lalu 年: 二零二六年. ' + E('A1'),
         'Tahun tidak dibaca sebagai bilangan biasa (两千零二十六); baca angka satu per satu. ' + E('A1'),
         'Harus ada empat angka (二零二六), bukan dua. ' + E('A1'),
         '年 ditaruh sesudah angka, bukan sebelumnya. ' + E('A1')],
        'Tahun = angka per angka + 年; 0 = 零.')
    add('“Besok tanggal 1 Januari 2027, hari Jumat.” dalam bahasa Mandarin adalah …',
        [S('明天 是 二 零 二 七 年 一 月 一 号 ， 星期五 。'), S('明天 是 一 号 一 月 二 零 二 七 年 ， 星期五 。'), S('明天 是 二 零 二 七 年 一 号 一 月 ， 星期五 。'), S('明天 是 星期五 ， 一 号 一 月 二 零 二 七 年 。')],
        ['Benar. Urutan: tahun, bulan, tanggal, hari. ' + E('A4'),
         'Urutan terbalik; dalam bahasa Mandarin mulai dari satuan terbesar. ' + E('A4'),
         'Bulan (月) harus sebelum tanggal (号). ' + E('A4'),
         'Hari ditaruh di akhir, sesudah tanggal. ' + E('A4')],
        'Besar → kecil: 年, 月, 号, 星期.')
    add('“Satu tahun ada dua belas bulan.” dalam bahasa Mandarin adalah …',
        [S('一 年 有 十 二 个 月 。'), S('一 年 是 十 二 个 月 。'), S('一 年 有 十 二 月 。'), S('一 年 十 二 个 有 月 。')],
        ['Benar. 一年 + 有 + angka + 个月. ' + E('B1'),
         '有 dipakai untuk “mengandung / ada sejumlah”; 是 bukan pilihan untuk jumlah di sini. ' + E('B1'),
         'Durasi/hitungan bulan memakai 个月 (十二个月), bukan 月 saja. ' + E('B1'),
         '有 sebelum angka; jangan taruh sesudah 个. ' + E('B1')],
        '一年有十二个月.')
    add('“Aku sudah belajar bahasa Mandarin selama dua tahun.” dalam bahasa Mandarin adalah …',
        [S('我 学 了 两 年 汉语 。'), S('我 学 了 二 年 汉语 。'), S('我 学 汉语 了 两 年 。'), S('我 两 年 学 了 汉语 。')],
        ['Benar. Kata kerja + 了 + 两年 + objek. ' + E('B3'),
         'Sebelum penghitung 年 dipakai 两, bukan 二. ' + E('B3'),
         '了 menempel pada kata kerja (学了), durasi sebelum objek. ' + E('B3'),
         'Durasi sesudah 了, bukan sebelum kata kerja. ' + E('B3')],
        'V + 了 + 两年 + objek.')
    add('“Aku sudah bekerja dua bulan.” dalam bahasa Mandarin adalah …',
        [S('我 工作 了 两 个 月 。'), S('我 工作 了 两 月 。'), S('我 工作 了 二 个 月 。'), S('我 工作 了 个 两 月 。')],
        ['Benar. 两 + 个 + 月 untuk durasi. ' + E('B4'),
         'Durasi bulan perlu 个: 两个月. ' + E('B4'),
         'Sebelum 个 dipakai 两, bukan 二. ' + E('B4'),
         'Urutan: angka, 个, 月. ' + E('B4')],
        '两个月 = dua bulan; 二月 = Februari.')
    add('“Tiga tahun lalu aku tidak mengenalnya.” dalam bahasa Mandarin adalah …',
        [S('三 年 前 我 不 认识 他 。'), S('前 三 年 我 不 认识 他 。'), S('三 年 后 我 不 认识 他 。'), S('三 前 年 我 不 认识 他 。')],
        ['Benar. Durasi + 前 = … yang lalu. ' + E('C1'),
         '前三年 berarti tiga tahun pertama, bukan tiga tahun lalu. ' + E('C1'),
         '后 = lagi / kemudian, kebalikan 前. ' + E('C2'),
         '前 sesudah 年, bukan sebelumnya: 三年前. ' + E('C1')],
        '三年前 = tiga tahun lalu; 三年后 = tiga tahun lagi.')
    add('“Satu tahun lagi aku ingin pergi ke Tiongkok bekerja.” dalam bahasa Mandarin adalah …',
        [S('一 年 后 我 想 去 中国 工作 。'), S('一 年 前 我 想 去 中国 工作 。'), S('后 一 年 我 想 去 中国 工作 。'), S('我 想 去 中国 工作 一 年 后 。')],
        ['Benar. Durasi + 后 di awal kalimat. ' + E('C2'),
         '前 = lalu; kalimat ini tentang rencana, jadi pakai 后. ' + E('C1'),
         'Durasi dulu, lalu 后: 一年后. ' + E('C2'),
         'Kata waktu ditaruh sebelum kata kerja, bukan di akhir. ' + E('C2')],
        'Rencana = 后; kejadian lampau = 前.')
    add('“Sekarang aku sudah bisa berbicara bahasa Mandarin.” dalam bahasa Mandarin adalah …',
        [S('现在 我 会 说 汉语 了 。'), S('现在 我 会 了 说 汉语 。'), S('现在 会 我 说 汉语 了 。'), S('现在 我 说 会 汉语 了 。')],
        ['Benar. 了2 di akhir kalimat menandai perubahan. ' + E('C4'),
         '了 di akhir kalimat, bukan di tengah. ' + E('C4'),
         'Subjek (我) sebelum 会. ' + E('C4'),
         '会 sebelum kata kerja: 会说. ' + E('C4')],
        '会 + V + 了 = sudah bisa.')
    add('“Tahun lalu aku tidak bekerja.” dalam bahasa Mandarin adalah …',
        [S('去年 我 没有 工作 。'), S('去年 我 不 工作 。'), S('去年 我 没有 工作 了 。'), S('没有 去年 我 工作 。')],
        ['Benar. Kejadian lampau disangkal dengan 没有. ' + E('D2'),
         '不 dipakai untuk kebiasaan atau keinginan, bukan penyangkalan peristiwa lampau. ' + E('D2'),
         '没有 dan 了 tidak dipakai bersamaan. ' + E('D2'),
         '没有 ditaruh sebelum kata kerja, sesudah subjek. ' + E('D2')],
        '没有 + V tanpa 了.')
    add('“Tahun depan aku akan punya banyak waktu.” dalam bahasa Mandarin adalah …',
        [S('明年 我 会 有 很 多 时间 。'), S('明年 我 有 了 很 多 时间 。'), S('明年 我 没有 很 多 时间 。'), S('明年 会 我 有 很 多 时间 。')],
        ['Benar. 会 + kata kerja untuk prediksi. ' + E('D5'),
         '了 untuk yang sudah terjadi, bukan masa depan. ' + E('D1'),
         '没有 membuat artinya berlawanan (tidak punya banyak waktu). ' + E('D2'),
         'Subjek (我) sebelum 会. ' + E('D5')],
        '明年 + 会 / 想 / 要 + V.')
    add('“Aku tidak membeli ponsel sekarang; aku beli tahun depan.” dalam bahasa Mandarin adalah …',
        [S('我 明年 再 买 。'), S('我 再 明年 买 。'), S('我 明年 还 买 。'), S('我 明年 买 再 。')],
        ['Benar. 再 + kata kerja untuk melakukan nanti. ' + E('E2'),
         'Kata waktu (明年) sebelum 再. ' + E('E2'),
         '还 = masih; untuk menunda pembelian dipakai 再. ' + E('E3'),
         '再 ditaruh sebelum kata kerja, bukan di akhir. ' + E('E1')],
        '再 + V = nanti lagi / baru.')
    add('“Tahun depan kami tetap akan makan pangsit bersama.” dalam bahasa Mandarin adalah …',
        [S('明年 我们 还 要 一起 吃 饺子 。'), S('明年 我们 再 要 一起 吃 饺子 。'), S('明年 我们 一起 还 要 吃 饺子 。'), S('明年 我们 还 要 吃 一起 饺子 。')],
        ['Benar. 还 + 要 + 一起 + kata kerja. ' + E('E4'),
         '再 dipakai untuk menunda; untuk “tetap / masih akan” pakai 还. ' + E('E2'),
         '还要 sebelum 一起. ' + E('E4'),
         '一起 sebelum kata kerja (一起吃). ' + E('E4')],
        '还要 = tetap akan.')
    add('“Tahun ini jangan terlalu sibuk.” dalam bahasa Mandarin adalah …',
        [S('今年 不要 太 忙 。'), S('今年 没 太 忙 。'), S('今年 不要 忙 太 。'), S('今年 太 不要 忙 。')],
        ['Benar. 不要 + 太 + kata sifat. ' + E('E5'),
         '没 menyangkal kejadian lampau; larangan memakai 不要. ' + E('D2'),
         '太 sebelum kata sifat. ' + E('E5'),
         '不要 sebelum 太. ' + E('E5')],
        '不要 = jangan.')
    return dict(t='mcq', title='Pilihan ganda: tahun dan tanggal, durasi 两 vs 二, 前 / 后, 了 / 没有 / 想 / 会, 再 / 还', instr='Pilih satu jawaban. Pembahasan muncul setelah menjawab.', qs=qs)


def fill_g():
    qs = []

    def add(q, ans, show, e, hint, tip): qs.append(dict(q=q, ans=ans, show=show, e=kw(e), hint=hint, tip=tip))
    add('今年是二零二六___。 (tahun; satu huruf; hanzi atau pinyin)', ['nian', '年'], 'nián (年)', '今年是二零二六{年:年}. ' + E('A1'), 'tanpa nada', 'Tahun = angka per angka + 年.')
    add('明天是一___一号。 (bulan; satu huruf; hanzi atau pinyin)', ['yue', '月'], 'yuè (月)', '明天是一{月:月}一号. ' + E('A4'), 'tanpa nada', 'Bulan = angka + 月.')
    add('一年有十二个___。 (bulan; satu huruf; hanzi atau pinyin)', ['yue', '月'], 'yuè (月)', '一年有十二个{月:月}. ' + E('B1'), 'tanpa nada', '十二个月 = dua belas bulan.')
    add('我学了___年汉语。 (dua; satu huruf; hanzi atau pinyin)', ['liang', '两'], 'liǎng (两)', '我学了{两:两}年汉语. ' + E('B3'), 'tanpa nada', 'Sebelum penghitung 年 pakai 两.')
    add('三年___我不认识他。 (lalu; satu huruf; hanzi atau pinyin)', ['qian', '前'], 'qián (前)', '三年{前:前}我不认识他. ' + E('C1'), 'tanpa nada', 'Durasi + 前 = … yang lalu.')
    add('一年___我想去中国工作。 (lagi / kemudian; satu huruf; hanzi atau pinyin)', ['hou', '后'], 'hòu (后)', '一年{后:后}我想去中国工作. ' + E('C2'), 'tanpa nada', 'Durasi + 后 = … lagi.')
    add('现在我会说汉语___。 (partikel perubahan; satu huruf; hanzi atau pinyin)', ['le', '了'], 'le (了)', '现在我会说汉语{了:了}. ' + E('C4'), 'tanpa nada', '了 di akhir kalimat = keadaan berubah.')
    add('去年我___有工作。 (tidak; satu huruf; hanzi atau pinyin)', ['mei', '没'], 'méi (没)', '去年我{没有:没}有工作. ' + E('D2'), 'tanpa nada', '没有 untuk menyangkal kejadian lampau.')
    add('明年我们___要一起吃饺子。 (tetap / masih; satu huruf; hanzi atau pinyin)', ['hai', '还'], 'hái (还)', '明年我们{还:还}要一起吃饺子. ' + E('E4'), 'tanpa nada', '还要 = tetap akan.')
    add('手机太贵了，我明年___买。 (baru / lagi nanti; satu huruf; hanzi atau pinyin)', ['zai', '再'], 'zài (再)', '手机太贵了，我明年{再:再}买. ' + E('E2'), 'tanpa nada', '再 + V = melakukan nanti.')
    add('今年___要太忙。 (jangan; satu huruf; hanzi atau pinyin)', ['bu', '不'], 'bú (不) → 不要', '今年{不要:不}要太忙. ' + E('E5'), 'tanpa nada', '不要 = jangan.')
    add('明年我___有很多时间。 (akan; satu huruf; hanzi atau pinyin)', ['hui', '会'], 'huì (会)', '明年我{会:会}有很多时间. ' + E('D5'), 'tanpa nada', '会 + V = akan (prediksi).')
    return dict(t='fill', title='Isian', instr='Ketik jawaban lalu tekan Periksa. Pinyin tanpa nada diterima, kecuali soal yang meminta hanzi.', qs=qs)


def writing():
    m = S('去年 我 在 学校 学习 。 今年 我 在 公司 工作 ， 认识 了 很 多 新 朋友 。 明年 我 想 去 中国 学习 汉语 ， 还 想 和 家人 一起 吃 饺子 。 新年 快乐 ！')
    tr = ('{去年:Tahun lalu} {我:aku} {在:di} {学校:sekolah} {学习:belajar}. {今年:Tahun ini} {我:aku} {在:di} {公司:perusahaan} {工作:bekerja}, {认识:berkenalan dengan} banyak {新:baru} {朋友:teman}. '
          '{明年:Tahun depan} {我:aku} {想:ingin} {去:pergi ke} {中国:Tiongkok} {学习:belajar} {汉语:bahasa Mandarin}, {还:juga} {想:ingin} {和:bersama} {家人:keluarga} {一起:bersama} {吃:makan} {饺子:pangsit}. {新年:Tahun baru} {快乐:bahagia}!')
    prompt = ('Tulis kilas balik dan rencanamu: apa yang kamu lakukan tahun lalu atau tahun ini, dan apa rencanamu tahun depan. Tulis 3 sampai 6 kalimat sederhana: (1) satu kalimat tentang 去年 atau 今年 dengan 了 atau 没有 (去年我在学校学习 / 今年我认识了很多新朋友), (2) satu kalimat rencana 明年 dengan 想 / 要 / 会 (明年我想去中国), (3) jarak waktu dengan 前 atau 后 bila bisa (一年后我想工作), (4) satu kalimat dengan 也 / 还 / 再, dan (5) ucapan penutup 新年快乐！ '
              'Pakai kata hari ini bila bisa (今年, 去年, 明年, 新, 新年, 年, 家人, 学习, 工作, 时间, 认识, 爱, 钱, 快乐, 希望) dan kata lama (想, 要, 朋友, 高兴, 现在).')
    copy = ('Tingkat: HSK 1 (Mandarin, Fase 1)\nKelas: Grammar+Writing 48, Kamis 31 Desember 2026\nSoal: ' + prompt + '\n\nJawaban saya:\n{{ANSWER}}\n\n'
            'Tolong koreksi jawaban saya: tunjukkan setiap kesalahan beserta alasannya, tuliskan versi perbaikannya (hanzi plus pinyin), beri skor per kriteria (isi, pola, kosakata, hanzi dan tanda baca), dan beri 3 catatan prioritas untuk latihan berikutnya.')
    return dict(t='writing', title='Writing: kilas balik dan rencana tahun baru', level='HSK 1: 3 sampai 6 kalimat sederhana', prompt=prompt, placeholder='Contoh awal: 去年我在学校学习。',
        checks=[dict(label='3 sampai 6 kalimat', kind='sent', min=3, max=6),
                dict(label='Menyebut kilas balik (去年 atau 今年)', kind='re', re='去年|今年'),
                dict(label='Menyebut rencana (明年 atau 一年后/两年后)', kind='re', re='明年|后'),
                dict(label='Memakai 想, 要, atau 会 untuk rencana', kind='re', re='想|要|会'),
                dict(label='Memakai 了 atau 没有 untuk kejadian yang sudah terjadi', kind='re', re='了|没有'),
                dict(label='Memakai 也, 还, atau 再', kind='re', re='也|还|再'),
                dict(label='Berakhir dengan tanda baca (。！？)', kind='end')],
        model=m.glyph() + '<br><span class="ir" lang="id">' + m.tr(tr) + '</span><br><span class="ir">' + m.py + '</span>',
        rubric=['Isi (2 poin): kilas balik (去年 atau 今年), rencana (明年), dan ucapan atau perasaan penutup.',
                'Pola (2 poin): kata waktu sebelum kata kerja; V + 了 atau 没有 untuk masa lalu; 想 / 要 / 会 untuk rencana; 前 / 后 untuk jarak waktu; 也 / 还 / 再 dengan tepat.',
                'Kosakata (1 poin): memakai kata dari kelas hari ini (今年, 去年, 明年, 新, 新年, 年, 家人, 学习, 工作, 时间, 认识, 爱, 钱, 快乐, 希望).'],
        copy=copy)


# ---------- 5 soal: buat kalimat dari vocab hari ini ----------
KAL = [
 dict(hz='认识', py='rèn shi', ar='mengenal; berkenalan', cls='kata kerja (HSK 1)', ctx='Katakan tahun ini kamu berkenalan dengan banyak teman baru.', re='认识', minc=6,
      model=S('今年 我 认识 了 很 多 新 朋友 。'), tr='{今年:Tahun ini} {我:aku} {认识:berkenalan dengan} banyak {新:baru} {朋友:teman}.',
      note='认识 + orang; 了 sesudah kata kerja menandakan sudah terjadi; 很多 langsung di depan benda tanpa 的: 很多新朋友.', err='我 认识 很 多 的 朋友 (很多 tanpa 的: 很多朋友).'),
 dict(hz='家人', py='jiā rén', ar='anggota keluarga', cls='kata benda (HSK 1)', ctx='Katakan seluruh keluargamu ada di rumah saat tahun baru.', re='家人', minc=6,
      model=S('新年 我 的 家人 都 在 家 。'), tr='{新年:Saat tahun baru} {家人:anggota keluargaku} {都:semuanya} {在:ada di} {家:rumah}.',
      note='都 ditaruh sebelum kata kerja atau 在: 家人都在家. 家人 = anggota keluarga (bisa banyak orang).', err='我 的 家人 在 都 家 (都 sebelum 在: 家人都在家).'),
 dict(hz='时间', py='shí jiān', ar='waktu', cls='kata benda (HSK 1)', ctx='Tanyakan apakah temanmu punya waktu besok malam.', re='时间', minc=6,
      model=S('明天 晚上 你 有 时间 吗 ？'), tr='{明天:Besok} {晚上:malam} {你:kamu} {有:punya} {时间:waktu}?',
      note='有时间 = punya waktu, 没有时间 = tidak punya waktu. Kata waktu (明天晚上) sebelum kata kerja.', err='你 明天 晚上 时间 有 吗 (有 sebelum 时间: 你有时间吗).'),
 dict(hz='新', py='xīn', ar='baru', cls='kata sifat (HSK 1)', ctx='Katakan tahun depan kamu ingin membeli ponsel baru.', re='新', minc=6,
      model=S('明年 我 想 买 一 个 新 手机 。'), tr='{明年:Tahun depan} {我:aku} {想:ingin} {买:membeli} satu {新:baru} {手机:ponsel}.',
      note='新 + benda; penghitung (一个) sebelum 新: 一个新手机. 想 + kata kerja untuk rencana.', err='我 想 买 新 一 个 手机 (一个 sebelum 新: 一个新手机).'),
 dict(hz='快乐', py='kuài lè', ar='bahagia; selamat', cls='kata sifat (HSK 2, baru)', ctx='Ucapkan selamat tahun baru kepada gurumu.', re='快乐', minc=6,
      model=S('老师 ， 新年 快乐 ！'), tr='{老师:Guru}, {快乐:selamat} {新年:tahun baru}!',
      note='新年快乐 = selamat tahun baru (ucapan tetap, urutan 新年 lalu 快乐). Dengan guru, panggil 老师 lebih dulu.', err='快乐 新年 (urutan tetap: 新年快乐).'),
]


def kalimat():
    items = []
    for i, k in enumerate(KAL, 1):
        wh = word(k['hz'], k['py']).glyph()
        try:
            trh = k['model'].tr(k['tr'])
        except KeyError:
            trh = re.sub(r'\{([^:{}]+):([^{}]*)\}', r'\2', k['tr'])
        items.append(dict(hz=k['hz'], wh=wh + ' <span class="hw w%d"><b>%s</b></span> · <span lang="id">%s</span> <span class="ir" lang="id">(%s)</span>' % (word(k['hz']).toks[0]['col'], disp(k['py']), k['ar'], k['cls']),
                          ctx=k['ctx'], re=k['re'], minc=k['minc'],
                          model=k['model'].glyph() + '<br><span class="ir">%s</span><br><span class="ir" lang="id">%s</span>' % (k['model'].py, trh),
                          note=k['note'], err=k['err'], plain='%s (%s, %s)' % (k['hz'], disp(k['py']), k['ar'])))
    allowed = ''.join(sorted(set(''.join(H1) + '票开始经常一起等累生日可能为什么上网打开帮忙告诉忘记得手表完会儿有意思准备快乐希望')))
    head = ('Tingkat: HSK 1 (Mandarin, Fase 1)\nKelas: Grammar+Writing 48, Kamis 31 Desember 2026 (tema Tahun Baru: Kilas Balik dan Rencana)\n'
            'Latihan: buat SATU kalimat HSK 1 dalam bahasa Mandarin untuk tiap kata vocab hari ini (boleh memakai pola grammar hari ini).\n')
    tail = ('\nTolong koreksi tiap kalimat saya: tunjukkan kesalahan beserta alasannya, tuliskan versi perbaikannya (hanzi plus pinyin), beri skor per kriteria (kata target dipakai dengan tepat, pola/urutan kata, kosakata HSK 1, hanzi dan tanda baca), '
            'lalu beri 3 catatan prioritas untuk latihan berikutnya.')
    return dict(t='kalimat', title='Buat kalimat dari vocab hari ini', level='HSK 1: 5 kalimat, satu kata per soal',
                intro='Tulis SATU kalimat bahasa Mandarin yang memakai kata target di tiap soal. Boleh juga memakai pola grammar hari ini (tahun dan tanggal, 两 vs 二, 前 / 后, 了 / 没有 / 想 / 会, 再 / 还). Cek mandiri hanya berupa centang per kriteria karena kalimat bebas tidak bisa dinilai benar/salah mutlak; hasil lengkapnya dikoreksi Claude lewat tombol salin di bawah.',
                items=items, allowed=allowed, copy_head=head, copy_tail=tail)


def build():
    data = {'tabs': [{'id': 'pola', 'label': '1 · Pola', 'blocks': [{'t': 'html', 'html': pola()}]},
                     {'id': 'latihan', 'label': '2 · Latihan', 'blocks': [mcq_g(), fill_g()]},
                     {'id': 'writing', 'label': '3 · Writing', 'blocks': [writing()]},
                     {'id': 'kalimat', 'label': '4 · Kalimat Vocab', 'blocks': [kalimat()]}]}
    shell = ROOT + '/grammar-writing-8/2026-12/grammar-writing-8_kamis_3_12_2026.html'
    sub = 'Fase 1, Kamis 31 Desember 2026. Pola utama membaca tahun, bulan, tanggal (二零二七年一月一号), durasi 一年 / 两年 dengan 二 vs 两; pola pendukung 前 / 后 dengan 了 (perubahan), 了 vs 没有 vs 想 / 要 / 会, serta 再 / 还 / 不要. Tema Tahun Baru: Kilas Balik dan Rencana, sama dengan Listening 49 dan Vocab 48. Latihan, tugas Writing, lalu 5 soal membuat kalimat dari vocab hari ini.'
    how = ['Baca tab Pola dulu. Ada bentuk Formal dan Sehari-hari.', 'Kerjakan Latihan (pilihan ganda dan isian). Jawaban salah dibahas lengkap.', 'Tulis di tab Writing dan tab Kalimat Vocab, cek mandiri, lalu salin untuk dikoreksi Claude di Project khusus.']
    footer = ('Sumber/acuan: silabus HSK 3.0 (2025), butir grammar HSK 1 (repo krmanik/HSK-3.0, “HSK Grammar/HSK 1.txt”): 年、月、日、星期表示法; 数的表达法; 时量词; 方位名词 前、后; 动态助词 了1; 语气助词 了2; 能愿动词 想、要、会; 否定副词 没有、不要; 再1; 还1. '
              'Ide topik perbandingan dari halaman indeks grammar Mandarin Bean (不 vs 没, 了, 会/要/想, 再 vs 还); penjelasan dan contoh ditulis sendiri. Kata yang dipakai dari kosakata HSK 1, Vocab 48 (kata baru HSK 2: 快乐, 希望), dan kelas sebelumnya. Kelas dibuat dengan bantuan Claude.')
    T = 'Tahun Baru: tahun dan tanggal, 两 vs 二, 前/后, 了/没有/想/会, 再/还'
    shell_data_page(shell, OUT, 'Grammar+Writing 48 · Mandarin HSK 1 · ' + T, 'Grammar+Writing 48: Mandarin HSK 1 · ' + T, sub, how, footer, data)
    s = open(OUT, encoding='utf-8').read()
    a = "var tabs=D.tabs;"
    assert a in s
    s = s.replace(a, KALIMAT_JS + a, 1)
    b = "else if(b.t==='writing')writing(card,b);"
    assert b in s
    s = s.replace(b, b + "else if(b.t==='kalimat')kalimat(card,b);", 1)
    open(OUT, 'w', encoding='utf-8').write(s)
    print('ok', OUT, len(s))


if __name__ == '__main__':
    os.makedirs(os.path.dirname(OUT), exist_ok=True); build()
