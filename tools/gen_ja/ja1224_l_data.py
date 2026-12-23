"""Data Listening-40 (Jepang JLPT N5, Kamis 24 Des 2026): 3 cerita x 5 soal + 5 dialog singkat x 1 soal = 20 soal.
Tema: rumah dan kamar (kamar apartemen baru, kucing yang hilang di rumah, dapur nenek dan isi kulkas;
hotel, rumah (jam yang hilang), toko perabot, kebun tetangga, telepon ibu)."""
import re
import ja1208_lib as L
import ja1217_l_data as _OLD   # mengisi L.LEX dasar (kamus kanji->kana) yang sudah ada
from ja1208_lib import Sent, auto_tr, rich

L.FIX.clear(); L.GLOSS.clear()
L.LEX.update({
 '部屋': 'へや', '台所': 'だいどころ', '窓': 'まど', '机': 'つくえ', '時計': 'とけい', '庭': 'にわ', '上': 'うえ', '下': 'した', '中': 'なか', '前': 'まえ', '後ろ': 'うしろ', '広い': 'ひろい', '猫': 'ねこ', '犬': 'いぬ',
 '電気': 'でんき', '冷蔵庫': 'れいぞうこ', '隣': 'となり', '外': 'そと', '新しい': 'あたらしい', '古い': 'ふるい', '来ました': 'きました', '聞きます': 'ききます', '音楽': 'おんがく', '本': 'ほん', '肉': 'にく',
 '卵': 'たまご', '魚': 'さかな', 'お金': 'おかね', '買って': 'かって', '見て': 'みて', '入って': 'はいって', '走ります': 'はしります', '言います': 'いいます', '料理': 'りょうり', '朝': 'あさ', '空': 'そら',
 '公園': 'こうえん', '三千円': 'さんぜんえん', '五千円': 'ごせんえん', '千円': 'せんえん', '寝ます': 'ねます', '帰ります': 'かえります', '好き': 'すき', '毎日': 'まいにち', '今': 'いま', '高い': 'たかい',
 '安い': 'やすい', '買います': 'かいます', '何': 'なに', '洗濯': 'せんたく', '読みます': 'よみます', '男': 'おとこ', '女': 'おんな', '人': 'ひと', '子': 'こ', '見ます': 'みます', '見ません': 'みません',
 '作ります': 'つくります', '作る': 'つくる', '思います': 'おもいます', '日曜日': 'にちようび', '土曜日': 'どようび', '家': 'いえ', '私': 'わたし', '母': 'はは', '小さい': 'ちいさい', '大きい': 'おおきい',
 '近い': 'ちかい', '海': 'うみ', '木': 'き', '駅': 'えき', '店': 'みせ', 'お店': 'おみせ', '友だち': 'ともだち', '二つ': 'ふたつ', '一つ': 'ひとつ', '二人': 'ふたり', '一人': 'ひとり', 'お母さん': 'おかあさん', '行きます': 'いきます',
 '行きました': 'いきました', '来ます': 'きます', '食べます': 'たべます', '飲みます': 'のみます', '帰りました': 'かえりました', '手伝って': 'てつだって', '映画': 'えいが', '今日': 'きょう', '明日': 'あした',
 '夕方': 'ゆうがた', '雨': 'あめ', '降ります': 'ふります', '電話': 'でんわ', '白い': 'しろい', '使います': 'つかいます', '出します': 'だします', '二時': 'にじ', '半': 'はん', '寒い': 'さむい', '入ります': 'はいります', '狭い': 'せまい', '暑い': 'あつい',
})
FIX_BASE = {'部屋': 1, '台所': 2, '窓': 3, '机': 4, '時計': 6, '庭': 6, '上': 7, '下': 7, '中': 3, '前': 2, '後ろ': 6, '隣': 7, '広い': 1, '猫': 2, '犬': 3, '電気': 4, '冷蔵庫': 5, 'ベッド': 6, 'テレビ': 5,
            '本': 2, '肉': 3, '卵': 4, '魚': 5, 'お茶': 6, 'お金': 1, '公園': 4, '音楽': 2, '新しい': 2, '小さい': 5, '大きい': 2, '私': 5, 'ぼく': 5}
L.FIX.update(FIX_BASE)
S = Sent

