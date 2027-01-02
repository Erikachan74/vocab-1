"""Try-out 2 (JLPT N4), bagian 聴解: 課題理解 (5), ポイント理解 (5), 発話表現 (4), 即時応答 (5) = 19 soal. Skrip audio orisinal.
Tiap item: key, kind, lines [(pembicara 'f'|'m'|'n', dsl, terjemahan)], spoken_q (dsl, dibacakan), qdsl+qid (pertanyaan di layar), opts (dsl), ans, why, tip."""
from jt4_lib import *

LQ = []


def add(**k): LQ.append(k)


# ---------------- 課題理解
add(key='k1', kind='kadai', topic='persiapan perjalanan',
    lines=[('f', '来週 の 旅行 、 楽しみ です ね 。 ホテル の 予約 は もう しました か 。', '{来週:Minggu depan} {旅行:perjalanannya} menyenangkan ya. Apakah {ホテル:hotel} sudah {予約:dipesan}?'),
           ('m', 'ホテル は きのう 電話 して 、 もう 予約 しました よ 。 でも 、 電車 の 切符 は まだ です 。', '{ホテル:Hotel} sudah kupesan kemarin lewat telepon. Tapi {切符:tiket} {電車:kereta} belum.'),
           ('f', 'じゃあ 、 駅 へ 行って 切符 を 買いましょう 。 その 前 に 、 銀行 で お金 を おろさなければ なりません ね 。', 'Kalau begitu, ayo pergi ke {駅:stasiun} beli {切符:tiket}. Sebelum itu, harus menarik {お金:uang} di {銀行:bank} ya.'),
           ('m', 'お金 は きのう おろしました から 、 大丈夫 です 。 まず 切符 を 買いましょう 。', '{お金:Uang} sudah kutarik kemarin, jadi {大丈夫:tidak apa-apa}. Pertama-tama ayo beli {切符:tiket}.')],
    spoken_q='二人 は まず 何 を しますか 。', qdsl='二人 は まず 何 を しますか 。', qid='Apa yang pertama-tama dilakukan kedua orang ini?',
    opts=['ホテル を 予約 する', '銀行 で お金 を おろす', '駅 で 切符 を 買う', '電車 に 乗る'], ans=2,
    why=['ホテル sudah dipesan kemarin (もう 予約 しました). ' + ex('もう 予約 しました 。', 'Sudah {予約:memesan}.'),
         'お金 は きのう おろしました: uang sudah ditarik, jadi tidak perlu lagi. ' + ex('きのう お金 を おろしました 。', '{きのう:Kemarin} menarik {お金:uang}.'),
         'Benar. Pria itu berkata まず 切符 を 買いましょう (pertama beli tiket). まず = “pertama-tama”.',
         'Naik kereta baru bisa dilakukan setelah punya tiket; belum sampai tahap itu.'],
    tip='Kata petunjuk urutan: まず (pertama), その 前 に (sebelum itu), もう 〜 ました (sudah). Coret hal yang sudah selesai.')
add(key='k2', kind='kadai', topic='membeli baju',
    lines=[('f', 'すみません 、 この シャツ の 小さい の は ありますか 。', 'Permisi, apakah {シャツ:kemeja} ini ada yang {小さい:kecil}?'),
           ('m', '小さい サイズ は 今 、 赤 と 白 が あります 。 青 は 売り切れ です 。', 'Ukuran {小さい:kecil} sekarang ada {赤:merah} dan {白:putih}. {青:Biru} sudah {売り切れ:habis}.'),
           ('f', '赤 は ちょっと … 。 白 に します 。 友だち へ の プレゼント です から 、 紙 の 袋 に 入れて もらえますか 。', '{赤:Merah} agak … Aku ambil {白:putih}. Ini {プレゼント:hadiah} untuk {友だち:teman}, bisa dimasukkan ke {袋:kantong} {紙:kertas}?'),
           ('m', 'はい 、 かしこまりました 。', 'Baik, mengerti.')],
    spoken_q='女の人 は どの シャツ を 買いますか 。', qdsl='女の人 は どの シャツ を 買いますか 。', qid='Kemeja mana yang dibeli perempuan itu?',
    opts=['赤い 小さい シャツ', '白い 大きい シャツ', '青い 小さい シャツ', '白い 小さい シャツ'], ans=3,
    why=['Merah memang ada, tetapi dia berkata 赤 は ちょっと … (kurang cocok) dan memilih putih. ' + ex('赤 は ちょっと 。', '{赤:Merah} agak …'),
         'Dia meminta yang 小さい (kecil), bukan 大きい. ' + ex('小さい シャツ を ください 。', 'Minta {シャツ:kemeja} yang {小さい:kecil}.'),
         'Biru 売り切れ (habis), jadi tidak bisa dibeli.',
         'Benar. 小さい サイズ + 白 に します = kemeja putih ukuran kecil.'],
    tip='“〜に します” berarti “aku pilih/ambil 〜”. Dengarkan warna yang dipilih pada kalimat terakhir, bukan warna yang disebut pertama.')
