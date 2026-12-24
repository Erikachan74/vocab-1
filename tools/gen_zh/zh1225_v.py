"""Data Vocab-40 (Mandarin HSK 1, Jumat 25 Des 2026): Jalan-jalan: Tiket, Hotel, dan Oleh-oleh."""
import zhlib
from zh1225_v_s import *

# (hz, pinyin untuk glyph, arti, kelas, kalimat, terjemahan, catatan bunyi)
V = [
 ('旅游', 'lǚ yóu', 'bepergian wisata; jalan-jalan', 'kata kerja (HSK 2, kata baru)', S('明年 我 想 和 家人 去 北京 旅游 。'), '{明年:Tahun depan} {我:aku} {想:ingin} {和:bersama} {家人:keluarga} {去:pergi} ke Beijing {旅游:berwisata}.', 'lǚ nada 3 + yóu nada 2. lǚ memakai ü: bibir bulat seperti mengucap “yu”, tetapi diawali l-. yóu naik. 旅游 = bepergian untuk berwisata; 去北京旅游 = pergi berwisata ke Beijing. 旅 = bepergian, 游 = bermain-main/berkeliling.'),
 ('机场', 'jī chǎng', 'bandara', 'kata benda (HSK 2, kata baru)', S('机场 里 有 一 个 商店 。'), '{机场:Bandara} {里:di dalam} ada satu {商店:toko}.', 'jī nada 1 (tinggi datar) + chǎng nada 3 (rendah). ch- lidah menggulung dengan hembusan; -ang = “ang”. 机 = mesin/pesawat, 场 = lapangan/tempat: 机场 = tempat pesawat = bandara. 飞机 fēi jī = pesawat (sudah diajarkan) memakai 机 yang sama.'),
 ('机票', 'jī piào', 'tiket pesawat', 'kata benda (HSK 2, kata baru)', S('去 北京 的 机票 多少 钱 ？'), '{机票:Tiket pesawat} {去:ke} Beijing {多少:berapa} {钱:harganya}?', 'jī nada 1 + piào nada 4. p- berhembus kuat; -iao = “yao”. 票 = tiket. 机票 = tiket pesawat. Kata lain: 门票 ménpiào (tiket masuk, belum diajarkan).'),
 ('酒店', 'jiǔ diàn', 'hotel', 'kata benda (HSK 2, kata baru)', S('这 个 酒店 很 好 ， 也 不 贵 。'), '{酒店:Hotel} {这:ini} {很:sangat} bagus, {也:juga} tidak {贵:mahal}.', 'jiǔ nada 3 + diàn nada 4. j- lidah rata, bibir tersenyum, tanpa hembusan; -iu = “iou”. 酒 = minuman keras, 店 = toko: 酒店 = hotel. 饭店 fàn diàn (sudah diajarkan) bisa berarti restoran atau hotel; 酒店 hanya hotel.'),
 ('地铁', 'dì tiě', 'kereta bawah tanah; MRT', 'kata benda (HSK 2, kata baru)', S('我 坐 地铁 去 上班 。'), '{我:Aku} {坐:naik} {地铁:kereta bawah tanah} {去:pergi} {上班:bekerja}.', 'dì nada 4 + tiě nada 3. t- berhembus kuat; -ie = “ye”. 地 = tanah, 铁 = besi: 地铁 = kereta (besi) di bawah tanah. Pakai kata kerja 坐: 坐地铁 = naik MRT.'),
 ('走路', 'zǒu lù', 'berjalan kaki', 'kata kerja (HSK 2, kata baru)', S('从 这里 到 酒店 ， 我们 走路 。'), '{从:Dari} {这里:sini} ke {酒店:hotel}, {我们:kami} {走路:berjalan kaki}.', 'zǒu nada 3 + lù nada 4. z- lidah rata tanpa hembusan (bukan zh-); -ou = “ou”. lù memakai u biasa (bukan ü). 走路 = berjalan kaki; 走 = berjalan, 路 = jalan. 走路去 = pergi dengan berjalan kaki.'),
 ('离', 'lí', 'berjarak dari', 'kata depan (HSK 2, kata baru)', S('我 家 离 商店 不 远 。'), '{我:Aku} {家:rumah} {离:dari} {商店:toko} tidak {远:jauh}.', 'lí nada 2 (naik). l- ujung lidah di belakang gigi atas; -i = “i”. 离 = berjarak dari, selalu dengan pola A 离 B + 远 / 近: 机场离这里很远 = bandara jauh dari sini. Jangan campur dengan 里 lǐ (di dalam, nada 3) dan 从 cóng (asal).'),
 ('远', 'yuǎn', 'jauh', 'kata sifat (HSK 2, kata baru)', S('北京 很 远 ， 我们 坐 飞机 去 。'), 'Beijing {很:sangat} {远:jauh}, {我们:kami} {坐:naik} {飞机:pesawat} {去:pergi}.', 'yuǎn nada 3 (rendah). y- + ü: bibir bulat; -an berakhir -n. Jangan campur dengan 院 yuàn (nada 4, pada 医院). 远 = jauh; lawannya 近 jìn (dekat, belum diajarkan): 不远 = tidak jauh.'),
 ('从', 'cóng', 'dari', 'kata depan (HSK 2, kata baru)', S('从 这里 到 酒店 ， 我们 走路 。'), '{从:Dari} {这里:sini} ke {酒店:hotel}, {我们:kami} {走路:berjalan kaki}.', 'cóng nada 2 (naik). c- lidah rata dengan hembusan kuat; -ong = “ung”. 从 A 到 B = dari A sampai ke B (A = titik awal, B = tujuan). 从 hanya menandai titik awal; jarak antara dua titik dinyatakan dengan 离.'),
 ('商店', 'shāng diàn', 'toko', 'kata benda', S('机场 里 有 一 个 商店 。'), '{机场:Bandara} {里:di dalam} ada satu {商店:toko}.', 'shāng nada 1 + diàn nada 4. sh- lidah menggulung; -ang = “ang”. 商 = dagang, 店 = toko: 商店 = toko. 书店 shū diàn = toko buku; 饭店 fàn diàn = restoran/hotel (店 sama-sama berarti “toko/tempat usaha”).'),
 ('卖', 'mài', 'menjual', 'kata kerja', S('他 在 商店 卖 水果 ， 我 去 买 水果 。'), '{他:Dia} di {商店:toko} {卖:menjual} {水果:buah}, {我:aku} {去:pergi} {买:membeli} buah.', 'mài nada 4 (turun), berpasangan dengan 买 mǎi (nada 3, rendah): hanya nadanya yang beda. 卖 = menjual (dari sisi penjual), 买 = membeli (dari sisi pembeli). Trik: 卖 punya “十” di atas seperti 买 tetapi lebih panjang; ingat nada turun = melepas barang.'),
 ('便宜', 'pián yi', 'murah', 'kata sifat', S('这里 的 水果 很 便宜 。'), '{水果:Buah} di {这里:sini} {很:sangat} {便宜:murah}.', 'pián nada 2 (naik) + yi netral (ringan dan pendek). p- berhembus; -ian = “yen”. Pasangan pasti: 便宜 murah, 贵 guì mahal. 很便宜 = murah sekali; 不便宜 = tidak murah.'),
 ('贵', 'guì', 'mahal', 'kata sifat', S('机场 的 东西 太 贵 了 。'), '{东西:Barang} di {机场:bandara} {太:terlalu} {贵:mahal}.', 'guì nada 4 (turun). g- tanpa hembusan; -ui = “uei”. 贵 = mahal, juga dipakai sopan: 您贵姓？ (Siapa nama keluarga Anda? , belum diajarkan). 太贵了 = mahal sekali. Jangan campur dengan 国 guó (negara, nada 2).'),
 ('水果', 'shuǐ guǒ', 'buah-buahan', 'kata benda', S('我 想 给 家人 买 水果 。'), '{我:Aku} {想:ingin} {给:untuk} {家人:keluarga} {买:membeli} {水果:buah}.', 'shuǐ nada 3 + guǒ nada 3: dua nada 3 berurutan, suku pertama dibaca nada 2 (shuí guǒ). sh- lidah menggulung; -uo = “uo”. 水 = air, 果 = buah: 水果 = buah-buahan (kata umum). Satu jenis buah: 苹果 píng guǒ (apel).'),
 ('家人', 'jiā rén', 'anggota keluarga', 'kata benda', S('我 的 家人 都 喜欢 旅游 。'), '{家人:Keluargaku} {都:semuanya} suka {旅游:berwisata}.', 'jiā nada 1 + rén nada 2. j- lidah rata, bibir tersenyum, tanpa hembusan; r- lidah menggulung tanpa getar. 家人 = anggota keluarga (orang-orangnya); 家 jiā sendiri = rumah/keluarga. 给家人买东西 = membelikan sesuatu untuk keluarga.'),
 # pendukung (sudah diajarkan)
 ('买', 'mǎi', 'membeli', 'kata kerja', S('我 想 买 两 个 苹果 。'), '{我:Aku} {想:ingin} {买:membeli} dua buah apel.', '(pendukung) mǎi nada 3 (rendah); lawan 卖 mài (nada 4). 买 = membeli. 买东西 = berbelanja.'),
 ('东西', 'dōng xi', 'barang; benda', 'kata benda', S('你 想 买 什么 东西 ？'), '{你:Kamu} {想:ingin} {买:membeli} {什么:apa} {东西:barang}?', '(pendukung) dōng nada 1 + xi netral. 东西 = barang, benda apa saja. 买东西 = berbelanja barang. (Arah mata angin: dōng xī = timur dan barat, xī nada 1.)'),
 ('好玩儿', 'hǎo wán r', 'asyik; seru', 'kata sifat', S('北京 很 好玩儿 。'), '{北京:Beijing} {很:sangat} {好玩儿:seru}.', '(pendukung) hǎo nada 3 + wánr nada 2 dengan akhiran -r: wán diucapkan wár dengan ujung lidah menggulung di akhir. 好玩儿 = asyik, seru dikunjungi atau dimainkan.'),
 ('手机', 'shǒu jī', 'telepon seluler', 'kata benda', S('我 的 手机 在 酒店 里 。'), '{手机:Ponselku} {在:ada} di {酒店:hotel} {里:dalam}.', '(pendukung) shǒu nada 3 + jī nada 1. sh- lidah menggulung. 手机 = ponsel (手 = tangan, 机 = mesin); kata 机 yang sama ada di 机场 dan 机票.'),
]
# pasangan bunyi mirip: (judul, [(hz, pinyin, arti, kalimat) x2])
PAIRS = [
 ('买 mǎi vs 卖 mài', [('买', 'mǎi', 'membeli', S('我 去 商店 买 水果 。')), ('卖', 'mài', 'menjual', S('他 在 商店 卖 水果 。'))]),
 ('远 yuǎn vs 院 yuàn', [('远', 'yuǎn', 'jauh', S('机场 离 这里 很 远 。')), ('院', 'yuàn', 'halaman; kompleks (pada 医院)', S('我 爸爸 在 医院 工作 。'))]),
 ('贵 guì vs 国 guó', [('贵', 'guì', 'mahal', S('机场 的 东西 太 贵 了 。')), ('国', 'guó', 'negara', S('我 想 去 中国 旅游 。'))]),
 ('离 lí vs 里 lǐ', [('离', 'lí', 'berjarak dari', S('我 家 离 商店 不 远 。')), ('里', 'lǐ', 'di dalam', S('商店 里 有 水果 。'))]),
]
PAIR_NOTES = ['买 (mǎi, nada 3, rendah) dan 卖 (mài, nada 4, turun) hanya berbeda nada, tetapi artinya berlawanan. 买 = membeli, 卖 = menjual.',
              '远 (yuǎn, nada 3, rendah) dan 院 (yuàn, nada 4, turun) memakai bunyi yuan yang sama dan hanya beda nada. 远 = jauh; 院 muncul pada 医院 (rumah sakit).',
              '贵 (guì, nada 4, turun) dan 国 (guó, nada 2, naik) berbeda di vokal akhir (-ui lawan -uo) dan nadanya. 贵 = mahal, 国 = negara (中国 = Tiongkok).',
              '离 (lí, nada 2, naik) dan 里 (lǐ, nada 3, rendah) sama-sama bunyi li, hanya nadanya yang beda. 离 = berjarak dari, 里 = di dalam.']
