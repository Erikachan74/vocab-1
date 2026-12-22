"""Data Listening-37 (Mandarin HSK 1, Rabu 23 Des 2026): tema Ulang Tahun, Hadiah, dan Hari Raya. 3 cerita x 5 soal + 5 dialog singkat x 1 soal = 20 soal."""
from zh1223_l_lex import *

# ---------- CERITA ----------  (id, judul, kode penutur, deskripsi, [(kalimat dsl, terjemahan)])
STORIES = [
 ('s1', 'Pesta ulang tahun Xiao Hong', 'm', 'Xiao Hong bercerita tentang hari ulang tahunnya yang kedua puluh.', [
  ('我 叫 小红 ， 今天 是 我 的 生日 。', 'Aku bernama Xiao Hong, hari ini hari ulang tahunku.'),
  ('我 今年 二 十 岁 ， 晚上 有 六 个 朋友 来 。', 'Tahun ini aku dua puluh tahun, malam ini ada enam teman yang datang.'),
  ('朋友 们 都 对 我 说 ： “ 生日 快乐 ！ ”', 'Teman-teman semuanya berkata kepadaku: “Selamat ulang tahun!”'),
  ('妈妈 做 了 饺子 和 面条儿 ， 我们 一起 吃 。', 'Ibu membuat pangsit dan mi, kami makan bersama.'),
  ('朋友 送 了 我 一 本 书 、 一 个 杯子 和 一 件 衣服 。', 'Temanku memberiku sebuah buku, sebuah cangkir, dan sebuah baju.'),
  ('衣服 有点儿 大 ， 我 明天 去 商店 买 小 一点儿 的 。', 'Bajunya agak besar, besok aku pergi ke toko membeli yang lebih kecil.'),
  ('晚上 十 点 ， 朋友 都 回 家 了 ， 我 还 想 唱 歌 。', 'Pukul sepuluh malam, teman-teman semuanya sudah pulang, aku masih ingin bernyanyi.'),
 ]),
 ('s2', 'Hadiah untuk ibu', 'l', 'Tuan Wang bercerita tentang membeli hadiah untuk ulang tahun ibunya.', [
  ('我 是 王先生 ， 星期六 是 我 妈妈 的 生日 。', 'Aku Tuan Wang, hari Sabtu adalah ulang tahun ibuku.'),
  ('今天 我 去 商店 ， 想 给 她 买 一 件 衣服 。', 'Hari ini aku pergi ke toko, ingin membelikannya sebuah baju.'),
  ('那 件 衣服 三 百 块 ， 我 的 钱 不 多 。', 'Baju itu tiga ratus yuan, uangku tidak banyak.'),
  ('商店 里 有 茶 ， 也 有 苹果 ， 妈妈 很 喜欢 喝 茶 。', 'Di toko ada teh dan juga apel, ibu sangat suka minum teh.'),
  ('我 买 了 茶 和 苹果 ， 茶 六 十 块 ， 苹果 二 十 块 。', 'Aku membeli teh dan apel, tehnya enam puluh yuan, apelnya dua puluh yuan.'),
  ('晚上 我 给 妈妈 打电话 ： “ 星期六 见 ！ ”', 'Malamnya aku menelepon ibu: “Sampai ketemu hari Sabtu!”'),
 ]),
 ('s3', 'Pulang kampung saat tahun baru', 'm', 'Xiao Li bercerita tentang pulang ke rumah orang tuanya untuk merayakan tahun baru.', [
  ('我 叫 小李 ， 我 在 北京 工作 ， 我 的 家 在 上海 。', 'Aku bernama Xiao Li, aku bekerja di Beijing, rumahku di Shanghai.'),
  ('过年 的 时候 ， 我 坐 火车 回 家 。', 'Saat tahun baru, aku naik kereta pulang.'),
  ('妈妈 和 爸爸 做 了 很 多 菜 ， 我们 还 一起 做 饺子 。', 'Ibu dan ayah memasak banyak lauk, kami juga membuat pangsit bersama.'),
  ('我 哥哥 是 医生 ， 过年 他 要 在 医院 工作 ， 不 能 回 家 。', 'Kakakku seorang dokter, saat tahun baru dia harus bekerja di rumah sakit, tidak bisa pulang.'),
  ('晚上 我们 吃 饺子 ， 看 电视 ， 也 给 哥哥 打电话 。', 'Malamnya kami makan pangsit, menonton televisi, dan juga menelepon kakak.'),
  ('爸爸 说 ： “ 明年 哥哥 回 家 ， 我们 再 一起 过年 。 ”', 'Ayah berkata: “Tahun depan kakak pulang, kita merayakan tahun baru bersama lagi.”'),
  ('妈妈 说 ： “ 你 明天 还 要 坐 火车 ， 早 一点儿 睡觉 吧 。 ”', 'Ibu berkata: “Besok kamu masih harus naik kereta, tidurlah lebih awal.”'),
 ]),
]