add(key='k3', kind='kadai', topic='pekerjaan di kantor',
    lines=[('m', '田中 さん 、 会議 の 前 に 、 この 資料 を 十部 コピー して ください 。', 'Tanaka-san, sebelum {会議:rapat}, tolong {コピー:fotokopi} {資料:materi} ini sebanyak sepuluh set.'),
           ('f', 'はい 。 一部ずつ ホチキス で とめた ほう が いい です か 。', 'Baik. Apakah sebaiknya dijepret {ホチキス:stapler} per set?'),
           ('m', 'いいえ 、 とめなくて いい です 。 それ より 、 会議 室 の 窓 を 開けて おいて ください 。 暑い です から 。', 'Tidak, tidak perlu dijepret. Lebih baik, tolong {開けて:bukakan} {窓:jendela} {会議:ruang} rapat. Karena {暑い:panas}.'),
           ('f', 'はい 、 わかりました 。', 'Baik, mengerti.')],
    spoken_q='女の人 は 会議 の 前 に 何 を しますか 。', qdsl='女の人 は 会議 の 前 に 何 を しますか 。', qid='Apa yang dilakukan perempuan itu sebelum rapat?',
    opts=['コピー して 窓 を 開ける', 'コピー して ホチキス で とめる', '窓 を 開ける だけ', '会議 室 を そうじ する'], ans=0,
    why=['Benar. Disuruh コピー して (fotokopi) lalu 窓 を 開けて おいて (buka jendela dulu). ' + ex('窓 を 開けて おきます 。', 'Membuka {窓:jendela} (untuk persiapan).'),
         'Dia menawarkan ホチキス, tetapi atasan berkata とめなくて いい (tidak perlu dijepret). ' + ex('行かなくて いい です 。', 'Tidak perlu {行かなくて:pergi}.'),
         'Selain buka jendela, dia juga harus コピー; pilihan ini hanya separuh.',
         'Tidak ada perintah membersihkan ruang rapat.'],
    tip='Pola 〜なくて いい = tidak perlu 〜. Permintaan yang ditolak bukan tugasnya; tugas sebenarnya ada setelah それ より (yang lebih penting).')
add(key='k4', kind='kadai', topic='bertanya arah',
    lines=[('m', 'すみません 、 図書館 へ 行きたい の です が 、 どう 行けば いい です か 。', 'Permisi, saya ingin ke {図書館:perpustakaan}, bagaimana caranya?'),
           ('f', 'この 道 を まっすぐ 行って 、 二つ目 の 信号 を 右 に 曲がって ください 。 銀行 の 隣 です よ 。', 'Lurus terus di {道:jalan} ini, di {信号:lampu lalu lintas} kedua belok {右:kanan}. Di sebelah {銀行:bank}.'),
           ('m', '二つ目 の 信号 を 右 ですね 。 ありがとう ございました 。', 'Di lampu lalu lintas kedua ke kanan ya. Terima kasih.')],
    spoken_q='男の人 は どこ で 曲がりますか 。', qdsl='男の人 は どこ で 曲がりますか 。', qid='Di mana pria itu harus berbelok?',
    opts=['一つ目 の 信号 を 右 に 曲がる', '二つ目 の 信号 を 左 に 曲がる', '二つ目 の 信号 を 右 に 曲がる', '銀行 の 前 を 左 に 曲がる'], ans=2,
    why=['Lampu pertama tidak dipakai; yang disebut 二つ目 (kedua). ' + ex('一つ目 の 角 を 左 です 。', 'Di {角:tikungan} pertama ke {左:kiri}.'),
         'Arahnya 右 (kanan), bukan 左 (kiri).',
         'Benar. 二つ目 の 信号 を 右 に 曲がって = di lampu kedua belok kanan.',
         '銀行 hanya penanda: perpustakaan ada di sebelah bank (銀行 の 隣), bukan tempat berbelok.'],
    tip='Urutan arah: まっすぐ (lurus) → 〜目 の 信号 (lampu ke-) → 右/左 に 曲がる → 目印 (penanda). Catat angka dan arah.')
