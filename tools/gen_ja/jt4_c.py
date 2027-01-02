"""Try-out 2 (JLPT N4), bagian 読解: 問題4 teks pendek (4), 問題5 teks menengah (2 teks x 3 soal), 問題6 pencarian informasi (2) = 12 soal. Teks dan soal orisinal."""
from jt4_lib import *


def text_html(title, note, lines, trans=None):
    h = '<h3 lang="id">%s</h3><p class="instr" lang="id">%s</p>' % (title, note)
    for dsl, tr in lines:
        s = S(dsl)
        h += '<div class="exl"><div class="zhq" lang="ja">%s</div><div class="gloss tr" lang="id">%s</div></div>' % (s.glyph(), trs(s, tr))
    return dict(t='html', html=h)


def short():
    blocks, qs = [], []
    # --- 問題4-1 pengumuman perpustakaan
    blocks.append(text_html('問題4-1 Pengumuman (短文)', 'Baca teks, lalu jawab soal di bawahnya.', [
        ('図書館 の おしらせ', 'Pengumuman {図書館:perpustakaan}'),
        ('来週 の 月曜日 は 図書館 が 休み です 。', '{月曜日:Hari Senin} {来週:minggu depan} {図書館:perpustakaan} {休み:tutup}.'),
        ('本 を 返す 人 は 、 入口 の 箱 に 入れて ください 。', 'Orang yang {返す:mengembalikan} {本:buku}, tolong masukkan ke {箱:kotak} di {入口:pintu masuk}.'),
        ('カード を 作る 人 は 、 火曜日 に 来て ください 。', 'Yang ingin membuat {カード:kartu}, datanglah pada hari {火曜日:Selasa}.')]))
    qs.append(mq('Senin depan, orang yang ingin mengembalikan buku harus bagaimana?', G('入口 の 箱 に 入れる', '火曜日 まで 持って いる', '図書館 の 人 に 渡す', 'カード を 作る'), 0,
        ['Benar. 入口 の 箱 に 入れて ください = masukkan ke kotak di pintu masuk; perpustakaan tutup pada Senin, jadi tidak ada petugas. ' + ex('入口 の 箱 に 入れます 。', 'Memasukkan ke {箱:kotak} di {入口:pintu masuk}.'),
         '火曜日 hanya disebut untuk membuat kartu, bukan batas pengembalian buku.', 'Petugas tidak melayani saat 休み (tutup); teks meminta memakai kotak.', 'カード を 作る adalah urusan lain (Selasa).'],
        'Cari kalimat yang memuat 本 を 返す: perintahnya ada pada 〜て ください sesudahnya.'))
    # --- 問題4-2 email
    blocks.append(text_html('問題4-2 Email singkat', 'Baca email ini.', [
        ('田中 さん へ', 'Kepada {田中:Tanaka}'),
        ('あした の 会議 は 二時 から の 予定 でしたが 、 三時 から に なりました 。', '{会議:Rapat} {あした:besok} yang semula jam {二時:dua}, jadi mulai jam {三時:tiga}.'),
        ('場所 は 同じ 会議 室 です 。', '{場所:Tempatnya} {同じ:sama} di {会議:ruang} rapat.'),
        ('よろしく おねがいします 。', 'Mohon kerja samanya.'), ('山田 より', 'Dari {山田:Yamada}')]))
    qs.append(mq('Bagaimana rapat besok?', G('三時 に 始まる', '場所 が かわる', '二時 に 始まる', '中止 に なる'), 0,
        ['Benar. 三時 から に なりました = jadi mulai jam tiga. ' + ex('三時 から に なりました 。', 'Jadi mulai dari {三時:jam tiga}.'),
         '場所 は 同じ = tempat sama, tidak berubah.', '二時 は jadwal lama (予定 でした), yang diubah.', 'Tidak ada kata 中止 (dibatalkan).'],
        '〜でしたが + 〜に なりました: jadwal lama lalu perubahan.'))
    # --- 問題4-3 diary
    blocks.append(text_html('問題4-3 Catatan harian', 'Baca catatan ini.', [
        ('きのう 、 友だち と 山 に のぼりました 。', '{きのう:Kemarin} aku mendaki {山:gunung} bersama {友だち:temanku}.'),
        ('天気 は よかった の です が 、 夕方 から 雨 が ふりはじめた ので 、 急いで 帰りました 。', '{天気:Cuacanya} bagus, tetapi mulai {夕方:sore} {雨:hujan} turun, jadi aku pulang {急いで:terburu-buru}.'),
        ('つかれました が 、 楽しい 一日 でした 。', 'Capek, tetapi {楽しい:menyenangkan} sehari ini.')]))
    qs.append(mq('Mengapa penulis pulang terburu-buru?', ['Karena hujan mulai turun sore hari', 'Karena temannya sakit', 'Karena tokonya akan tutup', 'Karena ia sangat lelah'], 0,
        ['Benar. 雨 が ふりはじめた ので 、 急いで 帰りました = karena hujan mulai turun, ia pulang cepat. ' + ex('雨 が ふりはじめた ので 、 急いで 帰りました 。', 'Karena {雨:hujan} mulai turun, {急いで:terburu-buru} pulang.'),
         'Tidak ada kalimat tentang teman yang sakit.', 'Tidak ada toko dalam catatan.', '疲れた (lelah) memang ditulis, tetapi alasannya bukan capek; kata ので mengikuti hujan.'],
        'Cari ので: kalimat sebelum ので adalah alasan.'))
    # --- 問題4-4 pemberitahuan toko
    blocks.append(text_html('問題4-4 Pemberitahuan di toko', 'Baca pemberitahuan ini.', [
        ('お客さま へ', 'Kepada para pelanggan'),
        ('今日 は 工事 の ため 、 午後 二時 まで 店 を 休みます 。', 'Karena {工事:pekerjaan konstruksi}, {今日:hari ini} {店:toko} {休みます:tutup} sampai jam {二時:dua} {午後:siang}.'),
        ('二時 から は いつも の よう に あけます 。', 'Mulai jam dua buka seperti biasa.'),
        ('ごめいわく を おかけします が 、 よろしく おねがいします 。', 'Mohon maaf atas ketidaknyamanan ini.')]))
    qs.append(mq('Mulai jam berapa pelanggan bisa berbelanja hari ini?', G('午後 二時 から', '朝 から', '明日 から', '午後 四時 から'), 0,
        ['Benar. 二時 まで 休みます + 二時 から あけます = buka mulai jam dua siang. ' + ex('午後 二時 から あけます 。', 'Buka mulai {午後:siang} jam {二時:dua}.'),
         '朝 から: toko justru tutup sampai jam dua.', '明日: pemberitahuan bilang hari ini sudah buka lagi pukul dua.', '四時: tidak disebut.'],
        'まで (sampai) dan から (mulai): akhir tutup = awal buka.'))
    return blocks, qs


