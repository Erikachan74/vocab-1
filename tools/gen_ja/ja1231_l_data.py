"""Data Listening-50 (Jepang JLPT N5, Kamis 31 Des 2026): 3 cerita x 5 soal + 5 dialog singkat x 1 soal = 20 soal.
Tema: Akhir Tahun dan Tahun Baru di Jepang (malam tahun baru di rumah, hatsumoude di kuil, rumah nenek dan otoshidama;
telepon, supermarket, stasiun, kantor, rumah)."""
import re
import ja1208_lib as L
import ja1229_l_data as _OLD   # mengisi L.LEX dasar (kamus kanji->kana) yang sudah ada
from ja1208_lib import Sent, auto_tr, rich

L.FIX.clear(); L.GLOSS.clear()
L.LEX.update({
 '十二月': 'じゅうにがつ', '一月': 'いちがつ', '大みそか': 'おおみそか', 'お正月': 'おしょうがつ', '年越しそば': 'としこしそば', '今年': 'ことし', '来年': 'らいねん', '去年': 'きょねん', '神社': 'じんじゃ', '初詣': 'はつもうで',
 '年賀状': 'ねんがじょう', 'お年玉': 'おとしだま', '年': 'とし', 'お年': 'おとし', '雪': 'ゆき', '寒い': 'さむい', '切手': 'きって', '三十一日': 'さんじゅういちにち', '一日': 'いちにち', '二日': 'ふつか', '二時間': 'にじかん',
 '書いて': 'かいて', '書きました': 'かきました', '出して': 'だして', '出します': 'だします', '会って': 'あって', '時間': 'じかん', '九時': 'くじ', '何時': 'なんじ', '十二時': 'じゅうにじ', '休み': 'やすみ', '休みます': 'やすみます',
 '歩いて': 'あるいて', '自転車': 'じてんしゃ', '友だち': 'ともだち', '家族': 'かぞく', '新しい': 'あたらしい', '来て': 'きて', '来ます': 'きます', '仕事': 'しごと', '会社': 'かいしゃ', '電車': 'でんしゃ', '駅': 'えき', '前': 'まえ',
 '夕方': 'ゆうがた', '夜': 'よる', '朝': 'あさ', '昼': 'ひる', '台所': 'だいどころ', '店': 'みせ', '店員': 'てんいん', '父': 'ちち', '母': 'はは', '私': 'わたし', '本': 'ほん', '歌': 'うた', '病気': 'びょうき', '小さい': 'ちいさい',
 '食べます': 'たべます', '食べて': 'たべて', '買いました': 'かいました', '買います': 'かいます', '買って': 'かって', '作ります': 'つくります', '行って': 'いって', '行きます': 'いきます', '行きません': 'いきません', '行きましょう': 'いきましょう', '待ちます': 'まちます',
 '三十分': 'さんじゅっぷん', '十分': 'じゅっぷん', '五分': 'ごふん', '入れて': 'いれて', '入れます': 'いれます', '思います': 'おもいます', '見ます': 'みます', '聞きます': 'ききます', '言います': 'いいます', '元気': 'げんき',
 '会います': 'あいます', '会いましょう': 'あいましょう', '旅行': 'りょこう', '日本': 'にほん', '人': 'ひと', '男の子': 'おとこのこ', '男': 'おとこ', '女': 'おんな', '女の人': 'おんなのひと', '男の人': 'おとこのひと', 'お客さん': 'おきゃくさん',
 '遠い': 'とおい', '近い': 'ちかい', '大きい': 'おおきい', '熱い': 'あつい', '暑い': 'あつい', 'お茶': 'おちゃ', 'お金': 'おかね', '安い': 'やすい', '高い': 'たかい', '今日': 'きょう', '明日': 'あした', '今': 'いま', '毎年': 'まいとし',
 '犬': 'いぬ', '家': 'いえ', '中': 'なか', '上': 'うえ', '外': 'そと', '町': 'まち', '二': 'に', '三': 'さん', '一': 'いち', '四': 'よん', '五': 'ご', '十': 'じゅう', '三十': 'さんじゅう', '手紙': 'てがみ', '飲みます': 'のみます', '多い': 'おおい',
 '五時間': 'ごじかん', '休みました': 'やすみました', '休んだ': 'やすんだ', '行かない': 'いかない', '買い物': 'かいもの', 'もらった': 'もらった', '夏': 'なつ', '夏休み': 'なつやすみ', '寒くて': 'さむくて', '誕生日': 'たんじょうび', '飲む': 'のむ', '病院': 'びょういん', '薬': 'くすり', '電話': 'でんわ', '天気': 'てんき', '日曜日': 'にちようび', '歩きます': 'あるきます', '知って': 'しって', '帰ります': 'かえります', '帰って': 'かえって', '見て': 'みて', '聞いて': 'きいて',
})
FIX_BASE = {'お正月': 1, '大みそか': 2, '神社': 3, '初詣': 4, '年賀状': 5, 'お年玉': 6, '年越しそば': 7, '今年': 2, '来年': 3, '去年': 4, '新しい': 5, '休み': 6, '家族': 7, '書きます': 3, '書いて': 3, '書きました': 3,
            '出します': 5, '出して': 5, '雪': 1, '寒い': 1, '切手': 2, '友だち': 4, '電車': 6, '台所': 3, '旅行': 2, '三十分': 5, '夕方': 6, '会います': 7, '会いましょう': 7}
