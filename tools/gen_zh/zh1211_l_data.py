"""Data Listening-21 (Mandarin HSK 1, Jumat 11 Des 2026): tema Hobi dan Hewan Peliharaan. 3 cerita x 5 soal + 5 dialog singkat x 1 soal = 20 soal."""
from zh1211_l_lex import *

# ---------- CERITA ----------  (id, judul, kode penutur, deskripsi, [(kalimat dsl, terjemahan)])
STORIES = [
 ('s1', 'Kucing bernama Mimi', 'l', 'David bercerita tentang kucingnya yang suka menemaninya belajar.', [
  ('我 叫 大卫 ， 我 有 一|yì 只 猫 。', 'Aku bernama David, aku punya seekor kucing.'),
  ('它 叫 咪咪 ， 很 小 ， 也 很 漂亮 。', 'Namanya Mimi, kecil dan juga cantik.'),
  ('咪咪 喜欢 睡觉 ， 也 喜欢 玩 。', 'Mimi suka tidur dan juga suka bermain.'),
  ('星期 六 ， 我 在 家 写 汉字 ， 咪咪 坐 在 我 的 书 上 。', 'Hari Sabtu aku menulis huruf Mandarin di rumah, Mimi duduk di atas bukuku.'),
  ('我 说 ： “ 咪咪 ， 我 在 学习 ， 你 去 玩 吧 ！ ”', 'Aku berkata: “Mimi, aku sedang belajar, pergilah bermain!”'),
  ('它 不 去 ， 它 想 看 我 写 字 。', 'Dia tidak pergi, dia mau melihat aku menulis.'),
  ('我 很 高兴 ， 我 爱 咪咪 。', 'Aku sangat senang, aku sayang Mimi.'),
 ]),
 ('s2', 'Film hari Minggu', 'm', 'Xiao Hong dan temannya pergi menonton film di bioskop pada hari Minggu.', [
  ('星期天 ， 我 和 朋友 去 电影院 看 电影 。', 'Hari Minggu aku dan temanku pergi ke bioskop menonton film.'),
  ('朋友 叫 小王 ， 他 很 喜欢 看 电影 ， 我 也 喜欢 。', 'Temanku bernama Xiao Wang, dia sangat suka menonton film, aku juga suka.'),
  ('下午 两 点 ， 我们 到 电影院 。', 'Sore pukul dua, kami tiba di bioskop.'),
  ('电影 要 三 个 小时 ， 很 好看 ， 也 很 好玩儿 。', 'Filmnya memakan waktu tiga jam, sangat bagus dan juga seru.'),
  ('五 点 半 ， 我们 回 家 。', 'Pukul setengah enam kami pulang.'),
  ('小王 说 ： “ 我 想 明天 再 看 。 ”', 'Xiao Wang berkata: “Aku mau menonton lagi besok.”'),
  ('我 说 ： “ 好 ， 明天 我们 再 来 吧 ！ ”', 'Aku berkata: “Baik, besok kita datang lagi ya!”'),
 ]),
 ('s3', 'Adikku suka menyanyi', 'l', 'Xiao Li bercerita tentang adiknya yang suka bernyanyi dan ingin tampil di sekolah.', [
  ('我 叫 小李 ， 我 有 一|yí 个 妹妹 ， 她 十 岁 。', 'Aku bernama Xiao Li, aku punya seorang adik perempuan, dia berusia sepuluh tahun.'),
  ('她 很 喜欢 唱 歌 ， 星期天 晚上 在 房间 里 唱 。', 'Dia sangat suka bernyanyi, Minggu malam dia bernyanyi di kamar.'),
  ('她 唱 歌 的 时候 ， 爸爸 妈妈 都 在 外边 听 。', 'Saat dia bernyanyi, ayah dan ibu semuanya mendengarkan di luar.'),
  ('她 说 ： “ 哥哥 ， 明天 学校 有 唱 歌 ， 我 想 去 唱 。 ”', 'Dia berkata: “Kak, besok di sekolah ada acara menyanyi, aku mau ikut menyanyi.”'),
  ('她 说 ： “ 你 来 听 ， 好 吗 ？ ”', 'Dia berkata: “Kakak datang mendengarkan, ya?”'),
  ('我 说 ： “ 明天 我 没有 课 ， 好 ！ ”', 'Aku berkata: “Besok aku tidak ada kelas, baik!”'),
  ('晚上 ， 她 在 房间 唱 歌 ， 我 说 ： “ 再 唱 ， 再 唱 ！ ”', 'Malam itu dia bernyanyi di kamar, aku berkata: “Nyanyi lagi, nyanyi lagi!”'),
 ]),
]

