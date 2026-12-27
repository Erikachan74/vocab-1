"""Data Listening-43 (Mandarin HSK 1, Senin 28 Des 2026): tema Olahraga dan Badan Sehat. 3 cerita x 5 soal + 5 dialog singkat x 1 soal = 20 soal."""
from zh1228_l_lex import *

# ---------- CERITA ----------  (id, judul, kode penutur, deskripsi, [(kalimat dsl, terjemahan)])
STORIES = [
 ('s1', 'Lari pagi bersama teman', 'm', 'Xiao Hong bercerita tentang kebiasaannya berlari di pagi hari dan temannya yang ingin ikut.', [
  ('我 叫 小红 ， 我 喜欢 运动 。', 'Aku bernama Xiao Hong, aku suka olahraga.'),
  ('我 经常 早上 六 点 起床 ， 去 学校 跑步 。', 'Aku sering bangun pukul enam pagi, pergi ke sekolah untuk berlari.'),
  ('今天 我 跑 了 三 十 分钟 ， 有点儿 累 。', 'Hari ini aku berlari tiga puluh menit, agak lelah.'),
  ('跑步 的 时候 ， 我 很 热 ， 喝 了 很 多 水 。', 'Saat berlari aku kepanasan, aku minum banyak air.'),
  ('我 的 同学 小明 说 ： “ 跑步 对 身体 好 。 ”', 'Teman sekelasku Xiao Ming berkata: “Berlari baik untuk badan.”'),
  ('他 也 想 和 我 一起 跑步 。', 'Dia juga ingin berlari bersamaku.'),
  ('明天 早上 我们 一起 去 ， 我 很 高兴 。', 'Besok pagi kami pergi bersama, aku sangat senang.'),
 ]),
 ('s2', 'Sepak bola hari Minggu', 'l', 'Xiao Wang bercerita tentang bermain sepak bola bersama teman-temannya pada hari Minggu.', [
  ('我 叫 小王 ， 我 非常 喜欢 足球 。', 'Aku bernama Xiao Wang, aku sangat suka sepak bola.'),
  ('星期天 下午 ， 我 和 朋友 在 学校 踢 足球 。', 'Hari Minggu sore, aku dan teman-teman bermain sepak bola di sekolah.'),
  ('我们 有 十 个 人 ， 天气 很 好 。', 'Kami ada sepuluh orang, cuacanya bagus.'),
  ('我 的 朋友 小李 很 会 踢 足球 。', 'Temanku Xiao Li sangat pandai bermain sepak bola.'),
  ('我们 踢 了 两 个 小时 ， 我 很 热 ， 也 很 累 。', 'Kami bermain dua jam, aku kepanasan dan juga lelah.'),
  ('回 家 的 时候 ， 我们 去 商店 买 了 水 。', 'Saat pulang, kami pergi ke toko membeli air.'),
  ('下 个 星期天 ， 我们 还 去 学校 踢 足球 。', 'Hari Minggu depan, kami pergi lagi ke sekolah bermain sepak bola.'),
 ]),
 ('s3', 'Berenang bersama ayah', 'm', 'Xiao Li bercerita tentang belajar berenang bersama ayahnya yang seorang dokter.', [
  ('我 叫 小李 ， 我 爸爸 是 医生 。', 'Aku bernama Xiao Li, ayahku seorang dokter.'),
  ('爸爸 经常 说 ： “ 运动 对 身体 好 。 ”', 'Ayah sering berkata: “Olahraga baik untuk badan.”'),
  ('星期六 上午 ， 我 和 爸爸 一起 去 游泳 。', 'Sabtu pagi, aku dan ayah pergi berenang bersama.'),
  ('我 今年 开始 学 游泳 ， 现在 会 一点儿 。', 'Aku mulai belajar berenang tahun ini, sekarang bisa sedikit.'),
  ('爸爸 游泳 很 快 ， 我 游泳 很 慢 。', 'Ayah berenang sangat cepat, aku berenang sangat lambat.'),
  ('我们 游泳 二 十 分钟 ， 我 很 累 ， 想 休息 。', 'Kami berenang dua puluh menit, aku sangat lelah, ingin istirahat.'),
  ('爸爸 说 ： “ 不要 太 累 ， 我们 休息 一下 吧 。 ”', 'Ayah berkata: “Jangan terlalu lelah, kita istirahat sebentar yuk.”'),
  ('我们 坐 在 椅子 上 喝 水 。', 'Kami duduk di kursi sambil minum air.'),
  ('下 星期六 我 还 想 和 爸爸 一起 去 。', 'Sabtu depan aku masih ingin pergi bersama ayah.'),
 ]),
]

