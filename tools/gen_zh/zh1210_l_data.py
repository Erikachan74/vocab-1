"""Data Listening-19 (Mandarin HSK 1, Kamis 10 Des 2026): tema Rutinitas Harian. 3 cerita x 5 soal + 5 dialog singkat x 1 soal = 20 soal."""
from zh1210_l_lex import *

# ---------- CERITA ----------  (id, judul, kode penutur, deskripsi, [(kalimat dsl, terjemahan)])
STORIES = [
 ('s1', 'Hari kerja Pak Wang', 'l', 'Rutinitas Pak Wang dari bangun tidur sampai tidur lagi.', [
  ('我 是 王先生 ， 我 在 公司 工作 。', 'Aku Pak Wang, aku bekerja di perusahaan.'),
  ('早上 六 点 半 ， 我 起床 ， 做 早饭 。', 'Pagi pukul setengah tujuh aku bangun dan membuat sarapan.'),
  ('七 点 半 ， 我 开车 去 上班 。', 'Pukul setengah delapan aku mengemudi pergi bekerja.'),
  ('中午 我 在 公司 吃 午饭 。', 'Siang hari aku makan siang di perusahaan.'),
  ('下午 六 点 下班 ， 我 开车 回 家 。', 'Sore pukul enam aku pulang kerja dan mengemudi pulang.'),
  ('晚上 我 还 要 工作 一|yí 个 小时 。', 'Malam hari aku masih harus bekerja satu jam.'),
  ('十 点 ， 我 睡觉 。', 'Pukul sepuluh aku tidur.'),
 ]),
 ('s2', 'Naik kereta pulang kampung', 'm', 'Xiao Hong, seorang mahasiswi, naik kereta pulang ke rumah pada hari Jumat.', [
  ('我 叫 小红 ， 我 是 大学生 。', 'Aku bernama Xiao Hong, aku seorang mahasiswi.'),
  ('星期 五 下午 ， 我 下课 ， 坐 火车 回 家 。', 'Jumat sore aku pulang kuliah dan naik kereta pulang ke rumah.'),
  ('火车 要 三 个 小时 。', 'Perjalanan kereta memakan waktu tiga jam.'),
  ('在 火车 上 ， 我 听 歌 ， 也 看 书 。', 'Di dalam kereta aku mendengarkan lagu dan juga membaca buku.'),
  ('妈妈 给 我 打电话 ： “ 你 到 哪儿 了 ？ ”', 'Ibu menelepon aku: “Kamu sudah sampai di mana?”'),
  ('我 说 ： “ 我 在 火车 上 ， 还 有 半 个 小时 。 ”', 'Aku menjawab: “Aku masih di kereta, tinggal setengah jam lagi.”'),
  ('妈妈 说 ： “ 好 ， 我 在 家 做饭 ， 你 回 家 吃 ！ ”', 'Ibu berkata: “Baik, aku memasak di rumah, pulanglah untuk makan!”'),
 ]),
 ('s3', 'Anak-anak dan televisi', 'l', 'Seorang ayah menjemput putrinya dan mengatur waktu menonton televisi.', [
  ('我 是 爸爸 ， 我 有 两 个 孩子 。', 'Aku seorang ayah, aku punya dua anak.'),
  ('儿子 是 中学生 ， 女儿 是 小学生 。', 'Putraku murid SMP, putriku murid SD.'),
  ('下午 四 点 ， 女儿 下课 ， 我 开车 去 学校 找 她 。', 'Sore pukul empat putriku pulang sekolah, aku mengemudi ke sekolah menjemputnya.'),
  ('回 家 ， 儿子 在 玩 电脑 ， 女儿 想 看 电视 。', 'Sampai di rumah, putraku sedang main komputer, putriku ingin menonton televisi.'),
  ('我 说 ： “ 现在 不 可以 看 电视 ， 你们 读书 吧 。 ”', 'Aku berkata: “Sekarang tidak boleh menonton televisi, belajarlah kalian.”'),
  ('女儿 说 ： “ 爸爸 ， 我 想 看 半 个 小时 ， 可以 吗 ？ ”', 'Putriku berkata: “Ayah, aku mau menonton setengah jam, boleh?”'),
  ('我 说 ： “ 好 ， 可以 。 六 点 我们 吃 饭 。 ”', 'Aku berkata: “Baik, boleh. Pukul enam kita makan.”'),
 ]),
]

