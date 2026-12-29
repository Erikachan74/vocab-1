"""Data Listening-47 (Mandarin HSK 1, Rabu 30 Des 2026): tema Film, Musik, dan Waktu Luang. 3 cerita x 5 soal + 5 dialog singkat x 1 soal = 20 soal."""
from zh1230_l_lex import *

# ---------- CERITA ----------  (id, judul, kode penutur, deskripsi, [(kalimat dsl, terjemahan)])
STORIES = [
 ('s1', 'Hari Minggu di bioskop', 'm', 'Xiao Hong pergi menonton film bersama temannya pada hari Minggu.', [
  ('我 叫 小红 ， 今天 是 星期天 。', 'Aku bernama Xiao Hong, hari ini hari Minggu.'),
  ('我 和 朋友 去 电影院 看 电影 ， 电影 下午 三 点 开始 。', 'Aku dan temanku pergi ke bioskop menonton film, filmnya mulai pukul tiga siang.'),
  ('电影 票 一 个 人 四 十 块 ， 我们 买 了 票 。', 'Tiket film satu orang empat puluh yuan, kami membeli tiket.'),
  ('电影 很 好看 ， 我们 都 很 喜欢 。', 'Filmnya bagus, kami semua sangat menyukainya.'),
  ('看 了 电影 ， 我们 去 饭店 吃 晚饭 。', 'Setelah menonton film, kami pergi makan malam di restoran.'),
  ('朋友 说 ： “ 今天 我 请 你 吃 饭 。 ”', 'Temanku berkata: “Hari ini aku traktir kamu makan.”'),
  ('我 很 高兴 ， 下 个 星期天 我 还 想 去 电影院 。', 'Aku sangat senang, hari Minggu depan aku masih ingin pergi ke bioskop.'),
 ]),
 ('s2', 'Lagu kesukaan Xiao Ming', 'l', 'Xiao Ming suka mendengarkan lagu, tetapi tidak pandai menyanyi.', [
  ('我 叫 小明 ， 我 很 喜欢 听 歌 。', 'Aku bernama Xiao Ming, aku sangat suka mendengarkan lagu.'),
  ('晚上 我 经常 在 家 听 歌 ， 不 看 电视 。', 'Pada malam hari aku sering mendengarkan lagu di rumah, tidak menonton TV.'),
  ('有 一 个 中国 歌 真 好听 ， 我 也 想 唱 。', 'Ada satu lagu Tiongkok yang enak sekali didengar, aku juga ingin menyanyikannya.'),
  ('我 在 房间 里 唱歌 ， 唱 了 二 十 分钟 。', 'Aku menyanyi di dalam kamar, menyanyi selama dua puluh menit.'),
  ('妈妈 在 外边 听见 了 ， 她 说 ： “ 小明 ， 你 休息 一下 吧 。 ”', 'Ibu mendengarnya dari luar, ia berkata: “Xiao Ming, istirahat sebentar ya.”'),
  ('我 不 会 唱 ， 只 会 听 。', 'Aku tidak bisa menyanyi, hanya bisa mendengarkan.'),
  ('现在 我 听 歌 的 时候 ， 不 唱 了 。', 'Sekarang saat mendengarkan lagu, aku tidak menyanyi lagi.'),
 ]),
 ('s3', 'Akhir pekan di rumah', 'm', 'Xiao Wang bercerita tentang hari Minggu di rumah: ayah menonton TV dan ibu memasak.', [
  ('我 叫 小王 ， 星期天 我 在 家 。', 'Aku bernama Xiao Wang, hari Minggu aku di rumah.'),
  ('爸爸 在 看 电视 ， 他 看 了 两 个 小时 电视 了 。', 'Ayah sedang menonton TV, ia sudah menonton TV dua jam.'),
  ('妈妈 在 做 晚饭 ， 我 在 房间 里 看书 。', 'Ibu sedang memasak makan malam, aku membaca buku di dalam kamar.'),
  ('我 听见 爸爸 说 ： “ 这个 电视 真 好看 ！ ”', 'Aku mendengar ayah berkata: “TV ini seru sekali!”'),
  ('我 去 看 了 一下 ， 有 很 多 人 在 唱歌 。', 'Aku pergi melihat sebentar, ada banyak orang sedang menyanyi.'),
  ('爸爸 说 ： “ 你 也 休息 一下 ， 来 看 吧 。 ”', 'Ayah berkata: “Kamu juga istirahat sebentar, ayo menonton.”'),
  ('我 和 爸爸 一起 看 电视 。', 'Aku dan ayah menonton TV bersama.'),
  ('妈妈 说 ： “ 来 吃 晚饭 吧 ！ ”', 'Ibu berkata: “Ayo makan malam!”'),
 ]),
]

