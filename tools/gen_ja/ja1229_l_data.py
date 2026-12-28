"""Data Listening-46 (Jepang JLPT N5, Selasa 29 Des 2026): 3 cerita x 5 soal + 5 dialog singkat x 1 soal = 20 soal.
Tema: kesehatan, ke dokter dan apotek (klinik, sakit gigi di rumah, apotek; telepon kantor, kafe, kereta, hotel, taman)."""
import re
import ja1208_lib as L
import ja1217_l_data as _OLD   # mengisi L.LEX dasar (kamus kanji->kana) yang sudah ada
from ja1208_lib import Sent, auto_tr, rich

L.FIX.clear(); L.GLOSS.clear()
L.LEX.update({
 '病院': 'びょういん', '医者': 'いしゃ', '薬': 'くすり', '風邪': 'かぜ', '頭': 'あたま', '体': 'からだ', '歯': 'は', '歯医者': 'はいしゃ', '手': 'て', '足': 'あし', '目': 'め', '痛い': 'いたい', '痛く': 'いたく',
 '病気': 'びょうき', '元気': 'げんき', '休みます': 'やすみます', '休んで': 'やすんで', '休み': 'やすみ', '大丈夫': 'だいじょうぶ', '熱': 'ねつ', 'お腹': 'おなか', '咳': 'せき', '薬局': 'やっきょく',
 '飲んで': 'のんで', '飲みます': 'のみます', '飲みません': 'のみません', '寝ます': 'ねます', '寝て': 'ねて', '今朝': 'けさ', '昨日': 'きのう', '夜': 'よる', '会社': 'かいしゃ', '電話': 'でんわ', '近い': 'ちかい',
 '今日': 'きょう', '明日': 'あした', '帰ります': 'かえります', '帰り': 'かえり', '来て': 'きて', '来ます': 'きます', '行きます': 'いきます', '行って': 'いって', '行きました': 'いきました', '行きましょう': 'いきましょう',
 '言います': 'いいます', '食べます': 'たべます', '食べません': 'たべません', '座って': 'すわって', '座ります': 'すわります', '待って': 'まって', '呼びます': 'よびます', '走ります': 'はしります', '走りません': 'はしりません',
 '母': 'はは', 'お母さん': 'おかあさん', '先生': 'せんせい', '男': 'おとこ', '女': 'おんな', '人': 'ひと', '子': 'こ', '朝': 'あさ', '毎日': 'まいにち', '三日': 'みっか', '一日': 'いちにち', '水': 'みず', '駅': 'えき', '前': 'まえ',
 '家': 'いえ', '私': 'わたし', '日曜日': 'にちようび', '今晩': 'こんばん', '少し': 'すこし', '早く': 'はやく', '甘い': 'あまい', '重い': 'おもい', '出ます': 'でます', '買って': 'かって', '買います': 'かいます', '持って': 'もって',
 '聞きます': 'ききます', '見ます': 'みます', '見て': 'みて', '来ました': 'きました', '昼': 'ひる', '午後': 'ごご', '午前': 'ごぜん', '時': 'じ', '半': 'はん', '好き': 'すき', '高い': 'たかい', '安い': 'やすい', '何': 'なに',
 '大': 'だい', '事': 'じ', '高く': 'たかく', '強い': 'つよい', '弱い': 'よわい', '白い': 'しろい', '一': 'いち', '二': 'に', '三': 'さん', '四': 'し', '五': 'ご', '五日': 'いつか', '二日': 'ふつか', '小さい': 'ちいさい', '大きい': 'おおきい',
 '病院の前': 'びょういんのまえ', '思います': 'おもいます', '悪い': 'わるい', '悪く': 'わるく', '歩きます': 'あるきます', '水': 'みず', '外': 'そと', '中': 'なか', '上': 'うえ', '下': 'した', '本': 'ほん', '犬': 'いぬ', '会います': 'あいます',
 '食事': 'しょくじ', '仕事': 'しごと', '忙しい': 'いそがしい', '友だち': 'ともだち', '父': 'ちち', 'お父さん': 'おとうさん', '妹': 'いもうと', '男の子': 'おとこのこ', '女の子': 'おんなのこ', '友達': 'ともだち', '風': 'かぜ', '行こう': 'いこう', '聞きません': 'ききません', '休みましょう': 'やすみましょう', '休む': 'やすむ', '話': 'はなし', '食べた': 'たべた', '食べました': 'たべました', '聞いて': 'きいて', '聞きます': 'ききます', 'お大事に': 'おだいじに', '泣いて': 'ないて', '遠い': 'とおい', '冷たい': 'つめたい', '待ちます': 'まちます', '何日': 'なんにち', '飲み': 'のみ', '座り': 'すわり', '一緒': 'いっしょ',
})
FIX_BASE = {'病院': 1, '医者': 2, '薬': 3, '風邪': 4, '頭': 5, '熱': 6, '痛い': 7, '歯': 1, '歯医者': 2, '咳': 4, 'お腹': 5, '元気': 6, '休みます': 2, '休んで': 2, '薬局': 3, '体': 7, '大丈夫': 5, '病気': 4, '手': 6, '足': 1, '目': 3,
            '私': 5, 'ぼく': 5, '会社': 2, '駅': 4, 'お母さん': 6, '座って': 3, '座ります': 3, 'タクシー': 4, 'ホテル': 1, '三日': 3}