FITUR = [
 ('Nada 1 (tinggi datar)', '第一声，声音又高又平。', ['机票', '商店', '家人'], 'Tinggi dan datar seperti nada panjang “aaa”: 机 jī, 商 shāng, 家 jiā. Tiga kata ini diawali nada 1, lalu suku kedua memakai nada berbeda (piào turun, diàn turun, rén naik).'),
 ('Nada 2 (naik)', '第二声，声音从低往上升。', ['离', '回', '钱'], 'Naik seperti bertanya “hah?”: 离 lí, 回 huí, 钱 qián. Mulai dari tengah lalu naik.'),
 ('Nada 3 (rendah)', '第三声，声音很低。', ['远', '走路', '旅游'], 'Rendah dan agak panjang: 远 yuǎn, 走 zǒu, 旅 lǚ. Sebelum nada lain, nada 3 cukup turun rendah tanpa naik kembali (nada 3 setengah).'),
 ('Nada 4 (turun)', '第四声，声音从高往下降。', ['贵', '卖', '机票'], 'Turun tegas dan pendek: 贵 guì, 卖 mài, 票 piào (pada 机票). Seperti memberi perintah singkat.'),
 ('Nada netral', '轻声，又短又轻。', ['便宜', '东西', '朋友'], 'Suku kata ringan dan pendek, tanpa tanda nada: 便宜 pián yi, 东西 dōng xi, 朋友 péng you. Suku netral tidak diberi nada sendiri.'),
 ('ü: lǚ, yú, nǚ', '旅游，鱼，女朋友，嘴巴圆圆的。', ['旅游', '鱼', '女朋友'], 'ü: bibir bulat seperti mengucap “yu”, tetapi lidah tetap di depan: 旅 lǚ, 鱼 yú, 女 nǚ. Jangan mengucapkan 旅 sebagai “lu”.'),
 ('不: bù atau bú', '“不”在第四声前面读第二声。', ['不远', '不贵', '不卖'], '不 dasarnya bù (nada 4). Sebelum nada 4 (不贵, 不卖) dibaca bú. Sebelum nada 1, 2, atau 3 (不远) tetap bù.'),
 ('Dua nada 3 berurutan', '两个第三声在一起，第一个读第二声。', ['水果', '很远', '你好'], '水果 ditulis shuǐ guǒ, diucapkan shuí guǒ; 很远 ditulis hěn yuǎn, diucapkan hén yuǎn; 你好 ditulis nǐ hǎo, diucapkan ní hǎo. Suku pertama naik, suku kedua tetap rendah.'),
 ('sh-, ch- (lidah menggulung) vs z- (lidah rata)', '商店，机场，走路，注意舌头的位置。', ['商店', '机场', '走路'], 'Ujung lidah menggulung ke atas: 商 shāng (sh-), 场 chǎng (ch-, berhembus). Sebaliknya 走 zǒu memakai z- dengan lidah rata di belakang gigi bawah. Jangan campur: zǒu bukan “zhǒu”.'),
 ('j-, q-, x- (lidah rata, bibir tersenyum)', '酒店，钱包，想要，嘴角往两边。', ['酒店', '钱', '想'], 'Bibir tersenyum, ujung lidah di belakang gigi bawah: 酒 jiǔ (j-, tanpa hembusan), 钱 qián (q-, berhembus), 想 xiǎng (x-). Jangan diucapkan seperti “ji” Indonesia yang bulat.'),
]
FITUR_EX = {
 '机票': S('去 北京 的 机票 多少 钱 ？'), '商店': S('机场 里 有 一 个 商店 。'), '家人': S('我 的 家人 都 喜欢 旅游 。'), '离': S('我 家 离 商店 不 远 。'), '回': S('我 想 回 家 。'),
 '钱': S('这 个 多少 钱 ？'), '远': S('北京 很 远 ， 我们 坐 飞机 去 。'), '走路': S('从 这里 到 酒店 ， 我们 走路 。'), '旅游': S('明年 我 想 和 家人 去 北京 旅游 。'), '贵': S('机场 的 东西 太 贵 了 。'),
 '卖': S('他 在 商店 卖 水果 。'), '便宜': S('这里 的 水果 很 便宜 。'), '东西': S('你 想 买 什么 东西 ？'), '朋友': S('我 的 朋友 在 北京 。'), '鱼': S('我 最 喜欢 吃 鱼 。'),
 '女朋友': S('他 的 女朋友 很 漂亮 。'), '不远': S('我 家 离 商店 不 远 。'), '不贵': S('这里 的 水果 不 贵 ， 很 便宜 。'), '不卖': S('我们 这里 不 卖 机票 。'), '水果': S('我 想 给 家人 买 水果 。'),
 '很远': S('机场 离 这里 很 远 。'), '你好': S('老师 ， 你 好 。'), '机场': S('机场 里 有 一 个 商店 。'), '酒店': S('这 个 酒店 很 好 ， 也 不 贵 。'), '想': S('我 想 去 北京 旅游 。'),
}
FITUR_SAY = {'很远': '很远。', '不远': '不远。', '不贵': '不贵。', '不卖': '不卖。', '你好': '你好。'}
SAYW = {}
FITUR_PY = {'你好': 'nǐ hǎo → ní hǎo', '很远': 'hěn yuǎn → hén yuǎn', '水果': 'shuǐ guǒ → shuí guǒ', '不远': 'bù yuǎn (tetap bù)', '不贵': 'bù guì → bú guì', '不卖': 'bù mài → bú mài', '女朋友': 'nǚ péng you'}
