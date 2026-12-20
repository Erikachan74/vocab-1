"""Data Vocab-32 (Mandarin HSK 1, Senin 21 Des 2026): Pekerjaan dan Tempat Kerja."""
import zhlib
from zh1221_v_s import *

# (hz, pinyin untuk glyph, arti, kelas, kalimat, terjemahan, catatan bunyi)
V = [
 ('工作', 'gōng zuò', 'bekerja; pekerjaan', 'kata kerja; kata benda', S('我 在 公司 工作 。'), '{我:Aku} {在:di} {公司:perusahaan} {工作:bekerja}.', 'gōng nada 1 + zuò nada 4. g- tanpa hembusan (lebih lembut daripada “k”); -ong berakhir -ng; z- lidah rata, -uo = “wo”. 工作 = bekerja (kata kerja) atau pekerjaan (kata benda): 我的工作很忙. Menanyakan pekerjaan: 你做什么工作？'),
 ('公司', 'gōng sī', 'perusahaan; kantor', 'kata benda', S('这 是 我 的 公司 。'), '{这:Ini} {是:adalah} {我:aku} punya {公司:perusahaan}.', 'gōng nada 1 + sī nada 1: dua nada tinggi datar. s- lidah rata (bukan sh-); -i dibaca tanpa membulatkan bibir. 公司 = perusahaan; 工作 dan 公司 sama-sama diawali gōng, tetapi hanzinya berbeda.'),
 ('忙', 'máng', 'sibuk', 'kata sifat', S('今天 我 很 忙 。'), '{今天:Hari ini} {我:aku} {很:sangat} {忙:sibuk}.', 'máng nada 2 (naik). m- bibir rapat; -ang berakhir -ng. 很忙 = sangat sibuk; 不忙 = tidak sibuk. 我很忙 juga sering dipakai sebagai alasan halus: aku sibuk.'),
 ('事', 'shì', 'urusan; hal', 'kata benda', S('你 有 什么 事 ？'), '{你:Kamu} {有:ada} {什么:apa} {事:urusan}?', 'shì nada 4 (turun). sh- lidah menggulung. 事 (urusan) dan 是 (adalah) berbunyi sama persis (shì); hanzi dan konteks yang membedakan. 有事 = ada urusan; 没事 = tidak apa-apa; 什么事 = urusan apa.'),
 ('先生', 'xiān sheng', 'tuan; bapak (sapaan pria)', 'kata benda', S('王先生 在 公司 工作 。'), '{王先生:Tuan Wang} {在:di} {公司:perusahaan} {工作:bekerja}.', 'xiān nada 1 + sheng netral. x- lidah rata, bibir tersenyum; -ian = “yen”. 先生 = sapaan sopan untuk pria (王先生), kadang berarti “suami”. Bandingkan 学生 xué sheng (pelajar): beda xiān dan xué.'),
 ('女士', 'nǚ shì', 'ibu; nyonya (sapaan wanita)', 'kata benda', S('王女士 ， 请 坐 。'), '{王女士:Bu Wang}, {请:silakan} {坐:duduk}.', 'nǚ nada 3 + shì nada 4. n- lalu -ü (bibir bulat seperti “yu”); sh- lidah menggulung. 女士 = sapaan sopan untuk perempuan (王女士). Pasangannya 先生 untuk pria.'),
 ('您', 'nín', 'Anda (sopan)', 'kata ganti', S('老师 ， 您 好 ！'), '{老师:Guru}, {您:Anda} {好:halo}!', 'nín nada 2 (naik). n- ujung lidah di gusi atas; -in berakhir -n (bukan -ng). 您 = bentuk sopan dari 你, untuk orang yang lebih tua atau dihormati. Hanya tunggal; jamaknya tetap 你们.'),
 ('请问', 'qǐng wèn', 'permisi, mau bertanya', 'ungkapan sopan', S('请问 ， 王先生 在 吗 ？'), '{请问:Permisi}, apakah {王先生:Tuan Wang} {在:ada}?', 'qǐng nada 3 + wèn nada 4. q- lidah rata, bibir tersenyum, dengan hembusan; -ing berakhir -ng; w- bibir membulat. 请问 = pembuka sopan sebelum bertanya kepada orang yang belum dikenal. Nada 3 sebelum nada 4: cukup turun rendah.'),
 ('名字', 'míng zi', 'nama', 'kata benda', S('你 的 名字 是 什么 ？'), '{你:Kamu} punya {名字:nama} {是:adalah} {什么:apa}?', 'míng nada 2 + zi netral. m- bibir rapat; -ing berakhir -ng; z- lidah rata tanpa hembusan, vokal ringan dan pendek. 名字 = nama; 叫 = bernama: 我叫小红.'),
 ('高兴', 'gāo xìng', 'senang; gembira', 'kata sifat', S('认识 你 ， 我 很 高兴 。'), '{认识:Mengenal} {你:kamu}, {我:aku} {很:sangat} {高兴:senang}.', 'gāo nada 1 + xìng nada 4. g- tanpa hembusan; x- lidah rata, bibir tersenyum; -ing berakhir -ng. 高兴 = senang; 很高兴认识你 = senang berkenalan. 兴 di sini dibaca xìng (nada 4), bukan xīng.'),
 ('再见', 'zài jiàn', 'sampai jumpa', 'ungkapan', S('老师 ， 再见 ！'), '{老师:Guru}, {再见:sampai jumpa}!', 'zài nada 4 + jiàn nada 4: dua nada turun. z- lidah rata tanpa hembusan; j- bibir tersenyum; -ian = “yen”. 再见 = sampai jumpa (再 = lagi, 见 = bertemu). Variasi: 明天见 = sampai besok.'),
 ('做', 'zuò', 'melakukan; membuat', 'kata kerja', S('你 做 什么 工作 ？'), '{你:Kamu} {做:melakukan} {什么:apa} {工作:pekerjaan}?', 'zuò nada 4. z- lidah rata tanpa hembusan; -uo = “wo”. 做 = melakukan atau membuat (做饭, 做什么). 做 dan 坐 (zuò, duduk atau naik) berbunyi sama persis; hanzinya beda (做 berkomponen 亻, 坐 berkomponen 土).'),
 ('还', 'hái', 'juga; lagi (menambah hal)', 'kata keterangan', S('我 吃 面条儿 ， 还 吃 饺子 。'), '{我:Aku} {吃:makan} {面条儿:mi}, {还:juga} {吃:makan} {饺子:pangsit}.', 'hái nada 2 (naik). h- dari tenggorokan dengan hembusan lembut (bukan “f”); -ai = “ai”. 还 di sini = juga atau lagi (menambah hal lain): ……，还……. Hanzi yang sama dibaca huán (mengembalikan) di kata lain, tetapi di HSK 1 hanya hái.'),
 ('能', 'néng', 'bisa; boleh (keadaan memungkinkan)', 'kata kerja modal', S('你 明天 能 来 吗 ？'), '{你:Kamu} {明天:besok} {能:bisa} {来:datang} kah?', 'néng nada 2. n- ujung lidah di gusi atas; -eng berakhir -ng (bukan -en). 能 = bisa atau boleh karena keadaan memungkinkan. Beda dari 会 (bisa karena sudah belajar) dan 可以 (boleh dengan izin).'),
 ('第', 'dì', 'ke- (penanda urutan)', 'awalan angka', S('今天 是 第 一 天 。'), '{今天:Hari ini} {是:adalah} hari {第:ke-}{一:1}.', 'dì nada 4 (turun). d- tanpa hembusan; -i = “i”. 第 + angka = urutan: 第一 (pertama), 第二 (kedua), 第一天 = hari pertama. 第 selalu di depan angka, bukan sesudahnya.'),
 # pendukung (sudah diajarkan)
 ('上班', 'shàng bān', 'masuk kerja', 'kata kerja', S('我 九 点 上班 。'), '{我:Aku} {九:sembilan} {点:pukul} {上班:masuk kerja}.', '(pendukung) shàng nada 4 + bān nada 1. sh- lidah menggulung; b- tanpa hembusan. 上班 = masuk kerja, kata kerja terpisah; lawannya 下班.'),
 ('下班', 'xià bān', 'pulang kerja', 'kata kerja', S('我 晚上 六 点 下班 。'), '{我:Aku} {晚上:malam} {六:enam} {点:pukul} {下班:pulang kerja}.', '(pendukung) xià nada 4 + bān nada 1. x- lidah rata, bibir tersenyum. 下班 = pulang kerja; beda dari 上班 pada sh- dan x-.'),
 ('医生', 'yī shēng', 'dokter', 'kata benda', S('医生 在 医院 工作 。'), '{医生:Dokter} {在:di} {医院:rumah sakit} {工作:bekerja}.', '(pendukung) yī nada 1 + shēng nada 1. sh- lidah menggulung; -eng berakhir -ng. 医生 = dokter; 王医生 = dokter Wang.'),
 ('休息', 'xiū xi', 'istirahat; libur', 'kata kerja', S('你 休息 一下 吧 。'), '{你:Kamu} {休息:istirahat} {一下:sebentar} saja.', '(pendukung) xiū nada 1 + xi netral. x- lidah rata, bibir tersenyum; -iu = “yo” singkat. 休息 = istirahat; 休息一下 = istirahat sebentar; di jadwal kerja juga berarti libur.'),
]
# pasangan bunyi mirip: (judul, [(hz, pinyin, arti, kalimat) x2])
PAIRS = [
 ('做 zuò vs 坐 zuò', [('做', 'zuò', 'melakukan', S('你 做 什么 工作 ？')), ('坐', 'zuò', 'duduk; naik', S('请 坐 。'))]),
 ('事 shì vs 是 shì', [('事', 'shì', 'urusan', S('你 有 什么 事 ？')), ('是', 'shì', 'adalah', S('我 是 老师 。'))]),
 ('能 néng vs 您 nín', [('能', 'néng', 'bisa', S('你 明天 能 来 吗 ？')), ('您', 'nín', 'Anda (sopan)', S('老师 ， 您 好 ！'))]),
 ('先生 xiān sheng vs 学生 xué sheng', [('先生', 'xiān sheng', 'tuan', S('王先生 在 公司 工作 。')), ('学生', 'xué sheng', 'pelajar', S('我 是 学生 。'))]),
]
PAIR_NOTES = ['做 (melakukan) dan 坐 (duduk atau naik) berbunyi sama persis: zuò, nada 4. Hanya hanzi dan konteks yang membedakan: 做什么工作 (melakukan pekerjaan apa) lawan 请坐 (silakan duduk).',
              '事 (urusan) dan 是 (adalah) berbunyi sama persis: shì, nada 4. Konteks yang membedakan: 你有什么事？ (urusan apa) lawan 我是老师 (aku adalah guru).',
              '能 néng berakhir -ng (pangkal lidah ke belakang), sedangkan 您 nín berakhir -n (ujung lidah menyentuh gusi). Vokal dan nadanya juga beda: -eng lawan -in, keduanya nada 2. Dengarkan akhir tiap suku kata.',
              '先生 (xiān sheng) dan 学生 (xué sheng) sama-sama berakhir sheng; bedanya suku pertama: xiān (nada 1, -ian) lawan xué (nada 2, -üe). 先生 = tuan, 学生 = pelajar.']
