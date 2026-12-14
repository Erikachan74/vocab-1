"""Data Vocab-24 (Mandarin HSK 1, Selasa 15 Des 2026): Di Rumah: Kamar dan Barang."""
import zhlib
from zh1215_v_s import *

# (hz, pinyin untuk glyph, arti, kelas, kalimat, terjemahan, catatan bunyi)
V = [
 ('房间', 'fáng jiān', 'kamar; ruangan', 'kata benda', S('这个 房间 很 大 。'), '{房间:Kamar} {这个:ini} {很:sangat} {大:besar}.', 'fáng nada 2 (naik), jiān nada 1 (tinggi datar). f- = gigi atas menyentuh bibir bawah (bukan h-); -ang diakhiri -ng, -ian diakhiri -n. 房间 = kamar di dalam rumah atau hotel.'),
 ('桌子', 'zhuō zi', 'meja', 'kata benda', S('上 桌子 有 一 本 书 。'.replace('上 桌子', '桌子 上')), '{上:Di atas} {桌子:meja} {有:ada} {一:satu} {本:buah} {书:buku}.', 'zhuō nada 1 + zi netral (pendek, ringan). zh- lidah menggulung tanpa hembusan; -uo = “uo” cepat. Beda dari 做 zuò (z- lidah rata). 桌子 = meja; 子 hanya akhiran kata benda.'),
 ('椅子', 'yǐ zi', 'kursi', 'kata benda', S('椅子 在 桌子 前边 。'), '{椅子:Kursi} {在:ada} {前边:di depan} {桌子:meja}.', 'yǐ nada 3 (rendah) + zi netral. Nada 3 sebelum suku netral tetap rendah. Awal y- seperti “i” singkat; jangan tertukar dengan 一 yī atau 医 yī.'),
 ('手机', 'shǒu jī', 'ponsel', 'kata benda', S('我 的 手机 在 桌子 上 。'), '{手机:Ponselku} {在:ada} {上:di atas} {桌子:meja}.', 'shǒu nada 3 + jī nada 1: rendah lalu tinggi datar; di ucapan cepat shǒu hanya turun. sh- lidah menggulung. 手 = tangan, 机 = mesin, jadi 手机 = ponsel.'),
 ('东西', 'dōng xi', 'barang; benda', 'kata benda', S('房间 里 有 很 多 东西 。'), '{里:Di dalam} {房间:kamar} {有:ada} {很:sangat} {多:banyak} {东西:barang}.', 'dōng nada 1, xi netral. 东西 dibaca dōng xi saat berarti “barang”; dibaca dōng xī (nada 1 penuh) hanya untuk arah “timur dan barat”. -ong diakhiri -ng.'),
 ('住', 'zhù', 'tinggal; menetap', 'kata kerja', S('我 住 在 这里 。'), '{我:Aku} {住:tinggal} {在:di} {这里:sini}.', 'zhù nada 4 (turun tegas). zh- lidah menggulung tanpa hembusan; -u bibir bulat. Pola: 住 + 在 + tempat (住在这里 = tinggal di sini).'),
 ('找', 'zhǎo', 'mencari', 'kata kerja', S('我 在 找 我 的 手机 。'), '{我:Aku} {在:sedang} {找:mencari} {手机:ponselku}.', 'zhǎo nada 3 (rendah). zh- lidah menggulung tanpa hembusan; -ao = “ao” seperti “au”. 在 + kata kerja = sedang melakukan: 我在找手机 = aku sedang mencari ponsel.'),
 ('这里', 'zhè lǐ', 'di sini; sini', 'kata ganti tempat', S('这里 是 我 的 房间 。'), '{这里:Di sini} {是:adalah} {房间:kamarku}.', 'zhè nada 4 + lǐ nada 3. 这里 = “di sini”, tempat yang dekat; di percakapan sering terdengar zhèr (这儿). Sepasang dengan 那里 (di sana) dan 哪里 (di mana).'),
 ('那里', 'nà lǐ', 'di sana; sana', 'kata ganti tempat', S('那里 有 一 个 杯子 。'), '{那里:Di sana} {有:ada} {一:satu} {个:buah} {杯子:gelas}.', 'nà nada 4 + lǐ nada 3. n- ujung lidah di gusi atas. Bandingkan 哪里 nǎ lǐ (nada 3 pada suku pertama): 那 itu “di sana”, 哪 itu “mana”.'),
 ('哪里', 'nǎ lǐ', 'di mana; mana', 'kata tanya', S('你 的 手机 在 哪里 ？'), '{手机:Ponselmu} {在:ada} {哪里:di mana}?', 'nǎ nada 3 + lǐ nada 3: dua nada 3 berurutan, jadi nǎ diucapkan ná (naik). Ditulis nǎ lǐ, terdengar ná lǐ. Bentuk percakapan: 哪儿 nǎr.'),
 ('这边', 'zhè biān', 'sisi ini; sebelah sini', 'kata ganti tempat', S('请 来 这边 。'), '{请:Silakan} {来:datang} {这边:ke sebelah sini}.', 'zhè nada 4 + biān nada 1. b- tanpa hembusan; -ian diakhiri -n. 边 = sisi; 这边 menunjuk arah/sisi yang dekat dan sering dipakai sambil memberi isyarat.'),
 ('那边', 'nà biān', 'sisi sana; sebelah sana', 'kata ganti tempat', S('他 在 那边 看 书 。'), '{他:Dia} {在:di} {那边:sebelah sana} {看:membaca} {书:buku}.', 'nà nada 4 + biān nada 1. Pasangan 这边 (sebelah sini). 那边 lebih menunjuk satu sisi atau arah daripada 那里 yang menunjuk satu titik.'),
 ('这些', 'zhè xiē', 'ini (jamak); hal-hal ini', 'kata ganti penunjuk', S('这些 东西 都 是 我 的 。'), '{这些:Barang-barang ini} {都:semuanya} {是:adalah} milikku.', 'zhè nada 4 + xiē nada 1. x- lidah rata, bibir tersenyum; bukan sh-. 这些 = “ini” untuk banyak benda (jamak dari 这个). Biasanya diikuti kata benda: 这些书.'),
 ('那些', 'nà xiē', 'itu (jamak); hal-hal itu', 'kata ganti penunjuk', S('那些 书 在 椅子 上 。'), '{那些:Buku-buku itu} {在:ada} {上:di atas} {椅子:kursi}.', 'nà nada 4 + xiē nada 1. Jamak dari 那个. 那些 = “itu” untuk banyak benda yang agak jauh: 那些书.'),
 ('有的', 'yǒu de', 'ada yang; sebagian', 'kata ganti', S('桌子 上 的 东西 ， 有的 是 书 ， 有的 是 杯子 。'), '{东西:Barang-barang} di atas {桌子:meja}, {有的:ada yang} buku, {有的:ada yang} gelas.', 'yǒu nada 3 + de netral (ringan). 有的 = sebagian dari sekelompok benda atau orang; biasanya dipakai berpasangan: 有的…，有的… (ada yang …, ada yang …).'),
 # pendukung (sudah diajarkan)
 ('电脑', 'diàn nǎo', 'komputer', 'kata benda', S('我 想 买 一 个 新 电脑 。'), '{我:Aku} {想:ingin} {买:membeli} {一:satu} {个:buah} {新:baru} {电脑:komputer}.', '(pendukung) diàn nada 4 + nǎo nada 3. 电 = listrik, 脑 = otak, jadi 电脑 = komputer. Barang yang sering ada di atas meja kamar.'),
 ('杯子', 'bēi zi', 'gelas; cangkir', 'kata benda', S('桌子 上 有 两 个 杯子 。'.replace('桌子 上', '上 桌子').replace('上 桌子', '桌子 上')), '{上:Di atas} {桌子:meja} {有:ada} {两:dua} {个:buah} {杯子:gelas}.', '(pendukung) bēi nada 1 + zi netral. b- tanpa hembusan. Kata satuan untuk gelas: 一个杯子 (satu gelas); 一杯水 = segelas air.'),
 ('上', 'shàng', 'atas; di atas', 'kata arah', S('书 在 桌子 上 。'), '{书:Buku} {在:ada} {桌子:meja} {上:di atas}.', '(pendukung) shàng nada 4. sh- lidah menggulung. Kata arah ditaruh SESUDAH tempat: 桌子上 (di atas meja), bukan sebelum seperti bahasa Indonesia “di atas meja”.'),
 ('里', 'lǐ', 'dalam; di dalam', 'kata arah', S('手机 在 房间 里 。'), '{手机:Ponsel} {在:ada} {房间:kamar} {里:di dalam}.', '(pendukung) lǐ nada 3. l- ujung lidah di gusi atas. 里 mengikuti tempat: 房间里 (di dalam kamar), 家里 (di dalam rumah). Lawan: 外 wài (luar).'),
]
# pasangan bunyi mirip: (judul, [(hz, pinyin, arti, kalimat) x2])
PAIRS = [
 ('那里 nà lǐ vs 哪里 nǎ lǐ', [('那里', 'nà lǐ', 'di sana', S('那里 有 一 个 杯子 。')), ('哪里', 'nǎ lǐ', 'di mana', S('你 的 手机 在 哪里 ？'))]),
 ('住 zhù vs 找 zhǎo', [('住', 'zhù', 'tinggal', S('我 住 在 这里 。')), ('找', 'zhǎo', 'mencari', S('我 在 找 我 的 手机 。'))]),
 ('桌子 zhuō zi vs 做 zuò', [('桌子', 'zhuō zi', 'meja', S('我 的 手机 在 桌子 上 。')), ('做', 'zuò', 'membuat; memasak', S('妈妈 在 做 饭 。'))]),
 ('这边 zhè biān vs 这些 zhè xiē', [('这边', 'zhè biān', 'sisi ini', S('请 来 这边 。')), ('这些', 'zhè xiē', 'ini (jamak)', S('这些 东西 都 是 我 的 。'))]),
]
PAIR_NOTES = ['那 (nà, nada 4) = “itu/di sana”; 哪 (nǎ, nada 3) = “mana”. Konsonan dan akhiran sama, hanya nada suku pertama yang beda. Dengarkan 那里 turun tegas, 哪里 rendah (dan terdengar ná lǐ).',
              '住 (zhù) dan 找 (zhǎo) sama-sama zh- (lidah menggulung, tanpa hembusan). Bedanya akhiran -u (bibir bulat) vs -ao, dan nada 4 vs nada 3.',
              '桌子 berawal zh- (lidah menggulung); 做 berawal z- (lidah rata, ujung lidah di belakang gigi). Dengarkan: zhuō zi dengan lidah ke belakang, zuò dengan lidah rata.',
              '这边 dan 这些 sama-sama berawal zhè; suku kedua yang membedakan: biān (b-, akhiran -n) vs xiē (x-, lidah rata, bibir tersenyum).']