L.FIX.update(FIX_BASE)
S = Sent

L.GLOSS.update({
 'お正月': ['tahun baru', 'Tahun Baru'], '大みそか': ['malam tahun baru', 'Malam Tahun Baru', 'malam Tahun Baru'], '神社': ['kuil'], '初詣': ['hatsumoude', 'kunjungan pertama ke kuil'], '年賀状': ['kartu tahun baru', 'kartu ucapan tahun baru'],
 'お年玉': ['otoshidama', 'uang tahun baru'], '年越しそば': ['soba tahun baru', 'soba'], '今年': ['tahun ini'], '来年': ['tahun depan'], '去年': ['tahun lalu'], '新しい': ['baru'], '休み': ['libur', 'liburan'], '家族': ['keluarga'],
 '書きます': ['menulis'], '書いて': ['menulis'], '書きました': ['menulis', 'sudah menulis'], '出します': ['mengirim', 'mengeluarkan', 'menghidangkan'], '雪': ['salju'], '寒い': ['dingin'], '切手': ['perangko'], '友だち': ['teman'],
 '電車': ['kereta'], '台所': ['dapur'], '旅行': ['bepergian', 'wisata'], '三十分': ['tiga puluh menit'], '夕方': ['sore'], '会います': ['bertemu'], '会いましょう': ['bertemu'], '駅': ['stasiun'], '夜': ['malam'], '朝': ['pagi'],
 '店': ['toko'], '店員': ['pegawai toko'], '父': ['ayah'], '母': ['ibu'], '私': ['aku', 'saya'], '食べます': ['makan'], '作ります': ['membuat', 'memasak'], '買います': ['membeli'], '行きます': ['pergi'], '歌': ['lagu'],
 '本': ['buku'], '元気': ['sehat'], 'お茶': ['teh'], 'お金': ['uang'], '熱い': ['hangat', 'panas'], '犬': ['anjing'], '病気': ['sakit'], '仕事': ['pekerjaan', 'kerja'], '会社': ['kantor'], '待ちます': ['menunggu'],
})

# ---------- CERITA ----------
STORIES = [
 ('s1', '大みそか の 夜', 'Malam tahun baru di rumah', 'f', 'Seorang gadis bercerita tentang malam tahun baru bersama keluarga: bersih-bersih rumah, memasak osechi, membeli soba, dan mengucapkan salam pada tengah malam.', [
  ('今日 は 十二月 三十一日 、 大みそか です 。', 'Hari ini tanggal tiga puluh satu Desember, malam tahun baru.'),
  ('朝 から 、 家族 みんな で 家 を きれい に します 。', 'Sejak pagi, seluruh keluarga membersihkan rumah.'),
  ('母 は 台所 で おせち を 作ります 。', 'Ibu memasak osechi di dapur.'),
  ('夕方 、 父 と 私 は 店 へ 行って 、 年越しそば を 買います 。', 'Pada sore hari, ayah dan aku pergi ke toko dan membeli soba tahun baru.'),
  ('夜 、 家族 みんな で 年越しそば を 食べます 。', 'Malam harinya, seluruh keluarga makan soba tahun baru bersama.'),
  ('十二時 に なります 。 新しい 年 です 。', 'Jam dua belas tiba. Sudah tahun yang baru.'),
  ('父 は 「 あけまして おめでとう 」 と 言います 。', 'Ayah berkata: “Selamat tahun baru.”'),
  ('私 は 「 今年 も よろしく おねがいします 」 と 言います 。', 'Aku berkata: “Tahun ini pun mohon bantuannya.”'),
 ]),
 ('s2', '神社 で 初詣', 'Hatsumoude di kuil', 'm', 'Seorang anak laki-laki pergi hatsumoude bersama temannya pada pagi 1 Januari; cuaca dingin dan bersalju, kuil ramai.', [
  ('一月 一日|ついたち の 朝 、 ぼく は 友だち と 神社 へ 初詣 に 行きます 。', 'Pada pagi 1 Januari, aku pergi hatsumoude ke kuil bersama temanku.'),
  ('今日 は とても 寒い です 。 雪 も 降ります|ふります 。', 'Hari ini dingin sekali. Salju juga turun.'),
  ('神社 に は 人 が たくさん います 。', 'Di kuil ada banyak sekali orang.'),
  ('ぼくたち は 三十分 待ちます 。', 'Kami menunggu tiga puluh menit.'),
  ('ぼく は お金 を 入れて 、 おねがい を します 。', 'Aku memasukkan uang, lalu berdoa.'),
  ('ぼく は 家族 の こと を 思います 。', 'Aku memikirkan keluargaku.'),
  ('神社 の 前 で 、 友だち は 熱い お茶 を 買います 。', 'Di depan kuil, temanku membeli teh panas.'),
  ('ぼく は 「 寒い です ね 。 でも 、 来て よかった です 。 」 と 言います 。', 'Aku berkata: “Dingin, ya. Tetapi senang sudah datang.”'),
 ]),
 ('s3', 'おばあさん の 家 で', 'Di rumah nenek', 'f', 'Seorang gadis pergi naik kereta bersama keluarganya ke rumah nenek dan kakek pada 2 Januari dan menerima otoshidama.', [
  ('一月 二日 、 私 は 家族 と 電車 で おばあさん の 家 へ 行きます 。', 'Pada 2 Januari, aku pergi ke rumah nenek bersama keluargaku naik kereta.'),
  ('おばあさん の 家 は 遠い です 。 電車 で 二時間 かかります 。', 'Rumah nenek jauh. Naik kereta memakan waktu dua jam.'),
  ('おじいさん と おばあさん は 「 あけまして おめでとう 」 と 言います 。', 'Kakek dan nenek berkata: “Selamat tahun baru.”'),
  ('私 は おじいさん から お年玉 を もらいます 。', 'Aku menerima otoshidama dari kakek.'),
  ('私 は 「 ありがとう ございます 」 と 言います 。', 'Aku berkata: “Terima kasih banyak.”'),
  ('おばあさん は おせち と おもち を 出します 。', 'Nenek menghidangkan osechi dan mochi.'),
  ('私 は お年玉 で 新しい 本 を 買います 。', 'Aku akan membeli buku baru dengan otoshidama.'),
  ('おばあさん は 「 来年 も 来て ください 」 と 言います 。', 'Nenek berkata: “Tahun depan datanglah lagi.”'),
 ]),
]