# ---------- DIALOG ----------  m = wanita (sid 3), l = pria (sid 60)
DIALOGS = [
 ('d1', 'Ajakan main basket', 'Xiao Hong mengajak Xiao Ming berolahraga sore ini.', [
  ('m', '小红', '小明 ， 你 今天 下午 有 时间 吗 ？', 'Xiao Ming, apakah kamu punya waktu sore ini?'),
  ('l', '小明', '有 ， 什么 事 ？', 'Ada, ada apa?'),
  ('m', '小红', '我们 去 学校 打 篮球 吧 。', 'Kita pergi main basket di sekolah yuk.'),
  ('l', '小明', '好 ！ 三 点 在 学校 见 。', 'Baik! Sampai jumpa di sekolah pukul tiga.'),
 ]),
 ('d2', 'Nasihat dokter', 'Dokter memeriksa seorang ibu dan memberi nasihat tentang olahraga.', [
  ('l', '王医生', '你 的 身体 很 好 ， 你 要 经常 运动 。', 'Badanmu sangat baik, kamu harus sering berolahraga.'),
  ('m', '王女士', '医生 ， 我 工作 很 忙 ， 没有 时间 。', 'Dokter, pekerjaanku sangat sibuk, tidak ada waktu.'),
  ('l', '王医生', '星期六 和 星期天 你 可以 去 跑步 。', 'Hari Sabtu dan Minggu kamu bisa pergi berlari.'),
 ]),
 ('d3', 'Telepon di hari yang panas', 'Xiao Hong menelepon Xiao Ming di hari yang sangat panas.', [
  ('m', '小红', '喂 ， 小明 ， 你 在 做 什么 ？', 'Halo, Xiao Ming, kamu sedang apa?'),
  ('l', '小明', '我 在 看 电视 ， 很 热 。', 'Aku sedang menonton TV, panas sekali.'),
  ('m', '小红', '我们 去 游泳 吧 ！', 'Kita pergi berenang yuk!'),
  ('l', '小明', '好 ， 太 热 了 ， 我 想 去 游泳 。', 'Baik, panas sekali, aku ingin berenang.'),
 ]),
 ('d4', 'Membeli bola basket', 'Xiao Wang membeli sebuah bola basket di toko.', [
  ('m', '小李', '你好 ， 你 想 买 什么 ？', 'Halo, kamu ingin membeli apa?'),
  ('l', '小王', '我 想 买 一 个 篮球 。', 'Aku ingin membeli sebuah bola basket.'),
  ('m', '小李', '这 个 八 十 块 ， 那 个 五 十 块 。', 'Yang ini delapan puluh yuan, yang itu lima puluh yuan.'),
  ('l', '小王', '那 个 便宜 ， 我 买 那 个 吧 。', 'Yang itu murah, aku beli yang itu saja.'),
 ]),
 ('d5', 'Hari ini tidak ikut main', 'Xiao Hong bertanya mengapa Xiao Ming tidak ikut bermain sepak bola.', [
  ('m', '小红', '小明 ， 你 今天 不 去 踢 足球 吗 ？', 'Xiao Ming, apakah kamu hari ini tidak pergi main sepak bola?'),
  ('l', '小明', '不 去 了 ， 我 有点儿 累 ， 昨天 晚上 两 点 睡觉 。', 'Tidak jadi pergi, aku agak lelah, tadi malam tidur pukul dua.'),
  ('m', '小红', '那 你 休息 吧 ， 明天 再 去 。', 'Kalau begitu istirahatlah, besok pergi lagi.'),
 ]),
]

# ---------- SOAL ----------
Q = []
LET = 'ABCD'


def P(dsl):
    s = S(dsl)
    return '%s (%s)' % (s.hz, s.py.lower())


TARGET = [1, 3, 2, 0, 3, 2, 1, 0, 3, 1, 2, 0, 3, 1, 0, 2, 1, 3, 0, 2]  # posisi jawaban benar per soal (A=0..D=3), sebaran merata


def q(qd, opts, ans, kind, why, ev, ex2, tips):
    t = TARGET[len(Q)]
    if t != ans:  # pindahkan opsi benar ke posisi target (urutan opsi lain tetap), opsi dan alasan ikut berpindah
        idx = [i for i in range(len(opts)) if i != ans]
        idx.insert(t, ans)
        opts = [opts[i] for i in idx]; why = [why[i] for i in idx]; ans = t
    right = '%s Jawaban benar: %s.' % (ev, LET[ans])
    Q.append(dict(q=qd, opts=opts, ans=ans, kind=kind, why=why, right=right, ex2=ex2, tips=tips))


def bad(opt, arti, alasan, ex, tr):
    return ('%s = %s. Salah: %s' % (P(opt), arti, alasan), ex, tr)


def EV(label, dsl):
    s = S(dsl)
    return '%s: “%s” (%s).' % (label, s.hz, s.py.lower())


# ===== Cerita 1: Lari pagi bersama teman
q('小红 经常 早上 几 点 起床 ？', ['五 点', '六 点', '七 点', '八 点'], 1, 'tersurat: jam bangun',
  [bad('五 点', 'pukul lima', 'jam yang disebut adalah enam, bukan lima.', '我 早上 五 点 起床 。', 'Aku bangun pukul lima pagi.'),
   ('Benar. “我经常早上六点起床” (aku sering bangun pukul enam pagi).', '我 早上 六 点 起床 。', 'Aku bangun pukul enam pagi.'),
   bad('七 点', 'pukul tujuh', 'pukul tujuh tidak disebut; ia bangun lebih awal untuk berlari.', '我们 七 点 去 学校 。', 'Kami pergi ke sekolah pukul tujuh.'),
   bad('八 点', 'pukul delapan', 'pukul delapan terlalu siang; yang disebut pukul enam.', '我 八 点 上班 。', 'Aku mulai bekerja pukul delapan.')],
  EV('Kalimat kedua', '我 经常 早上 六 点 起床 ， 去 学校 跑步 。'),
  ('我 经常 早上 七 点 吃 早饭 。', 'Aku sering sarapan pukul tujuh pagi.'),
  ['几点 (jǐ diǎn) = pukul berapa. Angka + 点: 六点 = pukul enam. 经常 (jīng cháng) = sering (kata baru HSK 2, kata inti Vocab 42).',
   'Soal tersurat angka: tunggu angka sebelum 点. Jangan terkecoh 六 (liù, enam) dan 七 (qī, tujuh) yang berurutan.'])
