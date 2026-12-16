"""Data Listening-30 (Jepang JLPT N5, Kamis 17 Des 2026): 3 cerita x 5 soal + 5 dialog singkat x 1 soal = 20 soal.
Tema: belanja di toko dan konbini (makan siang di konbini, beli kemeja di toko pakaian, dompet tertinggal di supermarket;
kios buah, toko sepatu, apotek, toko roti, toko oleh-oleh)."""
import re
import ja1208_lib as L
import ja1215_l_data as _OLD   # mengisi L.LEX dasar (kamus kanji->kana) yang sudah ada
from ja1208_lib import Sent, auto_tr, rich

L.FIX.clear(); L.GLOSS.clear()
L.LEX.update({
 '買います': 'かいます', '買いません': 'かいません', '買い物': 'かいもの', '売ります': 'うります', '店': 'みせ', '店 の 人': 'みせのひと', '安い': 'やすい', '高い': 'たかい', '財布': 'さいふ', 'お金': 'おかね',
 '円': 'えん', '千円': 'せんえん', '全部': 'ぜんぶ', '全部 で': 'ぜんぶで', '新しい': 'あたらしい', '古い': 'ふるい', '服': 'ふく', '靴': 'くつ', '色': 'いろ', '赤い': 'あかい', '青い': 'あおい', '白い': 'しろい',
 '欲しい': 'ほしい', '大きい': 'おおきい', '小さい': 'ちいさい', '袋': 'ふくろ', '弁当': 'べんとう', '出します': 'だします', '言います': 'いいます', '言って': 'いって', '町': 'まち', '行きました': 'いきました',
 '十二時': 'じゅうにじ', '日曜日': 'にちようび', '土曜日': 'どようび', '木曜日': 'もくようび', '夕方': 'ゆうがた', '母': 'はは', '肉': 'にく', '野菜': 'やさい', '魚': 'さかな', '卵': 'たまご', '家': 'いえ', '私': 'わたし',
 '一つ': 'ひとつ', '二つ': 'ふたつ', '三つ': 'みっつ', '本': 'ほん', '薬': 'くすり', '買って': 'かって', '同じ': 'おなじ', '値段': 'ねだん', '人形': 'にんぎょう', '忘れました': 'わすれました', '忘れません': 'わすれません',
 '払います': 'はらいます', '百円': 'ひゃくえん', '二百円': 'にひゃくえん', '三百円': 'さんびゃくえん', '四百円': 'よんひゃくえん', '五百円': 'ごひゃくえん', '六百円': 'ろっぴゃくえん', '八百円': 'はっぴゃくえん',
 '百三十円': 'ひゃくさんじゅうえん', '百五十円': 'ひゃくごじゅうえん', '二百六十円': 'にひゃくろくじゅうえん', '四百三十円': 'よんひゃくさんじゅうえん', '五百七十円': 'ごひゃくななじゅうえん',
 '二千円': 'にせんえん', '三千円': 'さんぜんえん', '四千円': 'よんせんえん', '五千円': 'ごせんえん', '千百円': 'せんひゃくえん', '三百五十円': 'さんびゃくごじゅうえん', '二百七十円': 'にひゃくななじゅうえん',
 '見ます': 'みます', '見ました': 'みました', '来ます': 'きます', '行きます': 'いきます', '友だち': 'ともだち', '今日': 'きょう', '時': 'じ', '今': 'いま', '私たち': 'わたしたち',
 '毎日': 'まいにち', '日': 'ひ', '一': 'いち', '二': 'に', '三': 'さん', '四': 'よん', '五': 'ご', '六': 'ろく', '七': 'なな', '八': 'はち', '九': 'きゅう', '十': 'じゅう', '百': 'ひゃく', '千': 'せん',
 '少し': 'すこし', '半': 'はん', '安く': 'やすく', '大きさ': 'おおきさ', '町': 'まち', '人': 'ひと', '何': 'なに', '何円': 'なんえん', '一番': 'いちばん', '果物': 'くだもの', '市場': 'いちば', '最初': 'さいしょ',
 '頭': 'あたま', '痛い': 'いたい', '食べます': 'たべます', '飲みます': 'のみます', '作ります': 'つくります', '家族': 'かぞく', '好き': 'すき', '父': 'ちち', '足りません': 'たりません',
 '買った': 'かった', '払いました': 'はらいました', '朝': 'あさ', '夜': 'よる', '水': 'みず', '中': 'なか', '前': 'まえ', '外': 'そと', '会社': 'かいしゃ', '電話': 'でんわ', '時間': 'じかん', '休み': 'やすみ', '言い': 'いい', '思います': 'おもいます',
})
PL = L.PLAIN
L.FIX.update({'買います': 1, '店': 2, '安い': 3, '高い': 4, 'お金': 5, '財布': 6, '円': 7, '全部': 1, '新しい': 2, '服': 3, '靴': 4, '色': 5, '赤い': 6, '青い': 7, '欲しい': 1, '大きい': 2, '小さい': 3,
              'おにぎり': 4, '弁当': 5, 'シャツ': 6, 'お茶': 7, '肉': 1, '野菜': 2, '母': 3, 'カレー': 4, 'りんご': 5, '薬': 6, 'パン': 7, 'おつり': 1, 'レジ': 2, '袋': 3})
