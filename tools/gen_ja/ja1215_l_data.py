"""Data Listening-26 (Jepang JLPT N5, Selasa 15 Des 2026): 3 cerita x 5 soal + 5 dialog singkat x 1 soal = 20 soal.
Tema: hobi dan akhir pekan (taman dan foto, gitar dan teman, masak untuk ulang tahun ayah; film, toko gitar, dapur, kolam renang, karaoke)."""
import re
import ja1208_lib as L
import ja1210_l_data as _OLD   # mengisi L.LEX dasar
from ja1208_lib import Sent, auto_tr, rich

L.FIX.clear(); L.GLOSS.clear()
L.LEX.update({
 '日曜日': 'にちようび', '朝': 'あさ', '公園': 'こうえん', '写真': 'しゃしん', '好き': 'すき', '上手': 'じょうず', '下手': 'へた', '木': 'き', '花': 'はな', '毎週': 'まいしゅう', '走ります': 'はしります',
 '見て': 'みて', '十一時': 'じゅういちじ', '二人': 'ふたり', '音楽': 'おんがく', '毎日': 'まいにち', '夜': 'よる', '先週': 'せんしゅう', '土曜日': 'どようび', '来ました': 'きました', '歌': 'うた',
 '歌いました': 'うたいました', '歌います': 'うたいます', '時間': 'じかん', '来月': 'らいげつ', '出ます': 'でます', '映画': 'えいが', '映画館': 'えいがかん', '二時': 'にじ', '会いましょう': 'あいましょう',
 '見ません': 'みません', '見ましょう': 'みましょう', '一万二千円': 'いちまんにせんえん', '買います': 'かいます', '買いません': 'かいません', '買って': 'かって', '料理': 'りょうり', '作ります': 'つくります',
 '手伝います': 'てつだいます', '手伝って': 'てつだって', '三つ': 'みっつ', '泳ぎます': 'およぎます', '泳いで': 'およいで', '毎日': 'まいにち', '来週': 'らいしゅう', '木曜日': 'もくようび', '父': 'ちち',
 '母': 'はは', '魚': 'さかな', '野菜': 'やさい', '切って': 'きって', '切ります': 'きります', '言って': 'いって', '今日': 'きょう', '一人': 'ひとり', '男の子': 'おとこのこ', '女の人': 'おんなのひと',
 '男の人': 'おとこのひと', '弾きます': 'ひきます', '行きましょう': 'いきましょう', '行きます': 'いきます', '高い': 'たかい', '楽しい': 'たのしい', '歩いて': 'あるいて', '十分': 'じゅっぷん',
 '五分': 'ごふん', '十五分': 'じゅうごふん', '三十分': 'さんじゅっぷん', '九時': 'くじ', '十時': 'じゅうじ', '十二時': 'じゅうにじ', '店': 'みせ', '友だち': 'ともだち', '家': 'いえ', '私': 'わたし',
 '大きい': 'おおきい', '来ます': 'きます', '言います': 'いいます', '飲みます': 'のみます', '食べます': 'たべます', '会います': 'あいます', '待って': 'まって', '待ちます': 'まちます', '時': 'じ',
 '人': 'ひと', '何': 'なに', '何時': 'なんじ', '好き': 'すき', '今': 'いま', '今月': 'こんげつ', '学校': 'がっこう', '町': 'まち', '二': 'に', '三': 'さん', '四': 'よん', '五': 'ご',
 '六': 'ろく', '七': 'なな', '八': 'はち', '九': 'きゅう', '十': 'じゅう', '二千円': 'にせんえん', '千円': 'せんえん', '円': 'えん', '一緒': 'いっしょ', '休み': 'やすみ', '手': 'て',
 '二十日': 'はつか', '小さい': 'ちいさい', '早い': 'はやい', '遅い': 'おそい', '少し': 'すこし', '毎月': 'まいつき', '午前': 'ごぜん', '本': 'ほん', '読みます': 'よみます', '電話': 'でんわ',
 '見ます': 'みます', '行く': 'いく', '好きな': 'すきな', '天気': 'てんき', '雨': 'あめ', '外': 'そと', '中': 'なか', '前': 'まえ', '歌手': 'かしゅ', '練習': 'れんしゅう', '部屋': 'へや',
 '二つ': 'ふたつ', '一つ': 'ひとつ', '半': 'はん', '卵': 'たまご', '肉': 'にく', '水': 'みず', '安い': 'やすい', '全部': 'ぜんぶ', '週': 'しゅう', '三時': 'さんじ', '十一': 'じゅういち',
 '二百': 'にひゃく', '土': 'ど', '曜日': 'ようび', '父の日': 'ちちのひ', '朝ごはん': 'あさごはん', '台所': 'だいどころ', '思って': 'おもって', '教える': 'おしえる', '旅行': 'りょこう', '見る': 'みる', '走る': 'はしる',
})
PL = L.PLAIN
L.FIX.update({'公園': 1, '写真': 2, '好き': 3, '上手': 4, '下手': 5, '毎週': 6, '走ります': 7, 'ギター': 1, '音楽': 2, '映画': 3, '映画館': 4, '歌': 5, '料理': 6, '泳ぎます': 7, '弾きます': 1, '手伝います': 2, '作ります': 3})
S = Sent

