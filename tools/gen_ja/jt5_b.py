"""Try-out 1 (JLPT N5): bagian 3 読解 dan bagian 4 聴解 (data skrip audio + soal). Semua orisinal."""
from jt5_lib import *

B.LX.update({
 '男の人': ('おとこのひと', 'otoko_no_hito'), '女の人': ('おんなのひと', 'onna_no_hito'), '最初': ('さいしょ', 'saisho'), 'あや': ('', 'aya'), '一人': ('ひとり', 'hitori'),
 'お誕生日': ('おたんじょうび', 'otanjoubi'), 'そう': ('', 'sou'), 'いります': ('', 'irimasu'), '一時半': ('いちじはん', 'ichijihan'), '五百円': ('ごひゃくえん', 'gohyakuen'),
 '七百円': ('ななひゃくえん', 'nanahyakuen'), '二時': ('にじ', 'niji'), '午前': ('ごぜん', 'gozen'), '午後': ('ごご', 'gogo'), '三時': ('さんじ', 'sanji'), '映画館': ('えいがかん', 'eigakan'),
 'ずつ': ('', 'zutsu'), '休み': ('やすみ', 'yasumi'), 'さくら': ('', 'sakura'), '前': ('まえ', 'mae'), '後ろ': ('うしろ', 'ushiro'), '学生': ('がくせい', 'gakusei'), '大丈夫': ('だいじょうぶ', 'daijoubu'),
 'こと': ('', 'koto'), 'これから': ('', 'korekara'), '何': ('なに', 'nani'), '言います': ('いいます', 'iimasu'), '二人': ('ふたり', 'futari'),
})
B.LX.pop('よくない', None)
B.LX.update({'よく': ('', 'yoku'), 'ない': ('', 'nai'), '書きました': ('かきました', 'kakimashita'), 'ありがとう': ('', 'arigatou'), 'ございます': ('', 'gozaimasu'), 'しましょう': ('', 'shimashou'), '買いません': ('かいません', 'kaimasen')})


def _pass(lines):
    h = ''
    for dsl, tr in lines:
        s = S(dsl)
        h += '<div class="exl"><div class="zhq" lang="ja">%s</div><div class="gloss tr" lang="id">%s</div></div>' % (s.glyph(), trs(s, tr))
    return h


