"""Data Vocab-39 Jepang N5 (Kamis 24 Des 2026): Rumah dan Kamar. 15 kata inti + 3 kata tambahan.
V: (surface, kana, romaji, arti, kelas, kalimat contoh (DSL jalib), terjemahan {kunci:teks}, catatan)"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import jalib
from jalib8 import Sent8

jalib.PLAIN.update({'で': 'de', 'へ': 'e', 'から': 'kara', 'まで': 'made', 'だけ': 'dake', 'この': 'kono', 'あの': 'ano', 'も': 'mo', 'ね': 'ne', 'ありません': 'arimasen', 'に': 'ni', 'が': 'ga', 'と': 'to'})
jalib.KANAONLY.update({'ください': 'kudasai', 'どこ': 'doko', 'ここ': 'koko', 'すみません': 'sumimasen', 'はい': 'hai', 'いいえ': 'iie', 'いい': 'ii', 'とても': 'totemo', 'どう': 'dou', 'いす': 'isu'})
jalib.LEX.update({'母': ('はは', 'haha'), '友だち': ('ともだち', 'tomodachi'), '日曜日': ('にちようび', 'nichiyoubi'), '土曜日': ('どようび', 'doyoubi')})

FIX = {'部屋': 1, '台所': 2, '窓': 3, '机': 4, 'いす': 5, 'ベッド': 6, 'テレビ': 7, '時計': 1, '庭': 2, '上': 3, '下': 7, '中': 6, '後ろ': 6, '広い': 7, '猫': 1, '犬': 5, '電気': 7, '冷蔵庫': 4,
       '私': 5, '小さい': 3, '母': 3, '外': 5, '本': 1, '隣': 6, '家': 4, '白い': 2, '天気': 1, '今日': 3}


def S(dsl): return Sent8(dsl, fix=FIX)


def W(sf):
    """kata tunggal (kartu/opsi)"""
    v = VD[sf]
    return S('%s|%s|%s' % (sf, v[1], v[2]) if v[1] != sf else '%s|%s' % (sf, v[2]))


V = [
 ('部屋', 'へや', 'heya', 'ruangan; kamar', 'kata benda', '私|わたし|watashi の 部屋|へや|heya は 小さい|ちいさい|chiisai です 。', '{部屋:Kamar} {私:ku} {小さい:kecil}.', 'Kanji 部 dan 屋 di luar 79 kanji N5, diberi furigana. 部屋 = kamar atau ruangan di dalam rumah. Bunyi he-ya (2 ketukan); や dibaca “ya” penuh.'),
 ('台所', 'だいどころ', 'daidokoro', 'dapur', 'kata benda', '母|はは|haha は 台所|だいどころ|daidokoro に います|imasu 。', '{母:Ibu} ada di {台所:dapur}.', 'Kanji 台 dan 所 di luar 79 kanji N5, diberi furigana. だいどころ = da-i-do-ko-ro (5 ketukan). Orang yang berada di dapur memakai います (makhluk hidup), bukan あります.'),
 ('窓', 'まど', 'mado', 'jendela', 'kata benda', '窓|まど|mado の 外|そと|soto に 庭|にわ|niwa が あります|arimasu 。', 'Di luar {窓:jendela} ada {庭:halaman}.', 'Kanji 窓 di luar 79 kanji N5, diberi furigana. Pola nada umum ma↘do (turun setelah ketukan pertama). 窓の 外 = di luar jendela.'),
 ('机', 'つくえ', 'tsukue', 'meja (belajar atau kerja)', 'kata benda', '机|つくえ|tsukue の 上|うえ|ue に 本|ほん|hon が あります|arimasu 。', 'Di {上:atas} {机:meja} ada {本:buku}.', 'Kanji 机 di luar 79 kanji N5, diberi furigana. つ = tsu (bukan “tu”). Vokal u pada tsu-ku hampir tak terdengar (tsk(u)e). 机 = meja tulis; meja makan = テーブル.'),
 ('いす', 'いす', 'isu', 'kursi', 'kata benda', '机|つくえ|tsukue の 下|した|shita に いす|isu が あります|arimasu 。', 'Di {下:bawah} {机:meja} ada {いす:kursi}.', 'Biasanya ditulis kana: いす (kanji 椅子 jarang dipakai). i-su (2 ketukan); u akhir lemah. いす = kursi umum.'),
 ('ベッド', 'ベッド', 'beddo', 'tempat tidur', 'kata benda (katakana)', '部屋|へや|heya に ベッド|beddo と 机|つくえ|tsukue が あります|arimasu 。', 'Di {部屋:kamar} ada {ベッド:tempat tidur} dan {机:meja}.', 'Katakana dari “bed”. ッ = jeda sepersekian detik sebelum d (be-d-do, 3 ketukan: be, ッ, do). と = “dan” untuk menyebut beberapa benda: ベッドと 机.'),
 ('テレビ', 'テレビ', 'terebi', 'televisi', 'kata benda (katakana)', 'テレビ|terebi は 部屋|へや|heya に あります|arimasu 。', '{テレビ:Televisi} ada di {部屋:kamar}.', 'Katakana dari “television” yang dipendekkan. te-re-bi (3 ketukan); r ringan satu ketukan lidah. Pola: Benda + は + Tempat + に あります.'),
 ('時計', 'とけい', 'tokei', 'jam (dinding atau tangan)', 'kata benda', '時計|とけい|tokei は 窓|まど|mado の 隣|となり|tonari に あります|arimasu 。', '{時計:Jam} ada di {隣:sebelah} {窓:jendela}.', 'Kanji 時 termasuk 79 kanji N5; 計 di luar, diberi furigana. けい dibaca “kee” (e panjang): to-ke-i (3 ketukan). Bisa berarti jam dinding maupun jam tangan.'),
 ('庭', 'にわ', 'niwa', 'halaman; taman rumah', 'kata benda', '私|わたし|watashi の 家|いえ|ie に 庭|にわ|niwa が あります|arimasu 。', '{家:Rumah} {私:ku} punya {庭:halaman}.', 'Kanji 庭 di luar 79 kanji N5, diberi furigana. 庭 = halaman milik rumah; 公園 (kouen) = taman umum. Bunyi ni-wa: わ = wa penuh (bukan partikel は).'),
 ('上', 'うえ', 'ue', 'atas; di atas', 'kata benda (posisi)', 'テレビ|terebi の 上|うえ|ue に 時計|とけい|tokei が あります|arimasu 。', 'Di {上:atas} {テレビ:TV} ada {時計:jam}.', 'Kanji 上 termasuk 79 kanji N5. Dibaca うえ saat berarti “atas” (bukan じょう). Pola: Benda A の 上 に Benda B が あります. Lawan: 下.'),
 ('下', 'した', 'shita', 'bawah; di bawah', 'kata benda (posisi)', 'ベッド|beddo の 下|した|shita に 本|ほん|hon が あります|arimasu 。', 'Di {下:bawah} {ベッド:tempat tidur} ada {本:buku}.', 'Kanji 下 termasuk 79 kanji N5. Dibaca した. Vokal i pada shi-ta nyaris tak terdengar (sh(i)ta). Lawan: 上 (うえ).'),
 ('中', 'なか', 'naka', 'dalam; di dalam', 'kata benda (posisi)', '部屋|へや|heya の 中|なか|naka に いす|isu が あります|arimasu 。', 'Di {中:dalam} {部屋:kamar} ada {いす:kursi}.', 'Kanji 中 termasuk 79 kanji N5. Dibaca なか (bukan ちゅう) saat berarti “dalam”. 部屋の 中 = di dalam kamar.'),
 ('後ろ', 'うしろ', 'ushiro', 'belakang', 'kata benda (posisi)', '家|いえ|ie の 後ろ|うしろ|ushiro に 庭|にわ|niwa が あります|arimasu 。', 'Di {後ろ:belakang} {家:rumah} ada {庭:halaman}.', 'Kanji 後 termasuk 79 kanji N5; ろ ditulis kana (okurigana). u-shi-ro (3 ketukan). Lawan: 前 (まえ, depan).'),
 ('広い', 'ひろい', 'hiroi', 'luas; lapang', 'kata sifat い', '庭|にわ|niwa は とても|totemo 広い|ひろい|hiroi です 。', '{庭:Halaman} {とても:sangat} {広い:luas}.', 'Kanji 広 di luar 79 kanji N5, diberi furigana. hi-ro-i (3 ketukan). Lawan: 狭い (せまい, sempit). Dipakai untuk ruangan, halaman, dan jalan; bukan untuk “banyak”.'),
 ('猫', 'ねこ', 'neko', 'kucing', 'kata benda', '猫|ねこ|neko は ベッド|beddo の 上|うえ|ue に います|imasu 。', '{猫:Kucing} ada di {上:atas} {ベッド:tempat tidur}.', 'Kanji 猫 di luar 79 kanji N5, diberi furigana. Hewan memakai います (bukan あります): 猫が います. Pola nada umum ne↘ko.'),
 ('犬', 'いぬ', 'inu', 'anjing', 'kata benda', '犬|いぬ|inu は 庭|にわ|niwa に います|imasu 。', '{犬:Anjing} ada di {庭:halaman}.', 'Tambahan: ada di daftar Tanos N5 tetapi di luar 15 kata inti kelas ini. Kanji 犬 di luar 79 kanji N5, diberi furigana. Hewan memakai います: 犬が います.'),
 ('電気', 'でんき', 'denki', 'lampu; listrik', 'kata benda', '机|つくえ|tsukue の 上|うえ|ue に 電気|でんき|denki が あります|arimasu 。', 'Di {上:atas} {机:meja} ada {電気:lampu}.', 'Tambahan: ada di daftar Tanos N5 tetapi di luar 15 kata inti kelas ini. Kanji 電 dan 気 termasuk 79 kanji N5. 電気 = listrik atau lampu; hati-hati dengan 天気 (cuaca) yang hampir sama bunyinya: de-n-ki vs te-n-ki.'),
 ('冷蔵庫', 'れいぞうこ', 'reizouko', 'kulkas', 'kata benda', '冷蔵庫|れいぞうこ|reizouko は 台所|だいどころ|daidokoro に あります|arimasu 。', '{冷蔵庫:Kulkas} ada di {台所:dapur}.', 'Tambahan: ada di daftar Tanos N5 tetapi di luar 15 kata inti kelas ini. Kanji 冷, 蔵, 庫 di luar 79 kanji N5, diberi furigana. re-i-zo-u-ko (5 ketukan); れい dibaca “ree”, ぞう dibaca “zoo”.'),
]
VD = {v[0]: v for v in V}
# kata pembanding (tidak termasuk 18 kartu): dipakai pada baris bunyi dan pasangan mirip
VD['白い'] = ('白い', 'しろい', 'shiroi', 'putih', 'kata sifat い', '猫|ねこ|neko は 白い|しろい|shiroi です 。', '{猫:Kucing} itu {白い:putih}.', '')
VD['天気'] = ('天気', 'てんき', 'tenki', 'cuaca', 'kata benda', '今日|きょう|kyou の 天気|てんき|tenki は いい です 。', '{今日:Hari ini} {天気:cuaca}nya bagus.', '')
SHORT = {'部屋': 'kamar', '台所': 'dapur', '窓': 'jendela', '机': 'meja', 'いす': 'kursi', 'ベッド': 'tempat tidur', 'テレビ': 'televisi', '時計': 'jam', '庭': 'halaman', '上': 'atas', '下': 'bawah',
         '中': 'dalam', '後ろ': 'belakang', '広い': 'luas', '猫': 'kucing', '犬': 'anjing', '電気': 'lampu; listrik', '冷蔵庫': 'kulkas', '白い': 'putih', '天気': 'cuaca'}
CORE = [v[0] for v in V[:15]]
TAMBAHAN = ('犬', '電気', '冷蔵庫')

# fitur bunyi (tabel beraudio): (judul, narasi (kana), contoh (surface), catatan)
FITUR = [
 ('Vokal panjang dalam kata (とけい, れいぞうこ, だいどころ)', 'ながい おと を はっきり いいます。', ['時計', '冷蔵庫', '台所'], 'けい dan れい dibaca “kee” dan “ree” (e panjang), ぞう dibaca “zoo” (o panjang), dan だい dibaca “dai”. Dengarkan: to-ke-e, re-e-zo-o-ko, da-i-do-ko-ro. Vokal panjang dihitung dua ketukan.'),
 ('Konsonan rangkap ッ (ベッド)', 'つまる おと に ちゅうい して ください。', ['ベッド'], 'ッ adalah jeda sepersekian detik sebelum d: be-(jeda)-do, bukan “bedo”. ベッド = 3 ketukan (be, ッ, do). Tahan sebentar sebelum do, tanpa memanjangkan e.'),
 ('Bunyi r (ら行 ra-gyou)', 'らりるれろ。', ['広い', '後ろ', '冷蔵庫', 'テレビ'], 'r Jepang = satu ketukan ringan lidah di belakang gigi atas, antara r dan d: hi-ro-i, u-shi-ro, re-i-zo-u-ko, te-re-bi. Jangan digulung seperti r bahasa Indonesia.'),
 ('Vokal yang hampir tak terdengar (u dan i)', 'こえ を ださない おと に ちゅうい。', ['机', '下'], 'Di antara dua konsonan tak bersuara, u dan i hampir hilang: 机 tsu-ku-e terdengar tsk(u)e; 下 shi-ta terdengar sh(i)ta. Bibir tidak membentuk vokalnya; yang terdengar hanya desisan.'),
 ('Jumlah ketukan (mora) sama panjang', 'みじかい ことば と ながい ことば を くらべます。', ['部屋', '窓', '台所', '冷蔵庫'], 'Tiap ketukan sama panjang: 部屋 = he-ya (2), 窓 = ma-do (2), 台所 = da-i-do-ko-ro (5), 冷蔵庫 = re-i-zo-u-ko (5). Kata panjang tidak boleh dipercepat sampai ketukannya hilang.'),
 ('Pitch accent (tinggi-rendah)', 'たかい ひくい を まねして ください。', ['猫', '窓', '犬'], 'Pola umum (standar Tokyo; kamus aksen bisa sedikit berbeda): 猫 (ne↘ko) dan 窓 (ma↘do) turun langsung setelah ketukan pertama, 犬 (i↗nu↘) naik lalu turun pada partikel. Dengarkan lalu tirukan naik-turunnya.'),
]
FITUR_EX = {  # kalimat singkat setelah tiap contoh (kana untuk TTS)
 '時計': 'とけいは まどの となりに あります。', '冷蔵庫': 'れいぞうこは だいどころに あります。', '台所': 'おかあさんは だいどころに います。', 'ベッド': 'へやに ベッドと つくえが あります。',
 '広い': 'にわは とても ひろい です。', '後ろ': 'いえの うしろに にわが あります。', 'テレビ': 'テレビは へやに あります。', '机': 'つくえの うえに ほんが あります。', '下': 'ベッドの したに ほんが あります。',
 '部屋': 'わたしの へやは ちいさい です。', '窓': 'まどの そとに にわが あります。', '猫': 'ねこは ベッドの うえに います。', '犬': 'いぬは にわに います。', 'いす': 'つくえの したに いすが あります。',
 '庭': 'わたしの いえに にわが あります。', '上': 'テレビの うえに とけいが あります。', '中': 'へやの なかに いすが あります。', '電気': 'つくえの うえに でんきが あります。', '白い': 'ねこは しろい です。', '天気': 'きょうの てんきは いい です。'}
# pasangan/kelompok mirip: (judul, [surface...], catatan)
PAIRS = [
 ('上 vs 下', ['上', '下'], 'Dua kata posisi berlawanan: u-e (atas) dan shi-ta (bawah). Bunyinya sangat berbeda, jadi dengarkan awalnya: う- dan し-. Salah ucap berarti letak benda terbalik.'),
 ('猫 vs 犬', ['猫', '犬'], 'ne-ko (kucing) dan i-nu (anjing): vokal awal beda (ね lawan い). Keduanya hewan sehingga memakai います, bukan あります.'),
 ('後ろ vs 白い', ['後ろ', '白い'], 'Mirip pada bagian tengah: u-shi-ro (belakang) dan shi-ro-i (putih). Bedanya ada di awal dan akhir: う di awal lawan い di akhir. Dengarkan posisi し.'),
 ('電気 vs 天気', ['電気', '天気'], 'Hanya satu konsonan yang berbeda: de-n-ki (lampu, listrik) dan te-n-ki (cuaca). d bersuara (getar), t tidak. Dengarkan awalnya: で- lawan て-.'),
]
