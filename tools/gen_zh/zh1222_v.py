"""Data Vocab-34 (Mandarin HSK 1, Selasa 22 Des 2026): Belajar Mandarin dan Mengenal Tiongkok."""
import zhlib
from zh1222_v_s import *

# (hz, pinyin untuk glyph, arti, kelas, kalimat, terjemahan, catatan bunyi)
V = [
 ('学习', 'xué xí', 'belajar', 'kata kerja', S('我 在 学校 学习 汉语 。'), '{我:Aku} {在:di} {学校:sekolah} {学习:belajar} {汉语:bahasa Mandarin}.', 'xué nada 2 + xí nada 2: dua nada naik berurutan. x- lidah rata, bibir tersenyum; -üe dibaca “yue” singkat. 学习 = belajar (kegiatan); 学 saja = mempelajari: 学汉语. 习 xí sering bernada netral di percakapan cepat, tetapi tulis tetap xué xí.'),
 ('汉语', 'hàn yǔ', 'bahasa Mandarin', 'kata benda', S('你 会 说 汉语 吗 ？'), '{你:Kamu} {会:bisa} {说:berbicara} {汉语:bahasa Mandarin} kah?', 'hàn nada 4 + yǔ nada 3. h- dari tenggorokan dengan hembusan lembut; yǔ: bibir bulat seperti mengucap “yu”, nada rendah. 汉语 = bahasa Mandarin (bahasa orang Han), sering dipakai di sekolah dan kelas bahasa. 会说汉语 = bisa berbicara bahasa Mandarin.'),
 ('中文', 'zhōng wén', 'bahasa Mandarin; bahasa Tionghoa', 'kata benda', S('他 的 中文 很 好 。'), '{他:Dia} punya {中文:bahasa Mandarin} yang {很:sangat} {好:baik}.', 'zhōng nada 1 + wén nada 2. zh- lidah menggulung, tanpa hembusan; -ong berakhir -ng; w- bibir bulat. 中文 = bahasa Tionghoa secara umum (lisan dan tulisan); 汉语 dan 中文 sama-sama dipakai untuk “bahasa Mandarin”.'),
 ('中国', 'zhōng guó', 'Tiongkok; Cina', 'kata benda (nama negara)', S('中国 非常 大 。'), '{中国:Tiongkok} {非常:sangat} {大:besar}.', 'zhōng nada 1 + guó nada 2. g- tanpa hembusan; -uo = “uo”. 中国 = Tiongkok; 中 = tengah, 国 = negara. 中国人 = orang Tiongkok; 我是中国人 = aku orang Tiongkok.'),
 ('国', 'guó', 'negara', 'kata benda', S('你 是 哪 国 人 ？'), '{你:Kamu} {是:adalah} {哪:mana} {国:negara} {人:orang}?', 'guó nada 2 (naik). g- tanpa hembusan; -uo = “uo”. 国 = negara; 哪国人 = orang dari negara mana. Hanzinya kotak 囗 berisi 玉 (batu giok). Dalam kata 中国, 国 dibaca penuh guó.'),
 ('年', 'nián', 'tahun', 'kata benda; penggolong waktu', S('我 学习 汉语 一|yì 年 了 。'), '{我:Aku} {学习:belajar} {汉语:bahasa Mandarin} {一:satu} {年:tahun} sudah.', 'nián nada 2 (naik). n- ujung lidah di gusi atas; -ian = “yen”. 年 = tahun: 一年 (satu tahun), 两年 (dua tahun). 一 sebelum nada 2 dibaca yì: yì nián.'),
 ('去年', 'qù nián', 'tahun lalu', 'kata waktu', S('去年 我 在 学校 。'), '{去年:Tahun lalu} {我:aku} {在:di} {学校:sekolah}.', 'qù nada 4 + nián nada 2. q- lidah rata, bibir tersenyum, dengan hembusan; -ü bibir bulat. 去 = pergi, 年 = tahun: “tahun yang pergi” = tahun lalu. Kata waktu ditaruh di depan kalimat atau sebelum kata kerja.'),
 ('今年', 'jīn nián', 'tahun ini', 'kata waktu', S('今年 我 二 十 岁 。'), '{今年:Tahun ini} {我:aku} {二:dua} {十:puluh} {岁:tahun}.', 'jīn nada 1 + nián nada 2. j- bibir tersenyum, tanpa hembusan; -in berakhir -n (bukan -ng). 今年 = tahun ini; 今天 = hari ini. Bandingkan 明年 míng nián: míng berakhir -ng.'),
 ('明年', 'míng nián', 'tahun depan', 'kata waktu', S('明年 我 想 去 中国 。'), '{明年:Tahun depan} {我:aku} {想:ingin} {去:pergi} {中国:Tiongkok}.', 'míng nada 2 + nián nada 2: dua nada naik. m- bibir rapat; -ing berakhir -ng. 明年 = tahun depan; 明天 = besok. Urutan: 去年 → 今年 → 明年.'),
 ('知道', 'zhī dao', 'tahu', 'kata kerja', S('我 知道 她 的 名字 。'), '{我:Aku} {知道:tahu} {她:dia} punya {名字:nama}.', 'zhī nada 1 + dao netral. zh- lidah menggulung, tanpa hembusan; dao ringan dan pendek. 知道 = tahu; negatif 不知道 (tidak tahu). Tanya: 你知道吗？'),
 ('觉得', 'jué de', 'merasa; menurutku', 'kata kerja', S('我 觉得 汉语 很 好玩儿 。'), '{我:Aku} {觉得:merasa} {汉语:bahasa Mandarin} {很:sangat} {好玩儿:menyenangkan}.', 'jué nada 2 + de netral. j- bibir tersenyum; -üe dibaca “yue” singkat. 觉得 = merasa atau menurutku, untuk menyatakan pendapat: 我觉得……. Di kelas Mandarin 觉得 sering dipasang dengan 很 atau 非常.'),
 ('非常', 'fēi cháng', 'sangat; sekali', 'kata keterangan', S('今天 天气 非常 好 。'), '{今天:Hari ini} {天气:cuaca} {非常:sangat} {好:baik}.', 'fēi nada 1 + cháng nada 2. f- gigi atas pada bibir bawah; -ei = “ei”; ch- lidah menggulung dengan hembusan; -ang berakhir -ng. 非常 = sangat (lebih kuat daripada 很), ditaruh sebelum kata sifat.'),
 ('看见', 'kàn jiàn', 'melihat; terlihat', 'kata kerja', S('我 看见 他 了 。'), '{我:Aku} {看见:melihat} {他:dia} sudah.', 'kàn nada 4 + jiàn nada 4: dua nada turun. k- hembusan kuat; j- bibir tersenyum, tanpa hembusan; -ian = “yen”. 看见 = melihat dan hasilnya terlihat; 听见 = mendengar. Negatif: 没有看见.'),
 ('一些', 'yì xiē', 'beberapa; sedikit', 'kata bilangan', S('我 知道 一些 汉字 。'), '{我:Aku} {知道:tahu} {一些:beberapa} {汉字:aksara Han}.', 'yì nada 4 + xiē nada 1. 一 sebelum nada 1 dibaca yì (nada 4). x- lidah rata, bibir tersenyum; -ie = “ye”. 一些 = beberapa; jumlah tak tentu dan sedikit. Sebelum kata benda: 一些书, 一些汉字.'),
 ('少', 'shǎo', 'sedikit', 'kata sifat', S('这里 的 人 很 少 。'), '{这里:Di sini} orang {很:sangat} {少:sedikit}.', 'shǎo nada 3 (rendah). sh- lidah menggulung; -ao = “au”. 少 = sedikit, lawan 多 (banyak). 很少 dibaca hén shǎo (dua nada 3 berurutan; yang pertama naik). 少 (shǎo) beda dari 小 (xiǎo) pada sh- dan x-.'),
 # pendukung (sudah diajarkan)
 ('汉字', 'hàn zì', 'aksara Han; huruf Mandarin', 'kata benda', S('我 会 写 一些 汉字 。'), '{我:Aku} {会:bisa} {写:menulis} {一些:beberapa} {汉字:aksara Han}.', '(pendukung) hàn nada 4 + zì nada 4. h- tenggorokan; z- lidah rata tanpa hembusan, vokal -i dibaca tanpa bibir bulat. 汉字 = aksara Han; 字 = huruf. 写汉字 = menulis aksara Han.'),
 ('写', 'xiě', 'menulis', 'kata kerja', S('请 写 你 的 名字 。'), '{请:Silakan} {写:menulis} {你:kamu} punya {名字:nama}.', '(pendukung) xiě nada 3 (rendah). x- lidah rata, bibir tersenyum; -ie = “ye”. 写 = menulis; 读 (dú) = membaca. 写名字 = menulis nama.'),
 ('朋友', 'péng you', 'teman', 'kata benda', S('我 有 一 个 中国 朋友 。'), '{我:Aku} {有:punya} {一:satu} {个:orang} {中国:Tiongkok} {朋友:teman}.', '(pendukung) péng nada 2 + you netral. p- hembusan kuat; -eng berakhir -ng. 朋友 = teman; 中国朋友 = teman Tiongkok.'),
 ('认识', 'rèn shi', 'berkenalan; mengenal', 'kata kerja', S('认识 你 ， 我 很 高兴 。'), '{认识:Mengenal} {你:kamu}, {我:aku} {很:sangat} {高兴:senang}.', '(pendukung) rèn nada 4 + shi netral. r- lidah menggulung (mirip “z” Prancis); -en berakhir -n. 认识 = berkenalan; 认识你很高兴 = senang berkenalan.'),
]
# pasangan bunyi mirip: (judul, [(hz, pinyin, arti, kalimat) x2])
PAIRS = [
 ('学 xué vs 写 xiě', [('学习', 'xué xí', 'belajar', S('我 在 学校 学习 汉语 。')), ('写', 'xiě', 'menulis', S('请 写 你 的 名字 。'))]),
 ('看见 kàn jiàn vs 听见 tīng jiàn', [('看见', 'kàn jiàn', 'melihat', S('我 看见 他 了 。')), ('听见', 'tīng jiàn', 'mendengar', S('我 没有 听见 。'))]),
 ('少 shǎo vs 小 xiǎo', [('少', 'shǎo', 'sedikit', S('这里 的 人 很 少 。')), ('小', 'xiǎo', 'kecil', S('她 的 手机 很 小 。'))]),
 ('年 nián vs 您 nín', [('年', 'nián', 'tahun', S('我 学习 汉语 一|yì 年 了 。')), ('您', 'nín', 'Anda (sopan)', S('老师 ， 您 好 ！'))]),
]
PAIR_NOTES = ['学 (xué, nada 2, -üe) dan 写 (xiě, nada 3, -ie) sama-sama diawali x-. Bedakan vokal dan nada: xué naik dengan bunyi “yue”, xiě turun-naik rendah dengan bunyi “ye”. 学习 = belajar, 写 = menulis.',
              '看见 (kàn jiàn) dan 听见 (tīng jiàn) sama-sama berakhir jiàn. Bedanya suku pertama: kàn (k-, nada 4) lawan tīng (t-, nada 1, -ing). 看见 = melihat, 听见 = mendengar.',
              '少 (shǎo, nada 3, sh- menggulung) dan 小 (xiǎo, nada 3, x- lidah rata) sama-sama bernada 3. Bedanya di awal: sh- lawan x-. 少 = sedikit, 小 = kecil.',
              '年 (nián, -ian) dan 您 (nín, -in) sama-sama bernada 2 dan berakhir -n. Bedanya vokal: nián = “nyen”, nín = “nin”. 年 = tahun, 您 = Anda (sopan).']
