# -*- coding: utf-8 -*-
"""Data Listening 18 bagian B (5 dialog x 1 soal), bagian C (5 klip x 1 soal), grammar, vocab."""
from en1209_qlib import Q

DIALOGS = []

DIALOGS.append(dict(id='d1', title='Dialog 1: At the tourist office', topic='Waktu terbaik mengunjungi kastil',
 intro='Dialogue one.',
 lines=[('m', "Good morning. We’re hoping to visit the castle this afternoon. Is it very crowded?", "Selamat pagi. Kami berharap mengunjungi kastil sore ini. Apakah sangat ramai?"),
        ('f', "Between eleven and three it’s packed, I’m afraid, because that’s when the coach tours arrive. If you can wait until after four, it’s much quieter, and the gardens stay open until seven.", "Antara pukul sebelas dan tiga sangat penuh, sayangnya, karena saat itulah bus wisata tiba. Kalau Anda bisa menunggu sampai lewat pukul empat, jauh lebih sepi, dan tamannya buka sampai pukul tujuh."),
        ('m', "After four it is, then.", "Kalau begitu lewat pukul empat.")],
 q=Q("When does the woman recommend visiting the castle?", 'tersurat: waktu yang disarankan',
  "After four o’clock.",
  [("Before eleven in the morning.", "Pagi sebelum pukul sebelas tidak disebut. Contoh: “The museum is quiet before ten.” = Museum itu sepi sebelum pukul sepuluh."),
   ("Between eleven and three.", "Itulah jam paling ramai karena bus wisata. Contoh: “The beach is packed at noon.” = Pantai itu penuh sesak saat tengah hari."),
   ("At seven in the evening.", "Pukul tujuh hanyalah jam tutup taman. Contoh: “The gardens close at seven.” = Taman tutup pukul tujuh.")],
  "Petugas berkata “If you can wait until after four, it’s much quieter.” = tunggu sampai lewat pukul empat, jauh lebih sepi; pria itu menyetujui (“After four it is”).",
  [("It’s much quieter after lunch.", "Jauh lebih sepi setelah makan siang."), ("The gardens stay open until seven.", "Taman buka sampai pukul tujuh.")],
  ["packed = penuh sesak; coach tour = rombongan wisata dengan bus (BrE).", "Catat semua jam, lalu cocokkan dengan pertanyaan (disarankan, ramai, tutup)."])))

DIALOGS.append(dict(id='d2', title='Dialog 2: Planning a team retreat', topic='Memilih waktu retret tim',
 intro='Dialogue two.',
 lines=[('f', "I’ve checked the prices for the retreat. In July the lodge charges double, and it’s full of families anyway.", "Saya sudah memeriksa harga retret. Pada Juli, penginapan itu memasang tarif dua kali lipat, dan lagi pula penuh dengan keluarga."),
        ('m', "What about going in late September?", "Bagaimana kalau pergi akhir September?"),
        ('f', "That’s what I was hoping you’d say. The weather’s still good, the trails are empty, and the owner has offered us a ten percent discount.", "Itu yang saya harap akan kamu katakan. Cuacanya masih bagus, jalur pendakian sepi, dan pemiliknya menawarkan diskon sepuluh persen.")],
 q=Q("What does the woman’s reply suggest?", 'tersirat: maksud pembicara',
  "She had already been thinking of going in late September.",
  [("She would rather cancel the retreat.", "Ia justru bersemangat dan menyebut keuntungan September. Contoh: “I’d rather cancel the trip.” = Saya lebih suka membatalkan perjalanan."),
   ("She does not want a discount.", "Ia menyebut diskon sebagai keuntungan. Contoh: “We don’t want a discount.” = Kami tidak menginginkan diskon."),
   ("She prefers July because of the families.", "Keluarga justru alasan ia menghindari Juli. Contoh: “It’s full of families in July.” = Penuh keluarga pada Juli.")],
  "“That’s what I was hoping you’d say” = ia berharap pria itu mengusulkan September. Tidak dikatakan langsung, tetapi jelas ia sudah memikirkannya.",
  [("I was hoping you would suggest that.", "Saya berharap kamu mengusulkan itu."), ("It’s exactly what I had in mind.", "Itu persis yang saya pikirkan.")],
  ["Ungkapan “That’s what I was hoping you’d say” = tersirat setuju sejak awal.", "off-season (di luar musim ramai) biasanya lebih murah dan lebih sepi."])))

