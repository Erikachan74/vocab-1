"""Data Listening-39 (Mandarin HSK 1, Kamis 24 Des 2026): tema Di Restoran: Memesan Makanan. 3 cerita x 5 soal + 5 dialog singkat x 1 soal = 20 soal."""
from zh1224_l_lex import *

# ---------- CERITA ----------  (id, judul, kode penutur, deskripsi, [(kalimat dsl, terjemahan)])
STORIES = [
 ('s1', 'Makan siang di restoran', 'm', 'Xiao Hong bercerita tentang makan siang di restoran bersama teman sekelasnya.', [
  ('我 叫 小红 ， 今天 中午 我 和 同学 去 饭馆 吃 午饭 。', 'Aku bernama Xiao Hong, siang ini aku dan teman sekelas pergi ke restoran untuk makan siang.'),
  ('饭馆 里 人 很 多 ， 我们 等 了 十 分钟 。', 'Di restoran orangnya banyak, kami menunggu sepuluh menit.'),
  ('我 想 吃 面 ， 同学 想 吃 包子 。', 'Aku ingin makan mi, teman sekelasku ingin makan bakpao.'),
  ('我 要 了 一 个 面 ， 同学 要 了 两 个 包子 和 一 杯 绿茶 。', 'Aku memesan satu porsi mi, teman sekelasku memesan dua bakpao dan segelas teh hijau.'),
  ('面 十 八 块 ， 两 个 包子 十 块 ， 绿茶 十 二 块 。', 'Mi delapan belas yuan, dua bakpao sepuluh yuan, teh hijau dua belas yuan.'),
  ('面 很 好吃 ， 包子 也 很 好吃 。', 'Mi-nya enak sekali, bakpaonya juga enak sekali.'),
  ('同学 说 ： “ 这 个 饭馆 真 好 ， 下 个 星期 我们 再 来 ！ ”', 'Teman sekelasku berkata: “Restoran ini bagus sekali, minggu depan kita datang lagi!”'),
 ]),
 ('s2', 'Mi sebelum naik kereta', 'l', 'Tuan Wang bercerita tentang makan mi dengan cepat sebelum naik kereta.', [
  ('我 是 王先生 ， 我 要 坐 火车 去 上海 。', 'Aku Tuan Wang, aku akan naik kereta ke Shanghai.'),
  ('火车 十 二 点 半 开 ， 现在 十 二 点 。', 'Kereta berangkat pukul setengah satu, sekarang pukul dua belas.'),
  ('我 还 没有 吃 午饭 ， 就 在 这里 的 小 饭馆 吃 面 。', 'Aku belum makan siang, jadi aku makan mi di restoran kecil di sini.'),
  ('我 对 一 位 女士 说 ： “ 不好意思 ， 我 要 一 个 面 ， 请 早 一点儿 做 。 ”', 'Aku berkata kepada seorang ibu: “Permisi, aku mau satu mi, tolong dibuat lebih awal.”'),
  ('她 说 ： “ 好 ， 您 请 坐 ， 面 十 五 块 。 ”', 'Dia berkata: “Baik, silakan duduk, mi-nya lima belas yuan.”'),
  ('我 给 了 她 二 十 块 ， 她 给 我 五 块 。', 'Aku memberinya dua puluh yuan, dia memberiku lima yuan.'),
  ('我 吃 了 面 ， 十 二 点 十 分 去 坐 火车 。', 'Aku makan mi, lalu pukul dua belas lewat sepuluh pergi naik kereta.'),
 ]),
 ('s3', 'Makan malam untuk David', 'm', 'Xiao Li mengajak temannya David makan malam di restoran pada hari Sabtu.', [
  ('我 叫 小李 ， 星期六 我 请 朋友 大卫 去 饭馆 吃 晚饭 。', 'Aku bernama Xiao Li, hari Sabtu aku mengajak temanku David makan malam di restoran.'),
  ('大卫 不 吃 肉 ， 他 最 喜欢 吃 鱼 。', 'David tidak makan daging, dia paling suka makan ikan.'),
  ('我们 点 了 鱼 、 一 个 菜 和 两 个 包子 。', 'Kami memesan ikan, satu hidangan, dan dua bakpao.'),
  ('大卫 说 ： “ 这 个 鱼 太 好吃 了 ！ ”', 'David berkata: “Ikan ini enak sekali!”'),
  ('他 想 喝 咖啡 ， 这里 没有 咖啡 ， 我们 就 喝 了 绿茶 。', 'Dia ingin minum kopi, di sini tidak ada kopi, jadi kami minum teh hijau.'),
  ('我 给 了 钱 ， 大卫 说 ： “ 谢谢 你 ！ 下 个 星期 我 给 钱 。 ”', 'Aku yang membayar, David berkata: “Terima kasih! Minggu depan aku yang membayar.”'),
  ('星期六 是 大卫 的 生日 ， 我 很 高兴 。', 'Hari Sabtu adalah ulang tahun David, aku sangat senang.'),
 ]),
]