# ---------- DIALOG ----------
DIALOGS = [
 ('d1', '電話', 'Telepon', 'Dua teman berjanji pergi hatsumoude besok lewat telepon.', [
  ('m', 'たなか', 'もしもし 、 たなか です 。 あした 、 初詣 に 行きません か 。', 'Halo, ini Tanaka. Besok kita pergi hatsumoude, mau tidak?'),
  ('f', 'さくら', 'いい です ね 。 何時 に 行きます か 。', 'Boleh, ya. Pergi jam berapa?'),
  ('m', 'たなか', '九時 に 駅 の 前 で 会いましょう 。', 'Ayo bertemu jam sembilan di depan stasiun.'),
  ('f', 'さくら', 'わかりました 。 では 、 あした 。', 'Baik. Kalau begitu, sampai besok.'),
 ]),
 ('d2', '店', 'Di supermarket', 'Seorang pembeli menanyakan soba tahun baru kepada pegawai supermarket pada 31 Desember.', [
  ('f', 'お客さん', 'すみません 。 年越しそば は どこ に あります か 。', 'Permisi. Soba tahun baru ada di mana?'),
  ('m', '店員', 'あそこ です 。 今日 は 大みそか です から 、 たくさん の 人 が 買います 。', 'Di sana. Karena hari ini malam tahun baru, banyak orang membelinya.'),
  ('f', 'お客さん', 'そう です か 。 じゃ 、 ふたつ ください 。', 'Begitu, ya. Kalau begitu, tolong dua.'),
  ('m', '店員', 'ありがとう ございます 。 よい お年 を 。', 'Terima kasih banyak. Semoga tahun barumu baik.'),
 ]),
 ('d3', '駅', 'Di stasiun', 'Dua kenalan bertemu di stasiun pada awal tahun dan saling mengucapkan salam.', [
  ('f', 'さとう', 'あけまして おめでとう ございます 。 今年 も よろしく おねがいします 。', 'Selamat tahun baru. Tahun ini pun mohon bantuannya.'),
  ('m', 'やまだ', 'あけまして おめでとう ございます 。 こちら こそ 。', 'Selamat tahun baru. Saya juga.'),
  ('f', 'さとう', '今日 は 電車 に 人 が たくさん います ね 。', 'Hari ini kereta ramai sekali, ya.'),
  ('m', 'やまだ', 'ええ 、 みんな 神社 へ 行きます から 。', 'Ya, karena semua orang pergi ke kuil.'),
 ]),
 ('d4', '会社', 'Di kantor', 'Dua rekan kerja membicarakan rencana libur akhir tahun pada hari kerja terakhir.', [
  ('m', 'たなか', 'あした から 休み です ね 。 どこ か へ 行きます か 。', 'Mulai besok libur, ya. Apakah kamu akan pergi ke suatu tempat?'),
  ('f', 'きむら', 'はい 。 家族 と 旅行 に 行きます 。', 'Ya. Aku akan pergi berwisata bersama keluarga.'),
  ('m', 'たなか', 'いい です ね 。 ぼく は 家 で 休みます 。', 'Bagus, ya. Aku istirahat di rumah.'),
  ('f', 'きむら', 'では 、 よい お年 を 。', 'Kalau begitu, semoga tahun barumu baik.'),
 ]),
 ('d5', '家', 'Di rumah', 'Seorang ibu menanyakan kartu tahun baru kepada anaknya di rumah.', [
  ('f', 'お母さん', '年賀状 を 書きました か 。', 'Apakah kamu sudah menulis kartu tahun baru?'),
  ('m', '男 の 子', 'まだ です 。 今 から 書きます 。', 'Belum. Sekarang aku mulai menulis.'),
  ('f', 'お母さん', '切手 は あります か 。', 'Apakah ada perangkonya?'),
  ('m', '男 の 子', 'はい 、 買いました 。 あした ポスト に 出します 。', 'Ya, sudah beli. Besok aku kirim ke kotak pos.'),
 ]),
]

# ---------- SOAL ----------
Q = []
def q(qd, qtr, opts, ans, kind, why, right, ex2, tips):
    Q.append(dict(q=qd, qtr=qtr, opts=opts, ans=ans, kind=kind, why=why, right=right, ex2=ex2, tips=tips))

