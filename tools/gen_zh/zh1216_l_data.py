"""Data Listening-27 (Mandarin HSK 1, Rabu 16 Des 2026): tema Bepergian, naik kendaraan. 3 cerita x 5 soal + 5 dialog singkat x 1 soal = 20 soal."""
from zh1216_l_lex import *

# ---------- CERITA ----------  (id, judul, kode penutur, deskripsi, [(kalimat dsl, terjemahan)])
STORIES = [
 ('s1', 'Naik pesawat ke Tiongkok', 'l', 'David besok naik pesawat ke Tiongkok; temannya Xiao Li akan menemuinya di sana.', [
  ('我 叫 大卫 ， 明天 我 要 坐 飞机 去 中国 。', 'Aku bernama David, besok aku akan naik pesawat ke Tiongkok.'),
  ('我 的 朋友 小李 在 中国 工作 。', 'Temanku Xiao Li bekerja di Tiongkok.'),
  ('飞机 上午 十 点 开 ， 坐 飞机 要 四 个 小时 。', 'Pesawat berangkat pukul sepuluh pagi, naik pesawat butuh empat jam.'),
  ('小李 说 ： “ 你 到 了 ， 给 我 打电话 。 ”', 'Xiao Li berkata: “Kalau kamu sudah sampai, telepon aku.”'),
  ('他 说 ： “ 我 开车 去 那里 找 你 。 ”', 'Dia berkata: “Aku akan mengemudi ke sana menemuimu.”'),
  ('我 很 高兴 ， 我 想 去 中国 玩 。', 'Aku sangat senang, aku ingin jalan-jalan ke Tiongkok.'),
  ('今天 晚上 我 要 早 一点儿 睡觉 。', 'Malam ini aku harus tidur lebih awal.'),
 ]),
 ('s2', 'Makan malam di restoran', 'm', 'Xiao Hong dan temannya naik taksi ke restoran pada hari Sabtu malam.', [
  ('我 叫 小红 ， 今天 是 星期六 。', 'Aku bernama Xiao Hong, hari ini hari Sabtu.'),
  ('晚上 六 点 ， 我 和 朋友 去 饭店 吃 饭 。', 'Pukul enam malam, aku dan temanku pergi makan ke restoran.'),
  ('我们 坐 出租车 去 ， 坐 车 要 二 十 分钟 。', 'Kami naik taksi, naik mobil butuh dua puluh menit.'),
  ('出租车 三 十 五 块 钱 。', 'Taksinya tiga puluh lima yuan.'),
  ('朋友 说 ： “ 今天 我 给 钱 ， 你 不要 给 。 ”', 'Temanku berkata: “Hari ini aku yang bayar, kamu jangan bayar.”'),
  ('饭店 里 人 很 多 ， 我们 吃 了 米饭 和 饺子 。', 'Di restoran banyak orang, kami makan nasi dan pangsit.'),
  ('晚上 八 点 ， 我们 坐 出租车 回 家 。', 'Pukul delapan malam, kami naik taksi pulang ke rumah.'),
 ]),
 ('s3', 'Naik kereta pulang', 'l', 'Xiao Wang, seorang mahasiswa, naik kereta api pulang ke rumah pada hari Jumat.', [
  ('我 叫 小王 ， 我 是 大学生 。', 'Aku bernama Xiao Wang, aku mahasiswa.'),
  ('我 家 不|bú 在 这里 ， 星期五 下午 我 要 回 家 。', 'Rumahku tidak ada di sini, Jumat sore aku akan pulang ke rumah.'),
  ('我 坐 火车 回 家 ， 火车 下午 三 点 开 。', 'Aku naik kereta api pulang, kereta berangkat pukul tiga sore.'),
  ('坐 火车 要 两 个 半 小时 。', 'Naik kereta api butuh dua setengah jam.'),
  ('妈妈 在 电话 里 问 我 ： “ 你 想 吃 什么 ？ ”', 'Ibu bertanya padaku lewat telepon: “Kamu mau makan apa?”'),
  ('我 说 ： “ 我 想 吃 饺子 ！ ” 妈妈 说 ： “ 好 ！ ”', 'Aku berkata: “Aku mau makan pangsit!” Ibu berkata: “Baik!”'),
  ('火车 上 人 很 多 ， 我 在 火车 上 看 书 。', 'Di kereta banyak orang, aku membaca buku di kereta.'),
 ]),
]