L.GLOSS.update({
 '公園': ['taman'], '写真': ['foto', 'memotret'], '好き': ['suka'], '上手': ['pandai', 'mahir'], '下手': ['kurang pandai', 'belum pandai', 'tidak pandai'], '毎週': ['setiap minggu'], '走ります': ['berlari', 'lari'],
 'ギター': ['gitar'], '音楽': ['musik'], '映画': ['film'], '映画館': ['bioskop'], '歌': ['lagu', 'bernyanyi', 'menyanyi'], '料理': ['masak', 'memasak', 'masakan'], '泳ぎます': ['berenang'], '弾きます': ['bermain', 'memainkan', 'main'],
 '手伝います': ['membantu', 'bantu'], '作ります': ['membuat', 'memasak'], '友だち': ['temanku', 'teman'], '私': ['aku', 'saya'], '日曜日': ['hari Minggu'], '土曜日': ['hari Sabtu'], '木曜日': ['hari Kamis'],
 '魚': ['ikan'], '野菜': ['sayuran', 'sayur'], '母': ['ibu', 'ibuku'], '父': ['ayah', 'ayahku'], '楽しい': ['menyenangkan', 'senang'], '高い': ['mahal'], '来週': ['minggu depan'], '来月': ['bulan depan'],
 '先週': ['minggu lalu'], '夜': ['malam'], '朝': ['pagi'], '木': ['pohon'], '花': ['bunga'], '見ます': ['menonton', 'melihat'], '歩いて': ['berjalan kaki'], '二人': ['berdua'], '飲みます': ['minum'], '毎日': ['setiap hari'],
 '買います': ['membeli', 'beli'], '切ります': ['memotong'], '行きましょう': ['ayo pergi', 'ayo'], '会いましょう': ['bertemu', 'ayo bertemu'], 'カラオケ': ['karaoke'], 'ピアノ': ['piano'], 'プール': ['kolam renang'],
 'スーパー': ['supermarket'], 'コンサート': ['konser'], 'カレー': ['kari'], '時間': ['waktu'], '先': ['depan'],
})

# ---------- CERITA ----------
STORIES = [
 ('s1', '日曜日 の 公園', 'Hari Minggu di taman', 'f', 'Seorang perempuan yang suka memotret pergi ke taman pada hari Minggu pagi, lalu bertemu temannya yang suka berlari.', [
  ('日曜日 の 朝 、 私 は 公園 へ 行きます 。', 'Pada Minggu pagi, aku pergi ke taman.'),
  ('公園 は 家 から 歩いて 十分 です 。', 'Taman itu sepuluh menit berjalan kaki dari rumah.'),
  ('私 は 写真 が 好き です 。 でも 上手 じゃ ありません 。', 'Aku suka memotret. Tapi aku belum pandai.'),
  ('公園 に 大きい 木 と きれい な 花 が あります 。 私 は 写真 を とります 。', 'Di taman ada pohon besar dan bunga yang cantik. Aku memotretnya.'),
  ('九時 に 友だち の ゆか さん が 来ます 。', 'Jam sembilan, temanku Yuka datang.'),
  ('ゆか さん は 毎週 公園 で 走ります 。', 'Yuka berlari di taman setiap minggu.'),
  ('ゆか さん は 私 の 写真 を 見て 、 「 いい です ね 。 」 と 言います 。', 'Yuka melihat fotoku dan berkata: “Bagus, ya.”'),
  ('私 は うれしい です 。 十一時 に 二人 で コーヒー を 飲みます 。', 'Aku senang. Jam sebelas kami berdua minum kopi.'),
 ]),
 ('s2', 'ギター と ともだち', 'Gitar dan seorang teman', 'm', 'Seorang pria yang suka musik berlatih gitar setiap malam dan bercerita tentang kunjungan temannya yang pandai piano.', [
  ('ぼく は 音楽 が 好き です 。', 'Aku suka musik.'),
  ('毎日 夜 に ギター を ひきます 。', 'Setiap malam aku bermain gitar.'),
  ('でも 、 ギター は まだ 下手 です 。', 'Tapi aku masih kurang pandai bermain gitar.'),
  ('先週 の 土曜日 に 友だち の けんた さん が 家 に 来ました 。', 'Hari Sabtu minggu lalu, temanku Kenta datang ke rumahku.'),
  ('けんた さん は ピアノ が 上手 です 。', 'Kenta pandai bermain piano.'),
  ('けんた さん は ピアノ を ひきます 。 ぼく は ギター を ひきます 。', 'Kenta bermain piano. Aku bermain gitar.'),
  ('二人 で 歌 を 歌いました 。 とても 楽しい 時間 でした 。', 'Kami berdua menyanyikan lagu. Itu waktu yang sangat menyenangkan.'),
  ('来月 、 二人 は 公園 の コンサート に 出ます 。', 'Bulan depan, kami berdua tampil di konser di taman.'),
 ]),
 ('s3', 'ちち の 日 の 料理', 'Masak untuk ayah', 'f', 'Seorang anak perempuan yang suka memasak berlatih bersama ibunya sebelum ia memasak sendirian untuk ayah.', [
  ('来週 の 木曜日 は 父 の たんじょうび です 。', 'Hari Kamis minggu depan adalah ulang tahun ayahku.'),
  ('私 は 料理 が 好き です が 、 まだ 上手 じゃ ありません 。', 'Aku suka memasak, tapi belum pandai.'),
  ('今日 は 土曜日 です 。 私 と 母 は スーパー へ 行きます 。', 'Hari ini hari Sabtu. Aku dan ibu pergi ke supermarket.'),
  ('魚 と 野菜 を 買います 。', 'Kami membeli ikan dan sayuran.'),
  ('そして 家 で 母 と いっしょ に 料理 の れんしゅう を します 。', 'Lalu di rumah aku berlatih memasak bersama ibu.'),
  ('母 は 料理 が とても 上手 です 。 母 は 「 ゆっくり 切って ね 。 」 と 言います 。', 'Ibuku sangat pandai memasak. Ibu berkata: “Potongnya pelan-pelan, ya.”'),
  ('私 は 「 はい 。 」 と 言って 、 魚 を 切ります 。', 'Aku berkata “Ya”, lalu memotong ikan.'),
  ('木曜日 に 私 が 一人 で 父 の ごはん を 作ります 。', 'Hari Kamis aku sendirian membuat makanan untuk ayah.'),
 ]),
]

