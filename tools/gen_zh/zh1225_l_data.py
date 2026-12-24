"""Data Listening-41 (Mandarin HSK 1, Jumat 25 Des 2026): tema Jalan-jalan: Tiket, Hotel, dan Oleh-oleh. 3 cerita x 5 soal + 5 dialog singkat x 1 soal = 20 soal."""
from zh1225_l_lex import *

# ---------- CERITA ----------  (id, judul, kode penutur, deskripsi, [(kalimat dsl, terjemahan)])
STORIES = [
 ('s1', 'Berangkat ke bandara', 'm', 'Xiao Hong bercerita tentang persiapan terbang bersama keluarganya untuk berwisata ke Beijing.', [
  ('我 叫 小红 ， 明天 我 和 家人 坐 飞机 去 北京 旅游 。', 'Aku bernama Xiao Hong, besok aku dan keluargaku naik pesawat ke Beijing untuk berwisata.'),
  ('我们 昨天 在 手机 上 买 了 机票 。', 'Kemarin kami membeli tiket pesawat di ponsel.'),
  ('机票 不 贵 ， 一 个 人 八 百 块 。', 'Tiketnya tidak mahal, satu orang delapan ratus yuan.'),
  ('机场 离 我 家 很 远 ， 我们 不 能 走路 去 。', 'Bandara jauh dari rumahku, kami tidak bisa berjalan kaki ke sana.'),
  ('我们 从 家 坐 地铁 去 机场 ， 要 一 个 半 小时 。', 'Kami naik kereta bawah tanah dari rumah ke bandara, perlu satu setengah jam.'),
  ('爸爸 说 ： “ 我们 早 一点儿 去 ， 不要 太 晚 。 ”', 'Ayah berkata: “Kita berangkat lebih awal sedikit, jangan terlalu terlambat.”'),
  ('今天 晚上 我 很 高兴 ， 不 想 睡觉 。', 'Malam ini aku sangat senang, tidak ingin tidur.'),
 ]),
 ('s2', 'Tiga hari di hotel', 'l', 'Tuan Li bercerita tentang tiga hari menginap di sebuah hotel di Shanghai.', [
  ('我 是 李先生 ， 我 在 上海 的 酒店 住 了 三 天 。', 'Aku Tuan Li, aku menginap tiga hari di sebuah hotel di Shanghai.'),
  ('这 个 酒店 不 大 ， 房间 很 好看 ， 一 天 三 百 块 。', 'Hotel ini tidak besar, kamarnya bagus, satu hari tiga ratus yuan.'),
  ('酒店 离 地铁 不 远 ， 走路 十 分钟 。', 'Hotelnya tidak jauh dari kereta bawah tanah, berjalan kaki sepuluh menit.'),
  ('酒店 那边 有 一 个 商店 ， 卖 很 多 水果 ， 苹果 很 便宜 。', 'Di sebelah sana hotel ada sebuah toko yang menjual banyak buah, apelnya murah sekali.'),
  ('昨天 晚上 我 在 房间 看 电视 ， 今天 早上 起床 很 晚 。', 'Tadi malam aku menonton TV di kamar, pagi ini aku bangun sangat terlambat.'),
  ('我 给 妈妈 打电话 ， 说 ： “ 这里 很 好 ， 你们 都 来 吧 ！ ”', 'Aku menelepon ibu, berkata: “Di sini bagus sekali, kalian semua datanglah!”'),
  ('明天 我 要 回 家 了 ， 我 还 想 再 来 。', 'Besok aku akan pulang, aku masih ingin datang lagi.'),
 ]),
 ('s3', 'Oleh-oleh untuk keluarga', 'm', 'Xiao Li bercerita tentang belanja oleh-oleh untuk keluarga di sebuah toko saat berwisata di Beijing.', [
  ('我 叫 小李 ， 我 在 北京 旅游 ， 今天 去 商店 买 东西 。', 'Aku bernama Xiao Li, aku berwisata di Beijing, hari ini pergi ke toko untuk membeli barang.'),
  ('我 想 给 家人 买 一些 东西 。', 'Aku ingin membelikan beberapa barang untuk keluargaku.'),
  ('爸爸 喜欢 茶 ， 我 给 他 买 了 茶 。', 'Ayah suka teh, aku membelikannya teh.'),
  ('妹妹 喜欢 看 书 ， 我 给 她 买 了 一 本 书 。', 'Adik perempuanku suka membaca buku, aku membelikannya sebuah buku.'),
  ('妈妈 喜欢 衣服 ， 有 一 件 衣服 很 漂亮 ， 三 百 块 ， 不 便宜 ， 我 没有 买 。', 'Ibu suka baju, ada sebuah baju yang sangat cantik, tiga ratus yuan, tidak murah, aku tidak membelinya.'),
  ('商店 里 卖 水果 ， 水果 很 便宜 ， 我 买 了 很 多 苹果 。', 'Toko itu juga menjual buah, buahnya murah sekali, aku membeli banyak apel.'),
  ('我 只 有 两 块 钱 了 ， 不 能 坐 地铁 ， 要 走路 回 酒店 。', 'Aku hanya punya dua yuan lagi, tidak bisa naik kereta bawah tanah, harus berjalan kaki kembali ke hotel.'),
  ('我 想 家人 看见 东西 ， 会 很 高兴 。', 'Kupikir keluargaku akan sangat senang melihat barang-barang itu.'),
 ]),
]

