"""Data Vocab-29 Jepang N5 (Kamis 17 Des 2026): Belanja di Toko dan Konbini. 15 kata inti + 3 kata tambahan.
V: (surface, kana, romaji, arti, kelas, kalimat contoh (DSL jalib), terjemahan {kunci:teks}, catatan)"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import jalib
from jalib8 import Sent8

jalib.PLAIN.update({'で': 'de', 'へ': 'e', 'から': 'kara', 'まで': 'made', 'だけ': 'dake', 'この': 'kono', 'あの': 'ano', 'も': 'mo', 'ね': 'ne', 'ありません': 'arimasen'})
jalib.KANAONLY.update({'ください': 'kudasai', 'どこ': 'doko', 'ここ': 'koko', 'すみません': 'sumimasen', 'はい': 'hai', 'いいえ': 'iie', 'いい': 'ii', 'ゆか': 'yuka', 'けんた': 'kenta'})
jalib.LEX.update({'母': ('はは', 'haha'), '友だち': ('ともだち', 'tomodachi'), '日曜日': ('にちようび', 'nichiyoubi'), '土曜日': ('どようび', 'doyoubi')})

FIX = {'買います': 1, '店': 2, '買い物': 3, 'お金': 4, '財布': 5, '円': 6, '千': 7, '安い': 1, '高い': 2, '欲しい': 3, '全部': 4, '新しい': 5, '服': 6, '靴': 7, '色': 1,
       'シャツ': 2, 'レジ': 3, '袋': 4, '私': 5, '母': 3, '二百': 7, '三百': 1, '六百': 2, '八百': 3, '三千': 4, '八千': 5}


def S(dsl): return Sent8(dsl, fix=FIX)


def W(sf):
    """kata tunggal (kartu/opsi)"""
    v = VD[sf]
    return S('%s|%s|%s' % (sf, v[1], v[2]) if v[1] != sf else '%s|%s' % (sf, v[2]))


V = [
 ('買います', 'かいます', 'kaimasu', 'membeli', 'kata kerja (bentuk ます)', 'コンビニ|konbini で おにぎり|onigiri を 買います|かいます|kaimasu 。', '{買います:Membeli} onigiri di konbini.', 'Kanji 買 di luar 79 kanji N5, diberi furigana. Benda yang dibeli + を: おにぎりを 買います. Bunyi: ka-i-ma-su (ai = dua ketukan).'),
 ('店', 'みせ', 'mise', 'toko', 'kata benda', '駅|えき|eki の 前|まえ|mae に 店|みせ|mise が あります|arimasu 。', 'Di depan stasiun ada {店:toko}.', 'Kanji 店 di luar 79 kanji N5, diberi furigana. 店 (みせ) adalah toko secara umum; 服の 店 = toko pakaian.'),
 ('買い物', 'かいもの', 'kaimono', 'belanja; barang belanjaan', 'kata benda', '日曜日|にちようび|nichiyoubi に 買い物|かいもの|kaimono を します|shimasu 。', '{日曜日:Hari Minggu} aku {買い物:berbelanja}.', 'Kanji 買 dan 物 di luar 79 kanji N5, diberi furigana. 買い物を します = berbelanja (kata kerja します, bukan 買います).'),
 ('お金', 'おかね', 'okane', 'uang', 'kata benda', '今日|きょう|kyou は お金|おかね|okane が ありません 。', 'Hari ini aku tidak punya {お金:uang}.', 'Kanji 金 termasuk 79 kanji N5; お dipakai sebagai awalan sopan. Jangan tertukar dengan 円 (satuan yen): お金 adalah uangnya, 円 satuannya.'),
 ('財布', 'さいふ', 'saifu', 'dompet', 'kata benda', '私|わたし|watashi の 財布|さいふ|saifu は 家|いえ|ie に あります|arimasu 。', '{財布:Dompet}ku ada di rumah.', 'Kanji 財 dan 布 di luar 79 kanji N5, diberi furigana. さいふ = sa-i-fu (3 ketukan); ふ dibaca ringan dengan bibir hampir tidak ditutup.'),
 ('円', 'えん', 'en', 'yen (satuan uang)', 'kata bantu bilangan', 'この パン|pan は 二百|にひゃく|nihyaku 円|えん|en です 。', 'Roti ini {二百:dua ratus} {円:yen}.', 'Kanji 円 termasuk 79 kanji N5. Ditulis tepat setelah angka: 二百円 (nihyaku-en). 円 bunyi e-n: dua ketukan.'),
 ('千', 'せん', 'sen', 'seribu', 'bilangan', 'この 本|ほん|hon は 千|せん|sen 円|えん|en です 。', 'Buku ini {千:seribu} {円:yen}.', 'Kanji 千 termasuk 79 kanji N5. 三千 dibaca さんぜん (sanzen), 八千 はっせん (hassen): bunyi berubah.'),
 ('安い', 'やすい', 'yasui', 'murah', 'kata sifat い', 'この 店|みせ|mise は 安い|やすい|yasui です 。', '{店:Toko} ini {安い:murah}.', 'Kanji 安 di luar 79 kanji N5, diberi furigana. Lawan kata: 高い (mahal). す sering hampir tak terdengar: ya-s(u)-i.'),
 ('高い', 'たかい', 'takai', 'mahal; tinggi', 'kata sifat い', 'この 服|ふく|fuku は 高い|たかい|takai です 。', '{服:Pakaian} ini {高い:mahal}.', 'Kanji 高 termasuk 79 kanji N5. 高い berarti “mahal” untuk harga dan “tinggi” untuk benda; konteks menentukan.'),
 ('欲しい', 'ほしい', 'hoshii', 'ingin (punya benda)', 'kata sifat い', '新しい|あたらしい|atarashii 靴|くつ|kutsu が 欲しい|ほしい|hoshii です 。', 'Aku {欲しい:ingin} {靴:sepatu} {新しい:baru}.', 'Kanji 欲 di luar 79 kanji N5, diberi furigana. Benda yang diinginkan memakai が: 靴が 欲しい です. しい = shi-i (i panjang).'),
 ('全部', 'ぜんぶ', 'zenbu', 'semuanya; seluruhnya', 'kata keterangan', '全部|ぜんぶ|zenbu で 三百|さんびゃく|sanbyaku 円|えん|en です 。', '{全部:Semuanya} {三百:300} {円:yen}.', 'Kanji 全 dan 部 di luar 79 kanji N5, diberi furigana. 全部で = total keseluruhan. ん sebelum b terdengar seperti “m”: zem-bu.'),
 ('新しい', 'あたらしい', 'atarashii', 'baru', 'kata sifat い', '私|わたし|watashi は 新しい|あたらしい|atarashii 服|ふく|fuku を 買います|かいます|kaimasu 。', 'Aku {買います:membeli} {服:pakaian} {新しい:baru}.', 'Kanji 新 di luar 79 kanji N5, diberi furigana. あたらしい = a-ta-ra-shi-i (5 ketukan). Lawan: 古い (lama).'),
 ('服', 'ふく', 'fuku', 'pakaian', 'kata benda', '母|はは|haha は 服|ふく|fuku の 店|みせ|mise に 行きます|いきます|ikimasu 。', '{母:Ibuku} pergi ke {店:toko} {服:pakaian}.', 'Kanji 服 di luar 79 kanji N5, diberi furigana. 服 (ふく) = pakaian secara umum; 服の 店 = toko pakaian. u pada ふ/く dibaca sangat ringan.'),
 ('靴', 'くつ', 'kutsu', 'sepatu', 'kata benda', 'この 靴|くつ|kutsu は 安い|やすい|yasui です 。', '{靴:Sepatu} ini {安い:murah}.', 'Kanji 靴 di luar 79 kanji N5, diberi furigana. くつ = ku-tsu; tsu seperti “ts” dalam “mitsu”. Jangan tertukar dengan くち (mulut).'),
 ('色', 'いろ', 'iro', 'warna', 'kata benda', 'どんな|donna 色|いろ|iro が 好き|すき|suki です か 。', 'Kamu suka {色:warna} apa?', 'Kanji 色 di luar 79 kanji N5, diberi furigana. どんな 色 = warna seperti apa. 好き kembali dari Vocab 25.'),
 ('シャツ', 'シャツ', 'shatsu', 'kemeja', 'kata benda (katakana)', '新しい|あたらしい|atarashii シャツ|shatsu を 買います|かいます|kaimasu 。', 'Aku {買います:membeli} {シャツ:kemeja} {新しい:baru}.', 'Tambahan: ada di daftar Tanos N5 tetapi di luar 15 kata inti kelas ini. Katakana dari “shirt”; しゃ satu ketukan, ツ = tsu (ts), u hampir tak terdengar.'),
 ('レジ', 'レジ', 'reji', 'kasir; mesin kasir', 'kata benda (katakana)', 'レジ|reji に 行きます|いきます|ikimasu 。', 'Aku pergi ke {レジ:kasir}.', 'Tambahan: レジ ada di daftar N4 Tanos, jadi di luar daftar N5; dipakai karena sangat sering di toko dan konbini. Katakana dari “register”; r ringan.'),
 ('袋', 'ふくろ', 'fukuro', 'kantong; tas plastik', 'kata benda', '袋|ふくろ|fukuro を ください 。', 'Tolong beri {袋:kantong}.', 'Tambahan: 袋 di luar daftar N5 Tanos dan di luar 79 kanji N5, diberi furigana. ふくろ = fu-ku-ro (3 ketukan). Di konbini sering ditanya: 袋は いりますか (perlu kantong?).'),
]
VD = {v[0]: v for v in V}
# kata pembanding (tidak termasuk 18 kartu): dipakai pada baris bunyi dan pasangan mirip
VD['三百'] = ('三百', 'さんびゃく', 'sanbyaku', '300', 'bilangan', '三百|さんびゃく|sanbyaku 円|えん|en です 。', '{三百:300} yen.', '')
VD['六百'] = ('六百', 'ろっぴゃく', 'roppyaku', '600', 'bilangan', '六百|ろっぴゃく|roppyaku 円|えん|en です 。', '{六百:600} yen.', '')
VD['八百'] = ('八百', 'はっぴゃく', 'happyaku', '800', 'bilangan', '八百|はっぴゃく|happyaku 円|えん|en です 。', '{八百:800} yen.', '')
VD['三千'] = ('三千', 'さんぜん', 'sanzen', '3.000', 'bilangan', '三千|さんぜん|sanzen 円|えん|en です 。', '{三千:3.000} yen.', '')
VD['八千'] = ('八千', 'はっせん', 'hassen', '8.000', 'bilangan', '八千|はっせん|hassen 円|えん|en です 。', '{八千:8.000} yen.', '')
SHORT = {'買います': 'membeli', '店': 'toko', '買い物': 'belanja', 'お金': 'uang', '財布': 'dompet', '円': 'yen', '千': 'seribu', '安い': 'murah', '高い': 'mahal', '欲しい': 'ingin (punya benda)', '全部': 'semuanya',
         '新しい': 'baru', '服': 'pakaian', '靴': 'sepatu', '色': 'warna', 'シャツ': 'kemeja', 'レジ': 'kasir', '袋': 'kantong', '三百': '300', '六百': '600', '八百': '800', '三千': '3.000', '八千': '8.000'}
CORE = [v[0] for v in V[:15]]
TAMBAHAN = ('シャツ', 'レジ', '袋')

# fitur bunyi (tabel beraudio): (judul, narasi (kana), contoh (surface), catatan)
FITUR = [
 ('Bunyi ん (えん, せん, ぜんぶ)', 'ん は ひとつぶん の おと です。', ['円', '千', '全部'], 'ん adalah ketukan sendiri: e-n, se-n, ze-n-bu. Di akhir kata terdengar seperti “n”; sebelum b/p/m terdengar seperti “m” (zem-bu). Jangan dilewati.'),
 ('Ratusan dan ribuan berubah bunyi (さんびゃく, ろっぴゃく, はっぴゃく, さんぜん)', 'ひゃく と せん の おと が かわります。', ['三百', '六百', '八百', '三千'], '三百 = sanbyaku (b), 六百 = roppyaku (っぴゃ), 八百 = happyaku, 三千 = sanzen (z). Bunyi berubah mengikuti angka di depannya; harus dihafal sebagai satu unit.'),
 ('Akhiran い dan しい (たかい, やすい, あたらしい, ほしい)', 'い の おと を はっきり いいます。', ['高い', '安い', '新しい', '欲しい'], 'い di akhir tetap dibaca jelas: ta-ka-i, ya-su-i, a-ta-ra-shi-i, ho-shi-i. しい = shi + i (dua ketukan), jangan dipendekkan menjadi “shi”.'),
 ('Vokal yang hampir tak terdengar (す, し, つ)', 'う や い は よわく なります。', ['安い', '買います', 'シャツ'], 'Antara konsonan tak bersuara, vokal u/i hampir hilang: ya-s(u)-i, kai-mas(u), sha-ts(u). Mulut tetap membentuk bunyinya, tetapi suaranya sangat lemah.'),
 ('Bunyi r (ら行 ra-gyou)', 'らりるれろ。', ['新しい', '袋', 'レジ'], 'r Jepang dibuat dengan satu ketukan ringan lidah di belakang gigi atas, antara r dan d: a-ta-ra-shi-i, fu-ku-ro, re-ji. Jangan digulung.'),
 ('Pitch accent (tinggi-rendah)', 'たかい ひくい を まねして ください。', ['店', '靴', '色'], 'Pola umum (standar Tokyo; kamus aksen bisa sedikit berbeda): 店 (mi↗se↘), 靴 (ku↗tsu↘), 色 (i↗ro↘): naik pada ketukan pertama, tinggi pada kedua, lalu turun pada partikel. Dengarkan lalu tirukan naik-turunnya.'),
]
FITUR_EX = {  # kalimat singkat setelah tiap contoh (kana untuk TTS)
 '円': 'にひゃくえん です。', '千': 'この ほんは せんえん です。', '全部': 'ぜんぶで さんびゃくえん です。', '三百': 'さんびゃくえん です。', '六百': 'ろっぴゃくえん です。', '八百': 'はっぴゃくえん です。', '三千': 'さんぜんえん です。',
 '高い': 'この ふくは たかい です。', '安い': 'この みせは やすい です。', '新しい': 'あたらしい ふくを かいます。', '欲しい': 'あたらしい くつが ほしい です。', '買います': 'おにぎりを かいます。', 'シャツ': 'あたらしい シャツを かいます。',
 '袋': 'ふくろを ください。', 'レジ': 'レジに いきます。', '店': 'えきの まえに みせが あります。', '靴': 'この くつは やすい です。', '色': 'どんな いろが すき ですか。'}
# pasangan/kelompok mirip: (judul, [surface...], catatan)
PAIRS = [
 ('安い vs 高い', ['安い', '高い'], 'Dua kata berlawanan yang akhirnya sama (い): ya-su-i (murah) dan ta-ka-i (mahal). Dengarkan huruf pertama: ya- dan ta-. Salah ucap berarti salah harga.'),
 ('買います vs 買い物', ['買います', '買い物'], 'Kanji awal sama (買), bacaan beda: kai-ma-su (kata kerja membeli) dan kai-mo-no (kata benda belanja). Kata kerjanya selalu berakhir ます.'),
 ('千 vs 全部', ['千', '全部'], 'せん (sen, tanpa getaran suara di awal) lawan ぜん (zen, ada getaran suara di awal). Letakkan jari di leher: z bergetar, s tidak.'),
 ('服 vs 袋', ['服', '袋'], 'Awal sama (ふく): fu-ku (pakaian, 2 ketukan) dan fu-ku-ro (kantong, 3 ketukan). Dengarkan panjangnya.'),
]