L.GLOSS.update({
 '部屋': ['kamar', 'ruangan'], '台所': ['dapur'], '窓': ['jendela'], '机': ['meja'], '時計': ['jam'], '庭': ['halaman'], '上': ['atas'], '下': ['bawah'], '中': ['dalam'], '前': ['depan'], '後ろ': ['belakang'],
 '隣': ['sebelah'], '広い': ['luas'], '猫': ['kucing'], '犬': ['anjing'], '電気': ['lampu'], '冷蔵庫': ['kulkas'], 'ベッド': ['tempat tidur'], 'テレビ': ['TV', 'televisi'], '本': ['buku'], '肉': ['daging'],
 '卵': ['telur'], '魚': ['ikan'], 'お茶': ['teh'], 'お金': ['uang'], '公園': ['taman'], '音楽': ['musik'], '新しい': ['baru'], '古い': ['lama'], '小さい': ['kecil'], '大きい': ['besar'], '私': ['aku', 'saya'],
 'ぼく': ['aku'], '母': ['ibu'], 'お母さん': ['ibu'], '外': ['luar'], '家': ['rumah'], '朝': ['pagi'], '料理': ['masakan'], '洗濯': ['mencuci'], '空': ['langit'], '海': ['laut'], '木': ['pohon'],
 '聞きます': ['mendengarkan'], '見ます': ['melihat'], '作ります': ['membuat'], '走ります': ['berlari'], '寝ます': ['tidur'], '言います': ['berkata'], '買います': ['membeli'], '行きます': ['pergi'],
 '帰ります': ['pulang'], '高い': ['mahal'], '安い': ['murah'], '雨': ['hujan'], '降ります': ['turun'], '駅': ['stasiun'], '店': ['toko'], 'お店': ['toko'], '友だち': ['temanku', 'teman'],
})

# ---------- CERITA ----------
STORIES = [
 ('s1', '新しい 部屋', 'Kamar baru', 'f', 'Seorang perempuan pindah ke kamar apartemen baru yang kecil, dengan jendela besar yang menghadap taman.', [
  ('日曜日 に 、 私 は 新しい 部屋 へ 来ました 。', 'Pada hari Minggu, aku datang ke kamar baruku.'),
  ('部屋 は 小さい です が 、 窓 は 大きい です 。', 'Kamarnya kecil, tetapi jendelanya besar.'),
  ('窓 の 外 に 公園 が あります 。 木 も たくさん あります 。', 'Di luar jendela ada taman. Pohonnya juga banyak.'),
  ('窓 の 隣 に ベッド が あります 。', 'Di sebelah jendela ada tempat tidur.'),
  ('ベッド の 前 に 小さい 机 が あります 。', 'Di depan tempat tidur ada meja kecil.'),
  ('机 の 上 に 時計 と 本 が あります 。', 'Di atas meja ada jam dan buku.'),
  ('でも 、 テレビ は ありません 。 私 は 音楽 を 聞きます 。', 'Tetapi tidak ada TV. Aku mendengarkan musik.'),
  ('私 は この 部屋 が 好き です 。 毎日 、 窓 から 公園 を 見ます 。', 'Aku suka kamar ini. Setiap hari aku melihat taman dari jendela.'),
 ]),
 ('s2', '猫 が いません', 'Kucing yang hilang', 'm', 'Seorang anak laki-laki mencari kucingnya yang tidak ada di pagi hari, dari kamar sampai halaman dan dapur.', [
  ('朝 、 うち の 猫 が いません 。', 'Pagi hari, kucing di rumahku tidak ada.'),
  ('ぼく は まず 部屋 の 中 を 見ます 。 ベッド の 上 に も いません 。', 'Pertama-tama aku melihat ke dalam kamar. Di atas tempat tidur pun tidak ada.'),
  ('ぼく は 庭 へ 行きます 。 でも 、 庭 に も いません 。', 'Aku pergi ke halaman. Tetapi di halaman pun tidak ada.'),
  ('台所 で お母さん は 料理 を 作ります 。', 'Di dapur, ibu membuat masakan.'),
  ('ぼく は 「 猫 は ここ に います か 。」 と 言います 。 お母さん は 「 いいえ 、 いません 。」 と 言います 。', 'Aku bertanya: “Apa kucing ada di sini?” Ibu menjawab: “Tidak, tidak ada.”'),
  ('冷蔵庫 の 後ろ に も いません 。', 'Di belakang kulkas pun tidak ada.'),
  ('ぼく は 部屋 へ 帰ります 。 ベッド の 下 を 見ます 。', 'Aku kembali ke kamar. Aku melihat ke bawah tempat tidur.'),
  ('そこ に 猫 が います ！ 猫 は 寝ます 。 ぼく は 「 よかった 。」 と 言います 。', 'Di sana ada kucing! Kucing itu tidur. Aku berkata: “Syukurlah.”'),
 ]),
 ('s3', 'おばあさん の 台所', 'Dapur nenek', 'f', 'Seorang cucu perempuan membantu neneknya yang membuat kari dan melihat isi kulkas.', [
  ('土曜日 に 、 私 は おばあさん の 家 へ 行きました 。', 'Pada hari Sabtu, aku pergi ke rumah nenek.'),
  ('おばあさん の 台所 は とても 広い です 。', 'Dapur nenek sangat luas.'),
  ('私 は 「 今日 は 何 を 作ります か 。」 と 言います 。', 'Aku bertanya: “Hari ini membuat apa?”'),
  ('おばあさん は 「 カレー を 作ります よ 。 冷蔵庫 の 中 を 見て ください 。」 と 言います 。', 'Nenek berkata: “Membuat kari, lho. Lihatlah isi kulkas.”'),
  ('冷蔵庫 の 中 に 肉 と 卵 が あります 。 でも 、 お茶 は ありません 。', 'Di dalam kulkas ada daging dan telur. Tetapi tidak ada teh.'),
  ('おばあさん は 「 台所 の 机 の 上 に お金 が あります 。 私 は 今 カレー を 作ります 。 お茶 を 買って ください 。」 と 言います 。', 'Nenek berkata: “Di atas meja dapur ada uang. Sekarang aku membuat kari. Tolong belikan teh.”'),
  ('私 は コンビニ へ 行きます 。 お茶 を ふたつ 買います 。', 'Aku pergi ke minimarket. Aku membeli dua teh.'),
  ('私 は おばあさん の カレー が 好き です 。', 'Aku suka kari buatan nenek.'),
 ]),
]

