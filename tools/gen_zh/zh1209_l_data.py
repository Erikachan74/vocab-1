"""Data Listening-17 (Mandarin HSK 1, Rabu 9 Des 2026): tema Cuaca dan Pakaian. 3 cerita x 5 soal + 5 dialog singkat x 1 soal = 20 soal."""
from zh1209_l_lex import *

# ---------- CERITA ----------  (id, judul, kode penutur, deskripsi, [(kalimat dsl, terjemahan)])
STORIES = [
 ('s1', 'Hujan di hari Minggu', 'l', 'Rencana belanja pakaian bersama teman batal karena hujan.', [
  ('今天 是 星期天 ， 天气 不 好 。', 'Hari ini hari Minggu, cuaca tidak bagus.'),
  ('外边 下雨 了 ， 雨 很 大 。', 'Di luar turun hujan, hujannya deras.'),
  ('我 想 和 朋友 去 商店 买 衣服 。', 'Aku mau pergi ke toko bersama temanku untuk membeli pakaian.'),
  ('朋友 给 我 打电话 ： “ 今天 下雨 ， 我们 明天 去 吧 。 ”', 'Temanku menelepon aku: “Hari ini hujan, kita pergi besok saja.”'),
  ('我 问 ： “ 明天 天气 怎么样 ？ ”', 'Aku bertanya: “Besok cuacanya bagaimana?”'),
  ('朋友 说 ： “ 明天 不 冷 也 不|bú 热 ， 很 好 。 ”', 'Temanku menjawab: “Besok tidak dingin dan tidak panas, sangat baik.”'),
  ('我 很 高兴 。 今天 我 在 家 看 电影 。', 'Aku sangat senang. Hari ini aku menonton film di rumah.'),
 ]),
 ('s2', 'Membeli baju baru', 'm', 'Xiao Hong berbelanja baju baru di hari yang dingin dan menawar harga.', [
  ('我 叫 小红 ， 今天 天气 很 冷 。', 'Aku bernama Xiao Hong, hari ini cuaca sangat dingin.'),
  ('我 想 买 一|yí 件 新 衣服 。', 'Aku mau membeli sebuah baju baru.'),
  ('我 去 商店 ， 看见 一|yí 件 很 好看 的 衣服 。', 'Aku pergi ke toko dan melihat sebuah baju yang sangat bagus.'),
  ('这 件 衣服 太 大 了 ， 我 要 小 一点儿 的 。', 'Baju ini terlalu besar, aku mau yang lebih kecil sedikit.'),
  ('商店 的 人 说 ： “ 这 件 小 ， 很 漂亮 ， 一|yì 百 块 。 ”', 'Orang di toko berkata: “Yang ini kecil, sangat cantik, seratus yuan.”'),
  ('我 觉得 有点儿 贵 ， 我 说 ： “ 便宜 一点儿 ， 好 吗 ？ ”', 'Aku merasa agak mahal, aku berkata: “Murahkan sedikit, boleh?”'),
  ('他 说 ： “ 好 ， 八十 块 。 ”', 'Dia berkata: “Baik, delapan puluh yuan.”'),
  ('我 买 了 ， 我 穿 新 衣服 回 家 ， 不 冷 了 。', 'Aku membelinya, aku pulang memakai baju baru, dan tidak kedinginan lagi.'),
 ]),
 ('s3', 'Telepon untuk putriku', 'l', 'Pak Wang menelepon putrinya yang belajar di Tiongkok dan membandingkan cuaca di sana dengan di rumah.', [
  ('我 是 王先生 ， 我 女儿 在 中国 学习 汉语 。', 'Aku Pak Wang, putriku belajar bahasa Mandarin di Tiongkok.'),
  ('今天 我 给 她 打电话 ： “ 你 好 吗 ？ 那儿 天气 怎么样 ？ ”', 'Hari ini aku meneleponnya: “Apa kabar? Cuaca di sana bagaimana?”'),
  ('女儿 说 ： “ 爸爸 ， 这儿 下 雪 了 ， 很 冷 ， 我 穿 了 三 件 衣服 。 ”', 'Putriku berkata: “Ayah, di sini turun salju, sangat dingin, aku memakai tiga baju.”'),
  ('我 说 ： “ 多 穿 一点儿 ， 不要 生病 。 ”', 'Aku berkata: “Pakailah lebih banyak, jangan sampai sakit.”'),
  ('女儿 问 ： “ 爸爸 ， 家 里 天气 怎么样 ？ ”', 'Putriku bertanya: “Ayah, cuaca di rumah bagaimana?”'),
  ('我 说 ： “ 这儿 太 热 了 ， 我 喝 了 很 多 水 。 ”', 'Aku menjawab: “Di sini terlalu panas, aku minum banyak air.”'),
  ('女儿 说 ： “ 我 想 吃 家 里 的 饭 。 ”', 'Putriku berkata: “Aku ingin makan masakan rumah.”'),
  ('我 说 ： “ 好 ， 你 回 家 ， 我 做 饭 。 ”', 'Aku berkata: “Baik, pulanglah, aku yang memasak.”'),
 ]),
]