S = Sent

L.GLOSS.update({
 '買います': ['membeli', 'beli', 'dibeli'], '買い物': ['belanja'], '店': ['toko'], '安い': ['murah'], '高い': ['mahal'], '財布': ['dompet'], 'お金': ['uang'], '円': ['yen'], '全部': ['semuanya', 'semua'],
 '新しい': ['baru'], '服': ['pakaian'], '靴': ['sepatu'], '色': ['warna'], '赤い': ['merah'], '青い': ['biru'], '欲しい': ['ingin', 'mau'], '大きい': ['besar', 'lebih besar'], '小さい': ['kecil'],
 'おにぎり': ['onigiri'], '弁当': ['bento'], 'シャツ': ['kemeja'], 'お茶': ['teh'], '肉': ['daging'], '野菜': ['sayuran', 'sayur'], '母': ['ibu', 'ibuku'], 'カレー': ['kari'], 'りんご': ['apel'],
 '薬': ['obat'], 'パン': ['roti'], 'おつり': ['kembalian', 'uang kembalian'], 'レジ': ['kasir'], '袋': ['kantong', 'tas plastik'], '二千円': ['2.000 yen', 'dua ribu yen'], 'コンビニ': ['konbini'],
 'スーパー': ['supermarket'], '私': ['aku', 'saya'], 'ぼく': ['aku'], '払います': ['membayar', 'bayar'], '値段': ['harga'], '同じ': ['sama'], '町': ['kota'],
})

# ---------- CERITA ----------
STORIES = [
 ('s1', 'コンビニ で ひる ごはん', 'Makan siang di konbini', 'f', 'Seorang pekerja membeli makan siang yang sama setiap hari di konbini dan menghitung uang kembaliannya.', [
  ('十二時 に 、 私 は コンビニ へ 行きます 。', 'Jam dua belas, aku pergi ke konbini.'),
  ('おにぎり は 一つ 百五十円 です 。', 'Onigiri harganya 150 yen per buah.'),
  ('弁当 は 五百円 です 。 でも 、 ちょっと 高い です 。', 'Bento 500 yen. Tapi agak mahal.'),
  ('私 は いつも おにぎり を 二つ と お茶 を 買います 。', 'Aku selalu membeli dua onigiri dan teh.'),
  ('お茶 は 百三十円 です 。', 'Tehnya 130 yen.'),
  ('全部 で 四百三十円 です 。', 'Semuanya 430 yen.'),
  ('私 は 千円 を 出します 。 店 の 人 は 「 おつり は 五百七十円 です 。 」 と 言います 。', 'Aku mengeluarkan 1.000 yen. Penjaga toko berkata: “Kembaliannya 570 yen.”'),
  ('私 は 「 ありがとう 。 袋 は いりません 。 」 と 言います 。', 'Aku berkata: “Terima kasih. Aku tidak perlu kantong.”'),
 ]),
 ('s2', '服 の 店', 'Membeli kemeja di toko pakaian', 'm', 'Seorang pria mencari kemeja baru di toko pakaian, membandingkan harga dan ukuran, lalu memilih satu.', [
  ('日曜日 に 、 ぼく は 町 の 服 の 店 へ 行きました 。', 'Hari Minggu, aku pergi ke toko pakaian di kota.'),
  ('新しい シャツ が 欲しい です 。', 'Aku ingin kemeja baru.'),
  ('赤い シャツ は 三千円 です 。 青い シャツ は 二千円 です 。', 'Kemeja merah 3.000 yen. Kemeja biru 2.000 yen.'),
  ('赤い 色 は きれい です が 、 ちょっと 高い です 。', 'Warna merahnya bagus, tapi agak mahal.'),
  ('青い シャツ は 安い です が 、 小さい です 。', 'Kemeja biru murah, tapi kecil.'),
  ('店 の 人 は 「 大きい シャツ も あります よ 。 同じ 値段 です 。 」 と 言います 。', 'Penjaga toko berkata: “Ada kemeja yang lebih besar juga. Harganya sama.”'),
  ('ぼく は 青い 大きい シャツ を 買います 。', 'Aku membeli kemeja biru yang lebih besar.'),
  ('ぼく は お金 を 出します 。 いい 買い物 でした 。', 'Aku mengeluarkan uang. Itu belanja yang bagus.'),
 ]),
 ('s3', 'スーパー で さいふ', 'Dompet tertinggal di supermarket', 'f', 'Seorang anak perempuan pergi berbelanja bersama ibunya dan baru sadar di kasir bahwa ia lupa membawa dompet.', [
  ('土曜日 の 夕方 、 私 は 母 と スーパー へ 行きました 。', 'Sabtu sore, aku pergi ke supermarket bersama ibu.'),
  ('今日 の ばんごはん は カレー です 。', 'Makan malam hari ini kari.'),
  ('肉 は 八百円 です 。 野菜 は 三百円 です 。', 'Dagingnya 800 yen. Sayurannya 300 yen.'),
  ('私 と 母 は 肉 と 野菜 を 買います 。', 'Aku dan ibu membeli daging dan sayuran.'),
  ('レジ で 、 私 は 「 あれ ？ さいふ が ありません 。 」 と 言います 。', 'Di kasir aku berkata: “Lho? Dompetku tidak ada.”'),
  ('さいふ は 家 に わすれました 。', 'Dompetku tertinggal di rumah.'),
  ('母 は 「 だいじょうぶ 。 私 が 払います 。 」 と 言って 、 二千円 を 出します 。', 'Ibu berkata: “Tidak apa-apa. Ibu yang bayar,” lalu mengeluarkan 2.000 yen.'),
  ('私 は 「 ありがとう 。 こんど は わすれません 。 」 と 言います 。', 'Aku berkata: “Terima kasih. Lain kali aku tidak akan lupa.”'),
 ]),
]

