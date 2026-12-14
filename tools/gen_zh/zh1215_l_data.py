"""Data Listening-25 (Mandarin HSK 1, Selasa 15 Des 2026): tema Di Rumah, kamar dan barang. 3 cerita x 5 soal + 5 dialog singkat x 1 soal = 20 soal."""
from zh1215_l_lex import *

# ---------- CERITA ----------  (id, judul, kode penutur, deskripsi, [(kalimat dsl, terjemahan)])
STORIES = [
 ('s1', 'Kamarku', 'm', 'Xiao Hong memperkenalkan rumah dan kamarnya, lalu ibunya menyuruhnya tidur.', [
  ('我 叫 小红 ， 我 和 爸爸 、 妈妈 住 在 学校 前边 。', 'Aku bernama Xiao Hong, aku tinggal bersama ayah dan ibu di depan sekolah.'),
  ('这 是 我 的 房间 ， 房间 里 有 桌子 和 椅子 。', 'Ini kamarku, di dalam kamar ada meja dan kursi.'),
  ('桌子 上 有 一 个 杯子 ， 还 有 三 本 书 。', 'Di atas meja ada satu gelas, dan ada tiga buku.'),
  ('我 的 手机 在 椅子 上 。', 'Ponselku ada di atas kursi.'),
  ('这里 很 好 ， 我 很 喜欢 我 的 房间 。', 'Di sini enak sekali, aku sangat suka kamarku.'),
  ('晚上 ， 我 在 房间 里 看 书 ， 也 听 歌 。', 'Malam hari aku membaca buku di kamar, dan juga mendengarkan lagu.'),
  ('妈妈 说 ： “ 小红 ， 不要 看 了 ， 去 睡觉 吧 ！ ”', 'Ibu berkata: “Xiao Hong, jangan membaca lagi, tidurlah!”'),
 ]),
 ('s2', 'Mencari ponsel', 'l', 'Xiao Wang mencari ponselnya di rumah dan bertanya kepada ibunya.', [
  ('我 叫 小王 ， 我 在 找 我 的 手机 。', 'Aku bernama Xiao Wang, aku sedang mencari ponselku.'),
  ('手机 不|bú 在 桌子 上 ， 也 不|bú 在 椅子 上 。', 'Ponsel tidak ada di atas meja, juga tidak ada di atas kursi.'),
  ('我 问 妈妈 ： “ 你 看见 我 的 手机 了 吗 ？ ”', 'Aku bertanya pada ibu: “Apakah ibu melihat ponselku?”'),
  ('妈妈 说 ： “ 没 看见 ， 你 在 那边 找 一下 吧 。 ”', 'Ibu berkata: “Tidak melihat, carilah sebentar di sebelah sana.”'),
  ('那边 有 很 多 东西 ， 有 书 ， 有 杯子 ， 还 有 电脑 。', 'Di sebelah sana ada banyak barang, ada buku, ada gelas, dan ada komputer.'),
  ('我 在 书 下边 看见 了 我 的 手机 ！', 'Aku melihat ponselku di bawah buku!'),
  ('我 很 高兴 ， 对 妈妈 说 ： “ 谢谢 ！ ”', 'Aku sangat senang, dan berkata kepada ibu: “Terima kasih!”'),
 ]),
 ('s3', 'Mencari kamar', 'l', 'David bekerja di Tiongkok dan sedang mencari kamar untuk ditinggali; temannya menawarkan satu kamar.', [
  ('我 叫 大卫 ， 我 在 中国 工作 ， 现在 我 在 找 房间 。', 'Aku bernama David, aku bekerja di Tiongkok, sekarang aku sedang mencari kamar.'),
  ('朋友 小李 说 ： “ 我 家 有 一 个 房间 ， 你 来 看 一下 吧 ！ ”', 'Temanku Xiao Li berkata: “Di rumahku ada satu kamar, datanglah melihatnya sebentar!”'),
  ('小李 家 在 医院 后边 ， 这 个 房间 很 大 ， 里边 有 桌子 和 椅子 。', 'Rumah Xiao Li ada di belakang rumah sakit, kamar ini besar sekali, di dalamnya ada meja dan kursi.'),
  ('房间 里 没有 电视 。', 'Di dalam kamar tidak ada TV.'),
  ('我 问 ： “ 一 个 月 多少 钱 ？ ”', 'Aku bertanya: “Sebulan berapa harganya?”'),
  ('小李 说 ： “ 三 百 块 。 ”', 'Xiao Li berkata: “Tiga ratus yuan.”'),
  ('我 说 ： “ 太 好 了 ， 我 住 这里 ！ ”', 'Aku berkata: “Bagus sekali, aku tinggal di sini!”'),
 ]),
]