# ---------- DIALOG ----------  m = wanita (sid 3), l = pria (sid 60)
DIALOGS = [
 ('d1', 'Ke bioskop', 'Dua teman merencanakan pergi ke bioskop.', [
  ('m', '小红', '明天 晚上 我们 去 电影院 ， 你 想 去 吗 ？', 'Besok malam kita ke bioskop, kamu mau ikut?'),
  ('l', '小明', '好 。 你 怎么 去 ？', 'Baik. Kamu pergi dengan apa?'),
  ('m', '小红', '我 坐 出租车 ， 你 呢 ？', 'Aku naik taksi, kalau kamu?'),
  ('l', '小明', '我 开车 去 ， 我们 在 那里 见 。', 'Aku mengemudi, kita bertemu di sana.'),
 ]),
 ('d2', 'Pulang kerja', 'Seorang ibu bertanya kapan suaminya pulang kerja.', [
  ('m', '妈妈', '你 几 点 下班 ？', 'Kamu pulang kerja pukul berapa?'),
  ('l', '爸爸', '五 点 半 。 开车 回 家 要 半 个 小时 。', 'Pukul lima lewat setengah. Mengemudi pulang butuh setengah jam.'),
  ('m', '妈妈', '好 ， 我 在 家 做 饭 。', 'Baik, aku memasak di rumah.'),
 ]),
 ('d3', 'Guru ke sekolah', 'Seorang murid bertanya pada gurunya bagaimana ia pergi ke sekolah.', [
  ('m', '小红', '李老师 ， 您 怎么 去 学校 ？', 'Bu Li, Anda pergi ke sekolah dengan apa?'),
  ('l', '李老师', '我 坐 火车 去 ， 要 四 十 分钟 。', 'Aku naik kereta api, butuh empat puluh menit.'),
  ('m', '小红', '那 您 几 点 起床 ？', 'Lalu Anda bangun pukul berapa?'),
  ('l', '李老师', '五 点 半 。', 'Pukul lima lewat setengah.'),
 ]),
 ('d4', 'Kereta terlambat', 'Di telepon, seorang teman mengabarkan keretanya terlambat.', [
  ('m', '小红', '小王 ， 你 的 火车 几 点 到 ？', 'Xiao Wang, keretamu tiba pukul berapa?'),
  ('l', '小王', '八 点 到 ， 现在 晚 了 半 个 小时 。', 'Seharusnya tiba pukul delapan, sekarang terlambat setengah jam.'),
  ('m', '小红', '没关系 ， 你 到 了 给 我 打电话 。', 'Tidak apa-apa, kalau sudah sampai telepon aku.'),
 ]),
 ('d5', 'Harga taksi', 'Seorang penumpang menanyakan harga taksi ke bioskop.', [
  ('m', '小红', '请问 ， 去 电影院 多少 钱 ？', 'Permisi, ke bioskop berapa harganya?'),
  ('l', '先生', '二 十 块 。', 'Dua puluh yuan.'),
  ('m', '小红', '好 ， 我 坐 你 的 车 。', 'Baik, aku naik mobilmu.'),
 ]),
]

# ---------- SOAL ----------
Q = []


def q(qd, opts, ans, kind, why, right, ex2, tips):
    Q.append(dict(q=qd, opts=opts, ans=ans, kind=kind, why=why, right=right, ex2=ex2, tips=tips))


# ===== Cerita 1: Naik pesawat ke Tiongkok
q('大卫 明天 怎么 去 中国 ？', ['坐 火车', '坐 飞机', '坐 出租车', '开车'], 1, 'tersurat: cara David pergi',
  [('坐火车 (zuò huǒ chē) = naik kereta api. Salah: cerita menyebut 飞机 (pesawat), bukan kereta.', '我 坐 火车 回 家 。', 'Aku naik kereta api pulang ke rumah.'),
   ('Benar. “明天我要坐飞机去中国” (besok aku akan naik pesawat ke Tiongkok).', '我 明天 坐 飞机 去 中国 。', 'Besok aku naik pesawat ke Tiongkok.'),
   ('坐出租车 (zuò chū zū chē) = naik taksi. Tidak disebut sebagai cara pergi ke Tiongkok.', '我们 坐 出租车 去 饭店 。', 'Kami naik taksi ke restoran.'),
   ('开车 (kāi chē) = mengemudi. Salah: yang mengemudi nanti Xiao Li di Tiongkok, bukan David.', '爸爸 开车 去 上班 。', 'Ayah mengemudi pergi bekerja.')],
  'Kalimat pertama: “明天我要坐飞机去中国” (Míng tiān wǒ yào zuò fēi jī qù zhōng guó). Jawaban benar: B.',
  ('我 坐 飞机 去 中国 。', 'Aku naik pesawat ke Tiongkok.'),
  ['怎么 (zěn me) + kata kerja = dengan cara apa/bagaimana: 怎么去 = pergi dengan apa. Jawabannya alat: 坐 + kendaraan.', '坐 (zuò) + kendaraan + 去 = pergi dengan naik …: 坐飞机去中国.'])
q('飞机 几 点 开 ？', ['上午 十 点', '下午 两 点', '上午 九 点 半', '晚上 八 点'], 0, 'tersurat: jam berangkat pesawat',
  [('Benar. “飞机上午十点开” (pesawat berangkat pukul sepuluh pagi).', '飞机 上午 十 点 开 。', 'Pesawat berangkat pukul sepuluh pagi.'),
   ('下午两点 (xià wǔ liǎng diǎn) = pukul dua siang. Salah: itu jam tiba, bukan jam berangkat.', '飞机 下午 两 点 到 。', 'Pesawat tiba pukul dua siang.'),
   ('上午九点半 (shàng wǔ jiǔ diǎn bàn) = pukul sembilan lewat tiga puluh pagi. Tidak disebut dalam cerita.', '火车 上午 九 点 半 开 。', 'Kereta berangkat pukul sembilan lewat setengah.'),
   ('晚上八点 (wǎn shang bā diǎn) = pukul delapan malam. Tidak disebut dalam cerita.', '我们 晚上 八 点 回 家 。', 'Kami pulang pukul delapan malam.')],
  'Kalimat ketiga: “飞机上午十点开” (Fēi jī shàng wǔ shí diǎn kāi). Jawaban benar: A.',
  ('火车 下午 三 点 开 。', 'Kereta berangkat pukul tiga sore.'),
  ['开 (kāi) di sini = berangkat/jalan: 飞机十点开 = pesawat berangkat pukul sepuluh. 几点 (jǐ diǎn) = pukul berapa.', 'Keterangan waktu 上午 (pagi), 中午, 下午, 晚上 ditaruh sebelum jam: 上午十点.'])