def dokkai():
    # ---- teks pendek: pesan
    t1 = [
        ('ゆか さん 、', '{ゆか:Yuka}, '),
        ('明日 は 土曜日 です 。 いっしょ に 映画 を 見ませんか 。', '{明日:Besok} hari {土曜日:Sabtu}. Mau {映画:menonton film} bersama?'),
        ('映画 は 午後 二時 から です 。', '{映画:Filmnya} mulai jam dua {午後:siang}.'),
        ('駅 の 前 で 一時半 に 会いましょう 。', 'Ayo bertemu di {前:depan} {駅:stasiun} jam {一時半:satu lewat setengah}.'),
        ('明日 は 雨 です から 、 傘 を 使って ください 。', '{明日:Besok} {雨:hujan}, jadi tolong {使って:pakai} {傘:payung}.'),
        ('けんた', '{けんた:Kenta}'),
    ]
    h1 = '<h3 lang="id">Teks pendek: pesan dari Kenta</h3><p class="instr" lang="id">Baca pesan berikut, lalu jawab 3 soal.</p>' + _pass(t1)
    q1 = []
    q1.append(MQ('Film mulai jam berapa?', [
        ('~午後 二時', 'Benar (tersurat). 映画 は 午後 二時 から です: film mulai jam dua siang. ', '映画 は 三時 から です 。', '{映画:Filmnya} mulai dari jam {三時:tiga}.'),
        ('~午後 一時半', 'Itu jam mereka bertemu (会いましょう), bukan jam film mulai. ', '駅 の 前 で 一時半 に 会いましょう 。', 'Ayo bertemu di {前:depan} {駅:stasiun} jam {一時半:satu lewat setengah}.'),
        ('~午前 二時', 'Salah: teks menulis 午後 (siang-malam), bukan 午前 (pagi). ', '午前 九時 に 会います 。', 'Bertemu jam sembilan {午前:pagi}.'),
        ('~午後 三時', 'Teks tidak menyebut jam tiga. ', '午後 三時 に 家 へ 帰ります 。', 'Pulang ke {家:rumah} jam tiga {午後:siang}.')],
        'から sesudah jam = mulai dari jam itu. 午前 = pagi, 午後 = siang sampai malam.'))
    q1.append(MQ('Di mana Kenta dan Yuka bertemu?', [
        ('~駅 の 前', 'Benar (tersurat). 駅 の 前 で 会いましょう: bertemu di depan stasiun. ', '駅 の 前 に 交番 が あります 。', 'Di {前:depan} {駅:stasiun} ada {交番:pos polisi}.'),
        ('~映画館 の 前', 'Bioskop adalah tempat menonton, bukan tempat bertemu dalam pesan ini. ', '映画館 で 映画 を 見ます 。', 'Menonton {映画:film} di {映画館:bioskop}.'),
        ('~公園', 'Taman tidak disebut dalam pesan. ', '日曜日 に 公園 へ 行きます 。', 'Pada {日曜日:hari Minggu} pergi ke {公園:taman}.'),
        ('~ゆか さん の 家', 'Rumah Yuka tidak disebut. ', '友だち の 家 へ 行きます 。', 'Pergi ke rumah {友だち:teman}.')],
        'Cari pola 〜 で 会いましょう: tempat + で + bertemu.'))
    q1.append(MQ('Mengapa Kenta menulis 「傘 を 使って ください」?', [
        ('Karena besok akan hujan', 'Benar (tersurat). 明日 は 雨 です から: kalimat sebelum から adalah alasannya. ', '雨 です から 、 傘 を 使います 。', 'Karena {雨:hujan}, memakai {傘:payung}.'),
        ('Karena payung itu murah', 'Teks tidak berbicara tentang harga payung. ', 'この 傘 は 安い です 。', '{傘:Payung} ini {安い:murah}.'),
        ('Karena film itu di luar ruangan', 'Film ditonton di bioskop; tidak ada kalimat tentang luar ruangan.', None, None),
        ('Karena Yuka tidak punya payung', 'Teks tidak menyebut Yuka tidak punya payung; alasannya adalah hujan.', None, None)],
        'Tanda alasan: 〜 です から 、 … (karena ~, …).'))
    # ---- teks menengah: liburan ke Kyoto
    t2 = [
        ('あや は 夏 に 友だち と 京都 へ 行きました 。', '{あや:Aya} pergi ke {京都:Kyoto} pada {夏:musim panas} bersama {友だち:teman}.'),
        ('京都 は とても 暑かった です 。', '{京都:Kyoto} sangat {暑かった:panas}.'),
        ('ホテル は 神社 の 前 に あります 。', '{ホテル:Hotelnya} ada di {前:depan} {神社:kuil}.'),
        ('ホテル の 部屋 は 広くて きれい でした 。', '{部屋:Kamar} {ホテル:hotel} {広くて:luas} dan {きれい:bersih}.'),
        ('朝 、 神社 へ 行きました 。', '{朝:Pagi} pergi ke {神社:kuil}.'),
        ('昼 、 カフェ で 冷たい お茶 を 飲みました 。', '{昼:Siang} minum {お茶:teh} {冷たい:dingin} di {カフェ:kafe}.'),
        ('夜 は レストラン で 魚 を 食べました 。 とても おいしかった です 。', '{夜:Malam} makan {魚:ikan} di {レストラン:restoran}. Sangat {おいしかった:enak}.'),
    ]
    h2 = '<h3 lang="id">Teks menengah: liburan Aya</h3><p class="instr" lang="id">Baca cerita berikut, lalu jawab 4 soal.</p>' + _pass(t2)
    q2 = []
    q2.append(MQ('Aya pergi ke Kyoto bersama siapa?', [
        ('~友だち', 'Benar (tersurat). 友だち と 京都 へ 行きました: pergi bersama teman. ', '友だち と 映画 を 見ます 。', 'Menonton {映画:film} bersama {友だち:teman}.'),
        ('~母', 'Ibu tidak disebut dalam teks. ', '母 と 料理 を 作ります 。', 'Memasak bersama {母:ibu}.'),
        ('~先生', 'Guru tidak disebut dalam teks. ', '先生 は 駅 に います 。', '{先生:Guru} ada di {駅:stasiun}.'),
        ('~一人', 'Teks berkata 友だち と (bersama teman), jadi bukan sendirian. ', '一人 で 行きます 。', 'Pergi {一人:sendirian}.')],
        'と sesudah orang = “bersama”. Sendirian: 一人 で.'))
    q2.append(MQ('Di mana hotel Aya?', [
        ('~神社 の 前', 'Benar (tersurat). ホテル は 神社 の 前 に あります. ', '駅 の 前 に 銀行 が あります 。', 'Di {前:depan} {駅:stasiun} ada {銀行:bank}.'),
        ('~駅 の 隣', 'Stasiun tidak disebut sebagai letak hotel; letaknya di depan kuil. ', '銀行 は 駅 の 隣 です 。', '{銀行:Bank} ada di {隣:sebelah} {駅:stasiun}.'),
        ('~公園 の 後ろ', 'Taman tidak disebut dalam teks. ', '公園 の 後ろ に 庭 が あります 。', 'Di {後ろ:belakang} {公園:taman} ada {庭:halaman}.'),
        ('~空港 の 隣', 'Bandara tidak disebut dalam teks. ', '空港 へ 行きます 。', 'Pergi ke {空港:bandara}.')],
        'Posisi: 前 (depan), 後ろ (belakang), 隣 (sebelah).'))
    q2.append(MQ('Mengapa Aya minum teh dingin pada siang hari?', [
        ('Karena Kyoto sangat panas', 'Benar (tersirat). Teks berkata 京都 は とても 暑かった dan 昼 、 冷たい お茶 を 飲みました; alasannya tidak diucapkan, kamu menyimpulkannya. ', '暑い です から 、 冷たい ジュース を 飲みます 。', 'Karena {暑い:panas}, minum {ジュース:jus} {冷たい:dingin}.'),
        ('Karena Aya sakit flu', 'Teks tidak menyebut flu; orang flu biasanya minum yang hangat. ', '風邪 です から 、 薬 を 飲みます 。', 'Karena {風邪:flu}, minum {薬:obat}.'),
        ('Karena teh itu murah', 'Teks tidak menyebut harga teh. ', 'お茶 は 二百円 です 。', '{お茶:Teh} {二百円:200 yen}.'),
        ('Karena temannya yang meminta', 'Teks tidak menyebut permintaan teman.', None, None)],
        'Soal tersirat: hubungkan cuaca (暑かった) dengan pilihan minuman (冷たい).'))
    q2.append(MQ('Apa yang Aya makan di restoran pada malam hari?', [
        ('~魚', 'Benar (tersurat). 夜 は レストラン で 魚 を 食べました. ', '魚 を 食べます 。', 'Makan {魚:ikan}.'),
        ('~肉', 'Daging tidak disebut dalam teks. ', '肉 を 食べます 。', 'Makan {肉:daging}.'),
        ('~パン', 'Roti tidak disebut dalam teks. ', '朝 パン を 食べます 。', '{朝:Pagi} makan {パン:roti}.'),
        ('~卵', 'Telur tidak disebut dalam teks. ', '卵 を 買います 。', 'Membeli {卵:telur}.')],
        'Kata kerja 食べました (lampau) ditandai を sesudah benda: 魚 を.'))
    # ---- mencari informasi: daftar harga
    t3 = [
        ('カフェ さくら', '{さくら:Kafe Sakura}'),
        ('コーヒー 三百五十円', '{コーヒー:Kopi} {三百五十円:350 yen}'),
        ('お茶 二百円', '{お茶:Teh} {二百円:200 yen}'),
        ('ケーキ 四百円', '{ケーキ:Kue} {四百円:400 yen}'),
        ('パン 三百円', '{パン:Roti} {三百円:300 yen}'),
        ('午前 九時 から 午後 六時 まで', 'Dari jam sembilan {午前:pagi} sampai jam enam {午後:sore}'),
        ('日曜日 は 休み です', 'Hari {日曜日:Minggu} {休み:libur}'),
    ]
    h3 = '<h3 lang="id">Mencari informasi: daftar harga kafe</h3><p class="instr" lang="id">Lihat daftar berikut, lalu jawab 3 soal.</p>' + _pass(t3)
    q3 = []
    q3.append(MQ('Kue dan teh: berapa yen semuanya?', [
        ('~六百円', 'Benar. ケーキ 四百円 + お茶 二百円 = 六百円. ', 'ケーキ は 四百円 です 。', '{ケーキ:Kue} {四百円:400 yen}.'),
        ('~五百円', 'Salah hitung: 400 + 200 = 600, bukan 500. ', 'お茶 は 二百円 です 。', '{お茶:Teh} {二百円:200 yen}.'),
        ('~七百円', '700 yen adalah kue (400) + roti (300), bukan kue + teh. ', 'パン は 三百円 です 。', '{パン:Roti} {三百円:300 yen}.'),
        ('~六百五十円', '650 yen adalah kopi (350) + roti (300). ', 'コーヒー は 三百五十円 です 。', '{コーヒー:Kopi} {三百五十円:350 yen}.')],
        'Cari tiap harga di daftar, lalu jumlahkan; cek ulang dua kali.'))
    q3.append(MQ('Kafe ini libur pada hari apa?', [
        ('~日曜日', 'Benar (tersurat). 日曜日 は 休み です. ', '日曜日 は 休み です 。', '{日曜日:Hari Minggu} {休み:libur}.'),
        ('~月曜日', 'Hari Senin tidak disebut sebagai hari libur. ', '月曜日 に 会社 へ 行きます 。', 'Pada {月曜日:hari Senin} pergi ke {会社:kantor}.'),
        ('~土曜日', 'Hari Sabtu tidak disebut sebagai hari libur. ', '土曜日 に 映画 を 見ます 。', 'Pada {土曜日:hari Sabtu} menonton {映画:film}.'),
        ('~毎日', 'Tidak benar: kafe buka setiap hari kecuali hari Minggu. ', '毎日 本 を 読みます 。', '{毎日:Setiap hari} membaca {本:buku}.')],
        '休み (やすみ) = libur; cari kata ini di bagian bawah daftar.'))
    q3.append(MQ('Kopi dan roti: berapa yen semuanya?', [
        ('~六百五十円', 'Benar. コーヒー 三百五十円 + パン 三百円 = 六百五十円. ', 'コーヒー と パン を ください 。', 'Tolong {コーヒー:kopi} dan {パン:roti}.'),
        ('~六百円', '600 yen adalah kue (400) + teh (200); bukan kopi + roti. ', 'ケーキ と お茶 を ください 。', 'Tolong {ケーキ:kue} dan {お茶:teh}.'),
        ('~五百円', 'Salah hitung: kopi 350 + roti 300 = 650, bukan 500. ', 'お茶 は 二百円 です 。', '{お茶:Teh} {二百円:200 yen}.'),
        ('~七百円', '700 yen adalah kue (400) + roti (300). ', 'ケーキ と パン を ください 。', 'Tolong {ケーキ:kue} dan {パン:roti}.')],
        '350 + 300 = 650: tambahkan ratusan dan puluhan terpisah.'))
    return [dict(t='html', html=h1), dict(t='mcq', title='Teks pendek: 3 soal', instr='Jawab berdasarkan pesan di atas.', qs=q1),
            dict(t='html', html=h2), dict(t='mcq', title='Teks menengah: 4 soal', instr='Jawab berdasarkan cerita di atas.', qs=q2),
            dict(t='html', html=h3), dict(t='mcq', title='Mencari informasi: 3 soal', instr='Jawab berdasarkan daftar di atas.', qs=q3)]