# ---------- DIALOG ----------  m = wanita (sid 3), l = pria (sid 60)
DIALOGS = [
 ('d1', 'Pesan ibu di pagi hari', 'Di rumah, ibu bertanya kepada anaknya sebelum berangkat.', [
  ('m', '妈妈', '小明 ， 外边 天气 怎么样 ？', 'Xiao Ming, cuaca di luar bagaimana?'),
  ('l', '小明', '有点儿 冷 ， 还 下雨 了 。', 'Agak dingin, dan juga turun hujan.'),
  ('m', '妈妈', '你 多 穿 一|yí 件 衣服 吧 。', 'Pakailah satu baju lagi.'),
 ]),
 ('d2', 'Memuji baju baru', 'Dua teman bertemu di rumah.', [
  ('m', '小红', '小明 ， 你 看 ， 这 是 我 的 新 衣服 ， 好看 吗 ？', 'Xiao Ming, lihat, ini bajuku yang baru, bagus tidak?'),
  ('l', '小明', '很 漂亮 ！ 是 谁 给 你 买 的 ？', 'Cantik sekali! Siapa yang membelikannya untukmu?'),
  ('m', '小红', '是 妈妈 给 我 买 的 。', 'Ibuku yang membelikannya untukku.'),
 ]),
 ('d3', 'Minuman dingin', 'Dua teman di rumah pada siang hari.', [
  ('m', '小红', '小明 ， 你 想 穿 这 件 衣服 吗 ？', 'Xiao Ming, kamu mau memakai baju ini?'),
  ('l', '小明', '不 想 ， 我 想 喝 一 杯 冷 水 。', 'Tidak, aku mau minum segelas air dingin.'),
  ('m', '小红', '好 ， 我 也 想 喝 一 杯 。', 'Baik, aku juga mau minum segelas.'),
 ]),
 ('d4', 'Telepon ke teman', 'Seorang teman menelepon temannya yang tidak masuk sekolah.', [
  ('m', '小红', '喂 ， 小王 ， 你 在 学校 吗 ？', 'Halo, Xiao Wang, kamu ada di sekolah?'),
  ('l', '小王', '不 在 ， 我 在 家 喝 水 休息 。', 'Tidak, aku di rumah minum air dan beristirahat.'),
  ('m', '小红', '外边 很 冷 ， 你 多 穿 衣服 。', 'Di luar sangat dingin, banyak-banyaklah memakai pakaian.'),
 ]),
 ('d5', 'Rencana besok', 'Dua teman membuat rencana untuk besok.', [
  ('l', '大卫', '明天 天气 很 好 ， 我们 去 玩 吧 ？', 'Besok cuacanya sangat baik, kita pergi bermain yuk?'),
  ('m', '小红', '好 ！ 我们 去 哪儿 玩 ？', 'Boleh! Kita pergi bermain ke mana?'),
  ('l', '大卫', '去 朋友 家 玩 吧 。', 'Ke rumah teman saja.'),
 ]),
]

# ---------- SOAL ----------
Q = []


def q(qd, opts, ans, kind, why, right, ex2, tips):
    Q.append(dict(q=qd, opts=opts, ans=ans, kind=kind, why=why, right=right, ex2=ex2, tips=tips))


# ===== Cerita 1: hujan di hari Minggu
q('今天 天气 怎么样 ？', ['下雨', '很 热', '下 雪', '很 好'], 0, 'tersurat: cuaca hari ini',
  [('Benar. Ia berkata “外边下雨了，雨很大” (di luar turun hujan, hujannya deras).', '今天 下雨 了 。', 'Hari ini turun hujan.'),
   ('很热 (hěn rè) = sangat panas. Tidak disebut; cerita hanya memakai 热 untuk cuaca besok (“不冷也不热”).', '今天 很 热 。', 'Hari ini sangat panas.'),
   ('下雪 (xià xuě) = turun salju. Yang turun hanya hujan (下雨).', '外边 下 雪 了 。', 'Di luar turun salju.'),
   ('很好 (hěn hǎo) = sangat baik. Itu cuaca BESOK; cuaca hari ini 不好 (tidak bagus).', '明天 天气 很 好 。', 'Besok cuacanya sangat baik.')],
  'Kalimat pertama berkata “天气不好” dan kalimat kedua “外边下雨了” (Wài bian xià yǔ le). Jawaban benar: A.',
  ('外边 下雨 了 。', 'Di luar turun hujan.'),
  ['Pertanyaan “hari ini” → cari kalimat awal cerita; jangan terkecoh cuaca besok.', '下雨 = turun hujan; 雨很大 = hujannya deras.'])
