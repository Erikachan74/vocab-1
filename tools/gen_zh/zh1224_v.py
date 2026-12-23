"""Data Vocab-38 (Mandarin HSK 1, Kamis 24 Des 2026): Di Restoran: Memesan Makanan."""
import zhlib
from zh1224_v_s import *

# (hz, pinyin untuk glyph, arti, kelas, kalimat, terjemahan, catatan bunyi)
V = [
 ('饭馆', 'fàn guǎn', 'restoran; rumah makan', 'kata benda (HSK 2, kata baru)', S('我们 去 饭馆 吃 午饭 。'), '{我们:Kami} {去:pergi ke} {饭馆:restoran} {吃:makan} {午饭:makan siang}.', 'fàn nada 4 + guǎn nada 3. f- gigi atas menyentuh bibir bawah; -uan = “uan”. 饭 = nasi/makanan, 馆 = tempat/gedung: 饭馆 = rumah makan. 饭店 (fàn diàn, sudah diajarkan) juga berarti restoran yang lebih besar atau hotel. 去饭馆 = pergi ke restoran.'),
 ('午饭', 'wǔ fàn', 'makan siang', 'kata benda', S('中午 ， 我 在 饭馆 吃 午饭 。'), '{中午:Siang hari}, {我:aku} {在:di} {饭馆:restoran} {吃:makan} {午饭:makan siang}.', 'wǔ nada 3 + fàn nada 4. w- seperti “w” pada “wah”; wǔ rendah dan agak panjang. 午 = tengah hari; 午饭 = makan siang. Pasangannya 早饭 (sarapan) dan 晚饭 (makan malam). 吃午饭 = makan siang.'),
 ('包子', 'bāo zi', 'bakpao; roti kukus isi', 'kata benda', S('我 要 两 个 包子 。'), '{我:Aku} {要:mau} {两:dua} {个:buah} {包子:bakpao}.', 'bāo nada 1 + zi netral. b- tanpa hembusan; -ao = “au”. 包子 = roti kukus berisi daging atau sayur (bakpao). Bedakan dari 饺子 jiǎo zi (pangsit). Penggolong yang umum: 一个包子.'),
 ('位', 'wèi', 'orang (penggolong sopan)', 'penggolong (HSK 2, kata baru)', S('请问 ， 几 位 ？'), '{请问:Permisi}, {几:berapa} {位:orang}?', 'wèi nada 4 (turun). w- seperti “w” pada “wah”; -ei = “ei”. 位 = penggolong sopan untuk orang, lebih hormat daripada 个: 几位？ = berapa orang? (pelayan bertanya); 三位 = tiga orang. Dipakai setelah angka atau 几.'),
 ('咖啡', 'kā fēi', 'kopi', 'kata benda (HSK 2, kata baru)', S('我 想 喝 咖啡 ， 你 呢 ？'), '{我:Aku} {想:ingin} {喝:minum} {咖啡:kopi}, {你:kamu}?', 'kā nada 1 + fēi nada 1: dua nada tinggi datar berurutan. k- berhembus kuat; f- gigi atas menyentuh bibir bawah. 咖啡 adalah kata serapan dari “coffee”. 喝咖啡 = minum kopi; 一杯咖啡 (yì bēi kā fēi) = secangkir kopi (杯 belum diajarkan).'),
 ('奶茶', 'nǎi chá', 'teh susu; teh boba', 'kata benda (HSK 2, kata baru)', S('她 爱 喝 奶茶 。'), '{她:Dia} {爱:gemar} {喝:minum} {奶茶:teh susu}.', 'nǎi nada 3 + chá nada 2. 奶 = susu, 茶 = teh. ch- lidah menggulung dengan hembusan. 奶茶 = teh susu, termasuk teh boba (珍珠奶茶 zhēn zhū nǎi chá, belum diajarkan).'),
 ('绿茶', 'lǜ chá', 'teh hijau', 'kata benda (HSK 2, kata baru)', S('爸爸 喜欢 喝 绿茶 。'), '{爸爸:Ayah} {喜欢:suka} {喝:minum} {绿茶:teh hijau}.', 'lǜ nada 4 + chá nada 2. 绿 memakai ü (bibir bulat seperti mengucap “yu”, tetapi diawali l-): bukan “lu”. 绿 = hijau, 茶 = teh. 绿茶 = teh hijau; 红茶 hóng chá = teh hitam (belum diajarkan).'),
 ('鱼', 'yú', 'ikan', 'kata benda (HSK 2, kata baru)', S('这 个 饭馆 的 鱼 很 好吃 。'), 'Di {饭馆:restoran} {这:ini}, {鱼:ikannya} {很:sangat} {好吃:enak}.', 'yú nada 2 (naik). y- + ü: bibir bulat seperti “yu”. 鱼 = ikan. Jangan campur dengan 雨 yǔ (hujan, nada 3): bunyi dasarnya sama, nadanya berbeda. 吃鱼 = makan ikan.'),
 ('肉', 'ròu', 'daging', 'kata benda (HSK 2, kata baru)', S('我 不 吃 肉 ， 我 吃 鱼 。'), '{我:Aku} {不:tidak} {吃:makan} {肉:daging}, {我:aku} {吃:makan} {鱼:ikan}.', 'ròu nada 4 (turun). r- lidah menggulung tanpa getar; -ou = “ou”. 肉 = daging. 牛肉 niú ròu = daging sapi dan 鸡肉 jī ròu = daging ayam (belum diajarkan). 不吃肉 = tidak makan daging.'),
 ('面', 'miàn', 'mi', 'kata benda (HSK 2, kata baru)', S('我 想 吃 面 。'), '{我:Aku} {想:ingin} {吃:makan} {面:mi}.', 'miàn nada 4 (turun). m- bibir rapat; -ian = “yen”. 面 = mi (juga “muka/permukaan” pada kata lain). 面条儿 (sudah diajarkan) = mi panjang; 面 lebih singkat dan sering muncul di menu: 牛肉面 niú ròu miàn = mi daging sapi.'),
 ('最', 'zuì', 'paling', 'kata keterangan (HSK 2, kata baru)', S('我 最 喜欢 吃 鱼 。'), '{我:Aku} {最:paling} {喜欢:suka} {吃:makan} {鱼:ikan}.', 'zuì nada 4 (turun). z- lidah rata, tanpa hembusan; -ui = “uei”. 最 = paling, dipakai sebelum kata sifat atau kata kerja perasaan: 最好 (paling bagus), 最喜欢 (paling suka).'),
 ('就', 'jiù', 'kalau begitu; langsung', 'kata keterangan (HSK 2, kata baru)', S('我 就 要 这 个 。'), '{我:Aku} {就:kalau begitu} {要:ambil} {这:yang ini}.', 'jiù nada 4 (turun). j- lidah rata, bibir tersenyum, tanpa hembusan; -iu = “iou”. 就 = “kalau begitu / langsung”: 我就要这个 = kalau begitu aku ambil yang ini. Juga “segera”: 我就来 = aku segera datang.'),
 ('慢', 'màn', 'lambat; pelan', 'kata sifat (HSK 2, kata baru)', S('请 慢 一点儿 说 。'), '{请:Tolong} {慢:pelan} {一点儿:sedikit} {说:bicara}.', 'màn nada 4 (turun). m- bibir rapat; -an berakhir -n. 慢 = lambat; lawannya 快 kuài. 慢一点儿 = pelan sedikit. Di restoran pelayan sering berkata 请慢用 qǐng màn yòng (silakan menikmati; 用 belum diajarkan).'),
 ('不好意思', 'bù hǎo yì si', 'permisi; maaf (ringan)', 'ungkapan (HSK 2, kata baru)', S('不好意思 ， 我们 要 点 菜 。'), '{不好意思:Permisi}, {我们:kami} {要:mau} {点:memesan} {菜:makanan}.', 'bù nada 4 + hǎo nada 3 + yì nada 4 + si netral. 不 tetap bù sebelum nada 3. 不好意思 = “permisi / maaf / sungkan”, dipakai untuk memanggil pelayan atau minta maaf ringan. Lebih ringan daripada 对不起.'),
 ('洗手间', 'xǐ shǒu jiān', 'toilet; kamar kecil', 'kata benda (HSK 2, kata baru)', S('请问 ， 洗手间 在 哪里 ？'), '{请问:Permisi}, {洗手间:toilet} {在:ada} di {哪里:mana}?', 'xǐ nada 3 + shǒu nada 3 + jiān nada 1. Dua nada 3 berurutan: xǐ dibaca naik (xí shǒu jiān). x- lidah rata, bibir tersenyum; sh- lidah menggulung. 洗 = mencuci, 手 = tangan, 间 = ruang: 洗手间 = ruang cuci tangan = toilet (cara sopan).'),
 # pendukung (sudah diajarkan)
 ('菜', 'cài', 'hidangan; sayur', 'kata benda', S('你 想 点 什么 菜 ？'), '{你:Kamu} {想:ingin} {点:memesan} {什么:apa} {菜:hidangan}?', '(pendukung) cài nada 4 (turun). c- lidah rata dengan hembusan; -ai = “ai”. 菜 = hidangan atau sayur. 点菜 diǎn cài = memesan hidangan (点 + 菜).'),
 ('要', 'yào', 'mau; memesan', 'kata kerja', S('我 要 包子 ， 你 要 什么 ？'), '{我:Aku} {要:mau} {包子:bakpao}, {你:kamu} {要:mau} {什么:apa}?', '(pendukung) yào nada 4 (turun). y- seperti “y” pada “yang”; -ao = “au”. 要 = mau atau meminta/memesan: 我要包子 = aku mau bakpao. 要 juga berarti “akan/harus” pada pola lain.'),
 ('好吃', 'hǎo chī', 'enak (dimakan)', 'kata sifat', S('这 个 包子 很 好吃 。'), '{包子:Bakpao} {这:ini} {很:sangat} {好吃:enak}.', '(pendukung) hǎo nada 3 + chī nada 1. ch- lidah menggulung dengan hembusan. 好吃 = enak dimakan; untuk minuman dipakai 好喝 (belum diajarkan).'),
 ('多少', 'duō shao', 'berapa banyak', 'kata tanya', S('这 个 多少 钱 ？'), '{这:Ini} {多少:berapa} {钱:harga}?', '(pendukung) duō nada 1 + shao netral. d- tanpa hembusan; -uo = “uo”. 多少钱？ = berapa harganya? Dipakai untuk menanyakan harga dan jumlah besar.'),
]
# pasangan bunyi mirip: (judul, [(hz, pinyin, arti, kalimat) x2])
PAIRS = [
 ('鱼 yú vs 雨 yǔ', [('鱼', 'yú', 'ikan', S('我 最 喜欢 吃 鱼 。')), ('雨', 'yǔ', 'hujan', S('今天 下 雨 了 。'))]),
 ('就 jiù vs 九 jiǔ', [('就', 'jiù', 'kalau begitu', S('我 就 要 这 个 。')), ('九', 'jiǔ', 'sembilan', S('我 有 九 个 包子 。'))]),
 ('慢 màn vs 忙 máng', [('慢', 'màn', 'pelan', S('请 慢 一点儿 说 。')), ('忙', 'máng', 'sibuk', S('今天 我 很 忙 。'))]),
 ('午饭 wǔ fàn vs 晚饭 wǎn fàn', [('午饭', 'wǔ fàn', 'makan siang', S('中午 ， 我 在 饭馆 吃 午饭 。')), ('晚饭', 'wǎn fàn', 'makan malam', S('晚上 我们 在 家 吃 晚饭 。'))]),
]
PAIR_NOTES = ['鱼 (yú, nada 2, naik) dan 雨 (yǔ, nada 3, rendah) memakai bunyi yang sama (y- + ü), hanya nadanya yang berbeda. 鱼 = ikan, 雨 = hujan.',
              '就 (jiù, nada 4, turun) dan 九 (jiǔ, nada 3, rendah) dibaca hampir sama: j- + iu. Bedakan nadanya: turun tegas lawan rendah. 就 = kalau begitu, 九 = sembilan.',
              '慢 (màn, berakhir -n) dan 忙 (máng, berakhir -ng) berbeda di akhir bunyi dan nadanya (4 lawan 2). Tutup mulut pada -n; buka ke belakang pada -ng. 慢 = pelan, 忙 = sibuk.',
              '午 (wǔ, nada 3) dan 晚 (wǎn, nada 3) sama-sama nada rendah, tetapi 午 berakhir vokal (-u) dan 晚 berakhir -n. 午饭 = makan siang, 晚饭 = makan malam.']
