"""Data Listening-36 (Jepang JLPT N5, Selasa 22 Des 2026): 3 cerita x 5 soal + 5 dialog singkat x 1 soal = 20 soal.
Tema: cuaca dan musim (piknik di taman saat hujan, kota bersalju di rumah nenek, hari panas di pantai;
kafe, telepon, jalan musim dingin, rumah, halte bus)."""
import re
import ja1208_lib as L
import ja1217_l_data as _OLD   # mengisi L.LEX dasar (kamus kanji->kana) yang sudah ada
from ja1208_lib import Sent, auto_tr, rich

L.FIX.clear(); L.GLOSS.clear()
L.LEX.update({
 '天気': 'てんき', '雨': 'あめ', '雪': 'ゆき', '風': 'かぜ', '春': 'はる', '夏': 'なつ', '秋': 'あき', '冬': 'ふゆ', '暑い': 'あつい', '寒い': 'さむい', '涼しい': 'すずしい', '暖かい': 'あたたかい',
 '晴れ': 'はれ', '曇り': 'くもり', '傘': 'かさ', '降ります': 'ふります', '降りません': 'ふりません', '帽子': 'ぼうし', '空': 'そら', '四月': 'しがつ', '八月': 'はちがつ', '木': 'き', '下': 'した',
 '二時': 'にじ', '使います': 'つかいます', '青い': 'あおい', '冷たい': 'つめたい', '少し': 'すこし', '北': 'きた', '町': 'まち', '冬休み': 'ふゆやすみ', '窓': 'まど', '外': 'そと', '白い': 'しろい',
 '着ます': 'きます', '作ります': 'つくります', '手': 'て', '熱い': 'あつい', '入ります': 'はいります', '人形': 'にんぎょう', '海': 'うみ', '家族': 'かぞく', '弟': 'おとうと', '泳ぎます': 'およぎます',
 '夕方': 'ゆうがた', '日': 'ひ', '一番': 'いちばん', '忘れました': 'わすれました', '思います': 'おもいます', '洗濯': 'せんたく', '映画': 'えいが', '駅': 'えき', '近い': 'ちかい', '早く': 'はやく',
 '見ます': 'みます', '今日': 'きょう', '明日': 'あした', '男': 'おとこ', '女': 'おんな', '楽しい': 'たのしい', '好き': 'すき', '帰ります': 'かえります', '来ます': 'きます', '行きます': 'いきます',
 '食べます': 'たべます', '飲みます': 'のみます', '持ちます': 'もちます', '弁当': 'べんとう', '友だち': 'ともだち', '私たち': 'わたしたち', '私': 'わたし', '二人': 'ふたり', '一つ': 'ひとつ', '二つ': 'ふたつ',
 '小さい': 'ちいさい', '大きい': 'おおきい', '出します': 'だします', '言います': 'いいます', '母': 'はは', '父': 'ちち', '家': 'いえ', '中': 'なか', '前': 'まえ', '時': 'じ', '人': 'ひと', '何': 'なに',
 '何時': 'なんじ', '朝': 'あさ', '夜': 'よる', '今': 'いま', '日曜日': 'にちようび', '土曜日': 'どようび', '公園': 'こうえん', '店': 'みせ', '電話': 'でんわ', '毎日': 'まいにち', '一': 'いち', '二': 'に',
 '三': 'さん', '四': 'よん', '五': 'ご', '六': 'ろく', '七': 'なな', '八': 'はち', '九': 'きゅう', '十': 'じゅう', '三時': 'さんじ', '四時': 'よじ', '五時': 'ごじ', '六時': 'ろくじ', '七時': 'しちじ',
 '九時': 'くじ', '一時': 'いちじ', '半': 'はん', '安い': 'やすい', '高い': 'たかい', '買います': 'かいます', '見て': 'みて', '遠い': 'とおい', '寝ます': 'ねます', '休みます': 'やすみます',
 '子ども': 'こども', 'お母さん': 'おかあさん', '友達': 'ともだち', '手伝って': 'てつだって', '歌': 'うた', '歌います': 'うたいます', '走ります': 'はしります', '料理': 'りょうり', '買い物': 'かいもの',
 '入りません': 'はいりません', '帰りました': 'かえりました', '強い': 'つよい', '思う': 'おもう', '持つ': 'もつ', '降る': 'ふる', '帰る': 'かえる', 'バス停': 'バスてい', '使う': 'つかう', '季節': 'きせつ',
 '会います': 'あいます', '財布': 'さいふ', '言って': 'いって', '見ましょう': 'みましょう', '行きません': 'いきません', '行きました': 'いきました', '学校': 'がっこう', '飲んで': 'のんで',
})
PL = L.PLAIN
L.FIX.update({'天気': 1, '雨': 2, '雪': 3, '風': 4, '春': 5, '夏': 6, '冬': 7, '暑い': 1, '寒い': 2, '涼しい': 3, '暖かい': 4, '晴れ': 5, '傘': 6, '降ります': 7, '帽子': 1, 'コート': 2, '曇り': 3,
              '公園': 4, '海': 5, '弁当': 6, '空': 7, '冷たい': 1, '熱い': 2, '洗濯': 3, '映画': 4, '駅': 5, '木': 6, '町': 7, 'お茶': 3, 'さくら': 6, '人形': 5})
