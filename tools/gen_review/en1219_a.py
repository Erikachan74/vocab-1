"""Bagian Listening dan Reading untuk review-12 (Inggris B2, Sabtu 19 Des 2026)."""
import html
from bs4 import BeautifulSoup
from en1219_lib import *

# ---------------------------------------------------------------- Listening
PG24 = '../../listening-24/2026-12/listening-24_senin_14_12_2026.html'
PG28 = '../../listening-28/2026-12/listening-28_rabu_16_12_2026.html'
PG32 = '../../listening-32/2026-12/listening-32_jumat_18_12_2026.html'
LA = {
    'a': ('Senin 14 Des · Listening 24 · Cerita 2: The teacher in the car park', 'listening-24/2026-12/audio/l24-en-s2.mp3', 'r12-l24-en-s2.mp3', PG24),
    'b': ('Rabu 16 Des · Listening 28 · Cerita 3: A sceptic and the credit union', 'listening-28/2026-12/audio/l28-en-s3.mp3', 'r12-l28-en-s3.mp3', PG28),
    'c': ('Rabu 16 Des · Listening 28 · Dialog 4: tagihan pemanas yang melonjak', 'listening-28/2026-12/audio/l28-en-d4.mp3', 'r12-l28-en-d4.mp3', PG28),
    'd': ('Jumat 18 Des · Listening 32 · Cerita 3: The 6:42 to the city', 'listening-32/2026-12/audio/l32-en-s3.mp3', 'r12-l32-en-s3.mp3', PG32),
    'e': ('Jumat 18 Des · Listening 32 · Klip 4: biaya izin parkir yang naik', 'listening-32/2026-12/audio/l32-en-c4.mp3', 'r12-l32-en-c4.mp3', PG32),
}


def aud(k):
    lab, src, dst, page = LA[k]
    a = copy_audio(ROOT + '/' + src, dst)
    return ('<span style="display:block;margin:0 0 10px"><b lang="id">%s</b><audio controls preload="metadata" src="%s" style="display:block;width:100%%;margin:6px 0 2px"></audio>'
            '<a class="dl" href="%s" download lang="id">Unduh mp3</a> · <a href="%s" lang="id">transkrip di kelas aslinya</a></span>') % (lab, a, a, page)


def transcript_sec(key, prefix):
    s = BeautifulSoup(open(CLASSES[key], encoding='utf-8').read(), 'html.parser')
    for h in s.select('.shared h4'):
        if h.get_text(strip=True).startswith(prefix):
            return '<h4 lang="id" style="margin:14px 0 6px">%s · %s</h4>%s' % (key.replace('L', 'Listening '), h.get_text(' ', strip=True), str(h.find_next_sibling('div')))
    raise KeyError(prefix)


