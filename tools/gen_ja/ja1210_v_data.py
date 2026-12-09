"""Data Vocab-19 Jepang N5 (Kamis 10 Des 2026): Naik Kereta dan Bertanya Arah. 15 kata inti + 3 kata tambahan.
V: (surface, kana, romaji, arti, kelas, kalimat contoh (DSL jalib), terjemahan {kunci:teks}, catatan)"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import jalib
from jalib8 import Sent8

jalib.PLAIN.update({'で': 'de', 'へ': 'e', 'から': 'kara', 'まで': 'made'})
jalib.KANAONLY.update({'ください': 'kudasai', 'どこ': 'doko', 'あそこ': 'asoko', 'まっすぐ': 'massugu', 'あります': 'arimasu', 'ここ': 'koko', 'トイレ': 'toire', 'すみません': 'sumimasen'})

FIX = {'電車': 1, '駅': 2, 'バス': 3, '切符': 4, '右': 5, '左': 6, 'まっすぐ': 7, '道': 1, '近い': 2, '遠い': 3, '隣': 4, '角': 5, '交番': 6, '乗ります': 7, '降ります': 1,
       '郵便局': 2, '曲がります': 3, '銀行': 4, '電話': 5, '私': 6, 'ください': 7}


def S(dsl): return Sent8(dsl, fix=FIX)


def W(sf):
    """kata tunggal (kartu/opsi)"""
    v = VD[sf]
    return S('%s|%s|%s' % (sf, v[1], v[2]) if v[1] != sf else '%s|%s' % (sf, v[2]))


V = [
 ('電車', 'でんしゃ', 'densha', 'kereta (listrik)', 'kata benda', '私 は 電車|でんしゃ|densha で 行きます|いきます|ikimasu 。', '{私:Aku} pergi naik {電車:kereta}.', 'Kanji 電 dan 車 termasuk 79 kanji N5. しゃ = satu ketukan (sha), bukan shi-ya.'),
 ('駅', 'えき', 'eki', 'stasiun', 'kata benda', '駅|えき|eki は どこ|doko ですか|desuka 。', '{駅:Stasiun} di mana?', 'Kanji 駅 di luar 79 kanji N5, jadi diberi furigana. Kereta dan bus sama-sama berhenti di 駅 (stasiun) atau バス停 (halte).'),
 ('バス', 'バス', 'basu', 'bus', 'kata benda', '私 は バス|basu に 乗ります|のります|norimasu 。', '{私:Aku} {乗ります:naik} {バス:bus}.', 'Katakana dari bahasa Inggris “bus”. Ditulis basu; su di akhir hampir tanpa vokal.'),
 ('切符', 'きっぷ', 'kippu', 'tiket (kereta, bus)', 'kata benda', '切符|きっぷ|kippu を ください|kudasai 。', '{ください:Tolong beri saya} {切符:tiket}.', 'Kanji 切 dan 符 di luar 79 kanji N5, diberi furigana. っ = jeda singkat sebelum p (kip-pu).'),
 ('右', 'みぎ', 'migi', 'kanan', 'kata benda', '交番|こうばん|kouban は 右|みぎ|migi です 。', '{交番:Pos polisi} ada di sebelah {右:kanan}.', 'Kanji 右 termasuk 79 kanji N5. Lawannya 左 (hidari).'),
 ('左', 'ひだり', 'hidari', 'kiri', 'kata benda', '駅|えき|eki は 左|ひだり|hidari です 。', '{駅:Stasiun} ada di sebelah {左:kiri}.', 'Kanji 左 termasuk 79 kanji N5. Ingat: 右 punya kotak (口) di bawah, 左 punya 工.'),
 ('まっすぐ', 'まっすぐ', 'massugu', 'lurus', 'kata keterangan', 'まっすぐ|massugu 行きます|いきます|ikimasu 。', 'Jalan {まっすぐ:lurus}.', 'Ditulis kana. っ di tengah: ketukan kosong sebelum s (mas-sugu), bukan ma-su-gu.'),
 ('道', 'みち', 'michi', 'jalan; rute', 'kata benda', '道|みち|michi を 聞きます|ききます|kikimasu 。', '{聞きます:Bertanya} {道:jalan}.', 'Kanji 道 di luar 79 kanji N5, diberi furigana. 道を聞く = menanyakan jalan.'),
 ('近い', 'ちかい', 'chikai', 'dekat', 'kata sifat い', '駅|えき|eki は 近い|ちかい|chikai です 。', '{駅:Stasiun} {近い:dekat}.', 'Kanji 近 di luar 79 kanji N5, diberi furigana. Kata sifat い: 近いです (dekat).'),
 ('遠い', 'とおい', 'tooi', 'jauh', 'kata sifat い', '家|いえ|ie は 遠い|とおい|tooi です 。', '{家:Rumah} {遠い:jauh}.', 'Kanji 遠 di luar 79 kanji N5, diberi furigana. おお dibaca vokal panjang: too-i (3 ketukan).'),
 ('隣', 'となり', 'tonari', 'sebelah; samping', 'kata benda', '駅|えき|eki の 隣|となり|tonari に 銀行|ぎんこう|ginkou が あります|arimasu 。', 'Di {隣:sebelah} {駅:stasiun} ada {銀行:bank}.', 'Kanji 隣 di luar 79 kanji N5, diberi furigana. Pola: A の 隣 = di sebelah A.'),
 ('角', 'かど', 'kado', 'sudut; tikungan', 'kata benda', '角|かど|kado を 右|みぎ|migi に 曲がります|まがります|magarimasu 。', '{曲がります:Belok} {右:kanan} di {角:sudut}.', 'Kanji 角 di luar 79 kanji N5, diberi furigana. 角を曲がる = belok di sudut jalan.'),
 ('交番', 'こうばん', 'kouban', 'pos polisi', 'kata benda', '交番|こうばん|kouban で 道|みち|michi を 聞きます|ききます|kikimasu 。', 'Bertanya {道:jalan} di {交番:pos polisi}.', 'Kanji 交 dan 番 di luar 79 kanji N5, diberi furigana. おう dibaca vokal panjang: koo-ban.'),
 ('乗ります', 'のります', 'norimasu', 'naik (kendaraan)', 'kata kerja (bentuk ます)', '電車|でんしゃ|densha に 乗ります|のります|norimasu 。', '{乗ります:Naik} {電車:kereta}.', 'Kanji 乗 di luar 79 kanji N5, diberi furigana. Kendaraan memakai に: 電車に乗ります.'),
 ('降ります', 'おります', 'orimasu', 'turun (dari kendaraan)', 'kata kerja (bentuk ます)', '駅|えき|eki で 電車|でんしゃ|densha を 降ります|おります|orimasu 。', '{降ります:Turun} dari {電車:kereta} di {駅:stasiun}.', 'Kanji 降 di luar 79 kanji N5, diberi furigana. Kendaraan yang ditinggalkan memakai を: 電車を降ります.'),
 ('郵便局', 'ゆうびんきょく', 'yuubinkyoku', 'kantor pos', 'kata benda', '郵便局|ゆうびんきょく|yuubinkyoku は 銀行|ぎんこう|ginkou の 隣|となり|tonari です 。', '{郵便局:Kantor pos} ada di {隣:sebelah} {銀行:bank}.', 'Tambahan: ada di daftar Tanos N5 tetapi di luar 15 kata inti kelas ini. Kanji 郵 便 局 di luar 79 kanji N5, diberi furigana. Pos adalah tempat mengirim surat.'),
 ('曲がります', 'まがります', 'magarimasu', 'belok; membelok', 'kata kerja (bentuk ます)', '左|ひだり|hidari に 曲がります|まがります|magarimasu 。', '{曲がります:Belok} ke {左:kiri}.', 'Tambahan: 曲がる tidak ada di daftar Tanos N5, tetapi sangat dipakai untuk petunjuk jalan. Kanji 曲 diberi furigana. Arah memakai に, sudut yang dilewati memakai を.'),
 ('銀行', 'ぎんこう', 'ginkou', 'bank', 'kata benda', '銀行|ぎんこう|ginkou は あそこ|asoko です 。', '{銀行:Bank} ada di sana.', 'Tambahan: ada di daftar Tanos N5 tetapi di luar 15 kata inti kelas ini. Kanji 銀 diberi furigana; 行 termasuk kanji N5. ぎ di tengah kata terdengar lebih lembut (mendekati ng).'),
]
VD = {v[0]: v for v in V}
# kata pembanding (tidak termasuk 18 kartu): dipakai pada pasangan bunyi mirip
VD['電話'] = ('電話', 'でんわ', 'denwa', 'telepon', 'kata benda', '電話|でんわ|denwa を します|shimasu 。', '{電話:Telepon}.', '')
SHORT = {'電車': 'kereta', '駅': 'stasiun', 'バス': 'bus', '切符': 'tiket', '右': 'kanan', '左': 'kiri', 'まっすぐ': 'lurus', '道': 'jalan', '近い': 'dekat', '遠い': 'jauh', '隣': 'sebelah',
         '角': 'sudut; tikungan', '交番': 'pos polisi', '乗ります': 'naik', '降ります': 'turun', '郵便局': 'kantor pos', '曲がります': 'belok', '銀行': 'bank', '電話': 'telepon'}
CORE = [v[0] for v in V[:15]]
TAMBAHAN = ('郵便局', '曲がります', '銀行')

# fitur bunyi (tabel beraudio): (judul, narasi (kana), contoh (surface), catatan)
FITUR = [
 ('Vokal panjang (おお, おう, ゆう)', 'ながいぼいん。ふたつぶん のばします。', ['遠い', '交番', '郵便局'], 'Vokal panjang = dua ketukan penuh: to-o-i, ko-o-ba-n, yu-u-bi-n-kyo-ku. Jangan dipendekkan: 交番 (koo-ban) bukan ko-ban.'),
 ('っ kecil (jeda sebelum konsonan)', 'ちいさい っ は ひとつぶん の やすみ です。', ['まっすぐ', '切符'], 'っ = satu ketukan hening sebelum konsonan berikutnya: mas-sugu, kip-pu. Bandingkan: きふ (kifu) tanpa jeda.'),
 ('Bunyi ん', 'ん は ひとつぶん の おと です。', ['電車', '交番', '銀行'], 'ん adalah ketukan sendiri. Sebelum b/p/m terdengar seperti “m” (kouban dibaca koo-mban); sebelum k/g seperti “ng” (ginkou).'),
 ('Bunyi kecil ゃ ゅ ょ (しゃ, きょ)', 'ちいさい や ゆ よ。', ['電車', '郵便局'], 'しゃ = sha (satu ketukan), きょ = kyo (satu ketukan). Jangan dipecah: den-sha, bukan den-shi-ya; yuu-bin-kyo-ku.'),
 ('G di tengah kata (ぎ, が)', 'が ぎ ぐ げ ご。', ['右', '銀行', '曲がります'], 'Pada penutur Tokyo, g di tengah kata sering lebih lembut dan agak sengau (mi-ngi). Tidak wajib, tetapi bunyi g yang keras tetap dapat dimengerti.'),
 ('Pitch accent (tinggi-rendah)', 'たかい ひくい を まねして ください。', ['バス', '電車', '近い'], 'Pola umum (standar Tokyo; kamus aksen bisa sedikit berbeda): バス = ba tinggi lalu turun (ba↘su); 電車 = rendah di awal lalu naik dan tetap tinggi (de↗nsha); 近い = rendah, naik, lalu turun di akhir (chi-ka↘i).'),
]
FITUR_EX = {  # kalimat singkat setelah tiap contoh (kana/kanji untuk TTS)
 '遠い': 'いえは とおいです。', '交番': 'こうばんで みちを ききます。', '郵便局': 'ゆうびんきょくは ぎんこうの となりです。',
 'まっすぐ': 'まっすぐ いきます。', '切符': 'きっぷを ください。', '電車': 'でんしゃに のります。', '銀行': 'ぎんこうは あそこです。',
 '右': 'こうばんは みぎです。', '曲がります': 'ひだりに まがります。', 'バス': 'バスに のります。', '近い': 'えきは ちかいです。'}
# pasangan/kelompok mirip: (judul, [surface...], catatan)
PAIRS = [
 ('右 vs 左', ['右', '左'], 'Sering tertukar maknanya: mi-gi (kanan) dan hi-da-ri (kiri). Hafalkan dengan satu kalimat: こうばんは みぎ, えきは ひだり.'),
 ('近い vs 遠い', ['近い', '遠い'], 'Dekat dan jauh: chi-ka-i (3 ketukan) dan to-o-i (3 ketukan, o panjang). Bunyi akhir sama (い), awal berbeda.'),
 ('乗ります vs 降ります', ['乗ります', '降ります'], 'Berakhiran sama (ります) tetapi awal no- dan o-: naik (no-ri-ma-su) dan turun (o-ri-ma-su).'),
 ('電車 vs 電話', ['電車', '電話'], 'Dua kata dengan awal でん yang sama: den-sha (kereta) dan den-wa (telepon). Bedakan akhirnya.'),
]