FITUR = [
 ('Nada 1 (tinggi datar)', '第一声，声音又高又平。', ['中国', '知道', '今年'], 'Tinggi dan datar seperti nada panjang “aaa”: 中 zhōng, 知 zhī, 今 jīn. Pada 中国 nada 1 diikuti nada 2; pada 今年 nada 1 diikuti nada 2: tahan dulu tinggi, lalu naik.'),
 ('Nada 2 (naik)', '第二声，声音从低往上升。', ['明年', '学习', '国'], 'Naik seperti bertanya “hah?”: 明 míng, 年 nián, 学 xué, 习 xí, 国 guó. Dua nada 2 berurutan (明年, 学习): naik, lalu naik lagi dari titik rendah.'),
 ('Nada 3 (rendah)', '第三声，声音很低。', ['少', '汉语', '写'], 'Rendah dan agak panjang: 少 shǎo, 语 yǔ, 写 xiě. Di akhir kalimat boleh naik tipis; di depan nada lain cukup rendah saja.'),
 ('Nada 4 (turun)', '第四声，声音从高往下降。', ['去年', '看见', '觉得'], 'Turun tegas dan cepat: 去 qù, 看 kàn, 见 jiàn, 觉 jué. Dua nada 4 berurutan (看见): turun, turun lagi, masing-masing pendek.'),
 ('Nada netral', '轻声，又短又轻。', ['知道', '觉得', '朋友'], 'Suku kata ringan dan pendek, tanpa tanda nada: 知道 zhī dao, 觉得 jué de, 朋友 péng you. Suku netral tidak diberi nada sendiri.'),
 ('Dua nada 3 berurutan', '两个第三声在一起，第一个读第二声。', ['很少', '你好'], '很少 ditulis hěn shǎo, diucapkan hén shǎo; 你好 ditulis nǐ hǎo, diucapkan ní hǎo. Suku pertama naik, suku kedua tetap rendah.'),
 ('x- (lidah rata) dan sh- (menggulung)', '学习，写，少，舌头的位置不一样。', ['学习', '写', '少'], 'x- (学 xué, 写 xiě): lidah rata di belakang gigi bawah, bibir tersenyum. sh- (少 shǎo): lidah menggulung ke atas. Jangan ucapkan 少 sebagai “siao”.'),
 ('zh- (menggulung) dan z- (rata)', '中文，知道，汉字，舌头的位置不一样。', ['中文', '知道', '汉字'], 'zh- (中 zhōng, 知 zhī): ujung lidah menggulung dan menyentuh langit-langit. z- (字 zì): ujung lidah rata di belakang gigi atas. Keduanya tanpa hembusan.'),
 ('Akhiran -n dan -ng', '今年，明年，非常，最后的声音不一样。', ['今年', '明年', '非常'], '-n: ujung lidah menyentuh gusi atas (今 jīn, 年 nián). -ng: pangkal lidah ke belakang, mulut tetap terbuka (明 míng, 常 cháng). Dengarkan akhir tiap suku kata.'),
 ('Perubahan nada 一', '一些，一年，一个，“一”的声调会变。', ['一些', '一年', '一个'], '一 dibaca yī sendirian. Sebelum nada 1, 2, 3 menjadi yì (nada 4): 一些 yì xiē, 一年 yì nián. Sebelum nada 4 menjadi yí (nada 2): 一个 yí ge.'),
]
FITUR_EX = {
 '中国': S('中国 非常 大 。'), '知道': S('我 知道 她 的 名字 。'), '今年': S('今年 我 二 十 岁 。'), '明年': S('明年 我 想 去 中国 。'), '学习': S('我 在 学校 学习 汉语 。'), '国': S('你 是 哪 国 人 ？'),
 '少': S('这里 的 人 很 少 。'), '汉语': S('你 会 说 汉语 吗 ？'), '写': S('请 写 你 的 名字 。'), '去年': S('去年 我 在 学校 。'), '看见': S('我 看见 他 了 。'), '觉得': S('我 觉得 汉语 很 好玩儿 。'),
 '朋友': S('我 有 一 个 中国 朋友 。'), '很少': S('这里 的 人 很 少 。'), '你好': S('老师 ， 你 好 。'), '中文': S('他 的 中文 很 好 。'), '汉字': S('我 会 写 一些 汉字 。'),
 '非常': S('今天 天气 非常 好 。'), '一些': S('我 知道 一些 汉字 。'), '一年': S('我 学习 汉语 一|yì 年 了 。'), '一个': S('我 有 一 个 朋友 。'),
}
FITUR_SAY = {'很少': '很少。', '一年': '一年。', '一个': '一个。'}
SAYW = {}
FITUR_PY = {'很少': 'hěn shǎo → hén shǎo', '你好': 'nǐ hǎo → ní hǎo', '一些': 'yī xiē → yì xiē', '一年': 'yī nián → yì nián', '一个': 'yī gè → yí ge'}