# ---------- DIALOG ----------  m = wanita (sid 3), l = pria (sid 60)
DIALOGS = [
 ('d1', 'Mencari buku', 'Dua saudara mencari sebuah buku di kamar.', [
  ('m', '小红', '你 看见 我 的 书 了 吗 ？', 'Apakah kamu melihat bukuku?'),
  ('l', '哥哥', '在 桌子 上 。', 'Ada di atas meja.'),
  ('m', '小红', '不|bú 在 ， 我 在 找 书 。', 'Tidak ada, aku sedang mencari buku.'),
 ]),
 ('d2', 'Tinggal di mana', 'Dua teman menanyakan tempat tinggal masing-masing.', [
  ('m', '小红', '你 住 在 哪里 ？', 'Kamu tinggal di mana?'),
  ('l', '小李', '我 住 在 医院 前边 ， 你 呢 ？', 'Aku tinggal di depan rumah sakit, kamu?'),
  ('m', '小红', '我 住 在 学校 后边 。', 'Aku tinggal di belakang sekolah.'),
 ]),
 ('d3', 'Di telepon', 'Seorang teman menelepon dan bertanya sedang di mana.', [
  ('l', '小王', '喂 ， 你 在 哪里 ？', 'Halo, kamu di mana?'),
  ('m', '小红', '我 在 家 ， 在 房间 里 看 电视 。', 'Aku di rumah, menonton TV di kamar.'),
  ('l', '小王', '好 ， 我 现在 去 你 家 。', 'Baik, sekarang aku ke rumahmu.'),
 ]),
 ('d4', 'Membeli meja', 'Seorang pelanggan bertanya harga meja di toko.', [
  ('m', '小红', '请问 ， 这 个 桌子 多少 钱 ？', 'Permisi, meja ini berapa harganya?'),
  ('l', '先生', '两 百 块 。', 'Dua ratus yuan.'),
  ('m', '小红', '有 便宜 的 吗 ？', 'Apakah ada yang lebih murah?'),
 ]),
 ('d5', 'Ponsel siapa', 'Dua orang menemukan sebuah ponsel di atas meja.', [
  ('m', '妈妈', '桌子 上 有 一 个 手机 ， 是 你 的 吗 ？', 'Di atas meja ada sebuah ponsel, apakah ini milikmu?'),
  ('l', '小明', '不|bú 是 ， 是 我 妹妹 的 。', 'Bukan, itu milik adik perempuanku.'),
  ('m', '妈妈', '好 ， 你 给 她 打电话 吧 。', 'Baik, teleponlah dia.'),
 ]),
]

# ---------- SOAL ----------
Q = []


def q(qd, opts, ans, kind, why, right, ex2, tips):
    Q.append(dict(q=qd, opts=opts, ans=ans, kind=kind, why=why, right=right, ex2=ex2, tips=tips))


# ===== Cerita 1: Kamarku
q('小红 家 住 在 哪里 ？', ['学校 前边', '学校 后边', '医院 前边', '商店 里边'], 0, 'tersurat: tempat tinggal Xiao Hong',
  [('Benar. “我和爸爸、妈妈住在学校前边” (aku tinggal bersama ayah dan ibu di depan sekolah).', '我 家 住 在 学校 前边 。', 'Rumahku ada di depan sekolah.'),
   ('学校后边 (xué xiào hòu bian) = di belakang sekolah. Salah: itu kebalikan; yang disebut 前边 (di depan).', '医院 在 学校 后边 。', 'Rumah sakit ada di belakang sekolah.'),
   ('医院前边 (yī yuàn qián bian) = di depan rumah sakit. Rumah sakit tidak disebut dalam cerita ini.', '医院 前边 有 一 个 商店 。', 'Di depan rumah sakit ada sebuah toko.'),
   ('商店里边 (shāng diàn lǐ bian) = di dalam toko. Salah: orang tidak tinggal di dalam toko; cerita menyebut sekolah.', '商店 里边 有 很 多 东西 。', 'Di dalam toko ada banyak barang.')],
  'Kalimat pertama: “我和爸爸、妈妈住在学校前边” (Wǒ hé bà ba, mā ma zhù zài xué xiào qián bian). Jawaban benar: A.',
  ('我 住 在 学校 前边 。', 'Aku tinggal di depan sekolah.'),
  ['住 + 在 + tempat = tinggal di …: 住在学校前边. 前边 = di depan; 后边 = di belakang.', '哪里 (nǎ lǐ) = di mana; jawabannya tempat.'])