q('坐 飞机 要 几 个 小时 ？', ['五 个 小时', '四 个 小时', '两 个 小时', '三 个 小时'], 1, 'tersurat: lama penerbangan',
  [('五个小时 (wǔ ge xiǎo shí) = lima jam. Salah: cerita menyebut empat jam.', '坐 火车 要 五 个 小时 。', 'Naik kereta api butuh lima jam.'),
   ('Benar. “坐飞机要四个小时” (naik pesawat butuh empat jam).', '坐 飞机 要 四 个 小时 。', 'Naik pesawat butuh empat jam.'),
   ('两个小时 (liǎng ge xiǎo shí) = dua jam. Salah: terlalu singkat; cerita menyebut empat jam.', '开车 要 两 个 小时 。', 'Mengemudi butuh dua jam.'),
   ('三个小时 (sān ge xiǎo shí) = tiga jam. Tidak disebut; yang disebut empat jam.', '我 在 家 休息 三 个 小时 。', 'Aku beristirahat tiga jam di rumah.')],
  'Kalimat ketiga: “坐飞机要四个小时” (Zuò fēi jī yào sì ge xiǎo shí). Jawaban benar: B.',
  ('坐 火车 要 两 个 半 小时 。', 'Naik kereta api butuh dua setengah jam.'),
  ['要 (yào) + lama waktu = butuh …: 要四个小时 = butuh empat jam. 几个小时 = berapa jam.', '小时 (xiǎo shí) = jam (lama), memakai penggolong 个: 四个小时. Jam pukul memakai 点: 四点.'])
q('飞机 几 点 到 ？', ['上午 十 点', '中午 十 二 点', '下午 两 点', '下午 四 点'], 2, 'tersirat: jam tiba (hitung 10.00 + 4 jam)',
  [('上午十点 (shàng wǔ shí diǎn) = pukul sepuluh pagi. Salah: itu jam berangkat, bukan jam tiba.', '飞机 上午 十 点 开 。', 'Pesawat berangkat pukul sepuluh pagi.'),
   ('中午十二点 (zhōng wǔ shí èr diǎn) = pukul dua belas siang. Salah: 10.00 + 4 jam bukan 12.00 (itu baru dua jam).', '我们 中午 十 二 点 吃 饭 。', 'Kami makan pukul dua belas siang.'),
   ('Benar (tersirat). Berangkat pukul 10.00 dan perjalanan empat jam: 10 + 4 = pukul 14.00 = 下午两点. Tidak ada kalimat “tiba pukul dua”; kamu menghitungnya.', '我 下午 三 点 到 家 。', 'Aku tiba di rumah pukul tiga sore.'),
   ('下午四点 (xià wǔ sì diǎn) = pukul empat sore. Salah: itu menambah enam jam, bukan empat.', '我 下午 四 点 回 家 。', 'Aku pulang ke rumah pukul empat sore.')],
  'Berangkat 上午十点 (pukul 10) + 四个小时 (4 jam) = pukul 14.00 = 下午两点. Jawaban benar: C.',
  ('火车 下午 五 点 到 。', 'Kereta tiba pukul lima sore.'),
  ['到 (dào) = tiba/sampai: 飞机几点到 = pesawat tiba pukul berapa.', 'Soal tersirat hitungan waktu: jam berangkat + lama perjalanan = jam tiba.'])
q('大卫 到 了 ， 他 要 坐 出租车 吗 ？', ['坐 出租车', '坐 火车', '不|bú 坐 ， 小李 开车 来', '不|bù 知道'], 2, 'tersirat: Xiao Li akan menjemput dengan mobil',
  [('坐出租车 (zuò chū zū chē) = naik taksi. Salah: Xiao Li akan menemuinya dengan mobil, jadi tidak perlu taksi.', '我 坐 出租车 去 医院 。', 'Aku naik taksi ke rumah sakit.'),
   ('坐火车 (zuò huǒ chē) = naik kereta api. Tidak disebut; Xiao Li akan datang dengan mobil.', '我们 坐 火车 去 学校 。', 'Kami naik kereta api ke sekolah.'),
   ('Benar (tersirat). Xiao Li berkata “我开车去那里找你”: ia yang datang, jadi David tidak perlu taksi. Tidak ada kalimat “tidak perlu taksi”; kamu menyimpulkannya.', '我 不|bú 坐 出租车 ， 我 开车 去 。', 'Aku tidak naik taksi, aku mengemudi ke sana.'),
   ('不知道 (bù zhī dào) = tidak tahu. Salah: ceritanya cukup jelas; Xiao Li sudah berkata akan datang dengan mobil.', '我 不|bù 知道 他 在 哪里 。', 'Aku tidak tahu dia ada di mana.')],
  'Xiao Li berkata “我开车去那里找你”: ia yang menjemput dengan mobil, jadi David tidak perlu taksi. Jawaban benar: C.',
  ('他 开车 来 找 我 。', 'Dia mengemudi datang menemuiku.'),
  ['开车去那里找你 = “aku mengemudi ke sana menemuimu”: 找 (zhǎo) di sini = menemui seseorang.', 'Soal tersirat: pikirkan akibat ucapan tokoh (ia yang datang berarti tidak perlu taksi).'])