S = Sent

L.GLOSS.update({
 '天気': ['cuaca'], '雨': ['hujan'], '雪': ['salju'], '風': ['angin'], '春': ['musim semi'], '夏': ['musim panas'], '冬': ['musim dingin'], '暑い': ['panas', 'terpanas'], '寒い': ['dingin'], '涼しい': ['sejuk'],
 '暖かい': ['hangat'], '晴れ': ['cerah'], '傘': ['payung'], '降ります': ['turun', 'jatuh'], '帽子': ['topi'], 'コート': ['mantel', 'jaket'], '曇り': ['berawan'], '公園': ['taman'], '海': ['laut', 'pantai'],
 '弁当': ['bento'], '空': ['langit'], '冷たい': ['dingin'], '熱い': ['panas'], '洗濯': ['mencuci', 'cucian'], '映画': ['film'], '駅': ['stasiun'], '木': ['pohon'], 'お茶': ['teh'], 'さくら': ['sakura'],
 '人形': ['boneka salju', 'boneka'], '私': ['aku', 'saya'], 'ぼく': ['aku'], '友だち': ['temanku', 'teman'], '二人': ['berdua'], '母': ['ibu'], '父': ['ayah'], '弟': ['adikku', 'adik'], '家': ['rumah'],
 '来ます': ['datang'], '食べます': ['makan'], '飲みます': ['minum'], '楽しい': ['menyenangkan'], '好き': ['suka'], '使います': ['memakai'], '出します': ['mengeluarkan'], '帰ります': ['pulang'], '見ます': ['menonton', 'melihat'],
 '朝': ['pagi'], '夕方': ['sore'], '日曜日': ['hari Minggu'], '土曜日': ['hari Sabtu'], '四月': ['bulan April'], '八月': ['bulan Agustus'], '近い': ['dekat'], '早く': ['cepat'],
 '忘れました': ['lupa', 'tertinggal'], '泳ぎます': ['berenang'], '作ります': ['membuat'], '着ます': ['mengenakan', 'memakai'], '入ります': ['masuk'], '北': ['utara'], '町': ['kota'], '外': ['luar'],
})

# ---------- CERITA ----------
STORIES = [
 ('s1', '春 の 公園', 'Taman di musim semi', 'f', 'Seorang perempuan dan temannya piknik di taman saat musim semi, lalu hujan turun di tengah makan siang.', [
  ('四月 に 、 私 は 友だち と 公園 へ 行きました 。', 'Pada bulan April, aku pergi ke taman bersama temanku.'),
  ('春 です から 、 天気 は とても いい です 。', 'Karena musim semi, cuacanya sangat bagus.'),
  ('風 は 少し 冷たい です が 、 空 は 青い です 。', 'Anginnya agak dingin, tetapi langitnya biru.'),
  ('公園 に さくら が たくさん あります 。', 'Di taman ada banyak bunga sakura.'),
  ('私たち は 木 の 下 で 弁当 を 食べます 。', 'Kami makan bento di bawah pohon.'),
  ('でも 、 二時 ごろ 雨 が 降ります 。', 'Tetapi sekitar jam dua, hujan turun.'),
  ('友だち は 小さい 傘 を 出します 。 二人 で 一つ の 傘 を 使います 。', 'Temanku mengeluarkan payung kecil. Kami berdua memakai satu payung.'),
  ('雨 の 公園 も きれい です 。 私 は 春 が 好き です 。', 'Taman saat hujan pun indah. Aku suka musim semi.'),
 ]),
 ('s2', '北 の 町 の 冬', 'Musim dingin di kota utara', 'm', 'Seorang anak laki-laki menghabiskan liburan musim dingin di rumah neneknya di kota bersalju.', [
  ('冬休み に 、 ぼく は 北 の 町 の おばあさん の 家 へ 行きました 。', 'Pada liburan musim dingin, aku pergi ke rumah nenekku di kota utara.'),
  ('そこ は とても 寒い です 。 雪 が たくさん あります 。', 'Di sana sangat dingin. Ada banyak salju.'),
  ('朝 、 外 は 白い です 。 雪 が 降ります 。', 'Pagi hari, di luar putih. Salju turun.'),
  ('おばあさん は 「 外 は 寒い です から 、 コート を 着ます よ 」 と 言います 。', 'Nenek berkata: “Karena di luar dingin, pakailah mantel.”'),
  ('ぼく は コート を 着ます 。 外 で 雪 の 人形 を 作ります 。', 'Aku memakai mantel. Di luar aku membuat boneka salju.'),
  ('とても 楽しい です が 、 手 が いたい です 。', 'Sangat menyenangkan, tetapi tanganku sakit.'),
  ('ぼく は すぐ 家 へ 入ります 。', 'Aku segera masuk ke rumah.'),
  ('おばあさん は 熱い お茶 を 出します 。 ぼく は 「 あたたかい です 。 」 と 言います 。', 'Nenek mengeluarkan teh panas. Aku berkata: “Hangat.”'),
 ]),
 ('s3', '夏 の 海', 'Pantai di musim panas', 'f', 'Sebuah keluarga pergi ke pantai pada hari yang sangat panas; seorang anak perempuan lupa membawa topi.', [
  ('八月 の 日曜日 、 私 は 家族 と 海 へ 行きました 。', 'Hari Minggu bulan Agustus, aku pergi ke pantai bersama keluargaku.'),
  ('空 は 晴れ です 。 とても 暑い です 。', 'Langit cerah. Sangat panas.'),
  ('父 は 「 今日 は 一番 暑い 日 です よ 。 」 と 言います 。', 'Ayah berkata: “Hari ini hari yang paling panas.”'),
  ('私 は 帽子 を 家 に 忘れました 。', 'Aku lupa membawa topiku di rumah.'),
  ('母 は 大きい 傘 を 出します 。 私たち は 傘 の 下 に 入ります 。', 'Ibu mengeluarkan payung besar. Kami masuk ke bawah payung.'),
  ('弟 は 海 で 泳ぎます 。 私 は 冷たい ジュース を 飲みます 。', 'Adikku berenang di laut. Aku minum jus dingin.'),
  ('夕方 、 風 が 涼しい です 。', 'Sore hari, anginnya sejuk.'),
  ('私 は 「 夏 は 暑い です が 、 海 は いい です ね 。 」 と 言います 。', 'Aku berkata: “Musim panas memang panas, tetapi pantai itu bagus, ya.”'),
 ]),
]

