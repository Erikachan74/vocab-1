"""Data Listening-15 (Mandarin HSK 1, Selasa 8 Des 2026): tema Tempat dan Arah. 3 cerita x 5 soal + 5 dialog singkat x 1 soal = 20 soal."""
from zh1208_l_lex import *

# ---------- CERITA ----------  (id, judul, kode penutur, deskripsi, [(kalimat dsl, terjemahan)])
STORIES = [
 ('s1', 'Hari Sabtu di toko buku', 'l', 'Xiao Li berjalan ke toko buku untuk membeli buku, lalu ditelepon kakaknya.', [
  ('今天 是 星期六 ， 我 不|bú 在 学校 。', 'Hari ini hari Sabtu, aku tidak ada di sekolah.'),
  ('我 在 书店 ， 书店 在 学校 前边 。', 'Aku ada di toko buku; toko buku itu ada di depan sekolah.'),
  ('我 想 买 一|yì 本 汉语 书 ， 这 本 书 太 贵 了 。', 'Aku mau membeli sebuah buku bahasa Mandarin, tetapi buku ini terlalu mahal.'),
  ('书店 后边 有 一|yì 家 商店 ， 我 去 商店 买 了 水 。', 'Di belakang toko buku ada sebuah toko; aku pergi ke toko itu dan membeli air.'),
  ('哥哥 给 我 打电话 ： “ 你 在 哪儿 ？ ”', 'Kakak menelepon aku: “Kamu ada di mana?”'),
  ('我 说 ： “ 我 在 商店 里 。 ”', 'Aku menjawab: “Aku ada di dalam toko.”'),
  ('哥哥 说 ： “ 我 做 了 饭 ， 你 回 家 吃 吧 。 ”', 'Kakak berkata: “Aku sudah memasak, pulanglah makan.”'),
  ('我 说 ： “ 好 ， 我 现在 回 家 。 ”', 'Aku menjawab: “Baik, aku pulang sekarang.”'),
 ]),
 ('s2', 'Ibu sakit', 'm', 'Xiao Hong dipanggil pulang dari sekolah karena ibunya sakit, lalu ke rumah sakit.', [
  ('我 叫 小红 ， 今天 我 在 学校 上课 。', 'Aku bernama Xiao Hong, hari ini aku belajar di sekolah.'),
  ('老师 说 ： “ 小红 ， 你 爸爸 打电话 ， 妈妈 生病 了 ， 你 回 家 吧 。 ”', 'Guru berkata: “Xiao Hong, ayahmu menelepon, ibu sakit, pulanglah.”'),
  ('我 坐 出租车 回 家 。', 'Aku naik taksi pulang ke rumah.'),
  ('爸爸 在 家 里 。', 'Ayah ada di dalam rumah.'),
  ('他 说 ： “ 我们 去 医院 吧 。 医院 在 我们 家 前边 。 ”', 'Katanya: “Ayo kita ke rumah sakit. Rumah sakit ada di depan rumah kita.”'),
  ('医生 说 ： “ 没事 ， 你 回 家 休息 ， 多 喝 水 。 ”', 'Dokter berkata: “Tidak apa-apa, pulanglah beristirahat dan banyak minum air.”'),
  ('妈妈 说 ： “ 谢谢 你 ， 医生 。 ” 我 很 高兴 。', 'Ibu berkata: “Terima kasih, Dokter.” Aku sangat senang.'),
 ]),
 ('s3', 'Janji nonton film', 'l', 'Pak Wang menunggu temannya di depan bioskop, tetapi temannya masih di tempat lain.', [
  ('星期六 下午 ， 我 和 朋友 想 去 电影院 看 电影 。', 'Sabtu sore, aku dan temanku mau pergi ke bioskop menonton film.'),
  ('电影院 在 商店 后边 。', 'Bioskop ada di belakang toko.'),
  ('我 两 点 到 了 ， 我 在 电影院 外边 。', 'Aku sampai jam dua, aku ada di luar bioskop.'),
  ('朋友 没 在 那儿 。', 'Temanku tidak ada di sana.'),
  ('我 给 他 打电话 ： “ 你 在 哪儿 ？ ”', 'Aku meneleponnya: “Kamu ada di mana?”'),
  ('他 说 ： “ 对不起 ， 我 在 书店 里 ， 我 在 看 书 。 ”', 'Dia berkata: “Maaf, aku ada di dalam toko buku, aku sedang membaca buku.”'),
  ('我 说 ： “ 没关系 ， 电影 两 点 半 ， 你 现在 来 吧 。 ”', 'Aku berkata: “Tidak apa-apa, filmnya jam dua setengah, datanglah sekarang.”'),
  ('他 说 ： “ 好 ！ 我 现在 去 。 ”', 'Dia berkata: “Baik! Aku berangkat sekarang.”'),
 ]),
]

