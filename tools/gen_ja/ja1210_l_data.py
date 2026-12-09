"""Data Listening-20 (Jepang JLPT N5, Kamis 10 Des 2026): 3 cerita x 5 soal + 5 dialog singkat x 1 soal = 20 soal.
Tema: naik kereta, bus, dan bertanya arah (tempat dan situasi beda-beda: Shibuya-Asakusa, pos polisi, bus ke desa, loket tiket, hotel, telepon, bus kota, kereta)."""
import re
import ja1208_lib as L
import ja1208_l_data as _OLD   # hanya untuk mengisi L.LEX (kamus kanji->kana) yang sudah ada
from ja1208_lib import Sent, auto_tr, rich

L.FIX.clear(); L.GLOSS.clear()
L.LEX.update({
 '電車': 'でんしゃ', '切符': 'きっぷ', '右': 'みぎ', '左': 'ひだり', '道': 'みち', '遠い': 'とおい', '近い': 'ちかい', '隣': 'となり', '角': 'かど', '交番': 'こうばん', '降ります': 'おります', '乗ります': 'のります',
 '降りて': 'おりて', '乗って': 'のって', '曲がります': 'まがります', '歩きます': 'あるきます', '歩いて': 'あるいて', '郵便局': 'ゆうびんきょく', '銀行': 'ぎんこう', '手紙': 'てがみ', '会います': 'あいます',
 '私たち': 'わたしたち', '二百六十円': 'にひゃくろくじゅうえん', '百六十円': 'ひゃくろくじゅうえん', '三百六十円': 'さんびゃくろくじゅうえん', '五百二十円': 'ごひゃくにじゅうえん', '七百八十円': 'ななひゃくはちじゅうえん',
 '三十五分': 'さんじゅうごふん', '十五分': 'じゅうごふん', '二十五分': 'にじゅうごふん', '四十五分': 'よんじゅうごふん', '三分': 'さんぷん', '十分': 'じゅっぷん', '五分': 'ごふん',
 '三時': 'さんじ', '五十分': 'ごじゅっぷん', '四時': 'よじ', '二つ目': 'ふたつめ', '一つ目': 'ひとつめ', '聞きます': 'ききます', '着きます': 'つきます', '毎日': 'まいにち',
 '五番': 'ごばん', '三番': 'さんばん', '四番': 'よんばん', '六番': 'ろくばん', '自転車': 'じてんしゃ', '土曜日': 'どようび', '車': 'くるま', '青い': 'あおい', '赤い': 'あかい', '次': 'つぎ', '駅': 'えき',
 '遅く': 'おそく', '遅い': 'おそい', '早い': 'はやい', '多い': 'おおい', '少ない': 'すくない', '人': 'ひと', '中': 'なか', '外': 'そと', '母': 'はは', '待って': 'まって', '待ちます': 'まちます',
 '九時十分': 'くじじゅっぷん', '二まい': 'にまい', '一まい': 'いちまい', '所': 'ところ', '違う': 'ちがう', '半': 'はん', '日曜日': 'にちようび', '友だち': 'ともだち', '会社員': 'かいしゃいん',
 '知ります': 'しります', '町': 'まち', '来ません': 'きません', '来ます': 'きます', '行きます': 'いきます', '行きません': 'いきません', '行く': 'いく', '来る': 'くる', '歩く': 'あるく',
 '優しい': 'やさしい', '怖い': 'こわい', '忙しい': 'いそがしい', '空港': 'くうこう', '地下鉄': 'ちかてつ', '出口': 'でぐち', '入口': 'いりぐち', '後ろ': 'うしろ', '東': 'ひがし', '西': 'にし', '南': 'みなみ', '北': 'きた',
 '千円': 'せんえん', '百円': 'ひゃくえん', '一': 'いち', '二': 'に', '三': 'さん', '四': 'よん', '五': 'ご', '六': 'ろく', '七': 'なな', '八': 'はち', '九': 'きゅう', '十': 'じゅう',
 '何番': 'なんばん', '何分': 'なんぷん', '何時': 'なんじ', '男の人': 'おとこのひと', '女の人': 'おんなのひと', '言います': 'いいます', '電話': 'でんわ', '出します': 'だします', '作ります': 'つくります',
 '時間': 'じかん', '休み': 'やすみ', '駅の人': 'えきのひと', '今日': 'きょう', '今': 'いま', '前': 'まえ', '雨': 'あめ', '天気': 'てんき', '大きい': 'おおきい', '小さい': 'ちいさい',
 '高い': 'たかい', '安い': 'やすい', '店': 'みせ', '家': 'いえ', '先': 'さき', '食べます': 'たべます', '飲みます': 'のみます', '買います': 'かいます', '見ます': 'みます', '私': 'わたし',
 '百': 'ひゃく', '円': 'えん', '一人': 'ひとり', '二人': 'ふたり', '友': 'とも', '知って': 'しって', '来て': 'きて', '行って': 'いって', '立って': 'たって', '座って': 'すわって',
 '三まい': 'さんまい', '曲がる': 'まがる', '降りる': 'おりる', '乗る': 'のる', '乗る': 'のる', '出ます': 'でます', '売り場': 'うりば', '待ちません': 'まちません', '番': 'ばん', '聞く': 'きく', '買う': 'かう', '五十円': 'ごじゅうえん', '百二十円': 'ひゃくにじゅうえん', '二十分': 'にじゅっぷん', '四十分': 'よんじゅっぷん', '三十分': 'さんじゅっぷん', '一分': 'いっぷん', '二分': 'にふん', '八分': 'はっぷん',
 '買い物': 'かいもの', '花': 'はな', '本': 'ほん', '駅前': 'えきまえ', '二番': 'にばん', '一番': 'いちばん', '次の駅': 'つぎのえき',
})
PL = L.PLAIN
# warna tetap kata kunci kelas (sama di semua baris)
L.FIX.update({'電車': 1, 'バス': 2, '駅': 3, '切符': 4, '右': 5, '左': 6, '交番': 7, '道': 1, '郵便局': 2, '銀行': 3, '角': 4, '隣': 5, '近い': 6, '遠い': 7, '乗ります': 5, '降ります': 6, '歩いて': 7, '曲がります': 1})
S = Sent