# ---------- DIALOG ----------  m = wanita (sid 3), l = pria (sid 60)
DIALOGS = [
 ('d1', 'Di pintu restoran', 'Bu Wang datang ke restoran bersama dua anaknya.', [
  ('l', '小王', '您 好 ， 请问 几 位 ？', 'Halo, permisi, berapa orang?'),
  ('m', '王女士', '三 位 ， 我 和 我 的 两 个 孩子 。', 'Tiga orang, saya dan dua anak saya.'),
  ('l', '小王', '好 ， 请 坐 这里 。 您 想 喝 什么 ？', 'Baik, silakan duduk di sini. Anda ingin minum apa?'),
  ('m', '王女士', '两 杯 水 ， 一 杯 茶 。', 'Dua gelas air, segelas teh.'),
 ]),
 ('d2', 'Mencari toilet', 'Xiao Hong menanyakan toilet kepada pelayan.', [
  ('m', '小红', '不好意思 ， 请问 洗手间 在 哪里 ？', 'Permisi, toilet ada di mana?'),
  ('l', '小明', '在 那里 ， 您 看 。', 'Di sana, silakan lihat.'),
  ('m', '小红', '谢谢 ！ 我 的 同学 在 这里 ， 请 给 他 一 杯 茶 。', 'Terima kasih! Teman sekelasku ada di sini, tolong beri dia segelas teh.'),
  ('l', '小明', '好 ， 您 去 吧 。', 'Baik, silakan pergi.'),
 ]),
 ('d3', 'Memesan minuman di kafe', 'Xiao Li dan David memesan minuman di kafe.', [
  ('m', '小李', '大卫 ， 你 喝 不 喝 咖啡 ？', 'David, kamu minum kopi atau tidak?'),
  ('l', '大卫', '我 晚上 不 喝 咖啡 ， 我 想 睡觉 。 我 喝 奶茶 吧 。', 'Malam hari aku tidak minum kopi, aku ingin tidur. Aku minum teh susu saja.'),
  ('m', '小李', '好 ， 那 我 也 喝 奶茶 。 请 给 我们 两 杯 奶茶 。', 'Baik, kalau begitu aku juga minum teh susu. Tolong beri kami dua teh susu.'),
 ]),
 ('d4', 'Bakpao sudah habis', 'Xiao Ming memesan sarapan di warung bakpao.', [
  ('l', '小明', '早上 好 ！ 我 要 三 个 包子 。', 'Selamat pagi! Aku mau tiga bakpao.'),
  ('m', '小红', '对不起 ， 包子 没有 了 ， 有 面 和 米饭 。', 'Maaf, bakpao sudah habis, ada mi dan nasi.'),
  ('l', '小明', '那 我 就 吃 面 吧 。', 'Kalau begitu aku makan mi saja.'),
 ]),
 ('d5', 'Ajakan makan siang', 'Xiao Wang mengajak Xiao Li makan siang di restoran.', [
  ('l', '小王', '小李 ， 中午 一起 去 饭馆 吃 饭 吧 ？', 'Xiao Li, siang ini kita makan di restoran bersama, yuk?'),
  ('m', '小李', '对不起 ， 我 今天 早上 吃 了 很 多 包子 。', 'Maaf, pagi ini aku makan banyak bakpao.'),
  ('l', '小王', '没关系 ， 那 晚上 一起 吃 吧 。', 'Tidak apa-apa, kalau begitu malam nanti kita makan bersama.'),
  ('m', '小李', '好 ， 那 晚上 见 ！', 'Baik, sampai ketemu malam nanti!'),
 ]),
]

# ---------- SOAL ----------
Q = []
LET = 'ABCD'


def P(dsl):
    s = S(dsl)
    return '%s (%s)' % (s.hz, s.py.lower())


def q(qd, opts, ans, kind, why, ev, ex2, tips):
    right = '%s Jawaban benar: %s.' % (ev, LET[ans])
    Q.append(dict(q=qd, opts=opts, ans=ans, kind=kind, why=why, right=right, ex2=ex2, tips=tips))


def bad(opt, arti, alasan, ex, tr):
    return ('%s = %s. Salah: %s' % (P(opt), arti, alasan), ex, tr)


def EV(label, dsl):
    s = S(dsl)
    return '%s: “%s” (%s).' % (label, s.hz, s.py.lower())


# ===== Cerita 1: Makan siang di restoran
q('小红 和 谁 一起 去 饭馆 ？', ['妈妈', '同学', '老师', '哥哥'], 1, 'tersurat: teman makan',
  [bad('妈妈', 'ibu', 'ibu tidak disebut; ia pergi dengan teman sekelas.', '我 和 妈妈 去 商店 。', 'Aku dan ibu pergi ke toko.'),
   ('Benar. “我和同学去饭馆吃午饭” (aku dan teman sekelas pergi ke restoran makan siang).', '我 和 同学 去 学校 。', 'Aku dan teman sekelas pergi ke sekolah.'),
   bad('老师', 'guru', 'guru tidak disebut dalam cerita ini.', '老师 在 学校 工作 。', 'Guru bekerja di sekolah.'),
   bad('哥哥', 'kakak laki-laki', 'kakak tidak disebut.', '我 哥哥 在 家 。', 'Kakakku ada di rumah.')],
  EV('Kalimat pertama', '我 叫 小红 ， 今天 中午 我 和 同学 去 饭馆 吃 午饭 。'),
  ('我 和 同学 去 饭馆 吃 午饭 。', 'Aku dan teman sekelas pergi ke restoran makan siang.'),
  ['和 (hé) = dan / dengan: 我和同学 = aku dan teman sekelas. 同学 (tóng xué) = teman sekelas. 饭馆 (fàn guǎn) = restoran (kata baru HSK 2).', 'Soal tersurat orang: dengarkan kata sesudah 和. Bedakan 同学 (teman sekelas) dari 朋友 (teman) dan 老师 (guru).'])
