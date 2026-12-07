"""Data Listening-16 (Jepang JLPT N5, Selasa 8 Des 2026): 3 cerita x 5 soal + 5 dialog singkat x 1 soal = 20 soal. Tema makan dan minum, tempat beda-beda."""
import re
import ja1208_lib as L
from ja1208_lib import Sent, auto_tr, rich

L.LEX.update({
 '九十円': 'きゅうじゅうえん', '四つ': 'よっつ',
 '場所': 'ばしょ',
 '買いません': 'かいません', '昨日': 'きのう', '四十分': 'よんじゅっぷん', '十分': 'じゅっぷん', '二十分': 'にじゅっぷん', '五分': 'ごふん', '時間': 'じかん', '高くて': 'たかくて', '安くて': 'やすくて', 'お金': 'おかね', '作る': 'つくる', '何分': 'なんぷん', '楽しい': 'たのしい', '言う': 'いう', '食べる': 'たべる', '休み': 'やすみ', '思います': 'おもいます', '言いました': 'いいました', '来ない': 'こない', '一日': 'いちにち', '出す': 'だす',
 '私': 'わたし', '日曜日': 'にちようび', '友だち': 'ともだち', '行きます': 'いきます', '駅': 'えき', '前': 'まえ', '食べます': 'たべます', '飲みます': 'のみます',
 'お茶': 'おちゃ', '七百円': 'ななひゃくえん', '二百円': 'にひゃくえん', '九百円': 'きゅうひゃくえん', '千円': 'せんえん', '安い': 'やすい', '高い': 'たかい', '見ます': 'みます',
 '言います': 'いいます', '水': 'みず', '家': 'いえ', '公園': 'こうえん', '中': 'なか', '会社員': 'かいしゃいん', '夜': 'よる', '十一時': 'じゅういちじ', '九時': 'くじ', '十時': 'じゅうじ',
 '十二時': 'じゅうにじ', '仕事': 'しごと', '買います': 'かいます', '二つ': 'ふたつ', '一つ': 'ひとつ', '百五十円': 'ひゃくごじゅうえん', '百円': 'ひゃくえん', '出します': 'だします',
 '店': 'みせ', '人': 'ひと', '六百円': 'ろっぴゃくえん', '四百円': 'よんひゃくえん', '五百円': 'ごひゃくえん', '七': 'なな', '朝': 'あさ', '早い': 'はやい', '入れます': 'いれます',
 '今日': 'きょう', '雨': 'あめ', '近く': 'ちかく', '待ちます': 'まちます', '来ます': 'きます', '来ません': 'きません', '電話': 'でんわ', '二時': 'にじ', '三十分': 'さんじゅっぷん',
 '三百五十円': 'さんびゃくごじゅうえん', '四百円': 'よんひゃくえん', '一': 'いち', '三': 'さん', '六': 'ろく', '食べません': 'たべません', '飲みません': 'のみません',
 '今': 'いま', '忙しい': 'いそがしい', '好き': 'すき', '嫌い': 'きらい', '大きい': 'おおきい', '小さい': 'ちいさい', '人': 'ひと', '多い': 'おおい', '店の人': 'みせのひと',
 '昼': 'ひる', '夜中': 'よなか', '明日': 'あした', '作ります': 'つくります', '三十円': 'さんじゅうえん', '百八十円': 'ひゃくはちじゅうえん', '百二十円': 'ひゃくにじゅうえん',
 '四千円': 'よんせんえん', '五十円': 'ごじゅうえん', '六つ': 'むっつ', '三つ': 'みっつ', '男': 'おとこ', '女': 'おんな', '男の人': 'おとこのひと', '女の人': 'おんなのひと',
 '土曜日': 'どようび', '時': 'じ', '分': 'ふん', '何': 'なに', '何時': 'なんじ', '円': 'えん', '三百円': 'さんびゃくえん', '牛乳': 'ぎゅうにゅう', '魚': 'さかな', '肉': 'にく',
 '卵': 'たまご', '飲み物': 'のみもの', '食べ物': 'たべもの', '百': 'ひゃく', '四': 'よん', '五': 'ご', '二': 'に', '八': 'はち', '九': 'きゅう', '十': 'じゅう',
 '買い物': 'かいもの', '行きません': 'いきません', '見ません': 'みません', '朝ごはん': 'あさごはん', '晩ごはん': 'ばんごはん', '昼ごはん': 'ひるごはん', '手': 'て', 'お客さん': 'おきゃくさん', '洗って': 'あらって', '今夜': 'こんや',
 '父': 'ちち', '母': 'はは', '先': 'さき', '後': 'あと', '少し': 'すこし', '本': 'ほん', '東京': 'とうきょう', '日本': 'にほん', '日': 'ひ', '二人': 'ふたり', '一人': 'ひとり',
 '五円': 'ごえん', '十円': 'じゅうえん', '百五十': 'ひゃくごじゅう', '千五百円': 'せんごひゃくえん', '三千円': 'さんぜんえん', '二千円': 'にせんえん', '八百円': 'はっぴゃくえん',
 '四百五十円': 'よんひゃくごじゅうえん', '二百五十円': 'にひゃくごじゅうえん', '二百五十': 'にひゃくごじゅう', '半': 'はん', '電車': 'でんしゃ', '会社': 'かいしゃ', '食べます': 'たべます',
 '飲みます': 'のみます', '同じ': 'おなじ', '手伝います': 'てつだいます', '話します': 'はなします', '聞きます': 'ききます', '読みます': 'よみます', '書きます': 'かきます',
 '好きです': 'すきです', '右': 'みぎ', '左': 'ひだり', '上': 'うえ', '下': 'した', '外': 'そと', '店員': 'てんいん', '冷たい': 'つめたい', '熱い': 'あつい', '暑い': 'あつい',
 '安く': 'やすく', '高く': 'たかく', '来て': 'きて', '来ます': 'きます', '作って': 'つくって', '終わります': 'おわります', '来週': 'らいしゅう', '毎日': 'まいにち',
 '百円玉': 'ひゃくえんだま', '買って': 'かって', '買えます': 'かえます', '食べて': 'たべて', '飲んで': 'のんで', '待って': 'まって', '洗って': 'あらって', '洗います': 'あらいます',
})
PL = L.PLAIN
# warna tetap kata kunci kelas (sama di semua baris)
L.FIX.update({'食べます': 1, '飲みます': 2, 'ラーメン': 3, 'お茶': 4, 'カレー': 5, 'コーヒー': 6, 'おにぎり': 7, 'ケーキ': 1, '買います': 2, 'ください': 5, 'レストラン': 6, 'コンビニ': 4, 'カフェ': 7})
S = Sent