# ===== Cerita 1: malam tahun baru di rumah
q('母 は 台所 で 何 を 作ります か 。', 'Apa yang dimasak ibu di dapur?', ['おせち', '年越しそば', 'カレー', 'ケーキ'], 0, 'tersurat: benda',
 [('Kalimat ketiga: “母 は 台所 で おせち を 作ります”. Jadi {おせち} (osechi), masakan khas tahun baru.', '母 は おせち を 作ります 。', 'Ibu memasak osechi.'),
  ('Soba tahun baru dibeli di toko oleh ayah dan anaknya, bukan dimasak ibu di dapur.', '父 は 年越しそば を 買います 。', 'Ayah membeli soba tahun baru.'),
  ('Kare tidak disebut dalam cerita.', '今日 は カレー を 食べます 。', 'Hari ini aku makan kare.'),
  ('Kue tidak disebut dalam cerita.', '私 は ケーキ を 買います 。', 'Aku membeli kue.')],
 'Jawaban benar: osechi. {母 は 台所 で おせち を 作ります}: {で} menandai tempat kegiatan (di dapur), {を} menandai benda yang dimasak.', ('母 は 台所 で 料理 を 作ります 。', 'Ibu memasak masakan di dapur.'),
 ['{おせち} = masakan tahun baru yang ditata dalam kotak bertingkat (kata tambahan).', '{作ります} (tsukurimasu) = membuat; memasak.'])
q('夕方 、 父 と 私 は どこ へ 行きます か 。', 'Pada sore hari, ke mana ayah dan aku pergi?', ['店', '神社', '会社', '駅'], 0, 'tersurat: tempat',
 [('Kalimat keempat: “夕方 、 父 と 私 は 店 へ 行って 、 年越しそば を 買います”. Jadi {店} (mise), toko.', '店 へ 行きます 。', 'Aku pergi ke toko.'),
  ('Kuil baru dikunjungi pada hatsumoude, bukan pada sore 31 Desember dalam cerita ini.', '神社 へ 行きます 。', 'Aku pergi ke kuil.'),
  ('Kantor tidak disebut; keluarga ada di rumah.', '父 は 会社 へ 行きます 。', 'Ayah pergi ke kantor.'),
  ('Stasiun tidak disebut dalam cerita.', '駅 へ 行きます 。', 'Aku pergi ke stasiun.')],
 'Jawaban benar: ke toko. {店 へ 行って 、 年越しそば を 買います}: pergi ke toko untuk membeli soba tahun baru.', ('店 で 本 を 買います 。', 'Aku membeli buku di toko.'),
 ['{へ} menandai tujuan gerak: {店 へ 行きます}.', '{夕方} (yuugata) = sore hari.'])
q('家族 は いつ 年越しそば を 食べます か 。', 'Kapan keluarga makan soba tahun baru?', ['朝 です', '昼 です', '夕方 です', '夜 です'], 3, 'tersurat: waktu',
 [('Pagi dipakai untuk membersihkan rumah.', '朝 は 家 を きれい に します 。', 'Pagi hari aku membersihkan rumah.'),
  ('Siang tidak disebut dalam cerita.', '昼 に ごはん を 食べます 。', 'Aku makan siang.'),
  ('Sore hari ayah dan anak baru membeli soba tahun baru di toko, belum memakannya.', '夕方 、 店 へ 行きます 。', 'Pada sore hari aku pergi ke toko.'),
  ('Kalimat kelima: “夜 、 家族 みんな で 年越しそば を 食べます”. Jadi {夜} (yoru), malam hari.', '夜 、 家族 で ごはん を 食べます 。', 'Malam hari kami makan bersama keluarga.')],
 'Jawaban benar: malam hari. Urutan waktunya: {朝} (membersihkan rumah), {夕方} (membeli soba), {夜} (makan soba), lalu {十二時} (tahun baru).', ('夜 、 家 で 休みます 。', 'Malam hari aku istirahat di rumah.'),
 ['Dengarkan kata waktu di awal kalimat: {朝}, {夕方}, {夜}.', '{年越しそば} (toshikoshi soba) = soba yang dimakan pada malam tahun baru (kata tambahan).'])
q('どうして 朝 から 家 を きれい に します か 。', 'Mengapa mereka membersihkan rumah sejak pagi?', ['新しい 年 が 来ます から', '母 が 病気 です から', '家 が 小さい です から', '友だち が 来ます から'], 0, 'tersirat: alasan',
 [('Cerita tidak menyebut alasannya, tetapi ini hari terakhir tahun itu dan “新しい 年” segera tiba: orang Jepang biasa membersihkan rumah sebelum tahun baru.', '新しい 年 が 来ます 。', 'Tahun yang baru akan datang.'),
  ('Ibu justru sehat: ia memasak osechi di dapur.', '母 は 病気 です 。', 'Ibu sakit.'),
  ('Ukuran rumah tidak disebut.', '家 は 小さい です 。', 'Rumahnya kecil.'),
  ('Tidak ada tamu atau teman yang datang dalam cerita.', '友だち が 来ます 。', 'Temanku datang.')],
 'Jawaban benar: karena tahun yang baru akan datang. Alasan tidak diucapkan; dipahami dari hari {大みそか} dan kalimat {新しい 年 です}.', ('新しい 年 が 来ます 。', 'Tahun yang baru datang.'),
 ['Soal tersirat: hubungkan kegiatan (bersih-bersih) dengan hari (大みそか).', '{～ から} di akhir bagian kalimat = karena.'])