q('桌子 上 有 什么 ？', ['手机 和 电脑', '杯子 和 三 本 书', '电脑 和 杯子', '只 有 书'], 1, 'tersurat: isi meja',
  [('手机和电脑 (shǒu jī hé diàn nǎo) = ponsel dan komputer. Salah: ponsel ada di atas kursi, dan komputer tidak disebut dalam cerita.', '手机 在 椅子 上 。', 'Ponsel ada di atas kursi.'),
   ('Benar. “桌子上有一个杯子，还有三本书” (di atas meja ada satu gelas dan tiga buku).', '桌子 上 有 一 个 杯子 。', 'Di atas meja ada satu gelas.'),
   ('电脑 (diàn nǎo) = komputer. Tidak disebut dalam cerita ini.', '我 家 有 一 个 电脑 。', 'Di rumahku ada sebuah komputer.'),
   ('只有书 (zhǐ yǒu shū) = hanya ada buku. Salah: selain buku masih ada gelas.', '我 只 有 一 本 书 。', 'Aku hanya punya satu buku.')],
  'Kalimat ketiga: “桌子上有一个杯子，还有三本书” (Zhuō zi shàng yǒu yí ge bēi zi, hái yǒu sān běn shū). Jawaban benar: B.',
  ('我 的 桌子 上 有 三 本 书 。', 'Di atas mejaku ada tiga buku.'),
  ['Tempat + 有 + benda = di (tempat) ada (benda): 桌子上有杯子. 还 (hái) = juga/masih menambah informasi.', '本 (běn) = kata penggolong untuk buku: 三本书.'])
q('小红 的 手机 在 哪里 ？', ['在 桌子 上', '在 椅子 上', '在 桌子 下边', '在 房间 外边'], 1, 'tersurat: letak ponsel',
  [('桌子上 (zhuō zi shàng) = di atas meja. Salah: di atas meja ada gelas dan buku; ponsel ada di tempat lain.', '杯子 在 桌子 上 。', 'Gelas ada di atas meja.'),
   ('Benar. “我的手机在椅子上” (ponselku ada di atas kursi).', '我 的 手机 在 椅子 上 。', 'Ponselku ada di atas kursi.'),
   ('桌子下边 (zhuō zi xià bian) = di bawah meja. Tidak disebut; cerita hanya menyebut di atas kursi.', '桌子 下边 有 一 个 杯子 。', 'Di bawah meja ada sebuah gelas.'),
   ('房间外边 (fáng jiān wài bian) = di luar kamar. Salah: ponsel ada di dalam kamar, di atas kursi.', '妈妈 在 房间 外边 。', 'Ibu ada di luar kamar.')],
  'Kalimat keempat: “我的手机在椅子上” (Wǒ de shǒu jī zài yǐ zi shàng). Jawaban benar: B.',
  ('我 的 书 在 椅子 上 。', 'Bukuku ada di atas kursi.'),
  ['Benda + 在 + tempat = benda ada di (tempat): 手机在椅子上. Bandingkan: 椅子上有手机 (tempat + 有 + benda).', '在 + 椅子 + 上: kata arah 上 (shàng) ditaruh setelah benda.'])
q('小红 说话 的 时候 ， 她 在 哪里 ？', ['在 学校', '在 房间 里', '在 商店', '在 医院'], 1, 'tersirat: Xiao Hong sedang di kamar',
  [('学校 (xué xiào) = sekolah. Salah: rumahnya di depan sekolah, tetapi malam itu ia membaca di kamarnya.', '我 在 学校 学习 。', 'Aku belajar di sekolah.'),
   ('Benar (tersirat). “晚上，我在房间里看书” lalu ibu menyuruhnya tidur. Tidak ada kalimat “aku sekarang di kamar”; kamu menyimpulkannya.', '我 在 房间 里 看 书 。', 'Aku membaca buku di dalam kamar.'),
   ('商店 (shāng diàn) = toko. Tidak disebut; malam hari ia di rumah.', '我们 去 商店 买 东西 。', 'Kami pergi ke toko membeli barang.'),
   ('医院 (yī yuàn) = rumah sakit. Tidak disebut dalam cerita; ia tidak sakit.', '妈妈 在 医院 工作 。', 'Ibu bekerja di rumah sakit.')],
  'Malam itu ia membaca dan mendengarkan lagu di kamar, lalu ibu menyuruhnya tidur: ia sedang di kamarnya. Jawaban benar: B.',
  ('晚上 ， 我 在 房间 里 睡觉 。', 'Malam hari aku tidur di dalam kamar.'),
  ['房间里 = di dalam kamar: kata arah 里 (lǐ) ditaruh setelah tempat.', 'Soal tersirat: gabungkan waktu (晚上) dan kegiatan (看书) untuk menebak tempatnya.'])