# ---------- DIALOG ----------
DIALOGS = [
 ('d1', 'ホテル', 'Di hotel', 'Seorang tamu bertanya di resepsionis hotel tentang TV di kamarnya.', [
  ('f', 'お客さん', 'すみません 。 この 部屋 に テレビ が あります か 。', 'Permisi. Apa di kamar ini ada TV?'),
  ('m', 'ホテル の 人', 'はい 、 あります 。 窓 の 隣 です 。', 'Ya, ada. Di sebelah jendela.'),
  ('f', 'お客さん', 'ありがとう ございます 。', 'Terima kasih.'),
 ]),
 ('d2', '家', 'Di rumah', 'Seorang suami mencari jam tangannya dan istrinya membantu.', [
  ('m', '男 の 人', 'ねえ 、 ぼく の 時計 は どこ に あります か 。', 'Hei, di mana jamku?'),
  ('f', '女 の 人', '机 の 上 に ありません か 。', 'Apa tidak ada di atas meja?'),
  ('m', '男 の 人', 'ありません 。 テレビ の 上 に も ありません 。', 'Tidak ada. Di atas TV pun tidak ada.'),
  ('f', '女 の 人', 'じゃ 、 ベッド の 下 を 見て ください 。', 'Kalau begitu, lihatlah di bawah tempat tidur.'),
 ]),
 ('d3', '店', 'Di toko perabot', 'Seorang pelanggan menanyakan harga meja di toko perabot.', [
  ('f', 'お客さん', 'この 机 は いくら です か 。', 'Berapa harga meja ini?'),
  ('m', '店 の 人', '五千円 です 。', 'Lima ribu yen.'),
  ('f', 'お客さん', 'ちょっと 高い です ね 。 あの 小さい 机 は いくら です か 。', 'Agak mahal, ya. Meja kecil itu berapa?'),
  ('m', '店 の 人', '三千円 です 。', 'Tiga ribu yen.'),
 ]),
 ('d4', '庭', 'Di halaman', 'Dua tetangga mengobrol di halaman tentang halaman yang luas dan seekor anjing.', [
  ('f', '女 の 人', '庭 は 広い です ね 。', 'Halamannya luas, ya.'),
  ('m', '男 の 人', 'はい 。 うち に は 犬 が います から 。', 'Ya. Karena di rumah kami ada anjing.'),
  ('f', '女 の 人', 'あ 、 あそこ に 犬 が います ね 。', 'Ah, di sana ada anjingnya, ya.'),
  ('m', '男 の 人', 'はい 、 毎日 庭 で 走ります 。', 'Ya, setiap hari ia berlari di halaman.'),
 ]),
 ('d5', '電話', 'Telepon', 'Seorang ibu menelepon anaknya yang sedang bermain di halaman.', [
  ('f', 'お母さん', 'もしもし 。 いま どこ に います か 。', 'Halo. Sekarang kamu di mana?'),
  ('m', '男 の 子', '庭 に います 。 犬 と 走ります 。', 'Di halaman. Berlari bersama anjing.'),
  ('f', 'お母さん', 'すぐ 家 の 中 に 入って ください 。 空 を 見て ください 。', 'Cepat masuk ke dalam rumah. Lihatlah langit.'),
  ('m', '男 の 子', 'あ 、 はい 、 わかりました 。', 'Ah, ya, aku mengerti.'),
 ]),
]

# ---------- SOAL ----------
Q = []
def q(qd, qtr, opts, ans, kind, why, right, ex2, tips):
    Q.append(dict(q=qd, qtr=qtr, opts=opts, ans=ans, kind=kind, why=why, right=right, ex2=ex2, tips=tips))

# ===== Cerita 1: kamar baru
q('ベッド は どこ に あります か 。', 'Di mana tempat tidur?', ['窓 の 隣', '机 の 前', '机 の 上', '部屋 の 外'], 0, 'tersurat: letak',
 [('Kalimat keempat: “窓 の 隣 に ベッド が あります”. Jadi {窓 の 隣} (mado no tonari), di sebelah jendela.', '窓 の 隣 に 時計 が あります 。', 'Jam ada di sebelah jendela.'),
  ('Yang ada di depan tempat tidur adalah meja; tempat tidur bukan di depan meja.', '机 の 前 に いす が あります 。', 'Di depan meja ada kursi.'),
  ('Di atas meja ada jam dan buku; tempat tidur tidak disebut di sana.', '机 の 上 に 本 が あります 。', 'Di atas meja ada buku.'),
  ('Tempat tidur ada di dalam kamar, bukan di luar kamar.', '部屋 の 外 に 庭 が あります 。', 'Di luar kamar ada halaman.')],
 'Jawaban benar: di sebelah jendela. {隣} (tonari) = sebelah: {窓 の 隣 に ベッド が あります}.', ('部屋 の 中 に ベッド が あります 。', 'Di dalam kamar ada tempat tidur.'),
 ['{A の B に C が あります} = di (letak B dari A) ada C.', '{隣} (tonari) = sebelah; {前} (mae) = depan.'])