L.FIX.update(FIX_BASE)
S = Sent

L.GLOSS.update({
 '病院': ['rumah sakit', 'klinik'], '医者': ['dokter'], '薬': ['obat'], '風邪': ['flu', 'masuk angin'], '頭': ['kepala'], '体': ['badan', 'tubuh'], '歯': ['gigi'], '歯医者': ['dokter gigi'], '手': ['tangan'], '足': ['kaki'], '目': ['mata'],
 '痛い': ['sakit', 'nyeri'], '痛く': ['sakit'], '病気': ['sakit', 'penyakit'], '元気': ['sehat', 'segar', 'bugar'], '休みます': ['istirahat', 'tidak masuk', 'libur'], '休んで': ['istirahat'], '大丈夫': ['baik-baik saja', 'tidak apa-apa'],
 '熱': ['demam'], 'お腹': ['perut'], '咳': ['batuk'], '薬局': ['apotek'], '飲んで': ['minum'], '飲みます': ['minum'], '寝ます': ['tidur'], '寝て': ['tidur'], '今朝': ['pagi ini'], '昨日': ['kemarin'], '夜': ['malam'], '会社': ['kantor', 'perusahaan'],
 '電話': ['telepon'], '近い': ['dekat'], '今日': ['hari ini'], '明日': ['besok'], '帰ります': ['pulang', 'kembali'], '帰り': ['pulang'], '行きます': ['pergi'], '行って': ['pergi'], '言います': ['berkata'], '座って': ['duduk'], '座ります': ['duduk'],
 '待って': ['tunggu', 'menunggu'], '呼びます': ['memanggil'], '走ります': ['berlari'], '走りません': ['tidak berlari'], '母': ['ibu'], 'お母さん': ['ibu'], '先生': ['guru', 'dokter'], '朝': ['pagi'], '水': ['air'], '駅': ['stasiun'], '三日': ['tiga hari'],
 '日曜日': ['Minggu'], '今晩': ['malam ini'], '少し': ['sedikit'], '早く': ['cepat'], '甘い': ['manis'], '重い': ['berat'], '食べません': ['tidak makan'], '食べます': ['makan'], '私': ['aku', 'saya'], 'ぼく': ['aku'], '買って': ['membeli'], '持って': ['membawa'],
 'タクシー': ['taksi'], 'ホテル': ['hotel'], 'お大事に': ['semoga cepat sembuh'], 'こわい': ['takut'], '足': ['kaki'], '男の子': ['anak laki-laki'], '来て': ['datang'], '来ます': ['datang'],
})

# ---------- CERITA ----------
STORIES = [
 ('s1', '病院 で', 'Di klinik', 'f', 'Seorang pekerja kantoran sakit kepala dan demam, lalu pergi ke klinik dekat rumah dan diberi obat oleh dokter.', [
  ('昨日 の 夜 から 、 私 は 頭 が 痛い です 。', 'Sejak tadi malam, kepalaku sakit.'),
  ('今朝 は 熱 も あります 。', 'Pagi ini aku juga demam.'),
  ('熱 が あります から 、 今日 は 会社 を 休みます 。', 'Karena demam, hari ini aku tidak masuk kantor.'),
  ('私 は 近い 病院 へ 行きます 。', 'Aku pergi ke klinik yang dekat.'),
  ('医者 は 「 風邪 です ね 。 」 と 言います 。', 'Dokter berkata: “Ini flu, ya.”'),
  ('医者 は 「 薬 を 飲んで ください 。 今日 は 家 で 休んで ください 。 」 と 言います 。', 'Dokter berkata: “Tolong minum obat. Hari ini istirahatlah di rumah.”'),
  ('私 は 薬 を 持って 、 家 へ 帰ります 。', 'Aku membawa obat dan pulang ke rumah.'),
  ('家 で 薬 を 飲んで 、 すぐ 寝ます 。', 'Di rumah aku minum obat, lalu langsung tidur.'),
 ]),
 ('s2', '歯 が 痛い', 'Sakit gigi', 'm', 'Seorang anak laki-laki sakit gigi di malam hari; ibunya menenangkannya dan mengajaknya ke dokter gigi besok.', [
  ('日曜日 の 夜 、 ぼく は 歯 が 痛い です 。', 'Pada malam hari Minggu, gigiku sakit.'),
  ('ぼく は ごはん を 食べません 。 水 も 飲みません 。', 'Aku tidak makan nasi. Air pun tidak kuminum.'),
  ('お母さん は 「 どう しました か 。 」 と 言います 。', 'Ibu bertanya: “Kenapa?”'),
  ('ぼく は 「 歯 が 痛い です 。 」 と 言います 。', 'Aku menjawab: “Gigiku sakit.”'),
  ('お母さん は 「 明日 、 歯医者 へ 行きましょう 。 今晩 は 早く 寝て ください 。 」 と 言います 。', 'Ibu berkata: “Besok kita pergi ke dokter gigi. Malam ini tidurlah lebih awal.”'),
  ('ぼく は 少し こわい です 。', 'Aku agak takut.'),
  ('お母さん は ぼく の 手 を 持って 、 「 大丈夫 よ 。 」 と 言います 。', 'Ibu memegang tanganku dan berkata: “Tidak apa-apa.”'),
  ('ぼく は 少し 元気 に なります 。 そして 、 ベッド で 寝ます 。', 'Aku sedikit lebih tenang. Lalu aku tidur di tempat tidur.'),
 ]),
 ('s3', '薬局 で', 'Di apotek', 'm', 'Seorang pegawai kantor yang batuk membeli obat di apotek sepulang kerja dan mendengar cara minumnya.', [
  ('今朝 、 ぼく は 体 が 少し 重い です 。', 'Pagi ini badanku agak berat.'),
  ('熱 は ありません が 、 咳 が 出ます 。', 'Tidak ada demam, tetapi aku batuk.'),
  ('会社 の 帰り に 、 薬局 へ 行きます 。', 'Sepulang kerja, aku pergi ke apotek.'),
  ('薬局 の 人 は 「 頭 は 痛い です か 。 」 と 聞きます 。', 'Orang apotek bertanya: “Apakah kepala sakit?”'),
  ('ぼく は 「 頭 は 痛く ありません 。 咳 だけ です 。 」 と 言います 。', 'Aku menjawab: “Kepala tidak sakit. Hanya batuk.”'),
  ('薬局 の 人 は 「 この 薬 は 朝 と 夜 に 飲んで ください 。 ごはん の あと です よ 。 三日 飲んで ください 。 」 と 言います 。', 'Orang apotek berkata: “Obat ini diminum pagi dan malam, sesudah makan. Minumlah tiga hari.”'),
  ('ぼく は 薬 を 買って 、 家 へ 帰ります 。', 'Aku membeli obat dan pulang ke rumah.'),
  ('薬局 の 人 は 「 お大事に 。 」 と 言います 。', 'Orang apotek berkata: “Semoga cepat sembuh.”'),
 ]),
]

