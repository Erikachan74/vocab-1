"""Data Vocab-45 Jepang N5 (Selasa 29 Des 2026): Kesehatan: ke Dokter dan Apotek. 15 kata inti + 3 kata tambahan.
V: (surface, kana, romaji, arti, kelas, kalimat contoh (DSL jalib), terjemahan {kunci:teks}, catatan)"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import jalib
from jalib8 import Sent8

jalib.PLAIN.update({'で': 'de', 'へ': 'e', 'から': 'kara', 'まで': 'made', 'だけ': 'dake', 'この': 'kono', 'あの': 'ano', 'も': 'mo', 'ね': 'ne', 'ありません': 'arimasen', 'に': 'ni', 'が': 'ga', 'と': 'to', 'です': 'desu', 'か': 'ka'})
jalib.KANAONLY.update({'ください': 'kudasai', 'どこ': 'doko', 'ここ': 'koko', 'すみません': 'sumimasen', 'はい': 'hai', 'いいえ': 'iie', 'いい': 'ii', 'とても': 'totemo', 'どう': 'dou', 'いす': 'isu', 'やさしい': 'yasashii', 'ちょっと': 'chotto'})
jalib.LEX.update({'母': ('はは', 'haha'), '友だち': ('ともだち', 'tomodachi'), '日曜日': ('にちようび', 'nichiyoubi'), '土曜日': ('どようび', 'doyoubi')})

FIX = {'病院': 1, '医者': 2, '薬': 3, '風邪': 4, '頭': 5, '体': 6, '歯': 7, '手': 1, '足': 2, '目': 3, '痛い': 4, '病気': 5, '元気': 6, '休みます': 7, '大丈夫': 1, '熱': 2, 'お腹': 3, '咳': 4,
       '私': 5, '母': 3, '今日': 3, '朝': 2, '昨日': 6, '会社': 6, '風': 4, '重い': 1, '行きます': 7, '飲みます': 6}


def S(dsl): return Sent8(dsl, fix=FIX)


def W(sf):
    """kata tunggal (kartu/opsi)"""
    v = VD[sf]
    return S('%s|%s|%s' % (sf, v[1], v[2]) if v[1] != sf else '%s|%s' % (sf, v[2]))


V = [
 ('病院', 'びょういん', 'byouin', 'rumah sakit; klinik', 'kata benda', '私|わたし|watashi は 病院|びょういん|byouin へ 行きます|いきます|ikimasu 。', '{私:Aku} pergi ke {病院:rumah sakit}.',
  'Kanji 病 dan 院 di luar 79 kanji N5, diberi furigana. びょう dibaca “byoo” (o panjang); び+ょ = satu ketukan, jadi びょういん = 4 ketukan (byo-u-i-n). 病院 mencakup klinik dan rumah sakit besar.'),
 ('医者', 'いしゃ', 'isha', 'dokter', 'kata benda', '医者|いしゃ|isha は やさしい|yasashii です 。', '{医者:Dokter} itu baik hati.',
  'Kanji 医 dan 者 di luar 79 kanji N5, diberi furigana. しゃ = satu ketukan (sha), jadi いしゃ = 2 ketukan. Menyebut dokter secara langsung biasanya 先生 (せんせい): 「先生、お願いします」.'),
 ('薬', 'くすり', 'kusuri', 'obat', 'kata benda', '朝|あさ|asa 薬|くすり|kusuri を 飲みます|のみます|nomimasu 。', '{朝:Pagi hari} aku minum {薬:obat}.',
  'Kanji 薬 di luar 79 kanji N5, diberi furigana. Obat “diminum” = 飲みます (bukan 食べます). u pertama pada ku-su-ri sering nyaris tak terdengar (k(u)suri).'),
 ('風邪', 'かぜ', 'kaze', 'flu; masuk angin', 'kata benda', '私|わたし|watashi は 風邪|かぜ|kaze です 。', '{私:Aku} terkena {風邪:flu}.',
  'Kanji 風 dan 邪 di luar 79 kanji N5, diberi furigana. 風邪 (flu) dan 風 (かぜ, angin) dibaca sama; konteks yang membedakan. Frasa umum: 風邪です (aku terkena flu).'),
 ('頭', 'あたま', 'atama', 'kepala', 'kata benda', '頭|あたま|atama が 痛い|いたい|itai です 。', '{頭:Kepalaku} {痛い:sakit}.',
  'Kanji 頭 di luar 79 kanji N5, diberi furigana. a-ta-ma (3 ketukan), tiap suku kata sama panjang. Pola: 頭が 痛いです = kepalaku sakit (bagian tubuh + が).'),
 ('体', 'からだ', 'karada', 'badan; tubuh', 'kata benda', '体|からだ|karada が 重い|おもい|omoi です 。', '{体:Badanku} terasa berat.',
  'Kanji 体 di luar 79 kanji N5, diberi furigana. ra pada ka-ra-da adalah satu ketukan ringan lidah (bukan r digulung). 体 = seluruh badan; 体が 重い = badan terasa lesu (重い muncul di Listening 46).'),
 ('歯', 'は', 'ha', 'gigi', 'kata benda', '歯|は|ha は 白い|しろい|shiroi です 。', '{歯:Gigi} itu {白い:putih}.',
  'Kanji 歯 di luar 79 kanji N5, diberi furigana. 歯 dibaca は (ha), sedangkan partikel は dibaca wa; keduanya sering bersebelahan: 歯は ... (ha wa). Hanya 1 ketukan.'),
 ('手', 'て', 'te', 'tangan', 'kata benda', '手|て|te が 冷たい|つめたい|tsumetai です 。', '{手:Tanganku} {冷たい:dingin}.',
  'Kanji 手 di luar 79 kanji N5, diberi furigana. て = te, 1 ketukan; vokal e pendek dan jelas (bukan “tee”). 手 mencakup tangan dan lengan bawah.'),
 ('足', 'あし', 'ashi', 'kaki', 'kata benda', '足|あし|ashi が 痛い|いたい|itai です 。', '{足:Kakiku} {痛い:sakit}.',
  'Kanji 足 di luar 79 kanji N5, diberi furigana. あし = a-shi (2 ketukan); jangan tertukar dengan あさ (朝, pagi): sh lawan s. 足 bisa berarti kaki atau tungkai.'),
 ('目', 'め', 'me', 'mata', 'kata benda', '目|め|me が 大きい|おおきい|ookii です 。', '{目:Matanya} {大きい:besar}.',
  'Kanji 目 di luar 79 kanji N5, diberi furigana. め = me, 1 ketukan. Dalam kalimat 目が 痛い (mataku sakit) pola sama dengan 頭が 痛い.'),
 ('痛い', 'いたい', 'itai', 'sakit; nyeri', 'kata sifat い', '今日|きょう|kyou は 体|からだ|karada が 痛い|いたい|itai です 。', '{今日:Hari ini} {体:badanku} {痛い:sakit}.',
  'Kanji 痛 di luar 79 kanji N5, diberi furigana. i-ta-i (3 ketukan). Kata sifat い: negatif 痛く ありません, bentuk sopan 痛いです. Ucapan spontan 痛い！ = “aduh!”.'),
 ('病気', 'びょうき', 'byouki', 'penyakit; sakit', 'kata benda', '母|はは|haha は 病気|びょうき|byouki です 。', '{母:Ibuku} sedang {病気:sakit}.',
  'Kanji 病 dan 気: 気 termasuk 79 kanji N5; 病 diberi furigana. びょう dibaca “byoo”, 病気 = 3 ketukan (byo-u-ki). 病気 lebih umum dan serius daripada 風邪.'),
 ('元気', 'げんき', 'genki', 'sehat; bugar; bersemangat', 'kata sifat な / kata benda', '私|わたし|watashi は 元気|げんき|genki です 。', '{私:Aku} {元気:sehat}.',
  'Kanji 元 di luar 79 kanji N5, diberi furigana; 気 termasuk N5. ge-n-ki (3 ketukan; ん satu ketukan sendiri). Sapaan: お元気ですか? = apa kabar? 元気です = baik/sehat.'),
 ('休みます', 'やすみます', 'yasumimasu', 'istirahat; tidak masuk (kerja)', 'kata kerja ます', '今日|きょう|kyou は 会社|かいしゃ|kaisha を 休みます|やすみます|yasumimasu 。', '{今日:Hari ini} aku {休みます:tidak masuk} {会社:kantor}.',
  'Kanji 休 termasuk 79 kanji N5; ます ditulis kana (okurigana). Bentuk te: 休んで (やすんで). Bisa berarti istirahat atau tidak masuk (kerja/sekolah): 会社を 休みます. su pada -masu hampir tak terdengar.'),
 ('大丈夫', 'だいじょうぶ', 'daijoubu', 'baik-baik saja; tidak apa-apa', 'kata sifat な', '大丈夫|だいじょうぶ|daijoubu です か 。', '{大丈夫:Baik-baik saja} kah?',
  'Kanji 大 termasuk 79 kanji N5; 丈 dan 夫 diberi furigana. da-i-jo-u-bu (5 ketukan); じょう = “joo”. Jawaban: はい、大丈夫です (ya, tidak apa-apa). Nada naik di か saat bertanya.'),
 ('熱', 'ねつ', 'netsu', 'demam; panas badan', 'kata benda', '熱|ねつ|netsu が あります|arimasu 。', 'Aku punya {熱:demam}.',
  'Tambahan: ada di luar daftar inti N5 (熱 sudah muncul di kelas Cuaca dan Musim sebagai kata pembanding 熱い). Kanji 熱 di luar 79 kanji N5, diberi furigana. 熱が あります = demam; ne-tsu: つ = tsu.'),
 ('お腹', 'おなか', 'onaka', 'perut', 'kata benda', 'お腹|おなか|onaka が 痛い|いたい|itai です 。', '{お腹:Perutku} {痛い:sakit}.',
  'Tambahan: kata sehari-hari di luar daftar Tanos N5. Kanji 腹 di luar 79 kanji N5, diberi furigana (kata ini sering ditulis kana: おなか). o-na-ka (3 ketukan). Juga untuk lapar: お腹が すきました.'),
 ('咳', 'せき', 'seki', 'batuk', 'kata benda', '咳|せき|seki が 出ます|でます|demasu 。', '{咳:Batuk} keluar. (aku batuk)',
  'Tambahan: kata di luar daftar Tanos N5. Kanji 咳 di luar 79 kanji N5, diberi furigana. 咳が 出ます = batuk (secara harfiah “batuk keluar”). 出ます (でます, keluar) dipakai sebagai frasa di Listening 46.'),
]
VD = {v[0]: v for v in V}
# kata pembanding (tidak termasuk 18 kartu): dipakai pada baris bunyi dan pasangan mirip
VD['風'] = ('風', 'かぜ', 'kaze', 'angin', 'kata benda', '風|かぜ|kaze が 涼しい|すずしい|suzushii です 。', '{風:Angin} {涼しい:sejuk}.', '')
VD['朝'] = ('朝', 'あさ', 'asa', 'pagi', 'kata benda', '朝|あさ|asa は 涼しい|すずしい|suzushii です 。', '{朝:Pagi} {涼しい:sejuk}.', '')
VD['いす'] = ('いす', 'いす', 'isu', 'kursi', 'kata benda', '机|つくえ|tsukue の 下|した|shita に いす|isu が あります|arimasu 。', 'Di {下:bawah} {机:meja} ada {いす:kursi}.', '')
VD['雨'] = ('雨', 'あめ', 'ame', 'hujan', 'kata benda', '今日|きょう|kyou は 雨|あめ|ame です 。', '{今日:Hari ini} {雨:hujan}.', '')
VD['飴'] = ('飴', 'あめ', 'ame', 'permen', 'kata benda', '飴|あめ|ame を ください|kudasai 。', 'Tolong {飴:permen}.', '')
SHORT = {'病院': 'rumah sakit', '医者': 'dokter', '薬': 'obat', '風邪': 'flu', '頭': 'kepala', '体': 'badan', '歯': 'gigi', '手': 'tangan', '足': 'kaki', '目': 'mata', '痛い': 'sakit',
         '病気': 'penyakit', '元気': 'sehat', '休みます': 'istirahat', '大丈夫': 'baik-baik saja', '熱': 'demam', 'お腹': 'perut', '咳': 'batuk', '風': 'angin', '朝': 'pagi', 'いす': 'kursi', '雨': 'hujan', '飴': 'permen'}
CORE = [v[0] for v in V[:15]]
TAMBAHAN = ('熱', 'お腹', '咳')

# fitur bunyi (tabel beraudio): (judul, narasi (kana), contoh (surface), catatan)
FITUR = [
 ('Vokal panjang dalam kata (びょういん, びょうき, だいじょうぶ)', 'ながい おと を はっきり いいます。', ['病院', '病気', '大丈夫'],
  'びょう dibaca “byoo” dan じょう dibaca “joo” (o panjang, dua ketukan). Dengarkan: 病院 byo-o-i-n, 病気 byo-o-ki, 大丈夫 da-i-jo-o-bu. Pendek (びょ) dan panjang (びょう) bisa mengubah makna kata.'),
 ('Bunyi ん yang berdiri sendiri (病院, 元気)', 'ん は ひとつ の ながさ です。', ['病院', '元気'],
  'ん = satu ketukan penuh: 病院 byo-o-i-n (ん di akhir ditahan sebentar, mulut tertutup) dan 元気 ge-n-ki (ん sebelum k terdengar seperti “ng”). Jangan memendekkan ん seperti huruf biasa.'),
 ('Bunyi r (ら行 ra-gyou)', 'らりるれろ。', ['薬', '体'],
  'r Jepang = satu ketukan ringan lidah di belakang gigi atas, antara r dan d: ku-su-ri, ka-ra-da. Jangan digulung seperti r bahasa Indonesia.'),
 ('Vokal yang hampir tak terdengar (u pada ku-su-ri dan -ます)', 'こえ を ださない おと に ちゅうい。', ['薬', '休みます'],
  'Di antara konsonan tak bersuara, u hampir hilang: 薬 k(u)suri, 休みます yasumima(s). Bibir tidak membentuk vokalnya; yang terdengar hanya desisan konsonan.'),
 ('Jumlah ketukan (mora) sama panjang', 'みじかい ことば と ながい ことば を くらべます。', ['目', '足', '頭', '大丈夫'],
  'Tiap ketukan sama panjang: 目 = me (1), 足 = a-shi (2), 頭 = a-ta-ma (3), 大丈夫 = da-i-jo-u-bu (5). Kata panjang tidak boleh dipercepat; irama tetap rata.'),
 ('Nada naik pada pertanyaan (大丈夫ですか?)', 'おわり の おと を あげます。', ['大丈夫', '元気'],
  'Kalimat tanya berakhir dengan か yang dibaca naik: 大丈夫ですか↗? 元気ですか↗? Jawaban turun: はい、大丈夫です↘. Dengarkan perbedaan nada akhir pertanyaan dan jawaban.'),
]
FITUR_EX = {  # kalimat singkat setelah tiap contoh (kana untuk TTS)
 '病院': 'わたしは びょういんへ いきます。', '病気': 'ははは びょうきです。', '大丈夫': 'だいじょうぶ ですか。', '元気': 'げんき ですか。', '薬': 'あさ くすりを のみます。',
 '体': 'からだが おもい です。', '休みます': 'きょうは かいしゃを やすみます。', '目': 'めが おおきい です。', '足': 'あしが いたい です。', '頭': 'あたまが いたい です。',
 '医者': 'いしゃは やさしい です。', '風邪': 'わたしは かぜ です。', '歯': 'はは しろい です。', '手': 'てが つめたい です。', '痛い': 'きょうは からだが いたい です。',
 '熱': 'ねつが あります。', 'お腹': 'おなかが いたい です。', '咳': 'せきが でます。', '風': 'かぜが すずしい です。', '朝': 'あさは すずしい です。', 'いす': 'つくえの したに いすが あります。', '雨': 'きょうは あめ です。', '飴': 'あめを ください。',
}
# pasangan/kelompok mirip: (judul, [surface...], catatan)
PAIRS = [
 ('病院 vs 病気', ['病院', '病気'], 'びょういん (byo-o-i-n) dan びょうき (byo-o-ki): awal sama (byoo), akhir berbeda: いん (tempat) lawan き (sakit). Dengarkan jumlah ketukan: 4 lawan 3.'),
 ('目 vs 手', ['目', '手'], 'め (me) dan て (te): hanya konsonan awal yang berbeda. m (bibir tertutup, getar hidung) lawan t (ujung lidah menyentuh gigi). Keduanya 1 ketukan, vokal e pendek.'),
 ('足 vs 朝', ['足', '朝'], 'あし (a-shi) dan あさ (a-sa): beda di konsonan kedua: sh (し) lawan s (さ). Salah ucap bisa membuat “kaki” terdengar seperti “pagi”.'),
 ('風邪 vs 風', ['風邪', '風'], 'Dua kata sama persis dibaca かぜ (kaze): 風邪 = flu, 風 = angin. Dengarkan kalimat contoh untuk membedakan: 風邪です (aku flu) lawan 風が 涼しい (anginnya sejuk).'),
]
