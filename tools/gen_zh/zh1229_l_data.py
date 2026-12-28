"""Data Listening-45 (Mandarin HSK 1, Selasa 29 Des 2026): tema Teknologi: Ponsel, Komputer, dan Internet. 3 cerita x 5 soal + 5 dialog singkat x 1 soal = 20 soal."""
from zh1229_l_lex import *

# ---------- CERITA ----------  (id, judul, kode penutur, deskripsi, [(kalimat dsl, terjemahan)])
STORIES = [
 ('s1', 'Ponsel baru Xiao Hong', 'm', 'Xiao Hong bercerita tentang ponsel barunya dan kakaknya yang membantu.', [
  ('我 叫 小红 ， 今天 我 有 一 个 新 手机 。', 'Aku bernama Xiao Hong, hari ini aku punya ponsel baru.'),
  ('妈妈 给 我 买 了 这个 手机 ， 三 千 块 。', 'Ibu membelikanku ponsel ini, tiga ribu yuan.'),
  ('手机 很 漂亮 ， 我 非常 喜欢 。', 'Ponselnya bagus, aku sangat menyukainya.'),
  ('我 不 会 玩 ， 我 请 哥哥 帮忙 。', 'Aku belum bisa memakainya, aku minta kakak membantu.'),
  ('哥哥 很 会 玩 手机 ， 他 告诉 我 怎么 打电话 ， 怎么 上网 。', 'Kakak sangat pandai memakai ponsel, ia memberi tahu aku cara menelepon dan cara online.'),
  ('我 学 了 二 十 分钟 ， 现在 会 了 。', 'Aku belajar dua puluh menit, sekarang sudah bisa.'),
  ('我 想 给 朋友 打电话 ， 告诉 她 我 有 新 手机 。', 'Aku ingin menelepon temanku, memberi tahu dia bahwa aku punya ponsel baru.'),
 ]),
 ('s2', 'Belajar Mandarin lewat internet', 'l', 'Xiao Li bercerita tentang belajar bahasa Mandarin di komputer pada malam hari.', [
  ('我 叫 小李 ， 我 在 学 汉语 。', 'Aku bernama Xiao Li, aku sedang belajar bahasa Mandarin.'),
  ('晚上 ， 我 经常 打开 电脑 ， 上网 学习 。', 'Pada malam hari aku sering membuka komputer dan belajar lewat internet.'),
  ('网上 有 很 多 汉字 ， 还 有 很 多 有意思 的 歌 。', 'Di internet ada banyak karakter Mandarin, juga banyak lagu yang menarik.'),
  ('昨天 我 学 了 两 个 小时 ， 学 完 了 十 个 汉字 。', 'Kemarin aku belajar dua jam, selesai mempelajari sepuluh karakter.'),
  ('有 一 个 汉字 ， 我 不 知道 它 的 意思 。', 'Ada satu karakter yang aku tidak tahu artinya.'),
  ('我 问 王老师 ， 老师 告诉 了 我 。', 'Aku bertanya pada Guru Wang, guru memberi tahu aku.'),
  ('老师 说 ： “ 你 再 看 一下 ， 想 一 想 。 ”', 'Guru berkata: “Lihat sekali lagi, coba pikirkan.”'),
  ('现在 我 记得 这个 汉字 了 ， 明天 我 还 想 上网 学习 。', 'Sekarang aku ingat karakter ini, besok aku masih ingin belajar lewat internet.'),
 ]),
 ('s3', 'Ibu dan ponsel barunya', 'm', 'Xiao Wang bercerita tentang ibunya yang baru belajar memakai ponsel dan internet.', [
  ('我 叫 小王 ， 我 妈妈 今年 五 十 岁 。', 'Aku bernama Xiao Wang, ibuku tahun ini berumur lima puluh tahun.'),
  ('去年 她 不 会 上网 ， 今年 我 帮 她 买 了 新 手机 。', 'Tahun lalu ia belum bisa online, tahun ini aku membantunya membeli ponsel baru.'),
  ('她 经常 在 网上 买 水果 和 牛奶 。', 'Ia sering membeli buah dan susu secara online.'),
  ('昨天 她 给 朋友 打电话 ， 说 了 三 十 分钟 。', 'Kemarin ia menelepon temannya, berbicara tiga puluh menit.'),
  ('我 问 她 ： “ 你 累 吗 ？ ” 她 说 ： “ 不 累 ， 很 有意思 ！ ”', 'Aku bertanya padanya: “Apakah kamu lelah?” Ia berkata: “Tidak lelah, seru sekali!”'),
  ('现在 她 玩 手机 的 时间 太 多 了 ， 吃 饭 的 时候 也 看 手机 。', 'Sekarang waktunya bermain ponsel terlalu banyak, saat makan pun ia melihat ponsel.'),
  ('我 想 和 她 说话 ， 她 说 ： “ 你 等 一会儿 ， 我 看 完 这个 。 ”', 'Aku ingin berbicara dengannya, ia berkata: “Tunggu sebentar, aku selesaikan ini dulu.”'),
  ('我 有点儿 不 高兴 。', 'Aku agak tidak senang.'),
 ]),
]

