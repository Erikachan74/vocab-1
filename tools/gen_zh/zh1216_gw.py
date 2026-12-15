import sys, os, re, json, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zhlib
from zhlib import *
import zh1216_gw_s
from zh1216_gw_s import S, disp
import zh1214_gw as OLD  # pakai ulang JS Kalimat Vocab dan helper
ROOT = '/home/claude/vocab-1'
OUT = ROOT + '/grammar-writing-26/2026-12/grammar-writing-26_rabu_16_12_2026.html'
H1 = json.load(open('/tmp/hsk/New HSK (2025)/hsk_all_words.json'))['hsk1']
KALIMAT_JS = OLD.KALIMAT_JS


def head_glyphs(sents, sep=' / '):
    return sep.join(x if isinstance(x, str) else x.glyph() for x in sents)


def fs(s): return s.glyph() + ' (' + s.py + ')'


def art(heads, mean, exs, note):
    e = ''.join('<div class="exl"><div class="zhq">%s</div><div class="gloss" lang="id">%s</div></div>' % (s.glyph(), s.tr(t)) for s, t in exs)
    return '<article class="gp"><h4 class="gph">%s</h4><p class="mean" lang="id">%s</p><div class="exs">%s</div><p class="note" lang="id">%s</p></article>' % (head_glyphs(heads), mean, e, note)


