"""Data Vocab-26 (Mandarin HSK 1, Rabu 16 Des 2026): Bepergian: Naik Kendaraan."""
import zhlib
from zh1216_v_s import *

# (hz, pinyin untuk glyph, arti, kelas, kalimat, terjemahan, catatan bunyi)
V = [
 ('飞机', 'fēi jī', 'pesawat terbang', 'kata benda', S('我 想 坐 飞机 去 中国 。'), '{我:Aku} {想:ingin} {坐:naik} {飞机:pesawat} {去:pergi} ke {中国:Tiongkok}.', 'fēi nada 1 + jī nada 1: dua nada tinggi datar berurutan. f- = gigi atas menyentuh bibir bawah (bukan h-); -ei seperti “ei” cepat. 飞 = terbang, 机 = mesin, jadi 飞机 = pesawat. Kendaraan yang dinaiki memakai kata kerja 坐: 坐飞机.'),
 ('火车', 'huǒ chē', 'kereta api', 'kata benda', S('我 在 火车 上 看 书 。'), '{我:Aku} {看:membaca} {书:buku} di {火车:kereta api}.', 'huǒ nada 3 + chē nada 1: rendah lalu tinggi datar (huǒ hanya turun rendah). ch- = lidah menggulung dengan hembusan. 火 = api, 车 = kendaraan, jadi 火车 = kereta api. 火车上 = di (dalam) kereta.'),
 ('出租车', 'chū zū chē', 'taksi', 'kata benda', S('我 坐 出租车 回 家 。'), '{我:Aku} {坐:naik} {出租车:taksi} {回:pulang} {家:ke rumah}.', 'Tiga nada 1 berurutan: chū zū chē, semuanya tinggi datar. chū: ch- menggulung dengan hembusan; zū: z- lidah rata tanpa hembusan. 出租 = disewakan, jadi 出租车 = “mobil sewaan” = taksi.'),
 ('车', 'chē', 'mobil; kendaraan', 'kata benda', S('这 是 我 爸爸 的 车 。'), '{这:Ini} {是:adalah} {车:mobil} {爸爸:ayahku}.', 'chē nada 1 (tinggi datar). ch- = lidah menggulung dengan hembusan; -e seperti “ö” di belakang mulut. Beda dari 这 zhè (zh-, tanpa hembusan, nada 4). 车 bisa mobil atau kendaraan umum: 火车, 出租车, 开车.'),
 ('开车', 'kāi chē', 'mengemudi; menyetir', 'kata kerja', S('爸爸 开车 去 上班 。'), '{爸爸:Ayah} {开车:mengemudi} {去:pergi} {上班:bekerja}.', 'kāi nada 1 + chē nada 1. k- diucapkan dengan hembusan (beda dari g-). 开车 = menyetir sendiri (kata kerja + objek): 我开车 = aku menyetir. Untuk penumpang pakai 坐车.'),
 ('坐', 'zuò', 'duduk; naik (kendaraan)', 'kata kerja', S('请 坐 ， 喝 茶 吧 。'), '{请:Silakan} {坐:duduk}, {喝:minum} {茶:teh}.', 'zuò nada 4 (turun tegas). z- lidah rata tanpa hembusan; -uo = “uo” cepat. 坐 dan 做 (membuat) dibaca sama persis, zuò; bedakan lewat hanzi dan konteks. Pola: 坐 + kendaraan = naik: 坐火车, 坐飞机, 坐出租车.'),
 ('到', 'dào', 'tiba; sampai', 'kata kerja', S('我 九 点 到 学校 。'), '{我:Aku} {到:tiba} di {学校:sekolah} pukul {九:sembilan}.', 'dào nada 4 (turun tegas). d- tanpa hembusan; -ao = “au”. 到 + tempat = tiba di tempat itu: 到学校, 到家. Jangan tertukar dengan 都 dōu (semua).'),
 ('开', 'kāi', 'berangkat; membuka; menyalakan', 'kata kerja', S('请问 ， 火车 几 点 开 ？'), '{请问:Permisi}, {火车:kereta api} {开:berangkat} {几:jam} {点:berapa}?', 'kāi nada 1. k- dengan hembusan; -ai seperti “ai”. 开 punya banyak arti: 开车 = menyetir, 火车开 = kereta berangkat, 开电视 = menyalakan TV. Arti ditentukan kata di sekitarnya.'),
 ('回', 'huí', 'pulang; kembali', 'kata kerja', S('我 想 回 家 。'), '{我:Aku} {想:ingin} {回:pulang} {家:ke rumah}.', 'huí nada 2 (naik). h- = hembusan dari tenggorokan; -ui dibaca “uei”. 回 + tempat = kembali ke tempat itu: 回家 = pulang. Beda dari 会 huì (nada 4, bisa).'),
 ('分钟', 'fēn zhōng', 'menit', 'kata benda', S('坐 出租车 要 十 分钟 。'), '{坐:Naik} {出租车:taksi} {要:butuh} {十:sepuluh} {分钟:menit}.', 'fēn nada 1 + zhōng nada 1. -n pada fēn, lalu -ng pada zhōng: dua akhiran berbeda berdekatan. zh- lidah menggulung tanpa hembusan. 十分钟 = sepuluh menit; durasi tidak memakai 点.'),
 ('小时', 'xiǎo shí', 'jam (satuan lama waktu)', 'kata benda', S('坐 火车 要 两 个 小时 。'), '{坐:Naik} {火车:kereta api} {要:butuh} {两:dua} {小时:jam}.', 'xiǎo nada 3 + shí nada 2: rendah lalu naik. x- lidah rata, bibir tersenyum. 小时 = lama waktu (两个小时 = dua jam); 点 = pukul pada jam (两点 = pukul dua).'),
 ('怎么', 'zěn me', 'bagaimana (cara)', 'kata tanya', S('你 怎么 去 学校 ？'), '{你:Kamu} {怎么:bagaimana} {去:pergi} ke {学校:sekolah}?', 'zěn nada 3 + me netral (ringan dan pendek). zěn = z- lidah rata, -en diakhiri -n. 怎么 + kata kerja = bertanya CARA: 怎么去 = pergi bagaimana (naik apa). Beda dari 什么 shén me = apa.'),
 ('半', 'bàn', 'setengah', 'kata bilangan', S('现在 八 点 半 。'), '{现在:Sekarang} pukul {八:delapan} {半:lewat tiga puluh menit} (8.30).', 'bàn nada 4. b- tanpa hembusan; -an diakhiri -n. 八点半 = 8.30; urutannya jam + 半, kebalikan dari bahasa Indonesia “setengah sembilan” (yang berarti 8.30). Juga: 一个半小时 = satu setengah jam.'),
 ('电影院', 'diàn yǐng yuàn', 'bioskop', 'kata benda', S('我们 去 电影院 看 电影 吧 。'), '{我们:Kita} {去:pergi} ke {电影院:bioskop} {看:menonton} {电影:film} yuk.', 'diàn nada 4 + yǐng nada 3 + yuàn nada 4: turun, rendah, turun. -ian, -ing, -uan masing-masing berakhir -n, -ng, -n. 电影 = film, 院 = gedung, jadi 电影院 = bioskop.'),
 ('饭店', 'fàn diàn', 'restoran; hotel', 'kata benda', S('这 个 饭店 的 饭 很 好吃 。'), '{饭:Makanan} di {这:ini} {饭店:restoran} {很:sangat} {好吃:enak}.', 'fàn nada 4 + diàn nada 4: dua nada turun berurutan, tegas dan pendek. f- gigi atas pada bibir bawah. 饭店 = restoran atau hotel (tergantung nama dan konteks); 饭 = nasi/makanan, 店 = toko/tempat usaha.'),
 # pendukung (sudah diajarkan)
 ('去', 'qù', 'pergi', 'kata kerja', S('你 想 去 哪儿 ？'), '{你:Kamu} {想:ingin} {去:pergi} {哪儿:ke mana}?', '(pendukung) qù nada 4. q- = hembusan dengan lidah rata, bibir tersenyum; -u dibaca “ü”. Pola: 去 + tempat tanpa 在: 去学校, 去电影院. Lawan: 来 lái (datang).'),
 ('来', 'lái', 'datang', 'kata kerja', S('他 开车 来 学校 。'), '{他:Dia} {开车:mengemudi} {来:datang} ke {学校:sekolah}.', '(pendukung) lái nada 2 (naik). 来 + tempat = datang ke tempat pembicara. 去 menjauh dari pembicara, 来 mendekat.'),
 ('点', 'diǎn', 'pukul; titik', 'kata benda', S('现在 两 点 十 分 。'), '{现在:Sekarang} {点:pukul} {两:dua} {十:sepuluh} {分:menit}.', '(pendukung) diǎn nada 3. Pukul = angka + 点: 两点 = pukul dua. Jangan dipakai untuk lama waktu; lama waktu memakai 小时 / 分钟.'),
 ('钱', 'qián', 'uang; biaya', 'kata benda', S('坐 出租车 要 多少 钱 ？'), '{坐:Naik} {出租车:taksi} {要:butuh} {多少:berapa} {钱:uang}?', '(pendukung) qián nada 2 (naik). q- dengan hembusan; -ian = “ien”, diakhiri -n. 多少钱 = berapa harganya; dipakai untuk bertanya tarif.'),
]
# pasangan bunyi mirip: (judul, [(hz, pinyin, arti, kalimat) x2])
PAIRS = [
 ('回 huí vs 会 huì', [('回', 'huí', 'pulang', S('我 想 回 家 。')), ('会', 'huì', 'bisa', S('我 会 说 汉语 。'))]),
 ('坐 zuò vs 做 zuò', [('坐', 'zuò', 'duduk; naik', S('我 坐 出租车 回 家 。')), ('做', 'zuò', 'membuat; memasak', S('妈妈 在 做 饭 。'))]),
 ('开 kāi vs 看 kàn', [('开', 'kāi', 'berangkat; membuka', S('请问 ， 火车 几 点 开 ？')), ('看', 'kàn', 'melihat; menonton', S('我们 去 电影院 看 电影 吧 。'))]),
 ('车 chē vs 这 zhè', [('车', 'chē', 'mobil; kendaraan', S('这 是 我 爸爸 的 车 。')), ('这', 'zhè', 'ini', S('这 个 饭店 的 饭 很 好吃 。'))]),
]
PAIR_NOTES = ['回 (huí, nada 2, naik) = pulang; 会 (huì, nada 4, turun) = bisa. Bunyi sama, hanya nada yang beda. Dengarkan 回 naik, 会 turun tegas.',
              '坐 dan 做 sama persis: zuò (nada 4). Tidak ada beda bunyi sama sekali; hanzi dan kata di sekitarnya yang menentukan: 坐 + kendaraan (naik), 做 + makanan (memasak/membuat).',
              '开 (kāi, nada 1, k- berhembus, -ai) dan 看 (kàn, nada 4, -an). Suku dan nada beda: kāi tinggi datar, kàn turun.',
              '车 (chē) dan 这 (zhè) sama-sama menggulung lidah. ch- berhembus, zh- tanpa hembusan; nada 1 (datar) vs nada 4 (turun).']