q('机 の 上 に 何 が あります か 。', 'Apa yang ada di atas meja?', ['テレビ と 本', '時計 と 本', 'ベッド と 時計', '電気 と 猫'], 1, 'tersurat: benda',
 [('TV tidak ada di kamar itu; penutur berkata “テレビ は ありません”.', 'テレビ は 部屋 に あります 。', 'TV ada di kamar.'),
  ('Kalimat keenam: “机 の 上 に 時計 と 本 が あります”. Jadi {時計 と 本} (tokei to hon).', '机 の 上 に 本 と 電気 が あります 。', 'Di atas meja ada buku dan lampu.'),
  ('Tempat tidur ada di sebelah jendela, bukan di atas meja.', 'ベッド の 上 に 猫 が います 。', 'Di atas tempat tidur ada kucing.'),
  ('Lampu dan kucing tidak disebut dalam cerita ini.', '庭 に 猫 が います 。', 'Di halaman ada kucing.')],
 'Jawaban benar: jam dan buku. {と} (to) = dan, untuk menyebut beberapa benda: {時計 と 本}.', ('机 と ベッド が あります 。', 'Ada meja dan tempat tidur.'),
 ['{と} = dan (menggabungkan benda).', '{あります} dipakai untuk benda mati.'])
q('窓 の 外 に 何 が あります か 。', 'Apa yang ada di luar jendela?', ['庭', '公園', '駅', 'お店'], 1, 'tersurat: tempat',
 [('Halaman tidak disebut; yang ada di luar jendela adalah taman umum.', '家 の 後ろ に 庭 が あります 。', 'Di belakang rumah ada halaman.'),
  ('Kalimat ketiga: “窓 の 外 に 公園 が あります”. Jadi {公園} (kouen), taman.', '公園 に 木 が あります 。', 'Di taman ada pohon.'),
  ('Stasiun tidak disebut dalam cerita.', '駅 の 前 に 公園 が あります 。', 'Di depan stasiun ada taman.'),
  ('Toko tidak disebut dalam cerita.', 'お店 は 近い です 。', 'Tokonya dekat.')],
 'Jawaban benar: taman. {窓 の 外} = di luar jendela; {外} (soto) = luar.', ('窓 の 外 に 木 が あります 。', 'Di luar jendela ada pohon.'),
 ['{外} (soto) = luar; lawannya {中} (naka) = dalam.', '{公園} (kouen) = taman umum.'])
q('どうして 私 は 音楽 を 聞きます か 。', 'Mengapa penutur mendengarkan musik?', ['テレビ が ありません から', '部屋 が 広い から', '外 は 寒い から', '机 が ありません から'], 0, 'tersirat: alasan',
 [('Penutur berkata “テレビ は ありません”, lalu “音楽 を 聞きます”. Alasannya tidak diucapkan langsung, tetapi masuk akal: tanpa TV, ia mendengarkan musik.', 'テレビ が ありません から 、 音楽 を 聞きます 。', 'Karena tidak ada TV, aku mendengarkan musik.'),
  ('Kamarnya justru kecil, bukan luas.', '部屋 は 小さい です 。', 'Kamar kecil.'),
  ('Cuaca tidak disebut dalam cerita.', '今日 は 寒い です 。', 'Hari ini dingin.'),
  ('Ada meja kecil di kamar itu.', '机 の 上 に 本 が あります 。', 'Di atas meja ada buku.')],
 'Jawaban benar: karena tidak ada TV. Dua kalimat berurutan {テレビ は ありません} lalu {音楽 を 聞きます} menunjukkan penggantinya.', ('音楽 を 聞きます 。', 'Aku mendengarkan musik.'),
 ['Soal tersirat: hubungkan dua kalimat yang berurutan.', '{～ から} = karena.'])