q('どうして 父 は 「 あけまして おめでとう 」 と 言います か 。', 'Mengapa ayah berkata “Selamat tahun baru”?', ['十二時 に なって 、 新しい 年 に なった から', 'おせち が おいしい から', '年越しそば が 安い から', '母 が 元気 に なった から'], 0, 'tersirat: alasan',
 [('Tepat setelah jam dua belas malam tahun berganti, lalu ayah mengucapkan salam tahun baru (hubungan sebab-akibat tidak diucapkan langsung).', '十二時 に なります 。 新しい 年 です 。', 'Jam dua belas tiba. Sudah tahun yang baru.'),
  ('Rasa osechi tidak dibahas, dan salam ini tidak berhubungan dengan makanan.', 'おせち は おいしい です 。', 'Osechinya enak.'),
  ('Harga soba tidak dibahas dalam cerita.', '年越しそば は 安い です 。', 'Soba tahun baru murah.'),
  ('Ibu tidak sakit dalam cerita ini.', '母 は 元気 です 。', 'Ibu sehat.')],
 'Jawaban benar: karena jam dua belas lewat dan tahun sudah baru. {十二時 に なります} lalu {新しい 年 です}, setelah itu ayah berkata {あけまして おめでとう}.', ('新しい 年 です 。', 'Sudah tahun yang baru.'),
 ['Soal tersirat: salam diucapkan karena waktunya (tahun berganti).', '{あけまして おめでとう} = selamat tahun baru (ucapan setelah tahun berganti).'])

# ===== Cerita 2: hatsumoude
q('ぼく は だれ と 神社 へ 行きます か 。', 'Dengan siapa anak itu pergi ke kuil?', ['友だち', '家族', '先生', '母'], 0, 'tersurat: orang',
 [('Kalimat pertama: “ぼく は 友だち と 神社 へ 初詣 に 行きます”. Jadi {友だち} (tomodachi), teman.', '友だち と 神社 へ 行きます 。', 'Aku pergi ke kuil bersama temanku.'),
  ('Ia hanya memikirkan keluarganya di kuil; ia tidak pergi bersama keluarga.', 'ぼく は 家族 の こと を 思います 。', 'Aku memikirkan keluargaku.'),
  ('Guru tidak disebut dalam cerita.', '先生 と 話します 。', 'Aku berbicara dengan guru.'),
  ('Ibu tidak disebut dalam cerita ini.', '母 は 家 に います 。', 'Ibu ada di rumah.')],
 'Jawaban benar: teman. Partikel {と} menandai teman perjalanan: {友だち と 行きます} = pergi bersama teman.', ('友だち と 店 へ 行きます 。', 'Aku pergi ke toko bersama temanku.'),
 ['{～ と} = bersama ~ (teman bepergian).', '{初詣} (hatsumoude) = kunjungan pertama ke kuil pada tahun baru (kata tambahan).'])
q('今日 の 天気 は どう です か 。', 'Bagaimana cuaca hari itu?', ['寒くて 、 雪 が 降ります|ふります', '暑い です', '雨 です', 'とても いい 天気 です'], 0, 'tersurat: cuaca',
 [('Kalimat kedua: “今日 は とても 寒い です 。 雪 も 降ります”. Jadi dingin dan bersalju.', '今日 は 寒い です 。', 'Hari ini dingin.'),
  ('Ia justru berkata “寒い”: cuaca dingin, bukan panas.', '今日 は 暑い です 。', 'Hari ini panas.'),
  ('Yang turun adalah salju, bukan hujan.', '今日 は 雨 です 。', 'Hari ini hujan.'),
  ('Cuaca bersalju dan dingin; tidak disebut “sangat cerah”.', '今日 は いい 天気 です 。', 'Hari ini cuacanya bagus.')],
 'Jawaban benar: dingin dan bersalju. {とても 寒い です} (sangat dingin) dan {雪 も 降ります} (salju pun turun); {も} = juga.', ('今日 は 雪 です 。', 'Hari ini bersalju.'),
 ['{雪} (yuki) = salju; {雨} (ame) = hujan.', '{も} = juga: {雪 も 降ります}.'])
q('ぼくたち は どのくらい 待ちます か 。', 'Berapa lama mereka menunggu?', ['三十分', '十分', '二時間', '五分'], 0, 'tersurat: waktu',
 [('Kalimat keempat: “ぼくたち は 三十分 待ちます”. Jadi {三十分} (sanjuppun), tiga puluh menit.', '三十分 待ちます 。', 'Aku menunggu tiga puluh menit.'),
  ('Sepuluh menit terlalu singkat; yang disebut tiga puluh menit.', '十分 待ちます 。', 'Aku menunggu sepuluh menit.'),
  ('Dua jam tidak disebut dalam cerita ini; dua jam adalah lama perjalanan kereta di cerita lain.', '電車 で 二時間 かかります 。', 'Naik kereta makan waktu dua jam.'),
  ('Lima menit terlalu singkat dibanding yang disebut.', '五分 待ちます 。', 'Aku menunggu lima menit.')],
 'Jawaban benar: tiga puluh menit. {三十分} dibaca sanjuppun; {待ちます} = menunggu.', ('十分 待って ください 。', 'Tolong tunggu sepuluh menit.'),
 ['Hitung menit: {五分} (gofun), {十分} (juppun), {三十分} (sanjuppun).', 'Dengarkan angka sebelum {分}.'])
