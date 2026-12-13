# -*- coding: utf-8 -*-
"""Data Listening 24 bagian B (5 dialog x 1 soal), bagian C (5 klip x 1 soal), grammar, vocab. Tema remote work, burnout, work-life balance."""
from en1214_qlib import Q

DIALOGS = []
CLIPS = []

DIALOGS.append(dict(id='d1', title='Dialog 1: Booking a desk', topic='Kerja hibrida dan pemesanan meja kantor',
 intro='Dialogue one.',
 lines=[('m', "Have you booked a desk for Thursday? The app says that the third floor is already full.", "Sudahkah kamu memesan meja untuk hari Kamis? Aplikasinya bilang lantai tiga sudah penuh."),
        ('f', "Not yet. I’d much rather stay at home on Thursday, but the team lead wants everyone in for the planning session, so I’ll try the second floor.", "Belum. Sebenarnya saya lebih suka di rumah pada hari Kamis, tetapi ketua tim ingin semua orang hadir untuk sesi perencanaan, jadi saya akan coba lantai dua."),
        ('m', "Good luck. The coffee machine down there has been broken since Monday.", "Semoga berhasil. Mesin kopi di bawah rusak sejak hari Senin.")],
 q=Q("Why does the woman have to go to the office on Thursday?", 'tersurat: alasan ke kantor',
  "The whole team has to attend a planning session.",
  [("She cannot work at home because her internet is down.", "Tidak disebut ada gangguan internet. Contoh: “My internet is down, so I’ll go in.” = Internet saya mati, jadi saya akan ke kantor."),
   ("She wants to try the new coffee machine.", "Mesin kopi justru rusak. Contoh: “I’m going in for the coffee.” = Saya ke kantor demi kopi."),
   ("The app made the booking for her.", "Ia belum memesan; ia akan mencoba lantai dua. Contoh: “The app booked it automatically.” = Aplikasi memesankannya otomatis.")],
  "“The team lead wants everyone in for the planning session.” = ketua tim ingin semua hadir; itu alasan ia harus ke kantor.",
  [("Everyone has to come in on Monday.", "Semua orang harus masuk pada hari Senin."), ("I’d rather work from home, but I have no choice.", "Saya lebih suka bekerja dari rumah, tetapi tak ada pilihan.")],
  ["would rather + V1 = lebih suka; want someone in = ingin seseorang hadir di kantor.", "Kata but menandai alasan sebenarnya."])))

DIALOGS.append(dict(id='d2', title='Dialog 2: A message before the holiday', topic='Cuti tahunan dan permintaan untuk tetap bisa dihubungi',
 intro='Dialogue two.',
 lines=[('f', "I know that you’re on leave next week, but could you possibly check your email on Wednesday? The client presentation is that day.", "Saya tahu kamu cuti minggu depan, tetapi bisakah kamu memeriksa email pada hari Rabu? Presentasi klien jatuh pada hari itu."),
        ('m', "I’m sorry, but I’m switching off my phone completely. I’ve already postponed this holiday twice, and I’ve shared my notes with Kim. She can handle it.", "Maaf, tetapi saya akan mematikan ponsel sepenuhnya. Saya sudah dua kali menunda liburan ini, dan saya sudah membagikan catatan saya kepada Kim. Ia bisa menanganinya."),
        ('f', "Fair enough. I’ll ask her, then.", "Baiklah. Kalau begitu saya akan meminta dia.")],
 q=Q("What can be inferred about the man?", 'tersirat: sikap pembicara',
  "He is determined to protect his time off, but he has prepared for his absence.",
  [("He does not trust Kim to do the job.", "Ia justru menyerahkan catatan kepada Kim dan percaya ia bisa menangani. Contoh: “I don’t trust her to do it.” = Saya tak percaya ia bisa melakukannya."),
   ("He will cancel his holiday to attend the presentation.", "Ia menolak diganggu dan sudah dua kali menunda liburan. Contoh: “I’ll cancel my leave.” = Saya akan membatalkan cuti."),
   ("He is planning to leave the company.", "Tidak ada petunjuk akan keluar. Contoh: “I’m going to hand in my notice.” = Saya akan mengajukan pengunduran diri.")],
  "Tidak ada yang berkata “I need a break”, tetapi “switching off my phone completely” dan “already postponed … twice” menunjukkan ia tegas melindungi waktu liburnya, sambil tetap bertanggung jawab (catatan sudah diserahkan).",
  [("I’m not available next week, but Kim has my notes.", "Saya tidak ada minggu depan, tetapi Kim memegang catatan saya."), ("He drew a firm line around his holiday.", "Ia menarik batas tegas untuk liburannya.")],
  ["switch off = mematikan; fair enough = baiklah, itu masuk akal.", "Soal tersirat: gabungkan beberapa petunjuk (menolak + sudah menyiapkan pengganti)."])))