q('今天 他 在 家 做 什么 ？', ['看 电影', '看 书', '买 衣服', '吃 饭'], 0, 'tersurat: kegiatan di rumah',
  [('Benar. Kalimat terakhir: “今天我在家看电影” (hari ini aku menonton film di rumah).', '我 在 家 看 电影 。', 'Aku menonton film di rumah.'),
   ('看书 (kàn shū) = membaca buku. Tidak disebut dalam cerita.', '我 喜欢 看 书 。', 'Aku suka membaca buku.'),
   ('买衣服 (mǎi yī fu) = membeli pakaian. Itu rencana semula yang ditunda ke besok, bukan yang ia lakukan di rumah.', '我 想 买 衣服 。', 'Aku mau membeli pakaian.'),
   ('吃饭 (chī fàn) = makan. Tidak disebut dalam cerita.', '我们 在 家 吃 饭 。', 'Kami makan di rumah.')],
  'Ia berkata “今天我在家看电影” (Jīn tiān wǒ zài jiā kàn diàn yǐng). Jawaban benar: A.',
  ('我 在 家 看 电影 。', 'Aku menonton film di rumah.'),
  ['Bedakan rencana semula (买衣服) dengan kegiatan yang benar-benar dilakukan (看电影).', '在 + tempat + kata kerja = melakukan sesuatu di tempat itu.'])
q('明天 天气 怎么样 ？', ['不 冷 也 不|bú 热', '很 冷', '下雨', '太 热 了'], 0, 'tersurat: cuaca besok',
  [('Benar. Teman berkata “明天不冷也不热，很好” (besok tidak dingin dan tidak panas, sangat baik).', '今天 不 冷 也 不|bú 热 。', 'Hari ini tidak dingin dan tidak panas.'),
   ('很冷 (hěn lěng) = sangat dingin. Salah: besok justru “不冷” (tidak dingin).', '外边 很 冷 。', 'Di luar sangat dingin.'),
   ('下雨 (xià yǔ) = turun hujan. Itu cuaca HARI INI, bukan besok.', '今天 下雨 了 。', 'Hari ini turun hujan.'),
   ('太热了 (tài rè le) = terlalu panas. Salah: besok “不热” (tidak panas).', '今天 太 热 了 。', 'Hari ini terlalu panas.')],
  'Teman berkata “明天不冷也不热，很好” (Míng tiān bù lěng yě bú rè, hěn hǎo). Jawaban benar: A.',
  ('明天 不 冷 也 不|bú 热 。', 'Besok tidak dingin dan tidak panas.'),
  ['不 A 也 不 B = tidak A dan tidak B. Perhatikan dua kata 不 dengan kata sifat berbeda.', '不 menjadi bú sebelum nada 4: 不热 bú rè; sebelum nada 3 tetap bù: 不冷 bù lěng.'])
q('他们 今天 去 商店 了 吗 ？', ['去 了', '没 去', '去 了 学校', '去 了 医院'], 1, 'tersirat: rencana ditunda',
  [('去了 (qù le) = sudah pergi. Salah: karena hujan, mereka menunda pergi ke besok.', '我 去 了 商店 。', 'Aku sudah pergi ke toko.'),
   ('Benar (tersirat). Teman mengusulkan “今天下雨，我们明天去吧” dan penutur bertanya cuaca besok lalu menonton film di rumah. Tidak ada kalimat “kami tidak pergi”; kamu menyimpulkannya.', '今天 我 没 去 商店 。', 'Hari ini aku tidak pergi ke toko.'),
   ('去了学校 (qù le xué xiào) = sudah pergi ke sekolah. Sekolah tidak disebut; hari Minggu ia di rumah.', '我 去 了 学校 。', 'Aku sudah pergi ke sekolah.'),
   ('去了医院 (qù le yī yuàn) = sudah pergi ke rumah sakit. Tidak disebut dalam cerita.', '妈妈 去 了 医院 。', 'Ibu sudah pergi ke rumah sakit.')],
  'Teman berkata “今天下雨，我们明天去吧” (Jīn tiān xià yǔ, wǒ men míng tiān qù ba) dan penutur menonton film di rumah. Artinya hari ini mereka tidak pergi. Jawaban benar: B.',
  ('今天 下雨 ， 我 没 去 。', 'Hari ini hujan, aku tidak pergi.'),
  ['Soal tersirat: “besok saja” berarti hari ini tidak jadi.', '没 + kata kerja = tidak/belum melakukan; 了 = sudah.'])