L.GLOSS.update({
 '電車': ['kereta'], 'バス': ['bus'], '駅': ['stasiun'], '切符': ['tiket'], '右': ['kanan'], '左': ['kiri'], '交番': ['pos polisi'], '道': ['jalan'], '郵便局': ['kantor pos'], '銀行': ['bank'],
 '角': ['sudut', 'pojok', 'tikungan'], '隣': ['sebelah', 'samping'], '近い': ['dekat'], '遠い': ['jauh'], '乗ります': ['naik', 'menaiki'], '降ります': ['turun'], '降りて': ['turun'], '乗って': ['naik'],
 '歩いて': ['berjalan kaki', 'jalan kaki'], '曲がります': ['belok', 'membelok'], '友だち': ['temanku', 'teman'], '私': ['aku', 'saya'], '日曜日': ['hari Minggu'], '土曜日': ['hari Sabtu'],
 '待ちます': ['menunggu'], '会います': ['bertemu'], '手紙': ['surat'], '母': ['ibuku', 'ibu'], '電話': ['telepon', 'menelepon'], '多い': ['banyak', 'ramai'], '家': ['rumah'], '次': ['berikutnya', 'selanjutnya'],
 '着きます': ['tiba', 'sampai'], '聞きます': ['bertanya', 'menanyakan'], 'おばあさん': ['nenek'], '車': ['mobil'], '青い': ['biru'], 'デパート': ['mal', 'toko serba ada'], '三十五分': ['tiga puluh lima menit'],
 '五分': ['lima menit'], '遠い': ['jauh'], '言います': ['berkata', 'bilang', 'mengatakan'], '作ります': ['membuat', 'memasak'], '雨': ['hujan'], '今日': ['hari ini'], '二百六十円': ['dua ratus enam puluh yen'],
})

# ---------- CERITA ----------
STORIES = [
 ('s1', '電車 で あさくさ へ', 'Naik kereta ke Asakusa', 'f', 'Hari Minggu, dua teman naik kereta dari Shibuya ke Asakusa: pertemuan, tiket, lama perjalanan, dan suasana di dalam kereta.', [
  ('今日 は 日曜日 です 。', 'Hari ini hari Minggu.'),
  ('私 は 友だち と あさくさ へ 行きます 。', 'Aku pergi ke Asakusa bersama temanku.'),
  ('九時 に しぶや 駅 の 前 で 友だち に 会います 。', 'Jam sembilan aku bertemu temanku di depan Stasiun Shibuya.'),
  ('でも 友だち は 九時 十分 に 来ます 。', 'Tapi temanku datang jam sembilan lewat sepuluh menit.'),
  ('私 たち は 切符 を 買います 。 切符 は 二百六十円 です 。', 'Kami membeli tiket. Tiketnya dua ratus enam puluh yen.'),
  ('しぶや から あさくさ まで 電車 で 三十五分 です 。', 'Dari Shibuya sampai Asakusa naik kereta tiga puluh lima menit.'),
  ('電車 の 中 は 人 が 多い です 。 私 たち は すわりません 。', 'Di dalam kereta orangnya banyak. Kami tidak duduk.'),
  ('あさくさ 駅 で 電車 を 降ります 。', 'Kami turun dari kereta di Stasiun Asakusa.'),
 ]),
 ('s2', '交番 で 道 を 聞きます', 'Bertanya jalan di pos polisi', 'm', 'Seorang karyawan hampir kehabisan waktu untuk mengirim surat dan bertanya jalan ke kantor pos kepada polisi.', [
  ('私 は たなか です 。 会社員 です 。', 'Aku Tanaka. Aku karyawan kantor.'),
  ('今日 、 母 に 手紙 を 出します 。', 'Hari ini aku mengirim surat kepada ibuku.'),
  ('今 は 三時 五十分 です 。 郵便局 は 四時 まで です 。', 'Sekarang jam tiga lewat lima puluh menit. Kantor pos buka sampai jam empat.'),
  ('でも 郵便局 が わかりません 。', 'Tapi aku tidak tahu di mana kantor posnya.'),
  ('駅 の 前 に 交番 が あります 。 私 は 交番 の 人 に 聞きます 。', 'Di depan stasiun ada pos polisi. Aku bertanya kepada polisi di sana.'),
  ('「 郵便局 は どこ です か 。 」', '“Kantor pos di mana?”'),
  ('交番 の 人 は 言います 。 「 まっすぐ 行きます 。 二つ目 の 角 を 右 に 曲がります 。 郵便局 は 銀行 の 隣 です 。 」', 'Polisi berkata: “Jalan lurus. Belok kanan di sudut kedua. Kantor pos ada di sebelah bank.”'),
  ('「 ここ から 歩いて 五分 です 。 」', '“Dari sini berjalan kaki lima menit.”'),
  ('私 は 「 ありがとうございます 。 」 と 言います 。 そして 歩きます 。', 'Aku berkata: “Terima kasih.” Lalu aku berjalan.'),
 ]),
 ('s3', 'バス で おばあさん の 家 へ', 'Naik bus ke rumah nenek', 'f', 'Hari Sabtu, perjalanan ke rumah nenek di tempat yang jauh: bus nomor lima, jadwal bus, dan telepon.', [
  ('土曜日 、 私 は バス で おばあさん の 家 へ 行きます 。', 'Hari Sabtu, aku pergi ke rumah nenek naik bus.'),
  ('おばあさん の 家 は 遠い です 。', 'Rumah nenek jauh.'),
  ('駅 の 前 から 五番 の バス に 乗ります 。', 'Aku naik bus nomor lima dari depan stasiun.'),
  ('バス は 九時 と 九時 半 に 来ます 。', 'Busnya datang jam sembilan dan jam sembilan lewat tiga puluh menit.'),
  ('私 は 九時 五分 に 駅 に 着きます 。', 'Aku tiba di stasiun jam sembilan lewat lima menit.'),
  ('九時 の バス は もう ありません 。 次 の バス は 九時 半 です 。', 'Bus jam sembilan sudah tidak ada. Bus berikutnya jam setengah sepuluh.'),
  ('私 は おばあさん に 電話 を します 。 「 次 の バス は 九時 半 です 。 」', 'Aku menelepon nenek. “Bus berikutnya jam setengah sepuluh.”'),
  ('おばあさん は 「 いい です よ 。 おいしい ごはん を 作ります 。 」 と 言います 。', 'Nenek berkata: “Tidak apa-apa. Nenek akan membuat makanan yang enak.”'),
 ]),
]

