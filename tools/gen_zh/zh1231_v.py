"""Data Vocab-48 (Mandarin HSK 1, Kamis 31 Des 2026): Tahun Baru: Kilas Balik dan Rencana."""
import zhlib
from zh1231_v_s import *

# (hz, pinyin untuk glyph, arti, kelas, kalimat, terjemahan, catatan bunyi)
V = [
 ('今年', 'jīn nián', 'tahun ini', 'kata keterangan waktu (HSK 1)', S('今年 我 在 公司 工作 。'), '{今年:Tahun ini} {我:aku} {在:di} {公司:perusahaan} {工作:bekerja}.', 'jīn nada 1 + nián nada 2. j- tanpa hembusan, bibir tersenyum; -in berakhir -n. nián = “nyen” (ian dibaca “yen”). 今 = sekarang, 年 = tahun: 今年 = tahun ini. Pasangan bunyi mirip: 今天 jīn tiān = hari ini.'),
 ('去年', 'qù nián', 'tahun lalu', 'kata keterangan waktu (HSK 1)', S('去年 我 在 学校 学习 。'), '{去年:Tahun lalu} {我:aku} {在:di} {学校:sekolah} {学习:belajar}.', 'qù nada 4 (turun) + nián nada 2 (naik). q- berhembus, lidah rata; ù di sini bunyi ü (bibir bulat): “chü”. 去 = pergi: 去年 = tahun yang “pergi” = tahun lalu.'),
 ('明年', 'míng nián', 'tahun depan', 'kata keterangan waktu (HSK 1)', S('明年 我 想 去 中国 。'), '{明年:Tahun depan} {我:aku} {想:ingin} {去:pergi ke} {中国:Tiongkok}.', 'míng nada 2 + nián nada 2: dua nada naik berurutan. míng berakhir -ng (pangkal lidah naik), nián berakhir -n (ujung lidah di gigi atas): jangan tertukar. 明 = besok/terang: 明天 = besok, 明年 = tahun depan.'),
 ('新', 'xīn', 'baru', 'kata sifat (HSK 1)', S('我 有 一 个 新 手机 。'), '{我:Aku} {有:punya} satu {手机:ponsel} {新:baru}.', 'xīn nada 1 (tinggi datar). x- lidah rata, bibir tersenyum; -in berakhir -n (bukan -ng). Beda dengan 星 xīng (星期). 新 + benda = benda baru: 新手机, 新朋友.'),
 ('新年', 'xīn nián', 'tahun baru', 'kata benda waktu (新 + 年)', S('新年 我们 一起 吃 饺子 。'), '{新年:Saat tahun baru} {我们:kami} {一起:bersama} {吃:makan} {饺子:pangsit}.', 'xīn nada 1 + nián nada 2: tinggi datar lalu naik. 新 + 年 = tahun baru. Ucapan: 新年好 / 新年快乐.'),
 ('年', 'nián', 'tahun', 'kata benda waktu / penghitung (HSK 1)', S('一 年 有 十 二 个 月 。'), 'Satu {年:tahun} ada dua belas bulan.', 'nián nada 2 (naik). n- ujung lidah di gigi atas; -ian = “yen”. 年 = tahun; 一年 (satu tahun), 两年 (dua tahun). Penghitung waktu: tulis 年 sesudah angka. Jangan tertukar dengan 天 tiān (hari, nada 1).'),
 ('家人', 'jiā rén', 'anggota keluarga', 'kata benda (HSK 1)', S('我 的 家人 都 在 家 。'), '{家人:Anggota keluarga}{我:ku} {都:semuanya} {在:ada di} {家:rumah}.', 'jiā nada 1 + rén nada 2. j- tanpa hembusan; r- lidah menggulung ringan (seperti “zh” lembut, bukan “r” Indonesia). 家 = rumah/keluarga, 人 = orang: 家人 = orang-orang di rumah = anggota keluarga.'),
 ('学习', 'xué xí', 'belajar', 'kata kerja (HSK 1)', S('我 想 学习 汉语 。'), '{我:Aku} {想:ingin} {学习:belajar} {汉语:bahasa Mandarin}.', 'xué nada 2 + xí nada 2: dua nada naik. x- lidah rata, bibir tersenyum; ué = “yüe” (bibir bulat lalu e). 学习 = belajar secara umum (学习汉语); 学 sendirian = mempelajari.'),
 ('工作', 'gōng zuò', 'bekerja; pekerjaan', 'kata kerja / kata benda (HSK 1)', S('爸爸 在 公司 工作 。'), '{爸爸:Ayah} {在:di} {公司:perusahaan} {工作:bekerja}.', 'gōng nada 1 + zuò nada 4. g- tanpa hembusan; z- tanpa hembusan (“dz”); uo = “wo”. 工作 = bekerja (kata kerja) sekaligus pekerjaan (kata benda): 我的工作很忙. Bunyinya sama dengan 做 zuò (membuat).'),
 ('时间', 'shí jiān', 'waktu', 'kata benda (HSK 1)', S('明天 你 有 时间 吗 ？'), '{明天:Besok} {你:kamu} {有:punya} {时间:waktu}?', 'shí nada 2 + jiān nada 1. sh- lidah menggulung (ujung lidah ke atas); -ian = “yen”: jiān = “jyen”. 时间 = waktu (durasi, kesempatan): 有时间 = punya waktu, 没有时间 = tidak punya waktu.'),
 ('认识', 'rèn shi', 'mengenal; berkenalan', 'kata kerja (HSK 1)', S('我 认识 很 多 新 朋友 。'), '{我:Aku} {认识:berkenalan dengan} banyak {新:baru} {朋友:teman}.', 'rèn nada 4 + shi netral (ringan dan pendek). r- lidah menggulung; -en = “ən”. 认识 = mengenal seseorang atau berkenalan; 认识你很高兴 = senang berkenalan denganmu. Untuk mengenal fakta dipakai 知道, bukan 认识.'),
 ('爱', 'ài', 'mencintai; suka sekali', 'kata kerja (HSK 1)', S('我 爱 吃 饺子 。'), '{我:Aku} {爱:suka sekali} {吃:makan} {饺子:pangsit}.', 'ài nada 4 (turun tegas dan pendek), bunyi “ai” seperti “pantai”. 爱 + kata benda = mencintai (我爱家人); 爱 + kata kerja = suka sekali melakukan (爱吃饺子). Beda dengan 矮 ǎi (pendek, nada 3).'),
 ('钱', 'qián', 'uang', 'kata benda (HSK 1)', S('今年 我 有 一些 钱 。'), '{今年:Tahun ini} {我:aku} {有:punya} {一些:sedikit} {钱:uang}.', 'qián nada 2 (naik). q- berhembus, lidah rata; -ian = “yen”. 钱 = uang (多少钱 = berapa harganya). Bunyinya sama persis dengan 前 qián (depan/sebelum), jadi konteks yang membedakan.'),
 ('快乐', 'kuài lè', 'bahagia; selamat (ucapan)', 'kata sifat (HSK 2, kata baru)', S('新年 快乐 ！'), '{新年:Tahun baru} {快乐:bahagia}! (= Selamat tahun baru!)', 'kuài nada 4 + lè nada 4: dua nada turun berurutan, suku kedua lebih pendek. k- berhembus; uai = “wai”; lè: l- + e di belakang tenggorokan. 乐 juga dibaca yuè pada 音乐 (musik); di sini lè. 新年快乐 = selamat tahun baru; 生日快乐 = selamat ulang tahun.'),
 ('希望', 'xī wàng', 'berharap; harapan', 'kata kerja (HSK 2, kata baru)', S('我 希望 明年 很 好 。'), '{我:Aku} {希望:berharap} {明年:tahun depan} {很:sangat} {好:baik}.', 'xī nada 1 + wàng nada 4: tinggi datar lalu turun. x- lidah rata; -ang berakhir -ng, mulut terbuka lebar. 希望 + kalimat = berharap …: 我希望你高兴. Bunyi wàng sama dengan 忘 wàng (lupa).'),
 # pendukung (sudah diajarkan)
 ('朋友', 'péng you', 'teman', 'kata benda', S('新年 我 和 朋友 去 玩 。'), '{新年:Tahun baru} {我:aku} {和:bersama} {朋友:teman} {去:pergi} {玩:bermain}.', '(pendukung) péng nada 2 (naik) + you netral. p- berhembus; -eng = “əng”. 朋友 = teman; 新朋友 = teman baru.'),
 ('高兴', 'gāo xìng', 'senang', 'kata sifat', S('认识 你 很 高兴 。'), '{认识:Berkenalan} {你:denganmu} {很:sangat} {高兴:senang}.', '(pendukung) gāo nada 1 + xìng nada 4. g- tanpa hembusan; x- lidah rata; -ing berakhir -ng. 高兴 = senang; 兴 dibaca xìng di sini (pada 星 dibaca xīng).'),
 ('想', 'xiǎng', 'ingin; merindukan', 'kata kerja bantu / kata kerja', S('我 很 想 家人 。'), '{我:Aku} {很:sangat} {想:merindukan} {家人:keluargaku}.', '(pendukung) xiǎng nada 3 (rendah). x- lidah rata; -iang = “yang”; berakhir -ng. 想 + kata kerja = ingin (我想去); 想 + orang = merindukan (我想家人).'),
 ('现在', 'xiàn zài', 'sekarang', 'kata keterangan waktu', S('现在 我 在 学习 汉语 。'), '{现在:Sekarang} {我:aku} {在:sedang} {学习:belajar} {汉语:bahasa Mandarin}.', '(pendukung) xiàn nada 4 + zài nada 4: dua nada turun berurutan. x- lidah rata, -ian = “yen”; z- tanpa hembusan (“dz”). 现在 = sekarang; lawan: 去年 (lalu), 明年 (depan).'),
]
# pasangan bunyi mirip: (judul, [(hz, pinyin, arti, kalimat) x2])
PAIRS = [
 ('今年 jīn nián vs 今天 jīn tiān', [('今年', 'jīn nián', 'tahun ini', S('今年 我 二 十 四 岁 。')), ('今天', 'jīn tiān', 'hari ini', S('今天 我 在 家 。'))]),
 ('钱 qián vs 前 qián', [('钱', 'qián', 'uang', S('我 有 一些 钱 。')), ('前', 'qián', 'depan; lalu', S('三 年 前 我 在 学校 。'))]),
 ('新 xīn vs 星期 xīng qī', [('新', 'xīn', 'baru', S('我 有 一 个 新 手机 。')), ('星期', 'xīng qī', 'minggu', S('这 个 星期 我 很 忙 。'))]),
 ('学 xué vs 写 xiě', [('学习', 'xué xí', 'belajar', S('我 想 学习 汉语 。')), ('写', 'xiě', 'menulis', S('我 写 汉字 。'))]),
]
PAIR_NOTES = ['今年 (jīn nián) dan 今天 (jīn tiān) sama-sama diawali jīn (nada 1). Bedanya suku kedua: nián (nada 2, naik) = tahun; tiān (nada 1, datar) = hari. Dua-duanya berakhir -ian (“yen”).',
              '钱 (qián) dan 前 (qián) bunyi dan nadanya sama persis (nada 2). Yang membedakan hanya konteks: 有钱 = punya uang, 三年前 = tiga tahun yang lalu.',
              '新 (xīn) berakhir -n (ujung lidah di gigi atas); 星 (xīng) pada 星期 berakhir -ng (pangkal lidah naik). Keduanya nada 1 dan diawali x- (lidah rata).',
              '学 (xué) nada 2 dengan ü-e (bibir bulat lalu e); 写 (xiě) nada 3 dengan i-e (bibir tersenyum). 学习 = belajar, 写 = menulis.']