q('どうして 友だち は 熱い お茶 を 買います か 。', 'Mengapa teman itu membeli teh panas?', ['寒い です から', '薬 を 飲みます から', '歌 が 好き です から', '時間 が ありません から'], 0, 'tersirat: alasan',
 [('Cuaca sangat dingin dan bersalju, jadi teh panas menghangatkan badan (alasan tidak diucapkan langsung).', '寒い です から 、 熱い お茶 を 飲みます 。', 'Karena dingin, aku minum teh panas.'),
  ('Obat tidak disebut dalam cerita.', '薬 を 飲みます 。', 'Aku minum obat.'),
  ('Lagu tidak disebut dalam cerita ini.', '歌 が 好き です 。', 'Aku suka lagu.'),
  ('Mereka justru baru menunggu tiga puluh menit; tidak disebut kehabisan waktu.', '時間 が あります 。', 'Ada waktu.')],
 'Jawaban benar: karena dingin. Teks menyebut {とても 寒い です} dan {雪 も 降ります}, lalu temannya membeli {熱い お茶}.', ('寒い です から 、 家 へ 帰ります 。', 'Karena dingin, aku pulang ke rumah.'),
 ['Soal tersirat: cuaca menjelaskan tindakan.', '{熱い} (atsui) = panas (benda); {暑い} (atsui) = panas (cuaca); kanjinya berbeda.'])
q('さいご に ぼく は どう 思います か 。', 'Pada akhirnya, bagaimana perasaan anak itu?', ['寒い です が 、 来て うれしい', '雪 が 嫌い です から 、 家 へ 帰ります', '友だち に おこって いる', '神社 は つまらない'], 0, 'tersirat: perasaan',
 [('Ia berkata “寒い です ね 。 でも 、 来て よかった です”: meski dingin, ia senang sudah datang.', '寒い です が 、 楽しい です 。', 'Dingin, tetapi menyenangkan.'),
  ('Ia tidak berkata ingin pulang; ia berkata sudah baik datang.', '家 へ 帰ります 。', 'Aku pulang ke rumah.'),
  ('Ia tidak marah kepada temannya; mereka menunggu dan minum teh bersama.', '友だち は やさしい です 。', 'Temanku baik hati.'),
  ('Ia berkata “来て よかった”, jadi kuil itu tidak membosankan baginya.', '神社 は 大きい です 。', 'Kuilnya besar.')],
 'Jawaban benar: meski dingin, ia senang sudah datang. Kata {でも} (tetapi) membalik “dingin” menjadi “sudah baik aku datang”.', ('来て よかった です 。', 'Senang sudah datang.'),
 ['{でも} = tetapi; bagian setelah {でも} biasanya perasaan yang sebenarnya.', '{来て よかった} = senang sudah datang.'])

# ===== Cerita 3: rumah nenek
q('私 は 何 で おばあさん の 家 へ 行きます か 。', 'Naik apa ia pergi ke rumah nenek?', ['電車', '車', '自転車', '歩いて'], 0, 'tersurat: alat',
 [('Kalimat pertama: “家族 と 電車 で おばあさん の 家 へ 行きます”. Jadi {電車} (densha), kereta.', '電車 で 行きます 。', 'Aku pergi naik kereta.'),
  ('Mobil tidak disebut dalam cerita ini.', '車 で 行きます 。', 'Aku pergi naik mobil.'),
  ('Rumah nenek jauh (dua jam), sehingga tidak mungkin naik sepeda.', '自転車 で 駅 へ 行きます 。', 'Aku pergi ke stasiun naik sepeda.'),
  ('Perjalanan dua jam tidak ditempuh dengan jalan kaki.', '歩いて 店 へ 行きます 。', 'Aku berjalan kaki ke toko.')],
 'Jawaban benar: kereta. {～ で} setelah alat transportasi = naik/dengan ~: {電車 で 行きます}.', ('バス で 行きます 。', 'Aku pergi naik bus.'),
 ['{で} = alat atau cara: {電車 で}.', '{家族 と} = bersama keluarga (teman perjalanan).'])
q('おばあさん の 家 まで どのくらい かかります か 。', 'Berapa lama perjalanan ke rumah nenek?', ['二時間', '三十分', '十分', '五時間'], 0, 'tersurat: waktu',
 [('Kalimat kedua: “電車 で 二時間 かかります”. Jadi {二時間} (nijikan), dua jam.', '二時間 かかります 。', 'Memakan waktu dua jam.'),
  ('Tiga puluh menit adalah lama menunggu di kuil (cerita lain), bukan perjalanan ini.', '三十分 待ちます 。', 'Aku menunggu tiga puluh menit.'),
  ('Sepuluh menit terlalu singkat untuk rumah yang disebut jauh.', '十分 かかります 。', 'Memakan waktu sepuluh menit.'),
  ('Lima jam tidak disebut dalam cerita.', '五分 待ちます 。', 'Aku menunggu lima menit.')],
 'Jawaban benar: dua jam. {遠い です} (jauh) lalu {二時間 かかります} (memakan waktu dua jam).', ('三十分 かかります 。', 'Memakan waktu tiga puluh menit.'),
 ['{かかります} = memakan (waktu atau biaya).', '{時間} (jikan) = jam (lama waktu): {二時間} = dua jam.'])