# ---------- DIALOG ----------
DIALOGS = [
 ('d1', 'くだもの の 店', 'Di kios buah', 'Seorang pembeli menanyakan harga apel di kios buah di pasar.', [
  ('m', 'お客さん', 'すみません 。 この りんご は いくら です か 。', 'Permisi. Apel ini berapa harganya?'),
  ('f', '店 の 人', '三つ で 二百円 です 。', 'Tiga buah 200 yen.'),
  ('m', 'お客さん', 'じゃ 、 三つ ください 。', 'Kalau begitu, tolong tiga buah.'),
 ]),
 ('d2', '靴 の 店', 'Di toko sepatu', 'Seorang pelanggan mencoba sepatu dan meminta ukuran lain.', [
  ('f', 'お客さん', 'この 靴 は ちょっと 小さい です 。', 'Sepatu ini agak kecil.'),
  ('m', '店 の 人', 'じゃ 、 これ は どう です か 。 少し 大きい です よ 。', 'Kalau begitu, yang ini bagaimana? Sedikit lebih besar, lho.'),
  ('f', 'お客さん', 'あ 、 ちょうど いい です 。 これ を ください 。', 'Oh, pas sekali. Tolong yang ini.'),
 ]),
 ('d3', '薬 の 店', 'Di apotek', 'Seorang pelanggan yang sakit kepala membeli obat di apotek.', [
  ('f', 'お客さん', 'あたま が いたい です 。 薬 は ありません か 。', 'Kepalaku sakit. Apakah ada obat?'),
  ('m', '店 の 人', 'この 薬 は どう です か 。 八百円 です 。', 'Obat ini bagaimana? 800 yen.'),
  ('f', 'お客さん', 'はい 、 それ を ください 。', 'Ya, tolong yang itu.'),
 ]),
 ('d4', 'パン や', 'Di toko roti', 'Seorang pembeli kekurangan uang di toko roti.', [
  ('m', '店 の 人', 'パン 三つ で 四百円 です 。', 'Tiga roti 400 yen.'),
  ('f', 'お客さん', 'あ 、 三百円 しか ありません 。', 'Oh, aku hanya punya 300 yen.'),
  ('m', '店 の 人', 'じゃ 、 二つ に しましょう か 。', 'Kalau begitu, bagaimana kalau dua saja?'),
 ]),
 ('d5', 'おみやげ の 店', 'Di toko oleh-oleh', 'Seorang turis menawar boneka di toko oleh-oleh.', [
  ('f', 'お客さん', 'この にんぎょう は いくら です か 。', 'Boneka ini berapa harganya?'),
  ('m', '店 の 人', '二千円 です 。', '2.000 yen.'),
  ('f', 'お客さん', 'ちょっと 高い です ね 。 もっと 安い の は ありません か 。', 'Agak mahal, ya. Apakah tidak ada yang lebih murah?'),
 ]),
]

# ---------- SOAL ----------
Q = []
def q(qd, qtr, opts, ans, kind, why, right, ex2, tips):
    Q.append(dict(q=qd, qtr=qtr, opts=opts, ans=ans, kind=kind, why=why, right=right, ex2=ex2, tips=tips))

# ===== Cerita 1: makan siang di konbini
q('おにぎり は 一つ いくら です か 。', 'Berapa harga satu onigiri?', ['百円', '百三十円', '百五十円', '五百円'], 2, 'tersurat: harga',
 [('{百円} (hyakuen) = 100 yen. Cerita tidak menyebut harga itu.', 'この パン は 百円 です 。', 'Roti ini 100 yen.'),
  ('{百三十円} (hyakusanjuuen) adalah harga teh, bukan onigiri.', 'お茶 は 百三十円 です 。', 'Tehnya 130 yen.'),
  ('Kalimat kedua: “おにぎり は 一つ 百五十円 です”. Jadi {百五十円} (hyakugojuuen).', 'おにぎり は 百五十円 です 。', 'Onigiri 150 yen.'),
  ('{五百円} (gohyakuen) adalah harga bento, bukan onigiri.', '弁当 は 五百円 です 。', 'Bento 500 yen.')],
 'Jawaban benar: {百五十円}. Harga ditanyakan dengan {いくら です か}, dijawab {～ 円 です}.', ('この おにぎり は 百五十円 です 。', 'Onigiri ini 150 yen.'),
 ['{いくら} (ikura) = berapa (harga).', '{百} (hyaku) = 100; {百五十} = 150.'])