DIALOGS.append(dict(id='d3', title='Dialog 3: At hotel reception', topic='Keluhan kebisingan di hotel',
 intro='Dialogue three.',
 lines=[('m', "Good evening. I’m afraid the music from the rooftop bar is still going, and it’s past midnight. We have a flight at six.", "Selamat malam. Sayangnya musik dari bar di atap masih berbunyi, padahal sudah lewat tengah malam. Kami punya penerbangan pukul enam."),
        ('f', "I do apologise, sir. The bar is supposed to close at eleven, but there’s a wedding party tonight. I can offer you a room on the quiet side of the building.", "Saya mohon maaf, Pak. Bar itu seharusnya tutup pukul sebelas, tetapi malam ini ada pesta pernikahan. Saya bisa menawarkan kamar di sisi gedung yang tenang."),
        ('m', "That would be a big help, as long as it’s not far to carry the luggage.", "Itu akan sangat membantu, asalkan tidak jauh membawa kopernya.")],
 q=Q("What does the receptionist offer to do?", 'tersurat: tawaran resepsionis',
  "Move the man to a quieter room.",
  [("Ask the bar to close immediately.", "Ia tidak menawarkan menutup bar; ada pesta pernikahan. Contoh: “I’ll ask them to turn the music down.” = Saya akan minta mereka mengecilkan musik."),
   ("Refund the cost of his stay.", "Pengembalian uang tidak disebut. Contoh: “We can refund your deposit.” = Kami bisa mengembalikan uang jaminanmu."),
   ("Book him on an earlier flight.", "Penerbangan tidak dibahas selain jamnya. Contoh: “I can change your flight.” = Saya bisa mengubah penerbangan Anda.")],
  "“I can offer you a room on the quiet side of the building.” = ia menawarkan kamar di sisi gedung yang tenang.",
  [("I can offer you a quieter room.", "Saya bisa menawari Anda kamar yang lebih tenang."), ("The bar is supposed to close at eleven.", "Bar itu seharusnya tutup pukul sebelas.")],
  ["be supposed to = seharusnya (aturan atau rencana yang tidak terpenuhi).", "Dengarkan kata kerja tawaran: offer, suggest, can + verb."])))

DIALOGS.append(dict(id='d4', title='Dialog 4: Two friends in a hotel lobby', topic='Pajak wisatawan',
 intro='Dialogue four.',
 lines=[('f', "Did you see the new city tax? Five euros a night, just for staying here.", "Apa kamu lihat pajak kota yang baru? Lima euro per malam, hanya untuk menginap di sini."),
        ('m', "It’s annoying, but the city’s been struggling with crowds for years. If the money goes towards cleaning and public transport, I won’t complain.", "Memang menyebalkan, tetapi kota ini sudah bertahun-tahun kewalahan dengan keramaian. Kalau uangnya dipakai untuk kebersihan dan transportasi umum, saya tidak akan mengeluh."),
        ('f', "I suppose. As long as it doesn’t just disappear into the budget somewhere.", "Kurasa begitu. Asalkan uangnya tidak lenyap begitu saja ke dalam anggaran entah di mana.")],
 q=Q("What is the woman’s attitude to the tax?", 'tersirat: sikap pembicara',
  "She will accept it only if the money is spent properly.",
  [("She refuses to pay it under any circumstances.", "Ia tidak menolak; ia hanya mensyaratkan transparansi. Contoh: “I refuse to pay under any circumstances.” = Saya menolak membayar dalam keadaan apa pun."),
   ("She thinks the hotels should pay it instead.", "Tidak ada usulan itu. Contoh: “The hotels should pay the fine.” = Hotel seharusnya membayar denda itu."),
   ("She is delighted with the new charge.", "Ia tidak gembira; nada bicaranya ragu (“I suppose”). Contoh: “I’m delighted with the result.” = Saya sangat senang dengan hasilnya.")],
  "“I suppose. As long as it doesn’t just disappear into the budget” = ia menerima dengan syarat: uang itu benar-benar dipakai untuk tujuannya. Syarat itu tersirat, bukan penolakan.",
  [("I’ll agree as long as the funds are used well.", "Saya setuju asalkan dananya dipakai dengan baik."), ("She was sceptical but not opposed.", "Dia skeptis tetapi tidak menentang.")],
  ["I suppose = menerima dengan enggan; sering diikuti syarat (as long as).", "disappear into the budget = uang hilang tanpa jejak di anggaran umum."])))