# ---------- DIALOG ----------
DIALOGS = [
 ('d1', '切符 売り場', 'Loket tiket stasiun', 'Penumpang membeli tiket ke Asakusa di loket stasiun.', [
  ('f', '駅の人', 'どちら まで です か 。', 'Sampai mana?'),
  ('m', 'お客さん', 'あさくさ まで 二まい ください 。', 'Dua tiket sampai Asakusa, tolong.'),
  ('f', '駅の人', 'はい 。 一まい 二百六十円 です 。', 'Baik. Satu tiket dua ratus enam puluh yen.'),
 ]),
 ('d2', 'ホテル は どこ', 'Mencari hotel', 'Seorang turis bertanya letak hotel kepada orang di jalan.', [
  ('f', 'お客さん', 'すみません 。 ホテル さくら は どこ です か 。', 'Permisi. Hotel Sakura di mana?'),
  ('m', '男の人', 'あの 銀行 の 隣 です 。 ここ から 近い です よ 。', 'Di sebelah bank itu. Dari sini dekat, lho.'),
  ('f', 'お客さん', 'ありがとうございます 。', 'Terima kasih.'),
 ]),
 ('d3', 'でんわ で まちあわせ', 'Janji bertemu lewat telepon', 'Dua orang berbicara lewat telepon karena kereta belum datang.', [
  ('f', '女の人', 'もしもし 、 今 どこ です か 。', 'Halo, sekarang di mana?'),
  ('m', '男の人', '駅 の 前 です 。 でも 電車 が まだ 来ません 。', 'Di depan stasiun. Tapi keretanya belum datang.'),
  ('f', '女の人', 'じゃ 、 私 が 車 で 行きます 。 そこ で 待って ください 。', 'Kalau begitu, aku yang datang pakai mobil. Tolong tunggu di sana.'),
 ]),
 ('d4', 'バス を 聞く', 'Bertanya soal bus', 'Seorang pria bertanya apakah bus itu menuju mal.', [
  ('m', '男の人', 'すみません 。 この バス は デパート へ 行きます か 。', 'Permisi. Apakah bus ini pergi ke mal?'),
  ('f', 'バス の 人', 'いいえ 、 行きません 。 あの 青い バス です 。', 'Tidak, tidak pergi. Bus biru itu.'),
  ('m', '男の人', 'ありがとうございます 。', 'Terima kasih.'),
 ]),
 ('d5', '電車 を かえる', 'Berganti kereta', 'Seorang perempuan bertanya kepada penumpang lain apakah kereta ini menuju Ueno.', [
  ('f', '女の人', 'すみません 。 この 電車 は うえの へ 行きます か 。', 'Permisi. Apakah kereta ini pergi ke Ueno?'),
  ('m', '男の人', 'いいえ 。 次 の 駅 で 降りて ください 。 そして 違う 電車 に 乗って ください 。', 'Bukan. Tolong turun di stasiun berikutnya. Lalu naik kereta yang lain.'),
  ('f', '女の人', 'わかりました 。 ありがとうございます 。', 'Mengerti. Terima kasih.'),
 ]),
]

# ---------- SOAL ----------
Q = []
def q(qd, qtr, opts, ans, kind, why, right, ex2, tips):
    Q.append(dict(q=qd, qtr=qtr, opts=opts, ans=ans, kind=kind, why=why, right=right, ex2=ex2, tips=tips))