DIALOGS.append(dict(id='d3', title='Dialog 3: A tour of the coworking space', topic='Ruang kerja bersama dan harga tiket harian',
 intro='Dialogue three.',
 lines=[('f', "This is the quiet zone: no phone calls, laptops only. The open area is over there, where you’re welcome to chat. A day pass costs twelve pounds, but it comes down to eight if you buy ten.", "Ini zona tenang: tanpa telepon, hanya laptop. Area terbuka ada di sana, tempat Anda boleh mengobrol. Tiket harian dua belas pound, tetapi turun jadi delapan jika Anda membeli sepuluh."),
        ('m', "That’s cheaper than the café where I’ve been working, and I imagine the wifi is better. Could I try a day first?", "Itu lebih murah daripada kafe tempat saya bekerja, dan saya kira wifinya lebih baik. Bolehkah saya mencoba sehari dulu?"),
        ('f', "Of course. Your first day is free.", "Tentu. Hari pertama Anda gratis.")],
 q=Q("How much would one day cost if the man buys ten passes?", 'tersurat: harga',
  "Eight pounds.",
  [("Twelve pounds.", "Dua belas pound adalah harga tiket harian tunggal. Contoh: “A single pass costs twelve pounds.” = Satu tiket harian dua belas pound."),
   ("Ten pounds.", "Sepuluh adalah jumlah tiket yang dibeli, bukan harga per hari. Contoh: “He bought ten passes.” = Ia membeli sepuluh tiket."),
   ("Nothing at all.", "Gratis hanya untuk hari pertama. Contoh: “The first day is free.” = Hari pertama gratis.")],
  "“A day pass costs twelve pounds, but it comes down to eight if you buy ten.” = harga turun menjadi delapan pound per hari.",
  [("The price comes down to five dollars if you order in bulk.", "Harganya turun jadi lima dolar bila memesan dalam jumlah besar."), ("It’s cheaper if you buy ten at once.", "Lebih murah jika Anda membeli sepuluh sekaligus.")],
  ["come down to = turun menjadi (harga); day pass = tiket harian.", "Hati-hati: ada tiga angka (twelve, eight, ten) dan satu kata free."])))

DIALOGS.append(dict(id='d4', title='Dialog 4: Asking for flexible hours', topic='Negosiasi jam kerja fleksibel dengan atasan',
 intro='Dialogue four.',
 lines=[('m', "I’ve been thinking about my schedule. Would it be possible to start at seven and finish at three? That way I could pick my daughter up from school.", "Saya sudah memikirkan jadwal saya. Mungkinkah saya mulai pukul tujuh dan selesai pukul tiga? Dengan begitu saya bisa menjemput putri saya dari sekolah."),
        ('f', "I can see the benefits, but our clients usually call between three and five. Let’s try it for a month, and if calls get missed, we’ll review it.", "Saya paham manfaatnya, tetapi klien kita biasanya menelepon antara pukul tiga dan lima. Kita coba selama sebulan, dan jika ada telepon terlewat, kita tinjau lagi."),
        ('m', "That’s more than I was hoping for. Thank you.", "Itu lebih dari yang saya harapkan. Terima kasih.")],
 q=Q("What does the man mean by “That’s more than I was hoping for”?", 'tersirat: makna ucapan',
  "He had expected his request to be refused or only partly accepted.",
  [("He wants to work even longer hours.", "Ia ingin pulang lebih awal, bukan lebih lama. Contoh: “I’d like to work longer hours.” = Saya ingin bekerja lebih lama."),
   ("He is disappointed by the trial period.", "Nada terima kasih menunjukkan ia senang. Contoh: “That’s less than I was hoping for.” = Itu kurang dari yang saya harapkan."),
   ("He would like to pick up the clients’ calls.", "Menerima telepon klien bukan topik ucapannya. Contoh: “I’ll take the clients’ calls.” = Saya akan menerima telepon klien.")],
  "Ia tidak mengatakan “I expected a no”, tetapi kalimat perbandingan “more than I was hoping for” menyiratkan harapannya lebih rendah daripada hasil yang ia peroleh.",
  [("The offer is better than I expected.", "Tawaran itu lebih baik daripada yang saya duga."), ("I wasn’t sure they’d agree to even half of it.", "Saya tak yakin mereka mau menyetujui bahkan setengahnya.")],
  ["more than I was hoping for = melebihi harapan.", "pick someone up = menjemput; review = meninjau ulang."])))