# ===== Cerita 2: Makan malam di restoran
q('小红 和 朋友 怎么 去 饭店 ？', ['坐 火车', '开车', '坐 出租车', '坐 飞机'], 2, 'tersurat: cara ke restoran',
  [('坐火车 (zuò huǒ chē) = naik kereta api. Tidak disebut; ke restoran mereka naik taksi.', '我 坐 火车 回 家 。', 'Aku naik kereta api pulang ke rumah.'),
   ('开车 (kāi chē) = mengemudi sendiri. Salah: mereka naik taksi, bukan mengemudi sendiri.', '爸爸 开车 去 上班 。', 'Ayah mengemudi pergi bekerja.'),
   ('Benar. “我们坐出租车去” (kami naik taksi).', '我们 坐 出租车 去 饭店 。', 'Kami naik taksi ke restoran.'),
   ('坐飞机 (zuò fēi jī) = naik pesawat. Salah: ke restoran dalam kota tidak naik pesawat.', '我 明天 坐 飞机 回 家 。', 'Besok aku naik pesawat pulang ke rumah.')],
  'Kalimat ketiga: “我们坐出租车去” (Wǒ men zuò chū zū chē qù). Jawaban benar: C.',
  ('他们 坐 出租车 去 医院 。', 'Mereka naik taksi ke rumah sakit.'),
  ['坐 + kendaraan + 去 + tempat: 坐出租车去饭店 (dua kata kerja berurutan: cara dulu, tujuan kemudian).', '饭店 (fàn diàn) = restoran (juga hotel); di sini restoran karena mereka makan (吃饭).'])
q('坐 出租车 要 多少 分钟 ？', ['三 十 分钟', '十 分钟', '四 十 分钟', '二 十 分钟'], 3, 'tersurat: lama perjalanan taksi',
  [('三十分钟 (sān shí fēn zhōng) = tiga puluh menit. Salah: cerita menyebut dua puluh menit.', '开车 要 三 十 分钟 。', 'Mengemudi butuh tiga puluh menit.'),
   ('十分钟 (shí fēn zhōng) = sepuluh menit. Salah: terlalu singkat dibanding dua puluh menit.', '我 休息 十 分钟 。', 'Aku beristirahat sepuluh menit.'),
   ('四十分钟 (sì shí fēn zhōng) = empat puluh menit. Tidak disebut dalam cerita.', '坐 火车 要 四 十 分钟 。', 'Naik kereta api butuh empat puluh menit.'),
   ('Benar. “坐车要二十分钟” (naik mobil butuh dua puluh menit).', '坐 车 要 二 十 分钟 。', 'Naik mobil butuh dua puluh menit.')],
  'Kalimat ketiga: “坐车要二十分钟” (Zuò chē yào èr shí fēn zhōng). Jawaban benar: D.',
  ('我 坐 车 要 十 分钟 。', 'Aku naik mobil butuh sepuluh menit.'),
  ['分钟 (fēn zhōng) = menit; angka + 分钟: 二十分钟. 多少 (duō shao) = berapa (jumlah).', '二十 dibaca èr shí (dua puluh); bedakan dari 十二 (shí èr) = dua belas.'])
q('出租车 多少 钱 ？', ['二 十 五 块', '四 十 五 块', '三 十 五 块', '五 十 块'], 2, 'tersurat: ongkos taksi',
  [('二十五块 (èr shí wǔ kuài) = dua puluh lima yuan. Salah: angkanya tiga puluh lima.', '这 个 杯子 二 十 五 块 。', 'Gelas ini dua puluh lima yuan.'),
   ('四十五块 (sì shí wǔ kuài) = empat puluh lima yuan. Tidak disebut dalam cerita.', '这 本 书 四 十 五 块 。', 'Buku ini empat puluh lima yuan.'),
   ('Benar. “出租车三十五块钱” (taksinya tiga puluh lima yuan).', '出租车 三 十 五 块 。', 'Taksinya tiga puluh lima yuan.'),
   ('五十块 (wǔ shí kuài) = lima puluh yuan. Salah: jangan tertukar dengan 三十五 (sān shí wǔ).', '这 个 手机 五 十 块 。', 'Ponsel ini lima puluh yuan.')],
  'Kalimat keempat: “出租车三十五块钱” (Chū zū chē sān shí wǔ kuài qián). Jawaban benar: C.',
  ('出租车 四 十 块 钱 。', 'Taksinya empat puluh yuan.'),
  ['块 (kuài) = yuan (lisan); 钱 (qián) = uang. 多少钱 = berapa harganya.', 'Angka puluhan: 三十五 = 三 (3) + 十 (10) + 五 (5) = 35.'])