DIALOGS.append(dict(id='d5', title='Dialog 5: At the railway station', topic='Kereta malam ke Wina',
 intro='Dialogue five.',
 lines=[('m', "Hello. I’d like two tickets on the night train to Vienna, please.", "Halo. Saya mau dua tiket kereta malam ke Wina."),
        ('f', "The next one with sleeper cabins is on Friday. It leaves at nine fifteen in the evening and arrives at eight the next morning.", "Berikutnya yang punya kabin tidur hari Jumat. Berangkat pukul 21.15 dan tiba pukul delapan pagi berikutnya."),
        ('m', "Perfect. Do we have to change anywhere?", "Bagus. Apakah kami harus pindah kereta di suatu tempat?"),
        ('f', "Not at all. It’s direct.", "Sama sekali tidak. Kereta itu langsung.")],
 q=Q("What does the woman say about the journey?", 'tersurat: keterangan perjalanan',
  "Passengers do not have to change trains.",
  [("There is a change of train in the middle of the night.", "Ia menjawab “Not at all. It’s direct.” Contoh: “You change trains at midnight.” = Anda pindah kereta tengah malam."),
   ("Sleeper cabins are sold out until Friday.", "Kabin tidur tersedia pada Jumat. Contoh: “All cabins are sold out.” = Semua kabin habis terjual."),
   ("The train arrives late in the evening.", "Kereta tiba pukul delapan pagi, bukan malam. Contoh: “The train arrives at eight in the evening.” = Kereta tiba pukul delapan malam.")],
  "Pria bertanya apakah harus pindah kereta; jawabnya “Not at all. It’s direct.” = tidak sama sekali, kereta langsung.",
  [("It’s a direct train, so you don’t change.", "Itu kereta langsung, jadi tidak perlu pindah."), ("The train leaves at nine fifteen.", "Kereta berangkat pukul 21.15.")],
  ["direct = langsung tanpa transit; change trains = berpindah kereta.", "Bedakan jam berangkat (nine fifteen) dan jam tiba (eight)."])))

CLIPS = []

CLIPS.append(dict(id='c1', topic='Pesan suara dari hostel',
 lines=[('f', "Hello, this is Sam from Harbour Hostel. Your booking for Friday is confirmed, but reception closes at nine, so please call us if your train arrives later than that.",
         "Halo, ini Sam dari Harbour Hostel. Pemesanan Anda untuk hari Jumat sudah dikonfirmasi, tetapi resepsionis tutup pukul sembilan, jadi mohon telepon kami jika kereta Anda tiba lebih lambat dari itu.")],
 q=Q("What should the guest do if the train arrives after nine?", 'tersurat: instruksi pesan suara',
  "Call the hostel.",
  [("Go straight to the room.", "Resepsionis tutup, jadi tidak otomatis boleh langsung masuk. Contoh: “Go straight to your room after check-in.” = Langsung ke kamar setelah check-in."),
   ("Cancel the booking for Friday.", "Pemesanan sudah dikonfirmasi; tidak ada permintaan membatalkan. Contoh: “You can cancel up to 24 hours before.” = Anda dapat membatalkan hingga 24 jam sebelumnya."),
   ("Wait outside until morning.", "Tidak ada instruksi seperti itu. Contoh: “Please wait in the lobby.” = Mohon tunggu di lobi.")],
  "Sam berkata “please call us if your train arrives later than that.” = mohon telepon bila kereta tiba lebih lambat dari pukul sembilan.",
  [("Please call us if you are late.", "Mohon telepon kami bila Anda terlambat."), ("Reception closes at nine.", "Resepsionis tutup pukul sembilan.")],
  ["Cari kalimat “if …”: itu syarat dan instruksi dalam pesan suara.", "Perhatikan batas waktu (nine) dan kondisinya (later than that)."])))