def pola():
    a1 = art([S('坐 出租车 去 饭店'), S('开车 来 学校')],
        'Pola utama 1: cara + gerak + tujuan (butir HSK 1: 连动句, “前一动作是后一动作的方式”, dua kata kerja berurutan dalam satu kalimat tanpa kata sambung). Kata kerja pertama = CARA bepergian: 坐 + kendaraan (坐出租车, 坐火车, 坐飞机) atau 开车; kata kerja kedua = arah gerak 去 / 来 / 回 + tempat. Urutan kata = urutan kejadian: 我坐出租车去饭店 = (aku) naik taksi pergi ke restoran. 去 = menjauh dari pembicara, 来 = mendekat ke pembicara, 回 = pulang ke tempat asal. Mandarin tidak punya kata “ke”: 去 + tempat langsung.',
        [(S('我 坐 出租车 去 饭店 。'), '{我:Aku} {坐:naik} {出租车:taksi} {去:pergi} ke {饭店:restoran}.'),
         (S('爸爸 坐 火车 去 公司 。'), '{爸爸:Ayah} {坐:naik} {火车:kereta} {去:pergi} ke {公司:kantor}.'),
         (S('我们 坐 飞机 去 中国 。'), '{我们:Kami} {坐:naik} {飞机:pesawat} {去:pergi} ke {中国:Tiongkok}.'),
         (S('妈妈 开车 去 超市 。'), '{妈妈:Ibu} {开车:mengemudi} {去:pergi} ke {超市:supermarket}.'),
         (S('朋友 坐 出租车 来 我 家 。'), '{朋友:Temanku} {坐:naik} {出租车:taksi} {来:datang} ke {家:rumah}ku.')],
        'Formal: ' + fs(S('我 想 坐 出租车 去 饭店 。')) + ' = Saya ingin naik taksi ke restoran. Sehari-hari: ' + fs(S('我 坐 车 去 饭店 。')) + ' = Aku naik mobil ke restoran. Salah umum: 我 去 饭店 坐 出租车 (cara DULU, tujuan kemudian: 坐出租车去饭店) dan 我 开 去 饭店 (开 harus berpasangan dengan 车: 开车去饭店).')
    a2 = art([S('你 怎么 去 ？'), S('怎么 去 学校 ？')],
        'Pola utama 2: 怎么 + kata kerja (butir HSK 1: 疑问代词 怎么). 怎么 + kata kerja menanyakan CARA: 你怎么去？ = Kamu pergi dengan cara apa / bagaimana caramu pergi? 怎么 diletakkan SEBELUM kata kerja, dan jawabannya memakai pola 1: 我坐火车去 / 我开车去. Jangan tertukar dengan 怎么样 (butir lain di daftar yang sama) yang menanyakan KEADAAN atau pendapat: 天气怎么样？ = Cuacanya bagaimana? 怎么 juga dipakai untuk heran: 你怎么不去？ = Kok kamu tidak pergi?',
        [(S('你 怎么 去 学校 ？'), '{你:Kamu} {怎么:bagaimana} {去:pergi} ke {学校:sekolah}?'),
         (S('我 坐 火车 去 。'), '{我:Aku} {坐:naik} {火车:kereta} {去:pergi}.'),
         (S('怎么 去 饭店 ？'), '{怎么:Bagaimana} {去:pergi} ke {饭店:restoran}?'),
         (S('你 怎么 来 ？'), '{你:Kamu} {怎么:bagaimana} {来:datang}?'),
         (S('今天 天气 怎么样 ？'), '{今天:Hari ini} {天气:cuacanya} {怎么样:bagaimana}?')],
        'Formal: ' + fs(S('请问 ， 怎么 去 医院 ？')) + ' = Permisi, bagaimana cara ke rumah sakit? Sehari-hari: ' + fs(S('你 怎么 去 ？')) + ' = Kamu ke sananya gimana? Salah umum: 你 去 学校 怎么 (怎么 sebelum kata kerja: 你怎么去学校) dan 你 怎么样 去 (怎么样 untuk keadaan; untuk cara pakai 怎么).')
    a3 = art([S('到 学校'), S('回 家'), S('去 商店 买 东西')],
        'Pola pendukung 1: 到, 回, dan 去 + tempat + kata kerja (butir HSK 1: 连动句 “后一动作是前一动作的目的” dan kata kerja gerak). 到 = tiba/sampai: 到 + tempat (到学校). 回 = pulang/kembali ke: 回 + tempat (回家, 回学校). Ketiganya (去, 到, 回) langsung diikuti tempat tanpa 在. Bila ada TUJUAN, kata kerja tujuan datang di AKHIR: 去商店买东西 = pergi ke toko untuk membeli barang. Bandingkan: pada pola cara (坐车去) kata kerja cara ada di DEPAN; pada pola tujuan kata kerja tujuan ada di BELAKANG.',
        [(S('我 到 学校 了 。'), '{我:Aku} sudah {到:tiba di} {学校:sekolah}.'),
         (S('爸爸 回 家 了 。'), '{爸爸:Ayah} sudah {回:pulang} ke {家:rumah}.'),
         (S('我们 去 商店 买 东西 。'), '{我们:Kami} {去:pergi} ke {商店:toko} {买:membeli} {东西:barang}.'),
         (S('他 去 电影院 看 电影 。'), '{他:Dia} {去:pergi} ke {电影院:bioskop} {看:menonton} {电影:film}.'),
         (S('明天 我 去 饭店 吃饭 。'), '{明天:Besok} {我:aku} {去:pergi} ke {饭店:restoran} {吃饭:makan}.')],
        'Formal: ' + fs(S('我 想 去 商店 买 东西 。')) + ' = Saya ingin pergi ke toko untuk membeli barang. Sehari-hari: ' + fs(S('去 商店 买 东西 。')) + ' = Mau ke toko beli barang (subjek sering dilesapkan). Salah umum: 我 去 在 商店 买 东西 (去 + tempat langsung, tanpa 在) dan 我们 去 买 东西 商店 (tempat sebelum kata kerja tujuan: 去商店买东西).')
    a4 = art([S('八 点 半 到'), S('几 点 回 家 ？')],
        'Pola pendukung 2: jam sebelum kata kerja dan durasi (butir HSK 1: 钟点表示法, 时量词 点、分, 数词 半). Jam = angka + 点 (pukul): 八点 = pukul 8, 八点半 = 8.30, 七点十分 = 7.10. Waktu kejadian diletakkan SEBELUM kata kerja: 我八点半到学校. Tanya jam: 你几点回家？ Bedakan dengan LAMA waktu (durasi): 小时 dan 分钟 adalah kata benda untuk lamanya: 两个小时 (dua jam; 小时 memakai 个), 十分钟 (sepuluh menit; 分钟 tidak memakai 个). 点 / 分 menunjuk jam di arloji, 小时 / 分钟 menunjuk lamanya.',
        [(S('我 八 点 半 到 学校 。'), '{我:Aku} {到:tiba di} {学校:sekolah} {点:pukul} {八:delapan} lewat {半:tiga puluh menit}.'),
         (S('你 几 点 回 家 ？'), '{你:Kamu} {点:pukul} {几:berapa} {回:pulang} ke {家:rumah}?'),
         (S('我 七 点 十 分 起床 。'), '{我:Aku} {起床:bangun} {点:pukul} {七:tujuh} lewat {十:sepuluh} {分:menit}.'),
         (S('这 个 电影 两 个 小时 。'), '{电影:Film} {这:ini} {两:dua} {小时:jam}.'),
         (S('我 有 三 十 分钟 。'), '{我:Aku} {有:punya} {三:tiga} {十:puluh} {分钟:menit}.')],
        'Formal: ' + fs(S('我 明天 八 点 半 到 学校 。')) + ' = Saya akan tiba di sekolah besok pukul 8.30. Sehari-hari: ' + fs(S('我 八 点 半 到 。')) + ' = Aku sampai jam setengah sembilan. Salah umum: 我 到 学校 八 点 半 (waktu SEBELUM kata kerja: 八点半到学校) dan 两 个 分钟 (分钟 tanpa 个: 两分钟; 小时 memakai 个: 两个小时).')
    a5 = art([S('开车'), S('坐 车'), S('我们 去 吧 ！')],
        'Pola pendukung 3: 开车 vs 坐 + kendaraan, dan ajakan dengan 吧 (butir HSK 1: 语气助词 吧; 能愿动词 想). 开车 = mengemudikan mobil sendiri (pengemudi); 开 dan 车 selalu berpasangan: 我开车去, bukan 我开出租车. 坐 + kendaraan = naik sebagai penumpang: 坐火车, 坐飞机, 坐出租车, 坐车. Keinginan: 想 + pola 1 (我想坐飞机去). Ajakan dan saran: tambahkan 吧 di akhir kalimat: 我们坐出租车去吧！ = Ayo kita naik taksi! Tanya persetujuan dengan 吗: 你想坐火车吗？ Negatif: 不开车 (tidak mengemudi), 没坐飞机 (belum/tidak naik pesawat).',
        [(S('爸爸 开车 ， 我 坐 车 。'), '{爸爸:Ayah} {开车:mengemudi}, {我:aku} {坐:naik} {车:mobil}.'),
         (S('我们 坐 出租车 去 吧 ！'), '{我们:Kita} {坐:naik} {出租车:taksi} {去:pergi}, yuk!'),
         (S('你 想 坐 火车 吗 ？'), '{你:Kamu} {想:ingin} {坐:naik} {火车:kereta}?'),
         (S('我 不|bù 开车 ， 我 坐 火车 去 。'), '{我:Aku} {不:tidak} {开车:mengemudi}, {我:aku} {坐:naik} {火车:kereta} {去:pergi}.'),
         (S('他 没 坐 飞机 ， 他 开车 去 。'), '{他:Dia} {没:tidak} {坐:naik} {飞机:pesawat}, dia {开车:mengemudi} {去:pergi}.')],
        'Formal: ' + fs(S('我们 坐 出租车 去 饭店 ， 好 吗 ？')) + ' = Bagaimana kalau kita naik taksi ke restoran? Sehari-hari: ' + fs(S('我们 坐 出租车 去 吧 ！')) + ' = Yuk naik taksi! Salah umum: 我 开 出租车 去 (naik taksi = 坐出租车; 开车 = mengemudi sendiri) dan 我 坐 开车 去 (坐 dan 开车 tidak digabung: 坐车 atau 开车).')
    return ('<h3 lang="id">Pola utama: 坐/开车 + kendaraan + 去/来 (连动句) dan 怎么 + kata kerja; pola pendukung: 到, 回 dan 去 + tempat + kata kerja, jam (点, 半, 分) vs durasi (小时, 分钟), 开车 vs 坐 dan 吧</h3><p class="instr" lang="id">Tema sama dengan Listening 27 dan Vocab 26 hari ini: bepergian, naik kendaraan. Butir resmi HSK 1 (silabus 2025, acuan krmanik/HSK-3.0 “HSK Grammar/HSK 1.txt”): 连动句 (前一动作是后一动作的方式; 后一动作是前一动作的目的); 疑问代词 怎么、怎么样; 钟点表示法 dan 时量词 点、分; 数词 半; 语气助词 吧; 能愿动词 想. Tiap pola ada pasangan Formal dan Sehari-hari.</p>'
            '<div class="exs" style="gap:12px">' + a1 + a2 + a3 + a4 + a5 + '</div>')


