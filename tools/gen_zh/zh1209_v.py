"""Data Vocab-16 (Mandarin HSK 1, Rabu 9 Des 2026): Cuaca dan Pakaian."""
import zhlib
from zh1209_s import *

# (hz, pinyin untuk glyph, arti, kelas, kalimat, terjemahan, catatan bunyi)
V = [
 ('天气', 'tiān qì', 'cuaca', 'kata benda', S('今天 天气 很 好 。'), '{今天:Hari ini} {天气:cuaca} sangat baik.', 'tiān nada 1 (tinggi datar) + qì nada 4 (turun). q- berhembus, bibir tersenyum; 天 = langit/hari, 气 = udara.'),
 ('冷', 'lěng', 'dingin', 'kata sifat', S('今天 很 冷 。'), '{今天:Hari ini} sangat {冷:dingin}.', 'Nada 3 (rendah). -eng seperti “eng” dalam “sengau” dengan lidah ke belakang; l- seperti “l” Indonesia.'),
 ('热', 'rè', 'panas', 'kata sifat', S('我 很 热 。'), '{我:Aku} sangat {热:kepanasan}.', 'Nada 4 (turun tegas). r- bukan “r” Indonesia: lidah agak melengkung, bunyinya antara “r” dan “zh” lembut; -e seperti “ê” dalam “ember” ditarik ke belakang.'),
 ('雨', 'yǔ', 'hujan', 'kata benda', S('雨 很 大 。'), '{雨:Hujan} sangat deras.', 'Nada 3. yu- dibaca “ü” (bibir bulat, bunyi “i”). Tulisan pinyin yǔ, bunyinya ü.'),
 ('下雨', 'xià yǔ', 'turun hujan; hujan turun', 'kata kerja', S('今天 下雨 了 。'), '{今天:Hari ini} {下雨:turun hujan}.', 'xià nada 4 + yǔ nada 3. x- desis lembut, bibir tersenyum. 下 = turun, 雨 = hujan.'),
 ('雪', 'xuě', 'salju', 'kata benda', S('外边 下 雪 了 。'), '{外边:Di luar} turun {雪:salju}.', 'Nada 3. xue dibaca “xüe”: bibir bulat. Bedakan dari 学 xué (nada 2, “belajar”).'),
 ('衣服', 'yī fu', 'pakaian; baju', 'kata benda', S('我 买 衣服 。'), '{我:Aku} membeli {衣服:pakaian}.', 'yī nada 1 + fu netral (pendek dan ringan, tanpa tanda nada).'),
 ('穿', 'chuān', 'memakai (pakaian); mengenakan', 'kata kerja', S('你 穿 什么 ？'), '{你:Kamu} {穿:memakai} apa?', 'Nada 1 (tinggi datar). ch- lidah menggulung dengan hembusan; -uan seperti “wan”. Dipakai untuk pakaian: 穿衣服.'),
 ('件', 'jiàn', 'buah (penggolong pakaian)', 'penggolong', S('我 买 一|yí 件 衣服 。'), '{我:Aku} membeli satu {件:buah} {衣服:pakaian}.', 'Nada 4. j- seperti “j” Indonesia tanpa hembusan; -ian dibaca “yen”. Setelah 一 (yī) yang dibaca yí/yì tergantung nada berikutnya.'),
 ('新', 'xīn', 'baru', 'kata sifat', S('这 是 我 的 新 衣服 。'), 'Ini {衣服:pakaian} {新:baru} milikku.', 'Nada 1. x- desis lembut; -in berakhir n (ujung lidah di gigi atas), beda dengan -ing (星 xīng).'),
 ('好看', 'hǎo kàn', 'bagus dilihat; cantik; enak dipandang', 'kata sifat', S('这 件 衣服 很 好看 。'), '{这:Ini} {件:buah} {衣服:pakaian} sangat {好看:bagus}.', 'hǎo nada 3 + kàn nada 4. Biasa dipakai untuk benda/pakaian/pemandangan: 好看 = enak dilihat.'),
 ('太', 'tài', 'terlalu; sangat (…了)', 'kata keterangan', S('今天 太 热 了 。'), '{今天:Hari ini} {太:terlalu} {热:panas}.', 'Nada 4. t- berhembus; -ai seperti “ai” dalam “pantai”. Pola 太 + sifat + 了 = terlalu / sungguh …'),
 ('真', 'zhēn', 'sungguh; benar-benar', 'kata keterangan', S('今天 天气 真 好 。'), '{今天:Hari ini} {天气:cuaca} {真:sungguh} baik.', 'Nada 1. zh- lidah menggulung tanpa hembusan; -en seperti “ên”. Menekankan perasaan: 真好, 真冷.'),
 ('有点儿', 'yǒu diǎn r', 'agak; sedikit (kurang enak)', 'kata keterangan', S('今天 有点儿 冷 。'), '{今天:Hari ini} {有点儿:agak} {冷:dingin}.', 'yǒu nada 3 + diǎn nada 3 + akhiran -r (diǎnr). Dua nada 3 berurutan: yǒu dibaca yóu. Biasanya sebelum kata sifat yang kurang enak.'),
 ('怎么样', 'zěn me yàng', 'bagaimana', 'kata tanya', S('今天 天气 怎么样 ？'), '{今天:Hari ini} {天气:cuaca} {怎么样:bagaimana}?', 'zěn nada 3 + me netral + yàng nada 4. Ditaruh di akhir kalimat tanya: 天气怎么样？ / 这件怎么样？'),
 # pendukung (4)
 ('漂亮', 'piào liang', 'cantik; indah', 'kata sifat', S('你 穿 这 件 衣服 很 漂亮 。'), '{你:Kamu} {穿:memakai} baju ini sangat {漂亮:cantik}.', '(pendukung) piào nada 4 + liang netral. p- berhembus; -iao seperti “yau”.'),
 ('非常', 'fēi cháng', 'sangat; amat', 'kata keterangan', S('我 非常 喜欢 这 件 衣服 。'), '{我:Aku} {非常:sangat} suka baju ini.', '(pendukung) fēi nada 1 + cháng nada 2. ch- lidah menggulung berhembus; -ang seperti “ang” dalam “bangku”.'),
 ('一点儿', 'yì diǎn r', 'sedikit; agak (lebih)', 'kata bilangan-penggolong', S('便宜 一点儿 吧 。'), '{便宜:Murah} {一点儿:sedikit} dong.', '(pendukung) 一 (yī) sebelum nada 3 dibaca yì; diǎn nada 3 + -r menyatu (diǎnr). Sesudah kata sifat: 便宜一点儿 = lebih murah sedikit.'),
 ('白天', 'bái tiān', 'siang hari', 'kata benda waktu', S('白天 很 热 。'), '{白天:Siang hari} sangat {热:panas}.', '(pendukung) bái nada 2 (naik) + tiān nada 1. 白 = putih, 天 = hari/langit: “hari yang terang”.'),
]
# pasangan bunyi mirip: (judul, [(hz, pinyin, arti, kalimat) x2])
PAIRS = [
 ('雪 xuě vs 学 xué', [('雪', 'xuě', 'salju', S('外边 下 雪 了 。')), ('学', 'xué', 'belajar', S('我 在 学校 学 汉语 。'))]),
 ('件 jiàn vs 见 jiàn', [('件', 'jiàn', 'buah (penggolong pakaian)', S('我 买 一|yí 件 衣服 。')), ('见', 'jiàn', 'bertemu; melihat', S('明天 见 。'))]),
 ('新 xīn vs 星 xīng', [('新', 'xīn', 'baru', S('这 是 我 的 新 衣服 。')), ('星期六', 'xīng qī liù', 'hari Sabtu', S('今天 星期六 。'))]),
 ('冷 lěng vs 能 néng', [('冷', 'lěng', 'dingin', S('今天 很 冷 。')), ('能', 'néng', 'bisa; boleh', S('我 能 穿 这 件 吗 ？'))]),
]
PAIR_NOTES = ['雪 (nada 3, “salju”) dan 学 (nada 2, “belajar”) sama-sama xüe; yang membedakan hanya nada. 雪 rendah, 学 naik.',
              '件 dan 见 sama persis: jiàn nada 4. Hanzi dan arti beda: 件 penggolong pakaian, 见 “bertemu” (再见, 明天见). Konteks yang menentukan.',
              'xīn berakhir -n (ujung lidah menyentuh gigi atas), xīng berakhir -ng (pangkal lidah ke belakang, mulut tetap terbuka). 新 = baru, 星期 = minggu.',
              '冷 lěng (l-, nada 3) dan 能 néng (n-, nada 2). Awalan l- dan n- berbeda; ujung lidah menyentuh gigi atas untuk keduanya, tetapi n- lewat hidung.']