add(key='k5', kind='kadai', topic='ibu dan anak di rumah',
    lines=[('f', '出かける 前 に 、 電気 を けして ね 。 それから ゴミ も 出して いって 。', 'Sebelum {出かける:pergi}, matikan {電気:lampu} ya. Lalu buang juga {ゴミ:sampah}.'),
           ('m', 'うん 、 わかった 。 あ 、 雨 が ふって いる 。 傘 を 取って くる ね 。', 'Iya. Eh, {雨:hujan} turun. Aku ambil {傘:payung} dulu.'),
           ('f', '傘 より 先 に 、 窓 を しめて ください 。 雨 が 入る から 。', 'Sebelum payung, tolong tutup {窓:jendela}. Karena {雨:hujan} masuk.')],
    spoken_q='男の子 は まず 何 を しますか 。', qdsl='男の子 は まず 何 を しますか 。', qid='Apa yang pertama kali dilakukan anak laki-laki itu?',
    opts=['電気 を けす', 'ゴミ を 出す', '傘 を 取る', '窓 を しめる'], ans=3,
    why=['Ibu memang menyuruh mematikan lampu, tetapi kemudian ada perintah baru yang didahulukan (窓 を しめて). ' + ex('電気 を けして ください 。', 'Tolong matikan {電気:lampu}.'),
         'ゴミ = sampah; disuruh sesudah lampu, bukan yang pertama.',
         'Payung 傘 より 先 に … = “sebelum payung” ada hal lain yang harus dilakukan dulu.',
         'Benar. 傘 より 先 に 、 窓 を しめて = sebelum mengambil payung, tutup jendela dulu. Perintah terakhir ibu menimpa urutan sebelumnya.'],
    tip='Hati-hati pada percakapan yang berubah: perintah terakhir sering mengubah urutan. 先 に = lebih dulu; より 先 に = sebelum (hal itu).')

# ---------------- ポイント理解
add(key='p1', kind='pointo', topic='pesan telepon',
    lines=[('f', 'もしもし 、 田中 です 。 あした の やくそく の 時間 を 三時 から 四時 に かえて もらえませんか 。 場所 は 同じ です 。 会社 で 二時 まで 会議 が あって 、 間に合わない かも しれません 。 すみません が 、 お返事 を ください 。', 'Halo, ini Tanaka. Bisakah {時間:waktu} janji {あした:besok} diubah dari jam {三時:tiga} ke jam {四時:empat}? {場所:Tempatnya} sama. Di {会社:kantor} ada {会議:rapat} sampai jam {二時:dua}, mungkin tidak sempat. Maaf, tolong {お返事:balas}.')],
    spoken_q='女の人 は どうして 時間 を かえたい のです か 。', qdsl='女の人 は どうして 時間 を かえたい のです か 。', qid='Mengapa perempuan itu ingin mengubah waktu janji?',
    opts=['体 の 調子 が 悪い から', '二時 まで 会議 が ある から', '場所 が 遠い から', '電車 が おくれた から'], ans=1,
    why=['Kesehatan tidak disebut sama sekali. ' + ex('体 の 調子 が いい です 。', '{体:Badan}nya {調子:kondisinya} baik.'),
         'Benar. 二時 まで 会議 が あって 間に合わない = ada rapat sampai jam dua, jadi tidak sempat.',
         'Dia bilang 場所 は 同じ (tempat sama); yang diubah hanya jam.',
         'Tidak ada kereta yang terlambat; alasannya rapat.'],
    tip='Alasan biasanya muncul sebelum 〜て (〜があって) atau から/ので. Nomor jam (三時 → 四時) hanyalah perubahan, bukan alasan.')