# =================== 聴解: skrip audio. tiap item: speaker f/m/n, kalimat DSL; terjemahan per baris
LQ = []


def L(key, jenis, lines, trs_, spoken_q, qdisp, rows, tip, repeat=True):
    LQ.append(dict(key=key, jenis=jenis, lines=lines, trs=trs_, spoken_q=spoken_q, qdisp=qdisp, rows=rows, tip=tip, repeat=repeat))


# ---------- 課題理解 (5)
L('t1', 'kadai', [('m', 'すみません 、 駅 は どこ です か 。'),
                  ('f', 'この 道 を まっすぐ 行って 、 角 を 右 に 曲がって ください 。 駅 は 銀行 の 隣 です 。'),
                  ('m', 'ありがとう ございます 。')],
  ['Permisi, di mana stasiun?', 'Jalan lurus di jalan ini, lalu belok kanan di sudut. Stasiun ada di sebelah bank.', 'Terima kasih.'],
  '男の人 は 最初 に 何 を します か 。', 'Apa yang pertama kali dilakukan si pria?',
  [('~まっすぐ 行きます', 'Benar. Perempuan berkata この 道 を まっすぐ 行って 、 角 を 右 に 曲がって: yang pertama adalah berjalan lurus. ', 'まっすぐ 行って ください 。', 'Tolong jalan {まっすぐ:lurus}.'),
   ('~右 に 曲がります', 'Belok kanan adalah langkah kedua, sesudah berjalan lurus. ', '角 を 右 に 曲がります 。', 'Belok ke {右:kanan} di {角:sudut}.'),
   ('~銀行 へ 行きます', 'Bank hanya penanda letak stasiun (銀行 の 隣), bukan tujuan. ', '銀行 は 駅 の 隣 です 。', '{銀行:Bank} ada di {隣:sebelah} {駅:stasiun}.'),
   ('~駅 で 待ちます', 'Ia baru akan sampai di stasiun sesudah berjalan; menunggu tidak disebut. ', '駅 で 友だち を 待ちます 。', 'Menunggu {友だち:teman} di {駅:stasiun}.')],
  'Pertanyaan “最初 (pertama)”: dengarkan urutan 〜 て 、 〜 て.')