L.GLOSS.update({
 '私': ['aku', 'saya'], '友だち': ['temanku', 'teman'], '行きます': ['pergi'], '来ます': ['datang'], '来ません': ['belum datang', 'tidak datang'], '駅': ['stasiun'], '前': ['depan'],
 '食べます': ['makan', 'memakan'], '飲みます': ['minum'], 'お茶': ['teh'], 'コーヒー': ['kopi'], 'カレー': ['kari'], 'ラーメン': ['ramen'], 'おにぎり': ['onigiri', 'nasi kepal'],
 '水': ['air'], 'ケーキ': ['kue'], 'ジュース': ['jus'], 'パン': ['roti'], 'ごはん': ['nasi', 'makan'], 'レストラン': ['restoran'], 'コンビニ': ['minimarket', 'konbini'], 'カフェ': ['kafe'],
 '日曜日': ['hari Minggu'], '今日': ['hari ini'], '明日': ['besok'], '朝': ['pagi'], '夜': ['malam'], '雨': ['hujan'], '安い': ['murah'], '高い': ['mahal'],
 '買います': ['membeli', 'beli', 'dibeli'], '言います': ['berkata', 'bilang', 'mengatakan'], '見ます': ['melihat', 'melirik'], 'ください': ['tolong', 'minta'],
 'おいしい': ['enak', 'lezat'], 'とても': ['sekali', 'sangat'], '会社員': ['karyawan'], '仕事': ['pekerjaan', 'kerja'], '千円': ['seribu yen'], 'おつり': ['kembalian'],
 '電話': ['telepon', 'menelepon'], '待ちます': ['menunggu'], '近く': ['dekat'], '二つ': ['dua'], '一つ': ['satu'], '店の人': ['pelayan', 'penjual'], '店': ['toko', 'kedai'],
 '家': ['rumah'], '今': ['sekarang'], '早い': ['pagi-pagi', 'cepat'], '忙しい': ['sibuk'], '作ります': ['membuat', 'memasak', 'buat'], '卵': ['telur'], '時': ['jam'],
 'まだ': ['belum'], '少し': ['sedikit', 'agak'], 'あります': ['ada'], 'ありません': ['tidak ada'], '中': ['dalam'], '公園': ['taman'], '多い': ['banyak', 'ramai'],
 '好き': ['suka'], '嫌い': ['tidak suka', 'benci'], '二人': ['berdua'], '食べません': ['tidak makan'], '飲みません': ['tidak minum'],
})