add(key='p2', kind='pointo', topic='rencana liburan musim panas',
    lines=[('m', '夏休み は どこ か へ 行く の ？', 'Liburan {夏休み:musim panas}, mau pergi ke suatu tempat?'),
           ('f', '海 へ 行く つもり だった けど 、 今年 は 山 に 行く こと に した の 。', 'Awalnya berencana ke {海:laut}, tetapi {今年:tahun ini} aku memutuskan ke {山:gunung}.'),
           ('m', 'どうして ？ 海 も いい じゃない ？', 'Kenapa? {海:Laut} juga bagus, kan?'),
           ('f', '海 は 人 が 多い し 、 暑い から 。 山 なら 涼しい でしょう 。', '{海:Laut} {人:orang}nya banyak dan {暑い:panas}. Kalau {山:gunung} {涼しい:sejuk}, kan.')],
    spoken_q='女の人 は どうして 山 へ 行く ことに しましたか 。', qdsl='女の人 は どうして 山 へ 行く ことに しましたか 。', qid='Mengapa perempuan itu memutuskan pergi ke gunung?',
    opts=['友だち に さそわれた から', '海 に 行った こと が ない から', '海 は 人 が 多くて 暑い から', '山 が 好き だ から'], ans=2,
    why=['Tidak ada teman yang mengajak. ' + ex('友だち に さそわれました 。', 'Diajak {友だち:teman}.'),
         'Dia bilang awalnya berencana ke laut (行く つもり だった), jadi bukan belum pernah.',
         'Benar. 海 は 人 が 多い し 、 暑い から = laut ramai dan panas. Bentuk 〜し 〜し / から menyebut alasan.',
         'Tidak ada pernyataan “suka gunung”; alasannya adalah perbandingan dengan laut.'],
    tip='〜こと に した = memutuskan 〜. Cari kata tanya どうして / なぜ, jawabannya hampir selalu berada tepat sesudahnya dengan から.')
add(key='p3', kind='pointo', topic='pengumuman di stasiun',
    lines=[('f', 'ただいま 、 前 の 駅 で 人 が 病気 に なった ため 、 電車 が 止まって います 。 あと 十分 ぐらい で 動く 予定 です 。 お急ぎ の お客さま は 、 バス を ご利用 ください 。', 'Saat ini karena ada orang yang sakit di {駅:stasiun} sebelumnya, {電車:kereta} berhenti. Sekitar {十分:sepuluh menit} lagi dijadwalkan bergerak. Bagi penumpang yang tergesa-gesa, silakan gunakan {バス:bus}.')],
    spoken_q='電車 は いつ 動きます か 。', qdsl='電車 は いつ 動きます か 。', qid='Kapan kereta akan bergerak?',
    opts=['すぐ 動く', 'あと 三十分 ぐらい', 'あと 十分 ぐらい', '今日 は もう 動かない'], ans=2,
    why=['Kereta masih berhenti (止まって います); bukan sekarang juga. ' + ex('電車 が 止まって います 。', '{電車:Kereta} sedang berhenti.'),
         'Angka yang disebut 十分 (sepuluh menit), bukan 三十分 (tiga puluh menit). Dengarkan じゅっぷん dan さんじゅっぷん dengan teliti.',
         'Benar. あと 十分 ぐらい で 動く 予定 = sekitar sepuluh menit lagi.',
         'Tidak dikatakan kereta berhenti sepanjang hari; hanya sementara.'],
    tip='Pengumuman: 〜ため (karena), 予定 (jadwal), ご利用 ください (silakan gunakan). Hati-hati angka menit: 十分 (じゅっぷん) vs 三十分 (さんじゅっぷん).')