# ===== Cerita 1: Shibuya -> Asakusa
q('私 は どこ で 友だち に 会います か 。', 'Aku bertemu temanku di mana?', ['あさくさ 駅 の 前', 'しぶや 駅 の 前', '電車 の 中', '友だち の 家'], 1, 'tersurat: tempat',
 [('Asakusa adalah tujuan, bukan tempat bertemu. Mereka baru sampai di sana setelah naik kereta.', 'あさくさ 駅 で 電車 を 降ります 。', 'Aku turun dari kereta di Stasiun Asakusa.'),
  ('Kalimat ketiga: “九時 に しぶや 駅 の 前 で 友だち に 会います”. Jadi {しぶや駅の前} (Shibuya eki no mae).', '駅 の 前 で 友だち に 会います 。', 'Aku bertemu temanku di depan stasiun.'),
  ('Kereta dipakai setelah mereka bertemu dan membeli tiket; mereka tidak bertemu di dalam kereta.', '電車 の 中 は 人 が 多い です 。', 'Di dalam kereta orangnya banyak.'),
  ('Rumah teman ({家} ie) tidak disebut dalam cerita.', '友だち の 家 へ 行きます 。', 'Aku pergi ke rumah temanku.')],
 'Jawaban benar: {しぶや駅の前}. Tempat kegiatan ditandai {で}: {駅 の 前 で 会います}.', ('九時 に 駅 の 前 で 待ちます 。', 'Jam sembilan aku menunggu di depan stasiun.'),
 ['{で} (de) menandai tempat kegiatan: {前 で 会います} = bertemu di depan.', 'Dengar nama tempat sebelum {で}.'])
q('切符 は いくら です か 。', 'Berapa harga tiketnya?', ['百六十円', '二百円', '二百六十円', '三百六十円'], 2, 'tersurat: harga',
 [('{百六十円} (hyakurokujuuen) = 160 yen. Cerita menyebut 260 yen.', '百六十円 です 。', 'Seratus enam puluh yen.'),
  ('{二百円} (nihyakuen) = 200 yen, kurang enam puluh yen dari harga sebenarnya.', '二百円 です 。', 'Dua ratus yen.'),
  ('Kalimat kelima: “切符 は 二百六十円 です”, jadi {二百六十円} (nihyakurokujuuen).', '切符 は 二百六十円 です 。', 'Tiketnya dua ratus enam puluh yen.'),
  ('{三百六十円} (sanbyakurokujuuen) = 360 yen, terlalu mahal.', '三百六十円 です 。', 'Tiga ratus enam puluh yen.')],
 'Jawaban benar: {二百六十円}. Ratusan dan puluhan digabung: {二百} (nihyaku) + {六十} (rokujuu) + {円}.', ('切符 は 百円 です 。', 'Tiketnya seratus yen.'),
 ['Angka ratusan: {二百} nihyaku, {三百} sanbyaku, {六百} roppyaku.', 'Dengarkan puluhan: {六十} rokujuu, bukan {七十} nanajuu.'])
q('しぶや から あさくさ まで 電車 で 何分 です か 。', 'Dari Shibuya ke Asakusa naik kereta berapa menit?', ['十五分', '二十五分', '三十五分', '四十五分'], 2, 'tersurat: lama perjalanan',
 [('{十五分} (juugofun) = 15 menit. Terlalu singkat.', '十五分 です 。', 'Lima belas menit.'),
  ('{二十五分} (nijuugofun) = 25 menit, bukan 35.', '二十五分 です 。', 'Dua puluh lima menit.'),
  ('Kalimat keenam: “電車 で 三十五分 です”. {三十五分} (sanjuugofun).', '電車 で 三十五分 です 。', 'Naik kereta tiga puluh lima menit.'),
  ('{四十五分} (yonjuugofun) = 45 menit, terlalu lama.', '四十五分 です 。', 'Empat puluh lima menit.')],
 'Jawaban benar: {三十五分}. {から ～ まで} = dari ~ sampai ~, lalu lama waktu ditulis dengan {分} (fun/pun).', ('えき から 家 まで 十分 です 。', 'Dari stasiun sampai rumah sepuluh menit.'),
 ['Pola waktu tempuh: {から} tempat awal, {まで} tempat tujuan, lalu angka + {分}.', 'Bunyi {分}: sanjuugo fun (35), juppun (10).'])
q('だれ が 待ちます か 。', 'Siapa yang menunggu?', ['私', '友だち', '二人 とも', 'だれ も 待ちません'], 0, 'tersirat: urutan waktu',
 [('Penutur tiba jam sembilan, teman datang jam sembilan lewat sepuluh menit. Karena teman lebih lambat, penuturlah yang menunggu sepuluh menit. Jadi {私} (watashi).', '私 は 九時 に 来ます 。', 'Aku datang jam sembilan.'),
  ('Temanlah yang datang terlambat, jadi bukan dia yang menunggu.', '友だち は 九時 十分 に 来ます 。', 'Temanku datang jam sembilan lewat sepuluh menit.'),
  ('Mereka tidak datang bersamaan; temannya terlambat, jadi hanya satu orang yang menunggu.', '二人 で 行きます 。', 'Kami berdua pergi.'),
  ('Ada selisih sepuluh menit (9.00 dan 9.10), jadi seseorang pasti menunggu.', '友だち を 待ちます 。', 'Aku menunggu temanku.')],
 'Jawaban benar: penutur ({私}). Cerita tidak berkata “aku menunggu”, tapi jam bertemu 9.00 dan teman baru datang 9.10 (soal tersirat).', ('友だち は まだ 来ません 。', 'Temanku belum datang.'),
 ['Soal tersirat: bandingkan dua jam (九時 dan 九時十分) dan tentukan siapa yang lebih awal.', '{でも} (demo) = tetapi: tanda ada hal yang tidak sesuai rencana.'])