q('同学 要 了 几 个 包子 ？', ['两 个 包子', '一 个 包子', '三 个 包子', '四 个 包子'], 0, 'tersurat: jumlah bakpao',
  [('Benar. “同学要了两个包子和一杯绿茶” (teman sekelas memesan dua bakpao dan segelas teh hijau).', '我 要 两 个 包子 。', 'Aku mau dua bakpao.'),
   bad('一 个 包子', 'satu bakpao', 'jumlahnya dua, bukan satu; “一个” dipakai untuk mi (satu porsi) yang dipesan Xiao Hong.', '我 要 一 个 面 。', 'Aku mau satu mi.'),
   bad('三 个 包子', 'tiga bakpao', 'jumlahnya dua, bukan tiga.', '三 个 人 都 在 家 。', 'Tiga orang semuanya ada di rumah.'),
   bad('四 个 包子', 'empat bakpao', 'jumlahnya dua, bukan empat.', '我 有 四 个 朋友 。', 'Aku punya empat teman.')],
  EV('Kalimat keempat', '我 要 了 一 个 面 ， 同学 要 了 两 个 包子 和 一 杯 绿茶 。'),
  ('同学 要 了 一 杯 绿茶 。', 'Teman sekelas memesan segelas teh hijau.'),
  ['要 (yào) = mau / memesan; 要了 = sudah memesan. Angka + 个 + benda: 两个包子 = dua bakpao. 包子 (bāo zi) = bakpao.', 'Dua nama berbeda dalam satu kalimat: dengarkan siapa memesan apa (我 = Xiao Hong → 面; 同学 → 包子 dan 绿茶). Angka 2 sebelum 个 dibaca 两 (liǎng).'])
q('面 多少 钱 ？', ['十 二 块', '十 块', '十 八 块', '二 十 块'], 2, 'tersurat: harga mi',
  [bad('十 二 块', 'dua belas yuan', 'dua belas yuan adalah harga teh hijau, bukan mi.', '绿茶 十 二 块 。', 'Teh hijau dua belas yuan.'),
   bad('十 块', 'sepuluh yuan', 'sepuluh yuan adalah harga dua bakpao.', '两 个 包子 十 块 。', 'Dua bakpao sepuluh yuan.'),
   ('Benar. “面十八块” (mi delapan belas yuan).', '这 个 面 十 八 块 。', 'Mi ini delapan belas yuan.'),
   bad('二 十 块', 'dua puluh yuan', 'dua puluh yuan tidak disebut dalam cerita ini.', '我 有 二 十 块 。', 'Aku punya dua puluh yuan.')],
  EV('Kalimat kelima', '面 十 八 块 ， 两 个 包子 十 块 ， 绿茶 十 二 块 。'),
  ('包子 多少 钱 ？', 'Bakpao berapa harganya?'),
  ['块 (kuài) = yuan (lisan). 十八 = 18 (十 + 八), 十二 = 12 (十 + 二), 二十 = 20 (二 + 十): dengarkan letak 十. 多少钱 = berapa harganya.', 'Tiga harga dalam satu kalimat: catat urutan makanannya (面, 包子, 绿茶) lalu cocokkan dengan pertanyaan.'])
q('她们 为什么 等 了 十 分钟 ？', ['她们 没有 钱', '饭馆 里 人 很 多', '同学 来 晚 了', '面 很 贵'], 1, 'tersirat: sebab menunggu',
  [bad('她们 没有 钱', 'mereka tidak punya uang', 'tidak ada petunjuk soal uang; mereka kemudian memesan dan membayar.', '我 没有 钱 。', 'Aku tidak punya uang.'),
   ('Benar (tersirat). Cerita berkata “饭馆里人很多，我们等了十分钟” (di restoran orangnya banyak, kami menunggu sepuluh menit). Hubungan sebab-akibatnya tidak diucapkan dengan “karena”; kamu menyimpulkannya dari urutan kalimat.', '饭馆 里 人 很 多 。', 'Di restoran orangnya banyak.'),
   bad('同学 来 晚 了', 'teman sekelas datang terlambat', 'mereka pergi bersama (我和同学去饭馆); tidak ada yang terlambat.', '同学 来 了 。', 'Teman sekelas sudah datang.'),
   bad('面 很 贵', 'mi mahal', 'harga mi 18 yuan tidak dikaitkan dengan menunggu; menunggu terjadi sebelum memesan.', '这 个 太 贵 了 。', 'Ini terlalu mahal.')],
  EV('Kalimat kedua', '饭馆 里 人 很 多 ， 我们 等 了 十 分钟 。'),
  ('人 很 多 ， 我们 等 了 一 个 小时 。', 'Orangnya banyak, kami menunggu satu jam.'),
  ['等 (děng) = menunggu; 了 sesudah kata kerja = sudah. 十分钟 (shí fēn zhōng) = sepuluh menit. 人很多 = orangnya banyak.', 'Soal tersirat sebab: dua kalimat berurutan tanpa kata “karena”, tetapi yang pertama menjelaskan yang kedua. Tanyakan: apa yang membuat mereka menunggu?'])