add(key='p4', kind='pointo', topic='memesan restoran',
    lines=[('f', '今晩 、 四人 で 予約 したい の です が 。 七時 ごろ は あいて いますか 。', 'Malam ini ingin memesan untuk {四人:empat orang}. Apakah sekitar jam {七時:tujuh} kosong?'),
           ('m', 'すみません 、 七時 は いっぱい です 。 八時 なら 大丈夫 です 。', 'Maaf, jam {七時:tujuh} penuh. Kalau jam {八時:delapan} {大丈夫:bisa}.'),
           ('f', 'じゃあ 、 八時 に お願い します 。 それから 、 一人 は 魚 が 食べられない ので 、 肉 の 料理 も ありますか 。', 'Kalau begitu jam {八時:delapan}, tolong ya. Lalu, {一人:satu orang} tidak bisa makan {魚:ikan}, apakah ada hidangan {肉:daging} juga?'),
           ('m', 'はい 、 ございます 。 では 、 八時 に 四名様 で お待ち して います 。', 'Ya, ada. Kalau begitu, kami tunggu jam {八時:delapan} untuk empat orang.')],
    spoken_q='女の人 は 何時 に 何人 で 行きますか 。', qdsl='女の人 は 何時 に 何人 で 行きますか 。', qid='Perempuan itu pergi jam berapa dan berapa orang?',
    opts=['七時 に 四人', '七時 に 三人', '八時 に 三人', '八時 に 四人'], ans=3,
    why=['Jam tujuh sudah penuh (いっぱい). ' + ex('今日 は いっぱい です 。', '{今日:Hari ini} penuh.'),
         'Jam tujuh ditolak, dan jumlahnya empat.',
         'Jam delapan benar, tetapi “satu orang tidak bisa makan ikan” bukan berarti jumlahnya berkurang; tetap empat orang.',
         'Benar. 八時 に お願い します + 四人 で 予約 = jam delapan, empat orang.'],
    tip='Jawaban akhir sering berbeda dari tawaran pertama. Ikuti perubahan: 七時 (ditolak) → 八時 (disetujui). Informasi tambahan (alergi) tidak mengubah jumlah.')
add(key='p5', kind='pointo', topic='hobi memasak',
    lines=[('m', '田中 さん は 休み の 日 、 何 を して いる の ？', 'Tanaka-san, di hari libur biasanya melakukan apa?'),
           ('f', '料理 を 作って 友だち に 食べて もらう の が 好き なの 。 でも 最近 は いそがしくて 、 あまり できない けど ね 。', 'Aku suka {料理:memasak} lalu membuat {友だち:teman} memakannya. Tapi belakangan sibuk, jadi tidak banyak bisa.'),
           ('m', 'いい ね 。 ぼく に も 作って よ 。 今度 の 土曜日 は どう ？', 'Bagus ya. Buatkan aku juga. Bagaimana {土曜日:Sabtu} ini?'),
           ('f', '土曜日 は 仕事 なの 。 日曜日 に しましょう 。', '{土曜日:Sabtu} aku {仕事:kerja}. Bagaimana kalau {日曜日:Minggu}.')],
    spoken_q='二人 は いつ 料理 を 食べますか 。', qdsl='二人 は いつ 料理 を 食べますか 。', qid='Kapan mereka akan makan masakannya?',
    opts=['今日', '土曜日', '日曜日', '来週 の 金曜日'], ans=2,
    why=['Tidak ada pembicaraan tentang hari ini.',
         '土曜日 diusulkan pria itu, tetapi wanita itu bekerja pada hari Sabtu (仕事 なの), jadi ditolak. ' + ex('土曜日 は 仕事 です 。', 'Hari {土曜日:Sabtu} {仕事:kerja}.'),
         'Benar. 日曜日 に しましょう = “mari kita lakukan hari Minggu”.',
         'Jumat minggu depan tidak disebut.'],
    tip='〜に しましょう = “ayo kita putuskan 〜”. Usulan yang ditolak (土曜日) jangan dipilih; pilih waktu yang akhirnya disepakati.')

# ---------------- 発話表現
add(key='h1', kind='hatsuwa', topic='berkunjung ke rumah teman',
    sit='友だち の 家 に 入ります 。 何 と 言いますか 。', sit_id='Kamu masuk ke rumah temanmu. Apa yang kamu katakan?',
    opts=['おじゃまします', 'しつれい しました', 'ただいま', 'いらっしゃいませ'], ans=0,
    why=['Benar. おじゃまします (secara harfiah “aku mengganggu”) dipakai ketika masuk ke rumah orang lain. ' + ex('おじゃまします 。', 'Permisi (masuk ke rumah orang).'),
         'しつれい しました dipakai setelah berbuat tidak sopan atau ketika keluar dari ruangan, bukan saat masuk rumah teman.',
         'ただいま dipakai ketika pulang ke rumah sendiri.',
         'いらっしゃいませ diucapkan tuan rumah/penjaga toko kepada tamu, bukan oleh tamu.'],
    tip='Rumah sendiri: ただいま / おかえり. Rumah orang lain: おじゃまします (masuk), おじゃましました (pulang).')