# ---------- DIALOG ----------
DIALOGS = [
 ('d1', '会社 へ 電話', 'Telepon ke kantor', 'Seorang karyawan menelepon atasannya karena demam dan tidak bisa masuk kantor.', [
  ('f', 'やまだ', 'もしもし 、 やまだ です 。 すみません 、 熱 が あります 。', 'Halo, ini Yamada. Maaf, saya demam.'),
  ('m', 'たなか', 'そう です か 。 今日 は 休んで ください 。', 'Begitu, ya. Hari ini istirahatlah.'),
  ('f', 'やまだ', 'あした は 会社 へ 来ます 。', 'Besok saya datang ke kantor.'),
  ('m', 'たなか', 'あした も 休んで も いい です よ 。 お大事に 。', 'Besok pun boleh istirahat. Semoga cepat sembuh.'),
 ]),
 ('d2', 'カフェ', 'Di kafe', 'Dua teman bertemu di kafe; salah satunya hampir tidak makan.', [
  ('m', 'ともだち', 'どう しました か 。 あまり 食べません ね 。', 'Kenapa? Kamu hampir tidak makan, ya.'),
  ('f', 'さくら', '昨日 から お腹 が 痛い です 。', 'Perutku sakit sejak kemarin.'),
  ('m', 'ともだち', 'え 、 大丈夫 です か 。 病院 へ 行きました か 。', 'Eh, apa tidak apa-apa? Sudah pergi ke rumah sakit?'),
  ('f', 'さくら', 'いいえ 。 でも 、 あした 行きます 。', 'Belum. Tetapi besok aku pergi.'),
 ]),
 ('d3', '電車', 'Di kereta', 'Seorang perempuan menegur penumpang laki-laki yang tampak tidak sehat di kereta.', [
  ('f', '女 の 人', 'あの 、 大丈夫 です か 。 あまり 元気 じゃ ありません ね 。', 'Permisi, apa Anda baik-baik saja? Anda tampak kurang sehat.'),
  ('m', '男 の 人', 'すみません 。 頭 が 痛い です 。', 'Maaf. Kepala saya sakit.'),
  ('f', '女 の 人', 'ここ に 座って ください 。', 'Silakan duduk di sini.'),
  ('m', '男 の 人', 'ありがとう ございます 。', 'Terima kasih banyak.'),
 ]),
 ('d4', 'ホテル', 'Di hotel', 'Seorang tamu hotel yang demam bertanya kepada staf resepsionis tentang rumah sakit terdekat.', [
  ('f', 'お客さん', 'すみません 。 熱 が あります 。 近い 病院 は ありません か 。', 'Permisi. Saya demam. Apakah ada rumah sakit yang dekat?'),
  ('m', 'ホテル の 人', 'あります 。 駅 の 前 です 。 タクシー を 呼びます か 。', 'Ada. Di depan stasiun. Perlu saya panggilkan taksi?'),
  ('f', 'お客さん', 'はい 、 おねがいします 。', 'Ya, tolong.'),
  ('m', 'ホテル の 人', 'わかりました 。 少し 待って ください 。', 'Baik. Mohon tunggu sebentar.'),
 ]),
 ('d5', '公園', 'Di taman', 'Seorang ibu dan anak laki-lakinya bermain di taman, tetapi si anak berhenti berlari.', [
  ('f', 'お母さん', 'どう しました か 。 走りません か 。', 'Kenapa? Tidak berlari?'),
  ('m', '男 の 子', '足 が 痛い です 。', 'Kakiku sakit.'),
  ('f', 'お母さん', 'じゃ 、 ここ で 休みましょう 。', 'Kalau begitu, istirahat di sini saja.'),
  ('m', '男 の 子', 'はい 。 水 を 飲みます 。', 'Ya. Aku mau minum air.'),
 ]),
]