# ---------- DIALOG ----------  m = wanita (sid 3), l = pria (sid 60)
DIALOGS = [
 ('d1', 'Mencari ponsel', 'Di rumah, ibu mencari ponselnya.', [
  ('m', '妈妈', '小明 ， 我 的 手机 在 哪儿 ？', 'Xiao Ming, ponselku ada di mana?'),
  ('l', '小明', '在 桌子 上 。 你 看 ， 在 那儿 。', 'Ada di atas meja. Lihat, di sana.'),
  ('m', '妈妈', '好 ， 谢谢 你 。', 'Baik, terima kasih ya.'),
 ]),
 ('d2', 'Bertanya arah ke supermarket', 'Di jalan, seorang pria bertanya.', [
  ('l', '王先生', '请问 ， 超市 在 哪儿 ？', 'Permisi, supermarket ada di mana?'),
  ('m', '小红', '你 看 ， 在 那个 商店 后边 。', 'Lihat, ada di belakang toko itu.'),
  ('l', '王先生', '谢谢 ！', 'Terima kasih!'),
  ('m', '小红', '不客气 。', 'Sama-sama.'),
 ]),
 ('d3', 'Buku yang tertinggal', 'Di kelas, guru menanyakan buku.', [
  ('m', '老师', '小明 ， 你 的 书 在 哪儿 ？', 'Xiao Ming, bukumu ada di mana?'),
  ('l', '小明', '对不起 ， 老师 ， 我 的 书 在 家 里 。', 'Maaf, Bu Guru, bukuku ada di dalam rumah.'),
  ('m', '老师', '没关系 ， 你 看 我 的 吧 。', 'Tidak apa-apa, lihat punyaku saja.'),
 ]),
 ('d4', 'Ajakan ke bioskop', 'Dua teman membuat rencana akhir pekan.', [
  ('l', '小明', '星期六 我 想 去 电影院 ， 你 去 吗 ？', 'Hari Sabtu aku mau ke bioskop, kamu ikut?'),
  ('m', '小红', '对不起 ， 我 星期六 在 家 学习 。', 'Maaf, hari Sabtu aku belajar di rumah.'),
  ('l', '小明', '没关系 ， 再见 ！', 'Tidak apa-apa, sampai jumpa!'),
 ]),
 ('d5', 'Mencari taksi', 'Di dekat rumah sakit, seorang wanita mencari taksi.', [
  ('m', '小红', '请问 ， 这儿 有 出租车 吗 ？', 'Permisi, apakah di sini ada taksi?'),
  ('l', '王先生', '这儿 没有 。 医院 前边 有 。', 'Di sini tidak ada. Di depan rumah sakit ada.'),
  ('m', '小红', '好 ， 谢谢 。 我 现在 去 那儿 。', 'Baik, terima kasih. Aku ke sana sekarang.'),
 ]),
]

# ---------- SOAL ----------
Q = []


def q(qd, opts, ans, kind, why, right, ex2, tips):
    Q.append(dict(q=qd, opts=opts, ans=ans, kind=kind, why=why, right=right, ex2=ex2, tips=tips))


# ===== Cerita 1: Xiao Li di toko buku
q('书店 在 哪儿 ？', ['学校 前边', '学校 后边', '商店 前边', '学校 里'], 0, 'tersurat: letak toko buku',
  [('Benar. Xiao Li berkata “书店在学校前边” (toko buku ada di depan sekolah).', '商店 在 医院 前边 。', 'Toko ada di depan rumah sakit.'),
   ('学校后边 (xué xiào hòu bian) = di belakang sekolah. Arahnya terbalik: yang disebut 前边 (depan), bukan 后边 (belakang).', '医院 在 学校 后边 。', 'Rumah sakit ada di belakang sekolah.'),
   ('商店前边 (shāng diàn qián bian) = di depan toko. Salah acuan: letak toko buku diukur dari sekolah, bukan dari toko. Toko justru yang ada di belakang toko buku (书店后边有一家商店).', '我 在 商店 前边 。', 'Aku ada di depan toko.'),
   ('学校里 (xué xiào lǐ) = di dalam sekolah. Cerita berkata “在学校前边”, yaitu di depan sekolah, bukan di dalamnya.', '书 在 学校 里 。', 'Bukunya ada di dalam sekolah.')],
  'Xiao Li berkata “我在书店，书店在学校前边” (Wǒ zài shū diàn, shū diàn zài xué xiào qián bian) = aku ada di toko buku, toko buku ada di depan sekolah. Jawaban benar: A.',
  ('书店 在 学校 前边 。', 'Toko buku ada di depan sekolah.'),
  ['Pola letak: benda + 在 + tempat + 前边/后边. Perhatikan tempat acuannya (di sini 学校) dan arahnya.', '前边 = depan, 后边 = belakang; dengarkan dengan teliti, jangan tertukar.'])