_RNG = random.Random(1216)


def mcq_g():
    qs = []

    def add(q, items, why, tip):
        """items[0] = jawaban benar; urutan opsi diacak (seed tetap) dan pembahasan ikut diacak."""
        idx = list(range(len(items)))
        _RNG.shuffle(idx)
        opts = [items[i].glyph() for i in idx]
        ans = idx.index(0)
        qs.append(dict(q=q, opts=opts, ans=ans, why=[kw(why[i]) for i in idx], tip=tip))

    add('“Aku naik taksi pergi ke restoran.” dalam bahasa Mandarin adalah …',
        [S('我 坐 出租车 去 饭店 。'), S('我 去 饭店 坐 出租车 。'), S('我 坐 去 出租车 饭店 。'), S('我 开 出租车 去 饭店 。')],
        ['Benar. Cara dulu ({坐:坐} + kendaraan), baru gerak + tujuan ({去:去} + tempat). ' + ex(S('爸爸 坐 火车 去 公司 。'), '{爸爸:Ayah} {坐:naik} {火车:kereta} {去:pergi} ke {公司:kantor}.'),
         'Urutan terbalik: kata kerja cara harus di depan. “去饭店坐出租车” berarti pergi ke restoran lalu naik taksi di sana. ' + ex(S('我们 坐 飞机 去 中国 。'), '{我们:Kami} {坐:naik} {飞机:pesawat} {去:pergi} ke {中国:Tiongkok}.'),
         '坐 harus langsung diikuti kendaraan, baru 去 + tempat. ' + ex(S('我 坐 出租车 来 学校 。'), '{我:Aku} {坐:naik} {出租车:taksi} {来:datang} ke {学校:sekolah}.'),
         '开 tidak dipakai untuk naik taksi; 开车 = mengemudi sendiri, naik sebagai penumpang = 坐. ' + ex(S('妈妈 开车 去 超市 。'), '{妈妈:Ibu} {开车:mengemudi} {去:pergi} ke {超市:supermarket}.')],
        'Rumus: 坐 + kendaraan + 去/来 + tempat.')
    add('“Ibu mengemudi ke supermarket.” dalam bahasa Mandarin adalah …',
        [S('妈妈 开车 去 超市 。'), S('妈妈 坐 车 去 超市 。'), S('妈妈 去 超市 开车 。'), S('妈妈 开 去 超市 车 。')],
        ['Benar. {开车:开车} = mengemudi sendiri, lalu 去 + tempat. ' + ex(S('爸爸 开车 来 学校 。'), '{爸爸:Ayah} {开车:mengemudi} {来:datang} ke {学校:sekolah}.'),
         '坐 车 (坐车) = naik sebagai PENUMPANG; ibu yang mengemudi memakai 开车. ' + ex(S('我 坐 车 去 饭店 。'), '{我:Aku} {坐:naik} {车:mobil} {去:pergi} ke {饭店:restoran}.'),
         'Cara (开车) harus di depan, tujuan di belakang. ' + ex(S('朋友 开车 来 我 家 。'), '{朋友:Temanku} {开车:mengemudi} {来:datang} ke {家:rumah}ku.'),
         '开 dan 车 tidak boleh dipisah oleh 去 + tempat. ' + ex(S('他 开车 去 公司 。'), '{他:Dia} {开车:mengemudi} {去:pergi} ke {公司:kantor}.')],
        '开车 = mengemudi sendiri; 坐车 = naik sebagai penumpang.')
    add('“Kamu pergi ke sekolah bagaimana (dengan cara apa)?” dalam bahasa Mandarin adalah …',
        [S('你 怎么 去 学校 ？'), S('你 去 学校 怎么 ？'), S('你 怎么样 去 学校 ？'), S('你 什么 去 学校 ？')],
        ['Benar. {怎么:怎么} + kata kerja menanyakan cara. ' + ex(S('你 怎么 来 ？'), '{你:Kamu} {怎么:bagaimana} {来:datang}?'),
         '怎么 harus berada SEBELUM kata kerja, bukan di akhir. ' + ex(S('怎么 去 饭店 ？'), '{怎么:Bagaimana} {去:pergi} ke {饭店:restoran}?'),
         '怎么样 menanyakan keadaan/pendapat (“bagaimana kabarnya/bagusnya”), bukan cara. ' + ex(S('今天 天气 怎么样 ？'), '{今天:Hari ini} {天气:cuacanya} {怎么样:bagaimana}?'),
         '什么 = “apa” (menanyakan benda); tidak dipakai langsung sebelum kata kerja untuk menanyakan cara. ' + ex(S('你 想 买 什么 ？'), '{你:Kamu} {想:ingin} {买:membeli} {什么:apa}?')],
        'Tanya cara: 怎么 + kata kerja. Tanya keadaan: …怎么样？')
    add('Temanmu bertanya 你怎么去？ Jawaban yang benar untuk “Aku naik kereta.” adalah …',
        [S('我 坐 火车 去 。'), S('我 火车 去 。'), S('我 在 火车 去 。'), S('我 有 火车 去 。')],
        ['Benar. Jawaban cara memakai pola 1: {坐:坐} + {火车:火车} + 去. ' + ex(S('我们 坐 飞机 去 中国 。'), '{我们:Kami} {坐:naik} {飞机:pesawat} {去:pergi} ke {中国:Tiongkok}.'),
         'Kata kerja 坐 tidak boleh hilang; kendaraan tanpa 坐 tidak berarti “naik”. ' + ex(S('我 坐 出租车 去 。'), '{我:Aku} {坐:naik} {出租车:taksi} {去:pergi}.'),
         '在 menyatakan keberadaan di tempat (我在家), bukan cara naik kendaraan. ' + ex(S('我 在 家 。'), '{我:Aku} berada di {家:rumah}.'),
         '有 = “punya/ada”; “aku punya kereta” bukan jawaban tentang cara pergi. ' + ex(S('我 有 一 个 朋友 。'), '{我:Aku} {有:punya} satu {朋友:teman}.')],
        'Cara bepergian: 坐 + kendaraan (+ 去/来).')
    add('“Cuaca hari ini bagaimana?” dalam bahasa Mandarin adalah …',
        [S('今天 天气 怎么样 ？'), S('今天 天气 怎么 ？'), S('今天 怎么 天气 ？'), S('今天 天气 什么 ？')],
        ['Benar. Keadaan/pendapat = {怎么样:怎么样} di akhir. ' + ex(S('你 的 电影 怎么样 ？'), '{你:Kamu} punya {电影:film} {怎么样:bagaimana}?'),
         '怎么 saja butuh kata kerja sesudahnya (怎么去); tidak menutup kalimat tentang keadaan. ' + ex(S('你 怎么 去 ？'), '{你:Kamu} {怎么:bagaimana} {去:pergi}?'),
         '怎么 di depan “天气” tidak ada kata kerja; yang diminta keadaan, jadi 怎么样 setelah subjek. ' + ex(S('怎么 去 学校 ？'), '{怎么:Bagaimana} {去:pergi} ke {学校:sekolah}?'),
         '什么 menanyakan benda (“apa”), bukan keadaan cuaca. ' + ex(S('你 想 吃 什么 ？'), '{你:Kamu} {想:ingin} {吃:makan} {什么:apa}?')],
        '怎么 + kata kerja = cara; …怎么样 = keadaan.')
    add('“Aku sudah sampai di sekolah.” dalam bahasa Mandarin adalah …',
        [S('我 到 学校 了 。'), S('我 到 在 学校 了 。'), S('我 学校 到 了 。'), S('我 有 学校 到 了 。')],
        ['Benar. {到:到} + tempat langsung, ditambah 了 untuk “sudah”. ' + ex(S('他 到 家 了 。'), '{他:Dia} sudah {到:sampai di} {家:rumah}.'),
         '到 sudah berarti “tiba di”, jadi tidak perlu 在. ' + ex(S('我 回 家 了 。'), '{我:Aku} sudah {回:pulang} ke {家:rumah}.'),
         'Tempat harus SETELAH 到, bukan sebelum. ' + ex(S('我们 到 饭店 了 。'), '{我们:Kami} sudah {到:tiba di} {饭店:restoran}.'),
         '有 = “punya/ada”; tidak dipakai untuk menyatakan tiba. ' + ex(S('学校 里 有 老师 。'), 'Di dalam {学校:sekolah} ada {老师:guru}.')],
        'Tiba: 到 + tempat (tanpa 在).')
    add('“Kami pergi ke toko untuk membeli barang.” dalam bahasa Mandarin adalah …',
        [S('我们 去 商店 买 东西 。'), S('我们 买 东西 去 商店 。'), S('我们 去 买 东西 商店 。'), S('我们 在 商店 去 买 东西 。')],
        ['Benar. Gerak + tempat dulu, kata kerja TUJUAN di akhir: {去:去} + 商店 + {买:买} + 东西. ' + ex(S('他 去 电影院 看 电影 。'), '{他:Dia} {去:pergi} ke {电影院:bioskop} {看:menonton} {电影:film}.'),
         'Urutannya terbalik: “membeli barang” bukan cara pergi dan tidak boleh di depan 去. ' + ex(S('明天 我 去 饭店 吃饭 。'), '{明天:Besok} {我:aku} {去:pergi} ke {饭店:restoran} {吃饭:makan}.'),
         'Tempat (商店) harus tepat sesudah 去, sebelum kata kerja tujuan. ' + ex(S('我 去 商店 买 东西 。'), '{我:Aku} {去:pergi} ke {商店:toko} {买:membeli} {东西:barang}.'),
         '去 tidak memakai 在 sebelum tempat. ' + ex(S('他 去 医院 看病 。'), '{他:Dia} {去:pergi} ke {医院:rumah sakit} berobat.')],
        'Tujuan: 去 + tempat + kata kerja.')
    add('“Aku tiba di sekolah pukul 8.30.” dalam bahasa Mandarin adalah …',
        [S('我 八 点 半 到 学校 。'), S('我 到 学校 八 点 半 。'), S('我 八 半 点 到 学校 。'), S('我 八 分 半 到 学校 。')],
        ['Benar. Waktu {点:点} + {半:半} diletakkan SEBELUM kata kerja. ' + ex(S('我 七 点 十 分 起床 。'), '{我:Aku} {起床:bangun} {点:pukul} {七:tujuh} lewat {十:sepuluh} {分:menit}.'),
         'Waktu tidak ditaruh di akhir kalimat; letakkan sebelum kata kerja. ' + ex(S('我 九 点 回 家 。'), '{我:Aku} {点:pukul} {九:sembilan} {回:pulang} ke {家:rumah}.'),
         '半 harus setelah 点 (八点半), bukan sebelumnya. ' + ex(S('他 六 点 半 到 家 。'), '{他:Dia} {点:pukul} {六:enam} lewat {半:tiga puluh menit} {到:tiba di} {家:rumah}.'),
         '分 dipakai untuk menit (七点十分); setengah jam cukup 点 + 半. ' + ex(S('我 五 点 二 十 分 回 家 。'), '{我:Aku} {点:pukul} {五:lima} lewat {二:dua} {十:puluh} {分:menit} {回:pulang} ke {家:rumah}.')],
        'Jam: angka + 点 (+ 半 / 十 分), SEBELUM kata kerja.')
    add('“Jam berapa kamu pulang?” dalam bahasa Mandarin adalah …',
        [S('你 几 点 回 家 ？'), S('你 回 家 几 点 ？'), S('你 什么 点 回 家 ？'), S('你 多少 点 回 家 ？')],
        ['Benar. 几 + 点 menanyakan jam, diletakkan sebelum kata kerja. ' + ex(S('你 几 点 到 学校 ？'), '{你:Kamu} {点:pukul} {几:berapa} {到:tiba di} {学校:sekolah}?'),
         'Kata tanya waktu harus SEBELUM kata kerja, bukan di akhir. ' + ex(S('你 几 点 起床 ？'), '{你:Kamu} {点:pukul} {几:berapa} {起床:bangun}?'),
         '什么 menanyakan benda; untuk jam pakai 几点. ' + ex(S('你 想 吃 什么 ？'), '{你:Kamu} {想:ingin} {吃:makan} {什么:apa}?'),
         '多少 dipakai untuk jumlah besar (harga, banyak benda); jam memakai 几. ' + ex(S('这 个 多少 钱 ？'), '{这:Ini} {个:} {多少:berapa} {钱:uang}?'.replace('{个:} ', ''))],
        'Tanya jam: 几点 + kata kerja.')
    add('Mengajak teman: “Ayo kita naik taksi!” dalam bahasa Mandarin adalah …',
        [S('我们 坐 出租车 去 吧 ！'), S('我们 坐 出租车 去 吗 ！'), S('我们 坐 出租车 去 呢 ！'), S('我们 坐 出租车 去 了 ！')],
        ['Benar. 吧 di akhir = ajakan atau saran (“ayo, yuk”). ' + ex(S('我们 去 商店 吧 ！'), '{我们:Kita} {去:pergi} ke {商店:toko}, yuk!'),
         '吗 membentuk pertanyaan ya/tidak, bukan ajakan. ' + ex(S('你 想 坐 火车 吗 ？'), '{你:Kamu} {想:ingin} {坐:naik} {火车:kereta}?'),
         '呢 dipakai untuk “bagaimana dengan…?” atau keadaan sedang berlangsung, bukan ajakan. ' + ex(S('你 呢 ？'), 'Kalau {你:kamu}?'),
         '了 menunjukkan sesuatu sudah terjadi/berubah, bukan ajakan. ' + ex(S('我们 到 饭店 了 。'), '{我们:Kami} sudah {到:tiba di} {饭店:restoran}.')],
        'Ajakan/saran: kalimat + 吧.')
    add('“Aku pulang naik kereta.” dalam bahasa Mandarin adalah …',
        [S('我 坐 火车 回 家 。'), S('我 回 家 坐 火车 。'), S('我 开 火车 回 家 。'), S('我 坐 火车 回 在 家 。')],
        ['Benar. Cara ({坐:坐} + {火车:火车}) dulu, baru {回:回} + tempat. ' + ex(S('我们 坐 出租车 回 家 。'), '{我们:Kami} {坐:naik} {出租车:taksi} {回:pulang} ke {家:rumah}.'),
         'Cara harus di depan kata kerja gerak. ' + ex(S('爸爸 开车 回 学校 。'), '{爸爸:Ayah} {开车:mengemudi} {回:kembali} ke {学校:sekolah}.'),
         '开火车 = mengemudikan kereta (masinis); penumpang memakai 坐. ' + ex(S('朋友 坐 火车 来 。'), '{朋友:Temanku} {坐:naik} {火车:kereta} {来:datang}.'),
         '回 + tempat langsung, tanpa 在. ' + ex(S('我 回 家 。'), '{我:Aku} {回:pulang} ke {家:rumah}.')],
        'Naik kendaraan pulang: 坐 + kendaraan + 回 + tempat.')
    add('“Kamu mau naik pesawat?” dalam bahasa Mandarin adalah …',
        [S('你 想 坐 飞机 吗 ？'), S('你 想 开 飞机 吗 ？'), S('你 想 在 飞机 吗 ？'), S('你 坐 想 飞机 吗 ？')],
        ['Benar. 想 + 坐 + {飞机:飞机} + 吗. ' + ex(S('你 想 坐 火车 吗 ？'), '{你:Kamu} {想:ingin} {坐:naik} {火车:kereta}?'),
         '开飞机 berarti menerbangkan pesawat (pilot), bukan naik sebagai penumpang. ' + ex(S('他 开车 去 公司 。'), '{他:Dia} {开车:mengemudi} {去:pergi} ke {公司:kantor}.'),
         '在 tidak berarti “naik”; yang dipakai 坐. ' + ex(S('我 坐 飞机 去 中国 。'), '{我:Aku} {坐:naik} {飞机:pesawat} {去:pergi} ke {中国:Tiongkok}.'),
         '想 harus SEBELUM kata kerja yang diinginkan (想坐), bukan sesudahnya. ' + ex(S('我 想 去 商店 。'), '{我:Aku} {想:ingin} {去:pergi} ke {商店:toko}.')],
        '想 + 坐 + kendaraan: ingin naik …')
    return dict(t='mcq', title='Pilihan ganda: 坐/开车 + 去/来, 怎么, 到/回, jam 点/半, 吧', instr='Pilih satu jawaban. Pembahasan muncul setelah menjawab.', qs=qs)