def listening():
    qs = []
    qs.append(mcq(aud('a') + '<b>Cerita 2.</b> How did Tom feel when he learned that the history department had managed without him?',
        ['Hurt at first, but then relieved of a heavy burden.',
         'Proud that the school had found a good replacement.',
         'Angry that the head teacher had not asked his permission.',
         'Worried that he would not be allowed to return.'],
        ['Benar (tersurat). Tom mengaku hal itu “stung at first” (menyakitkan pada mulanya), tetapi juga “lifted a weight that he had been carrying for years”. Contoh: “It hurt to be replaced so easily, yet it was a relief.” = Rasanya menyakitkan diganti begitu mudah, tetapi juga melegakan.',
         'Tidak ada kebanggaan atas guru pengganti; ia justru merasa tersengat. Contoh: “She was proud that her team had coped without her.” = Dia bangga timnya bisa berjalan tanpa dirinya.',
         'Kemarahan tidak disebut; sekolah hanya mengambil guru sementara karena ia sakit. Contoh: “He was angry that nobody had consulted him.” = Dia marah karena tidak ada yang bertanya padanya.',
         'Ia kembali pada bulan April secara bertahap (tiga hari seminggu), jadi kekhawatiran tak boleh kembali tidak ada. Contoh: “She feared she might lose her job.” = Dia takut kehilangan pekerjaannya.'],
        'Soal “How did he feel” biasanya dijawab oleh kata perasaan yang eksplisit. Awas jawaban yang hanya separuh benar: perasaan Tom berubah dari “stung” menjadi lega.'))
    qs.append(mcq(aud('b') + '<b>Cerita 3.</b> What made Grace Mensah realise that her biscuit tin was not as safe as she had thought?',
        ['The same amount of cash bought less every year, and it would not cover her granddaughter’s textbooks.',
         'A thief had found the tin at the back of the cupboard.',
         'The banking crisis had made her lose some of her savings.',
         'Her neighbour had told her that the tin was a bad idea.'],
        ['Benar (tersirat). Cerita menyebut uang yang sama “bought noticeably less bread every year”, dan ketika dihitung, uang itu tak cukup untuk buku cucunya. Itu menyiratkan inflasi menggerus nilai uang tunai. Contoh: “Inflation has eroded the value of her savings.” = Inflasi telah mengikis nilai tabungannya.',
         'Tidak ada pencurian; tin itu aman di lemari. Contoh: “A burglar took everything from the cupboard.” = Seorang pencuri mengambil semuanya dari lemari.',
         'Ia hanya menonton krisis perbankan di televisi dan merasa puas karena uangnya aman dari pasar; ia tidak kehilangan tabungan. Contoh: “He lost money in the stock market.” = Dia kehilangan uang di pasar saham.',
         'Tetangga hanya memperkenalkan credit union setelah Grace menyadari masalahnya; tetangga tidak berkata bahwa tin itu ide buruk. Contoh: “A neighbour recommended the local credit union.” = Seorang tetangga merekomendasikan credit union setempat.'],
        'Soal tersirat sering menuntut kamu menghubungkan dua detail: “bought less bread” + “would not cover the textbooks” = nilai uang yang tergerus.'))
    qs.append(mcq(aud('c') + '<b>Dialog 4.</b> Why does the man finally agree to pay sixty per cent of the heating bill?',
        ['He uses the heating more because he is at home during the day.',
         'He earns more money than the woman does.',
         'He is the one who is going to speak to the landlord.',
         'He thinks that the bill has gone up too much.'],
        ['Benar (tersirat). Wanita berkata ia di kantor sepanjang hari sementara pria bekerja di rumah dengan radiator menyala; pria lalu berkata “I can hardly argue”. Jadi ia memakai lebih banyak pemanas. Contoh: “You use more power, so you should pay more.” = Kamu memakai lebih banyak listrik, jadi kamu yang membayar lebih.',
         'Penghasilan tidak dibahas. Contoh: “I earn more, so I’ll pay more.” = Aku berpenghasilan lebih besar, jadi aku bayar lebih.',
         'Tidak ada pembicaraan dengan pemilik rumah. Contoh: “I’ll phone the landlord about the heating.” = Aku akan menelepon pemilik rumah soal pemanas.',
         'Memang tagihan naik empat puluh persen, tetapi itu alasan mereka membahas pembagian, bukan alasan pria setuju membayar lebih besar. Contoh: “The bill has gone up by forty per cent.” = Tagihannya naik empat puluh persen.'],
        '“I can hardly argue” = hampir tidak bisa membantah, artinya ia mengakui alasan lawan bicara. Cari alasan yang ia akui (bukan sekadar latar belakang percakapan).'))
    qs.append(mcq(aud('d') + '<b>Cerita 3.</b> What did Hannah’s calculation on the napkin leave out?',
        ['The cost of Tom’s season ticket to the city.',
         'The higher price of food in a market town.',
         'The cost of repairing the new house.',
         'The money they would pay in council tax.'],
        ['Benar (tersurat). “What the napkin did not show was the season ticket, which costs four thousand eight hundred pounds a year.” Tiket langganan itu empat ratus pound sebulan, hampir menghabiskan penghematan lima ratus pound. Contoh: “The calculation ignored the cost of commuting.” = Perhitungan itu mengabaikan biaya perjalanan pulang-pergi.',
         'Harga makanan tidak disebut. Contoh: “Food was dearer in the small town.” = Makanan lebih mahal di kota kecil itu.',
         'Biaya perbaikan rumah tidak disebut sama sekali. Contoh: “The roof needed repairing.” = Atapnya perlu diperbaiki.',
         'Pajak daerah tidak disebut. Contoh: “They forgot about council tax.” = Mereka lupa soal pajak daerah.'],
        'Kata “did not show” menunjuk pada informasi yang hilang; cari benda yang disebut tepat sesudahnya (the season ticket).'))
    qs.append(mcq(aud('e') + '<b>Klip 4.</b> What does the man mean by “I wonder who this street is for these days”?',
        ['The rising costs are driving long-term residents out of the neighbourhood.',
         'He is not sure which of the streets is open to cars.',
         'He wants the council to allow more people to park.',
         'He is asking for the name of a new neighbour.'],
        ['Benar (tersirat). Ia menyebut “half our old neighbours have already sold up”, lalu bertanya untuk siapa jalan itu sekarang. Maksudnya biaya yang naik mengusir penghuni lama (gejala gentrifikasi). Contoh: “Rents keep rising, so the old families have had to leave.” = Sewa terus naik, jadi keluarga lama harus pergi.',
         'Pertanyaan itu retoris, bukan tentang jalan yang boleh dilalui mobil. Contoh: “Which street is open to cars?” = Jalan mana yang boleh dilalui mobil?',
         'Ia tidak meminta lebih banyak tempat parkir; ia mengeluh soal biaya. Contoh: “We need more parking spaces.” = Kita butuh lebih banyak tempat parkir.',
         'Tidak ada tetangga baru yang ditanyakan namanya. Contoh: “I wonder who lives next door now.” = Aku penasaran siapa yang tinggal di sebelah sekarang.'],
        'Pertanyaan retoris menyiratkan kritik. Hubungkan dengan kalimat sebelumnya (neighbours sold up, permit price doubled).'))
    intro = ('<h3 lang="id">Listening: 5 audio dari kelas Senin, Rabu, dan Jumat</h3>'
             '<p class="instr" lang="id">Audio dipakai ulang dari Listening 24, 28, dan 32 (cerita, dialog singkat, dan klip pendek), tetapi pertanyaannya BARU. Putar audio di tiap soal (boleh diulang), jawab, lalu baca transkrip di bawah. Pertanyaan tidak dibacakan: cukup baca di layar.</p>')
    tr = ('<h3 lang="id">Transkrip dan terjemahan</h3><p class="instr" lang="id">Baca setelah semua soal dijawab. Terjemahan bisa dimatikan dengan tombol di atas.</p>' +
          transcript_sec('L24', 'Cerita 2') + transcript_sec('L28', 'Cerita 3') + transcript_sec('L28', 'Dialog 4') +
          transcript_sec('L32', 'Cerita 3') + transcript_sec('L32', 'Klip 4'))
    return {'id': 'listening', 'label': '1 · Listening', 'blocks': [
        {'t': 'html', 'html': intro},
        {'t': 'mcq', 'title': 'Listening: 5 soal (3 cerita, 1 dialog, 1 klip; tersurat dan tersirat)', 'instr': 'Pilih satu jawaban. Pembahasan muncul setelah menjawab.', 'qs': qs},
        {'t': 'html', 'html': tr}]}