q('小李 想 买 什么 ？', ['汉语 书', '水', '手机', '电脑'], 0, 'tersurat: barang yang ingin dibeli',
  [('Benar. Xiao Li berkata “我想买一本汉语书” (aku mau membeli sebuah buku bahasa Mandarin).', '我 想 买 一|yì 本 书 。', 'Aku mau membeli sebuah buku.'),
   ('水 (shuǐ) = air. Ia memang membeli air, tetapi itu sesudah buku terlalu mahal; yang ia INGIN beli adalah buku.', '我 想 喝 水 。', 'Aku mau minum air.'),
   ('手机 (shǒu jī) = ponsel. Tidak disebut dalam cerita.', '我 的 手机 在 桌子 上 。', 'Ponselku ada di atas meja.'),
   ('电脑 (diàn nǎo) = komputer. Tidak disebut dalam cerita.', '哥哥 有 电脑 。', 'Kakak punya komputer.')],
  'Xiao Li berkata “我想买一本汉语书” (Wǒ xiǎng mǎi yì běn hàn yǔ shū). Jawaban benar: A. Awas jebakan: air (水) memang ia beli, tetapi bukan yang ia ingin beli.',
  ('我 想 买 汉语 书 。', 'Aku mau membeli buku bahasa Mandarin.'),
  ['想 + 买 = ingin membeli. Bedakan “ingin beli” (想买) dengan “sudah beli” (买了).', 'Barang yang akhirnya dibeli (水) bisa berbeda dari barang yang ingin dibeli (书).'])
q('哥哥 打电话 的 时候 ， 小李 在 哪儿 ？', ['书店 里', '商店 里', '学校 里', '家 里'], 1, 'tersurat: lokasi saat ditelepon',
  [('书店里 (shū diàn lǐ) = di dalam toko buku. Sebelumnya ia di toko buku, tetapi saat ditelepon ia sudah pindah ke toko.', '我 在 书店 里 。', 'Aku ada di dalam toko buku.'),
   ('Benar. Saat kakak bertanya “你在哪儿？”, Xiao Li menjawab “我在商店里”.', '你 在 商店 里 吗 ？', 'Apakah kamu ada di dalam toko?'),
   ('学校里 (xué xiào lǐ) = di dalam sekolah. Di awal ia berkata “我不在学校” (aku tidak di sekolah).', '我 在 学校 里 上课 。', 'Aku belajar di dalam sekolah.'),
   ('家里 (jiā lǐ) = di dalam rumah. Ia baru akan pulang (我现在回家), belum di rumah.', '哥哥 在 家 里 。', 'Kakak ada di dalam rumah.')],
  'Kakak bertanya “你在哪儿？” (Nǐ zài nǎr?) dan Xiao Li menjawab “我在商店里” (Wǒ zài shāng diàn lǐ) = aku ada di dalam toko. Jawaban benar: B.',
  ('我 在 商店 里 。', 'Aku ada di dalam toko.'),
  ['Lokasi bisa berpindah dalam cerita. Soal “saat telepon” menanyakan lokasi pada saat itu, bukan lokasi awal.', '在 + tempat + 里 = berada di dalam tempat itu.'])
q('小李 买 汉语 书 了 吗 ？', ['买 了', '没 买', '买 了 两 本', '不 知道'], 1, 'tersirat: ia tidak jadi membeli',
  [('买了 (mǎi le) = sudah membeli. Tidak ada kalimat bahwa ia membeli buku; ia hanya membeli air.', '我 买 了 水 。', 'Aku sudah membeli air.'),
   ('Benar (tersirat). Cerita berkata buku itu 太贵了 (terlalu mahal), lalu ia pergi ke toko dan membeli air. Tidak ada kalimat “aku tidak membeli buku”, kamu harus menyimpulkannya.', '我 没 买 书 。', 'Aku tidak membeli buku.'),
   ('买了两本 (mǎi le liǎng běn) = membeli dua buah. Ia bahkan tidak membeli satu pun.', '我 买 了 两 本 书 。', 'Aku membeli dua buah buku.'),
   ('不知道 (bù zhī dào) = tidak tahu. Bisa disimpulkan dari “太贵了” dan ia membeli barang lain, jadi jawabannya pasti.', '我 不 知道 。', 'Aku tidak tahu.')],
  'Xiao Li berkata “这本书太贵了” (zhè běn shū tài guì le) = buku ini terlalu mahal, lalu ia pergi ke toko membeli air. Artinya ia tidak jadi membeli buku. Jawaban benar: B.',
  ('书 太 贵 了 ， 我 没 买 。', 'Bukunya terlalu mahal, aku tidak membelinya.'),
  ['Soal tersirat: “太贵了” (terlalu mahal) biasanya berarti tidak jadi dibeli. Cek tindakan sesudahnya.', '没 + kata kerja = tidak/belum melakukan; 了 = sudah.'])