# ---------- DIALOG ----------
DIALOGS = [
 ('d1', 'カフェ', 'Di kafe', 'Seorang pelanggan kepanasan dan memesan minuman di kafe.', [
  ('f', 'お客さん', '今日 は とても 暑い です ね 。', 'Hari ini panas sekali, ya.'),
  ('m', '店 の 人', 'そう です ね 。 冷たい お茶 は どう です か 。', 'Betul. Bagaimana kalau teh dingin?'),
  ('f', 'お客さん', 'じゃ 、 それ を ふたつ ください 。', 'Kalau begitu, tolong dua yang itu.'),
 ]),
 ('d2', '電話', 'Telepon', 'Dua teman berbicara lewat telepon tentang cuaca besok dan rencana mereka.', [
  ('f', 'ゆか', 'もしもし 。 明日 の 天気 は どう です か 。', 'Halo. Bagaimana cuaca besok?'),
  ('m', 'けんた', '雨 です よ 。', 'Hujan.'),
  ('f', 'ゆか', 'じゃ 、 公園 へ は 行きません ね 。', 'Kalau begitu, kita tidak jadi ke taman, ya.'),
  ('m', 'けんた', 'はい 。 家 で 映画 を 見ましょう 。', 'Ya. Ayo nonton film di rumah.'),
 ]),
 ('d3', '寒い 道', 'Di jalan musim dingin', 'Dua orang berpapasan di jalan pada hari yang dingin.', [
  ('m', '男 の 人', '今日 は 寒い です ね 。', 'Hari ini dingin, ya.'),
  ('f', '女 の 人', 'はい 、 夕方 から 雪 が 降ります よ 。', 'Ya. Mulai sore akan turun salju.'),
  ('m', '男 の 人', 'じゃ 、 早く 家 へ 帰ります 。', 'Kalau begitu, aku akan cepat pulang ke rumah.'),
 ]),
 ('d4', '家', 'Di rumah', 'Seorang ibu dan anaknya membicarakan cuaca hari ini.', [
  ('f', 'お母さん', '今日 は 晴れ です から 、 洗濯 を します 。', 'Karena hari ini cerah, ibu mencuci baju.'),
  ('m', '子ども', 'ぼく は 公園 で サッカー を します 。', 'Aku main sepak bola di taman.'),
  ('f', 'お母さん', '夕方 、 雨 が 降ります よ 。 早く 帰ります ね 。', 'Sore nanti hujan turun, lho. Pulangnya cepat, ya.'),
 ]),
 ('d5', 'バス停', 'Di halte bus', 'Hujan tiba-tiba turun di halte bus dan seorang perempuan tidak membawa payung.', [
  ('f', '女 の 人', 'あ 、 雨 です 。 傘 が ありません 。', 'Ah, hujan. Aku tidak punya payung.'),
  ('m', '男 の 人', 'この 傘 を 使います か 。', 'Mau memakai payung ini?'),
  ('f', '女 の 人', 'ありがとう 。 でも 、 あなた は ？', 'Terima kasih. Tapi, kamu bagaimana?'),
  ('m', '男 の 人', 'だいじょうぶ です 。 私 の 家 は 近い です から 。', 'Tidak apa-apa. Karena rumahku dekat.'),
 ]),
]

# ---------- SOAL ----------
Q = []
def q(qd, qtr, opts, ans, kind, why, right, ex2, tips):
    Q.append(dict(q=qd, qtr=qtr, opts=opts, ans=ans, kind=kind, why=why, right=right, ex2=ex2, tips=tips))