q('小红 在 哪儿 跑步 ？', ['在 学校', '在 家', '在 商店', '在 医院'], 0, 'tersurat: tempat berlari',
  [('Benar. “去学校跑步” (pergi ke sekolah untuk berlari).', '我 在 学校 跑步 。', 'Aku berlari di sekolah.'),
   bad('在 家', 'di rumah', 'ia pergi keluar ke sekolah, bukan berlari di rumah.', '我 在 家 看 电视 。', 'Aku menonton TV di rumah.'),
   bad('在 商店', 'di toko', 'toko tidak disebut dalam cerita.', '妈妈 在 商店 买 水 。', 'Ibu membeli air di toko.'),
   bad('在 医院', 'di rumah sakit', 'rumah sakit tidak disebut dalam cerita.', '我 爸爸 在 医院 工作 。', 'Ayahku bekerja di rumah sakit.')],
  EV('Kalimat kedua', '我 经常 早上 六 点 起床 ， 去 学校 跑步 。'),
  ('我们 去 学校 打 篮球 。', 'Kami pergi ke sekolah bermain basket.'),
  ['去 + tempat + kata kerja = pergi ke tempat untuk melakukan sesuatu: 去学校跑步 = pergi ke sekolah untuk berlari (kalimat berantai). 跑步 (pǎo bù) = berlari (kata baru HSK 2).',
   'Soal tersurat tempat: dengarkan kata sesudah 去 atau 在.'])
q('小红 今天 跑 了 多少 分钟 ？', ['十 分钟', '二 十 分钟', '三 十 分钟', '五 十 分钟'], 2, 'tersurat: lama berlari',
  [bad('十 分钟', 'sepuluh menit', 'jumlah yang disebut tiga puluh menit; sepuluh menit terlalu sedikit.', '我 等 了 十 分钟 。', 'Aku menunggu sepuluh menit.'),
   bad('二 十 分钟', 'dua puluh menit', 'dua puluh (二十) terdengar mirip tiga puluh (三十), tetapi angka pertamanya berbeda.', '我 等 了 二 十 分钟 。', 'Aku menunggu dua puluh menit.'),
   ('Benar. “今天我跑了三十分钟” (hari ini aku berlari tiga puluh menit).', '我 今天 看 了 三 十 分钟 电视 。', 'Hari ini aku menonton TV tiga puluh menit.'),
   bad('五 十 分钟', 'lima puluh menit', 'lima puluh terlalu lama; yang disebut tiga puluh.', '我 睡 了 五 十 分钟 。', 'Aku tidur lima puluh menit.')],
  EV('Kalimat ketiga', '今天 我 跑 了 三 十 分钟 ， 有点儿 累 。'),
  ('他 今天 跑 了 二 十 分钟 。', 'Dia hari ini berlari dua puluh menit.'),
  ['Kata kerja + 了 + lama waktu: 跑了三十分钟 = berlari selama tiga puluh menit. 三十 (sān shí) lawan 十三 (shí sān): perhatikan urutan.',
   'Bedakan 三十 (30), 二十 (20), 五十 (50): hanya angka pertama yang berbeda; dengarkan baik-baik sebelum 十.'])
q('小明 为什么 想 和 小红 一起 跑步 ？', ['他 觉得 跑步 对 身体 好', '他 不 想 去 学校', '他 想 买 水', '他 喜欢 睡觉'], 0, 'tersirat: alasan ikut berlari',
  [('Benar (tersirat). Xiao Ming berkata “跑步对身体好” (berlari baik untuk badan), lalu kalimat berikutnya menyebut ia juga ingin berlari bersama. Alasan tidak diucapkan dengan “karena”, tetapi kamu menghubungkan dua kalimat itu.', '我 觉得 运动 对 身体 好 。', 'Aku merasa olahraga baik untuk badan.'),
   bad('他 不 想 去 学校', 'ia tidak ingin pergi ke sekolah', 'mereka justru berlari di sekolah; tidak ada petunjuk ia tidak mau ke sekolah.', '我 不 想 去 学校 。', 'Aku tidak ingin pergi ke sekolah.'),
   bad('他 想 买 水', 'ia ingin membeli air', 'membeli air tidak disebut; minum air hanya dilakukan Xiao Hong saat berlari.', '我 想 买 水 。', 'Aku ingin membeli air.'),
   bad('他 喜欢 睡觉', 'ia suka tidur', 'tidak ada petunjuk itu; ia justru ingin bangun pagi untuk berlari.', '我 喜欢 睡觉 。', 'Aku suka tidur.')],
  EV('Kalimat kelima dan keenam', '我 的 同学 小明 说 ： “ 跑步 对 身体 好 。 ” 他 也 想 和 我 一起 跑步 。'),
  ('我 觉得 游泳 对 身体 很 好 。', 'Aku merasa berenang sangat baik untuk badan.'),
  ['对 (duì) + orang/benda + 好 = baik untuk …: 对身体好 = baik untuk badan. 觉得 (jué de) = merasa. 身体 (shēn tǐ) = badan, tubuh (kata baru HSK 2).',
   'Soal tersirat alasan: cari pernyataan pendapat (跑步对身体好), lalu lihat tindakan yang mengikutinya (ingin ikut berlari). Pendapat itulah alasannya.'])