CLIPS.append(dict(id='c2', topic='Pengumuman di kapal feri',
 lines=[('m', "Ladies and gentlemen, because of strong winds, today’s crossing will take about forty minutes longer than usual. Passengers may stay in the lounge, but the outside decks are closed for safety.",
         "Hadirin sekalian, karena angin kencang, penyeberangan hari ini akan memakan waktu sekitar empat puluh menit lebih lama dari biasanya. Penumpang boleh tinggal di ruang tunggu, tetapi dek luar ditutup demi keselamatan.")],
 q=Q("What are passengers told about the outside decks?", 'tersurat: isi pengumuman',
  "They are closed for safety reasons.",
  [("They are open only to children.", "Tidak ada pembatasan menurut usia. Contoh: “The pool is open only to children.” = Kolam hanya terbuka untuk anak-anak."),
   ("They are the best place to wait.", "Ruang tunggu yang disarankan, bukan dek. Contoh: “The deck is the best place to watch.” = Dek adalah tempat terbaik untuk menonton."),
   ("They will reopen in forty minutes.", "Empat puluh menit adalah tambahan waktu penyeberangan. Contoh: “The delay is forty minutes.” = Keterlambatannya empat puluh menit.")],
  "Pengumuman berkata “the outside decks are closed for safety.” = dek luar ditutup demi keselamatan.",
  [("The terrace is closed for safety.", "Teras ditutup demi keselamatan."), ("The crossing will take longer than usual.", "Penyeberangan akan lebih lama dari biasanya.")],
  ["for safety (reasons) = demi keselamatan; closed for … = ditutup karena …", "Jangan tertukar angka: forty minutes = tambahan waktu, bukan durasi penutupan."])))

CLIPS.append(dict(id='c3', topic='Dua teman merencanakan kunjungan museum',
 lines=[('f', "Have you booked the museum tickets?", "Sudahkah kamu memesan tiket museum?"),
        ('m', "I tried, but the only slots left are at seven in the morning. Honestly, I’d rather skip the museum than queue at dawn.", "Sudah kucoba, tetapi satu-satunya sesi yang tersisa pukul tujuh pagi. Jujur, aku lebih baik melewatkan museum itu daripada antre saat fajar.")],
 q=Q("What does the man imply?", 'tersirat: maksud pembicara',
  "He is not keen on going to the museum at that time.",
  [("He has already bought the tickets.", "Ia berkata “I tried, but …”; tiket belum dibeli. Contoh: “I’ve already bought the tickets.” = Aku sudah membeli tiketnya."),
   ("He loves getting up early.", "Ia keberatan antre saat fajar. Contoh: “I love getting up early.” = Aku suka bangun pagi."),
   ("He wants to visit a different city.", "Tidak ada keterangan soal kota lain. Contoh: “Let’s visit a different city.” = Ayo kunjungi kota lain.")],
  "“I’d rather skip the museum than queue at dawn” = ia lebih memilih melewatkan museum. Ia tidak menolak terang-terangan, tetapi jelas tidak mau sesi pukul tujuh.",
  [("I’d rather stay in bed than go at that hour.", "Aku lebih baik tetap di tempat tidur daripada pergi jam segitu."), ("He isn’t keen on the idea.", "Dia tidak terlalu berminat pada gagasan itu.")],
  ["would rather + V1 + than + V1 = lebih memilih A daripada B.", "Soal tersirat: perhatikan kata “honestly”: biasanya mengantar pendapat jujur."])))