FITUR = [
 ('Nada 1 (tinggi datar)', '第一声，声音又高又平。', ['东西', '手机'], 'Tinggi dan datar seperti nada panjang “aaa”: 东 dōng, 机 jī, 间 jiān, 桌 zhuō.'),
 ('Nada 2 (naik)', '第二声，声音从低往上升。', ['房间', '回'], 'Naik seperti bertanya “hah?”: 房 fáng, 回 huí. Suara naik tegas dari rendah ke tinggi.'),
 ('Nada 3 (rendah)', '第三声，声音很低。', ['找', '椅子'], 'Rendah dan sedikit turun lalu naik tipis: 找 zhǎo, 椅 yǐ, 手 shǒu, 里 lǐ.'),
 ('Nada 4 (turun)', '第四声，声音从高往下降。', ['住', '这里', '那里'], 'Turun tegas dan cepat: 住 zhù, 这 zhè, 那 nà, 上 shàng.'),
 ('Nada netral', '轻声，又短又轻。', ['桌子', '东西', '杯子'], 'Suku kata ringan dan pendek, tanpa tanda nada: 桌子 zhuō zi, 东西 dōng xi, 杯子 bēi zi. Akhiran 子 hampir selalu netral.'),
 ('Dua nada 3 berurutan', '两个第三声在一起，第一个读第二声。', ['哪里', '很小'], '哪里 ditulis nǎ lǐ, diucapkan ná lǐ; 很小 hěn xiǎo diucapkan hén xiǎo. Suku pertama naik, suku kedua tetap rendah.'),
 ('Perubahan nada 一 (yī → yí / yì)', '一个，一本，一变调。', ['一个', '一本'], '一 sebelum nada 4 dibaca yí (一个 yí ge); sebelum nada 1, 2, 3 dibaca yì (一本 yì běn). Tulisan dasarnya yī, tetapi di kalimat diucapkan berbeda.'),
 ('Perubahan nada 不 (bù → bú)', '不在，不是，不变调。', ['不在', '不是'], '不 (bù) berubah menjadi bú sebelum nada 4: 不在 bú zài (tidak ada di), 不是 bú shì (bukan).'),
 ('zh- (lidah menggulung) dan z- (lidah rata)', '桌子，找，这里，舌头的位置。', ['桌子', '找', '这里'], 'zh-: ujung lidah naik ke langit-langit, tanpa hembusan: 桌 zhuō, 找 zhǎo, 这 zhè. z-: ujung lidah rata di belakang gigi: 做 zuò, 在 zài.'),
 ('Akhiran -n dan -ng', '房间，东西，这边，最后的声音不一样。', ['房间', '东西', '这边'], '-ng: pangkal lidah ke belakang, mulut tetap terbuka (房 fáng, 东 dōng). -n: ujung lidah menyentuh gigi atas (间 jiān, 边 biān). 房间 memuat keduanya.'),
]
FITUR_EX = {
 '东西': S('房间 里 有 很 多 东西 。'), '手机': S('我 的 手机 在 桌子 上 。'),
 '房间': S('这个 房间 很 大 。'), '回': S('你 回 家 吧 。'),
 '找': S('我 在 找 我 的 手机 。'), '椅子': S('椅子 在 桌子 前边 。'),
 '住': S('我 住 在 这里 。'), '这里': S('这里 是 我 的 房间 。'), '那里': S('那里 有 一 个 杯子 。'),
 '桌子': S('桌子 上 有 一 本 书 。'), '杯子': S('桌子 上 有 两 个 杯子 。'),
 '哪里': S('你 的 手机 在 哪里 ？'), '很小': S('这个 房间 很 小 。'),
 '一个': S('我 有 一 个 杯子 。'), '一本': S('我 有 一 本 书 。'),
 '不在': S('我 的 手机 不 在 这里 。'), '不是': S('这 不 是 我 的 房间 。'),
 '这边': S('请 来 这边 。'),
}
# teks yang diucapkan untuk tiap contoh fitur
FITUR_SAY = {'很小': '很小。', '一个': '一个。', '一本': '一本。', '不在': '不在。', '不是': '不是。'}
SAYW = {}

# tampilan pinyin untuk contoh fitur yang bukan satu kata di LEX
FITUR_PY = {'很小': 'hěn xiǎo → hén xiǎo', '一个': 'yī gè → yí ge', '一本': 'yī běn → yì běn', '不在': 'bù zài → bú zài', '不是': 'bù shì → bú shì'}