q('同学 觉得 这 个 饭馆 怎么样 ？', ['很 好 ， 想 再 来', '不 好 ， 不 想 再 来', '太 贵 了', '人 太 多 了'], 0, 'tersirat: penilaian dari “下个星期再来”',
  [('Benar (tersirat). Teman sekelas berkata “这个饭馆真好，下个星期我们再来！” (restoran ini bagus sekali, minggu depan kita datang lagi!). Ia tidak berkata “aku suka”, tetapi mengajak datang lagi: itu tanda ia puas.', '这 个 饭馆 真 好 ， 我 想 再 来 。', 'Restoran ini bagus sekali, aku ingin datang lagi.'),
   bad('不 好 ， 不 想 再 来', 'tidak bagus, tidak ingin datang lagi', 'ia justru mengajak “再来” (datang lagi).', '我 不 想 再 来 。', 'Aku tidak ingin datang lagi.'),
   bad('太 贵 了', 'terlalu mahal', 'harganya tidak ia keluhkan; ia berkata restorannya bagus.', '这 件 衣服 太 贵 了 。', 'Baju ini terlalu mahal.'),
   bad('人 太 多 了', 'orangnya terlalu ramai', 'memang ramai (cerita kedua), tetapi itu bukan penilaiannya; ia mau datang lagi.', '这里 人 太 多 了 。', 'Di sini orangnya terlalu ramai.')],
  EV('Kalimat terakhir', '同学 说 ： “ 这 个 饭馆 真 好 ， 下 个 星期 我们 再 来 ！ ”'),
  ('我 想 再 去 那 个 饭馆 。', 'Aku ingin pergi lagi ke restoran itu.'),
  ['再 (zài) + kata kerja = melakukan lagi: 再来 = datang lagi. 真 (zhēn) = sungguh: 真好 = bagus sekali. 下个星期 = minggu depan.', 'Soal tersirat penilaian: ajakan datang lagi berarti puas. Orang tidak mengajak kembali ke tempat yang tidak ia sukai.'])

# ===== Cerita 2: Mi sebelum naik kereta
q('王先生 要 去 哪儿 ？', ['北京', '学校', '医院', '上海'], 3, 'tersurat: tujuan',
  [bad('北京', 'Beijing', 'tujuannya Shanghai, bukan Beijing.', '我 在 北京 工作 。', 'Aku bekerja di Beijing.'),
   bad('学校', 'sekolah', 'sekolah tidak disebut.', '我 去 学校 。', 'Aku pergi ke sekolah.'),
   bad('医院', 'rumah sakit', 'rumah sakit tidak disebut.', '他 在 医院 工作 。', 'Dia bekerja di rumah sakit.'),
   ('Benar. “我要坐火车去上海” (aku akan naik kereta ke Shanghai).', '明天 我 去 上海 。', 'Besok aku pergi ke Shanghai.')],
  EV('Kalimat pertama', '我 是 王先生 ， 我 要 坐 火车 去 上海 。'),
  ('我 想 坐 火车 去 北京 。', 'Aku ingin naik kereta ke Beijing.'),
  ['坐 (zuò) + kendaraan = naik: 坐火车. 去 (qù) + tempat = pergi ke: 去上海. 要 sebelum kata kerja = akan / mau.', 'Soal tersurat tempat: kata sesudah 去 adalah tujuan. Bedakan 上海 (Shànghǎi) dan 北京 (Běijīng) dari bunyi awalnya sh- dan b-.'])
q('火车 几 点 开 ？', ['十 一 点 半', '十 二 点 半', '十 二 点', '一 点'], 1, 'tersurat: jam kereta',
  [bad('十 一 点 半', 'pukul setengah dua belas', 'jamnya 十二点半 (setengah satu), bukan 十一点半.', '我 十 一 点 半 吃 午饭 。', 'Aku makan siang pukul setengah dua belas.'),
   ('Benar. “火车十二点半开” (kereta berangkat pukul dua belas tiga puluh).', '火车 一 点 开 。', 'Kereta berangkat pukul satu.'),
   bad('十 二 点', 'pukul dua belas', 'pukul dua belas adalah waktu sekarang (现在十二点), bukan jam kereta.', '现在 十 二 点 。', 'Sekarang pukul dua belas.'),
   bad('一 点', 'pukul satu', 'kereta berangkat pukul 12.30, bukan 13.00.', '一 点 我 在 家 。', 'Pukul satu aku di rumah.')],
  EV('Kalimat kedua', '火车 十 二 点 半 开 ， 现在 十 二 点 。'),
  ('现在 几 点 ？', 'Sekarang pukul berapa?'),
  ['半 (bàn) = setengah: 十二点半 = pukul 12.30. 开 (kāi) di sini = berangkat / berjalan (kereta). 现在 (xiàn zài) = sekarang.', 'Dua jam dalam satu kalimat: 开 menandai jam kereta, 现在 menandai jam sekarang. Jangan tertukar.'])
q('面 多少 钱 ？', ['二 十 块', '五 块', '十 五 块', '十 块'], 2, 'tersurat: harga mi',
  [bad('二 十 块', 'dua puluh yuan', 'dua puluh yuan adalah uang yang ia berikan, bukan harga mi.', '我 给 了 她 二 十 块 。', 'Aku memberinya dua puluh yuan.'),
   bad('五 块', 'lima yuan', 'lima yuan adalah kembaliannya.', '她 给 我 五 块 。', 'Dia memberiku lima yuan.'),
   ('Benar. “面十五块” (mi lima belas yuan).', '这 个 面 十 五 块 。', 'Mi ini lima belas yuan.'),
   bad('十 块', 'sepuluh yuan', 'sepuluh yuan tidak disebut dalam cerita ini.', '包子 十 块 。', 'Bakpao sepuluh yuan.')],
  EV('Kalimat kelima', '她 说 ： “ 好 ， 您 请 坐 ， 面 十 五 块 。 ”'),
  ('她 给 了 我 十 块 。', 'Dia memberiku sepuluh yuan.'),
  ['十五 (shí wǔ) = 15; 二十 (èr shí) = 20. 给 (gěi) = memberi. Tiga jumlah uang muncul (15, 20, 5): tangkap yang diucapkan bersama 面.', 'Cerita menyebut tiga angka uang: harga (15), uang yang diberikan (20), kembalian (5). Soal bertanya harga, jadi cari angka sesudah kata 面.'])