# ---------- DIALOG ----------  m = wanita (sid 3), l = pria (sid 60)
DIALOGS = [
 ('d1', 'Harga tiket pesawat', 'David bertanya harga tiket pesawat ke Beijing kepada petugas.', [
  ('l', '大卫', '你好 ， 请问 去 北京 的 机票 多少 钱 ？', 'Halo, permisi, tiket pesawat ke Beijing berapa harganya?'),
  ('m', '小李', '今天 的 机票 八 百 块 ， 明天 的 五 百 块 。', 'Tiket hari ini delapan ratus yuan, tiket besok lima ratus yuan.'),
  ('l', '大卫', '那 我 买 明天 的 吧 。', 'Kalau begitu aku beli yang besok saja.'),
 ]),
 ('d2', 'Toko yang jauh', 'Xiao Hong bertanya tentang jarak sebuah toko.', [
  ('m', '小红', '请问 ， 那个 商店 离 这里 远 吗 ？', 'Permisi, apakah toko itu jauh dari sini?'),
  ('l', '小王', '很 远 ， 要 坐 一 个 半 小时 的 地铁 。', 'Jauh sekali, harus naik kereta bawah tanah satu setengah jam.'),
  ('m', '小红', '那 我 明天 再 去 吧 。', 'Kalau begitu aku pergi besok saja.'),
 ]),
 ('d3', 'Mencari kereta bawah tanah', 'David bertanya di mana kereta bawah tanah.', [
  ('l', '大卫', '不好意思 ， 请问 地铁 在 哪儿 ？', 'Permisi, kereta bawah tanah ada di mana?'),
  ('m', '小李', '从 这里 走路 ， 五 分钟 就 到 。', 'Dari sini berjalan kaki, lima menit sudah sampai.'),
  ('l', '大卫', '谢谢 ！', 'Terima kasih!'),
 ]),
 ('d4', 'Menawar apel', 'Bu Wang bertanya harga apel di sebuah kios buah.', [
  ('l', '小明', '苹果 五 块 两 个 ， 您 要 几 个 ？', 'Apel lima yuan dua buah, Anda mau berapa?'),
  ('m', '王女士', '那边 的 商店 卖 三 块 两 个 。', 'Toko di sana menjual tiga yuan dua buah.'),
  ('l', '小明', '对不起 ， 我们 这里 不 能 再 便宜 了 。', 'Maaf, di sini kami tidak bisa lebih murah lagi.'),
  ('m', '王女士', '好 ， 谢谢 ， 再见 。', 'Baik, terima kasih, sampai jumpa.'),
 ]),
 ('d5', 'Besok hujan', 'Xiao Hong dan Xiao Ming membicarakan rencana wisata besok.', [
  ('m', '小红', '明天 下雨 ， 我们 还 去 旅游 吗 ？', 'Besok hujan, apakah kita tetap berwisata?'),
  ('l', '小明', '下雨 的 时候 ， 人 很 少 ， 也 不 热 。', 'Kalau hujan, orangnya sedikit dan juga tidak panas.'),
  ('m', '小红', '太 好 了 ！ 那 明天 见 。', 'Bagus sekali! Kalau begitu sampai besok.'),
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


# ===== Cerita 1: Berangkat ke bandara
q('他们 在 哪儿 买 了 机票 ？', ['在 机场', '在 手机 上', '在 商店', '在 学校'], 1, 'tersurat: tempat membeli tiket',
  [bad('在 机场', 'di bandara', 'bandara adalah tempat berangkat, bukan tempat membeli tiket dalam cerita ini.', '我们 明天 在 机场 。', 'Besok kami ada di bandara.'),
   ('Benar. “我们昨天在手机上买了机票” (kemarin kami membeli tiket pesawat di ponsel).', '我 在 手机 上 买 东西 。', 'Aku membeli barang di ponsel.'),
   bad('在 商店', 'di toko', 'toko tidak disebut untuk tiket; tiket dibeli lewat ponsel.', '我 在 商店 买 水果 。', 'Aku membeli buah di toko.'),
   bad('在 学校', 'di sekolah', 'sekolah tidak disebut dalam cerita ini.', '我 的 朋友 在 学校 。', 'Temanku ada di sekolah.')],
  EV('Kalimat kedua', '我们 昨天 在 手机 上 买 了 机票 。'),
  ('我 想 在 手机 上 买 机票 。', 'Aku ingin membeli tiket pesawat di ponsel.'),
  ['在 (zài) + tempat + kata kerja = melakukan sesuatu di tempat itu: 在手机上买 = membeli di ponsel. 了 sesudah kata kerja menandai perbuatan sudah selesai: 买了 = sudah membeli. 机票 (jī piào) = tiket pesawat (kata baru HSK 2).',
   'Soal tersurat tempat: dengarkan kata sesudah 在. “手机上” terdengar seperti dua kata pendek; jangan tertukar dengan 商店 atau 机场.'])
q('一 个 人 的 机票 多少 钱 ？', ['八 十 块', '三 百 块', '八 百 块', '一 千 块'], 2, 'tersurat: harga tiket',
  [bad('八 十 块', 'delapan puluh yuan', 'delapan puluh (八十) terdengar mirip delapan ratus (八百), tetapi tidak ada kata 百 di kalimat itu.', '这 本 书 八 十 块 。', 'Buku ini delapan puluh yuan.'),
   bad('三 百 块', 'tiga ratus yuan', 'angka yang disebut bukan tiga ratus, melainkan delapan ratus.', '一 件 衣服 三 百 块 。', 'Satu baju tiga ratus yuan.'),
   ('Benar. “机票不贵，一个人八百块” (tiketnya tidak mahal, satu orang delapan ratus yuan).', '我 的 手机 八 百 块 。', 'Ponselku delapan ratus yuan.'),
   bad('一 千 块', 'seribu yuan', 'seribu yuan lebih mahal daripada yang disebut; harga yang disebut delapan ratus.', '一 千 块 太 贵 了 。', 'Seribu yuan terlalu mahal.')],
  EV('Kalimat ketiga', '机票 不 贵 ， 一 个 人 八 百 块 。'),
  ('这 个 手机 两 千 块 。', 'Ponsel ini dua ribu yuan.'),
  ['Angka ratusan: 八百 (bā bǎi) = 800, 三百 (sān bǎi) = 300, 一千 (yì qiān) = 1000. Bedakan 八十 (bā shí, 80) dari 八百 (bā bǎi, 800): bunyi akhirnya shí lawan bǎi.',
   'Kata 不贵 (tidak mahal) hanya memberi nuansa; harga yang ditanyakan tetap angka yang disebut langsung (八百块). 贵 (guì) = mahal.'])
q('他们 怎么 去 机场 ？', ['走路', '坐 地铁', '坐 出租车', '开车'], 1, 'tersurat: cara ke bandara',
  [bad('走路', 'berjalan kaki', 'justru disebut tidak bisa berjalan kaki karena bandara jauh dari rumah (不能走路去).', '我 走路 去 学校 。', 'Aku berjalan kaki ke sekolah.'),
   ('Benar. “我们从家坐地铁去机场” (kami naik kereta bawah tanah dari rumah ke bandara).', '我 坐 地铁 去 商店 。', 'Aku naik kereta bawah tanah ke toko.'),
   bad('坐 出租车', 'naik taksi', 'taksi tidak disebut; mereka naik kereta bawah tanah.', '爸爸 坐 出租车 去 公司 。', 'Ayah naik taksi ke kantor.'),
   bad('开车', 'mengemudi', 'tidak ada yang mengemudi; mereka naik kendaraan umum.', '爸爸 会 开车 。', 'Ayah bisa mengemudi.')],
  EV('Kalimat kelima', '我们 从 家 坐 地铁 去 机场 ， 要 一 个 半 小时 。'),
  ('我们 从 家 坐 地铁 去 学校 。', 'Kami naik kereta bawah tanah dari rumah ke sekolah.'),
  ['从 (cóng) + tempat awal = dari: 从家 = dari rumah (kata baru HSK 2). 坐 (zuò) + kendaraan = naik: 坐地铁 (dì tiě, kata baru HSK 2). 一个半小时 = satu setengah jam.',
   'Kalimat sebelumnya menutup pilihan berjalan kaki (不能走路去); jawaban sebenarnya ada di kalimat sesudahnya. Dengarkan kata sesudah 坐.'])
q('爸爸 为什么 说 “ 早 一点儿 去 ” ？', ['他 不 想 晚 到 机场', '他 想 在 机场 吃 饭', '他 想 买 很 多 东西', '他 不 喜欢 地铁'], 0, 'tersirat: alasan berangkat awal',
  [('Benar (tersirat). Ayah berkata “早一点儿去，不要太晚” (berangkat lebih awal sedikit, jangan terlalu terlambat). Alasannya tidak diucapkan dengan “karena”, tetapi 不要太晚 menunjukkan ia tidak ingin terlambat tiba.', '明天 早 一点儿 起床 ， 不要 太 晚 。', 'Besok bangun lebih awal sedikit, jangan terlalu terlambat.'),
   bad('他 想 在 机场 吃 饭', 'ia ingin makan di bandara', 'makan tidak disebut sama sekali dalam cerita ini.', '我们 在 家 吃 饭 。', 'Kami makan di rumah.'),
   bad('他 想 买 很 多 东西', 'ia ingin membeli banyak barang', 'membeli barang tidak disebut oleh ayah.', '我 想 买 很 多 东西 。', 'Aku ingin membeli banyak barang.'),
   bad('他 不 喜欢 地铁', 'ia tidak suka kereta bawah tanah', 'tidak ada kalimat yang menunjukkan itu; mereka memang naik kereta bawah tanah.', '我 喜欢 坐 地铁 。', 'Aku suka naik kereta bawah tanah.')],
  EV('Kalimat keenam', '爸爸 说 ： “ 我们 早 一点儿 去 ， 不要 太 晚 。 ”'),
  ('不要 太 晚 ， 我们 早 一点儿 去 。', 'Jangan terlalu terlambat, kita berangkat lebih awal sedikit.'),
  ['不要 (bú yào) + sifat/kata kerja = jangan: 不要太晚 = jangan terlalu terlambat. 早一点儿 = sedikit lebih awal. Perintah seperti ini biasanya diberikan supaya tidak terlambat.',
   'Soal tersirat alasan: tanyakan “apa yang ingin dihindari pembicara?” Di sini yang dihindari adalah 晚 (terlambat), jadi tujuan akhirnya tiba tepat waktu.'])
q('小红 今天 晚上 为什么 不 想 睡觉 ？', ['她 生病 了', '她 不 高兴', '她 很 高兴 ， 明天 要 去 旅游', '她 要 工作'], 2, 'tersirat: sebab sulit tidur',
  [bad('她 生病 了', 'dia sakit', 'tidak ada petunjuk sakit; ia justru berkata sangat senang.', '她 今天 生病 了 。', 'Hari ini dia sakit.'),
   bad('她 不 高兴', 'dia tidak senang', 'ia berkata 很高兴 (sangat senang).', '我 不 高兴 。', 'Aku tidak senang.'),
   ('Benar (tersirat). Ia berkata 今天晚上我很高兴，不想睡觉 (malam ini aku sangat senang, tidak ingin tidur), dan kalimat pertama menyebut besok ia terbang untuk berwisata. Penyebabnya tidak diucapkan; kamu menyimpulkannya.', '明天 去 旅游 ， 我 不 想 睡觉 。', 'Besok berwisata, aku tidak ingin tidur.'),
   bad('她 要 工作', 'dia harus bekerja', 'bekerja tidak disebut; ia sedang menantikan perjalanan.', '我 今天 晚上 要 工作 。', 'Malam ini aku harus bekerja.')],
  EV('Kalimat terakhir', '今天 晚上 我 很 高兴 ， 不 想 睡觉 。'),
  ('明天 去 旅游 ， 我 很 高兴 。', 'Besok berwisata, aku sangat senang.'),
  ['想 + kata kerja = ingin; 不想睡觉 = tidak ingin tidur. Orang yang sangat senang atau bersemangat sering sulit tidur; hubungkan dengan kalimat pertama (明天 … 去北京旅游).',
   'Soal tersirat sebab: gabungkan dua informasi dari cerita (perasaan senang + rencana besok) walaupun tidak ada kata “karena”.'])

# ===== Cerita 2: Tiga hari di hotel
q('李先生 在 酒店 住 了 几 天 ？', ['两 天', '三 天', '五 天', '十 天'], 1, 'tersurat: lama menginap',
  [bad('两 天', 'dua hari', 'dua bukan lama menginapnya; ia menginap tiga hari.', '我 在 北京 住 两 天 。', 'Aku menginap dua hari di Beijing.'),
   ('Benar. “我在上海的酒店住了三天” (aku menginap tiga hari di hotel di Shanghai).', '朋友 在 我 家 住 了 三 天 。', 'Temanku menginap tiga hari di rumahku.'),
   bad('五 天', 'lima hari', 'lamanya tiga hari, bukan lima.', '我 想 在 北京 住 五 天 。', 'Aku ingin tinggal lima hari di Beijing.'),
   bad('十 天', 'sepuluh hari', 'lamanya tiga hari, bukan sepuluh.', '他 在 上海 住 了 十 天 。', 'Dia menginap sepuluh hari di Shanghai.')],
  EV('Kalimat pertama', '我 是 李先生 ， 我 在 上海 的 酒店 住 了 三 天 。'),
  ('我 想 在 酒店 住 两 天 。', 'Aku ingin menginap dua hari di hotel.'),
  ['住 (zhù) = menginap / tinggal; 住了三天 = sudah menginap tiga hari (了 menandai selesai). 酒店 (jiǔ diàn) = hotel (kata baru HSK 2). Angka + 天 = jumlah hari: 三天.',
   'Soal tersurat jumlah: angka diucapkan langsung. Hati-hati dengan 三 (sān) dan 四 (sì), serta 十 (shí) dan 四 (sì).'])
q('酒店 的 房间 一 天 多少 钱 ？', ['三 百 块', '三 十 块', '八 百 块', '五 百 块'], 0, 'tersurat: harga kamar',
  [('Benar. “房间很好看，一天三百块” (kamarnya bagus, satu hari tiga ratus yuan).', '这 件 衣服 三 百 块 。', 'Baju ini tiga ratus yuan.'),
   bad('三 十 块', 'tiga puluh yuan', 'angka yang disebut tiga ratus (三百), bukan tiga puluh (三十).', '我 有 三 十 块 。', 'Aku punya tiga puluh yuan.'),
   bad('八 百 块', 'delapan ratus yuan', 'delapan ratus bukan harga kamar dalam cerita ini; yang disebut tiga ratus.', '这 个 手机 八 百 块 。', 'Ponsel ini delapan ratus yuan.'),
   bad('五 百 块', 'lima ratus yuan', 'lima ratus tidak disebut; yang disebut tiga ratus.', '我 有 五 百 块 。', 'Aku punya lima ratus yuan.')],
  EV('Kalimat kedua', '这 个 酒店 不 大 ， 房间 很 好看 ， 一 天 三 百 块 。'),
  ('一 天 两 百 块 ， 太 贵 了 。', 'Dua ratus yuan sehari, terlalu mahal.'),
  ['一天 + harga = harga per hari; 多少钱 = berapa uang/harganya. 三百块 = 300 yuan. 好看 (hǎo kàn) = bagus dipandang.',
   'Dalam satu kalimat ada beberapa informasi (不大, 好看, 三百块). Fokus pada pertanyaan: yang ditanyakan adalah harga, jadi cari angkanya.'])
q('酒店 那边 的 商店 卖 什么 ？', ['卖 衣服', '卖 水果', '卖 手机', '卖 书'], 1, 'tersurat: barang yang dijual',
  [bad('卖 衣服', 'pakaian', 'pakaian tidak disebut; toko itu menjual buah.', '这 件 衣服 很 漂亮 。', 'Baju ini cantik sekali.'),
   ('Benar. “酒店那边有一个商店，卖很多水果” (di sana ada sebuah toko yang menjual banyak buah).', '这 个 商店 卖 苹果 。', 'Toko ini menjual apel.'),
   bad('卖 手机', 'ponsel', 'ponsel tidak disebut sebagai barang dagangan toko itu.', '我 的 手机 很 新 。', 'Ponselku baru sekali.'),
   bad('卖 书', 'buku', 'buku tidak disebut.', '我 想 买 一 本 书 。', 'Aku ingin membeli sebuah buku.')],
  EV('Kalimat keempat', '酒店 那边 有 一 个 商店 ， 卖 很 多 水果 ， 苹果 很 便宜 。'),
  ('这 个 商店 卖 很 多 东西 。', 'Toko ini menjual banyak barang.'),
  ['卖 (mài) = menjual; 买 (mǎi) = membeli. Nadanya berbeda (mài turun, mǎi turun-naik rendah), jadi dengarkan baik-baik: 商店卖水果 = toko menjual buah. 水果 (shuǐ guǒ) = buah-buahan.',
   '那边 (nà biān) = di sana. Pola “有 + benda” untuk keberadaan: 那边有一个商店 = di sana ada sebuah toko.'])
q('李先生 今天 早上 为什么 起床 很 晚 ？', ['他 生病 了', '他 昨天 晚上 看 电视 ， 睡 晚 了', '他 要 去 机场', '他 不 喜欢 早上'], 1, 'tersirat: sebab bangun terlambat',
  [bad('他 生病 了', 'dia sakit', 'tidak ada petunjuk sakit dalam cerita.', '他 今天 生病 了 。', 'Hari ini dia sakit.'),
   ('Benar (tersirat). Cerita berkata “昨天晚上我在房间看电视，今天早上起床很晚” (tadi malam aku menonton TV di kamar, pagi ini bangun terlambat). Hubungan sebab-akibatnya tidak diucapkan; kamu menyimpulkan bahwa menonton TV membuatnya tidur larut.', '我 昨天 晚上 睡 晚 了 ， 今天 起床 很 晚 。', 'Tadi malam aku tidur larut, hari ini bangun terlambat.'),
   bad('他 要 去 机场', 'dia akan ke bandara', 'bandara tidak disebut; ia baru akan pulang besok.', '明天 我 去 机场 。', 'Besok aku pergi ke bandara.'),
   bad('他 不 喜欢 早上', 'dia tidak suka pagi hari', 'tidak ada kalimat yang menyatakan itu.', '我 不 喜欢 早上 起床 。', 'Aku tidak suka bangun pagi.')],
  EV('Kalimat kelima', '昨天 晚上 我 在 房间 看 电视 ， 今天 早上 起床 很 晚 。'),
  ('昨天 晚上 我 看 电视 ， 今天 很 忙 。', 'Tadi malam aku menonton TV, hari ini aku sangat sibuk.'),
  ['看电视 (kàn diàn shì) = menonton TV; 起床 (qǐ chuáng) = bangun tidur; 起床很晚 = bangun terlambat. Dua peristiwa berurutan (malam lalu → pagi ini).',
   'Soal tersirat sebab: dua kalimat yang berdampingan sering berhubungan sebab-akibat meski tidak ada kata “karena”. Pilih opsi yang memakai informasi dari cerita, bukan yang menambah hal baru (sakit, bandara).'])
q('李先生 为什么 说 “ 你们 都 来 吧 ” ？', ['他 不 想 回 家', '他 觉得 这里 很 好 ， 想 和 家人 一起 来', '他 没有 钱', '他 要 买 机票'], 1, 'tersirat: maksud ajakan',
  [bad('他 不 想 回 家', 'ia tidak ingin pulang', 'ia memang berkata besok akan pulang; ajakan itu bukan penolakan untuk pulang.', '我 明天 回 家 。', 'Besok aku pulang.'),
   ('Benar (tersirat). Ia berkata 这里很好 (di sini bagus) lalu mengajak 你们都来吧 (kalian semua datanglah). Ia tidak mengatakan “aku ingin bersama keluarga”, tetapi mengajak mereka datang menunjukkan hal itu.', '这里 很 好玩儿 ， 你 也 来 吧 。', 'Di sini seru, kamu juga datanglah.'),
   bad('他 没有 钱', 'ia tidak punya uang', 'tidak ada petunjuk soal uang dalam kalimat itu.', '我 没有 钱 。', 'Aku tidak punya uang.'),
   bad('他 要 买 机票', 'ia akan membeli tiket pesawat', 'membeli tiket tidak disebut dalam cerita ini.', '我 想 买 机票 。', 'Aku ingin membeli tiket pesawat.')],
  EV('Kalimat keenam', '我 给 妈妈 打电话 ， 说 ： “ 这里 很 好 ， 你们 都 来 吧 ！ ”'),
  ('这里 很 好 ， 你 也 来 吧 。', 'Di sini bagus, kamu juga datanglah.'),
  ['吧 (ba) di akhir kalimat ajakan = ajakan lembut: 你们都来吧 = ayo, kalian semua datang. 都 (dōu) = semuanya. 打电话 (dǎ diàn huà) = menelepon.',
   'Soal tersirat maksud: ajakan “datanglah” sesudah pujian “di sini bagus” berarti ia ingin berbagi pengalaman itu dengan keluarganya.'])

# ===== Cerita 3: Oleh-oleh untuk keluarga
q('小李 想 给 谁 买 东西 ？', ['朋友', '同学', '家人', '老师'], 2, 'tersurat: penerima oleh-oleh',
  [bad('朋友', 'teman', 'ia berbelanja untuk keluarganya, bukan teman.', '我 的 朋友 在 北京 。', 'Temanku ada di Beijing.'),
   bad('同学', 'teman sekelas', 'teman sekelas tidak disebut.', '我 的 同学 很 高兴 。', 'Teman sekelasku senang sekali.'),
   ('Benar. “我想给家人买一些东西” (aku ingin membelikan beberapa barang untuk keluargaku).', '我 想 给 家人 打电话 。', 'Aku ingin menelepon keluargaku.'),
   bad('老师', 'guru', 'guru tidak disebut.', '老师 在 学校 。', 'Guru ada di sekolah.')],
  EV('Kalimat kedua', '我 想 给 家人 买 一些 东西 。'),
  ('我 想 给 朋友 买 一 本 书 。', 'Aku ingin membelikan temanku sebuah buku.'),
  ['给 (gěi) + orang + kata kerja + benda = melakukan sesuatu untuk orang: 给家人买东西 = membelikan barang untuk keluarga. 家人 (jiā rén) = anggota keluarga; 一些 = beberapa.',
   'Soal tersurat penerima: dengarkan kata sesudah 给. Bedakan 家人 (keluarga) dari 朋友 (teman).'])
q('小李 给 爸爸 买 了 什么 ？', ['买 了 茶', '买 了 书', '买 了 苹果', '买 了 衣服'], 0, 'tersurat: oleh-oleh untuk ayah',
  [('Benar. “爸爸喜欢茶，我给他买了茶” (ayah suka teh, aku membelikannya teh).', '爸爸 喜欢 喝 茶 。', 'Ayah suka minum teh.'),
   bad('买 了 书', 'buku', 'buku dibeli untuk adik perempuan, bukan ayah.', '妹妹 喜欢 看 书 。', 'Adik perempuanku suka membaca buku.'),
   bad('买 了 苹果', 'apel', 'apel dibeli sendiri dalam jumlah banyak, bukan hadiah untuk ayah.', '我 买 了 三 个 苹果 。', 'Aku membeli tiga apel.'),
   bad('买 了 衣服', 'pakaian', 'pakaian adalah barang yang disukai ibu, tetapi tidak jadi dibeli.', '这 件 衣服 很 漂亮 。', 'Baju ini cantik sekali.')],
  EV('Kalimat ketiga', '爸爸 喜欢 茶 ， 我 给 他 买 了 茶 。'),
  ('我 给 爸爸 买 了 一 件 衣服 。', 'Aku membelikan ayah sebuah baju.'),
  ['Perhatikan tiga tokoh dan barangnya: 爸爸 → 茶, 妹妹 → 书 (本 = penggolong buku), 妈妈 → 衣服 (tidak jadi). 喜欢 + benda menandai kesukaan, yang sekaligus alasan membeli.',
   '了 sesudah 买 menandai pembelian sudah terjadi, berbeda dengan 想买 (ingin membeli) atau 没有买 (tidak jadi membeli).'])
q('商店 里 的 水果 怎么样 ？', ['很 贵', '很 便宜', '不 好吃', '很 少'], 1, 'tersurat: harga buah',
  [bad('很 贵', 'mahal sekali', 'buah disebut murah; yang tidak murah adalah baju.', '这 件 衣服 很 贵 。', 'Baju ini mahal sekali.'),
   ('Benar. “水果很便宜，我买了很多苹果” (buahnya murah, aku membeli banyak apel).', '这里 的 水果 很 便宜 。', 'Buah di sini murah.'),
   bad('不 好吃', 'tidak enak', 'rasa buah tidak dibahas.', '这 个 苹果 不 好吃 。', 'Apel ini tidak enak.'),
   bad('很 少', 'sedikit', 'toko menjual buah dan ia membeli banyak apel; tidak dikatakan sedikit.', '这里 人 很 少 。', 'Di sini orangnya sedikit.')],
  EV('Kalimat keenam', '商店 里 卖 水果 ， 水果 很 便宜 ， 我 买 了 很 多 苹果 。'),
  ('这 个 商店 的 东西 很 便宜 。', 'Barang di toko ini murah sekali.'),
  ['便宜 (pián yi) = murah, lawan 贵 (guì) = mahal. Pola 很 + sifat: 很便宜 = murah (sangat). 商店里 = di dalam toko (里 = dalam).',
   'Hati-hati: baju 三百块 disebut 不便宜 (tidak murah), sedangkan buah 很便宜. Cocokkan sifat dengan barangnya.'])
q('小李 为什么 没有 给 妈妈 买 那 件 衣服 ？', ['她 觉得 太 贵 了', '她 不 喜欢 妈妈', '衣服 不 漂亮', '商店 不 卖 衣服'], 0, 'tersirat: sebab tidak membeli baju',
  [('Benar (tersirat). Ia berkata baju itu 很漂亮 tetapi 三百块，不便宜，我没有买 (cantik, tiga ratus yuan, tidak murah, aku tidak membelinya). Alasannya tidak diucapkan; kamu menyimpulkan harganya terlalu mahal.', '这 件 衣服 太 贵 了 ， 我 不 买 。', 'Baju ini terlalu mahal, aku tidak membelinya.'),
   bad('她 不 喜欢 妈妈', 'dia tidak suka ibunya', 'ibu justru disebut menyukai baju; tidak ada tanda ia tidak suka ibunya.', '我 很 喜欢 妈妈 。', 'Aku sangat menyayangi ibu.'),
   bad('衣服 不 漂亮', 'bajunya tidak cantik', 'bajunya disebut 很漂亮 (sangat cantik).', '这 件 衣服 很 漂亮 。', 'Baju ini cantik sekali.'),
   bad('商店 不 卖 衣服', 'toko tidak menjual baju', 'ada baju di toko itu (有一件衣服).', '这 个 商店 卖 衣服 。', 'Toko ini menjual pakaian.')],
  EV('Kalimat kelima', '妈妈 喜欢 衣服 ， 有 一 件 衣服 很 漂亮 ， 三 百 块 ， 不 便宜 ， 我 没有 买 。'),
  ('这 件 衣服 不 便宜 ， 我 不 买 。', 'Baju ini tidak murah, aku tidak membelinya.'),
  ['不 + 便宜 = tidak murah (cara halus untuk “mahal”). 没有 + kata kerja = tidak (jadi) melakukan: 我没有买 = aku tidak membelinya. Kata “太贵” tidak diucapkan; pembicara memakai bentuk halus.',
   'Soal tersirat: gabungkan fakta (cantik, tiga ratus yuan, tidak murah, tidak dibeli). Satu-satunya sebab yang cocok dengan semua fakta adalah harga.'])
q('小李 为什么 要 走路 回 酒店 ？', ['她 喜欢 走路', '她 买 了 很 多 东西 ， 钱 不 多 了', '地铁 今天 不 开', '她 想 坐 出租车'], 1, 'tersirat: sebab berjalan kaki',
  [bad('她 喜欢 走路', 'dia suka berjalan kaki', 'tidak ada kalimat tentang kesukaan berjalan; ia berjalan karena tidak bisa naik kereta bawah tanah.', '我 喜欢 走路 。', 'Aku suka berjalan kaki.'),
   ('Benar (tersirat). Ia berkata 我只有两块钱了，不能坐地铁，要走路回酒店 (aku hanya punya dua yuan, tidak bisa naik kereta bawah tanah, harus berjalan kaki ke hotel). Sebabnya (uang habis karena belanja) disimpulkan dari belanjanya yang banyak.', '我 的 钱 不 多 了 。', 'Uangku tinggal sedikit.'),
   bad('地铁 今天 不 开', 'kereta bawah tanah tidak beroperasi hari ini', 'tidak ada kalimat yang menyebut itu; ia tidak naik karena uangnya kurang.', '地铁 里 人 很 多 。', 'Di dalam kereta bawah tanah orangnya banyak.'),
   bad('她 想 坐 出租车', 'dia ingin naik taksi', 'taksi tidak disebut; ia bahkan tidak punya cukup uang.', '爸爸 坐 出租车 去 公司 。', 'Ayah naik taksi ke kantor.')],
  EV('Kalimat ketujuh', '我 只 有 两 块 钱 了 ， 不 能 坐 地铁 ， 要 走路 回 酒店 。'),
  ('我 只 有 五 块 钱 ， 不 能 买 这 个 。', 'Aku hanya punya lima yuan, tidak bisa membeli ini.'),
  ['只有 (zhǐ yǒu) = hanya punya; 不能 (bù néng) = tidak bisa/tidak boleh; 走路 (zǒu lù) = berjalan kaki. Urutan: uang sedikit → tidak bisa naik kereta bawah tanah → berjalan kaki.',
   'Soal tersirat sebab: cari rantai sebab-akibat. Sebab sebenarnya (uang habis karena belanja) tidak diucapkan, tetapi 只有两块钱 sudah menunjukkan uangnya hampir habis.'])

# ===== Dialog 1: Harga tiket pesawat
q('大卫 要 买 哪 天 的 机票 ？', ['今天 的 机票', '明天 的 机票', '昨天 的 机票', '星期六 的 机票'], 1, 'tersurat: tiket yang dipilih',
  [bad('今天 的 机票', 'tiket hari ini', 'tiket hari ini delapan ratus yuan; David memilih yang lain (besok).', '今天 的 机票 很 贵 。', 'Tiket hari ini mahal sekali.'),
   ('Benar. “那我买明天的吧” (kalau begitu aku beli yang besok saja). Tiket besok lebih murah, lima ratus yuan.', '明天 的 机票 便宜 。', 'Tiket besok murah.'),
   bad('昨天 的 机票', 'tiket kemarin', 'kemarin sudah lewat dan tidak disebut.', '昨天 我 没有 买 机票 。', 'Kemarin aku tidak membeli tiket pesawat.'),
   bad('星期六 的 机票', 'tiket hari Sabtu', 'hari Sabtu tidak disebut dalam dialog.', '我 星期六 去 北京 。', 'Hari Sabtu aku pergi ke Beijing.')],
  EV('Kalimat terakhir', '那 我 买 明天 的 吧 。'),
  ('请问 ， 明天 的 机票 多少 钱 ？', 'Permisi, tiket pesawat besok berapa harganya?'),
  ['的 sesudah kata waktu = “yang untuk …”: 明天的 = yang untuk besok (kata benda 机票 dihilangkan). 那…吧 = “kalau begitu … saja”, tanda keputusan.',
   'Soal tersurat pilihan: dua harga disebut (800 dan 500). Pilihan akhir diucapkan di baris terakhir, jadi tunggu sampai akhir dialog.'])

# ===== Dialog 2: Toko yang jauh
q('小红 今天 会 去 那个 商店 吗 ？', ['她 今天 就 去', '她 今天 不 去', '她 昨天 去 了', '她 想 走路 去'], 1, 'tersirat: rencana hari ini',
  [bad('她 今天 就 去', 'dia pergi hari ini juga', 'ia berkata akan pergi besok; toko itu jauh (satu setengah jam).', '我 现在 就 去 。', 'Aku pergi sekarang juga.'),
   ('Benar (tersirat). Setelah tahu toko itu jauh, ia berkata “那我明天再去吧” (kalau begitu aku pergi besok saja). Ia tidak mengucapkan “hari ini aku tidak pergi”, tetapi rencana besok menyiratkannya.', '今天 太 晚 了 ， 我 明天 再 去 。', 'Hari ini sudah terlalu malam, aku pergi besok saja.'),
   bad('她 昨天 去 了', 'dia pergi kemarin', 'kemarin tidak disebut; ia baru bertanya jaraknya sekarang.', '我 昨天 去 了 商店 。', 'Kemarin aku pergi ke toko.'),
   bad('她 想 走路 去', 'dia ingin berjalan kaki ke sana', 'berjalan kaki tidak disebut; jaraknya satu setengah jam naik kereta bawah tanah.', '我们 走路 去 学校 。', 'Kami berjalan kaki ke sekolah.')],
  EV('Kalimat terakhir', '那 我 明天 再 去 吧 。'),
  ('我 今天 很 忙 ， 明天 再 去 吧 。', 'Hari ini aku sangat sibuk, besok saja kita pergi.'),
  ['再 (zài) + kata kerja untuk rencana di waktu lain: 明天再去 = pergi besok saja. 离 (lí) = berjarak dari; A 离 B 很远 = A jauh dari B (kata baru HSK 2).',
   'Soal tersirat rencana: jika rencana ditunda ke besok, berarti hari ini tidak dilakukan. Perhatikan kata waktu (今天, 明天) pada kalimat terakhir.'])

# ===== Dialog 3: Mencari kereta bawah tanah
q('从 这里 走路 到 地铁 要 几 分钟 ？', ['三 分钟', '五 分钟', '十 分钟', '十 五 分钟'], 1, 'tersurat: lama berjalan kaki',
  [bad('三 分钟', 'tiga menit', 'jumlahnya lima menit, bukan tiga.', '我 等 了 三 分钟 。', 'Aku menunggu tiga menit.'),
   ('Benar. “从这里走路，五分钟就到” (dari sini berjalan kaki, lima menit sudah sampai).', '我 家 走路 五 分钟 就 到 。', 'Dari rumahku berjalan kaki lima menit sudah sampai.'),
   bad('十 分钟', 'sepuluh menit', 'jumlahnya lima menit; sepuluh menit tidak disebut.', '我 等 了 十 分钟 。', 'Aku menunggu sepuluh menit.'),
   bad('十 五 分钟', 'lima belas menit', 'jumlahnya lima menit; hati-hati dengan 五 (lima) dan 十五 (lima belas).', '我 等 了 十 五 分钟 。', 'Aku menunggu lima belas menit.')],
  EV('Jawaban Xiao Li', '从 这里 走路 ， 五 分钟 就 到 。'),
  ('从 家 走路 十 分钟 就 到 学校 。', 'Dari rumah berjalan kaki sepuluh menit sudah sampai sekolah.'),
  ['从 (cóng) + tempat = dari; 就 (jiù) sesudah waktu menekankan “sudah ... saja”: 五分钟就到 = hanya lima menit sudah sampai. 到 (dào) = tiba. 哪儿 (nǎr) = di mana.',
   'Soal tersurat angka: bedakan 五 (wǔ) dari 十五 (shí wǔ) dan 十 (shí). Tunggu angka disebut penuh.'])

# ===== Dialog 4: Menawar apel
q('王女士 会 去 哪儿 买 苹果 ？', ['在 这里 买', '去 那边 的 商店 买', '在 酒店 买', '在 机场 买'], 1, 'tersirat: tempat membeli apel',
  [bad('在 这里 买', 'membeli di sini', 'di sini harganya lima yuan dua buah; ia berkata toko di sana lebih murah lalu berpamitan.', '我 在 这里 买 水果 。', 'Aku membeli buah di sini.'),
   ('Benar (tersirat). Ia berkata toko di sana menjual tiga yuan dua buah, lalu setelah penjual tidak menurunkan harga ia berkata “好，谢谢，再见” (baik, terima kasih, sampai jumpa). Ia tidak berkata “aku akan ke sana”, tetapi pamitan itu menyiratkannya.', '那边 的 苹果 便宜 ， 我 去 那边 买 。', 'Apel di sana murah, aku membelinya di sana.'),
   bad('在 酒店 买', 'membeli di hotel', 'hotel tidak disebut dalam dialog ini.', '我 住 在 酒店 。', 'Aku menginap di hotel.'),
   bad('在 机场 买', 'membeli di bandara', 'bandara tidak disebut dalam dialog ini.', '我 在 机场 等 你 。', 'Aku menunggumu di bandara.')],
  EV('Baris kedua', '那边 的 商店 卖 三 块 两 个 。'),
  ('这里 太 贵 了 ， 那边 便宜 。', 'Di sini terlalu mahal, di sana murah.'),
  ['Bandingkan harga: 五块两个 (di sini) lawan 三块两个 (di sana). 不能再便宜了 = tidak bisa lebih murah lagi. 再 + sifat = lebih … lagi.',
   'Soal tersirat tindakan: setelah penjual menolak menurunkan harga, “谢谢，再见” berarti pembeli tidak jadi membeli di sini dan akan pergi ke toko yang lebih murah.'])

# ===== Dialog 5: Besok hujan
q('他们 明天 会 做 什么 ？', ['在 家 休息', '去 旅游', '去 机场', '去 上班'], 1, 'tersirat: rencana besok',
  [bad('在 家 休息', 'beristirahat di rumah', 'mereka tetap merencanakan bepergian walau hujan; “明天见” berarti bertemu besok untuk pergi.', '我 今天 在 家 休息 。', 'Hari ini aku beristirahat di rumah.'),
   ('Benar (tersirat). Xiao Hong bertanya apakah besok tetap berwisata; Xiao Ming bilang saat hujan orang sedikit dan tidak panas, lalu Xiao Hong berkata “太好了！那明天见” (bagus sekali! sampai besok). Tidak ada kalimat “kita pergi”, tetapi semuanya menyiratkan mereka tetap pergi.', '明天 下雨 ， 我们 也 去 旅游 。', 'Besok hujan, kami tetap pergi berwisata.'),
   bad('去 机场', 'pergi ke bandara', 'bandara tidak disebut dalam dialog ini.', '明天 我 去 机场 。', 'Besok aku pergi ke bandara.'),
   bad('去 上班', 'pergi bekerja', 'bekerja tidak disebut dalam dialog ini.', '明天 我 要 上班 。', 'Besok aku harus bekerja.')],
  EV('Jawaban Xiao Ming', '下雨 的 时候 ， 人 很 少 ， 也 不 热 。'),
  ('下雨 的 时候 ， 我 在 家 看 电视 。', 'Ketika hujan, aku menonton TV di rumah.'),
  ['…的时候 (de shí hou) = ketika …: 下雨的时候 = ketika hujan. 太好了 (tài hǎo le) = bagus sekali; 明天见 (míng tiān jiàn) = sampai besok. 还 (hái) + kata kerja = masih/tetap.',
   'Soal tersirat keputusan: pertanyaan ya/tidak dijawab dengan alasan positif, lalu ditutup dengan janji bertemu besok. Itu tanda rencana tetap jalan.'])

GROUPS = [('s1', Q[0:5]), ('s2', Q[5:10]), ('s3', Q[10:15])] + [('d%d' % (i + 1), [Q[15 + i]]) for i in range(5)]