q('小红 明天 为什么 很 高兴 ？', ['明天 有 同学 和 她 一起 跑步', '她 今天 不 累', '明天 不 去 学校', '她 买 了 新 衣服'], 0, 'tersirat: sebab senang',
  [('Benar (tersirat). Cerita menutup dengan “明天早上我们一起去，我很高兴” (besok pagi kami pergi bersama, aku sangat senang). Kata “karena” tidak ada; senangnya dihubungkan dengan rencana berlari bersama Xiao Ming.', '明天 我们 一起 去 学校 。', 'Besok kita pergi ke sekolah bersama.'),
   bad('她 今天 不 累', 'ia hari ini tidak lelah', 'ia berkata 有点儿累 (agak lelah) hari ini.', '我 今天 不 累 。', 'Hari ini aku tidak lelah.'),
   bad('明天 不 去 学校', 'besok tidak pergi ke sekolah', 'justru mereka akan pergi ke sekolah untuk berlari.', '明天 我 不 去 学校 。', 'Besok aku tidak pergi ke sekolah.'),
   bad('她 买 了 新 衣服', 'ia membeli baju baru', 'baju baru tidak disebut sama sekali.', '我 买 了 新 衣服 。', 'Aku membeli baju baru.')],
  EV('Kalimat terakhir', '明天 早上 我们 一起 去 ， 我 很 高兴 。'),
  ('和 朋友 一起 运动 ， 我 很 高兴 。', 'Berolahraga bersama teman, aku sangat senang.'),
  ['一起 (yì qǐ) + kata kerja = bersama-sama; 和 + orang + 一起 = bersama seseorang. Orang yang biasa sendiri bisa senang bila ada teman.',
   'Soal tersirat perasaan: cari kalimat perasaan (很高兴) dan kalimat sebelumnya yang memberi sebab.'])

# ===== Cerita 2: Sepak bola hari Minggu
q('小王 什么 时候 踢 足球 ？', ['星期六 上午', '星期天 下午', '星期天 早上', '星期五 晚上'], 1, 'tersurat: hari dan waktu',
  [bad('星期六 上午', 'Sabtu pagi', 'hari yang disebut Minggu, bukan Sabtu.', '星期六 上午 我 学习 汉语 。', 'Sabtu pagi aku belajar bahasa Mandarin.'),
   ('Benar. “星期天下午，我和朋友在学校踢足球” (Minggu sore aku dan teman-teman bermain sepak bola di sekolah).', '星期天 下午 我 去 朋友 家 。', 'Minggu sore aku pergi ke rumah teman.'),
   bad('星期天 早上', 'Minggu pagi', 'harinya benar (Minggu), tetapi waktunya sore, bukan pagi.', '星期天 早上 我 起床 很 晚 。', 'Minggu pagi aku bangun sangat siang.'),
   bad('星期五 晚上', 'Jumat malam', 'Jumat malam tidak disebut dalam cerita.', '星期五 晚上 我 看 电影 。', 'Jumat malam aku menonton film.')],
  EV('Kalimat kedua', '星期天 下午 ， 我 和 朋友 在 学校 踢 足球 。'),
  ('星期天 下午 我们 去 踢 足球 。', 'Minggu sore kami pergi bermain sepak bola.'),
  ['星期天 (xīng qī tiān) = hari Minggu; 下午 (xià wǔ) = sore/siang setelah tengah hari, 早上 = pagi. Kata waktu ditaruh sebelum kata kerja.',
   '踢 (tī) + 足球 (zú qiú) = bermain sepak bola (kata baru HSK 2). Dengarkan hari dulu, lalu waktunya.'])
q('踢 足球 的 有 几 个 人 ？', ['五 个 人', '八 个 人', '十 个 人', '十 二 个 人'], 2, 'tersurat: jumlah orang',
  [bad('五 个 人', 'lima orang', 'jumlah yang disebut sepuluh orang.', '我们 有 五 个 人 。', 'Kami ada lima orang.'),
   bad('八 个 人', 'delapan orang', 'delapan tidak disebut; yang disebut sepuluh.', '我 家 有 八 个 人 。', 'Di rumahku ada delapan orang.'),
   ('Benar. “我们有十个人” (kami ada sepuluh orang).', '这里 有 十 个 人 在 踢 足球 。', 'Di sini ada sepuluh orang bermain sepak bola.'),
   bad('十 二 个 人', 'dua belas orang', 'dua belas (十二) mirip sepuluh (十), tetapi ada tambahan 二; yang disebut hanya sepuluh.', '我 家 有 十 二 个 人 。', 'Di rumahku ada dua belas orang.')],
  EV('Kalimat ketiga', '我们 有 十 个 人 ， 天气 很 好 。'),
  ('我们 学校 有 很 多 人 。', 'Di sekolah kami ada banyak orang.'),
  ['Jumlah orang: angka + 个 + 人: 十个人 = sepuluh orang. 有 (yǒu) = ada/punya. 天气 (tiān qì) = cuaca.',
   'Dengarkan angka lengkap: 十 (shí) dan 十二 (shí èr) hanya berbeda di suku kata terakhir.'])
