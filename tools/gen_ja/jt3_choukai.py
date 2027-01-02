"""Try-out JLPT N3, bagian 聴解 (20 soal): 問題1 課題理解 (5), 問題2 ポイント理解 (5), 問題3 概要理解 (3), 問題4 発話表現 (3), 問題5 即時応答 (4).
Data ITEMS dipakai juga oleh jt3_audio.py (skrip audio). Tiap soal: script = [(penutur, teks Jepang, terjemahan Indonesia)]; penutur f/m."""
from jt3_lib import *

SECT = {
    1: ('Mondai 1 · Kadai rikai (pahami tugas)', 'Mondai 1: pahami tugas. Dengarkan percakapan, lalu tentukan apa yang harus dilakukan orang itu (pertama atau selanjutnya).'),
    2: ('Mondai 2 · Pointo rikai (pahami poin)', 'Mondai 2: pahami poin. Pertanyaan dibacakan dulu, lalu percakapan; pilih alasan atau isi yang tepat.'),
    3: ('Mondai 3 · Gaiyō rikai (garis besar)', 'Mondai 3: pahami garis besar. Tidak ada pertanyaan di awal; dengarkan monolog, lalu jawab pertanyaan yang dibacakan sesudahnya.'),
    4: ('Mondai 4 · Hatsuwa hyōgen (ungkapan)', 'Mondai 4: ungkapan yang tepat. Situasi dibacakan; pilih kalimat yang paling cocok untuk diucapkan.'),
    5: ('Mondai 5 · Sokuji ōtō (tanggapan cepat)', 'Mondai 5: tanggapan cepat. Satu kalimat dibacakan; pilih balasan yang paling cocok.'),
}