# ---------- DIALOG ----------  m = wanita (sid 3), l = pria (sid 60)
DIALOGS = [
 ('d1', 'Di toko hewan', 'Seorang pembeli menanyakan harga seekor anjing.', [
  ('m', '小红', '请问 ， 我 想 买 一|yì 只 狗 ， 多少 钱 ？', 'Permisi, aku mau membeli seekor anjing, berapa harganya?'),
  ('l', '先生', '三 百 块 。', 'Tiga ratus yuan.'),
  ('m', '小红', '太 贵 了 ， 我 想 一下 。', 'Terlalu mahal, aku pikir dulu.'),
 ]),
 ('d2', 'Ajakan main ke rumah', 'Seorang teman mengajak temannya datang ke rumah.', [
  ('l', '小王', '小红 ， 星期天 来 我 家 玩 ， 好 吗 ？', 'Xiao Hong, hari Minggu datang bermain ke rumahku, mau?'),
  ('m', '小红', '对不起 ， 星期天 我 要 去 学校 。', 'Maaf, hari Minggu aku harus pergi ke sekolah.'),
  ('l', '小王', '好 ， 没事 。', 'Baik, tidak apa-apa.'),
 ]),
 ('d3', 'Adik sedang tidur', 'Ibu menegur anaknya yang sedang mendengarkan lagu.', [
  ('m', '妈妈', '小明 ， 你 在 做 什么 ？', 'Xiao Ming, kamu sedang apa?'),
  ('l', '小明', '我 在 听 歌 呢 。', 'Aku sedang mendengarkan lagu.'),
  ('m', '妈妈', '弟弟 在 睡觉 呢 。', 'Adikmu sedang tidur.'),
 ]),
 ('d4', 'Hobi masing-masing', 'Dua teman membicarakan hobi mereka.', [
  ('l', '小王', '小红 ， 你 喜欢 做 什么 ？', 'Xiao Hong, kamu suka melakukan apa?'),
  ('m', '小红', '我 喜欢 写 汉字 ， 也 喜欢 唱 歌 。', 'Aku suka menulis huruf Mandarin dan juga suka bernyanyi.'),
  ('l', '小王', '我 喜欢 玩 电脑 。', 'Aku suka main komputer.'),
 ]),
 ('d5', 'Kucing tidak mau makan', 'Seorang ayah dan putrinya membicarakan kucing mereka.', [
  ('l', '爸爸', '我们 的 猫 不 吃 饭 ， 怎么 了 ？', 'Kucing kita tidak mau makan, ada apa?'),
  ('m', '女儿', '它 今天 很 不 高兴 ， 也 不 玩 。', 'Hari ini dia tidak senang, dan juga tidak mau bermain.'),
  ('l', '爸爸', '我们 去 医院 吧 。', 'Ayo kita pergi ke rumah sakit (hewan).'),
 ]),
]

# ---------- SOAL ----------
Q = []


def q(qd, opts, ans, kind, why, right, ex2, tips):
    Q.append(dict(q=qd, opts=opts, ans=ans, kind=kind, why=why, right=right, ex2=ex2, tips=tips))


# ===== Cerita 1: Kucing bernama Mimi
q('大卫 有 什么 ？', ['一|yì 只 狗', '两 只 猫', '一|yì 只 猫', '一|yí 个 孩子'], 2, 'tersurat: hewan peliharaan David',
  [('一只狗 (yì zhī gǒu) = seekor anjing. Salah: hewan David adalah kucing (猫), bukan anjing (狗).', '我 朋友 有 一|yì 只 狗 。', 'Temanku punya seekor anjing.'),
   ('两只猫 (liǎng zhī māo) = dua ekor kucing. Salah: ia hanya punya satu ekor (一只).', '我 朋友 有 两 只 猫 。', 'Temanku punya dua ekor kucing.'),
   ('Benar. Kalimat pertama: “我有一只猫” (aku punya seekor kucing).', '我 有 一|yì 只 猫 。', 'Aku punya seekor kucing.'),
   ('一个孩子 (yí ge hái zi) = seorang anak. Tidak disebut dalam cerita; David bercerita tentang kucingnya.', '我 有 一|yí 个 孩子 。', 'Aku punya seorang anak.')],
  'Kalimat pertama: “我叫大卫，我有一只猫” (Wǒ jiào Dà wèi, wǒ yǒu yì zhī māo). Jawaban benar: C.',
  ('我 有 一|yì 只 猫 ， 它 很 漂亮 。', 'Aku punya seekor kucing, dia cantik.'),
  ['Penggolong hewan kecil: 只 (zhī). Hewan dihitung angka + 只 + hewan: 一只猫, 两只狗.', '有 + benda = punya; bedakan 猫 (māo, kucing) dan 狗 (gǒu, anjing).'])