q('明天 他们 想 做 什么 ？', ['去 商店 买 衣服', '在 家 看 电影', '去 医院', '去 学校'], 0, 'tersirat: rencana dipindah ke besok',
  [('Benar (tersirat). Rencana semula adalah “去商店买衣服”; teman berkata “我们明天去吧”, jadi rencana itu dipindah ke besok. Cerita tidak mengulang kalimat “besok beli baju”.', '明天 我们 去 商店 买 衣服 。', 'Besok kita pergi ke toko membeli pakaian.'),
   ('在家看电影 (zài jiā kàn diàn yǐng) = menonton film di rumah. Itu kegiatan HARI INI.', '今天 我 在 家 看 电影 。', 'Hari ini aku menonton film di rumah.'),
   ('去医院 (qù yī yuàn) = pergi ke rumah sakit. Tidak disebut dalam cerita.', '我 想 去 医院 。', 'Aku mau pergi ke rumah sakit.'),
   ('去学校 (qù xué xiào) = pergi ke sekolah. Tidak disebut dalam cerita.', '他 想 去 学校 。', 'Dia mau pergi ke sekolah.')],
  'Rencana “去商店买衣服” (qù shāng diàn mǎi yī fu) ditunda: “我们明天去吧”. Jawaban benar: A.',
  ('我们 明天 去 商店 。', 'Kita pergi ke toko besok.'),
  ['Soal tersirat: gabungkan rencana awal dengan usulan “明天去吧”.', '…吧 mengusulkan atau mengajak: 我们明天去吧 = kita pergi besok saja ya.'])

# ===== Cerita 2: membeli baju baru
q('今天 天气 怎么样 ？', ['很 冷', '很 热', '下雨', '下 雪'], 0, 'tersurat: cuaca hari ini',
  [('Benar. Xiao Hong berkata “今天天气很冷” (hari ini cuaca sangat dingin).', '今天 很 冷 。', 'Hari ini sangat dingin.'),
   ('很热 (hěn rè) = sangat panas. Berlawanan dengan cerita; di akhir ia pulang memakai baju baru dan “不冷了”.', '今天 很 热 。', 'Hari ini sangat panas.'),
   ('下雨 (xià yǔ) = turun hujan. Tidak disebut dalam cerita ini.', '今天 下雨 了 。', 'Hari ini turun hujan.'),
   ('下雪 (xià xuě) = turun salju. Tidak disebut dalam cerita ini.', '外边 下 雪 了 。', 'Di luar turun salju.')],
  'Kalimat pertama: “我叫小红，今天天气很冷” (Wǒ jiào Xiǎo hóng, jīn tiān tiān qì hěn lěng). Jawaban benar: A.',
  ('今天 天气 很 冷 。', 'Hari ini cuacanya sangat dingin.'),
  ['Cuaca biasanya disebut di awal cerita sebagai latar.', '天气 很 + sifat: 天气很冷, 天气很好.'])
q('第 一 件 衣服 怎么样 ？', ['太 大 了', '太 小 了', '太 贵 了', '太 新 了'], 0, 'tersurat: kekurangan baju pertama',
  [('Benar. Xiao Hong berkata “这件衣服太大了” (baju ini terlalu besar).', '这 件 衣服 太 大 了 。', 'Baju ini terlalu besar.'),
   ('太小了 (tài xiǎo le) = terlalu kecil. Salah: justru ia mencari yang LEBIH KECIL (要小一点儿的).', '这 件 衣服 太 小 了 。', 'Baju ini terlalu kecil.'),
   ('太贵了 (tài guì le) = terlalu mahal. Yang ia anggap agak mahal (有点儿贵) adalah baju kedua yang lebih kecil, dan itu pun hanya “agak”.', '这 件 太 贵 了 。', 'Yang ini terlalu mahal.'),
   ('太新了 (tài xīn le) tidak lazim; baju baru tidak dikeluhkan “terlalu baru”.', '这 是 我 的 新 衣服 。', 'Ini bajuku yang baru.')],
  'Xiao Hong berkata “这件衣服太大了，我要小一点儿的” (Zhè jiàn yī fu tài dà le, wǒ yào xiǎo yì diǎnr de). Jawaban benar: A.',
  ('这 件 衣服 太 大 了 。', 'Baju ini terlalu besar.'),
  ['太 + sifat + 了 = terlalu …: 太大了, 太贵了, 太热了.', '小 一点儿 = lebih kecil sedikit (一点儿 sesudah sifat).'])