# ---------- CERITA ----------
# (id, judul(JP dsl), judul (ID), spk, deskripsi, [(kalimat dsl, terjemahan)])
STORIES = [
 ('s1', 'レストラン で ひるごはん', 'Makan siang di restoran', 'f', 'Hari Minggu, makan siang di restoran dekat stasiun: pesanan, harga, dan pendapat penutur.', [
  ('日曜日 、 私 は 友だち と レストラン へ 行きます 。', 'Hari Minggu, aku pergi ke restoran bersama temanku.'),
  ('レストラン は 駅 の 前 に あります 。', 'Restorannya ada di depan stasiun.'),
  ('友だち は カレー を 食べます 。 コーヒー を 飲みます 。', 'Temanku makan kari dan minum kopi.'),
  ('私 は ラーメン を 食べます 。 お茶 を 飲みます 。', 'Aku makan ramen dan minum teh.'),
  ('ラーメン は 七百円 です 。 お茶 は 二百円 です 。', 'Ramen tujuh ratus yen. Teh dua ratus yen.'),
  ('私 は 「 安い です ね 。 」 と 言います 。', 'Aku bilang: “Murah ya.”'),
  ('友だち は 私 の ラーメン を 見ます 。', 'Temanku melihat ramenku.'),
  ('そして 「 私 も ラーメン を ひとつ ください 。 」 と 言います 。', 'Lalu dia berkata: “Aku juga, satu ramen, tolong.”'),
  ('ラーメン は とても おいしい です 。', 'Ramennya enak sekali.'),
 ]),
 ('s2', 'よる の コンビニ', 'Konbini di malam hari', 'm', 'Pulang kerja larut malam, mampir ke minimarket: belanja, uang kembalian, dan rencana besok.', [
  ('私 は 会社員 です 。', 'Aku seorang karyawan kantor.'),
  ('夜 十一時 、 仕事 の あと で コンビニ へ 行きます 。', 'Malam jam sebelas, sesudah kerja, aku pergi ke konbini.'),
  ('おにぎり を 二つ 買います 。 水 も 一つ 買います 。', 'Aku membeli dua onigiri. Aku juga membeli satu air.'),
  ('おにぎり は 一つ 百五十円 です 。 水 は 百円 です 。', 'Onigiri seratus lima puluh yen satu. Air seratus yen.'),
  ('私 は 千円 を 出します 。', 'Aku mengeluarkan seribu yen.'),
  ('店の人 は 「 おつり は 六百円 です 。 」 と 言います 。', 'Pelayan berkata: “Kembaliannya enam ratus yen.”'),
  ('私 は おにぎり を 一つ 食べます 。', 'Aku makan satu onigiri.'),
  ('明日 の 朝 は 早い です 。 もう 一つ は かばん に 入れます 。', 'Besok pagi harus bangun pagi-pagi. Satu lagi aku masukkan ke tas.'),
 ]),
 ('s3', 'あめ の カフェ', 'Kafe di hari hujan', 'f', 'Menunggu teman di kafe dekat stasiun saat hujan: pesanan, telepon, dan perasaan penutur.', [
  ('今日 は 雨 です 。', 'Hari ini hujan.'),
  ('私 は 駅 の 近く の カフェ で 友だち を 待ちます 。', 'Aku menunggu temanku di kafe dekat stasiun.'),
  ('友だち は まだ 来ません 。', 'Temanku belum datang.'),
  ('私 は 「 コーヒー を ひとつ ください 。 」 と 言います 。 ケーキ も ください 。', 'Aku bilang: “Satu kopi, tolong.” Kue juga, tolong.'),
  ('コーヒー は 三百五十円 です 。 ケーキ は 四百円 です 。', 'Kopi tiga ratus lima puluh yen. Kue empat ratus yen.'),
  ('二時 に 友だち から 電話 が 来ます 。', 'Jam dua, ada telepon dari temanku.'),
  ('「 ごめん ね 。 あと 三十分 かかります 。 」', '“Maaf ya. Masih butuh tiga puluh menit lagi.”'),
  ('私 は 「 いい です よ 。 ここ で ケーキ を 食べます 。 」 と 言います 。', 'Aku bilang: “Tidak apa-apa. Aku makan kue di sini.”'),
 ]),
]

# ---------- DIALOG ----------
# (id, judul (JP), judul ID, deskripsi, [(spk, nama JP/ID, kalimat dsl, terjemahan)])
DIALOGS = [
 ('d1', 'ホテル の あさごはん', 'Sarapan di hotel', 'Pelayan hotel menanyakan menu sarapan.', [
  ('f', 'ホテルの 人', 'おはようございます 。 ごはん と パン 、 どちら が いい です か 。', 'Selamat pagi. Nasi atau roti, mana yang Anda mau?'),
  ('m', 'お客さん', 'パン を おねがいします 。 コーヒー も ください 。', 'Roti, tolong. Kopi juga, tolong.'),
  ('f', 'ホテルの 人', 'はい 、 少し 待って ください 。', 'Baik, mohon tunggu sebentar.'),
 ]),
 ('d2', 'パーティー の ケーキ', 'Kue untuk pesta', 'Dua teman membicarakan kue untuk pesta besok.', [
  ('m', 'たけし', '明日 の パーティー の ケーキ は どう します か 。', 'Kue untuk pesta besok bagaimana?'),
  ('f', 'ゆみ', 'ケーキや の ケーキ は 四千円 です よ 。', 'Kue di toko kue empat ribu yen, lho.'),
  ('m', 'たけし', 'それ は 高い です ね 。', 'Itu mahal ya.'),
  ('f', 'ゆみ', 'じゃ 、 私 が 作ります 。', 'Kalau begitu, aku yang buat.'),
 ]),
 ('d3', 'いえ の ばんごはん', 'Makan malam di rumah', 'Istri memanggil suami untuk makan malam.', [
  ('f', 'つま', 'ごはん です よ 。 手 を 洗って ください 。', 'Waktunya makan. Tolong cuci tangan.'),
  ('m', 'おっと', 'はい 。 今日 の ごはん は 何 です か 。', 'Ya. Makan malam hari ini apa?'),
  ('f', 'つま', 'カレー です 。', 'Kari.'),
 ]),
 ('d4', 'やおや で たまご', 'Telur di pasar', 'Pembeli menanyakan harga telur di pasar.', [
  ('f', 'お客さん', 'すみません 。 たまご は いくら です か 。', 'Permisi. Telur harganya berapa?'),
  ('m', 'やおやの 人', 'ひとつ 三十円 です 。', 'Satu butir tiga puluh yen.'),
  ('f', 'お客さん', 'じゃ 、 四つ ください 。', 'Kalau begitu, empat butir, tolong.'),
 ]),
 ('d5', '駅 の じどうはんばいき', 'Mesin penjual minuman di stasiun', 'Dua teman di stasiun membeli jus dari mesin otomatis.', [
  ('f', 'まりこ', 'ジュース は 百五十円 です よ 。', 'Jusnya seratus lima puluh yen.'),
  ('m', 'けん', 'あ 、 百円 だけ あります 。', 'Aduh, aku cuma punya seratus yen.'),
  ('f', 'まりこ', '私 が 五十円 出します 。', 'Aku yang keluarkan lima puluh yen.'),
  ('m', 'けん', 'ありがとう 。', 'Terima kasih.'),
 ]),
]