q('小红 家 有 几 口 人 ？', ['两 口 人', '三 口 人', '四 口 人', '五 口 人'], 1, 'tersirat: jumlah anggota keluarga',
  [('两口人 (liǎng kǒu rén) = dua orang. Salah: Xiao Hong tinggal bersama ayah dan ibu, jadi bukan hanya dua.', '我 家 有 两 口 人 。', 'Keluargaku ada dua orang.'),
   ('Benar (tersirat). “我和爸爸、妈妈” = Xiao Hong + ayah + ibu = tiga orang. Tidak ada kalimat “keluarga kami tiga orang”; kamu menghitungnya.', '我 家 有 三 口 人 。', 'Keluargaku ada tiga orang.'),
   ('四口人 (sì kǒu rén) = empat orang. Salah: dalam cerita tidak ada kakak atau adik.', '我 家 有 四 口 人 。', 'Keluargaku ada empat orang.'),
   ('五口人 (wǔ kǒu rén) = lima orang. Salah: dalam cerita hanya disebut ayah dan ibu.', '你 家 有 五 口 人 吗 ？', 'Apakah keluargamu ada lima orang?')],
  'Xiao Hong tinggal dengan ayah dan ibu: 1 + 2 = tiga orang. Jawaban benar: B.',
  ('我 家 有 爸爸 、 妈妈 和 我 ， 三 口 人 。', 'Di rumahku ada ayah, ibu, dan aku, tiga orang.'),
  ['几口人 (jǐ kǒu rén) = berapa anggota keluarga; 口 (kǒu) = kata penggolong anggota keluarga.', 'Soal tersirat: hitung sendiri tokoh yang disebut (aku + ayah + ibu).'])

# ===== Cerita 2: Mencari ponsel
q('小王 在 找 什么 ？', ['书', '杯子', '手机', '电脑'], 2, 'tersurat: barang yang dicari',
  [('书 (shū) = buku. Buku ada di sebelah sana, tetapi bukan yang dicari.', '我 有 三 本 书 。', 'Aku punya tiga buku.'),
   ('杯子 (bēi zi) = gelas. Gelas hanya disebut sebagai salah satu barang di sebelah sana.', '桌子 上 有 一 个 杯子 。', 'Di atas meja ada satu gelas.'),
   ('Benar. “我在找我的手机” (aku sedang mencari ponselku).', '我 在 找 我 的 手机 。', 'Aku sedang mencari ponselku.'),
   ('电脑 (diàn nǎo) = komputer. Hanya disebut sebagai salah satu barang di sebelah sana.', '我 的 电脑 在 家 。', 'Komputerku ada di rumah.')],
  'Kalimat pertama: “我在找我的手机” (Wǒ zài zhǎo wǒ de shǒu jī). Jawaban benar: C.',
  ('你 在 找 什么 ？', 'Kamu sedang mencari apa?'),
  ['在 + kata kerja = sedang melakukan: 在找 = sedang mencari. 找 (zhǎo) = mencari.', '什么 (shén me) = apa; jawabannya benda.'])
q('小王 的 手机 在 哪里 ？', ['桌子 上', '椅子 上', '书 下边', '电脑 下边'], 2, 'tersurat: letak ponsel',
  [('桌子上 (zhuō zi shàng) = di atas meja. Salah: cerita berkata “手机不在桌子上”.', '书 在 桌子 上 。', 'Buku ada di atas meja.'),
   ('椅子上 (yǐ zi shàng) = di atas kursi. Salah: cerita berkata “也不在椅子上”.', '妈妈 在 椅子 上 。', 'Ibu duduk di atas kursi.'),
   ('Benar. “我在书下边看见了我的手机” (aku melihat ponselku di bawah buku).', '手机 在 书 下边 。', 'Ponsel ada di bawah buku.'),
   ('电脑下边 (diàn nǎo xià bian) = di bawah komputer. Tidak disebut dalam cerita; komputer hanya salah satu barang di sebelah sana.', '电脑 下边 有 一 本 书 。', 'Di bawah komputer ada sebuah buku.')],
  'Kalimat keenam: “我在书下边看见了我的手机” (Wǒ zài shū xià bian kàn jiàn le wǒ de shǒu jī). Jawaban benar: C.',
  ('我 的 手机 在 书 下边 。', 'Ponselku ada di bawah buku.'),
  ['下边 (xià bian) = di bawah; 上边 = di atas. 书下边 = bagian bawah buku.', '看见 (kàn jiàn) = melihat/menemukan dengan mata; 看见了 = sudah melihat.'])
q('妈妈 说 ， 小王 要 在 哪里 找 ？', ['在 那边', '在 这边', '在 学校', '在 商店'], 0, 'tersurat: saran ibu',
  [('Benar. “你在那边找一下吧” (carilah sebentar di sebelah sana).', '你 在 那边 找 一下 吧 。', 'Carilah sebentar di sebelah sana.'),
   ('这边 (zhè bian) = sebelah sini. Salah: ibu menyebut 那边 (sebelah sana); di sebelah sini (meja dan kursi) sudah dicari.', '这边 有 一 个 桌子 。', 'Di sebelah sini ada sebuah meja.'),
   ('学校 (xué xiào) = sekolah. Tidak disebut; ponsel dicari di rumah.', '我 在 学校 找 朋友 。', 'Aku mencari temanku di sekolah.'),
   ('商店 (shāng diàn) = toko. Tidak disebut dalam cerita.', '我 在 商店 买 书 。', 'Aku membeli buku di toko.')],
  'Kalimat keempat: ibu berkata “你在那边找一下吧” (Nǐ zài nà bian zhǎo yí xià ba). Jawaban benar: A.',
  ('你 在 这边 找 ， 我 在 那边 找 。', 'Kamu cari di sebelah sini, aku cari di sebelah sana.'),
  ['这边 = sebelah sini (dekat pembicara); 那边 = sebelah sana (jauh dari pembicara).', '动词 + 一下 (yí xià) = melakukan sebentar: 找一下 = mencari sebentar; 吧 membuat saran lebih halus.'])