q('哥哥 现在 在 哪儿 ？', ['书店', '学校', '商店', '家'], 3, 'tersirat: kakak ada di rumah',
  [('书店 (shū diàn) = toko buku. Itu tempat Xiao Li tadi, bukan kakaknya.', '我 去 书店 买 书 。', 'Aku pergi ke toko buku membeli buku.'),
   ('学校 (xué xiào) = sekolah. Tidak ada petunjuk kakak ada di sekolah.', '哥哥 去 学校 。', 'Kakak pergi ke sekolah.'),
   ('商店 (shāng diàn) = toko. Itu tempat Xiao Li saat ditelepon, bukan kakaknya.', '我 在 商店 里 。', 'Aku ada di dalam toko.'),
   ('Benar (tersirat). Kakak berkata “我做了饭，你回家吃吧” (aku sudah memasak, pulanglah makan). Ia menyuruh adiknya pulang untuk makan masakannya, jadi ia ada di rumah. Cerita tidak menyebut “kakak di rumah” secara langsung.', '妈妈 做 了 饭 ， 她 在 家 。', 'Ibu sudah memasak, dia ada di rumah.')],
  'Kakak berkata “我做了饭，你回家吃吧” (Wǒ zuò le fàn, nǐ huí jiā chī ba). Ia sudah memasak dan menyuruh adiknya pulang makan, jadi ia ada di rumah. Jawaban benar: D.',
  ('哥哥 在 家 做 饭 。', 'Kakak memasak di rumah.'),
  ['Soal tersirat: gabungkan dua petunjuk, “sudah memasak” + “pulang untuk makan”.', '回 家 = pulang (回 + tempat tanpa kata “ke”).'])

# ===== Cerita 2: Ibu sakit
q('老师 说 什么 ？', ['你 回 家 吧', '你 去 医院 吧', '你 去 书店 吧', '你 喝 水 吧'], 0, 'tersurat: kata guru',
  [('Benar. Guru berkata “你回家吧” (pulanglah) karena ibu Xiao Hong sakit.', '你 回 家 吧 。', 'Pulanglah (ya).'),
   ('你去医院吧 (nǐ qù yī yuàn ba) = pergilah ke rumah sakit. Yang menyebut rumah sakit adalah ayah (“我们去医院吧”), bukan guru.', '我们 去 医院 吧 。', 'Ayo kita pergi ke rumah sakit.'),
   ('你去书店吧 (nǐ qù shū diàn ba) = pergilah ke toko buku. Toko buku tidak disebut di cerita ini.', '我们 去 书店 吧 。', 'Ayo kita pergi ke toko buku.'),
   ('你喝水吧 (nǐ hē shuǐ ba) = minumlah air. Yang menyuruh minum air adalah dokter, bukan guru.', '你 多 喝 水 吧 。', 'Banyaklah minum air.')],
  'Guru berkata “小红，你爸爸打电话，妈妈生病了，你回家吧” (Xiǎo hóng, nǐ bà ba dǎ diàn huà, mā ma shēng bìng le, nǐ huí jiā ba). Jawaban benar: A.',
  ('你 回 家 吧 。', 'Pulanglah (ya).'),
  ['Ada tiga orang yang menyuruh sesuatu (guru, ayah, dokter). Catat siapa menyuruh apa.', '回 + 家 = pulang ke rumah; 吧 melunakkan perintah menjadi saran.'])
q('小红 怎么 回 家 ？', ['坐 出租车', '坐 火车', '坐 飞机', '开车'], 0, 'tersurat: cara pulang',
  [('Benar. Xiao Hong berkata “我坐出租车回家” (aku naik taksi pulang).', '我 坐 出租车 去 学校 。', 'Aku naik taksi ke sekolah.'),
   ('坐火车 (zuò huǒ chē) = naik kereta. Tidak disebut di cerita.', '我 坐 火车 回 家 。', 'Aku naik kereta pulang ke rumah.'),
   ('坐飞机 (zuò fēi jī) = naik pesawat. Tidak disebut di cerita.', '我 坐 飞机 去 中国 。', 'Aku naik pesawat ke Tiongkok.'),
   ('开车 (kāi chē) = menyetir mobil sendiri. Xiao Hong naik taksi, bukan menyetir.', '爸爸 开车 去 公司 。', 'Ayah menyetir mobil ke kantor.')],
  'Xiao Hong berkata “我坐出租车回家” (Wǒ zuò chū zū chē huí jiā) = aku naik taksi pulang. Jawaban benar: A.',
  ('我 坐 出租车 回 家 。', 'Aku naik taksi pulang ke rumah.'),
  ['怎么 + kata kerja = dengan cara apa / bagaimana. Jawabannya biasanya 坐 + kendaraan.', '坐 dipakai untuk naik kendaraan umum atau taksi; 开车 berarti menyetir.'])
q('医院 在 哪儿 ？', ['小红 家 前边', '小红 家 后边', '学校 里', '书店 后边'], 0, 'tersurat: letak rumah sakit',
  [('Benar. Ayah berkata “医院在我们家前边” (rumah sakit ada di depan rumah kita).', '医院 在 家 前边 。', 'Rumah sakit ada di depan rumah.'),
   ('小红家后边 (xiǎo hóng jiā hòu bian) = di belakang rumah Xiao Hong. Arahnya terbalik: yang disebut 前边 (depan).', '商店 在 我 家 后边 。', 'Toko ada di belakang rumahku.'),
   ('学校里 (xué xiào lǐ) = di dalam sekolah. Rumah sakit tidak ada di dalam sekolah; sekolah hanya tempat Xiao Hong belajar.', '我 在 学校 里 上课 。', 'Aku belajar di dalam sekolah.'),
   ('书店后边 (shū diàn hòu bian) = di belakang toko buku. Toko buku tidak disebut di cerita ini.', '商店 在 书店 后边 。', 'Toko ada di belakang toko buku.')],
  'Ayah berkata “医院在我们家前边” (Yī yuàn zài wǒ men jiā qián bian) = rumah sakit ada di depan rumah kita. Jawaban benar: A.',
  ('医院 在 我们 家 前边 。', 'Rumah sakit ada di depan rumah kita.'),
  ['“我们家” = rumah kami; letak diukur dari rumah mereka, bukan dari sekolah.', '前边 (depan) vs 后边 (belakang): dua kata yang paling sering tertukar.'])