# ===== Cerita 1: taman musim semi
q('私たち は どこ で 弁当 を 食べます か 。', 'Di mana mereka makan bento?', ['木 の 下', '駅 の 前', '家 の 中', '店 の 外'], 0, 'tersurat: tempat',
 [('Kalimat kelima: “木 の 下 で 弁当 を 食べます”. Jadi {木 の 下} (ki no shita), di bawah pohon.', '木 の 下 で 休みます 。', 'Aku istirahat di bawah pohon.'),
  ('Stasiun tidak disebut sama sekali; mereka berada di taman.', '駅 の 前 に 店 が あります 。', 'Di depan stasiun ada toko.'),
  ('Mereka berada di taman, bukan di rumah.', '家 の 中 は あたたかい です 。', 'Di dalam rumah hangat.'),
  ('Tidak ada toko di cerita ini; makan dilakukan di bawah pohon.', '店 の 外 に 人 が います 。', 'Di luar toko ada orang.')],
 'Jawaban benar: di bawah pohon. {で} menandai tempat kegiatan: {木 の 下 で 食べます}.', ('公園 で 弁当 を 食べます 。', 'Aku makan bento di taman.'),
 ['{～ で ～ を 食べます} = makan ~ di (tempat).', '{下} (shita) = bawah; {木 の 下} = di bawah pohon.'])
q('何時 ごろ 雨 が 降ります か 。', 'Sekitar jam berapa hujan turun?', ['一時 ごろ', '二時 ごろ', '三時 ごろ', '四時 ごろ'], 1, 'tersurat: waktu',
 [('Jam satu tidak disebut; hujan turun satu jam kemudian.', '一時 に 食べます 。', 'Aku makan jam satu.'),
  ('Kalimat keenam: “二時 ごろ 雨 が 降ります”. Jadi {二時 ごろ} (niji goro).', '二時 ごろ 雨 が 降ります 。', 'Sekitar jam dua hujan turun.'),
  ('Jam tiga tidak disebut dalam cerita.', '三時 に 帰ります 。', 'Aku pulang jam tiga.'),
  ('Jam empat tidak disebut dalam cerita.', '四時 に 駅 へ 行きます 。', 'Aku pergi ke stasiun jam empat.')],
 'Jawaban benar: sekitar jam dua. {ごろ} (goro) = sekitar (waktu) dan dipasang setelah jam.', ('九時 ごろ 駅 へ 行きます 。', 'Aku pergi ke stasiun sekitar jam sembilan.'),
 ['{～ ごろ} = sekitar (waktu); {ぐらい} dipakai untuk lama waktu.', '{二時} (niji) = jam dua; {雨 が 降ります} = hujan turun.'])
q('雨 の とき 、 だれ が 傘 を 出します か 。', 'Saat hujan, siapa yang mengeluarkan payung?', ['私', '友だち', '母', '公園 の 人'], 1, 'tersurat: pelaku',
 [('Penutur justru tidak membawa payung; ia memakai payung temannya.', '私 は 傘 が ありません 。', 'Aku tidak punya payung.'),
  ('Kalimat ketujuh: “友だち は 小さい 傘 を 出します”. Jadi {友だち} (tomodachi).', '友だち は 傘 を 出します 。', 'Temanku mengeluarkan payung.'),
  ('Ibu tidak muncul dalam cerita ini.', '母 は 家 に います 。', 'Ibu ada di rumah.'),
  ('Orang lain di taman tidak disebut.', '公園 に 人 が います 。', 'Di taman ada orang.')],
 'Jawaban benar: temannya. Pelaku ditandai {は}: {友だち は 傘 を 出します}.', ('母 は 傘 を 出します 。', 'Ibu mengeluarkan payung.'),
 ['{出します} (dashimasu) = mengeluarkan.', 'Cari subjek kalimat: kata sebelum {は}.'])
q('どうして 二人 で 一つ の 傘 を 使います か 。', 'Mengapa mereka berdua memakai satu payung?', ['私 は 傘 が ない から', '傘 が 好き だ から', '雨 が 少ない から', '友だち が 傘 を 買います から'], 0, 'tersirat: alasan',
 [('Penutur tidak berkata “aku tidak punya payung”, tetapi hanya temannya yang mengeluarkan payung kecil. Jadi alasan yang masuk akal: penutur tidak membawa payung (tidak diucapkan langsung).', '私 は 傘 が ありません 。', 'Aku tidak punya payung.'),
  ('Cerita tidak menyebut soal suka payung.', '私 は 傘 が 好き です 。', 'Aku suka payung.'),
  ('Hujan turun; cerita tidak berkata hujan sedikit.', '雨 が 降ります 。', 'Hujan turun.'),
  ('Tidak ada yang membeli payung di cerita ini.', '傘 を 買います 。', 'Aku membeli payung.')],
 'Jawaban benar: karena penutur tidak punya payung. Satu payung kecil dipakai berdua artinya hanya satu orang yang membawa payung.', ('傘 が ない です から 、 雨 の 日 は 家 に います 。', 'Karena tidak punya payung, di hari hujan aku di rumah.'),
 ['Soal tersirat: bayangkan apa yang terjadi sebelum kalimat itu.', '{二人 で 一つ} = satu untuk berdua.'])