q('小红 买 衣服 多少 钱 ？', ['一|yì 百 块', '八十 块', '十 八 块', '八 百 块'], 1, 'tersurat: harga akhir',
  [('一百块 (yì bǎi kuài) = 100 yuan. Itu harga awal sebelum ia menawar; harga akhirnya lebih murah.', '这 件 一|yì 百 块 。', 'Baju ini seratus yuan.'),
   ('Benar. Penjual berkata “好，八十块” (baik, delapan puluh yuan).', '这 件 八十 块 。', 'Baju ini delapan puluh yuan.'),
   ('十八块 (shí bā kuài) = 18 yuan. Tidak disebut; hati-hati: 八十 (80) dan 十八 (18) berbeda.', '我 有 十 八 块 。', 'Aku punya delapan belas yuan.'),
   ('八百块 (bā bǎi kuài) = 800 yuan. Tidak disebut dalam cerita.', '这 件 八 百 块 。', 'Baju ini delapan ratus yuan.')],
  'Penjual berkata “好，八十块” (Hǎo, bā shí kuài). Jawaban benar: B.',
  ('我 买 了 ， 八十 块 。', 'Aku membelinya, delapan puluh yuan.'),
  ['Dengarkan urutan angkanya: 八十 = 8×10 = 80; 十八 = 10+8 = 18.', 'Harga bisa berubah dalam cerita (100 → 80); soal menanyakan harga akhir.'])
q('小红 买 了 第 一 件 衣服 吗 ？', ['买 了', '没 买', '买 了 两 件', '不 知道'], 1, 'tersirat: baju pertama tidak dibeli',
  [('买了 (mǎi le) = sudah membeli. Salah: baju pertama terlalu besar, ia minta yang lebih kecil.', '我 买 了 衣服 。', 'Aku sudah membeli pakaian.'),
   ('Benar (tersirat). Ia berkata “这件衣服太大了，我要小一点儿的”, lalu membeli baju yang kecil. Tidak ada kalimat “aku tidak membeli yang pertama”; kamu menyimpulkannya.', '我 没 买 这 件 。', 'Aku tidak membeli yang ini.'),
   ('买了两件 (mǎi le liǎng jiàn) = membeli dua baju. Ia hanya membeli satu, yang kecil.', '我 买 了 两 件 衣服 。', 'Aku membeli dua baju.'),
   ('不知道 (bù zhī dào) = tidak tahu. Bisa disimpulkan dari “太大了” dan permintaan baju lain, jadi jawabannya pasti.', '我 不 知道 。', 'Aku tidak tahu.')],
  'Xiao Hong berkata “太大了，我要小一点儿的” lalu membeli baju yang kecil. Artinya baju pertama tidak ia beli. Jawaban benar: B.',
  ('这 件 太 大 ， 我 没 买 。', 'Yang ini terlalu besar, aku tidak membelinya.'),
  ['Soal tersirat: “太 + sifat + 了” + minta yang lain = tidak jadi membeli yang pertama.', '没 + kata kerja = tidak melakukan.'])
q('衣服 便宜 了 吗 ？', ['便宜 了', '没 便宜', '贵 了 一点儿', '不 知道'], 0, 'tersirat: harga turun',
  [('Benar (tersirat). Harga awal “一百块”; setelah ia minta “便宜一点儿”, penjual berkata “好，八十块”. 80 lebih kecil dari 100, jadi harga turun.', '这 件 衣服 很 便宜 。', 'Baju ini sangat murah.'),
   ('没便宜 (méi pián yi) = tidak jadi murah. Salah: harga turun dari 100 ke 80.', '这 件 衣服 没 便宜 。', 'Baju ini tidak jadi murah.'),
   ('贵了一点儿 (guì le yì diǎnr) = jadi sedikit lebih mahal. Arahnya terbalik.', '这 件 衣服 贵 了 一点儿 。', 'Baju ini jadi sedikit lebih mahal.'),
   ('不知道 (bù zhī dào) = tidak tahu. Bisa dihitung: 100 → 80, jadi jawabannya pasti.', '我 不 知道 。', 'Aku tidak tahu.')],
  'Harga awal 一百块 (yì bǎi kuài), harga akhir 八十块 (bā shí kuài). Jawaban benar: A.',
  ('一|yì 百 块 ， 八十 块 ， 便宜 了 。', 'Seratus yuan jadi delapan puluh yuan, jadi lebih murah.'),
  ['Soal tersirat: bandingkan angka sebelum dan sesudah menawar.', 'Menawar: 便宜 一点儿 ， 好 吗 ？ (murahkan sedikit, boleh?).'])

# ===== Cerita 3: telepon untuk putriku
q('王先生 的 女儿 在 学习 什么 ？', ['汉语', '做 饭', '唱 歌', '开 车'], 0, 'tersurat: yang dipelajari putri',
  [('Benar. Kalimat pertama: “我女儿在中国学习汉语” (putriku belajar bahasa Mandarin di Tiongkok).', '我 在 学校 学习 汉语 。', 'Aku belajar bahasa Mandarin di sekolah.'),
   ('做饭 (zuò fàn) = memasak. Yang memasak nanti adalah sang ayah (“我做饭”), bukan yang dipelajari putri.', '爸爸 做 饭 。', 'Ayah memasak.'),
   ('唱歌 (chàng gē) = bernyanyi. Tidak disebut dalam cerita.', '我 喜欢 唱 歌 。', 'Aku suka bernyanyi.'),
   ('开车 (kāi chē) = mengemudi. Tidak disebut dalam cerita.', '爸爸 开 车 去 学校 。', 'Ayah mengemudi ke sekolah.')],
  'Kalimat pertama: “我女儿在中国学习汉语” (Wǒ nǚ ér zài Zhōng guó xué xí hàn yǔ). Jawaban benar: A.',
  ('我 女儿 学习 汉语 。', 'Putriku belajar bahasa Mandarin.'),
  ['学习 + bidang = mempelajari sesuatu: 学习汉语.', 'Hati-hati dengan kegiatan lain yang disebut di cerita (做饭 oleh ayah).'])