q('私 たち は どうして すわりません か 。', 'Mengapa kami tidak duduk?', ['すわる 所 が ない から', '電車 が きらい だ から', 'あさくさ が 近い から', '友だち が いない から'], 0, 'tersirat: alasan tidak diucapkan',
 [('Cerita menyebut di dalam kereta orangnya banyak ({人 が 多い}). Kesimpulan: tidak ada tempat duduk, jadi tidak duduk.', '電車 の 中 は 人 が 多い です 。', 'Di dalam kereta orangnya banyak.'),
  ('Tidak ada petunjuk penutur tidak suka kereta; mereka justru memilih naik kereta.', '電車 が 好き です 。', 'Aku suka kereta.'),
  ('Perjalanan 35 menit, bukan perjalanan dekat. Itu bukan alasan tidak duduk.', 'あさくさ は 遠い です 。', 'Asakusa jauh.'),
  ('Teman ada dan ikut naik kereta bersama penutur.', '友だち と 電車 に 乗ります 。', 'Aku naik kereta bersama temanku.')],
 'Jawaban benar: tidak ada tempat duduk. Alasan tidak diucapkan langsung, tetapi “人 が 多い” (orang banyak) lalu “すわりません” menunjukkannya.', ('電車 の 中 は 人 が 多い です 。', 'Di dalam kereta orangnya banyak.'),
 ['Soal tersirat: sambungkan dua kalimat berurutan (orang banyak, lalu tidak duduk).', '{多い} (ooi) = banyak; lawannya {少ない} (sukunai) = sedikit.'])

# ===== Cerita 2: Tanaka & kantor pos
q('郵便局 は どこ に あります か 。', 'Kantor pos ada di mana?', ['駅 の 前', '交番 の 隣', '銀行 の 隣', '二つ目 の 角 の 左'], 2, 'tersurat: lokasi',
 [('{駅の前} (eki no mae) adalah letak pos polisi, bukan kantor pos.', '駅 の 前 に 交番 が あります 。', 'Di depan stasiun ada pos polisi.'),
  ('{交番} (kouban) = pos polisi. Tanaka bertanya di sana, tapi kantor pos tidak di sebelahnya.', '交番 で 道 を 聞きます 。', 'Aku bertanya jalan di pos polisi.'),
  ('Polisi berkata “郵便局 は 銀行 の 隣 です”. Jadi {銀行の隣} (ginkou no tonari).', '郵便局 は 銀行 の 隣 です 。', 'Kantor pos ada di sebelah bank.'),
  ('Sudut kedua adalah tempat belok kanan ({右}), bukan letak kantor pos.', '二つ目 の 角 を 右 に 曲がります 。', 'Belok kanan di sudut kedua.')],
 'Jawaban benar: {銀行の隣}. Kantor pos ada di sebelah bank.', ('ホテル は 駅 の 隣 です 。', 'Hotel ada di sebelah stasiun.'),
 ['{隣} (tonari) = sebelah. Pola: {A は B の 隣 です}.', 'Dengarkan nama bangunan sebelum {の 隣}.'])
q('どこ を 右 に 曲がります か 。', 'Di mana harus belok kanan?', ['一つ目 の 角', '二つ目 の 角', '交番 の 前', '駅 の 前'], 1, 'tersurat: petunjuk jalan',
 [('{一つ目} (hitotsume) = yang pertama. Polisi menyebut yang kedua.', '一つ目 の 角 です 。', 'Sudut pertama.'),
  ('Polisi berkata “二つ目 の 角 を 右 に 曲がります”. Jadi {二つ目の角} (futatsume no kado).', '二つ目 の 角 を 右 に 曲がります 。', 'Belok kanan di sudut kedua.'),
  ('Pos polisi adalah tempat Tanaka bertanya, bukan tempat belok.', '交番 の 前 に 人 が います 。', 'Ada orang di depan pos polisi.'),
  ('{駅の前} adalah tempat pos polisi, bukan tempat belok.', '駅 の 前 に 交番 が あります 。', 'Di depan stasiun ada pos polisi.')],
 'Jawaban benar: {二つ目の角}. Petunjuk: lurus dulu, lalu belok {右} di sudut kedua.', ('一つ目 の 角 を 左 に 曲がります 。', 'Belok kiri di sudut pertama.'),
 ['{を} dipakai pada tempat yang dilalui: {角 を 曲がります}.', 'Perhatikan angka urutan: {一つ目} 1, {二つ目} 2.'])
q('交番 から 郵便局 まで 歩いて 何分 です か 。', 'Dari pos polisi ke kantor pos jalan kaki berapa menit?', ['三分', '五分', '十分', '十五分'], 1, 'tersurat: waktu',
 [('{三分} (sanpun) = 3 menit. Polisi menyebut lima menit.', '三分 です 。', 'Tiga menit.'),
  ('Polisi berkata “ここ から 歩いて 五分 です”. Jadi {五分} (gofun).', '歩いて 五分 です 。', 'Berjalan kaki lima menit.'),
  ('{十分} (juppun) = 10 menit, dua kali lipat dari yang disebut.', '十分 です 。', 'Sepuluh menit.'),
  ('{十五分} (juugofun) = 15 menit, terlalu lama.', '十五分 です 。', 'Lima belas menit.')],
 'Jawaban benar: {五分}. {歩いて} (aruite) = dengan berjalan kaki.', ('家 から 駅 まで 歩いて 十分 です 。', 'Dari rumah ke stasiun berjalan kaki sepuluh menit.'),
 ['{歩いて} (aruite) = dengan berjalan kaki; alat transportasi lain memakai {で}.', '{五分} dibaca gofun, {十分} dibaca juppun.'])
