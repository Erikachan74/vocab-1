"""Data Vocab-46 (Mandarin HSK 1, Rabu 30 Des 2026): Film, Musik, dan Waktu Luang."""
import zhlib
from zh1230_v_s import *

# (hz, pinyin untuk glyph, arti, kelas, kalimat, terjemahan, catatan bunyi)
V = [
 ('电影院', 'diàn yǐng yuàn', 'bioskop', 'kata benda tempat (HSK 1)', S('我们 去 电影院 看 电影 。'), '{我们:Kami} pergi ke {电影院:bioskop} {看:menonton} {电影:film}.', 'diàn nada 4 + yǐng nada 3 + yuàn nada 4. d- tanpa hembusan; yǐng berakhir -ng; yuàn: bibir bulat seperti mengucap “ü” lalu -an (“yüen”). 电 = listrik, 影 = bayangan, 院 = gedung: 电影院 = gedung film. Pola umum: 去电影院看电影.'),
 ('电影', 'diàn yǐng', 'film', 'kata benda (HSK 1)', S('这个 电影 很 好看 。'), '{电影:Film} {这个:ini} {很:sangat} {好看:bagus}.', 'diàn nada 4 + yǐng nada 3. ian dibaca “yen” (diàn seperti “dyen”). 电影 = film; 看电影 = menonton film (bukan 听). Penghitung film: 一个电影 / 一部电影 (部 belum diajarkan).'),
 ('电视', 'diàn shì', 'TV; televisi', 'kata benda (HSK 1)', S('爸爸 在 看 电视 。'), '{爸爸:Ayah} {在:sedang} {看:menonton} {电视:TV}.', 'diàn nada 4 + shì nada 4: dua nada turun berurutan, suku kedua lebih pendek. sh- lidah menggulung; -ì pada shì ditahan sebagai bunyi “sr” (bibir tidak bulat). 看电视 = menonton TV; 电视 dan 电影 sama-sama mulai dengan diàn.'),
 ('歌', 'gē', 'lagu', 'kata benda (HSK 1)', S('我 喜欢 听 歌 。'), '{我:Aku} {喜欢:suka} {听:mendengarkan} {歌:lagu}.', 'gē nada 1 (tinggi datar). g- tanpa hembusan (seperti “k” lembut); -e seperti “ə” di belakang tenggorokan (bukan “e” Indonesia). 歌 = lagu; 听歌 = mendengarkan lagu; 唱歌 = menyanyi. Beda dengan 个 gè (nada 4).'),
 ('唱', 'chàng', 'menyanyi', 'kata kerja (HSK 1)', S('我 想 唱 一 个 歌 。'), '{我:Aku} {想:ingin} {唱:menyanyikan} satu {歌:lagu}.', 'chàng nada 4 (turun). ch- lidah menggulung dan berhembus kuat; -ang berakhir -ng. 唱歌 chàng gē = menyanyi (kata kerja + objek yang bisa dipisah: 唱一个歌). Beda dengan 请 qǐng (q-, nada 3, -ing).'),
 ('听', 'tīng', 'mendengarkan', 'kata kerja (HSK 1)', S('晚上 我 经常 听 歌 。'), '{晚上:Malam hari} {我:aku} {经常:sering} {听:mendengarkan} {歌:lagu}.', 'tīng nada 1 (tinggi datar). t- berhembus; -ing berakhir -ng (lidah belakang naik). 听 = mendengarkan dengan sengaja (听歌, 听老师说); 听见 = mendengar. Beda dengan 天 tiān (-ian, nada 1).'),
 ('好听', 'hǎo tīng', 'enak didengar', 'kata sifat (HSK 1)', S('这个 歌 真 好听 。'), '{歌:Lagu} {这个:ini} {真:sungguh} {好听:enak didengar}.', 'hǎo nada 3 + tīng nada 1. hǎo di depan nada 1 tetap rendah dan agak turun (nada 3 setengah), lalu tīng tinggi datar. 好 + 听 = “baik untuk didengar”: 好听 dipakai untuk lagu, suara, musik; jangan dipakai untuk film (好看).'),
 ('好看', 'hǎo kàn', 'bagus dilihat; seru ditonton', 'kata sifat (HSK 1)', S('这个 电影 真 好看 ！'), '{电影:Film} {这个:ini} {真:sungguh} {好看:seru}!', 'hǎo nada 3 + kàn nada 4: hǎo rendah lalu kàn turun tegas. k- berhembus; -an berakhir -n. 好看 = bagus dilihat (film, baju, orang, buku); lawan dari 难看 (jelek). Beda dengan 好听 (telinga).'),
 ('好玩儿', 'hǎo wán r', 'seru; menyenangkan', 'kata sifat (HSK 1)', S('我 和 朋友 去 玩 ， 真 好玩儿 ！'), '{我:Aku} {和:dan} {朋友:temanku} {去:pergi} bermain, {真:sungguh} {好玩儿:seru}!', 'hǎo nada 3 + wán nada 2 + -r. Dibaca hǎo wánr (dua suku kata: wán dan -r menyatu, ujung lidah naik di akhir). 好玩儿 = seru, menyenangkan untuk dimainkan atau didatangi (game, tempat wisata, permainan). Pola 好 + kata kerja yang sama dengan 好听, 好看, 好吃.'),
 ('休息', 'xiū xi', 'beristirahat', 'kata kerja (HSK 1)', S('你 累 了 ， 休息 一下 吧 。'), '{你:Kamu} {累:lelah}, {休息:istirahat} {一下:sebentar} ya.', 'xiū nada 1 + xi netral (ringan dan pendek). x- lidah rata, bibir tersenyum; -iu = “yo-u” (iou). 休息 = beristirahat; 休息一下 = istirahat sebentar; 休息十分钟 = istirahat sepuluh menit.'),
 ('听见', 'tīng jiàn', 'mendengar', 'kata kerja (HSK 1)', S('我 没 听见 你 说话 。'), '{我:Aku} {没:tidak} {听见:mendengar} {你:kamu} {说话:berbicara}.', 'tīng nada 1 + jiàn nada 4. j- tanpa hembusan, bibir tersenyum; -ian = “yen” (jiàn terdengar seperti “jyen”). 听见 = mendengar (hasil mendengar); 没听见 = tidak mendengar; 听 sendirian = mendengarkan. 见 jiàn = tampak/tertangkap.'),
 ('晚饭', 'wǎn fàn', 'makan malam', 'kata benda (HSK 1)', S('妈妈 在 做 晚饭 。'), '{妈妈:Ibu} {在:sedang} {做:memasak} {晚饭:makan malam}.', 'wǎn nada 3 + fàn nada 4. w- seperti “w”; kedua suku berakhir -n (ujung lidah di gigi atas); f- bibir bawah-gigi atas. 晚 = malam/larut, 饭 = nasi/makanan: 晚饭 = makan malam; 早饭 = sarapan, 午饭 = makan siang.'),
 ('女朋友', 'nǚ péng you', 'pacar perempuan', 'kata benda (HSK 1)', S('他 有 一 个 女朋友 。'), '{他:Dia} {有:punya} satu {女朋友:pacar perempuan}.', 'nǚ nada 3 + péng nada 2 + you netral. nǚ memakai bunyi ü (bibir bulat, lidah seperti mengucap “i”); péng berakhir -ng. 女 = perempuan, 朋友 = teman: 女朋友 = pacar perempuan; 男朋友 nán péng you = pacar laki-laki. Teman perempuan biasa: 女的朋友 / 她的朋友.'),
 ('票', 'piào', 'tiket; karcis', 'kata benda (HSK 2, kata baru)', S('我 买 了 两 个 人 的 票 。'), '{我:Aku} {买:membeli} {票:tiket} untuk dua orang.', 'piào nada 4 (turun). p- berhembus (selembar kertas di depan mulut bergerak); -iao = “yau”. 票 = tiket/karcis; 电影票 = tiket film; 买票 = membeli tiket. Penghitung biasanya 张 (zhāng, belum diajarkan).'),
 ('开始', 'kāi shǐ', 'mulai; dimulai', 'kata kerja (HSK 2, kata baru)', S('电影 三 点 开始 。'), '{电影:Film} mulai pukul tiga: {开始:mulai}.', 'kāi nada 1 + shǐ nada 3. k- berhembus; sh- lidah menggulung; -ǐ pada shǐ ditahan sebagai bunyi “sr”. 开始 = mulai (kata kerja); 电影三点开始 = film mulai pukul tiga; 开始 + kata kerja = mulai melakukan (开始唱歌). Beda dengan 开车 kāi chē (mengemudi).'),
 # pendukung (sudah diajarkan)
 ('星期天', 'xīng qī tiān', 'hari Minggu', 'kata benda waktu', S('星期天 我 不 上课 。'), '{星期天:Hari Minggu} {我:aku} {不:tidak} {上课:belajar}.', '(pendukung) xīng nada 1 + qī nada 1 + tiān nada 1: tiga nada tinggi datar berurutan. x- dan q- lidah rata, bibir tersenyum; tiān = “tyen”. 星期天 = hari Minggu (juga 星期日); 星期六 = hari Sabtu.'),
 ('喜欢', 'xǐ huan', 'suka', 'kata kerja', S('我 喜欢 看 电影 。'), '{我:Aku} {喜欢:suka} {看:menonton} {电影:film}.', '(pendukung) xǐ nada 3 + huan netral. x- lidah rata; h- seperti “h” tenggorokan dengan hembusan. 喜欢 + kata kerja / kata benda: 喜欢听歌, 喜欢这个电影.'),
 ('朋友', 'péng you', 'teman', 'kata benda', S('他 是 我 的 朋友 。'), '{他:Dia} {是:adalah} {朋友:teman}{我:ku}.', '(pendukung) péng nada 2 (naik) + you netral. p- berhembus; -eng = “əng”. 朋友 = teman; 和朋友一起 = bersama teman.'),
 ('饭店', 'fàn diàn', 'restoran; hotel', 'kata benda tempat', S('我们 在 饭店 吃 晚饭 。'), '{我们:Kami} {在:di} {饭店:restoran} {吃:makan} {晚饭:makan malam}.', '(pendukung) fàn nada 4 + diàn nada 4. f- bibir bawah-gigi atas; -an berakhir -n; diàn = “dyen”. 饭店 = restoran (juga hotel besar); 在饭店吃饭 = makan di restoran.'),
]
# pasangan bunyi mirip: (judul, [(hz, pinyin, arti, kalimat) x2])
PAIRS = [
 ('唱 chàng vs 请 qǐng', [('唱', 'chàng', 'menyanyi', S('我 想 唱 一 个 歌 。')), ('请', 'qǐng', 'tolong; mengajak', S('请 你 来 吃 饭 。'))]),
 ('听 tīng vs 天 tiān', [('听', 'tīng', 'mendengarkan', S('我 喜欢 听 歌 。')), ('天', 'tiān', 'hari; langit', S('今天 我 不 上课 。'))]),
 ('歌 gē vs 个 gè', [('歌', 'gē', 'lagu', S('我 喜欢 听 歌 。')), ('个', 'gè', 'penghitung umum', S('我 有 一 个 手机 。'))]),
 ('电影 diàn yǐng vs 电视 diàn shì', [('电影', 'diàn yǐng', 'film', S('我 喜欢 看 电影 。')), ('电视', 'diàn shì', 'TV', S('爸爸 在 看 电视 。'))]),
]
PAIR_NOTES = ['唱 (chàng) memakai ch- (lidah menggulung, berhembus kuat) dan -ang, nada 4; 请 (qǐng) memakai q- (lidah rata, bibir tersenyum) dan -ing, nada 3. 唱歌 = menyanyi, 请你 = tolong/silakan kamu.',
              '听 (tīng) berakhir -ing (pangkal lidah naik, tanpa bunyi “a”), 天 (tiān) berakhir -ian (dibaca “tyen”, ujung lidah di gigi atas). Keduanya nada 1. 听歌 = mendengarkan lagu, 今天 = hari ini.',
              '歌 (gē) nada 1 (tinggi datar), 个 (gè) nada 4 (turun, pendek). Bunyinya sama, hanya nada yang membedakan. 听歌 = mendengarkan lagu, 一个 = satu (buah).',
              '电影 (diàn yǐng) dan 电视 (diàn shì) sama-sama mulai dengan diàn; yang berbeda suku kedua: yǐng (nada 3, -ing) lawan shì (nada 4, sh- lidah menggulung). Film = 电影, TV = 电视.']