q('女儿 那儿 天气 怎么样 ？', ['下 雪 ， 很 冷', '下雨 ， 很 热', '很 热', '不 冷 也 不|bú 热'], 0, 'tersurat: cuaca tempat putri',
  [('Benar. Putri berkata “这儿下雪了，很冷” (di sini turun salju, sangat dingin).', '外边 下 雪 了 ， 很 冷 。', 'Di luar turun salju, sangat dingin.'),
   ('下雨，很热 (xià yǔ, hěn rè) = hujan dan panas. Tidak benar: tempat putri turun SALJU dan dingin.', '今天 下雨 了 ， 很 冷 。', 'Hari ini turun hujan dan dingin.'),
   ('很热 (hěn rè) = sangat panas. Itu cuaca di rumah ayah (“这儿太热了”), bukan tempat putri.', '这儿 太 热 了 。', 'Di sini terlalu panas.'),
   ('不冷也不热 (bù lěng yě bú rè) tidak disebut; putri justru memakai tiga baju karena dingin.', '今天 不 冷 也 不|bú 热 。', 'Hari ini tidak dingin dan tidak panas.')],
  'Putri berkata “这儿下雪了，很冷，我穿了三件衣服” (Zhè r xià xuě le, hěn lěng, wǒ chuān le sān jiàn yī fu). Jawaban benar: A.',
  ('这儿 下 雪 了 ， 很 冷 。', 'Di sini turun salju, sangat dingin.'),
  ['Dua tempat berbeda: 这儿 (tempat penutur) dan 那儿 (tempat lawan bicara). Cek siapa yang sedang bicara.', '很 + sifat = sangat …; 太…了 = terlalu …'])
q('女儿 穿 了 几 件 衣服 ？', ['两 件', '三 件', '四 件', '五 件'], 1, 'tersurat: jumlah baju',
  [('两件 (liǎng jiàn) = dua baju. Salah: ia berkata 三件.', '我 穿 了 两 件 衣服 。', 'Aku memakai dua baju.'),
   ('Benar. Putri berkata “我穿了三件衣服” (aku memakai tiga baju).', '我 穿 了 三 件 衣服 。', 'Aku memakai tiga baju.'),
   ('四件 (sì jiàn) = empat baju. Salah: bukan empat, tetapi tiga.', '他 穿 了 四 件 衣服 。', 'Dia memakai empat baju.'),
   ('五件 (wǔ jiàn) = lima baju. Salah: bukan lima, tetapi tiga.', '他 穿 了 五 件 衣服 。', 'Dia memakai lima baju.')],
  'Putri berkata “我穿了三件衣服” (Wǒ chuān le sān jiàn yī fu). Jawaban benar: B.',
  ('我 穿 了 三 件 衣服 。', 'Aku memakai tiga baju.'),
  ['Dengarkan angkanya: 三 sān (nada 1) dan 四 sì (nada 4) mudah tertukar.', '件 = penggolong pakaian, ditaruh sesudah angka: 三件衣服.'])
q('女儿 现在 在 家 吗 ？', ['在 家', '不 在 家', '在 医院', '在 商店'], 1, 'tersirat: putri tidak di rumah',
  [('在家 (zài jiā) = ada di rumah. Salah: putri bertanya “家里天气怎么样？” dan berkata “我想吃家里的饭”, jadi ia jauh dari rumah.', '我 在 家 。', 'Aku ada di rumah.'),
   ('Benar (tersirat). Putri belajar di Tiongkok, bertanya cuaca di rumah, dan ingin makan masakan rumah; ayah berkata “你回家”. Tidak ada kalimat “aku tidak di rumah”.', '她 不 在 家 。', 'Dia tidak ada di rumah.'),
   ('在医院 (zài yī yuàn) = di rumah sakit. Tidak disebut; ayah hanya berpesan agar ia tidak sakit.', '她 在 医院 。', 'Dia ada di rumah sakit.'),
   ('在商店 (zài shāng diàn) = di toko. Tidak disebut dalam cerita.', '她 在 商店 。', 'Dia ada di toko.')],
  'Putri bertanya “家里天气怎么样？” dan ayah berkata “你回家” (nǐ huí jiā): ia belum di rumah. Jawaban benar: B.',
  ('她 不 在 家 ， 她 在 中国 。', 'Dia tidak di rumah, dia di Tiongkok.'),
  ['Soal tersirat: kata “家里” dan “回家” menunjukkan ia belum di rumah.', '不 在 + tempat = tidak berada di tempat itu.'])