L('t2', 'kadai', [('f', '今日 の 晩ご飯 は カレー です 。'), ('m', '何 が いります か 。'), ('f', '肉 と 卵 を 買って ください 。 ごはん は あります 。'), ('m', 'はい 、 スーパー へ 行きます 。')],
  ['Makan malam hari ini kari.', 'Apa yang dibutuhkan?', 'Tolong belikan daging dan telur. Nasi sudah ada.', 'Baik, aku pergi ke supermarket.'],
  '男の人 は 何 を 買います か 。', 'Apa yang akan dibeli si pria?',
  [('~肉 と 卵', 'Benar. 肉 と 卵 を 買って ください: yang dibeli daging dan telur. ', '肉 と 魚 を 買います 。', 'Membeli {肉:daging} dan {魚:ikan}.'),
   ('~ごはん と 肉', 'ごはん は あります (sudah ada), jadi tidak dibeli. ', 'ごはん は あります 。', '{ごはん:Nasi} ada.'),
   ('~卵 と パン', 'Roti tidak disebut dalam percakapan. ', '朝 パン を 食べます 。', '{朝:Pagi} makan {パン:roti}.'),
   ('~魚 と 卵', 'Ikan tidak disebut dalam percakapan. ', '魚 を 食べます 。', 'Makan {魚:ikan}.')],
  'Ada kata yang menolak: “ごはん は あります” berarti tidak perlu dibeli.')