# ---------- DIALOG ----------
DIALOGS = [
 ('d1', '映画 に さそう', 'Mengajak nonton film', 'Dua teman berbicara lewat telepon untuk menonton film bersama.', [
  ('f', '友だち', 'もしもし 、 日曜日 に 映画 を 見ません か 。', 'Halo, hari Minggu mau menonton film bersama?'),
  ('m', 'ともだち', 'いい です ね 。 何 の 映画 です か 。', 'Boleh. Film apa?'),
  ('f', '友だち', 'おもしろい 映画 です よ 。 二時 に 映画館 の 前 で 会いましょう 。', 'Filmnya seru, lho. Ayo bertemu jam dua di depan bioskop.'),
 ]),
 ('d2', 'ギター の みせ', 'Di toko gitar', 'Seorang pelanggan melihat gitar di toko musik.', [
  ('m', 'お客さん', 'すみません 。 この ギター は いくら です か 。', 'Permisi. Gitar ini berapa harganya?'),
  ('f', '店の人', '一万二千円 です 。 とても いい ギター です よ 。', 'Dua belas ribu yen. Ini gitar yang sangat bagus, lho.'),
  ('m', 'お客さん', 'そう です か 。 ちょっと 高い です ね 。 また 来ます 。', 'Begitu, ya. Agak mahal. Aku datang lagi nanti.'),
 ]),
 ('d3', '台所 で', 'Di dapur', 'Seorang ibu dan anaknya di dapur sebelum makan malam.', [
  ('f', '母', '今日 は 私 が 料理 を 作ります 。', 'Hari ini ibu yang memasak.'),
  ('m', '男の子', 'ぼく も 手伝います 。 何 を 切ります か 。', 'Aku juga akan membantu. Apa yang harus kupotong?'),
  ('f', '母', 'ありがとう 。 じゃ 、 野菜 を 切って ください 。', 'Terima kasih. Kalau begitu, tolong potong sayurannya.'),
 ]),
 ('d4', 'プール で', 'Di kolam renang', 'Seorang perempuan memuji teman yang berenang dengan baik.', [
  ('f', '女の人', 'およぐ の が 上手 です ね 。 毎日 およぎます か 。', 'Berenangmu pandai, ya. Apakah kamu berenang setiap hari?'),
  ('m', '男の人', 'いいえ 、 毎日 じゃ ありません 。 毎週 土曜日 だけ です 。', 'Tidak, bukan setiap hari. Hanya setiap hari Sabtu.'),
  ('f', '女の人', 'そう です か 。 私 も 来週 の 土曜日 に 来ます 。', 'Begitu, ya. Aku juga akan datang hari Sabtu minggu depan.'),
 ]),
 ('d5', 'カラオケ へ 行きましょう', 'Ajakan ke karaoke', 'Dua teman membicarakan karaoke.', [
  ('f', '女の人', '歌 が 好き です か 。', 'Apakah kamu suka menyanyi?'),
  ('m', '男の人', 'はい 、 好き です 。 でも 下手 です 。', 'Ya, suka. Tapi aku kurang pandai.'),
  ('f', '女の人', 'だいじょうぶ です よ 。 いっしょ に カラオケ へ 行きましょう 。', 'Tidak apa-apa. Ayo pergi karaoke bersama.'),
 ]),
]

# ---------- SOAL ----------
Q = []
def q(qd, qtr, opts, ans, kind, why, right, ex2, tips):
    Q.append(dict(q=qd, qtr=qtr, opts=opts, ans=ans, kind=kind, why=why, right=right, ex2=ex2, tips=tips))