CLIPS.append(dict(id='c4', topic='Iklan radio untuk tur jalan kaki',
 lines=[('f', "Tired of the same crowded beaches? Discover the quiet side of the island with Wild Coast Walks: small groups, local guides, and a promise that you will never see another tour bus.",
         "Bosan dengan pantai-pantai ramai yang itu-itu saja? Temukan sisi pulau yang tenang bersama Wild Coast Walks: kelompok kecil, pemandu lokal, dan janji bahwa Anda tidak akan melihat bus wisata lain.")],
 q=Q("What is the advertisement mainly trying to sell?", 'tersirat: nilai jual iklan',
  "An escape from crowds.",
  [("Cheap flights to the island.", "Penerbangan murah tidak disebut. Contoh: “Cheap flights to Bali from Jakarta.” = Penerbangan murah ke Bali dari Jakarta."),
   ("A luxury hotel by the beach.", "Yang dijual jalan kaki dalam kelompok kecil, bukan hotel. Contoh: “A luxury hotel with sea views.” = Hotel mewah dengan pemandangan laut."),
   ("A new tour-bus service.", "Iklan justru berjanji tidak ada bus wisata. Contoh: “A new bus service starts today.” = Layanan bus baru mulai hari ini.")],
  "Iklan tidak berkata “escape crowds”, tetapi “Tired of the same crowded beaches?”, “quiet side”, “small groups”, dan “never see another tour bus”. Semua menawarkan ketenangan.",
  [("Escape the crowds on a small-group walk.", "Hindari keramaian lewat jalan kaki berkelompok kecil."), ("Off the beaten track.", "Jauh dari jalur turis yang biasa.")],
  ["Soal tujuan iklan: tanyakan masalah apa yang diselesaikan (crowded beaches).", "off the beaten track = di luar jalur wisata yang lazim."])))

CLIPS.append(dict(id='c5', topic='Pesan dari agen perjalanan',
 lines=[('m', "Hello, Mr Evans. The airline has cancelled your morning flight, but we have found a seat on the afternoon one. Please confirm by noon, or we will release it for someone else.",
         "Halo, Pak Evans. Maskapai telah membatalkan penerbangan pagi Anda, tetapi kami menemukan kursi di penerbangan sore. Mohon konfirmasi sebelum tengah hari, atau kami akan melepasnya untuk orang lain.")],
 q=Q("What will happen if Mr Evans does not confirm by noon?", 'tersurat: konsekuensi',
  "The seat will be given up.",
  [("The morning flight will be restored.", "Penerbangan pagi dibatalkan oleh maskapai. Contoh: “The flight was restored after the storm.” = Penerbangan dipulihkan setelah badai."),
   ("He will receive a full refund automatically.", "Pengembalian uang tidak disebut. Contoh: “You will receive a full refund.” = Anda akan menerima pengembalian penuh."),
   ("The agency will call him again at noon.", "Tidak ada janji menelepon lagi. Contoh: “We will call you again at noon.” = Kami akan menelepon Anda lagi pukul dua belas.")],
  "“Please confirm by noon, or we will release it for someone else.” = jika tidak dikonfirmasi sebelum tengah hari, kursi itu dilepas (diberikan kepada orang lain).",
  [("Confirm by Friday or we’ll release the room.", "Konfirmasi sebelum Jumat atau kami lepaskan kamarnya."), ("The seat will go to another passenger.", "Kursi itu akan diberikan ke penumpang lain.")],
  ["release (a booking/seat) = melepas pesanan agar dipakai orang lain.", "by noon = paling lambat tengah hari; or = kalau tidak."])))

for c in CLIPS:
    c['q']['why'] = [w if w is not None else 'Benar.' for w in c['q']['why']]

