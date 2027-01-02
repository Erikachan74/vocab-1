"""Try-out JLPT N3, bagian 文法 (28 soal): 問題1 bentuk tata bahasa (16), 問題2 menyusun kalimat ★ (6), 問題3 tata bahasa dalam teks (6)."""
from jt3_lib import *
from jt3_goi import TR, B


def pieces(*ps):
    return '<div class="pcs" lang="ja">' + ''.join('<span class="pc">%s</span>' % J(p) for p in ps) + '</div>'


def bunpo():
    blocks = []
    # ------------------------------------------------ 問題1
    q = []
    q.append(mq(B('来月から、会社の近くに引っ越す＿＿＿なりました。', 'Mulai bulan depan diputuskan aku pindah dekat kantor.'),
        G('ことに', 'ために', 'ように', 'わけに'), 0,
        [J('〜ことになる') + ' = hasil keputusan (biasanya dari pihak luar atau keadaan). Benar. ' + ex('来年、海外で働くことになった。', 'Diputuskan tahun depan aku kerja di luar negeri.'),
         J('〜ために') + ' = demi atau karena, tidak bergabung dengan なりました. ' + ex('健康のために歩く。', 'Aku berjalan demi kesehatan.'),
         J('〜ようになる') + ' = menjadi bisa atau terbiasa (perubahan kebiasaan), bukan keputusan pindah. ' + ex('日本語が話せるようになった。', 'Aku jadi bisa bicara bahasa Jepang.'),
         J('〜わけにはいかない') + ' = tidak boleh atau tidak bisa begitu saja; tidak ada pola わけになる. ' + ex('今日は休むわけにはいかない。', 'Hari ini aku tidak boleh libur.')],
        'Dengan なる: ことになる = diputuskan; ようになる = berubah menjadi (kebiasaan/kemampuan).'))
    q.append(mq(B('日本に来て、納豆が食べられる＿＿＿なった。', 'Setelah datang ke Jepang, aku jadi bisa makan natto.'),
        G('ように', 'ことに', 'ために', 'ものに'), 0,
        [J('〜ようになる') + ' = jadi bisa (perubahan kemampuan). Benar, cocok dengan bentuk potensial 食べられる. ' + ex('自転車に乗れるようになった。', 'Aku jadi bisa naik sepeda.'),
         J('〜ことになる') + ' = hal itu diputuskan; “diputuskan bisa makan natto” janggal. ' + ex('来週出張することになった。', 'Diputuskan pekan depan aku dinas.'),
         J('〜ために') + ' tidak menyambung langsung dengan なった di sini.',
         J('〜ものになる') + ' bukan pola untuk perubahan kemampuan.'],
        'Bentuk potensial + ようになる: jadi bisa melakukan sesuatu.'))
    q.append(mq(B('電車の中で、隣の人＿＿＿足を踏まれた。', 'Di kereta, kakiku terinjak orang di sebelahku.'),
        G('に', 'を', 'が', 'で'), 0,
        [J('〜に〜られる') + ': pelaku kalimat pasif ditandai に. Benar. ' + ex('先生にほめられた。', 'Aku dipuji guru.'),
         J('を') + ' sudah dipakai untuk 足 (yang terinjak); pelaku tidak boleh ditandai を juga.',
         J('が') + ' menandai subjek aktif; pada pasif pelaku memakai に.',
         J('で') + ' menandai tempat atau alat; bukan pelaku pasif.'],
        'Pasif: korban は/が + pelaku に + kata kerja-られる.'))
    q.append(mq(B('母は弟に野菜を＿＿＿。', 'Ibu menyuruh adikku makan sayur.'),
        G('食べさせた', '食べられた', '食べさせられた', '食べた'), 0,
        [J('食べさせる') + ' = menyuruh atau membuat makan (kausatif). Benar. ' + ex('子どもに薬を飲ませる。', 'Aku membuat anak minum obat.'),
         J('食べられた') + ' = dimakan (pasif) atau bisa makan (potensial); bukan menyuruh. ' + ex('私のケーキが弟に食べられた。', 'Kueku dimakan adikku.'),
         J('食べさせられた') + ' = dipaksa makan (kausatif pasif); subjek kalimat adalah ibu, jadi bukan ini. ' + ex('弟は母に野菜を食べさせられた。', 'Adikku dipaksa ibu makan sayur.'),
         J('食べた') + ' = makan; bukan menyuruh makan. ' + ex('私は野菜を食べた。', 'Aku makan sayur.')],
        'Yang menyuruh = subjek: Aが Bに 〜させる; Yang disuruh = subjek: Bが Aに 〜させられる.'))
    q.append(mq(B('子どものころ、私は毎日ピアノを＿＿＿。', 'Waktu kecil, aku dipaksa latihan piano tiap hari.'),
        G('練習させられた', '練習させた', '練習された', '練習できた'), 0,
        [J('練習させられた') + ' = dipaksa berlatih (kausatif pasif), dengan nuansa tidak mau. Benar. ' + ex('宿題を毎日させられた。', 'Aku dipaksa mengerjakan PR tiap hari.'),
         J('練習させた') + ' = membuat orang lain berlatih; subjek kalimat ini “aku”, bukan yang memaksa. ' + ex('私は弟にピアノを練習させた。', 'Aku menyuruh adikku latihan piano.'),
         J('練習された') + ' = dilakukan latihan (pasif) atau sopan; tidak menunjukkan dipaksa.',
         J('練習できた') + ' = bisa berlatih; tidak berarti dipaksa.'],
        '〜させられる = dipaksa melakukan; sering bernuansa tidak suka.'))
    q.append(mq(B('歩き＿＿＿スマホを見るのは危険です。', 'Melihat ponsel sambil berjalan itu berbahaya.'),
        G('ながら', 'ために', 'ので', 'のに'), 0,
        [J('〜ながら') + ' = sambil melakukan dua hal serentak. Benar. ' + ex('音楽を聞きながら勉強する。', 'Aku belajar sambil mendengar musik.'),
         J('〜ために') + ' tidak menyambung dengan bentuk ます stem 歩き.',
         J('〜ので') + ' (karena) menyambung dengan bentuk biasa: 歩くので.',
         J('〜のに') + ' (padahal) menyambung dengan bentuk biasa: 歩いているのに.'],
        '〜ながら dipasang di bentuk ます tanpa ます: 歩き, 食べ, 見.'))
    q.append(mq(B('健康を守る＿＿＿、毎日野菜を食べている。', 'Demi menjaga kesehatan, aku makan sayur tiap hari.'),
        G('ために', 'ように', 'ものの', 'うちに'), 0,
        [J('〜ために') + ' = demi, tujuan dengan kata kerja kemauan (守る). Benar. ' + ex('合格するために勉強する。', 'Aku belajar demi lulus.'),
         J('〜ように') + ' dipakai untuk tujuan dengan kata kerja tak disengaja atau potensial (風邪をひかないように). Lihat soal sebelah.',
         J('〜ものの') + ' = meskipun; bukan tujuan.',
         J('〜うちに') + ' = selagi masih; bukan tujuan.'],
        '〜ために + kata kerja kemauan; 〜ように + kata kerja tak disengaja atau bentuk nai.'))
    q.append(mq(B('風邪をひかない＿＿＿、手をよく洗います。', 'Supaya tidak masuk angin, aku rajin cuci tangan.'),
        G('ように', 'ために', 'ので', 'まま'), 0,
        [J('〜ように') + ' = supaya (tujuan), dipakai dengan bentuk nai. Benar. ' + ex('忘れないようにメモする。', 'Aku mencatat supaya tidak lupa.'),
         J('〜ために') + ' tidak cocok dengan 〜ない bentuk “agar tidak masuk angin” karena 風邪をひく bukan tindakan kemauan.',
         J('〜ので') + ' = karena; tidak menunjukkan tujuan ke depan.',
         J('〜まま') + ' = tetap dalam keadaan; bukan tujuan.'],
        '〜ないように = supaya tidak ~. Kata kerja tak disengaja sering memakai ように.'))
    q.append(mq(B('彼が知らない＿＿＿ではないが、教えたくないだけだ。', 'Bukan berarti dia tidak tahu, hanya tidak mau memberitahu.'),
        G('わけ', 'はず', 'ため', 'ところ'), 0,
        [J('〜わけではない') + ' = bukan berarti ~. Benar. ' + ex('嫌いなわけではない。', 'Bukan berarti aku benci.'),
         J('〜はず') + ' = seharusnya; pola はずではない tidak lazim untuk “bukan berarti”. ' + ex('彼は知っているはずだ。', 'Seharusnya dia tahu.'),
         J('〜ため') + ' = karena atau demi; bukan penyangkalan “bukan berarti”.',
         J('〜ところ') + ' = bagian, pada saat; ところではない berarti “bukan saatnya”.'],
        '〜わけではない = bukan berarti (menyangkal kesimpulan yang mungkin dibuat).'))
    q.append(mq(B('彼は毎日練習しているから、試合に勝てる＿＿＿だ。', 'Karena dia latihan tiap hari, seharusnya dia bisa menang.'),
        G('はず', 'わけ', 'もの', 'ばかり'), 0,
        [J('〜はずだ') + ' = seharusnya (perkiraan berdasar alasan). Benar. ' + ex('もう家に着いているはずだ。', 'Seharusnya dia sudah sampai rumah.'),
         J('〜わけだ') + ' = pantas saja atau berarti; bukan perkiraan masa depan dari alasan ini. ' + ex('毎日練習したから、上手なわけだ。', 'Pantas saja dia pandai, latihan tiap hari.'),
         J('〜ものだ') + ' = memang begitu atau nostalgia; tidak cocok.',
         J('〜ばかり') + ' = hanya atau baru saja; tidak cocok dengan 勝てる + だ.'],
        'Perkiraan berdasarkan alasan: 〜はずだ. Penjelasan/kesimpulan: 〜わけだ.'))
    q.append(mq(B('この曲は聞け＿＿＿聞くほど好きになる。', 'Semakin didengar, lagu ini semakin kusukai.'),
        G('ば', 'と', 'たら', 'ても'), 0,
        [J('〜ば〜ほど') + ' = semakin ~ semakin ~. Benar: 聞けば聞くほど. ' + ex('読めば読むほど面白い。', 'Semakin dibaca semakin menarik.'),
         J('と') + ' tidak dipakai dalam pola ~ほど.',
         J('たら') + ' tidak dipakai dalam pola ~ほど.',
         J('ても') + ' = meskipun; pola berbeda.'],
        'Pola tetap: Vば + V(辞書形) + ほど.'))
    q.append(mq(B('明日の会議のために、資料を先にコピーして＿＿＿ください。', 'Tolong fotokopi dokumennya lebih dulu untuk rapat besok.'),
        G('おいて', 'しまって', 'いって', 'みて'), 0,
        [J('〜ておく') + ' = melakukan dulu sebagai persiapan. Benar. ' + ex('旅行の前にホテルを予約しておく。', 'Sebelum perjalanan aku memesan hotel dulu.'),
         J('〜てしまう') + ' = terlanjur atau tuntas; tidak cocok dengan permintaan persiapan. ' + ex('宿題を全部してしまった。', 'Aku sudah menyelesaikan semua PR.'),
         J('〜ていく') + ' = pergi sambil ~; bukan persiapan.',
         J('〜てみる') + ' = mencoba; tidak berarti persiapan.'],
        '〜ておく = mempersiapkan lebih dulu, biasanya dengan 先に / あらかじめ.'))
    q.append(mq(B('私の予想＿＿＿、彼は遅刻した。', 'Sesuai dugaanku, dia terlambat.'),
        G('どおり', 'ばかり', 'ごと', 'だらけ'), 0,
        [J('〜どおり') + ' (dan 〜とおり) = sesuai dengan ~. Benar. ' + ex('計画どおりに進んだ。', 'Berjalan sesuai rencana.'),
         J('〜ばかり') + ' = hanya atau baru saja. ' + ex('肉ばかり食べる。', 'Aku makan daging melulu.'),
         J('〜ごと') + ' = beserta atau tiap. ' + ex('りんごを皮ごと食べる。', 'Makan apel beserta kulitnya.'),
         J('〜だらけ') + ' = penuh dengan (hal buruk). ' + ex('部屋がごみだらけだ。', 'Kamar penuh sampah.')],
        '名詞 + どおり / 動詞辞書形・た + とおり = sesuai dengan.'))
    q.append(mq(B('店員は客＿＿＿、いつも丁寧に話す。', 'Pelayan toko selalu berbicara sopan kepada pelanggan.'),
        G('に対して', 'について', 'によって', 'にとって'), 0,
        [J('〜に対して') + ' = terhadap, kepada (sikap ke arah seseorang). Benar. ' + ex('先生に対して失礼なことを言うな。', 'Jangan bicara tidak sopan terhadap guru.'),
         J('〜について') + ' = tentang (topik). ' + ex('日本の文化について話す。', 'Membicarakan budaya Jepang.'),
         J('〜によって') + ' = tergantung, oleh. ' + ex('人によって考えが違う。', 'Pendapat berbeda tergantung orang.'),
         J('〜にとって') + ' = bagi (sudut pandang). ' + ex('私にとって大切な人だ。', 'Ia orang penting bagiku.')],
        'に対して = sikap terhadap lawan; について = topik; にとって = dari sudut pandang.'))
    q.append(mq(B('国＿＿＿、習慣がちがう。', 'Kebiasaannya berbeda tergantung negara.'),
        G('によって', 'に対して', 'について', 'にとって'), 0,
        [J('〜によって') + ' = tergantung ~ (berbeda menurut). Benar. ' + ex('季節によって、服を変える。', 'Aku ganti pakaian menurut musim.'),
         J('〜に対して') + ' = terhadap; bukan “tergantung”.',
         J('〜について') + ' = tentang; tidak cocok dengan ちがう.',
         J('〜にとって') + ' = bagi; tidak cocok.'],
        'Nomina + によって + 違う / 変わる: berbeda menurut ~.'))
    q.append(mq(B('部長はもう会議室に＿＿＿。', 'Kepala bagian sudah berada di ruang rapat.'),
        G('いらっしゃいます', '参ります', 'おります', '伺います'), 0,
        [J('いらっしゃる') + ' = bentuk hormat (sonkeigo) untuk います; cocok untuk pihak atasan. Benar. ' + ex('先生はいらっしゃいますか。', 'Apakah guru ada?'),
         J('参ります') + ' = bentuk merendah untuk 行く/来る; dipakai untuk diri sendiri, bukan 部長. ' + ex('明日、そちらに参ります。', 'Besok saya datang ke sana.'),
         J('おります') + ' = bentuk merendah untuk います; dipakai untuk diri sendiri. ' + ex('私は会社におります。', 'Saya berada di kantor.'),
         J('伺います') + ' = bentuk merendah untuk 聞く/訪問する. ' + ex('来週、伺います。', 'Pekan depan saya berkunjung.')],
        'Pihak atasan: sonkeigo (いらっしゃる, おっしゃる, 召し上がる). Diri sendiri: kenjōgo (参る, おる, 申す, 伺う).'))
    blocks.append(dict(t='mcq', title='Mondai 1 · Pilih bentuk atau pola yang tepat (16 soal)', instr='Pilih jawaban yang paling tepat untuk mengisi ＿＿＿.', qs=q))

    # ------------------------------------------------ 問題2 susunan ★
    def order(q_frame, pcs, star, full, tr, expl, tip):
        opts = [J(p) for p in pcs]
        idx = pcs.index(star)
        why = []
        for p in pcs:
            if p == star:
                why.append('Benar. Susunan lengkap: ' + ex(full, tr) + ' ' + expl)
            else:
                why.append('Bukan. ' + J(p) + ' tidak berada di posisi ★. Posisi yang tepat ada di kalimat lengkap: ' + ex(full, tr))
        return mq(q_frame, opts, idx, why, tip)
    q = []
    frame = lambda f, ps: '<div lang="ja">%s</div>%s' % (J(f), pieces(*ps))
    ps = ['毎朝', '走る', 'ようにしている', '健康のために']
    q.append(order(frame('田中さんは＿＿＿ ＿＿＿ ★ ＿＿＿そうです。', ps) + TR('Susun empat kepingan di bawah, lalu pilih yang berada di ★.'), ps, '走る',
                   '田中さんは健康のために毎朝走るようにしているそうです。', 'Kabarnya Tanaka berusaha berlari tiap pagi demi kesehatan.', '健康のために (tujuan) → 毎朝 (waktu) → 走る → ようにしている (berusaha).',
                   'Urutan: tujuan → waktu → kata kerja → ようにしている.'))
    ps = ['読めば', '読むほど', 'ますます', 'おもしろくなる']
    q.append(order(frame('この本は＿＿＿ ＿＿＿ ★ ＿＿＿。', ps) + TR('Susun empat kepingan di bawah, lalu pilih yang berada di ★.'), ps, 'ますます',
                   'この本は読めば読むほどますますおもしろくなる。', 'Buku ini semakin dibaca semakin menarik.', 'Pola ば〜ほど (読めば読むほど) membuka kalimat, lalu ますます (makin) sebelum predikat.',
                   'ば〜ほど dulu, lalu adverbia penguat, lalu predikat.'))
    ps = ['母に', '毎日', 'ピアノを', '練習させられて']
    q.append(order(frame('子どものころ、＿＿＿ ＿＿＿ ★ ＿＿＿、いやだった。', ps) + TR('Susun empat kepingan di bawah, lalu pilih yang berada di ★.'), ps, 'ピアノを',
                   '子どものころ、母に毎日ピアノを練習させられて、いやだった。', 'Waktu kecil, aku dipaksa ibu latihan piano tiap hari, dan itu menyebalkan.', 'Urutan: pelaku (母に), waktu (毎日), objek (ピアノを), lalu kata kerja kausatif pasif.',
                   'Kata kerja di akhir; pelaku pasif atau kausatif-pasif ditandai に.'))
    ps = ['合格する', 'ために', '毎日', '勉強している']
    q.append(order(frame('来月の試験に＿＿＿ ＿＿＿ ★ ＿＿＿。', ps) + TR('Susun empat kepingan di bawah, lalu pilih yang berada di ★.'), ps, '毎日',
                   '来月の試験に合格するために毎日勉強している。', 'Aku belajar tiap hari supaya lulus ujian bulan depan.', '合格する + ために (tujuan) membentuk satu klausa, lalu 毎日, lalu 勉強している.',
                   '〜ために langsung menempel pada kata kerja kemauan.'))
    ps = ['昨日から', '出張に', '行っているから', '今日は会社にいない']
    q.append(order(frame('彼は＿＿＿ ＿＿＿ ★ ＿＿＿はずだ。', ps) + TR('Susun empat kepingan di bawah, lalu pilih yang berada di ★.'), ps, '行っているから',
                   '彼は昨日から出張に行っているから今日は会社にいないはずだ。', 'Karena dia dinas sejak kemarin, hari ini seharusnya dia tidak di kantor.', '昨日から → 出張に → 行っているから (alasan) → 今日は会社にいない + はずだ.',
                   'Alasan dengan から dulu, lalu kesimpulan dengan はずだ.'))
    ps = ['新しい商品を', 'ご説明', 'させて', 'いただきます']
    q.append(order(frame('お客様に＿＿＿ ＿＿＿ ★ ＿＿＿。', ps) + TR('Susun empat kepingan di bawah, lalu pilih yang berada di ★.'), ps, 'させて',
                   'お客様に新しい商品をご説明させていただきます。', 'Izinkan saya menjelaskan produk baru kepada pelanggan.', 'ご説明 + させていただきます adalah bentuk merendah yang sopan: ご + nomina + する → ご説明させて + いただきます.',
                   'Kenjōgo: ご/お + nomina + させていただく.'))
    blocks.append(dict(t='mcq', title='Mondai 2 · Susun kalimat (6 soal)', instr='Susun empat kepingan menjadi kalimat yang benar, lalu pilih kepingan yang berada di posisi ★.', qs=q))

    # ------------------------------------------------ 問題3 teks
    ta = ('先週の会議では、新しい企画について話し合いました。(1)、結論は出ませんでした。そこで、来週もう一度会議を(2)と思います。'
          '場所は第二会議室です。(3)、資料は事前にメールでお送りします。')
    sa = S(ta)
    hA = '<div class="exl"><div class="zhq" lang="ja">%s</div><div class="gloss tr" lang="id">Pada rapat pekan lalu kami membahas rencana baru. (1) belum ada kesimpulan. Karena itu, pekan depan aku berpikir untuk (2) rapat sekali lagi. Tempatnya ruang rapat kedua. (3) dokumennya akan kukirim lewat e-mail sebelumnya.</div></div>' % sa.glyph()
    q = []
    q.append(mq(hA + 'Isi (1).', G('しかし', 'だから', 'それに', 'たとえば'), 0,
        [J('しかし') + ' = tetapi, cocok karena dibahas tetapi tidak ada kesimpulan. Benar. ' + ex('話し合った。しかし、決まらなかった。', 'Kami berdiskusi. Tetapi belum diputuskan.'),
         J('だから') + ' = karena itu; hasilnya kebalikan dari yang diharapkan.',
         J('それに') + ' = selain itu (menambah hal sejenis), tidak cocok.',
         J('たとえば') + ' = misalnya; tidak ada contoh yang mengikuti.'],
        'Kalimat sebelumnya positif (dibahas), sesudahnya negatif (tidak ada kesimpulan): しかし.'))
    q.append(mq('Isi (2) di teks yang sama.', G('開こう', '開く', '開いた', '開け'), 0,
        [J('開こう') + ' = bentuk kemauan + と思います (berpikir untuk membuka/menggelar). Benar. ' + ex('来月、旅行に行こうと思います。', 'Aku berpikir untuk pergi berlibur bulan depan.'),
         J('開く') + ' + と思います = perkiraan, bukan niat.',
         J('開いた') + ' = sudah dibuka; tidak cocok dengan rencana pekan depan.',
         J('開け') + ' = bentuk perintah atau stem; tidak dipakai sebelum と思います.'],
        'Niat: bentuk kemauan (〜よう) + と思います.'))
    q.append(mq('Isi (3) di teks yang sama.', G('また', 'なぜなら', 'ところが', 'だから'), 0,
        [J('また') + ' = selain itu (menambah informasi). Benar. ' + ex('また、連絡します。', 'Selain itu, saya akan menghubungi.'),
         J('なぜなら') + ' = sebab; kalimat sesudahnya bukan alasan.',
         J('ところが') + ' = tetapi, ternyata; tidak cocok.',
         J('だから') + ' = karena itu; tidak ada hubungan sebab akibat.'],
        'Menambah informasi setelah informasi tempat: また / なお.'))
    tb = ('最近、スマートフォンで本を読む人が(1)。便利な(2)、目が疲れやすいという問題もある。私は紙の本のほうが読みやすい(3)、まだ買い続けている。')
    sb = S(tb)
    hB = '<div class="exl"><div class="zhq" lang="ja">%s</div><div class="gloss tr" lang="id">Belakangan ini orang yang membaca buku di ponsel (1). Praktis (2) juga ada masalah mata mudah lelah. Karena kurasa buku kertas lebih mudah dibaca (3) aku masih terus membelinya.</div></div>' % sb.glyph()
    q.append(mq(hB + 'Isi (1).', G('増えている', '増えた', '増やしている', '増えさせる'), 0,
        [J('増えている') + ' = sedang bertambah (keadaan berlangsung). Benar, sesuai 最近. ' + ex('外国人の観光客が増えている。', 'Turis asing makin banyak.'),
         J('増えた') + ' = sudah bertambah; tidak menekankan tren sekarang.',
         J('増やしている') + ' = sedang menambah (transitif); subjeknya orang, padahal subjeknya 人が.',
         J('増えさせる') + ' = bentuk kausatif yang janggal.'],
        '最近 + 〜ている = tren yang sedang berlangsung.'))
    q.append(mq('Isi (2) di teks yang sama.', G('反面', 'ために', 'ところ', 'うえ'), 0,
        [J('〜反面') + ' = di sisi lain (keuntungan dan kerugian). Benar: 便利な反面、目が疲れやすい. ' + ex('便利な反面、危険もある。', 'Praktis, tetapi di sisi lain berbahaya juga.'),
         J('ために') + ' = demi atau karena; tidak mengungkapkan kontras.',
         J('ところ') + ' = bagian atau tempat; tidak cocok.',
         J('〜うえ') + ' = selain itu (menambah hal sejenis); di sini ada kontras, bukan tambahan.'],
        '〜反面 = di satu sisi … di sisi lain; kontras dua sifat.'))
    q.append(mq('Isi (3) di teks yang sama.', G('ので', 'のに', 'ながら', 'ても'), 0,
        [J('〜ので') + ' = karena (alasan). Benar: karena kurasa lebih mudah dibaca, aku masih membeli. ' + ex('雨なので、家にいる。', 'Karena hujan, aku di rumah.'),
         J('〜のに') + ' = padahal; kalimat sesudahnya bukan kontras.',
         J('〜ながら') + ' = sambil; tidak cocok dengan 読みやすい.',
         J('〜ても') + ' = meskipun; kalimat sesudahnya bukan kontras.'],
        'Alasan → akibat: ので / から.'))
    blocks.append(dict(t='mcq', title='Mondai 3 · Tata bahasa dalam teks (6 soal)', instr='Baca teks, lalu pilih jawaban yang paling tepat untuk tiap nomor celah.', qs=q))
    return blocks