# ===== Cerita 1: hari Minggu di taman
q('公園 は 家 から 歩いて 何分 です か 。', 'Berapa menit berjalan kaki dari rumah ke taman?', ['五分', '十分', '十五分', '三十分'], 1, 'tersurat: waktu',
 [('{五分} (gofun) = 5 menit. Cerita menyebut sepuluh menit.', '五分 です 。', 'Lima menit.'),
  ('Kalimat kedua: “公園 は 家 から 歩いて 十分 です”. Jadi {十分} (juppun).', '歩いて 十分 です 。', 'Berjalan kaki sepuluh menit.'),
  ('{十五分} (juugofun) = 15 menit, terlalu lama.', '十五分 です 。', 'Lima belas menit.'),
  ('{三十分} (sanjuppun) = 30 menit, jauh lebih lama dari yang disebut.', '三十分 です 。', 'Tiga puluh menit.')],
 'Jawaban benar: {十分}. Pola {A から B まで ～分} dipakai untuk lama perjalanan; di sini {家 から 歩いて 十分}.', ('えき から 家 まで 歩いて 十分 です 。', 'Dari stasiun ke rumah berjalan kaki sepuluh menit.'),
 ['{歩いて} (aruite) = dengan berjalan kaki.', 'Bunyi {十分} = juppun; {五分} = gofun.'])
q('私 は 何 が 好き です か 。', 'Apa yang disukai penutur?', ['走ります', 'ギター', '写真', '音楽'], 2, 'tersurat: hobi',
 [('{走ります} (hashirimasu) = berlari adalah hobi Yuka, bukan penutur.', 'ゆか さん は 走ります 。', 'Yuka berlari.'),
  ('{ギター} (gitaa) = gitar, tidak disebut dalam cerita ini.', 'ギター が 好き です 。', 'Aku suka gitar.'),
  ('Kalimat ketiga: “私 は 写真 が 好き です”. Jadi {写真} (shashin).', '写真 が 好き です 。', 'Aku suka foto.'),
  ('{音楽} (ongaku) = musik, tidak disebut dalam cerita ini.', '音楽 が 好き です 。', 'Aku suka musik.')],
 'Jawaban benar: {写真}. Pola suka: {～ が 好き です}; hal yang disukai ditandai {が}.', ('私 は 花 が 好き です 。', 'Aku suka bunga.'),
 ['{が 好き です} (ga suki desu) = suka ~.', 'Hobi penutur dan hobi teman berbeda; catat siapa yang menyukai apa.'])
q('ゆか さん は 公園 で 何 を します か 。', 'Apa yang Yuka lakukan di taman?', ['走ります', '写真 を とります', 'コーヒー を 飲みます', '花 を 買います'], 0, 'tersurat: kegiatan teman',
 [('Kalimat keenam: “ゆか さん は 毎週 公園 で 走ります”. Jadi {走ります} (hashirimasu).', '公園 で 走ります 。', 'Aku berlari di taman.'),
  ('Yang memotret adalah penutur, bukan Yuka.', '私 は 写真 を とります 。', 'Aku memotret.'),
  ('Minum kopi dilakukan berdua jam sebelas, bukan kegiatan Yuka di taman.', 'コーヒー を 飲みます 。', 'Aku minum kopi.'),
  ('Bunga hanya dipotret; tidak ada yang membelinya.', '花 を 見ます 。', 'Aku melihat bunga.')],
 'Jawaban benar: {走ります}. Tempat kegiatan ditandai {で}: {公園 で 走ります}.', ('毎週 公園 で 走ります 。', 'Setiap minggu aku berlari di taman.'),
 ['{で} (de) menandai tempat kegiatan.', '{毎週} (maishuu) = setiap minggu.'])
q('私 は どうして うれしい です か 。', 'Mengapa penutur senang?', ['公園 が 大きい から', '十一時 だ から', 'ゆか さん が 写真 を ほめた から', 'コーヒー が 好き だ から'], 2, 'tersirat: alasan',
 [('Cerita hanya menyebut ada pohon besar dan bunga; itu bukan sebab perasaan senangnya.', '大きい 木 が あります 。', 'Ada pohon besar.'),
  ('Jam sebelas hanya waktu minum kopi, bukan penyebab senang.', '十一時 に 会います 。', 'Kami bertemu jam sebelas.'),
  ('Yuka berkata “いい です ね” tentang foto itu, lalu penutur “うれしい”. Dipuji temannya membuat senang (tidak diucapkan langsung).', 'いい です ね 。', 'Bagus, ya.'),
  ('Cerita tidak menyebut penutur suka kopi; kopi hanya acara setelahnya.', 'コーヒー を 飲みます 。', 'Kami minum kopi.')],
 'Jawaban benar: karena fotonya dipuji Yuka. Urutannya: Yuka berkata “いい です ね”, lalu penutur “うれしい です” (soal tersirat).', ('友だち は 私 の 写真 を 見ます 。', 'Temanku melihat fotoku.'),
 ['Soal tersirat: lihat kalimat sebelum perasaan disebut.', '{いい です ね} = “bagus, ya”: pujian ringan.'])