q('咪咪 喜欢 做 什么 ？', ['睡觉 和 玩', '唱 歌', '看 电影', '写 字'], 0, 'tersurat: kesukaan kucing',
  [('Benar. “咪咪喜欢睡觉，也喜欢玩” (Mimi suka tidur dan juga suka bermain).', '咪咪 喜欢 睡觉 ， 也 喜欢 玩 。', 'Mimi suka tidur dan juga suka bermain.'),
   ('唱歌 (chàng gē) = bernyanyi. Tidak disebut; yang suka bernyanyi ada di cerita ke-3 (adik Xiao Li).', '她 喜欢 唱 歌 。', 'Dia suka bernyanyi.'),
   ('看电影 (kàn diàn yǐng) = menonton film. Tidak disebut untuk Mimi; menonton film ada di cerita ke-2.', '我 喜欢 看 电影 。', 'Aku suka menonton film.'),
   ('写字 (xiě zì) = menulis huruf. Itu kegiatan David, bukan kesukaan Mimi; Mimi hanya melihatnya menulis.', '我 在 家 写 字 。', 'Aku menulis huruf di rumah.')],
  'Kalimat ketiga: “咪咪喜欢睡觉，也喜欢玩” (Mī mī xǐ huan shuì jiào, yě xǐ huan wán). Jawaban benar: A.',
  ('我 喜欢 睡觉 ， 也 喜欢 玩 。', 'Aku suka tidur dan juga suka bermain.'),
  ['喜欢 + kata kerja = suka melakukan sesuatu: 喜欢睡觉, 喜欢玩.', '也 (yě) = juga, ditaruh sebelum kata kerja: 也喜欢玩.'])
q('星期 六 ， 大卫 在 家 做 什么 ？', ['看 电影', '写 汉字', '听 歌', '玩 电脑'], 1, 'tersurat: kegiatan David hari Sabtu',
  [('看电影 (kàn diàn yǐng) = menonton film. Tidak disebut untuk David; menonton film ada di cerita ke-2.', '星期天 我 看 电影 。', 'Hari Minggu aku menonton film.'),
   ('Benar. “星期六，我在家写汉字” (hari Sabtu aku menulis huruf Mandarin di rumah).', '星期 六 我 在 家 写 汉字 。', 'Hari Sabtu aku menulis huruf Mandarin di rumah.'),
   ('听歌 (tīng gē) = mendengarkan lagu. Tidak disebut dalam cerita ini.', '我 喜欢 听 歌 。', 'Aku suka mendengarkan lagu.'),
   ('玩电脑 (wán diàn nǎo) = main komputer. Tidak disebut dalam cerita ini.', '他 在 家 玩 电脑 。', 'Dia di rumah main komputer.')],
  'Kalimat keempat: “星期六，我在家写汉字，咪咪坐在我的书上” (Xīng qī liù, wǒ zài jiā xiě hàn zì…). Jawaban benar: B.',
  ('我 在 家 写 汉字 。', 'Aku menulis huruf Mandarin di rumah.'),
  ['在 + tempat + kata kerja: 在家写汉字 = menulis di rumah (tempat sebelum kata kerja).', '写 (xiě) = menulis; 汉字 (hàn zì) = huruf Mandarin.'])
q('咪咪 喜欢 大卫 吗 ？', ['喜欢 他', '不 喜欢 他', '不 在 家', '在 外边 玩'], 0, 'tersirat: kucing mau menemani David',
  [('Benar (tersirat). David menyuruhnya pergi bermain, tetapi “它不去，它想看我写字” (dia tidak pergi, dia mau melihat aku menulis). Tidak ada kalimat “Mimi menyukai David”; kamu menyimpulkannya dari sikapnya.', '它 喜欢 我 。', 'Dia menyukaiku.'),
   ('不喜欢他 (bù xǐ huan tā) = tidak suka padanya. Salah: kalau tidak suka, Mimi akan pergi bermain sendiri, bukan tinggal untuk melihat David.', '我 不 喜欢 他 。', 'Aku tidak suka dia.'),
   ('不在家 (bú zài jiā) = tidak ada di rumah. Salah: Mimi duduk di atas buku David di rumah.', '他 不 在 家 。', 'Dia tidak ada di rumah.'),
   ('在外边玩 (zài wài bian wán) = bermain di luar. Salah: David menyuruhnya bermain, tetapi ia tidak pergi.', '孩子 在 外边 玩 。', 'Anak itu bermain di luar.')],
  'David menyuruh Mimi pergi bermain, tetapi “它不去，它想看我写字” (Tā bú qù, tā xiǎng kàn wǒ xiě zì): ia memilih tinggal bersama David. Jawaban benar: A.',
  ('它 不 去 ， 它 想 看 我 。', 'Dia tidak pergi, dia mau melihat aku.'),
  ['Soal tersirat: tingkah laku menunjukkan perasaan; tinggal menemani artinya suka.', '想 + kata kerja = ingin melakukan: 它想看我写字.'])