# ---------- DIALOG ----------  m = wanita (sid 3), l = pria (sid 60)
DIALOGS = [
 ('d1', 'Janji makan malam', 'Dua rekan kerja mengatur waktu makan.', [
  ('m', '小红', '小明 ， 你 几 点 下班 ？', 'Xiao Ming, kamu pulang kerja jam berapa?'),
  ('l', '小明', '我 五 点 半 下班 。', 'Aku pulang kerja pukul setengah enam.'),
  ('m', '小红', '好 ， 我们 六 点 在 饭店 吃 饭 吧 。', 'Baik, kita makan di restoran pukul enam ya.'),
 ]),
 ('d2', 'Telepon dari ibu', 'Ibu menelepon anaknya yang sedang di rumah.', [
  ('m', '妈妈', '喂 ， 小明 ， 你 在 做 什么 ？', 'Halo, Xiao Ming, kamu sedang apa?'),
  ('l', '小明', '我 正在 看 电视 呢 。', 'Aku sedang menonton televisi.'),
  ('m', '妈妈', '你 的 书 呢 ？', 'Bukumu mana?'),
 ]),
 ('d3', 'Sudah jam berapa', 'Dua teman bertanya waktu di kantor.', [
  ('l', '大卫', '小红 ， 现在 几 点 了 ？', 'Xiao Hong, sekarang jam berapa?'),
  ('m', '小红', '十 二 点 了 ， 我 想 吃 午饭 。', 'Sudah pukul dua belas, aku mau makan siang.'),
  ('l', '大卫', '我 也 想 吃 ， 我们 去 饭店 吧 。', 'Aku juga mau makan, ayo kita ke restoran.'),
 ]),
 ('d4', 'Datang terlambat', 'Seorang murid minta maaf kepada gurunya.', [
  ('l', '小王', '李老师 ， 对不起 ， 我 来 晚 了 。', 'Bu Li, maaf, aku datang terlambat.'),
  ('m', '李老师', '没事 。 你 坐 火车 来 的 吗 ？', 'Tidak apa-apa. Kamu datang naik kereta?'),
  ('l', '小王', '是 的 ， 火车 晚 了 一|yí 个 小时 。', 'Ya, keretanya terlambat satu jam.'),
 ]),
 ('d5', 'Rencana hari Sabtu', 'Ayah dan putrinya membuat rencana akhir pekan.', [
  ('l', '爸爸', '星期 六 我 想 和 你 去 玩 ， 你 想 去 哪儿 ？', 'Hari Sabtu aku mau pergi bermain denganmu, kamu mau ke mana?'),
  ('m', '女儿', '我 想 去 电影院 看 电影 。', 'Aku mau pergi ke bioskop menonton film.'),
  ('l', '爸爸', '好 ， 星期 六 我 在 家 ， 我们 去 吧 。', 'Baik, hari Sabtu aku di rumah, ayo kita pergi.'),
 ]),
]

# ---------- SOAL ----------
Q = []


def q(qd, opts, ans, kind, why, right, ex2, tips):
    Q.append(dict(q=qd, opts=opts, ans=ans, kind=kind, why=why, right=right, ex2=ex2, tips=tips))


# ===== Cerita 1: hari kerja Pak Wang
q('王先生 早上 几 点 起床 ？', ['六 点 半', '七 点 半', '六 点', '十 点'], 0, 'tersurat: jam bangun',
  [('Benar. Ia berkata “早上六点半，我起床” (pagi pukul setengah tujuh aku bangun).', '我 六 点 半 起床 。', 'Aku bangun pukul setengah tujuh.'),
   ('七点半 (qī diǎn bàn) = pukul setengah delapan. Itu jam ia berangkat kerja (开车去上班), bukan jam bangun.', '七 点 半 ， 我 开车 去 上班 。', 'Pukul setengah delapan aku mengemudi pergi bekerja.'),
   ('六点 (liù diǎn) = pukul enam. Hampir benar, tetapi tanpa 半; yang disebut adalah 六点半. Pukul enam adalah jam ia pulang kerja (下午六点下班).', '下午 六 点 下班 。', 'Sore pukul enam pulang kerja.'),
   ('十点 (shí diǎn) = pukul sepuluh. Itu jam ia tidur (十点，我睡觉), bukan jam bangun.', '十 点 ， 我 睡觉 。', 'Pukul sepuluh aku tidur.')],
  'Kalimat kedua: “早上六点半，我起床，做早饭” (Zǎo shang liù diǎn bàn, wǒ qǐ chuáng, zuò zǎo fàn). Jawaban benar: A.',
  ('我 早上 六 点 半 起床 。', 'Aku bangun pukul setengah tujuh pagi.'),
  ['Jam disebut di depan kata kerjanya: 六点半 + 起床. Pasangkan tiap jam dengan kegiatannya.', '半 (bàn) = setengah: 六点半 = 06.30; 六点 = 06.00.'])