q('妈妈 知道 手机 在 哪里 吗 ？', ['知道 ， 在 桌子 上', '知道 ， 在 椅子 上', '不|bù 知道', '知道 ， 在 书 下边'], 2, 'tersirat: ibu tidak tahu letak ponsel',
  [('Salah. Ibu tidak berkata ponsel ada di atas meja; justru Xiao Wang sendiri berkata ponsel tidak ada di meja.', '我 知道 ， 书 在 桌子 上 。', 'Aku tahu, bukunya ada di atas meja.'),
   ('Salah. Ibu tidak berkata ponsel ada di atas kursi; ia hanya menyuruh mencari di sebelah sana.', '我 知道 ， 他 在 椅子 上 。', 'Aku tahu, dia ada di atas kursi.'),
   ('Benar (tersirat). Ibu berkata “没看见” (tidak melihat) dan menyuruh Xiao Wang mencari sendiri. Tidak ada kalimat “aku tidak tahu”; kamu menyimpulkannya.', '我 不|bù 知道 ， 你 问 妈妈 吧 。', 'Aku tidak tahu, tanyalah ibu.'),
   ('Salah. Xiao Wang menemukannya sendiri di bawah buku; ibu tidak menyebut tempat itu.', '妈妈 说 ： “ 书 在 那边 。 ”', 'Ibu berkata: “Bukunya ada di sebelah sana.”')],
  '“没看见，你在那边找一下吧” (tidak melihat, carilah sendiri): ibu tidak tahu persis letak ponsel. Jawaban benar: C.',
  ('我 不|bù 知道 手机 在 哪里 。', 'Aku tidak tahu ponsel ada di mana.'),
  ['知道 (zhī dào) = tahu; 不知道 = tidak tahu. 不 + 知道: 不 tetap nada 4 karena 知 nada 1.', 'Soal tersirat: “没看见” + menyuruh mencari berarti ia tidak tahu tempatnya.'])
q('妈妈 在 哪里 ？', ['在 公司', '在 学校', '在 家', '在 商店'], 2, 'tersirat: ibu ada di rumah',
  [('公司 (gōng sī) = kantor. Salah: Xiao Wang bertanya langsung dan ibu menjawab, jadi mereka ada di tempat yang sama, di rumah.', '爸爸 在 公司 工作 。', 'Ayah bekerja di kantor.'),
   ('学校 (xué xiào) = sekolah. Tidak disebut; mereka sedang membicarakan barang di rumah.', '我 去 学校 了 。', 'Aku sudah pergi ke sekolah.'),
   ('Benar (tersirat). Xiao Wang bertanya dan ibu menjawab, dan ibu menyuruh mencari “di sebelah sana” (di dalam rumah). Tidak ada kalimat “ibu di rumah”; kamu menyimpulkannya.', '妈妈 在 家 ， 我 也 在 家 。', 'Ibu di rumah, aku juga di rumah.'),
   ('商店 (shāng diàn) = toko. Tidak disebut; di toko tidak ada ruang untuk mencari ponsel seperti itu.', '妈妈 在 商店 买 水果 。', 'Ibu membeli buah di toko.')],
  'Mereka berbicara langsung dan ibu menyuruhnya mencari barang “di sebelah sana”: ibu ada di rumah. Jawaban benar: C.',
  ('我 在 家 ， 妈妈 也 在 家 。', 'Aku di rumah, ibu juga di rumah.'),
  ['在家 (zài jiā) = ada di rumah; 在 + tempat sebelum atau sesudah kata kerja sesuai pola.', 'Soal tersirat: dialog langsung antara dua orang berarti mereka berada di tempat yang sama.'])

# ===== Cerita 3: Mencari kamar
q('大卫 现在 在 做 什么 ？', ['在 找 房间', '买 桌子', '看 电视', '去 学校'], 0, 'tersurat: kegiatan David',
  [('Benar. “现在我在找房间” (sekarang aku sedang mencari kamar).', '我 在 找 房间 。', 'Aku sedang mencari kamar.'),
   ('买桌子 (mǎi zhuō zi) = membeli meja. Tidak disebut; meja hanya ada di kamar yang ditawarkan.', '我 想 买 一 个 桌子 。', 'Aku mau membeli sebuah meja.'),
   ('看电视 (kàn diàn shì) = menonton TV. Salah: di kamar itu justru tidak ada TV.', '我 在 房间 里 看 电视 。', 'Aku menonton TV di dalam kamar.'),
   ('去学校 (qù xué xiào) = pergi ke sekolah. Tidak disebut; David bekerja, bukan bersekolah.', '我 明天 去 学校 。', 'Besok aku pergi ke sekolah.')],
  'Kalimat pertama: “现在我在找房间” (Xiàn zài wǒ zài zhǎo fáng jiān). Jawaban benar: A.',
  ('我 在 找 一 个 房间 。', 'Aku sedang mencari sebuah kamar.'),
  ['在 + kata kerja = sedang …: 在找房间 = sedang mencari kamar.', '现在 (xiàn zài) = sekarang; kata waktu ditaruh sebelum kata kerja.'])
