"""Data Vocab-15 Jepang N5 (Selasa 8 Des 2026): Makan dan Minum. 15 kata inti + 3 kata tambahan.
V: (surface, kana, romaji, arti, kelas, kalimat contoh (DSL jalib), terjemahan {kunci:teks}, catatan)"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from jalib8 import Sent8

FIX = {'レストラン': 1, 'コンビニ': 2, 'メニュー': 3, 'ごはん': 4, '水': 5, 'お茶': 6, 'コーヒー': 7, 'パン': 1, '卵': 2, '魚': 3, '肉': 4,
       'おいしい': 5, '食べます': 6, '飲みます': 7, 'ください': 1, 'いくら': 2, 'ひとつ': 3, 'ふたつ': 4}


def S(dsl): return Sent8(dsl, fix=FIX)


def W(sf):
    """kata tunggal (kartu/opsi)"""
    v = VD[sf]
    return S('%s|%s|%s' % (sf, v[1], v[2]) if v[1] != sf else '%s|%s' % (sf, v[2]))


V = [
 ('レストラン', 'レストラン', 'resutoran', 'restoran', 'kata benda', 'ここ は レストラン|resutoran です 。', '{ここ:Di sini} adalah {レストラン:restoran}.', 'Katakana dari bahasa Inggris “restaurant”. Akhiran ん dibaca “n” penuh.'),
 ('コンビニ', 'コンビニ', 'konbini', 'minimarket, toko serba ada 24 jam (convenience store)', 'kata benda', 'コンビニ|konbini は ここ です 。', '{コンビニ:Minimarket} ada di {ここ:sini}.', 'Tambahan: tidak ada di daftar Tanos N5, tapi sangat umum. Singkatan dari コンビニエンスストア.'),
 ('メニュー', 'メニュー', 'menyuu', 'menu', 'kata benda', 'メニュー|menyuu を ください|kudasai 。', '{ください:Tolong beri saya} {メニュー:menu}-nya.', 'Tambahan (tidak ada di Tanos N5). ー = vokal ditahan: me-nyuu, bukan menyu.'),
 ('ごはん', 'ごはん', 'gohan', 'nasi; makanan (juga: makan)', 'kata benda', '私 は ごはん|gohan を 食べます|たべます|tabemasu 。', '{私:Aku} {食べます:makan} {ごはん:nasi}.', 'Bisa berarti nasi, juga “makan” secara umum (あさごはん sarapan). Ditulis kana; kanji 御飯/ご飯 tidak dipakai di kelas N5.'),
 ('水', 'みず', 'mizu', 'air (minum)', 'kata benda', '水|みず|mizu を ください|kudasai 。', '{ください:Tolong beri saya} {水:air}.', 'Kanji 水 termasuk 79 kanji N5. Di restoran Jepang air putih biasanya gratis (おみず).'),
 ('お茶', 'おちゃ', 'ocha', 'teh (teh hijau Jepang)', 'kata benda', '私 は お茶|おちゃ|ocha を 飲みます|のみます|nomimasu 。', '{私:Aku} {飲みます:minum} {お茶:teh}.', 'Kanji 茶 di luar 79 kanji N5, jadi diberi furigana. お = awalan sopan.'),
 ('コーヒー', 'コーヒー', 'koohii', 'kopi', 'kata benda', 'コーヒー|koohii を ください|kudasai 。', '{ください:Tolong beri saya} {コーヒー:kopi}.', 'ー menandai vokal panjang: koo-hii (4 ketukan: ko-o-hi-i).'),
 ('パン', 'パン', 'pan', 'roti', 'kata benda', '午前 七時|しちじ|shichiji に パン|pan を 食べます|たべます|tabemasu 。', '{午前:Pagi} jam tujuh {食べます:makan} {パン:roti}.', 'Dari bahasa Portugis “pão”. Dimakan: パンを食べます.'),
 ('卵', 'たまご', 'tamago', 'telur', 'kata benda', '卵|たまご|tamago を ふたつ|futatsu ください|kudasai 。', '{ください:Tolong beri saya} {卵:telur} {ふたつ:dua butir}.', 'Kanji 卵 di luar 79 kanji N5, jadi diberi furigana. Sering juga ditulis kana: たまご.'),
 ('魚', 'さかな', 'sakana', 'ikan', 'kata benda', '魚|さかな|sakana は おいしい|oishii です 。', '{魚:Ikan} itu {おいしい:enak}.', 'Kanji 魚 di luar 79 kanji N5, diberi furigana. Makanan khas Jepang: sushi, sashimi.'),
 ('肉', 'にく', 'niku', 'daging', 'kata benda', '私 は 肉|にく|niku を 食べます|たべます|tabemasu 。', '{私:Aku} {食べます:makan} {肉:daging}.', 'Kanji 肉 di luar 79 kanji N5, diberi furigana. Tambahan (Tanos hanya punya 牛肉 gyuuniku).'),
 ('おいしい', 'おいしい', 'oishii', 'enak (rasa)', 'kata sifat い', 'ごはん|gohan は おいしい|oishii です 。', '{ごはん:Nasinya} {おいしい:enak}.', 'Kata sifat い: bentuk sopan おいしいです, bentuk biasa おいしい. Ditulis oishii (ii = vokal panjang).'),
 ('食べます', 'たべます', 'tabemasu', 'makan', 'kata kerja (bentuk ます)', 'パン|pan を 食べます|たべます|tabemasu 。', '{食べます:Makan} {パン:roti}.', 'Bentuk kamus 食べる (taberu) dipakai santai. Kanji 食 termasuk 79 kanji N5.'),
 ('飲みます', 'のみます', 'nomimasu', 'minum', 'kata kerja (bentuk ます)', 'コーヒー|koohii を 飲みます|のみます|nomimasu 。', '{飲みます:Minum} {コーヒー:kopi}.', 'Bentuk kamus 飲む (nomu). Kanji 飲 di luar 79 kanji N5, diberi furigana.'),
 ('ください', 'ください', 'kudasai', 'tolong beri saya; mohon (meminta sesuatu)', 'ungkapan', 'お茶|おちゃ|ocha を ください|kudasai 。', '{ください:Tolong beri saya} {お茶:teh}.', 'Pola: benda + を + ください. Lebih sopan: おねがいします. Huruf u pada ku di kudasai hampir tak terdengar.'),
 ('いくら', 'いくら', 'ikura', 'berapa (harga)', 'kata tanya (tambahan)', 'コーヒー|koohii は いくら|ikura です か|ka 。', '{コーヒー:Kopi} {いくら:berapa} harganya?', 'Tambahan: untuk menanyakan harga. “r” Jepang: sekali sentuhan lidah.'),
 ('ひとつ', 'ひとつ', 'hitotsu', 'satu buah (penghitung umum)', 'penghitung (tambahan)', 'コーヒー|koohii を ひとつ|hitotsu ください|kudasai 。', 'Tolong {コーヒー:kopi} {ひとつ:satu}.', 'Tambahan: penghitung umum benda: ひとつ 1, ふたつ 2. “tsu” = bunyi ts.'),
 ('ふたつ', 'ふたつ', 'futatsu', 'dua buah (penghitung umum)', 'penghitung (tambahan)', 'パン|pan を ふたつ|futatsu ください|kudasai 。', 'Tolong {パン:roti} {ふたつ:dua}.', 'Tambahan: ふ dibaca antara h dan f (bibir tidak menutup rapat).'),
]
VD = {v[0]: v for v in V}
CORE = [v[0] for v in V[:15]]

# fitur bunyi (tabel beraudio): (judul, narasi (kana), contoh (surface), catatan)
FITUR = [
 ('Vokal panjang (ー dan ii)', 'ながいぼいん。ふたつぶん のばします。', ['コーヒー', 'メニュー', 'おいしい'], 'Vokal panjang = dua ketukan penuh: ko-o-hi-i, me-nyu-u, o-i-shi-i. Jangan dipendekkan: メニュー bukan メニュ.'),
 ('Bunyi ん', 'ん は ひとつぶん の おと です。', ['ごはん', 'パン', 'レストラン'], 'ん adalah ketukan sendiri, “n” yang ditahan satu ketukan. Di コンビニ, ん sebelum b terdengar seperti “m” (kombini).'),
 ('Vokal yang hampir tak terdengar (す, く)', 'です と ます の う は よわく なります。', ['食べます', '飲みます', 'ください'], 'su di tabemasu dan ku di kudasai hampir tanpa vokal (tab’mas, k’dasai). Tetap ucapkan ringan, jangan ditekan.'),
 ('R Jepang', 'ら り る れ ろ。', ['レストラン', 'いくら'], 'Ujung lidah menyentuh langit-langit sekali (antara r, l, dan d). Tidak bergetar seperti r Indonesia.'),
 ('Ts dan f: つ, ふ', 'つ と ふ。', ['ひとつ', 'ふたつ'], 'つ = ts (bukan “tu”); ふ = bunyi antara h dan f, bibir hanya sedikit dirapatkan.'),
 ('Pitch accent (tinggi-rendah)', 'たかい ひくい を まねして ください。', ['ごはん', 'パン', 'コーヒー'], 'Bahasa Jepang punya nada tinggi-rendah per ketukan. ごはん dan パン: ketukan pertama tinggi, lalu turun (go↘han, pa↘n). コーヒー: rendah, naik, tinggi, lalu turun di ketukan terakhir. Tiru turun-naiknya dari audio.'),
]
FITUR_EX = {  # kalimat singkat setelah tiap contoh (kana/kanji untuk TTS)
 'コーヒー': 'コーヒーを ください。', 'メニュー': 'メニューを ください。', 'おいしい': 'ごはんは おいしいです。',
 'ごはん': 'わたしは ごはんを たべます。', 'パン': 'パンを たべます。', 'レストラン': 'ここは レストランです。',
 '食べます': 'パンを たべます。', '飲みます': 'コーヒーを のみます。', 'ください': 'みずを ください。',
 'いくら': 'コーヒーは いくらですか。', 'ひとつ': 'コーヒーを ひとつ ください。', 'ふたつ': 'パンを ふたつ ください。',}
# pasangan/kelompok mirip: (judul, [surface...], catatan)
PAIRS = [
 ('ひとつ vs ふたつ', ['ひとつ', 'ふたつ'], 'Bunyi mirip, beda hanya konsonan awal dan vokal: hi-to-tsu (1) dan fu-ta-tsu (2).'),
 ('食べます vs 飲みます', ['食べます', '飲みます'], 'Sama-sama berakhiran ます, sering tertukar maknanya: ta-be-ma-su (makan) dan no-mi-ma-su (minum).'),
 ('ごはん vs パン', ['ごはん', 'パン'], 'Keduanya diakhiri ん: tahan satu ketukan penuh, tanpa vokal tambahan (gohan, bukan gohano).'),
 ('メニュー vs コーヒー', ['メニュー', 'コーヒー'], 'Sama-sama punya ー: tahan dua ketukan, jangan dipendekkan.'),
]