q('星期 六 ， 大卫 去 玩 了 吗 ？', ['去 看 电影 了', '去 商店 了', '去 朋友 家 了', '没 去 ， 他 在 家'], 3, 'tersirat: David tinggal di rumah',
  [('去看电影了 (qù kàn diàn yǐng le) = pergi menonton film. Salah: hari Sabtu ia di rumah menulis huruf; menonton film adalah kegiatan cerita ke-2.', '他 去 看 电影 了 。', 'Dia pergi menonton film.'),
   ('去商店了 (qù shāng diàn le) = pergi ke toko. Tidak disebut dalam cerita.', '我 去 商店 买 东西 了 。', 'Aku pergi ke toko membeli barang.'),
   ('去朋友家了 (qù péng you jiā le) = pergi ke rumah teman. Tidak disebut dalam cerita.', '我 去 朋友 家 玩 了 。', 'Aku pergi bermain ke rumah teman.'),
   ('Benar (tersirat). “星期六，我在家写汉字…我在学习”: ia seharian di rumah belajar. Tidak ada kalimat “aku tidak pergi bermain”; kamu menyimpulkannya.', '我 没 去 玩 ， 我 在 家 学习 。', 'Aku tidak pergi bermain, aku belajar di rumah.')],
  'Hari Sabtu ia “在家写汉字” dan “我在学习” (Wǒ zài xué xí): ia tinggal di rumah. Jawaban benar: D.',
  ('我 没 去 玩 ， 我 在 家 。', 'Aku tidak pergi bermain, aku di rumah.'),
  ['Soal tersirat: tempat yang disebut (在家) menyingkirkan tempat lain.', '没 + kata kerja = tidak/belum melakukan: 没去.'])

# ===== Cerita 2: Film hari Minggu
q('星期天 ， 小红 和 朋友 去 哪儿 ？', ['商店', '学校', '电影院', '医院'], 2, 'tersurat: tujuan hari Minggu',
  [('商店 (shāng diàn) = toko. Tidak disebut dalam cerita ini.', '我 去 商店 买 东西 。', 'Aku pergi ke toko membeli barang.'),
   ('学校 (xué xiào) = sekolah. Tidak disebut dalam cerita ini.', '我 去 学校 学习 。', 'Aku pergi ke sekolah belajar.'),
   ('Benar. “星期天，我和朋友去电影院看电影” (Minggu aku dan teman pergi ke bioskop menonton film).', '我们 去 电影院 看 电影 。', 'Kami pergi ke bioskop menonton film.'),
   ('医院 (yī yuàn) = rumah sakit. Tidak disebut dalam cerita ini.', '妈妈 在 医院 工作 。', 'Ibu bekerja di rumah sakit.')],
  'Kalimat pertama: “星期天，我和朋友去电影院看电影” (Xīng qī tiān, wǒ hé péng you qù diàn yǐng yuàn kàn diàn yǐng). Jawaban benar: C.',
  ('星期天 我 去 电影院 。', 'Hari Minggu aku pergi ke bioskop.'),
  ['去 + tempat = pergi ke tempat itu: 去电影院. 电影院 = 电影 (film) + 院 (gedung).', '和 (hé) = dan/dengan: 我和朋友 = aku dan temanku.'])
q('他们 几 点 到 电影院 ？', ['一 点', '两 点', '三 点', '五 点 半'], 1, 'tersurat: jam tiba',
  [('一点 (yī diǎn) = pukul satu. Tidak disebut; hati-hati dengan 两 (liǎng) yang dibaca “dua”.', '我 一 点 吃 午饭 。', 'Aku makan siang pukul satu.'),
   ('Benar. “下午两点，我们到电影院” (sore pukul dua kami tiba di bioskop). Jam dengan angka dua memakai 两点, bukan 二点.', '下午 两 点 ， 我们 到 学校 。', 'Sore pukul dua kami tiba di sekolah.'),
   ('三点 (sān diǎn) = pukul tiga. Angka 三 muncul sebagai lama film (三个小时), bukan jam tiba.', '电影 要 三 个 小时 。', 'Filmnya tiga jam.'),
   ('五点半 (wǔ diǎn bàn) = pukul setengah enam. Itu jam mereka pulang (五点半，我们回家), bukan jam tiba.', '五 点 半 ， 我们 回 家 。', 'Pukul setengah enam kami pulang.')],
  'Kalimat ketiga: “下午两点，我们到电影院” (Xià wǔ liǎng diǎn, wǒ men dào diàn yǐng yuàn). Jawaban benar: B.',
  ('我们 下午 两 点 到 家 。', 'Kami tiba di rumah pukul dua sore.'),
  ['Jam “dua” = 两点 (liǎng diǎn), bukan 二点. 到 (dào) = tiba/sampai.', 'Tiga angka berbeda muncul: 两点 (tiba), 三个小时 (lama film), 五点半 (pulang).'])
