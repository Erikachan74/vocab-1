"""Data Vocab-36 (Mandarin HSK 1, Rabu 23 Des 2026): Ulang Tahun, Hadiah, dan Hari Raya."""
import zhlib
from zh1223_v_s import *

# (hz, pinyin untuk glyph, arti, kelas, kalimat, terjemahan, catatan bunyi)
V = [
 ('生日', 'shēng rì', 'ulang tahun', 'kata benda (HSK 2, kata baru)', S('今天 是 我 的 生日 。'), '{今天:Hari ini} {是:adalah} {我:aku} punya {生日:hari ulang tahun}.', 'shēng nada 1 + rì nada 4. sh- lidah menggulung; -eng berakhir -ng; r- lidah menggulung tanpa getar. 生 = lahir, 日 = hari: 生日 = hari lahir. 你的生日是几月几号？ = ulang tahunmu tanggal berapa?'),
 ('快乐', 'kuài lè', 'bahagia; riang', 'kata sifat (HSK 2, kata baru)', S('生日 快乐 ！'), '{生日:Ulang tahun} {快乐:bahagia}! (= Selamat ulang tahun!)', 'kuài nada 4 + lè nada 4: dua nada turun. k- berhembus kuat; -uai = “uai”. 乐 di sini dibaca lè (bukan yuè seperti pada 音乐). 生日快乐！ = Selamat ulang tahun! Juga 新年快乐 (tahun baru) pada level berikutnya.'),
 ('过', 'guò', 'merayakan; melewati', 'kata kerja (HSK 2, kata baru)', S('我们 在 家 过 生日 。'), '{我们:Kami} {在:di} {家:rumah} {过:merayakan} {生日:ulang tahun}.', 'guò nada 4 (turun). g- tanpa hembusan; -uo = “uo”. 过 + 生日 = merayakan ulang tahun. 过 dipakai untuk “melewati” hari atau waktu: 过年 = melewati/merayakan tahun baru.'),
 ('送', 'sòng', 'memberi (hadiah); mengantar', 'kata kerja (HSK 2, kata baru)', S('爸爸 送 我 一 本 书 。'), '{爸爸:Ayah} {送:memberi} {我:aku} {一:satu} {本:eksemplar} {书:buku}.', 'sòng nada 4 (turun). s- lidah rata di belakang gigi (bukan sh-); -ong berakhir -ng. 送 = memberi sebagai hadiah atau mengantar: 送你花 = kuberi bunga; 送你回家 = kuantar kamu pulang. Bedakan dari 给 yang dipakai pada penerima: 给你.'),
 ('花', 'huā', 'bunga', 'kata benda (HSK 2, kata baru)', S('我 给 妈妈 买 花 。'), '{我:Aku} {给:untuk} {妈妈:Ibu} {买:membeli} {花:bunga}.', 'huā nada 1 (tinggi datar). h- dari tenggorokan; -ua = “wa”. 花 = bunga (juga bisa berarti “menghabiskan” uang atau waktu, tetapi hari ini artinya bunga). 送花 = memberi bunga; 买花 = membeli bunga.'),
 ('过年', 'guò nián', 'merayakan Tahun Baru Imlek', 'kata kerja (HSK 2, kata baru)', S('过年 的 时候 ， 我们 吃 饺子 。'), 'Saat {过年:merayakan Tahun Baru Imlek}, {我们:kami} {吃:makan} {饺子:pangsit}.', 'guò nada 4 + nián nada 2. g- tanpa hembusan; nián = “nyen”. 过年 = merayakan Tahun Baru Imlek (春节 Chūn Jié, nama resminya, baru muncul di level yang lebih tinggi). Tradisi: makan 饺子 (pangsit), memberi hadiah, berkumpul bersama keluarga.'),
 ('日', 'rì', 'hari; tanggal (bentuk tulis)', 'kata benda', S('今天 是 十 二 月 二 十 三 日 。'), '{今天:Hari ini} {是:adalah} tanggal 23 Desember ({日:tanggal, bentuk tulis}).', 'rì nada 4 (turun). r- lidah menggulung tanpa getar, dibaca pendek. 日 = hari atau tanggal dalam tulisan formal; dalam lisan memakai 号 hào: 二十三号. 生日 = hari lahir. 星期日 = hari Minggu (bentuk tulis).'),
 ('说', 'shuō', 'berkata; berbicara', 'kata kerja', S('她 说 ： “ 谢谢 ！ ”'), '{她:Dia} {说:berkata}: “{谢谢:Terima kasih}!”', 'shuō nada 1 (tinggi datar). sh- lidah menggulung; -uo = “uo”. 说 = berkata atau berbicara: 说汉语 = berbicara bahasa Mandarin; 她说…… = dia berkata ……. Tanda titik dua dan kutip dipakai untuk kutipan langsung.'),
 ('女朋友', 'nǚ péng you', 'pacar (perempuan)', 'kata benda', S('他 的 女朋友 很 漂亮 。'), '{他:Dia} punya {女朋友:pacar perempuan} yang {很:sangat} {漂亮:cantik}.', 'nǚ nada 3 + péng nada 2 + you netral. 女 memakai ü (bibir bulat seperti “yu”), nada rendah. 女朋友 = pacar perempuan; 女 = perempuan, 朋友 = teman. Sering diperpendek dalam lisan menjadi “女朋友” saja tanpa kata ganti.'),
 ('男朋友', 'nán péng you', 'pacar (laki-laki)', 'kata benda', S('男朋友 送 她 花 。'), '{男朋友:Pacar laki-lakinya} {送:memberi} {她:dia} {花:bunga}.', 'nán nada 2 + péng nada 2 + you netral. n- ujung lidah di gusi atas; -an berakhir -n. 男朋友 = pacar laki-laki; 男 = laki-laki. Bedakan nán (男, laki-laki) dari nǚ (女, perempuan).'),
 ('面条儿', 'miàn tiáo r', 'mi (mi panjang umur)', 'kata benda', S('过 生日 的 时候 ， 我 爱 吃 面条儿 。'), '{过:Merayakan} {生日:ulang tahun}, {我:aku} {爱:suka} {吃:makan} {面条儿:mi}.', 'miàn nada 4 + tiáo nada 2 + r (erhua). m- bibir rapat; -ian = “yen”; t- hembusan. Erhua 儿 hanya menambah warna “r” pada akhir tiáo: tiáor. Mi panjang melambangkan umur panjang; saat ulang tahun orang Tionghoa sering makan 面条儿 (“mi umur panjang”).'),
 ('不客气', 'bú kè qi', 'sama-sama; jangan sungkan', 'ungkapan', S('谢谢 ！ 不客气 。'), '{谢谢:Terima kasih}! {不客气:Sama-sama}.', 'bú nada 2 + kè nada 4 + qi netral. 不 dasarnya bù (nada 4) tetapi sebelum nada 4 dibaca bú. kè: k- hembusan kuat. qi ringan dan pendek. 不客气 = jawaban sopan untuk 谢谢: “jangan sungkan”.'),
 ('下', 'xià', 'berikutnya; turun', 'kata bantu waktu', S('下 个 月 五 号 是 我 的 生日 。'), '{下:Bulan depan}, tanggal 5, {是:adalah} {我:aku} punya {生日:ulang tahun}.', 'xià nada 4 (turun). x- lidah rata, bibir tersenyum; -ia = “ya”. 下 + 个 + 月/星期 = bulan/minggu depan: 下个月, 下个星期. Lawannya 上 (shàng) = yang lalu: 上个月. 下 juga berarti “turun” (下课, 下班).'),
 ('大', 'dà', 'besar; tua (umur)', 'kata sifat', S('你 今年 多 大 ？'), '{你:Kamu} {今年:tahun ini} {多:berapa} {大:besar (umur)}?', 'dà nada 4 (turun). d- tanpa hembusan; vokal a terbuka lebar. 大 = besar dan juga “tua” dalam umur: 你今年多大？ = kamu tahun ini umur berapa? (untuk anak muda atau seusia; kepada yang dihormati: 您多大年纪).'),
 ('再', 'zài', 'lagi; lalu', 'kata keterangan', S('明年 我们 再 去 中国 。'), '{明年:Tahun depan} {我们:kita} {再:lagi} {去:pergi} {中国:Tiongkok}.', 'zài nada 4 (turun). z- lidah rata, tanpa hembusan; -ai = “ai”. 再 = lagi (untuk tindakan yang belum terjadi, ditaruh sebelum kata kerja): 再说一次; 再见 = sampai jumpa lagi. Bunyi sama persis dengan 在 (zài, berada di), tetapi hanzi dan arti berbeda.'),
 # pendukung (sudah diajarkan)
 ('买', 'mǎi', 'membeli', 'kata kerja', S('她 在 商店 买 花 。'), '{她:Dia} {在:di} {商店:toko} {买:membeli} {花:bunga}.', '(pendukung) mǎi nada 3 (rendah). m- bibir rapat; -ai = “ai”. 买 = membeli; bedakan dari 卖 mài (menjual, nada 4). 买花 = membeli bunga.'),
 ('给', 'gěi', 'memberi; untuk', 'kata kerja / kata depan', S('这 是 给 你 的 。'), '{这:Ini} {是:adalah} {给:untuk} {你:kamu}.', '(pendukung) gěi nada 3 (rendah). g- tanpa hembusan; -ei = “ei”. 给 = memberi atau “untuk” penerima: 给你 = untukmu. 这是给你的 = ini untukmu.'),
 ('谢谢', 'xiè xie', 'terima kasih', 'ungkapan', S('谢谢 你 的 花 ！'), '{谢谢:Terima kasih} atas {花:bunga} {你:darimu}!', '(pendukung) xiè nada 4 + xie netral. x- lidah rata, bibir tersenyum; -ie = “ye”. Suku kedua ringan dan pendek. 谢谢 + 你 = terima kasih (padamu).'),
 ('喜欢', 'xǐ huan', 'suka', 'kata kerja', S('我 很 喜欢 这些 花 。'), '{我:Aku} {很:sangat} {喜欢:suka} {花:bunga-bunga} {这些:ini}.', '(pendukung) xǐ nada 3 + huan netral. x- lidah rata, bibir tersenyum; h- dari tenggorokan. 喜欢 = suka; 很喜欢 = sangat suka. Dipakai juga untuk hadiah: 我很喜欢这个 = aku sangat suka ini.'),
]
# pasangan bunyi mirip: (judul, [(hz, pinyin, arti, kalimat) x2])
PAIRS = [
 ('送 sòng vs 说 shuō', [('送', 'sòng', 'memberi', S('爸爸 送 我 一 本 书 。')), ('说', 'shuō', 'berkata', S('她 说 ： “ 谢谢 ！ ”'))]),
 ('过 guò vs 国 guó', [('过', 'guò', 'merayakan', S('我们 在 家 过 生日 。')), ('国', 'guó', 'negara', S('你 是 哪 国 人 ？'))]),
 ('大 dà vs 太 tài', [('大', 'dà', 'besar; umur', S('你 今年 多 大 ？')), ('太', 'tài', 'terlalu', S('这 个 太 贵 了 。'))]),
 ('再 zài vs 在 zài', [('再', 'zài', 'lagi', S('明年 我们 再 去 中国 。')), ('在', 'zài', 'di; sedang', S('我 在 家 。'))]),
]
PAIR_NOTES = ['送 (sòng, s- lidah rata) dan 说 (shuō, sh- lidah menggulung): nadanya berbeda (4 lawan 1) dan vokalnya juga (-ong lawan -uo). 送 = memberi, 说 = berkata.',
              '过 (guò, nada 4) dan 国 (guó, nada 2) bunyinya sama, hanya nadanya yang berbeda: turun lawan naik. 过 = merayakan/melewati, 国 = negara.',
              '大 (dà, d- tanpa hembusan) dan 太 (tài, t- dengan hembusan) berbeda di awal: d- lawan t-, dan vokal akhirnya (-a lawan -ai). 大 = besar/umur, 太 = terlalu.',
              '再 (zài, lagi) dan 在 (zài, di/sedang) dibaca persis sama: z- + ai + nada 4. Bedakan lewat hanzi dan konteks: 再 sebelum kata kerja untuk “lagi” (再去), 在 sebelum tempat (在家).']