FITUR = [
 ('Nada 1 (tinggi datar)', '第一声，声音又高又平。', ['工作', '公司'], 'Tinggi dan datar seperti nada panjang “aaa”: 工 gōng, 公 gōng, 司 sī. Pada 工作 suku pertama nada 1 lalu nada 4 turun tegas; pada 公司 keduanya nada 1, tahan tinggi sampai akhir.'),
 ('Nada 2 (naik)', '第二声，声音从低往上升。', ['忙', '还'], 'Naik seperti bertanya “hah?”: 忙 máng, 还 hái, juga 名 míng. Mulai dari tengah lalu naik; jangan menurun di akhir.'),
 ('Nada 3 (rendah)', '第三声，声音很低。', ['请问', '女士'], 'Rendah: 请 qǐng, 女 nǚ. Di depan nada 4 (请问, 女士) cukup turun rendah, tidak perlu naik lagi; naik tipis hanya bila nada 3 berdiri sendiri.'),
 ('Nada 4 (turun)', '第四声，声音从高往下降。', ['事', '再见'], 'Turun tegas dan cepat: 事 shì, 再 zài, 见 jiàn. Dua nada 4 berurutan (再见): turun, turun lagi, masing-masing pendek.'),
 ('Nada netral', '轻声，又短又轻。', ['先生', '名字', '休息'], 'Suku kata ringan dan pendek, tanpa tanda nada: 先生 xiān sheng, 名字 míng zi, 休息 xiū xi. Suku netral tidak diberi nada sendiri.'),
 ('Dua nada 3 berurutan', '两个第三声在一起，第一个读第二声。', ['你好', '请你'], '你好 ditulis nǐ hǎo, diucapkan ní hǎo; 请你 ditulis qǐng nǐ, diucapkan qíng nǐ. Suku pertama naik, suku kedua tetap rendah.'),
 ('g- (tanpa hembusan) dan k- (berhembus)', '工作，公司，可以，送气不送气。', ['工作', '公司', '可以'], 'g- (工 gōng, 公 gōng): hampir tanpa hembusan. k- (可 kě): hembus napas kuat, kertas di depan mulut bergerak. Jangan ganti gōng dengan kōng.'),
 ('z- (lidah rata) dan sh- (menggulung)', '做，再见，事，舌头的位置不一样。', ['做', '再见', '事'], 'z- (做 zuò, 再 zài): ujung lidah rata di belakang gigi atas, tanpa hembusan. sh- (事 shì): lidah menggulung ke atas. Jangan ucapkan 事 sebagai “si”.'),
 ('x- (bibir tersenyum) dan sh- (menggulung)', '先生，休息，医生，舌头的位置不一样。', ['先生', '休息', '医生'], 'x- (先 xiān, 休 xiū): lidah rata di belakang gigi bawah, bibir tersenyum. sh- (生 shēng): lidah menggulung. Dalam 先生 dan 医生 keduanya muncul berdekatan, jadi pelankan dan jaga posisi lidah.'),
 ('Akhiran -n dan -ng', '您，忙，能，最后的声音不一样。', ['您', '忙', '能'], '-n: ujung lidah menyentuh gusi atas (您 nín). -ng: pangkal lidah ke belakang, mulut tetap terbuka (忙 máng, 能 néng). Dengarkan akhir tiap suku kata.'),
]
FITUR_EX = {
 '工作': S('我 在 公司 工作 。'), '公司': S('这 是 我 的 公司 。'), '忙': S('今天 我 很 忙 。'), '还': S('我 吃 面条儿 ， 还 吃 饺子 。'),
 '请问': S('请问 ， 王先生 在 吗 ？'), '女士': S('王女士 ， 请 坐 。'), '事': S('你 有 什么 事 ？'), '再见': S('老师 ， 再见 ！'),
 '先生': S('王先生 在 公司 工作 。'), '名字': S('你 的 名字 是 什么 ？'), '休息': S('你 休息 一下 吧 。'), '你好': S('老师 ， 你 好 。'),
 '请你': S('请 你 休息 一下 。'), '可以': S('我 可以 休息 吗 ？'), '做': S('你 做 什么 工作 ？'), '医生': S('医生 在 医院 工作 。'),
 '您': S('老师 ， 您 好 ！'), '能': S('你 明天 能 来 吗 ？'),
}
FITUR_SAY = {}
SAYW = {}
FITUR_PY = {'你好': 'nǐ hǎo → ní hǎo', '请你': 'qǐng nǐ → qíng nǐ'}