q('他们 几 点 到 饭店 ？', ['六 点 半', '六 点 十 分', '七 点', '六 点 二 十 分'], 3, 'tersirat: jam tiba (hitung 6.00 + 20 menit)',
  [('六点半 (liù diǎn bàn) = pukul 6.30. Salah: 6.00 + 20 menit = 6.20, bukan 6.30.', '我们 六 点 半 吃 饭 。', 'Kami makan pukul enam lewat setengah.'),
   ('六点十分 (liù diǎn shí fēn) = pukul 6.10. Salah: perjalanan 20 menit, bukan 10.', '我 六 点 十 分 起床 。', 'Aku bangun pukul 6.10.'),
   ('七点 (qī diǎn) = pukul tujuh. Salah: terlalu lambat; perjalanan hanya dua puluh menit.', '我们 晚上 七 点 回 家 。', 'Kami pulang pukul tujuh malam.'),
   ('Benar (tersirat). Berangkat pukul 6.00 + 20 menit = 6.20. Tidak ada kalimat “tiba pukul 6.20”; kamu menghitungnya.', '我们 六 点 二 十 分 到 饭店 。', 'Kami tiba di restoran pukul 6.20.')],
  'Berangkat 晚上六点, perjalanan 二十分钟: 6.00 + 20 menit = 6.20 = 六点二十分. Jawaban benar: D.',
  ('我 七 点 去 ， 七 点 半 到 。', 'Aku berangkat pukul tujuh, tiba pukul setengah delapan.'),
  ['“六点二十分” = pukul 6.20: 点 (jam) + 分 (menit). 半 (bàn) = 30 menit.', 'Soal tersirat hitungan: jam berangkat + lama perjalanan.'])
q('今天 谁 给 钱 ？', ['小红', '两 个 人 都 给', '小红 的 朋友', '没有 人 给'], 2, 'tersirat: temannya yang membayar',
  [('小红 (Xiǎo hóng) membayar? Salah: temannya berkata “你不要给”, jadi Xiao Hong tidak membayar.', '今天 我 给 钱 。', 'Hari ini aku yang bayar.'),
   ('两个人都给 (liǎng ge rén dōu gěi) = keduanya membayar. Salah: temannya melarang Xiao Hong membayar.', '我们 都 给 钱 吧 。', 'Kita berdua bayar saja ya.'),
   ('Benar (tersirat). Teman berkata “今天我给钱，你不要给”: “aku” adalah si teman, jadi temanlah yang membayar. Kamu menyimpulkannya dari siapa yang berbicara.', '朋友 说 ： “ 我 给 钱 。 ”', 'Temanku berkata: “Aku yang bayar.”'),
   ('没有人给 (méi yǒu rén gěi) = tidak ada yang membayar. Salah: ada yang membayar, yaitu si teman.', '这里 没有 人 。', 'Di sini tidak ada orang.')],
  '“朋友说：今天我给钱”: yang berbicara adalah teman, jadi teman Xiao Hong yang membayar. Jawaban benar: C.',
  ('今天 我 给 钱 ， 你 不要 给 。', 'Hari ini aku yang bayar, kamu jangan bayar.'),
  ['给钱 (gěi qián) = membayar. 不要 (bú yào) + kata kerja = jangan …: 不要给 = jangan bayar.', 'Soal tersirat: perhatikan siapa yang mengucapkan kalimat (“aku” dalam kutipan = si teman).'])

# ===== Cerita 3: Naik kereta pulang
q('小王 星期五 下午 要 做 什么 ？', ['回 家', '去 医院', '去 电影院', '上班'], 0, 'tersurat: rencana Xiao Wang',
  [('Benar. “星期五下午我要回家” (Jumat sore aku akan pulang ke rumah).', '我 星期五 回 家 。', 'Hari Jumat aku pulang ke rumah.'),
   ('去医院 (qù yī yuàn) = pergi ke rumah sakit. Tidak disebut; Xiao Wang tidak sakit.', '妈妈 去 医院 看 医生 。', 'Ibu pergi ke rumah sakit menemui dokter.'),
   ('去电影院 (qù diàn yǐng yuàn) = pergi ke bioskop. Tidak disebut dalam cerita.', '我们 去 电影院 看 电影 。', 'Kami pergi ke bioskop menonton film.'),
   ('上班 (shàng bān) = berangkat kerja. Salah: Xiao Wang mahasiswa, bukan pekerja.', '爸爸 星期五 上班 。', 'Ayah bekerja hari Jumat.')],
  'Kalimat kedua: “星期五下午我要回家” (Xīng qī wǔ xià wǔ wǒ yào huí jiā). Jawaban benar: A.',
  ('我 明天 回 家 。', 'Besok aku pulang ke rumah.'),
  ['回 (huí) = pulang/kembali; 回家 = pulang ke rumah (tanpa 去). 要 + kata kerja = akan/mau.', '星期五 (xīng qī wǔ) = hari Jumat.'])