q('王先生 为什么 请 她 早 一点儿 做 面 ？', ['他 不 喜欢 面', '他 想 吃 包子', '他 没有 钱', '他 要 坐 火车 ， 时间 不 多'], 3, 'tersirat: alasan dari jam kereta',
  [bad('他 不 喜欢 面', 'ia tidak suka mi', 'ia sendiri yang memesan mi; tidak ada kalimat tidak suka.', '我 不 喜欢 吃 面 。', 'Aku tidak suka makan mi.'),
   bad('他 想 吃 包子', 'ia ingin makan bakpao', 'ia memesan mi, bukan bakpao.', '我 想 吃 包子 。', 'Aku ingin makan bakpao.'),
   bad('他 没有 钱', 'ia tidak punya uang', 'ia membayar dua puluh yuan dan menerima kembalian; ia punya uang.', '我 没有 钱 。', 'Aku tidak punya uang.'),
   ('Benar (tersirat). Kereta berangkat pukul 12.30 dan sekarang pukul 12.00 (hanya tiga puluh menit), jadi ia meminta mi dibuat lebih awal. Ia tidak berkata “aku buru-buru”; kamu menyimpulkannya dari jam.', '我 的 时间 不 多 。', 'Waktuku tidak banyak.')],
  EV('Kalimat kedua dan keempat', '火车 十 二 点 半 开 ， 现在 十 二 点 ， 请 早 一点儿 做 。'),
  ('请 早 一点儿 来 。', 'Tolong datang sedikit lebih awal.'),
  ['早 (zǎo) = awal / pagi; 早一点儿 = sedikit lebih awal. 请 + kata kerja = tolong …; 做 (zuò) = membuat.', 'Soal tersirat alasan: hitung selisih waktu (12.00 ke 12.30). Waktu sedikit membuat orang meminta pelayanan lebih cepat.'])
q('那 位 女士 是 什么 人 ？', ['王先生 的 妈妈', '饭馆 里 工作 的 人', '医生', '王先生 的 同学'], 1, 'tersirat: peran dari tindakannya',
  [bad('王先生 的 妈妈', 'ibu Tuan Wang', 'ia menyebut “您” dan memakai bahasa sopan kepada orang yang tidak ia kenal; tidak ada petunjuk keluarga.', '这 是 我 妈妈 。', 'Ini ibuku.'),
   ('Benar (tersirat). Ia menerima pesanan (“您请坐”), menyebut harga mi (“面十五块”), dan memberi kembalian. Pekerjaannya tidak disebut; kamu menyimpulkan ia bekerja di restoran dari tindakannya.', '她 在 饭馆 工作 。', 'Dia bekerja di restoran.'),
   bad('医生', 'dokter', 'tidak ada petunjuk rumah sakit atau sakit; semuanya tentang memesan mi.', '她 是 医生 ， 在 医院 工作 。', 'Dia dokter, bekerja di rumah sakit.'),
   bad('王先生 的 同学', 'teman sekelas Tuan Wang', 'ia disebut 女士 dan memperlakukannya sebagai pelanggan; tidak ada petunjuk teman sekelas.', '他 是 我 同学 。', 'Dia teman sekelasku.')],
  EV('Kalimat kelima dan keenam', '她 说 ： “ 好 ， 您 请 坐 ， 面 十 五 块 。 ” 我 给 了 她 二 十 块 ， 她 给 我 五 块 。'),
  ('她 在 饭馆 工作 。', 'Dia bekerja di restoran.'),
  ['女士 (nǚ shì) = ibu / nyonya (sopan). 工作 (gōng zuò) = bekerja. 您 (nín) = Anda (sopan) dipakai kepada orang yang dihormati.', 'Soal tersirat peran: lihat apa yang ia lakukan (menerima pesanan, menyebut harga, memberi kembalian) untuk menebak pekerjaannya.'])

# ===== Cerita 3: Makan malam untuk David
q('小李 请 谁 吃 晚饭 ？', ['大卫', '老师', '小明', '同学'], 0, 'tersurat: tamu',
  [('Benar. “星期六我请朋友大卫去饭馆吃晚饭” (hari Sabtu aku mengajak temanku David makan malam di restoran).', '我 请 大卫 吃 饭 。', 'Aku mengajak David makan.'),
   bad('老师', 'guru', 'guru tidak disebut dalam cerita ini.', '老师 请 我 吃 饭 。', 'Guru mengajakku makan.'),
   bad('小明', 'Xiao Ming', 'Xiao Ming tidak disebut dalam cerita ini.', '小明 是 我 朋友 。', 'Xiao Ming temanku.'),
   bad('同学', 'teman sekelas', 'yang diajak adalah 朋友 大卫 (temannya David), bukan teman sekelas.', '我 和 同学 一起 吃 饭 。', 'Aku makan bersama teman sekelas.')],
  EV('Kalimat pertama', '我 叫 小李 ， 星期六 我 请 朋友 大卫 去 饭馆 吃 晚饭 。'),
  ('明天 我 请 你 吃 饭 。', 'Besok aku mengajakmu makan.'),
  ['请 (qǐng) + orang + kata kerja = mengajak / mengundang seseorang melakukan sesuatu: 请朋友吃饭. 晚饭 (wǎn fàn) = makan malam.', 'Soal tersurat orang: kata sesudah 请 adalah orang yang diajak. Nama David (大卫 Dà wèi) muncul tepat sesudah 朋友.'])