q('电影 要 几 个 小时 ？', ['两 个 小时', '四 个 小时', '半 个 小时', '三 个 小时'], 3, 'tersurat: lama film',
  [('两个小时 (liǎng ge xiǎo shí) = dua jam. Salah: dua adalah jam tiba (两点), bukan lama film.', '我 学习 两 个 小时 。', 'Aku belajar dua jam.'),
   ('四个小时 (sì ge xiǎo shí) = empat jam. Tidak disebut dalam cerita.', '火车 要 四 个 小时 。', 'Perjalanan kereta empat jam.'),
   ('半个小时 (bàn ge xiǎo shí) = setengah jam. Tidak disebut; filmnya jauh lebih lama.', '我 做饭 要 半 个 小时 。', 'Aku memasak setengah jam.'),
   ('Benar. “电影要三个小时” (filmnya memakan waktu tiga jam).', '电影 要 三 个 小时 。', 'Filmnya tiga jam.')],
  'Kalimat keempat: “电影要三个小时，很好看，也很好玩儿” (Diàn yǐng yào sān ge xiǎo shí…). Jawaban benar: D.',
  ('这 个 电影 要 三 个 小时 。', 'Film ini memakan waktu tiga jam.'),
  ['要 + lama waktu = memerlukan waktu sekian: 要三个小时.', '小时 (xiǎo shí) = jam sebagai lama waktu; jam pukul memakai 点.'])
q('小王 喜欢 这 个 电影 吗 ？', ['不 喜欢', '喜欢', '不 知道', '不 想 看 电影'], 1, 'tersirat: ia ingin menonton lagi',
  [('不喜欢 (bù xǐ huan) = tidak suka. Salah: ia ingin menontonnya lagi besok.', '我 不 喜欢 看 电视 。', 'Aku tidak suka menonton televisi.'),
   ('Benar (tersirat). Xiao Wang berkata “我想明天再看” (aku mau menonton lagi besok). Tidak ada kalimat “aku suka film ini”; orang tidak ingin menonton ulang film yang tidak ia suka.', '我 很 喜欢 这 个 电影 。', 'Aku sangat suka film ini.'),
   ('不知道 (bù zhī dào) = tidak tahu. Salah: jelas ia ingin menonton lagi, jadi ia sudah punya penilaian.', '我 不 知道 。', 'Aku tidak tahu.'),
   ('不想看电影 (bù xiǎng kàn diàn yǐng) = tidak mau menonton film. Berlawanan dengan cerita: ia “很喜欢看电影”.', '我 不 想 看 电影 。', 'Aku tidak mau menonton film.')],
  'Xiao Wang berkata “我想明天再看” (Wǒ xiǎng míng tiān zài kàn): ingin menonton lagi berarti suka. Jawaban benar: B.',
  ('我 想 再 看 一|yí 个 电影 。', 'Aku ingin menonton satu film lagi.'),
  ['Soal tersirat: keinginan mengulang menunjukkan rasa suka.', '再 (zài) + kata kerja = melakukan lagi: 再看, 再来.'])
q('明天 他们 会 做 什么 ？', ['在 家 睡觉', '去 学校', '再 去 看 电影', '去 医院'], 2, 'tersirat: rencana besok',
  [('在家睡觉 (zài jiā shuì jiào) = tidur di rumah. Tidak disebut dalam cerita.', '我 在 家 睡觉 。', 'Aku tidur di rumah.'),
   ('去学校 (qù xué xiào) = pergi ke sekolah. Tidak disebut dalam cerita.', '明天 我 去 学校 。', 'Besok aku pergi ke sekolah.'),
   ('Benar (tersirat). Xiao Hong berkata “明天我们再来吧” (besok kita datang lagi ya): datang lagi ke bioskop untuk menonton film. Kata “电影院” tidak diulang; kamu menyimpulkannya dari 再来.', '明天 我们 再 去 看 电影 。', 'Besok kita pergi menonton film lagi.'),
   ('去医院 (qù yī yuàn) = pergi ke rumah sakit. Tidak disebut dalam cerita.', '他 去 医院 看病 。', 'Dia pergi ke rumah sakit berobat.')],
  'Xiao Wang ingin menonton lagi dan Xiao Hong menjawab “明天我们再来吧” (Míng tiān wǒ men zài lái ba): besok mereka kembali ke bioskop. Jawaban benar: C.',
  ('明天 我们 再 来 吧 。', 'Besok kita datang lagi ya.'),
  ['Soal tersirat: 再来 = datang lagi ke tempat yang sama.', '…吧 (ba) mengajak atau menyetujui usul: 好，再来吧！'])

# ===== Cerita 3: Adikku suka menyanyi
q('妹妹 今年 几 岁 ？', ['八 岁', '九 岁', '十 岁', '十 二 岁'], 2, 'tersurat: umur adik',
  [('八岁 (bā suì) = delapan tahun. Tidak disebut; yang disebut sepuluh.', '我 儿子 八 岁 。', 'Putraku berumur delapan tahun.'),
   ('九岁 (jiǔ suì) = sembilan tahun. Tidak disebut; yang disebut sepuluh.', '她 九 岁 。', 'Dia berumur sembilan tahun.'),
   ('Benar. “她十岁” (dia berusia sepuluh tahun).', '我 妹妹 十 岁 。', 'Adik perempuanku berumur sepuluh tahun.'),
   ('十二岁 (shí èr suì) = dua belas tahun. Salah: 十 (sepuluh) dan 十二 mudah tertukar; yang disebut 十岁.', '我 哥哥 十 二 岁 。', 'Kakak laki-lakiku berumur dua belas tahun.')],
  'Kalimat pertama: “我有一个妹妹，她十岁” (Wǒ yǒu yí ge mèi mei, tā shí suì). Jawaban benar: C.',
  ('我 妹妹 今年 十 岁 。', 'Adik perempuanku tahun ini berumur sepuluh tahun.'),
  ['Umur: angka + 岁 (suì). Tanya: 几岁？ (untuk anak kecil) atau 多大？', 'Dengarkan 十 (shí) dan 四 (sì): mudah tertukar.'])