q('火车 几 点 开 ？', ['下午 一 点', '下午 三 点', '下午 五 点 半', '晚上 八 点'], 1, 'tersurat: jam berangkat kereta',
  [('下午一点 (xià wǔ yī diǎn) = pukul satu siang. Tidak disebut dalam cerita.', '我 下午 一 点 看 书 。', 'Aku membaca buku pukul satu siang.'),
   ('Benar. “火车下午三点开” (kereta berangkat pukul tiga sore).', '火车 下午 两 点 开 。', 'Kereta berangkat pukul dua siang.'),
   ('下午五点半 (xià wǔ wǔ diǎn bàn) = pukul 5.30 sore. Salah: itu jam tiba (3.00 + 2,5 jam), bukan jam berangkat.', '火车 下午 五 点 半 到 。', 'Kereta tiba pukul lima lewat setengah.'),
   ('晚上八点 (wǎn shang bā diǎn) = pukul delapan malam. Tidak disebut dalam cerita.', '我 晚上 八 点 回 家 。', 'Aku pulang pukul delapan malam.')],
  'Kalimat ketiga: “火车下午三点开” (Huǒ chē xià wǔ sān diǎn kāi). Jawaban benar: B.',
  ('飞机 上午 九 点 开 。', 'Pesawat berangkat pukul sembilan pagi.'),
  ['火车 (huǒ chē) = kereta api; 开 (kāi) = berangkat/jalan. Pola: 下午 + jam + 点.', '几点开 = berangkat pukul berapa; bandingkan 几点到 = tiba pukul berapa.'])
q('坐 火车 要 几 个 小时 ？', ['一 个 半 小时', '两 个 小时', '两 个 半 小时', '三 个 小时'], 2, 'tersurat: lama perjalanan kereta',
  [('一个半小时 (yí ge bàn xiǎo shí) = satu setengah jam. Salah: cerita menyebut dua setengah jam.', '开车 要 一 个 半 小时 。', 'Mengemudi butuh satu setengah jam.'),
   ('两个小时 (liǎng ge xiǎo shí) = dua jam. Salah: masih ada tambahan setengah jam; 半 (bàn) = setengah.', '我 看 了 两 个 小时 书 。', 'Aku membaca buku dua jam.'),
   ('Benar. “坐火车要两个半小时” (naik kereta api butuh dua setengah jam).', '坐 火车 要 两 个 半 小时 。', 'Naik kereta api butuh dua setengah jam.'),
   ('三个小时 (sān ge xiǎo shí) = tiga jam. Tidak disebut dalam cerita.', '坐 飞机 要 三 个 小时 。', 'Naik pesawat butuh tiga jam.')],
  'Kalimat keempat: “坐火车要两个半小时” (Zuò huǒ chē yào liǎng ge bàn xiǎo shí). Jawaban benar: C.',
  ('开车 要 一 个 半 小时 。', 'Mengemudi butuh satu setengah jam.'),
  ['半 (bàn) = setengah; 两个半小时 = dua setengah jam (半 ditaruh setelah 个, sebelum 小时).', '两 (liǎng) dipakai untuk “dua” sebelum penggolong: 两个小时, bukan 二个小时.'])
q('火车 几 点 到 ？', ['下午 四 点 半', '下午 六 点', '晚上 七 点', '下午 五 点 半'], 3, 'tersirat: jam tiba (hitung 3.00 + 2,5 jam)',
  [('下午四点半 (xià wǔ sì diǎn bàn) = pukul 4.30. Salah: 3.00 + 2,5 jam = 5.30; 4.30 hanya satu setengah jam.', '我 下午 四 点 半 到 家 。', 'Aku tiba di rumah pukul 4.30 sore.'),
   ('下午六点 (xià wǔ liù diǎn) = pukul 6.00. Salah: itu tiga jam, padahal perjalanan dua setengah jam.', '妈妈 下午 六 点 做 饭 。', 'Ibu memasak pukul enam sore.'),
   ('晚上七点 (wǎn shang qī diǎn) = pukul 7.00 malam. Salah: terlalu lambat; itu empat jam.', '我们 晚上 七 点 吃 饭 。', 'Kami makan pukul tujuh malam.'),
   ('Benar (tersirat). Berangkat 3.00 + 2,5 jam = 5.30 = 下午五点半. Tidak ada kalimat “tiba pukul 5.30”; kamu menghitungnya.', '我 下午 五 点 半 到 家 。', 'Aku tiba di rumah pukul 5.30 sore.')],
  'Kereta berangkat 下午三点 + 两个半小时: 3.00 + 2,5 jam = 5.30 = 下午五点半. Jawaban benar: D.',
  ('我 五 点 半 回 家 。', 'Aku pulang ke rumah pukul lima lewat setengah.'),
  ['五点半 (wǔ diǎn bàn) = pukul 5.30; 半 = setengah jam.', 'Soal tersirat hitungan: berangkat 3.00 + 2 jam = 5.00, tambah setengah jam = 5.30.'])