q('他 怎么 去 上班 ？', ['开车', '坐 火车', '坐 出租车', '在 家 工作'], 0, 'tersurat: cara berangkat kerja',
  [('Benar. “七点半，我开车去上班” (pukul setengah delapan aku mengemudi pergi bekerja).', '我 开车 去 上班 。', 'Aku mengemudi pergi bekerja.'),
   ('坐火车 (zuò huǒ chē) = naik kereta api. Tidak disebut; kereta ada di cerita lain (Xiao Hong), bukan Pak Wang.', '我 坐 火车 回 家 。', 'Aku naik kereta pulang ke rumah.'),
   ('坐出租车 (zuò chū zū chē) = naik taksi. Tidak disebut dalam cerita.', '我 坐 出租车 去 学校 。', 'Aku naik taksi ke sekolah.'),
   ('在家工作 (zài jiā gōng zuò) = bekerja di rumah. Salah: ia pergi ke perusahaan (在公司工作) dan malam baru bekerja lagi.', '我 在 家 工作 。', 'Aku bekerja di rumah.')],
  'Kalimat ketiga: “七点半，我开车去上班” (Qī diǎn bàn, wǒ kāi chē qù shàng bān). Jawaban benar: A.',
  ('我 开车 去 公司 。', 'Aku mengemudi pergi ke perusahaan.'),
  ['怎么 + kata kerja pergerakan = dengan cara apa. 开车 = mengemudi sendiri; 坐 + kendaraan = naik kendaraan.', '开车去上班: dua kata kerja berurutan, cara dulu (开车) baru tujuan (去上班).'])
q('他 几 点 下班 ？', ['五 点', '六 点', '七 点 半', '十 点'], 1, 'tersurat: jam pulang kerja',
  [('五点 (wǔ diǎn) = pukul lima. Tidak disebut dalam cerita.', '我 五 点 半 下班 。', 'Aku pulang kerja pukul setengah enam.'),
   ('Benar. “下午六点下班” (sore pukul enam pulang kerja).', '下午 六 点 下班 。', 'Sore pukul enam pulang kerja.'),
   ('七点半 (qī diǎn bàn) = pukul setengah delapan. Itu jam berangkat kerja, bukan jam pulang.', '七 点 半 开车 去 上班 。', 'Pukul setengah delapan mengemudi pergi bekerja.'),
   ('十点 (shí diǎn) = pukul sepuluh. Itu jam tidur.', '十 点 ， 我 睡觉 。', 'Pukul sepuluh aku tidur.')],
  'Kalimat kelima: “下午六点下班” (Xià wǔ liù diǎn xià bān). Jawaban benar: B.',
  ('我 下午 六 点 下班 。', 'Aku pulang kerja pukul enam sore.'),
  ['上班 = berangkat/masuk kerja; 下班 = pulang kerja (上 naik, 下 turun). Pasangan yang sama: 上课 / 下课.', 'Dengarkan 六 (liù) dan 七 (qī): mudah tertukar.'])
q('王先生 中午 在 家 吃 午饭 吗 ？', ['在 家 吃', '没 在 家 吃', '在 学校 吃', '没 吃'], 1, 'tersirat: makan siang di tempat kerja',
  [('在家吃 (zài jiā chī) = makan di rumah. Salah: ia makan siang di perusahaan.', '我 在 家 吃 午饭 。', 'Aku makan siang di rumah.'),
   ('Benar (tersirat). Ia berkata “中午我在公司吃午饭”. Tidak ada kalimat “aku tidak makan di rumah”; kamu menyimpulkannya dari tempat makannya.', '我 没 在 家 吃 午饭 。', 'Aku tidak makan siang di rumah.'),
   ('在学校吃 (zài xué xiào chī) = makan di sekolah. Sekolah tidak disebut dalam cerita ini.', '我 在 学校 吃 饭 。', 'Aku makan di sekolah.'),
   ('没吃 (méi chī) = tidak makan. Salah: ia makan siang, hanya di perusahaan.', '我 没 吃 午饭 。', 'Aku belum makan siang.')],
  'Ia berkata “中午我在公司吃午饭” (Zhōng wǔ wǒ zài gōng sī chī wǔ fàn): makan di perusahaan, jadi tidak di rumah. Jawaban benar: B.',
  ('中午 我 在 公司 吃 午饭 ， 没 回 家 。', 'Siang aku makan di perusahaan, tidak pulang.'),
  ['Soal tersirat: tempat yang disebut menyingkirkan tempat lain.', '在 + tempat + kata kerja = melakukan sesuatu di tempat itu; 没 + kata kerja = tidak/belum.'])