q('私 は この 部屋 に ついて どう 思います か 。', 'Bagaimana pendapat penutur tentang kamar ini?', ['小さい です が 、 いい 部屋 だ と 思います', '小さい から きらい だ と 思います', '古い から いや だ と 思います', '広い から いい と 思います'], 0, 'tersirat: pendapat',
 [('Kalimat terakhir: “私 は この 部屋 が 好き です”, dan setiap hari ia melihat taman dari jendela. Jadi ia menganggapnya kamar yang baik walau kecil.', '小さい です が 、 好き です 。', 'Kecil, tetapi aku suka.'),
  ('Penutur berkata suka, bukan benci.', '私 は 部屋 が 好き です 。', 'Aku suka kamar.'),
  ('Kamar itu baru (新しい), bukan lama.', '新しい 部屋 は 小さい です 。', 'Kamar baru itu kecil.'),
  ('Kamarnya kecil, bukan luas.', '私 の 部屋 は 小さい です 。', 'Kamarku kecil.')],
 'Jawaban benar: kecil tetapi bagus. Pola {～ です が 、 ～} = “~, tetapi ~”: {小さい です が 、 好き です}.', ('広い です が 、 古い です 。', 'Luas, tetapi lama.'),
 ['{が} di tengah kalimat = tetapi.', 'Soal tersirat: lihat perasaan di kalimat terakhir.'])

# ===== Cerita 2: kucing hilang
q('朝 、 だれ が いません か 。', 'Siapa yang tidak ada di pagi hari?', ['お母さん', '猫', '犬', 'ぼく'], 1, 'tersurat: pelaku',
 [('Ibu ada di dapur membuat masakan.', 'お母さん は 台所 に います 。', 'Ibu ada di dapur.'),
  ('Kalimat pertama: “うち の 猫 が いません”. Jadi {猫} (neko), kucing.', '猫 は 庭 に います 。', 'Kucing ada di halaman.'),
  ('Anjing tidak disebut dalam cerita ini.', '犬 は 庭 に います 。', 'Anjing ada di halaman.'),
  ('Penutur justru yang mencari kucing.', 'ぼく は 部屋 に います 。', 'Aku ada di kamar.')],
 'Jawaban benar: kucing. {猫 が いません} = kucingnya tidak ada; hewan dan orang memakai {います}.', ('猫 が います 。', 'Ada kucing.'),
 ['{います} (imasu) = ada (hidup); negatif {いません}.', '{あります} untuk benda mati; negatif {ありません}.'])
q('ぼく は まず どこ を 見ます か 。', 'Di mana anak itu mencari lebih dulu?', ['庭', '部屋 の 中', '台所', '冷蔵庫 の 後ろ'], 1, 'tersurat: urutan',
 [('Halaman dicari sesudah kamar (kalimat ketiga).', '庭 へ 行きます 。', 'Aku pergi ke halaman.'),
  ('Kalimat kedua: “ぼく は まず 部屋 の 中 を 見ます”. Jadi {部屋 の 中} (heya no naka), dalam kamar, lebih dulu.', '部屋 の 中 を 見ます 。', 'Aku melihat ke dalam kamar.'),
  ('Dapur disebut belakangan, saat ia bertanya kepada ibu.', '台所 に お母さん が います 。', 'Di dapur ada ibu.'),
  ('Belakang kulkas dilihat sesudah itu.', '冷蔵庫 の 後ろ を 見ます 。', 'Aku melihat belakang kulkas.')],
 'Jawaban benar: dalam kamar. {まず} (mazu) = pertama-tama; urutan cerita: kamar, halaman, dapur, belakang kulkas.', ('まず 部屋 を 見ます 。', 'Pertama-tama aku melihat kamar.'),
 ['{まず} = pertama-tama (kata tambahan).', 'Perhatikan urutan kalimat: kamar, halaman, dapur.'])
q('お母さん は 台所 で 何 を します か 。', 'Apa yang ibu lakukan di dapur?', ['料理 を 作ります', '洗濯 を します', '本 を 読みます', '猫 を 見ます'], 0, 'tersurat: kegiatan',
 [('Kalimat keempat: “台所 で お母さん は 料理 を 作ります”. Jadi {料理 を 作ります} (ryouri o tsukurimasu).', '母 は 台所 で 料理 を 作ります 。', 'Ibu membuat masakan di dapur.'),
  ('Mencuci baju tidak disebut dalam cerita.', '今日 は 洗濯 を します 。', 'Hari ini aku mencuci baju.'),
  ('Membaca buku tidak disebut dalam cerita.', '私 は 本 を 読みます 。', 'Aku membaca buku.'),
  ('Yang mencari kucing adalah anak laki-laki, bukan ibu.', 'ぼく は 猫 を 見ます 。', 'Aku melihat kucing.')],
 'Jawaban benar: membuat masakan. {～ で ～ を 作ります} = membuat ~ di (tempat).', ('台所 で 料理 を 作ります 。', 'Aku membuat masakan di dapur.'),
 ['{作ります} (tsukurimasu) = membuat.', '{で} = tempat kegiatan.'])
