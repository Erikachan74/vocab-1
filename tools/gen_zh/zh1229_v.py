"""Data Vocab-44 (Mandarin HSK 1, Selasa 29 Des 2026): Teknologi: Ponsel, Komputer, dan Internet."""
import zhlib
from zh1229_v_s import *

# (hz, pinyin untuk glyph, arti, kelas, kalimat, terjemahan, catatan bunyi)
V = [
 ('上网', 'shàng wǎng', 'online; masuk internet', 'kata kerja (HSK 2, kata baru)', S('我 想 在 家 上网 。'), '{我:Aku} {想:ingin} {在:di} {家:rumah} {上网:online}.', 'shàng nada 4 (turun) + wǎng nada 3 (rendah). sh- lidah menggulung; -ang dan -ang sama-sama berakhir -ng; w- seperti “w” pada “wah”. 上 = naik/ke atas, 网 = jaring: 上网 = “naik ke jaring” = masuk internet. Kata kerja ini sudah mengandung tujuan, jadi tidak perlu 在: 我上网, bukan 我在上网 untuk “aku online”.'),
 ('网上', 'wǎng shàng', 'di internet; online', 'kata benda tempat (HSK 2, kata baru)', S('我 在 网上 买 了 一 本 书 。'), '{我:Aku} {在:di} {网上:internet} {买:membeli} sebuah buku.', 'wǎng nada 3 + shàng nada 4: urutan kebalikan dari 上网. 网上 = di internet (tempat): 在网上买东西 = berbelanja online. Dua nada berurutan 3 lalu 4 tidak berubah; 网 cukup rendah dan agak panjang.'),
 ('打开', 'dǎ kāi', 'membuka; menyalakan', 'kata kerja (HSK 2, kata baru)', S('请 打开 你 的 电脑 。'), '{请:Tolong} {打开:buka} {电脑:komputer}mu.', 'dǎ nada 3 + kāi nada 1. d- tanpa hembusan; k- berhembus. 打 = memukul/melakukan, 开 = membuka: 打开 = membuka (pintu, buku, komputer, TV, aplikasi). Jangan campur dengan 开 sendiri: 开车 = mengemudi.'),
 ('帮', 'bāng', 'membantu', 'kata kerja (HSK 2, kata baru)', S('我 帮 妈妈 买 水果 。'), '{我:Aku} {帮:membantu} ibu membeli buah.', 'bāng nada 1 (tinggi datar). b- tanpa hembusan; -ang berakhir -ng (mulut terbuka). 帮 + orang + kata kerja = membantu seseorang melakukan sesuatu: 帮我买 = membelikan untukku.'),
 ('帮忙', 'bāng máng', 'membantu; minta tolong', 'kata kerja (HSK 2, kata baru)', S('我 想 请 你 帮忙 。'), '{我:Aku} {想:ingin} {请:meminta} kamu {帮忙:membantu}.', 'bāng nada 1 + máng nada 2 (naik). 帮忙 adalah kata “kata kerja + objek” yang dapat dipisah: 请你帮忙 / 帮个忙. 忙 máng = sibuk; 帮忙 = membantu orang yang sibuk. Jawaban sopan: 没关系 (tidak apa-apa), 不客气 (sama-sama).'),
 ('告诉', 'gào su', 'memberi tahu', 'kata kerja (HSK 2, kata baru)', S('请 告诉 我 你 的 手机 号 。'), '{请:Tolong} {告诉:beri tahu} aku nomor ponselmu.', 'gào nada 4 (turun) + su netral (ringan dan pendek). g- tanpa hembusan; -ao = “au”. 告诉 + orang + isi = memberi tahu seseorang: 他告诉我怎么上网. Kebalikannya 问 wèn = bertanya.'),
 ('忘', 'wàng', 'lupa', 'kata kerja (HSK 2, kata baru)', S('对不起 ， 我 忘 了 你 的 号 。'), '{对不起:Maaf}, {我:aku} {忘:lupa} nomormu.', 'wàng nada 4 (turun). w- seperti “w”; -ang berakhir -ng. Bunyinya mirip 网 wǎng (nada 3) tetapi nadanya berbeda. 忘了 = lupa (sudah terjadi); 不要忘 = jangan lupa.'),
 ('记得', 'jì de', 'ingat', 'kata kerja (HSK 2, kata baru)', S('你 还 记得 我 吗 ？'), '{你:Kamu} masih {记得:ingat} {我:aku}?', 'jì nada 4 + de netral (ringan). j- lidah rata, bibir tersenyum, tanpa hembusan; de di sini hampir seperti “də”. 记得 = ingat; lawannya 忘 (lupa). 不记得 dibaca bú jì de (不 jadi bú sebelum nada 4).'),
 ('手', 'shǒu', 'tangan', 'kata benda (HSK 2, kata baru)', S('我 的 手机 在 手 里 。'), '{手机:Ponselku} ada di dalam {手:tangan}ku.', 'shǒu nada 3 (rendah). sh- lidah menggulung; -ou = “o-u”. 手 = tangan; muncul di 手机 (ponsel), 手表 (jam tangan). Beda dengan 书 shū (buku): bunyi akhir -ou bukan -u.'),
 ('手表', 'shǒu biǎo', 'jam tangan', 'kata benda (HSK 2, kata baru)', S('爸爸 给 我 买 了 一 块 手表 。'), '{爸爸:Ayah} membelikanku sebuah {手表:jam tangan}.', 'shǒu nada 3 + biǎo nada 3: dua nada 3 berurutan, suku pertama dibaca naik (shóu biǎo). b- tanpa hembusan; -iao = “yau”. 手 = tangan, 表 = jam/penunjuk: 手表 = jam di tangan. Penghitung: 一块手表.'),
 ('完', 'wán', 'selesai; habis', 'kata kerja / pelengkap (HSK 2, kata baru)', S('我 看 完 电影 了 。'), '{我:Aku} {看:menonton} {完:selesai} film.', 'wán nada 2 (naik). w- seperti “w”; -an berakhir -n (ujung lidah di gigi atas). 完 menempel pada kata kerja: 看完 = selesai menonton, 学完 = selesai belajar. Bunyinya sama dengan 玩 wán (bermain), hanya hurufnya berbeda.'),
 ('一会儿', 'yí huì r', 'sebentar', 'kata keterangan waktu (HSK 2, kata baru)', S('你 等 一会儿 ， 好 不 好 ？'), '{你:Kamu} {等:tunggu} {一会儿:sebentar}, boleh?', 'yí nada 2 (一 sebelum nada 4 dibaca yí) + huì nada 4 + -r (er-hua: lidah naik di akhir). Ditulis dan diucapkan yí huìr (dua suku kata, -r menyatu dengan huì). 一会儿 = sebentar; 等一会儿 = tunggu sebentar. Dekat artinya dengan 一下 (sebentar, ditaruh sesudah kata kerja).'),
 ('有意思', 'yǒu yì si', 'menarik; seru', 'kata sifat (HSK 2, kata baru)', S('这个 电影 很 有意思 。'), '{电影:Film} {这个:ini} sangat {有意思:menarik}.', 'yǒu nada 3 + yì nada 4 + si netral (ringan). 有 + 意思 = “punya arti”: 有意思 = menarik, seru. Lawannya 没意思 (membosankan). Biasanya ditaruh sesudah 很: 很有意思.'),
 ('意思', 'yì si', 'arti; makna', 'kata benda (HSK 2, kata baru)', S('这个 字 是 什么 意思 ？'), '{字:Huruf} {这个:ini} {意思:artinya} {什么:apa}?', 'yì nada 4 + si netral. y- seperti “y”; si = “sɨ” (lidah rata, bibir tidak bulat, seperti “s” panjang). 什么意思 = apa artinya; 我的意思是… = maksudku adalah ….'),
 ('准备', 'zhǔn bèi', 'bersiap; menyiapkan', 'kata kerja (HSK 2, kata baru)', S('我 准备 明天 去 商店 买 手机 。'), '{我:Aku} {准备:berencana} besok pergi ke toko membeli ponsel.', 'zhǔn nada 3 + bèi nada 4. zh- lidah menggulung, tanpa hembusan; -un = “uen” (zhǔn terdengar seperti “jwen” dengan lidah melengkung). 准备 + kata kerja = bersiap/berencana melakukan; 准备好了 = sudah siap.'),
 # pendukung (sudah diajarkan)
 ('手机', 'shǒu jī', 'ponsel', 'kata benda', S('我 的 手机 很 新 。'), '{手机:Ponselku} sangat {新:baru}.', '(pendukung) shǒu nada 3 + jī nada 1. j- tanpa hembusan, bibir tersenyum. 手机 = “mesin di tangan” = ponsel. 打手机 = menelepon dengan ponsel.'),
 ('电脑', 'diàn nǎo', 'komputer', 'kata benda', S('我 在 电脑 上 学习 汉语 。'), '{我:Aku} {学习:belajar} {汉语:bahasa Mandarin} di {电脑:komputer}.', '(pendukung) diàn nada 4 + nǎo nada 3. d- tanpa hembusan; -ian = “yen”. 电 = listrik, 脑 = otak: 电脑 = komputer. 打开电脑 = menyalakan komputer.'),
 ('问题', 'wèn tí', 'masalah; pertanyaan', 'kata benda', S('我 有 一 个 问题 。'), '{我:Aku} {有:punya} satu {问题:pertanyaan}.', '(pendukung) wèn nada 4 + tí nada 2. t- berhembus; -en = “en”. 有问题 = ada masalah / ada pertanyaan; 没问题 = tidak masalah. 问 wèn = bertanya.'),
 ('玩', 'wán', 'bermain; memakai', 'kata kerja', S('我 喜欢 玩 手机 。'), '{我:Aku} {喜欢:suka} {玩:bermain} ponsel.', '(pendukung) wán nada 2 (naik). Bunyinya sama dengan 完 wán (selesai), hanya hurufnya berbeda. 玩 = bermain: 玩手机, 玩电脑, 好玩儿 = seru.'),
]
# pasangan bunyi mirip: (judul, [(hz, pinyin, arti, kalimat) x2])
PAIRS = [
 ('玩 wán vs 完 wán', [('玩', 'wán', 'bermain', S('我 喜欢 玩 手机 。')), ('完', 'wán', 'selesai', S('我 看 完 电影 了 。'))]),
 ('网 wǎng vs 忘 wàng', [('网上', 'wǎng shàng', 'di internet', S('我 在 网上 买 了 一 本 书 。')), ('忘', 'wàng', 'lupa', S('对不起 ， 我 忘 了 。'))]),
 ('帮 bāng vs 半 bàn', [('帮', 'bāng', 'membantu', S('我 帮 妈妈 买 水果 。')), ('半', 'bàn', 'setengah', S('我们 学习 了 半 个 小时 。'))]),
 ('手 shǒu vs 书 shū', [('手', 'shǒu', 'tangan', S('我 的 手机 在 手 里 。')), ('书', 'shū', 'buku', S('我 有 一 本 书 。'))]),
]
PAIR_NOTES = ['玩 (bermain) dan 完 (selesai) bunyi dan nadanya sama persis: wán, nada 2. Bedanya hanya huruf dan konteks: 玩手机 = bermain ponsel, 看完 = selesai menonton.',
              '网 (wǎng, nada 3, rendah) dan 忘 (wàng, nada 4, turun) memakai bunyi wang yang sama dan hanya beda nada. 网上 = di internet, 忘了 = lupa.',
              '帮 (bāng) berakhir -ng (mulut terbuka lebar, pangkal lidah naik); 半 (bàn) berakhir -n (ujung lidah menempel di gigi atas). Nadanya juga beda: 1 dan 4. 帮 = membantu, 半 = setengah.',
              '手 (shǒu) memakai akhiran -ou (o lalu u), sedangkan 书 (shū) hanya -u. Nadanya juga beda: 3 (rendah) dan 1 (tinggi datar). 手 = tangan, 书 = buku.']