q('大卫 最 喜欢 吃 什么 ？', ['肉', '包子', '面', '鱼'], 3, 'tersurat: makanan kesukaan',
  [bad('肉', 'daging', 'ia justru tidak makan daging (不吃肉).', '我 不 吃 肉 。', 'Aku tidak makan daging.'),
   bad('包子', 'bakpao', 'bakpao ikut dipesan, tetapi yang paling ia suka adalah ikan.', '我们 要 两 个 包子 。', 'Kami pesan dua bakpao.'),
   bad('面', 'mi', 'mi tidak disebut dalam cerita ini (mi muncul di cerita 1 dan 2).', '我 想 吃 面 。', 'Aku ingin makan mi.'),
   ('Benar. “他最喜欢吃鱼” (dia paling suka makan ikan).', '我 最 喜欢 吃 鱼 。', 'Aku paling suka makan ikan.')],
  EV('Kalimat kedua', '大卫 不 吃 肉 ， 他 最 喜欢 吃 鱼 。'),
  ('他 最 喜欢 喝 奶茶 。', 'Dia paling suka minum teh susu.'),
  ['最 (zuì) = paling: 最喜欢 = paling suka (kata baru HSK 2). 肉 (ròu) = daging, 鱼 (yú) = ikan; 不吃肉 = tidak makan daging.', 'Dua makanan muncul berdekatan (肉 dan 鱼): yang ditanyakan adalah yang sesudah 最喜欢. Bedakan 肉 ròu (nada 4) dan 鱼 yú (nada 2).'])
q('饭馆 里 没有 什么 ？', ['绿茶', '奶茶', '咖啡', '水'], 2, 'tersurat: minuman yang tidak ada',
  [bad('绿茶', 'teh hijau', 'teh hijau justru yang akhirnya mereka minum.', '我 喝 绿茶 。', 'Aku minum teh hijau.'),
   bad('奶茶', 'teh susu', 'teh susu tidak disebut dalam cerita ini.', '她 爱 喝 奶茶 。', 'Dia gemar minum teh susu.'),
   ('Benar. “他想喝咖啡，这里没有咖啡” (dia ingin minum kopi, di sini tidak ada kopi).', '我 想 喝 咖啡 。', 'Aku ingin minum kopi.'),
   bad('水', 'air', 'air tidak disebut dalam cerita ini.', '你 想 喝 水 吗 ？', 'Kamu ingin minum air?')],
  EV('Kalimat kelima', '他 想 喝 咖啡 ， 这里 没有 咖啡 ， 我们 就 喝 了 绿茶 。'),
  ('这里 没有 水 。', 'Di sini tidak ada air.'),
  ['没有 (méi yǒu) = tidak ada. 咖啡 (kā fēi) = kopi (kata baru HSK 2). 就 (jiù) di sini = “kalau begitu / jadi”: 我们就喝了绿茶.', 'Soal tersurat: ada dua minuman (kopi, teh hijau). Cari yang diikuti 没有.'])
q('小李 为什么 请 大卫 吃 饭 ？', ['小李 想 吃 鱼', '星期六 是 大卫 的 生日', '小李 没有 朋友', '大卫 没有 钱'], 1, 'tersirat: alasan dari kalimat terakhir',
  [bad('小李 想 吃 鱼', 'karena Xiao Li ingin makan ikan', 'ikan adalah kesukaan David, bukan alasan Xiao Li mengajak.', '我 想 吃 鱼 。', 'Aku ingin makan ikan.'),
   ('Benar (tersirat). Kalimat terakhir berkata “星期六是大卫的生日” (hari Sabtu adalah ulang tahun David), dan hari makan malam itu hari Sabtu. Cerita tidak menulis “karena”; kamu menghubungkannya.', '星期六 是 我 的 生日 。', 'Hari Sabtu adalah ulang tahunku.'),
   bad('小李 没有 朋友', 'karena Xiao Li tidak punya teman', 'ia menyebut David sebagai temannya (朋友大卫); tidak benar bahwa ia tidak punya teman.', '我 有 很 多 朋友 。', 'Aku punya banyak teman.'),
   bad('大卫 没有 钱', 'karena David tidak punya uang', 'tidak ada petunjuk David kekurangan uang; malah ia berjanji membayar minggu depan.', '我 没有 钱 。', 'Aku tidak punya uang.')],
  EV('Kalimat pertama dan terakhir', '星期六 我 请 朋友 大卫 去 饭馆 吃 晚饭 ， 星期六 是 大卫 的 生日 。'),
  ('星期六 是 我 妈妈 的 生日 。', 'Hari Sabtu adalah ulang tahun ibuku.'),
  ['生日 (shēng rì) = ulang tahun (kata baru HSK 2). 星期六 (xīng qī liù) = hari Sabtu. Jika dua kalimat memuat hari yang sama (星期六), keduanya saling berhubungan.', 'Soal tersirat alasan: cari kata waktu yang diulang. Hari Sabtu dipakai dua kali, jadi makan malam itu merayakan ulang tahun.'])