q('妹妹 什么 时候 在 房间 唱 歌 ？', ['星期天 晚上', '星期 六 下午', '明天 早上', '中午'], 0, 'tersurat: waktu menyanyi di kamar',
  [('Benar. “星期天晚上在房间里唱” (Minggu malam dia bernyanyi di kamar).', '星期天 晚上 她 在 房间 唱 歌 。', 'Minggu malam dia bernyanyi di kamar.'),
   ('星期六下午 (xīng qī liù xià wǔ) = Sabtu sore. Tidak disebut; Sabtu adalah hari David di cerita 1.', '星期 六 下午 我 在 家 。', 'Sabtu sore aku di rumah.'),
   ('明天早上 (míng tiān zǎo shang) = besok pagi. Tidak disebut; yang disebut besok adalah acara di sekolah.', '明天 早上 我 去 学校 。', 'Besok pagi aku pergi ke sekolah.'),
   ('中午 (zhōng wǔ) = siang hari. Tidak disebut dalam cerita.', '中午 我 吃 午饭 。', 'Siang aku makan siang.')],
  'Kalimat kedua: “星期天晚上在房间里唱” (Xīng qī tiān wǎn shang zài fáng jiān lǐ chàng). Jawaban benar: A.',
  ('她 星期天 在 房间 里 唱 歌 。', 'Hari Minggu dia bernyanyi di dalam kamar.'),
  ['Urutan: waktu + tempat + kata kerja: 星期天晚上 + 在房间 + 唱.', '里 (lǐ) = di dalam: 房间里 = di dalam kamar.'])
q('妹妹 想 在 哪儿 唱 歌 ？', ['在 家', '在 学校', '在 商店', '在 电影院'], 1, 'tersurat: tempat acara menyanyi',
  [('在家 (zài jiā) = di rumah. Di rumah ia sudah biasa bernyanyi; yang ingin ia lakukan besok di sekolah.', '我 在 家 唱 歌 。', 'Aku bernyanyi di rumah.'),
   ('Benar. “明天学校有唱歌，我想去唱” (besok di sekolah ada acara menyanyi, aku mau ikut menyanyi).', '我 想 在 学校 唱 歌 。', 'Aku mau bernyanyi di sekolah.'),
   ('在商店 (zài shāng diàn) = di toko. Tidak disebut dalam cerita.', '我 在 商店 买 东西 。', 'Aku membeli barang di toko.'),
   ('在电影院 (zài diàn yǐng yuàn) = di bioskop. Tidak disebut; bioskop ada di cerita ke-2.', '我们 在 电影院 看 电影 。', 'Kami menonton film di bioskop.')],
  'Kalimat keempat: “明天学校有唱歌，我想去唱” (Míng tiān xué xiào yǒu chàng gē, wǒ xiǎng qù chàng). Jawaban benar: B.',
  ('学校 有 唱 歌 ， 我 想 去 。', 'Di sekolah ada acara menyanyi, aku mau pergi.'),
  ['有 + kegiatan = ada acara/kegiatan: 学校有唱歌.', '想 + 去 + kata kerja = ingin pergi melakukan sesuatu: 想去唱.'])
q('明天 小李 会 做 什么 ？', ['在 家 睡觉', '去 学校 听 妹妹 唱 歌', '去 公司 工作', '去 看 电影'], 1, 'tersirat: ia akan menonton penampilan adik',
  [('在家睡觉 (zài jiā shuì jiào) = tidur di rumah. Salah: ia sudah menyetujui ajakan adiknya.', '我 在 家 睡觉 。', 'Aku tidur di rumah.'),
   ('Benar (tersirat). Adik minta “你来听，好吗？” dan ia menjawab “明天我没有课，好！”: besok ia tidak ada kelas, jadi ia akan datang. Tempatnya tidak diulang; kamu menyimpulkannya dari 学校有唱歌.', '明天 我 去 学校 听 歌 。', 'Besok aku pergi ke sekolah mendengarkan lagu.'),
   ('去公司工作 (qù gōng sī gōng zuò) = pergi bekerja ke kantor. Salah: Xiao Li masih punya kelas (kata 课), bukan pekerja; hari itu ia tidak ada kelas.', '他 去 公司 工作 。', 'Dia pergi bekerja ke kantor.'),
   ('去看电影 (qù kàn diàn yǐng) = pergi menonton film. Tidak disebut dalam cerita ini.', '我们 去 看 电影 。', 'Kami pergi menonton film.')],
  'Adik: “你来听，好吗？” Kakak: “明天我没有课，好！” (Míng tiān wǒ méi yǒu kè, hǎo!): ia setuju datang. Jawaban benar: B.',
  ('明天 我 没有 课 ， 我 去 听 。', 'Besok aku tidak ada kelas, aku pergi mendengarkan.'),
  ['Soal tersirat: alasan (tidak ada kelas) + jawaban “好” = ia akan datang.', '没有 + benda = tidak punya/tidak ada: 没有课.'])