def medium():
    blocks, qs = [], []
    T1 = [
        ('私 は 大学 の 近く の コンビニ で アルバイト を して います 。', 'Aku bekerja paruh waktu di {コンビニ:minimarket} dekat {大学:kampus}.'),
        ('一週間 に 三回 、 夕方 から 夜 の 十時 まで はたらきます 。', 'Seminggu tiga kali, dari {夕方:sore} sampai jam {十時:sepuluh} {夜:malam}.'),
        ('はじめ は 、 レジ の 使い方 が わからなくて 、 お客さん を 待たせて しまいました 。', 'Awalnya aku tidak paham cara pakai {レジ:kasir}, jadi membuat pelanggan menunggu.'),
        ('でも 、 店長 が やさしく 教えて くれた ので 、 今 は 一人 で できます 。', 'Tetapi karena {店長:manajer} mengajar dengan baik, sekarang aku bisa sendiri.'),
        ('この 店 に 来る 人 は いろいろ です 。', 'Orang yang datang ke toko ini beragam.'),
        ('朝 は 会社 へ 行く 人 、 夜 は 学生 が 多い です 。', '{朝:Pagi} orang yang berangkat kerja, {夜:malam} banyak {学生:mahasiswa}.'),
        ('先週 、 ある おばあさん が 「いつも ありがとう 」 と 言って くれました 。', '{先週:Minggu lalu} seorang nenek berkata “Terima kasih selalu” padaku.'),
        ('私 は とても うれしく なりました 。', 'Aku jadi sangat senang.'),
        ('来年 は しゅうしょく の ため に アルバイト を やめる 予定 です が 、 この けいけん は 忘れません 。', '{来年:Tahun depan} aku berencana berhenti kerja paruh waktu untuk mencari pekerjaan, tetapi tidak akan lupa pengalaman ini.')]
    blocks.append(text_html('問題5-1 Teks menengah: Pekerjaan paruh waktu', 'Baca teks, lalu jawab tiga soal.', T1))
    qs.append(mq('Berapa kali penulis bekerja dalam seminggu?', ['Tiga kali', 'Dua kali', 'Lima kali', 'Setiap hari'], 0,
        ['Benar. 一週間 に 三回 = tiga kali seminggu. ' + ex('一週間 に 三回 はたらきます 。', '{一週間:Seminggu} {三回:tiga kali} bekerja.'),
         'Dua kali tidak disebut.', 'Lima kali tidak disebut.', 'Setiap hari (毎日) tidak muncul.'],
        '一週間 に 〜回 = berapa kali dalam seminggu.'))
    qs.append(mq('Apa yang menyulitkan penulis pada awal bekerja?', ['Ia tidak tahu cara memakai kasir', 'Ia selalu terlambat', 'Pelanggan sangat marah', 'Jam kerja terlalu panjang'], 0,
        ['Benar. レジ の 使い方 が わからなくて = tidak tahu cara memakai kasir. ' + ex('レジ の 使い方 が わかりません 。', 'Tidak tahu cara memakai {レジ:kasir}.'),
         'Tidak disebut terlambat.', 'Teks berkata pelanggan menunggu, tidak berkata marah.', 'Jam kerja disebut tetapi bukan kesulitan.'],
        'はじめ は … = “pada awalnya”; di situ masalah awal disebut.'))
    qs.append(mq('Mengapa penulis “sangat senang” (うれしく なりました)?', ['Karena seorang nenek mengucapkan terima kasih', 'Karena gajinya naik', 'Karena manajer memujinya', 'Karena tokonya ramai'], 0,
        ['Benar (tersirat). Sesudah nenek berkata ありがとう , ia berkata とても うれしく なりました. Alasan tidak ditulis dengan から, jadi kamu menghubungkan dua kalimat. ' + ex('ありがとう と 言って くれました 。', 'Dia mengucapkan {ありがとう:terima kasih}.'),
         'Gaji tidak disebut.', '店長 hanya mengajar, tidak memuji.', 'Keramaian toko tidak dihubungkan dengan rasa senang.'],
        'Soal tersirat: perasaan sering muncul tepat setelah kejadian.'))
    T2 = [
        ('先月 から 、 母 に 料理 を ならって います 。', 'Sejak {先月:bulan lalu} aku belajar {料理:memasak} dari {母:ibu}.'),
        ('今まで は 、 ごはん は 母 が 作る もの だ と 思って いました 。', 'Selama ini kupikir makan itu dibuat ibu.'),
        ('でも 、 一人 で 住む よう に なったら 、 自分 で 作らなければ なりません 。', 'Tetapi kalau tinggal sendirian, aku harus memasak sendiri.'),
        ('だから 、 毎週 土曜日 に 母 と いっしょ に 台所 に 立ちます 。', 'Karena itu tiap {土曜日:Sabtu} aku berdiri di {台所:dapur} bersama {母:ibu}.'),
        ('先週 は カレー を 作りました 。', '{先週:Minggu lalu} aku membuat {カレー:kari}.'),
        ('野菜 を 切る の は 思った より 難しくて 、 指 を 少し 切って しまいました 。', 'Memotong {野菜:sayur} lebih sulit dari dugaanku, jadi jariku sedikit teriris.'),
        ('母 は 「ゆっくり で いい よ 」 と 言いました 。', 'Ibu berkata “Pelan-pelan saja”.'),
        ('今 は まだ 下手 です が 、 いつか 友だち に おいしい 料理 を 食べて もらいたい です 。', 'Sekarang masih {下手:kurang pandai}, tetapi suatu hari aku ingin teman makan masakanku yang enak.')]
    blocks.append(text_html('問題5-2 Teks menengah: Belajar memasak', 'Baca teks, lalu jawab tiga soal.', T2))
    qs.append(mq('Mengapa penulis belajar memasak?', ['Karena ia akan tinggal sendirian', 'Karena ibunya sakit', 'Karena ingin membuka restoran', 'Karena temannya memintanya'], 0,
        ['Benar (tersirat). 一人 で 住む よう に なったら 、 自分 で 作らなければ なりません = kalau tinggal sendiri harus masak sendiri, lalu だから 〜 いっしょ に 台所 に 立ちます. ' + ex('一人 で 住む よう に なります 。', 'Akan tinggal {一人:sendirian}.'),
         'Ibu tidak disebut sakit.', 'Restoran tidak disebut.', 'Teman hanya disebut di akhir sebagai orang yang ingin ia masakkan.'],
        'だから (karena itu) menunjukkan kalimat sebelumnya adalah alasan.'))
    qs.append(mq('Apa yang dimasak penulis minggu lalu?', ['Kari', 'Sup', 'Mi', 'Nasi goreng'], 0,
        ['Benar. 先週 は カレー を 作りました. ' + ex('カレー を 作りました 。', 'Membuat {カレー:kari}.'), 'Sup tidak disebut.', 'Mi tidak disebut.', 'Nasi goreng tidak disebut.'],
        '先週 = minggu lalu; cari benda sesudah を.'))
    qs.append(mq('Bagaimana perasaan penulis tentang masa depannya?', ['Ingin teman makan masakannya yang enak', 'Ingin berhenti memasak', 'Takut melukai jarinya lagi', 'Ingin ibunya memasak setiap hari'], 0,
        ['Benar. いつか 友だち に おいしい 料理 を 食べて もらいたい = suatu hari ingin teman makan masakannya. ' + ex('友だち に 食べて もらいたい です 。', 'Ingin {友だち:teman} memakannya.'),
         'Ia justru terus belajar.', 'Jari teriris hanya contoh kesulitan, bukan ketakutan.', 'Ia mau mandiri, bukan bergantung ibu.'],
        'Cari ungkapan keinginan 〜たい di akhir teks.'))
    return blocks, qs