q('王先生 的 工作 忙 吗 ？', ['很 忙', '不 忙', '没 有 工作', '工作 很 好玩儿|hǎo_wán_r'], 0, 'tersirat: pekerjaan sibuk',
  [('Benar (tersirat). Ia berangkat pukul 07.30, pulang pukul 18.00, dan malam “还要工作一个小时”. Tidak ada kalimat “aku sibuk”; kamu menyimpulkannya dari jam kerja yang panjang.', '我 很 忙 ， 晚上 还 要 工作 。', 'Aku sangat sibuk, malam hari masih harus bekerja.'),
   ('不忙 (bù máng) = tidak sibuk. Berlawanan dengan cerita: masih bekerja malam hari.', '我 今天 不 忙 。', 'Hari ini aku tidak sibuk.'),
   ('没有工作(méi yǒu gōng zuò) = tidak punya pekerjaan. Salah: ia bekerja di perusahaan (我在公司工作).', '我 没 有 工作 。', 'Aku tidak punya pekerjaan.'),
   ('工作很好玩儿|hǎo_wán_r (gōng zuò hěn hǎo wánr) = pekerjaannya menyenangkan. Tidak disebut; cerita tidak menilai pekerjaannya.', '这 个 电影 很 好玩儿|hǎo_wán_r 。', 'Film ini sangat seru.')],
  'Jam kerjanya panjang dan malam masih “还要工作一个小时” (hái yào gōng zuò yí ge xiǎo shí). Jawaban benar: A.',
  ('他 下班 后 还 要 工作 ， 很 忙 。', 'Setelah pulang kerja dia masih harus bekerja, sangat sibuk.'),
  ['Soal tersirat: gabungkan jam berangkat, jam pulang, dan kerja malam.', '还 + 要 = masih harus; 一个小时 (yí ge xiǎo shí) = satu jam.'])

# ===== Cerita 2: naik kereta pulang kampung
q('小红 是 什么 人 ？', ['大学生', '老师', '医生', '小学生'], 0, 'tersurat: pekerjaan/status',
  [('Benar. Kalimat pertama: “我是大学生” (aku seorang mahasiswi).', '我 是 大学生 。', 'Aku seorang mahasiswi.'),
   ('老师 (lǎo shī) = guru. Tidak disebut dalam cerita.', '我 的 老师 是 李老师 。', 'Guruku adalah Bu Li.'),
   ('医生 (yī shēng) = dokter. Tidak disebut dalam cerita.', '我 的 爸爸 是 医生 。', 'Ayahku seorang dokter.'),
   ('小学生 (xiǎo xué shēng) = murid SD. Salah: ia 大学生 (mahasiswi); murid SD ada di cerita ke-3.', '我 女儿 是 小学生 。', 'Putriku murid SD.')],
  'Kalimat pertama: “我叫小红，我是大学生” (Wǒ jiào Xiǎo hóng, wǒ shì dà xué shēng). Jawaban benar: A.',
  ('我 是 大学生 ， 我 在 大学 学习 。', 'Aku mahasiswi, aku belajar di universitas.'),
  ['是 + status/pekerjaan: 我是大学生. 大学生 = 大学 (universitas) + 生 (siswa).', 'Bedakan 小学生 (SD), 中学生 (SMP/SMA), 大学生 (mahasiswa).'])
q('火车 要 几 个 小时 ？', ['两 个 小时', '三 个 小时', '四 个 小时', '半 个 小时'], 1, 'tersurat: lama perjalanan',
  [('两个小时 (liǎng ge xiǎo shí) = dua jam. Salah: disebut 三个小时.', '我 学习 了 两 个 小时 。', 'Aku belajar dua jam.'),
   ('Benar. “火车要三个小时” (perjalanan kereta memakan waktu tiga jam).', '火车 要 三 个 小时 。', 'Perjalanan kereta tiga jam.'),
   ('四个小时 (sì ge xiǎo shí) = empat jam. Salah: bukan empat, tetapi tiga.', '我 工作 四 个 小时 。', 'Aku bekerja empat jam.'),
   ('半个小时 (bàn ge xiǎo shí) = setengah jam. Itu sisa waktu perjalanan saat ia ditelepon ibu, bukan seluruh perjalanan.', '还 有 半 个 小时 。', 'Masih ada setengah jam lagi.')],
  'Kalimat ketiga: “火车要三个小时” (Huǒ chē yào sān ge xiǎo shí). Jawaban benar: B.',
  ('火车 要 三 个 小时 。', 'Kereta memakan waktu tiga jam.'),
  ['要 + lama waktu = memerlukan waktu sekian. Waktu yang berlangsung: angka + 个 + 小时 (个 boleh dihilangkan di percakapan).', 'Hati-hati dengan dua angka berbeda dalam satu cerita: seluruh perjalanan (3 jam) vs sisanya (setengah jam).'])