q('小李 家 在 哪里 ？', ['学校 前边', '医院 后边', '公司 前边', '商店 后边'], 1, 'tersurat: letak rumah Xiao Li',
  [('学校前边 (xué xiào qián bian) = di depan sekolah. Itu rumah Xiao Hong di cerita 1, bukan rumah Xiao Li.', '我 家 在 学校 前边 。', 'Rumahku ada di depan sekolah.'),
   ('Benar. “小李家在医院后边” (rumah Xiao Li ada di belakang rumah sakit).', '小李 家 在 医院 后边 。', 'Rumah Xiao Li ada di belakang rumah sakit.'),
   ('公司前边 (gōng sī qián bian) = di depan kantor. Tidak disebut dalam cerita.', '公司 前边 有 一 个 商店 。', 'Di depan kantor ada sebuah toko.'),
   ('商店后边 (shāng diàn hòu bian) = di belakang toko. Tidak disebut dalam cerita.', '商店 后边 有 一 个 学校 。', 'Di belakang toko ada sebuah sekolah.')],
  'Kalimat ketiga: “小李家在医院后边” (Xiǎo lǐ jiā zài yī yuàn hòu bian). Jawaban benar: B.',
  ('我 家 在 医院 后边 。', 'Rumahku ada di belakang rumah sakit.'),
  ['A + 在 + B + 后边 = A ada di belakang B. Lawannya 前边 (di depan).', 'Dengarkan nama tempat yang ditempeli 前边/后边, lalu cocokkan dengan pilihan.'])
q('这 个 房间 一 个 月 多少 钱 ？', ['一 百 块', '三 百 块', '两 百 块', '五 百 块'], 1, 'tersurat: harga sebulan',
  [('一百块 (yì bǎi kuài) = seratus yuan. Salah: harganya tiga ratus.', '这 个 杯子 一|yì 百 块 。', 'Gelas ini seratus yuan.'),
   ('Benar. “三百块” (tiga ratus yuan) sebagai jawaban atas “一个月多少钱？”.', '这 个 房间 三 百 块 。', 'Kamar ini tiga ratus yuan.'),
   ('两百块 (liǎng bǎi kuài) = dua ratus yuan. Tidak disebut; angka itu justru harga meja di dialog lain.', '桌子 两 百 块 。', 'Mejanya dua ratus yuan.'),
   ('五百块 (wǔ bǎi kuài) = lima ratus yuan. Tidak disebut dalam cerita.', '手机 五 百 块 。', 'Ponselnya lima ratus yuan.')],
  'Xiao Li menjawab “三百块” (sān bǎi kuài) = tiga ratus yuan. Jawaban benar: B.',
  ('一 个 月 三 百 块 。', 'Sebulan tiga ratus yuan.'),
  ['多少 钱 (duō shao qián) = berapa harganya; 块 (kuài) = yuan (bahasa lisan).', '“200” dibaca 两百 (liǎng bǎi); “300” dibaca 三百 (sān bǎi).'])
q('大卫 要 住 在 哪里 ？', ['住 在 公司', '住 在 小李 家', '住 在 学校', '住 在 医院'], 1, 'tersirat: David akan tinggal di rumah Xiao Li',
  [('公司 (gōng sī) = kantor. Salah: David bekerja di kantor, tetapi tidak tinggal di sana.', '我 在 公司 工作 。', 'Aku bekerja di kantor.'),
   ('Benar (tersirat). Xiao Li menawarkan kamar di rumahnya; David berkata “太好了，我住这里！”. Tidak ada kalimat “aku akan tinggal di rumah Xiao Li”; kamu menyimpulkannya.', '我 住 在 小李 家 。', 'Aku tinggal di rumah Xiao Li.'),
   ('学校 (xué xiào) = sekolah. Tidak disebut; David bukan murid.', '他 住 在 学校 。', 'Dia tinggal di sekolah.'),
   ('医院 (yī yuàn) = rumah sakit. Rumah Xiao Li memang di belakang rumah sakit, tetapi David tidak tinggal di rumah sakit.', '医院 在 我 家 前边 。', 'Rumah sakit ada di depan rumahku.')],
  'David menjawab “我住这里” sesudah melihat kamar di rumah Xiao Li: ia akan tinggal di sana. Jawaban benar: B.',
  ('我 住 这里 ， 你 住 那里 。', 'Aku tinggal di sini, kamu tinggal di sana.'),
  ['这里 (zhè lǐ) = di sini; 那里 (nà lǐ) = di sana. 住这里 = tinggal di sini.', 'Soal tersirat: keputusan David (“我住这里”) menunjukkan tempat yang dimaksud.'])