DIALOGS.append(dict(id='d5', title='Dialog 5: Cameras on or off?', topic='Kamera menyala atau mati dalam rapat video',
 intro='Dialogue five.',
 lines=[('f', "Did you notice that half of the team had their cameras off during the call?", "Apakah kamu menyadari bahwa separuh tim mematikan kamera selama panggilan?"),
        ('m', "Yes. Apparently, some people find it exhausting to stare at their own face for an hour. I turn mine off when I’m only listening.", "Ya. Rupanya ada orang yang merasa melelahkan menatap wajah sendiri selama satu jam. Saya mematikan kamera ketika hanya mendengarkan."),
        ('f', "That’s fine for status updates, but for a brainstorm, I’d want to see everybody’s faces.", "Itu tidak masalah untuk pembaruan status, tetapi untuk curah gagasan, saya ingin melihat wajah semua orang.")],
 q=Q("When does the woman think cameras should be switched on?", 'tersurat: pendapat pembicara',
  "During a brainstorming session.",
  [("During every status update.", "Untuk pembaruan status, ia bilang kamera mati tidak masalah. Contoh: “Cameras are fine off for updates.” = Kamera boleh mati untuk pembaruan."),
   ("Only when someone is speaking.", "Tidak ada aturan seperti itu dalam percakapan. Contoh: “Cameras on only for speakers.” = Kamera menyala hanya untuk pembicara."),
   ("Never, because it is tiring.", "Alasan melelahkan adalah penjelasan sang pria, bukan sikap wanita itu. Contoh: “I never turn mine on.” = Saya tak pernah menyalakan kamera.")],
  "“For a brainstorm, I’d want to see everybody’s faces.” = untuk curah gagasan ia ingin melihat wajah semua orang.",
  [("For a workshop I’d keep my camera on.", "Untuk lokakarya saya akan membiarkan kamera menyala."), ("It’s fine for updates, but not for discussions.", "Tak masalah untuk pembaruan, tetapi tidak untuk diskusi.")],
  ["That’s fine for A, but for B … = untuk A boleh, tetapi untuk B tidak.", "apparently = rupanya (menyampaikan kabar dari orang lain)."])))

CLIPS.append(dict(id='c1', topic='Pesan suara dari bagian SDM tentang cuti yang belum terpakai',
 lines=[('f', "Hi Sam, it’s Dana from HR. I noticed you still have twenty-two days of unused annual leave, and company policy says that it expires on the thirty-first of December. Please book some time off soon.",
         "Hai Sam, ini Dana dari SDM. Saya melihat kamu masih punya dua puluh dua hari cuti tahunan yang belum terpakai, dan kebijakan perusahaan menyatakan cuti itu hangus pada tanggal tiga puluh satu Desember. Tolong segera ambil cuti.")],
 q=Q("Why is Dana calling Sam?", 'tersurat: tujuan pesan',
  "To remind him that his unused leave will expire at the end of the year.",
  [("To tell him that his holiday request was rejected.", "Tidak ada permintaan cuti yang ditolak. Contoh: “Your leave request was rejected.” = Permintaan cutimu ditolak."),
   ("To offer him a new job.", "Tidak ada tawaran kerja. Contoh: “We’d like to offer you a new role.” = Kami ingin menawarkan posisi baru."),
   ("To ask him to work over the holidays.", "Ia justru menyuruhnya mengambil cuti. Contoh: “Please work over the holidays.” = Mohon bekerja selama liburan.")],
  "“You still have twenty-two days of unused annual leave, and company policy says that it expires on the thirty-first of December.” = pengingat bahwa cutinya akan hangus.",
  [("The offer expires on Friday.", "Penawaran itu berakhir hari Jumat."), ("You’ll lose your leave days if you don’t use them.", "Hari cuti Anda akan hangus bila tidak dipakai.")],
  ["expire = kedaluwarsa/hangus; annual leave = cuti tahunan (BrE).", "Fokus pada kata kerja pesan: noticed, expires, please book."])))