def fill_g():
    qs = []

    def add(q, ans, show, e, hint, tip): qs.append(dict(q=q, ans=ans, show=show, e=kw(e), hint=hint, tip=tip))
    add('我___出租车去饭店。 (naik; hanzi atau pinyin)', ['zuo', '坐'], 'zuò (坐)', '{坐:坐} + kendaraan = naik. ' + ex(S('爸爸 坐 火车 去 公司 。'), '{爸爸:Ayah} {坐:naik} {火车:kereta} {去:pergi} ke {公司:kantor}.'), 'tanpa nada', '坐 + kendaraan + 去.')
    add('爸爸___车去公司。 (mengemudi; hanzi atau pinyin)', ['kai', '开'], 'kāi (开)', '{开车:开车} = mengemudi sendiri. ' + ex(S('妈妈 开车 去 超市 。'), '{妈妈:Ibu} {开车:mengemudi} {去:pergi} ke {超市:supermarket}.'), 'tanpa nada', '开 + 车 = mengemudi.')
    add('你___去学校？ (bagaimana, menanyakan cara; hanzi atau pinyin)', ['zenme', '怎么', 'zen me'], 'zěnme (怎么)', '{怎么:怎么} + kata kerja = bagaimana caranya. ' + ex(S('你 怎么 来 ？'), '{你:Kamu} {怎么:bagaimana} {来:datang}?'), 'tanpa nada, spasi boleh', '怎么 + kata kerja; keadaan = 怎么样.')
    add('我八点半___学校。 (tiba di; hanzi atau pinyin)', ['dao', '到'], 'dào (到)', '{到:到} + tempat = tiba di. ' + ex(S('他 到 家 了 。'), '{他:Dia} sudah {到:sampai di} {家:rumah}.'), 'tanpa nada', '到 + tempat, tanpa 在.')
    add('他___家了。 (pulang; hanzi atau pinyin)', ['hui', '回'], 'huí (回)', '{回:回} + tempat = pulang ke. ' + ex(S('爸爸 回 家 了 。'), '{爸爸:Ayah} sudah {回:pulang} ke {家:rumah}.'), 'tanpa nada', '回家, 回学校.')
    add('我们去商店___东西。 (membeli; hanzi atau pinyin)', ['mai', '买'], 'mǎi (买)', '去 + tempat + {买:买} + 东西 = pergi ke … untuk membeli …. ' + ex(S('我们 去 商店 买 东西 。'), '{我们:Kami} {去:pergi} ke {商店:toko} {买:membeli} {东西:barang}.'), 'tanpa nada', 'Kata kerja tujuan di akhir.')
    add('你几___回家？ (pukul; hanzi atau pinyin)', ['dian', '点'], 'diǎn (点)', '几 + {点:点} = jam berapa. ' + ex(S('你 几 点 到 学校 ？'), '{你:Kamu} {点:pukul} {几:berapa} {到:tiba di} {学校:sekolah}?'), 'tanpa nada', '八点半, 几点.')
    add('这个电影两个___。 (jam, lamanya; hanzi atau pinyin)', ['xiaoshi', '小时', 'xiao shi'], 'xiǎoshí (小时)', '{小时:小时} = lamanya jam, memakai 个 (两个小时). ' + ex(S('这 个 电影 两 个 小时 。'), '{电影:Film} {这:ini} {两:dua} {小时:jam}.'), 'tanpa nada, spasi boleh', '两个小时, tetapi 十分钟 (tanpa 个).')
    add('我们坐火车去___！ (partikel ajakan: ayo; hanzi atau pinyin)', ['ba', '吧'], 'ba (吧)', '吧 di akhir kalimat = ajakan atau saran. ' + ex(S('我们 坐 出租车 去 吧 ！'), '{我们:Kita} {坐:naik} {出租车:taksi} {去:pergi}, yuk!'), 'tanpa nada', '我们……吧！ = Ayo kita ….')
    return dict(t='fill', title='Isian', instr='Ketik jawaban lalu tekan Periksa. Pinyin tanpa nada diterima.', qs=qs)