def info():
    lines = [('ひとり ぐらし の ための 料理 教室 の ごあんない', 'Informasi kelas {料理:memasak} untuk yang tinggal sendiri'),
             ('毎週 土曜日 に あります 。 十二月 は 休み です 。', 'Tiap {土曜日:Sabtu}. {十二月:Desember} libur.'),
             ('時間 は 午前 十時 から 午後 一時 まで です 。', 'Waktu: dari {午前:pagi} jam {十時:sepuluh} sampai {午後:siang} jam {一時:satu}.'),
             ('料金 は 一回 二千円 です 。 学生 は 千五百円 です 。', 'Biaya sekali {二千円:2.000 yen}. {学生:Pelajar} {千五百円:1.500 yen}.'),
             ('二人 で 来る と 、 一人 千円 に なります 。', 'Kalau datang {二人:berdua}, jadi {千円:1.000 yen} per orang.'),
             ('持って くる もの は エプロン と ふきん です 。', 'Yang dibawa: {エプロン:celemek} dan lap.'),
             ('申しこみ は 前 の 日 の 午後 五時 まで に 、 電話 で おねがいします 。', '{申しこみ:Pendaftaran} lewat {電話:telepon} paling lambat jam {五時:lima} sore hari sebelumnya.')]
    blk = text_html('問題6 Informasi: kelas memasak', 'Baca brosur, lalu jawab dua soal.', lines)
    qs = []
    qs.append(mq('Yuka (pelajar) dan temannya (pelajar) ikut berdua pada hari yang sama. Berapa total yang dibayar berdua (paling murah)?', G('二千円', '三千円', '千五百円', '四千円'), 0,
        ['Benar. 二人 で 来る と 一人 千円 = dua orang x 1.000 yen = 2.000 yen; lebih murah daripada harga pelajar (1.500 x 2 = 3.000). ' + ex('二人 で 来る と 一人 千円 です 。', 'Kalau datang {二人:berdua}, {一人:seorang} {千円:1.000 yen}.'),
         '3.000 yen adalah dua harga pelajar, bukan harga terendah.', '1.500 yen adalah harga satu pelajar.', '4.000 yen adalah dua harga biasa.'],
        'Hitung semua aturan harga, lalu pilih yang paling murah.'))
    qs.append(mq('Kalau ingin ikut kelas hari Sabtu, paling lambat kapan harus menelepon?', ['Jumat jam 5 sore', 'Sabtu jam 10 pagi', 'Kamis jam 5 sore', 'Jumat jam 5 pagi'], 0,
        ['Benar. 前 の 日 の 午後 五時 まで = paling lambat jam 5 sore hari sebelumnya; hari sebelum Sabtu = Jumat. ' + ex('午後 五時 まで に 電話 して ください 。', 'Tolong telepon paling lambat jam {五時:lima} {午後:sore}.'),
         'Sabtu pagi adalah awal kelas, bukan batas pendaftaran.', 'Kamis dua hari sebelum.', 'Jam lima pagi bukan jam 5 sore (午後).'],
        '前 の 日 = hari sebelumnya.'))
    return [blk], qs


def blocks():
    b1, q1 = short(); b2, q2 = medium(); b3, q3 = info()
    out = []
    # susunan: tiap teks diikuti soalnya (tab 読解 menampilkan blok berurutan)
    tq = [1, 1, 1, 1]
    i = 0
    for k, b in enumerate(b1):
        out.append(b); out.append(dict(t='mcq', title='問題4-%d' % (k + 1), instr='Jawab berdasarkan teks di atas.', qs=[q1[k]]))
    for k, b in enumerate(b2):
        out.append(b); out.append(dict(t='mcq', title='問題5-%d' % (k + 1), instr='Jawab berdasarkan teks di atas.', qs=q2[k * 3:(k + 1) * 3]))
    out.append(b3[0]); out.append(dict(t='mcq', title='問題6 (2 soal)', instr='Jawab berdasarkan brosur di atas.', qs=q3))
    return out
