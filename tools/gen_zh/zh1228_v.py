"""Data Vocab-42 (Mandarin HSK 1, Senin 28 Des 2026): Olahraga dan Badan Sehat."""
import zhlib
from zh1228_v_s import *

# (hz, pinyin untuk glyph, arti, kelas, kalimat, terjemahan, catatan bunyi)
V = [
 ('运动', 'yùn dòng', 'olahraga; berolahraga', 'kata benda / kata kerja (HSK 2, kata baru)', S('我 喜欢 运动 ， 你 呢 ？'), '{我:Aku} {喜欢:suka} {运动:olahraga}, kamu?', 'yùn nada 4 + dòng nada 4: dua nada turun berurutan, tegas dan pendek. yùn memakai ü (bibir bulat, seperti mengucap “yu”) dan berakhir -n; dòng berakhir -ng (“dung”). 运 = bergerak, 动 = gerak: 运动 = olahraga. 做运动 = berolahraga.'),
 ('跑步', 'pǎo bù', 'berlari; jogging', 'kata kerja (HSK 2, kata baru)', S('我 经常 早上 去 学校 跑步 。'), '{我:Aku} {经常:sering} {早上:pagi} {去:pergi} ke {学校:sekolah} {跑步:berlari}.', 'pǎo nada 3 (rendah) + bù nada 4 (turun). p- berhembus kuat; -ao = “au”. 跑 = berlari, 步 = langkah: 跑步 = berlari/jogging. Jangan campur dengan 不 bù (tidak), yang bunyi dan nadanya sama dengan 步 tetapi hurufnya berbeda.'),
 ('游泳', 'yóu yǒng', 'berenang', 'kata kerja (HSK 2, kata baru)', S('星期六 我 和 爸爸 一起 去 游泳 。'), '{星期六:Sabtu} {我:aku} dan {爸爸:ayah} {一起:bersama} {去:pergi} {游泳:berenang}.', 'yóu nada 2 (naik) + yǒng nada 3 (rendah). y- lembut seperti “y” Indonesia; -ou = “ou”, -ong = “ung”. 游 = berenang/berkelana, 泳 = berenang. 去游泳 = pergi berenang; 会游泳 = bisa berenang.'),
 ('篮球', 'lán qiú', 'bola basket', 'kata benda (HSK 2, kata baru)', S('我 想 买 一 个 篮球 。'), '{我:Aku} {想:ingin} {买:membeli} {一:sebuah} {篮球:bola basket}.', 'lán nada 2 + qiú nada 2: dua nada naik berurutan. q- berhembus, lidah rata dan bibir tersenyum; -iu = “iou” (qiú terdengar seperti “chyo”). 篮 = keranjang, 球 = bola: 篮球 = bola keranjang = basket. Kata kerjanya 打: 打篮球.'),
 ('足球', 'zú qiú', 'sepak bola', 'kata benda (HSK 2, kata baru)', S('我 的 朋友 很 会 踢 足球 。'), '{朋友:Temanku} {很:sangat} {会:pandai} {踢:bermain} {足球:sepak bola}.', 'zú nada 2 (naik) + qiú nada 2 (naik). z- lidah rata tanpa hembusan (bukan zh-). 足 = kaki, 球 = bola: 足球 = bola kaki = sepak bola. Kata kerjanya 踢: 踢足球.'),
 ('球', 'qiú', 'bola', 'kata benda (HSK 2, kata baru)', S('我们 去 学校 打 球 吧 。'), '{我们:Kita} {去:pergi} ke {学校:sekolah} {打:main} {球:bola} yuk.', 'qiú nada 2 (naik). q- berhembus, bibir tersenyum; -iu = “iou”. 球 = bola secara umum; 篮球 dan 足球 memakai 球 yang sama. 打球 = bermain bola (umum, biasanya bola yang dipukul atau dilempar).'),
 ('打', 'dǎ', 'memainkan; memukul', 'kata kerja (HSK 2, kata baru)', S('我 喜欢 打 篮球 。'), '{我:Aku} {喜欢:suka} {打:bermain} {篮球:basket}.', 'dǎ nada 3 (rendah). d- tanpa hembusan. 打 = memukul, juga dipakai untuk bola yang dipukul atau dilempar: 打篮球, 打球. 打电话 (menelepon, sudah diajarkan) memakai 打 yang sama. Jangan campur dengan 大 dà (besar, nada 4).'),
 ('踢', 'tī', 'menendang; bermain (sepak bola)', 'kata kerja (HSK 2, kata baru)', S('星期天 我们 在 学校 踢 足球 。'), '{星期天:Minggu} {我们:kami} di {学校:sekolah} {踢:bermain} {足球:sepak bola}.', 'tī nada 1 (tinggi datar). t- berhembus kuat; -i = “i”. 踢 = menendang; 踢足球 = bermain sepak bola. Jangan tertukar dengan 打 dǎ: 打 untuk bola yang dipukul atau dilempar, 踢 untuk bola yang ditendang dengan kaki.'),
 ('跳舞', 'tiào wǔ', 'menari', 'kata kerja (HSK 2, kata baru)', S('她 很 会 跳舞 。'), '{她:Dia} {很:sangat} {会:pandai} {跳舞:menari}.', 'tiào nada 4 + wǔ nada 3. t- berhembus; -iao = “yau”; wǔ = “u” dengan bibir bulat. 跳 = melompat, 舞 = tarian. 跳舞 = menari; 会跳舞 = bisa menari.'),
 ('身体', 'shēn tǐ', 'badan; tubuh; kesehatan', 'kata benda (HSK 2, kata baru)', S('运动 对 身体 好 。'), '{运动:Olahraga} {对:untuk} {身体:badan} {好:baik}.', 'shēn nada 1 + tǐ nada 3. sh- lidah menggulung; -en = “en” (tanpa -g, beda dengan -eng). 身 = tubuh, 体 = badan. 身体好 = badan sehat; 对身体好 = baik untuk badan.'),
 ('累', 'lèi', 'lelah; capek', 'kata sifat (HSK 2, kata baru)', S('我 今天 很 累 ， 想 休息 。'), '{我:Aku} {今天:hari ini} {很:sangat} {累:lelah}, {想:ingin} {休息:istirahat}.', 'lèi nada 4 (turun). l- lidah di belakang gigi atas; -ei = “ei”. 很累 = sangat lelah; 不累 = tidak lelah (dibaca bú lèi). 累 bisa dipakai setelah olahraga untuk menyatakan badan capek.'),
 ('快', 'kuài', 'cepat', 'kata sifat (HSK 2, kata baru)', S('爸爸 游泳 很 快 。'), '{爸爸:Ayah} {游泳:berenang} {很:sangat} {快:cepat}.', 'kuài nada 4 (turun). k- berhembus; -uai = “uai”. Bunyi dan nadanya sama dengan 块 kuài (yuan, sudah diajarkan), tetapi hurufnya berbeda: 快 = cepat, 块 = yuan. Lawannya 慢 màn (lambat).'),
 ('经常', 'jīng cháng', 'sering', 'kata keterangan (HSK 2, kata baru)', S('我 经常 和 朋友 一起 打 篮球 。'), '{我:Aku} {经常:sering} {和:bersama} {朋友:teman} {一起:bersama} {打:main} {篮球:basket}.', 'jīng nada 1 + cháng nada 2. j- lidah rata, bibir tersenyum, tanpa hembusan; ch- lidah menggulung dengan hembusan; -ing dan -ang berakhir -ng. 经常 ditaruh sebelum kata kerja: 经常打篮球 = sering bermain basket.'),
 ('开始', 'kāi shǐ', 'mulai', 'kata kerja (HSK 2, kata baru)', S('我 今年 开始 学 游泳 。'), '{我:Aku} {今年:tahun ini} {开始:mulai} {学:belajar} {游泳:berenang}.', 'kāi nada 1 + shǐ nada 3. k- berhembus; sh- lidah menggulung; -i sesudah sh- bunyi “i” tertahan (bukan “i” biasa). 开始 + kata kerja = mulai melakukan. 开 kāi juga ada di 开车 (mengemudi), 始 shǐ = permulaan.'),
 ('跑', 'pǎo', 'berlari', 'kata kerja (HSK 2, kata baru)', S('今天 我 跑 了 三 十 分钟 。'), '{今天:Hari ini} {我:aku} {跑:berlari} {三:tiga} {十:puluh} {分钟:menit}.', 'pǎo nada 3 (rendah). p- berhembus; -ao = “au”. 跑 sendiri berarti berlari; di 跑步 ia berpasangan dengan 步. Dengan lama waktu: 跑了三十分钟 = berlari selama tiga puluh menit.'),
 # pendukung (sudah diajarkan)
 ('休息', 'xiū xi', 'istirahat', 'kata kerja', S('我们 休息 一下 吧 。'), '{我们:Kita} {休息:istirahat} {一下:sebentar} yuk.', '(pendukung) xiū nada 1 + xi netral (ringan dan pendek). x- bibir tersenyum, lidah di belakang gigi bawah. 休息一下 = istirahat sebentar.'),
 ('一起', 'yì qǐ', 'bersama', 'kata keterangan', S('我 和 朋友 一起 去 游泳 。'), '{我:Aku} {和:bersama} {朋友:teman} {一起:bersama} {去:pergi} {游泳:berenang}.', '(pendukung) yì nada 4 (一 sebelum nada 3 dibaca yì) + qǐ nada 3. q- berhembus. 和 + orang + 一起 = bersama seseorang.'),
 ('热', 'rè', 'panas', 'kata sifat', S('今天 很 热 ， 我 想 去 游泳 。'), '{今天:Hari ini} {很:sangat} {热:panas}, {我:aku} {想:ingin} {去:pergi} {游泳:berenang}.', '(pendukung) rè nada 4 (turun). r- lidah menggulung tanpa getar; -e = “e” seperti pada “emas” yang dalam. 很热 = panas sekali.'),
 ('慢', 'màn', 'lambat', 'kata sifat', S('我 游泳 很 慢 。'), '{我:Aku} {游泳:berenang} {很:sangat} {慢:lambat}.', '(pendukung) màn nada 4 (turun). m- bibir; -an berakhir -n. Lawan 快 kuài. 很慢 = sangat lambat.'),
]
# pasangan bunyi mirip: (judul, [(hz, pinyin, arti, kalimat) x2])
PAIRS = [
 ('打 dǎ vs 大 dà', [('打', 'dǎ', 'memainkan; memukul', S('我 想 打 篮球 。')), ('大', 'dà', 'besar', S('这 个 篮球 很 大 。'))]),
 ('快 kuài vs 块 kuài', [('快', 'kuài', 'cepat', S('他 游泳 很 快 。')), ('块', 'kuài', 'yuan', S('这 个 篮球 五 十 块 。'))]),
 ('游 yóu vs 有 yǒu', [('游泳', 'yóu yǒng', 'berenang', S('我 想 去 游泳 。')), ('有', 'yǒu', 'ada; punya', S('我 有 一 个 足球 。'))]),
 ('踢 tī vs 吃 chī', [('踢', 'tī', 'menendang; bermain (sepak bola)', S('我 想 踢 足球 。')), ('吃', 'chī', 'makan', S('我 想 吃 饭 。'))]),
]
PAIR_NOTES = ['打 (dǎ, nada 3, rendah) dan 大 (dà, nada 4, turun) memakai bunyi da yang sama dan hanya beda nada. 打 = memainkan/memukul (打篮球), 大 = besar.',
              '快 (kuài, cepat) dan 块 (kuài, yuan) bunyi dan nadanya sama persis; bedanya hanya huruf dan konteks. 游泳很快 = berenang cepat, 五十块 = lima puluh yuan.',
              '游 (yóu, nada 2, naik) dan 有 (yǒu, nada 3, rendah) bunyinya hampir sama, hanya nadanya yang beda. 游泳 = berenang, 有 = ada/punya.',
              '踢 (tī) memakai t- berhembus dan nada 1; 吃 (chī) memakai ch- (lidah menggulung, berhembus) dan nada 1. Beda di awal bunyi: t- vs ch-. 踢 = menendang, 吃 = makan.']