def writing():
    m = S('今天 我 和 朋友 去 电影院 看 电影 。 我们 坐 出租车 去 ， 七 点 半 到 。 这 个 电影 两 个 小时 ， 很 好看 。 九 点 半 ， 我们 坐 出租车 回 家 。')
    tr = '{今天:Hari ini} {我:aku} {和:dan} {朋友:temanku} {去:pergi} ke {电影院:bioskop} {看:menonton} {电影:film}. {我们:Kami} {坐:naik} {出租车:taksi} {去:pergi}, {点:pukul} {七:tujuh} lewat {半:tiga puluh menit} {到:tiba}. {电影:Film} {这:ini} {两:dua} {小时:jam}, {很:sangat} {好看:bagus}. {点:Pukul} {九:sembilan} lewat {半:tiga puluh menit}, {我们:kami} {坐:naik} {出租车:taksi} {回:pulang} ke {家:rumah}.'
    prompt = ('Kamu menceritakan perjalananmu hari ini kepada teman lewat pesan. Tulis 3 sampai 6 kalimat sederhana: (1) kamu pergi ke mana dan untuk apa (我去电影院看电影), (2) naik apa atau mengemudi (我们坐出租车去 / 我开车去), (3) tiba jam berapa (七点半到) dan, bila bisa, (4) pulang jam berapa dan naik apa (九点我们坐火车回家). '
              'Pakai kata hari ini bila bisa (飞机, 火车, 出租车, 车, 开车, 坐, 到, 开, 回, 分钟, 小时, 怎么, 半, 电影院, 饭店) dan kata lama (去, 来, 点, 看, 吃, 买, 东西, 和, 今天, 明天, 朋友, 家).')
    copy = ('Tingkat: HSK 1 (Mandarin, Fase 1)\nKelas: Grammar+Writing 26, Rabu 16 Desember 2026\nSoal: ' + prompt + '\n\nJawaban saya:\n{{ANSWER}}\n\n'
            'Tolong koreksi jawaban saya: tunjukkan setiap kesalahan beserta alasannya, tuliskan versi perbaikannya (hanzi plus pinyin), beri skor per kriteria (isi, pola, kosakata, hanzi dan tanda baca), dan beri 3 catatan prioritas untuk latihan berikutnya.')
    return dict(t='writing', title='Writing: ceritakan perjalananmu hari ini', level='HSK 1: 3 sampai 6 kalimat sederhana', prompt=prompt, placeholder='Contoh awal: 今天我和朋友去……',
        checks=[dict(label='3 sampai 6 kalimat', kind='sent', min=3, max=6),
                dict(label='Memakai kata gerak 去/来/回/到', kind='re', re='去|来|回|到'),
                dict(label='Memakai 坐 + kendaraan atau 开车', kind='re', re='坐|开车'),
                dict(label='Memakai kendaraan (出租车/火车/飞机/车)', kind='re', re='出租车|火车|飞机|车'),
                dict(label='Menyebut jam (点/半/分)', kind='re', re='点|半|分'),
                dict(label='Memakai 到 atau 回', kind='re', re='到|回'),
                dict(label='Berakhir dengan tanda baca (。！？)', kind='end')],
        model=m.glyph() + '<br><span class="ir" lang="id">' + m.tr(tr) + '</span><br><span class="ir">' + m.py + '</span>',
        rubric=['Isi (2 poin): pergi ke mana dan untuk apa, naik atau mengemudi apa, jam tiba, dan (bila bisa) jam serta cara pulang.',
                'Pola (2 poin): cara DULU baru gerak + tujuan (坐出租车去电影院, 开车回家); jam SEBELUM kata kerja (七点半到); 去/到/回 + tempat tanpa 在; 去 + tempat + kata kerja tujuan (去电影院看电影); 小时 dengan 个 (两个小时).',
                'Kosakata (1 poin): memakai kata dari kelas hari ini (飞机, 火车, 出租车, 车, 开车, 坐, 到, 开, 回, 分钟, 小时, 怎么, 半, 电影院, 饭店).'],
        copy=copy)