q('たなか さん は 四時 まで に 郵便局 に 着きます か 。', 'Apakah Tanaka sampai di kantor pos sebelum jam empat?', ['はい 。 歩いて 五分 だ から', 'いいえ 。 道 が わからない から', 'いいえ 。 郵便局 は 遠い から', 'はい 。 バス で 行く から'], 0, 'tersirat: hitung waktu',
 [('Sekarang jam 3.50 dan berjalan lima menit, jadi tiba sekitar jam 3.55, sebelum jam empat. Jawaban “はい” dengan alasan {五分} benar.', '三時 五十分 に 出ます 。', 'Aku berangkat jam tiga lewat lima puluh menit.'),
  ('Awalnya Tanaka tidak tahu jalan, tetapi sekarang polisi sudah menjelaskan, jadi alasan ini sudah tidak berlaku.', '道 が わかります 。', 'Aku tahu jalannya.'),
  ('Polisi berkata dekat: berjalan kaki lima menit. Jadi tidak jauh.', '郵便局 は 近い です 。', 'Kantor pos dekat.'),
  ('Tanaka berjalan kaki ({歩きます}), bukan naik bus.', '私 は 歩きます 。', 'Aku berjalan kaki.')],
 'Jawaban benar: ya, karena jalan kaki lima menit. Jam sekarang 3.50 + 5 menit = 3.55, masih sebelum jam empat (soal tersirat: hitung sendiri).', ('九時 十分 です 。 あと 五分 で 着きます 。', 'Sekarang jam sembilan lewat sepuluh. Lima menit lagi sampai.'),
 ['Soal tersirat: jam sekarang + lama jalan = jam tiba. Bandingkan dengan batas waktu.', '{まで に} = paling lambat sebelum jam tertentu.'])
q('たなか さん は この 町 に よく 来ます か 。', 'Apakah Tanaka sering datang ke kota ini?', ['毎日 来ます', 'よく 来ます', 'あまり 来ません', 'いつも 来ます'], 2, 'tersirat: kesimpulan',
 [('Kalau datang setiap hari, dia pasti tahu letak kantor pos. Tapi dia berkata “わかりません”.', '毎日 駅 に 来ます 。', 'Aku datang ke stasiun setiap hari.'),
  ('Orang yang sering datang biasanya tahu kantor pos; Tanaka tidak tahu.', 'この 町 は よく 来ます 。', 'Aku sering datang ke kota ini.'),
  ('Tanaka tidak tahu di mana kantor pos dan harus bertanya. Kesimpulan: dia jarang datang ke kota ini, jadi {あまり 来ません}.', '私 は あまり 来ません 。', 'Aku jarang datang.'),
  ('{いつも} (itsumo) = selalu. Bertentangan dengan keadaan Tanaka yang tersesat.', 'いつも 駅 の 前 に います 。', 'Aku selalu ada di depan stasiun.')],
 'Jawaban benar: jarang datang. Cerita tidak berkata begitu, tapi Tanaka tidak tahu letak kantor pos (“郵便局 が わかりません”) sehingga harus bertanya.', ('私 は あまり 来ません 。', 'Aku jarang datang.'),
 ['{あまり} + bentuk negatif = “tidak begitu / jarang”: {あまり 来ません}.', 'Soal tersirat: tanyakan “apa yang dikatakan keadaan ini tentang orangnya?”'])

# ===== Cerita 3: bus ke rumah nenek
q('おばあさん の 家 へ 何 で 行きます か 。', 'Pergi ke rumah nenek naik apa?', ['電車', 'バス', '自転車', '車'], 1, 'tersurat: alat transportasi',
 [('Kereta ({電車}) tidak disebut; penutur naik bus.', '電車 で 行きます 。', 'Pergi naik kereta.'),
  ('Kalimat pertama: “バス で おばあさん の 家 へ 行きます”. {で} menandai alat: {バス}.', 'バス で 行きます 。', 'Pergi naik bus.'),
  ('{自転車} (jitensha) = sepeda. Tidak disebut dalam cerita.', '自転車 で 行きます 。', 'Pergi naik sepeda.'),
  ('{車} (kuruma) = mobil. Penutur tidak memakai mobil.', '車 で 行きます 。', 'Pergi naik mobil.')],
 'Jawaban benar: {バス}. {で} + kendaraan = “dengan/naik ~”.', ('友だち は 電車 で 行きます 。', 'Temanku pergi naik kereta.'),
 ['Alat transportasi ditandai {で}: {バス で 行きます}.', 'Naik ke kendaraan: {乗ります} (norimasu).'])
q('何番 の バス に 乗ります か 。', 'Naik bus nomor berapa?', ['三番', '四番', '五番', '六番'], 2, 'tersurat: nomor',
 [('{三番} (sanban) = nomor 3. Cerita menyebut nomor 5.', '三番 の バス です 。', 'Bus nomor tiga.'),
  ('{四番} (yonban) = nomor 4, bukan 5.', '四番 の バス です 。', 'Bus nomor empat.'),
  ('Kalimat ketiga: “五番 の バス に 乗ります”. Jadi {五番} (goban).', '五番 の バス に 乗ります 。', 'Aku naik bus nomor lima.'),
  ('{六番} (rokuban) = nomor 6, bukan 5.', '六番 の バス です 。', 'Bus nomor enam.')],
 'Jawaban benar: {五番}. Nomor ditulis angka + {番} (ban).', ('二番 の 電車 に 乗ります 。', 'Aku naik kereta nomor dua.'),
 ['Nomor urut: angka + {番} (ban): {一番} ichiban, {五番} goban.', '{に 乗ります} (ni norimasu) = naik (ke kendaraan).'])