q('雨 の 公園 に ついて 、 私 は どう 思います か 。', 'Bagaimana pendapat penutur tentang taman saat hujan?', ['雨 でも きれい だ と 思います', '雨 の 日 は きらい だ と 思います', '雨 の 日 は 公園 へ 行きません', '雨 の 公園 は 人 が 多い と 思います'], 0, 'tersirat: pendapat',
 [('Kalimat terakhir: “雨 の 公園 も きれい です”. Penutur merasa taman tetap indah saat hujan.', '雨 の 日 も きれい です 。', 'Hari hujan pun indah.'),
  ('Penutur tidak berkata benci hujan; ia memuji taman saat hujan.', '雨 の 日 は きらい です 。', 'Aku tidak suka hari hujan.'),
  ('Penutur tetap berada di taman saat hujan; ia tidak berhenti pergi.', '雨 の 日 は 行きません 。', 'Di hari hujan aku tidak pergi.'),
  ('Jumlah orang tidak dibahas dalam cerita.', '公園 に 人 が たくさん います 。', 'Di taman banyak orang.')],
 'Jawaban benar: tetap indah meski hujan. Penutur memakai {も} (juga/pun): {雨 の 公園 も きれい です}.', ('雪 の 町 も きれい です 。', 'Kota yang bersalju pun indah.'),
 ['{も} = juga / pun.', 'Soal tersirat: perhatikan perasaan penutur pada kalimat terakhir.'])

# ===== Cerita 2: kota utara musim dingin
q('北 の 町 は どんな です か 。', 'Bagaimana keadaan kota di utara?', ['暑い です', '寒い です', '涼しい です', '暖かい です'], 1, 'tersurat: cuaca',
 [('{暑い} (atsui) = panas; kota itu justru dingin.', '夏 は 暑い です 。', 'Musim panas itu panas.'),
  ('Kalimat kedua: “そこ は とても 寒い です”. Jadi {寒い} (samui).', '冬 は 寒い です 。', 'Musim dingin itu dingin.'),
  ('{涼しい} (suzushii) = sejuk; tidak sesuai dengan cerita.', '秋 は 涼しい です 。', 'Musim gugur itu sejuk.'),
  ('{暖かい} (atatakai) = hangat; di luar itu dingin, bukan hangat.', '春 は 暖かい です 。', 'Musim semi itu hangat.')],
 'Jawaban benar: dingin. {とても 寒い です} = sangat dingin.', ('今日 は とても 寒い です 。', 'Hari ini sangat dingin.'),
 ['{寒い} (samui) = dingin (cuaca); {冷たい} (tsumetai) = dingin (benda).', '{とても} = sangat.'])
q('ぼく は 外 で 何 を 作ります か 。', 'Apa yang dibuat anak itu di luar?', ['雪 の 人形', '大きい 家', '熱い お茶', 'コート'], 0, 'tersurat: kegiatan',
 [('Kalimat kelima: “外 で 雪 の 人形 を 作ります”. Jadi {雪 の 人形} (yuki no ningyou), boneka salju.', '雪 の 人形 を 作ります 。', 'Aku membuat boneka salju.'),
  ('Rumah sudah ada; ia tidak membuat rumah.', '大きい 家 が あります 。', 'Ada rumah besar.'),
  ('Teh dikeluarkan oleh nenek, bukan dibuat di luar.', '熱い お茶 を 飲みます 。', 'Aku minum teh panas.'),
  ('Mantel dipakai, bukan dibuat.', 'コート を 着ます 。', 'Aku memakai mantel.')],
 'Jawaban benar: boneka salju. {～ を 作ります} = membuat ~; {雪 の 人形} = boneka dari salju.', ('母 は 料理 を 作ります 。', 'Ibu membuat masakan.'),
 ['{作ります} (tsukurimasu) = membuat.', '{雪} (yuki) = salju.'])
q('どうして ぼく は コート を 着ます か 。', 'Mengapa anak itu memakai mantel?', ['外 は 寒い から', '外 は 暑い から', '家 は 寒い から', 'おばあさん が 好き だ から'], 0, 'tersurat: alasan',
 [('Nenek berkata “外 は 寒い です から 、 コート を 着ます よ”. {から} menyatakan alasan.', '寒い です から 、 コート を 着ます 。', 'Karena dingin, aku memakai mantel.'),
  ('Cuacanya dingin, bukan panas.', '外 は 暑い です 。', 'Di luar panas.'),
  ('Yang dingin adalah di luar, bukan di dalam rumah.', '家 は あたたかい です 。', 'Rumah hangat.'),
  ('Alasannya adalah cuaca, bukan perasaan terhadap nenek.', 'おばあさん は 好き です 。', 'Aku suka nenek.')],
 'Jawaban benar: karena di luar dingin. Pola alasan: {～ です から 、 ～} = karena ~, maka ~.', ('雨 です から 、 傘 を 使います 。', 'Karena hujan, aku memakai payung.'),
 ['{から} diletakkan setelah alasan.', '{着ます} (kimasu) = memakai pakaian.'])