# ---------- SOAL ----------
# dict(q, qtr, opts, ans, kind, why[4]=(alasan, contoh dsl, contoh tr), right, ex2=(dsl,tr), tips[2]); {…} = teks Jepang inline (diberi bacaan)
Q = []
def q(qd, qtr, opts, ans, kind, why, right, ex2, tips):
    Q.append(dict(q=qd, qtr=qtr, opts=opts, ans=ans, kind=kind, why=why, right=right, ex2=ex2, tips=tips))

# ===== Cerita 1: restoran
q('レストラン は どこ に あります か 。', 'Restorannya ada di mana?', ['家 の 前', '駅 の 前', '公園 の 中', '駅 の 中'], 1, 'tersurat: lokasi',
 [('Cerita tidak menyebut rumah. {家} (ie) berarti rumah; yang disebut adalah stasiun, bukan rumah.', '家 の 前 に 公園 が あります 。', 'Di depan rumah ada taman.'),
  ('Kalimat kedua menyebut restoran ada di depan stasiun, jadi {駅の前} (eki no mae) benar.', '駅 の 前 に コンビニ が あります 。', 'Di depan stasiun ada konbini.'),
  ('{公園} (kouen) = taman. Taman tidak disebut dalam cerita ini.', '公園 の 中 に カフェ が あります 。', 'Di dalam taman ada kafe.'),
  ('{中} (naka) = dalam. Restoran ada di depan stasiun, bukan di dalam stasiun.', '駅 の 中 に 店 が あります 。', 'Di dalam stasiun ada toko.')],
 'Jawaban benar: {駅の前}. Kalimat “レストラン は 駅 の 前 に あります” berarti restorannya ada di depan stasiun.', ('ホテル は 駅 の 前 に あります 。', 'Hotel ada di depan stasiun.'),
 ['Tempat benda berada ditandai {に} (ni) + {あります} (arimasu).', 'Dengar kata tempat sebelum {に}: {駅の前} = depan stasiun.'])
q('私 は 何 を 飲みます か 。', 'Aku minum apa?', ['コーヒー', 'ジュース', '水', 'お茶'], 3, 'tersurat: minuman',
 [('{コーヒー} (koohii) diminum oleh teman penutur, bukan penutur.', '友だち は コーヒー を 飲みます 。', 'Temanku minum kopi.'),
  ('{ジュース} (juusu) tidak disebut dalam cerita.', '私 は ジュース を 飲みます 。', 'Aku minum jus.'),
  ('{水} (mizu) = air putih. Penutur tidak memesan air putih.', '水 を ください 。', 'Tolong minta air.'),
  ('Penutur berkata “ラーメン を 食べます。 お茶 を 飲みます。” Jadi yang diminum adalah {お茶} (ocha).', '朝 、 お茶 を 飲みます 。', 'Pagi hari, aku minum teh.')],
 'Jawaban benar: {お茶}. Penutur makan ramen dan minum teh.', ('私 は お茶 を 飲みます 。', 'Aku minum teh.'),
 ['{飲みます} (nomimasu) dipakai untuk minuman; {食べます} (tabemasu) untuk makanan.', 'Perhatikan siapa yang minum: penutur ({私}) atau teman ({友だち}).'])
q('ラーメン と お茶 は ぜんぶ で いくら です か 。', 'Ramen dan teh jumlahnya berapa?', ['七百円', '八百円', '九百円', '二百円'], 2, 'tersurat: harga (dijumlahkan)',
 [('{七百円} (nanahyakuen) hanya harga ramen. Teh belum dihitung.', 'ラーメン は 七百円 です 。', 'Ramen tujuh ratus yen.'),
  ('{八百円} (happyakuen) salah hitung: 700 + 200 = 900, bukan 800.', '八百円 です 。', 'Delapan ratus yen.'),
  ('Ramen {七百円} + teh {二百円} = 900 yen = {九百円} (kyuuhyakuen).', 'お茶 は 二百円 です 。', 'Teh dua ratus yen.'),
  ('{二百円} (nihyakuen) hanya harga teh. Ramen belum dihitung.', 'お茶 は 二百円 です 。', 'Teh dua ratus yen.')],
 'Jawaban benar: {九百円}. 700 yen (ramen) + 200 yen (teh) = 900 yen.', ('カレー は 八百円 です 。', 'Kari delapan ratus yen.'),
 ['Catat tiap harga saat mendengar, lalu jumlahkan setelah audio selesai.', '{百} (hyaku) = ratus: {七百} (nanahyaku) 700, {九百} (kyuuhyaku) 900.'])
q('友だち は どうして ラーメン を ひとつ ください と 言いました か 。', 'Mengapa temanku meminta satu ramen?', ['カレー が きらい だ から', 'ラーメン が ほしく なった から', 'お金 が ない から', 'お茶 が 好き だ から'], 1, 'tersirat: alasan tidak diucapkan',
 [('Teman penutur sudah makan kari dan tidak pernah berkata tidak suka. Tidak ada petunjuk bahwa dia tidak suka kari.', 'カレー は 好き です 。', 'Aku suka kari.'),
  ('Teman melihat ramen penutur, lalu langsung memesan ramen juga. Kesimpulan: dia jadi ingin ramen karena ramen itu tampak enak.', 'ラーメン が ほしい です 。', 'Aku ingin ramen.'),
  ('Cerita tidak membahas uang teman. Dia justru menambah pesanan, jadi uang bukan masalah.', 'お金 が ありません 。', 'Aku tidak punya uang.'),
  ('Teh tidak ada hubungannya dengan permintaan ramen.', 'お茶 が 好き です 。', 'Aku suka teh.')],
 'Jawaban benar: teman ingin ramen juga. Urutan ceritanya: teman melihat ramen, lalu memesan ramen. Alasannya tidak disebut langsung, jadi harus disimpulkan.', ('私 は ケーキ が ほしい です 。', 'Aku ingin kue.'),
 ['Soal tersirat: cari urutan kejadian (melihat lalu memesan), bukan kalimat alasan.', '{ほしい} (hoshii) = ingin memiliki; {ほしくなる} = menjadi ingin.'])