FITUR = [
 ('Nada 1 (tinggi datar)', '第一声，声音又高又平。', ['花', '说', '生日'], 'Tinggi dan datar seperti nada panjang “aaa”: 花 huā, 说 shuō, 生 shēng. Pada 生日, nada 1 pada 生 lalu turun tegas pada 日 rì.'),
 ('Nada 2 (naik)', '第二声，声音从低往上升。', ['男朋友', '过年', '面条儿'], 'Naik seperti bertanya “hah?”: 男 nán, 朋 péng, 年 nián, 条 tiáo. Pada 男朋友, dua nada naik berurutan lalu suku netral you.'),
 ('Nada 3 (rendah)', '第三声，声音很低。', ['女朋友', '买', '喜欢'], 'Rendah dan agak panjang: 女 nǚ, 买 mǎi, 喜 xǐ. 女 memakai ü (bibir bulat seperti mengucap “yu”); jangan mengucapkannya “nu”.'),
 ('Nada 4 (turun)', '第四声，声音从高往下降。', ['快乐', '送', '大'], 'Turun tegas dan pendek: 快 kuài, 乐 lè, 送 sòng, 大 dà. Pada 快乐, dua nada turun berurutan, masing-masing pendek.'),
 ('Nada netral', '轻声，又短又轻。', ['不客气', '谢谢', '喜欢'], 'Suku kata ringan dan pendek, tanpa tanda nada: 不客气 bú kè qi, 谢谢 xiè xie, 喜欢 xǐ huan. Suku netral tidak diberi nada sendiri.'),
 ('不 berubah nada: bù menjadi bú', '“不”在第四声前面读第二声。', ['不客气', '不是', '不好'], '不 dasarnya bù (nada 4). Sebelum nada 4 (不客气, 不是) dibaca bú (nada 2). Sebelum nada 3 (不好) tetap bù.'),
 ('Dua nada 3 berurutan', '两个第三声在一起，第一个读第二声。', ['你好', '很好'], '你好 ditulis nǐ hǎo, diucapkan ní hǎo; 很好 ditulis hěn hǎo, diucapkan hén hǎo. Suku pertama naik, suku kedua tetap rendah.'),
 ('s- (rata) dan sh- (menggulung)', '送，说，生日，舌头的位置不一样。', ['送', '说', '生日'], 's- (送 sòng): ujung lidah rata di belakang gigi bawah. sh- (说 shuō, 生 shēng): ujung lidah menggulung ke atas. Jangan menyamakan 送 dengan 说.'),
 ('g- (tanpa hembusan), k- (berhembus), h- (tenggorokan)', '过，快乐，花，开头的声音不一样。', ['过', '快乐', '花'], 'g- (过 guò): tanpa hembusan. k- (快 kuài): hembusan kuat, kertas di depan mulut bergerak. h- (花 huā): udara dari tenggorokan, lembut.'),
 ('r- (日) dan erhua 儿', '日，面条儿，卷舌音。', ['日', '面条儿', '生日'], 'r- (日 rì): lidah menggulung tanpa getar, dibaca pendek. Erhua 儿 pada 面条儿 hanya menambah warna “r” pada akhir tiáo: tiáor.'),
]
FITUR_EX = {
 '花': S('我 给 妈妈 买 花 。'), '说': S('她 说 ： “ 谢谢 ！ ”'), '生日': S('今天 是 我 的 生日 。'), '男朋友': S('男朋友 送 她 花 。'), '过年': S('过年 的 时候 ， 我们 吃 饺子 。'),
 '面条儿': S('过 生日 的 时候 ， 我 爱 吃 面条儿 。'), '女朋友': S('他 的 女朋友 很 漂亮 。'), '买': S('她 在 商店 买 花 。'), '喜欢': S('我 很 喜欢 这些 花 。'),
 '快乐': S('生日 快乐 ！'), '送': S('爸爸 送 我 一 本 书 。'), '大': S('你 今年 多 大 ？'), '不客气': S('谢谢 ！ 不客气 。'), '谢谢': S('谢谢 你 的 花 ！'),
 '不是': S('这 不 是 我 的 书 。'), '不好': S('今天 天气 不 好 。'), '你好': S('老师 ， 你 好 。'), '很好': S('今天 天气 很 好 。'), '日': S('今天 是 十 二 月 二 十 三 日 。'),
 '过': S('我们 在 家 过 生日 。'),
}
FITUR_SAY = {'很好': '很好。', '不是': '不是。', '不好': '不好。', '你好': '你好。'}
SAYW = {}
FITUR_PY = {'你好': 'nǐ hǎo → ní hǎo', '很好': 'hěn hǎo → hén hǎo', '不客气': 'bù kè qi → bú kè qi', '不是': 'bù shì → bú shì', '不好': 'bù hǎo (tetap bù)'}