q('小李 觉得 妹妹 的 歌 怎么样 ？', ['不 好听', '很 好听', '很 贵', '很 忙'], 1, 'tersirat: ia minta dinyanyikan lagi',
  [('不好听 (bù hǎo tīng) = tidak enak didengar. Salah: orang yang tidak suka tidak akan meminta “再唱” (nyanyi lagi).', '这 个 歌 不 好听 。', 'Lagu ini tidak enak didengar.'),
   ('Benar (tersirat). Ia berkata “再唱，再唱！” (nyanyi lagi, nyanyi lagi!). Tidak ada kata “好听” di kalimat itu; kamu menyimpulkan dari permintaannya.', '这 个 歌 很 好听 。', 'Lagu ini sangat enak didengar.'),
   ('很贵 (hěn guì) = sangat mahal. Tidak ada hubungannya dengan lagu dalam cerita.', '这 个 很 贵 。', 'Ini sangat mahal.'),
   ('很忙 (hěn máng) = sangat sibuk. Salah: soal menanyakan penilaian atas lagu, bukan kesibukan.', '我 今天 很 忙 。', 'Hari ini aku sangat sibuk.')],
  'Ia berkata “再唱，再唱！” (Zài chàng, zài chàng!): meminta menyanyi lagi berarti lagunya enak didengar. Jawaban benar: B.',
  ('她 的 歌 很 好听 ， 我 爱 听 。', 'Lagunya enak didengar, aku suka mendengarkan.'),
  ['Soal tersirat: permintaan “lagi” menunjukkan penilaian positif.', '好听 (hǎo tīng) = enak didengar; 好 + kata kerja = enak untuk dilakukan.'])

# ===== Dialog 1-5 (satu soal per dialog)
q('狗 多少 钱 ？', ['一 百 块', '两 百 块', '三 百 块', '五 百 块'], 2, 'tersurat: harga anjing',
  [('一百块 (yì bǎi kuài) = seratus yuan. Tidak disebut dalam dialog.', '这 本 书 一|yì 百 块 。', 'Buku ini seratus yuan.'),
   ('两百块 (liǎng bǎi kuài) = dua ratus yuan. Tidak disebut dalam dialog.', '这 个 两 百 块 。', 'Ini dua ratus yuan.'),
   ('Benar. Penjual menjawab “三百块” (tiga ratus yuan).', '狗 三 百 块 。', 'Anjingnya tiga ratus yuan.'),
   ('五百块 (wǔ bǎi kuài) = lima ratus yuan. Tidak disebut dalam dialog.', '这 个 五 百 块 。', 'Ini lima ratus yuan.')],
  'Penjual berkata “三百块” (Sān bǎi kuài): tiga ratus yuan. Jawaban benar: C.',
  ('这 只 狗 三 百 块 。', 'Anjing ini tiga ratus yuan.'),
  ['多少钱？ = berapa harganya? Jawab: angka + 块 (kuài, yuan).', '太 + sifat + 了 = terlalu …: 太贵了 (terlalu mahal).'])
q('小红 星期天 会 去 小王 家 吗 ？', ['会 去', '不 会 去', '在 家 睡觉', '去 他 家 学习'], 1, 'tersirat: Xiao Hong menolak ajakan',
  [('会去 (huì qù) = akan pergi. Salah: ia berkata “对不起” dan harus pergi ke sekolah.', '我 明天 会 去 。', 'Besok aku akan pergi.'),
   ('Benar (tersirat). “对不起，星期天我要去学校” (maaf, hari Minggu aku harus pergi ke sekolah). Ia tidak berkata “aku tidak datang”, tetapi permintaan maaf dan jadwal di sekolah berarti menolak.', '我 星期天 不 去 。', 'Hari Minggu aku tidak pergi.'),
   ('在家睡觉 (zài jiā shuì jiào) = tidur di rumah. Tidak disebut dalam dialog; ia akan ke sekolah.', '我 在 家 睡觉 。', 'Aku tidur di rumah.'),
   ('去他家学习 (qù tā jiā xué xí) = belajar di rumahnya. Tidak disebut; ajakan Xiao Wang untuk bermain, dan ia menolak.', '我们 在 他 家 学习 。', 'Kami belajar di rumahnya.')],
  'Jawaban Xiao Hong: “对不起，星期天我要去学校” (Duì bu qǐ, xīng qī tiān wǒ yào qù xué xiào): menolak ajakan. Jawaban benar: B.',
  ('对不起 ， 我 不 去 。', 'Maaf, aku tidak pergi.'),
  ['Soal tersirat: 对不起 + alasan = penolakan sopan.', '要 + kata kerja = harus/akan melakukan: 要去学校.'])