q('この レストラン は どんな 店 です か 。', 'Restoran ini kedai yang seperti apa?', ['高くて おいしい', '安くて まずい', '安くて おいしい', '高くて まずい'], 2, 'tersirat: kesimpulan',
 [('Penutur berkata “安いですね” (murah ya), jadi bukan mahal.', 'この カレー は 高い です 。', 'Kari ini mahal.'),
  ('Penutur berkata ramennya {おいしい} (oishii) sekali, jadi tidak enak itu salah.', 'この ラーメン は まずい です 。', 'Ramen ini tidak enak.'),
  ('Harganya murah (700 yen dan 200 yen; penutur berkata {安い}) dan ramennya enak sekali. Jadi {安くておいしい}.', 'この コーヒー は 安くて おいしい です 。', 'Kopi ini murah dan enak.'),
  ('Mahal dan tidak enak bertentangan dengan dua pernyataan penutur.', 'あの 店 は 高くて まずい です 。', 'Kedai itu mahal dan tidak enak.')],
 'Jawaban benar: murah dan enak. Penutur menyebut “安いですね” dan “とても おいしいです”.', ('この ケーキ は 安くて おいしい です 。', 'Kue ini murah dan enak.'),
 ['Gabungkan dua informasi dari cerita: harga ({安い}) dan rasa ({おいしい}).', 'Adjektiva-i dihubungkan dengan {〜くて}: {安くて おいしい}.'])

# ===== Cerita 2: konbini malam
q('私 は 何時 に コンビニ へ 行きます か 。', 'Jam berapa aku pergi ke konbini?', ['九時', '十時', '十二時', '十一時'], 3, 'tersurat: jam',
 [('{九時} (kuji) tidak disebut. Cerita menyebut malam jam sebelas.', '九時 に 行きます 。', 'Aku pergi jam sembilan.'),
  ('{十時} (juuji) = jam sepuluh, bukan jam sebelas.', '十時 に 食べます 。', 'Aku makan jam sepuluh.'),
  ('{十二時} (juuniji) = jam dua belas. Itu bukan jam yang disebut.', '十二時 に 来ます 。', 'Aku datang jam dua belas.'),
  ('Penutur berkata “夜 十一時” (malam jam sebelas), jadi {十一時} (juuichiji).', '夜 十一時 に 行きます 。', 'Malam jam sebelas aku pergi.')],
 'Jawaban benar: {十一時}. Kalimat kedua: “夜 十一時、仕事 の あとで コンビニ へ 行きます”.', ('朝 九時 に 会社 へ 行きます 。', 'Pagi jam sembilan aku pergi ke kantor.'),
 ['Angka jam: {十} (juu) 10, {十一} (juuichi) 11, {十二} (juuni) 12 + {時} (ji).', 'Jangan tertukar {じゅういちじ} dan {じゅうじ}.'])
q('私 は コンビニ で 何 を 買います か 。', 'Aku membeli apa di konbini?', ['おにぎり と 水', 'パン と お茶', 'ラーメン と 水', 'ケーキ と コーヒー'], 0, 'tersurat: barang belanjaan',
 [('Penutur membeli {おにぎり} dua buah dan {水} satu. Kata “おにぎり と 水” cocok dengan cerita.', 'おにぎり と 水 を 買います 。', 'Aku membeli onigiri dan air.'),
  ('{パン} (pan) dan {お茶} tidak disebut.', 'パン と お茶 を ください 。', 'Tolong roti dan teh.'),
  ('{ラーメン} tidak dibeli di konbini ini; ramen ada di cerita restoran.', '私 は ラーメン を 食べます 。', 'Aku makan ramen.'),
  ('{ケーキ} dan {コーヒー} muncul di cerita kafe, bukan cerita ini.', 'ケーキ と コーヒー を ください 。', 'Tolong kue dan kopi.')],
 'Jawaban benar: {おにぎり} dan {水}. Penutur membeli dua onigiri dan satu air.', ('コンビニ で パン を 買います 。', 'Aku membeli roti di konbini.'),
 ['{買います} (kaimasu) = membeli, dipakai dengan {を}.', 'Pesan dari tempat: tiap cerita punya tempat dan barang yang berbeda.'])