CLIPS.append(dict(id='c2', topic='Iklan radio meja lipat untuk bekerja dari rumah',
 lines=[('m', "Tired of working from your bed? Stop sinking into the sofa. The Foldaway desk fits into any flat, folds flat in ten seconds, and keeps your work out of sight at six o’clock. Order today.",
         "Lelah bekerja dari tempat tidur? Berhentilah tenggelam di sofa. Meja Foldaway muat di flat mana pun, terlipat rata dalam sepuluh detik, dan menjauhkan pekerjaan dari pandangan pukul enam. Pesan hari ini.")],
 q=Q("What problem does the advertisement suggest that the desk solves?", 'tersirat: masalah yang disiratkan',
  "Work spills into relaxing spaces and is hard to leave behind.",
  [("Home internet is too slow.", "Iklan tidak menyebut koneksi. Contoh: “Our wifi booster fixes slow internet.” = Penguat wifi kami memperbaiki internet lambat."),
   ("Rent for office space is too expensive.", "Iklan tidak membahas biaya sewa kantor. Contoh: “Office rent is going up.” = Sewa kantor naik."),
   ("Meetings last for too long.", "Rapat tidak disebut. Contoh: “Meetings take too much time.” = Rapat makan terlalu banyak waktu.")],
  "Iklan tidak berkata “work spills over”, tetapi “working from your bed”, “sinking into the sofa”, dan “keeps your work out of sight at six” menyiratkan masalah pekerjaan yang menyebar ke ruang santai.",
  [("I can’t switch off when my laptop is on the sofa.", "Saya tak bisa berhenti bekerja ketika laptop saya ada di sofa."), ("Work follows me from room to room.", "Pekerjaan mengikuti saya dari ruangan ke ruangan.")],
  ["out of sight = tak terlihat; fold = melipat.", "Soal tersirat pada iklan: lihat masalah yang ditunjukkan lewat contoh sehari-hari."])))

CLIPS.append(dict(id='c3', topic='Pengumuman manajer kantor tentang fitur kirim terjadwal',
 lines=[('f', "Quick reminder from the office manager: the new delay-send feature in our email system is now switched on. If you write messages after hours, please schedule them for eight o’clock the next morning.",
         "Pengingat singkat dari manajer kantor: fitur kirim tertunda yang baru pada sistem email kita kini sudah diaktifkan. Bila Anda menulis pesan di luar jam kerja, tolong jadwalkan pengirimannya pukul delapan keesokan pagi.")],
 q=Q("What is the company most likely trying to achieve?", 'tersirat: tujuan perusahaan',
  "To stop colleagues from feeling that they must reply at night.",
  [("To make employees write emails more quickly.", "Fitur ini mengatur waktu kirim, bukan kecepatan menulis. Contoh: “Write your emails faster.” = Tulis email Anda lebih cepat."),
   ("To encourage staff to work later in the evening.", "Kebalikannya: pesan dijadwalkan agar tidak terkirim malam. Contoh: “Please work later this week.” = Mohon bekerja lebih malam pekan ini."),
   ("To reduce the number of emails in the system.", "Jumlah email tidak berkurang; hanya waktu kirim yang digeser. Contoh: “We’re cutting the number of emails.” = Kami mengurangi jumlah email.")],
  "Tidak ada kalimat “we want you to rest”, tetapi menjadwalkan pesan malam untuk pagi menyiratkan perusahaan tidak ingin penerima merasa harus membalas di luar jam kerja.",
  [("Please don’t send messages late at night.", "Mohon jangan mengirim pesan larut malam."), ("Nobody should feel pressure to answer after hours.", "Tak seorang pun boleh merasa tertekan membalas di luar jam kerja.")],
  ["after hours = di luar jam kerja; schedule = menjadwalkan.", "Tanyakan: apa dampak aturan ini bagi penerima pesan?"])))