L('t3', 'kadai', [('f', '頭 が 痛い です 。 熱 も あります 。'), ('m', '今日 は 会社 を 休んで 、 病院 へ 行って ください 。'), ('f', 'はい 、 薬 も もらいます 。')],
  ['Kepalaku sakit. Aku juga demam.', 'Hari ini tolong libur dari kantor dan pergilah ke rumah sakit.', 'Baik. Aku juga akan menerima obat.'],
  '女の人 は これから 何 を します か 。', 'Apa yang akan dilakukan si perempuan?',
  [('~会社 を 休んで 病院 へ 行きます', 'Benar. Pria menyuruh 会社 を 休んで 、 病院 へ 行って ください, dan perempuan menyetujui. ', '会社 を 休みます 。', '{会社:Kantor} libur.'),
   ('~会社 へ 行きます', 'Ia disuruh libur dari kantor, bukan pergi ke kantor. ', '会社 へ 行きます 。', 'Pergi ke {会社:kantor}.'),
   ('~駅 で 友だち を 待ちます', 'Tidak ada kalimat tentang menunggu teman. ', '駅 で 友だち を 待ちます 。', 'Menunggu {友だち:teman} di {駅:stasiun}.'),
   ('~家 で 料理 を 作ります', 'Tidak ada kalimat tentang memasak. ', '家 で 料理 を 作ります 。', 'Memasak di {家:rumah}.')],
  '〜 て 、 〜 て ください: dua perintah berurutan.')
L('t4', 'kadai', [('f', '切符 は もう 買いました か 。'), ('m', 'いいえ 、 まだ です 。 今 買います 。'), ('f', 'じゃ 、 私 は 先 に 電車 に 乗ります 。')],
  ['Sudah beli tiket?', 'Belum. Sekarang aku beli.', 'Kalau begitu, aku naik kereta duluan.'],
  '男の人 は 最初 に 何 を します か 。', 'Apa yang pertama kali dilakukan si pria?',
  [('~切符 を 買います', 'Benar. Ia berkata まだ です 。 今 買います: ia membeli tiket sekarang. ', '駅 で 切符 を 買います 。', 'Di {駅:stasiun} membeli {切符:tiket}.'),
   ('~電車 に 乗ります', 'Yang naik kereta duluan adalah perempuan (先 に 電車 に 乗ります). ', '電車 に 乗ります 。', 'Naik {電車:kereta}.'),
   ('~駅 で 待ちます', 'Menunggu tidak disebut. ', '駅 で 待ちます 。', 'Menunggu di {駅:stasiun}.'),
   ('~家 へ 帰ります', 'Pulang tidak disebut. ', '家 へ 帰ります 。', 'Pulang ke {家:rumah}.')],
  'まだ です = belum; 今 〜 ます = sekarang akan ~.')
L('t5', 'kadai', [('m', '外 は 雨 です 。'), ('f', '傘 が ありません 。'), ('m', '私 の 傘 を 使って ください 。 私 は バス で 行きます 。')],
  ['Di luar hujan.', 'Aku tidak punya payung.', 'Tolong pakai payungku. Aku pergi naik bus.'],
  '女の人 は どう します か 。', 'Apa yang akan dilakukan si perempuan?',
  [('~男の人 の 傘 を 使います', 'Benar. Pria berkata 私 の 傘 を 使って ください: ia meminjamkan payungnya. ', '私 の 傘 を 使います 。', 'Memakai {傘:payung} {私:ku}.'),
   ('~傘 を 買います', 'Pria meminjamkan payungnya; tidak ada pembelian. ', '店 で 傘 を 買います 。', 'Membeli {傘:payung} di {店:toko}.'),
   ('~雨 の 中 を 走ります', 'Ia tidak berlari di tengah hujan karena dipinjami payung. ', '公園 を 走ります 。', 'Berlari di {公園:taman}.'),
   ('~バス で 行きます', 'Yang naik bus adalah pria (私 は バス で 行きます). ', 'バス で 行きます 。', 'Pergi naik {バス:bus}.')],
  'Perhatikan siapa yang melakukan apa: 私 は バス = si pria.')

# ---------- ポイント理解 (4)
L('p1', 'point', [('f', '映画 は 何時 から です か 。'), ('m', '三時半 から です 。'), ('f', 'じゃ 、 三時 に 駅 で 会いましょう 。'), ('m', 'はい 、 そう しましょう 。')],
  ['Film mulai jam berapa?', 'Mulai jam setengah empat.', 'Kalau begitu, ayo bertemu di stasiun jam tiga.', 'Baik, begitu saja.'],
  '二人 は 何時 に 会います か 。', 'Mereka akan bertemu jam berapa?',
  [('~三時', 'Benar. 三時 に 駅 で 会いましょう: bertemu jam tiga. ', '三時 に 会います 。', 'Bertemu jam {三時:tiga}.'),
   ('~三時半', '三時半 adalah jam film mulai, bukan jam bertemu. ', '映画 は 三時半 から です 。', '{映画:Filmnya} mulai jam {三時半:setengah empat}.'),
   ('~二時', 'Jam dua tidak disebut. ', '二時 に 家 へ 帰ります 。', 'Pulang jam {二時:dua}.'),
   ('~四時', 'Jam empat tidak disebut. ', '四時 に 家 へ 帰ります 。', 'Pulang jam {四時:empat}.')],
  'Ada dua jam dalam dialog; tanyakan mana yang jawabannya (jam bertemu vs jam mulai).', repeat=True)