q('ゆか さん は 日曜日 に よく 公園 へ 来ます か 。', 'Apakah Yuka sering datang ke taman pada hari Minggu?', ['はい 。 毎週 走る から', 'いいえ 。 ぜんぜん 来ません', 'いいえ 。 公園 は 遠い から', 'はい 。 写真 を とる から'], 0, 'tersirat: kesimpulan',
 [('Ia berlari di taman “毎週” (setiap minggu). Kesimpulan: ia sering datang. Alasan “走る” cocok.', '毎週 公園 で 走ります 。', 'Setiap minggu aku berlari di taman.'),
  ('Kata “setiap minggu” menunjukkan ia datang rutin, bukan tidak pernah datang.', 'ぜんぜん 来ません 。', 'Aku sama sekali tidak datang.'),
  ('Cerita tidak menyebut taman jauh; penutur sendiri berjalan kaki sepuluh menit.', '公園 は 近い です 。', 'Taman dekat.'),
  ('Yang memotret adalah penutur, bukan Yuka.', '私 は 写真 を とります 。', 'Aku memotret.')],
 'Jawaban benar: ya, karena berlari setiap minggu. Kata “日曜日” tidak diulang untuk Yuka, tapi “毎週” cukup untuk menyimpulkan.', ('ゆか さん は 毎週 来ます 。', 'Yuka datang setiap minggu.'),
 ['Soal tersirat: kata keterangan frekuensi seperti {毎週} memberi petunjuk.', 'Lawan frekuensi: {よく} sering, {ときどき} kadang.'])

# ===== Cerita 2: gitar dan teman
q('ぼく は いつ ギター を ひきます か 。', 'Kapan penutur bermain gitar?', ['毎日 朝', '毎日 夜', '土曜日 だけ', '日曜日 の 朝'], 1, 'tersurat: waktu',
 [('Cerita menyebut malam hari, bukan pagi.', '朝 ごはん を 食べます 。', 'Aku makan pagi.'),
  ('Kalimat kedua: “毎日 夜 に ギター を ひきます”. Jadi {毎日 夜}.', '毎日 夜 に ひきます 。', 'Setiap malam aku bermain.'),
  ('{土曜日} hanya hari kedatangan Kenta minggu lalu, bukan jadwal gitar.', '土曜日 に 友だち が 来ました 。', 'Hari Sabtu temanku datang.'),
  ('Hari Minggu pagi adalah cerita 1 (taman), bukan cerita ini.', '日曜日 の 朝 、 公園 へ 行きます 。', 'Minggu pagi aku pergi ke taman.')],
 'Jawaban benar: {毎日 夜}. {毎日} (mainichi) = setiap hari, {夜} (yoru) = malam, {に} menandai waktu.', ('毎日 夜 に 本 を 読みます 。', 'Setiap malam aku membaca buku.'),
 ['{に} (ni) menandai waktu tertentu: {夜 に}.', '{毎日} tidak memakai {に}.'])
q('けんた さん は 何 が 上手 です か 。', 'Apa yang Kenta pandai?', ['ギター', 'ピアノ', '歌', '料理'], 1, 'tersurat: kemampuan teman',
 [('Gitar adalah alat yang dimainkan penutur, yang masih kurang pandai.', 'ぼく は ギター を ひきます 。', 'Aku bermain gitar.'),
  ('Kalimat kelima: “けんた さん は ピアノ が 上手 です”. Jadi {ピアノ}.', 'ピアノ が 上手 です 。', 'Dia pandai piano.'),
  ('Mereka menyanyi bersama, tetapi cerita tidak berkata Kenta pandai menyanyi.', '歌 を 歌います 。', 'Aku menyanyikan lagu.'),
  ('{料理} tidak disebut dalam cerita ini.', '料理 を 作ります 。', 'Aku memasak.')],
 'Jawaban benar: {ピアノ}. Kemampuan: {～ が 上手 です} = pandai ~; lawannya {下手} (heta).', ('母 は 料理 が 上手 です 。', 'Ibuku pandai memasak.'),
 ['{上手} (jouzu) = pandai; {下手} (heta) = kurang pandai.', '{が} menandai hal yang dikuasai.'])
q('来月 二人 は 何 を します か 。', 'Apa yang akan dilakukan keduanya bulan depan?', ['映画 を 見ます', '旅行 を します', '公園 の コンサート に 出ます', '店 で ギター を 買います'], 2, 'tersurat: rencana',
 [('Menonton film tidak disebut dalam cerita ini.', '映画 を 見ます 。', 'Aku menonton film.'),
  ('Perjalanan tidak disebut dalam cerita ini.', '旅行 を します 。', 'Aku bepergian.'),
  ('Kalimat terakhir: “来月 、 二人 は 公園 の コンサート に 出ます”. Jadi tampil di konser taman.', 'コンサート に 出ます 。', 'Aku tampil di konser.'),
  ('Membeli gitar tidak disebut; penutur sudah punya gitar.', 'ギター を 買います 。', 'Aku membeli gitar.')],
 'Jawaban benar: tampil di konser di taman. {来月} (raigetsu) = bulan depan.', ('来月 、 私 は 公園 の コンサート に 出ます 。', 'Bulan depan aku tampil di konser di taman.'),
 ['{来月} bulan depan, {来週} minggu depan, {先週} minggu lalu.', '{に 出ます} (ni demasu) = tampil/ikut serta di ~.'])