CLIPS.append(dict(id='c4', topic='Dua rekan kerja membicarakan makan siang di meja kerja',
 lines=[('f', "Are you really eating lunch at your desk again?", "Apakah kamu benar-benar makan siang di mejamu lagi?"),
        ('m', "I have a deadline at one, and I’d rather finish early than leave late. I’ll take a proper break tomorrow, I promise.", "Saya punya tenggat pukul satu, dan saya lebih suka selesai lebih awal daripada pulang terlambat. Saya akan istirahat yang layak besok, janji.")],
 q=Q("What can we conclude about the man?", 'tersirat: kebiasaan tokoh',
  "He often skips proper breaks when he is busy.",
  [("He has just started a new job.", "Tidak ada petunjuk soal pekerjaan baru. Contoh: “I started here last week.” = Saya mulai di sini pekan lalu."),
   ("He always finishes his work before lunch.", "Ia justru masih memiliki tenggat pukul satu. Contoh: “I always finish before lunch.” = Saya selalu selesai sebelum makan siang."),
   ("He dislikes eating with other people.", "Alasannya tenggat, bukan ketidaksukaan. Contoh: “I prefer to eat alone.” = Saya lebih suka makan sendiri.")],
  "Kata “again” dari wanita itu dan janji “I’ll take a proper break tomorrow” menyiratkan bahwa ini kebiasaan: ia sering melewatkan istirahat yang layak.",
  [("He eats at his desk most days.", "Ia makan di mejanya hampir setiap hari."), ("She noticed that he never leaves his desk.", "Ia menyadari bahwa pria itu tak pernah meninggalkan mejanya.")],
  ["again = lagi (menandakan berulang).", "I’d rather + V1 than + V1 = lebih suka melakukan A daripada B."])))

CLIPS.append(dict(id='c5', topic='Pengumuman di ruang kerja bersama tentang ruang tenang',
 lines=[('f', "Good morning, everyone. The quiet room on the second floor is now reserved for deep-focus work. Phone calls and video meetings must be taken in the booths by the lifts. Thank you for your cooperation.",
         "Selamat pagi, semuanya. Ruang tenang di lantai dua kini dikhususkan untuk kerja yang butuh fokus mendalam. Panggilan telepon dan rapat video harus dilakukan di bilik dekat lift. Terima kasih atas kerja samanya.")],
 q=Q("Where should people take video meetings?", 'tersurat: detail pengumuman',
  "In the booths by the lifts.",
  [("In the quiet room on the second floor.", "Ruang tenang dikhususkan untuk kerja fokus. Contoh: “Silence is required in the quiet room.” = Ruang tenang harus sunyi."),
   ("In the reception area.", "Area resepsionis tidak disebut. Contoh: “Wait in the reception area.” = Tunggu di area resepsionis."),
   ("At the desks on the first floor.", "Lantai satu tidak disebut. Contoh: “Desks are on the first floor.” = Meja ada di lantai satu.")],
  "“Phone calls and video meetings must be taken in the booths by the lifts.” = rapat video dilakukan di bilik dekat lift.",
  [("Calls must be taken outside the office.", "Telepon harus diterima di luar kantor."), ("Please use the booths for private calls.", "Mohon gunakan bilik untuk panggilan pribadi.")],
  ["be reserved for = dikhususkan untuk; booth = bilik.", "Dengarkan kata tempat (quiet room, booths, lifts)."])))

for c in CLIPS:
    c['q']['why'] = [w if w is not None else 'Benar.' for w in c['q']['why']]

