"""Data Vocab-22 (Mandarin HSK 1, Senin 14 Des 2026): Kesehatan, ke dokter dan sakit."""
import zhlib
from zh1214_s import *

# (hz, pinyin untuk glyph, arti, kelas, kalimat, terjemahan, catatan bunyi)
V = [
 ('医院', 'yī yuàn', 'rumah sakit', 'kata benda', S('我 想 去 医院 。'), '{我:Aku} {想:ingin} {去:pergi} ke {医院:rumah sakit}.', 'yī nada 1 (tinggi datar), yuàn nada 4 (turun tegas). yuan = “yu” dengan bibir bulat (seperti menyebut “i” sambil memonyongkan bibir) lalu “an”. 医院 = rumah sakit; juga dipakai untuk klinik besar.'),
 ('医生', 'yī shēng', 'dokter', 'kata benda', S('医生 说 我 没事 。'), '{医生:Dokter} {说:berkata} {我:aku} {没事:baik-baik saja}.', 'yī nada 1 + shēng nada 1: dua nada tinggi datar berurutan. sh- lidah menggulung (seperti “sy” tebal); -eng diakhiri -ng. Jangan tertukar dengan 先生 xiān sheng (tuan; suami).'),
 ('病', 'bìng', 'sakit; penyakit', 'kata benda', S('她 的 病 好 了 。'), '{她:Dia} sudah {好:sembuh} dari {病:sakitnya}.', 'bìng nada 4 (turun tegas); b- tanpa hembusan, -ing diakhiri -ng. 病 = penyakit; dalam kalimat dibuat kata kerja lewat 生病 (jatuh sakit) dan 看病 (berobat).'),
 ('生病', 'shēng bìng', 'jatuh sakit', 'kata kerja', S('我 昨天 生病 了 。'), '{我:Aku} {昨天:kemarin} {生病:jatuh sakit}.', 'shēng nada 1 lalu bìng nada 4: tinggi datar lalu turun. 生病 termasuk kata kerja “terpisah” (离合词, 生 + 病): tidak diikuti benda langsung. 了 menandai keadaan baru: 我生病了.'),
 ('看病', 'kàn bìng', 'berobat; periksa ke dokter', 'kata kerja', S('我 今天 去 医院 看病 。'), '{我:Aku} {今天:hari ini} {去:pergi} ke {医院:rumah sakit} {看病:berobat}.', 'kàn nada 4 + bìng nada 4: dua nada turun berurutan, yang kedua lebih pendek. 看病 = pergi berobat (bukan sekadar “melihat penyakit”); juga 离合词, jadi tidak ditambah benda: 去医院看病.'),
 ('休息', 'xiū xi', 'istirahat', 'kata kerja', S('你 休息 一下 吧 。'), '{你:Kamu} {休息:istirahat} {一下:sebentar} ya.', 'xiū nada 1, xi netral (pendek dan ringan). x- lidah rata dengan bibir tersenyum, desis tipis; bukan sh-. 休息一下 = istirahat sebentar.'),
 ('睡觉', 'shuì jiào', 'tidur', 'kata kerja', S('他 现在 在 睡觉 。'), '{他:Dia} {现在:sekarang} {在:sedang} {睡觉:tidur}.', 'shuì nada 4 + jiào nada 4. Di sini 觉 dibaca jiào (bukan jué seperti 觉得). sh- menggulung. 睡觉 juga 离合词: tidak diikuti benda langsung.'),
 ('没事', 'méi shì', 'tidak apa-apa; baik-baik saja', 'ungkapan', S('我 没事 ， 谢谢 。'), '{我:Aku} {没事:baik-baik saja}, {谢谢:terima kasih}.', 'méi nada 2 (naik) + shì nada 4 (turun). 没事 = tidak ada masalah; dipakai menenangkan orang atau menjawab “kamu tidak apa-apa?”. Lebih santai daripada 没关系.'),
 ('没关系', 'méi guān xi', 'tidak apa-apa; tidak masalah', 'ungkapan', S('没关系 ， 请 坐 。'), '{没关系:Tidak apa-apa}, {请:silakan} {坐:duduk}.', 'méi nada 2, guān nada 1, xi netral. 没关系 = jawaban sopan atas permintaan maaf (“tidak masalah”). Netral dan agak lebih resmi daripada 没事.'),
 ('对不起', 'duì bu qǐ', 'maaf', 'ungkapan', S('对不起 ， 我 来 晚 了 。'), '{对不起:Maaf}, {我:aku} {来:datang} {晚:terlambat}.', 'duì nada 4, bu netral (pendek, ringan), qǐ nada 3. Suku bu pada 对不起 tidak berubah menjadi bú; itu hanya untuk 不 sebagai kata sendiri (不要 bú yào). Dipakai saat salah atau merepotkan orang.'),
 ('热', 'rè', 'panas; kepanasan', 'kata sifat', S('今天 很 热 ， 你 多 喝 水 。'), '{今天:Hari ini} {很:sangat} {热:panas}, {你:kamu} {多:banyaklah} {喝:minum} {水:air}.', 'rè nada 4. r- lidah menggulung tanpa getar (bukan “l” dan bukan r Indonesia yang bergetar). 热 untuk cuaca dan suhu badan: 我很热 = aku kepanasan.'),
 ('冷', 'lěng', 'dingin; kedinginan', 'kata sifat', S('外边 很 冷 ， 你 回 家 吧 。'), '{外边:Di luar} {很:sangat} {冷:dingin}, {你:kamu} {回:pulang} ke {家:rumah} ya.', 'lěng nada 3 (rendah, turun lalu naik tipis). l- ujung lidah di gusi atas; -eng diakhiri -ng. Lawan 热 rè.'),
 ('打电话', 'dǎ diàn huà', 'menelepon', 'kata kerja', S('我 想 打电话 问 医生 。'), '{我:Aku} {想:ingin} {打电话:menelepon} {问:bertanya kepada} {医生:dokter}.', 'dǎ nada 3, diàn nada 4, huà nada 4. 打 di sini “melakukan”, bukan “memukul”; 打电话 juga 离合词 dan tidak diikuti benda langsung (menelepon dokter: 给医生打电话 muncul di level berikutnya).'),
 ('有点儿', 'yǒu diǎn r', 'agak (biasanya hal kurang enak)', 'kata keterangan', S('我 有点儿 热 。'), '{我:Aku} {有点儿:agak} {热:kepanasan}.', 'yǒu + diǎnr: dua nada 3 berurutan, jadi yǒu naik menjadi yóu. 有点儿 + kata sifat = agak …, sering untuk hal yang kurang enak (有点儿冷, 有点儿贵). Beda dari kata sifat + 一点儿 (sedikit lebih …).'),
 ('水', 'shuǐ', 'air', 'kata benda', S('请 多 喝 水 。'), '{请:Silakan} {多:banyak} {喝:minum} {水:air}.', 'shuǐ nada 3 (rendah). sh- menggulung, -ui diucap cepat “uei”. Bandingkan 睡 shuì (nada 4). Saran dokter: 多喝水 = banyak minum air.'),
 # pendukung
 ('多', 'duō', 'banyak; lebih', 'kata keterangan', S('生病 了 ， 要 多 休息 。'), '{生病:Kalau sakit}, {要:harus} {多:banyak} {休息:istirahat}.', '(pendukung) duō nada 1. d- tanpa hembusan. 多 + kata kerja = lakukan lebih banyak (nasihat): 多喝水, 多休息. Lawan: 少 shǎo.'),
 ('一下', 'yí xià', 'sebentar; sedikit (melunakkan)', 'kata keterangan', S('我 想 问 一下 医生 。'), '{我:Aku} {想:ingin} {问:bertanya} {一下:sedikit} kepada {医生:dokter}.', '(pendukung) yí nada 2 (一 berubah karena xià nada 4) + xià nada 4. Kata kerja + 一下 melunakkan perintah dan permintaan: 休息一下, 问一下.'),
 ('请', 'qǐng', 'silakan; tolong', 'kata kerja', S('请 坐 ， 医生 来 了 。'), '{请:Silakan} {坐:duduk}, {医生:dokter} {来:datang}.', '(pendukung) qǐng nada 3. q- berhembus, lidah rata, bibir tersenyum; -ing diakhiri -ng. 请 + kata kerja = silakan/tolong.'),
 ('回', 'huí', 'pulang; kembali', 'kata kerja', S('你 回 家 休息 吧 。'), '{你:Kamu} {回:pulang} ke {家:rumah} dan {休息:istirahat} ya.', '(pendukung) huí nada 2 (naik). h- hembusan dari tenggorokan; -ui = “uei”. 回家 = pulang ke rumah.'),
]
# pasangan bunyi mirip: (judul, [(hz, pinyin, arti, kalimat) x2])
PAIRS = [
 ('睡觉 shuì jiào vs 水 shuǐ', [('睡觉', 'shuì jiào', 'tidur', S('我 在 家 睡觉 。')), ('水', 'shuǐ', 'air', S('我 想 喝 水 。'))]),
 ('医生 yī shēng vs 先生 xiān sheng', [('医生', 'yī shēng', 'dokter', S('医生 在 医院 。')), ('先生', 'xiān sheng', 'tuan; suami', S('王|wáng 先生 在 医院 工作 。'))]),
 ('热 rè vs 这 zhè', [('热', 'rè', 'panas', S('今天 很 热 。')), ('这', 'zhè', 'ini', S('这 是 医院 。'))]),
 ('休息 xiū xi vs 学习 xué xí', [('休息', 'xiū xi', 'istirahat', S('你 休息 一下 吧 。')), ('学习', 'xué xí', 'belajar', S('我 在 学校 学习 。'))]),
]
PAIR_NOTES = ['睡 (shuì, nada 4) dan 水 (shuǐ, nada 3) sama-sama sh- + “uei”; hanya nada yang beda. 睡觉 = tidur, 喝水 = minum air.',
              '医生 (yī shēng, dokter) dan 先生 (xiān sheng, tuan): yī vs xiān, dan shēng (nada 1 penuh) vs sheng (netral, ringan). Pada 先生 suku kedua ringan dan pendek.',
              '热 (rè) berawal r- (lidah menggulung, tanpa getar); 这 (zhè) berawal zh- (lidah menggulung, lepas tanpa hembusan). Nadanya sama (nada 4), jadi fokus ke bunyi awal.',
              '休息 (xiū xi) berawal x- (lidah rata, bibir tersenyum); 学习 (xué xí) juga x-, tetapi nadanya naik (nada 2) dan tidak ada nada netral. Dengarkan perbedaan nada pada suku pertama.']
