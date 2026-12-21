"""Data Vocab-35 Jepang N5 (Selasa 22 Des 2026): Cuaca dan Musim. 15 kata inti + 3 kata tambahan.
V: (surface, kana, romaji, arti, kelas, kalimat contoh (DSL jalib), terjemahan {kunci:teks}, catatan)"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import jalib
from jalib8 import Sent8

jalib.PLAIN.update({'で': 'de', 'へ': 'e', 'から': 'kara', 'まで': 'made', 'だけ': 'dake', 'この': 'kono', 'あの': 'ano', 'も': 'mo', 'ね': 'ne', 'ありません': 'arimasen', 'に': 'ni', 'が': 'ga'})
jalib.KANAONLY.update({'ください': 'kudasai', 'どこ': 'doko', 'ここ': 'koko', 'すみません': 'sumimasen', 'はい': 'hai', 'いいえ': 'iie', 'いい': 'ii', 'ゆか': 'yuka', 'けんた': 'kenta', 'とても': 'totemo', 'どう': 'dou'})
jalib.LEX.update({'母': ('はは', 'haha'), '友だち': ('ともだち', 'tomodachi'), '日曜日': ('にちようび', 'nichiyoubi'), '土曜日': ('どようび', 'doyoubi')})

FIX = {'天気': 1, '雨': 2, '雪': 3, '風': 4, '春': 5, '夏': 6, '秋': 7, '冬': 1, '暑い': 2, '寒い': 3, '涼しい': 5, '暖かい': 6, '晴れ': 7, '傘': 7, '降ります': 4,
       '曇り': 3, '帽子': 3, 'コート': 4, '今日': 5, '明日': 6, '朝': 7, '公園': 3, '行きます': 4, '家': 5, '青い': 6}


def S(dsl): return Sent8(dsl, fix=FIX)


def W(sf):
    """kata tunggal (kartu/opsi)"""
    v = VD[sf]
    return S('%s|%s|%s' % (sf, v[1], v[2]) if v[1] != sf else '%s|%s' % (sf, v[2]))


V = [
 ('天気', 'てんき', 'tenki', 'cuaca', 'kata benda', '今日|きょう|kyou の 天気|てんき|tenki は いい です 。', '{天気:Cuaca} {今日:hari ini} bagus.', 'Kanji 天 dan 気 termasuk 79 kanji N5, tetap diberi furigana. 天気が いい = cuacanya bagus. Bunyi: te-n-ki (3 ketukan; ん adalah ketukan sendiri).'),
 ('雨', 'あめ', 'ame', 'hujan', 'kata benda', '今日|きょう|kyou は 雨|あめ|ame です 。', '{今日:Hari ini} {雨:hujan}.', 'Kanji 雨 termasuk 79 kanji N5. あめ = hujan; nada turun setelah あ (a↘me), berbeda dengan 飴 (permen) yang naik (a↗me).'),
 ('雪', 'ゆき', 'yuki', 'salju', 'kata benda', '冬|ふゆ|fuyu に 雪|ゆき|yuki が 降ります|ふります|furimasu 。', 'Pada {冬:musim dingin}, {雪:salju} {降ります:turun}.', 'Kanji 雪 di luar 79 kanji N5, diberi furigana. Hujan dan salju memakai kata kerja 降ります dan partikel が: 雪が 降ります. Bunyi yu-ki: き hampir tak terdengar (yu-k(i)).'),
 ('風', 'かぜ', 'kaze', 'angin', 'kata benda', '風|かぜ|kaze が 涼しい|すずしい|suzushii です 。', '{風:Angin} {涼しい:sejuk}.', 'Kanji 風 di luar 79 kanji N5, diberi furigana. 風 (かぜ, angin) dan 風邪 (かぜ, flu) berbunyi sama; konteks yang membedakan (kalau flu: 風邪を ひきます).'),
 ('春', 'はる', 'haru', 'musim semi', 'kata benda', '春|はる|haru に 公園|こうえん|kouen へ 行きます|いきます|ikimasu 。', 'Pada {春:musim semi} aku {行きます:pergi} ke {公園:taman}.', 'Kanji 春 di luar 79 kanji N5, diberi furigana. Waktu (musim) + に: 春に. Bunyi ha-ru: r ringan (satu ketukan lidah).'),
 ('夏', 'なつ', 'natsu', 'musim panas', 'kata benda', '夏|なつ|natsu は 暑い|あつい|atsui です 。', '{夏:Musim panas} itu {暑い:panas}.', 'Kanji 夏 di luar 79 kanji N5, diberi furigana. つ = tsu (t dan s menyatu), bukan “tu”. Bunyi na-tsu: u hampir tak terdengar.'),
 ('秋', 'あき', 'aki', 'musim gugur', 'kata benda', '秋|あき|aki は 涼しい|すずしい|suzushii です 。', '{秋:Musim gugur} itu {涼しい:sejuk}.', 'Kanji 秋 di luar 79 kanji N5, diberi furigana. あき (a-ki); き sering hampir tak berbunyi. Jangan dibaca “aki” dengan tekanan seperti bahasa Inggris.'),
 ('冬', 'ふゆ', 'fuyu', 'musim dingin', 'kata benda', '冬|ふゆ|fuyu は 寒い|さむい|samui です 。', '{冬:Musim dingin} itu {寒い:dingin}.', 'Kanji 冬 di luar 79 kanji N5, diberi furigana. ふ = fu: bibir hampir tertutup dan udara ditiup lembut, bukan f bahasa Inggris (gigi-bibir).'),
 ('暑い', 'あつい', 'atsui', 'panas (cuaca)', 'kata sifat い', '今日|きょう|kyou は とても|totemo 暑い|あつい|atsui です 。', '{今日:Hari ini} {とても:sangat} {暑い:panas}.', 'Kanji 暑 di luar 79 kanji N5, diberi furigana. 暑い = panas untuk cuaca atau ruangan; 熱い (juga あつい) = panas untuk benda dan minuman. Bunyi sama, kanji berbeda.'),
 ('寒い', 'さむい', 'samui', 'dingin (cuaca)', 'kata sifat い', '冬|ふゆ|fuyu の 朝|あさ|asa は 寒い|さむい|samui です 。', '{朝:Pagi} {冬:musim dingin} itu {寒い:dingin}.', 'Kanji 寒 di luar 79 kanji N5, diberi furigana. 寒い = dingin untuk cuaca atau badan; 冷たい (つめたい) = dingin untuk benda dan minuman. Lawan: 暑い.'),
 ('涼しい', 'すずしい', 'suzushii', 'sejuk', 'kata sifat い', '秋|あき|aki の 風|かぜ|kaze は 涼しい|すずしい|suzushii です 。', '{風:Angin} {秋:musim gugur} {涼しい:sejuk}.', 'Kanji 涼 di luar 79 kanji N5, diberi furigana. すずしい = su-zu-shi-i (4 ketukan); しい = shi + i, dua ketukan. Sejuk menyenangkan, berbeda dari 寒い yang terlalu dingin.'),
 ('暖かい', 'あたたかい', 'atatakai', 'hangat', 'kata sifat い', '今日|きょう|kyou は 暖かい|あたたかい|atatakai です ね 。', '{今日:Hari ini} {暖かい:hangat}, ya.', 'Kanji 暖 di luar 79 kanji N5, diberi furigana. あたたかい = a-ta-ta-ka-i (5 ketukan); kata hangat untuk cuaca dan benda. Lawan: 涼しい / 寒い.'),
 ('晴れ', 'はれ', 'hare', 'cerah', 'kata benda', '今日|きょう|kyou は 晴れ|はれ|hare です 。', '{今日:Hari ini} {晴れ:cerah}.', 'Kanji 晴 di luar 79 kanji N5, diberi furigana. 晴れ = hare (cerah); mirip bunyi dengan 春 (はる) dan 腫れ (bengkak). Pasangannya: 曇り (berawan) dan 雨 (hujan).'),
 ('傘', 'かさ', 'kasa', 'payung', 'kata benda', '私|わたし|watashi の 傘|かさ|kasa は 青い|あおい|aoi です 。', '{傘:Payung}{私:ku} {青い:biru}.', 'Kanji 傘 di luar 79 kanji N5, diberi furigana. Pola nada umum か↘さ (ka↘sa). Sering dipasangkan dengan 雨: 傘を 使います (memakai payung).'),
 ('降ります', 'ふります', 'furimasu', 'turun (hujan, salju)', 'kata kerja (bentuk ます)', '雨|あめ|ame が 降ります|ふります|furimasu 。', '{雨:Hujan} {降ります:turun}.', 'Kanji 降 di luar 79 kanji N5, diberi furigana. Hujan dan salju ditandai が: 雨が 降ります; bentuk negatif 降りません. Jangan tertukar dengan 降ります (turun dari kendaraan, ditulis おります) pada konteks lain.'),
 ('曇り', 'くもり', 'kumori', 'berawan', 'kata benda', '明日|あした|ashita は 曇り|くもり|kumori です 。', '{明日:Besok} {曇り:berawan}.', 'Tambahan: ada di daftar Tanos N5 tetapi di luar 15 kata inti kelas ini. Kanji 曇 di luar 79 kanji N5, diberi furigana. ku-mo-ri: tiga ketukan, r ringan.'),
 ('帽子', 'ぼうし', 'boushi', 'topi', 'kata benda', '帽子|ぼうし|boushi は 家|いえ|ie に あります|arimasu 。', '{帽子:Topi} ada di {家:rumah}.', 'Tambahan: ada di daftar Tanos N5 tetapi di luar 15 kata inti kelas ini. Kanji 帽 di luar 79 kanji N5, 子 termasuk 79 kanji N5. ぼうし = bo-u-shi (3 ketukan; おう dibaca “oo” panjang).'),
 ('コート', 'コート', 'kooto', 'mantel', 'kata benda (katakana)', '寒い|さむい|samui です から 、 コート|kooto を 着ます|きます|kimasu 。', 'Karena {寒い:dingin}, aku {着ます:memakai} {コート:mantel}.', 'Tambahan: ada di daftar Tanos N5 tetapi di luar 15 kata inti kelas ini. Katakana dari “coat”; ー memanjangkan vokal (ko-o-to, 3 ketukan). 着ます (kimasu) = memakai pakaian.'),
]
VD = {v[0]: v for v in V}
# kata pembanding (tidak termasuk 18 kartu): dipakai pada baris bunyi dan pasangan mirip
VD['飴'] = ('飴', 'あめ', 'ame', 'permen', 'kata benda', '飴|あめ|ame を ください 。', '{飴:Permen}, tolong.', '')
VD['風邪'] = ('風邪', 'かぜ', 'kaze', 'flu; masuk angin', 'kata benda', '風邪|かぜ|kaze です 。', '{風邪:Flu}.', '')
VD['熱い'] = ('熱い', 'あつい', 'atsui', 'panas (benda, minuman)', 'kata sifat い', '熱い|あつい|atsui お茶|ocha です 。', '{熱い:Panas} teh.', '')
VD['冷たい'] = ('冷たい', 'つめたい', 'tsumetai', 'dingin (benda, minuman)', 'kata sifat い', '冷たい|つめたい|tsumetai お茶|ocha です 。', '{冷たい:Dingin} teh.', '')
SHORT = {'天気': 'cuaca', '雨': 'hujan', '雪': 'salju', '風': 'angin', '春': 'musim semi', '夏': 'musim panas', '秋': 'musim gugur', '冬': 'musim dingin', '暑い': 'panas (cuaca)', '寒い': 'dingin (cuaca)',
         '涼しい': 'sejuk', '暖かい': 'hangat', '晴れ': 'cerah', '傘': 'payung', '降ります': 'turun (hujan, salju)', '曇り': 'berawan', '帽子': 'topi', 'コート': 'mantel', '飴': 'permen', '風邪': 'flu', '熱い': 'panas (benda)', '冷たい': 'dingin (benda)'}
CORE = [v[0] for v in V[:15]]
TAMBAHAN = ('曇り', '帽子', 'コート')

# fitur bunyi (tabel beraudio): (judul, narasi (kana), contoh (surface), catatan)
FITUR = [
 ('Akhiran い dan しい (あつい, さむい, すずしい, あたたかい)', 'い の おと を はっきり いいます。', ['暑い', '寒い', '涼しい', '暖かい'], 'い di akhir tetap dibaca jelas: a-tsu-i, sa-mu-i, su-zu-shi-i, a-ta-ta-ka-i. しい = shi + i (dua ketukan), jangan dipendekkan menjadi “shi”.'),
 ('Bunyi つ (tsu), ず, dan す', 'つ と す と ず の ちがい を きいて ください。', ['夏', '暑い', '涼しい'], 'つ = ts + u (lidah menyentuh gigi atas lalu mendesis), jangan dibaca “tu”: na-tsu, a-tsu-i. す = s lembut (su), ず = z (zu) dengan getaran suara: su-zu-shi-i.'),
 ('Bunyi ふ (fu)', 'ふ の おと を まねして ください。', ['冬', '降ります', '春'], 'ふ (fu) dibuat dengan bibir hampir tertutup, udara ditiup lembut, bukan f Inggris (gigi menyentuh bibir): fu-yu, fu-ri-ma-su. Bandingkan dengan は (ha) pada 春 (ha-ru).'),
 ('Bunyi r (ら行 ra-gyou)', 'らりるれろ。', ['春', '晴れ', '降ります'], 'r Jepang = satu ketukan ringan lidah di belakang gigi atas, antara r dan d: ha-ru, ha-re, fu-ri-ma-su. Jangan digulung.'),
 ('Jumlah ketukan (mora) sama panjang', 'みじかい ことば と ながい ことば を くらべます。', ['天気', '涼しい', '暖かい'], 'Tiap ketukan sama panjang: 天気 = te-n-ki (3), 涼しい = su-zu-shi-i (4), 暖かい = a-ta-ta-ka-i (5). ん dan い tetap dihitung sebagai ketukan sendiri.'),
 ('Pitch accent (tinggi-rendah)', 'たかい ひくい を まねして ください。', ['雨', '雪', '傘'], 'Pola umum (standar Tokyo; kamus aksen bisa sedikit berbeda): 雨 (a↘me) turun langsung setelah ketukan pertama, 傘 (ka↘sa) sama, 雪 (yu↗ki↘) naik lalu turun pada partikel. Dengarkan lalu tirukan naik-turunnya.'),
]
FITUR_EX = {  # kalimat singkat setelah tiap contoh (kana untuk TTS)
 '暑い': 'きょうは とても あつい です。', '寒い': 'ふゆの あさは さむい です。', '涼しい': 'あきの かぜは すずしい です。', '暖かい': 'きょうは あたたかい ですね。',
 '夏': 'なつは あつい です。', '冬': 'ふゆは さむい です。', '降ります': 'あめが ふります。', '春': 'はるに こうえんへ いきます。', '晴れ': 'きょうは はれ です。',
 '天気': 'きょうの てんきは いい です。', '雨': 'きょうは あめ です。', '雪': 'ふゆに ゆきが ふります。', '傘': 'わたしの かさは あおい です。', '飴': 'あめを ください。', '風邪': 'かぜです。', '風': 'かぜが すずしい です。',
 '熱い': 'あつい おちゃです。', '冷たい': 'つめたい おちゃです。', '秋': 'あきは すずしい です。', '曇り': 'あしたは くもり です。', '帽子': 'ぼうしは いえに あります。', 'コート': 'コートを きます。'}
# pasangan/kelompok mirip: (judul, [surface...], catatan)
PAIRS = [
 ('暑い vs 寒い', ['暑い', '寒い'], 'Dua kata berlawanan dengan akhiran sama (い): a-tsu-i (panas) dan sa-mu-i (dingin). Dengarkan awalnya: あつ- dan さむ-. Salah ucap berarti salah cuaca.'),
 ('涼しい vs 暖かい', ['涼しい', '暖かい'], 'Sama-sama enak dirasakan, tetapi panjang dan bunyinya beda: su-zu-shi-i (4 ketukan) dan a-ta-ta-ka-i (5 ketukan). Dengarkan jumlah ketukannya.'),
 ('雨 vs 雪', ['雨', '雪'], 'a-me (hujan) dan yu-ki (salju): bunyi vokal awal beda (a lawan yu). Pola nada: 雨 turun langsung (a↘me), 雪 naik dulu (yu↗ki↘).'),
 ('春 vs 晴れ', ['春', '晴れ'], 'Awal sama (は): ha-ru (musim semi) dan ha-re (cerah). Akhirnya beda vokal: る (ru) lawan れ (re). Dengarkan huruf terakhir.'),
]