q('小红 是 谁 ？', ['学生', '老师', '医生', '妈妈'], 0, 'tersirat: status Xiao Hong',
  [('Benar (tersirat). Ia “在学校上课” (belajar di sekolah) dan gurunya memanggil namanya lalu menyuruhnya pulang. Cerita tidak berkata “aku pelajar”, kamu menyimpulkannya.', '我 是 学生 ， 我 在 学校 学习 。', 'Aku pelajar, aku belajar di sekolah.'),
   ('老师 (lǎo shī) = guru. Gurunya adalah orang yang berbicara kepada Xiao Hong, bukan Xiao Hong sendiri.', '老师 在 学校 里 。', 'Guru ada di dalam sekolah.'),
   ('医生 (yī shēng) = dokter. Dokter ada di rumah sakit dan berbicara kepada ibu.', '医生 在 医院 工作 。', 'Dokter bekerja di rumah sakit.'),
   ('妈妈 (mā ma) = ibu. Ibu adalah orang yang sakit, bukan Xiao Hong.', '妈妈 在 家 休息 。', 'Ibu beristirahat di rumah.')],
  'Xiao Hong berkata “今天我在学校上课” dan gurunya menyuruhnya pulang. Orang yang belajar di sekolah dan diperintah guru adalah pelajar. Jawaban benar: A.',
  ('我 是 学生 。', 'Aku seorang pelajar.'),
  ['Soal tersirat: cari kegiatan tokoh (上课) dan siapa yang memberi perintah (老师).', '上课 = belajar di kelas (masuk kelas); kata ini dipakai untuk pelajar.'])
q('妈妈 要 在 医院 住 吗 ？', ['要 住', '不|bú 住', '在 学校 住', '不 知道'], 1, 'tersirat: ibu tidak dirawat inap',
  [('要住 (yào zhù) = harus menginap. Dokter justru menyuruh “回家休息” (pulang beristirahat).', '我 要 在 学校 住 。', 'Aku harus menginap di sekolah.'),
   ('Benar (tersirat). Dokter berkata “没事，你回家休息，多喝水” (tidak apa-apa, pulanglah beristirahat, banyak minum air). Ibu boleh pulang, jadi tidak perlu menginap. Kata “tidak menginap” tidak diucapkan langsung.', '我 不|bú 在 医院 住 。', 'Aku tidak menginap di rumah sakit.'),
   ('在学校住 (zài xué xiào zhù) = menginap di sekolah. Tidak masuk akal dan tidak disebut di cerita.', '他 在 学校 里 学习 。', 'Dia belajar di dalam sekolah.'),
   ('不知道 (bù zhī dào) = tidak tahu. Bisa disimpulkan dari “回家休息”, jadi jawabannya pasti.', '我 不 知道 。', 'Aku tidak tahu.')],
  'Dokter berkata “没事，你回家休息，多喝水” (Méi shì, nǐ huí jiā xiū xi, duō hē shuǐ). Kata 没事 (tidak apa-apa) dan perintah pulang beristirahat menandakan ibu tidak perlu menginap. Jawaban benar: B.',
  ('你 回 家 休息 吧 。', 'Pulanglah beristirahat.'),
  ['Soal tersirat: dokter menyuruh pulang = tidak perlu dirawat inap.', '没事 = tidak apa-apa / tidak serius; 休息 = beristirahat.'])

# ===== Cerita 3: Janji nonton film
q('电影院 在 哪儿 ？', ['商店 前边', '商店 后边', '书店 里', '医院 外边'], 1, 'tersurat: letak bioskop',
  [('商店前边 (shāng diàn qián bian) = di depan toko. Arahnya terbalik: bioskop ada di 后边 (belakang) toko.', '我 在 商店 前边 。', 'Aku ada di depan toko.'),
   ('Benar. Pak Wang berkata “电影院在商店后边” (bioskop ada di belakang toko).', '书店 在 商店 后边 。', 'Toko buku ada di belakang toko.'),
   ('书店里 (shū diàn lǐ) = di dalam toko buku. Toko buku adalah tempat temannya berada, bukan letak bioskop.', '他 在 书店 里 看 书 。', 'Dia membaca buku di dalam toko buku.'),
   ('医院外边 (yī yuàn wài bian) = di luar rumah sakit. Rumah sakit tidak disebut di cerita ini.', '出租车 在 医院 外边 。', 'Taksi ada di luar rumah sakit.')],
  'Pak Wang berkata “电影院在商店后边” (Diàn yǐng yuàn zài shāng diàn hòu bian) = bioskop ada di belakang toko. Jawaban benar: B.',
  ('电影院 在 商店 后边 。', 'Bioskop ada di belakang toko.'),
  ['Letak sebuah tempat selalu dijelaskan terhadap tempat lain: A 在 B 后边 = A di belakang B.', '后边 (belakang) vs 前边 (depan): dengarkan kata terakhir.'])