q('私 は 何 を 買います か 。', 'Apa yang dibeli penutur?', ['弁当 と お茶', 'おにぎり 二つ と お茶', 'おにぎり と 弁当', 'お茶 だけ'], 1, 'tersurat: belanjaan',
 [('Penutur menyebut bento hanya untuk membandingkan harga; ia tidak membelinya.', '弁当 を 買います 。', 'Aku membeli bento.'),
  ('Kalimat keempat: “おにぎり を 二つ と お茶 を 買います”. Jadi {おにぎり 二つ と お茶}.', 'おにぎり を 二つ 買います 。', 'Aku membeli dua onigiri.'),
  ('Bento tidak ikut dibeli.', '弁当 と おにぎり を 食べます 。', 'Aku makan bento dan onigiri.'),
  ('Ia membeli onigiri juga, bukan teh saja.', 'お茶 だけ 買います 。', 'Aku hanya membeli teh.')],
 'Jawaban benar: dua onigiri dan teh. {と} (to) = dan; {を 買います} = membeli ~.', ('パン と 卵 を 買います 。', 'Aku membeli roti dan telur.'),
 ['{～ を 買います} = membeli ~.', '{と} menghubungkan benda: {おにぎり と お茶}.'])
q('全部 で いくら です か 。', 'Berapa total semuanya?', ['二百六十円', '四百三十円', '五百円', '五百七十円'], 1, 'tersurat: total',
 [('{二百六十円} adalah 130 + 130; itu bukan total belanjaan.', 'お茶 を 二つ 買います 。', 'Aku membeli dua teh.'),
  ('Kalimat keenam: “全部 で 四百三十円 です”. Jadi {四百三十円} (yonhyaku sanjuuen).', '全部 で 四百三十円 です 。', 'Semuanya 430 yen.'),
  ('{五百円} adalah harga bento, tidak dibeli.', '弁当 は 五百円 です 。', 'Bento 500 yen.'),
  ('{五百七十円} adalah uang kembalian, bukan total.', 'おつり は 五百七十円 です 。', 'Kembaliannya 570 yen.')],
 'Jawaban benar: {四百三十円}. {全部 で} (zenbu de) = semuanya (jumlah keseluruhan).', ('全部 で 三百円 です 。', 'Semuanya 300 yen.'),
 ['{全部 で ～ 円} = total ~ yen.', '{四百} = 400; {三十} = 30.'])
q('私 は どうして 弁当 を 買いません か 。', 'Mengapa penutur tidak membeli bento?', ['店 に 弁当 が ない から', '弁当 は ちょっと 高い から', 'お茶 が 好き だ から', '千円 が ない から'], 1, 'tersirat: alasan',
 [('Bento ada di toko; harganya 500 yen disebut di cerita.', '弁当 は 五百円 です 。', 'Bento 500 yen.'),
  ('Penutur berkata “でも 、 ちょっと 高い です” tentang bento, lalu selalu membeli onigiri. Alasannya harga (tidak diucapkan langsung sebagai sebab).', '弁当 は ちょっと 高い です 。', 'Bento agak mahal.'),
  ('Teh dibeli sebagai pelengkap; itu bukan alasan menolak bento.', 'お茶 を 買います 。', 'Aku membeli teh.'),
  ('Ia membayar dengan 1.000 yen, jadi uangnya cukup.', '千円 を 出します 。', 'Aku mengeluarkan 1.000 yen.')],
 'Jawaban benar: karena agak mahal. Penutur tidak berkata “aku tidak beli karena mahal”, tetapi “でも 、 ちょっと 高い です” lalu memilih onigiri.', ('高い です から 、 買いません 。', 'Karena mahal, aku tidak membeli.'),
 ['Soal tersirat: perhatikan kata {でも} (tetapi) setelah harga.', '{高い} (takai) = mahal; lawannya {安い} (yasui) = murah.'])