add(key='h2', kind='hatsuwa', topic='meminjam payung',
    sit='雨 が ふって います 。 友だち の 傘 を 借りたい です 。 何 と 言いますか 。', sit_id='Hujan turun. Kamu ingin meminjam payung temanmu. Apa yang kamu katakan?',
    opts=['この 傘 を 貸しましょう か', 'この 傘 を 借りなければ なりません', 'この 傘 を 借りて も いい です か', 'この 傘 を 借りた ほう が いい です よ'], ans=2,
    why=['貸しましょうか = “mau kupinjamkan?” — kalimat untuk menawarkan, bukan untuk meminta. ' + ex('傘 を 貸しましょう か 。', 'Mau kupinjamkan {傘:payung}?'),
         '借りなければ なりません = “harus meminjam”; terdengar seperti kewajiban, bukan permintaan izin.',
         'Benar. 〜ても いい です か = “bolehkah 〜?”, pola untuk meminta izin.',
         '〜た ほう が いい です = “sebaiknya 〜”, yaitu memberi saran kepada orang lain.'],
    tip='Minta izin: 〜ても いい です か. Menawarkan bantuan: 〜ましょう か. Memberi saran: 〜た ほう が いい です.')
add(key='h3', kind='hatsuwa', topic='membantu senior di kantor',
    sit='会社 の 先輩 が 重い 荷物 を 持って います 。 手伝いたい です 。 何 と 言いますか 。', sit_id='Senior di kantor membawa barang berat. Kamu ingin membantu. Apa yang kamu katakan?',
    opts=['持って ください', '持って いただきます', '持ちません か', 'お持ち しましょう か'], ans=3,
    why=['持って ください = “tolong bawakan”, menyuruh; tidak sopan kepada senior yang sedang membawa barang.',
         'いただきます dipakai sebelum makan atau saat menerima; 持って いただきます berarti “aku akan dibawakan (oleh orang)”, artinya terbalik.',
         '持ちません か = “tidak membawa?”, bukan tawaran bantuan.',
         'Benar. お〜しましょうか adalah bentuk merendah untuk menawarkan bantuan kepada atasan/senior: “Boleh saya bawakan?”'],
    tip='Keigo dasar: お + kata kerja bentuk masu + します (お持ちします, お送りします) = merendahkan diri sendiri untuk menghormati lawan bicara.')
add(key='h4', kind='hatsuwa', topic='membatalkan janji pesta',
    sit='友だち の たんじょうび の パーティー に 行けなく なりました 。 友だち に 電話 で 何 と 言いますか 。', sit_id='Kamu tidak bisa datang ke pesta ulang tahun temanmu. Apa yang kamu katakan lewat telepon?',
    opts=['急 に 行けなくて 、 よかった ね', 'ごめん 、 急 に 用事 が できて 、 行けなく なった', '行く ように して いる よ', '用事 が できた から 、 必ず 行く よ'], ans=1,
    why=['よかった ね = “syukurlah ya”, tidak cocok untuk membatalkan; terdengar tidak peduli. ' + ex('行けなくて ざんねん です 。', 'Sayang sekali tidak bisa {行けなくて:pergi}.'),
         'Benar. Minta maaf (ごめん), alasan (用事 が できて), lalu hasil (行けなく なった).',
         '〜ように して いる = berusaha membiasakan 〜; maknanya tidak sesuai dengan pembatalan.',
         'Dia sudah tidak bisa datang; “pasti datang” bertentangan dengan situasi.'],
    tip='Permintaan maaf + alasan + keputusan. 〜く なる = berubah menjadi 〜: 行けなく なった = “jadi tidak bisa pergi”.')