L('p2', 'point', [('m', 'この シャツ は いくら です か 。'), ('f', '三千円 です 。'), ('m', 'ちょっと 高い です ね 。 あの 白い シャツ は 。'), ('f', 'あれ は 二千円 です 。'), ('m', 'じゃ 、 あれ を ください 。')],
  ['Kemeja ini berapa?', '3.000 yen.', 'Agak mahal, ya. Bagaimana kemeja putih itu?', 'Itu 2.000 yen.', 'Kalau begitu, tolong yang itu.'],
  '男の人 は どの シャツ を 買います か 。', 'Kemeja mana yang dibeli si pria?',
  [('~二千円 の 白い シャツ', 'Benar. あれ (kemeja putih) 二千円, lalu あれ を ください. ', '白い シャツ を ください 。', 'Tolong {シャツ:kemeja} {白い:putih}.'),
   ('~三千円 の シャツ', 'Kemeja 3.000 yen dianggap ちょっと 高い (agak mahal), jadi tidak dibeli. ', 'この シャツ は 三千円 です 。', '{シャツ:Kemeja} ini {三千円:3.000 yen}.'),
   ('~青い シャツ', 'Kemeja biru tidak disebut. ', '青い シャツ が 欲しい です 。', 'Ingin {シャツ:kemeja} {青い:biru}.'),
   ('~買いません', 'Ia membeli: じゃ 、 あれ を ください. ', '何 も 買いません 。'.replace('何 も', '今日 は'), '{今日:Hari ini} tidak membeli.')],
  'あれ = “yang itu (jauh)”: cari kata yang ditunjuknya di kalimat sebelumnya.')
L('p3', 'point', [('f', 'けんた さん 、 いっしょ に 公園 へ 行きません か 。'), ('m', 'ありがとう 。 でも 、 今日 は 頭 が 痛い です 。'), ('f', '大丈夫 です か 。'), ('m', 'はい 。 家 で 休みます 。')],
  ['Kenta, mau pergi ke taman bersama?', 'Terima kasih. Tapi hari ini kepalaku sakit.', 'Tidak apa-apa?', 'Ya. Aku istirahat di rumah.'],
  '男の人 は なぜ 公園 へ 行きませんか 。', 'Mengapa si pria tidak pergi ke taman?',
  [('~頭 が 痛い です から', 'Benar. Ia berkata 今日 は 頭 が 痛い です lalu 家 で 休みます. ', '頭 が 痛い です から 、 休みます 。', 'Karena {頭:kepalaku} {痛い:sakit}, istirahat.'),
   ('~雨 です から', 'Hujan tidak disebut. ', '雨 です から 、 傘 を 使います 。', 'Karena {雨:hujan}, memakai {傘:payung}.'),
   ('~忙しい です から', 'Ia tidak menyebut sibuk. ', '今日 は 忙しい です 。', '{今日:Hari ini} {忙しい:sibuk}.'),
   ('~公園 は 遠い です から', 'Jarak taman tidak disebut. ', '公園 は 近い です 。', '{公園:Taman} {近い:dekat}.')],
  'Tanda penolakan: でも 、 … (tetapi, …): alasan ada sesudahnya.')
L('p4', 'point', [('m', 'この 部屋 は きれい です ね 。'), ('f', 'はい 。 でも 、 駅 から 遠い です 。'), ('m', 'バス が あります よ 。')],
  ['Kamar ini bersih, ya.', 'Ya. Tapi jauh dari stasiun.', 'Ada bus, lho.'],
  '女の人 は この 部屋 の 何 が よく ない と 言います か 。', 'Apa yang dikatakan si perempuan kurang baik dari kamar ini?',
  [('~駅 から 遠い です', 'Benar. Sesudah でも (tetapi) ia berkata 駅 から 遠い です. ', '駅 から 遠い です 。', 'Jauh dari {駅:stasiun}.'),
   ('~部屋 が 小さい です', 'Ukuran kamar tidak disebut. ', '部屋 が 小さい です 。', '{部屋:Kamarnya} {小さい:kecil}.'),
   ('~部屋 が きれい じゃ ありません', 'Yang berkata kamar bersih adalah pria; perempuan setuju (はい). ', '部屋 が きれい です 。', '{部屋:Kamarnya} {きれい:bersih}.'),
   ('~部屋 が 高い です', 'Harga tidak disebut. ', '部屋 が 高い です 。', '{部屋:Kamarnya} {高い:mahal}.')],
  'でも 、 … : bagian sesudah でも biasanya berisi sisi yang kurang baik.')