q('どうして 猫 は ベッド の 下 に いました か 。', 'Mengapa kucing ada di bawah tempat tidur?', ['そこ で 寝ます から', '庭 が 寒い から', 'お母さん が 台所 に います から', 'ぼく が 好き だ から'], 0, 'tersirat: alasan',
 [('Cerita berkata “猫 は 寝ます” di bawah tempat tidur. Alasannya tidak diucapkan, tetapi kucing ada di sana untuk tidur.', 'ベッド の 下 で 寝ます 。', 'Aku tidur di bawah tempat tidur.'),
  ('Halaman tidak dikatakan dingin, dan kucing tidak ada di halaman.', '庭 は 寒い です 。', 'Halaman dingin.'),
  ('Ibu ada di dapur; itu tidak ada hubungannya dengan kucing.', 'お母さん は 台所 に います 。', 'Ibu ada di dapur.'),
  ('Perasaan anak itu tidak menjelaskan mengapa kucing bersembunyi di sana.', 'ぼく は 猫 が 好き です 。', 'Aku suka kucing.')],
 'Jawaban benar: untuk tidur di sana. Kalimat terakhir menyebut kucing yang {寝ます} di bawah tempat tidur.', ('猫 は ベッド の 上 で 寝ます 。', 'Kucing tidur di atas tempat tidur.'),
 ['Soal tersirat: cari kegiatan kucing di tempat itu.', '{寝ます} (nemasu) = tidur.'])
q('さいご に ぼく は どう です か 。', 'Bagaimana perasaan anak itu pada akhirnya?', ['うれしい です', 'かなしい です', 'こわい です', 'ねむい です'], 0, 'tersirat: perasaan',
 [('Setelah menemukan kucing ia berkata “よかった”: lega dan senang (perasaan tidak disebut langsung).', 'うれしい です 。', 'Aku senang.'),
  ('Ia tidak sedih karena kucing sudah ditemukan.', 'かなしい です 。', 'Aku sedih.'),
  ('Tidak ada yang menakutkan dalam cerita.', 'こわい です 。', 'Aku takut.'),
  ('Yang tidur adalah kucing, bukan anak itu.', 'ねむい です 。', 'Aku mengantuk.')],
 'Jawaban benar: senang. Ucapan {よかった} (yokatta) = “syukurlah” menunjukkan rasa lega dan senang.', ('猫 が いて うれしい です 。', 'Aku senang karena ada kucing.'),
 ['Soal tersirat: perasaan dibaca dari ucapan, bukan dari kata “senang”.', '{うれしい} (ureshii) = senang (kata tambahan).'])

# ===== Cerita 3: dapur nenek
q('おばあさん の 台所 は どんな です か 。', 'Bagaimana dapur nenek?', ['小さい です', '広い です', '新しい です', '古い です'], 1, 'tersurat: keadaan',
 [('Dapurnya “とても 広い”, jadi bukan kecil.', '台所 は 小さい です 。', 'Dapur kecil.'),
  ('Kalimat kedua: “台所 は とても 広い です”. Jadi {広い} (hiroi), luas.', '庭 は とても 広い です 。', 'Halaman sangat luas.'),
  ('Baru atau tidaknya dapur tidak disebut.', '新しい 部屋 です 。', 'Kamar baru.'),
  ('Cerita tidak menyebut dapur yang lama.', '古い 家 です 。', 'Rumah lama.')],
 'Jawaban benar: luas. {とても 広い です} = sangat luas.', ('私 の 部屋 は 広い です 。', 'Kamarku luas.'),
 ['{広い} (hiroi) = luas; lawannya {小さい} atau {狭い} (semai) = sempit.', '{とても} = sangat.'])
q('冷蔵庫 の 中 に 何 が あります か 。', 'Apa yang ada di dalam kulkas?', ['魚 と 卵', '肉 と 卵', '肉 と お茶', 'お茶 と 魚'], 1, 'tersurat: benda',
 [('Ikan tidak ada; yang ada daging dan telur.', '魚 は 台所 に あります 。', 'Ikan ada di dapur.'),
  ('Kalimat kelima: “冷蔵庫 の 中 に 肉 と 卵 が あります”. Jadi {肉 と 卵} (niku to tamago).', '肉 と 卵 を 買います 。', 'Aku membeli daging dan telur.'),
  ('Daging ada, tetapi teh tidak ada: “お茶 は ありません”.', 'お茶 を ふたつ ください 。', 'Tolong dua teh.'),
  ('Teh dan ikan tidak disebut ada di kulkas.', '魚 を 食べます 。', 'Aku makan ikan.')],
 'Jawaban benar: daging dan telur. {冷蔵庫 の 中} = dalam kulkas; {お茶 は ありません} = tehnya tidak ada.', ('冷蔵庫 の 中 に 卵 が あります 。', 'Di dalam kulkas ada telur.'),
 ['{肉} (niku) = daging; {卵} (tamago) = telur.', '{ありません} (arimasen) = tidak ada.'])
