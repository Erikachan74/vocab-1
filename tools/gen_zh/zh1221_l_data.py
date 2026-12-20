"""Data Listening-33 (Mandarin HSK 1, Senin 21 Des 2026): tema Pekerjaan dan Tempat Kerja. 3 cerita x 5 soal + 5 dialog singkat x 1 soal = 20 soal."""
from zh1221_l_lex import *

# ---------- CERITA ----------  (id, judul, kode penutur, deskripsi, [(kalimat dsl, terjemahan)])
STORIES = [
 ('s1', 'Hari pertama di perusahaan baru', 'm', 'Xiao Hong bercerita tentang hari pertamanya bekerja di perusahaan baru.', [
  ('我 叫 小红 ， 今天 是 我 在 新 公司 工作 的 第 一 天 。', 'Aku bernama Xiao Hong, hari ini adalah hari pertamaku bekerja di perusahaan baru.'),
  ('我 早上 七 点 起床 ， 坐 车 去 公司 ， 八 点 半 到 。', 'Aku bangun pukul tujuh pagi, naik kendaraan ke perusahaan, dan tiba pukul setengah sembilan.'),
  ('王女士 说 ： “ 你 好 ！ 请 坐 。 你 想 喝 水 吗 ？ ”', 'Bu Wang berkata: “Halo! Silakan duduk. Maukah kamu minum air?”'),
  ('我 说 ： “ 谢谢 ， 我 想 喝 一 杯 水 。 ”', 'Aku berkata: “Terima kasih, aku ingin minum segelas air.”'),
  ('王女士 说 ： “ 今天 公司 很 忙 ， 上午 你 读 一下 书 ， 下午 你 工作 。 ”', 'Bu Wang berkata: “Hari ini perusahaan sangat sibuk, pagi kamu baca-baca bacaan dulu, sore kamu bekerja.”'),
  ('下班 的 时候 ， 我 很 高兴 ， 我 想 明天 再 来 。', 'Saat pulang kerja aku sangat senang, aku ingin datang lagi besok.'),
 ]),
 ('s2', 'Bekerja di restoran', 'l', 'David bercerita tentang pekerjaannya di sebuah restoran.', [
  ('我 叫 大卫 ， 我 在 一 家 饭店 工作 。', 'Aku bernama David, aku bekerja di sebuah restoran.'),
  ('我 中午 十 一 点 上班 ， 晚上 九 点 下班 。', 'Aku masuk kerja pukul sebelas siang dan pulang kerja pukul sembilan malam.'),
  ('饭店 里 人 很 多 ， 我 没有 时间 休息 。', 'Di restoran banyak orang, aku tidak punya waktu istirahat.'),
  ('先生 问 我 ： “ 请问 ， 你们 有 面条儿 吗 ？ ”', 'Seorang tuan bertanya padaku: “Permisi, apakah kalian ada mi?”'),
  ('我 说 ： “ 对不起 ， 现在 没有 面条儿 ， 有 米饭 和 饺子 。 ”', 'Aku berkata: “Maaf, sekarang tidak ada mi, yang ada nasi dan pangsit.”'),
  ('先生 说 ： “ 好 ， 那 我 吃 饺子 吧 。 ”', 'Tuan itu berkata: “Baik, kalau begitu aku makan pangsit saja.”'),
 ]),
 ('s3', 'Seorang dokter yang sibuk', 'm', 'Dokter Wang bercerita tentang hari kerjanya di rumah sakit.', [
  ('我 是 王医生 ， 我 在 医院 工作 。', 'Aku adalah dokter Wang, aku bekerja di rumah sakit.'),
  ('我 星期一 、 星期二 和 星期三 上班 ， 星期四 、 星期五 、 星期六 和 星期天 都 休息 。', 'Aku masuk kerja hari Senin, Selasa, dan Rabu; hari Kamis, Jumat, Sabtu, dan Minggu aku istirahat semuanya.'),
  ('今天 是 星期三 ， 上午 我 给 十 个 人 看病 。', 'Hari ini hari Rabu, pagi tadi aku memeriksa sepuluh orang.'),
  ('中午 我 没有 时间 吃 饭 ， 只|zhǐ 喝 了 一 杯 茶 。', 'Siang hari aku tidak sempat makan, hanya minum secangkir teh.'),
  ('下午 一 个 小朋友 来 看病 ， 他 有点儿 不 高兴 。', 'Sore hari seorang anak kecil datang berobat, dia agak tidak senang.'),
  ('我 说 ： “ 没关系 ， 你 多 喝 水 ， 休息 一下 ， 明天 会 好 的 。 ”', 'Aku berkata: “Tidak apa-apa, minumlah banyak air, istirahat sebentar, besok akan sembuh.”'),
 ]),
]