q('おつり は いくら です か 。', 'Kembaliannya berapa?', ['四百円', '五百円', '七百円', '六百円'], 3, 'tersurat: angka yang disebut langsung',
 [('{四百円} (yonhyakuen) adalah total belanja (150 + 150 + 100 = 400), bukan kembalian.', '四百円 です 。', 'Empat ratus yen.'),
  ('{五百円} (gohyakuen) tidak disebut oleh pelayan.', '五百円 です 。', 'Lima ratus yen.'),
  ('{七百円} (nanahyakuen) tidak disebut oleh pelayan.', '七百円 です 。', 'Tujuh ratus yen.'),
  ('Pelayan berkata “おつり は 六百円 です”: 1000 - 400 = 600. Jadi {六百円} (roppyakuen).', 'おつり は 六百円 です 。', 'Kembaliannya enam ratus yen.')],
 'Jawaban benar: {六百円}. Pelayan menyebutnya langsung, dan hitungannya cocok: 1000 yen - 400 yen = 600 yen.', ('おつり は 五百円 です 。', 'Kembaliannya lima ratus yen.'),
 ['Angka yang ditanyakan biasanya disebut oleh pelayan, bukan penutur.', '{百} berubah bunyi: {六百} roppyaku, {三百} sanbyaku, {八百} happyaku.'])
q('もう 一つ の おにぎり は いつ 食べます か 。', 'Kapan onigiri yang satu lagi dimakan?', ['今', '明日 の 朝', '昨日', '今夜'], 1, 'tersirat: rencana',
 [('Penutur sudah makan satu onigiri sekarang. Satu lagi dimasukkan ke tas, jadi tidak dimakan sekarang.', '今 、 食べます 。', 'Sekarang aku makan.'),
  ('Penutur berkata besok pagi harus berangkat pagi-pagi, lalu memasukkan onigiri ke tas. Kesimpulannya: onigiri itu untuk sarapan besok.', '明日 の 朝 は 早い です 。', 'Besok pagi harus bangun pagi-pagi.'),
  ('{昨日} (kinou) = kemarin. Cerita tidak membicarakan kemarin.', '昨日 は 雨 でした 。', 'Kemarin hujan.'),
  ('Malam ini penutur sudah makan satu onigiri; yang satu lagi disimpan untuk waktu lain.', '今夜 、 ラーメン を 食べます 。', 'Malam ini aku makan ramen.')],
 'Jawaban benar: besok pagi. Jam tidak disebut langsung, tapi “明日の朝は早い” dan “かばんに入れます” menunjukkan onigiri itu dibawa untuk besok.', ('明日 の 朝 、 コーヒー を 飲みます 。', 'Besok pagi, aku minum kopi.'),
 ['Soal tersirat: hubungkan dua kalimat (besok pagi sibuk + simpan di tas).', '{入れます} (iremasu) = memasukkan.'])
q('私 の 一日 は どう です か 。', 'Bagaimana hari penutur?', ['ひま', '忙しい', '楽しい 休み', 'あまり 仕事 が ない'], 1, 'tersirat: kesimpulan',
 [('Penutur pulang kerja jam sebelas malam dan besok harus berangkat pagi. Jadi bukan hari yang santai ({ひま} hima).', '今日 は ひま です 。', 'Hari ini aku senggang.'),
  ('Kerja sampai jam sebelas malam dan besok pagi harus berangkat pagi-pagi, jadi harinya {忙しい} (isogashii).', '今日 は 忙しい です 。', 'Hari ini aku sibuk.'),
  ('Penutur pulang dari {仕事} (shigoto), bukan sedang libur.', '日曜日 は 休み です 。', 'Hari Minggu libur.'),
  ('{あまり 仕事 が ない} (tidak banyak pekerjaan) bertentangan dengan jam pulang yang larut.', '今日 は 仕事 が あります 。', 'Hari ini ada pekerjaan.')],
 'Jawaban benar: sibuk. Penutur tidak berkata “sibuk”, tapi pulang kerja jam 11 malam dan besok pagi harus berangkat pagi.', ('私 は 毎日 忙しい です 。', 'Setiap hari aku sibuk.'),
 ['Soal tersirat: simpulkan dari jam dan rencana, bukan dari satu kata.', '{忙しい} (isogashii) = sibuk, lawannya {ひま} (hima).'])

# ===== Cerita 3: kafe hari hujan
q('私 は どこ で 友だち を 待ちます か 。', 'Aku menunggu temanku di mana?', ['駅 の 近く の カフェ', 'レストラン', '家', 'コンビニ'], 0, 'tersurat: tempat',
 [('Cerita menyebut {駅の近くのカフェ} (eki no chikaku no kafe), kafe dekat stasiun.', '駅 の 近く に カフェ が あります 。', 'Dekat stasiun ada kafe.'),
  ('{レストラン} ada di cerita pertama, bukan di cerita ini.', 'レストラン で ラーメン を 食べます 。', 'Aku makan ramen di restoran.'),
  ('Penutur sedang di luar, bukan di {家} (ie).', '家 で ごはん を 食べます 。', 'Aku makan di rumah.'),
  ('{コンビニ} muncul di cerita kedua, bukan di cerita ini.', 'コンビニ で 水 を 買います 。', 'Aku membeli air di konbini.')],
 'Jawaban benar: kafe dekat stasiun. Kalimat kedua: “駅 の 近く の カフェ で 友だち を 待ちます”.', ('駅 の 近く の カフェ で コーヒー を 飲みます 。', 'Aku minum kopi di kafe dekat stasiun.'),
 ['Tempat kegiatan ditandai {で} (de): {カフェ で 待ちます}.', '{近く} (chikaku) = dekat.'])