# ---------- SOAL ----------
Q = []
def q(qd, qtr, opts, ans, kind, why, right, ex2, tips):
    Q.append(dict(q=qd, qtr=qtr, opts=opts, ans=ans, kind=kind, why=why, right=right, ex2=ex2, tips=tips))

# ===== Cerita 1: di klinik
q('いつ から 頭 が 痛い です か 。', 'Sejak kapan kepalanya sakit?', ['今朝 から', '昨日 の 夜 から', '三日 前 から', '今日 の 夜 から'], 1, 'tersurat: waktu',
 [('Pagi ini ia demam, tetapi sakit kepalanya sudah mulai sejak malam sebelumnya.', '今朝 から 熱 が あります 。', 'Sejak pagi ini aku demam.'),
  ('Kalimat pertama: “昨日 の 夜 から 、 私 は 頭 が 痛い です”. Jadi {昨日 の 夜 から} (kinou no yoru kara), sejak tadi malam.', '昨日 の 夜 から 歯 が 痛い です 。', 'Sejak tadi malam gigiku sakit.'),
  ('Tiga hari tidak disebut dalam cerita ini.', '三日 薬 を 飲みます 。', 'Aku minum obat tiga hari.'),
  ('Malam ini belum terjadi saat ia bercerita (ia bercerita tentang pagi dan siang).', '今日 の 夜 は 早く 寝ます 。', 'Malam ini aku tidur lebih awal.')],
 'Jawaban benar: sejak tadi malam. {～ から} (kara) = sejak ~, dan {昨日 の 夜} = tadi malam (kemarin malam).', ('今朝 から 咳 が 出ます 。', 'Sejak pagi ini aku batuk.'),
 ['{から} setelah waktu = “sejak”: {昨日 から} = sejak kemarin.', '{昨日} (kinou) = kemarin; {夜} (yoru) = malam.'])
q('医者 は 何 と 言います か 。', 'Apa kata dokter tentang penyakitnya?', ['風邪 です', '病気 じゃ ありません', '歯 が 痛い です', '大丈夫 です'], 0, 'tersurat: diagnosis',
 [('Kalimat kelima: “風邪 です ね”. Jadi {風邪} (kaze), flu atau masuk angin.', '風邪 です から 、 薬 を 飲んで ください 。', 'Karena flu, minumlah obat.'),
  ('Dokter menyuruh minum obat dan istirahat, jadi ia jelas sakit, bukan “bukan sakit”.', '病気 じゃ ありません 。', 'Bukan sakit.'),
  ('Yang sakit kepalanya, bukan giginya.', '歯 が 痛い です 。', 'Gigiku sakit.'),
  ('Dokter tidak berkata “tidak apa-apa”; ia memberi obat dan menyuruh istirahat.', '大丈夫 です 。', 'Tidak apa-apa.')],
 'Jawaban benar: flu. {風邪 です ね} = “ini flu, ya”; {ね} meminta persetujuan.', ('私 は 風邪 です 。', 'Aku terkena flu.'),
 ['{風邪} (kaze) = flu; {風} (kaze) = angin, kanjinya hampir sama.', '{～ と 言います} = berkata “~”.'])
q('今日 は どこ で 休みます か 。', 'Di mana ia beristirahat hari ini?', ['会社', '病院', '家', '近い 公園'], 2, 'tersurat: tempat',
 [('Ia justru tidak masuk kantor (会社 を 休みます).', '会社 を 休みます 。', 'Aku tidak masuk kantor.'),
  ('Ia hanya pergi ke klinik untuk diperiksa, lalu pulang.', '病院 へ 行きます 。', 'Aku pergi ke klinik.'),
  ('Dokter berkata “今日 は 家 で 休んで ください”. Jadi {家} (ie), di rumah.', '家 で 休みます 。', 'Aku istirahat di rumah.'),
  ('Taman tidak disebut dalam cerita.', '公園 で 走ります 。', 'Aku berlari di taman.')],
 'Jawaban benar: di rumah. {～ で 休んで ください} = “tolong istirahat di ~”; {で} menandai tempat kegiatan.', ('家 で 薬 を 飲みます 。', 'Aku minum obat di rumah.'),
 ['{で} = tempat kegiatan; {休んで} (yasunde) adalah bentuk te dari {休みます}.', '{～ て ください} = tolong ~.'])