q('下 个 星期 他们 还 会 一起 吃 饭 吗 ？', ['不 会 ， 大卫 要 回 家', '不 会 ， 大卫 不 喜欢 这 个 饭馆', '不 会 ， 小李 没有 钱', '会 ， 大卫 说 下 个 星期 他 给 钱'], 3, 'tersirat: rencana dari “下个星期我给钱”',
  [bad('不 会 ， 大卫 要 回 家', 'tidak, David akan pulang', 'pulang tidak disebut; ia justru berkata minggu depan ia yang membayar.', '我 明天 回 家 。', 'Besok aku pulang.'),
   bad('不 会 ， 大卫 不 喜欢 这 个 饭馆', 'tidak, David tidak suka restoran ini', 'ia berkata ikannya enak sekali.', '这 个 鱼 太 好吃 了 。', 'Ikan ini enak sekali.'),
   bad('不 会 ， 小李 没有 钱', 'tidak, Xiao Li tidak punya uang', 'Xiao Li justru yang membayar kali ini.', '我 给 了 钱 。', 'Aku yang membayar.'),
   ('Benar (tersirat). David berkata “下个星期我给钱” (minggu depan aku yang membayar): ia berencana makan bersama lagi minggu depan. Tidak ada kalimat “kita makan lagi”; kamu menyimpulkannya.', '下 个 星期 我们 再 一起 吃 饭 。', 'Minggu depan kita makan bersama lagi.')],
  EV('Kalimat keenam', '我 给 了 钱 ， 大卫 说 ： “ 谢谢 你 ！ 下 个 星期 我 给 钱 。 ”'),
  ('下 个 星期 我 请 你 。', 'Minggu depan aku yang mengajakmu.'),
  ['下个星期 (xià ge xīng qī) = minggu depan. 给钱 (gěi qián) = membayar. Janji membayar di minggu depan berarti akan ada pertemuan lagi.', 'Soal tersirat rencana: perhatikan kata waktu masa depan (下个星期) dan apa yang dijanjikan.'])

# ===== Dialog 1: Di pintu restoran
q('王女士 一起 来 吃 饭 的 有 几 位 ？', ['两 位', '四 位', '三 位', '五 位'], 2, 'tersurat: jumlah tamu',
  [bad('两 位', 'dua orang', 'yang dua adalah jumlah anaknya (两个孩子); total termasuk ia sendiri tiga orang.', '我 有 两 个 孩子 。', 'Aku punya dua anak.'),
   bad('四 位', 'empat orang', 'jumlahnya tiga, bukan empat.', '我们 四 位 。', 'Kami berempat.'),
   ('Benar. “三位，我和我的两个孩子” (tiga orang, saya dan dua anak saya).', '我们 三 位 。', 'Kami bertiga.'),
   bad('五 位', 'lima orang', 'jumlahnya tiga, bukan lima.', '我们 五 位 。', 'Kami berlima.')],
  EV('Jawaban Bu Wang', '三 位 ， 我 和 我 的 两 个 孩子 。'),
  ('请问 ， 几 位 ？', 'Permisi, berapa orang?'),
  ['位 (wèi) = penggolong sopan untuk orang: 几位？ = berapa orang? 三位 = tiga orang (kata baru HSK 2). 两个孩子 = dua anak.', 'Soal tersurat: jawaban atas 几位 langsung diucapkan (三位). Angka “两” pada 两个孩子 adalah anak, bukan total tamu.'])

# ===== Dialog 2: Mencari toilet
q('小红 要 去 哪儿 ？', ['回 家', '去 洗手间', '去 医院', '去 吃 面'], 1, 'tersirat: tujuan dari pertanyaan',
  [bad('回 家', 'pulang', 'ia hanya meminta teh untuk temannya; tidak ada rencana pulang.', '我们 回 家 吧 。', 'Ayo kita pulang.'),
   ('Benar (tersirat). Ia bertanya “洗手间在哪里？”, dijawab “在那里”, lalu ia berterima kasih dan pelayan berkata “您去吧” (silakan pergi). Ia tidak berkata “aku mau ke toilet”; kamu menyimpulkannya.', '我 去 洗手间 。', 'Aku pergi ke toilet.'),
   bad('去 医院', 'pergi ke rumah sakit', 'tidak ada petunjuk sakit.', '他 去 医院 看 医生 。', 'Dia pergi ke rumah sakit menemui dokter.'),
   bad('去 吃 面', 'pergi makan mi', 'mi tidak disebut; ia hanya memesan teh untuk temannya.', '我们 去 吃 面 吧 。', 'Ayo kita makan mi.')],
  EV('Kalimat pertama dan terakhir', '不好意思 ， 请问 洗手间 在 哪里 ？ 好 ， 您 去 吧 。'),
  ('请问 ， 洗手间 在 哪里 ？', 'Permisi, toilet ada di mana?'),
  ['洗手间 (xǐ shǒu jiān) = toilet (kata baru HSK 2). 不好意思 (bù hǎo yì si) = permisi, dipakai untuk menyapa. 吧 di akhir kalimat = “silakan / saja”.', 'Soal tersirat: orang yang bertanya lokasi biasanya akan pergi ke sana. Jawaban “您去吧” menegaskan.'])