FITUR = [
 ('Nada 1 (tinggi datar)', '第一声，声音又高又平。', ['新', '家人', '工作'], 'Tinggi dan datar seperti nada panjang “aaa”: 新 xīn, 家 jiā (pada 家人), 工 gōng (pada 工作). Suku kata sesudahnya bisa bernada lain: 人 rén (naik), 作 zuò (turun).'),
 ('Nada 2 (naik)', '第二声，声音从低往上升。', ['年', '明年', '学习'], 'Naik seperti bertanya “hah?”: 年 nián, 明 míng dan 年 nián (pada 明年), 学 xué dan 习 xí (pada 学习). Dua nada 2 berurutan tetap sama-sama naik.'),
 ('Nada 3 (rendah)', '第三声，声音很低。', ['想', '好', '我'], 'Rendah dan agak panjang: 想 xiǎng, 好 hǎo, 我 wǒ. Bila sesudahnya ada suku kata lain, nada 3 cukup turun rendah tanpa naik kembali.'),
 ('Nada 4 (turun)', '第四声，声音从高往下降。', ['去年', '爱', '快乐'], 'Turun tegas dan pendek: 去 qù (pada 去年), 爱 ài, 快 kuài dan 乐 lè (pada 快乐: dua nada 4 berurutan, suku kedua lebih pendek).'),
 ('Nada netral', '轻声，又短又轻。', ['认识', '朋友', '喜欢'], 'Suku kata ringan dan pendek, tanpa tanda nada: 认识 rèn shi, 朋友 péng you, 喜欢 xǐ huan.'),
 ('不: bù atau bú', '“不”在第四声前面读第二声。', ['不去', '不爱', '不想'], '不 dasarnya bù (nada 4). Sebelum nada 4 (不去, 不爱) dibaca bú. Sebelum nada 3 (不想) tetap bù.'),
 ('一: yī, yí, yì', '“一”在第四声前读第二声，在第一、二、三声前读第四声。', ['一年', '一个', '一些'], '一 dasarnya yī (nada 1). Sebelum nada 4 dibaca yí: 一个 yí gè. Sebelum nada 1, 2, 3 dibaca yì: 一年 yì nián, 一些 yì xiē. Pada nama bulan dan tanggal (一月一号) 一 tetap dibaca yī.'),
 ('Dua nada 3 berurutan', '两个第三声在一起，第一个读第二声。', ['你好', '很想', '我想'], '你好 ditulis nǐ hǎo, diucapkan ní hǎo; 很想 ditulis hěn xiǎng, diucapkan hén xiǎng; 我想 ditulis wǒ xiǎng, diucapkan wó xiǎng. Suku pertama naik, suku kedua tetap rendah.'),
 ('x- (lidah rata) vs sh- (lidah menggulung)', '新，学习，时间，要注意舌头的位置。', ['新', '学习', '时间'], 'x- (新 xīn, 学习 xué xí): ujung lidah di belakang gigi bawah, bibir tersenyum. sh- (时间 shí jiān): ujung lidah menggulung ke atas. Jangan campur: xīn bukan “shīn”.'),
 ('-n vs -ng pada 新年, 今年, 明年', '新年，今年，明年，要注意前后鼻音。', ['新年', '今年', '明年'], '-n (ujung lidah menempel gigi atas): 新 xīn, 今 jīn, 年 nián. -ng (pangkal lidah naik): 明 míng. Pada 明年, míng berakhir -ng sedangkan nián berakhir -n. Bunyi -ian pada 年 dibaca “yen”.'),
]
FITUR_EX = {
 '新': S('我 有 一 个 新 手机 。'), '家人': S('我 的 家人 都 在 家 。'), '工作': S('爸爸 在 公司 工作 。'), '年': S('一 年 有 十 二 个 月 。'), '明年': S('明年 我 想 去 中国 。'),
 '学习': S('我 想 学习 汉语 。'), '想': S('我 很 想 家人 。'), '好': S('我 很 好 。'), '我': S('我 叫 小明 。'), '去年': S('去年 我 在 学校 学习 。'), '爱': S('我 爱 吃 饺子 。'),
 '快乐': S('新年 快乐 ！'), '认识': S('我 认识 很 多 新 朋友 。'), '朋友': S('新年 我 和 朋友 去 玩 。'), '喜欢': S('我 喜欢 听 歌 。'), '不去': S('我 不 去 学校 。'), '不爱': S('我 不 爱 看 电视 。'),
 '不想': S('我 不 想 工作 。'), '一年': S('一 年 有 十 二 个 月 。'), '一个': S('我 有 一 个 朋友 。'), '一些': S('今年 我 有 一些 钱 。'), '你好': S('老师 ， 你 好 。'), '很想': S('我 很 想 家人 。'),
 '我想': S('我 想 去 中国 。'), '时间': S('明天 你 有 时间 吗 ？'), '新年': S('新年 我们 一起 吃 饺子 。'), '今年': S('今年 我 在 公司 工作 。'),
}
FITUR_SAY = {'不去': '不去。', '不爱': '不爱。', '不想': '不想。', '一年': '一年。', '一个': '一个。', '一些': '一些。', '你好': '你好。', '很想': '很想。', '我想': '我想。'}
SAYW = {}
FITUR_PY = {'你好': 'nǐ hǎo → ní hǎo', '很想': 'hěn xiǎng → hén xiǎng', '我想': 'wǒ xiǎng → wó xiǎng', '不去': 'bù qù → bú qù', '不爱': 'bù ài → bú ài', '不想': 'bù xiǎng (tetap bù)',
            '一年': 'yī nián → yì nián', '一个': 'yī gè → yí gè', '一些': 'yī xiē → yì xiē'}