# ---------------------------------------------------------------- Reading
READING = [
    'When Elena Rhys left Cardiff for the Welsh market town of Llanwen three years ago, she assumed that she was escaping the pressures of the city. A freelance translator, she could work from anywhere, and a four-bedroom cottage cost less than half what she would have paid for a modest flat near her old office. “I thought I had found the perfect compromise,” she says. “Hardly had I unpacked when I realised that half the street had had the same idea.” She was right: the town’s population of 4,200 has risen by almost a fifth since the pandemic, and most of the newcomers work remotely for firms based hundreds of miles away.',
    'The benefits have been visible. The high street, which was dotted with empty shops in 2019, now has a bakery, two cafés and a bookshop whose owner says that weekday trade has doubled. Numbers at the primary school, which had been falling for years, have stabilised, and the council has been able to keep the library open. Yet the same newcomers who rescued these businesses have also pushed up the price of the homes around them. The average house in Llanwen now costs eleven times the local annual wage, compared with six times a decade ago. Young people who grew up in the town, many of whom work in the new cafés, increasingly find themselves unable to stay.',
    'The council’s response has been unusual. Rather than trying to discourage incomers, it converted the old post office into a co-working hub, which remote workers can rent for eight pounds a day. The income pays for a scheme that helps first-time buyers from the town, chosen from a waiting list, to save a deposit. Councillor Gareth Pugh, who proposed the idea, admits that it is modest. “We can help about twelve households a year,” he says. “There are three hundred on the list. But it is a start, and the people paying for it are the people who have gained most.”',
    'Not everyone is convinced. Some long-term residents argue that the hub merely lets remote workers feel better about themselves, while the root of the problem, a shortage of homes, remains untouched. A planning application for thirty affordable houses on the edge of the town was rejected last year after neighbours, several of whom had arrived only recently, complained that it would spoil their views. Pugh does not deny the irony. “Having moved here to enjoy the countryside, some people are understandably reluctant to see it built on,” he says. “But if the town is to remain a community rather than a collection of weekend retreats, something has to give.”',
    'Researchers who have studied similar places in Scotland and Portugal say that Llanwen’s experience is far from unique. A report published last spring found that small towns attracting remote workers tend to pass through three stages: rapid growth, rising prices and, eventually, a struggle to retain the people who give a place its character. What is less certain is whether schemes like the hub can break that pattern. Elena, for one, has begun to question her own role. “I came for a slower life,” she says. “I never imagined that by doing so I might be making it impossible for someone else to have one.” She now volunteers on the council’s housing panel, although she admits that she would rather not need to be there at all.',
]
READING_ID = [
    'Ketika Elena Rhys meninggalkan Cardiff menuju kota pasar Llanwen di Wales tiga tahun lalu, ia mengira sedang lepas dari tekanan kota besar. Sebagai penerjemah lepas, ia bisa bekerja dari mana saja, dan sebuah pondok berkamar empat harganya kurang dari separuh yang harus ia bayar untuk flat sederhana dekat kantor lamanya. “Kupikir aku telah menemukan kompromi yang sempurna,” katanya. “Baru saja aku selesai membongkar barang ketika aku sadar bahwa separuh jalanan ini punya gagasan yang sama.” Ia benar: penduduk kota yang berjumlah 4.200 jiwa itu naik hampir seperlima sejak pandemi, dan sebagian besar pendatang bekerja jarak jauh untuk perusahaan yang berkantor ratusan mil jauhnya.',
    'Manfaatnya terlihat jelas. Jalan utama, yang dipenuhi toko kosong pada 2019, kini punya toko roti, dua kafe, dan toko buku yang pemiliknya mengatakan penjualan hari kerja berlipat dua. Jumlah murid sekolah dasar, yang turun selama bertahun-tahun, telah stabil, dan dewan kota bisa mempertahankan perpustakaan tetap buka. Namun para pendatang yang sama yang menyelamatkan usaha-usaha itu juga menaikkan harga rumah di sekitarnya. Rumah rata-rata di Llanwen kini berharga sebelas kali upah tahunan setempat, dibandingkan enam kali sepuluh tahun lalu. Anak muda yang tumbuh di kota itu, banyak di antaranya bekerja di kafe-kafe baru, makin sering mendapati dirinya tak sanggup bertahan.',
    'Tanggapan dewan kota tidak lazim. Alih-alih mencoba mengecilkan hati para pendatang, mereka mengubah kantor pos lama menjadi pusat kerja bersama yang bisa disewa pekerja jarak jauh seharga delapan pound sehari. Pendapatannya membiayai program yang membantu pembeli rumah pertama dari kota itu, yang dipilih dari daftar tunggu, untuk menabung uang muka. Anggota dewan Gareth Pugh, yang mengusulkan gagasan itu, mengakui bahwa program ini kecil. “Kami bisa membantu sekitar dua belas rumah tangga setahun,” katanya. “Ada tiga ratus di daftar. Tetapi ini awal, dan yang membiayainya adalah orang-orang yang paling diuntungkan.”',
    'Tidak semua orang yakin. Sebagian warga lama berpendapat pusat itu hanya membuat pekerja jarak jauh merasa lebih baik tentang dirinya, sementara akar masalahnya, kekurangan rumah, tidak tersentuh. Pengajuan izin pembangunan tiga puluh rumah terjangkau di pinggir kota ditolak tahun lalu setelah para tetangga, beberapa di antaranya baru pindah, mengeluh bahwa itu akan merusak pemandangan mereka. Pugh tidak menyangkal ironi itu. “Karena pindah ke sini untuk menikmati pedesaan, sebagian orang wajar enggan melihatnya dibangun,” katanya. “Tetapi bila kota ini mau tetap menjadi komunitas, bukan kumpulan tempat peristirahatan akhir pekan, ada yang harus mengalah.”',
    'Para peneliti yang mempelajari tempat serupa di Skotlandia dan Portugal mengatakan pengalaman Llanwen jauh dari unik. Laporan yang terbit musim semi lalu menemukan bahwa kota kecil yang menarik pekerja jarak jauh cenderung melewati tiga tahap: pertumbuhan pesat, harga yang naik, dan akhirnya kesulitan mempertahankan orang-orang yang memberi karakter pada suatu tempat. Yang kurang pasti adalah apakah program seperti pusat kerja itu dapat memutus pola tersebut. Elena, misalnya, mulai mempertanyakan perannya sendiri. “Aku datang untuk hidup lebih pelan,” katanya. “Tak pernah kubayangkan bahwa dengan begitu aku bisa membuat orang lain mustahil punya hidup seperti itu.” Kini ia menjadi sukarelawan di panel perumahan dewan kota, meski ia mengaku lebih suka tidak perlu berada di sana sama sekali.',
]