q('王先生 到 的 时候 ， 他 在 哪儿 ？', ['电影院 里', '电影院 外边', '书店 里', '商店 里'], 1, 'tersurat: posisi Pak Wang',
  [('电影院里 (diàn yǐng yuàn lǐ) = di dalam bioskop. Ia berkata ia ada di 外边 (luar), belum masuk.', '我们 在 电影院 里 看 电影 。', 'Kami menonton film di dalam bioskop.'),
   ('Benar. Pak Wang berkata “我两点到了，我在电影院外边” (aku sampai jam dua, aku ada di luar bioskop).', '朋友 在 电影院 外边 。', 'Temanku ada di luar bioskop.'),
   ('书店里 (shū diàn lǐ) = di dalam toko buku. Itu tempat temannya.', '我 朋友 在 书店 里 。', 'Temanku ada di dalam toko buku.'),
   ('商店里 (shāng diàn lǐ) = di dalam toko. Tidak disebut di cerita ini.', '妈妈 在 商店 里 买 东西 。', 'Ibu membeli barang di dalam toko.')],
  'Pak Wang berkata “我两点到了，我在电影院外边” (Wǒ liǎng diǎn dào le, wǒ zài diàn yǐng yuàn wài bian). Jawaban benar: B.',
  ('我 在 电影院 外边 。', 'Aku ada di luar bioskop.'),
  ['外边 = di luar, 里 = di dalam. Satu kata kecil mengubah lokasi sepenuhnya.', '到了 = sudah sampai; 了 menandai tindakan selesai.'])
q('朋友 在 哪儿 ？', ['商店 里', '电影院 外边', '书店 里', '家 里'], 2, 'tersurat: posisi teman',
  [('商店里 (shāng diàn lǐ) = di dalam toko. Toko hanya disebut sebagai acuan letak bioskop.', '我 在 商店 里 买 水 。', 'Aku membeli air di dalam toko.'),
   ('电影院外边 (diàn yǐng yuàn wài bian) = di luar bioskop. Itu tempat Pak Wang, bukan temannya.', '他 在 电影院 外边 。', 'Dia ada di luar bioskop.'),
   ('Benar. Temannya berkata “我在书店里，我在看书” (aku ada di dalam toko buku, aku sedang membaca buku).', '他 在 书店 里 看 书 。', 'Dia membaca buku di dalam toko buku.'),
   ('家里 (jiā lǐ) = di dalam rumah. Tidak disebut; temannya berada di toko buku.', '妈妈 在 家 里 。', 'Ibu ada di dalam rumah.')],
  'Temannya berkata “我在书店里，我在看书” (Wǒ zài shū diàn lǐ, wǒ zài kàn shū) = aku ada di dalam toko buku, aku sedang membaca. Jawaban benar: C.',
  ('他 在 书店 里 。', 'Dia ada di dalam toko buku.'),
  ['Dua orang punya dua lokasi berbeda: catat siapa di mana.', '在 + kata kerja (在 看 书) = sedang melakukan; 在 + tempat = berada di tempat.'])
q('王先生 到 的 时候 ， 朋友 到 了 吗 ？', ['到 了', '没 到', '在 电影院 里', '在 外边'], 1, 'tersirat: teman belum sampai',
  [('到了 (dào le) = sudah sampai. Salah: Pak Wang berkata temannya “没在那儿” (tidak ada di sana).', '我 到 学校 了 。', 'Aku sudah sampai di sekolah.'),
   ('Benar (tersirat). Pak Wang menelepon dan bertanya “你在哪儿？”, lalu temannya ada di toko buku. Jadi temannya belum sampai di bioskop.', '他 没 到 医院 。', 'Dia belum sampai di rumah sakit.'),
   ('在电影院里 (zài diàn yǐng yuàn lǐ) = di dalam bioskop. Temannya masih di toko buku.', '我们 在 电影院 里 。', 'Kami ada di dalam bioskop.'),
   ('在外边 (zài wài bian) = di luar. Yang di luar bioskop adalah Pak Wang, bukan temannya.', '他 在 外边 。', 'Dia ada di luar.')],
  'Pak Wang berkata “朋友没在那儿” (Péng you méi zài nà r) = temanku tidak ada di sana, dan temannya masih di toko buku. Jadi temannya belum sampai. Jawaban benar: B.',
  ('朋友 没 到 。', 'Temannya belum sampai.'),
  ['没 + 到 = belum sampai. Bedakan dengan 到了 = sudah sampai.', '没 在 那儿 = tidak ada di sana.'])