# ---------- 5 soal: buat kalimat dari vocab hari ini ----------
KAL = [
 dict(hz='飞机', py='fēi jī', ar='pesawat', cls='kata benda', ctx='Katakan bahwa kamu ingin naik pesawat ke Tiongkok.', re='飞机', minc=6,
      model=S('我 想 坐 飞机 去 中国 。'), tr='{我:Aku} {想:ingin} {坐:naik} {飞机:pesawat} {去:pergi} ke {中国:Tiongkok}.',
      note='Naik pesawat = 坐 + 飞机 (penumpang). 想 + 坐飞机 + 去 + tempat. 开飞机 berarti menerbangkan pesawat (pilot).', err='我 想 去 中国 坐 飞机 (cara DULU, tujuan kemudian: 我想坐飞机去中国).'),
 dict(hz='开车', py='kāi chē', ar='mengemudi', cls='kata kerja', ctx='Katakan bahwa ayahmu mengemudi datang ke sekolah.', re='开车', minc=6,
      model=S('爸爸 开车 来 学校 。'), tr='{爸爸:Ayah} {开车:mengemudi} {来:datang} ke {学校:sekolah}.',
      note='开车 = mengemudi sendiri; 开 dan 车 berpasangan, lalu 去/来 + tempat. Penumpang memakai 坐车.', err='爸爸 开 出租车 来 学校 (naik taksi = 坐出租车; 开车 = mengemudi sendiri).'),
 dict(hz='到', py='dào', ar='tiba di; sampai', cls='kata kerja', ctx='Katakan bahwa kamu tiba di rumah pukul 6.', re='到', minc=6,
      model=S('我 六 点 到 家 。'), tr='{我:Aku} {点:pukul} {六:enam} {到:tiba di} {家:rumah}.',
      note='到 + tempat langsung, tanpa 在. Waktu (六点) diletakkan SEBELUM kata kerja.', err='我 到 在 家 六 点 (tanpa 在, waktu sebelum kata kerja: 我六点到家).'),
 dict(hz='回', py='huí', ar='pulang; kembali ke', cls='kata kerja', ctx='Katakan bahwa besok kamu pulang ke rumah.', re='回', minc=5,
      model=S('明天 我 回 家 。'), tr='{明天:Besok} {我:aku} {回:pulang} ke {家:rumah}.',
      note='回 + tempat = pulang/kembali ke (回家, 回学校). Cara bisa ditambah di depan: 坐火车回家.', err='我 回 在 家 明天 (回 + tempat tanpa 在; waktu sebelum kata kerja: 明天我回家).'),
 dict(hz='怎么', py='zěn me', ar='bagaimana (cara)', cls='kata tanya', ctx='Tanyakan kepada temanmu bagaimana (dengan cara apa) dia pergi ke bioskop.', re='怎么', minc=6,
      model=S('你 怎么 去 电影院 ？'), tr='{你:Kamu} {怎么:bagaimana} {去:pergi} ke {电影院:bioskop}?',
      note='怎么 + kata kerja menanyakan cara; letakkan SEBELUM kata kerja. Keadaan = …怎么样？', err='你 去 电影院 怎么 (怎么 sebelum kata kerja: 你怎么去电影院？).'),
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
    allowed = ''.join(sorted(set(''.join(H1))))
    head = ('Tingkat: HSK 1 (Mandarin, Fase 1)\nKelas: Grammar+Writing 26, Rabu 16 Desember 2026 (tema Bepergian: Naik Kendaraan)\n'
            'Latihan: buat SATU kalimat HSK 1 dalam bahasa Mandarin untuk tiap kata vocab hari ini (boleh memakai pola grammar hari ini).\n')
    tail = ('\nTolong koreksi tiap kalimat saya: tunjukkan kesalahan beserta alasannya, tuliskan versi perbaikannya (hanzi plus pinyin), beri skor per kriteria (kata target dipakai dengan tepat, pola/urutan kata, kosakata HSK 1, hanzi dan tanda baca), '
            'lalu beri 3 catatan prioritas untuk latihan berikutnya.')
    return dict(t='kalimat', title='Buat kalimat dari vocab hari ini', level='HSK 1: 5 kalimat, satu kata per soal',
                intro='Tulis SATU kalimat bahasa Mandarin yang memakai kata target di tiap soal. Boleh juga memakai pola grammar hari ini (坐/开车 + 去/来, 怎么 + kata kerja, 到/回, jam 点/半, 吧). Cek mandiri hanya berupa centang per kriteria karena kalimat bebas tidak bisa dinilai benar/salah mutlak; hasil lengkapnya dikoreksi Claude lewat tombol salin di bawah.',
                items=items, allowed=allowed, copy_head=head, copy_tail=tail)


def build():
    data = {'tabs': [{'id': 'pola', 'label': '1 · Pola', 'blocks': [{'t': 'html', 'html': pola()}]},
                     {'id': 'latihan', 'label': '2 · Latihan', 'blocks': [mcq_g(), fill_g()]},
                     {'id': 'writing', 'label': '3 · Writing', 'blocks': [writing()]},
                     {'id': 'kalimat', 'label': '4 · Kalimat Vocab', 'blocks': [kalimat()]}]}
    shell = ROOT + '/grammar-writing-8/2026-12/grammar-writing-8_kamis_3_12_2026.html'
    sub = 'Fase 1, Rabu 16 Desember 2026. Pola utama 坐/开车 + kendaraan + 去/来 (连动句) dan 怎么 + kata kerja; pola pendukung 到, 回 dan 去 + tempat + kata kerja, jam (点, 半, 分) vs durasi (小时, 分钟), serta 开车 vs 坐 dan 吧. Tema bepergian, naik kendaraan, sama dengan Listening 27 dan Vocab 26. Latihan, tugas Writing, lalu 5 soal membuat kalimat dari vocab hari ini.'
    how = ['Baca tab Pola dulu. Ada bentuk Formal dan Sehari-hari.', 'Kerjakan Latihan (pilihan ganda dan isian). Jawaban salah dibahas lengkap.', 'Tulis di tab Writing dan tab Kalimat Vocab, cek mandiri, lalu salin untuk dikoreksi Claude di Project khusus.']
    footer = ('Sumber/acuan: silabus HSK 3.0 (2025), butir grammar HSK 1 (repo krmanik/HSK-3.0, “HSK Grammar/HSK 1.txt”): 连动句 (前一动作是后一动作的方式; 后一动作是前一动作的目的); 疑问代词 怎么、怎么样; 钟点表示法, 时量词 点、分, 数词 半; 语气助词 吧; 能愿动词 想. '
              'Ide topik perbandingan 怎么 vs 怎么样 dan 坐 vs 开车 dari halaman indeks grammar Mandarin Bean; penjelasan dan contoh ditulis sendiri. Kata yang dipakai hanya dari kosakata HSK 1, Vocab 26, dan kelas sebelumnya. Kelas dibuat dengan bantuan Claude.')
    T = '坐/开车 + 去/来, 怎么 + kata kerja, 到/回, jam 点/半, 开车 vs 坐, 吧'
    shell_data_page(shell, OUT, 'Grammar+Writing 26 · Mandarin HSK 1 · ' + T, 'Grammar+Writing 26: Mandarin HSK 1 · ' + T, sub, how, footer, data)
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