FITUR = [
 ('Nada 1 (tinggi datar)', '第一声，声音又高又平。', ['飞机', '开车'], 'Tinggi dan datar seperti nada panjang “aaa”: 飞 fēi, 机 jī, 开 kāi, 车 chē. Dua nada 1 berurutan tetap datar, tidak turun.'),
 ('Nada 2 (naik)', '第二声，声音从低往上升。', ['回', '小时'], 'Naik seperti bertanya “hah?”: 回 huí, 时 shí (di 小时 xiǎo shí, suku pertama rendah lalu suku kedua naik).'),
 ('Nada 3 (rendah)', '第三声，声音很低。', ['火车', '怎么'], 'Rendah dan sedikit turun lalu naik tipis: 火 huǒ, 怎 zěn. Di depan nada 1 (火车) cukup turun rendah saja, tidak perlu naik lagi.'),
 ('Nada 4 (turun)', '第四声，声音从高往下降。', ['坐', '到', '饭店'], 'Turun tegas dan cepat: 坐 zuò, 到 dào, 饭 fàn, 店 diàn. Dua nada 4 berurutan (饭店): turun, turun lagi.'),
 ('Nada netral', '轻声，又短又轻。', ['怎么', '我们'], 'Suku kata ringan dan pendek, tanpa tanda nada: 怎么 zěn me, 我们 wǒ men. Akhiran 么 dan 们 hampir selalu netral.'),
 ('Dua nada 3 berurutan', '两个第三声在一起，第一个读第二声。', ['我想', '你好'], '我想 ditulis wǒ xiǎng, diucapkan wó xiǎng; 你好 ditulis nǐ hǎo, diucapkan ní hǎo. Suku pertama naik, suku kedua tetap rendah.'),
 ('Perubahan nada 一 (yī → yí / yì)', '一半，一点儿，一变调。', ['一半', '一点儿'], '一 sebelum nada 4 dibaca yí (一半 yí bàn); sebelum nada 1, 2, 3 dibaca yì (一点儿 yì diǎnr). Tulisan dasarnya yī, tetapi di kalimat diucapkan berbeda.'),
 ('Perubahan nada 不 (bù → bú)', '不坐，不到，不变调。', ['不坐', '不到'], '不 (bù) berubah menjadi bú sebelum nada 4: 不坐 bú zuò (tidak naik), 不到 bú dào (tidak tiba).'),
 ('ch-, zh-, dan z-', '出租车，分钟，坐，舌头的位置。', ['出租车', '分钟', '坐'], 'ch-: lidah menggulung, dengan hembusan (出 chū, 车 chē). zh-: lidah menggulung, tanpa hembusan (钟 zhōng). z-: lidah rata di belakang gigi, tanpa hembusan (租 zū, 坐 zuò).'),
 ('Akhiran -n dan -ng', '分钟，电影院，怎么，最后的声音不一样。', ['分钟', '电影院', '怎么'], '-ng: pangkal lidah ke belakang, mulut tetap terbuka (钟 zhōng, 影 yǐng). -n: ujung lidah menyentuh gusi atas (分 fēn, 院 yuàn, 怎 zěn). 分钟 memuat keduanya berurutan.'),
]
FITUR_EX = {
 '飞机': S('我 想 坐 飞机 去 中国 。'), '开车': S('爸爸 开车 去 上班 。'),
 '回': S('我 想 回 家 。'), '小时': S('坐 火车 要 两 个 小时 。'),
 '火车': S('我 在 火车 上 看 书 。'), '怎么': S('你 怎么 去 学校 ？'),
 '坐': S('请 坐 ， 喝 茶 吧 。'), '到': S('我 九 点 到 学校 。'), '饭店': S('这 个 饭店 的 饭 很 好吃 。'),
 '我们': S('我们 坐 出租车 去 吧 。'),
 '我想': S('我 想 回 家 。'), '你好': S('你好 ， 请 坐 。'),
 '一半': S('这 个 饭 ， 我 吃 一半 ， 你 吃 一半 。'), '一点儿': S('我 会 说 一点儿 汉语 。'),
 '不坐': S('我 不 坐 飞机 。'), '不到': S('他 不 到 饭店 。'),
 '出租车': S('我 坐 出租车 回 家 。'), '分钟': S('坐 出租车 要 十 分钟 。'), '电影院': S('我们 去 电影院 看 电影 吧 。'),
}
# teks yang diucapkan untuk tiap contoh fitur
FITUR_SAY = {}
SAYW = {}

# tampilan pinyin untuk contoh fitur yang bukan satu kata di LEX atau yang memakai perubahan nada
FITUR_PY = {'我想': 'wǒ xiǎng → wó xiǎng', '你好': 'nǐ hǎo → ní hǎo', '一半': 'yī bàn → yí bàn', '一点儿': 'yī diǎnr → yì diǎnr', '不坐': 'bù zuò → bú zuò', '不到': 'bù dào → bú dào'}