q('在 火车 上 ， 她 做 什么 ？', ['听 歌 和 看 书', '看 电视', '做饭', '玩 电脑'], 0, 'tersurat: kegiatan di kereta',
  [('Benar. “在火车上，我听歌，也看书” (di kereta aku mendengarkan lagu dan juga membaca buku).', '我 听 歌 ， 也 看 书 。', 'Aku mendengarkan lagu dan juga membaca buku.'),
   ('看电视 (kàn diàn shì) = menonton televisi. Tidak disebut dalam cerita ini.', '我 在 家 看 电视 。', 'Aku menonton televisi di rumah.'),
   ('做饭 (zuò fàn) = memasak. Yang memasak adalah ibu, di rumah (我在家做饭).', '妈妈 在 家 做饭 。', 'Ibu memasak di rumah.'),
   ('玩电脑 (wán diàn nǎo) = main komputer. Tidak disebut dalam cerita ini.', '儿子 在 玩 电脑 。', 'Putraku sedang main komputer.')],
  'Kalimat keempat: “在火车上，我听歌，也看书” (Zài huǒ chē shàng, wǒ tīng gē, yě kàn shū). Jawaban benar: A.',
  ('在 火车 上 ， 我 听 歌 。', 'Di kereta aku mendengarkan lagu.'),
  ['在 + tempat + 上 = di atas/di dalam (火车上 = di dalam kereta). Kegiatan ditaruh sesudah tempat.', '也 (yě) = juga, ditaruh sebelum kata kerja: 也看书.'])
q('小红 现在 到 家 了 吗 ？', ['到 了', '还 没 到', '在 学校', '在 商店'], 1, 'tersirat: belum sampai rumah',
  [('到了 (dào le) = sudah sampai. Salah: ia berkata “还有半个小时” (masih ada setengah jam).', '我 到 家 了 。', 'Aku sudah sampai di rumah.'),
   ('Benar (tersirat). “我在火车上，还有半个小时”: ia masih di kereta, tinggal setengah jam lagi. Tidak ada kalimat “aku belum sampai”; kamu menyimpulkannya.', '我 还 没 到 家 。', 'Aku belum sampai di rumah.'),
   ('在学校 (zài xué xiào) = di sekolah/kampus. Salah: ia sudah meninggalkan kampus dan sedang di kereta.', '我 在 学校 。', 'Aku ada di sekolah.'),
   ('在商店 (zài shāng diàn) = di toko. Tidak disebut dalam cerita.', '我 在 商店 买 东西 。', 'Aku membeli barang di toko.')],
  'Ia berkata “我在火车上，还有半个小时” (Wǒ zài huǒ chē shàng, hái yǒu bàn ge xiǎo shí): belum sampai. Jawaban benar: B.',
  ('我 还 没 到 家 ， 我 在 火车 上 。', 'Aku belum sampai di rumah, aku masih di kereta.'),
  ['Soal tersirat: “还有 + waktu” berarti proses belum selesai.', '还 没 + kata kerja = belum…: 还没到.'])
q('小红 住 在 家 吗 ？', ['不 住 在 家', '住 在 家', '住 在 商店', '住 在 医院'], 0, 'tersirat: ia tidak tinggal di rumah orang tua',
  [('Benar (tersirat). Ia 回家 pada hari Jumat sore setelah kuliah dan dihubungi ibu yang menunggu di rumah. Tidak ada kalimat “aku tidak tinggal di rumah”; kamu menyimpulkannya dari “回家”.', '我 不 住 在 家 。', 'Aku tidak tinggal di rumah.'),
   ('住在家 (zhù zài jiā) = tinggal di rumah. Salah: kalau ia tinggal di rumah, ia tidak perlu naik kereta tiga jam untuk 回家.', '我 住 在 家 。', 'Aku tinggal di rumah.'),
   ('住在商店 (zhù zài shāng diàn) = tinggal di toko. Tidak disebut dan tidak masuk akal.', '我 在 商店 工作 。', 'Aku bekerja di toko.'),
   ('住在医院 (zhù zài yī yuàn) = tinggal di rumah sakit. Tidak disebut dalam cerita.', '妈妈 在 医院 工作 。', 'Ibu bekerja di rumah sakit.')],
  'Ia pulang naik kereta selama tiga jam pada hari Jumat (星期五…回家): rumah orang tuanya jauh dari kampus. Jawaban benar: A.',
  ('我 在 学校 ， 星期 五 回 家 。', 'Aku di kampus, hari Jumat aku pulang ke rumah.'),
  ['Soal tersirat: 回家 menunjukkan ia sedang berada di tempat lain.', '住 + 在 + tempat = tinggal di tempat itu.'])

# ===== Cerita 3: anak-anak dan televisi
q('爸爸 有 几 个 孩子 ？', ['两 个', '三 个', '一|yí 个', '四 个'], 0, 'tersurat: jumlah anak',
  [('Benar. “我有两个孩子” (aku punya dua anak): putra dan putri.', '我 有 两 个 孩子 。', 'Aku punya dua anak.'),
   ('三个 (sān ge) = tiga. Salah: hanya ada putra dan putri.', '我 有 三 个 朋友 。', 'Aku punya tiga teman.'),
   ('一个 (yí ge) = satu. Salah: ada dua anak.', '我 有 一|yí 个 孩子 。', 'Aku punya satu anak.'),
   ('四个 (sì ge) = empat. Salah: hanya dua anak.', '他 有 四 个 朋友 。', 'Dia punya empat teman.')],
  'Kalimat pertama: “我是爸爸，我有两个孩子” (Wǒ shì bà ba, wǒ yǒu liǎng ge hái zi). Jawaban benar: A.',
  ('我 有 两 个 孩子 。', 'Aku punya dua anak.'),
  ['Sebelum 个 angka “dua” memakai 两 (liǎng), bukan 二: 两个孩子.', '儿子 + 女儿 = 孩子 (anak-anak).'])