# ---------- DIALOG ----------  m = wanita (sid 3), l = pria (sid 60)
DIALOGS = [
 ('d1', 'Telepon ucapan selamat', 'Xiao Wang menelepon Xiao Hong pada hari ulang tahunnya.', [
  ('l', '小王', '喂 ， 小红 ， 生日 快乐 ！', 'Halo, Xiao Hong, selamat ulang tahun!'),
  ('m', '小红', '谢谢 ！ 你 今天 晚上 来 我 家 吃 饭 吗 ？', 'Terima kasih! Malam ini kamu datang ke rumahku makan?'),
  ('l', '小王', '对不起 ， 我 今天 要 工作 。 星期六 我 去 ， 可以 吗 ？', 'Maaf, hari ini aku harus bekerja. Hari Sabtu aku datang, boleh?'),
 ]),
 ('d2', 'Menanyakan tanggal ulang tahun', 'Xiao Li bertanya kepada David kapan ulang tahunnya.', [
  ('m', '小李', '大卫 ， 你 的 生日 是 几 月 几 号 ？', 'David, ulang tahunmu bulan berapa tanggal berapa?'),
  ('l', '大卫', '十 二 月 二 十 四 号 ， 明天 ！', 'Tanggal dua puluh empat Desember, besok!'),
  ('m', '小李', '真 的 吗 ？ 明天 我 给 你 打电话 吧 。', 'Benarkah? Besok aku telepon kamu ya.'),
 ]),
 ('d3', 'Memilih baju untuk pesta', 'Xiao Hong meminta pendapat Xiao Wang tentang baju yang akan dipakai.', [
  ('m', '小红', '小王 ， 晚上 去 朋友 家 ， 我 穿 这 件 衣服 ， 怎么样 ？', 'Xiao Wang, malam ini ke rumah teman, aku pakai baju ini, bagaimana?'),
  ('l', '小王', '这 件 有点儿 小 ， 新 的 那 件 很 好看 。', 'Yang ini agak kecil, yang baru itu bagus sekali.'),
  ('m', '小红', '好 ， 那 我 穿 新 的 吧 。 我们 几 点 去 ？', 'Baik, kalau begitu aku pakai yang baru ya. Kita pergi jam berapa?'),
  ('l', '小王', '六 点 半 ， 我 开车 来 找 你 。', 'Setengah tujuh, aku menyetir datang menjemputmu.'),
 ]),
 ('d4', 'Minta maaf karena tidak datang', 'Xiao Ming meminta maaf karena tidak datang ke ulang tahun Xiao Hong.', [
  ('l', '小明', '小红 ， 昨天 是 你 的 生日 ， 对不起 ， 我 没有 来 。', 'Xiao Hong, kemarin ulang tahunmu, maaf, aku tidak datang.'),
  ('m', '小红', '没关系 。 你 怎么 没 来 ？', 'Tidak apa-apa. Kenapa kamu tidak datang?'),
  ('l', '小明', '我 生病 了 ， 在 家 睡觉 。', 'Aku sakit, tidur di rumah.'),
  ('m', '小红', '那 你 今天 多 休息 ， 多 喝 水 吧 。', 'Kalau begitu hari ini banyaklah istirahat dan banyak minum air.'),
 ]),
 ('d5', 'Ajakan makan saat tahun baru', 'Xiao Wang mengajak Xiao Li makan di rumahnya saat tahun baru.', [
  ('l', '小王', '小李 ， 过年 你 回 家 吗 ？', 'Xiao Li, saat tahun baru kamu pulang?'),
  ('m', '小李', '不 回 ， 我 要 工作 。 你 呢 ？', 'Tidak pulang, aku harus bekerja. Kamu?'),
  ('l', '小王', '我 回 家 。 你 来 我 家 吧 ， 我 妈妈 做 很 多 菜 。', 'Aku pulang. Datanglah ke rumahku, ibuku memasak banyak lauk.'),
  ('m', '小李', '太 好 了 ， 谢谢 ！', 'Bagus sekali, terima kasih!'),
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


# ===== Cerita 1: Pesta ulang tahun Xiao Hong
q('晚上 有 几 个 朋友 来 ？', ['四 个 朋友', '五 个 朋友', '六 个 朋友', '七 个 朋友'], 2, 'tersurat: jumlah teman',
  [bad('四 个 朋友', 'empat teman', 'yang disebut “六个朋友” (enam teman), bukan empat.', '我 有 四 个 朋友 。', 'Aku punya empat teman.'),
   bad('五 个 朋友', 'lima teman', 'angkanya enam, bukan lima.', '五 个 朋友 来 了 。', 'Lima teman sudah datang.'),
   ('Benar. “晚上有六个朋友来” (malam ini ada enam teman yang datang).', '我 家 有 六 个 人 。', 'Di rumahku ada enam orang.'),
   bad('七 个 朋友', 'tujuh teman', 'angkanya enam, bukan tujuh.', '七 个 朋友 都 在 家 。', 'Tujuh teman semuanya ada di rumah.')],
  'Kalimat kedua: “我今年二十岁，晚上有六个朋友来” (wǒ jīn nián èr shí suì, wǎn shang yǒu liù ge péng you lái).',
  ('我 有 六 个 朋友 。', 'Aku punya enam teman.'),
  ['个 (ge) adalah penggolong umum untuk orang: 六个朋友 = enam teman. Susunan: angka + 个 + kata benda.', '六 (liù) dan 七 (qī) cukup mirip di telinga; dengarkan awal bunyinya: l- (liù) dan q- (qī). Soal tersurat: tangkap angkanya.'])
q('妈妈 做 了 什么 ？', ['饺子 和 面条儿', '面包 和 水果', '米饭 和 菜', '包子 和 茶'], 0, 'tersurat: makanan buatan ibu',
  [('Benar. “妈妈做了饺子和面条儿” (ibu membuat pangsit dan mi).', '我 妈妈 做 饺子 。', 'Ibuku membuat pangsit.'),
   bad('面包 和 水果', 'roti dan buah', 'roti dan buah tidak disebut; ibu membuat pangsit dan mi.', '我 喜欢 吃 面包 和 水果 。', 'Aku suka makan roti dan buah.'),
   bad('米饭 和 菜', 'nasi dan lauk', 'nasi dan lauk tidak disebut.', '我 吃 米饭 和 菜 。', 'Aku makan nasi dan lauk.'),
   bad('包子 和 茶', 'bakpao dan teh', 'bakpao dan teh tidak disebut dalam cerita ini (teh muncul di cerita 2).', '他 喝 茶 ， 吃 包子 。', 'Dia minum teh dan makan bakpao.')],
  'Kalimat keempat: “妈妈做了饺子和面条儿，我们一起吃” (mā ma zuò le jiǎo zi hé miàn tiáo r, wǒ men yì qǐ chī).',
  ('她 做 了 面条儿 。', 'Dia membuat mi.'),
  ['做 (zuò) = membuat / memasak; 了 sesudah kata kerja menandai tindakan sudah selesai: 做了 = sudah membuat.', 'Di Tiongkok, mi (面条儿) lazim dimakan saat ulang tahun; harapannya umur panjang. Dengarkan dua nama makanan sesudah 做了.'])
q('朋友 送 了 小红 什么 ？', ['一 个 手机 和 一 本 书', '一 本 书 、 一 个 杯子 和 一 件 衣服', '一 只 猫 和 一 个 杯子', '一 件 衣服 和 一些 水果'], 1, 'tersurat: hadiah',
  [bad('一 个 手机 和 一 本 书', 'sebuah ponsel dan sebuah buku', 'ponsel tidak disebut; hadiahnya buku, cangkir, dan baju.', '我 的 手机 在 桌子 上 。', 'Ponselku ada di atas meja.'),
   ('Benar. “朋友送了我一本书、一个杯子和一件衣服” (temanku memberiku sebuah buku, sebuah cangkir, dan sebuah baju).', '朋友 送 了 我 一 本 书 。', 'Temanku memberiku sebuah buku.'),
   bad('一 只 猫 和 一 个 杯子', 'seekor kucing dan sebuah cangkir', 'kucing tidak disebut; hanya cangkir yang benar.', '我 家 有 一 只 猫 。', 'Di rumahku ada seekor kucing.'),
   bad('一 件 衣服 和 一些 水果', 'sebuah baju dan beberapa buah', 'buah tidak disebut; hadiahnya buku, cangkir, dan baju.', '我 喜欢 吃 水果 。', 'Aku suka makan buah.')],
  'Kalimat kelima: “朋友送了我一本书、一个杯子和一件衣服” (péng you sòng le wǒ yì běn shū, yí ge bēi zi hé yí jiàn yī fu).',
  ('朋友 送 了 我 一 个 杯子 。', 'Temanku memberiku sebuah cangkir.'),
  ['送 (sòng) = memberi sebagai hadiah (kata baru HSK 2). Pola: 送 + orang + hadiah = 送我一本书. Penggolong: 本 untuk buku, 个 untuk cangkir, 件 untuk baju.', 'Tanda 、 memisahkan beberapa benda; 和 dipakai sebelum yang terakhir. Tiga benda = tiga penggolong berbeda: dengarkan 本, 个, 件.'])
q('小红 的 生日 晚饭 在 哪儿 吃 ？', ['在 学校', '在 饭店', '在 商店', '在 小红 家'], 3, 'tersirat: tempat tidak disebut langsung',
  [bad('在 学校', 'di sekolah', 'tidak ada petunjuk sekolah; ibu yang memasak dan teman-teman “回家”.', '我 在 学校 学习 。', 'Aku belajar di sekolah.'),
   bad('在 饭店', 'di restoran', 'ibunya sendiri yang membuat makanan (妈妈做了饺子), bukan restoran.', '我们 在 饭店 吃 饭 。', 'Kami makan di restoran.'),
   bad('在 商店', 'di toko', 'toko hanya tempat ia akan membeli baju lain besok.', '我 去 商店 买 水果 。', 'Aku pergi ke toko membeli buah.'),
   ('Benar (tersirat). Tempat tidak disebut, tetapi ibu memasak dan sesudah itu teman-teman “回家了” (pulang): pestanya di rumah Xiao Hong. Kamu menyimpulkannya.', '我们 在 家 吃 饭 。', 'Kami makan di rumah.')],
  'Ibu yang memasak (妈妈做了饺子和面条儿) dan sesudahnya teman-teman pulang (朋友都回家了): pestanya di rumah.',
  ('朋友 在 我 家 吃 饭 。', 'Teman-teman makan di rumahku.'),
  ['回家 (huí jiā) = pulang ke rumah. Kalau teman “pulang”, berarti tadi mereka berada di tempat yang bukan rumah mereka, yaitu rumah tuan rumah.', 'Soal tersirat tempat: kumpulkan petunjuk (siapa yang memasak? ke mana orang pulang?), jangan menunggu kalimat “di rumahku”.'])
q('小红 觉得 这 个 生日 怎么样 ？', ['很 高兴 ， 她 还 想 唱 歌', '不 高兴 ， 她 想 睡觉', '不 喜欢 朋友 的 书', '想 去 商店 买 衣服'], 0, 'tersirat: perasaan dari “还想唱歌”',
  [('Benar (tersirat). Pukul sepuluh teman sudah pulang tetapi ia “还想唱歌” (masih ingin bernyanyi): ia senang dan belum mau pestanya berakhir. Tidak ada kalimat “aku senang”; kamu menyimpulkannya.', '我 很 高兴 ， 还 想 玩 。', 'Aku senang sekali, masih ingin bermain.'),
   bad('不 高兴 ， 她 想 睡觉', 'tidak senang, ia ingin tidur', 'orang yang tidak senang tidak akan “masih ingin bernyanyi”.', '我 不 高兴 。', 'Aku tidak senang.'),
   bad('不 喜欢 朋友 的 书', 'tidak suka buku dari teman', 'tidak ada kalimat tentang tidak suka buku; ia hanya bilang baju agak besar.', '我 喜欢 这 本 书 。', 'Aku suka buku ini.'),
   bad('想 去 商店 买 衣服', 'ingin ke toko membeli baju', 'itu rencana besok karena baju agak besar, bukan perasaannya tentang ulang tahun.', '明天 我 想 去 商店 。', 'Besok aku ingin pergi ke toko.')],
  'Pukul sepuluh teman sudah pulang tetapi ia “还想唱歌”: ia senang dan masih ingin melanjutkan.',
  ('我 今天 很 高兴 。', 'Hari ini aku sangat senang.'),
  ['还 (hái) = masih: 还想唱歌 = masih ingin bernyanyi. Kata ini menunjukkan keinginan belum selesai, jadi suasananya menyenangkan.', 'Soal tersirat perasaan: lihat apa yang ia lakukan atau ingin lakukan, bukan hanya kata “senang/sedih”. 高兴 (gāo xìng) = senang.'])

# ===== Cerita 2: Hadiah untuk ibu
q('星期六 是 谁 的 生日 ？', ['王先生', '王先生 的 爸爸', '王先生 的 妈妈', '王先生 的 朋友'], 2, 'tersurat: pemilik ulang tahun',
  [bad('王先生', 'Tuan Wang', 'bukan ulang tahunnya sendiri; ia membeli hadiah untuk ibunya.', '今天 是 我 的 生日 。', 'Hari ini ulang tahunku.'),
   bad('王先生 的 爸爸', 'ayah Tuan Wang', 'ayah tidak disebut sama sekali.', '我 爸爸 在 公司 工作 。', 'Ayahku bekerja di perusahaan.'),
   ('Benar. “星期六是我妈妈的生日” (hari Sabtu adalah ulang tahun ibuku).', '星期六 是 我 妈妈 的 生日 。', 'Hari Sabtu adalah ulang tahun ibuku.'),
   bad('王先生 的 朋友', 'teman Tuan Wang', 'teman tidak disebut; yang berulang tahun ibunya.', '我 的 朋友 星期六 来 。', 'Temanku datang hari Sabtu.')],
  'Kalimat pertama: “星期六是我妈妈的生日” (xīng qī liù shì wǒ mā ma de shēng rì).',
  ('明天 是 我 爸爸 的 生日 。', 'Besok adalah ulang tahun ayahku.'),
  ['的 (de) menghubungkan pemilik dan benda: 妈妈的生日 = ulang tahun ibu. 生日 (shēng rì) = ulang tahun (kata baru HSK 2).', 'Soal tersurat: cari kata kunci “生日” dan lihat kata di depan 的. Bedakan 我 (aku) dan 我妈妈 (ibuku).'])
q('那 件 衣服 多少 钱 ？', ['三 百 块', '三 十 块', '八 十 块', '六 十 块'], 0, 'tersurat: harga baju',
  [('Benar. “那件衣服三百块” (baju itu tiga ratus yuan).', '这 件 衣服 三 百 块 。', 'Baju ini tiga ratus yuan.'),
   bad('三 十 块', 'tiga puluh yuan', 'angkanya 三百 (tiga ratus), bukan 三十 (tiga puluh).', '这 个 杯子 三 十 块 。', 'Cangkir ini tiga puluh yuan.'),
   bad('八 十 块', 'delapan puluh yuan', 'harga delapan puluh tidak disebut.', '苹果 八 十 块 。', 'Apelnya delapan puluh yuan.'),
   bad('六 十 块', 'enam puluh yuan', 'enam puluh adalah harga teh, bukan baju.', '茶 六 十 块 。', 'Tehnya enam puluh yuan.')],
  'Kalimat ketiga: “那件衣服三百块，我的钱不多” (nà jiàn yī fu sān bǎi kuài, wǒ de qián bù duō).',
  ('这 个 杯子 二 十 块 。', 'Cangkir ini dua puluh yuan.'),
  ['百 (bǎi) = ratus, 十 (shí) = puluh: 三百 sān bǎi = 300, 三十 sān shí = 30. Dengarkan 百, jangan tertukar dengan 十.', '块 (kuài) = yuan dalam bahasa lisan. Susunan harga: barang + angka + 块.'])
q('他 买 了 什么 ？', ['衣服 和 茶', '茶 和 苹果', '杯子 和 苹果', '书 和 茶'], 1, 'tersurat: barang yang dibeli',
  [bad('衣服 和 茶', 'baju dan teh', 'baju terlalu mahal, jadi tidak dibeli; yang dibeli teh dan apel.', '我 想 买 一 件 衣服 。', 'Aku ingin membeli sebuah baju.'),
   ('Benar. “我买了茶和苹果” (aku membeli teh dan apel).', '他 买 了 一 个 苹果 。', 'Dia membeli sebuah apel.'),
   bad('杯子 和 苹果', 'cangkir dan apel', 'cangkir adalah hadiah untuk Xiao Hong di cerita 1, bukan di cerita ini.', '她 有 一 个 杯子 。', 'Dia punya sebuah cangkir.'),
   bad('书 和 茶', 'buku dan teh', 'buku tidak disebut dalam cerita ini.', '我 买 了 一 本 书 。', 'Aku membeli sebuah buku.')],
  'Kalimat kelima: “我买了茶和苹果” (wǒ mǎi le chá hé píng guǒ).',
  ('我 买 了 茶 。', 'Aku membeli teh.'),
  ['买 (mǎi) = membeli; 买了 = sudah membeli. Jangan bingung dengan 想买 (ingin membeli) di kalimat kedua: itu baru keinginan.', 'Dengarkan perbedaan “想 + 买” (ingin beli, belum tentu jadi) dan “买了” (benar-benar sudah beli).'])
q('他 怎么 没 买 衣服 ？', ['衣服 太 小', '妈妈 不 喜欢 衣服', '商店 里 没有 衣服', '衣服 太 贵 ， 他 的 钱 不 多'], 3, 'tersirat: alasan dari “三百块, 钱不多”',
  [bad('衣服 太 小', 'baju terlalu kecil', 'ukuran tidak disebut; yang disebut harga dan uangnya.', '这 件 衣服 太 小 了 。', 'Baju ini terlalu kecil.'),
   bad('妈妈 不 喜欢 衣服', 'ibu tidak suka baju', 'tidak ada kalimat tentang itu; yang disebut ibu suka minum teh.', '妈妈 喜欢 喝 茶 。', 'Ibu suka minum teh.'),
   bad('商店 里 没有 衣服', 'di toko tidak ada baju', 'ada baju (harganya tiga ratus yuan); ia hanya tidak membelinya.', '商店 里 有 很 多 衣服 。', 'Di toko ada banyak baju.'),
   ('Benar (tersirat). Bajunya “三百块” dan ia berkata “我的钱不多”: baju terlalu mahal untuknya. Tidak ada kalimat “aku tidak membeli karena mahal”; kamu menyimpulkannya.', '这 件 衣服 太 贵 了 。', 'Baju ini terlalu mahal.')],
  'Harga baju 三百块 dan “我的钱不多”: baju terlalu mahal baginya, jadi ia membeli teh dan apel.',
  ('我 的 钱 不 多 ， 不 买 。', 'Uangku tidak banyak, jadi tidak beli.'),
  ['太…了 (tài … le) = terlalu / sekali: 太贵了 = terlalu mahal. 不多 = tidak banyak.', 'Soal tersirat alasan: gabungkan dua petunjuk (harga + uang) menjadi satu alasan, lalu cari pilihan yang merangkum keduanya.'])
q('星期六 王先生 会 做 什么 ？', ['在 公司 工作', '去 看 妈妈 ， 送 她 茶 和 苹果', '去 商店 买 衣服', '给 妈妈 打电话'], 1, 'tersirat: “星期六见”',
  [bad('在 公司 工作', 'bekerja di perusahaan', 'tidak ada petunjuk bekerja hari Sabtu; justru ia berkata “星期六见”.', '我 星期天 不 工作 。', 'Hari Minggu aku tidak bekerja.'),
   ('Benar (tersirat). Ia menelepon ibu: “星期六见！” (sampai ketemu hari Sabtu) dan sudah membeli teh dan apel untuk ulang tahun ibu: hari Sabtu ia menemui ibu dan memberi hadiah. Kamu menyimpulkannya.', '星期六 我 去 看 她 。', 'Hari Sabtu aku pergi menemuinya.'),
   bad('去 商店 买 衣服', 'pergi ke toko membeli baju', 'baju terlalu mahal dan hadiah sudah dibeli.', '我 想 去 商店 。', 'Aku ingin pergi ke toko.'),
   bad('给 妈妈 打电话', 'menelepon ibu', 'menelepon dilakukan malam ini (hari ini), bukan hari Sabtu.', '我 晚上 给 你 打电话 。', 'Malam ini aku telepon kamu.')],
  'Telepon ibu: “星期六见！” dan hadiah sudah dibeli: hari Sabtu ia bertemu ibu dan memberi teh dan apel.',
  ('明天 见 ！', 'Sampai ketemu besok!'),
  ['见 (jiàn) = bertemu; 星期六见 = sampai ketemu hari Sabtu. Pola salam perpisahan: waktu + 见 (明天见, 星期天见).', 'Soal tersirat rencana: perhatikan salam perpisahan dan barang yang sudah disiapkan; keduanya menunjukkan apa yang akan terjadi.'])

# ===== Cerita 3: Pulang kampung saat tahun baru
q('小李 在 哪儿 工作 ？', ['上海', '北京', '医院', '学校'], 1, 'tersurat: kota tempat bekerja',
  [bad('上海', 'Shanghai', 'Shanghai adalah kota rumah keluarganya (我的家在上海), bukan tempat kerjanya.', '我 的 家 在 上海 。', 'Rumahku di Shanghai.'),
   ('Benar. “我在北京工作” (aku bekerja di Beijing).', '我 在 北京 工作 。', 'Aku bekerja di Beijing.'),
   bad('医院', 'rumah sakit', 'rumah sakit adalah tempat kakaknya bekerja, bukan Xiao Li.', '哥哥 在 医院 工作 。', 'Kakak bekerja di rumah sakit.'),
   bad('学校', 'sekolah', 'sekolah tidak disebut dalam cerita.', '我 在 学校 学习 。', 'Aku belajar di sekolah.')],
  'Kalimat pertama: “我在北京工作，我的家在上海” (wǒ zài běi jīng gōng zuò, wǒ de jiā zài shàng hǎi).',
  ('我 在 上海 工作 。', 'Aku bekerja di Shanghai.'),
  ['在 + tempat + 工作 = bekerja di tempat itu. Dua kota muncul dalam satu kalimat: ikuti kata 工作 dan 家 sebagai penentu.', 'Soal dengan dua kota: catat dulu pasangan “kota-fungsi” (Beijing = kerja, Shanghai = rumah), baru jawab.'])
q('过年 的 时候 ， 小李 怎么 回 家 ？', ['坐 飞机', '开车', '坐 火车', '坐 出租车'], 2, 'tersurat: kendaraan',
  [bad('坐 飞机', 'naik pesawat', 'pesawat tidak disebut; ia naik kereta.', '我 坐 飞机 去 北京 。', 'Aku naik pesawat ke Beijing.'),
   bad('开车', 'menyetir mobil', 'tidak disebut menyetir sendiri.', '爸爸 开车 去 公司 。', 'Ayah menyetir ke perusahaan.'),
   ('Benar. “我坐火车回家” (aku naik kereta pulang).', '我 坐 火车 去 上海 。', 'Aku naik kereta ke Shanghai.'),
   bad('坐 出租车', 'naik taksi', 'taksi tidak disebut.', '我 坐 出租车 去 医院 。', 'Aku naik taksi ke rumah sakit.')],
  'Kalimat kedua: “过年的时候，我坐火车回家” (guò nián de shí hou, wǒ zuò huǒ chē huí jiā).',
  ('我 坐 火车 回 家 。', 'Aku naik kereta pulang.'),
  ['坐 (zuò) + kendaraan = naik: 坐火车, 坐飞机, 坐出租车. Tetapi “mengemudi” memakai 开车. 过年 (guò nián) = merayakan tahun baru (kata baru HSK 2).', 'Soal tersurat: dengarkan kendaraan sesudah 坐. Tiga kendaraan dibaca pada pilihan, hanya satu yang ada di cerita.'])
q('小李 的 哥哥 过年 在 哪儿 ？', ['在 家', '在 公司', '在 学校', '在 医院'], 3, 'tersurat: tempat kakak',
  [bad('在 家', 'di rumah', 'kakak tidak bisa pulang (不能回家).', '我 在 家 休息 。', 'Aku istirahat di rumah.'),
   bad('在 公司', 'di perusahaan', 'kakak seorang dokter; tempat kerjanya rumah sakit, bukan perusahaan.', '妈妈 在 公司 工作 。', 'Ibu bekerja di perusahaan.'),
   bad('在 学校', 'di sekolah', 'sekolah tidak disebut.', '他 在 学校 上班 。', 'Dia bekerja di sekolah.'),
   ('Benar. “过年他要在医院工作” (saat tahun baru dia harus bekerja di rumah sakit).', '他 在 医院 工作 。', 'Dia bekerja di rumah sakit.')],
  'Kalimat keempat: “我哥哥是医生，过年他要在医院工作，不能回家” (wǒ gē ge shì yī shēng, guò nián tā yào zài yī yuàn gōng zuò, bù néng huí jiā).',
  ('医生 在 医院 工作 。', 'Dokter bekerja di rumah sakit.'),
  ['医生 (yī shēng) = dokter; 医院 (yī yuàn) = rumah sakit. Dua kata ini mirip bunyinya: 生 shēng (hidup) dan 院 yuàn (halaman, gedung).', '不能 (bù néng) = tidak bisa (karena keadaan). 要 + kata kerja = harus / akan: 要工作 = harus bekerja.'])
q('哥哥 不 在 家 ， 大家 觉得 怎么样 ？', ['大家 有点儿 不 高兴 ， 很 想 哥哥', '大家 很 高兴 ， 不 想 哥哥', '大家 不 知道 哥哥 在 哪儿', '大家 不 喜欢 吃 饺子'], 0, 'tersirat: perasaan dari menelepon dan “明年再一起”',
  [('Benar (tersirat). Mereka menelepon kakak dan ayah berkata “明年哥哥回家，我们再一起过年” (tahun depan kakak pulang, kita bersama lagi): mereka merindukan kakak dan sedikit sedih. Tidak ada kalimat “kami sedih”; kamu menyimpulkannya.', '我 有点儿 不 高兴 ， 我 想 家人 。', 'Aku agak sedih, aku merindukan keluarga.'),
   bad('大家 很 高兴 ， 不 想 哥哥', 'semua senang, tidak merindukan kakak', 'kalau tidak merindukan, mereka tidak akan menelepon dan menunggu tahun depan.', '大家 都 很 高兴 。', 'Semuanya senang.'),
   bad('大家 不 知道 哥哥 在 哪儿', 'semua tidak tahu kakak di mana', 'mereka tahu kakak bekerja di rumah sakit.', '我 不 知道 他 在 哪儿 。', 'Aku tidak tahu dia di mana.'),
   bad('大家 不 喜欢 吃 饺子', 'semua tidak suka makan pangsit', 'mereka makan pangsit bersama; tidak ada tanda tidak suka.', '我们 喜欢 吃 饺子 。', 'Kami suka makan pangsit.')],
  'Mereka menelepon kakak dan ayah berharap “明年…再一起过年”: mereka merindukan kakak dan agak sedih.',
  ('明年 我们 再 一起 过年 。', 'Tahun depan kita merayakan tahun baru bersama lagi.'),
  ['想 (xiǎng) di sini = merindukan / memikirkan: 想哥哥. 再 (zài) = lagi (di masa depan); 一起 (yì qǐ) = bersama (kata baru HSK 2).', 'Soal tersirat perasaan: lihat apa yang dilakukan keluarga (menelepon) dan apa harapannya (tahun depan lagi), lalu simpulkan.'])
q('小李 明天 会 做 什么 ？', ['在 家 休息', '坐 火车 去 北京', '去 医院 找 哥哥', '去 商店 买 菜'], 1, 'tersirat: “明天还要坐火车”',
  [bad('在 家 休息', 'istirahat di rumah', 'ibu menyuruhnya tidur lebih awal karena besok masih harus naik kereta.', '我 明天 在 家 休息 。', 'Besok aku istirahat di rumah.'),
   ('Benar (tersirat). Ibu: “你明天还要坐火车” (besok kamu masih harus naik kereta). Rumahnya di Shanghai, kerjanya di Beijing: besok ia naik kereta kembali ke Beijing. Kamu menyimpulkannya.', '我 明天 要 去 北京 。', 'Besok aku harus pergi ke Beijing.'),
   bad('去 医院 找 哥哥', 'pergi ke rumah sakit menemui kakak', 'tidak ada rencana ke rumah sakit; kakak sibuk bekerja.', '我 去 医院 看 医生 。', 'Aku pergi ke rumah sakit menemui dokter.'),
   bad('去 商店 买 菜', 'pergi ke toko membeli lauk', 'lauk sudah dimasak orang tuanya; tidak ada rencana belanja.', '妈妈 去 商店 买 菜 。', 'Ibu pergi ke toko membeli lauk.')],
  'Ibu: “你明天还要坐火车，早一点儿睡觉吧”: besok ia naik kereta kembali ke Beijing untuk bekerja.',
  ('我 明天 还 要 工作 。', 'Besok aku masih harus bekerja.'),
  ['还 (hái) + 要 = masih harus. 吧 (ba) di akhir = ajakan / saran lembut: 早一点儿睡觉吧 = tidurlah lebih awal.', 'Soal tersirat rencana: pikirkan tempat rumah dan tempat kerja (Shanghai dan Beijing) lalu tebak arah perjalanan.'])

# ===== Dialog 1: Telepon ucapan selamat
q('小王 什么 时候 去 小红 家 ？', ['今天 晚上', '明天', '星期六', '星期天'], 2, 'tersurat: waktu kunjungan',
  [bad('今天 晚上', 'malam ini', 'malam ini ia harus bekerja (今天要工作).', '今天 晚上 我 在 家 。', 'Malam ini aku di rumah.'),
   bad('明天', 'besok', 'besok tidak disebut.', '明天 我 去 学校 。', 'Besok aku pergi ke sekolah.'),
   ('Benar. “星期六我去” (hari Sabtu aku datang).', '星期六 我 去 公司 。', 'Hari Sabtu aku pergi ke perusahaan.'),
   bad('星期天', 'hari Minggu', 'bukan Minggu; yang disebut Sabtu.', '星期天 我 休息 。', 'Hari Minggu aku libur.')],
  'Baris terakhir: “对不起，我今天要工作。星期六我去，可以吗？” (duì bu qǐ, wǒ jīn tiān yào gōng zuò. xīng qī liù wǒ qù, kě yǐ ma?).',
  ('我 星期六 去 你 家 。', 'Hari Sabtu aku pergi ke rumahmu.'),
  ['对不起 (duì bu qǐ) = maaf; 要工作 = harus bekerja. “可以吗？” (kě yǐ ma) di akhir kalimat meminta persetujuan: boleh tidak?', '星期六 (liù, enam) dan 星期天 (tiān) di akhir bunyinya berbeda; dengarkan suku kata terakhir.'])

# ===== Dialog 2: Tanggal ulang tahun
q('大卫 的 生日 是 哪 一 天 ？', ['十 月 二 十 四 号', '十 二 月 二 十 号', '十 二 月 二 十 四 号', '二 月 十 四 号'], 2, 'tersurat: tanggal ulang tahun',
  [bad('十 月 二 十 四 号', 'tanggal 24 Oktober', 'bulannya Desember (十二月), bukan Oktober (十月).', '十 月 二 十 四 号 我 去 北京 。', 'Tanggal 24 Oktober aku pergi ke Beijing.'),
   bad('十 二 月 二 十 号', 'tanggal 20 Desember', 'tanggalnya 二十四 (dua puluh empat), bukan 二十 (dua puluh).', '十 二 月 二 十 号 是 星期天 。', 'Tanggal 20 Desember adalah hari Minggu.'),
   ('Benar. “十二月二十四号，明天！” (tanggal 24 Desember, besok!).', '我 的 生日 是 十 二 月 二 十 四 号 。', 'Ulang tahunku tanggal 24 Desember.'),
   bad('二 月 十 四 号', 'tanggal 14 Februari', 'bulan dan tanggalnya berbeda; yang disebut 12/24.', '二 月 十 四 号 是 星期六 。', 'Tanggal 14 Februari adalah hari Sabtu.')],
  'Jawaban David: “十二月二十四号，明天！” (shí èr yuè èr shí sì hào, míng tiān!).',
  ('我 的 生日 是 三 月 八 号 。', 'Ulang tahunku tanggal 8 Maret.'),
  ['Urutan tanggal: 月 (bulan) dulu, baru 号 (tanggal): 十二月二十四号. 几月几号 = bulan berapa tanggal berapa.', 'Angka 十二 = 12, 二十 = 20, 二十四 = 24; dengarkan letak 十 (di depan atau di tengah angka).'])

# ===== Dialog 3: Memilih baju
q('小红 晚上 会 穿 哪 件 衣服 ？', ['她 现在 穿 的 这 件', '新 的 那 件', '一 件 大 的', '哥哥 的 衣服'], 1, 'tersirat: keputusan “我穿新的吧”',
  [bad('她 现在 穿 的 这 件', 'baju yang sekarang ia pakai', 'Xiao Wang bilang baju ini agak kecil, jadi ia tidak memakainya.', '这 件 衣服 有点儿 小 。', 'Baju ini agak kecil.'),
   ('Benar (tersirat). Xiao Wang menyarankan yang baru; Xiao Hong menjawab “那我穿新的吧” (kalau begitu aku pakai yang baru). Kamu menyimpulkan dari saran dan persetujuannya.', '我 想 穿 新 的 。', 'Aku ingin memakai yang baru.'),
   bad('一 件 大 的', 'sebuah baju yang besar', 'tidak ada baju besar; yang dibicarakan baju kecil dan baju baru.', '这 件 衣服 太 大 了 。', 'Baju ini terlalu besar.'),
   bad('哥哥 的 衣服', 'baju kakak', 'kakak tidak disebut dalam dialog.', '这 是 哥哥 的 衣服 。', 'Ini baju kakak.')],
  'Xiao Hong: “那我穿新的吧”: ia memilih baju yang baru, yang disarankan Xiao Wang.',
  ('这 件 衣服 很 好看 。', 'Baju ini bagus sekali.'),
  ['新的 (xīn de) = yang baru: 的 menggantikan kata benda yang sudah jelas (新的 = 新的衣服). 有点儿 + sifat = agak (kurang enak): 有点儿小.', 'Soal tersirat pilihan: ikuti urutan percakapan: saran → persetujuan (“好”, “那我…吧”). Pilihan akhir ada di kalimat persetujuan.'])

# ===== Dialog 4: Minta maaf
q('小红 觉得 小明 没 来 怎么样 ？', ['她 不 高兴 ， 不 想 和 小明 说话', '她 觉得 没关系 ， 请 小明 多 休息', '她 想 去 医院 看 小明', '她 想 小明 星期六 再 来'], 1, 'tersirat: sikap dari “没关系” dan nasihatnya',
  [bad('她 不 高兴 ， 不 想 和 小明 说话', 'ia tidak senang dan tidak mau bicara dengan Xiao Ming', 'ia berkata “没关系” dan masih memberi nasihat.', '我 不 想 说话 。', 'Aku tidak ingin bicara.'),
   ('Benar (tersirat). Ia berkata “没关系” (tidak apa-apa) lalu menasihati “多休息，多喝水吧”: ia tidak marah dan peduli pada Xiao Ming. Kamu menyimpulkan sikapnya.', '没关系 ， 你 多 休息 。', 'Tidak apa-apa, banyaklah istirahat.'),
   bad('她 想 去 医院 看 小明', 'ia ingin ke rumah sakit menjenguk Xiao Ming', 'Xiao Ming tidur di rumah, bukan di rumah sakit; tidak ada rencana menjenguk.', '我 去 医院 看 朋友 。', 'Aku pergi ke rumah sakit menemui teman.'),
   bad('她 想 小明 星期六 再 来', 'ia ingin Xiao Ming datang lagi hari Sabtu', 'hari Sabtu adalah janji Xiao Wang di dialog 1, bukan dialog ini.', '星期六 我 再 来 。', 'Hari Sabtu aku datang lagi.')],
  'Xiao Hong: “没关系” dan “多休息，多喝水吧”: ia tidak marah dan peduli pada Xiao Ming yang sakit.',
  ('你 生病 了 ， 多 喝 水 吧 。', 'Kamu sakit, banyaklah minum air.'),
  ['没关系 (méi guān xi) = tidak apa-apa; 生病 (shēng bìng) = sakit; 多 + kata kerja = banyak-banyaklah melakukan: 多休息, 多喝水.', 'Soal tersirat sikap: dengarkan nada kalimat balasan (memaafkan atau marah) dan saran yang diberikan.'])

# ===== Dialog 5: Ajakan makan saat tahun baru
q('过年 的 时候 ， 小李 会 在 哪儿 吃 饭 ？', ['在 家', '在 小王 家', '在 饭店', '在 公司'], 1, 'tersirat: ia menerima ajakan',
  [bad('在 家', 'di rumahnya', 'ia tidak pulang (不回).', '我 在 家 吃 饭 。', 'Aku makan di rumah.'),
   ('Benar (tersirat). Xiao Wang mengajak “你来我家吧” dan Xiao Li menjawab “太好了，谢谢！” (bagus sekali, terima kasih!): ia menerima ajakan dan makan di rumah Xiao Wang. Kamu menyimpulkan dari jawabannya.', '我 去 他 家 吃 饭 。', 'Aku pergi ke rumahnya makan.'),
   bad('在 饭店', 'di restoran', 'restoran tidak disebut; yang dijanjikan masakan ibu Xiao Wang.', '我们 去 饭店 吃 饭 吧 。', 'Ayo kita makan di restoran.'),
   bad('在 公司', 'di perusahaan', 'ia memang harus bekerja, tetapi pertanyaannya tentang tempat makan; ajakan Xiao Wang diterimanya.', '我 在 公司 工作 。', 'Aku bekerja di perusahaan.')],
  'Xiao Wang mengajak “你来我家吧” dan Xiao Li menjawab “太好了，谢谢！”: ia akan makan di rumah Xiao Wang.',
  ('请 来 我 家 吃 饭 吧 。', 'Silakan datang ke rumahku makan.'),
  ['吧 (ba) di akhir kalimat ajakan = “ya / saja”: 你来我家吧. 太好了 (tài hǎo le) = bagus sekali, tanda setuju.', 'Soal tersirat: cari ajakan dan reaksi. Reaksi positif (太好了, 谢谢) = menerima, tanpa kalimat “aku akan datang”.'])

assert len(Q) == 20, len(Q)
GROUPS = [('s1', Q[0:5]), ('s2', Q[5:10]), ('s3', Q[10:15])] + [('d%d' % (i + 1), [Q[15 + i]]) for i in range(5)]