q('小李 怎么样 ？', ['他 很 会 踢 足球', '他 不 会 踢 足球', '他 生病 了', '他 在 家 休息'], 0, 'tersurat: kemampuan teman',
  [('Benar. “我的朋友小李很会踢足球” (temanku Xiao Li sangat pandai bermain sepak bola).', '我 的 朋友 很 会 游泳 。', 'Temanku sangat pandai berenang.'),
   bad('他 不 会 踢 足球', 'ia tidak bisa bermain sepak bola', 'justru disebut sangat pandai (很会).', '我 不 会 游泳 。', 'Aku tidak bisa berenang.'),
   bad('他 生病 了', 'ia sakit', 'tidak ada petunjuk sakit; ia ikut bermain.', '他 今天 生病 了 。', 'Hari ini dia sakit.'),
   bad('他 在 家 休息', 'ia beristirahat di rumah', 'ia ada di sekolah bermain bersama mereka.', '我 在 家 休息 。', 'Aku beristirahat di rumah.')],
  EV('Kalimat keempat', '我 的 朋友 小李 很 会 踢 足球 。'),
  ('我 妹妹 很 会 唱 歌 。', 'Adik perempuanku sangat pandai bernyanyi.'),
  ['会 (huì) + kata kerja = bisa/pandai karena sudah belajar: 会踢足球 = bisa bermain sepak bola; 很会 = sangat pandai. Lawannya 不会 = tidak bisa.',
   'Soal tersurat sifat orang: cari kalimat yang menyebut nama orangnya (小李), lalu dengar kata sifat/kata kerja sesudahnya.'])
q('回 家 的 时候 ， 他们 为什么 去 商店 买 水 ？', ['他们 很 热 ， 也 累 了 ， 想 喝 水', '他们 想 买 足球', '他们 在 商店 工作', '他们 生病 了'], 0, 'tersirat: alasan membeli air',
  [('Benar (tersirat). Kalimat sebelumnya menyebut 我很热，也很累 (aku kepanasan dan lelah). Sesudah berolahraga orang butuh minum; cerita tidak menulis “karena haus”, tetapi urutannya menunjukkan alasan itu.', '我 很 热 ， 想 喝 水 。', 'Aku kepanasan, ingin minum air.'),
   bad('他们 想 买 足球', 'mereka ingin membeli bola', 'yang dibeli adalah air (水), bukan bola.', '我 想 买 一 个 足球 。', 'Aku ingin membeli sebuah bola sepak.'),
   bad('他们 在 商店 工作', 'mereka bekerja di toko', 'mereka hanya mampir untuk membeli air.', '我 爸爸 在 商店 工作 。', 'Ayahku bekerja di toko.'),
   bad('他们 生病 了', 'mereka sakit', 'mereka hanya lelah setelah bermain, bukan sakit.', '他 生病 了 ， 在 医院 。', 'Dia sakit, ada di rumah sakit.')],
  EV('Kalimat kelima dan keenam', '我们 踢 了 两 个 小时 ， 我 很 热 ， 也 很 累 。 回 家 的 时候 ， 我们 去 商店 买 了 水 。'),
  ('我 很 热 ， 想 去 商店 买 水 。', 'Aku kepanasan, ingin pergi ke toko membeli air.'),
  ['热 (rè) = panas/gerah; 累 (lèi) = lelah (kata baru HSK 2). Orang yang panas dan lelah setelah olahraga biasanya ingin minum.',
   'Soal tersirat sebab: lihat keadaan sebelum tindakan (热 dan 累) lalu tindakan sesudahnya (买水). Hubungan sebab-akibat itu jawabannya.'])
q('小王 觉得 踢 足球 怎么样 ？', ['他 很 喜欢 ， 还 想 再 去', '太 累 了 ， 他 不 想 再 去', '天气 不 好 ， 他 不 喜欢', '他 要 去 学习 ， 不 想 踢'], 0, 'tersirat: perasaan terhadap sepak bola',
  [('Benar (tersirat). Cerita menutup dengan rencana “下个星期天，我们还去学校踢足球” (Minggu depan kami masih pergi bermain). Orang yang masih mau pergi lagi berarti menyukai kegiatan itu.', '我 喜欢 运动 ， 明天 还 去 。', 'Aku suka olahraga, besok pergi lagi.'),
   bad('太 累 了 ， 他 不 想 再 去', 'terlalu lelah, ia tidak ingin pergi lagi', 'ia memang lelah, tetapi ia berencana pergi lagi (还去), jadi lelah tidak membuatnya berhenti.', '我 太 累 了 ， 想 休息 。', 'Aku terlalu lelah, ingin istirahat.'),
   bad('天气 不 好 ， 他 不 喜欢', 'cuaca tidak bagus, ia tidak suka', 'cuaca disebut 很好 (bagus).', '今天 天气 不 好 。', 'Hari ini cuaca tidak bagus.'),
   bad('他 要 去 学习 ， 不 想 踢', 'ia harus belajar, tidak ingin bermain', 'belajar tidak disebut; justru ia ingin bermain lagi.', '我 要 去 学习 。', 'Aku harus belajar.')],
  EV('Kalimat terakhir', '下 个 星期天 ， 我们 还 去 学校 踢 足球 。'),
  ('明天 我们 还 去 游泳 。', 'Besok kami pergi berenang lagi.'),
  ['还 (hái) + kata kerja = masih/tetap/lagi: 还去 = akan pergi lagi. 下个星期天 = Minggu depan. Rencana mengulang kegiatan menandakan orang itu menyukainya.',
   'Soal tersirat perasaan: kalau tidak ada kata perasaan, lihat tindakan lanjutan (mau mengulang atau berhenti).'])