q('女儿 几 点 下课 ？', ['三 点', '四 点', '五 点', '六 点'], 1, 'tersurat: jam pulang sekolah',
  [('三点 (sān diǎn) = pukul tiga. Tidak disebut dalam cerita.', '我 三 点 下课 。', 'Aku pulang sekolah pukul tiga.'),
   ('Benar. “下午四点，女儿下课” (sore pukul empat putriku pulang sekolah).', '女儿 四 点 下课 。', 'Putriku pulang sekolah pukul empat.'),
   ('五点 (wǔ diǎn) = pukul lima. Tidak disebut dalam cerita.', '我 五 点 下班 。', 'Aku pulang kerja pukul lima.'),
   ('六点 (liù diǎn) = pukul enam. Itu jam makan (六点我们吃饭), bukan jam pulang sekolah.', '六 点 我们 吃 饭 。', 'Pukul enam kita makan.')],
  'Kalimat ketiga: “下午四点，女儿下课，我开车去学校找她” (Xià wǔ sì diǎn, nǚ ér xià kè…). Jawaban benar: B.',
  ('女儿 下午 四 点 下课 。', 'Putriku pulang sekolah pukul empat sore.'),
  ['下课 = kelas selesai (pulang sekolah); 上课 = kelas mulai. Dengarkan 四 (sì) dan 十 (shí): mudah tertukar.', '找 (zhǎo) = mencari; di sini “menjemput”.'])
q('回 家 ， 儿子 在 做 什么 ？', ['玩 电脑', '看 电视', '读书', '做饭'], 0, 'tersurat: kegiatan putra',
  [('Benar. “儿子在玩电脑” (putraku sedang main komputer).', '儿子 在 玩 电脑 。', 'Putraku sedang main komputer.'),
   ('看电视 (kàn diàn shì) = menonton televisi. Itu keinginan putri (女儿想看电视), bukan kegiatan putra.', '女儿 想 看 电视 。', 'Putriku ingin menonton televisi.'),
   ('读书 (dú shū) = belajar/membaca. Itu yang disuruh ayah kepada mereka, bukan yang sedang dilakukan putra.', '你们 读书 吧 。', 'Belajarlah kalian.'),
   ('做饭 (zuò fàn) = memasak. Tidak disebut untuk putra.', '妈妈 在 家 做饭 。', 'Ibu memasak di rumah.')],
  'Kalimat keempat: “回家，儿子在玩电脑，女儿想看电视” (Huí jiā, ér zi zài wán diàn nǎo…). Jawaban benar: A.',
  ('儿子 在 玩 电脑 。', 'Putraku sedang main komputer.'),
  ['在 + kata kerja = sedang melakukan: 在玩电脑. Siapa melakukan apa: 儿子 = putra, 女儿 = putri.', '想 + kata kerja = ingin melakukan.'])
q('女儿 看 电视 的 时间 是 多少 分钟 ？', ['二 十 分钟', '三 十 分钟', '四 十 分钟', '六 十 分钟'], 1, 'tersirat: setengah jam = 30 menit',
  [('二十分钟 (èr shí fēn zhōng) = dua puluh menit. Salah: setengah jam lebih lama dari itu.', '我 学习 二 十 分钟 。', 'Aku menunggu dua puluh menit.'),
   ('Benar (tersirat). Putri minta “半个小时”, ayah menjawab “可以”. Cerita tidak menyebut “三十分钟”; kamu menghitungnya: 半个小时 = 30 menit.', '半 个 小时 是 三 十 分钟 。', 'Setengah jam adalah tiga puluh menit.'),
   ('四十分钟 (sì shí fēn zhōng) = empat puluh menit. Salah: setengah jam = 30 menit.', '我 学习 四 十 分钟 。', 'Aku belajar empat puluh menit.'),
   ('六十分钟 (liù shí fēn zhōng) = enam puluh menit = satu jam. Salah: yang diminta setengah jam.', '一|yí 个 小时 是 六 十 分钟 。', 'Satu jam adalah enam puluh menit.')],
  'Putri meminta “半个小时” dan ayah setuju. 半个小时 = 三十分钟 (sān shí fēn zhōng). Jawaban benar: B.',
  ('半 个 小时 是 三 十 分钟 。', 'Setengah jam adalah tiga puluh menit.'),
  ['Soal tersirat: ubah satuan, 一个小时 = 60 menit, 半个小时 = 30 menit.', '分钟 (fēn zhōng) = menit; 小时 (xiǎo shí) = jam.'])