q('妈妈 会 给 小王 做 什么 ？', ['做 面条儿', '买 面包', '在 饭店 吃 饭', '做 饺子'], 3, 'tersirat: ibu akan membuat pangsit',
  [('做面条儿 (zuò miàn tiáo r) = membuat mi. Salah: Xiao Wang ingin pangsit, bukan mi.', '妈妈 做 面条儿 。', 'Ibu membuat mi.'),
   ('买面包 (mǎi miàn bāo) = membeli roti. Tidak disebut dalam cerita.', '我 去 商店 买 面包 。', 'Aku pergi ke toko membeli roti.'),
   ('在饭店吃饭 (zài fàn diàn chī fàn) = makan di restoran. Salah: ibu bertanya “想吃什么” sebagai tawaran masak di rumah; restoran tidak disebut.', '我们 在 饭店 吃 饭 。', 'Kami makan di restoran.'),
   ('Benar (tersirat). Ibu bertanya “想吃什么”, Xiao Wang menjawab “饺子”, lalu ibu berkata “好”: ibu akan membuat 饺子. Tidak ada kalimat “aku akan membuat pangsit”; kamu menyimpulkannya.', '妈妈 做 饺子 ， 我 喜欢 吃 。', 'Ibu membuat pangsit, aku suka memakannya.')],
  'Xiao Wang minta 饺子 dan ibu menjawab “好”: ibu akan membuatkan pangsit. Jawaban benar: D.',
  ('妈妈 在 家 做 饺子 。', 'Ibu membuat pangsit di rumah.'),
  ['做 (zuò) 饺子 = membuat pangsit; 做饭 = memasak. 想吃什么 = mau makan apa. (做 “membuat” dan 坐 “naik” sama-sama dibaca zuò.)', 'Soal tersirat: jawaban “好” terhadap permintaan berarti permintaan itu akan dipenuhi.'])

# ===== Dialog 1: Ke bioskop
q('小明 怎么 去 电影院 ？', ['开车', '坐 出租车', '坐 火车', '坐 飞机'], 0, 'tersurat: cara Xiao Ming pergi',
  [('Benar. Xiao Ming berkata “我开车去” (aku mengemudi ke sana).', '我 开车 去 电影院 。', 'Aku mengemudi ke bioskop.'),
   ('坐出租车 (zuò chū zū chē) = naik taksi. Salah: itu cara Xiao Hong, bukan Xiao Ming.', '小红 坐 出租车 去 电影院 。', 'Xiao Hong naik taksi ke bioskop.'),
   ('坐火车 (zuò huǒ chē) = naik kereta api. Tidak disebut; ke bioskop tidak naik kereta api.', '他 坐 火车 回 家 。', 'Dia naik kereta api pulang ke rumah.'),
   ('坐飞机 (zuò fēi jī) = naik pesawat. Tidak disebut dalam dialog.', '我 坐 飞机 去 中国 。', 'Aku naik pesawat ke Tiongkok.')],
  'Xiao Ming berkata “我开车去，我们在那里见” (Wǒ kāi chē qù). Jawaban benar: A.',
  ('我 开车 去 学校 。', 'Aku mengemudi ke sekolah.'),
  ['你呢？ (nǐ ne) = “kalau kamu?”, memutar pertanyaan; tiap orang menjawab caranya sendiri.', 'Dengarkan siapa yang mengatakan apa: 小红 naik taksi, 小明 mengemudi.'])

# ===== Dialog 2: Pulang kerja
q('爸爸 几 点 到 家 ？', ['五 点 半', '六 点', '六 点 半', '七 点'], 1, 'tersirat: jam sampai di rumah (5.30 + 30 menit)',
  [('五点半 (wǔ diǎn bàn) = pukul 5.30. Salah: itu jam pulang kerja, belum sampai di rumah.', '我 五 点 半 下班 。', 'Aku pulang kerja pukul lima lewat setengah.'),
   ('Benar (tersirat). Pulang kerja 5.30 + setengah jam di jalan = 6.00. Tidak ada kalimat “sampai pukul enam”; kamu menghitungnya.', '我 六 点 到 家 。', 'Aku tiba di rumah pukul enam.'),
   ('六点半 (liù diǎn bàn) = pukul 6.30. Salah: perjalanan setengah jam, bukan satu jam.', '我们 六 点 半 吃 饭 。', 'Kami makan pukul enam lewat setengah.'),
   ('七点 (qī diǎn) = pukul tujuh. Salah: terlalu lambat.', '妈妈 七 点 做 饭 。', 'Ibu memasak pukul tujuh.')],
  'Pulang kerja 五点半 + 半个小时: 5.30 + 30 menit = 6.00 = 六点. Jawaban benar: B.',
  ('他 六 点 回 家 。', 'Dia pulang ke rumah pukul enam.'),
  ['下班 (xià bān) = pulang kerja; 半个小时 = setengah jam (= 三十分钟).', 'Soal tersirat: jam pulang + lama perjalanan = jam sampai di rumah.'])

