"""Try-out JLPT N3, bagian 読解 (14 soal): e-mail pendek, pengumuman, esai pribadi, kolom menengah, info (jadwal kursus), kolom panjang."""
from jt3_lib import *
from jt3_goi import TR


def passage(title, lines, intro=''):
    h = '<h3 lang="id">%s</h3>' % title
    if intro: h += '<p class="instr" lang="id">%s</p>' % intro
    for jp, tr in lines:
        s = S(jp)
        h += '<div class="exl"><div class="zhq" lang="ja">%s</div><div class="gloss tr" lang="id">%s</div></div>' % (s.glyph(), trs(s, tr))
    return h


def dokkai():
    blocks = []
    # ---------- P1 e-mail
    p1 = passage('Bacaan 1: e-mail kantor (soal 1-2)', [
        ('営業部のみなさまへ。', 'Kepada seluruh bagian penjualan.'),
        ('来週の火曜日の定例会議は、第一会議室の工事のため、第三会議室で行います。', 'Rapat rutin Selasa pekan depan diadakan di ruang rapat ketiga karena ruang rapat pertama sedang dibangun.'),
        ('時間は変わらず、午前十時からです。', 'Waktunya tidak berubah, mulai jam sepuluh pagi.'),
        ('資料は前日までに、メールで送ってください。', 'Mohon kirim dokumen lewat e-mail sampai hari sebelumnya.'),
        ('なお、会議のあとに新しい商品の説明がありますので、昼ごはんは各自で用意してください。', 'Selain itu, setelah rapat ada penjelasan produk baru, jadi siapkan makan siang masing-masing.'),
        ('総務課の山田より。', 'Dari Yamada, bagian Umum.')])
    q = []
    q.append(mq('Rapat pekan depan diadakan di mana?', G('第三会議室', '第一会議室', '営業部の部屋', '会議のあとで決める'), 0,
        ['Benar (tersurat). 第三会議室で行います: ruang rapat ketiga. ' + ex('会議は第三会議室で行います。', 'Rapat diadakan di ruang rapat ketiga.'),
         '第一会議室 sedang dibangun (工事), jadi tidak dipakai. ' + ex('第一会議室は工事中です。', 'Ruang rapat pertama sedang dibangun.'),
         'Teks tidak menyebut ruangan bagian penjualan sebagai tempat rapat.',
         'Tempatnya sudah diputuskan di teks, bukan nanti.'],
        'Cari kata tempat + で + 行います.'))
    q.append(mq('Apa yang harus dilakukan peserta sebelum hari rapat?', ['Mengirim dokumen lewat e-mail sampai hari sebelumnya', 'Memesan makan siang lewat kantor', 'Membawa produk baru', 'Menunggu di ruang rapat pertama'], 0,
        ['Benar (tersirat dari permintaan). 資料は前日までに、メールで送ってください = kirim dokumen lewat e-mail sampai sehari sebelum. ' + ex('資料をメールで送ります。', 'Aku mengirim dokumen lewat e-mail.'),
         'Teks menyuruh menyiapkan makan siang sendiri (各自で用意), bukan memesan lewat kantor.',
         'Yang ada setelah rapat adalah penjelasan produk baru, bukan membawa produk.',
         'Ruang rapat pertama sedang dalam pembangunan, jadi tidak dipakai.'],
        '前日までに = paling lambat sehari sebelumnya.'))
    blocks.append(dict(t='html', html=p1)); blocks.append(dict(t='mcq', title='Soal bacaan 1 (2 soal)', instr='Jawab berdasarkan teks di atas.', qs=q))

    # ---------- P2 pengumuman perpustakaan
    p2 = passage('Bacaan 2: pengumuman perpustakaan (soal 3-4)', [
        ('市立図書館は、工事のため、三月一日から三月十四日まで休みになります。', 'Perpustakaan kota tutup dari 1 sampai 14 Maret karena ada pekerjaan konstruksi.'),
        ('この間、本の貸し出しと返却はできません。', 'Selama itu peminjaman dan pengembalian buku tidak bisa dilakukan.'),
        ('ただし、返却は、入り口の横にあるポストにいつでも入れることができます。', 'Namun, pengembalian boleh dimasukkan kapan saja ke kotak pos di samping pintu masuk.'),
        ('借りている本の期限は、自動的に三月二十一日まで延びます。', 'Batas waktu buku yang sedang dipinjam otomatis diperpanjang sampai 21 Maret.'),
        ('三月十五日からは、いつもと同じように利用できます。', 'Mulai 15 Maret perpustakaan bisa dipakai seperti biasa.')])
    q = []
    q.append(mq('Apa yang bisa dilakukan selama perpustakaan tutup (1 sampai 14 Maret)?', ['Memasukkan buku yang dikembalikan ke kotak pos di samping pintu masuk', 'Meminjam buku', 'Memperpanjang di loket', 'Mengambil buku pesanan'], 0,
        ['Benar (tersurat). 返却は、入り口の横にあるポストにいつでも入れることができます. ' + ex('本をポストに入れます。', 'Aku memasukkan buku ke kotak pos.'),
         '貸し出し (peminjaman) tidak bisa dilakukan selama tutup.',
         'Teks tidak menyebut perpanjangan di loket; perpanjangan dilakukan otomatis.',
         'Teks tidak menyebut pengambilan buku pesanan; perpustakaan tutup.'],
        'ただし memberi pengecualian: cari apa yang “boleh”.'))
    q.append(mq('Tenggat pengembalian bukumu tanggal 10 Maret. Pernyataan yang benar?', ['Tenggatnya otomatis diundur sampai 21 Maret, jadi tidak perlu buru-buru', 'Harus dikembalikan ke loket dalam gedung sebelum tanggal 10', 'Tenggatnya menjadi 15 Maret', 'Hanya boleh dikembalikan setelah 15 Maret'], 0,
        ['Benar (tersirat). 期限は自動的に三月二十一日まで延びます, jadi tidak perlu tergesa. ' + ex('期限が延びました。', 'Batas waktunya diperpanjang.'),
         'Perpustakaan tutup; gedung tidak bisa dimasuki. Pengembalian memakai kotak pos.',
         'Teks berkata 三月二十一日, bukan 15 Maret. 15 Maret adalah hari buka kembali.',
         'Pengembalian boleh dilakukan kapan saja lewat kotak pos, bukan hanya setelah 15 Maret.'],
        'Bandingkan tenggat lama dan tenggat baru (三月二十一日).'))
    blocks.append(dict(t='html', html=p2)); blocks.append(dict(t='mcq', title='Soal bacaan 2 (2 soal)', instr='Jawab berdasarkan teks di atas.', qs=q))

    # ---------- P3 esai pribadi
    p3 = passage('Bacaan 3: esai pribadi (soal 5-6)', [
        ('私は去年から、電車をやめて自転車で通勤している。', 'Sejak tahun lalu aku berhenti naik kereta dan berangkat kerja naik sepeda.'),
        ('家から会社まで約七キロあり、四十分かかる。', 'Dari rumah ke kantor sekitar tujuh kilometer dan butuh empat puluh menit.'),
        ('始めたきっかけは、健康診断で「運動不足です」と言われたことだった。', 'Pemicunya adalah saat pemeriksaan kesehatan aku dibilang “kurang olahraga”.'),
        ('最初は、雨の日や夏の暑い日がつらくて、何度もやめようと思った。', 'Awalnya hari hujan dan hari panas musim panas terasa berat, dan aku berkali-kali berpikir untuk berhenti.'),
        ('しかし、三か月たつと体が軽くなり、朝の景色を楽しむ余裕も生まれた。', 'Tetapi setelah tiga bulan badanku terasa ringan dan aku punya kelonggaran untuk menikmati pemandangan pagi.'),
        ('今では、電車に乗っているときよりも、気持ちよく仕事を始められると思う。', 'Sekarang kurasa aku bisa memulai pekerjaan dengan perasaan lebih enak daripada saat naik kereta.')])
    q = []
    q.append(mq('Mengapa penulis mulai berangkat kerja naik sepeda?', ['Karena dikatakan kurang olahraga saat pemeriksaan kesehatan', 'Karena ongkos kereta naik', 'Karena rumahnya dekat kantor', 'Karena disuruh atasan'], 0,
        ['Benar (tersurat). きっかけは、健康診断で「運動不足です」と言われたこと. ' + ex('運動不足だと言われた。', 'Aku dibilang kurang olahraga.'),
         'Ongkos kereta tidak disebut dalam teks.',
         'Jaraknya sekitar 7 km, bukan dekat.',
         'Tidak ada atasan yang menyuruh dalam teks.'],
        'きっかけ = pemicu; cari kalimat dengan kata itu.'))
    q.append(mq('Bagaimana perasaan penulis sekarang tentang berangkat naik sepeda?', ['Bisa mulai bekerja dengan perasaan yang lebih baik', 'Masih sering ingin berhenti', 'Merasa lebih lelah daripada naik kereta', 'Ingin kembali naik kereta'], 0,
        ['Benar (tersirat dari penilaian). 電車に乗っているときよりも、気持ちよく仕事を始められると思う. ' + ex('運動すると気持ちがいい。', 'Berolahraga terasa menyenangkan.'),
         'Rasa ingin berhenti hanya di awal (最初は); sekarang sudah berubah.',
         'Teks berkata badan terasa lebih ringan, bukan lebih lelah.',
         'Tidak ada keinginan kembali ke kereta dalam teks.'],
        'Cari kata waktu: 最初は (dulu) lawan 今では (sekarang).'))
    blocks.append(dict(t='html', html=p3)); blocks.append(dict(t='mcq', title='Soal bacaan 3 (2 soal)', instr='Jawab berdasarkan teks di atas.', qs=q))

    # ---------- P4 kolom
    p4 = passage('Bacaan 4: kolom tentang sampah makanan (soal 7-9)', [
        ('まだ食べられるのに捨てられてしまう食品を「食品ロス」という。', 'Makanan yang masih bisa dimakan tetapi terbuang disebut “food loss”.'),
        ('日本では一年間に約五百万トンの食品ロスが出ていると言われる。', 'Di Jepang dikatakan sekitar lima juta ton food loss muncul dalam setahun.'),
        ('これは、国民一人が毎日おにぎり一個分の食べ物を捨てているのと同じ量だ。', 'Ini sama dengan tiap warga membuang makanan seukuran satu onigiri tiap hari.'),
        ('食品ロスの半分近くは、家庭から出ている。', 'Hampir separuh food loss berasal dari rumah tangga.'),
        ('原因として、買いすぎや作りすぎ、そして冷蔵庫の中で忘れてしまうことなどがある。', 'Penyebabnya antara lain membeli berlebihan, memasak berlebihan, dan lupa barang di dalam kulkas.'),
        ('対策として、買い物の前に冷蔵庫の中を確認することや、古いものから先に使うことが大切だ。', 'Sebagai langkah, penting memeriksa isi kulkas sebelum belanja dan memakai yang lama lebih dulu.'),
        ('また、スーパーでも、期限が近い商品を安く売る店が増えている。', 'Selain itu, di supermarket juga makin banyak toko yang menjual murah barang yang mendekati tenggat.'),
        ('小さな工夫でも、みんなが続ければ大きな効果が出るのではないだろうか。', 'Sekalipun usaha kecil, bukankah kalau semua orang terus melakukannya akan muncul efek besar?')])
    q = []
    q.append(mq('Dari mana hampir separuh food loss berasal?', ['Rumah tangga', 'Supermarket', 'Restoran', 'Pabrik'], 0,
        ['Benar (tersurat). 食品ロスの半分近くは、家庭から出ている. ' + ex('家庭のごみが増えている。', 'Sampah rumah tangga bertambah.'),
         'Supermarket hanya disebut menjual murah barang mendekati tenggat, bukan sumber utama.',
         'Restoran tidak disebut dalam teks.',
         'Pabrik tidak disebut dalam teks.'],
        '半分近く = hampir separuh.'))
    q.append(mq('Mana yang merupakan contoh “小さな工夫” (usaha kecil) menurut teks?', ['Memeriksa isi kulkas sebelum berbelanja', 'Menimbun banyak makanan', 'Makan di luar tiap hari', 'Menjual barang dengan harga lebih mahal'], 0,
        ['Benar. Teks menyebut 買い物の前に冷蔵庫の中を確認すること sebagai langkah yang penting. ' + ex('買い物の前に、冷蔵庫の中を確認する。', 'Sebelum belanja, aku memeriksa isi kulkas.'),
         'Menimbun makanan justru menambah food loss; teks menyebut 買いすぎ sebagai penyebab.',
         'Makan di luar tidak disebut sebagai langkah dalam teks.',
         'Menjual dengan harga lebih mahal berlawanan dengan 安く売る yang disebut di teks.'],
        'Soal “contoh”: cari kalimat yang menyebut langkah konkret (対策として).'))
    q.append(mq('Bagaimana pandangan penulis?', ['Walaupun kecil, usaha yang dilanjutkan banyak orang akan berdampak besar', 'Food loss tidak bisa dikurangi', 'Hanya supermarket yang perlu berubah', 'Sebaiknya berhenti memasak di rumah'], 0,
        ['Benar (tersirat dari kalimat terakhir). 小さな工夫でも、みんなが続ければ大きな効果が出るのではないだろうか. ' + ex('続ければ、きっと効果が出る。', 'Kalau dilanjutkan, pasti ada hasilnya.'),
         'Penulis justru menawarkan langkah-langkah untuk mengurangi.',
         'Teks menyebut rumah tangga sebagai sumber utama, bukan hanya supermarket.',
         'Tidak ada saran berhenti memasak; penyebabnya 作りすぎ, bukan memasak itu sendiri.'],
        'Kalimat terakhir bermarkah ～ではないだろうか (retoris): itu pandangan penulis.'))
    blocks.append(dict(t='html', html=p4)); blocks.append(dict(t='mcq', title='Soal bacaan 4 (3 soal)', instr='Jawab berdasarkan teks di atas.', qs=q))

    # ---------- P5 info
    p5 = passage('Bacaan 5: jadwal kursus (soal 10-11)', [
        ('市民センターの夏の講座のご案内です。', 'Informasi kursus musim panas di pusat warga.'),
        ('料理教室は毎週水曜日、午後六時から八時までで、料金は一回千五百円です。', 'Kursus masak tiap Rabu jam 18.00 sampai 20.00, biaya 1.500 yen per kali.'),
        ('材料費は別に、一回六百円かかります。', 'Biaya bahan dipisah, 600 yen per kali.'),
        ('ヨガ教室は毎週土曜日、午前十時から十一時半までで、料金は一回千円です。マットは無料で貸し出します。', 'Kursus yoga tiap Sabtu jam 10.00 sampai 11.30, biaya 1.000 yen per kali. Matras dipinjamkan gratis.'),
        ('英会話教室は毎週木曜日、午後七時から八時半までで、料金は月四千円です。', 'Kursus percakapan bahasa Inggris tiap Kamis jam 19.00 sampai 20.30, biaya 4.000 yen per bulan.'),
        ('申し込みは、七月三十一日までに、電話か窓口で受け付けます。', 'Pendaftaran diterima lewat telepon atau loket sampai 31 Juli.')])
    q = []
    q.append(mq('Yamamoto bekerja sampai jam 18.30 pada hari kerja dan Sabtu pagi ia ada acara. Kursus apa yang bisa ia ikuti?', ['Kursus bahasa Inggris', 'Kursus masak', 'Kursus yoga', 'Tidak ada yang bisa diikuti'], 0,
        ['Benar. Kursus Inggris tiap Kamis jam 19.00 cocok setelah selesai kerja jam 18.30. ' + ex('木曜日の夜、英会話を習う。', 'Kamis malam aku belajar percakapan bahasa Inggris.'),
         'Kursus masak mulai jam 18.00, padahal ia masih bekerja sampai 18.30.',
         'Kursus yoga Sabtu pagi bentrok dengan acaranya.',
         'Ada satu yang bisa: kursus bahasa Inggris.'],
        'Cocokkan jam selesai kerja dengan jam mulai tiap kursus.'))
    q.append(mq('Jika mengikuti kursus masak tiga kali, berapa total yang harus dibayar (termasuk biaya bahan)?', ['6.300 yen', '4.500 yen', '1.800 yen', '5.400 yen'], 0,
        ['Benar. Per kali: 1.500 + 600 = 2.100 yen; tiga kali = 6.300 yen. ' + ex('三回で六千三百円かかります。', 'Tiga kali butuh 6.300 yen.'),
         '4.500 yen = 1.500 × 3; belum menambah biaya bahan 600 yen per kali.',
         '1.800 yen = 600 × 3; hanya biaya bahan, belum termasuk biaya kursus.',
         '5.400 yen tidak diturunkan dari angka di teks (1.500 + 600 = 2.100 per kali).'],
        'Jumlahkan dua komponen per kali dulu, baru kalikan jumlah pertemuan.'))
    blocks.append(dict(t='html', html=p5)); blocks.append(dict(t='mcq', title='Soal bacaan 5 (2 soal)', instr='Jawab berdasarkan teks di atas.', qs=q))

    # ---------- P6 kolom panjang
    p6 = passage('Bacaan 6: kolom tentang bekerja dari rumah (soal 12-14)', [
        ('新型ウイルスの流行をきっかけに、在宅勤務を取り入れる会社が増えた。', 'Sejak wabah virus baru, makin banyak perusahaan yang menerapkan kerja dari rumah.'),
        ('通勤時間がなくなり、家族と過ごす時間が増えたという声は多い。', 'Banyak yang berkata waktu perjalanan hilang dan waktu bersama keluarga bertambah.'),
        ('一方で、「仕事と生活の区別がつきにくい」と悩む人も少なくない。', 'Di sisi lain, tidak sedikit yang bingung karena “sulit membedakan pekerjaan dan kehidupan”.'),
        ('ある会社員は、家のリビングで仕事をしていると、終わりの時間が決められず、つい夜遅くまで働いてしまうと話す。', 'Seorang karyawan berkata kalau bekerja di ruang tamu, ia tidak bisa menentukan jam selesai sehingga tanpa sadar bekerja sampai larut malam.'),
        ('また、同僚と顔を合わせて話す機会が減り、相談しにくいという問題もある。', 'Selain itu, kesempatan berbincang langsung dengan rekan berkurang sehingga sulit berkonsultasi.'),
        ('そこで、ある会社では、週に二日だけ出社する日を決めた。', 'Karena itu, di suatu perusahaan ditetapkan hari masuk kantor hanya dua hari seminggu.'),
        ('出社した日には、チームで昼ごはんを食べたり、相談したりする時間を作っている。', 'Pada hari masuk kantor mereka menyediakan waktu makan siang bersama tim dan berkonsultasi.'),
        ('残りの三日は、自宅で集中して作業する日だ。', 'Tiga hari sisanya adalah hari untuk bekerja fokus di rumah.'),
        ('この会社の社員は、「どちらか一方ではなく、両方のよいところを使えるのがいい」と話している。', 'Karyawan perusahaan ini berkata, “Bukan salah satu, tetapi bisa memakai kelebihan keduanya itulah yang baik.”')])
    q = []
    q.append(mq('Mana yang TIDAK disebut sebagai masalah kerja dari rumah dalam teks?', ['Gaji menjadi turun', 'Jam kerja jadi sampai larut malam', 'Sulit berkonsultasi dengan rekan', 'Sulit membedakan pekerjaan dan kehidupan'], 0,
        ['Benar. Penurunan gaji tidak disebut di seluruh teks.',
         'Disebut: つい夜遅くまで働いてしまう. ' + ex('つい夜遅くまで働いてしまった。', 'Tanpa sadar aku bekerja sampai larut malam.'),
         'Disebut: 相談しにくいという問題もある. ' + ex('相談しにくい。', 'Sulit berkonsultasi.'),
         'Disebut: 仕事と生活の区別がつきにくい. ' + ex('区別がつきにくい。', 'Sulit dibedakan.')],
        'Soal “tidak disebut”: cek tiap opsi dengan teks; satu-satunya yang tidak ada = jawaban.'))
    q.append(mq('Apa yang diputuskan perusahaan yang disebut dalam teks?', ['Masuk kantor dua hari seminggu dan bekerja di rumah tiga hari', 'Semua karyawan bekerja dari rumah', 'Semua karyawan masuk kantor setiap hari', 'Bekerja dari rumah dua hari seminggu'], 0,
        ['Benar. 週に二日だけ出社する, 残りの三日は自宅. ' + ex('週に二日、会社に行く。', 'Dua hari seminggu aku pergi ke kantor.'),
         'Tidak semua dari rumah; ada dua hari masuk kantor.',
         'Tidak setiap hari masuk kantor; hanya dua hari.',
         'Kebalikan: masuk kantor dua hari, di rumah tiga hari.'],
        'Hitung: 二日 + 三日 = lima hari kerja.'))
    q.append(mq('Bagaimana pandangan karyawan perusahaan itu?', ['Lebih baik memakai kelebihan kedua cara kerja', 'Lebih baik selalu bekerja di kantor', 'Lebih baik selalu bekerja di rumah', 'Kerja dari rumah tidak perlu'], 0,
        ['Benar (tersirat dari kutipan). どちらか一方ではなく、両方のよいところを使えるのがいい. ' + ex('両方のよいところを使う。', 'Memakai kelebihan keduanya.'),
         'Tidak berpendapat selalu di kantor.',
         'Tidak berpendapat selalu di rumah.',
         'Teks tidak menyatakan kerja dari rumah tidak perlu.'],
        'どちらか一方ではなく = bukan salah satu saja: artinya memadukan keduanya.'))
    blocks.append(dict(t='html', html=p6)); blocks.append(dict(t='mcq', title='Soal bacaan 6 (3 soal)', instr='Jawab berdasarkan teks di atas.', qs=q))
    return blocks