q('ぼく は ギター を どう 思って います か 。', 'Bagaimana pandangan penutur tentang gitarnya?', ['もう 上手 だ', 'もっと 上手 に なりたい', 'きらい だ', 'もう やめたい'], 1, 'tersirat: perasaan',
 [('Penutur berkata “まだ 下手” (masih kurang pandai), jadi tidak mungkin ia merasa sudah pandai.', 'ギター が 上手 です 。', 'Aku pandai gitar.'),
  ('Ia berlatih setiap malam dan bilang “まだ 下手”. Itu tanda ia ingin menjadi lebih pandai (tidak diucapkan langsung).', '毎日 ひきます 。', 'Setiap hari aku bermain.'),
  ('Ia suka musik dan berlatih setiap hari; tidak mungkin ia benci gitar.', '音楽 が 好き です 。', 'Aku suka musik.'),
  ('Tidak ada tanda ia ingin berhenti; justru ia tampil di konser.', 'コンサート に 出ます 。', 'Aku tampil di konser.')],
 'Jawaban benar: ingin lebih pandai. Penutur tidak berkata “aku ingin lebih pandai”, tapi “まだ 下手” + latihan setiap hari menunjukkannya.', ('まだ 下手 です 。 毎日 ひきます 。', 'Aku masih kurang pandai. Aku bermain setiap hari.'),
 ['Soal tersirat: gabungkan kata {まだ} (masih/belum) dengan kebiasaannya.', '{もっと} = lebih (banyak).'])
q('先週 の 土曜日 、 二人 は どうして いっしょ に ひきました か 。', 'Mengapa pada Sabtu lalu keduanya bermain bersama?', ['来月 の コンサート の れんしゅう を する ため', '映画 を 見る ため', '店 に 行く ため', 'ごはん を 作る ため'], 0, 'tersirat: tujuan',
 [('Cerita menyebut konser bulan depan. Memainkan piano dan gitar bersama = latihan untuk konser (tidak diucapkan langsung).', 'コンサート の れんしゅう を します 。', 'Aku berlatih untuk konser.'),
  ('Tidak ada film dalam cerita ini.', '映画 を 見ます 。', 'Aku menonton film.'),
  ('Kenta datang ke rumah penutur, bukan ke toko.', '友だち が 家 に 来ました 。', 'Temanku datang ke rumah.'),
  ('Memasak tidak disebut dalam cerita ini.', 'ごはん を 作ります 。', 'Aku membuat makanan.')],
 'Jawaban benar: latihan untuk konser bulan depan. Alasannya tidak diucapkan, tetapi “二人 で 歌 を 歌いました” dan “来月 、 二人 は ～ コンサート に 出ます” saling terhubung.', ('コンサート の れんしゅう を します 。', 'Aku berlatih untuk konser.'),
 ['Soal tersirat: hubungkan kegiatan lampau dengan rencana masa depan.', '{ため に} = untuk tujuan ~.'])

# ===== Cerita 3: masak untuk ayah
q('来週 の 木曜日 は 何 の 日 です か 。', 'Hari Kamis minggu depan adalah hari apa?', ['母 の たんじょうび', '父 の たんじょうび', 'わたし の たんじょうび', 'やすみ の 日'], 1, 'tersurat: hari penting',
 [('Yang berulang tahun adalah ayah, bukan ibu.', '母 は 料理 が 上手 です 。', 'Ibu pandai memasak.'),
  ('Kalimat pertama: “来週 の 木曜日 は 父 の たんじょうび です”. Jadi {父 の たんじょうび}.', '父 の たんじょうび です 。', 'Ulang tahun ayah.'),
  ('Ulang tahun penutur tidak disebut.', 'わたし の たんじょうび です 。', 'Ulang tahunku.'),
  ('Cerita tidak menyebut hari libur.', '木曜日 は やすみ です 。', 'Kamis libur.')],
 'Jawaban benar: ulang tahun ayah. {父} (chichi) = ayahku, {母} (haha) = ibuku (untuk keluarga sendiri).', ('日曜日 は 母 の たんじょうび です 。', 'Hari Minggu ulang tahun ibuku.'),
 ['{父} ayahku, {母} ibuku; {お父さん} ayah orang lain.', '{来週} = minggu depan.'])
q('二人 は スーパー で 何 を 買います か 。', 'Apa yang dibeli keduanya di supermarket?', ['肉 と 卵', '魚 と 野菜', 'カレー と ごはん', '花 と ケーキ'], 1, 'tersurat: belanjaan',
 [('Daging dan telur tidak disebut dalam cerita ini.', '肉 を 買います 。', 'Aku membeli daging.'),
  ('Kalimat keempat: “魚 と 野菜 を 買います”. Jadi {魚 と 野菜} (sakana to yasai).', '魚 と 野菜 を 買います 。', 'Aku membeli ikan dan sayuran.'),
  ('Kari dan nasi bukan belanjaan di cerita ini.', 'カレー を 作ります 。', 'Aku membuat kari.'),
  ('Bunga dan kue tidak disebut; bunga ada di cerita taman.', '花 を 見ます 。', 'Aku melihat bunga.')],
 'Jawaban benar: {魚 と 野菜}. {と} (to) = dan; {を} menandai barang yang dibeli.', ('スーパー で 野菜 を 買います 。', 'Di supermarket aku membeli sayuran.'),
 ['{と} (to) menghubungkan benda: {魚 と 野菜}.', '{を 買います} = membeli ~.'])