# ===== Cerita 3: Berenang bersama ayah
q('小李 的 爸爸 做 什么 工作 ？', ['他 是 医生', '他 是 老师', '他 是 学生', '他 在 商店 工作'], 0, 'tersurat: pekerjaan ayah',
  [('Benar. “我爸爸是医生” (ayahku seorang dokter).', '我 妈妈 是 医生 。', 'Ibuku seorang dokter.'),
   bad('他 是 老师', 'ia guru', 'pekerjaannya disebut dokter, bukan guru.', '我 的 爸爸 是 老师 。', 'Ayahku seorang guru.'),
   bad('他 是 学生', 'ia pelajar', 'ayah adalah orang dewasa yang bekerja sebagai dokter; bukan pelajar.', '我 是 学生 。', 'Aku seorang pelajar.'),
   bad('他 在 商店 工作', 'ia bekerja di toko', 'tempat kerja tidak disebut; yang disebut pekerjaannya, yaitu dokter.', '我 朋友 在 商店 工作 。', 'Temanku bekerja di toko.')],
  EV('Kalimat pertama', '我 叫 小李 ， 我 爸爸 是 医生 。'),
  ('我 爸爸 是 医生 ， 他 在 医院 工作 。', 'Ayahku seorang dokter, ia bekerja di rumah sakit.'),
  ['是 (shì) = adalah: A 是 + pekerjaan. 医生 (yī shēng) = dokter. 做什么工作 = bekerja sebagai apa.',
   'Soal tersurat identitas: dengarkan kata sesudah 是.'])
q('他们 什么 时候 去 游泳 ？', ['星期六 上午', '星期天 下午', '星期五 晚上', '星期六 晚上'], 0, 'tersurat: waktu berenang',
  [('Benar. “星期六上午，我和爸爸一起去游泳” (Sabtu pagi aku dan ayah pergi berenang bersama).', '星期六 上午 我 去 学校 。', 'Sabtu pagi aku pergi ke sekolah.'),
   bad('星期天 下午', 'Minggu sore', 'hari dan waktunya berbeda; yang disebut Sabtu pagi.', '星期天 下午 我 在 家 休息 。', 'Minggu sore aku beristirahat di rumah.'),
   bad('星期五 晚上', 'Jumat malam', 'Jumat malam tidak disebut dalam cerita.', '星期五 晚上 我 看 电视 。', 'Jumat malam aku menonton TV.'),
   bad('星期六 晚上', 'Sabtu malam', 'harinya benar (Sabtu), tetapi waktunya pagi, bukan malam.', '星期六 晚上 我们 吃 饭 。', 'Sabtu malam kami makan.')],
  EV('Kalimat ketiga', '星期六 上午 ， 我 和 爸爸 一起 去 游泳 。'),
  ('星期六 上午 我 在 家 学习 。', 'Sabtu pagi aku belajar di rumah.'),
  ['上午 (shàng wǔ) = pagi sebelum tengah hari; 晚上 = malam. 游泳 (yóu yǒng) = berenang (kata baru HSK 2).',
   'Soal tersurat waktu: ada dua informasi, hari dan bagian hari. Cocokkan keduanya.'])
q('休息 的 时候 ， 他们 做 什么 ？', ['喝 水', '打 篮球', '吃 饭', '看 电视'], 0, 'tersurat: kegiatan saat istirahat',
  [('Benar. “我们坐在椅子上喝水” (kami duduk di kursi sambil minum air).', '我 想 喝 水 。', 'Aku ingin minum air.'),
   bad('打 篮球', 'bermain basket', 'mereka berenang lalu istirahat; basket tidak disebut.', '我们 在 学校 打 篮球 。', 'Kami bermain basket di sekolah.'),
   bad('吃 饭', 'makan', 'makan tidak disebut; mereka hanya minum air.', '我们 在 饭店 吃 饭 。', 'Kami makan di restoran.'),
   bad('看 电视', 'menonton TV', 'menonton TV tidak disebut; mereka ada di tempat berenang.', '我 在 家 看 电视 。', 'Aku menonton TV di rumah.')],
  EV('Kalimat kedelapan', '我们 坐 在 椅子 上 喝 水 。'),
  ('休息 的 时候 ， 我 喝 水 。', 'Saat istirahat, aku minum air.'),
  ['休息 (xiū xi) = istirahat; …的时候 = ketika …. 坐在 + tempat + 上 = duduk di atas …. 喝 (hē) = minum.',
   'Soal tersurat kegiatan: dengar kata kerja sesudah “休息一下吧” dan “坐在椅子上”.'])
q('爸爸 为什么 说 “ 不要 太 累 ” ？', ['他 不 想 小李 太 累 ， 对 身体 不 好', '他 想 回 家', '他 不 喜欢 游泳', '他 想 吃 饭'], 0, 'tersirat: alasan nasihat ayah',
  [('Benar (tersirat). Ayah adalah dokter yang sering berkata olahraga baik untuk badan. Ia menyuruh jangan terlalu lelah karena peduli pada badan anaknya. Alasannya tidak disebut langsung.', '太 累 了 ， 对 身体 不 好 。', 'Terlalu lelah tidak baik untuk badan.'),
   bad('他 想 回 家', 'ia ingin pulang', 'ia mengajak istirahat sebentar, bukan pulang.', '我们 回 家 吧 。', 'Ayo kita pulang.'),
   bad('他 不 喜欢 游泳', 'ia tidak suka berenang', 'ia berenang sangat cepat dan sering menyuruh berolahraga.', '我 不 喜欢 游泳 。', 'Aku tidak suka berenang.'),
   bad('他 想 吃 饭', 'ia ingin makan', 'makan tidak disebut dalam cerita.', '我们 去 吃 饭 吧 。', 'Ayo kita pergi makan.')],
  EV('Kalimat ketujuh', '爸爸 说 ： “ 不要 太 累 ， 我们 休息 一下 吧 。 ”'),
  ('不要 太 累 ， 休息 一下 吧 。', 'Jangan terlalu lelah, istirahat sebentar yuk.'),
  ['不要 (bú yào) + sifat/kata kerja = jangan; 一下 (yí xià) sesudah kata kerja = sebentar: 休息一下 = istirahat sebentar. Ayah seorang dokter, jadi nasihatnya tentang kesehatan.',
   'Soal tersirat alasan: pikirkan siapa pembicaranya (dokter) dan apa yang ia pedulikan (身体).'])