q('私 は だれ から お年玉 を もらいます か 。', 'Dari siapa ia menerima otoshidama?', ['おじいさん', 'おばあさん', '父', '友だち'], 0, 'tersurat: orang',
 [('Kalimat keempat: “私 は おじいさん から お年玉 を もらいます”. Jadi {おじいさん} (ojiisan), kakek.', 'おじいさん から お年玉 を もらいます 。', 'Aku menerima otoshidama dari kakek.'),
  ('Nenek menghidangkan osechi dan mochi, bukan memberi otoshidama.', 'おばあさん は おせち を 出します 。', 'Nenek menghidangkan osechi.'),
  ('Ayah tidak disebut sebagai pemberi.', '父 は 電車 で 来ます 。', 'Ayah datang naik kereta.'),
  ('Teman tidak disebut dalam cerita ini.', '友だち に 本 を あげます 。', 'Aku memberi buku kepada temanku.')],
 'Jawaban benar: kakek. {～ から ～ を もらいます} = menerima ~ dari ~: {おじいさん から お年玉 を もらいます}.', ('友だち から 手紙 を もらいます 。', 'Aku menerima surat dari temanku.'),
 ['{から} setelah orang = dari (pemberi).', '{お年玉} (otoshidama) = uang tahun baru yang diberikan kepada anak-anak (kata tambahan).'])
q('おばあさん は どうして 「 来年 も 来て ください 」 と 言います か 。', 'Mengapa nenek berkata “Tahun depan datanglah lagi”?', ['私 が 来て うれしい から', '家 が きれい だ から', '薬 を 飲みます から', '犬 が 好き だ から'], 0, 'tersirat: alasan',
 [('Nenek menyambut cucunya dengan hangat dan menghidangkan makanan; ucapannya menunjukkan ia senang cucunya datang (tidak dikatakan langsung).', '私 が 来て 、 おばあさん は うれしい です 。', 'Nenek senang karena aku datang.'),
  ('Kebersihan rumah tidak dibahas dalam cerita.', '家 は きれい です 。', 'Rumahnya bersih.'),
  ('Obat tidak disebut dalam cerita.', '薬 を 飲みます 。', 'Aku minum obat.'),
  ('Anjing tidak disebut dalam cerita ini.', '犬 は かわいい です 。', 'Anjingnya lucu.')],
 'Jawaban benar: karena nenek senang cucunya datang. Ia menghidangkan {おせち と おもち} lalu mengajak {来年 も 来て ください}.', ('また 来て ください 。', 'Silakan datang lagi.'),
 ['Soal tersirat: undangan “datang lagi” = senang bertemu.', '{来年} (rainen) = tahun depan; tidak memakai {に}.'])
q('お年玉 を もらって 、 私 は どう です か 。', 'Bagaimana perasaan gadis itu setelah menerima otoshidama?', ['うれしい です', 'こわい です', 'おこって います', '痛い です'], 0, 'tersirat: perasaan',
 [('Ia berkata “ありがとう ございます” dan berencana membeli buku baru: ia senang (perasaan tidak disebut langsung).', '私 は うれしい です 。', 'Aku senang.'),
  ('Tidak ada hal yang menakutkan dalam cerita.', 'あれ は こわい です 。', 'Itu menakutkan.'),
  ('Ia berterima kasih, jadi ia tidak marah.', '父 は おこって います 。', 'Ayah marah.'),
  ('Tidak ada yang sakit dalam cerita ini.', '頭 が 痛い です 。', 'Kepalaku sakit.')],
 'Jawaban benar: senang. Setelah menerima otoshidama ia berkata {ありがとう ございます} dan berencana {新しい 本 を 買います}.', ('お年玉 を もらって うれしい です 。', 'Aku senang menerima otoshidama.'),
 ['Soal tersirat: ucapan terima kasih dan rencana membeli = senang.', '{うれしい} = senang (kata tambahan).'])

# ===== Dialog
q('二人|ふたり は どこ で 会います か 。', 'Di mana kedua orang itu akan bertemu?', ['駅 の 前', '神社 の 前', '会社 の 前', '家 の 前'], 0, 'tersurat: tempat',
 [('Tanaka berkata “九時 に 駅 の 前 で 会いましょう”. Jadi {駅 の 前}, di depan stasiun.', '駅 の 前 で 会います 。', 'Kami bertemu di depan stasiun.'),
  ('Kuil adalah tujuan mereka, bukan tempat bertemu.', '神社 へ 行きます 。', 'Aku pergi ke kuil.'),
  ('Kantor tidak disebut dalam dialog.', '会社 の 前 に 犬 が います 。', 'Di depan kantor ada anjing.'),
  ('Rumah tidak disebut sebagai tempat bertemu.', '家 の 前 に 車 が あります 。', 'Di depan rumah ada mobil.')],
 'Jawaban benar: di depan stasiun. {～ で 会いましょう} = “ayo bertemu di ~”; {で} menandai tempat kegiatan.', ('店 の 前 で 会いましょう 。', 'Ayo bertemu di depan toko.'),
 ['{～ ましょう} = ayo ~ (ajakan).', '{～ ませんか} = maukah ~? (ajakan sopan).'])