q('料理 が 上手 な の は だれ です か 。', 'Siapa yang pandai memasak?', ['私', '父', '母', '友だち'], 2, 'tersurat: kemampuan',
 [('Penutur justru berkata “まだ 上手 じゃ ありません”.', '私 は まだ 下手 です 。', 'Aku masih kurang pandai.'),
  ('Ayah hanya orang yang diberi masakan; kemampuannya tidak disebut.', '父 の たんじょうび です 。', 'Ulang tahun ayah.'),
  ('Kalimat keenam: “母 は 料理 が とても 上手 です”. Jadi {母}.', '母 は 上手 です 。', 'Ibu pandai.'),
  ('Teman tidak muncul dalam cerita ini.', '友だち と 食べます 。', 'Aku makan bersama teman.')],
 'Jawaban benar: ibu. {とても 上手} = sangat pandai.', ('母 は 料理 が とても 上手 です 。', 'Ibuku sangat pandai memasak.'),
 ['{とても} = sangat, ditaruh sebelum kata sifat.', 'Bandingkan: {上手 じゃ ありません} = belum pandai.'])
q('私 は どうして 母 と 料理 の れんしゅう を します か 。', 'Mengapa penutur berlatih memasak bersama ibu?', ['木曜日 に ひとり で 作る から', '母 が やすみ だ から', '父 が 料理 を 教える から', '学校 の しゅくだい だ から'], 0, 'tersirat: tujuan',
 [('Hari Kamis ia akan memasak sendirian untuk ayah. Karena belum pandai, ia berlatih dulu (tujuan tidak diucapkan langsung).', '木曜日 に 一人 で 作ります 。', 'Hari Kamis aku memasak sendiri.'),
  ('Tidak disebut ibu libur; tidak relevan dengan latihan.', '母 は 家 に います 。', 'Ibu ada di rumah.'),
  ('Ayah adalah orang yang akan diberi masakan, bukan pengajar.', '父 は 料理 を 食べます 。', 'Ayah makan masakan.'),
  ('PR sekolah tidak disebut dalam cerita ini.', '学校 へ 行きます 。', 'Aku pergi ke sekolah.')],
 'Jawaban benar: karena Kamis ia memasak sendirian. Cerita tidak berkata “latihan untuk Kamis”, tetapi “まだ 上手 じゃ ありません” dan kalimat terakhir saling menjelaskan.', ('一人 で 作ります 。 だから れんしゅう します 。', 'Aku membuat sendiri. Karena itu aku berlatih.'),
 ['Soal tersirat: hubungkan kekurangan (belum pandai) dengan rencana (memasak sendiri).', '{一人 で} = sendirian.'])
q('母 は どんな 人 です か 。', 'Ibu orang yang seperti apa?', ['すぐ おこる 人', 'ゆっくり おしえる 人', 'いそがしい 人', '料理 が きらい な 人'], 1, 'tersirat: sifat',
 [('Ibu berkata dengan lembut “ゆっくり 切って ね”; tidak ada tanda ia pemarah.', 'ゆっくり 切って ね 。', 'Potongnya pelan-pelan, ya.'),
  ('Ibu menyuruh “ゆっくり” (pelan-pelan) dan mau berlatih bersama. Itu ciri orang yang sabar mengajar (tidak diucapkan langsung).', 'ゆっくり 切って ください 。', 'Tolong potong pelan-pelan.'),
  ('Ibu punya waktu berlatih bersama; tidak ada tanda ia sibuk.', '今日 は いそがしい です 。', 'Hari ini aku sibuk.'),
  ('Ibu justru pandai memasak.', '母 は 料理 が 上手 です 。', 'Ibu pandai memasak.')],
 'Jawaban benar: orang yang mengajar dengan sabar. Ibu tidak berkata “aku sabar”, tetapi “ゆっくり 切って ね” (nada lembut) menunjukkannya.', ('ゆっくり 切って ね 。', 'Potongnya pelan-pelan, ya.'),
 ['Soal tersirat: simpulkan sifat dari cara bicara.', '{ゆっくり} = pelan-pelan.'])

# ===== Dialog 1-5
q('二人 は どこ で 会います か 。', 'Di mana keduanya akan bertemu?', ['えき の 前', '映画館 の 前', '公園', '友だち の 家'], 1, 'tersurat: tempat',
 [('Stasiun tidak disebut dalam dialog ini.', 'えき の 前 で 会います 。', 'Bertemu di depan stasiun.'),
  ('Perempuan berkata “二時 に 映画館 の 前 で 会いましょう”. Jadi {映画館 の 前}.', '映画館 の 前 で 会いましょう 。', 'Ayo bertemu di depan bioskop.'),
  ('Taman bukan tempat bertemu dalam dialog ini.', '公園 へ 行きます 。', 'Aku pergi ke taman.'),
  ('Rumah teman tidak disebut.', '友だち の 家 へ 行きます 。', 'Aku pergi ke rumah teman.')],
 'Jawaban benar: {映画館 の 前}. {会いましょう} = “ayo bertemu”; tempat ditandai {で}.', ('えき の 前 で 会いましょう 。', 'Ayo bertemu di depan stasiun.'),
 ['{～ ましょう} = ajakan “ayo ~”; {～ ませんか} = “mau ~?”.', '{映画館} (eigakan) = bioskop.'])