q('小李 觉得 游泳 怎么样 ？', ['她 喜欢 ， 还 想 和 爸爸 去', '她 不 喜欢 ， 太 慢', '她 想 学 踢 足球', '她 觉得 水 太 热'], 0, 'tersirat: perasaan terhadap berenang',
  [('Benar (tersirat). Ia menutup dengan rencana Sabtu depan pergi lagi bersama ayah; ia tidak berkata “aku suka”, tetapi rencana itu menunjukkan ia menyukainya.', '我 想 和 朋友 一起 去 游泳 。', 'Aku ingin pergi berenang bersama teman.'),
   bad('她 不 喜欢 ， 太 慢', 'ia tidak suka, terlalu lambat', 'ia memang berenang lambat, tetapi tetap ingin pergi lagi.', '我 游泳 很 慢 。', 'Aku berenang sangat lambat.'),
   bad('她 想 学 踢 足球', 'ia ingin belajar sepak bola', 'sepak bola tidak disebut dalam cerita ini.', '我 想 学 踢 足球 。', 'Aku ingin belajar bermain sepak bola.'),
   bad('她 觉得 水 太 热', 'ia merasa air terlalu panas', 'suhu air tidak disebut dalam cerita.', '今天 太 热 了 。', 'Hari ini panas sekali.')],
  EV('Kalimat terakhir', '下 星期六 我 还 想 和 爸爸 一起 去 。'),
  ('明天 我 还 想 去 学校 打 篮球 。', 'Besok aku masih ingin pergi ke sekolah bermain basket.'),
  ['想 (xiǎng) + kata kerja = ingin; 还想 = masih ingin / ingin lagi. 下星期六 = Sabtu depan.',
   'Soal tersirat perasaan: orang yang ingin mengulang kegiatan umumnya menyukainya, walau tidak mengatakannya.'])

# ===== Dialog 1: Ajakan main basket
q('他们 下午 想 去 做 什么 ？', ['打 篮球', '踢 足球', '游泳', '跑步'], 0, 'tersurat: kegiatan yang diajak',
  [('Benar. “我们去学校打篮球吧” (kita pergi main basket di sekolah yuk).', '我 喜欢 打 篮球 。', 'Aku suka bermain basket.'),
   bad('踢 足球', 'bermain sepak bola', 'yang diajak adalah basket (篮球), bukan sepak bola (足球).', '我们 去 踢 足球 吧 。', 'Kita pergi main sepak bola yuk.'),
   bad('游泳', 'berenang', 'berenang tidak disebut dalam dialog.', '我们 去 游泳 吧 。', 'Kita pergi berenang yuk.'),
   bad('跑步', 'berlari', 'berlari tidak disebut dalam dialog.', '我们 去 跑步 吧 。', 'Kita pergi berlari yuk.')],
  EV('Baris ketiga', '我们 去 学校 打 篮球 吧 。'),
  ('我 想 和 你 打 篮球 。', 'Aku ingin bermain basket denganmu.'),
  ['打 (dǎ) + 篮球 (lán qiú) = bermain basket; 踢 (tī) + 足球 = sepak bola. Kata kerja berbeda untuk bola yang berbeda (kata baru HSK 2). 吧 di akhir kalimat = ajakan “yuk”.',
   'Soal tersurat kegiatan: dengarkan kata kerja dan nama bolanya.'])
# ===== Dialog 2: Nasihat dokter
q('医生 觉得 王女士 怎么样 ？', ['身体 很 好 ， 运动 太 少', '她 生病 了', '运动 太 多 ， 很 累', '她 不 喜欢 医生'], 0, 'tersirat: keadaan pasien',
  [('Benar (tersirat). Dokter berkata 你的身体很好 dan menyuruhnya 要经常运动 (harus sering berolahraga). Menyuruh sering berolahraga menunjukkan ia kurang berolahraga; itu tidak diucapkan langsung.', '我 的 身体 很 好 。', 'Badanku sangat baik.'),
   bad('她 生病 了', 'ia sakit', 'dokter berkata badannya sangat baik.', '他 生病 了 ， 在 家 。', 'Dia sakit, ada di rumah.'),
   bad('运动 太 多 ， 很 累', 'terlalu banyak berolahraga, sangat lelah', 'justru dokter menyuruhnya lebih sering berolahraga.', '我 运动 太 多 了 。', 'Aku terlalu banyak berolahraga.'),
   bad('她 不 喜欢 医生', 'ia tidak suka dokter', 'tidak ada petunjuk itu; ia hanya berkata sibuk.', '我 不 喜欢 医院 。', 'Aku tidak suka rumah sakit.')],
  EV('Baris pertama', '你 的 身体 很 好 ， 你 要 经常 运动 。'),
  ('我 经常 运动 ， 身体 很 好 。', 'Aku sering berolahraga, badanku sangat baik.'),
  ['要 (yào) + kata kerja = harus/perlu; 经常 + kata kerja = sering. “你要经常运动” menyiratkan sekarang ia jarang berolahraga.',
   'Soal tersirat keadaan: nasihat orang lain sering memberi tahu keadaan yang tidak disebut.'])