# ---------- 発話表現 (3): narator menjelaskan situasi
L('u1', 'hatsuwa', [('n', 'レストラン で 、 水 が 欲しい です 。 店 の 人 に 何 と 言います か 。')], ['Di restoran, kamu ingin air putih. Apa yang kamu katakan kepada pegawai?'],
  None, 'Apa yang dikatakan kepada pegawai restoran?',
  [('~すみません 、 水 を ください 。', 'Benar. すみません (permisi) memanggil pegawai, lalu 水 を ください (tolong air). ', 'すみません 、 お茶 を ください 。', 'Permisi, tolong {お茶:teh}.'),
   ('~いただきます 。', 'いただきます diucapkan sebelum makan. ', 'いただきます 。', 'Selamat makan.'),
   ('~ごちそうさまでした 。', 'ごちそうさまでした diucapkan sesudah makan. ', 'ごちそうさまでした 。', 'Terima kasih atas hidangannya.'),
   ('~いらっしゃいませ 。', 'いらっしゃいませ diucapkan pegawai kepada pelanggan, bukan sebaliknya. ', 'いらっしゃいませ 。', 'Selamat datang.')],
  'Memesan: すみません + benda + を ください.', repeat=False)
L('u2', 'hatsuwa', [('n', '友だち の 家 に 入ります 。 何 と 言います か 。')], ['Kamu masuk ke rumah temanmu. Apa yang kamu katakan?'],
  None, 'Apa yang dikatakan saat masuk rumah teman?',
  [('~おじゃまします 。', 'Benar. おじゃまします = “permisi, aku mengganggu”, diucapkan saat masuk rumah orang lain. ', 'おじゃまします 。', 'Permisi (masuk rumah orang).'),
   ('~いってきます 。', 'いってきます diucapkan saat berangkat dari rumah sendiri. ', 'いってきます 。', 'Aku berangkat.'),
   ('~ただいま 。', 'ただいま diucapkan saat pulang ke rumah sendiri. ', 'ただいま 。', 'Aku pulang.'),
   ('~おやすみなさい 。', 'おやすみなさい diucapkan sebelum tidur. ', 'おやすみなさい 。', 'Selamat tidur.')],
  'Rumah sendiri: ただいま (pulang), いってきます (berangkat). Rumah orang: おじゃまします.', repeat=False)
L('u3', 'hatsuwa', [('n', '友だち の お誕生日 です 。 何 と 言います か 。')], ['Hari ini ulang tahun temanmu. Apa yang kamu katakan?'],
  None, 'Apa yang dikatakan pada hari ulang tahun teman?',
  [('~お誕生日 おめでとうございます 。', 'Benar. おめでとうございます = selamat. ', 'お誕生日 おめでとうございます 。', 'Selamat ulang tahun.'),
   ('~すみません 。', 'すみません = permisi atau maaf, bukan ucapan selamat. ', 'すみません 。', 'Maaf; permisi.'),
   ('~いただきます 。', 'いただきます diucapkan sebelum makan. ', 'いただきます 。', 'Selamat makan.'),
   ('~いらっしゃいませ 。', 'いらっしゃいませ diucapkan pegawai kepada pelanggan. ', 'いらっしゃいませ 。', 'Selamat datang.')],
  'おめでとうございます = selamat (ulang tahun, tahun baru, lulus).', repeat=False)

# ---------- 即時応答 (4)
L('i1', 'sokuji', [('f', '今日 は 何 を 食べたい です か 。')], ['Hari ini kamu ingin makan apa?'], None, 'Pilih jawaban yang paling tepat untuk pertanyaan yang didengar.',
  [('~ラーメン が 食べたい です 。', 'Benar. Pertanyaan menanyakan makanan yang diinginkan (何 を 食べたい); jawabannya 〜 が 食べたい です. ', 'カレー が 食べたい です 。', 'Ingin makan {カレー:kari}.'),
   ('~七百円 です 。', 'Itu menjawab “berapa harganya”, bukan “ingin makan apa”. ', 'ラーメン は 七百円 です 。', '{ラーメン:Ramen} {七百円:700 yen}.'),
   ('~電車 で 行きます 。', 'Itu menjawab “naik apa”, bukan “makan apa”. ', '電車 で 行きます 。', 'Pergi naik {電車:kereta}.'),
   ('~午後 三時 です 。', 'Itu menjawab “jam berapa”. ', '午後 三時 です 。', 'Jam tiga {午後:siang}.')],
  'Kata tanya 何 を = “apa”; jawaban berupa benda.', repeat=False)