q('どうして おばあさん は 熱い お茶 を 出します か 。', 'Mengapa nenek mengeluarkan teh panas?', ['ぼく が 寒い と 思う から', 'お茶 が 安い から', 'お客さん が 来る から', 'ぼく が お茶 が 好き だ から'], 0, 'tersirat: alasan',
 [('Cerita tidak menyebut alasan itu, tetapi anak itu masuk setelah tangannya sakit karena dingin. Jadi nenek memberi teh panas supaya ia hangat (tidak diucapkan langsung).', '寒い です から 、 熱い お茶 を 飲みます 。', 'Karena dingin, aku minum teh panas.'),
  ('Harga teh tidak dibahas.', 'お茶 は 安い です 。', 'Tehnya murah.'),
  ('Tidak ada tamu yang disebut dalam cerita.', 'お客さん が 来ます 。', 'Tamu datang.'),
  ('Cerita tidak berkata anak itu suka teh; ia hanya berkata “hangat”.', 'ぼく は お茶 が 好き です 。', 'Aku suka teh.')],
 'Jawaban benar: karena anak itu kedinginan. Setelah teh, ia berkata “あたたかい です”: tubuhnya menjadi hangat.', ('熱い お茶 は あたたかい です 。', 'Teh panas itu hangat.'),
 ['Soal tersirat: hubungkan kalimat ketujuh (masuk rumah) dan kalimat terakhir (hangat).', '{熱い} (atsui) = panas (benda); {暑い} = panas (cuaca).'])
q('おばあさん の 家 に ついて 、 ぼく は どう 思います か 。', 'Bagaimana pendapat anak itu tentang rumah nenek?', ['外 より あたたかくて いい 家 だ と 思います', '外 より 寒い と 思います', '大きい から きらい だ と 思います', '雪 が 多い から いや だ と 思います'], 0, 'tersirat: kesimpulan',
 [('Setelah masuk dan minum teh ia berkata “あたたかい です”. Jadi rumah itu lebih hangat daripada di luar (tidak diucapkan langsung).', '家 の 中 は あたたかい です 。', 'Di dalam rumah hangat.'),
  ('Di luar dingin; rumah nenek justru hangat.', '外 は 寒い です 。', 'Di luar dingin.'),
  ('Ukuran rumah tidak dibahas.', '大きい 家 です 。', 'Rumah yang besar.'),
  ('Anak itu bermain salju dengan senang; ia tidak menolak salju.', '雪 の 人形 は 楽しい です 。', 'Boneka salju itu menyenangkan.')],
 'Jawaban benar: rumah nenek hangat dan menyenangkan. Kata {あたたかい} muncul setelah ia kedinginan di luar.', ('家 の 中 は 外 より あたたかい です 。', 'Di dalam rumah lebih hangat daripada di luar.'),
 ['Soal tersirat: bandingkan “di luar” dan “di dalam rumah”.', '{より} = daripada.'])

# ===== Cerita 3: pantai musim panas
q('空 は どんな 天気 です か 。', 'Bagaimana cuaca langit?', ['雨', '雪', '晴れ', '曇り'], 2, 'tersurat: cuaca',
 [('Tidak ada hujan; kalimat kedua berkata langit cerah.', '雨 が 降ります 。', 'Hujan turun.'),
  ('Salju tidak mungkin di pantai musim panas.', '雪 が 降ります 。', 'Salju turun.'),
  ('Kalimat kedua: “空 は 晴れ です”. Jadi {晴れ} (hare) = cerah.', '今日 は 晴れ です 。', 'Hari ini cerah.'),
  ('{曇り} (kumori) = berawan; cerita berkata cerah.', '明日 は 曇り です 。', 'Besok berawan.')],
 'Jawaban benar: cerah. {晴れ です} = cuacanya cerah.', ('今日 は 晴れ です 。', 'Hari ini cerah.'),
 ['{晴れ} = cerah; {曇り} = berawan; {雨} = hujan.', 'Pola cuaca: {今日 は ～ です}.'])
q('私 は 何 を 家 に 忘れました か 。', 'Apa yang tertinggal di rumah?', ['傘', '帽子', '弁当', 'ジュース'], 1, 'tersurat: benda',
 [('Payung dibawa oleh ibu; bukan penutur yang lupa.', '母 は 傘 を 出します 。', 'Ibu mengeluarkan payung.'),
  ('Kalimat keempat: “帽子 を 家 に 忘れました”. Jadi {帽子} (boushi).', '帽子 を 忘れました 。', 'Aku lupa topiku.'),
  ('Bento tidak disebut dalam cerita ini.', '弁当 を 食べます 。', 'Aku makan bento.'),
  ('Jus diminum di pantai; tidak tertinggal.', 'ジュース を 飲みます 。', 'Aku minum jus.')],
 'Jawaban benar: topi. {～ を 忘れました} = lupa membawa ~.', ('財布 を 家 に 忘れました 。', 'Aku lupa membawa dompet di rumah.'),
 ['{忘れました} (wasuremashita) = lupa / tertinggal (lampau).', '{帽子} (boushi) = topi.'])