# ---------- DIALOG ----------  m = wanita (sid 3), l = pria (sid 60)
DIALOGS = [
 ('d1', 'Telepon ke perusahaan', 'Xiao Hong menelepon perusahaan untuk mencari Tuan Wang.', [
  ('m', '小红', '喂 ， 您 好 ！ 请问 王先生 在 吗 ？', 'Halo! Permisi, apakah Tuan Wang ada?'),
  ('l', '小李', '对不起 ， 他 现在 不 在 公司 。 请 您 下午 再 打电话 。', 'Maaf, dia sedang tidak di perusahaan. Silakan Anda menelepon lagi sore nanti.'),
  ('m', '小红', '好 ， 谢谢 ！ 再见 。', 'Baik, terima kasih! Sampai jumpa.'),
 ]),
 ('d2', 'Minta izin tidak masuk kerja', 'Xiao Ming meminta izin kepada atasannya untuk istirahat satu hari.', [
  ('m', '小明', '王先生 ， 我 明天 想 休息 一 天 ， 可以 吗 ？', 'Tuan Wang, besok aku ingin istirahat satu hari, boleh?'),
  ('l', '王先生', '你 明天 有 什么 事 ？', 'Besok kamu ada urusan apa?'),
  ('m', '小明', '我 的 孩子 生病 了 ， 我 想 在 家 。', 'Anakku sakit, aku ingin di rumah.'),
  ('l', '王先生', '好 ， 你 回家 吧 。', 'Baik, kamu pulang saja.'),
 ]),
 ('d3', 'Bertanya pekerjaan', 'Dua teman baru berkenalan dan membicarakan pekerjaan mereka.', [
  ('m', '小红', '你 做 什么 工作 ？', 'Kamu bekerja sebagai apa?'),
  ('l', '大卫', '我 是 老师 ， 在 学校 工作 。 你 呢 ？', 'Aku guru, bekerja di sekolah. Kalau kamu?'),
  ('m', '小红', '我 在 公司 工作 。', 'Aku bekerja di perusahaan.'),
 ]),
 ('d4', 'Hujan sepulang kerja', 'Dua rekan kerja melihat hujan di luar saat pulang kerja.', [
  ('m', '小红', '小王 ， 你 看 ， 外边 在 下雨 。', 'Xiao Wang, lihat, di luar sedang hujan.'),
  ('l', '小王', '是 的 ， 我 没有 车 ， 怎么 回家 ？', 'Iya, aku tidak punya kendaraan, bagaimana pulangnya?'),
  ('m', '小红', '我 开车 ， 你 和 我 一起 回家 吧 。', 'Aku bawa mobil, kamu pulang bersamaku saja.'),
 ]),
 ('d5', 'Libur akhir pekan', 'Dua teman membicarakan siapa yang bekerja pada hari Sabtu.', [
  ('m', '小明', '你 星期六 上班 吗 ？', 'Apakah hari Sabtu kamu masuk kerja?'),
  ('l', '小李', '不 上班 ， 我 星期六 和 星期天 都 休息 。 你 呢 ？', 'Tidak, hari Sabtu dan Minggu aku libur semuanya. Kalau kamu?'),
  ('m', '小明', '我 星期六 上班 ， 星期天 休息 。', 'Aku masuk kerja hari Sabtu, hari Minggu libur.'),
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


# ===== Cerita 1: Hari pertama di perusahaan baru
q('小红 几 点 到 公司 ？', ['七 点', '八 点', '八 点 半', '九 点'], 2, 'tersurat: jam tiba',
  [('%s = pukul tujuh. Salah: pukul tujuh adalah saat ia bangun, bukan saat tiba.' % P('七 点'), '我 早上 七 点 起床 。', 'Aku bangun pukul tujuh pagi.'),
   ('%s = pukul delapan. Salah: ia tiba pukul setengah sembilan, bukan pukul delapan tepat.' % P('八 点'), '我们 八 点 上课 。', 'Kami mulai kelas pukul delapan.'),
   ('Benar. “八点半到” (tiba pukul setengah sembilan).', '我 九 点 半 到 家 。', 'Aku tiba di rumah pukul setengah sepuluh.'),
   ('%s = pukul sembilan. Tidak disebut dalam cerita.' % P('九 点'), '我 九 点 下班 。', 'Aku pulang kerja pukul sembilan.')],
  'Kalimat kedua: “八点半到” (bā diǎn bàn dào), 半 = setengah, jadi pukul 08.30.',
  ('我 早上 八 点 半 到 公司 。', 'Pagi hari aku tiba di perusahaan pukul setengah sembilan.'),
  ['半 (bàn) = setengah: 八点半 = pukul 8.30 (delapan lewat tiga puluh menit).', '到 (dào) = tiba / sampai: 到公司 = tiba di perusahaan.'])
q('小红 怎么 去 公司 ？', ['开车', '坐 车', '坐 火车', '坐 飞机'], 1, 'tersurat: cara ke perusahaan',
  [('%s = mengemudi sendiri. Salah: ia berkata “坐车”, yaitu naik kendaraan, bukan mengemudi.' % P('开车'), '我 爸爸 开车 去 公司 。', 'Ayahku mengemudi ke perusahaan.'),
   ('Benar. “坐车去公司” (naik kendaraan ke perusahaan).', '我们 坐 车 去 学校 。', 'Kami naik kendaraan ke sekolah.'),
   ('%s = naik kereta api. Tidak disebut dalam cerita.' % P('坐 火车'), '他 坐 火车 去 学校 。', 'Dia naik kereta api ke sekolah.'),
   ('%s = naik pesawat. Tidak disebut; tidak masuk akal untuk berangkat kerja.' % P('坐 飞机'), '我 想 坐 飞机 去 中国 。', 'Aku ingin naik pesawat ke Tiongkok.')],
  'Kalimat kedua: “坐车去公司” (zuò chē qù gōng sī).',
  ('我 坐 车 去 公司 。', 'Aku naik kendaraan ke perusahaan.'),
  ['坐 (zuò) + kendaraan = naik / menumpang: 坐车, 坐火车. 开车 = mengemudi sendiri.', '去 (qù) + tempat = pergi ke tempat itu: 去公司. Urutan kegiatan: 坐车 dulu, lalu 去公司.'])
q('王女士 说 今天 公司 怎么样 ？', ['很 忙', '很 冷', '很 新', '很 大'], 0, 'tersurat: keadaan perusahaan hari ini',
  [('Benar. “今天公司很忙” (hari ini perusahaan sangat sibuk).', '今天 我 很 忙 。', 'Hari ini aku sangat sibuk.'),
   ('%s = sangat dingin. Salah: yang disebut sibuk, bukan cuaca.' % P('很 冷'), '外边 很 冷 。', 'Di luar sangat dingin.'),
   ('%s = sangat baru. Salah: 新 dipakai untuk “perusahaan baru” milik Xiao Hong, bukan keadaan hari ini.' % P('很 新'), '这 是 我 的 新 手机 。', 'Ini ponsel baruku.'),
   ('%s = sangat besar. Tidak disebut dalam cerita.' % P('很 大'), '这 家 公司 很 大 。', 'Perusahaan ini sangat besar.')],
  'Kalimat kelima: “今天公司很忙” (jīn tiān gōng sī hěn máng).',
  ('今天 公司 很 忙 。', 'Hari ini perusahaan sangat sibuk.'),
  ['忙 (máng) = sibuk, kata sifat: 很忙 = sangat sibuk; 不忙 = tidak sibuk.', '很 (hěn) + kata sifat, tanpa 是: 公司很忙, bukan 公司是很忙.'])
q('小红 喜欢 这 个 工作 吗 ？', ['喜欢', '不 喜欢', '她 想 回家 休息', '她 想 找 新 工作'], 0, 'tersirat: “很高兴, 想明天再来”',
  [('Benar (tersirat). “我很高兴，我想明天再来” (aku sangat senang, aku ingin datang lagi besok): ia suka. Tidak ada kalimat “aku suka pekerjaan ini”; kamu menyimpulkannya.', '我 喜欢 我 的 工作 。', 'Aku suka pekerjaanku.'),
   ('%s = tidak suka. Salah: orang yang tidak suka tidak akan “很高兴” dan ingin datang lagi.' % P('不 喜欢'), '我 不 喜欢 这 个 菜 。', 'Aku tidak suka masakan ini.'),
   ('%s = ia ingin pulang beristirahat. Salah: ia justru ingin datang lagi besok.' % P('她 想 回家 休息'), '我 想 回家 休息 。', 'Aku ingin pulang beristirahat.'),
   ('%s = ia ingin mencari pekerjaan baru. Salah: ini hari pertama di pekerjaan barunya.' % P('她 想 找 新 工作'), '他 在 找 工作 。', 'Dia sedang mencari pekerjaan.')],
  'Kalimat terakhir: “我很高兴，我想明天再来” (wǒ hěn gāo xìng, wǒ xiǎng míng tiān zài lái): ia senang dan ingin kembali.',
  ('我 很 高兴 ， 明天 再 来 。', 'Aku sangat senang, besok datang lagi.'),
  ['高兴 (gāo xìng) = senang; 再来 = datang lagi. “想……再来” menunjukkan ia suka.', 'Soal tersirat perasaan: lihat kata perasaan (高兴) dan rencana (想明天再来).'])
q('王女士 是 谁 ？', ['小红 公司 的 人', '小红 的 同学', '医生', '小红 的 妈妈'], 0, 'tersirat: ia menyambut dan mengatur pekerjaan',
  [('Benar (tersirat). Ia menyambut Xiao Hong, menyuruhnya duduk, dan mengatur pekerjaan hari ini (“今天公司很忙……下午你工作”): ia orang dari perusahaan itu. Tidak ada kalimat “Bu Wang bekerja di perusahaan”; kamu menyimpulkannya.', '王女士 在 公司 工作 。', 'Bu Wang bekerja di perusahaan.'),
   ('%s = teman sekelas Xiao Hong. Salah: teman sekelas tidak mengatur pekerjaan di perusahaan.' % P('小红 的 同学'), '小红 的 同学 在 学校 。', 'Teman sekelas Xiao Hong ada di sekolah.'),
   ('%s = dokter. Tidak ada petunjuk; mereka tidak membicarakan sakit atau rumah sakit.' % P('医生'), '医生 在 医院 工作 。', 'Dokter bekerja di rumah sakit.'),
   ('%s = ibu Xiao Hong. Salah: Xiao Hong menyebutnya 王女士 dan mereka baru bertemu hari ini.' % P('小红 的 妈妈'), '我 妈妈 在 家 。', 'Ibuku ada di rumah.')],
  'Bu Wang berkata “你好！请坐”, “今天公司很忙”, dan mengatur kerja Xiao Hong: ia orang perusahaan itu.',
  ('王女士 说 ： “ 请 坐 。 ”', 'Bu Wang berkata: “Silakan duduk.”'),
  ['女士 (nǚ shì) = ibu / nyonya, sapaan sopan untuk perempuan. 王女士 = Bu Wang.', 'Soal tersirat peran: lihat apa yang dilakukan orang itu (menyambut, mengatur kerja) untuk menebak hubungannya.'])

# ===== Cerita 2: Bekerja di restoran
q('大卫 在 哪儿 工作 ？', ['饭店', '医院', '学校', '商店'], 0, 'tersurat: tempat kerja',
  [('Benar. “我在一家饭店工作” (aku bekerja di sebuah restoran).', '我 在 饭店 吃 饭 。', 'Aku makan di restoran.'),
   ('%s = rumah sakit. Salah: rumah sakit adalah tempat kerja dokter, bukan David.' % P('医院'), '医生 在 医院 工作 。', 'Dokter bekerja di rumah sakit.'),
   ('%s = sekolah. Tidak disebut dalam cerita.' % P('学校'), '老师 在 学校 工作 。', 'Guru bekerja di sekolah.'),
   ('%s = toko. Tidak disebut dalam cerita.' % P('商店'), '我 想 去 商店 买 东西 。', 'Aku ingin pergi ke toko membeli barang.')],
  'Kalimat pertama: “我在一家饭店工作” (wǒ zài yì jiā fàn diàn gōng zuò).',
  ('我 在 饭店 工作 。', 'Aku bekerja di restoran.'),
  ['在 + tempat + 工作 = bekerja di …: 在饭店工作. 在 diletakkan sebelum kata kerja.', '家 (jiā) = penggolong untuk toko, restoran, perusahaan: 一家饭店.'])
q('大卫 晚上 几 点 下班 ？', ['七 点', '八 点', '九 点', '十 点'], 2, 'tersurat: jam pulang kerja',
  [('%s = pukul tujuh. Tidak disebut dalam cerita.' % P('七 点'), '我 七 点 起床 。', 'Aku bangun pukul tujuh.'),
   ('%s = pukul delapan. Tidak disebut dalam cerita.' % P('八 点'), '我们 八 点 上课 。', 'Kami mulai kelas pukul delapan.'),
   ('Benar. “晚上九点下班” (pulang kerja pukul sembilan malam).', '我 晚上 九 点 回家 。', 'Aku pulang pukul sembilan malam.'),
   ('%s = pukul sepuluh. Salah: pukul sepuluh tidak disebut; pukul sebelas (siang) adalah jam masuknya.' % P('十 点'), '我 十 点 睡觉 。', 'Aku tidur pukul sepuluh.')],
  'Kalimat kedua: “晚上九点下班” (wǎn shang jiǔ diǎn xià bān).',
  ('我 晚上 九 点 下班 。', 'Aku pulang kerja pukul sembilan malam.'),
  ['下班 (xià bān) = pulang kerja; lawannya 上班 (shàng bān) = masuk kerja. Keduanya kata kerja terpisah.', '晚上 (malam) + jam + kata kerja: kata waktu ditaruh sebelum kata kerja.'])
q('先生 问 饭店 有 什么 ？', ['米饭', '饺子', '面条儿', '水果'], 2, 'tersurat: yang ditanyakan tuan itu',
  [('%s = nasi. Salah: nasi disebut David sebagai makanan yang ada, bukan yang ditanyakan.' % P('米饭'), '我 想 吃 米饭 。', 'Aku ingin makan nasi.'),
   ('%s = pangsit. Salah: pangsit dipilih belakangan, bukan yang ditanyakan.' % P('饺子'), '我 喜欢 吃 饺子 。', 'Aku suka makan pangsit.'),
   ('Benar. “你们有面条儿吗？” (apakah kalian ada mi?): ia menanyakan mi.', '我 想 吃 面条儿 。', 'Aku ingin makan mi.'),
   ('%s = buah-buahan. Tidak disebut dalam cerita.' % P('水果'), '我 想 买 水果 。', 'Aku ingin membeli buah.')],
  'Kalimat keempat: “请问，你们有面条儿吗？” (qǐng wèn, nǐ men yǒu miàn tiáo r ma).',
  ('请问 ， 你们 有 饺子 吗 ？', 'Permisi, apakah kalian ada pangsit?'),
  ['请问 (qǐng wèn) = permisi, mau bertanya: pembuka sopan sebelum bertanya.', '有……吗？ = apakah ada …? Jawaban: 有 (ada) atau 没有 (tidak ada).'])
q('大卫 一 天 工作 几 个 小时 ？', ['八 个 小时', '九 个 小时', '十 个 小时', '十 二 个 小时'], 2, 'tersirat: hitung jam masuk sampai jam pulang',
  [('%s = delapan jam. Salah hitung: dari pukul 11 sampai pukul 21 = 10 jam, bukan 8.' % P('八 个 小时'), '我 工作 八 个 小时 。', 'Aku bekerja delapan jam.'),
   ('%s = sembilan jam. Salah hitung: 21 − 11 = 10, bukan 9.' % P('九 个 小时'), '我 睡觉 九 个 小时 。', 'Aku tidur sembilan jam.'),
   ('Benar (tersirat). Masuk pukul 11 (十一点上班), pulang pukul 9 malam = 21.00 (晚上九点下班): 21 − 11 = 10 jam. Tidak ada kalimat “sepuluh jam”; kamu menghitungnya.', '他 工作 十 个 小时 。', 'Dia bekerja sepuluh jam.'),
   ('%s = dua belas jam. Salah hitung: itu terlalu lama.' % P('十 二 个 小时'), '我 休息 十 二 个 小时 。', 'Aku istirahat dua belas jam.')],
  'Masuk pukul 11 siang (十一点上班) dan pulang pukul 9 malam = pukul 21: 21 − 11 = 10 jam.',
  ('我 工作 八 个 小时 。', 'Aku bekerja delapan jam.'),
  ['小时 (xiǎo shí) = jam (lama waktu): 十个小时 = sepuluh jam. 点 (diǎn) = pukul (titik waktu).', 'Hitung: jam pulang dikurangi jam masuk. 晚上九点 = 21.00.'])
q('大卫 的 工作 怎么样 ？', ['很 忙', '不 忙', '很 新', '很 贵'], 0, 'tersirat: “人很多, 没有时间休息”',
  [('Benar (tersirat). “饭店里人很多，我没有时间休息” (banyak orang, tak sempat istirahat): pekerjaannya sangat sibuk. Kata 忙 tidak muncul; kamu menyimpulkannya.', '饭店 里 人 很 多 ， 我 很 忙 。', 'Di restoran banyak orang, aku sangat sibuk.'),
   ('%s = tidak sibuk. Salah: orang yang tidak sibuk punya waktu istirahat.' % P('不 忙'), '我 今天 不 忙 。', 'Hari ini aku tidak sibuk.'),
   ('%s = sangat baru. Tidak ada hubungannya dengan keadaan pekerjaan.' % P('很 新'), '这 家 饭店 很 新 。', 'Restoran ini sangat baru.'),
   ('%s = sangat mahal. Cerita tidak membicarakan harga.' % P('很 贵'), '这 个 很 贵 。', 'Yang ini sangat mahal.')],
  '“饭店里人很多，我没有时间休息”: tidak sempat istirahat berarti sangat sibuk (忙).',
  ('我 没有 时间 休息 。', 'Aku tidak punya waktu istirahat.'),
  ['没有时间 (méi yǒu shí jiān) = tidak punya waktu: cara halus mengatakan “sibuk” (忙).', 'Soal tersirat keadaan: ambil kesimpulan dari akibatnya (tidak sempat istirahat).'])

# ===== Cerita 3: Seorang dokter yang sibuk
q('王医生 在 哪儿 工作 ？', ['学校', '公司', '医院', '饭店'], 2, 'tersurat: tempat kerja dokter',
  [('%s = sekolah. Salah: sekolah adalah tempat kerja guru.' % P('学校'), '老师 在 学校 工作 。', 'Guru bekerja di sekolah.'),
   ('%s = perusahaan. Salah: perusahaan adalah tempat kerja Xiao Hong di cerita pertama.' % P('公司'), '我 在 公司 工作 。', 'Aku bekerja di perusahaan.'),
   ('Benar. “我在医院工作” (aku bekerja di rumah sakit).', '医生 在 医院 工作 。', 'Dokter bekerja di rumah sakit.'),
   ('%s = restoran. Salah: restoran adalah tempat kerja David.' % P('饭店'), '大卫 在 饭店 工作 。', 'David bekerja di restoran.')],
  'Kalimat pertama: “我是王医生，我在医院工作” (wǒ shì wáng yī shēng, wǒ zài yī yuàn gōng zuò).',
  ('王医生 在 医院 工作 。', 'Dokter Wang bekerja di rumah sakit.'),
  ['医生 (yī shēng) = dokter; 医院 (yī yuàn) = rumah sakit. Suku pertama sama (yī), suku kedua beda.', '王医生: nama keluarga dulu, lalu profesi: 王医生, 王老师, 王先生.'])
q('今天 上午 王医生 给 几 个 人 看病 ？', ['五 个', '八 个', '十 个', '十 二 个'], 2, 'tersurat: jumlah pasien pagi ini',
  [('%s = lima orang. Tidak disebut dalam cerita.' % P('五 个'), '我 有 五 个 朋友 。', 'Aku punya lima teman.'),
   ('%s = delapan orang. Tidak disebut dalam cerita.' % P('八 个'), '她 有 八 个 孩子 。', 'Dia punya delapan anak.'),
   ('Benar. “上午我给十个人看病” (pagi aku memeriksa sepuluh orang).', '医生 给 十 个 人 看病 。', 'Dokter memeriksa sepuluh orang.'),
   ('%s = dua belas orang. Tidak disebut dalam cerita.' % P('十 二 个'), '我们 有 十 二 个 人 。', 'Kami ada dua belas orang.')],
  'Kalimat ketiga: “上午我给十个人看病” (shàng wǔ wǒ gěi shí ge rén kàn bìng).',
  ('医生 上午 给 八 个 人 看病 。', 'Pagi hari dokter memeriksa delapan orang.'),
  ['看病 (kàn bìng) = berobat / memeriksa pasien. 给 + orang + 看病 = memeriksa seseorang.', '十 (shí) = sepuluh. Hati-hati: 十 shí dan 四 sì, bedanya sh- dan s-.'])
q('中午 王医生 喝 了 什么 ？', ['水', '茶', '牛奶', '没有 喝 东西'], 1, 'tersurat: minuman siang hari',
  [('%s = air. Salah: air disarankan kepada anak kecil di sore hari, bukan diminum dokter.' % P('水'), '我 想 喝 水 。', 'Aku ingin minum air.'),
   ('Benar. “只喝了一杯茶” (hanya minum secangkir teh).', '我 喝 了 一 杯 茶 。', 'Aku minum secangkir teh.'),
   ('%s = susu. Tidak disebut dalam cerita.' % P('牛奶'), '孩子 喜欢 喝 牛奶 。', 'Anak-anak suka minum susu.'),
   ('%s = tidak minum apa-apa. Salah: ia tidak makan, tetapi minum teh.' % P('没有 喝 东西'), '我 没有 喝 水 。', 'Aku tidak minum air.')],
  'Kalimat keempat: “中午我没有时间吃饭，只喝了一杯茶” (zhōng wǔ wǒ méi yǒu shí jiān chī fàn, zhǐ hē le yì bēi chá).',
  ('我 只|zhǐ 喝 了 一 杯 水 。', 'Aku hanya minum segelas air.'),
  ['杯 (bēi) = gelas / cangkir, juga penggolong minuman: 一杯茶, 一杯水.', '只 (zhǐ) + kata kerja = hanya …; 喝了 = sudah minum (了 menandai tindakan selesai).'])
q('明天 王医生 上班 吗 ？', ['上班', '不 上班 ， 休息', '去 学校', '去 公司'], 1, 'tersirat: hari ini Rabu, Kamis ia libur',
  [('%s = masuk kerja. Salah: ia masuk Senin sampai Rabu saja; besok Kamis ia libur.' % P('上班'), '我 星期一 上班 。', 'Hari Senin aku masuk kerja.'),
   ('Benar (tersirat). Hari ini Rabu (今天是星期三), jadi besok Kamis. Ia hanya masuk Senin, Selasa, Rabu, dan istirahat hari Kamis sampai Minggu. Tidak ada kalimat “besok dokter Wang libur”; kamu menyimpulkannya.', '我 星期四 休息 。', 'Hari Kamis aku istirahat.'),
   ('%s = pergi ke sekolah. Tidak ada petunjuk dalam cerita.' % P('去 学校'), '孩子 明天 去 学校 。', 'Anak itu besok pergi ke sekolah.'),
   ('%s = pergi ke perusahaan. Tidak ada petunjuk; ia dokter dan bekerja di rumah sakit.' % P('去 公司'), '我 明天 去 公司 。', 'Besok aku pergi ke perusahaan.')],
  'Hari ini Rabu (星期三) → besok Kamis (星期四); hari kerjanya Senin sampai Rabu saja, jadi Kamis ia libur.',
  ('今天 星期三 ， 明天 星期四 。', 'Hari ini Rabu, besok Kamis.'),
  ['Urutan hari: 星期一 → 星期二 → 星期三 → 星期四 → 星期五 → 星期六 → 星期天. Besok = hari sesudah hari ini.', 'Soal tersirat jadwal: cocokkan hari “besok” dengan daftar hari kerja dan hari libur.'])
q('那个 小朋友 怎么 了 ？', ['生病 了', '很 高兴', '要 买 书', '在 上班'], 0, 'tersirat: “来看病”',
  [('Benar (tersirat). “小朋友来看病” (anak itu datang berobat) dan dokter menyuruhnya minum air dan istirahat: ia sakit. Tidak ada kalimat “anak itu sakit”; kamu menyimpulkannya.', '他 生病 了 。', 'Dia sakit.'),
   ('%s = sangat senang. Salah: cerita berkata ia agak tidak senang (不高兴).' % P('很 高兴'), '我 今天 很 高兴 。', 'Hari ini aku sangat senang.'),
   ('%s = ingin membeli buku. Tidak ada petunjuk; ia di rumah sakit.' % P('要 买 书'), '我 要 买 书 。', 'Aku mau membeli buku.'),
   ('%s = sedang bekerja. Salah: ia anak kecil, bukan pekerja.' % P('在 上班'), '爸爸 在 上班 。', 'Ayah sedang bekerja.')],
  '“小朋友来看病” (xiǎo péng you lái kàn bìng): anak kecil itu datang berobat, jadi ia sakit.',
  ('孩子 生病 了 ， 在 家 休息 。', 'Anak itu sakit, istirahat di rumah.'),
  ['怎么了 (zěn me le) = ada apa / kenapa: menanyakan keadaan seseorang. 生病了 = sakit.', 'Soal tersirat sebab: orang yang 看病 (berobat) pasti sedang sakit.'])

# ===== Dialog 1: Telepon ke perusahaan
q('小红 下午 会 做 什么 ？', ['再 打电话', '去 公司', '看 医生', '回家'], 0, 'tersirat: “请您下午再打电话” dan “好”',
  [('Benar (tersirat). Xiao Li berkata “请您下午再打电话” (silakan telepon lagi sore nanti), dan Xiao Hong menjawab “好” (baik). Jadi sore nanti ia menelepon lagi. Tidak ada kalimat “aku akan menelepon lagi”; kamu menyimpulkannya.', '我 下午 再 打电话 。', 'Sore nanti aku menelepon lagi.'),
   ('%s = pergi ke perusahaan. Salah: ia hanya menelepon, dan Tuan Wang sedang tidak di perusahaan.' % P('去 公司'), '我 想 去 公司 。', 'Aku ingin pergi ke perusahaan.'),
   ('%s = menemui dokter. Tidak ada petunjuk dalam dialog.' % P('看 医生'), '我 明天 看 医生 。', 'Besok aku menemui dokter.'),
   ('%s = pulang. Tidak ada petunjuk dalam dialog.' % P('回家'), '我 下午 回家 。', 'Sore hari aku pulang.')],
  'Xiao Li: “请您下午再打电话”; Xiao Hong: “好，谢谢！”: ia setuju menelepon lagi sore nanti.',
  ('请 您 下午 再 打电话 。', 'Silakan Anda menelepon lagi sore nanti.'),
  ['再 (zài) + kata kerja = melakukan lagi: 再打电话 = menelepon lagi. 再见 = sampai jumpa (bertemu lagi).', '好 (hǎo) sebagai jawaban = setuju: Xiao Hong menerima saran itu.'])

# ===== Dialog 2: Minta izin tidak masuk kerja
q('小明 明天 想 做 什么 ？', ['去 公司 工作', '在 家 休息', '去 买 东西', '去 学校'], 1, 'tersurat: “想休息一天” dan “想在家”',
  [('%s = pergi bekerja ke perusahaan. Salah: ia justru meminta izin tidak masuk.' % P('去 公司 工作'), '我 明天 去 公司 工作 。', 'Besok aku pergi bekerja ke perusahaan.'),
   ('Benar. “我明天想休息一天” dan “我想在家” (besok aku ingin istirahat satu hari, aku ingin di rumah).', '我 明天 在 家 休息 。', 'Besok aku istirahat di rumah.'),
   ('%s = pergi membeli barang. Tidak disebut dalam dialog.' % P('去 买 东西'), '我 想 去 买 东西 。', 'Aku ingin pergi membeli barang.'),
   ('%s = pergi ke sekolah. Tidak disebut; anaknya sakit, bukan sekolah.' % P('去 学校'), '孩子 明天 去 学校 。', 'Anak itu besok pergi ke sekolah.')],
  'Xiao Ming: “我明天想休息一天” dan “我想在家” (wǒ míng tiān xiǎng xiū xi yì tiān; wǒ xiǎng zài jiā).',
  ('我 明天 想 休息 一 天 。', 'Besok aku ingin istirahat satu hari.'),
  ['想 (xiǎng) + kata kerja = ingin …: 想休息 = ingin istirahat. 可以……吗？ = boleh …?', '一天 (yì tiān) = satu hari. 一 berubah nada menjadi yì sebelum nada 1.'])

# ===== Dialog 3: Bertanya pekerjaan
q('大卫 做 什么 工作 ？', ['医生', '老师', '学生', '公司 的 人'], 1, 'tersurat: “我是老师”',
  [('%s = dokter. Salah: dokter bekerja di rumah sakit, bukan di sekolah.' % P('医生'), '医生 在 医院 工作 。', 'Dokter bekerja di rumah sakit.'),
   ('Benar. “我是老师，在学校工作” (aku guru, bekerja di sekolah).', '我 是 老师 。', 'Aku guru.'),
   ('%s = pelajar. Salah: pelajar belajar di sekolah, bukan bekerja di sana.' % P('学生'), '他 是 学生 。', 'Dia pelajar.'),
   ('%s = orang perusahaan. Salah: yang bekerja di perusahaan adalah Xiao Hong.' % P('公司 的 人'), '她 在 公司 工作 。', 'Dia bekerja di perusahaan.')],
  'David: “我是老师，在学校工作” (wǒ shì lǎo shī, zài xué xiào gōng zuò).',
  ('我 是 医生 ， 我 在 医院 工作 。', 'Aku dokter, aku bekerja di rumah sakit.'),
  ['做什么工作 (zuò shén me gōng zuò) = bekerja sebagai apa. Jawab dengan 是 + profesi: 我是老师.', '你呢？ (nǐ ne) = kalau kamu? Cara singkat mengembalikan pertanyaan.'])

# ===== Dialog 4: Hujan sepulang kerja
q('小王 会 怎么 回家 ？', ['坐 小红 的 车', '坐 火车', '坐 出租车', '开车'], 0, 'tersirat: “你和我一起回家吧”',
  [('Benar (tersirat). Xiao Wang tidak punya kendaraan, dan Xiao Hong mengajak “我开车，你和我一起回家吧” (aku bawa mobil, pulanglah bersamaku). Tidak ada kalimat “Xiao Wang naik mobil Xiao Hong”; kamu menyimpulkannya.', '我 坐 她 的 车 回家 。', 'Aku pulang naik kendaraannya.'),
   ('%s = naik kereta api. Tidak disebut dalam dialog.' % P('坐 火车'), '他 坐 火车 回家 。', 'Dia pulang naik kereta api.'),
   ('%s = naik taksi. Tidak disebut dalam dialog.' % P('坐 出租车'), '我们 坐 出租车 回家 。', 'Kami pulang naik taksi.'),
   ('%s = mengemudi sendiri. Salah: ia berkata 没有车 (tidak punya kendaraan).' % P('开车'), '我 爸爸 开车 回家 。', 'Ayahku mengemudi pulang.')],
  'Xiao Wang: “我没有车”; Xiao Hong: “我开车，你和我一起回家吧”: ia akan menumpang mobil Xiao Hong.',
  ('我 开车 ， 你 和 我 一起 回家 。', 'Aku bawa mobil, kamu pulang bersamaku.'),
  ['和 (hé) + orang + 一起 + kata kerja = bersama seseorang …: 和我一起回家. 吧 (ba) di akhir = ajakan lembut.', '没有车 (méi yǒu chē) = tidak punya kendaraan. 没有 untuk “tidak punya”, bukan 不有.'])

# ===== Dialog 5: Libur akhir pekan
q('星期六 谁 上班 ？', ['小李', '小明', '两 个 人 都 上班', '两 个 人 都 不 上班'], 1, 'tersurat: jawaban kedua orang',
  [('%s = Xiao Li. Salah: Xiao Li berkata hari Sabtu ia libur.' % P('小李'), '小李 星期六 休息 。', 'Xiao Li libur hari Sabtu.'),
   ('Benar. Xiao Ming: “我星期六上班，星期天休息” (hari Sabtu aku masuk kerja, hari Minggu libur).', '小明 星期六 上班 。', 'Xiao Ming masuk kerja hari Sabtu.'),
   ('%s = keduanya masuk. Salah: Xiao Li libur hari Sabtu.' % P('两 个 人 都 上班'), '我们 都 上班 。', 'Kami semua masuk kerja.'),
   ('%s = keduanya libur. Salah: Xiao Ming masuk kerja hari Sabtu.' % P('两 个 人 都 不 上班'), '我们 都 不 上班 。', 'Kami semua tidak masuk kerja.')],
  'Xiao Li: “星期六和星期天都休息”; Xiao Ming: “我星期六上班” (wǒ xīng qī liù shàng bān).',
  ('我 星期六 上班 ， 星期天 休息 。', 'Hari Sabtu aku masuk kerja, hari Minggu libur.'),
  ['都 (dōu) = semua, sebelum kata kerja: 都休息 = semuanya libur. 不 + 上班 = tidak masuk kerja.', '你呢？ = kalau kamu? Jawaban Xiao Ming menyebut keadaan berbeda dari Xiao Li.'])

assert len(Q) == 20, len(Q)
GROUPS = [('s1', Q[0:5]), ('s2', Q[5:10]), ('s3', Q[10:15])] + [('d%d' % (i + 1), [Q[15 + i]]) for i in range(5)]