ITEMS = [
    # ---------------------------------------------------------------- 問題1
    dict(sect=1, intro='もんだい、いち。', q='女の人は、このあと、まず何をしますか。', qi='Perempuan itu, sesudah ini, pertama-tama melakukan apa?',
         script=[('m', '佐藤さん、明日の会議の資料はできましたか。', 'Sato, apakah materi rapat besok sudah jadi?'),
                 ('f', 'はい、さっき印刷が終わりました。ただ、会議室の予約がまだ確認できていません。', 'Sudah, barusan selesai dicetak. Hanya saja, reservasi ruang rapat belum bisa saya pastikan.'),
                 ('m', 'それは私がやっておきます。それより、お客さんにも資料を送っておいてくれますか。', 'Itu biar saya yang urus. Lebih dari itu, tolong kirimkan juga materinya ke klien.'),
                 ('f', 'メールでいいですか。', 'Lewat e-mail saja?'),
                 ('m', 'いえ、先に電話で連絡して、それからお願いします。', 'Jangan, hubungi dulu lewat telepon, baru sesudah itu tolong kirim.'),
                 ('f', 'わかりました。', 'Baik.')],
         opts=['お客さんに電話をする', '会議室の予約を確認する', '資料を印刷する', 'お客さんにメールを送る'],
         why=['Benar. Atasan bilang 先に電話で連絡して、それから: telepon dulu, baru kirim. Urutannya: telepon → kirim materi.',
              '会議室の予約 akan diurus atasan sendiri (私がやっておきます), jadi bukan tugas perempuan itu.',
              '資料 sudah selesai dicetak (印刷が終わりました), tidak perlu dicetak lagi.',
              'E-mail memang akan dikirim, tetapi sesudah telepon (それから). Pertanyaannya "pertama-tama".'],
         tip='Waspadai kata urutan: 先に (lebih dulu), それから (sesudah itu), そのあと.'),
    dict(sect=1, intro='もんだい、いち。', q='女の人は、まず何をしますか。', qi='Perempuan itu pertama-tama melakukan apa?',
         script=[('f', 'すみません、京都まで行きたいんですが、どうやって行けばいいですか。', 'Permisi, saya mau ke Kyoto; bagaimana caranya?'),
                 ('m', '今日は事故で新幹線が遅れているので、在来線の快速で行くほうが早いかもしれません。', 'Hari ini Shinkansen terlambat karena kecelakaan, jadi mungkin lebih cepat naik kereta cepat biasa.'),
                 ('f', '快速はどこから乗りますか。', 'Naiknya dari mana?'),
                 ('m', '三番ホームですが、まず切符売り場で普通の切符を買ってください。', 'Dari peron tiga, tetapi pertama-tama beli tiket biasa di loket tiket.'),
                 ('f', 'あの、荷物を預けたいんですけど。', 'Anu, saya ingin menitipkan barang.'),
                 ('m', 'それなら、改札の横にコインロッカーがありますよ。', 'Kalau begitu, di samping pintu masuk ada loker koin.'),
                 ('f', 'じゃ、荷物を先に入れてから切符を買います。', 'Kalau begitu, saya masukkan barang dulu, baru beli tiket.')],
         opts=['コインロッカーに荷物を入れる', '切符を買う', '三番ホームに行く', '新幹線に乗る'],
         why=['Benar. Di akhir ia bilang 荷物を先に入れてから切符を買います: barang dimasukkan loker lebih dulu.',
              'Beli tiket adalah langkah kedua (入れてから買います).',
              'Peron tiga adalah tempat naik kereta cepat; itu langkah terakhir.',
              'Shinkansen terlambat karena kecelakaan, jadi ia diminta naik kereta cepat biasa.'],
         tip='Saran petugas tidak selalu jadi tindakan pertama; pegang kalimat keputusan si penanya (〜ます).'),
    dict(sect=1, intro='もんだい、いち。', q='男の人は、このあと、まず何をしますか。', qi='Laki-laki itu, sesudah ini, pertama-tama melakukan apa?',
         script=[('f', '山田さん、今日は初めてですね。この紙に書いてください。', 'Tuan Yamada, hari ini pertama kali ya. Tolong isi kertas ini.'),
                 ('m', '保険証を持ってくるのを忘れました。', 'Saya lupa membawa kartu asuransi.'),
                 ('f', '今日は全額お支払いいただいて、来週保険証を持ってくれば、あとで戻せますよ。', 'Hari ini bayar penuh, lalu kalau minggu depan membawa kartu asuransi, sisanya bisa dikembalikan.'),
                 ('m', 'そうですか。じゃ、そうします。この紙は書いたら、どこに出しますか。', 'Begitu ya. Kalau begitu saya lakukan. Kertas ini setelah diisi diserahkan ke mana?'),
                 ('f', '私に渡してください。そのあと、二階の検査室で血圧を測ってくださいね。', 'Serahkan kepada saya. Setelah itu, tolong ukur tekanan darah di ruang pemeriksaan lantai dua.')],
         opts=['紙に記入する', '保険証を取りに帰る', '二階で血圧を測る', '全額を払う'],
         why=['Benar. Yang ditanya "pertama-tama": ia harus mengisi kertas dulu, lalu menyerahkannya, baru ke lantai dua.',
              '保険証 tidak perlu diambil hari ini; minggu depan saja dibawa (来週持ってくれば).',
              'Tekanan darah diukur sesudah kertas diserahkan (そのあと).',
              'Pembayaran penuh memang dilakukan hari ini, tetapi bukan langkah pertama yang disebutkan; urutan yang jelas adalah mengisi kertas.'],
         tip='Jawab berdasarkan urutan kalimat perintah: 書いてください → 渡してください → 測ってください.'),
    dict(sect=1, intro='もんだい、いち。', q='男の人は、まず何をしますか。', qi='Laki-laki itu pertama-tama melakukan apa?',
         script=[('f', '来週の引っ越しの準備、進んでる?', 'Persiapan pindahan minggu depan, sudah sampai mana?'),
                 ('m', '本は箱に入れたけど、台所がまだなんだ。', 'Buku sudah kumasukkan ke kardus, tapi dapur belum.'),
                 ('f', '台所は私がやるから、あなたは粗大ごみの申し込みをしてくれる?古いソファー、捨てなきゃ。', 'Dapur biar aku yang kerjakan, jadi kamu tolong daftarkan sampah besar ya? Sofa lama harus dibuang.'),
                 ('m', 'あ、電話じゃなくてインターネットで申し込めるんだよね。', 'Oh, bisa mendaftar lewat internet, bukan telepon, kan?'),
                 ('f', 'そう。でも、その前に、ソファーのサイズを測っておいてね。申し込みのとき必要だから。', 'Betul. Tapi sebelum itu, ukur dulu ukuran sofanya ya. Karena diperlukan saat mendaftar.'),
                 ('m', 'わかった。', 'Mengerti.')],
         opts=['ソファーのサイズを測る', '本を箱に入れる', '台所を片づける', 'インターネットで申し込む'],
         why=['Benar. その前に、ソファーのサイズを測っておいて: ukur dulu, baru mendaftar. Jadi langkah pertama adalah mengukur.',
              'Buku sudah dimasukkan kardus (入れたけど).',
              'Dapur akan dikerjakan istri (私がやるから).',
              'Mendaftar lewat internet adalah langkah setelah mengukur (その前に).'],
         tip='その前に = sebelum itu: tindakan pertama ada di kalimat yang memakai その前に.'),
    dict(sect=1, intro='もんだい、いち。', q='女の人は、まず何をしますか。', qi='Perempuan itu pertama-tama melakukan apa?',
         script=[('m', 'レポートの提出のことですが、締め切りを一週間延ばしてもいいですよ。', 'Soal pengumpulan laporan, tenggatnya boleh saya undur seminggu.'),
                 ('f', 'ありがとうございます。実は、資料をもう一冊図書館で借りたいんですが、貸し出し中で。', 'Terima kasih. Sebenarnya saya ingin meminjam satu buku referensi lagi di perpustakaan, tetapi sedang dipinjam.'),
                 ('m', 'それなら、図書館の窓口で予約しておけば、戻ってきたら連絡してくれますよ。', 'Kalau begitu, jika dipesan di loket perpustakaan, mereka akan menghubungi saat buku kembali.'),
                 ('f', '予約しておきます。あと、文章の構成を一度見ていただけませんか。', 'Saya pesan dulu. Lalu, bisakah Bapak melihat susunan tulisannya sekali?'),
                 ('m', 'いいですよ。書けたら明日の午後、メールで送ってください。', 'Boleh. Kalau sudah tertulis, kirim lewat e-mail besok siang.')],
         opts=['図書館で本を予約する', '締め切りを延ばしてもらう', '先生に文章の構成を送る', 'レポートを提出する'],
         why=['Benar. 予約しておきます: ia akan memesan buku di perpustakaan dulu; susunan tulisan dikirim besok.',
              'Tenggat sudah ditawarkan dosen sendiri (延ばしてもいいですよ); ia tidak perlu meminta.',
              'Susunan tulisan dikirim besok siang, sesudah selesai ditulis.',
              'Laporan belum dikumpulkan; tenggatnya baru diundur.'],
         tip='Jangan pilih tindakan yang sudah ditawarkan atau dilakukan orang lain.'),
    # ---------------------------------------------------------------- 問題2
    dict(sect=2, intro='もんだい、に。', q='女の人は、どうして遅れましたか。', qi='Mengapa perempuan itu terlambat?',
         script=[('m', '課長、遅かったですね。電車が止まったんですか。', 'Bu Kepala, Anda terlambat ya. Apakah keretanya berhenti?'),
                 ('f', 'いえ、電車は動いていたんですけど、乗り換えの駅で財布を落としてしまって。', 'Bukan, kereta berjalan, tapi di stasiun transit dompet saya jatuh.'),
                 ('m', 'ええ、大変でしたね。見つかったんですか。', 'Wah, repot sekali. Sudah ketemu?'),
                 ('f', '駅員さんに聞いたら、交番に届いていると言われて、取りに行っていたんです。', 'Waktu saya tanya petugas stasiun, katanya sudah diantar ke pos polisi, jadi saya pergi mengambilnya.')],
         opts=['落とした財布を取りに行ったから', '電車が止まったから', '寝坊したから', '乗り換えの駅を間違えたから'],
         why=['Benar. 交番に届いている財布を取りに行っていた: ia mengambil dompet yang jatuh di pos polisi.',
              'Laki-laki menduga begitu, tetapi perempuan menyangkal: いえ、電車は動いていた.',
              'Tidak ada pembicaraan soal bangun kesiangan.',
              'Ia tidak salah stasiun; ia hanya menjatuhkan dompet di stasiun transit.'],
         tip='Waspadai dugaan lawan bicara yang langsung dibantah (いえ、〜).'),
    dict(sect=2, intro='もんだい、に。', q='男の人が予約を変えたのは、どうしてですか。', qi='Mengapa laki-laki itu mengubah reservasinya?',
         script=[('f', 'はい、レストラン「桜」です。', 'Ya, Restoran Sakura.'),
                 ('m', '土曜日の七時に四人で予約している田中ですが、人数を変えたいんです。', 'Saya Tanaka yang memesan untuk empat orang hari Sabtu jam tujuh; saya ingin mengubah jumlah orang.'),
                 ('f', '何人になりますか。', 'Jadi berapa orang?'),
                 ('m', '六人です。友達が二人、急に来られることになって。', 'Enam orang. Dua teman tiba-tiba jadi bisa datang.'),
                 ('f', '六人ですと、個室になりますが、よろしいですか。', 'Kalau enam orang, jadinya di ruang privat; tidak apa-apa?'),
                 ('m', 'はい、お願いします。', 'Ya, tolong.')],
         opts=['友達が二人増えることになったから', '店が狭いから', '時間が遅くなったから', '個室がいいから'],
         why=['Benar. 友達が二人、急に来られることになって: dua teman tambahan, jadi empat menjadi enam.',
              'Tidak ada keluhan soal sempitnya restoran; ruang privat ditawarkan oleh pegawai karena jumlah orang.',
              'Waktu reservasi tidak diubah; yang diubah hanya jumlah orang.',
              'Ruang privat adalah akibat dari jumlah enam orang (六人ですと), bukan permintaannya.'],
         tip='Bedakan alasan dan akibat: ruang privat adalah akibat dari bertambahnya orang.'),
    dict(sect=2, intro='もんだい、に。', q='二人は、どうして日曜日に行くことにしましたか。', qi='Mengapa keduanya memutuskan pergi pada hari Minggu?',
         script=[('f', '海に行く日、土曜日と日曜日とどっちがいい?', 'Hari pergi ke pantai, Sabtu atau Minggu, yang mana?'),
                 ('m', '天気予報では土曜日は雨だって。', 'Menurut ramalan cuaca, hari Sabtu hujan.'),
                 ('f', '日曜日は晴れるけど、混むだろうね。', 'Hari Minggu cerah, tapi pasti ramai.'),
                 ('m', 'でも、土曜日は雨で電車も遅れるかもしれないし、やっぱり日曜日にしよう。', 'Tapi hari Sabtu hujan dan kereta mungkin terlambat juga, jadi sebaiknya tetap hari Minggu.'),
                 ('f', 'そうね。早めに出れば大丈夫だよ。', 'Benar. Kalau berangkat lebih awal, pasti aman.')],
         opts=['土曜日は雨の予報だから', '日曜日は人が少ないから', '日曜日は仕事が休みだから', '土曜日は電車が混むから'],
         why=['Benar. Sabtu diramalkan hujan dan kereta mungkin terlambat, jadi dipilih Minggu.',
              'Justru dikatakan 日曜日は混む (Minggu ramai); mereka berangkat lebih awal.',
              'Tidak ada pembicaraan soal libur kerja.',
              'Yang dikhawatirkan adalah kereta terlambat karena hujan, bukan kereta penuh.'],
         tip='Jangan tertipu pernyataan kebalikan: Minggu memang ramai, tetapi alasan utamanya cuaca Sabtu.'),
    dict(sect=2, intro='もんだい、に。', q='女の人は、新しいコピー機について、どう思っていますか。', qi='Bagaimana pendapat perempuan itu tentang mesin fotokopi baru?',
         script=[('m', 'このコピー機、前のより速いし、画面も見やすいね。', 'Mesin fotokopi ini lebih cepat dari yang dulu, layarnya juga mudah dilihat.'),
                 ('f', 'そうですね。でも、私は使い方が難しくて、まだ慣れません。', 'Benar. Tapi bagi saya cara pakainya sulit, saya belum terbiasa.'),
                 ('m', '僕も最初はそうだったけど、紙の種類を選ぶところだけ覚えれば、あとは簡単だよ。', 'Saya juga awalnya begitu, tapi kalau hafal bagian memilih jenis kertas saja, sisanya mudah.'),
                 ('f', '今度教えてください。', 'Lain kali tolong ajari saya.')],
         opts=['使い方が難しい', '速度が遅い', '画面が見にくい', '紙がよく詰まる'],
         why=['Benar. 使い方が難しくて、まだ慣れません: ia merasa cara pakainya sulit.',
              'Laki-laki justru bilang 前のより速い (lebih cepat dari yang lama).',
              'Laki-laki bilang 画面も見やすい; perempuan menyetujui dengan そうですね.',
              'Tidak ada yang menyebut kertas macet.'],
         tip='Setelah でも、 biasanya muncul pendapat sebenarnya si pembicara.'),
    dict(sect=2, intro='もんだい、に。', q='女の人は、どうして商品を返したいのですか。', qi='Mengapa perempuan itu ingin mengembalikan barang?',
         script=[('m', 'いらっしゃいませ。', 'Selamat datang.'),
                 ('f', 'このセーター、昨日買ったんですが、返品できますか。', 'Sweter ini saya beli kemarin; apakah bisa dikembalikan?'),
                 ('m', '何か問題がありましたか。', 'Apakah ada masalah?'),
                 ('f', '色が写真と違っていて。サイズは合っているんですけど。', 'Warnanya berbeda dari fotonya. Ukurannya sih pas.'),
                 ('m', 'レシートはお持ちですか。', 'Apakah Anda membawa struk?'),
                 ('f', 'はい。', 'Ya.')],
         opts=['色が思っていたのと違うから', 'サイズが合わないから', '値段が高いから', '傷があるから'],
         why=['Benar. 色が写真と違っていて: warna tidak sesuai dengan foto.',
              'Ia sendiri bilang サイズは合っている (ukuran pas).',
              'Harga tidak dibahas.',
              'Tidak disebut ada cacat atau goresan.'],
         tip='Waspadai kalimat sanggahan: サイズは合っているけど → ukuran bukan alasan.'),
    # ---------------------------------------------------------------- 問題3
    dict(sect=3, intro='もんだい、さん。話を聞いて、質問に答えてください。', q='この話は、何についての話ですか。', qi='Apa yang dibicarakan dalam cerita ini?',
         script=[('f', '皆さん、睡眠時間が短いと、仕事の効率が下がることはよく知られています。ところが最近の研究では、長く寝ればいいというわけではなく、毎日同じ時間に寝て起きるほうが大切だとわかってきました。週末に寝だめをしても、平日の疲れは取れにくいそうです。今日は、生活のリズムを整える簡単な方法を三つご紹介します。',
                  'Hadirin sekalian, sudah diketahui bahwa bila waktu tidur singkat, efisiensi kerja turun. Namun penelitian terbaru menunjukkan bahwa bukan berarti lebih baik tidur lama; tidur dan bangun pada jam yang sama setiap hari lebih penting. Walau tidur banyak di akhir pekan, kelelahan hari kerja sulit hilang. Hari ini saya perkenalkan tiga cara sederhana untuk mengatur ritme hidup.')],
         opts=['生活のリズムを整えることの大切さ', '睡眠時間を長くする方法', '週末の過ごし方', '仕事の効率を上げる機械'],
         why=['Benar. Inti pembicaraan: tidur-bangun pada jam yang sama (生活のリズム) lebih penting daripada tidur lama; di akhir ada tiga cara mengaturnya.',
              'Justru dikatakan 長く寝ればいいというわけではなく (tidak berarti tidur lama lebih baik).',
              'Akhir pekan hanya disinggung sebagai contoh (寝だめ), bukan topik utama.',
              'Tidak ada pembahasan mesin atau alat.'],
         tip='Topik utama biasanya ada pada kalimat ringkasan terakhir (今日は〜をご紹介します).'),
    dict(sect=3, intro='もんだい、さん。話を聞いて、質問に答えてください。', q='この話で、町の人たちはどう変わりましたか。', qi='Menurut cerita ini, bagaimana warga kota berubah?',
         script=[('m', '私の町では、去年からごみの出し方が変わりました。燃えるごみと燃えないごみのほかに、プラスチックを別に集めるようになったのです。最初は面倒だと言う人が多かったのですが、回収したプラスチックが新しい製品に生まれ変わることを知って、協力する人が増えてきました。今では、ごみの量が去年の三分の二になったそうです。',
                  'Di kota saya, sejak tahun lalu cara membuang sampah berubah. Selain sampah yang bisa dibakar dan tidak bisa dibakar, plastik mulai dikumpulkan terpisah. Awalnya banyak yang bilang merepotkan, tetapi setelah tahu plastik yang dikumpulkan terlahir kembali sebagai produk baru, orang yang mau bekerja sama bertambah. Kini jumlah sampah katanya menjadi dua pertiga dari tahun lalu.')],
         opts=['ごみの分け方に協力する人が増えた', 'ごみを出さなくなった', 'プラスチックを使う人が増えた', '町を出ていく人が増えた'],
         why=['Benar. 協力する人が増えてきました: makin banyak warga yang mau memilah sampah.',
              'Sampah berkurang menjadi dua pertiga, tetapi tidak berarti tidak dibuang sama sekali.',
              'Yang dibahas adalah mengumpulkan plastik secara terpisah, bukan memakainya lebih banyak.',
              'Tidak ada pembahasan soal orang meninggalkan kota.'],
         tip='Perhatikan kata perubahan: 増えてきました (makin bertambah sampai sekarang).'),
    dict(sect=3, intro='もんだい、さん。話を聞いて、質問に答えてください。', q='この人は、日本人についてどう思うようになりましたか。', qi='Bagaimana pandangan orang ini tentang orang Jepang sekarang?',
         script=[('f', '日本に来て一年になります。来る前は、日本人は静かで、あまり自分の意見を言わないと思っていました。でも、友達と話してみると、そうでもないことがわかりました。みんな、親しくなると冗談を言ったり、自分の考えをはっきり話したりします。もちろん、まだ文化の違いに戸惑うこともありますが、日本での生活は毎日が発見です。',
                  'Sudah setahun saya di Jepang. Sebelum datang, saya mengira orang Jepang pendiam dan jarang menyampaikan pendapat. Tetapi setelah mengobrol dengan teman, saya tahu tidak sepenuhnya begitu. Semua orang, begitu akrab, bercanda dan menyampaikan pikirannya dengan jelas. Tentu saja saya masih bingung dengan perbedaan budaya, tetapi hidup di Jepang penuh penemuan setiap hari.')],
         opts=['親しくなれば、自分の考えをはっきり言う', 'いつも静かで意見を言わない', '冗談が好きではない', '外国人とは話したがらない'],
         why=['Benar. 親しくなると冗談を言ったり、自分の考えをはっきり話したりします.',
              'Itu dugaan sebelum datang ke Jepang (来る前は), yang kemudian berubah.',
              'Justru dikatakan mereka bercanda jika sudah akrab.',
              'Tidak ada pernyataan seperti itu; ia malah berteman dan mengobrol.'],
         tip='Waspadai "dulu mengira X, ternyata tidak": jawaban adalah pandangan yang baru.'),
    # ---------------------------------------------------------------- 問題4
    dict(sect=4, intro='もんだい、よん。', q='友達の家に初めて遊びに行って、帰るとき、家の人になんと言いますか。', qi='Kamu pertama kali bermain ke rumah teman. Saat pulang, apa yang kamu katakan kepada keluarga temanmu?',
         script=[], opts=['お邪魔しました。', 'お待たせしました。', 'お疲れさまでした。'],
         why=['Benar. お邪魔しました dipakai saat pulang dari rumah orang lain (saat datang: お邪魔します).',
              'お待たせしました dipakai kalau membuat orang menunggu. ' + ex('遅くなって、お待たせしました。', 'Maaf terlambat, sudah membuat menunggu.'),
              'お疲れさまでした dipakai kepada rekan kerja yang selesai bekerja. ' + ex('今日はお疲れさまでした。', 'Terima kasih atas kerja kerasnya hari ini.')],
         tip='お邪魔します (masuk) ↔ お邪魔しました (pulang).'),
    dict(sect=4, intro='もんだい、よん。', q='同じ会社の人が重そうな荷物を持っています。手伝いたいとき、なんと言いますか。', qi='Rekan sekantor membawa barang yang tampak berat. Apa yang kamu katakan jika ingin membantu?',
         script=[], opts=['手伝いましょうか。', '手伝ってくださいませんか。', '手伝わなければなりませんか。'],
         why=['Benar. 〜ましょうか = menawarkan bantuan.',
              '手伝ってくださいませんか berarti meminta orang lain membantu kita. ' + ex('すみません、手伝ってくださいませんか。', 'Maaf, maukah Anda membantu saya?'),
              '手伝わなければなりませんか = "Apakah saya harus membantu?", bukan penawaran. ' + ex('明日も来なければなりませんか。', 'Apakah besok saya harus datang juga?')],
         tip='Menawarkan bantuan: 〜ましょうか. Meminta bantuan: 〜てくださいませんか.'),
    dict(sect=4, intro='もんだい、よん。', q='先輩に仕事で困っていることを相談したいとき、なんと言いますか。', qi='Kamu ingin berkonsultasi kepada senior tentang kesulitan dalam pekerjaan. Apa yang kamu katakan?',
         script=[], opts=['ちょっとご相談したいことがあるのですが。', 'ちょっと相談させてもらいました。', 'ちょっとご相談なさってください。'],
         why=['Benar. ご相談したいことがあるのですが adalah kalimat pembuka sopan untuk berkonsultasi.',
              'させてもらいました adalah bentuk lampau ("sudah berkonsultasi"), bukan pembuka. ' + ex('昨日、先生に相談させてもらいました。', 'Kemarin aku sudah berkonsultasi dengan guru.'),
              'なさってください menyuruh lawan bicara berkonsultasi; arahnya terbalik. ' + ex('どうぞ、ご覧なさってください。', 'Silakan Anda lihat.')],
         tip='Pembuka sopan: 〜たいことがあるのですが。'),
    # ---------------------------------------------------------------- 問題5
    dict(sect=5, intro='もんだい、ご、ひとつ聞いて、いちばんいい返事を選んでください。', q='いちばんいい返事を選んでください。', qi='Pilih balasan terbaik untuk ucapan berikut.',
         script=[('m', '山田さん、そのかばん、新しいですね。', 'Yamada, tas itu baru ya.')],
         opts=['ええ、先週買ったばかりなんです。', 'ええ、古くなったので捨てます。', 'いいえ、かばんはありませんでした。'],
         why=['Benar. 買ったばかり = baru saja membeli; cocok untuk menanggapi "tasnya baru".',
              'Bertentangan: tasnya baru, bukan sudah tua. ' + ex('この靴は古くなったので捨てます。', 'Sepatu ini sudah tua jadi akan kubuang.'),
              'Tidak nyambung; ia menyangkal keberadaan tas. ' + ex('かばんの中に本があります。', 'Di dalam tas ada buku.')],
         tip='〜たばかり = baru saja melakukan sesuatu.'),
    dict(sect=5, intro='もんだい、ご、ひとつ聞いて、いちばんいい返事を選んでください。', q='いちばんいい返事を選んでください。', qi='Pilih balasan terbaik.',
         script=[('f', '明日の打ち合わせ、三時からでもよろしいでしょうか。', 'Apakah rapat koordinasi besok boleh mulai jam tiga?')],
         opts=['はい、大丈夫です。', 'はい、三時に終わります。', 'いえ、どういたしまして。'],
         why=['Benar. 〜でもよろしいでしょうか meminta persetujuan; jawaban ya adalah 大丈夫です.',
              'Ia ditanya jam mulai, bukan jam selesai. ' + ex('会議は五時に終わります。', 'Rapat selesai jam lima.'),
              'どういたしまして dipakai membalas ucapan terima kasih. ' + ex('ありがとう。いえ、どういたしまして。', 'Terima kasih. Sama-sama.')],
         tip='Permintaan persetujuan → jawaban izin: 大丈夫です / かまいません / お願いします。'),
    dict(sect=5, intro='もんだい、ご、ひとつ聞いて、いちばんいい返事を選んでください。', q='いちばんいい返事を選んでください。', qi='Pilih balasan terbaik.',
         script=[('m', '体の調子が悪そうですね。今日は早く帰ったらどうですか。', 'Kondisi tubuhmu tampak buruk. Bagaimana kalau hari ini pulang lebih awal?')],
         opts=['ありがとうございます。そうさせていただきます。', 'はい、早く帰ったことがありません。', 'いいえ、早く帰ってはいけません。'],
         why=['Benar. 〜たらどうですか = saran; dijawab menerima dengan sopan: そうさせていただきます.',
              '早く帰ったことがありません = belum pernah pulang lebih awal, tidak nyambung dengan saran. ' + ex('北海道へ行ったことがありません。', 'Aku belum pernah ke Hokkaido.'),
              'Ia menolak dengan aneh: melarang dirinya sendiri pulang padahal sedang sakit. ' + ex('ここで写真を撮ってはいけません。', 'Tidak boleh memotret di sini.')],
         tip='〜たらどうですか → balasan: そうします / ありがとうございます。'),
    dict(sect=5, intro='もんだい、ご、ひとつ聞いて、いちばんいい返事を選んでください。', q='いちばんいい返事を選んでください。', qi='Pilih balasan terbaik.',
         script=[('f', 'お待たせしてしまって、申し訳ありません。', 'Mohon maaf telah membuat Anda menunggu.')],
         opts=['いいえ、私も今来たところです。', 'はい、お待ちください。', 'ええ、待たせていただきます。'],
         why=['Benar. Menanggapi permintaan maaf karena membuat menunggu: いいえ、今来たところです.',
              'お待ちください = "silakan tunggu", dipakai oleh pihak yang meminta orang menunggu. ' + ex('少々お待ちください。', 'Mohon tunggu sebentar.'),
              '待たせていただきます terdengar seperti "saya akan menunggu"; tidak cocok sebagai balasan. ' + ex('ここで待たせていただきます。', 'Saya akan menunggu di sini.')],
         tip='今〜たところです = baru saja; cara menenangkan orang yang minta maaf karena telat.'),
]