q('女 の 人 は 今日 の 夜 、 何 を します か 。', 'Apa yang akan dilakukan perempuan itu malam ini?', ['年越しそば を 食べます', '神社 へ 行きます', '会社 で 仕事 を します', '映画 を 見ます'], 0, 'tersirat: tindakan berikut',
 [('Ia membeli soba tahun baru pada 31 Desember: berarti malam ini ia akan memakannya (tidak dikatakan langsung).', '夜 、 年越しそば を 食べます 。', 'Malam hari aku makan soba tahun baru.'),
  ('Hatsumoude dilakukan pada 1 Januari, bukan pada malam 31 Desember.', '一月 一日|ついたち に 神社 へ 行きます 。', 'Pada 1 Januari aku pergi ke kuil.'),
  ('Pekerjaan kantor tidak dibahas dalam dialog.', '会社 で 仕事 を します 。', 'Aku bekerja di kantor.'),
  ('Film tidak dibahas dalam dialog.', '映画 を 見ます 。', 'Aku menonton film.')],
 'Jawaban benar: makan soba tahun baru. Ia bertanya letak {年越しそば}, hari ini {大みそか}, lalu membelinya: tujuan membelinya adalah memakannya malam ini.', ('今日 は 家 で 年越しそば を 食べます 。', 'Hari ini aku makan soba tahun baru di rumah.'),
 ['Soal tersirat: tindakan membeli → tujuan memakai.', '{あそこ} (asoko) = di sana (jauh dari pembicara dan pendengar).'])
q('今日 は どんな 日 です か 。', 'Hari itu hari apa?', ['お正月', '大みそか', '夏休み', '誕生日'], 0, 'tersirat: situasi',
 [('Mereka berkata “あけまして おめでとう” dan membicarakan hatsumoude: itu hari-hari {お正月} (tahun baru).', '今日 は お正月 です 。', 'Hari ini tahun baru.'),
  ('Pada malam tahun baru orang berkata “よい お年 を”, bukan “あけまして おめでとう”.', '今日 は 大みそか です 。', 'Hari ini malam tahun baru.'),
  ('Liburan musim panas tidak ada hubungannya dengan salam dan kuil.', '夏 は 暑い です 。', 'Musim panas panas.'),
  ('Tidak ada yang berbicara tentang ulang tahun.', '今日 は 母 の 誕生日 です 。', 'Hari ini ulang tahun ibu.')],
 'Jawaban benar: tahun baru. Salam {あけまして おめでとう ございます} diucapkan setelah tahun berganti, dan {神社 へ 行きます} = hatsumoude.', ('あけまして おめでとう ございます 。', 'Selamat tahun baru.'),
 ['Soal tersirat: salam dan kegiatan menunjukkan hari apa.', '{お正月} (oshougatsu) = tahun baru (kata tambahan).'])
q('女 の 人 は 休み に 何 を します か 。', 'Apa yang akan dilakukan perempuan itu saat libur?', ['旅行 に 行きます', '家 で 休みます', '神社 へ 行きます', '仕事 を します'], 0, 'tersurat: kegiatan',
 [('Kimura berkata “家族 と 旅行 に 行きます”. Jadi {旅行 に 行きます}, pergi berwisata.', '旅行 に 行きます 。', 'Aku pergi berwisata.'),
  ('Yang istirahat di rumah adalah Tanaka, bukan Kimura.', '家 で 休みます 。', 'Aku istirahat di rumah.'),
  ('Kuil tidak disebut dalam dialog ini.', '神社 へ 行きます 。', 'Aku pergi ke kuil.'),
  ('Mereka sedang membicarakan libur, bukan pekerjaan.', '仕事 を します 。', 'Aku bekerja.')],
 'Jawaban benar: pergi berwisata. {～ に 行きます} = pergi untuk ~: {旅行 に 行きます}; ia pergi bersama {家族} (keluarga).', ('買い物 に 行きます 。', 'Aku pergi berbelanja.'),
 ['{N に 行きます} = pergi untuk melakukan N (tujuan).', '{よい お年 を} = ucapan perpisahan akhir tahun (“semoga tahun barumu baik”).'])
q('男 の 子 は この あと 何 を します か 。', 'Apa yang akan dilakukan anak laki-laki itu setelah ini?', ['年賀状 を 書きます', '切手 を 買います', 'ポスト に 出します', '寝ます'], 0, 'tersirat: tindakan berikut',
 [('Ia berkata “まだ です 。 今 から 書きます”: setelah percakapan ini ia mulai menulis kartu tahun baru.', '今 から 年賀状 を 書きます 。', 'Sekarang aku mulai menulis kartu tahun baru.'),
  ('Perangko sudah dibeli (“はい 、 買いました”), jadi tidak perlu dibeli lagi.', '切手 を 買います 。', 'Aku membeli perangko.'),
  ('Mengirim ke kotak pos baru dilakukan besok, bukan setelah ini.', 'あした ポスト に 出します 。', 'Besok aku kirim ke kotak pos.'),
  ('Tidur tidak disebut dalam dialog.', '早く 寝ます 。', 'Aku tidur lebih awal.')],
 'Jawaban benar: menulis kartu tahun baru. {まだ です} = belum; {今 から 書きます} = mulai menulis dari sekarang.', ('今 から 手紙 を 書きます 。', 'Sekarang aku mulai menulis surat.'),
 ['{まだ です} = belum (menjawab “sudah ~?”).', '{年賀状} (nengajou) = kartu ucapan tahun baru (kata tambahan).'])

# ---------- rotasi posisi jawaban benar (supaya tidak selalu A) ----------
_ROT = [1, 2, 3, 0, 2, 3, 1, 0, 2, 1, 2, 0, 3, 1, 2, 3, 1, 0, 2, 1]
for _i, _q in enumerate(Q):
    _k = _ROT[_i] % 4
    _q['opts'] = _q['opts'][_k:] + _q['opts'][:_k]
    _q['why'] = _q['why'][_k:] + _q['why'][:_k]
    _q['ans'] = (_q['ans'] - _k) % 4