q('私 は 何 を ください と 言います か 。', 'Aku meminta apa?', ['コーヒー と ケーキ', 'お茶 と ケーキ', 'コーヒー と パン', 'ジュース と おにぎり'], 0, 'tersurat: pesanan',
 [('Penutur berkata “コーヒー を ひとつ ください” dan “ケーキ も ください”: {コーヒー} dan {ケーキ}.', 'コーヒー と ケーキ を ください 。', 'Tolong kopi dan kue.'),
  ('{お茶} (ocha) bukan pesanan penutur di cerita kafe.', 'お茶 を ひとつ ください 。', 'Tolong satu teh.'),
  ('{パン} (pan) tidak disebut.', 'パン を ひとつ ください 。', 'Tolong satu roti.'),
  ('{ジュース} dan {おにぎり} tidak disebut dalam cerita ini.', 'ジュース を ください 。', 'Tolong jus.')],
 'Jawaban benar: kopi dan kue.', ('お茶 と パン を ください 。', 'Tolong teh dan roti.'),
 ['{ください} (kudasai) = tolong beri; “〜 を ひとつ ください” = “minta satu ~”.', '{も} (mo) = juga: {ケーキ も} = kue juga.'])
q('友だち は 何分 あと に 来ます か 。', 'Teman akan datang berapa menit lagi?', ['十分', '二十分', '三十分', '四十分'], 2, 'tersurat: waktu',
 [('{十分} (juppun) = 10 menit. Temannya bilang tiga puluh menit.', '十分 かかります 。', 'Butuh sepuluh menit.'),
  ('{二十分} (nijuppun) = 20 menit, bukan 30.', '二十分 かかります 。', 'Butuh dua puluh menit.'),
  ('Teman berkata “あと 三十分 かかります”: {三十分} (sanjuppun).', 'あと 三十分 です 。', 'Tinggal tiga puluh menit lagi.'),
  ('{四十分} (yonjuppun) = 40 menit, bukan 30.', '四十分 かかります 。', 'Butuh empat puluh menit.')],
 'Jawaban benar: {三十分}. Teman berkata “あと 三十分 かかります”.', ('あと 五分 かかります 。', 'Butuh lima menit lagi.'),
 ['{分} dibaca {ふん} atau {ぷん}: {三十分} sanjuppun.', '{あと} (ato) = lagi/tersisa; {かかります} (kakarimasu) = memakan waktu.'])
q('友だち は どうして 電話 を しました か 。', 'Mengapa temanku menelepon?', ['ケーキ を 食べる ため', 'おくれる と 言う ため', 'もう 家 に いる から', '来ない と 言う ため'], 1, 'tersirat: tujuan telepon',
 [('Teman tidak membicarakan kue. Penutur yang akan makan kue.', 'ケーキ を 食べます 。', 'Aku makan kue.'),
  ('Teman minta maaf (“ごめん ね”) dan berkata butuh tiga puluh menit lagi. Tujuannya memberi tahu bahwa dia terlambat.', 'ごめん ね 。 あと 十分 かかります 。', 'Maaf ya. Butuh sepuluh menit lagi.'),
  ('Teman tidak di rumah; dia sedang menuju kafe.', '家 に います 。', 'Aku ada di rumah.'),
  ('Teman berkata butuh tiga puluh menit lagi, artinya dia tetap datang, bukan membatalkan.', '明日 は 来ません 。', 'Besok aku tidak datang.')],
 'Jawaban benar: memberi tahu bahwa dia terlambat. Kata “terlambat” tidak diucapkan, tetapi “ごめん ね” dan “あと 三十分 かかります” menunjukkannya.', ('すみません 。 少し 待って ください 。', 'Maaf. Tolong tunggu sebentar.'),
 ['{ごめん} (gomen) = maaf (santai); biasanya muncul saat terlambat.', 'Soal tersirat: tanyakan “apa tujuan orang ini bicara?”'])
q('私 は どう 思います か 。', 'Bagaimana perasaan penutur?', ['おこって いる', 'おこって いない', 'とても かなしい', 'ちょっと こわい'], 1, 'tersirat: perasaan',
 [('Penutur berkata “いい です よ” (tidak apa-apa), jadi tidak marah.', '私 は おこって います 。', 'Aku marah.'),
  ('“いい です よ” dan rencana makan kue sambil menunggu menunjukkan penutur tenang dan tidak marah.', 'いい です よ 。', 'Tidak apa-apa.'),
  ('Tidak ada tanda sedih di cerita.', 'かなしい です 。', 'Aku sedih.'),
  ('Tidak ada hal yang menakutkan dalam cerita.', 'こわい です 。', 'Aku takut.')],
 'Jawaban benar: tidak marah. Penutur berkata “いい です よ” dan memilih makan kue sambil menunggu.', ('いい です よ 。 ここ で 待ちます 。', 'Tidak apa-apa. Aku tunggu di sini.'),
 ['{いい です よ} (ii desu yo) = “tidak apa-apa”, tanda penutur santai.', 'Perhatikan nada dan kata penutup untuk menebak perasaan.'])

# ===== Dialog 1-5 (1 soal per dialog)
q('お客さん は 何 を おねがい しました か 。', 'Tamu hotel meminta apa?', ['ごはん と お茶', 'パン と コーヒー', 'パン と お茶', 'ごはん と コーヒー'], 1, 'tersurat: pesanan',
 [('Tamu tidak memilih {ごはん} (nasi); dia memilih roti.', 'ごはん を ください 。', 'Tolong nasi.'),
  ('Tamu berkata “パン を おねがいします。コーヒー も ください”: {パン} dan {コーヒー}.', 'パン と コーヒー を ください 。', 'Tolong roti dan kopi.'),
  ('Tamu meminta kopi, bukan {お茶} (teh).', 'お茶 を ください 。', 'Tolong teh.'),
  ('Tamu tidak memilih nasi; dia memilih roti.', 'ごはん と コーヒー を ください 。', 'Tolong nasi dan kopi.')],
 'Jawaban benar: roti dan kopi.', ('パン を おねがいします 。', 'Roti, tolong.'),
 ['{おねがいします} (onegaishimasu) = tolong / mohon.', '{どちら} (dochira) = yang mana (di antara dua).'])