FITUR = [
 ('Nada 1 (tinggi datar)', '第一声，声音又高又平。', ['踢', '身体', '开始'], 'Tinggi dan datar seperti nada panjang “aaa”: 踢 tī, 身 shēn (pada 身体), 开 kāi (pada 开始). Pada dua kata terakhir, suku kedua bernada 3 (rendah).'),
 ('Nada 2 (naik)', '第二声，声音从低往上升。', ['游泳', '篮球', '足球'], 'Naik seperti bertanya “hah?”: 游 yóu, 篮 lán, 足 zú. Pada 篮球 dan 足球 kedua suku kata sama-sama naik.'),
 ('Nada 3 (rendah)', '第三声，声音很低。', ['跑步', '打', '跳舞'], 'Rendah dan agak panjang: 跑 pǎo, 打 dǎ, 舞 wǔ. Sebelum nada lain, nada 3 cukup turun rendah tanpa naik kembali (nada 3 setengah).'),
 ('Nada 4 (turun)', '第四声，声音从高往下降。', ['运动', '累', '快'], 'Turun tegas dan pendek: 运 yùn dan 动 dòng, 累 lèi, 快 kuài. Seperti memberi perintah singkat.'),
 ('Nada netral', '轻声，又短又轻。', ['休息', '朋友', '东西'], 'Suku kata ringan dan pendek, tanpa tanda nada: 休息 xiū xi, 朋友 péng you, 东西 dōng xi. Suku netral tidak diberi nada sendiri.'),
 ('ü: yùn, nǚ, yú', '运动，女朋友，鱼，嘴巴圆圆的。', ['运动', '女朋友', '鱼'], 'ü: bibir bulat seperti mengucap “yu”, tetapi lidah tetap di depan: 运 yùn, 女 nǚ, 鱼 yú. Jangan mengucapkan 女 sebagai “nu” biasa.'),
 ('不: bù atau bú', '“不”在第四声前面读第二声。', ['不累', '不快', '不打'], '不 dasarnya bù (nada 4). Sebelum nada 4 (不累, 不快) dibaca bú. Sebelum nada 3 (不打) tetap bù.'),
 ('Dua nada 3 berurutan', '两个第三声在一起，第一个读第二声。', ['你好', '很好', '水果'], '你好 ditulis nǐ hǎo, diucapkan ní hǎo; 很好 ditulis hěn hǎo, diucapkan hén hǎo; 水果 ditulis shuǐ guǒ, diucapkan shuí guǒ. Suku pertama naik, suku kedua tetap rendah.'),
 ('sh-, ch- (lidah menggulung) vs z- (lidah rata)', '身体，足球，经常，注意舌头的位置。', ['身体', '足球', '经常'], 'Ujung lidah menggulung ke atas: 身 shēn (sh-), 常 cháng (ch-, berhembus). Sebaliknya 足 zú memakai z- dengan lidah rata di belakang gigi bawah. Jangan campur: zú bukan “zhú”.'),
 ('Akhiran -n dan -ng', '身体，运动，经常，注意鼻音。', ['身体', '运动', '经常'], '-n: ujung lidah menempel di belakang gigi atas (身 shēn, 运 yùn). -ng: pangkal lidah naik, mulut terbuka lebih lebar (动 dòng, 经 jīng, 常 cháng). 运动 yùn dòng memuat keduanya.'),
]
FITUR_EX = {
 '踢': S('星期天 我们 在 学校 踢 足球 。'), '身体': S('运动 对 身体 好 。'), '开始': S('我 今年 开始 学 游泳 。'), '游泳': S('星期六 我 和 爸爸 一起 去 游泳 。'),
 '篮球': S('我 想 买 一 个 篮球 。'), '足球': S('我 的 朋友 很 会 踢 足球 。'), '跑步': S('我 经常 早上 去 学校 跑步 。'), '打': S('我 喜欢 打 篮球 。'),
 '跳舞': S('她 很 会 跳舞 。'), '运动': S('我 喜欢 运动 ， 你 呢 ？'), '累': S('我 今天 很 累 ， 想 休息 。'), '快': S('爸爸 游泳 很 快 。'),
 '休息': S('我们 休息 一下 吧 。'), '朋友': S('我 和 朋友 一起 去 游泳 。'), '东西': S('你 想 买 什么 东西 ？'), '女朋友': S('他 的 女朋友 很 漂亮 。'),
 '鱼': S('我 喜欢 吃 鱼 。'), '不累': S('我 今天 不 累 。'), '不快': S('他 游泳 不 快 。'), '不打': S('我 今天 不 打 篮球 。'),
 '你好': S('老师 ， 你 好 。'), '很好': S('我 的 身体 很 好 。'), '水果': S('我 想 给 家人 买 水果 。'), '经常': S('我 经常 和 朋友 一起 打 篮球 。'),
}
FITUR_SAY = {'不累': '不累。', '不快': '不快。', '不打': '不打。', '你好': '你好。', '很好': '很好。'}
SAYW = {}
FITUR_PY = {'你好': 'nǐ hǎo → ní hǎo', '很好': 'hěn hǎo → hén hǎo', '水果': 'shuǐ guǒ → shuí guǒ', '不累': 'bù lèi → bú lèi', '不快': 'bù kuài → bú kuài', '不打': 'bù dǎ (tetap bù)', '女朋友': 'nǚ péng you'}