q('女儿 可以 看 电视 吗 ？', ['可以 看 半 个 小时', '不 可以 看', '可以 看 一|yí 个 小时', '玩 电脑'], 0, 'tersirat: ayah mengizinkan',
  [('Benar (tersirat). Awalnya ayah berkata “现在不可以看电视”, tetapi saat putri minta setengah jam, ayah menjawab “好，可以”. Jadi izin diberikan untuk setengah jam.', '你 可以 看 半 个 小时 。', 'Kamu boleh menonton setengah jam.'),
   ('不可以看 (bù kě yǐ kàn) = tidak boleh menonton. Itu jawaban ayah PERTAMA; setelah putri minta setengah jam, ayah berkata “可以”.', '现在 不 可以 看 电视 。', 'Sekarang tidak boleh menonton televisi.'),
   ('可以看一个小时 (kě yǐ kàn yí ge xiǎo shí) = boleh menonton satu jam. Salah: yang diminta dan disetujui setengah jam.', '我 想 看 一|yí 个 小时 。', 'Aku mau menonton satu jam.'),
   ('玩电脑 (wán diàn nǎo) = main komputer. Itu kegiatan putra, bukan izin yang diberikan kepada putri.', '儿子 在 玩 电脑 。', 'Putraku sedang main komputer.')],
  'Ayah berkata “现在不可以看电视” lalu “好，可以” (Hǎo, kě yǐ) setelah putri minta setengah jam. Jawaban benar: A.',
  ('好 ， 你 可以 看 电视 。', 'Baik, kamu boleh menonton televisi.'),
  ['Soal tersirat: ikuti urutan kejadian; jawaban terakhir ayah yang berlaku.', '可以 (kě yǐ) = boleh; 可以 + kata kerja + 吗 = “bolehkah …?”.'])

# ===== Dialog 1-5 (satu soal per dialog)
q('他们 几 点 吃 饭 ？', ['五 点 半', '六 点', '五 点', '七 点'], 1, 'tersurat: jam makan',
  [('五点半 (wǔ diǎn bàn) = pukul setengah enam. Itu jam Xiao Ming pulang kerja, bukan jam makan.', '我 五 点 半 下班 。', 'Aku pulang kerja pukul setengah enam.'),
   ('Benar. Xiao Hong berkata “我们六点在饭店吃饭吧” (kita makan di restoran pukul enam ya).', '我们 六 点 吃 饭 。', 'Kita makan pukul enam.'),
   ('五点 (wǔ diǎn) = pukul lima. Tidak disebut dalam dialog.', '我 五 点 起床 。', 'Aku bangun pukul lima.'),
   ('七点 (qī diǎn) = pukul tujuh. Tidak disebut dalam dialog.', '我 七 点 回 家 。', 'Aku pulang pukul tujuh.')],
  'Xiao Hong berkata “我们六点在饭店吃饭吧” (Wǒ men liù diǎn zài fàn diàn chī fàn ba). Jawaban benar: B.',
  ('我们 六 点 在 饭店 吃 饭 吧 。', 'Kita makan di restoran pukul enam ya.'),
  ['Dua jam muncul dalam dialog: jam pulang (五点半) dan jam makan (六点); soal menanyakan jam makan.', '…吧 mengajak atau mengusulkan.'])
q('妈妈 想 小明 做 什么 ？', ['读书', '看 电视', '睡觉', '做饭'], 0, 'tersirat: ibu ingin ia belajar',
  [('Benar (tersirat). Xiao Ming sedang menonton televisi, lalu ibu bertanya “你的书呢？” (bukumu mana?). Ibu tidak berkata “belajarlah”; kamu menyimpulkan bahwa ia ingin anaknya membaca/belajar.', '你 的 书 呢 ？ 你 读书 吧 。', 'Bukumu mana? Belajarlah.'),
   ('看电视 (kàn diàn shì) = menonton televisi. Itu yang sedang dilakukan Xiao Ming, bukan yang ibu inginkan.', '我 正在 看 电视 呢 。', 'Aku sedang menonton televisi.'),
   ('睡觉 (shuì jiào) = tidur. Tidak disebut dalam dialog.', '我 十 点 睡觉 。', 'Aku tidur pukul sepuluh.'),
   ('做饭 (zuò fàn) = memasak. Tidak disebut dalam dialog.', '妈妈 在 做饭 。', 'Ibu sedang memasak.')],
  'Ibu bertanya “你的书呢？” (Nǐ de shū ne?) saat Xiao Ming menonton TV: ia ingin anaknya membaca buku. Jawaban benar: A.',
  ('你 的 书 呢 ？ 你 读书 吧 。', 'Bukumu mana? Belajarlah.'),
  ['Soal tersirat: pertanyaan “bukumu mana?” bisa berarti “kenapa kamu tidak belajar?”.', '名词 + 呢？ = “… mana?”.'])