q('どうして 医者 は 「 家 で 休んで ください 」 と 言います か 。', 'Mengapa dokter menyuruh istirahat di rumah?', ['風邪 は 休む と よく なる から', '会社 が 休み だ から', '薬 が ない から', '病院 が 小さい から'], 0, 'tersirat: alasan',
 [('Dokter tidak menyebut alasannya, tetapi setelah menyatakan “flu”, ia menyuruh minum obat dan istirahat: untuk flu, istirahat membantu sembuh.', '休んで 、 薬 を 飲んで ください 。', 'Istirahatlah dan minumlah obat.'),
  ('Hari libur kantor tidak disebut; ia sendiri yang memutuskan tidak masuk karena demam.', '日曜日 は 会社 が 休み です 。', 'Hari Minggu kantor libur.'),
  ('Obat justru ada: dokter menyuruhnya minum obat.', '薬 が あります 。', 'Ada obat.'),
  ('Ukuran klinik tidak ada hubungannya dengan saran dokter.', '病院 は 近い です 。', 'Klinik dekat.')],
 'Jawaban benar: karena flu membaik bila istirahat. Dokter berkata “風邪 です ね” lalu “休んで ください”: alasannya dipahami dari urutan kalimat.', ('風邪 です から 、 休んで ください 。', 'Karena flu, istirahatlah.'),
 ['Soal tersirat: hubungkan diagnosis dengan nasihat dokter.', '{～ から} di akhir bagian kalimat = karena.'])
q('この 人 は 医者 の 話 を どう しました か 。', 'Apa yang dilakukan tokoh ini terhadap saran dokter?', ['医者 の 話 を 聞いて 、 薬 を 飲んで 寝ます', '医者 の 話 を 聞きません', '薬 を 飲みません', '会社 へ 行きます'], 0, 'tersirat: tindakan',
 [('Ia membawa obat pulang, meminumnya di rumah, dan tidur: ia mengikuti saran dokter (tidak dikatakan langsung).', '薬 を 飲んで 、 寝ます 。', 'Aku minum obat lalu tidur.'),
  ('Ia melakukan apa yang disarankan dokter, jadi ia mendengarkan.', '先生 の 話 を 聞きます 。', 'Aku mendengarkan pembicaraan guru.'),
  ('Ia meminum obat di rumah.', '薬 を 飲みません 。', 'Aku tidak minum obat.'),
  ('Ia tidak masuk kantor hari ini.', '会社 へ 行きます 。', 'Aku pergi ke kantor.')],
 'Jawaban benar: ia mengikuti saran dokter. Dua kalimat terakhir menunjukkan {薬 を 飲んで} dan {寝ます}, sesuai dengan {飲んで ください} dan {休んで ください}.', ('家 で 休みます 。', 'Aku istirahat di rumah.'),
 ['Soal tersirat: bandingkan perintah dokter dengan tindakan tokoh.', '{寝ます} (nemasu) = tidur.'])

# ===== Cerita 2: sakit gigi
q('ぼく は どこ が 痛い です か 。', 'Bagian mana yang sakit?', ['頭', 'お腹', '歯', '足'], 2, 'tersurat: bagian tubuh',
 [('Kepala tidak disebut dalam cerita ini.', '頭 が 痛い です 。', 'Kepalaku sakit.'),
  ('Perut tidak disebut dalam cerita ini.', 'お腹 が 痛い です 。', 'Perutku sakit.'),
  ('Kalimat pertama: “ぼく は 歯 が 痛い です”. Jadi {歯} (ha), gigi.', '歯 が 痛い です 。', 'Gigiku sakit.'),
  ('Kaki tidak disebut dalam cerita ini.', '足 が 痛い です 。', 'Kakiku sakit.')],
 'Jawaban benar: gigi. Pola {A が 痛い です} = A sakit: {歯 が 痛い です}.', ('頭 が 痛い です 。', 'Kepalaku sakit.'),
 ['{歯} (ha) = gigi; jangan tertukar dengan partikel {は} (wa).', '{痛い} (itai) = sakit.'])
q('ぼく は ごはん を 食べます か 。', 'Apakah ia makan nasi?', ['はい 、 たくさん 食べます', 'いいえ 、 食べません', '少し 食べます', 'ごはん と 水 を 食べます'], 1, 'tersurat: kegiatan',
 [('Ia sakit gigi dan tidak makan banyak; kalimat kedua berkata sebaliknya.', 'たくさん 食べます 。', 'Aku makan banyak.'),
  ('Kalimat kedua: “ぼく は ごはん を 食べません”. Jadi {いいえ 、 食べません}.', 'ごはん を 食べません 。', 'Aku tidak makan nasi.'),
  ('Ia tidak makan sama sekali, bukan sedikit.', '少し 食べます 。', 'Aku makan sedikit.'),
  ('Ia juga tidak minum air; kalimat itu salah dua kali.', '水 を 飲みます 。', 'Aku minum air.')],
 'Jawaban benar: tidak makan. {食べません} (tabemasen) = tidak makan, negatif dari {食べます}.', ('水 を 飲みません 。', 'Aku tidak minum air.'),
 ['{～ ます} → {～ ません} = bentuk negatif sopan.', '{も} = juga: {水 も 飲みません}.'])