q('女儿 想 做 什么 ？', ['回 家 吃 饭', '去 商店 买 衣服', '在 中国 看 电影', '多 喝 水'], 0, 'tersirat: putri ingin pulang',
  [('Benar (tersirat). Putri berkata “我想吃家里的饭”, ayah menjawab “你回家，我做饭”. Ia merindukan rumah dan ingin pulang makan; ia tidak berkata “aku mau pulang” secara langsung.', '我 想 回 家 吃 饭 。', 'Aku mau pulang makan di rumah.'),
   ('去商店买衣服 (qù shāng diàn mǎi yī fu) = pergi ke toko membeli pakaian. Tidak disebut; ia sudah memakai tiga baju.', '我 想 去 商店 买 衣服 。', 'Aku mau pergi ke toko membeli pakaian.'),
   ('在中国看电影 (zài Zhōng guó kàn diàn yǐng) = menonton film di Tiongkok. Tidak disebut dalam cerita.', '我 在 家 看 电影 。', 'Aku menonton film di rumah.'),
   ('多喝水 (duō hē shuǐ) = banyak minum air. Yang minum banyak air adalah ayah (“我喝了很多水”), bukan putri.', '我 喝 了 很 多 水 。', 'Aku minum banyak air.')],
  'Putri berkata “我想吃家里的饭” (Wǒ xiǎng chī jiā lǐ de fàn) dan ayah menjawab “你回家，我做饭”. Jawaban benar: A.',
  ('我 想 吃 家 里 的 饭 。', 'Aku ingin makan masakan rumah.'),
  ['Soal tersirat: “ingin makan masakan rumah” menandakan rindu rumah.', '想 + kata kerja = ingin melakukan; 回 + 家 = pulang.'])

# ===== Dialog 1-5 (satu soal per dialog)
q('妈妈 说 什么 ？', ['多 穿 一|yí 件 衣服', '多 喝 水', '去 医院', '不 去 学校'], 0, 'tersurat: pesan ibu',
  [('Benar. Ibu berkata “你多穿一件衣服吧” (pakailah satu baju lagi).', '你 多 穿 一|yí 件 衣服 。', 'Pakailah satu baju lagi.'),
   ('多喝水 (duō hē shuǐ) = banyak minum air. Tidak disebut dalam dialog ini.', '你 多 喝 水 吧 。', 'Banyaklah minum air.'),
   ('去医院 (qù yī yuàn) = pergi ke rumah sakit. Tidak disebut.', '我们 去 医院 吧 。', 'Ayo kita pergi ke rumah sakit.'),
   ('不去学校 (bú qù xué xiào) = tidak pergi ke sekolah. Tidak disebut; ibu hanya menyuruh menambah baju.', '我 不|bú 去 学校 。', 'Aku tidak pergi ke sekolah.')],
  'Ibu berkata “你多穿一件衣服吧” (Nǐ duō chuān yí jiàn yī fu ba). Jawaban benar: A.',
  ('你 多 穿 衣服 吧 。', 'Pakailah lebih banyak pakaian.'),
  ['多 + kata kerja = lebih banyak …: 多穿, 多喝.', '…吧 melunakkan perintah menjadi saran.'])
q('谁 给 小红 买 了 新 衣服 ？', ['妈妈', '小明', '老师', '朋友'], 0, 'tersurat: pemberi baju',
  [('Benar. Xiao Hong berkata “是妈妈给我买的” (ibuku yang membelikannya).', '妈妈 给 我 买 了 水 。', 'Ibu membelikan aku air.'),
   ('小明 (Xiǎo míng) adalah lawan bicara yang memuji baju itu, bukan yang membelikan.', '小明 说 ： “ 很 漂亮 ！ ”', 'Xiao Ming berkata: “Cantik sekali!”'),
   ('老师 (lǎo shī) = guru. Tidak disebut dalam dialog.', '老师 给 我 书 。', 'Guru memberiku buku.'),
   ('朋友 (péng you) = teman. Tidak disebut; yang membelikan adalah ibu.', '朋友 给 我 打电话 。', 'Temanku meneleponku.')],
  'Xiao Hong berkata “是妈妈给我买的” (Shì mā ma gěi wǒ mǎi de). Jawaban benar: A.',
  ('是 妈妈 给 我 买 的 。', 'Ibulah yang membelikannya untukku.'),
  ['谁 = siapa; jawabannya orang yang disebut sebelum 给.', '是…的 menekankan pelaku/keterangan: 是妈妈给我买的.'])