# ===== Dialog 3: Telepon di hari panas
q('小明 现在 在 做 什么 ？', ['看 电视', '游泳', '打 篮球', '睡觉'], 0, 'tersurat: kegiatan sekarang',
  [('Benar. “我在看电视，很热” (aku sedang menonton TV, panas sekali).', '爸爸 在 看 电视 。', 'Ayah sedang menonton TV.'),
   bad('游泳', 'berenang', 'berenang baru ajakan Xiao Hong; saat ini ia belum berenang.', '我们 明天 去 游泳 。', 'Besok kami pergi berenang.'),
   bad('打 篮球', 'bermain basket', 'basket tidak disebut dalam dialog.', '他 在 学校 打 篮球 。', 'Dia bermain basket di sekolah.'),
   bad('睡觉', 'tidur', 'ia menjawab telepon dan sedang menonton TV, bukan tidur.', '我 想 睡觉 。', 'Aku ingin tidur.')],
  EV('Baris kedua', '我 在 看 电视 ， 很 热 。'),
  ('他 在 打 电话 。', 'Dia sedang menelepon.'),
  ['在 (zài) + kata kerja = sedang melakukan: 我在看电视 = aku sedang menonton TV. Di telepon dipakai 喂 (wèi) = halo.',
   'Soal tersurat kegiatan sekarang: cari “在 + kata kerja” pada jawaban orang yang ditanya.'])
# ===== Dialog 4: Membeli bola basket
q('小王 买 的 篮球 多少 钱 ？', ['三 十 块', '五 十 块', '八 十 块', '一 百 块'], 1, 'tersurat: harga yang dibayar',
  [bad('三 十 块', 'tiga puluh yuan', 'angka ini tidak disebut; harganya lima puluh dan delapan puluh.', '这 本 书 三 十 块 。', 'Buku ini tiga puluh yuan.'),
   ('Benar. Ia memilih “那个便宜” (yang itu murah), yaitu yang lima puluh yuan.', '这 本 书 五 十 块 。', 'Buku ini lima puluh yuan.'),
   bad('八 十 块', 'delapan puluh yuan', 'itu harga bola yang pertama (这个), bukan yang ia beli.', '这 件 衣服 八 十 块 。', 'Baju ini delapan puluh yuan.'),
   bad('一 百 块', 'seratus yuan', 'seratus yuan tidak disebut dalam dialog.', '这 个 杯子 一 百 块 。', 'Gelas ini seratus yuan.')],
  EV('Baris ketiga dan keempat', '这 个 八 十 块 ， 那 个 五 十 块 。 那 个 便宜 ， 我 买 那 个 吧 。'),
  ('这 个 手机 八 百 块 。', 'Ponsel ini delapan ratus yuan.'),
  ['Harga: angka + 块 (kuài): 五十块 = 50 yuan. 这个 = yang ini, 那个 = yang itu. 那个便宜 = yang itu murah, jadi itu yang dibeli.',
   'Soal tersurat harga: ada dua harga; tentukan barang mana yang dibeli.'])
# ===== Dialog 5: Hari ini tidak ikut main
q('小明 今天 为什么 不 去 踢 足球 ？', ['他 昨天 睡觉 太 晚 ， 今天 很 累', '他 不 喜欢 足球', '他 要 去 医院', '天气 太 热'], 0, 'tersirat: alasan tidak ikut',
  [('Benar (tersirat). Xiao Ming berkata ia agak lelah dan tidur pukul dua tadi malam. Ia tidak berkata “karena”, tetapi lelahnya berhubungan dengan tidur larut.', '昨天 我 睡觉 很 晚 ， 今天 很 累 。', 'Kemarin aku tidur sangat larut, hari ini aku sangat lelah.'),
   bad('他 不 喜欢 足球', 'ia tidak suka sepak bola', 'tidak ada petunjuk itu; ia hanya lelah hari ini dan akan pergi lagi besok.', '我 不 喜欢 足球 。', 'Aku tidak suka sepak bola.'),
   bad('他 要 去 医院', 'ia harus ke rumah sakit', 'rumah sakit tidak disebut dalam dialog.', '我 明天 要 去 医院 。', 'Besok aku harus ke rumah sakit.'),
   bad('天气 太 热', 'cuaca terlalu panas', 'cuaca tidak disebut dalam dialog.', '今天 天气 太 热 了 。', 'Hari ini cuacanya panas sekali.')],
  EV('Baris kedua', '不 去 了 ， 我 有点儿 累 ， 昨天 晚上 两 点 睡觉 。'),
  ('我 有点儿 累 ， 想 休息 。', 'Aku agak lelah, ingin istirahat.'),
  ['有点儿 (yǒu diǎn r) + sifat = agak …: 有点儿累 = agak lelah. 两点 = pukul dua. Tidur pukul dua malam = tidur sangat larut.',
   'Soal tersirat sebab: gabungkan keadaan (lelah) dengan informasi sebelumnya (tidur larut).'])

GROUPS = [('s1', Q[0:5]), ('s2', Q[5:10]), ('s3', Q[10:15])] + [('d%d' % (i + 1), [Q[15 + i]]) for i in range(5)]