q('现在 是 什么 时候 ？', ['早上', '中午', '下午', '晚上'], 1, 'tersirat: pukul 12 = siang',
  [('早上 (zǎo shang) = pagi. Salah: pagi tidak identik dengan pukul 12 dan makan siang.', '我 早上 六 点 起床 。', 'Aku bangun pukul enam pagi.'),
   ('Benar (tersirat). “十二点了，我想吃午饭”: pukul dua belas dan waktunya makan siang. Tidak ada yang berkata “zhōng wǔ”; kamu menyimpulkannya.', '中午 十 二 点 ， 我 吃 午饭 。', 'Siang pukul dua belas aku makan siang.'),
   ('下午 (xià wǔ) = sore/siang setelah tengah hari. Salah: pukul dua belas adalah 中午.', '下午 四 点 ， 我 下课 。', 'Sore pukul empat aku pulang sekolah.'),
   ('晚上 (wǎn shang) = malam. Salah: orang tidak makan siang di malam hari.', '晚上 十 点 ， 我 睡觉 。', 'Malam pukul sepuluh aku tidur.')],
  'Pukul 十二点 dan 想吃午饭 (xiǎng chī wǔ fàn) → 中午 (zhōng wǔ). Jawaban benar: B.',
  ('十 二 点 是 中午 。', 'Pukul dua belas adalah tengah hari.'),
  ['Soal tersirat: kata 午饭 (makan siang) mengandung 午 = tengah hari.', 'Urutan waktu: 早上 → 中午 → 下午 → 晚上.'])
q('小王 怎么 来 晚 了 ？', ['火车 晚 了', '他 起床 晚 了', '他 没 有 车', '他 生病 了'], 0, 'tersurat: sebab terlambat',
  [('Benar. Xiao Wang berkata “火车晚了一个小时” (keretanya terlambat satu jam).', '火车 晚 了 一|yí 个 小时 。', 'Kereta terlambat satu jam.'),
   ('他起床晚了 (tā qǐ chuáng wǎn le) = ia bangun kesiangan. Tidak disebut; penyebabnya keretanya.', '我 今天 起床 晚 了 。', 'Hari ini aku bangun kesiangan.'),
   ('他没有车 (tā méi yǒu chē) = ia tidak punya mobil. Tidak disebut; ia memang naik kereta.', '我 没 有 车 。', 'Aku tidak punya mobil.'),
   ('他生病了 (tā shēng bìng le) = ia sakit. Tidak disebut dalam dialog.', '他 生病 了 ， 在 家 休息 。', 'Dia sakit, beristirahat di rumah.')],
  'Xiao Wang berkata “火车晚了一个小时” (Huǒ chē wǎn le yí ge xiǎo shí). Jawaban benar: A.',
  ('对不起 ， 我 来 晚 了 。', 'Maaf, aku datang terlambat.'),
  ['晚 (wǎn) = terlambat/malam; 来晚了 = datang terlambat. 没事 = tidak apa-apa.', 'Kata kerja + 了 dan lama waktu: 晚了一个小时 = terlambat satu jam.'])
q('爸爸 星期 六 上班 吗 ？', ['不 上班', '上班', '上学', '在 公司 工作'], 0, 'tersirat: Sabtu ia libur',
  [('Benar (tersirat). Ia berkata “星期六我在家，我们去吧”: ia ada di rumah dan mengajak anaknya bermain. Tidak ada kalimat “aku tidak bekerja”; kamu menyimpulkannya.', '星期 六 我 不 上班 。', 'Hari Sabtu aku tidak bekerja.'),
   ('上班 (shàng bān) = berangkat/masuk kerja. Salah: ia ada di rumah pada hari Sabtu.', '星期 五 我 上班 。', 'Hari Jumat aku berangkat kerja.'),
   ('上学 (shàng xué) = berangkat sekolah. Ayah tidak bersekolah; yang bersekolah anak-anak.', '女儿 上学 。', 'Putriku berangkat sekolah.'),
   ('在公司工作 (zài gōng sī gōng zuò) = bekerja di perusahaan. Salah: Sabtu ia di rumah.', '我 在 公司 工作 。', 'Aku bekerja di perusahaan.')],
  'Ayah berkata “星期六我在家，我们去吧” (Xīng qī liù wǒ zài jiā…): ia di rumah, jadi tidak bekerja. Jawaban benar: A.',
  ('星期 六 我 在 家 ， 不 上班 。', 'Hari Sabtu aku di rumah, tidak bekerja.'),
  ['Soal tersirat: “di rumah” pada hari kerja/libur memberi petunjuk tentang bekerja atau tidak.', '不 + 上班 = tidak bekerja; 上班 / 下班 = berangkat / pulang kerja.'])

assert len(Q) == 20, len(Q)
GROUPS = [('s1', Q[0:5]), ('s2', Q[5:10]), ('s3', Q[10:15])] + [('d%d' % (i + 1), [Q[15 + i]]) for i in range(5)]