q('大卫 觉得 三 百 块 贵 吗 ？', ['觉得 很 贵', '觉得 太 便宜 了', '觉得 不|bú 贵', '不|bù 知道'], 2, 'tersirat: David tidak keberatan dengan harga',
  [('很贵 (hěn guì) = sangat mahal. Salah: kalau mahal ia akan menawar, tetapi ia langsung berkata “太好了”.', '这 个 手机 很 贵 。', 'Ponsel ini mahal sekali.'),
   ('太便宜了 (tài pián yi le) = terlalu murah. Tidak disebut; ia hanya berkata kamarnya bagus.', '这 件 衣服 太 便宜 了 。', 'Baju ini murah sekali.'),
   ('Benar (tersirat). Setelah mendengar “三百块” ia langsung berkata “太好了，我住这里”. Tidak ada kalimat “harganya tidak mahal”; kamu menyimpulkannya.', '三 百 块 ， 我 觉得 不|bú 贵 。', 'Tiga ratus yuan, kurasa tidak mahal.'),
   ('不知道 (bù zhī dào) = tidak tahu. Salah: ia memberi keputusan jelas, jadi ia sudah menilai harganya.', '我 不|bù 知道 他 在 哪里 。', 'Aku tidak tahu dia di mana.')],
  'David langsung menerima setelah mendengar harga: berarti ia tidak keberatan. Jawaban benar: C.',
  ('我 觉得 这里 不|bú 贵 ， 太 好 了 。', 'Kurasa di sini tidak mahal, bagus sekali.'),
  ['觉得 (jué de) = merasa/menganggap; 觉得不贵 = merasa tidak mahal. 不 + 贵 (nada 4) dibaca bú.', 'Soal tersirat: reaksi setelah mendengar harga memberi tahu penilaiannya.'])

# ===== Dialog 1: Mencari buku
q('小红 在 找 什么 ？', ['手机', '一 本 书', '杯子', '电脑'], 1, 'tersurat: barang yang dicari',
  [('手机 (shǒu jī) = ponsel. Tidak disebut dalam dialog.', '我 的 手机 在 家 。', 'Ponselku ada di rumah.'),
   ('Benar. “你看见我的书了吗？” dan “我在找书” (aku sedang mencari buku).', '我 在 找 书 。', 'Aku sedang mencari buku.'),
   ('杯子 (bēi zi) = gelas. Tidak disebut dalam dialog.', '桌子 上 有 杯子 。', 'Di atas meja ada gelas.'),
   ('电脑 (diàn nǎo) = komputer. Tidak disebut dalam dialog.', '电脑 在 房间 里 。', 'Komputer ada di dalam kamar.')],
  'Xiao Hong berkata “我在找书” (Wǒ zài zhǎo shū). Jawaban benar: B.',
  ('你 看见 我 的 书 了 吗 ？', 'Apakah kamu melihat bukuku?'),
  ['看见 (kàn jiàn) = melihat; 你看见……了吗？ = apakah kamu sudah melihat …?', '在 + kata kerja = sedang …: 在找书 = sedang mencari buku.'])

# ===== Dialog 2: Tinggal di mana
q('小李 住 在 哪里 ？', ['学校 后边', '医院 前边', '学校 前边', '医院 后边'], 1, 'tersurat: tempat tinggal Xiao Li',
  [('学校后边 (xué xiào hòu bian) = di belakang sekolah. Itu tempat tinggal Xiao Hong, bukan Xiao Li.', '我 住 在 学校 后边 。', 'Aku tinggal di belakang sekolah.'),
   ('Benar. Xiao Li berkata “我住在医院前边” (aku tinggal di depan rumah sakit).', '他 住 在 医院 前边 。', 'Dia tinggal di depan rumah sakit.'),
   ('学校前边 (xué xiào qián bian) = di depan sekolah. Tidak disebut dalam dialog.', '学校 前边 有 一 个 商店 。', 'Di depan sekolah ada sebuah toko.'),
   ('医院后边 (yī yuàn hòu bian) = di belakang rumah sakit. Salah: yang disebut 前边 (di depan).', '医院 后边 有 学校 。', 'Di belakang rumah sakit ada sekolah.')],
  'Xiao Li berkata “我住在医院前边” (Wǒ zhù zài yī yuàn qián bian). Jawaban benar: B.',
  ('你 住 在 医院 前边 吗 ？', 'Apakah kamu tinggal di depan rumah sakit?'),
  ['你住在哪里？ dijawab 我住在 + tempat; 你呢？ = “kalau kamu?” (memutar pertanyaan).', 'Perhatikan 前边 (depan) dan 后边 (belakang): keduanya sering dipertukarkan.'])