GRAMMAR = [
 dict(h="What Priya needed was a door that she could close. / It was on a Friday in November that she changed her habits.",
  mean="<b>Cleft sentences</b> (kalimat belah) untuk menekankan satu bagian kalimat. <i>Wh-cleft</i>: <i>What + subjek + verb + is/was + bagian yang ditekankan</i>. <i>It-cleft</i>: <i>It is/was + bagian yang ditekankan + that/who + klausa</i>. Bagian yang ditekankan bisa berupa kata benda, keterangan waktu/tempat, atau subjek.",
  ex=[("What worried Tom most was the tight feeling in his chest.", "Yang paling mengkhawatirkan Tom adalah rasa sesak di dadanya."), ("It was the evidence in her accounts that convinced Hannah.", "Bukti di pembukuannyalah yang meyakinkan Hannah."), ("What I really need is a proper lunch break.", "Yang benar-benar saya butuhkan adalah istirahat makan siang yang layak.")],
  note="Formal: <i>It was not the workload but the constant interruptions that exhausted her.</i> Sehari-hari: <i>The interruptions were the real problem, not the workload.</i> Kata kerja setelah wh-cleft bisa <i>is/was</i> (tunggal), dan <i>to</i>-infinitive dapat dipakai: <i>What she did was (to) turn off her phone.</i>"),
 dict(h="I wish I had set boundaries sooner. / If only my manager would stop sending messages at night.",
  mean="<b>Wish / If only</b> untuk menyatakan penyesalan atau harapan. <i>Wish + past simple</i> = keadaan sekarang yang diharapkan berbeda; <i>wish + past perfect</i> = penyesalan masa lalu; <i>wish/if only + would + V1</i> = menginginkan perilaku orang lain atau hal luar berubah (tidak untuk diri sendiri atau hal yang tak bisa dikendalikan).",
  ex=[("I wish I lived closer to the office.", "Andai saya tinggal lebih dekat ke kantor."), ("Tom wishes he had taken a break earlier.", "Tom menyesal tidak mengambil istirahat lebih awal."), ("If only the team would stop scheduling meetings on Fridays.", "Andai saja tim berhenti menjadwalkan rapat pada hari Jumat.")],
  note="Formal: <i>I regret not having taken leave sooner.</i> Sehari-hari: <i>I wish I’d taken time off earlier.</i> Setelah wish, <i>were</i> boleh dipakai untuk semua subjek dalam gaya formal: <i>I wish I were more organised.</i>"),
 dict(h="However tired she was, she answered every message. / Much as he loved teaching, he needed a break.",
  mean="<b>Konsesi</b> (concession) menyatakan kontras atau hal yang tidak menghalangi. <i>Although/even though/though + klausa</i>; <i>despite/in spite of + noun atau V-ing</i>; <i>however + adjektiva/adverbia + subjek + verb</i>; <i>much as + klausa</i> (formal, “meskipun sangat”); <i>whereas/while</i> untuk kontras dua hal.",
  ex=[("Despite working fewer hours, the team delivered on time.", "Meskipun bekerja dengan jam lebih sedikit, tim menyerahkan pekerjaan tepat waktu."), ("However hard she tried, she could not switch off.", "Sekeras apa pun ia mencoba, ia tak bisa berhenti memikirkan pekerjaan."), ("Much as Hannah doubted the idea, she agreed to a trial.", "Meski Hannah sangat meragukan gagasan itu, ia menyetujui uji coba.")],
  note="Formal: <i>Notwithstanding the cost, the firm made the change permanent.</i> Sehari-hari: <i>Even though it cost more, they kept it.</i> Jangan pakai although bersama but dalam satu kalimat, dan jangan lupa -ing setelah despite."),
]

VOCAB = [
 ("burnout", "/ˈbɝːn.aʊt/", "kelelahan ekstrem akibat kerja berlebihan; kehabisan tenaga"),
 ("boundary", "/ˈbaʊn.dri/", "batas (antara pekerjaan dan kehidupan pribadi)"),
 ("dissolve", "/dɪˈzɑːlv/", "melebur; perlahan hilang"),
 ("commute", "/kəˈmjuːt/", "perjalanan pulang-pergi ke tempat kerja"),
 ("sign (someone) off work", "/saɪn ɔːf wɝːk/", "memberi surat cuti sakit (BrE)"),
 ("phased return", "/feɪzd rɪˈtɝːn/", "kembali bekerja secara bertahap"),
 ("indispensable", "/ˌɪn.dɪˈspen.sə.bəl/", "sangat penting; tak tergantikan"),
 ("sting", "/stɪŋ/", "terasa perih (secara perasaan)"),
 ("marking", "/ˈmɑːr.kɪŋ/", "memeriksa dan menilai tugas (BrE)"),
 ("sceptic", "/ˈskep.tɪk/", "orang yang skeptis, ragu pada klaim"),
 ("rota", "/ˈroʊ.t̬ə/", "jadwal giliran kerja (BrE)"),
 ("annual leave", "/ˈæn.ju.əl liːv/", "cuti tahunan"),
 ("hot-desking", "/ˈhɑːt ˌdes.kɪŋ/", "sistem meja kantor tidak tetap, dipakai bergantian"),
 ("switch off", "/swɪtʃ ɔːf/", "berhenti memikirkan pekerjaan; mematikan perangkat"),
 ("always-on", "/ˌɔːl.weɪz ˈɑːn/", "selalu siap dihubungi; tak pernah offline"),
 ("after hours", "/ˌæf.tɚ ˈaʊɚz/", "di luar jam kerja"),
 ("flexible hours", "/ˌflek.sə.bəl ˈaʊɚz/", "jam kerja fleksibel"),
 ("deadline", "/ˈded.laɪn/", "tenggat waktu"),
]