q('お母さん は 明日 どこ へ 行きましょう と 言います か 。', 'Ke mana ibu mengajak pergi besok?', ['会社', '公園', '歯医者', '駅'], 2, 'tersurat: tempat',
 [('Kantor tidak disebut; yang bekerja ke kantor bukan topik cerita.', '会社 へ 行きます 。', 'Aku pergi ke kantor.'),
  ('Taman tidak disebut dalam cerita.', '公園 へ 行きます 。', 'Aku pergi ke taman.'),
  ('Kalimat kelima: “明日 、 歯医者 へ 行きましょう”. Jadi {歯医者} (haisha), dokter gigi.', '歯医者 へ 行きましょう 。', 'Ayo pergi ke dokter gigi.'),
  ('Stasiun tidak disebut dalam cerita.', '駅 へ 行きます 。', 'Aku pergi ke stasiun.')],
 'Jawaban benar: dokter gigi. {～ ましょう} (mashou) = “ayo ~”, ajakan: {行きましょう}.', ('一緒 に 行きましょう 。', 'Ayo pergi bersama.'),
 ['{～ ましょう} = ayo ~ (mengajak).', '{歯医者} (haisha) = dokter gigi (kata tambahan).'])
q('どうして ぼく は 少し こわい です か 。', 'Mengapa anak itu agak takut?', ['歯医者 へ 行きます から', 'お母さん が おこります から', '水 が 冷たい から', 'ベッド が 小さい から'], 0, 'tersirat: alasan',
 [('Setelah ibu mengajak ke dokter gigi, anak itu berkata ia agak takut; alasannya dapat disimpulkan dari urutan kalimat.', '歯医者 は こわい です 。', 'Dokter gigi menakutkan.'),
  ('Ibu bersikap lembut dan menenangkannya, bukan memarahinya.', 'お母さん は やさしい です 。', 'Ibu baik hati.'),
  ('Air tidak ada hubungannya dengan rasa takut anak itu.', '水 は 冷たい です 。', 'Airnya dingin.'),
  ('Tempat tidur tidak disebut sebagai penyebab rasa takut.', 'ベッド は 小さい です 。', 'Tempat tidurnya kecil.')],
 'Jawaban benar: karena akan pergi ke dokter gigi. Kalimat sebelumnya {歯医者 へ 行きましょう}, lalu {少し こわい です}.', ('病院 は こわい です 。', 'Rumah sakit menakutkan.'),
 ['Soal tersirat: perasaan berhubungan dengan kalimat sebelumnya.', '{こわい} = takut; menakutkan (kata tambahan).'])
q('さいご に ぼく は どう です か 。', 'Bagaimana perasaan anak itu pada akhirnya?', ['少し 元気 に なります', 'もっと こわい です', 'おこって います', '泣いて います'], 0, 'tersirat: perasaan',
 [('Ibu memegang tangannya dan berkata “大丈夫 よ”; ia jadi sedikit lebih tenang (“少し 元気 に なります”).', '少し 元気 に なります 。', 'Aku jadi sedikit lebih baik.'),
  ('Ibu menenangkannya, jadi rasa takutnya berkurang, bukan bertambah.', 'もっと こわい です 。', 'Lebih takut lagi.'),
  ('Tidak ada yang membuatnya marah dalam cerita.', 'ぼく は おこって います 。', 'Aku sedang marah.'),
  ('Cerita tidak menyebut ia menangis.', '泣いて います 。', 'Menangis.')],
 'Jawaban benar: ia sedikit lebih tenang. Ucapan ibu {大丈夫 よ} lalu kalimat {少し 元気 に なります} menunjukkan perasaan lega.', ('大丈夫 です 。', 'Tidak apa-apa.'),
 ['{大丈夫} (daijoubu) = tidak apa-apa; baik-baik saja.', '{～ に なります} = menjadi ~.'])

# ===== Cerita 3: apotek
q('ぼく は 今朝 どう です か 。', 'Bagaimana kondisi anak itu pagi ini?', ['体 が 少し 重い です', '熱 が 高い です', '歯 が 痛い です', '足 が 痛い です'], 0, 'tersurat: keadaan',
 [('Kalimat pertama: “今朝 、 ぼく は 体 が 少し 重い です”. Jadi {体 が 少し 重い}, badan agak berat.', '体 が 重い です 。', 'Badanku berat.'),
  ('Ia tidak demam: “熱 は ありません”.', '熱 が 高い です 。', 'Demamnya tinggi.'),
  ('Gigi tidak disebut dalam cerita ini.', '歯 が 痛い です 。', 'Gigiku sakit.'),
  ('Kaki tidak disebut dalam cerita ini.', '足 が 痛い です 。', 'Kakiku sakit.')],
 'Jawaban benar: badan agak berat. {体} (karada) = badan; {重い} (omoi) = berat.', ('今朝 は 体 が 重い です 。', 'Pagi ini badanku berat.'),
 ['{重い} (omoi) = berat; {体 が 重い} = badan terasa berat atau lesu.', '{少し} (sukoshi) = sedikit.'])
q('薬 は いつ 飲みます か 。', 'Kapan obat diminum?', ['朝 だけ', '朝 と 夜 、 ごはん の あと', '昼 だけ', '夜 の 前'], 1, 'tersurat: cara minum',
 [('Petugas menyebut pagi dan malam, bukan pagi saja.', '朝 に 薬 を 飲みます 。', 'Aku minum obat di pagi hari.'),
  ('Petugas berkata “朝 と 夜 に 飲んで ください 。 ごはん の あと です よ”. Jadi pagi dan malam, sesudah makan.', '朝 と 夜 に 飲みます 。', 'Aku minum pagi dan malam.'),
  ('Siang tidak disebut.', '昼 に 食べます 。', 'Aku makan siang.'),
  ('Obat diminum sesudah makan, bukan sebelum.', 'ごはん の あと で 飲みます 。', 'Aku minum sesudah makan.')],
 'Jawaban benar: pagi dan malam sesudah makan. {あと} (ato) = sesudah; {ごはん の あと} = sesudah makan.', ('ごはん の あと で 薬 を 飲みます 。', 'Sesudah makan aku minum obat.'),
 ['{A と B} = A dan B: {朝 と 夜}.', '{あと} = sesudah; lawannya {まえ} = sebelum.'])