# ---------------- 即時応答
add(key='s1', kind='sokuji', topic='meminta tolong', spk='f',
    utt='すみません 、 ちょっと 窓 を 閉めて もらえませんか 。', utt_id='Maaf, bisakah tolong tutup jendelanya sebentar?',
    opts=['はい 、 すぐ 閉めます', 'いいえ 、 閉めて いました', 'はい 、 閉めて くれました'], ans=0,
    why=['Benar. Menerima permintaan dengan はい, すぐ 閉めます (akan segera kututup).',
         '閉めて いました = “(dulu) sudah menutup”, tidak menjawab permintaan. ' + ex('窓 を 閉めて います 。', 'Sedang menutup {窓:jendela}.'),
         '閉めて くれました = “(dia) menutupkan untukku” — subjeknya orang lain, tidak cocok sebagai jawaban orang yang dimintai tolong.'],
    tip='〜て もらえませんか = “bisakah (kamu) 〜 untukku?”. Jawaban cocok: はい、〜ます / すみません、〜 ません.')
add(key='s2', kind='sokuji', topic='menanyakan keberadaan', spk='m',
    utt='田中 さん は もう 帰りました か 。', utt_id='Apakah Tanaka-san sudah pulang?',
    opts=['はい 、 まだ 帰りません', 'いいえ 、 まだ 会社 に いますよ', 'はい 、 帰る つもり です'], ans=1,
    why=['はい berarti sudah pulang, tetapi lanjutannya まだ 帰りません (belum pulang) bertentangan.',
         'Benar. もう 〜 ました か → いいえ、まだ 〜 (belum). まだ 会社 に いますよ = “masih di kantor”.',
         '帰る つもり = berencana pulang; tidak menjawab apakah dia sudah pulang. ' + ex('来週 帰る つもり です 。', 'Berencana pulang {来週:minggu depan}.')],
    tip='もう 〜 ました か (sudah 〜?) dijawab はい、もう 〜 ました / いいえ、まだ です.')
add(key='s3', kind='sokuji', topic='ucapan saat sakit', spk='f',
    utt='かぜ で 休んで いた と 聞きました 。 お大事に 。', utt_id='Kudengar kamu istirahat karena flu. Semoga cepat sembuh.',
    opts=['ありがとう ございます 。 もう 元気 です', 'いただきます', 'おかげさま で 、 食べました'], ans=0,
    why=['Benar. Terima kasih, lalu melaporkan kondisi (もう 元気 です = sudah sehat).',
         'いただきます dipakai sebelum makan; tidak cocok sebagai respons untuk お大事に. ' + ex('いただきます 。', 'Selamat makan.'),
         'おかげさまで berarti “berkat (Anda)” untuk melaporkan keadaan baik; tetapi lanjutannya 食べました (sudah makan) tidak nyambung.'],
    tip='お大事に = “jaga kesehatan / semoga cepat sembuh”. Jawaban biasa: ありがとう ございます.')
add(key='s4', kind='sokuji', topic='menanyakan tempat meletakkan barang', spk='m',
    utt='この 荷物 、 どこ に 置いたら いい です か 。', utt_id='Barang ini sebaiknya diletakkan di mana?',
    opts=['ええ 、 置いて いました', 'そこ の 机 の 上 に お願い します', 'はい 、 いい です よ'], ans=1,
    why=['置いて いました = “(tadi) sudah meletakkan”; pertanyaan menanyakan tempat (どこ).',
         'Benar. Menjawab どこ dengan tempat: そこ の 机 の 上 (di atas meja itu).',
         'はい、いい ですよ dipakai untuk menjawab pertanyaan izin (〜ても いい です か), bukan pertanyaan tempat. ' + ex('ここ に 置いて も いい です か 。', 'Boleh kutaruh di {ここ:sini}?')],
    tip='Perhatikan kata tanya: どこ → jawab tempat; いつ → waktu; だれ → orang.')