q('女の人 は どうして ケーキ を 作ります か 。', 'Mengapa perempuan membuat kue sendiri?', ['ケーキ が 好き だ から', '時間 が ある から', 'ケーキや の ケーキ は 高い から', '友だち が 作る から'], 2, 'tersirat: alasan',
 [('Dia tidak berkata suka kue. Alasannya soal harga.', 'ケーキ が 好き です 。', 'Aku suka kue.'),
  ('Tidak ada pembicaraan soal waktu luang.', '時間 が あります 。', 'Aku punya waktu.'),
  ('Perempuan menyebut kue toko {四千円} dan laki-laki bilang {高い}; lalu dia berkata “私 が 作ります”. Jadi karena mahal.', 'この ケーキ は 高い です 。', 'Kue ini mahal.'),
  ('Perempuan sendiri yang akan membuat kue, bukan temannya.', '私 が 作ります 。', 'Aku yang membuat.')],
 'Jawaban benar: kue toko mahal. Alasan tidak diucapkan dengan “karena”, tetapi urutannya: harga 4000 yen, “mahal ya”, “kalau begitu aku buat”.', ('それ は 高い です ね 。 じゃ 、 買いません 。', 'Itu mahal ya. Kalau begitu, tidak jadi beli.'),
 ['{じゃ} (ja) = kalau begitu: tanda kesimpulan dari kalimat sebelumnya.', '{高い} (takai) = mahal / tinggi.'])
q('今日 の ばんごはん は 何 です か 。', 'Makan malam hari ini apa?', ['ラーメン', 'パン', 'カレー', 'おにぎり'], 2, 'tersurat: menu',
 [('{ラーメン} tidak disebut dalam dialog ini.', 'ラーメン を 食べます 。', 'Aku makan ramen.'),
  ('{パン} tidak disebut dalam dialog ini.', 'パン を 食べます 。', 'Aku makan roti.'),
  ('Istri menjawab “カレー です”.', 'カレー を 食べます 。', 'Aku makan kari.'),
  ('{おにぎり} tidak disebut dalam dialog ini.', 'おにぎり を 食べます 。', 'Aku makan onigiri.')],
 'Jawaban benar: {カレー}. Istri berkata “カレー です”.', ('今日 の ごはん は ラーメン です 。', 'Makan hari ini ramen.'),
 ['Pertanyaan “何 です か” (nan desu ka) dijawab dengan benda: “カレー です”.', '{今日} (kyou) = hari ini.'])
q('たまご は ぜんぶ で いくら です か 。', 'Telurnya jumlahnya berapa?', ['三十円', '九十円', '百二十円', '百八十円'], 2, 'tersirat: hitung (4 x 30 yen)',
 [('{三十円} (sanjuuen) hanya harga satu butir.', 'ひとつ 三十円 です 。', 'Satu butir tiga puluh yen.'),
  ('{九十円} (kyuujuuen) = 3 butir x 30. Pembeli minta empat butir, bukan tiga.', 'みっつ ください 。', 'Tolong tiga butir.'),
  ('Pembeli minta {四つ} (yottsu) = empat butir. 4 x 30 yen = 120 yen = {百二十円} (hyakunijuuen). Jumlahnya tidak disebut, harus dihitung.', '四つ ください 。', 'Tolong empat butir.'),
  ('{百八十円} (hyakuhachijuuen) = 6 butir x 30. Pembeli minta empat butir, bukan enam.', 'むっつ ください 。', 'Tolong enam butir.')],
 'Jawaban benar: {百二十円}. 30 yen x 4 butir = 120 yen.', ('三つ ください 。', 'Tolong tiga butir.'),
 ['Kalikan harga satuan dengan jumlah: {三十円} x {四つ} (yottsu).', 'Hitungan benda: {ひとつ}, {ふたつ}, {みっつ}, {よっつ}, {いつつ}, {むっつ}.'])
q('けん は ジュース を 買います か 。', 'Apakah Ken membeli jus?', ['買いません 。 お金 が ない', '買います 。 まりこ が 五十円 出す', '買いません 。 ジュース が きらい', '買います 。 百円 だけ で'], 1, 'tersirat: kesimpulan',
 [('Ken tidak membatalkan; Mariko menawarkan bantuan uang.', 'お金 が ありません 。', 'Aku tidak punya uang.'),
  ('Jus 150 yen, Ken hanya punya 100 yen, Mariko berkata “私 が 五十円 出します”, dan Ken berkata terima kasih. Jadi Ken membeli jus.', '百円 だけ あります 。', 'Aku cuma punya seratus yen.'),
  ('Tidak ada tanda Ken tidak suka jus.', 'ジュース が 好き です 。', 'Aku suka jus.'),
  ('Seratus yen saja tidak cukup untuk jus 150 yen.', '百五十円 です 。', 'Seratus lima puluh yen.')],
 'Jawaban benar: Ken membeli jus, dibantu Mariko. 100 yen + 50 yen = 150 yen.', ('私 が 百円 出します 。', 'Aku yang keluarkan seratus yen.'),
 ['{だけ} (dake) = hanya: {百円 だけ} = cuma seratus yen.', 'Hitung selisih: 150 - 100 = 50.'])