q('お金 は どこ に あります か 。', 'Di mana uangnya?', ['冷蔵庫 の 中', 'ベッド の 下', '台所 の 机 の 上', '家 の 外'], 2, 'tersurat: letak',
 [('Yang ada di kulkas adalah daging dan telur, bukan uang.', '冷蔵庫 の 中 に 肉 が あります 。', 'Di dalam kulkas ada daging.'),
  ('Tempat tidur tidak muncul dalam cerita ini.', 'ベッド の 下 に 本 が あります 。', 'Di bawah tempat tidur ada buku.'),
  ('Kalimat keenam: “台所 の 机 の 上 に お金 が あります”. Jadi {台所 の 机 の 上} (daidokoro no tsukue no ue).', '机 の 上 に お金 が あります 。', 'Di atas meja ada uang.'),
  ('Uang bukan di luar rumah; nenek menunjuk meja di dapur.', '家 の 外 に 庭 が あります 。', 'Di luar rumah ada halaman.')],
 'Jawaban benar: di atas meja dapur. Dua {の} berturut-turut: {台所 の 机 の 上} = atas meja dapur.', ('台所 の 机 の 上 に 本 が あります 。', 'Di atas meja dapur ada buku.'),
 ['{A の B の 上} = atas B milik A / di A.', '{お金} (okane) = uang.'])
q('どうして 私 が コンビニ へ 行きます か 。', 'Mengapa penutur yang pergi ke minimarket?', ['おばあさん は 料理 を 作ります から', '私 は お茶 が きらい だ から', 'コンビニ は 家 の 中 に ある から', 'おばあさん は コンビニ が 好き だ から'], 0, 'tersirat: alasan',
 [('Nenek berkata “私 は 今 カレー を 作ります” lalu meminta cucunya membeli teh. Alasan: nenek sedang memasak (tidak dikatakan sebagai alasan).', '母 は 今 料理 を 作ります 。', 'Ibu sekarang membuat masakan.'),
  ('Teh justru diminta; cerita tidak membahas rasa tidak suka.', '私 は お茶 が 好き です 。', 'Aku suka teh.'),
  ('Minimarket tidak ada di dalam rumah.', 'コンビニ は 駅 の 前 に あります 。', 'Minimarket ada di depan stasiun.'),
  ('Perasaan nenek terhadap minimarket tidak disebut.', 'おばあさん は 料理 が 好き です 。', 'Nenek suka masak.')],
 'Jawaban benar: karena nenek sedang membuat kari. Urutan kalimat nenek: {今 カレー を 作ります} lalu {お茶 を 買って ください}.', ('今 料理 を 作ります 。', 'Sekarang aku membuat masakan.'),
 ['Soal tersirat: hubungkan kesibukan nenek dengan permintaannya.', '{今} (ima) = sekarang.'])
q('あと で 冷蔵庫 の 中 に 何 が あります か 。', 'Setelah itu, apa yang ada di dalam kulkas?', ['お茶 も あります', '魚 も あります', '猫 が います', '電気 が あります'], 0, 'tersirat: kesimpulan',
 [('Penutur membeli dua teh di minimarket. Jadi nanti teh juga ada di kulkas (tidak disebut langsung).', '冷蔵庫 に お茶 も あります 。', 'Di kulkas ada teh juga.'),
  ('Ikan tidak dibeli; yang dibeli hanya teh.', '魚 を 買いません 。', 'Aku tidak membeli ikan.'),
  ('Kucing tidak muncul dalam cerita ini.', '庭 に 猫 が います 。', 'Di halaman ada kucing.'),
  ('Lampu tidak dibeli dan tidak dibicarakan.', '机 の 上 に 電気 が あります 。', 'Di atas meja ada lampu.')],
 'Jawaban benar: teh ikut ada. Penutur {お茶 を ふたつ 買います}, jadi tehnya akan dimasukkan ke kulkas.', ('お茶 を ふたつ 買います 。', 'Aku membeli dua teh.'),
 ['Soal tersirat: pikirkan apa yang terjadi sesudah cerita.', '{も} = juga.'])

# ===== Dialog
q('テレビ は どこ に あります か 。', 'Di mana TV-nya?', ['机 の 上', 'ベッド の 下', '部屋 の 外', '窓 の 隣'], 3, 'tersurat: letak',
 [('Staf tidak berkata TV ada di atas meja.', '机 の 上 に 本 が あります 。', 'Di atas meja ada buku.'),
  ('TV tidak ada di bawah tempat tidur.', 'ベッド の 下 に 本 が あります 。', 'Di bawah tempat tidur ada buku.'),
  ('TV ada di dalam kamar, bukan di luar.', '部屋 の 外 に 庭 が あります 。', 'Di luar kamar ada halaman.'),
  ('Staf berkata “はい 、 あります 。 窓 の 隣 です”. Jadi {窓 の 隣} (mado no tonari).', '窓 の 隣 に ベッド が あります 。', 'Di sebelah jendela ada tempat tidur.')],
 'Jawaban benar: di sebelah jendela. {～ です} bisa menjawab letak langsung: {窓 の 隣 です}.', ('テレビ は 窓 の 隣 に あります 。', 'TV ada di sebelah jendela.'),
 ['{～ が あります か} = “apa ada ~?”', '{隣} (tonari) = sebelah.'])
