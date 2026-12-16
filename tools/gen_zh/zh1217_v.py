"""Data Vocab-28 (Mandarin HSK 1, Kamis 17 Des 2026): Telepon dan Janji Bertemu."""
import zhlib
from zh1217_v_s import *

# (hz, pinyin untuk glyph, arti, kelas, kalimat, terjemahan, catatan bunyi)
V = [
 ('喂', 'wèi', 'halo (di telepon)', 'seruan', S('喂 ， 请问 小明 在 吗 ？'), '{喂:Halo}, permisi, apakah Xiao Ming ada?', 'wèi nada 4 (turun tegas). w- seperti “w” pada “wah”; -ei seperti “ei” cepat. Di percakapan telepon banyak orang mengucapnya wéi (nada 2); tulisan baku di kamus wèi. 喂 hanya dipakai membuka atau memanggil lewat telepon, bukan untuk menyapa orang di depanmu (pakai 你好).'),
 ('电话', 'diàn huà', 'telepon (alat atau panggilan)', 'kata benda', S('我 在 电话 里 问 老师 。'), '{我:Aku} {问:bertanya} pada {老师:guru} {电话:lewat telepon}.', 'diàn nada 4 + huà nada 4: dua nada turun berurutan, tegas dan pendek. -ian = “ien”, diakhiri -n. h- dari tenggorokan dengan hembusan, bukan “f”. 电 = listrik, 话 = ucapan, jadi 电话 = telepon.'),
 ('号', 'hào', 'nomor; tanggal', 'kata benda', S('今天 是 十 二 月 十 七 号 。'), '{今天:Hari ini} tanggal 17 Desember (十二月十七{号:tanggal}).', 'hào nada 4. h- dari tenggorokan dengan hembusan; -ao = “au”. 号 = nomor (手机号 = nomor ponsel) dan tanggal (十七号 = tanggal 17). Pada nomor telepon, angka 一 biasanya dibaca yāo supaya tidak tertukar dengan 七 qī.'),
 ('问', 'wèn', 'bertanya', 'kata kerja', S('我 想 问 一下 老师 。'), '{我:Aku} {想:ingin} {问:bertanya} {一下:sebentar} pada {老师:guru}.', 'wèn nada 4. w- seperti “w” pada “wah”; -en diakhiri -n. 问 + orang = bertanya kepada seseorang: 问老师. 请问 = permisi (sebelum bertanya).'),
 ('说话', 'shuō huà', 'berbicara', 'kata kerja', S('老师 在 说话 ， 我们 听 。'), '{老师:Guru} sedang {说话:berbicara}, {我们:kita} {听:mendengarkan}.', 'shuō nada 1 + huà nada 4. sh- lidah menggulung tanpa hembusan; -uo = “uo”. 说话 termasuk kata kerja terpisah (seperti 睡觉): 说话 = berbicara secara umum, sedangkan 说 + isi = mengatakan sesuatu (说汉语).'),
 ('听见', 'tīng jiàn', 'mendengar; terdengar', 'kata kerja', S('我 没 听见 你 说话 。'), '{我:Aku} {没:tidak} {听见:mendengar} {你:kamu} {说话:berbicara}.', 'tīng nada 1 + jiàn nada 4. -ing berakhir -ng (pangkal lidah ke belakang); -ian berakhir -n. 听 = mendengarkan (usaha), 见 = tertangkap; 听见 = terdengar. Bentuk negatif: 没听见 = tidak terdengar.'),
 ('时候', 'shí hou', 'waktu; saat', 'kata benda', S('你 什么 时候 来 ？'), '{你:Kamu} {什么:apa} {时候:waktu} {来:datang}? (kapan datang?)', 'shí nada 2 + hou netral (ringan dan pendek). sh- lidah menggulung. 什么时候 = kapan; …的时候 = pada saat …. Selalu berpasangan dengan 什么 atau 的.'),
 ('现在', 'xiàn zài', 'sekarang', 'kata keterangan waktu', S('我 现在 在 学校 。'), '{我:Aku} {现在:sekarang} {在:di} {学校:sekolah}.', 'xiàn nada 4 + zài nada 4: dua nada turun. x- lidah rata, bibir tersenyum; z- lidah rata tanpa hembusan. 现在 ditaruh sebelum kata kerja atau di awal kalimat.'),
 ('上午', 'shàng wǔ', 'pagi (sampai tengah hari)', 'kata keterangan waktu', S('我 上午 去 医院 。'), '{我:Aku} {上午:pagi} pergi ke {医院:rumah sakit}.', 'shàng nada 4 + wǔ nada 3. sh- lidah menggulung; -ang berakhir -ng. Bedakan dari 下午 xià wǔ: sh- (menggulung) lawan x- (rata, bibir tersenyum). 上午 = kira-kira 8-12; 中午 = tengah hari; 下午 = siang sampai sore.'),
 ('昨天', 'zuó tiān', 'kemarin', 'kata keterangan waktu', S('昨天 我 给 朋友 打电话 。'), '{昨天:Kemarin} {我:aku} menelepon {朋友:temanku}.', 'zuó nada 2 (naik) + tiān nada 1. z- lidah rata tanpa hembusan. 昨天 = kemarin, 今天 = hari ini, 明天 = besok. Kata waktu ditaruh sebelum kata kerja.'),
 ('时间', 'shí jiān', 'waktu; waktu luang', 'kata benda', S('你 明天 有 时间 吗 ？'), '{你:Kamu} {明天:besok} {有:punya} {时间:waktu luang} kah?', 'shí nada 2 + jiān nada 1. j- lidah rata, bibir tersenyum, tanpa hembusan; -ian = “ien”. 有时间 = punya waktu luang; 没有时间 = tidak punya waktu. Beda dari 时候 (saat/kapan).'),
 ('对', 'duì', 'benar; betul', 'kata sifat', S('对 ， 我 是 小明 。'), '{对:Benar}, {我:aku} {是:adalah} Xiao Ming.', 'duì nada 4. d- tanpa hembusan; -ui dibaca “uei”. 对 = benar, jawaban “ya, betul”; 不对 = tidak benar; 对不起 = maaf (sudah dipelajari).'),
 ('认识', 'rèn shi', 'kenal; mengenal', 'kata kerja', S('我 认识 他 ， 他 是 我 的 同学 。'), '{我:Aku} {认识:kenal} dia, dia adalah teman sekelasku.', 'rèn nada 4 + shi netral. r- lidah menggulung, lembut seperti campuran “r” dan “zh”; -en diakhiri -n. 认识 = kenal (pernah bertemu, tahu orangnya); bukan “tahu” (知道 zhī dào).'),
 ('等', 'děng', 'menunggu (kata tambahan HSK 2)', 'kata kerja', S('请 等 一下 。'), 'Tolong {等:tunggu} {一下:sebentar}.', '(tambahan HSK 2) děng nada 3. d- tanpa hembusan; -eng berakhir -ng. 等 + orang = menunggu seseorang: 我等你. 请等一下 = tolong tunggu sebentar.'),
 ('一起', 'yì qǐ', 'bersama (kata tambahan HSK 2)', 'kata keterangan', S('我们 一起 去 吧 。'), '{我们:Kita} {一起:bersama} pergi, yuk.', '(tambahan HSK 2) yì nada 4 (一 berubah karena di depan nada 3) + qǐ nada 3. q- bibir tersenyum dengan hembusan; -i seperti “i”. 和 + orang + 一起 + kata kerja = melakukan bersama seseorang.'),
 # pendukung (sudah diajarkan)
 ('打电话', 'dǎ diàn huà', 'menelepon', 'kata kerja', S('昨天 我 给 朋友 打电话 。'), '{昨天:Kemarin} {我:aku} {给:kepada} {朋友:temanku} {打电话:menelepon}.', '(pendukung) dǎ nada 3 + diàn huà. 给 + orang + 打电话 = menelepon seseorang. Kata kerja terpisah: 打一个电话.'),
 ('手机', 'shǒu jī', 'ponsel', 'kata benda', S('我 的 手机 在 家 。'), '{我:Aku} punya {手机:ponsel} di {家:rumah}.', '(pendukung) shǒu nada 3 + jī nada 1. 手 = tangan, 机 = mesin, jadi 手机 = ponsel. 手机号 = nomor ponsel.'),
 ('明天', 'míng tiān', 'besok', 'kata keterangan waktu', S('明天 见 ！'), '{明天:Besok} {见:bertemu}!', '(pendukung) míng nada 2 + tiān nada 1. 明天见 = sampai besok.'),
 ('朋友', 'péng you', 'teman', 'kata benda', S('他 是 我 的 朋友 。'), '{他:Dia} {是:adalah} {朋友:temanku}.', '(pendukung) péng nada 2 + you netral. 朋友 = teman; 同学 = teman sekelas.'),
]
# pasangan bunyi mirip: (judul, [(hz, pinyin, arti, kalimat) x2])
PAIRS = [
 ('时 shí vs 十 shí', [('时间', 'shí jiān', 'waktu', S('你 明天 有 时间 吗 ？')), ('十', 'shí', 'sepuluh', S('现在 十 点 。'))]),
 ('昨天 zuó tiān vs 今天 jīn tiān', [('昨天', 'zuó tiān', 'kemarin', S('昨天 我 给 朋友 打电话 。')), ('今天', 'jīn tiān', 'hari ini', S('今天 是 星期四 。'))]),
 ('上午 shàng wǔ vs 下午 xià wǔ', [('上午', 'shàng wǔ', 'pagi', S('我 上午 去 医院 。')), ('下午', 'xià wǔ', 'sore', S('我 下午 有 时间 。'))]),
 ('对 duì vs 都 dōu', [('对', 'duì', 'benar', S('对 ， 我 是 小明 。')), ('都', 'dōu', 'semua', S('我们 都 是 学生 。'))]),
]
PAIR_NOTES = ['时 (shí, dalam 时间/时候) dan 十 (shí, sepuluh) berbunyi sama persis: shí nada 2. Hanzi dan kata di sekitarnya yang membedakan: 时间 (waktu) dan 十点 (pukul sepuluh).',
              '昨天 (zuó tiān) memakai z- dan nada 2 pada suku pertama; 今天 (jīn tiān) memakai j- dan nada 1. Dengarkan suku pertama: zuó naik, jīn datar.',
              '上午 (shàng wǔ) memakai sh- (lidah menggulung) dan 下午 (xià wǔ) memakai x- (lidah rata, bibir tersenyum). Nada sama: nada 4 lalu nada 3. Selisih konsonan inilah yang membedakan pagi dan sore.',
              '对 (duì, nada 4, benar) dan 都 (dōu, nada 1, semua) sama-sama berawal d-. Dengarkan vokal akhir (-ui lawan -ou) dan nadanya: duì turun, dōu datar.']