q('私 は よく この コンビニ で 買います か 。', 'Apakah penutur sering membeli di konbini ini?', ['はい 、 いつも 同じ もの を 買います', 'いいえ 、 今日 だけ です', 'いいえ 、 弁当 だけ 買います', 'はい 、 でも お茶 は 買いません'], 0, 'tersirat: kesimpulan',
 [('Kata {いつも} (selalu) menunjukkan kebiasaan: ia membeli onigiri dan teh yang sama setiap hari (tidak diucapkan “setiap hari di sini”).', 'いつも おにぎり を 買います 。', 'Aku selalu membeli onigiri.'),
  ('Ia berkata “いつも” (selalu), bukan hanya hari ini.', 'いつも 買います 。', 'Aku selalu membeli.'),
  ('Ia tidak membeli bento; yang dibeli onigiri dan teh.', '弁当 を 買いません 。', 'Aku tidak membeli bento.'),
  ('Teh ikut dibeli.', 'お茶 を 買います 。', 'Aku membeli teh.')],
 'Jawaban benar: ya, selalu membeli barang yang sama. Kata {いつも} (itsumo) = selalu.', ('いつも お茶 を 買います 。', 'Aku selalu membeli teh.'),
 ['Soal tersirat: kata frekuensi {いつも} = selalu.', 'Urutan frekuensi: {いつも} selalu, {よく} sering, {ときどき} kadang-kadang.'])

# ===== Cerita 2: toko pakaian
q('ぼく は 何 が 欲しい です か 。', 'Apa yang diinginkan penutur?', ['新しい 靴', '新しい シャツ', '新しい 財布', '新しい 本'], 1, 'tersurat: keinginan',
 [('Sepatu tidak disebut dalam cerita ini.', '新しい 靴 を 買います 。', 'Aku membeli sepatu baru.'),
  ('Kalimat kedua: “新しい シャツ が 欲しい です”. Jadi {新しい シャツ}.', '新しい シャツ が 欲しい です 。', 'Aku ingin kemeja baru.'),
  ('Dompet tidak disebut dalam cerita ini.', '新しい 財布 が 欲しい です 。', 'Aku ingin dompet baru.'),
  ('Buku tidak disebut dalam cerita ini.', '新しい 本 を 読みます 。', 'Aku membaca buku baru.')],
 'Jawaban benar: kemeja baru. Pola ingin punya benda: {～ が 欲しい です} (ga hoshii desu).', ('新しい 靴 が 欲しい です 。', 'Aku ingin sepatu baru.'),
 ['{欲しい} (hoshii) = ingin (punya benda); bendanya ditandai {が}.', '{新しい} (atarashii) = baru.'])
q('赤い シャツ は いくら です か 。', 'Berapa harga kemeja merah?', ['千円', '二千円', '三千円', '五千円'], 2, 'tersurat: harga',
 [('{千円} (sen-en) = 1.000 yen, tidak disebut.', 'この シャツ は 千円 です 。', 'Kemeja ini 1.000 yen.'),
  ('{二千円} (nisen-en) adalah harga kemeja biru.', '青い シャツ は 二千円 です 。', 'Kemeja biru 2.000 yen.'),
  ('Kalimat ketiga: “赤い シャツ は 三千円 です”. Jadi {三千円} (sanzen-en).', '赤い シャツ は 三千円 です 。', 'Kemeja merah 3.000 yen.'),
  ('{五千円} (gosen-en) = 5.000 yen, tidak disebut.', '五千円 を 出します 。', 'Aku mengeluarkan 5.000 yen.')],
 'Jawaban benar: {三千円}. Bunyi ribuan: {千} sen, {二千} nisen, {三千} sanzen (bunyi berubah).', ('赤い シャツ は 三千円 です 。', 'Kemeja merah 3.000 yen.'),
 ['{三千} dibaca sanzen (bukan sansen).', '{二千} dibaca nisen.'])
q('青い シャツ は どう です か 。', 'Bagaimana kemeja biru itu?', ['高い です が 、 大きい です', '安い です が 、 小さい です', '高い です が 、 小さい です', '安い です が 、 大きい です'], 1, 'tersurat: ciri barang',
 [('Kemeja biru tidak mahal (2.000 yen, lebih murah dari yang merah) dan kecil.', '高い です が 、 大きい です 。', 'Mahal tapi besar.'),
  ('Kalimat kelima: “青い シャツ は 安い です が 、 小さい です”. Jadi murah tetapi kecil.', '安い です が 、 小さい です 。', 'Murah tapi kecil.'),
  ('Kemeja biru murah, bukan mahal. Yang mahal adalah kemeja merah.', '赤い シャツ は 高い です 。', 'Kemeja merah mahal.'),
  ('Kemeja biru kecil, bukan besar; kemeja yang lebih besar ditawarkan kemudian.', '大きい シャツ も あります 。', 'Ada kemeja yang lebih besar juga.')],
 'Jawaban benar: murah tetapi kecil. {～ です が 、 ～ です} = “… tetapi …”; {が} di tengah kalimat berarti “tetapi”.', ('これ は 安い です が 、 小さい です 。', 'Ini murah, tapi kecil.'),
 ['{が} di tengah kalimat = tetapi.', 'Pasangan: {安い} murah, {高い} mahal; {大きい} besar, {小さい} kecil.'])