# ===== Dialog 3: Guru ke sekolah
q('李老师 去 学校 要 多少 分钟 ？', ['二 十 分钟', '三 十 分钟', '四 十 分钟', '五 十 分钟'], 2, 'tersurat: lama perjalanan guru',
  [('二十分钟 (èr shí fēn zhōng) = dua puluh menit. Tidak disebut dalam dialog.', '坐 出租车 要 二 十 分钟 。', 'Naik taksi butuh dua puluh menit.'),
   ('三十分钟 (sān shí fēn zhōng) = tiga puluh menit (半个小时). Tidak disebut dalam dialog.', '开车 要 三 十 分钟 。', 'Mengemudi butuh tiga puluh menit.'),
   ('Benar. Guru berkata “要四十分钟” (butuh empat puluh menit).', '坐 火车 要 四 十 分钟 。', 'Naik kereta api butuh empat puluh menit.'),
   ('五十分钟 (wǔ shí fēn zhōng) = lima puluh menit. Salah: angka “五” hanya muncul pada 五点半 (jam bangun), bukan lama perjalanan.', '我 五 点 半 起床 。', 'Aku bangun pukul lima lewat setengah.')],
  'Guru berkata “要四十分钟” (yào sì shí fēn zhōng). Jawaban benar: C.',
  ('我 坐 火车 去 学校 。', 'Aku naik kereta api ke sekolah.'),
  ['您 (nín) = Anda (sopan), dipakai kepada guru. 要 + lama waktu = butuh ….', '四十 (sì shí) = 40; jangan tertukar dengan 十四 (shí sì) = 14.'])

# ===== Dialog 4: Kereta terlambat
q('火车 现在 几 点 到 ？', ['七 点 半', '八 点', '九 点', '八 点 半'], 3, 'tersirat: jam tiba baru (8.00 + 30 menit)',
  [('七点半 (qī diǎn bàn) = pukul 7.30. Salah: terlambat berarti lebih lambat dari pukul delapan, bukan lebih awal.', '我 七 点 半 起床 。', 'Aku bangun pukul tujuh lewat setengah.'),
   ('八点 (bā diǎn) = pukul delapan. Salah: itu jadwal semula; kereta terlambat, jadi tidak tiba tepat pukul delapan.', '火车 八 点 到 。', 'Kereta tiba pukul delapan.'),
   ('九点 (jiǔ diǎn) = pukul sembilan. Salah: terlambat setengah jam, bukan satu jam.', '我 九 点 上班 。', 'Aku mulai bekerja pukul sembilan.'),
   ('Benar (tersirat). Jadwal 8.00 + terlambat setengah jam = 8.30. Tidak ada kalimat “tiba pukul 8.30”; kamu menghitungnya.', '火车 八 点 半 到 。', 'Kereta tiba pukul delapan lewat setengah.')],
  'Jadwal 八点 + 晚了半个小时 (terlambat setengah jam) = 8.30 = 八点半. Jawaban benar: D.',
  ('我 晚 了 半 个 小时 。', 'Aku terlambat setengah jam.'),
  ['晚 (wǎn) = terlambat/lambat: 晚了半个小时 = terlambat setengah jam.', 'Soal tersirat hitungan: jadwal + keterlambatan = waktu tiba yang baru.'])

# ===== Dialog 5: Harga taksi
q('小红 觉得 二 十 块 贵 吗 ？', ['觉得 太 贵 了', '觉得 不|bú 贵', '不|bù 知道', '不|bú 坐 车'], 1, 'tersirat: ia menganggap harganya tidak mahal',
  [('觉得太贵了 (jué de tài guì le) = merasa terlalu mahal. Salah: kalau terlalu mahal ia tidak akan naik; ia langsung berkata “好，我坐你的车”.', '太 贵 了 ， 我 不|bù 买 。', 'Terlalu mahal, aku tidak jadi beli.'),
   ('Benar (tersirat). Setelah mendengar “二十块” ia berkata “好，我坐你的车”. Tidak ada kalimat “tidak mahal”; kamu menyimpulkannya.', '二 十 块 ， 我 觉得 不|bú 贵 。', 'Dua puluh yuan, kurasa tidak mahal.'),
   ('不知道 (bù zhī dào) = tidak tahu. Salah: ia sudah memutuskan, berarti sudah menilai harganya.', '我 不|bù 知道 他 在 哪里 。', 'Aku tidak tahu dia ada di mana.'),
   ('不坐车 (bú zuò chē) = tidak naik. Salah: ia berkata “我坐你的车”, jadi ia naik.', '我 不|bú 坐 出租车 。', 'Aku tidak naik taksi.')],
  'Xiao Hong langsung berkata “好，我坐你的车”: ia setuju dengan harga dua puluh yuan. Jawaban benar: B.',
  ('三 十 块 ， 我 觉得 不|bú 贵 。', 'Tiga puluh yuan, kurasa tidak mahal.'),
  ['请问 (qǐng wèn) = permisi/boleh tanya; 多少钱 = berapa harganya. 先生 (xiān sheng) = Tuan/Bapak, sapaan sopan.', 'Soal tersirat: keputusan setelah mendengar harga (“好，我坐”) menunjukkan penilaiannya.'])

assert len(Q) == 20, len(Q)
GROUPS = [('s1', Q[0:5]), ('s2', Q[5:10]), ('s3', Q[10:15])] + [('d%d' % (i + 1), [Q[15 + i]]) for i in range(5)]