# ===== Dialog 3: Di telepon
q('小王 现在 要 去 哪里 ？', ['去 学校', '去 小红 家', '去 医院', '去 商店'], 1, 'tersirat: Xiao Wang menuju rumah Xiao Hong',
  [('学校 (xué xiào) = sekolah. Tidak disebut dalam dialog.', '我 去 学校 上课 。', 'Aku pergi ke sekolah untuk belajar.'),
   ('Benar (tersirat). Xiao Hong berkata ia di rumah, lalu Xiao Wang berkata “我现在去你家”; ia pergi ke rumah Xiao Hong. “你家” = rumahmu.', '我 现在 去 你 家 。', 'Sekarang aku ke rumahmu.'),
   ('医院 (yī yuàn) = rumah sakit. Tidak disebut dalam dialog.', '我 去 医院 看 医生 。', 'Aku pergi ke rumah sakit menemui dokter.'),
   ('商店 (shāng diàn) = toko. Tidak disebut dalam dialog.', '我 去 商店 买 水 。', 'Aku pergi ke toko membeli air.')],
  'Xiao Wang berkata “我现在去你家”, dan “你” adalah Xiao Hong: ia ke rumah Xiao Hong. Jawaban benar: B.',
  ('你 在 家 吗 ？ 我 去 你 家 。', 'Kamu di rumah? Aku ke rumahmu.'),
  ['你家 (nǐ jiā) = rumahmu; 去你家 = pergi ke rumahmu. Kata ganti 你 menunjuk lawan bicara.', '喂 (wèi) = halo, dipakai di awal telepon; 你在哪里？ = kamu di mana?'])

# ===== Dialog 4: Membeli meja
q('小红 觉得 桌子 怎么样 ？', ['很 便宜', '太 贵 了', '很 大', '很 好看'], 1, 'tersirat: pembeli merasa meja mahal',
  [('很便宜 (hěn pián yi) = sangat murah. Salah: kalau murah ia tidak akan bertanya “有便宜的吗？”.', '这 件 衣服 很 便宜 。', 'Baju ini murah sekali.'),
   ('Benar (tersirat). Ia bertanya “有便宜的吗？” (ada yang lebih murah?), artinya harga dua ratus yuan terlalu mahal baginya. Tidak ada kalimat “mahal”; kamu menyimpulkannya.', '这 个 手机 太 贵 了 。', 'Ponsel ini terlalu mahal.'),
   ('很大 (hěn dà) = sangat besar. Tidak disebut; ia hanya membicarakan harga.', '我 的 房间 很 大 。', 'Kamarku besar sekali.'),
   ('很好看 (hěn hǎo kàn) = sangat bagus/indah. Tidak disebut dalam dialog.', '这 个 杯子 很 好看 。', 'Gelas ini bagus sekali.')],
  'Setelah mendengar “两百块”, pembeli bertanya “有便宜的吗？”: ia merasa harganya mahal. Jawaban benar: B.',
  ('太 贵 了 ， 我 不 买 。', 'Terlalu mahal, aku tidak jadi beli.'),
  ['太 + kata sifat + 了 = terlalu …: 太贵了. 便宜的 = “yang murah”: 的 menggantikan benda yang sudah disebut.', '请问 (qǐng wèn) = permisi/boleh tanya, dipakai sebelum bertanya.'])

# ===== Dialog 5: Ponsel siapa
q('手机 是 谁 的 ？', ['是 妈妈 的', '是 小明 的', '是 妹妹 的', '是 小红 的'], 2, 'tersurat: pemilik ponsel',
  [('妈妈 (mā ma) adalah yang bertanya; ia menanyakan ponsel itu, jadi bukan miliknya.', '妈妈 的 手机 在 桌子 上 。', 'Ponsel ibu ada di atas meja.'),
   ('小明 (Xiǎo míng) menjawab “不是” (bukan miliknya).', '这 不|bú 是 我 的 书 。', 'Ini bukan bukuku.'),
   ('Benar. Xiao Ming berkata “是我妹妹的” (itu milik adik perempuanku).', '这 是 我 妹妹 的 手机 。', 'Ini ponsel adik perempuanku.'),
   ('小红 (Xiǎo hóng) tidak muncul dalam dialog ini.', '这 是 小红 的 手机 。', 'Ini ponsel Xiao Hong.')],
  'Xiao Ming berkata “不是，是我妹妹的” (Bú shì, shì wǒ mèi mei de). Jawaban benar: C.',
  ('这 是 谁 的 手机 ？ 是 我 的 。', 'Ini ponsel siapa? Ini milikku.'),
  ['A 的 = milik A; 我妹妹的 = “milik adik perempuanku” (benda yang sudah jelas tidak disebut ulang).', '不是 (bú shì) = bukan; 是不是？ dijawab 不是 / 是.'])

assert len(Q) == 20, len(Q)
GROUPS = [('s1', Q[0:5]), ('s2', Q[5:10]), ('s3', Q[10:15])] + [('d%d' % (i + 1), [Q[15 + i]]) for i in range(5)]