q('店 の 人 は どうして 「 大きい シャツ も あります よ 」 と 言います か 。', 'Mengapa penjaga toko berkata “Ada kemeja yang lebih besar juga”?', ['青い シャツ が 小さい から', '赤い シャツ が 安い から', 'ぼく が 大きい シャツ を 買った から', '店 が もうすぐ しまる から'], 0, 'tersirat: maksud ucapan',
 [('Penutur berkata kemeja biru “小さい” (kecil). Penjaga toko lalu menawarkan yang lebih besar (tidak diucapkan langsung sebagai sebab).', '小さい です 。 大きい の は あります か 。', 'Kecil. Ada yang besar?'),
  ('Kemeja merah justru yang lebih mahal (3.000 yen).', '赤い シャツ は 高い です 。', 'Kemeja merah mahal.'),
  ('Ia menawarkan sebelum penutur membeli; urutannya terbalik.', '大きい シャツ を 買います 。', 'Aku membeli kemeja besar.'),
  ('Tidak ada tanda toko akan tutup dalam cerita.', '店 は 九時 まで です 。', 'Toko buka sampai jam sembilan.')],
 'Jawaban benar: karena kemeja biru kecil. Penjaga toko tidak berkata “maaf, yang itu kecil”, tetapi menawarkan ukuran lain setelah penutur menyebut “小さい”.', ('これ は 小さい です 。 大きい の を ください 。', 'Ini kecil. Tolong yang lebih besar.'),
 ['Soal tersirat: hubungkan ucapan sebelumnya dengan tawaran sesudahnya.', '{同じ 値段} (onaji nedan) = harga yang sama.'])
q('ぼく は いくら 払いました か 。', 'Berapa yang dibayar penutur?', ['千円', '二千円', '三千円', '四千円'], 1, 'tersirat: kesimpulan harga',
 [('1.000 yen terlalu murah; kemeja biru saja 2.000 yen.', '千円 です 。', '1.000 yen.'),
  ('Kemeja biru besar “同じ 値段” (harganya sama) dengan kemeja biru kecil yang 2.000 yen. Jadi {二千円} (tidak diucapkan langsung).', '青い シャツ は 二千円 です 。', 'Kemeja biru 2.000 yen.'),
  ('{三千円} adalah harga kemeja merah, yang tidak dibeli.', '赤い シャツ は 三千円 です 。', 'Kemeja merah 3.000 yen.'),
  ('4.000 yen tidak disebut dalam cerita.', '四千円 です 。', '4.000 yen.')],
 'Jawaban benar: {二千円}. Penjaga toko berkata “同じ 値段 です”, jadi kemeja biru besar sama dengan kemeja biru kecil: 2.000 yen.', ('同じ 値段 です 。 二千円 です 。', 'Harganya sama. 2.000 yen.'),
 ['Soal tersirat: gabungkan {同じ 値段} dengan harga yang disebut sebelumnya.', '{同じ} (onaji) = sama.'])

# ===== Cerita 3: supermarket
q('今日 の ばんごはん は 何 です か 。', 'Apa makan malam hari ini?', ['カレー', 'パン', '魚', '卵'], 0, 'tersurat: menu',
 [('Kalimat kedua: “今日 の ばんごはん は カレー です”. Jadi {カレー} (karee).', 'ばんごはん は カレー です 。', 'Makan malam kari.'),
  ('Roti tidak disebut sebagai makan malam.', 'パン を 買います 。', 'Aku membeli roti.'),
  ('Ikan tidak disebut dalam cerita ini.', '魚 を 食べます 。', 'Aku makan ikan.'),
  ('Telur tidak disebut dalam cerita ini.', '卵 を 買います 。', 'Aku membeli telur.')],
 'Jawaban benar: {カレー}. Bahan yang dibeli (daging dan sayuran) cocok untuk kari.', ('ばんごはん は カレー です 。', 'Makan malam kari.'),
 ['{ばんごはん} (bangohan) = makan malam.', '{カレー} ditulis katakana; vokal e-nya panjang: ka-re-e.'])
q('肉 は いくら です か 。', 'Berapa harga daging?', ['三百円', '五百円', '八百円', '千百円'], 2, 'tersurat: harga',
 [('{三百円} (sanbyaku-en) adalah harga sayuran.', '野菜 は 三百円 です 。', 'Sayuran 300 yen.'),
  ('{五百円} tidak disebut dalam cerita ini.', '五百円 です 。', '500 yen.'),
  ('Kalimat ketiga: “肉 は 八百円 です”. Jadi {八百円} (happyaku-en).', '肉 は 八百円 です 。', 'Daging 800 yen.'),
  ('{千百円} adalah jumlah daging dan sayuran, bukan harga daging saja.', '全部 で 千百円 です 。', 'Semuanya 1.100 yen.')],
 'Jawaban benar: {八百円}. Bunyi ratusan berubah: {三百} sanbyaku, {六百} roppyaku, {八百} happyaku.', ('肉 は 八百円 です 。', 'Daging 800 yen.'),
 ['{八百} dibaca happyaku (bukan hachihyaku).', '{三百} dibaca sanbyaku.'])