q('朋友 说 “ 对不起 ” ， 王先生 觉得 怎么样 ？', ['没关系', '他 很 不|bù 高兴', '他 想 回 家', '他 想 去 医院'], 0, 'tersirat: reaksi Pak Wang',
  [('Benar (tersirat). Pak Wang menjawab “没关系” (tidak apa-apa) dan mengajak temannya datang sekarang. Ia tidak marah.', '没关系 ， 我们 现在 去 吧 。', 'Tidak apa-apa, ayo kita pergi sekarang.'),
   ('他很不高兴 (tā hěn bù gāo xìng) = dia sangat tidak senang. Salah: ia berkata 没关系 dan tidak memarahi temannya.', '他 很 高兴 。', 'Dia sangat senang.'),
   ('他想回家 (tā xiǎng huí jiā) = dia mau pulang. Salah: ia mengajak temannya datang, bukan pulang.', '我 想 回 家 。', 'Aku mau pulang ke rumah.'),
   ('他想去医院 (tā xiǎng qù yī yuàn) = dia mau ke rumah sakit. Tidak disebut di cerita.', '妈妈 想 去 医院 。', 'Ibu mau pergi ke rumah sakit.')],
  'Pak Wang menjawab “没关系，电影两点半，你现在来吧” (Méi guān xi, diàn yǐng liǎng diǎn bàn, nǐ xiàn zài lái ba) = tidak apa-apa, filmnya jam dua setengah, datanglah sekarang. Ia tidak marah. Jawaban benar: A.',
  ('没关系 ， 你 现在 来 吧 。', 'Tidak apa-apa, datanglah sekarang.'),
  ['Soal tersirat: perasaan tokoh dilihat dari ucapannya (没关系 = tidak masalah).', '对不起 (maaf) dijawab 没关系 (tidak apa-apa); pasangan ini sangat umum.'])

# ===== Dialog 1-5
q('手机 在 哪儿 ？', ['桌子 上', '桌子 里', '学校 里', '书店 里'], 0, 'tersurat: letak ponsel',
  [('Benar. Xiao Ming berkata “在桌子上” (ada di atas meja).', '书 在 桌子 上 。', 'Buku ada di atas meja.'),
   ('桌子里 (zhuō zi lǐ) = di dalam meja (laci). Xiao Ming berkata 上 (di atas), bukan 里 (di dalam).', '手机 在 杯子 里 。', 'Ponsel ada di dalam gelas.'),
   ('学校里 (xué xiào lǐ) = di dalam sekolah. Percakapan terjadi di rumah.', '我 在 学校 里 。', 'Aku ada di dalam sekolah.'),
   ('书店里 (shū diàn lǐ) = di dalam toko buku. Tidak disebut di dialog.', '他 在 书店 里 。', 'Dia ada di dalam toko buku.')],
  'Xiao Ming berkata “在桌子上。你看，在那儿” (Zài zhuō zi shàng. Nǐ kàn, zài nà r) = ada di atas meja, lihat, di sana. Jawaban benar: A.',
  ('我 的 手机 在 桌子 上 。', 'Ponselku ada di atas meja.'),
  ['上 = di atas, 里 = di dalam. Dengarkan kata kecil sesudah nama benda.', '那儿 = di sana (jauh dari pembicara); 这儿 = di sini.'])
q('超市 在 哪儿 ？', ['商店 前边', '商店 后边', '医院 里', '书店 外边'], 1, 'tersurat: letak supermarket',
  [('商店前边 (shāng diàn qián bian) = di depan toko. Arahnya terbalik: yang disebut 后边 (belakang).', '医院 在 商店 前边 。', 'Rumah sakit ada di depan toko.'),
   ('Benar. Xiao Hong berkata “在那个商店后边” (ada di belakang toko itu).', '电影院 在 商店 后边 。', 'Bioskop ada di belakang toko.'),
   ('医院里 (yī yuàn lǐ) = di dalam rumah sakit. Rumah sakit tidak disebut di dialog.', '医生 在 医院 里 。', 'Dokter ada di dalam rumah sakit.'),
   ('书店外边 (shū diàn wài bian) = di luar toko buku. Toko buku tidak disebut di dialog.', '他 在 书店 外边 。', 'Dia ada di luar toko buku.')],
  'Xiao Hong berkata “你看，在那个商店后边” (Nǐ kàn, zài nà ge shāng diàn hòu bian) = lihat, ada di belakang toko itu. Jawaban benar: B.',
  ('超市 在 商店 后边 。', 'Supermarket ada di belakang toko.'),
  ['Saat bertanya arah, pakai 请问 ， ... 在 哪儿 ？ (permisi, ... ada di mana?).', '后边 = belakang; jawaban arah biasanya “A 在 B 后边/前边”.'])