q('弟 は 海 で 何 を します か 。', 'Apa yang dilakukan adik di laut?', ['歌います', '泳ぎます', '走ります', '寝ます'], 1, 'tersurat: kegiatan',
 [('Bernyanyi tidak disebut dalam cerita.', '歌 を 歌います 。', 'Aku menyanyikan lagu.'),
  ('Kalimat keenam: “弟 は 海 で 泳ぎます”. Jadi {泳ぎます} (oyogimasu).', '海 で 泳ぎます 。', 'Aku berenang di laut.'),
  ('Berlari tidak disebut dalam cerita.', '公園 で 走ります 。', 'Aku berlari di taman.'),
  ('Tidur tidak disebut dalam cerita.', 'うち で 寝ます 。', 'Aku tidur di rumah.')],
 'Jawaban benar: berenang. {泳ぎます} = berenang; {海 で} = di laut.', ('夏 に 海 で 泳ぎます 。', 'Pada musim panas aku berenang di laut.'),
 ['{海} (umi) = laut.', '{で} = tempat kegiatan.'])
q('どうして 母 は 大きい 傘 を 出します か 。', 'Mengapa ibu mengeluarkan payung besar?', ['傘 の 下 は すずしい から', '雨 が 降る から', '雪 が 降る から', '風 が 強い から'], 0, 'tersirat: alasan',
 [('Cuaca sangat panas dan cerah. Ibu memakai payung untuk berteduh sehingga lebih sejuk (tidak diucapkan langsung).', '傘 の 下 は すずしい です 。', 'Di bawah payung sejuk.'),
  ('Langit cerah; tidak ada hujan.', '空 は 晴れ です 。', 'Langit cerah.'),
  ('Ini musim panas; salju tidak turun.', '雪 は 冬 に 降ります 。', 'Salju turun di musim dingin.'),
  ('Cerita tidak menyebut angin kencang; anginnya baru disebut sejuk di sore hari.', '夕方 、 風 が 涼しい です 。', 'Sore hari anginnya sejuk.')],
 'Jawaban benar: untuk berteduh di bawah payung yang lebih sejuk. Dalam cerita ini payung dipakai untuk matahari, bukan untuk hujan.', ('暑い です から 、 傘 を 使います 。', 'Karena panas, aku memakai payung.'),
 ['Soal tersirat: cocokkan cuaca dengan fungsi payung.', '{暑い} (atsui) = panas (cuaca).'])
q('この 日 、 私 の 家族 は どう でした か 。', 'Bagaimana keadaan keluarga penutur pada hari itu?', ['みんな 楽しい 日 でした', '雨 で 家 へ 帰りました', 'だれ も 海 に 入りません でした', '父 だけ 海 へ 行きました'], 0, 'tersirat: kesimpulan',
 [('Ayah, ibu, adik, dan penutur semuanya menikmati hari itu; penutur menutup dengan “海 は いい です ね”.', '今日 は 楽しい 日 でした 。', 'Hari ini hari yang menyenangkan.'),
  ('Cuaca cerah, bukan hujan.', '雨 の 日 は 家 に います 。', 'Hari hujan aku di rumah.'),
  ('Adik berenang di laut.', '弟 は 海 で 泳ぎます 。', 'Adikku berenang di laut.'),
  ('Seluruh keluarga pergi ke pantai (私 は 家族 と 海 へ 行きました).', '家族 と 海 へ 行きました 。', 'Aku pergi ke pantai bersama keluarga.')],
 'Jawaban benar: hari yang menyenangkan bagi semua. Tidak ada yang mengeluh; penutur menutup dengan “海 は いい です ね”.', ('夏 の 海 は 楽しい です 。', 'Pantai di musim panas itu menyenangkan.'),
 ['Soal tersirat: simpulkan dari seluruh cerita, bukan satu kalimat.', '{ね} = ajakan setuju (“…, ya”).'])

# ===== Dialog
q('お客さん は 何 を 買います か 。', 'Apa yang dibeli pelanggan?', ['熱い コーヒー ひとつ', '冷たい お茶 ふたつ', '冷たい お茶 ひとつ', '熱い お茶 ふたつ'], 1, 'tersirat: rujukan それ',
 [('Pelanggan kepanasan; ia tidak memesan minuman panas dan jumlahnya dua.', '熱い コーヒー を ください 。', 'Tolong kopi panas.'),
  ('Penjual menawarkan “冷たい お茶”; pelanggan menjawab “それ を ふたつ ください”. Jadi {それ} = teh dingin, dua buah.', 'それ を ふたつ ください 。', 'Tolong dua yang itu.'),
  ('Jumlahnya dua (ふたつ), bukan satu.', '冷たい お茶 を ひとつ ください 。', 'Tolong satu teh dingin.'),
  ('Teh yang ditawarkan adalah teh dingin, bukan panas.', '熱い お茶 を ください 。', 'Tolong teh panas.')],
 'Jawaban benar: dua teh dingin. {それ} merujuk ke teh dingin yang ditawarkan penjual; {ふたつ} = dua.', ('それ を みっつ ください 。', 'Tolong tiga yang itu.'),
 ['Soal tersirat: {それ} (itu) merujuk ke benda yang baru disebut lawan bicara.', '{冷たい} (tsumetai) = dingin (minuman).'])