q('だれ が お金 を 払いました か 。', 'Siapa yang membayar?', ['私', '母', '店 の 人', '友だち'], 1, 'tersurat: pelaku',
 [('Penutur tidak membawa dompet, jadi ia tidak membayar.', 'さいふ が ありません 。', 'Aku tidak punya dompet.'),
  ('Kalimat ketujuh: “母 は 「 私 が 払います 」 と 言って 、 二千円 を 出します”. Jadi {母}.', '母 が 払います 。', 'Ibu yang membayar.'),
  ('Penjaga toko menerima uang, bukan membayar.', '店 の 人 は お金 を 見ます 。', 'Penjaga toko melihat uang.'),
  ('Teman tidak muncul dalam cerita ini.', '友だち と 買い物 を します 。', 'Aku berbelanja bersama teman.')],
 'Jawaban benar: ibu. Pola menawarkan membayar: {私 が 払います} (watashi ga haraimasu).', ('私 が 払います 。', 'Aku yang bayar.'),
 ['{払います} (haraimasu) = membayar.', '{が} menekankan siapa yang melakukan: {私 が}.'])
q('全部 で いくら でした か 。', 'Berapa total belanjaan?', ['八百円', '千円', '千百円', '二千円'], 2, 'tersirat: kesimpulan harga',
 [('800 yen hanya harga daging; sayuran belum dihitung.', '肉 は 八百円 です 。', 'Daging 800 yen.'),
  ('1.000 yen tidak cocok dengan 800 + 300.', '千円 です 。', '1.000 yen.'),
  ('Daging 800 yen + sayuran 300 yen = {千百円} (sen-hyaku-en). Totalnya tidak disebut langsung; harus dihitung.', '八百円 と 三百円 で 千百円 です 。', '800 yen dan 300 yen jadi 1.100 yen.'),
  ('{二千円} adalah uang yang dikeluarkan ibu, bukan total.', '二千円 を 出します 。', 'Aku mengeluarkan 2.000 yen.')],
 'Jawaban benar: {千百円}. Penutur menyebut harga daging dan sayuran, lalu pembaca menjumlahkannya: 800 + 300 = 1.100.', ('三百円 と 三百円 で 六百円 です 。', '300 yen dan 300 yen jadi 600 yen.'),
 ['Soal tersirat: jumlahkan dua harga yang disebut.', '{千百円} = 1.100 yen.'])
q('私 は どうして 「 こんど は わすれません 」 と 言います か 。', 'Mengapa penutur berkata “Lain kali aku tidak akan lupa”?', ['カレー が きらい だ から', '肉 が 高い から', 'さいふ を わすれて こまった から', '母 に お金 を あげたい から'], 2, 'tersirat: perasaan',
 [('Tidak ada tanda ia tidak suka kari.', 'カレー が 好き です 。', 'Aku suka kari.'),
  ('Daging 800 yen tidak dibahas sebagai masalah; masalahnya dompet.', '肉 は 八百円 です 。', 'Daging 800 yen.'),
  ('Ia lupa dompet di rumah dan terpaksa dibayari ibu. Janji “lain kali tidak lupa” menunjukkan ia merasa repot dan malu (tidak diucapkan langsung).', 'さいふ を わすれました 。', 'Aku lupa dompet.'),
  ('Ibu yang membayar; tidak ada kalimat penutur ingin memberi uang.', '母 が 払います 。', 'Ibu yang bayar.')],
 'Jawaban benar: karena lupa dompet dan merasa kerepotan. Penutur tidak berkata “aku malu”, tetapi janjinya setelah “ありがとう” menunjukkannya.', ('さいふ を わすれました 。 こんど は わすれません 。', 'Aku lupa dompet. Lain kali tidak akan lupa.'),
 ['Soal tersirat: kaitkan janji di akhir dengan kejadian di kasir.', '{わすれません} (wasuremasen) = tidak akan lupa.'])

# ===== Dialog 1-5
q('お客さん は いくら 払います か 。', 'Berapa yang akan dibayar pembeli?', ['百円', '二百円', '三百円', '六百円'], 1, 'tersurat: harga',
 [('{百円} tidak disebut dalam dialog ini.', '百円 です 。', '100 yen.'),
  ('Penjual berkata “三つ で 二百円”, pembeli “三つ ください”. Jadi {二百円} (nihyaku-en).', '三つ で 二百円 です 。', 'Tiga buah 200 yen.'),
  ('{三百円} tidak disebut; “三つ” (tiga buah) bukan 300 yen.', '三百円 です 。', '300 yen.'),
  ('{六百円} tidak disebut dalam dialog ini.', '六百円 です 。', '600 yen.')],
 'Jawaban benar: {二百円}. {三つ で ～ 円} = “tiga buah ~ yen”; {三つ ください} = “tolong tiga buah”.', ('二つ で 百円 です 。', 'Dua buah 100 yen.'),
 ['{～ つ} menghitung benda: {一つ} satu, {二つ} dua, {三つ} tiga.', '{ください} = tolong (beri saya).'])