FITUR = [
 ('Nada 1 (tinggi datar)', '第一声，声音又高又平。', ['医生', '休息'], 'Tinggi dan datar seperti nada panjang “aaa”: 医 yī, 生 shēng, 休 xiū.'),
 ('Nada 2 (naik)', '第二声，声音从低往上升。', ['回', '学习'], 'Naik seperti bertanya “hah?”: 回 huí, 学习 xué xí. Suara naik tegas dari rendah ke tinggi.'),
 ('Nada 3 (rendah)', '第三声，声音很低。', ['水', '打电话'], 'Rendah dan sedikit turun lalu naik tipis: 水 shuǐ, 打 dǎ, 请 qǐng.'),
 ('Nada 4 (turun)', '第四声，声音从高往下降。', ['病', '睡觉', '热'], 'Turun tegas dan cepat: 病 bìng, 睡觉 shuì jiào, 热 rè, 看 kàn.'),
 ('Nada netral', '轻声，又短又轻。', ['休息', '没关系', '对不起'], 'Suku kata ringan dan pendek, tanpa tanda nada: 休息 xiū xi, 没关系 méi guān xi, 对不起 duì bu qǐ.'),
 ('Dua nada 3 berurutan', '两个第三声在一起，第一个读第二声。', ['有点儿', '很冷'], '有点儿 ditulis yǒu diǎnr, diucapkan yóu diǎnr; 很冷 hěn lěng diucapkan hén lěng. Suku pertama naik, suku kedua tetap rendah.'),
 ('Perubahan nada 一 (yī → yì / yí)', '一下，一点儿，一变调。', ['一下', '一点儿'], '一 sebelum nada 4 dibaca yí (一下 yí xià); sebelum nada 1, 2, 3 dibaca yì (一点儿 yì diǎnr). Tulisan pinyin dasarnya yī, tetapi di kalimat diucapkan berbeda.'),
 ('Perubahan nada 不 (bù → bú)', '不要，不客气，不变调。', ['不要', '不客气'], '不 (bù) berubah menjadi bú sebelum nada 4: 不要 bú yào, 不客气 bú kè qi. Pada 对不起 suku bu justru netral dan ringan.'),
 ('sh- / x- / r- (lidah menggulung dan lidah rata)', '医生，休息，热，舌头的位置不一样。', ['医生', '休息', '热'], 'sh- 医生 shēng: lidah menggulung dan mendesis. x- 休息 xiū: lidah rata, bibir tersenyum. r- 热 rè: lidah menggulung tanpa getar.'),
 ('Akhiran -n dan -ng', '医院，生病，没关系，最后的声音不一样。', ['医院', '生病', '没关系'], '-n: ujung lidah menyentuh gigi atas (医院 yuàn, 关 guān). -ng: pangkal lidah ke belakang, mulut tetap terbuka (病 bìng, 生 shēng, 冷 lěng).'),
]
FITUR_EX = {
 '医生': S('医生 说 我 没事 。'), '休息': S('你 休息 一下 吧 。'),
 '回': S('你 回 家 休息 吧 。'), '学习': S('我 在 学校 学习 。'),
 '水': S('请 多 喝 水 。'), '打电话': S('我 想 打电话 问 医生 。'),
 '病': S('她 的 病 好 了 。'), '睡觉': S('他 现在 在 睡觉 。'), '热': S('今天 很 热 。'),
 '没关系': S('没关系 ， 请 坐 。'), '对不起': S('对不起 ， 我 来 晚 了 。'),
 '有点儿': S('我 有点儿 热 。'), '很冷': S('今天 很 冷 。'),
 '一下': S('你 休息 一下 吧 。'), '一点儿': S('请 多 喝 一点儿 水 。'),
 '不要': S('你 不要 喝 冷 水 。'), '不客气': S('谢谢 ！ 不客气 。'),
 '医院': S('我 想 去 医院 。'), '生病': S('我 昨天 生病 了 。'),
}
# teks yang diucapkan untuk tiap contoh fitur
FITUR_SAY = {'很冷': '很冷。', '有点儿': '有点儿。', '一下': '一下。', '一点儿': '一点儿。', '不要': '不要。', '不客气': '不客气。'}
# kata yang diucapkan pada audio kata tunggal
SAYW = {}

# tampilan pinyin untuk contoh fitur yang bukan satu kata di LEX
FITUR_PY = {'很冷': 'hěn lěng → hén lěng', '有点儿': 'yǒu diǎnr → yóu diǎnr', '一点儿': 'yī diǎnr → yì diǎnr', '一下': 'yī xià → yí xià', '不要': 'bù yào → bú yào', '不客气': 'bù kè qi → bú kè qi'}