q('小明 的 书 在 哪儿 ？', ['学校 里', '书店 里', '家 里', '老师 的 家'], 2, 'tersurat: buku tertinggal',
  [('学校里 (xué xiào lǐ) = di dalam sekolah. Mereka memang di sekolah, tetapi bukunya tidak dibawa ke sana.', '老师 在 学校 里 。', 'Guru ada di dalam sekolah.'),
   ('书店里 (shū diàn lǐ) = di dalam toko buku. Tidak disebut di dialog.', '我 想 去 书店 买 书 。', 'Aku mau pergi ke toko buku membeli buku.'),
   ('Benar. Xiao Ming berkata “我的书在家里” (bukuku ada di dalam rumah).', '我 的 手机 在 家 里 。', 'Ponselku ada di dalam rumah.'),
   ('老师的家 (lǎo shī de jiā) = rumah guru. Tidak disebut; guru hanya menawarkan bukunya sendiri.', '老师 的 家 在 学校 后边 。', 'Rumah guru ada di belakang sekolah.')],
  'Xiao Ming berkata “对不起，老师，我的书在家里” (Duì bu qǐ, lǎo shī, wǒ de shū zài jiā lǐ) = maaf, Bu Guru, bukuku ada di dalam rumah. Jawaban benar: C.',
  ('我 的 书 在 家 里 。', 'Bukuku ada di dalam rumah.'),
  ['对不起 + alasan: orang minta maaf lalu menyebut sebabnya (di sini: buku tertinggal di rumah).', '家里 = di dalam rumah; 老师的家 = rumah guru (的 menunjukkan kepemilikan).'])
q('小红 星期六 去 电影院 吗 ？', ['去', '不|bú 去', '想 去 商店', '想 去 医院'], 1, 'tersirat: Xiao Hong menolak',
  [('去 (qù) = pergi. Salah: Xiao Hong berkata “对不起” dan akan belajar di rumah, jadi ia tidak ikut.', '我 星期六 去 电影院 。', 'Hari Sabtu aku pergi ke bioskop.'),
   ('Benar (tersirat). Ia berkata “对不起，我星期六在家学习” (maaf, hari Sabtu aku belajar di rumah). Itu penolakan sopan, tanpa mengucapkan “tidak pergi”.', '我 不|bú 去 学校 。', 'Aku tidak pergi ke sekolah.'),
   ('想去商店 (xiǎng qù shāng diàn) = mau pergi ke toko. Toko tidak disebut di dialog.', '我 想 去 商店 。', 'Aku mau pergi ke toko.'),
   ('想去医院 (xiǎng qù yī yuàn) = mau pergi ke rumah sakit. Rumah sakit tidak disebut di dialog.', '妈妈 想 去 医院 。', 'Ibu mau pergi ke rumah sakit.')],
  'Xiao Hong berkata “对不起，我星期六在家学习” (Duì bu qǐ, wǒ xīng qī liù zài jiā xué xí). Minta maaf lalu menyebut kegiatan lain berarti ia menolak ajakan. Jawaban benar: B.',
  ('对不起 ， 我 在 家 学习 。', 'Maaf, aku belajar di rumah.'),
  ['Soal tersirat: “maaf + kegiatan lain” = penolakan sopan.', '不 + 去 = tidak pergi; 不 berubah menjadi bú sebelum nada 4 (不去 bú qù).'])
q('她 想 做 什么 ？', ['坐 出租车', '去 医院', '买 水', '回 学校'], 0, 'tersirat: tujuan wanita',
  [('Benar (tersirat). Ia bertanya “这儿有出租车吗？” dan setelah diberi tahu taksi ada di depan rumah sakit, ia berkata “我现在去那儿”. Ia ingin naik taksi; ia tidak berkata “aku mau naik taksi” secara langsung.', '我 想 坐 出租车 。', 'Aku mau naik taksi.'),
   ('去医院 (qù yī yuàn) = pergi ke rumah sakit. Rumah sakit hanya menjadi acuan letak taksi; tujuannya taksi, bukan rumah sakit.', '我们 去 医院 吧 。', 'Ayo kita ke rumah sakit.'),
   ('买水 (mǎi shuǐ) = membeli air. Tidak disebut di dialog.', '我 想 买 水 。', 'Aku mau membeli air.'),
   ('回学校 (huí xué xiào) = kembali ke sekolah. Tidak disebut di dialog.', '我 现在 回 学校 。', 'Aku sekarang kembali ke sekolah.')],
  'Wanita itu bertanya “请问，这儿有出租车吗？” (Qǐng wèn, zhè r yǒu chū zū chē ma?) lalu pergi ke tempat taksi berada. Jawaban benar: A.',
  ('我 想 坐 出租车 。', 'Aku mau naik taksi.'),
  ['Soal tersirat: pertanyaan “di sini ada ...?” menunjukkan apa yang ia cari.', '这儿 = di sini, 那儿 = di sana; 有/没有 + benda = ada/tidak ada.'])

assert len(Q) == 20, len(Q)
GROUPS = [('s1', Q[0:5]), ('s2', Q[5:10]), ('s3', Q[10:15])] + [('d%d' % (i + 1), [Q[15 + i]]) for i in range(5)]