q('今天 天气 怎么样 ？', ['很 热', '很 冷', '下雨', '下 雪'], 0, 'tersirat: cuaca dari keinginan minum dingin',
  [('Benar (tersirat). Xiao Ming tidak mau memakai baju itu dan ingin segelas air dingin. Itu tanda cuacanya panas, walau tidak ada yang berkata “今天很热”.', '今天 很 热 ， 我 想 喝 冷 水 。', 'Hari ini sangat panas, aku mau minum air dingin.'),
   ('很冷 (hěn lěng) = sangat dingin. Salah: orang kedinginan ingin memakai baju, bukan minum air dingin.', '今天 很 冷 ， 我 想 穿 衣服 。', 'Hari ini sangat dingin, aku mau memakai pakaian.'),
   ('下雨 (xià yǔ) = turun hujan. Tidak ada petunjuk hujan dalam dialog.', '今天 下雨 了 。', 'Hari ini turun hujan.'),
   ('下雪 (xià xuě) = turun salju. Salju berarti dingin; dialog menunjukkan sebaliknya.', '外边 下 雪 了 。', 'Di luar turun salju.')],
  'Xiao Ming berkata “不想，我想喝一杯冷水” (Bù xiǎng, wǒ xiǎng hē yì bēi lěng shuǐ): tidak mau memakai baju, ingin air dingin → cuaca panas. Jawaban benar: A.',
  ('他 不 想 穿 衣服 ， 他 想 喝 冷 水 。', 'Dia tidak mau memakai baju, dia mau minum air dingin.'),
  ['Soal tersirat: keinginan seseorang bisa menunjukkan keadaan cuaca.', '冷水 = air dingin (冷 sebagai kata sifat sebelum kata benda).'])
q('小王 怎么 了 ？', ['生病 了', '很 高兴', '太 忙 了', '没 有 钱'], 0, 'tersirat: Xiao Wang sakit',
  [('Benar (tersirat). Xiao Wang tidak di sekolah, di rumah “喝水休息”, dan temannya berpesan banyak berpakaian. Itu ciri orang sakit, walau ia tidak berkata “我生病了”.', '他 生病 了 ， 在 家 休息 。', 'Dia sakit, beristirahat di rumah.'),
   ('很高兴 (hěn gāo xìng) = sangat senang. Tidak ada tanda ia senang.', '我 很 高兴 。', 'Aku sangat senang.'),
   ('太忙了 (tài máng le) = terlalu sibuk. Orang sibuk tidak “di rumah minum air dan beristirahat”.', '我 太 忙 了 。', 'Aku terlalu sibuk.'),
   ('没有钱 (méi yǒu qián) = tidak punya uang. Tidak disebut dalam dialog.', '我 没有 钱 。', 'Aku tidak punya uang.')],
  'Xiao Wang berkata “我在家喝水休息” (Wǒ zài jiā hē shuǐ xiū xi): tidak di sekolah, minum air, beristirahat → sakit. Jawaban benar: A.',
  ('我 生病 了 ， 在 家 休息 。', 'Aku sakit, beristirahat di rumah.'),
  ['Soal tersirat: gabungkan tiga petunjuk (tidak di sekolah, minum air, istirahat).', '怎么 了 = ada apa / kenapa?'])
q('明天 他们 想 做 什么 ？', ['去 朋友 家 玩', '在 家 看 电影', '去 商店 买 衣服', '去 医院'], 0, 'tersurat: rencana besok',
  [('Benar. David berkata “去朋友家玩吧” (ke rumah teman saja).', '我们 去 朋友 家 玩 吧 。', 'Ayo kita pergi bermain ke rumah teman.'),
   ('在家看电影 (zài jiā kàn diàn yǐng) = menonton film di rumah. Tidak disebut; mereka justru mau pergi bermain.', '我 在 家 看 电影 。', 'Aku menonton film di rumah.'),
   ('去商店买衣服 (qù shāng diàn mǎi yī fu) = pergi ke toko membeli pakaian. Tidak disebut dalam dialog.', '我们 去 商店 买 衣服 。', 'Kami pergi ke toko membeli pakaian.'),
   ('去医院 (qù yī yuàn) = pergi ke rumah sakit. Tidak disebut.', '妈妈 去 医院 。', 'Ibu pergi ke rumah sakit.')],
  'David berkata “去朋友家玩吧” (Qù péng you jiā wán ba). Jawaban benar: A.',
  ('我们 明天 去 玩 吧 。', 'Ayo kita bermain besok.'),
  ['去 + tempat + 玩 = pergi bermain ke tempat itu.', '朋友 家 = rumah teman (朋友 + 家).'])

assert len(Q) == 20, len(Q)
GROUPS = [('s1', Q[0:5]), ('s2', Q[5:10]), ('s3', Q[10:15])] + [('d%d' % (i + 1), [Q[15 + i]]) for i in range(5)]