q('薬 を 何日 飲みます か 。', 'Berapa hari obat diminum?', ['一日', '二日', '三日', '五日'], 2, 'tersurat: angka',
 [('Satu hari terlalu singkat; yang disebut tiga hari.', '一日 休みます 。', 'Aku istirahat satu hari.'),
  ('Dua hari tidak disebut.', '二日 休みます 。', 'Aku istirahat dua hari.'),
  ('Petugas berkata “三日 飲んで ください”. Jadi {三日} (mikka), tiga hari.', '三日 飲みます 。', 'Aku minum selama tiga hari.'),
  ('Lima hari tidak disebut.', '五日 休みます 。', 'Aku istirahat lima hari.')],
 'Jawaban benar: tiga hari. {三日} (mikka) = tiga hari (atau tanggal 3); bacaannya tidak teratur.', ('三日 休みます 。', 'Aku istirahat tiga hari.'),
 ['Hitungan hari: {一日} (ichinichi), {二日} (futsuka), {三日} (mikka), {五日} (itsuka).', 'Dengarkan angka sebelum 日.'])
q('どうして 病院 じゃ なくて 薬局 へ 行きます か 。', 'Mengapa ia ke apotek, bukan rumah sakit?', ['熱 が なくて 、 咳 だけ だ から', '頭 が とても 痛い から', '会社 が 休み だ から', '医者 が 好き だ から'], 0, 'tersirat: alasan',
 [('Ia berkata tidak demam dan hanya batuk; gejalanya ringan, sehingga membeli obat sudah cukup (alasan tidak diucapkan langsung).', '熱 は ありません 。 咳 だけ です 。', 'Tidak demam. Hanya batuk.'),
  ('Ia justru berkata “頭 は 痛く ありません”.', '頭 は 痛く ありません 。', 'Kepalaku tidak sakit.'),
  ('Ia pergi sepulang kerja; kantor tidak sedang libur.', '会社 の 帰り に 薬局 へ 行きます 。', 'Sepulang kerja aku pergi ke apotek.'),
  ('Perasaan tentang dokter tidak disebut dalam cerita.', '医者 は やさしい です 。', 'Dokternya baik.')],
 'Jawaban benar: karena tidak demam dan hanya batuk. Ia berkata {熱 は ありません が 、 咳 が 出ます} dan {咳 だけ です}.', ('咳 だけ です 。', 'Hanya batuk.'),
 ['Soal tersirat: gejala ringan = cukup membeli obat.', '{～ だけ} = hanya ~.'])
q('薬局 の 人 は どうして 「 お大事に 」 と 言います か 。', 'Mengapa petugas apotek berkata “Semoga cepat sembuh”?', ['早く よく なって ほしい から', 'お金 が ほしい から', '薬 が 高い から', 'ぼく が 好き だ から'], 0, 'tersirat: maksud',
 [('“お大事に” adalah ucapan agar orang sakit lekas pulih; maksudnya tidak dijelaskan langsung.', '早く 元気 に なって ください 。', 'Cepatlah sehat.'),
  ('Ucapan itu tidak ada hubungannya dengan uang.', 'お金 が あります 。', 'Ada uang.'),
  ('Harga obat tidak dibicarakan.', 'この 薬 は 高い です 。', 'Obat ini mahal.'),
  ('Petugas hanya bertemu sebentar; ucapan ini bukan soal suka atau tidak.', 'ぼく は 先生 が 好き です 。', 'Aku suka gurunya.')],
 'Jawaban benar: karena ia ingin pembeli cepat sembuh. {お大事に} (odaiji ni) = “jagalah dirimu baik-baik”, ucapan kepada orang yang sakit.', ('早く 元気 に なって ください 。', 'Semoga cepat sehat.'),
 ['{お大事に} = ucapan kepada orang sakit (kata tambahan).', 'Soal tersirat: kenali ucapan sopan sehari-hari.'])

# ===== Dialog
q('やまだ さん は どうして 休みます か 。', 'Mengapa Yamada tidak masuk kantor?', ['熱 が あります から', '薬 を 買います から', '会社 が 遠い から', 'お母さん が 来ます から'], 0, 'tersurat: alasan',
 [('Yamada berkata “すみません 、 熱 が あります”. Jadi karena demam.', '熱 が あります から 、 休みます 。', 'Karena demam, aku istirahat.'),
  ('Membeli obat tidak disebut dalam dialog.', '薬 を 買います 。', 'Aku membeli obat.'),
  ('Jarak kantor tidak dibahas dalam dialog.', '会社 は 近い です 。', 'Kantor dekat.'),
  ('Ibu tidak disebut dalam dialog.', 'お母さん が 来ます 。', 'Ibu datang.')],
 'Jawaban benar: karena demam. {熱 が あります} = ada demam; {休んで ください} = tolong istirahat.', ('熱 が あります 。', 'Aku demam.'),
 ['{～ が あります} = punya ~ (demam, dan sebagainya).', '{休みます} (yasumimasu) = istirahat; tidak masuk.'])