FITUR = [
 ('Nada 1 (tinggi datar)', '第一声，声音又高又平。', ['帮忙', '打开', '手机'], 'Tinggi dan datar seperti nada panjang “aaa”: 帮 bāng (pada 帮忙), 开 kāi (pada 打开), 机 jī (pada 手机). Suku kata lain di kata yang sama bernada lain: 忙 máng (2), 打 dǎ (3), 手 shǒu (3).'),
 ('Nada 2 (naik)', '第二声，声音从低往上升。', ['完', '玩', '帮忙'], 'Naik seperti bertanya “hah?”: 完 wán, 玩 wán, 忙 máng (pada 帮忙). 完 dan 玩 sama persis bunyinya.'),
 ('Nada 3 (rendah)', '第三声，声音很低。', ['手', '上网', '准备'], 'Rendah dan agak panjang: 手 shǒu, 网 wǎng (pada 上网), 准 zhǔn (pada 准备). Sebelum nada lain, nada 3 cukup turun rendah tanpa naik kembali (nada 3 setengah).'),
 ('Nada 4 (turun)', '第四声，声音从高往下降。', ['忘', '记得', '告诉'], 'Turun tegas dan pendek: 忘 wàng, 记 jì (pada 记得), 告 gào (pada 告诉). Seperti memberi perintah singkat.'),
 ('Nada netral', '轻声，又短又轻。', ['告诉', '意思', '记得'], 'Suku kata ringan dan pendek, tanpa tanda nada: 告诉 gào su, 意思 yì si, 记得 jì de. Suku netral tidak diberi nada sendiri.'),
 ('不: bù atau bú', '“不”在第四声前面读第二声。', ['不记得', '不告诉', '不帮忙'], '不 dasarnya bù (nada 4). Sebelum nada 4 (不记得, 不告诉) dibaca bú. Sebelum nada 1 (不帮忙) tetap bù.'),
 ('一: yī, yí, yì', '“一”在第四声前读第二声，在第三声前读第四声。', ['一会儿', '一下', '一起'], '一 dasarnya yī (nada 1). Sebelum nada 4 dibaca yí: 一会儿 yí huìr, 一下 yí xià. Sebelum nada 3 dibaca yì: 一起 yì qǐ (qǐ nada 3).'),
 ('Dua nada 3 berurutan', '两个第三声在一起，第一个读第二声。', ['手表', '你好', '很好'], '手表 ditulis shǒu biǎo, diucapkan shóu biǎo; 你好 ditulis nǐ hǎo, diucapkan ní hǎo; 很好 ditulis hěn hǎo, diucapkan hén hǎo. Suku pertama naik, suku kedua tetap rendah.'),
 ('zh-, sh- (lidah menggulung) vs j-, x- (lidah rata)', '准备，上网，手，注意舌头的位置。', ['准备', '上网', '手'], 'Ujung lidah menggulung ke atas: 准 zhǔn (zh-, tanpa hembusan), 上 shàng dan 手 shǒu (sh-). Sebaliknya 记 jì memakai j- dengan lidah rata dan bibir tersenyum. Jangan campur: zhǔn bukan “jǔn”.'),
 ('Akhiran -n dan -ng', '完，帮忙，上网，注意前后鼻音。', ['完', '帮忙', '上网'], '-n: ujung lidah menempel di belakang gigi atas (完 wán, 准 zhǔn). -ng: pangkal lidah naik, mulut terbuka lebih lebar (帮 bāng, 忙 máng, 上 shàng, 网 wǎng).'),
]
FITUR_EX = {
 '帮忙': S('我 想 请 你 帮忙 。'), '打开': S('请 打开 你 的 电脑 。'), '手机': S('我 的 手机 很 新 。'), '完': S('我 看 完 电影 了 。'), '玩': S('我 喜欢 玩 手机 。'),
 '手': S('我 的 手机 在 手 里 。'), '上网': S('我 想 在 家 上网 。'), '准备': S('我 准备 明天 去 商店 买 手机 。'), '忘': S('对不起 ， 我 忘 了 你 的 号 。'),
 '记得': S('你 还 记得 我 吗 ？'), '告诉': S('请 告诉 我 你 的 手机 号 。'), '意思': S('这个 字 是 什么 意思 ？'), '不记得': S('我 不 记得 他 的 号 。'),
 '不告诉': S('他 不 告诉 我 。'), '不帮忙': S('他 不 帮忙 。'), '一会儿': S('你 等 一会儿 ， 好 不 好 ？'), '一下': S('你 看 一下 。'), '一起': S('我们 一起 学习 。'),
 '手表': S('爸爸 给 我 买 了 一 块 手表 。'), '你好': S('老师 ， 你 好 。'), '很好': S('我 身体 很 好 。'),
}
FITUR_SAY = {'不记得': '不记得。', '不告诉': '不告诉。', '不帮忙': '不帮忙。', '你好': '你好。', '很好': '很好。'}
SAYW = {}
FITUR_PY = {'你好': 'nǐ hǎo → ní hǎo', '很好': 'hěn hǎo → hén hǎo', '手表': 'shǒu biǎo → shóu biǎo', '不记得': 'bù jì de → bú jì de', '不告诉': 'bù gào su → bú gào su', '不帮忙': 'bù bāng máng (tetap bù)',
            '一会儿': 'yí huìr', '一下': 'yí xià', '一起': 'yì qǐ'}