FITUR = [
 ('Nada 1 (tinggi datar)', '第一声，声音又高又平。', ['天气', '非常', '新'], 'Tinggi dan datar seperti nada panjang “aaa”: 天 tiān, 非 fēi, 新 xīn, 穿 chuān, 真 zhēn, 衣 yī.'),
 ('Nada 2 (naik)', '第二声，声音从低往上升。', ['白天', '明天'], 'Naik seperti bertanya “hah?”: 白 bái, 明 míng, 常 cháng.'),
 ('Nada 3 (rendah)', '第三声，声音很低。', ['冷', '雨', '雪', '好看'], 'Rendah dan sedikit turun lalu naik tipis: 冷 lěng, 雨 yǔ, 雪 xuě, 好 hǎo.'),
 ('Nada 4 (turun)', '第四声，声音从高往下降。', ['热', '太', '件', '下雨'], 'Turun tegas dan cepat: 热 rè, 太 tài, 件 jiàn, 下 xià, 气 qì, 看 kàn.'),
 ('Nada netral', '轻声，又短又轻。', ['衣服', '漂亮', '怎么样'], 'Suku kata ringan dan pendek, tanpa tanda nada: 衣服 yī fu, 漂亮 piào liang, 怎么样 zěn me yàng.'),
 ('Akhiran -r (儿 menyatu)', '有点儿，一点儿，舌头要卷起来。', ['有点儿', '一点儿'], 'Dua hanzi, satu suku kata: 有点儿 yǒu diǎnr, 一点儿 yì diǎnr. Ujung lidah melengkung ke belakang di akhir, tanpa jeda sebelum -r.'),
 ('ü dan üe (bibir bulat)', '下雨，下雪，我去，嘴巴圆圆的。', ['雨', '雪', '去'], 'yǔ dibaca “yü”, xuě dibaca “xüe”, qù dibaca “qü”. Bibir bulat seperti mengucap “u”, tetapi lidah mengucap “i”.'),
 ('ch- (lidah menggulung, berhembus)', '穿，非常，舌头卷起来，用力吹气。', ['穿', '非常'], 'ch- 穿 chuān, 常 cháng: ujung lidah naik ke langit-langit, lalu lepas dengan hembusan. Beda dengan c- tanpa menggulung.'),
 ('Dua nada 3 berurutan', '两个第三声在一起，第一个读第二声。', ['有点儿', '很冷', '雨很大'], '有点儿 ditulis yǒu diǎnr, diucapkan yóu diǎnr; 很冷 hěn lěng diucapkan hén lěng; 雨很大 yǔ hěn dà diucapkan yú hén dà. Tulisan pinyin tetap nada 3.'),
 ('Perubahan nada 一 (yī → yí / yì)', '一件衣服，一点儿，一变调。', ['一件', '一点儿'], '一 sebelum nada 4 dibaca yí (一件 yí jiàn); sebelum nada 1, 2, 3 dibaca yì (一点儿 yì diǎnr). Tulisan pinyin tetap yī, tetapi di kalimat ditulis sesuai ucapan.'),
]
FITUR_EX = {
 '天气': S('今天 天气 很 好 。'), '非常': S('我 非常 喜欢 这 件 衣服 。'), '新': S('这 是 我 的 新 衣服 。'),
 '白天': S('白天 很 热 。'), '明天': S('明天 天气 怎么样 ？'),
 '冷': S('今天 很 冷 。'), '雨': S('雨 很 大 。'), '雪': S('外边 下 雪 了 。'), '好看': S('这 件 衣服 很 好看 。'),
 '热': S('我 很 热 。'), '太': S('今天 太 热 了 。'), '件': S('我 买 一|yí 件 衣服 。'), '下雨': S('今天 下雨 了 。'),
 '衣服': S('我 买 衣服 。'), '漂亮': S('你 穿 这 件 衣服 很 漂亮 。'), '怎么样': S('今天 天气 怎么样 ？'),
 '有点儿': S('今天 有点儿 冷 。'), '一点儿': S('便宜 一点儿 吧 。'), '去': S('我 想 去 商店 。'),
 '穿': S('你 穿 什么 ？'), '很冷': S('今天 很 冷 。'), '雨很大': S('雨 很 大 。'), '一件': S('我 买 一|yí 件 衣服 。'),
}
# teks yang diucapkan untuk tiap contoh fitur (ASR/TTS bisa berbeda dari kunci)
FITUR_SAY = {'一件': '一件。', '很冷': '很冷。', '雨很大': '雨很大。', '一点儿': '一点儿。', '有点儿': '有点儿。'}

# tampilan pinyin untuk contoh fitur yang bukan satu kata di LEX
FITUR_PY = {'一件': 'yī jiàn → yí jiàn', '很冷': 'hěn lěng → hén lěng', '雨很大': 'yǔ hěn dà → yú hén dà'}
