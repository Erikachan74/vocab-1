"""Data Vocab-49 Jepang N5 (Kamis 31 Des 2026): Akhir Tahun dan Tahun Baru di Jepang. 15 kata inti + 3 kata tambahan.
V: (surface, kana, romaji, arti, kelas, kalimat contoh (DSL jalib), terjemahan {kunci:teks}, catatan)"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import jalib
from jalib8 import Sent8

jalib.PLAIN.update({'で': 'de', 'へ': 'e', 'から': 'kara', 'まで': 'made', 'だけ': 'dake', 'この': 'kono', 'あの': 'ano', 'も': 'mo', 'ね': 'ne', 'ありません': 'arimasen', 'に': 'ni', 'が': 'ga', 'と': 'to', 'です': 'desu', 'か': 'ka'})
jalib.KANAONLY.update({'ください': 'kudasai', 'どこ': 'doko', 'ここ': 'koko', 'すみません': 'sumimasen', 'はい': 'hai', 'いいえ': 'iie', 'いい': 'ii', 'とても': 'totemo', 'どう': 'dou', 'やさしい': 'yasashii', 'ちょっと': 'chotto',
                       'みんな': 'minna', 'たくさん': 'takusan', 'います': 'imasu', 'あります': 'arimasu', 'おじいさん': 'ojiisan', 'おばあさん': 'obaasan', 'ポスト': 'posuto', 'おせち': 'osechi', 'おもち': 'omochi', 'もらいます': 'moraimasu',
                       'よろしく': 'yoroshiku', 'おねがいします': 'onegaishimasu', 'あけまして': 'akemashite', 'おめでとう': 'omedetou', 'ございます': 'gozaimasu', 'あけおめ': 'akeome', 'もらった': 'moratta', 'いきます': 'ikimasu'})
jalib.LEX.update({'母': ('はは', 'haha'), '友だち': ('ともだち', 'tomodachi'), '日曜日': ('にちようび', 'nichiyoubi'), '土曜日': ('どようび', 'doyoubi')})

FIX = {'お正月': 1, '大みそか': 2, '今年': 3, '来年': 4, '去年': 5, '新しい': 6, '休み': 7, '家族': 1, '神社': 2, '初詣': 3, '年賀状': 4, 'お年玉': 5, '書きます': 6, '出します': 7, 'もらいます': 1,
       'おせち': 2, '年越しそば': 3, 'おもち': 4, '安い': 2, '出ます': 5, '聞きます': 3, '私': 5, '母': 3, '友だち': 6, '日本': 6, '年': 7}


def S(dsl): return Sent8(dsl, fix=FIX)


def W(sf):
    """kata tunggal (kartu/opsi)"""
    v = VD[sf]
    return S('%s|%s|%s' % (sf, v[1], v[2]) if v[1] != sf else '%s|%s' % (sf, v[2]))


V = [
 ('お正月', 'おしょうがつ', 'oshougatsu', 'tahun baru; hari-hari awal Januari', 'kata benda', 'お正月|おしょうがつ|oshougatsu は 休み|やすみ|yasumi です 。', '{お正月:Tahun baru} itu {休み:libur}.',
  'Tambahan (di luar daftar Tanos N5): kata tema. Kanji 正 di luar 79 kanji N5, diberi furigana; 月 termasuk N5. しょう dibaca “shoo” (o panjang): お-しょ-う-が-つ = 5 ketukan. お正月 dipakai untuk 1-3 Januari (dan masa libur tahun baru); 正月 tanpa お juga benar.'),
 ('大みそか', 'おおみそか', 'oomisoka', 'malam tahun baru (31 Desember)', 'kata benda', '大みそか|おおみそか|oomisoka は 十二月|じゅうにがつ|juunigatsu 三十一日|さんじゅういちにち|sanjuuichinichi です 。', '{大みそか:Malam tahun baru} adalah tanggal 31 Desember.',
  'Tambahan: kata tema. 大 termasuk 79 kanji N5; みそか biasanya ditulis kana. おお = “oo” (o panjang, 2 ketukan): おお-み-そ-か = 5 ketukan. Hari terakhir tahun; bukan hari libur resmi, tetapi orang Jepang membersihkan rumah dan makan soba.'),
 ('今年', 'ことし', 'kotoshi', 'tahun ini', 'kata benda (waktu)', '今年|ことし|kotoshi も よろしく|yoroshiku おねがいします|onegaishimasu 。', '{今年:Tahun ini} pun mohon bantuannya.',
  'Kanji 今 dan 年 termasuk 79 kanji N5, tetapi 今年 dibaca tidak teratur: ことし (bukan こんねん). Tidak memakai に: 今年 は ... Ucapan awal tahun: 今年も よろしくおねがいします.'),
 ('来年', 'らいねん', 'rainen', 'tahun depan', 'kata benda (waktu)', '来年|らいねん|rainen は 日本|にほん|nihon へ 行きます|いきます|ikimasu 。', '{来年:Tahun depan} aku pergi ke Jepang.',
  'Kanji 来 dan 年 termasuk 79 kanji N5. ら = satu ketukan ringan lidah (bukan r digulung); らいねん = ra-i-ne-n (4 ketukan). Tidak memakai に: 来年 は ... (bukan 来年に).'),
 ('去年', 'きょねん', 'kyonen', 'tahun lalu', 'kata benda (waktu)', '去年|きょねん|kyonen は 家|いえ|ie で 休みました|やすみました|yasumimashita 。', '{去年:Tahun lalu} aku istirahat di rumah.',
  'Kanji 去 di luar 79 kanji N5, diberi furigana; 年 termasuk N5. きょ = satu ketukan (kyo), jadi きょねん = kyo-ne-n (3 ketukan). Urutan: 去年 (lalu) → 今年 (ini) → 来年 (depan).'),
 ('新しい', 'あたらしい', 'atarashii', 'baru', 'kata sifat い', '新しい|あたらしい|atarashii 年|とし|toshi が 来ます|きます|kimasu 。', '{新しい:Tahun yang baru} datang. (tahun baru tiba)',
  'Kanji 新 di luar 79 kanji N5, diberi furigana. a-ta-ra-shi-i (5 ketukan; しい = shii, i panjang). Kata sifat い: 新しい 本 = buku baru; negatif 新しく ありません. 新しい 年 = tahun yang baru.'),
 ('休み', 'やすみ', 'yasumi', 'libur; istirahat', 'kata benda', '明日|あした|ashita から 休み|やすみ|yasumi です 。', 'Mulai {明日:besok} {休み:libur}.',
  'Kanji 休 termasuk 79 kanji N5. や-す-み (3 ketukan). 休み = libur/waktu istirahat (kata benda); 休みます = berlibur; istirahat (kata kerja). 冬休み = libur musim dingin.'),
 ('家族', 'かぞく', 'kazoku', 'keluarga', 'kata benda', '家族|かぞく|kazoku と 神社|じんじゃ|jinja へ 行きます|いきます|ikimasu 。', 'Aku pergi ke kuil bersama {家族:keluarga}.',
  'Kanji 家 dan 族 di luar 79 kanji N5, diberi furigana. か-ぞ-く (3 ketukan), z pada ぞ bersuara. 家族 = keluarga sendiri (dan anggotanya); jangan tertukar dengan 家 (いえ, rumah).'),
 ('神社', 'じんじゃ', 'jinja', 'kuil Shinto', 'kata benda', '神社|じんじゃ|jinja に 人|ひと|hito が たくさん います|imasu 。', 'Di {神社:kuil} ada banyak orang.',
  'Tambahan (N4): kata tema. Kanji 神 di luar 79 kanji N5, diberi furigana; 社 termasuk kanji kata 会社 yang sudah dikenal. じ-ん-じゃ (3 ketukan, ん satu ketukan sendiri). 神社 = kuil Shinto; kuil Buddha = お寺 (おてら).'),
 ('初詣', 'はつもうで', 'hatsumoude', 'hatsumoude: kunjungan pertama ke kuil di tahun baru', 'kata benda', '一月|いちがつ|ichigatsu 一日|ついたち|tsuitachi に 初詣|はつもうで|hatsumoude に 行きます|いきます|ikimasu 。', 'Pada 1 Januari aku pergi {初詣:hatsumoude}.',
  'Tambahan: kata tema. Kanji 初 dan 詣 di luar 79 kanji N5, diberi furigana (詣 jarang dipakai selain kata ini; boleh ditulis kana). は-つ-も-う-で (5 ketukan); もう = “moo” (o panjang). Pola: 初詣 に 行きます (pergi untuk hatsumoude).'),
 ('年賀状', 'ねんがじょう', 'nengajou', 'kartu ucapan tahun baru', 'kata benda', '年賀状|ねんがじょう|nengajou を 書きます|かきます|kakimasu 。', 'Aku menulis {年賀状:kartu tahun baru}.',
  'Tambahan: kata tema. Kanji 賀 dan 状 di luar 79 kanji N5, diberi furigana; 年 termasuk N5. ね-ん-が-じょ-う = 5 ketukan; じょう = “joo”. Kartu dikirim ke kotak pos akhir Desember agar tiba pada 1 Januari.'),
 ('お年玉', 'おとしだま', 'otoshidama', 'otoshidama: uang tahun baru untuk anak-anak', 'kata benda', '私|わたし|watashi は おじいさん から お年玉|おとしだま|otoshidama を もらいます|moraimasu 。', 'Aku menerima {お年玉:otoshidama} dari kakek.',
  'Tambahan: kata tema. Kanji 玉 di luar 79 kanji N5, diberi furigana; 年 termasuk N5. お-と-し-だ-ま (5 ketukan), だ bersuara (d). Biasanya uang dalam amplop kecil yang diberikan kerabat kepada anak-anak.'),
 ('書きます', 'かきます', 'kakimasu', 'menulis', 'kata kerja ます', '私|わたし|watashi は 手紙|てがみ|tegami を 書きます|かきます|kakimasu 。', '{私:Aku} {書きます:menulis} surat.',
  'Kanji 書 termasuk 79 kanji N5; ます ditulis kana (okurigana). Bentuk te: 書いて (かいて); kata kerja berakhiran く → いて. Tanda baca 、 dan 。 tidak diucapkan. Tulisan: 年賀状を 書きます.'),
 ('出します', 'だします', 'dashimasu', 'mengirim (surat); mengeluarkan; menghidangkan', 'kata kerja ます', 'あした|ashita ポスト|posuto に 年賀状|ねんがじょう|nengajou を 出します|だします|dashimasu 。', 'Besok aku {出します:mengirim} kartu tahun baru ke kotak pos.',
  'Kanji 出 termasuk 79 kanji N5. だします = kata kerja transitif (aku mengeluarkan/mengirim sesuatu); 出ます (でます) = intransitif (sesuatu keluar). 手紙を 出します = mengirim surat; juga menghidangkan makanan (おせちを 出します).'),
 ('もらいます', 'もらいます', 'moraimasu', 'menerima; mendapat', 'kata kerja ます', '友だち|ともだち|tomodachi から 年賀状|ねんがじょう|nengajou を もらいます|moraimasu 。', 'Aku menerima kartu tahun baru dari {友だち:teman}.',
  'Tambahan (N4): kata kerja tema. Ditulis kana. も-ら-い-ま-す (5 ketukan); ら = satu ketukan ringan lidah. Pola: pemberi + から + benda + を + もらいます. Lawannya あげます (memberi).'),
 ('おせち', 'おせち', 'osechi', 'osechi: masakan tahun baru dalam kotak bertingkat', 'kata benda', '母|はは|haha は おせち|osechi を 作ります|つくります|tsukurimasu 。', '{母:Ibu} membuat {おせち:osechi}.',
  'Tambahan: kata tema, ditulis kana. お-せ-ち (3 ketukan); ち = chi. Dimakan pada 1-3 Januari; tiap lauk memiliki harapan (panjang umur, kemakmuran).'),
 ('年越しそば', 'としこしそば', 'toshikoshisoba', 'soba tahun baru (dimakan malam 31 Desember)', 'kata benda', '大みそか|おおみそか|oomisoka に 年越しそば|としこしそば|toshikoshisoba を 食べます|たべます|tabemasu 。', 'Pada {大みそか:malam tahun baru} aku makan {年越しそば:soba tahun baru}.',
  'Tambahan: kata tema. Kanji 越 di luar 79 kanji N5, diberi furigana; 年 termasuk N5. と-し-こ-し-そ-ば (6 ketukan). Mi soba yang panjang melambangkan harapan umur panjang.'),
 ('おもち', 'おもち', 'omochi', 'mochi: kue ketan', 'kata benda', 'お正月|おしょうがつ|oshougatsu に おもち|omochi を 食べます|たべます|tabemasu 。', 'Pada {お正月:tahun baru} aku makan {おもち:mochi}.',
  'Tambahan: kata tema, ditulis kana (kanji 餅 tidak umum untuk pemula). お-も-ち (3 ketukan). Mochi lazim dimakan pada tahun baru, mis. dalam sup zouni.'),
]
VD = {v[0]: v for v in V}
# kata pembanding / tambahan (tidak termasuk 18 kartu): dipakai pada baris bunyi dan pasangan mirip
VD['安い'] = ('安い', 'やすい', 'yasui', 'murah', 'kata sifat い', '安い|やすい|yasui です 。', '{安い:Murah}.', '')
VD['出ます'] = ('出ます', 'でます', 'demasu', 'keluar', 'kata kerja ます', '雪|ゆき|yuki が 出ます|でます|demasu 。', 'Salju keluar. (kata kerja intransitif)', '')
VD['聞きます'] = ('聞きます', 'ききます', 'kikimasu', 'mendengar; bertanya', 'kata kerja ます', '歌|うた|uta を 聞きます|ききます|kikimasu 。', 'Aku {聞きます:mendengarkan} lagu.', '')
VD['あけましておめでとう'] = ('あけましておめでとう', 'あけましておめでとう', 'akemashite_omedetou', 'selamat tahun baru', 'ungkapan', 'あけまして|akemashite おめでとう|omedetou ございます|gozaimasu 。', 'Selamat tahun baru.', '')
VD['よろしく'] = ('よろしく', 'よろしく', 'yoroshiku', 'mohon bantuannya', 'ungkapan', '今年|ことし|kotoshi も よろしく|yoroshiku 。', '{今年:Tahun ini} pun mohon bantuannya.', '')
SHORT = {'お正月': 'tahun baru', '大みそか': 'malam tahun baru', '今年': 'tahun ini', '来年': 'tahun depan', '去年': 'tahun lalu', '新しい': 'baru', '休み': 'libur', '家族': 'keluarga', '神社': 'kuil Shinto',
         '初詣': 'hatsumoude (kunjungan pertama ke kuil)', '年賀状': 'kartu tahun baru', 'お年玉': 'otoshidama', '書きます': 'menulis', '出します': 'mengirim; mengeluarkan', 'もらいます': 'menerima',
         'おせち': 'osechi', '年越しそば': 'soba tahun baru', 'おもち': 'mochi', '安い': 'murah', '出ます': 'keluar', '聞きます': 'mendengar', 'あけましておめでとう': 'selamat tahun baru', 'よろしく': 'mohon bantuannya'}
CORE = [v[0] for v in V[:15]]
TAMBAHAN = ('お正月', '大みそか', '神社', '初詣', '年賀状', 'お年玉', 'もらいます', 'おせち', '年越しそば', 'おもち')

# fitur bunyi (tabel beraudio): (judul, narasi (kana), contoh (surface), catatan)
FITUR = [
 ('Vokal panjang dalam kata (おしょうがつ, おおみそか, ねんがじょう)', 'ながい おと を はっきり いいます。', ['お正月', '大みそか', '年賀状'],
  'しょう dibaca “shoo”, おお dibaca “oo”, じょう dibaca “joo” (vokal panjang, dua ketukan). Dengarkan: お正月 o-sho-o-ga-tsu, 大みそか oo-mi-so-ka, 年賀状 ne-n-ga-jo-o. Pendek dan panjang bisa mengubah arti.'),
 ('Bunyi ん yang berdiri sendiri (ねんがじょう, じんじゃ)', 'ん は ひとつ の ながさ です。', ['年賀状', '神社'],
  'ん = satu ketukan penuh: 年賀状 ne-n-ga-jo-o dan 神社 ji-n-ja. ん sebelum g/j terdengar seperti “ng” atau “n” bergantung bunyi sesudahnya; jangan memendekkannya.'),
 ('Bunyi tsu (つ), chi (ち), dan shi (し)', 'つ と ち と し の おと を くらべます。', ['初詣', 'おせち', 'お年玉'],
  'つ = tsu (ujung lidah menempel gigi lalu desis), ち = chi (seperti “ci” bahasa Indonesia), し = shi (desis lembut). Dengarkan: 初詣 ha-tsu-mo-u-de, おせち o-se-chi, お年玉 o-to-shi-da-ma.'),
 ('Bunyi r (ら行 ra-gyou)', 'らりるれろ。', ['来年', 'もらいます'],
  'r Jepang = satu ketukan ringan lidah di belakang gigi atas, antara r dan d: ra-i-nen, mo-ra-i-ma-su. Jangan digulung seperti r bahasa Indonesia.'),
 ('Jumlah ketukan (mora) sama panjang', 'みじかい ことば と ながい ことば を くらべます。', ['去年', '今年', 'お年玉', '年越しそば'],
  'Tiap ketukan sama panjang: 去年 = kyo-ne-n (3), 今年 = ko-to-shi (3), お年玉 = o-to-shi-da-ma (5), 年越しそば = to-shi-ko-shi-so-ba (6). Kata panjang tidak boleh dipercepat; irama tetap rata.'),
 ('Salam tahun baru dan nada akhir', 'あいさつ の おんせい を まねして ください。', ['あけましておめでとう', 'よろしく'],
  'あけましておめでとうございます = ake-mashi-te ome-de-to-u go-zai-ma-su; 今年もよろしくおねがいします. Kalimat salam biasanya turun halus di akhir (bukan naik seperti pertanyaan), dan ご-ざ-い-ま-す dibaca jelas.'),
]
FITUR_EX = {  # kalimat singkat setelah tiap contoh (kana untuk TTS)
 'お正月': 'おしょうがつは やすみです。', '大みそか': 'おおみそかは じゅうにがつ さんじゅういちにちです。', '年賀状': 'ねんがじょうを かきます。', '神社': 'じんじゃに ひとが たくさん います。',
 '初詣': 'いちがつ ついたちに はつもうでに いきます。', 'おせち': 'ははは おせちを つくります。', 'お年玉': 'わたしは おじいさんから おとしだまを もらいます。', '来年': 'らいねんは にほんへ いきます。', 'もらいます': 'ともだちから ねんがじょうを もらいます。',
 '去年': 'きょねんは いえで やすみました。', '今年': 'ことしも よろしく おねがいします。', '年越しそば': 'おおみそかに としこしそばを たべます。', 'あけましておめでとう': 'ことしも よろしく おねがいします。', 'よろしく': 'ことしも よろしく。',
 '休み': 'あしたから やすみです。', '安い': 'やすいです。', '出します': 'あした ポストに ねんがじょうを だします。', '出ます': 'ゆきが でます。', '書きます': 'わたしは てがみを かきます。', '聞きます': 'うたを ききます。',
}
# pasangan/kelompok mirip: (judul, [surface...], catatan)
PAIRS = [
 ('来年 vs 去年', ['来年', '去年'], 'らいねん (ra-i-nen, tahun depan) dan きょねん (kyo-nen, tahun lalu): maknanya berlawanan. Dengarkan awalnya: ra (ketukan ringan lidah) lawan kyo (satu ketukan, bunyi y), serta jumlah ketukan 4 lawan 3.'),
 ('休み vs 安い', ['休み', '安い'], 'やすみ (ya-su-mi, libur) dan やすい (ya-su-i, murah): sama sampai やす-, hanya akhirnya berbeda: み (mi) lawan い (i). Salah ucap membuat “libur” terdengar seperti “murah”.'),
 ('出します vs 出ます', ['出します', '出ます'], 'だします (da-shi-ma-su, aku mengeluarkan atau mengirim) dan でます (de-ma-su, keluar): beda di awalan だ/で dan ada tidaknya し. Dengarkan jumlah ketukan: 4 lawan 3.'),
 ('書きます vs 聞きます', ['書きます', '聞きます'], 'かきます (ka-ki-ma-su, menulis) dan ききます (ki-ki-ma-su, mendengar): hanya ketukan pertama yang berbeda (か lawan き), sedangkan sisanya sama. Maknanya jauh berbeda.'),
]