FITUR = [
 ('Nada 1 (tinggi datar)', '第一声，声音又高又平。', ['歌', '听', '休息'], 'Tinggi dan datar seperti nada panjang “aaa”: 歌 gē, 听 tīng, 休 xiū (pada 休息). Suku kata sesudahnya bisa bernada lain: 息 xi (netral).'),
 ('Nada 2 (naik)', '第二声，声音从低往上升。', ['朋友', '好玩儿', '女朋友'], 'Naik seperti bertanya “hah?”: 朋 péng (pada 朋友), 玩 wán (pada 好玩儿), 朋 péng (pada 女朋友).'),
 ('Nada 3 (rendah)', '第三声，声音很低。', ['电影', '好听', '好看'], 'Rendah dan agak panjang: 影 yǐng, 好 hǎo. Sebelum nada lain, nada 3 cukup turun rendah tanpa naik kembali (nada 3 setengah): 好听 hǎo tīng, 好看 hǎo kàn.'),
 ('Nada 4 (turun)', '第四声，声音从高往下降。', ['唱', '票', '电视'], 'Turun tegas dan pendek: 唱 chàng, 票 piào, 电视 diàn shì (dua nada 4 berurutan; suku kedua lebih pendek).'),
 ('Nada netral', '轻声，又短又轻。', ['休息', '喜欢', '朋友'], 'Suku kata ringan dan pendek, tanpa tanda nada: 休息 xiū xi, 喜欢 xǐ huan, 朋友 péng you.'),
 ('不: bù atau bú', '“不”在第四声前面读第二声。', ['不看', '不唱', '不听'], '不 dasarnya bù (nada 4). Sebelum nada 4 (不看, 不唱) dibaca bú. Sebelum nada 1 (不听) tetap bù.'),
 ('一: yī, yí, yì', '“一”在第四声前读第二声，在第三声前读第四声。', ['一下', '一起', '一个'], '一 dasarnya yī (nada 1). Sebelum nada 4 dibaca yí: 一下 yí xià, 一个 yí gè. Sebelum nada 3 dibaca yì: 一起 yì qǐ (qǐ nada 3).'),
 ('Dua nada 3 berurutan', '两个第三声在一起，第一个读第二声。', ['你好', '很好', '我想'], '你好 ditulis nǐ hǎo, diucapkan ní hǎo; 很好 ditulis hěn hǎo, diucapkan hén hǎo; 我想 ditulis wǒ xiǎng, diucapkan wó xiǎng. Suku pertama naik, suku kedua tetap rendah.'),
 ('ch-, sh- (lidah menggulung) vs q-, x- (lidah rata)', '唱，开始，请，要注意舌头的位置。', ['唱', '开始', '请'], 'Ujung lidah menggulung ke atas: 唱 chàng (ch-, berhembus kuat), 始 shǐ (sh-). Sebaliknya 请 qǐng memakai q- dengan lidah rata dan bibir tersenyum. Jangan campur: chàng bukan “qàng”.'),
 ('Akhiran -ing dan -ang', '听，电影，唱，要注意前后鼻音。', ['听', '电影', '唱'], '-ing: ujung lidah turun, pangkal lidah naik tanpa bunyi a (听 tīng, 影 yǐng). -ang: mulut terbuka lebar, bunyi “a” jelas (唱 chàng). Hati-hati: 听 tīng ≠ 天 tiān (-ian).'),
]
FITUR_EX = {
 '歌': S('我 喜欢 听 歌 。'), '听': S('晚上 我 经常 听 歌 。'), '休息': S('你 累 了 ， 休息 一下 吧 。'), '朋友': S('他 是 我 的 朋友 。'), '好玩儿': S('我 和 朋友 去 玩 ， 真 好玩儿 ！'),
 '女朋友': S('他 有 一 个 女朋友 。'), '电影': S('我 喜欢 看 电影 。'), '好听': S('这个 歌 真 好听 。'), '好看': S('这个 电影 真 好看 ！'), '唱': S('我 想 唱 一 个 歌 。'),
 '票': S('我 买 了 两 个 人 的 票 。'), '电视': S('爸爸 在 看 电视 。'), '喜欢': S('我 喜欢 看 电影 。'), '不看': S('我 不 看 电视 。'), '不唱': S('我 不 唱 歌 。'), '不听': S('我 不 听 歌 。'),
 '一下': S('你 休息 一下 吧 。'), '一起': S('我们 一起 看 电影 。'), '一个': S('我 有 一 个 朋友 。'), '你好': S('老师 ， 你 好 。'), '很好': S('这 个 电影 很 好 。'), '我想': S('我 想 看 电影 。'),
 '开始': S('电影 三 点 开始 。'), '请': S('请 你 来 吃 饭 。'),
}
FITUR_SAY = {'不看': '不看。', '不唱': '不唱。', '不听': '不听。', '你好': '你好。', '很好': '很好。', '我想': '我想。', '一个': '一个。'}
SAYW = {}
FITUR_PY = {'你好': 'nǐ hǎo → ní hǎo', '很好': 'hěn hǎo → hén hǎo', '我想': 'wǒ xiǎng → wó xiǎng', '不看': 'bù kàn → bú kàn', '不唱': 'bù chàng → bú chàng', '不听': 'bù tīng (tetap bù)',
            '一下': 'yí xià', '一起': 'yì qǐ', '一个': 'yí gè'}