q('次 の バス は 何時 です か 。', 'Bus berikutnya jam berapa?', ['九時', '九時 五分', '九時 半', '十時'], 2, 'tersurat: jam',
 [('{九時} (kuji) adalah bus yang sudah berangkat (もう ありません).', '九時 の バス は もう ありません 。', 'Bus jam sembilan sudah tidak ada.'),
  ('{九時 五分} adalah jam tiba penutur di stasiun, bukan jam bus.', '九時 五分 に 駅 に 着きます 。', 'Aku tiba di stasiun jam sembilan lewat lima menit.'),
  ('“次 の バス は 九時 半 です”. {九時半} (kuji han) = jam setengah sepuluh.', '次 の バス は 九時 半 です 。', 'Bus berikutnya jam setengah sepuluh.'),
  ('{十時} (juuji) = jam sepuluh. Tidak disebut.', '十時 に 来ます 。', 'Datang jam sepuluh.')],
 'Jawaban benar: {九時半}. {半} (han) = setengah: 9.30.', ('バス は 十時 半 に 来ます 。', 'Bus datang jam setengah sebelas.'),
 ['Hati-hati: ada tiga jam berbeda (9.00, 9.05, 9.30); catat siapa/apa yang memilikinya.', '{次} (tsugi) = berikutnya.'])
q('どうして おばあさん に 電話 を しました か 。', 'Mengapa penutur menelepon nenek?', ['バス に 乗る ため', 'おそく なる と 言う ため', 'おばあさん の 家 を 聞く ため', 'ごはん を 作る ため'], 1, 'tersirat: tujuan telepon',
 [('Penutur sudah di stasiun dan akan naik bus; telepon tidak dipakai untuk naik bus.', 'バス に 乗ります 。', 'Aku naik bus.'),
  ('Penutur menyebut jam bus berikutnya (9.30), artinya dia akan tiba lebih lambat dari rencana. Tujuannya memberi tahu bahwa dia akan terlambat.', '少し おそく なります 。', 'Aku agak terlambat.'),
  ('Penutur sudah tahu rumah neneknya; dia pergi ke sana.', 'おばあさん の 家 へ 行きます 。', 'Aku pergi ke rumah nenek.'),
  ('Yang membuat makanan adalah nenek, bukan alasan menelepon.', 'ごはん を 作ります 。', 'Aku membuat makanan.')],
 'Jawaban benar: memberi tahu akan terlambat. Kata “terlambat” tidak diucapkan; penutur hanya menyebut “次 の バス は 九時 半 です”.', ('バス が 来ません 。 少し おそく なります 。', 'Busnya belum datang. Aku agak terlambat.'),
 ['Soal tersirat: tanyakan “apa gunanya informasi ini bagi nenek?”', '{おそく なります} (osoku narimasu) = menjadi terlambat.'])
q('おばあさん は どんな 人 です か 。', 'Nenek orang yang seperti apa?', ['こわい 人', 'やさしい 人', 'いそがしい 人', 'ひま な 人'], 1, 'tersirat: kesimpulan',
 [('Nenek berkata “いい です よ” (tidak apa-apa), bukan marah. Jadi bukan orang yang menakutkan.', 'あの 人 は こわい です 。', 'Orang itu menakutkan.'),
  ('Nenek tidak marah dan malah akan memasak makanan enak. Itu ciri orang {やさしい} (yasashii) = baik hati.', 'おばあさん は やさしい です 。', 'Nenek baik hati.'),
  ('Nenek punya waktu membuat makanan; tidak ada tanda dia sibuk.', '今日 は いそがしい です 。', 'Hari ini aku sibuk.'),
  ('Tidak ada petunjuk tentang waktu luang nenek; yang jelas adalah sikapnya yang ramah.', '日曜日 は ひま です 。', 'Hari Minggu aku senggang.')],
 'Jawaban benar: baik hati. Nenek tidak berkata “aku baik hati”, tapi “いい です よ” dan “おいしい ごはん を 作ります” menunjukkan sikapnya.', ('おばあさん は やさしい です 。', 'Nenek baik hati.'),
 ['Soal tersirat: simpulkan sifat dari perbuatan dan ucapan.', '{やさしい} (yasashii) = baik hati / lembut.'])

# ===== Dialog 1-5 (1 soal per dialog)
q('二人 の 切符 は ぜんぶ で いくら です か 。', 'Berapa harga dua tiket seluruhnya?', ['二百六十円', '五百二十円', '七百八十円', '千円'], 1, 'tersirat: hitung (2 x 260 yen)',
 [('{二百六十円} hanya harga satu tiket.', '一まい 二百六十円 です 。', 'Satu tiket dua ratus enam puluh yen.'),
  ('Tiket yang dibeli {二まい} (nimai) = dua lembar. 260 x 2 = 520 yen = {五百二十円}. Jumlah ini tidak disebut, harus dihitung.', '二まい ください 。', 'Dua tiket, tolong.'),
  ('{七百八十円} = 780 yen = 3 tiket x 260. Penumpang hanya membeli dua.', '三まい ください 。', 'Tiga tiket, tolong.'),
  ('{千円} (sen en) = 1000 yen, jauh di atas total.', '千円 です 。', 'Seribu yen.')],
 'Jawaban benar: {五百二十円}. 260 yen x 2 = 520 yen.', ('三まい ください 。', 'Tiga tiket, tolong.'),
 ['Kalikan harga satuan dengan jumlah: {二百六十円} x {二まい}.', 'Penghitung lembaran tipis (tiket, kertas): {まい} (mai): {一まい}, {二まい}.'])