q('どうして 女 の 人 は あまり 食べません か 。', 'Mengapa perempuan itu hampir tidak makan?', ['お腹 が 痛い から', 'ごはん が きらい だ から', 'もう 食べた から', 'お金 が ない から'], 0, 'tersirat: alasan',
 [('Temannya berkata “あまり 食べません ね”, lalu ia menjawab “昨日 から お腹 が 痛い です”: alasannya adalah perut sakit (jawaban atas pertanyaan, tidak diawali “karena”).', '昨日 から お腹 が 痛い です 。', 'Sejak kemarin perutku sakit.'),
  ('Ia tidak berkata tidak suka nasi.', 'ごはん が 好き です 。', 'Aku suka nasi.'),
  ('Ia tidak berkata sudah makan.', 'もう 食べました 。', 'Aku sudah makan.'),
  ('Uang tidak dibahas dalam dialog.', 'お金 が あります 。', 'Ada uang.')],
 'Jawaban benar: karena perutnya sakit. Pertanyaan {どう しました か} dijawab dengan {お腹 が 痛い です}.', ('お腹 が 痛い です 。', 'Perutku sakit.'),
 ['Soal tersirat: jawaban atas “kenapa?” biasanya menyatakan alasan.', '{あまり ～ ません} = hampir tidak ~.'])
q('この あと 、 男 の 人 は 何 を します か 。', 'Apa yang akan dilakukan laki-laki itu setelah ini?', ['座ります', '電車 を 降ります|おります', '薬 を 飲みます', '電話 を します'], 0, 'tersirat: tindakan berikut',
 [('Perempuan berkata “ここ に 座って ください” dan laki-laki berterima kasih; jadi ia akan duduk (tidak dikatakan langsung).', 'ここ に 座って ください 。', 'Silakan duduk di sini.'),
  ('Keluar dari kereta tidak dibahas.', '駅 で 降ります|おります 。', 'Aku turun di stasiun.'),
  ('Obat tidak disebut dalam dialog.', '薬 を 飲みます 。', 'Aku minum obat.'),
  ('Menelepon tidak dibahas dalam dialog.', '電話 を します 。', 'Aku menelepon.')],
 'Jawaban benar: duduk. Setelah {座って ください} dan {ありがとう ございます}, ia menerima tempat duduk itu.', ('ここ に 座ります 。', 'Aku duduk di sini.'),
 ['{～ て ください} = tolong ~ (di sini: silakan).', '{座って} (suwatte) dari {座ります}.'])
q('女 の 人 は この あと どこ へ 行きます か 。', 'Ke mana perempuan itu akan pergi setelah ini?', ['駅', '病院', '薬局', '会社'], 1, 'tersirat: tujuan',
 [('Stasiun hanya penunjuk letak rumah sakit (“駅 の 前”), bukan tujuannya.', '駅 の 前 に 病院 が あります 。', 'Di depan stasiun ada rumah sakit.'),
  ('Ia demam dan bertanya rumah sakit terdekat, lalu meminta taksi: tujuannya rumah sakit (tidak diucapkan langsung).', '病院 へ 行きます 。', 'Aku pergi ke rumah sakit.'),
  ('Apotek tidak disebut dalam dialog.', '薬局 で 薬 を 買います 。', 'Aku membeli obat di apotek.'),
  ('Kantor tidak disebut; ia sedang menginap di hotel.', '会社 へ 行きます 。', 'Aku pergi ke kantor.')],
 'Jawaban benar: rumah sakit. {近い 病院 は ありません か} lalu {タクシー を 呼びます か} → {はい 、 おねがいします}.', ('タクシー で 病院 へ 行きます 。', 'Aku pergi ke rumah sakit naik taksi.'),
 ['{～ を 呼びます} = memanggil ~; {タクシー を 呼びます} = memanggil taksi.', 'Soal tersirat: tujuan dibaca dari pertanyaan dan jawaban.'])
q('男 の 子 は どうして 走りません か 。', 'Mengapa anak laki-laki itu tidak berlari?', ['足 が 痛い から', '頭 が 痛い から', '水 が ない から', '雨 が 降ります から'], 0, 'tersurat: alasan',
 [('Anak itu berkata “足 が 痛い です”. Jadi karena kakinya sakit.', '足 が 痛い です 。', 'Kakiku sakit.'),
  ('Kepala tidak disebut; yang sakit adalah kaki.', '頭 が 痛い です 。', 'Kepalaku sakit.'),
  ('Air ada: ia mau minum air sesudah itu.', '水 を 飲みます 。', 'Aku minum air.'),
  ('Hujan tidak disebut dalam dialog.', '雨 が 降ります 。', 'Hujan turun.')],
 'Jawaban benar: karena kakinya sakit. {足 が 痛い です} = kakiku sakit; ibu lalu berkata {休みましょう}.', ('足 が 痛い です 。', 'Kakiku sakit.'),
 ['{足} (ashi) = kaki.', '{走ります} → {走りません} = tidak berlari.'])