q('妈妈 想 小明 怎么 做 ？', ['不要 听 歌 了', '听 歌 吧', '去 睡觉', '去 做饭'], 0, 'tersirat: ibu meminta ia berhenti memutar lagu',
  [('Benar (tersirat). Ibu tidak berkata “jangan mendengarkan lagu”; ia hanya berkata “弟弟在睡觉呢” (adikmu sedang tidur), tetapi maksudnya: jangan berisik, berhenti dulu.', '不要 听 歌 了 。', 'Jangan mendengarkan lagu lagi.'),
   ('听歌吧 (tīng gē ba) = dengarkan saja lagunya. Salah: ibu menyebut adik yang sedang tidur, bukan mengizinkan.', '你 听 歌 吧 。', 'Dengarkan saja lagunya.'),
   ('去睡觉 (qù shuì jiào) = pergi tidur. Salah: yang sedang tidur adalah adik, bukan Xiao Ming.', '弟弟 在 睡觉 。', 'Adik sedang tidur.'),
   ('去做饭 (qù zuò fàn) = pergi memasak. Tidak disebut dalam dialog.', '妈妈 在 家 做饭 。', 'Ibu memasak di rumah.')],
  'Ibu menyebut “弟弟在睡觉呢” (Dì di zài shuì jiào ne): maksudnya agar Xiao Ming tidak membuat suara. Jawaban benar: A.',
  ('弟弟 在 睡觉 ， 不要 听 歌 。', 'Adik sedang tidur, jangan mendengarkan lagu.'),
  ['Soal tersirat: kalimat “fakta” sering berarti permintaan halus.', '不要 + kata kerja = jangan …; 在…呢 = sedang … .'])
q('谁 喜欢 玩 电脑 ？', ['小王', '小红', '妈妈', '老师'], 0, 'tersurat: pemilik hobi komputer',
  [('Benar. Xiao Wang berkata “我喜欢玩电脑” (aku suka main komputer).', '我 喜欢 玩 电脑 。', 'Aku suka main komputer.'),
   ('小红 (Xiǎo hóng) menyukai menulis huruf dan bernyanyi (写汉字、唱歌), bukan main komputer.', '我 喜欢 写 汉字 。', 'Aku suka menulis huruf Mandarin.'),
   ('妈妈 (mā ma) = ibu. Tidak muncul dalam dialog ini.', '妈妈 在 家 做饭 。', 'Ibu memasak di rumah.'),
   ('老师 (lǎo shī) = guru. Tidak muncul dalam dialog ini.', '老师 喜欢 唱 歌 。', 'Guru suka bernyanyi.')],
  'Kalimat terakhir: “我喜欢玩电脑” (Wǒ xǐ huan wán diàn nǎo), diucapkan Xiao Wang. Jawaban benar: A.',
  ('他 喜欢 玩 电脑 。', 'Dia suka main komputer.'),
  ['谁 (shéi) = siapa. Cari tahu siapa yang mengucapkan kalimat itu.', '喜欢 + kata kerja: 喜欢写, 喜欢唱, 喜欢玩.'])
q('爸爸 觉得 猫 怎么样 ？', ['生病 了', '很 漂亮', '很 高兴', '太 小 了'], 0, 'tersirat: ayah mengira kucing sakit',
  [('Benar (tersirat). Kucing tidak makan, tidak senang, dan tidak mau bermain; ayah berkata “我们去医院吧” (ayo ke rumah sakit). Tidak ada kata “sakit”; kamu menyimpulkannya.', '猫 生病 了 。', 'Kucingnya sakit.'),
   ('很漂亮 (hěn piào liang) = sangat cantik. Salah: tidak ada yang menilai penampilannya.', '这 只 猫 很 漂亮 。', 'Kucing ini cantik.'),
   ('很高兴 (hěn gāo xìng) = sangat senang. Berlawanan: putrinya berkata “很不高兴” (tidak senang).', '我 今天 很 高兴 。', 'Hari ini aku sangat senang.'),
   ('太小了 (tài xiǎo le) = terlalu kecil. Tidak disebut dalam dialog.', '这 个 太 小 了 。', 'Ini terlalu kecil.')],
  'Kucing tidak makan dan tidak mau bermain, lalu ayah berkata “我们去医院吧” (Wǒ men qù yī yuàn ba): ia mengira kucing sakit. Jawaban benar: A.',
  ('猫 不 吃 饭 ， 生病 了 。', 'Kucing tidak mau makan, sakit.'),
  ['Soal tersirat: pergi ke 医院 berarti ada yang sakit (生病).', '怎么了？ = ada apa? / kenapa?'])

assert len(Q) == 20, len(Q)
GROUPS = [('s1', Q[0:5]), ('s2', Q[5:10]), ('s3', Q[10:15])] + [('d%d' % (i + 1), [Q[15 + i]]) for i in range(5)]