q('ホテル さくら は どこ に あります か 。', 'Hotel Sakura ada di mana?', ['銀行 の 隣', '駅 の 前', '交番 の 隣', '銀行 の 前'], 0, 'tersurat: lokasi',
 [('Pria berkata “あの 銀行 の 隣 です”. Jadi {銀行の隣} (ginkou no tonari).', 'ホテル は 銀行 の 隣 です 。', 'Hotel ada di sebelah bank.'),
  ('{駅の前} tidak disebut dalam dialog ini.', '駅 の 前 に あります 。', 'Ada di depan stasiun.'),
  ('{交番} tidak disebut dalam dialog ini.', '交番 の 隣 に あります 。', 'Ada di sebelah pos polisi.'),
  ('{前} (mae) = depan, bukan {隣} (tonari) = sebelah.', '銀行 の 前 に 車 が あります 。', 'Di depan bank ada mobil.')],
 'Jawaban benar: {銀行の隣}. Pria itu menyebutnya sambil menambahkan “ここ から 近い です よ”.', ('駅 は 銀行 の 隣 です 。', 'Stasiun ada di sebelah bank.'),
 ['Posisi relatif: {前} depan, {隣} sebelah, {後ろ} belakang.', '{どこ} (doko) = di mana.'])
q('男の人 は どうして 駅 で 待ちます か 。', 'Mengapa laki-laki menunggu di stasiun?', ['女の人 が 車 で 来る から', '電車 が 来る から', 'バス に 乗る から', '切符 を 買う から'], 0, 'tersirat: alasan',
 [('Perempuan berkata “私 が 車 で 行きます。 そこ で 待って ください”. Jadi laki-laki menunggu karena akan dijemput dengan mobil.', '車 で 行きます 。', 'Aku pergi naik mobil.'),
  ('Kereta belum datang (“電車 が まだ 来ません”); karena itu dia tidak menunggu kereta, tetapi dijemput.', '電車 が まだ 来ません 。', 'Keretanya belum datang.'),
  ('Bus tidak disebut dalam dialog ini.', 'バス で 行きます 。', 'Aku pergi naik bus.'),
  ('Tiket tidak dibicarakan dalam dialog ini.', '切符 を 買います 。', 'Aku membeli tiket.')],
 'Jawaban benar: perempuan akan menjemputnya dengan mobil. Alasan tidak diucapkan dengan “karena”, tapi “私 が 車 で 行きます。 そこ で 待って ください”.', ('車 で 行きます 。 待って ください 。', 'Aku pergi naik mobil. Tolong tunggu.'),
 ['{じゃ} = kalau begitu: tanda keputusan baru dari keadaan sebelumnya.', '{待って ください} (matte kudasai) = tolong tunggu.'])
q('男の人 は どの バス に 乗ります か 。', 'Laki-laki naik bus yang mana?', ['この バス', 'あの 青い バス', 'あの 赤い バス', '電車'], 1, 'tersurat: pilihan',
 [('{この バス} (kono basu) = bus ini. Petugas berkata bus ini tidak menuju mal.', 'この バス は 行きません 。', 'Bus ini tidak pergi.'),
  ('Petugas berkata “あの 青い バス です”. {青い} (aoi) = biru.', 'あの 青い バス です 。', 'Itu bus biru.'),
  ('{赤い} (akai) = merah. Warna merah tidak disebut.', 'あの 赤い バス です 。', 'Itu bus merah.'),
  ('{電車} tidak dibicarakan; yang ditanyakan adalah bus.', '電車 で 行きます 。', 'Pergi naik kereta.')],
 'Jawaban benar: {あの 青い バス}.', ('あの 赤い 電車 に 乗ります 。', 'Aku naik kereta merah itu.'),
 ['{この} dekat penutur, {あの} jauh dari keduanya.', 'Warna: {青い} biru, {赤い} merah.'])
q('女の人 は うえの へ 行く ため に どう します か 。', 'Apa yang dilakukan perempuan agar sampai Ueno?', ['この 電車 に 乗ります', '次 の 駅 で 降りて 、 違う 電車 に 乗ります', 'バス に 乗ります', 'ここ で 降りて 歩きます'], 1, 'tersirat: tindakan',
 [('Kereta ini tidak menuju Ueno (“いいえ”), jadi tidak tetap naik kereta yang sama.', 'この 電車 に 乗ります 。', 'Aku naik kereta ini.'),
  ('Laki-laki menyuruh turun di stasiun berikutnya lalu naik kereta lain. Perempuan berkata “わかりました”, artinya dia akan melakukannya.', '次 の 駅 で 降ります 。', 'Aku turun di stasiun berikutnya.'),
  ('Bus tidak disebut dalam dialog ini.', 'バス に 乗ります 。', 'Aku naik bus.'),
  ('Disuruh turun di stasiun berikutnya, bukan di sini; dan tidak ada yang menyuruh berjalan.', 'ここ で 降ります 。', 'Aku turun di sini.')],
 'Jawaban benar: turun di stasiun berikutnya lalu naik kereta lain. Perempuan hanya berkata “わかりました”, jadi tindakannya disimpulkan dari saran laki-laki.', ('次 の 駅 で 電車 を 降ります 。', 'Aku turun dari kereta di stasiun berikutnya.'),
 ['{降りて ください} (orite kudasai) = tolong turun; {乗って ください} (notte kudasai) = tolong naik.', '{わかりました} = “saya mengerti”, artinya akan dijalankan.'])