def audio_html(i):
    f = 't3-ch%02d.mp3' % (i + 1)
    return ('<span style="display:block;margin:0 0 10px"><b lang="id">Audio soal %d</b><audio controls preload="metadata" src="audio/%s" style="display:block;width:100%%;margin:6px 0 2px"></audio>'
            '<a class="dl" href="audio/%s" download>Unduh mp3</a></span>') % (i + 1, f, f)


def transcript(it):
    h = '<span style="display:block;margin-top:8px"><b lang="id">Transkrip</b></span>'
    for spk, jp, tr in it['script']:
        lab = {'f': '女', 'm': '男'}[spk]
        h += '<span style="display:block;margin:4px 0" class="exl">%s %s<span class="ir tr" lang="id" style="display:block">%s</span></span>' % (lab, J(jp), tr)
    if not it['script']:
        pass
    return h


def choukai():
    by = {}
    for i, it in enumerate(ITEMS):
        q = audio_html(i) + '<div lang="ja">%s</div>%s' % (J(it['q']), TR(it['qi']))
        opts = G(*it['opts'])
        tip = it['tip']
        if it['script']:
            tip += transcript(it)
        else:
            tip += '<span style="display:block;margin-top:8px"><b lang="id">Teks audio</b></span><span style="display:block;margin:4px 0">%s</span>' % J(it['q'])
            for n, o in enumerate(it['opts']):
                tip += '<span style="display:block;margin:4px 0">%d. %s</span>' % (n + 1, J(o))
        by.setdefault(it['sect'], []).append(mq(q, opts, 0, it['why'], tip))
    blocks = []
    for s in sorted(by):
        blocks.append(dict(t='mcq', title=SECT[s][0] + ' (%d soal)' % len(by[s]), instr=SECT[s][1] + ' Putar audio tiap soal (idealnya sekali saja, seperti ujian); pertanyaan dan pilihan juga tertulis di layar. Transkrip muncul di pembahasan setelah menjawab.', qs=by[s]))
    return blocks


def TR(t): return '<div class="ir tr" lang="id">%s</div>' % t


if __name__ == '__main__':
    b = choukai()
    print([len(x['qs']) for x in b], len(json.dumps(b, ensure_ascii=False)))