add(key='s5', kind='sokuji', topic='mengajak menonton film', spk='f',
    utt='今度 の 日曜日 、 いっしょ に 映画 を 見に 行かない ？', utt_id='Hari Minggu ini, mau nonton film bersama?',
    opts=['うん 、 行こう 。 何時 に する ？', 'うん 、 見ました', 'いいえ 、 行った こと が あります か'], ans=0,
    why=['Benar. Menerima ajakan dengan うん、行こう lalu bertanya jam (何時 に する ？).',
         '見ました = “sudah menonton”; tidak menerima atau menolak ajakan. ' + ex('映画 を 見ました 。', 'Sudah menonton {映画:film}.'),
         'いいえ diikuti pertanyaan balik 行った こと が あります か terdengar aneh: penolakan tanpa alasan dan mengganti topik.'],
    tip='Ajakan 〜ない ？ / 〜ませんか dijawab: うん、〜よう / はい、〜ましょう (terima), ごめん、〜 (tolak dengan alasan).')

GROUPS = [('kadai', '問題1 課題理解: apa yang dilakukan (5 soal)', 'Dengarkan percakapan, lalu pilih jawaban. Putar audio dan jawab; transkrip muncul setelah memilih.'),
          ('pointo', '問題2 ポイント理解: alasan dan informasi penting (5 soal)', 'Dengarkan pertanyaan dan percakapan, lalu pilih jawaban yang paling tepat.'),
          ('hatsuwa', '問題3 発話表現: apa yang diucapkan (4 soal)', 'Dengarkan situasi, lalu pilih ucapan yang paling tepat. Pilihan juga dibacakan (1, 2, 3, 4).'),
          ('sokuji', '問題4 即時応答: jawaban singkat (5 soal)', 'Dengarkan kalimat, lalu pilih jawaban yang tepat dari tiga pilihan (dibacakan 1, 2, 3).')]
AUD = 'audio/t2-ja-%s.mp3'


def trhtml(it):
    """transkrip + terjemahan (HTML, ditampilkan setelah menjawab)."""
    h = ''
    if it['kind'] in ('kadai', 'pointo'):
        h += '<span style="display:block"><b lang="id">Pertanyaan (dibacakan):</b> ' + S(it['spoken_q']).glyph() + '</span>'
        for sp, dsl, idn in it['lines']:
            s = S(dsl)
            who = {'f': 'Perempuan', 'm': 'Laki-laki', 'n': ''}[sp]
            h += '<span style="display:block;margin-top:.5em" lang="id"><b>%s</b></span><span style="display:block" lang="ja">%s</span><span class="tr" style="display:block" lang="id">%s</span>' % (who, s.glyph(), trs(s, idn))
    elif it['kind'] == 'hatsuwa':
        s = S(it['sit'])
        h += '<span style="display:block;margin-top:.3em" lang="ja">%s</span><span class="tr" style="display:block" lang="id">%s</span>' % (s.glyph(), it['sit_id'])
    else:
        s = S(it['utt'])
        who = {'f': 'Perempuan', 'm': 'Laki-laki'}[it['spk']]
        h += '<span style="display:block;margin-top:.3em" lang="id"><b>%s</b></span><span style="display:block" lang="ja">%s</span><span class="tr" style="display:block" lang="id">%s</span>' % (who, s.glyph(), it['utt_id'])
    return h


def qhtml(it):
    """isi soal yang tampil di layar: pemutar audio + pertanyaan."""
    au = AUD % it['key']
    h = '<span style="display:block"><audio controls preload="metadata" src="%s"></audio> <a href="%s" download>Unduh mp3</a></span>' % (au, au)
    if it['kind'] in ('kadai', 'pointo'):
        s = S(it['qdsl'])
        h += '<span style="display:block" lang="ja">%s</span><span class="tr" style="display:block" lang="id">%s</span>' % (s.glyph(), it['qid'])
    elif it['kind'] == 'hatsuwa':
        h += '<span style="display:block" lang="id">Dengarkan situasinya (teks disembunyikan), lalu pilih ucapan yang tepat.</span>'
    else:
        h += '<span style="display:block" lang="id">Dengarkan kalimatnya (teks disembunyikan), lalu pilih jawaban yang tepat.</span>'
    return h


def blocks():
    out = []
    for kind, title, instr in GROUPS:
        qs = []
        for it in [x for x in LQ if x['kind'] == kind]:
            q = mq(qhtml(it), G(*it['opts']), it['ans'], it['why'], it['tip'], shuffle=False)
            q['tr'] = trhtml(it)
            qs.append(q)
        out.append(dict(t='mcq', title=title, instr=instr, qs=qs))
    return out