GRAMMAR = [
 dict(h="Having flown to Berlin six times a year, Nadia had never thought about it. / Faced with crowds, the council acted.",
  mean="<b>Participle clause</b> (klausa partisip) menggantikan klausa keterangan waktu atau sebab dan membuat kalimat lebih ringkas. <i>Having + V3</i> = kejadian lebih dulu; <i>V-ing</i> = serentak; V3 (pasif) = “setelah/karena dikenai”. Subjek klausa partisip harus sama dengan subjek klausa utama.",
  ex=[("Having flown so often, she knew the airport well.", "Karena sudah sering terbang, ia hafal bandara itu."), ("Exhausted by the crowds, the residents demanded action.", "Kelelahan oleh keramaian, para warga menuntut tindakan."), ("Walking through the old town, we noticed the queues.", "Sambil berjalan melewati kota tua, kami memperhatikan antreannya.")],
  note="Formal: <i>Having been informed of the delay, passengers were offered refreshments.</i> Sehari-hari: <i>After they’d been told about the delay, they got free snacks.</i>"),
 dict(h="…every stop is a business run by someone from the neighbourhood. / a district most visitors never see.",
  mean="<b>Reduced relative clause</b>: pronomina relatif + be dibuang. <i>a business (that is) run by</i> = pasif; <i>the guests (who are) staying here</i> = aktif; <i>a district (that) most visitors never see</i> = relatif objek tanpa that.",
  ex=[("The tourists queuing outside are from a cruise ship.", "Para turis yang antre di luar berasal dari kapal pesiar."), ("A town overwhelmed by visitors may limit numbers.", "Kota yang kewalahan oleh pengunjung dapat membatasi jumlahnya."), ("The café we visited was run by a family.", "Kafe yang kami kunjungi dikelola sebuah keluarga.")],
  note="Formal: <i>Visitors arriving after four are admitted free.</i> Sehari-hari: <i>People who turn up after four get in free.</i> Jangan buang pronomina bila ada subjek baru: <i>the café which I like</i> boleh jadi <i>the café I like</i>."),
 dict(h="…local families who were being priced out. / She got a lot of work done.",
  mean="<b>Passive continuous</b> (<i>is/was being + V3</i>) = proses yang sedang berlangsung dialami subjek. Serupa tetapi berbeda: <b>causative</b> <i>have/get + objek + V3</i> = menyuruh atau mengalami sesuatu dikerjakan orang lain, dan <i>get something done</i> = berhasil menyelesaikannya.",
  ex=[("The old harbour is being redeveloped.", "Pelabuhan lama sedang dibangun ulang."), ("We had our bags carried to the room.", "Kami meminta tas kami dibawakan ke kamar."), ("I got my passport renewed in a day.", "Paspor saya diperpanjang dalam sehari.")],
  note="Formal: <i>The hotel is having its façade repainted.</i> Sehari-hari: <i>They’re getting the front painted.</i> Causative ≠ pasif biasa: <i>I had my hair cut</i> = saya memotong rambut (oleh orang lain)."),
]

VOCAB = [
 ("day-tripper", "/ˈdeɪˌtrɪp.ɚ/", "pelancong harian (tidak menginap)"),
 ("takings", "/ˈteɪ.kɪŋz/", "pendapatan hasil penjualan (BrE)"),
 ("priced out", "/praɪst aʊt/", "tersingkir karena harga terlalu mahal"),
 ("come into force", "/kʌm ˈɪn.tuː fɔːrs/", "mulai berlaku (aturan)"),
 ("non-committal", "/ˌnɑːn.kəˈmɪt̬.əl/", "tidak mengikat; tidak memberi komitmen"),
 ("short-term rental", "/ˌʃɔːrt.tɝːm ˈren.t̬əl/", "sewa jangka pendek (mis. apartemen wisata)"),
 ("from scratch", "/frʌm skrætʃ/", "dari nol"),
 ("refund", "/ˈriː.fʌnd/", "pengembalian uang"),
 ("pile into", "/paɪl ˈɪn.tuː/", "berdesakan memasuki"),
 ("reimburse", "/ˌriː.ɪmˈbɝːs/", "mengganti biaya yang sudah dikeluarkan"),
 ("connection", "/kəˈnek.ʃən/", "kereta atau penerbangan sambungan"),
 ("irritable", "/ˈɪr.ə.t̬ə.bəl/", "mudah tersinggung, gampang kesal"),
 ("packed", "/pækt/", "penuh sesak"),
 ("off-season", "/ˌɔːfˈsiː.zən/", "di luar musim ramai"),
 ("keen on", "/kiːn ɑːn/", "berminat pada, menyukai"),
 ("off the beaten track", "/ɔːf ðə ˈbiː.tən træk/", "jauh dari jalur turis yang lazim"),
 ("release (a booking)", "/rɪˈliːs/", "melepas pemesanan agar dipakai orang lain"),
]