FITUR = [
 ('Nada 1 (tinggi datar)', '第一声，声音又高又平。', ['咖啡', '包子', '今天'], 'Tinggi dan datar seperti nada panjang “aaa”: 咖 kā, 啡 fēi, 包 bāo, 今 jīn. 咖啡 punya dua nada 1 berurutan: jaga tetap tinggi dan datar di kedua suku kata.'),
 ('Nada 2 (naik)', '第二声，声音从低往上升。', ['鱼', '茶', '钱'], 'Naik seperti bertanya “hah?”: 鱼 yú, 茶 chá, 钱 qián. Mulai dari tengah lalu naik.'),
 ('Nada 3 (rendah)', '第三声，声音很低。', ['奶茶', '午饭', '洗手间'], 'Rendah dan agak panjang: 奶 nǎi, 午 wǔ, 洗 xǐ, 手 shǒu. Di depan nada lain, nada 3 cukup turun rendah tanpa naik kembali (nada 3 setengah).'),
 ('Nada 4 (turun)', '第四声，声音从高往下降。', ['最', '就', '慢'], 'Turun tegas dan pendek: 最 zuì, 就 jiù, 慢 màn. Seperti memberi perintah singkat.'),
 ('Nada netral', '轻声，又短又轻。', ['包子', '饺子', '不好意思'], 'Suku kata ringan dan pendek, tanpa tanda nada: 包子 bāo zi, 饺子 jiǎo zi, 不好意思 bù hǎo yì si. Suku netral tidak diberi nada sendiri.'),
 ('ü: lǜ, yú, nǚ', '绿茶，鱼，女朋友，嘴巴圆圆的。', ['绿茶', '鱼', '女朋友'], 'ü: bibir bulat seperti mengucap “yu”, tetapi lidah tetap di depan: 绿 lǜ, 鱼 yú, 女 nǚ. Jangan mengucapkan 绿 sebagai “lu”.'),
 ('不: bù atau bú', '“不”在第四声前面读第二声。', ['不吃', '不好意思', '不要'], '不 dasarnya bù (nada 4). Sebelum nada 4 (不要) dibaca bú. Sebelum nada 1, 2, atau 3 (不吃, 不好意思) tetap bù.'),
 ('Dua nada 3 berurutan', '两个第三声在一起，第一个读第二声。', ['洗手间', '你好', '很好'], '洗手间 ditulis xǐ shǒu jiān, diucapkan xí shǒu jiān; 你好 ditulis nǐ hǎo, diucapkan ní hǎo; 很好 ditulis hěn hǎo, diucapkan hén hǎo. Suku pertama naik, suku kedua tetap rendah.'),
 ('ch-, sh-, r- (lidah menggulung)', '吃，肉，什么，舌头卷起来。', ['吃', '肉', '什么'], 'Ujung lidah menggulung ke atas: 吃 chī (ch-, berhembus), 肉 ròu (r-, tanpa getar), 什么 shén me (sh-). Jangan diucapkan seperti s-.'),
 ('j-, q-, x- (lidah rata, bibir tersenyum)', '就，请，想，嘴角往两边。', ['就', '请', '想'], 'Bibir tersenyum, ujung lidah di belakang gigi bawah: 就 jiù (j-, tanpa hembusan), 请 qǐng (q-, berhembus), 想 xiǎng (x-). Jangan diucapkan seperti “ji” Indonesia yang bulat.'),
]
FITUR_EX = {
 '咖啡': S('我 想 喝 咖啡 ， 你 呢 ？'), '包子': S('我 要 两 个 包子 。'), '今天': S('今天 天气 很 好 。'), '鱼': S('我 最 喜欢 吃 鱼 。'), '茶': S('爸爸 喜欢 喝 茶 。'),
 '钱': S('这 个 多少 钱 ？'), '奶茶': S('她 爱 喝 奶茶 。'), '午饭': S('中午 ， 我 在 饭馆 吃 午饭 。'), '洗手间': S('请问 ， 洗手间 在 哪里 ？'), '最': S('我 最 喜欢 吃 鱼 。'),
 '就': S('我 就 要 这 个 。'), '慢': S('请 慢 一点儿 说 。'), '饺子': S('饺子 很 好吃 。'), '不好意思': S('不好意思 ， 我们 要 点 菜 。'), '绿茶': S('爸爸 喜欢 喝 绿茶 。'),
 '女朋友': S('他 的 女朋友 很 漂亮 。'), '不吃': S('我 不 吃 肉 。'), '不要': S('我 不 要 面 。'), '你好': S('老师 ， 你 好 。'), '很好': S('今天 天气 很 好 。'),
 '吃': S('我们 去 饭馆 吃 午饭 。'), '肉': S('我 不 吃 肉 ， 我 吃 鱼 。'), '什么': S('你 想 点 什么 菜 ？'), '请': S('请 慢 一点儿 说 。'), '想': S('我 想 吃 面 。'),
}
FITUR_SAY = {'很好': '很好。', '不吃': '不吃。', '不要': '不要。', '你好': '你好。'}
SAYW = {}
FITUR_PY = {'你好': 'nǐ hǎo → ní hǎo', '很好': 'hěn hǎo → hén hǎo', '洗手间': 'xǐ shǒu jiān → xí shǒu jiān', '不吃': 'bù chī (tetap bù)', '不好意思': 'bù hǎo yì si (tetap bù)', '不要': 'bù yào → bú yào'}