q('この あと 、 男 の 人 は どこ を 見ます か 。', 'Setelah ini, di mana laki-laki itu akan mencari?', ['机 の 上', 'テレビ の 上', 'ベッド の 下', '台所'], 2, 'tersirat: tindakan berikut',
 [('Meja sudah ia periksa: “ありません”.', '机 の 上 に 本 が あります 。', 'Di atas meja ada buku.'),
  ('Atas TV juga sudah diperiksa: “テレビ の 上 に も ありません”.', 'テレビ の 上 に 時計 が あります 。', 'Di atas TV ada jam.'),
  ('Perempuan menyarankan “ベッド の 下 を 見て ください”. Karena ia mencari jam, tentu ia akan melihat ke sana (tidak diucapkan langsung).', 'ベッド の 下 を 見ます 。', 'Aku melihat ke bawah tempat tidur.'),
  ('Dapur tidak disebut dalam dialog.', '台所 に 冷蔵庫 が あります 。', 'Di dapur ada kulkas.')],
 'Jawaban benar: di bawah tempat tidur. {～ を 見て ください} = “tolong lihat ~”, dan ia mengikuti saran itu.', ('ベッド の 下 を 見て ください 。', 'Tolong lihat di bawah tempat tidur.'),
 ['{見て ください} (mite kudasai) = tolong lihat.', 'Soal tersirat: tindakan berikutnya dibaca dari saran terakhir.'])
q('どうして 女 の 人 は 小さい 机 を 見ます か 。', 'Mengapa perempuan itu melihat meja yang kecil?', ['五千円 は 高い から', '机 を 買いません から', 'いす を 買います から', '店 の 人 が 好き だ から'], 0, 'tersirat: alasan',
 [('Ia berkata “ちょっと 高い です ね” tentang meja lima ribu yen, lalu menanyakan meja yang kecil. Jadi ia mencari yang lebih murah.', '高い です から 、 買いません 。', 'Karena mahal, aku tidak membeli.'),
  ('Ia justru menanyakan harga meja lain, jadi masih ingin membeli meja.', '机 を 買います 。', 'Aku membeli meja.'),
  ('Kursi tidak disebut dalam dialog.', 'いす を ください 。', 'Tolong kursinya.'),
  ('Perasaan terhadap penjual tidak dibahas.', '店 の 人 は 安い です と 言います 。', 'Penjual berkata murah.')],
 'Jawaban benar: karena lima ribu yen terasa mahal. Pola {ちょっと 高い です ね} = “agak mahal, ya”, lalu ia mencari yang lain.', ('ちょっと 高い です ね 。', 'Agak mahal, ya.'),
 ['{高い} (takai) = mahal / tinggi; lawannya {安い} (yasui) = murah.', 'Soal tersirat: sebab dibaca dari keluhannya.'])
q('犬 は 毎日 庭 で 何 を します か 。', 'Apa yang dilakukan anjing di halaman setiap hari?', ['寝ます', '走ります', '泳ぎます', '料理 を 作ります'], 1, 'tersurat: kegiatan',
 [('Yang tidur adalah kucing dalam cerita lain; di dialog ini anjing berlari.', '猫 は ベッド の 下 で 寝ます 。', 'Kucing tidur di bawah tempat tidur.'),
  ('Laki-laki berkata “毎日 庭 で 走ります”. Jadi {走ります} (hashirimasu), berlari.', '公園 で 走ります 。', 'Aku berlari di taman.'),
  ('Berenang tidak disebut; anjing berada di halaman.', '海 で 泳ぎます 。', 'Aku berenang di laut.'),
  ('Anjing tidak membuat masakan; itu kegiatan manusia.', '母 は 台所 で 料理 を 作ります 。', 'Ibu membuat masakan di dapur.')],
 'Jawaban benar: berlari. {毎日} (mainichi) = setiap hari; {庭 で 走ります} = berlari di halaman.', ('毎日 公園 で 走ります 。', 'Setiap hari aku berlari di taman.'),
 ['{毎日} = setiap hari.', '{で} = tempat kegiatan.'])
q('男 の 子 は どうして 家 の 中 に 入ります か 。', 'Mengapa anak laki-laki itu masuk ke dalam rumah?', ['雨 が 降ります から', '犬 が 寝ます から', 'お母さん が 料理 を します から', '友だち が 来ます から'], 0, 'tersirat: alasan',
 [('Ibu menyuruh masuk dan melihat langit. Anak itu langsung mengerti: akan turun hujan (tidak diucapkan langsung).', '雨 が 降ります から 、 家 に 入ります 。', 'Karena hujan akan turun, aku masuk rumah.'),
  ('Anjing bukan alasan; ibu menunjuk ke langit.', '犬 は 庭 に います 。', 'Anjing ada di halaman.'),
  ('Memasak tidak disebut dalam dialog ini.', 'お母さん は 台所 に います 。', 'Ibu ada di dapur.'),
  ('Tamu tidak disebut dalam dialog.', '友だち が 来ます 。', 'Temanku datang.')],
 'Jawaban benar: karena hujan akan turun. Perintah {空 を 見て ください} menunjukkan langit yang mendung.', ('空 を 見て ください 。', 'Tolong lihat langit.'),
 ['Soal tersirat: “lihat langit” = akan hujan.', '{入って ください} = silakan masuk.'])