# ---------- DIALOG ----------  m = wanita (sid 3), l = pria (sid 60)
DIALOGS = [
 ('d1', 'Komputer bermasalah', 'Xiao Hong meminta Xiao Ming membantu memperbaiki komputernya.', [
  ('m', '小红', '小明 ， 你 现在 有 时间 吗 ？', 'Xiao Ming, apakah kamu punya waktu sekarang?'),
  ('l', '小明', '有 ， 什么 事 ？', 'Ada, ada apa?'),
  ('m', '小红', '我 的 电脑 有 问题 ， 请 你 来 帮忙 。', 'Komputerku bermasalah, tolong datang membantu.'),
  ('l', '小明', '好 ， 我 一会儿 去 你 家 。', 'Baik, sebentar lagi aku ke rumahmu.'),
 ]),
 ('d2', 'Lupa janji', 'Xiao Hong menelepon Xiao Ming yang lupa janji bertemu.', [
  ('m', '小红', '喂 ， 小明 ， 我 在 学校 外边 ， 你 在 哪儿 ？', 'Halo, Xiao Ming, aku di luar sekolah, kamu di mana?'),
  ('l', '小明', '对不起 ， 我 忘 了 ， 我 在 家 玩 电脑 。', 'Maaf, aku lupa, aku di rumah bermain komputer.'),
  ('m', '小红', '没关系 ， 你 现在 来 吧 。', 'Tidak apa-apa, datanglah sekarang.'),
 ]),
 ('d3', 'Baju dari internet', 'Xiao Hong menanyakan harga baju Xiao Ming yang dibeli secara online.', [
  ('m', '小红', '你 的 衣服 很 漂亮 ， 多少 钱 ？', 'Bajumu bagus, berapa harganya?'),
  ('l', '小明', '一 百 块 ， 我 在 网上 买 了 。', 'Seratus yuan, aku membelinya secara online.'),
  ('m', '小红', '网上 便宜 吗 ？', 'Apakah di internet murah?'),
  ('l', '小明', '很 便宜 ， 商店 里 要 一 百 五 十 块 。', 'Murah sekali, di toko harganya seratus lima puluh yuan.'),
 ]),
 ('d4', 'Menonton film saat pelajaran', 'Xiao Ming menegur Xiao Hong yang sedang menonton film di ponsel.', [
  ('l', '小明', '你 在 看 什么 ？', 'Kamu sedang melihat apa?'),
  ('m', '小红', '我 在 手机 上 看 电影 ， 很 有意思 。', 'Aku menonton film di ponsel, seru sekali.'),
  ('l', '小明', '不要 看 了 ， 现在 上课 ， 老师 来 了 ！', 'Jangan menonton lagi, sekarang jam pelajaran, guru datang!'),
 ]),
 ('d5', 'Ponsel hilang', 'Xiao Ming kehilangan ponselnya dan menceritakannya pada Xiao Hong.', [
  ('m', '小红', '小明 ， 你 怎么 了 ？', 'Xiao Ming, kamu kenapa?'),
  ('l', '小明', '我 的 手机 不 在 了 。 我 记得 坐 出租车 的 时候 ， 手机 在 我 手 里 。', 'Ponselku tidak ada. Aku ingat saat naik taksi, ponsel ada di tanganku.'),
  ('m', '小红', '你 给 出租车 公司 打电话 吧 。', 'Teleponlah perusahaan taksinya.'),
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


# ===== Cerita 1: Ponsel baru Xiao Hong
q('小红 的 新 手机 多少 钱 ？', ['一 千 块', '两 千 块', '三 千 块', '五 千 块'], 2, 'tersurat: harga ponsel',
  [bad('一 千 块', 'seribu yuan', 'harga yang disebut tiga ribu, bukan seribu.', '这 块 手表 一 千 块 。', 'Jam tangan ini seribu yuan.'),
   bad('两 千 块', 'dua ribu yuan', 'dua ribu tidak disebut; ponsel itu tiga ribu yuan.', '我 的 电脑 两 千 块 。', 'Komputerku dua ribu yuan.'),
   ('Benar. “妈妈给我买了这个手机，三千块” (ibu membelikanku ponsel ini, tiga ribu yuan).', '这 个 手机 三 千 块 。', 'Ponsel ini tiga ribu yuan.'),
   bad('五 千 块', 'lima ribu yuan', 'lima ribu terlalu mahal; yang disebut tiga ribu.', '那 个 手机 五 千 块 。', 'Ponsel itu lima ribu yuan.')],
  EV('Kalimat kedua', '妈妈 给 我 买 了 这个 手机 ， 三 千 块 。'),
  ('我 想 买 一 个 手机 ， 一 千 块 。', 'Aku ingin membeli ponsel, seribu yuan.'),
  ['千 (qiān) = ribu: 三千 = 3.000. Harga = angka + 块 (kuài). 手机 (shǒu jī) = ponsel (sudah diajarkan).',
   'Soal tersurat harga: dengarkan angka sebelum 千. 三千 (sān qiān) dan 五千 (wǔ qiān) hanya beda angka depan.'])
q('谁 给 小红 买 了 手机 ？', ['爸爸', '妈妈', '哥哥', '朋友'], 1, 'tersurat: siapa yang membelikan',
  [bad('爸爸', 'ayah', 'yang membelikan adalah ibu; ayah tidak disebut dalam cerita.', '爸爸 给 我 买 了 一 本 书 。', 'Ayah membelikanku sebuah buku.'),
   ('Benar. “妈妈给我买了这个手机” (ibu membelikanku ponsel ini).', '妈妈 给 我 买 了 一 件 衣服 。', 'Ibu membelikanku sebuah baju.'),
   bad('哥哥', 'kakak laki-laki', 'kakak hanya membantu memakai ponsel, bukan membelikannya.', '哥哥 在 家 玩 电脑 。', 'Kakak laki-laki bermain komputer di rumah.'),
   bad('朋友', 'teman', 'teman baru muncul di akhir cerita sebagai orang yang akan ditelepon.', '我 给 朋友 打电话 。', 'Aku menelepon temanku.')],
  EV('Kalimat kedua', '妈妈 给 我 买 了 这个 手机 ， 三 千 块 。'),
  ('谁 给 你 买 了 这 本 书 ？', 'Siapa yang membelikanmu buku ini?'),
  ['给 (gěi) + penerima + 买 = membelikan untuk seseorang: 妈妈给我买手机 = ibu membelikanku ponsel. 谁 (shéi) = siapa.',
   'Soal tersurat “siapa”: cari kata sebelum 给 (pelaku), bukan penerimanya.'])
q('小红 学 了 多少 分钟 ？', ['十 分钟', '二 十 分钟', '三 十 分钟', '五 十 分钟'], 1, 'tersurat: lama belajar',
  [bad('十 分钟', 'sepuluh menit', 'yang disebut dua puluh menit; sepuluh terlalu sedikit.', '我 等 了 十 分钟 。', 'Aku menunggu sepuluh menit.'),
   ('Benar. “我学了二十分钟，现在会了” (aku belajar dua puluh menit, sekarang sudah bisa).', '他 学 了 二 十 分钟 汉语 。', 'Dia belajar bahasa Mandarin dua puluh menit.'),
   bad('三 十 分钟', 'tiga puluh menit', 'tiga puluh (三十) mirip dua puluh (二十), tetapi angka pertamanya berbeda.', '我 看 了 三 十 分钟 电视 。', 'Aku menonton TV tiga puluh menit.'),
   bad('五 十 分钟', 'lima puluh menit', 'lima puluh terlalu lama; yang disebut dua puluh.', '我 睡 了 五 十 分钟 。', 'Aku tidur lima puluh menit.')],
  EV('Kalimat keenam', '我 学 了 二 十 分钟 ， 现在 会 了 。'),
  ('他 玩 了 十 分钟 手机 。', 'Dia bermain ponsel sepuluh menit.'),
  ['Kata kerja + 了 + lama waktu: 学了二十分钟 = belajar selama dua puluh menit. 二十 (èr shí) lawan 十二 (shí èr): perhatikan urutan.',
   'Bedakan 二十, 三十, 五十: hanya angka pertama yang berbeda; dengarkan baik-baik sebelum 十.'])
q('小红 为什么 请 哥哥 帮忙 ？', ['她 不 会 玩 新 手机', '她 没有 钱 买 手机', '她 想 和 哥哥 一起 玩', '她 的 手机 有 问题'], 0, 'tersirat: alasan minta tolong',
  [('Benar (tersirat). Ia berkata “我不会玩，我请哥哥帮忙” (aku belum bisa memakainya, aku minta kakak membantu). Kata “karena” tidak ada, tetapi dua kalimat itu berhubungan sebagai sebab dan tindakan.', '我 不 会 ， 请 你 帮忙 。', 'Aku tidak bisa, tolong bantu aku.'),
   bad('她 没有 钱 买 手机', 'ia tidak punya uang membeli ponsel', 'ponselnya sudah dibelikan ibu; uang tidak disebut sebagai masalah.', '我 没有 钱 ， 不 买 了 。', 'Aku tidak punya uang, tidak jadi membeli.'),
   bad('她 想 和 哥哥 一起 玩', 'ia ingin bermain bersama kakak', 'ia meminta bantuan (帮忙), bukan mengajak bermain.', '我 想 和 哥哥 一起 玩 。', 'Aku ingin bermain bersama kakak.'),
   bad('她 的 手机 有 问题', 'ponselnya bermasalah', 'ponselnya baru dan bagus; masalahnya ia belum bisa memakainya.', '我 的 电脑 有 问题 。', 'Komputerku bermasalah.')],
  EV('Kalimat keempat', '我 不 会 玩 ， 我 请 哥哥 帮忙 。'),
  ('我 不 会 做 ， 请 你 帮忙 。', 'Aku tidak bisa mengerjakannya, tolong bantu aku.'),
  ['请 (qǐng) + orang + 帮忙 (bāng máng) = meminta seseorang membantu; 帮忙 = membantu (kata baru HSK 2). Orang meminta bantuan bila belum bisa melakukan sesuatu (不会).',
   'Soal tersirat alasan: lihat apa yang dikatakan tepat sebelum permintaan itu (我不会玩).'])
q('小红 现在 觉得 怎么样 ？', ['她 很 高兴 ， 想 告诉 朋友', '她 太 累 了 ， 想 睡觉', '她 不 喜欢 这个 手机', '她 想 买 新 电脑'], 0, 'tersirat: perasaan Xiao Hong',
  [('Benar (tersirat). Ia sangat menyukai ponselnya, sekarang sudah bisa memakainya, dan ingin segera menelepon temannya. Kata “senang” tidak disebut, tetapi perasaan itu terlihat dari tindakannya.', '我 有 新 手机 ， 很 高兴 。', 'Aku punya ponsel baru, aku senang.'),
   bad('她 太 累 了 ， 想 睡觉', 'ia terlalu lelah, ingin tidur', 'ia belajar dua puluh menit lalu ingin langsung menelepon; tidak ada tanda lelah.', '我 太 累 了 ， 想 睡觉 。', 'Aku terlalu lelah, ingin tidur.'),
   bad('她 不 喜欢 这个 手机', 'ia tidak suka ponsel ini', 'ia berkata sangat menyukainya (非常喜欢).', '我 不 喜欢 这个 衣服 。', 'Aku tidak suka baju ini.'),
   bad('她 想 买 新 电脑', 'ia ingin membeli komputer baru', 'komputer tidak disebut dalam cerita.', '我 想 买 一 个 新 电脑 。', 'Aku ingin membeli komputer baru.')],
  EV('Kalimat ketiga dan terakhir', '手机 很 漂亮 ， 我 非常 喜欢 。 我 想 给 朋友 打电话 ， 告诉 她 我 有 新 手机 。'),
  ('我 想 告诉 你 一 个 好 事 。', 'Aku ingin memberi tahu kamu satu kabar baik.'),
  ['高兴 (gāo xìng) = senang. 告诉 (gào su) + orang = memberi tahu seseorang (kata baru HSK 2). Orang yang sangat menyukai barang barunya dan ingin memberi tahu temannya biasanya sedang senang.',
   'Soal tersirat perasaan: kumpulkan kalimat suka (非常喜欢) dan tindakan sesudahnya (打电话告诉朋友).'])

# ===== Cerita 2: Belajar Mandarin lewat internet
q('小李 晚上 经常 做 什么 ？', ['看 电视 ， 玩 手机', '打开 电脑 ， 上网 学习', '在 学校 打 篮球', '去 商店 买 东西'], 1, 'tersurat: kegiatan malam hari',
  [bad('看 电视 ， 玩 手机', 'menonton TV dan bermain ponsel', 'kegiatan malamnya belajar lewat komputer, bukan menonton TV.', '我 晚上 看 电视 。', 'Malam hari aku menonton TV.'),
   ('Benar. “晚上，我经常打开电脑，上网学习” (malam hari aku sering membuka komputer dan belajar lewat internet).', '我 经常 上网 学习 汉语 。', 'Aku sering belajar bahasa Mandarin lewat internet.'),
   bad('在 学校 打 篮球', 'bermain basket di sekolah', 'basket tidak disebut; ia berada di rumah dengan komputernya.', '我们 在 学校 打 篮球 。', 'Kami bermain basket di sekolah.'),
   bad('去 商店 买 东西', 'pergi ke toko membeli barang', 'ia tidak keluar rumah; ia membuka komputer.', '我 去 商店 买 东西 。', 'Aku pergi ke toko membeli barang.')],
  EV('Kalimat kedua', '晚上 ， 我 经常 打开 电脑 ， 上网 学习 。'),
  ('我 想 打开 电脑 。', 'Aku ingin membuka komputer.'),
  ['打开 (dǎ kāi) = membuka/menyalakan (komputer, TV, pintu, buku); 上网 (shàng wǎng) = masuk internet/online. Keduanya kata baru HSK 2. 经常 (jīng cháng) = sering.',
   'Soal tersurat kegiatan: dengarkan dua kata kerja berurutan (打开电脑, 上网学习).'])
q('昨天 小李 学 了 几 个 小时 ？', ['一 个 小时', '两 个 小时', '三 个 小时', '半 个 小时'], 1, 'tersurat: lama belajar',
  [bad('一 个 小时', 'satu jam', 'yang disebut dua jam (两个小时), bukan satu.', '我 睡 了 一 个 小时 。', 'Aku tidur satu jam.'),
   ('Benar. “昨天我学了两个小时” (kemarin aku belajar dua jam).', '昨天 我 看 了 两 个 小时 电视 。', 'Kemarin aku menonton TV dua jam.'),
   bad('三 个 小时', 'tiga jam', 'tiga jam terlalu lama; yang disebut dua jam.', '我们 看 了 三 个 小时 电影 。', 'Kami menonton film tiga jam.'),
   bad('半 个 小时', 'setengah jam', 'setengah jam terlalu sebentar; ia belajar dua jam penuh.', '我 等 了 半 个 小时 。', 'Aku menunggu setengah jam.')],
  EV('Kalimat keempat', '昨天 我 学 了 两 个 小时 ， 学 完 了 十 个 汉字 。'),
  ('我 昨天 学 了 三 个 小时 。', 'Kemarin aku belajar tiga jam.'),
  ['两 (liǎng) dipakai sebelum 个 untuk “dua”: 两个小时 = dua jam (bukan 二个). 学完 = selesai mempelajari (完 wán = selesai, kata baru HSK 2).',
   'Soal tersurat durasi: dengarkan angka sebelum 个小时; 半个小时 = setengah jam.'])
q('小李 问 了 谁 ？', ['妈妈', '王老师', '朋友', '哥哥'], 1, 'tersurat: orang yang ditanya',
  [bad('妈妈', 'ibu', 'yang ditanya adalah Guru Wang; ibu tidak disebut.', '我 问 妈妈 ： “ 你 累 吗 ？ ”', 'Aku bertanya pada ibu: “Apakah kamu lelah?”'),
   ('Benar. “我问王老师，老师告诉了我” (aku bertanya pada Guru Wang, guru memberi tahu aku).', '我 想 问 王老师 一 个 问题 。', 'Aku ingin bertanya satu pertanyaan pada Guru Wang.'),
   bad('朋友', 'teman', 'teman tidak disebut dalam cerita ini.', '我 问 朋友 ： “ 你 在 哪儿 ？ ”', 'Aku bertanya pada teman: “Kamu di mana?”'),
   bad('哥哥', 'kakak laki-laki', 'kakak laki-laki ada di cerita Xiao Hong, bukan di cerita ini.', '我 问 哥哥 ： “ 几 点 了 ？ ”', 'Aku bertanya pada kakak: “Sudah pukul berapa?”')],
  EV('Kalimat keenam', '我 问 王老师 ， 老师 告诉 了 我 。'),
  ('你 可以 问 老师 。', 'Kamu boleh bertanya pada guru.'),
  ['问 (wèn) + orang = bertanya kepada seseorang; 告诉 (gào su) + orang = memberi tahu seseorang. Orang yang ditanya sama dengan yang memberi tahu: 王老师.',
   'Soal tersurat tokoh: cari nama atau sebutan orang sesudah 问.'])
q('现在 小李 为什么 记得 这个 汉字 了 ？', ['老师 告诉 了 他 ， 他 也 再 想 了 一 想', '他 在 电脑 上 看 了 一 个 电影', '妈妈 帮 他 学 了 汉字', '他 昨天 买 了 一 本 书'], 0, 'tersirat: sebab ingat',
  [('Benar (tersirat). Guru memberi tahu artinya dan menyuruhnya melihat sekali lagi dan memikirkannya; sesudah itu ia ingat. Cerita tidak memakai “karena”, tetapi urutan kejadian menunjukkan sebabnya.', '老师 告诉 我 ， 我 记得 了 。', 'Guru memberi tahu aku, aku jadi ingat.'),
   bad('他 在 电脑 上 看 了 一 个 电影', 'ia menonton film di komputer', 'ia belajar karakter, bukan menonton film.', '我 在 电脑 上 看 电影 。', 'Aku menonton film di komputer.'),
   bad('妈妈 帮 他 学 了 汉字', 'ibu membantunya belajar karakter', 'ibu tidak disebut; yang membantu adalah guru.', '妈妈 帮 我 买 了 手机 。', 'Ibu membantuku membeli ponsel.'),
   bad('他 昨天 买 了 一 本 书', 'kemarin ia membeli sebuah buku', 'membeli buku tidak disebut dalam cerita.', '我 昨天 买 了 一 本 书 。', 'Kemarin aku membeli sebuah buku.')],
  EV('Kalimat ketujuh dan kedelapan', '老师 说 ： “ 你 再 看 一下 ， 想 一 想 。 ” 现在 我 记得 这个 汉字 了 ， 明天 我 还 想 上网 学习 。'),
  ('我 记得 你 的 手机 号 。', 'Aku ingat nomor ponselmu.'),
  ['记得 (jì de) = ingat; lawannya 忘 (wàng) = lupa (keduanya kata baru HSK 2). 想一想 = memikirkan sebentar; 再看一下 = melihat sekali lagi.',
   'Soal tersirat sebab: urutan “diberi tahu guru → melihat dan memikirkan lagi → ingat” adalah sebabnya.'])
q('小李 喜欢 上网 学习 吗 ？', ['喜欢 ， 他 明天 还 想 学', '不 喜欢 ， 他 觉得 太 累', '不 知道 ， 他 没有 说', '不 喜欢 ， 他 想 去 学校'], 0, 'tersirat: perasaan terhadap belajar online',
  [('Benar (tersirat). Ia belajar dua jam tanpa mengeluh, menyebut lagu yang “有意思” (menarik), dan berencana belajar lagi besok. Kata “suka” tidak disebut langsung.', '我 喜欢 上网 听 歌 。', 'Aku suka mendengarkan lagu lewat internet.'),
   bad('不 喜欢 ， 他 觉得 太 累', 'tidak suka, ia merasa terlalu lelah', 'ia tidak mengeluh lelah dan justru ingin belajar lagi besok.', '我 觉得 太 累 了 。', 'Aku merasa terlalu lelah.'),
   bad('不 知道 ， 他 没有 说', 'tidak tahu, ia tidak mengatakannya', 'memang tidak ada kalimat “aku suka”, tetapi rencana belajar lagi besok sudah menunjukkan ia menyukainya.', '我 不 知道 他 在 哪儿 。', 'Aku tidak tahu dia di mana.'),
   bad('不 喜欢 ， 他 想 去 学校', 'tidak suka, ia ingin pergi ke sekolah', 'sekolah tidak disebut; ia ingin tetap belajar lewat internet.', '我 想 去 学校 。', 'Aku ingin pergi ke sekolah.')],
  EV('Kalimat terakhir', '现在 我 记得 这个 汉字 了 ， 明天 我 还 想 上网 学习 。'),
  ('明天 我 还 想 玩 电脑 。', 'Besok aku masih ingin bermain komputer.'),
  ['有意思 (yǒu yì si) = menarik, seru (kata baru HSK 2); 还想 = masih ingin / ingin lagi. Orang yang ingin mengulang kegiatan umumnya menyukainya.',
   'Soal tersirat perasaan: lihat rencana ke depan (明天还想) dan kata penilaian (有意思).'])

# ===== Cerita 3: Ibu dan ponsel barunya
q('小王 的 妈妈 今年 多少 岁 ？', ['四 十 岁', '四 十 五 岁', '五 十 岁', '六 十 岁'], 2, 'tersurat: umur ibu',
  [bad('四 十 岁', 'empat puluh tahun', 'umur yang disebut lima puluh tahun.', '我 爸爸 今年 四 十 岁 。', 'Ayahku tahun ini berumur empat puluh tahun.'),
   bad('四 十 五 岁', 'empat puluh lima tahun', 'empat puluh lima tidak disebut; yang disebut lima puluh.', '我 老师 今年 四 十 五 岁 。', 'Guruku tahun ini berumur empat puluh lima tahun.'),
   ('Benar. “我妈妈今年五十岁” (ibuku tahun ini berumur lima puluh tahun).', '我 妈妈 今年 五 十 岁 。', 'Ibuku tahun ini berumur lima puluh tahun.'),
   bad('六 十 岁', 'enam puluh tahun', 'enam puluh terlalu tua; yang disebut lima puluh.', '那 个 医生 今年 六 十 岁 。', 'Dokter itu tahun ini berumur enam puluh tahun.')],
  EV('Kalimat pertama', '我 叫 小王 ， 我 妈妈 今年 五 十 岁 。'),
  ('我 哥哥 今年 二 十 岁 。', 'Kakak laki-lakiku tahun ini berumur dua puluh tahun.'),
  ['岁 (suì) = tahun (untuk umur): 五十岁 = lima puluh tahun. Menanyakan umur orang dewasa: 多少岁 (duō shao suì); untuk anak kecil: 几岁.',
   'Soal tersurat umur: dengarkan angka sebelum 岁. 四十 (sì shí), 五十 (wǔ shí), dan 六十 (liù shí) hanya beda angka depan.'])
q('妈妈 经常 在 网上 买 什么 ？', ['衣服 和 手机', '水果 和 牛奶', '书 和 茶', '电视 和 电脑'], 1, 'tersurat: barang yang dibeli online',
  [bad('衣服 和 手机', 'baju dan ponsel', 'yang dibeli secara online adalah buah dan susu.', '我 在 商店 买 衣服 。', 'Aku membeli baju di toko.'),
   ('Benar. “她经常在网上买水果和牛奶” (ia sering membeli buah dan susu secara online).', '我 在 网上 买 了 水果 。', 'Aku membeli buah secara online.'),
   bad('书 和 茶', 'buku dan teh', 'buku dan teh tidak disebut dalam cerita.', '我 想 买 书 和 茶 。', 'Aku ingin membeli buku dan teh.'),
   bad('电视 和 电脑', 'TV dan komputer', 'TV dan komputer tidak disebut; ibu hanya memakai ponsel.', '我们 家 有 电视 和 电脑 。', 'Di rumah kami ada TV dan komputer.')],
  EV('Kalimat ketiga', '她 经常 在 网上 买 水果 和 牛奶 。'),
  ('我 想 在 网上 买 牛奶 。', 'Aku ingin membeli susu secara online.'),
  ['网上 (wǎng shàng) = di internet/online (kata baru HSK 2): 在网上买东西 = berbelanja online. 和 (hé) di antara dua benda = “dan”: 水果和牛奶.',
   'Soal tersurat barang: dengarkan dua benda yang dihubungkan 和.'])
q('昨天 妈妈 和 朋友 说话 说 了 多少 分钟 ？', ['十 分钟', '十 五 分钟', '三 十 分钟', '六 十 分钟'], 2, 'tersurat: lama menelepon',
  [bad('十 分钟', 'sepuluh menit', 'yang disebut tiga puluh menit; sepuluh terlalu sebentar.', '我 等 了 十 分钟 。', 'Aku menunggu sepuluh menit.'),
   bad('十 五 分钟', 'lima belas menit', 'lima belas tidak disebut; yang disebut tiga puluh.', '我们 休息 了 十 五 分钟 。', 'Kami beristirahat lima belas menit.'),
   ('Benar. “她给朋友打电话，说了三十分钟” (ia menelepon temannya, berbicara tiga puluh menit).', '我们 说 了 三 十 分钟 。', 'Kami berbicara tiga puluh menit.'),
   bad('六 十 分钟', 'enam puluh menit', 'enam puluh menit (satu jam) terlalu lama; yang disebut tiga puluh.', '我 学 了 六 十 分钟 汉语 。', 'Aku belajar bahasa Mandarin enam puluh menit.')],
  EV('Kalimat keempat', '昨天 她 给 朋友 打电话 ， 说 了 三 十 分钟 。'),
  ('他 昨天 打电话 打 了 十 分钟 。', 'Kemarin dia menelepon sepuluh menit.'),
  ['给 (gěi) + orang + 打电话 = menelepon seseorang; 说了三十分钟 = berbicara selama tiga puluh menit.',
   'Soal tersurat durasi: dengarkan angka sebelum 分钟 dan bedakan 三十 (sān shí) dari 十三 (shí sān).'])
q('妈妈 喜欢 新 手机 吗 ？', ['喜欢 ， 她 经常 玩 ， 觉得 有意思', '不 喜欢 ， 她 觉得 太 累', '不 喜欢 ， 她 不 会 玩', '不 知道 ， 她 没有 说'], 0, 'tersirat: perasaan ibu terhadap ponsel',
  [('Benar (tersirat). Ia sering berbelanja online, menelepon tiga puluh menit, berkata “很有意思”, dan sekarang terlalu banyak bermain ponsel. Semua itu menunjukkan ia sangat menyukainya.', '她 很 喜欢 她 的 新 手机 。', 'Ia sangat suka ponsel barunya.'),
   bad('不 喜欢 ， 她 觉得 太 累', 'tidak suka, ia merasa terlalu lelah', 'ketika ditanya “你累吗？” ia menjawab 不累 (tidak lelah).', '我 不 累 ， 很 高兴 。', 'Aku tidak lelah, aku senang.'),
   bad('不 喜欢 ， 她 不 会 玩', 'tidak suka, ia tidak bisa memakainya', 'tahun lalu ia memang belum bisa, tetapi sekarang ia sudah sering memakainya.', '去年 我 不 会 游泳 。', 'Tahun lalu aku belum bisa berenang.'),
   bad('不 知道 ， 她 没有 说', 'tidak tahu, cerita tidak menyebutnya', 'cerita tidak menulis “ia suka”, tetapi kebiasaan dan kata 很有意思 sudah cukup menjadi petunjuk.', '我 不 知道 她 在 哪儿 。', 'Aku tidak tahu dia di mana.')],
  EV('Kalimat kelima', '我 问 她 ： “ 你 累 吗 ？ ” 她 说 ： “ 不 累 ， 很 有意思 ！ ”'),
  ('这 个 电影 很 有意思 。', 'Film ini sangat menarik.'),
  ['有意思 (yǒu yì si) = menarik, seru. Perhatikan kebiasaan (经常买, 说三十分钟) dan penilaian (很有意思): semuanya petunjuk bahwa ia suka.',
   'Soal tersirat perasaan: jangan menunggu kata “suka”; kumpulkan beberapa petunjuk kecil.'])
q('小王 为什么 有点儿 不 高兴 ？', ['妈妈 玩 手机 太 多 ， 不 和 他 说话', '妈妈 不 喜欢 新 手机', '他 想 买 新 手机', '妈妈 忘 了 给 他 打电话'], 0, 'tersirat: alasan tidak senang',
  [('Benar (tersirat). Ibu terlalu sering melihat ponsel, bahkan saat makan, dan menyuruhnya menunggu ketika ia ingin berbicara. Kalimat terakhir hanya menyebut ia agak tidak senang; sebabnya kamu simpulkan dari kalimat sebelumnya.', '妈妈 看 手机 的 时候 ， 我 不 高兴 。', 'Saat ibu melihat ponsel, aku tidak senang.'),
   bad('妈妈 不 喜欢 新 手机', 'ibu tidak suka ponsel baru', 'justru ibu sangat suka dan terlalu sering memakainya.', '我 不 喜欢 这个 手机 。', 'Aku tidak suka ponsel ini.'),
   bad('他 想 买 新 手机', 'ia ingin membeli ponsel baru', 'ia tidak menyebut ingin membeli ponsel; yang ia inginkan adalah berbicara dengan ibu.', '我 想 买 一 个 新 手机 。', 'Aku ingin membeli ponsel baru.'),
   bad('妈妈 忘 了 给 他 打电话', 'ibu lupa menelepon dia', 'mereka berada di tempat yang sama saat makan; menelepon tidak disebut.', '我 忘 了 给 你 打电话 。', 'Aku lupa menelepon kamu.')],
  EV('Kalimat keenam sampai kedelapan', '现在 她 玩 手机 的 时间 太 多 了 ， 吃 饭 的 时候 也 看 手机 。 我 想 和 她 说话 ， 她 说 ： “ 你 等 一会儿 ， 我 看 完 这个 。 ” 我 有点儿 不 高兴 。'),
  ('你 等 一会儿 ， 我 打 完 电话 。', 'Tunggu sebentar, aku selesaikan teleponku.'),
  ['有点儿 (yǒu diǎn r) + sifat = agak …: 有点儿不高兴 = agak tidak senang. 一会儿 (yí huì r) = sebentar; 看完 = selesai melihat (完 wán = selesai). Semuanya kata baru HSK 2.',
   'Soal tersirat sebab perasaan: cari tindakan orang lain sebelum kalimat perasaan; sebabnya hampir selalu di sana.'])

# ===== Dialog 1: Komputer bermasalah
q('小明 什么 时候 去 小红 家 ？', ['明天', '晚上', '一会儿', '星期天'], 2, 'tersurat: kapan datang',
  [bad('明天', 'besok', 'ia berkata akan datang sebentar lagi, bukan besok.', '明天 我 去 学校 。', 'Besok aku pergi ke sekolah.'),
   bad('晚上', 'malam', 'malam tidak disebut dalam dialog.', '晚上 我 看 电视 。', 'Malam hari aku menonton TV.'),
   ('Benar. “我一会儿去你家” (sebentar lagi aku ke rumahmu).', '你 等 一会儿 ， 我 来 找 你 。', 'Tunggu sebentar, aku datang menemuimu.'),
   bad('星期天', 'hari Minggu', 'hari Minggu tidak disebut dalam dialog.', '星期天 我 在 家 休息 。', 'Hari Minggu aku beristirahat di rumah.')],
  EV('Baris keempat', '好 ， 我 一会儿 去 你 家 。'),
  ('我 一会儿 打电话 给 你 。', 'Sebentar lagi aku menelepon kamu.'),
  ['一会儿 (yí huì r) = sebentar (lagi): menunjukkan waktu yang dekat. 去 + tempat = pergi ke …: 去你家 = pergi ke rumahmu. 帮忙 = membantu.',
   'Soal tersurat waktu: tunggu kata waktu dalam balasan terakhir; jangan terkecoh kata 现在 di baris pertama.'])
# ===== Dialog 2: Lupa janji
q('小明 会 做 什么 ？', ['去 学校 找 小红', '在 家 玩 电脑', '给 小红 买 东西', '去 睡觉'], 0, 'tersirat: tindakan berikutnya',
  [('Benar (tersirat). Xiao Hong berada di luar sekolah dan berkata “你现在来吧” (datanglah sekarang). Xiao Ming tidak berkata “aku akan pergi”, tetapi setelah diminta datang ia hampir pasti berangkat.', '我 现在 去 学校 找 你 。', 'Aku sekarang pergi ke sekolah menemui kamu.'),
   bad('在 家 玩 电脑', 'tetap di rumah bermain komputer', 'itu keadaan sebelum ditelepon; sekarang ia diminta datang.', '我 在 家 玩 电脑 。', 'Aku bermain komputer di rumah.'),
   bad('给 小红 买 东西', 'membelikan barang untuk Xiao Hong', 'membeli barang tidak disebut dalam dialog.', '我 想 给 你 买 东西 。', 'Aku ingin membelikan kamu barang.'),
   bad('去 睡觉', 'pergi tidur', 'tidur tidak disebut; ia lupa janji dan akan datang menemui Xiao Hong.', '我 想 去 睡觉 。', 'Aku ingin tidur.')],
  EV('Baris kedua dan ketiga', '对不起 ， 我 忘 了 ， 我 在 家 玩 电脑 。 没关系 ， 你 现在 来 吧 。'),
  ('我 现在 去 找 你 。', 'Aku sekarang pergi menemui kamu.'),
  ['忘 (wàng) + 了 = lupa (kata baru HSK 2): 我忘了 = aku lupa. 对不起 (duì bu qǐ) = maaf, dijawab 没关系 (méi guān xi) = tidak apa-apa. 吧 = ajakan/saran lembut.',
   'Soal tersirat tindakan berikutnya: lihat permintaan lawan bicara (你现在来吧); orang yang diminta datang akan pergi.'])
# ===== Dialog 3: Baju dari internet
q('这 件 衣服 在 商店 里 多少 钱 ？', ['一 百 块', '一 百 二 十 块', '一 百 五 十 块', '两 百 块'], 2, 'tersurat: harga di toko',
  [bad('一 百 块', 'seratus yuan', 'itu harga di internet; harga di toko lebih mahal.', '这 本 书 一 百 块 。', 'Buku ini seratus yuan.'),
   bad('一 百 二 十 块', 'seratus dua puluh yuan', 'seratus dua puluh tidak disebut; yang disebut seratus lima puluh.', '这 个 手机 一 百 二 十 块 。', 'Ponsel ini seratus dua puluh yuan.'),
   ('Benar. “商店里要一百五十块” (di toko harganya seratus lima puluh yuan).', '这 件 衣服 一 百 五 十 块 。', 'Baju ini seratus lima puluh yuan.'),
   bad('两 百 块', 'dua ratus yuan', 'dua ratus tidak disebut; harga di toko seratus lima puluh.', '那 件 衣服 两 百 块 。', 'Baju itu dua ratus yuan.')],
  EV('Baris keempat', '很 便宜 ， 商店 里 要 一 百 五 十 块 。'),
  ('网上 的 衣服 很 便宜 。', 'Baju di internet sangat murah.'),
  ['Ada dua harga: 一百块 (internet) dan 一百五十块 (toko). 网上 (wǎng shàng) = di internet; 商店里 = di (dalam) toko. 要 (yào) di sini = membutuhkan/seharga.',
   'Soal tersurat harga: tentukan dulu tempatnya (网上 atau 商店), baru ambil angkanya.'])
# ===== Dialog 4: Menonton film saat pelajaran
q('他们 现在 可能 在 哪儿 ？', ['在 学校', '在 家', '在 医院', '在 商店'], 0, 'tersirat: tempat percakapan',
  [('Benar (tersirat). Xiao Ming berkata “现在上课，老师来了” (sekarang jam pelajaran, guru datang). Tempatnya tidak disebut, tetapi pelajaran dan guru menunjukkan mereka berada di sekolah.', '我们 在 学校 上课 。', 'Kami belajar di sekolah.'),
   bad('在 家', 'di rumah', 'di rumah tidak ada pelajaran dan guru yang “datang”.', '我 在 家 看 电影 。', 'Aku menonton film di rumah.'),
   bad('在 医院', 'di rumah sakit', 'rumah sakit tidak disebut; ada pelajaran dan guru.', '我 爸爸 在 医院 工作 。', 'Ayahku bekerja di rumah sakit.'),
   bad('在 商店', 'di toko', 'toko tidak punya pelajaran dan guru; mereka sedang di kelas.', '我 在 商店 买 水果 。', 'Aku membeli buah di toko.')],
  EV('Baris ketiga', '不要 看 了 ， 现在 上课 ， 老师 来 了 ！'),
  ('现在 上课 ， 不要 玩 手机 。', 'Sekarang jam pelajaran, jangan bermain ponsel.'),
  ['上课 (shàng kè) = mengikuti pelajaran; 不要 (bú yào) + kata kerja = jangan …. 在手机上看电影 = menonton film di ponsel; 有意思 = seru.',
   'Soal tersirat tempat: cari kata yang hanya cocok di satu tempat (上课, 老师 = sekolah).'])
# ===== Dialog 5: Ponsel hilang
q('小明 的 手机 可能 在 哪儿 ？', ['在 出租车 上', '在 家 里', '在 学校', '在 商店'], 0, 'tersirat: kemungkinan tempat ponsel',
  [('Benar (tersirat). Ia ingat ponselnya ada di tangannya saat naik taksi, tetapi sekarang sudah tidak ada. Karena itu ponsel kemungkinan tertinggal di taksi. Itu sebabnya Xiao Hong menyuruhnya menelepon perusahaan taksi.', '我 的 手机 在 出租车 上 。', 'Ponselku ada di taksi.'),
   bad('在 家 里', 'di dalam rumah', 'ia mengingat ponsel masih ada saat naik taksi; rumah tidak disebut.', '我 的 手机 在 家 里 。', 'Ponselku ada di rumah.'),
   bad('在 学校', 'di sekolah', 'sekolah tidak disebut dalam dialog.', '我 在 学校 学习 。', 'Aku belajar di sekolah.'),
   bad('在 商店', 'di toko', 'toko tidak disebut dalam dialog.', '我 在 商店 买 东西 。', 'Aku membeli barang di toko.')],
  EV('Baris kedua dan ketiga', '我 的 手机 不 在 了 。 我 记得 坐 出租车 的 时候 ， 手机 在 我 手 里 。 你 给 出租车 公司 打电话 吧 。'),
  ('我 记得 手机 在 桌子 上 。', 'Aku ingat ponsel ada di atas meja.'),
  ['记得 (jì de) = ingat; 手 (shǒu) = tangan: 在我手里 = ada di tanganku. …的时候 = ketika …. 不在了 = sudah tidak ada. 公司 (gōng sī) = perusahaan.',
   'Soal tersirat tempat: ikuti tempat terakhir yang diingat tokoh (出租车) dan saran lawan bicara (打电话给出租车公司).'])

GROUPS = [('s1', Q[0:5]), ('s2', Q[5:10]), ('s3', Q[10:15])] + [('d%d' % (i + 1), [Q[15 + i]]) for i in range(5)]