# ===== Dialog 3: Memesan minuman di kafe
q('大卫 要 喝 什么 ？', ['奶茶', '咖啡', '水', '绿茶'], 0, 'tersurat: minuman pilihan',
  [('Benar. “我喝奶茶吧” (aku minum teh susu saja).', '我 喝 奶茶 吧 。', 'Aku minum teh susu saja.'),
   bad('咖啡', 'kopi', 'ia berkata malam hari tidak minum kopi (不喝咖啡).', '我 不 喝 咖啡 。', 'Aku tidak minum kopi.'),
   bad('水', 'air', 'air tidak disebut dalam dialog ini.', '请 给 我 一 杯 水 。', 'Tolong beri aku segelas air.'),
   bad('绿茶', 'teh hijau', 'teh hijau tidak disebut dalam dialog ini.', '爸爸 喜欢 喝 绿茶 。', 'Ayah suka minum teh hijau.')],
  EV('Jawaban David', '我 晚上 不 喝 咖啡 ， 我 想 睡觉 。 我 喝 奶茶 吧 。'),
  ('你 喝 不 喝 奶茶 ？', 'Kamu minum teh susu atau tidak?'),
  ['喝不喝 (hē bu hē) = pertanyaan pilihan “minum atau tidak”, jawabannya 喝 atau 不喝. 奶茶 (nǎi chá) = teh susu (kata baru HSK 2). 吧 = “saja”.', 'Soal tersurat: David menolak kopi lalu menyebut pilihannya. Ambil minuman sesudah 我喝.'])

# ===== Dialog 4: Bakpao sudah habis
q('小明 会 吃 什么 ？', ['米饭', '包子', '面包', '面'], 3, 'tersirat: keputusan dari “那我就吃面吧”',
  [bad('米饭', 'nasi', 'nasi disebut sebagai pilihan, tetapi ia memilih mi.', '我 要 米饭 。', 'Aku mau nasi.'),
   bad('包子', 'bakpao', 'bakpao sudah habis (包子没有了).', '包子 没有 了 。', 'Bakpaonya sudah habis.'),
   bad('面包', 'roti', 'roti tidak disebut dalam dialog ini; 面包 (roti) berbeda dari 面 (mi).', '早上 我 吃 面包 。', 'Pagi hari aku makan roti.'),
   ('Benar (tersirat). Bakpao habis, ada mi dan nasi, lalu ia berkata “那我就吃面吧” (kalau begitu aku makan mi saja). Keputusannya terdengar dari 就…吧, bukan dari kalimat “aku pilih mi”.', '没有 包子 ， 我 就 吃 面 吧 。', 'Tidak ada bakpao, aku makan mi saja.')],
  EV('Kalimat terakhir', '那 我 就 吃 面 吧 。'),
  ('没有 米饭 ， 我 就 吃 面 吧 。', 'Tidak ada nasi, aku makan mi saja.'),
  ['就 (jiù) = “kalau begitu / saja” memberi keputusan sesudah pilihan pertama gagal (kata baru HSK 2). 没有了 (méi yǒu le) = sudah habis / tidak ada lagi.', 'Soal tersirat keputusan: ikuti urutan (rencana awal → penolakan → pilihan baru). Pilihan akhir ada di kalimat 那我就…吧.'])

# ===== Dialog 5: Ajakan makan siang
q('小李 中午 为什么 不 去 饭馆 ？', ['她 没有 钱', '她 早上 吃 了 很 多 ， 不 想 吃', '她 不 喜欢 小王', '她 要 去 医院'], 1, 'tersirat: alasan dari “早上吃了很多包子”',
  [bad('她 没有 钱', 'ia tidak punya uang', 'tidak ada petunjuk soal uang.', '我 没有 钱 。', 'Aku tidak punya uang.'),
   ('Benar (tersirat). Ia berkata “对不起，我今天早上吃了很多包子” (maaf, pagi ini aku makan banyak bakpao). Ia tidak berkata “aku tidak lapar”; kamu menyimpulkan bahwa ia masih kenyang.', '我 早上 吃 了 很 多 。', 'Pagi ini aku makan banyak.'),
   bad('她 不 喜欢 小王', 'ia tidak suka Xiao Wang', 'ia menolak dengan “对不起” dan mereka tetap berjanji makan malam bersama (晚上见).', '我 喜欢 小王 。', 'Aku suka Xiao Wang.'),
   bad('她 要 去 医院', 'ia harus ke rumah sakit', 'rumah sakit tidak disebut.', '他 去 医院 看病 。', 'Dia pergi ke rumah sakit berobat.')],
  EV('Jawaban Xiao Li', '对不起 ， 我 今天 早上 吃 了 很 多 包子 。'),
  ('我 早上 吃 了 面包 。', 'Pagi ini aku makan roti.'),
  ['对不起 (duì bu qǐ) = maaf, dipakai untuk menolak dengan sopan. 吃了很多 = sudah makan banyak. 没关系 = tidak apa-apa, balasan yang menerima penolakan.', 'Soal tersirat alasan: penolakan sopan biasanya diikuti alasan. Dengarkan alasan sesudah 对不起, dan balasan 没关系 / 那…吧 yang menunjukkan hubungan tetap baik.'])

assert len(Q) == 20, len(Q)
GROUPS = [('s1', Q[0:5]), ('s2', Q[5:10]), ('s3', Q[10:15])] + [('d%d' % (i + 1), [Q[15 + i]]) for i in range(5)]