q('お客さん は はじめ の 靴 を 買います か 。', 'Apakah pelanggan membeli sepatu yang pertama?', ['はい 、 色 が 好き だ から', 'いいえ 、 小さい から', 'はい 、 安い から', 'いいえ 、 高い から'], 1, 'tersirat: keputusan',
 [('Warna tidak dibahas dalam dialog.', '色 が 好き です 。', 'Aku suka warnanya.'),
  ('Ia berkata sepatu pertama “ちょっと 小さい”, lalu mencoba yang lebih besar dan membelinya. Jadi sepatu pertama tidak dibeli (tidak diucapkan langsung).', 'この 靴 は 小さい です 。', 'Sepatu ini kecil.'),
  ('Harga tidak dibahas dalam dialog.', '安い です 。', 'Murah.'),
  ('Harga tidak dibahas; masalahnya ukuran.', '高い です 。', 'Mahal.')],
 'Jawaban benar: tidak, karena kecil. Pelanggan tidak berkata “aku tidak beli”, tetapi “小さい” lalu “これ を ください” untuk sepatu yang lain.', ('この 靴 は 小さい です 。 大きい の を ください 。', 'Sepatu ini kecil. Tolong yang lebih besar.'),
 ['Soal tersirat: bandingkan sepatu pertama dan sepatu yang akhirnya dipilih.', '{ちょうど いい} = pas sekali.'])
q('お客さん は どうして 薬 を 買います か 。', 'Mengapa pelanggan membeli obat?', ['おなか が いたい から', 'あたま が いたい から', 'ねむい から', '薬 が 安い から'], 1, 'tersurat: alasan',
 [('Yang sakit adalah kepala, bukan perut.', 'おなか が いたい です 。', 'Perutku sakit.'),
  ('Pelanggan berkata “あたま が いたい です”. Jadi kepalanya sakit.', 'あたま が いたい です 。', 'Kepalaku sakit.'),
  ('Mengantuk tidak disebut dalam dialog ini.', 'ねむい です 。', 'Aku mengantuk.'),
  ('Obat itu 800 yen; pelanggan tidak berkata murah.', '八百円 です 。', '800 yen.')],
 'Jawaban benar: karena kepala sakit. {あたま が いたい} (atama ga itai) = kepala sakit; bagian tubuh + {が} + {いたい}.', ('おなか が いたい です 。', 'Perutku sakit.'),
 ['{～ が いたい です} = ~ sakit.', '{薬} (kusuri) = obat.'])
q('どうして 店 の 人 は 「 二つ に しましょう か 」 と 言います か 。', 'Mengapa penjaga toko berkata “Bagaimana kalau dua saja?”', ['お客さん の お金 が たりない から', 'パン が もう ない から', '店 が しまる から', 'お客さん が パン が きらい だ から'], 0, 'tersirat: maksud ucapan',
 [('Tiga roti 400 yen, pelanggan hanya punya 300 yen. Uangnya kurang, jadi ditawarkan dua roti (tidak diucapkan langsung).', '三百円 しか ありません 。', 'Aku hanya punya 300 yen.'),
  ('Tidak ada tanda roti habis; penjual baru saja menyebut harga tiga roti.', 'パン 三つ で 四百円 です 。', 'Tiga roti 400 yen.'),
  ('Tidak ada tanda toko akan tutup.', '店 は 九時 まで です 。', 'Toko buka sampai jam sembilan.'),
  ('Pelanggan tidak berkata tidak suka roti.', 'パン が 好き です 。', 'Aku suka roti.')],
 'Jawaban benar: karena uang pelanggan kurang. {三百円 しか ありません} (hanya punya 300 yen) = uang tidak cukup untuk 400 yen.', ('百円 しか ありません 。', 'Aku hanya punya 100 yen.'),
 ['{～ しか ありません} = hanya ada ~ (tidak lebih).', 'Soal tersirat: bandingkan harga (400) dengan uang (300).'])
q('お客さん は どんな にんぎょう が 欲しい です か 。', 'Boneka seperti apa yang diinginkan pelanggan?', ['もっと 安い の', 'もっと 大きい の', 'もっと 高い の', 'もっと 古い の'], 0, 'tersurat: permintaan',
 [('Pelanggan berkata “もっと 安い の は ありません か”. Jadi ia ingin yang lebih murah.', 'もっと 安い の が 欲しい です 。', 'Aku ingin yang lebih murah.'),
  ('Ukuran tidak dibahas; yang dibahas harga.', '大きい の が 欲しい です 。', 'Aku ingin yang besar.'),
  ('Pelanggan merasa 2.000 yen sudah mahal; ia tidak mencari yang lebih mahal.', '高い です ね 。', 'Mahal, ya.'),
  ('Boneka lama tidak dibahas.', '古い の です 。', 'Yang lama.')],
 'Jawaban benar: yang lebih murah. {もっと} (motto) = lebih (banyak/…); {もっと 安い の} = yang lebih murah.', ('もっと 大きい の は ありません か 。', 'Apakah tidak ada yang lebih besar?'),
 ['{～ の} setelah kata sifat = “yang ~” (mis. {安い の}).', '{もっと} = lebih; dipakai untuk meminta yang lain.'])
