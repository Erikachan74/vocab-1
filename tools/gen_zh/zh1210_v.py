"""Data Vocab-18 (Mandarin HSK 1, Kamis 10 Des 2026): Rutinitas Harian."""
import zhlib
from zh1210_s import *

# (hz, pinyin untuk glyph, arti, kelas, kalimat, terjemahan, catatan bunyi)
V = [
 ('起床', 'qǐ chuáng', 'bangun tidur', 'kata kerja', S('我 早上 六 点 起床 。'), '{我:Aku} {早上:pagi} jam enam {起床:bangun}.', 'qǐ nada 3 (rendah) + chuáng nada 2 (naik). ch- lidah menggulung dengan hembusan; -uang seperti “wang”. 起 = bangkit, 床 = tempat tidur.'),
 ('上班', 'shàng bān', 'berangkat kerja; masuk kerja', 'kata kerja', S('爸爸 七 点 半 上班 。'), '{爸爸:Ayah} pukul setengah delapan {上班:berangkat kerja}.', 'shàng nada 4 + bān nada 1. sh- lidah menggulung (desis), b- tanpa hembusan. 上 = naik/masuk, 班 = giliran kerja. Pasangannya 下班.'),
 ('下班', 'xià bān', 'pulang kerja', 'kata kerja', S('妈妈 下午 六 点 下班 。'), '{妈妈:Ibu} {下午:sore} pukul enam {下班:pulang kerja}.', 'xià nada 4 + bān nada 1. x- desis tipis dengan bibir tersenyum (bukan sh-). 下 = turun/keluar: lawan dari 上班.'),
 ('上学', 'shàng xué', 'berangkat sekolah', 'kata kerja', S('孩子 八 点 上学 。'), '{孩子:Anak} pukul delapan {上学:berangkat sekolah}.', 'shàng nada 4 + xué nada 2. xué dibaca “xüe” (bibir bulat) dan nadanya naik; bedakan dari 雪 xuě (salju).'),
 ('下课', 'xià kè', 'pulang sekolah; kelas selesai', 'kata kerja', S('下午 四 点 下课 。'), '{下午:Sore} pukul empat {下课:kelas selesai}.', 'xià nada 4 + kè nada 4. k- berhembus; -e seperti “ê” ditarik ke belakang. 下课 = kelas selesai (lawan 上课, kelas mulai).'),
 ('中午', 'zhōng wǔ', 'siang hari (sekitar jam 12)', 'kata benda waktu', S('中午 我 吃 午饭 。'), '{中午:Siang hari} {我:aku} makan {午饭:makan siang}.', 'zhōng nada 1 (tinggi datar) + wǔ nada 3. zh- lidah menggulung TANPA hembusan; wǔ = “wu” rendah. 中 = tengah, 午 = tengah hari.'),
 ('做饭', 'zuò fàn', 'memasak', 'kata kerja', S('妈妈 在 家 做饭 。'), '{妈妈:Ibu} di rumah {做饭:memasak}.', 'zuò nada 4 + fàn nada 4 (turun tegas dua kali). z- seperti “dz” tipis; f- gigi atas menyentuh bibir bawah. 做 = membuat, 饭 = nasi/makanan.'),
 ('读书', 'dú shū', 'belajar; membaca buku', 'kata kerja', S('他 在 家 读书 。'), '{他:Dia} di rumah {读书:belajar}.', 'dú nada 2 (naik) + shū nada 1 (datar tinggi). sh- lidah menggulung. 读书 = belajar/membaca; 看书 hanya “melihat buku”.'),
 ('开车', 'kāi chē', 'mengemudi', 'kata kerja', S('爸爸 开车 去 上班 。'), '{爸爸:Ayah} {开车:mengemudi} pergi bekerja.', 'kāi nada 1 + chē nada 1: dua nada datar tinggi. ch- lidah menggulung berhembus; -e “ê” ditarik ke belakang. 开 = membuka/menjalankan.'),
 ('电视', 'diàn shì', 'televisi', 'kata benda', S('我 喜欢 看 电视 。'), '{我:Aku} suka menonton {电视:televisi}.', 'diàn nada 4 + shì nada 4. d- tanpa hembusan; sh- lidah menggulung dan -i bunyinya pendek (“sr”), bukan “i” biasa. 电 = listrik, 视 = melihat.'),
 ('电脑', 'diàn nǎo', 'komputer', 'kata benda', S('他 在 家 玩 电脑 。'), '{他:Dia} di rumah main {电脑:komputer}.', 'diàn nada 4 + nǎo nada 3 (rendah). -ao seperti “au”. 电 = listrik, 脑 = otak: “otak listrik”.'),
 ('时间', 'shí jiān', 'waktu', 'kata benda', S('现在 我 没有 时间 。'), '{现在:Sekarang} {我:aku} tidak punya {时间:waktu}.', 'shí nada 2 (naik) + jiān nada 1. sh- menggulung; j- bibir tersenyum, tanpa hembusan. Bedakan dari 事 shì (urusan).'),
 ('小时', 'xiǎo shí', 'jam (satuan lama waktu)', 'kata benda', S('火车 要 两 个 小时 。'), '{火车:Kereta} memerlukan dua {小时:jam}.', 'xiǎo nada 3 + shí nada 2. 小时 = durasi (satu jam); pukul memakai 点 (六点). Biasanya dengan 个: 一个小时.'),
 ('分钟', 'fēn zhōng', 'menit', 'kata benda', S('我 做饭 要 三 十 分钟 。'), '{我:Aku} {做饭:memasak} perlu tiga puluh {分钟:menit}.', 'fēn nada 1 + zhōng nada 1: dua nada datar tinggi. f- gigi atas pada bibir bawah; zh- menggulung tanpa hembusan.'),
 ('火车', 'huǒ chē', 'kereta api', 'kata benda', S('我 坐 火车 去 学校 。'), '{我:Aku} naik {火车:kereta} ke sekolah.', 'huǒ nada 3 + chē nada 1. h- hembusan dari tenggorokan; -uo seperti “wo”. 火 = api, 车 = kendaraan: “kendaraan api”. Naik kereta: 坐火车.'),
 # pendukung (4)
 ('一下', 'yí xià', 'sebentar; coba (setelah kata kerja)', 'kata bilangan-penggolong', S('请 你 看 一下 。'), '{请:Tolong} {你:kamu} lihat {一下:sebentar}.', '(pendukung) 一 sebelum nada 4 dibaca yí; xià nada 4. Setelah kata kerja 一下 melembutkan permintaan: 看一下 (lihat sebentar).'),
 ('可以', 'kě yǐ', 'boleh; bisa (izin)', 'kata kerja bantu', S('我 可以 看 电视 吗 ？'), '{我:Aku} {可以:boleh} menonton {电视:televisi}?', '(pendukung) dua nada 3 berurutan: kě yǐ diucapkan ké yǐ. 可以 untuk izin; 能 untuk kemampuan.'),
 ('没事', 'méi shì', 'tidak apa-apa; tidak ada masalah', 'ungkapan', S('对不起 ！ 没事 ！'), '{对不起:Maaf}! {没事:Tidak apa-apa}!', '(pendukung) méi nada 2 (naik) + shì nada 4 (turun). Jawaban santai untuk maaf; versi formal 没关系.'),
 ('大学生', 'dà xué shēng', 'mahasiswa', 'kata benda', S('他 是 大学生 。'), '{他:Dia} adalah seorang {大学生:mahasiswa}.', '(pendukung) dà nada 4 + xué nada 2 + shēng nada 1. 大学 = universitas, 生 = siswa. Lawan: 小学生 (murid SD), 中学生 (murid SMP/SMA).'),
]
# pasangan bunyi mirip: (judul, [(hz, pinyin, arti, kalimat) x2])
PAIRS = [
 ('下班 xià bān vs 下课 xià kè', [('下班', 'xià bān', 'pulang kerja', S('六 点 下班 。')), ('下课', 'xià kè', 'pulang sekolah; kelas selesai', S('四 点 下课 。'))]),
 ('时间 shí jiān vs 没事 méi shì', [('时间', 'shí jiān', 'waktu', S('现在 没有 时间 。')), ('没事', 'méi shì', 'tidak apa-apa', S('没事 ！'))]),
 ('电视 diàn shì vs 电脑 diàn nǎo', [('电视', 'diàn shì', 'televisi', S('我 喜欢 看 电视 。')), ('电脑', 'diàn nǎo', 'komputer', S('他 在 家 玩 电脑 。'))]),
 ('做 zuò vs 坐 zuò', [('做饭', 'zuò fàn', 'memasak', S('妈妈 在 家 做饭 。')), ('坐', 'zuò', 'naik; duduk', S('我 坐 火车 回 家 。'))]),
]
PAIR_NOTES = ['下班 dan 下课 sama-sama xià; yang membedakan kata kedua: bān (nada 1, kerja) dan kè (nada 4, kelas). 下班 = pulang kerja, 下课 = kelas selesai.',
              'shí (时, nada 2) dan shì (事, nada 4) sama-sama sh-; yang beda hanya nada. 时间 (waktu) dan 没事 (tidak apa-apa) sering muncul berdekatan dalam percakapan.',
              'diàn sama; beda di suku kedua: shì (nada 4, -i pendek) dan nǎo (nada 3, -ao). 电视 = televisi, 电脑 = komputer.',
              '做 (zuò, membuat/memasak) dan 坐 (zuò, naik/duduk) bunyinya persis sama: z- + uò nada 4. Hanzi dan konteks yang membedakan: 做饭 vs 坐火车.']