q('お客さん は この ギター を 買います か 。', 'Apakah pelanggan akan membeli gitar ini?', ['はい 、 今日 買います', 'いいえ 、 高い から また 来ます', 'いいえ 、 好き じゃ ない から', 'はい 、 友だち に あげます'], 1, 'tersirat: keputusan',
 [('Ia berkata “また 来ます” (akan datang lagi), artinya belum membeli hari ini.', '今日 買います 。', 'Hari ini aku beli.'),
  ('“ちょっと 高い です ね” + “また 来ます” = harganya kurang cocok, ia belum membeli (tidak diucapkan langsung).', '高い です ね 。 また 来ます 。', 'Mahal, ya. Aku datang lagi.'),
  ('Ia tidak berkata tidak suka; justru ia menanyakan harga.', 'ギター が 好き です 。', 'Aku suka gitar.'),
  ('Memberi hadiah ke teman tidak disebut.', '友だち に あげます 。', 'Aku memberikannya ke teman.')],
 'Jawaban benar: tidak membeli sekarang karena mahal. Ia tidak berkata “tidak beli”, tapi “ちょっと 高い です ね。 また 来ます”.', ('ちょっと 高い です 。 また 来ます 。', 'Agak mahal. Aku datang lagi.'),
 ['Soal tersirat: perhatikan {また 来ます} = “datang lagi” (belum membeli).', '{高い} (takai) = mahal; lawannya {安い} (yasui).'])
q('男の子 は 料理 が 好き です か 。', 'Apakah anak laki-laki suka memasak?', ['はい 、 好き です', 'いいえ 、 きらい です', 'いいえ 、 見る だけ です', 'いいえ 、 下手 だ から'], 0, 'tersirat: kesimpulan',
 [('Ia menawarkan diri membantu (“ぼく も 手伝います”) dan menanyakan apa yang harus dipotong. Ini tanda ia mau memasak, jadi suka.', 'ぼく も 手伝います 。', 'Aku juga membantu.'),
  ('Ia tidak menolak; ia menawarkan bantuan.', '手伝います 。', 'Aku membantu.'),
  ('Ia tidak hanya melihat; ia mau memotong sayuran. Jadi “hanya melihat” tidak cocok.', '野菜 を 切ります 。', 'Aku memotong sayuran.'),
  ('Tidak ada yang berkata ia kurang pandai.', '下手 じゃ ありません 。', 'Aku tidak kurang pandai.')],
 'Jawaban benar: suka memasak. Anak itu tidak berkata “suka”, tetapi mau membantu dan bertanya “何 を 切ります か”.', ('ぼく も 手伝います 。', 'Aku juga membantu.'),
 ['Soal tersirat: tawaran bantuan = tanda mau melakukan.', '{手伝います} (tetsudaimasu) = membantu.'])
q('男の人 は いつ およぎます か 。', 'Kapan laki-laki berenang?', ['毎日', '毎週 土曜日', '来週 の 土曜日', '毎週 日曜日'], 1, 'tersurat: jadwal',
 [('Ia menolak: “毎日 じゃ ありません”.', '毎日 およぎます 。', 'Aku berenang setiap hari.'),
  ('Ia berkata “毎週 土曜日 だけ です”. Jadi {毎週 土曜日}.', '毎週 土曜日 に およぎます 。', 'Setiap Sabtu aku berenang.'),
  ('{来週 の 土曜日} adalah jadwal perempuan itu datang, bukan jadwal rutin laki-laki.', '来週 の 土曜日 に 来ます 。', 'Aku datang Sabtu depan.'),
  ('Hari Minggu tidak disebut.', '日曜日 に およぎます 。', 'Hari Minggu aku berenang.')],
 'Jawaban benar: {毎週 土曜日}. {だけ} (dake) = hanya.', ('毎週 日曜日 だけ およぎます 。', 'Aku berenang hanya setiap hari Minggu.'),
 ['{だけ} = hanya: {土曜日 だけ}.', '{毎日} setiap hari, {毎週} setiap minggu.'])
q('男の人 は 歌 が 上手 です か 。', 'Apakah laki-laki pandai menyanyi?', ['はい 、 とても 上手 です', 'いいえ 、 好き じゃ ありません', 'いいえ 、 下手 です が 好き です', 'はい 、 でも 好き じゃ ありません'], 2, 'tersurat: kemampuan dan perasaan',
 [('Ia berkata “下手” (kurang pandai), bukan pandai.', '上手 です 。', 'Aku pandai.'),
  ('Ia berkata “好き です”, jadi ia suka menyanyi.', '歌 が 好き です 。', 'Aku suka menyanyi.'),
  ('Ia berkata “はい 、 好き です 。 でも 下手 です”. Jadi suka tetapi kurang pandai: {下手 です が 好き です}.', '好き です が 下手 です 。', 'Suka tapi kurang pandai.'),
  ('Ia tidak pandai dan suka; bukan pandai dan tidak suka.', '上手 です が 好き じゃ ありません 。', 'Pandai tapi tidak suka.')],
 'Jawaban benar: kurang pandai tetapi suka. {でも} (demo) = tetapi.', ('歌 は 好き です が 下手 です 。', 'Aku suka lagu tapi kurang pandai.'),
 ['{でも} = tetapi (awal kalimat); {が} di tengah kalimat juga bisa berarti “tetapi”.', '{下手} (heta) = kurang pandai.'])