def reading():
    ps = ''.join('<p lang="en"><b>[%d]</b> %s</p><p class="ir tr" lang="id">%s</p>' % (i + 1, html.escape(p, quote=False), t) for i, (p, t) in enumerate(zip(READING, READING_ID)))
    wc = sum(len(p.split()) for p in READING)
    intro = ('<h3 lang="id">Reading: The town that remote work rebuilt (and priced out)</h3><p class="instr" lang="id">Baca teks (%d kata), lalu jawab 8 soal. Tema gabungan pekan ini: kerja jarak jauh, biaya hidup, dan perumahan. Teks, tokoh, dan datanya dibuat sendiri untuk latihan (kota, laporan, dan tokoh di dalamnya fiktif). Terjemahan Indonesia ada di bawah tiap paragraf dan bisa dimatikan dengan tombol di atas.</p>' % wc) + ps
    TFNG = ['True', 'False', 'Not Given']

    def tf(q, ans, why, tip):
        return dict(q=q, opts=list(TFNG), ans=ans, why=why, tip=tip)
    qs = [
        mcq('<b>Paragraph 1.</b> Why did Elena choose to move to Llanwen?',
            ['She could keep her freelance work and afford a much larger home.',
             'Her employer had moved its office to the town.',
             'She wanted to be closer to her family in Wales.',
             'The town offered better job opportunities for translators.'],
            ['Benar. Ia penerjemah lepas yang bisa bekerja dari mana saja, dan pondok berkamar empat harganya kurang dari separuh flat sederhana di dekat kantor lamanya. Contoh: “Working freelance, he could afford a bigger house in the countryside.” = Sebagai pekerja lepas, ia mampu membeli rumah yang lebih besar di pedesaan.',
             'Ia freelance, jadi tidak ada majikan yang pindah kantor. Contoh: “The firm relocated its headquarters to Leeds.” = Perusahaan itu memindahkan kantor pusatnya ke Leeds.',
             'Keluarga tidak disebut sama sekali. Contoh: “She moved to be near her parents.” = Dia pindah agar dekat dengan orang tuanya.',
             'Peluang kerja setempat tidak dibahas; justru pekerjaannya tidak terikat tempat. Contoh: “The town needs more translators.” = Kota itu membutuhkan lebih banyak penerjemah.'],
            'Soal “Why did she …” dijawab dengan alasan eksplisit di awal teks: “could work from anywhere” + “cost less than half”.'),
        mcq('<b>Paragraph 1.</b> What does Elena mean by “half the street had had the same idea”?',
            ['Many other people had also moved to the town, so it was not as peaceful as she expected.',
             'Half of her neighbours were planning to sell their houses.',
             'Most people on the street had also decided to become translators.',
             'The street was about to be rebuilt by the council.'],
            ['Benar (tersirat). Ia membayangkan kota yang tenang, tetapi sesudah pindah ia sadar banyak orang lain membuat keputusan yang sama; teks lalu menyebut penduduk naik hampir seperlima. Contoh: “Everyone seems to have had the same idea as us.” = Rupanya semua orang punya gagasan yang sama dengan kita.',
             'Teks tidak menyebut tetangga akan menjual rumah. Contoh: “Half the street is for sale.” = Separuh jalan itu dijual.',
             'Pekerjaan tetangga tidak disebut; yang sama adalah gagasan untuk pindah dan bekerja jarak jauh. Contoh: “They all became teachers.” = Mereka semua menjadi guru.',
             'Tidak ada rencana pembangunan ulang jalan di paragraf ini. Contoh: “The street will be rebuilt next year.” = Jalan itu akan dibangun ulang tahun depan.'],
            '“had the same idea” adalah ungkapan kiasan: kesamaan keputusan, bukan kesamaan profesi atau rencana lain.'),
        tf('<b>True / False / Not Given.</b> The number of pupils at Llanwen’s primary school has started to rise again.', 1,
           ['Bukan True: teks tidak mengatakan angka murid naik.',
            'Benar. Paragraf 2: jumlah murid yang tadinya terus turun “have stabilised” (menjadi stabil), bukan naik lagi. Contoh: “Prices have levelled off” tidak sama dengan “prices have risen”.',
            'Bukan Not Given: teks membahas jumlah murid dan menyebut statusnya (stabil).'],
           'False = teks memuat informasinya, tetapi bertentangan. “Stabilised” berarti berhenti turun dan tetap, bukan meningkat.'),
        tf('<b>True / False / Not Given.</b> House prices in Llanwen have risen faster than local wages over the past ten years.', 0,
           ['Benar. Rumah rata-rata kini berharga sebelas kali upah tahunan, dibandingkan enam kali sepuluh tahun lalu; rasio itu hanya bisa naik bila harga naik lebih cepat daripada upah. Contoh: “Rents have outpaced wages for a decade.” = Sewa tumbuh lebih cepat daripada upah selama satu dekade.',
            'Bukan False: tidak ada informasi yang membantah, justru angka mendukung.',
            'Bukan Not Given: teks memberi dua angka perbandingan yang menjawabnya.'],
           'Bandingkan dua rasio (6× → 11×). Rasio yang naik berarti pembilang (harga) tumbuh lebih cepat daripada penyebut (upah).'),
        tf('<b>True / False / Not Given.</b> The council plans to open a second co-working hub next year.', 2,
           ['Bukan True: tidak ada kalimat yang menyatakannya.',
            'Bukan False: tidak ada kalimat yang membantahnya.',
            'Benar. Teks hanya menyebut satu pusat kerja bersama (bekas kantor pos) dan tarifnya; rencana pusat kedua tidak disebut. Contoh: “The council will expand the scheme” akan menjadi informasi baru yang tidak ada di teks.'],
           'Not Given = teks tidak membahas hal itu sama sekali. Jangan menebak dari “wajar saja bila diperluas”.'),
        mcq('<b>Paragraph 3.</b> What is Councillor Pugh’s attitude towards the scheme?',
            ['Realistic: he admits its limits but defends it as a first step.',
             'Confident: he believes that it will solve the housing shortage.',
             'Defensive: he blames the residents who oppose it.',
             'Indifferent: he sees it as a small matter for the council.'],
            ['Benar. Ia mengakui program itu “modest” (hanya 12 rumah tangga dari 300), tetapi menyebutnya “a start” dan menunjuk siapa yang membiayainya. Contoh: “It is not perfect, but it is a start.” = Belum sempurna, tetapi ini awal.',
             'Ia tidak yakin akan menyelesaikan masalah; ia sendiri menyebut jumlahnya kecil. Contoh: “This will end the shortage.” = Ini akan mengakhiri kekurangan rumah.',
             'Tidak ada tanda ia menyalahkan warga di paragraf ini. Contoh: “It is the residents’ fault.” = Ini salah warga.',
             'Ia yang mengusulkannya dan membela program itu, jadi bukan acuh tak acuh. Contoh: “I do not mind either way.” = Aku tidak peduli salah satunya.'],
            'Soal “attitude” menilai nada kutipan: mengakui keterbatasan + menyebut “a start” = realistis.'),
        mcq('<b>Paragraph 4.</b> What irony does Pugh point out?',
            ['People who came for the countryside oppose the new homes that local families need.',
             'The council has rejected the very houses that it asked developers to build.',
             'Weekend visitors spend more than the people who live in the town all year.',
             'Remote workers complain about the hub that they have to pay for.'],
            ['Benar. Beberapa tetangga yang baru datang menolak tiga puluh rumah terjangkau karena merusak pemandangan, padahal mereka pindah untuk menikmati pedesaan; kata Pugh “having moved here to enjoy the countryside, some people are understandably reluctant …”. Contoh: “Those who moved for peace now object to any new building.” = Mereka yang pindah demi ketenangan kini menolak pembangunan apa pun.',
             'Dewan tidak menolak rumah itu; permohonan ditolak setelah keluhan tetangga. Contoh: “The council turned down its own plan.” = Dewan menolak rencananya sendiri.',
             'Pengeluaran pengunjung akhir pekan tidak dibahas. Contoh: “Visitors spend more than locals.” = Pengunjung membelanjakan lebih banyak daripada warga.',
             'Tidak ada keluhan pekerja jarak jauh tentang tarif pusat. Contoh: “Users complain about the daily fee.” = Para pengguna mengeluh soal tarif harian.'],
            'Ironi = hasil yang berlawanan dengan harapan. Tanyakan: siapa menolak apa, dan mengapa itu bertentangan dengan alasan mereka datang?'),
        mcq('<b>Vocabulary in context.</b> In paragraph 5, “retain” is closest in meaning to …',
            ['keep', 'attract', 'replace', 'forget'],
            ['Benar. Retain = mempertahankan, tetap memiliki. Contoh: “The firm struggles to retain its best staff.” = Perusahaan itu kesulitan mempertahankan staf terbaiknya.',
             'Attract = menarik datang; kalimat itu berbicara tentang orang yang sudah ada dan terancam pergi. Contoh: “The festival attracts thousands of visitors.” = Festival itu menarik ribuan pengunjung.',
             'Replace = menggantikan; tidak cocok dengan “struggle to … the people who give a place its character”. Contoh: “They replaced the old windows.” = Mereka mengganti jendela lama.',
             'Forget = melupakan; maknanya tidak berkaitan. Contoh: “She forgot her keys.” = Dia lupa kuncinya.'],
            'Ganti kata itu dengan tiap opsi: “a struggle to ___ the people who give a place its character” → keep.'),
    ]
    return {'id': 'reading', 'label': '2 · Reading', 'blocks': [
        {'t': 'html', 'html': intro},
        {'t': 'mcq', 'title': 'Reading: 8 soal (multiple choice, True/False/Not Given, writer’s attitude, vocabulary in context)', 'instr': 'Pilih satu jawaban. Pada True/False/Not Given, pembahasan menjelaskan apa persisnya yang dikatakan atau tidak dikatakan teks.', 'qs': qs}]}, wc