FITUR = [
 ('Nada 1 (tinggi datar)', '第一声，声音又高又平。', ['开车', '分钟', '下班'], 'Tinggi dan datar seperti nada panjang “aaa”: 开 kāi, 车 chē, 分 fēn, 钟 zhōng, 班 bān.'),
 ('Nada 2 (naik)', '第二声，声音从低往上升。', ['读书', '时间'], 'Naik seperti bertanya “hah?”: 读 dú, 时 shí, 床 chuáng, 学 xué.'),
 ('Nada 3 (rendah)', '第三声，声音很低。', ['起床', '火车', '电脑'], 'Rendah dan sedikit turun lalu naik tipis: 起 qǐ, 火 huǒ, 脑 nǎo, 午 wǔ.'),
 ('Nada 4 (turun)', '第四声，声音从高往下降。', ['做饭', '电视', '下课'], 'Turun tegas dan cepat: 做 zuò, 饭 fàn, 电 diàn, 视 shì, 课 kè, 下 xià.'),
 ('Nada netral', '轻声，又短又轻。', ['早上', '时候'], 'Suku kata ringan dan pendek, tanpa tanda nada: 早上 zǎo shang, 时候 shí hou, 晚上 wǎn shang.'),
 ('x- (bibir tersenyum) vs sh- (lidah menggulung)', '下班，上班，一个是x，一个是sh。', ['下班', '上班'], '下班 xià bān: x- desis tipis dengan bibir tersenyum, lidah di belakang gigi bawah. 上班 shàng bān: sh- ujung lidah melengkung ke atas. Satu huruf beda, arti berlawanan.'),
 ('zh- (tanpa hembusan) vs ch- (berhembus)', '中午，分钟，开车，舌头卷起来。', ['中午', '分钟', '开车'], 'zh- 中 zhōng: lidah menggulung, lepas tanpa hembusan. ch- 车 chē, 床 chuáng: lidah menggulung dan lepas dengan hembusan kuat. Uji dengan selembar kertas di depan mulut: ch- menggerakkannya, zh- hampir tidak.'),
 ('Dua nada 3 berurutan', '两个第三声在一起，第一个读第二声。', ['可以', '很好'], '可以 ditulis kě yǐ, diucapkan ké yǐ; 很好 hěn hǎo diucapkan hén hǎo. Suku pertama naik, suku kedua tetap rendah.'),
 ('Perubahan nada 一 (yī → yí / yì)', '一下，一个小时，一变调。', ['一下', '一个小时'], '一 sebelum nada 4 dibaca yí (一下 yí xià, 一个 yí ge); sebelum nada 1, 2, 3 dibaca yì. Tulisan pinyin tetap yī, tetapi di kalimat diucapkan berbeda.'),
 ('Akhiran -n dan -ng', '做饭，起床，上班，注意最后的n和ng。', ['做饭', '起床'], '-n: ujung lidah menyentuh gigi atas (饭 fàn, 班 bān, 间 jiān). -ng: pangkal lidah ke belakang, mulut tetap terbuka (床 chuáng, 上 shàng, 钟 zhōng).'),
]
FITUR_EX = {
 '开车': S('爸爸 开车 去 上班 。'), '分钟': S('我 做饭 要 三 十 分钟 。'), '下班': S('妈妈 下午 六 点 下班 。'),
 '读书': S('他 在 家 读书 。'), '时间': S('现在 我 没有 时间 。'),
 '起床': S('我 早上 六 点 起床 。'), '火车': S('我 坐 火车 去 学校 。'), '电脑': S('他 在 家 玩 电脑 。'),
 '做饭': S('妈妈 在 家 做饭 。'), '电视': S('我 喜欢 看 电视 。'), '下课': S('下午 四 点 下课 。'),
 '早上': S('我 早上 六 点 起床 。'), '时候': S('你 什么 时候 下班 ？'),
 '上班': S('爸爸 七 点 半 上班 。'), '中午': S('中午 我 吃 午饭 。'),
 '可以': S('我 可以 看 电视 吗 ？'), '很好': S('今天 很 好 。'),
 '一下': S('请 你 看 一下 。'), '一个小时': S('火车 要 一|yí 个 小时 。'),
}
# teks yang diucapkan untuk tiap contoh fitur (ASR/TTS bisa berbeda dari kunci)
FITUR_SAY = {'很好': '很好。', '一个小时': '一个小时。', '一下': '一下。'}

# tampilan pinyin untuk contoh fitur yang bukan satu kata di LEX
FITUR_PY = {'很好': 'hěn hǎo → hén hǎo', '一个小时': 'yī gè xiǎo shí → yí ge xiǎo shí'}