L('i2', 'sokuji', [('m', 'この 近く に 銀行 が あります か 。')], ['Di dekat sini ada bank?'], None, 'Pilih jawaban yang paling tepat untuk pertanyaan yang didengar.',
  [('~はい 、 駅 の 隣 に あります 。', 'Benar. Pertanyaan ya/tidak (ありますか); jawaban はい + letak. ', 'はい 、 公園 の 前 に あります 。', 'Ya, ada di {前:depan} {公園:taman}.'),
   ('~はい 、 元気 です 。', '元気 です menjawab “apa kabar”, bukan keberadaan bank. ', 'はい 、 元気 です 。', 'Ya, {元気:sehat}.'),
   ('~いいえ 、 三時 です 。', 'Jam tiga tidak menjawab keberadaan. ', '三時 です 。', 'Jam {三時:tiga}.'),
   ('~私 は 銀行 が 好き です 。', 'Itu menyatakan kesukaan, bukan menjawab ada-tidaknya bank. ', '私 は 音楽 が 好き です 。', '{私:Aku} {好き:suka} {音楽:musik}.')],
  'あります か → jawab はい / いいえ + letak.', repeat=False)
L('i3', 'sokuji', [('f', 'すみません 、 今 何時 です か 。')], ['Permisi, sekarang jam berapa?'], None, 'Pilih jawaban yang paling tepat untuk pertanyaan yang didengar.',
  [('~三時十分 です 。', 'Benar. 何時 (jam berapa) dijawab dengan jam. ', '今 は 九時半 です 。', 'Sekarang jam {九時半:setengah sepuluh}.'),
   ('~はい 、 そう です 。', 'Jawaban はい untuk pertanyaan ya/tidak; 何時 bukan pertanyaan ya/tidak. ', 'はい 、 そう です 。', 'Ya, begitu.'),
   ('~三百円 です 。', 'Itu menjawab “berapa harganya”. ', 'これ は 三百円 です 。', '{これ:Ini} {三百円:300 yen}.'),
   ('~月曜日 です 。', 'Itu menjawab “hari apa”. ', '今日 は 月曜日 です 。', '{今日:Hari ini} {月曜日:hari Senin}.')],
  '何時 → jam; いくら → harga; 何曜日 → hari.', repeat=False)
L('i4', 'sokuji', [('m', '昨日 は 何 を しました か 。')], ['Kemarin kamu melakukan apa?'], None, 'Pilih jawaban yang paling tepat untuk pertanyaan yang didengar.',
  [('~友だち と 映画 を 見ました 。', 'Benar. Pertanyaan lampau (しました); jawaban juga lampau: 見ました. ', '昨日 公園 へ 行きました 。', '{昨日:Kemarin} pergi ke {公園:taman}.'),
   ('~明日 行きます 。', '明日 = besok (masa depan), tidak cocok dengan “kemarin”. ', '明日 行きます 。', '{明日:Besok} pergi.'),
   ('~七百円 です 。', 'Itu menjawab “berapa harganya”. ', 'ラーメン は 七百円 です 。', '{ラーメン:Ramen} {七百円:700 yen}.'),
   ('~三時 です 。', 'Itu menjawab “jam berapa”. ', '三時 です 。', 'Jam {三時:tiga}.')],
  '昨日 → jawaban lampau (〜 ました).', repeat=False)

GROUPS = [('kadai', 'Memahami tugas (Kadai rikai): 5 soal', 'Dengarkan percakapan (diputar dua kali), lalu jawab pertanyaan yang dibacakan di akhir audio dan tertulis di layar.'),
          ('point', 'Memahami poin (Pointo rikai): 4 soal', 'Dengarkan percakapan (diputar dua kali), lalu jawab pertanyaannya.'),
          ('hatsuwa', 'Ungkapan tepat (Hatsuwa hyougen): 3 soal', 'Dengarkan situasinya, lalu pilih ucapan yang paling tepat.'),
          ('sokuji', 'Jawaban singkat (Sokuji outou): 4 soal', 'Dengarkan satu kalimat, lalu pilih jawaban yang paling tepat. Putar sekali saja untuk latihan seperti ujian.')]

MON = {}


def audio_tag(key):
    f = 't1-%s.mp3' % key
    return ('<span style="display:block;margin:0 0 10px"><audio controls preload="metadata" src="audio/%s" style="display:block;width:100%%;margin:6px 0 2px"></audio>'
            '<a class="dl" href="audio/%s" download>Unduh mp3</a></span>') % (f, f)


def choukai():
    blocks = []
    n = 0
    for g, title, instr in GROUPS:
        qs = []
        for it in [x for x in LQ if x['jenis'] == g]:
            n += 1
            q = aud = audio_tag(it['key'])
            text = '<b>Soal %d.</b> %s' % (n, it['qdisp'])
            qs.append(MQ(aud + text, it['rows'], it['tip']))
        blocks.append(dict(t='mcq', title=title, instr=instr, qs=qs))
    th = '<details><summary><b lang="id">Transkrip dan terjemahan semua audio (buka setelah semua soal dijawab)</b></summary>'
    n = 0
    for it in LQ:
        n += 1
        th += '<h4 lang="id">Soal %d</h4>' % n
        th += _pass([(d, t) for (sp, d), t in zip(it['lines'], it['trs'])])
        if it['spoken_q']:
            th += _pass([(it['spoken_q'], it['qdisp'])])
    th += '</details>'
    blocks.append(dict(t='html', html=th))
    return blocks