# ---------- DIALOG ----------  m = wanita (sid 3), l = pria (sid 60)
DIALOGS = [
 ('d1', 'Istirahat di kelas', 'Guru memberi waktu istirahat kepada murid-murid.', [
  ('m', '王老师', '大家 休息 十 分钟 ， 十 点 十 分 上课 。', 'Semuanya istirahat sepuluh menit, pukul sepuluh lewat sepuluh pelajaran dimulai.'),
  ('l', '小明', '老师 ， 我 可以 去 外边 吗 ？', 'Guru, bolehkah aku pergi ke luar?'),
  ('m', '王老师', '可以 ， 十 点 十 分 回 来 。', 'Boleh, pukul sepuluh lewat sepuluh kembali.'),
 ]),
 ('d2', 'Lagu yang bagus', 'Xiao Hong bertanya kepada Xiao Ming tentang lagu yang sedang ia dengar.', [
  ('m', '小红', '你 听 的 是 什么 歌 ？', 'Lagu apa yang kamu dengarkan?'),
  ('l', '小明', '是 一 个 中国 歌 ， 我 听 了 一 个 晚上 了 ！', 'Sebuah lagu Tiongkok, aku sudah mendengarkannya semalaman!'),
  ('m', '小红', '真 的 很 好听 吗 ？', 'Benarkah sangat enak didengar?'),
  ('l', '小明', '你 听 一下 吧 ！', 'Dengarkan sebentar ya!'),
 ]),
 ('d3', 'Suara tidak terdengar', 'Xiao Hong menegur Xiao Ming yang masih menonton TV.', [
  ('l', '小明', '对不起 ， 我 没 听见 ， 你 说 什么 ？', 'Maaf, aku tidak mendengar, kamu bilang apa?'),
  ('m', '小红', '我 说 ， 请 你 不要 看 电视 了 ， 来 吃饭 吧 。', 'Aku bilang, jangan menonton TV lagi, ayo makan.'),
  ('l', '小明', '好 ， 我 不 看 了 。', 'Baik, aku tidak menonton lagi.'),
 ]),
 ('d4', 'Ulang tahun pacar', 'Xiao Ming meminta saran Xiao Hong untuk ulang tahun pacarnya.', [
  ('l', '小明', '星期六 是 我 女朋友 的 生日 。', 'Hari Sabtu adalah ulang tahun pacarku.'),
  ('m', '小红', '你 想 做 什么 ？', 'Kamu ingin melakukan apa?'),
  ('l', '小明', '我 想 请 她 吃 晚饭 ， 你 知道 哪儿 的 饭店 好吃 吗 ？', 'Aku ingin mentraktirnya makan malam, kamu tahu restoran mana yang enak?'),
 ]),
 ('d5', 'Ajakan menyanyi', 'Xiao Hong mengajak Xiao Ming menyanyi bersama malam ini.', [
  ('m', '小红', '今天 晚上 我们 去 唱歌 ， 你 去 吗 ？', 'Malam ini kita pergi menyanyi, kamu ikut?'),
  ('l', '小明', '我 很 想 去 。 明天 上午 我 有 课 ， 我 要 早 睡觉 。', 'Aku sangat ingin ikut. Besok pagi aku ada pelajaran, aku harus tidur lebih awal.'),
  ('m', '小红', '好 吧 ， 下 个 星期天 再 去 。', 'Baiklah, hari Minggu depan kita pergi lagi.'),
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



# ===== Cerita 1: Hari Minggu di bioskop
q('电影 几 点 开始 ？', ['一 点', '三 点', '五 点', '七 点'], 1, 'tersurat: jam film dimulai',
  [bad('一 点', 'pukul satu', 'film dimulai pukul tiga, bukan satu.', '我 一 点 回 家 。', 'Aku pulang pukul satu.'),
   ('Benar. “电影下午三点开始” (film mulai pukul tiga siang).', '电影 三 点 开始 。', 'Film mulai pukul tiga.'),
   bad('五 点', 'pukul lima', 'pukul lima tidak disebut; yang disebut pukul tiga.', '我们 五 点 吃 饭 。', 'Kami makan pukul lima.'),
   bad('七 点', 'pukul tujuh', 'pukul tujuh tidak disebut; film itu mulai siang, bukan malam.', '电影 晚上 七 点 开始 。', 'Film mulai pukul tujuh malam.')],
  EV('Kalimat kedua', '我 和 朋友 去 电影院 看 电影 ， 电影 下午 三 点 开始 。'),
  ('我们 下午 两 点 去 电影院 。', 'Kami pergi ke bioskop pukul dua siang.'),
  ['开始 (kāi shǐ) = mulai (kata baru HSK 2): 电影三点开始 = film mulai pukul tiga. Jam = angka + 点 (diǎn); 三点 (sān diǎn) dan 四点 (sì diǎn) mirip, jadi dengarkan huruf awalnya.',
   'Soal tersurat jam: dengarkan angka tepat sebelum 点 pada kalimat yang memuat 开始.'])
q('电影 票 一 个 人 多少 钱 ？', ['二 十 块', '三 十 块', '四 十 块', '五 十 块'], 2, 'tersurat: harga tiket',
  [bad('二 十 块', 'dua puluh yuan', 'dua puluh tidak disebut; harga tiket empat puluh yuan.', '这 个 杯子 二 十 块 。', 'Gelas ini dua puluh yuan.'),
   bad('三 十 块', 'tiga puluh yuan', 'tiga puluh (三十) mirip empat puluh (四十) tetapi angka depannya berbeda.', '这 本 书 三 十 块 。', 'Buku ini tiga puluh yuan.'),
   ('Benar. “电影票一个人四十块” (tiket film satu orang empat puluh yuan).', '一 个 人 四 十 块 。', 'Satu orang empat puluh yuan.'),
   bad('五 十 块', 'lima puluh yuan', 'lima puluh tidak disebut; harganya empat puluh.', '这 件 衣服 五 十 块 。', 'Baju ini lima puluh yuan.')],
  EV('Kalimat ketiga', '电影 票 一 个 人 四 十 块 ， 我们 买 了 票 。'),
  ('我 买 了 两 个 人 的 票 。', 'Aku membeli tiket untuk dua orang.'),
  ['票 (piào) = tiket (kata baru HSK 2); 电影票 = tiket film; 买票 = membeli tiket. 一个人 = per orang.',
   'Soal tersurat harga: dengarkan angka sebelum 十; 三十 (sān shí) dan 四十 (sì shí) hanya beda angka depan.'])
q('看 了 电影 ， 他们 去 哪儿 ？', ['去 学校', '去 商店', '去 饭店', '去 医院'], 2, 'tersurat: tempat sesudah film',
  [bad('去 学校', 'pergi ke sekolah', 'hari Minggu mereka tidak ke sekolah; mereka pergi ke restoran.', '星期一 我 去 学校 。', 'Hari Senin aku pergi ke sekolah.'),
   bad('去 商店', 'pergi ke toko', 'toko tidak disebut dalam cerita.', '我 去 商店 买 水果 。', 'Aku pergi ke toko membeli buah.'),
   ('Benar. “看了电影，我们去饭店吃晚饭” (setelah menonton film, kami pergi makan malam di restoran).', '我们 去 饭店 吃 饭 。', 'Kami pergi ke restoran makan.'),
   bad('去 医院', 'pergi ke rumah sakit', 'rumah sakit tidak disebut; tidak ada yang sakit.', '妈妈 去 医院 看病 。', 'Ibu pergi ke rumah sakit berobat.')],
  EV('Kalimat kelima', '看 了 电影 ， 我们 去 饭店 吃 晚饭 。'),
  ('我们 去 电影院 看 电影 。', 'Kami pergi ke bioskop menonton film.'),
  ['去 + tempat + kata kerja = pergi ke suatu tempat untuk melakukan sesuatu (连动句): 去饭店吃晚饭 = pergi ke restoran makan malam. 晚饭 (wǎn fàn) = makan malam.',
   'Soal tersurat tempat: cari kata sesudah 去; di sini 饭店 (restoran).'])
q('在 饭店 ， 谁 给 钱 ？', ['小红', '小红 的 朋友', '小红 的 妈妈', '饭店 的 人'], 1, 'tersirat: siapa yang membayar',
  [bad('小红', 'Xiao Hong', 'justru temannya yang berkata akan mentraktir Xiao Hong.', '我 给 你 买 水果 。', 'Aku membelikanmu buah.'),
   ('Benar (tersirat). Temannya berkata “今天我请你吃饭”: 请 + orang + 吃饭 = mentraktir. Tidak ada kalimat “aku yang bayar”, tetapi arti 请 menunjukkan temannya yang membayar.', '我 请 你 吃 饭 。', 'Aku mentraktirmu makan.'),
   bad('小红 的 妈妈', 'ibu Xiao Hong', 'ibu tidak disebut dalam cerita.', '妈妈 给 我 钱 。', 'Ibu memberiku uang.'),
   bad('饭店 的 人', 'orang restoran', 'orang restoran tidak disebut; mereka yang menerima uang, bukan memberi.', '饭店 里 有 很 多 人 。', 'Di dalam restoran ada banyak orang.')],
  EV('Kalimat keenam', '朋友 说 ： “ 今天 我 请 你 吃 饭 。 ”'),
  ('今天 我 请 你 吃 饭 ， 好 吗 ？', 'Hari ini aku traktir kamu makan, ya?'),
  ['请 (qǐng) + orang + 吃饭 = mengajak sekaligus mentraktir seseorang makan. Arti dasar 请 = meminta/mempersilakan; di sini temannya yang membayar.',
   'Soal tersirat pembayar: cari kalimat undangan 我请你…; orang yang berkata itu yang membayar.'])
q('下 个 星期天 小红 可能 做 什么 ？', ['去 电影院 看 电影', '去 学校 上课', '去 医院 看病', '在 家 做 晚饭'], 0, 'tersirat: rencana hari Minggu depan',
  [('Benar (tersirat). Kalimat terakhir: “下个星期天我还想去电影院” (hari Minggu depan aku masih ingin ke bioskop). Kata “mungkin” tidak ada, tetapi keinginan itu menunjukkan rencananya.', '下 个 星期天 我 想 看 电影 。', 'Hari Minggu depan aku ingin menonton film.'),
   bad('去 学校 上课', 'pergi ke sekolah belajar', 'hari Minggu tidak ada pelajaran, dan sekolah tidak disebut.', '星期一 我 去 学校 上课 。', 'Hari Senin aku ke sekolah belajar.'),
   bad('去 医院 看病', 'pergi ke rumah sakit berobat', 'rumah sakit tidak disebut dalam cerita.', '他 去 医院 看病 。', 'Dia pergi ke rumah sakit berobat.'),
   bad('在 家 做 晚饭', 'di rumah memasak makan malam', 'memasak di rumah tidak disebut; ia ingin ke bioskop.', '妈妈 在 家 做 晚饭 。', 'Ibu memasak makan malam di rumah.')],
  EV('Kalimat terakhir', '我 很 高兴 ， 下 个 星期天 我 还 想 去 电影院 。'),
  ('我 还 想 看 这 个 电影 。', 'Aku masih ingin menonton film ini.'),
  ['下个星期天 = hari Minggu depan (下个 = berikutnya); 还想 = masih ingin / ingin lagi. Orang yang berkata “masih ingin” biasanya akan mengulang kegiatan itu.',
   'Soal tersirat rencana: perhatikan kata 想 (ingin) pada kalimat terakhir.'])

# ===== Cerita 2: Lagu kesukaan Xiao Ming
q('小明 晚上 经常 在 家 做 什么 ？', ['在 家 看 电视', '在 家 听 歌', '在 家 看 电影', '在 家 看书'], 1, 'tersurat: kegiatan malam hari',
  [bad('在 家 看 电视', 'menonton TV di rumah', 'ia berkata tidak menonton TV (不看电视).', '爸爸 在 家 看 电视 。', 'Ayah menonton TV di rumah.'),
   ('Benar. “晚上我经常在家听歌” (malam hari aku sering mendengarkan lagu di rumah).', '我 经常 在 家 听 歌 。', 'Aku sering mendengarkan lagu di rumah.'),
   bad('在 家 看 电影', 'menonton film di rumah', 'menonton film tidak disebut dalam cerita ini.', '我 想 去 电影院 看 电影 。', 'Aku ingin pergi ke bioskop menonton film.'),
   bad('在 家 看书', 'membaca buku di rumah', 'membaca buku adalah kegiatan Xiao Wang di cerita lain, bukan Xiao Ming.', '我 在 房间 里 看书 。', 'Aku membaca buku di dalam kamar.')],
  EV('Kalimat kedua', '晚上 我 经常 在 家 听 歌 ， 不 看 电视 。'),
  ('我 喜欢 听 中国 歌 。', 'Aku suka mendengarkan lagu Tiongkok.'),
  ['听 (tīng) = mendengarkan; 听歌 = mendengarkan lagu. 看 dipakai untuk melihat/menonton (看电视, 看电影), 听 untuk telinga. 经常 (jīng cháng) = sering.',
   'Soal tersurat kegiatan: perhatikan kata kerja pertama (听) dan tanda 不 yang menolak kegiatan lain.'])
q('小明 觉得 那 个 中国 歌 怎么样 ？', ['这 个 歌 很 好听', '这 个 歌 不 好听', '这 个 歌 很 贵', '这 个 歌 很 好看'], 0, 'tersurat: penilaian lagu',
  [('Benar. “有一个中国歌真好听” (ada satu lagu Tiongkok yang enak sekali didengar). 好听 = enak didengar.', '这 个 歌 很 好听 。', 'Lagu ini enak didengar.'),
   bad('这 个 歌 不 好听', 'lagu ini tidak enak didengar', 'ia berkata 真好听 (enak sekali), justru ingin menyanyikannya.', '这 个 歌 不 好听 。', 'Lagu ini tidak enak didengar.'),
   bad('这 个 歌 很 贵', 'lagu ini sangat mahal', 'harga tidak disebut dalam cerita.', '这 个 手机 很 贵 。', 'Ponsel ini sangat mahal.'),
   bad('这 个 歌 很 好看', 'lagu ini bagus (dilihat)', '好看 dipakai untuk sesuatu yang dilihat (film, baju); untuk lagu dipakai 好听.', '这 个 电影 很 好看 。', 'Film ini bagus.')],
  EV('Kalimat ketiga', '有 一 个 中国 歌 真 好听 ， 我 也 想 唱 。'),
  ('这 个 歌 真 好听 ！', 'Lagu ini enak sekali didengar!'),
  ['好 + kata kerja membentuk kata sifat: 好听 (hǎo tīng) = enak didengar, 好看 (hǎo kàn) = bagus dilihat, 好吃 = enak dimakan. 真 (zhēn) = sungguh.',
   'Soal tersurat penilaian: bedakan 好听 (telinga) dari 好看 (mata).'])
q('小明 在 房间 里 唱歌 唱 了 多少 分钟 ？', ['十 分钟', '二 十 分钟', '三 十 分钟', '五 十 分钟'], 1, 'tersurat: lama menyanyi',
  [bad('十 分钟', 'sepuluh menit', 'yang disebut dua puluh menit; sepuluh terlalu sebentar.', '我 休息 了 十 分钟 。', 'Aku beristirahat sepuluh menit.'),
   ('Benar. “我在房间里唱歌，唱了二十分钟” (aku menyanyi di dalam kamar, selama dua puluh menit).', '我 唱 了 二 十 分钟 。', 'Aku menyanyi dua puluh menit.'),
   bad('三 十 分钟', 'tiga puluh menit', 'tiga puluh (三十) mirip dua puluh (二十), tetapi angka depannya berbeda.', '我 看 了 三 十 分钟 电视 。', 'Aku menonton TV tiga puluh menit.'),
   bad('五 十 分钟', 'lima puluh menit', 'lima puluh terlalu lama; yang disebut dua puluh.', '我们 等 了 五 十 分钟 。', 'Kami menunggu lima puluh menit.')],
  EV('Kalimat keempat', '我 在 房间 里 唱歌 ， 唱 了 二 十 分钟 。'),
  ('他 听 了 十 分钟 歌 。', 'Dia mendengarkan lagu sepuluh menit.'),
  ['唱歌 (chàng gē) = menyanyi; kata kerja + 了 + lama waktu: 唱了二十分钟 = menyanyi selama dua puluh menit. 房间里 = di dalam kamar.',
   'Soal tersurat durasi: dengarkan angka sebelum 分钟; bedakan 二十, 三十, 五十.'])
q('妈妈 为什么 说 “ 你 休息 一下 吧 ” ？', ['她 觉得 小明 唱 的 歌 不 好听', '她 很 喜欢 听 小明 唱歌', '她 想 和 小明 一起 唱歌', '小明 生病 了'], 0, 'tersirat: maksud ucapan ibu',
  [('Benar (tersirat). Ibu mendengar nyanyian Xiao Ming lalu menyuruhnya istirahat; setelah itu Xiao Ming berkata ia “tidak bisa menyanyi”. Ibu tidak berkata “tidak enak didengar”, tetapi maksudnya jelas dari suruhan itu.', '你 休息 一下 吧 。', 'Istirahat sebentar ya.'),
   bad('她 很 喜欢 听 小明 唱歌', 'ia sangat suka mendengar Xiao Ming menyanyi', 'orang yang suka mendengar tidak menyuruh penyanyinya berhenti dan istirahat.', '我 很 喜欢 听 你 唱歌 。', 'Aku sangat suka mendengarmu menyanyi.'),
   bad('她 想 和 小明 一起 唱歌', 'ia ingin menyanyi bersama Xiao Ming', 'ibu hanya mendengar dari luar dan menyuruhnya istirahat.', '我们 一起 唱歌 吧 。', 'Ayo kita menyanyi bersama.'),
   bad('小明 生病 了', 'Xiao Ming sakit', 'sakit tidak disebut; ia hanya bernyanyi dua puluh menit.', '他 生病 了 ， 在 家 休息 。', 'Dia sakit, beristirahat di rumah.')],
  EV('Kalimat kelima dan keenam', '妈妈 在 外边 听见 了 ， 她 说 ： “ 小明 ， 你 休息 一下 吧 。 ” 我 不 会 唱 ， 只 会 听 。'),
  ('你 累 了 ， 休息 一下 吧 。', 'Kamu lelah, istirahat sebentar ya.'),
  ['听见 (tīng jiàn) = mendengar (hasil mendengar): 妈妈听见了 = ibu mendengarnya (tanpa sengaja). 休息一下 吧 = istirahat sebentar ya; 一下 melunakkan kalimat, 吧 mengajak/menyuruh dengan halus.',
   'Soal tersirat maksud: kalimat suruhan sering membawa pesan lain; cocokkan dengan pengakuan 我不会唱.'])
q('为什么 小明 现在 不 唱 了 ？', ['他 不 会 唱 ， 妈妈 也 不 想 听', '他 的 手机 不 在 了', '他 要 去 电影院', '他 没有 时间 听 歌'], 0, 'tersirat: alasan berhenti menyanyi',
  [('Benar (tersirat). Ia mengaku tidak bisa menyanyi, ibunya menyuruhnya istirahat, lalu sekarang ia hanya mendengar lagu. Cerita tidak memakai “karena”, tetapi urutannya menunjukkan sebabnya.', '我 不 会 唱 ， 只 会 听 。', 'Aku tidak bisa menyanyi, hanya bisa mendengarkan.'),
   bad('他 的 手机 不 在 了', 'ponselnya hilang', 'ponsel tidak disebut dalam cerita.', '我 的 手机 不 在 了 。', 'Ponselku hilang.'),
   bad('他 要 去 电影院', 'ia akan ke bioskop', 'bioskop tidak disebut dalam cerita ini.', '我 要 去 电影院 。', 'Aku akan pergi ke bioskop.'),
   bad('他 没有 时间 听 歌', 'ia tidak punya waktu mendengarkan lagu', 'ia tetap mendengarkan lagu; yang berhenti hanya menyanyinya.', '我 没有 时间 看 电视 。', 'Aku tidak punya waktu menonton TV.')],
  EV('Kalimat keenam dan ketujuh', '我 不 会 唱 ， 只 会 听 。 现在 我 听 歌 的 时候 ， 不 唱 了 。'),
  ('我 现在 不 看 电视 了 。', 'Sekarang aku tidak menonton TV lagi.'),
  ['不 + kata kerja + 了 = tidak … lagi (perubahan keadaan): 不唱了 = tidak menyanyi lagi. 只 (zhǐ) = hanya: 只会听 = hanya bisa mendengarkan. 会 (huì) = bisa (kemampuan), 不会 = tidak bisa.',
   'Soal tersirat alasan: hubungkan pengakuan (不会唱) dan reaksi ibu dengan perubahan sikap (不唱了).'])

# ===== Cerita 3: Akhir pekan di rumah
q('爸爸 看 了 几 个 小时 电视 ？', ['一 个 小时', '两 个 小时', '三 个 小时', '半 个 小时'], 1, 'tersurat: lama ayah menonton TV',
  [bad('一 个 小时', 'satu jam', 'yang disebut dua jam (两个小时).', '我 睡 了 一 个 小时 。', 'Aku tidur satu jam.'),
   ('Benar. “他看了两个小时电视了” (ia sudah menonton TV dua jam).', '他 看 了 两 个 小时 电视 。', 'Dia menonton TV dua jam.'),
   bad('三 个 小时', 'tiga jam', 'tiga jam terlalu lama; yang disebut dua jam.', '我们 看 了 三 个 小时 电影 。', 'Kami menonton film tiga jam.'),
   bad('半 个 小时', 'setengah jam', 'setengah jam terlalu sebentar; ayah sudah dua jam menonton.', '我 等 了 半 个 小时 。', 'Aku menunggu setengah jam.')],
  EV('Kalimat kedua', '爸爸 在 看 电视 ， 他 看 了 两 个 小时 电视 了 。'),
  ('他 昨天 看 了 三 个 小时 电视 。', 'Kemarin dia menonton TV tiga jam.'),
  ['两 (liǎng) dipakai sebelum 个: 两个小时 = dua jam (bukan 二个). 在 + kata kerja = sedang (进行态): 爸爸在看电视 = ayah sedang menonton TV.',
   'Soal tersurat durasi: dengarkan angka sebelum 个小时; 半个小时 = setengah jam.'])
q('妈妈 在 做 什么 ？', ['做 晚饭', '看 电视', '看书', '在 房间 里 听 歌'], 0, 'tersurat: kegiatan ibu',
  [('Benar. “妈妈在做晚饭” (ibu sedang memasak makan malam). 做饭 = memasak.', '妈妈 在 做 晚饭 。', 'Ibu sedang memasak makan malam.'),
   bad('看 电视', 'menonton TV', 'yang menonton TV adalah ayah, bukan ibu.', '爸爸 在 看 电视 。', 'Ayah sedang menonton TV.'),
   bad('看书', 'membaca buku', 'yang membaca buku adalah Xiao Wang di kamarnya.', '我 在 房间 里 看书 。', 'Aku membaca buku di dalam kamar.'),
   bad('在 房间 里 听 歌', 'mendengarkan lagu di dalam kamar', 'mendengarkan lagu tidak disebut dalam cerita ini.', '我 喜欢 听 歌 。', 'Aku suka mendengarkan lagu.')],
  EV('Kalimat ketiga', '妈妈 在 做 晚饭 ， 我 在 房间 里 看书 。'),
  ('妈妈 在 做 米饭 。', 'Ibu sedang memasak nasi.'),
  ['做 (zuò) = membuat/memasak; 做晚饭 = menyiapkan makan malam. 在 + kata kerja menunjukkan sedang: 妈妈在做晚饭.',
   'Soal tersurat kegiatan: tiap anggota keluarga punya kegiatan sendiri; cocokkan nama dengan kata kerjanya.'])
q('小王 听见 爸爸 说 什么 ？', ['这个 电视 真 好看', '晚饭 真 好吃', '这 本 书 真 好看', '这 个 歌 真 好听'], 0, 'tersurat: ucapan ayah',
  [('Benar. “这个电视真好看！” (TV ini seru sekali!). 好看 dipakai untuk acara atau film yang menarik ditonton.', '这个 电视 真 好看 。', 'TV ini seru sekali.'),
   bad('晚饭 真 好吃', 'makan malam enak sekali', 'ayah tidak berbicara tentang makanan; ia berbicara tentang TV.', '这 个 米饭 真 好吃 。', 'Nasi ini enak sekali.'),
   bad('这 本 书 真 好看', 'buku ini bagus sekali', 'buku dibaca oleh Xiao Wang; ayah menilai acara TV.', '这 本 书 真 好看 。', 'Buku ini bagus sekali.'),
   bad('这 个 歌 真 好听', 'lagu ini enak sekali didengar', 'lagu tidak disebut dalam cerita ini.', '这 个 歌 真 好听 。', 'Lagu ini enak sekali didengar.')],
  EV('Kalimat keempat', '我 听见 爸爸 说 ： “ 这个 电视 真 好看 ！ ”'),
  ('我 听见 妈妈 说话 。', 'Aku mendengar ibu berbicara.'),
  ['听见 (tīng jiàn) = mendengar; 见 menunjukkan hasilnya (suara sampai ke telinga): 听见 ≠ 听 (mendengarkan dengan sengaja). 真好看 = bagus/seru sekali.',
   'Soal tersurat ucapan: dengarkan kalimat sesudah 说 dan perhatikan kata sifat (好看, 好吃, 好听).'])
q('小王 为什么 去 看 了 一下 ？', ['他 听见 爸爸 说 电视 好看 ， 想 知道 是 什么', '妈妈 请 他 去 看 电视', '他 想 吃 晚饭', '爸爸 不 在 家'], 0, 'tersirat: alasan pergi melihat',
  [('Benar (tersirat). Ia mendengar ayah berkata TV itu seru, lalu ia “pergi melihat sebentar”. Cerita tidak menyebut “karena”, tetapi urutannya (听见 lalu 去看) menunjukkan rasa ingin tahunya.', '我 想 看 一下 。', 'Aku ingin melihat sebentar.'),
   bad('妈妈 请 他 去 看 电视', 'ibu menyuruhnya menonton TV', 'ibu sedang memasak dan tidak menyuruh siapa pun menonton.', '妈妈 请 我 吃 饭 。', 'Ibu mengajakku makan.'),
   bad('他 想 吃 晚饭', 'ia ingin makan malam', 'makan malam baru disebut di akhir cerita, bukan alasan ia pergi melihat.', '我 想 吃 晚饭 。', 'Aku ingin makan malam.'),
   bad('爸爸 不 在 家', 'ayah tidak ada di rumah', 'ayah ada di rumah dan sedang menonton TV.', '爸爸 不 在 家 。', 'Ayah tidak ada di rumah.')],
  EV('Kalimat keempat dan kelima', '我 听见 爸爸 说 ： “ 这个 电视 真 好看 ！ ” 我 去 看 了 一下 ， 有 很 多 人 在 唱歌 。'),
  ('我 想 知道 他 在 看 什么 。', 'Aku ingin tahu dia sedang menonton apa.'),
  ['看一下 (kàn yí xià) = melihat sebentar; 想知道 = ingin tahu. Urutan kejadian (听见 → 去看) sering menjadi sebab dalam cerita pendek.',
   'Soal tersirat alasan: tanyakan “apa yang terjadi tepat sebelumnya?”.'])
q('一会儿 他们 会 做 什么 ？', ['去 吃 晚饭', '去 电影院 看 电影', '去 学校 上课', '去 睡觉'], 0, 'tersirat: kegiatan berikutnya',
  [('Benar (tersirat). Ibu berkata “来吃晚饭吧！” (ayo makan malam!). Cerita berakhir di situ, tetapi kalimat ajakan itu menunjukkan mereka akan segera makan.', '我们 去 吃 晚饭 吧 。', 'Ayo kita makan malam.'),
   bad('去 电影院 看 电影', 'pergi ke bioskop menonton film', 'mereka menonton TV di rumah, bukan di bioskop.', '我们 去 电影院 看 电影 。', 'Kami pergi ke bioskop menonton film.'),
   bad('去 学校 上课', 'pergi ke sekolah belajar', 'hari itu Minggu dan mereka ada di rumah.', '我 去 学校 上课 。', 'Aku pergi ke sekolah belajar.'),
   bad('去 睡觉', 'pergi tidur', 'tidur tidak disebut; ibu mengajak makan malam.', '我 想 睡觉 。', 'Aku ingin tidur.')],
  EV('Kalimat terakhir', '妈妈 说 ： “ 来 吃 晚饭 吧 ！ ”'),
  ('来 看 电视 吧 。', 'Ayo menonton TV.'),
  ['来 + kata kerja + 吧 = ayo …!: 来吃晚饭吧 = ayo makan malam! 一会儿 (yí huì r) = sebentar lagi (waktu dekat).',
   'Soal tersirat kegiatan berikutnya: kalimat ajakan terakhir biasanya menjadi petunjuk.'])

# ===== Dialog 1: Istirahat di kelas
q('他们 几 点 上课 ？', ['九 点', '十 点', '十 点 十 分', '十 点 半'], 2, 'tersurat: jam pelajaran dimulai',
  [bad('九 点', 'pukul sembilan', 'pukul sembilan tidak disebut; pelajaran dimulai pukul sepuluh lewat sepuluh.', '我 九 点 起床 。', 'Aku bangun pukul sembilan.'),
   bad('十 点', 'pukul sepuluh', 'pukul sepuluh adalah awal istirahat; pelajaran baru mulai sepuluh menit kemudian.', '我们 十 点 休息 。', 'Kami istirahat pukul sepuluh.'),
   ('Benar. “十点十分上课” (pukul sepuluh lewat sepuluh pelajaran dimulai).', '十 点 十 分 上课 。', 'Pukul sepuluh lewat sepuluh pelajaran dimulai.'),
   bad('十 点 半', 'pukul setengah sebelas', 'setengah sebelas tidak disebut dalam dialog.', '我们 十 点 半 吃 饭 。', 'Kami makan pukul setengah sebelas.')],
  EV('Baris pertama dan ketiga', '大家 休息 十 分钟 ， 十 点 十 分 上课 。 可以 ， 十 点 十 分 回 来 。'),
  ('我们 九 点 半 上课 。', 'Kami masuk pelajaran pukul setengah sepuluh.'),
  ['休息 (xiū xi) = beristirahat; 休息十分钟 = istirahat sepuluh menit. Jam: 点 (diǎn) untuk jam, 分 (fēn) untuk menit: 十点十分 = pukul 10.10.',
   'Soal tersurat jam: dengarkan jam dan menit sekaligus; bedakan awal istirahat dan awal pelajaran.'])
# ===== Dialog 2: Lagu yang bagus
q('小明 觉得 这 个 歌 怎么样 ？', ['他 觉得 很 好听', '他 觉得 不 好听', '他 不 知道', '他 觉得 太 贵 了'], 0, 'tersirat: penilaian terhadap lagu',
  [('Benar (tersirat). Ia sudah mendengarkannya semalaman dan menyuruh Xiao Hong mendengarkan juga. Kata “好听” diucapkan Xiao Hong dalam pertanyaan, tetapi sikap Xiao Ming menunjukkan ia sangat menyukainya.', '我 很 喜欢 这 个 歌 。', 'Aku sangat suka lagu ini.'),
   bad('他 觉得 不 好听', 'ia merasa tidak enak didengar', 'orang yang tidak suka tidak akan mendengarkannya semalaman.', '我 觉得 这 个 歌 不 好听 。', 'Aku merasa lagu ini tidak enak didengar.'),
   bad('他 不 知道', 'ia tidak tahu', 'ia jelas menjawab dan mengajak temannya mendengarkan.', '我 不 知道 这 个 歌 。', 'Aku tidak tahu lagu ini.'),
   bad('他 觉得 太 贵 了', 'ia merasa terlalu mahal', 'harga tidak dibicarakan dalam dialog.', '这 个 手机 太 贵 了 。', 'Ponsel ini terlalu mahal.')],
  EV('Baris kedua dan keempat', '是 一 个 中国 歌 ， 我 听 了 一 个 晚上 了 ！ 你 听 一下 吧 ！'),
  ('这 个 歌 我 听 了 一 个 晚上 。', 'Lagu ini sudah kudengarkan semalaman.'),
  ['听了一个晚上 = mendengarkan semalaman (了 + lama waktu); 你听一下吧 = dengarkan sebentar ya (ajakan). Orang yang mengajak orang lain mencoba biasanya sangat menyukainya.',
   'Soal tersirat penilaian: lihat tindakan (听了一个晚上) bukan hanya kata sifat.'])
# ===== Dialog 3: Suara tidak terdengar
q('他们 可能 在 哪儿 ？', ['在 家 里', '在 电影院 里', '在 学校 里', '在 医院 里'], 0, 'tersirat: tempat percakapan',
  [('Benar (tersirat). Salah satunya menonton TV lalu diajak makan (“来吃饭吧”). Tempat tidak disebut, tetapi TV dan ajakan makan menunjukkan suasana rumah.', '我 在 家 里 看 电视 。', 'Aku menonton TV di rumah.'),
   bad('在 电影院 里', 'di dalam bioskop', 'di bioskop tidak ada yang “menonton TV”, dan tidak ada ajakan makan.', '我们 在 电影院 里 看 电影 。', 'Kami menonton film di dalam bioskop.'),
   bad('在 学校 里', 'di dalam sekolah', 'sekolah tidak disebut; menonton TV lalu makan lebih cocok di rumah.', '我们 在 学校 里 上课 。', 'Kami belajar di dalam sekolah.'),
   bad('在 医院 里', 'di dalam rumah sakit', 'rumah sakit tidak disebut dalam dialog.', '爸爸 在 医院 里 工作 。', 'Ayah bekerja di rumah sakit.')],
  EV('Baris kedua', '我 说 ， 请 你 不要 看 电视 了 ， 来 吃饭 吧 。'),
  ('我们 在 家 吃饭 吧 。', 'Ayo kita makan di rumah.'),
  ['没 + 听见 = tidak mendengar (belum/tidak sampai terdengar): 我没听见 = aku tidak mendengarnya. 不要 + kata kerja + 了 = jangan … lagi: 不要看电视了.',
   'Soal tersirat tempat: kumpulkan petunjuk (电视, 吃饭) dan pilih tempat yang paling cocok.'])
# ===== Dialog 4: Ulang tahun pacar
q('小明 想 做 什么 ？', ['请 女朋友 吃 晚饭', '和 女朋友 看 电影', '买 一 个 手机', '去 学校 休息'], 0, 'tersurat: rencana Xiao Ming',
  [('Benar. “我想请她吃晚饭” (aku ingin mentraktirnya makan malam).', '我 想 请 你 吃 晚饭 。', 'Aku ingin mentraktirmu makan malam.'),
   bad('和 女朋友 看 电影', 'menonton film dengan pacar', 'menonton film tidak disebut; yang disebut makan malam.', '我 想 和 朋友 看 电影 。', 'Aku ingin menonton film dengan teman.'),
   bad('买 一 个 手机', 'membeli sebuah ponsel', 'membeli ponsel tidak disebut dalam dialog.', '我 想 买 一 个 手机 。', 'Aku ingin membeli sebuah ponsel.'),
   bad('去 学校 休息', 'pergi ke sekolah untuk istirahat', 'sekolah tidak disebut; hari Sabtu ia mengurus ulang tahun pacarnya.', '我 想 去 学校 。', 'Aku ingin pergi ke sekolah.')],
  EV('Baris ketiga', '我 想 请 她 吃 晚饭 ， 你 知道 哪儿 的 饭店 好吃 吗 ？'),
  ('星期六 我 想 请 朋友 吃 饭 。', 'Hari Sabtu aku ingin mentraktir temanku makan.'),
  ['女朋友 (nǚ péng you) = pacar perempuan, 生日 (shēng rì) = ulang tahun; 请她吃晚饭 = mentraktirnya makan malam. 好吃 (hǎo chī) = enak dimakan.',
   'Soal tersurat rencana: cari kata kerja sesudah 想 (想请…吃晚饭).'])
# ===== Dialog 5: Ajakan menyanyi
q('小明 今天 晚上 去 唱歌 吗 ？', ['不 去 ， 他 明天 有 课 ， 要 早 睡觉', '去 ， 他 很 想 唱歌', '不 知道 ， 他 没有 说', '去 ， 他 明天 没有 课'], 0, 'tersirat: jawaban sebenarnya',
  [('Benar (tersirat). Ia berkata “aku sangat ingin ikut”, tetapi lalu menyebut ada pelajaran besok pagi dan harus tidur lebih awal. Ia tidak berkata “tidak”, tetapi alasannya menunjukkan ia tidak pergi; Xiao Hong pun menunda ke hari Minggu depan.', '我 明天 有 课 ， 今天 不 去 。', 'Besok aku ada pelajaran, hari ini tidak ikut.'),
   bad('去 ， 他 很 想 唱歌', 'ikut, ia sangat ingin menyanyi', '“很想去” hanya keinginannya; sesudahnya ia memberi alasan untuk tidak pergi.', '我 很 想 去 ， 我 不 去 。', 'Aku sangat ingin pergi, aku tidak pergi.'),
   bad('不 知道 ， 他 没有 说', 'tidak tahu, ia tidak mengatakannya', 'ia memang tidak berkata “tidak”, tetapi alasan (besok ada pelajaran) dan jawaban Xiao Hong sudah cukup menjadi petunjuk.', '我 不 知道 他 去 哪儿 。', 'Aku tidak tahu dia pergi ke mana.'),
   bad('去 ， 他 明天 没有 课', 'ikut, besok ia tidak ada pelajaran', 'ia berkata besok ada pelajaran (有课), bukan tidak ada.', '明天 我 没有 课 。', 'Besok aku tidak ada pelajaran.')],
  EV('Baris kedua dan ketiga', '我 很 想 去 。 明天 上午 我 有 课 ， 我 要 早 睡觉 。 好 吧 ， 下 个 星期天 再 去 。'),
  ('明天 我 有 课 ， 要 早 睡觉 。', 'Besok aku ada pelajaran, harus tidur lebih awal.'),
  ['有课 = ada pelajaran; 要 + 早 + 睡觉 = harus tidur lebih awal. 好吧 = baiklah (menerima dengan sedikit kecewa); 再去 = pergi lagi (lain kali).',
   'Soal tersirat jawaban: dalam percakapan sopan, “ingin tetapi ada alasan” sering berarti “tidak”.'])

GROUPS = [('s1', Q[0:5]), ('s2', Q[5:10]), ('s3', Q[10:15])] + [('d%d' % (i + 1), [Q[15 + i]]) for i in range(5)]
