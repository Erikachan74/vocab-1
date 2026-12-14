"""Data Vocab-25 Jepang N5 (Selasa 15 Des 2026): Hobi dan Waktu Luang. 15 kata inti + 3 kata tambahan.
V: (surface, kana, romaji, arti, kelas, kalimat contoh (DSL jalib), terjemahan {kunci:teks}, catatan)"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import jalib
from jalib8 import Sent8

jalib.PLAIN.update({'で': 'de', 'へ': 'e', 'から': 'kara', 'まで': 'made', 'だけ': 'dake', 'この': 'kono', 'あの': 'ano', 'も': 'mo', 'ね': 'ne'})
jalib.KANAONLY.update({'ください': 'kudasai', 'どこ': 'doko', 'ここ': 'koko', 'すみません': 'sumimasen', 'はい': 'hai', 'いいえ': 'iie', 'いい': 'ii', 'ゆか': 'yuka', 'けんた': 'kenta'})
jalib.LEX.update({'母': ('はは', 'haha'), '友だち': ('ともだち', 'tomodachi'), '日曜日': ('にちようび', 'nichiyoubi'), '土曜日': ('どようび', 'doyoubi')})

FIX = {'写真': 1, '音楽': 2, '映画': 3, '料理': 4, '歌': 5, '好き': 6, '上手': 7, '下手': 1, '公園': 2, '毎週': 3, '走ります': 4, '泳ぎます': 5, '弾きます': 6, '歌います': 7, '読みます': 1,
       'ギター': 2, '撮ります': 3, '楽しい': 4, '私': 5, '母': 6, '友だち': 7, '先週': 5, '飲みます': 3}


def S(dsl): return Sent8(dsl, fix=FIX)


def W(sf):
    """kata tunggal (kartu/opsi)"""
    v = VD[sf]
    return S('%s|%s|%s' % (sf, v[1], v[2]) if v[1] != sf else '%s|%s' % (sf, v[2]))


V = [
 ('写真', 'しゃしん', 'shashin', 'foto', 'kata benda', '私 は 写真|しゃしん|shashin が 好き|すき|suki です 。', '{私:Aku} suka {写真:foto}.', 'Kanji 写 dan 真 di luar 79 kanji N5, diberi furigana. しゃ = satu ketukan (sha). 写真を とります = memotret.'),
 ('音楽', 'おんがく', 'ongaku', 'musik', 'kata benda', '母 は 音楽|おんがく|ongaku が 好き|すき|suki です 。', '{母:Ibuku} suka {音楽:musik}.', 'Kanji 音 dan 楽 di luar 79 kanji N5, diberi furigana. ん sebelum が terdengar seperti “ng”: on-gaku.'),
 ('映画', 'えいが', 'eiga', 'film', 'kata benda', '日曜日 に 映画|えいが|eiga を 見ます|みます|mimasu 。', '{日曜日:Hari Minggu} aku menonton {映画:film}.', 'Kanji 映 dan 画 di luar 79 kanji N5, diberi furigana. えい dibaca “ee” (dua ketukan). Menonton film: 映画を 見ます.'),
 ('料理', 'りょうり', 'ryouri', 'masakan; memasak', 'kata benda', '母 は 料理|りょうり|ryouri が 上手|じょうず|jouzu です 。', '{母:Ibuku} pandai {料理:memasak}.', 'Kanji 料 dan 理 di luar 79 kanji N5, diberi furigana. りょう = ryo + o (3 ketukan: ryo-o-ri). 料理を 作ります = memasak.'),
 ('歌', 'うた', 'uta', 'lagu', 'kata benda', '私 は この 歌|うた|uta が 好き|すき|suki です 。', '{私:Aku} suka {歌:lagu} ini.', 'Kanji 歌 di luar 79 kanji N5, diberi furigana. 歌 (lagu, kata benda) berbeda dari 歌います (bernyanyi, kata kerja).'),
 ('好き', 'すき', 'suki', 'suka', 'kata sifat な', '友だち は 映画|えいが|eiga が 好き|すき|suki です 。', '{友だち:Temanku} {好き:suka} {映画:film}.', 'Kanji 好 di luar 79 kanji N5, diberi furigana. Pola: hal yang disukai + が + 好きです. Bukan を.'),
 ('上手', 'じょうず', 'jouzu', 'pandai; mahir', 'kata sifat な', 'ゆか さん は 歌|うた|uta が 上手|じょうず|jouzu です 。', '{ゆか:Yuka} {上手:pandai} menyanyi.', '手 di luar 79 kanji N5; 上 termasuk kanji N5. Pola: hal yang dikuasai + が + 上手です. じょう = jo + o (vokal panjang).'),
 ('下手', 'へた', 'heta', 'kurang pandai', 'kata sifat な', '私 は 料理|りょうり|ryouri が 下手|へた|heta です 。', '{私:Aku} {下手:kurang pandai} {料理:memasak}.', '下 termasuk kanji N5; 手 di luar. Bacaan 下手 (heta) tidak sama dengan 上手 (jouzu); hafalkan sebagai pasangan.'),
 ('公園', 'こうえん', 'kouen', 'taman', 'kata benda', '日曜日 に 公園|こうえん|kouen へ 行きます|いきます|ikimasu 。', 'Hari Minggu aku pergi ke {公園:taman}.', 'Kanji 公 dan 園 di luar 79 kanji N5, diberi furigana. こうえん = ko-o-e-n (4 ketukan).'),
 ('毎週', 'まいしゅう', 'maishuu', 'setiap minggu', 'kata keterangan', '毎週|まいしゅう|maishuu 日曜日 に 走ります|はしります|hashirimasu 。', '{毎週:Setiap minggu} pada hari Minggu aku {走ります:berlari}.', 'Kanji 毎 dan 週 di luar 79 kanji N5, diberi furigana. Tidak memakai に: 毎週 走ります. しゅう = shu + u.'),
 ('走ります', 'はしります', 'hashirimasu', 'berlari', 'kata kerja (bentuk ます)', '公園|こうえん|kouen で 走ります|はしります|hashirimasu 。', 'Aku {走ります:berlari} di taman.', 'Kanji 走 di luar 79 kanji N5, diberi furigana. Tempat kegiatan memakai で: 公園で 走ります.'),
 ('泳ぎます', 'およぎます', 'oyogimasu', 'berenang', 'kata kerja (bentuk ます)', 'プール|puuru で 泳ぎます|およぎます|oyogimasu 。', 'Aku {泳ぎます:berenang} di kolam renang.', 'Kanji 泳 di luar 79 kanji N5, diberi furigana. ぎ di tengah kata terdengar lembut dan agak sengau.'),
 ('弾きます', 'ひきます', 'hikimasu', 'memainkan (gitar, piano)', 'kata kerja (bentuk ます)', 'ギター|gitaa を 弾きます|ひきます|hikimasu 。', 'Aku {弾きます:memainkan} gitar.', 'Kanji 弾 di luar 79 kanji N5, diberi furigana (di halaman biasa sering ditulis kana: ひきます). Alat musik berdenting/bersenar + を.'),
 ('歌います', 'うたいます', 'utaimasu', 'bernyanyi', 'kata kerja (bentuk ます)', 'カラオケ|karaoke で 歌います|うたいます|utaimasu 。', 'Aku {歌います:bernyanyi} di karaoke.', 'Kanji 歌 di luar 79 kanji N5, diberi furigana. 歌を 歌います = menyanyikan lagu (kata kerja dari 歌).'),
 ('読みます', 'よみます', 'yomimasu', 'membaca', 'kata kerja (bentuk ます)', '本|ほん|hon を 読みます|よみます|yomimasu 。', 'Aku {読みます:membaca} buku.', 'Kanji 読 dan 本 termasuk 79 kanji N5. Membaca buku: 本を 読みます.'),
 ('ギター', 'ギター', 'gitaa', 'gitar', 'kata benda (katakana)', '私 は ギター|gitaa が 好き|すき|suki です 。', '{私:Aku} suka {ギター:gitar}.', 'Tambahan: ada di daftar Tanos N5 tetapi di luar 15 kata inti kelas ini. Katakana dari bahasa Inggris “guitar”; ー memanjangkan a: gi-ta-a.'),
 ('撮ります', 'とります', 'torimasu', 'memotret; mengambil (foto)', 'kata kerja (bentuk ます)', '公園|こうえん|kouen で 写真|しゃしん|shashin を 撮ります|とります|torimasu 。', 'Aku {撮ります:memotret} di taman.', 'Tambahan: 撮る ada di daftar Tanos N5 (biasanya ditulis kana とる), tetapi di luar 15 kata inti. Kanji 撮 di luar 79 kanji N5, diberi furigana. 写真を 撮ります = memotret.'),
 ('楽しい', 'たのしい', 'tanoshii', 'menyenangkan', 'kata sifat い', '音楽|おんがく|ongaku は 楽しい|たのしい|tanoshii です 。', '{音楽:Musik} itu {楽しい:menyenangkan}.', 'Tambahan: ada di daftar Tanos N5 tetapi di luar 15 kata inti kelas ini. Kanji 楽 di luar 79 kanji N5, diberi furigana. Kata sifat い: 楽しいです.'),
]
VD = {v[0]: v for v in V}
# kata pembanding (tidak termasuk 18 kartu): dipakai pada pasangan bunyi mirip
VD['先週'] = ('先週', 'せんしゅう', 'senshuu', 'minggu lalu', 'kata benda', '先週|せんしゅう|senshuu 映画|えいが|eiga を 見ました|みました|mimashita 。', '{先週:Minggu lalu}.', '')
VD['飲みます'] = ('飲みます', 'のみます', 'nomimasu', 'minum', 'kata kerja (bentuk ます)', 'コーヒー|koohii を 飲みます|のみます|nomimasu 。', '{飲みます:Minum}.', '')
SHORT = {'写真': 'foto', '音楽': 'musik', '映画': 'film', '料理': 'masakan; memasak', '歌': 'lagu', '好き': 'suka', '上手': 'pandai', '下手': 'kurang pandai', '公園': 'taman', '毎週': 'setiap minggu',
         '走ります': 'berlari', '泳ぎます': 'berenang', '弾きます': 'memainkan (gitar, piano)', '歌います': 'bernyanyi', '読みます': 'membaca', 'ギター': 'gitar', '撮ります': 'memotret', '楽しい': 'menyenangkan',
         '先週': 'minggu lalu', '飲みます': 'minum'}
CORE = [v[0] for v in V[:15]]
TAMBAHAN = ('ギター', '撮ります', '楽しい')

# fitur bunyi (tabel beraudio): (judul, narasi (kana), contoh (surface), catatan)
FITUR = [
 ('Vokal panjang (おう ou, うう uu, えい ei)', 'ながいぼいん。ふたつぶん のばします。', ['料理', '公園', '毎週'], 'Vokal panjang = dua ketukan penuh: ryo-o-ri, ko-o-e-n, mai-shu-u. Jangan dipendekkan: 料理 (ryoori) bukan ryori.'),
 ('Bunyi kecil ゃ ゅ ょ (しゃ sha, りょ ryo, しゅ shu, じょ jo)', 'ちいさい や ゆ よ。', ['写真', '料理', '毎週', '上手'], 'しゃ, りょ, しゅ, じょ = satu ketukan tiap bunyi. Jangan dipecah: sha-shin, bukan shi-ya-shin; jo-o-zu, bukan ji-yo-zu.'),
 ('Bunyi ん', 'ん は ひとつぶん の おと です。', ['音楽', '写真', '公園'], 'ん adalah ketukan sendiri. Sebelum k/g terdengar seperti “ng” (on-gaku); di akhir kata seperti “n” (sha-shin, kou-en).'),
 ('G di tengah kata (が ga, ぎ gi)', 'が ぎ ぐ げ ご。', ['映画', '音楽', 'ギター'], 'Pada penutur Tokyo, g di tengah kata (映画 e-i-ga) sering lebih lembut dan agak sengau. Tidak wajib; g yang keras tetap dapat dimengerti. Di awal kata (ギター) g tetap keras.'),
 ('Bunyi r (ら行 ra-gyou)', 'らりるれろ。', ['料理', '走ります', '読みます'], 'r Jepang dibuat dengan satu ketukan ringan lidah di belakang gigi atas, antara r dan d. Jangan digulung seperti r bahasa Indonesia atau Spanyol.'),
 ('Pitch accent (tinggi-rendah)', 'たかい ひくい を まねして ください。', ['音楽', '料理', '歌'], 'Pola umum (standar Tokyo; kamus aksen bisa sedikit berbeda): 音楽 = rendah di awal lalu naik dan tetap tinggi (o↗ngaku); 料理 = tinggi di awal lalu turun (ryo↘ori); 歌 = rendah lalu tinggi, turun sesudahnya (u↗ta↘).'),
]
FITUR_EX = {  # kalimat singkat setelah tiap contoh (kana untuk TTS)
 '料理': 'りょうりが すきです。', '公園': 'こうえんで はしります。', '毎週': 'まいしゅう にちようびに およぎます。', '写真': 'しゃしんが すきです。', '上手': 'うたが じょうずです。',
 '音楽': 'おんがくが すきです。', '映画': 'えいがを みます。', 'ギター': 'ギターを ひきます。', '走ります': 'こうえんで はしります。', '読みます': 'ほんを よみます。', '歌': 'この うたが すきです。'}
# pasangan/kelompok mirip: (judul, [surface...], catatan)
PAIRS = [
 ('上手 vs 下手', ['上手', '下手'], 'Dua kata berlawanan yang bacaannya tidak teratur: 上手 = jou-zu (pandai), 下手 = he-ta (kurang pandai). Hafalkan sebagai pasangan.'),
 ('歌 vs 歌います', ['歌', '歌います'], 'Kata benda dan kata kerja dari kanji yang sama: u-ta (lagu) dan u-ta-i-ma-su (bernyanyi). Kata kerjanya lebih panjang: 歌を 歌います.'),
 ('毎週 vs 先週', ['毎週', '先週'], 'Akhiran sama (しゅう) tetapi awal berbeda: mai-shuu (setiap minggu) dan sen-shuu (minggu lalu). Dengarkan huruf pertama.'),
 ('読みます vs 飲みます', ['読みます', '飲みます'], 'Berakhiran sama (みます), awal yo- dan no-: yo-mi-ma-su (membaca) dan no-mi-ma-su (minum).'),
]