FITUR = [
 ('Nada 1 (tinggi datar)', '第一声，声音又高又平。', ['今天', '听'], 'Tinggi dan datar seperti nada panjang “aaa”: 今 jīn, 天 tiān, 听 tīng. Dua nada 1 berurutan (今天) tetap datar, tidak turun.'),
 ('Nada 2 (naik)', '第二声，声音从低往上升。', ['昨天', '时间'], 'Naik seperti bertanya “hah?”: 昨 zuó, 时 shí. Di 昨天, suku pertama naik lalu suku kedua datar (tiān).'),
 ('Nada 3 (rendah)', '第三声，声音很低。', ['手机', '等'], 'Rendah dan sedikit turun lalu naik tipis: 手 shǒu, 等 děng. Di depan nada 1 (手机) cukup turun rendah saja, tidak perlu naik lagi.'),
 ('Nada 4 (turun)', '第四声，声音从高往下降。', ['电话', '问'], 'Turun tegas dan cepat: 电 diàn, 话 huà, 问 wèn. Dua nada 4 berurutan (电话): turun, turun lagi.'),
 ('Nada netral', '轻声，又短又轻。', ['时候', '朋友', '认识'], 'Suku kata ringan dan pendek, tanpa tanda nada: 时候 shí hou, 朋友 péng you, 认识 rèn shi. Suku netral tidak diberi nada sendiri.'),
 ('Dua nada 3 berurutan', '两个第三声在一起，第一个读第二声。', ['你好', '等你'], '你好 ditulis nǐ hǎo, diucapkan ní hǎo; 等你 ditulis děng nǐ, diucapkan déng nǐ. Suku pertama naik, suku kedua tetap rendah.'),
 ('Perubahan nada 一 (yī → yì / yí)', '一起，一下，一变调。', ['一起', '一下'], '一 sebelum nada 4 dibaca yí (一下 yí xià); sebelum nada 1, 2, 3 dibaca yì (一起 yì qǐ). Tulisan dasarnya yī, tetapi di kalimat diucapkan berbeda.'),
 ('Perubahan nada 不 (bù → bú)', '不对，不是，不变调。', ['不对', '不是'], '不 (bù) berubah menjadi bú sebelum nada 4: 不对 bú duì (tidak benar), 不是 bú shì (bukan).'),
 ('sh- dan x-', '上午，下午，舌头的位置不一样。', ['上午', '下午'], 'sh-: lidah menggulung ke atas (上 shàng). x-: lidah rata di belakang gigi bawah, bibir tersenyum (下 xià). Hanya konsonannya yang beda: 上午 pagi, 下午 sore.'),
 ('Akhiran -n dan -ng', '听见，现在，电话，最后的声音不一样。', ['听见', '现在', '电话'], '-ng: pangkal lidah ke belakang, mulut tetap terbuka (听 tīng). -n: ujung lidah menyentuh gusi atas (见 jiàn, 现 xiàn, 电 diàn). 听见 memuat keduanya berurutan.'),
]
FITUR_EX = {
 '今天': S('今天 是 星期四 。'), '听': S('我们 听 老师 说话 。'),
 '昨天': S('昨天 我 给 朋友 打电话 。'), '时间': S('你 明天 有 时间 吗 ？'),
 '手机': S('我 的 手机 在 家 。'), '等': S('请 等 一下 。'),
 '电话': S('我 在 电话 里 问 老师 。'), '问': S('我 想 问 一下 老师 。'),
 '时候': S('你 什么 时候 来 ？'), '朋友': S('他 是 我 的 朋友 。'), '认识': S('我 认识 他 ， 他 是 我 的 同学 。'),
 '你好': S('你好 ， 请 等 一下 。'), '等你': S('我 在 家 等 你 。'),
 '一起': S('我们 一起 去 吧 。'), '一下': S('我 看 一下 手机 。'),
 '不对': S('这 个 号 不|bú 对 。'), '不是': S('他 不|bú 是 我 的 朋友 。'),
 '上午': S('我 上午 去 医院 。'), '下午': S('我 下午 有 时间 。'),
 '听见': S('我 没 听见 你 说话 。'), '现在': S('我 现在 在 学校 。'),
}
FITUR_SAY = {}
SAYW = {}
FITUR_PY = {'你好': 'nǐ hǎo → ní hǎo', '等你': 'děng nǐ → déng nǐ', '一起': 'yì qǐ', '一下': 'yí xià', '不对': 'bù duì → bú duì', '不是': 'bù shì → bú shì'}