q('二人 は あした 何 を します か 。', 'Apa yang akan dilakukan dua orang itu besok?', ['公園 へ 行きます', '家 で 映画 を 見ます', '駅 で 会います', '店 で 買い物 を します'], 1, 'tersurat: rencana',
 [('Mereka tidak jadi ke taman karena hujan: “公園 へ は 行きません ね”.', '公園 へ は 行きません 。', 'Aku tidak pergi ke taman.'),
  ('Kalimat terakhir: “家 で 映画 を 見ましょう”. Jadi mereka menonton film di rumah.', '家 で 映画 を 見ましょう 。', 'Ayo nonton film di rumah.'),
  ('Bertemu di stasiun tidak disebut.', '駅 で 会います 。', 'Kami bertemu di stasiun.'),
  ('Berbelanja tidak disebut.', '店 で 買い物 を します 。', 'Aku berbelanja di toko.')],
 'Jawaban benar: menonton film di rumah. {～ ましょう} = ajakan “ayo ~”.', ('いっしょ に 映画 を 見ましょう 。', 'Ayo nonton film bersama.'),
 ['{～ ましょう} = ayo ~ (ajakan).', '{明日} (ashita) = besok.'])
q('男 の 人 は どうして 早く 家 へ 帰ります か 。', 'Mengapa laki-laki itu cepat pulang?', ['夕方 から 雪 が 降る から', '家 に 友だち が 来る から', '映画 を 見る から', '寒い から ばんごはん を 作る'], 0, 'tersirat: alasan',
 [('Perempuan berkata “夕方 から 雪 が 降ります よ”; laki-laki lalu berkata ia pulang cepat. Alasan: salju akan turun sore nanti (tidak diucapkan langsung).', '雪 が 降ります から 、 早く 帰ります 。', 'Karena salju turun, aku pulang cepat.'),
  ('Tidak ada tamu yang disebut.', '友だち が 来ます 。', 'Temanku datang.'),
  ('Menonton film tidak disebut dalam dialog ini.', '映画 を 見ます 。', 'Aku menonton film.'),
  ('Memasak tidak disebut dalam dialog ini.', 'ばんごはん を 作ります 。', 'Aku membuat makan malam.')],
 'Jawaban benar: karena salju akan turun mulai sore. Ia “早く 帰ります” setelah mendengar prakiraan salju.', ('雨 が 降ります から 、 早く 帰ります 。', 'Karena hujan akan turun, aku pulang cepat.'),
 ['Soal tersirat: hubungkan ucapan perempuan dengan reaksi laki-laki.', '{早く} (hayaku) = cepat / awal.'])
q('お母さん は 子ども に 何 と 言います か 。', 'Apa yang ibu katakan kepada anaknya?', ['夕方 雨 が 降る から 早く 帰る', '公園 へ 行きません', '洗濯 を 手伝って', '雨 だ から 家 に いる'], 0, 'tersurat: pesan',
 [('Ibu berkata “夕方 、 雨 が 降ります よ 。 早く 帰ります ね”.', '夕方 、 雨 が 降ります 。', 'Sore hari hujan turun.'),
  ('Ibu tidak melarang anaknya ke taman; anaknya sendiri ingin ke sana.', '公園 へ 行きます 。', 'Aku pergi ke taman.'),
  ('Ibu mencuci baju sendiri; ia tidak meminta anaknya membantu.', '洗濯 を します 。', 'Aku mencuci baju.'),
  ('Hari ini cerah; ibu tidak menyuruh anaknya tinggal di rumah.', '今日 は 晴れ です 。', 'Hari ini cerah.')],
 'Jawaban benar: nanti sore hujan, jadi pulanglah cepat. {早く 帰ります ね} = “pulang cepat, ya”.', ('明日 は 雨 です から 、 早く 帰ります 。', 'Besok hujan, jadi aku pulang cepat.'),
 ['{～ ね} di akhir kalimat = “ya” (meminta persetujuan).', '{洗濯} (sentaku) = mencuci baju.'])
q('男 の 人 は どうして だいじょうぶ です か 。', 'Mengapa laki-laki itu tidak apa-apa tanpa payung?', ['家 が 近い から', '傘 を ふたつ 持つ から', '雨 が やむ から', '駅 が 遠い から'], 0, 'tersurat: alasan',
 [('Ia berkata “私 の 家 は 近い です から”. Jadi rumahnya dekat.', '家 は 近い です 。', 'Rumahku dekat.'),
  ('Ia hanya punya satu payung dan memberikannya.', '傘 を 出します 。', 'Aku mengeluarkan payung.'),
  ('Tidak disebut hujan akan reda.', '雨 が 降ります 。', 'Hujan turun.'),
  ('Yang dekat adalah rumahnya, bukan stasiun yang jauh.', '駅 は 近い です 。', 'Stasiun dekat.')],
 'Jawaban benar: karena rumahnya dekat. Alasan memakai {から}: {家 は 近い です から}.', ('駅 は 近い です から 、 歩きます 。', 'Karena stasiun dekat, aku berjalan kaki.'),
 ['{近い} (chikai) = dekat; lawannya {遠い} (tooi) = jauh.', '{だいじょうぶ です} = tidak apa-apa.'])
