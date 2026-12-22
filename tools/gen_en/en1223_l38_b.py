# -*- coding: utf-8 -*-
"""Data Listening 38 bagian B (5 dialog x 1 soal), bagian C (5 klip x 1 soal), grammar, vocab. Tema education, lifelong learning, and the future of skills."""
from en1223_qlib import Q

DIALOGS = []
CLIPS = []

DIALOGS.append(dict(id='d1', title='Dialog 1: At the library desk', topic='Seorang pembaca ingin memperpanjang peminjaman buku di meja perpustakaan',
 intro='Dialogue one.',
 lines=[('f', "Excuse me, I’d like to renew this book on adult learning, please.", "Permisi, saya ingin memperpanjang buku tentang pembelajaran orang dewasa ini."),
        ('m', "I’m afraid someone else has reserved it, so I can’t extend the loan. It needs to be back by Friday, but you could order a copy through the inter-library service.", "Maaf, ada orang lain yang sudah memesannya, jadi saya tidak bisa memperpanjang. Buku itu harus kembali paling lambat hari Jumat, tetapi Anda bisa memesan salinan lewat layanan antarperpustakaan."),
        ('f', "Friday’s fine. I’ve nearly finished it anyway.", "Jumat tidak masalah. Saya hampir selesai membacanya.")],
 q=Q("What must the woman do by Friday?", 'tersurat: kewajiban',
  "Return the book to the library.",
  [("Renew the loan online.", "Perpanjangan ditolak karena buku sudah dipesan orang lain. Contoh: “You can renew the loan online.” = Anda dapat memperpanjang pinjaman secara daring."),
   ("Order a copy through the inter-library service.", "Itu hanya saran opsional, bukan kewajiban dengan batas Jumat. Contoh: “You could order a copy.” = Anda bisa memesan salinan."),
   ("Pay a fine for keeping it so long.", "Denda tidak disebut. Contoh: “You’ll have to pay a fine.” = Anda harus membayar denda.")],
  "“It needs to be back by Friday.” = buku harus dikembalikan paling lambat hari Jumat.",
  [("The books must be returned by Monday.", "Buku-buku harus dikembalikan paling lambat Senin."), ("Please have it back with us by the end of the week.", "Mohon kembalikan kepada kami paling lambat akhir pekan ini.")],
  ["by + hari = paling lambat pada hari itu; could = saran, bukan kewajiban.", "reserve = memesan (agar dipinjam), renew = memperpanjang."])))

DIALOGS.append(dict(id='d2', title='Dialog 2: Parents’ evening', topic='Guru dan ayah seorang siswa membicarakan nilai dan kebiasaan belajar di malam pertemuan orang tua',
 intro='Dialogue two.',
 lines=[('f', "Leo’s results are excellent whenever the topic interests him. The trouble is that when it doesn’t, the homework simply doesn’t get done.", "Nilai Leo sangat bagus kapan pun topiknya menarik baginya. Masalahnya, ketika tidak menarik, pekerjaan rumahnya sama sekali tidak dikerjakan."),
        ('m', "We’ve noticed that at home too. He can spend four hours on a coding project, but not ten minutes on his history.", "Kami juga melihatnya di rumah. Ia bisa menghabiskan empat jam untuk proyek pemrograman, tetapi tidak sepuluh menit pun untuk pelajaran sejarahnya.")],
 q=Q("What does the teacher imply about Leo?", 'tersirat: penilaian guru',
  "He is capable, but his effort depends on how interested he is.",
  [("He does not have the ability to do well in history.", "Guru memuji nilainya bila ia tertarik; masalahnya usaha, bukan kemampuan. Contoh: “He lacks the ability.” = Ia tidak punya kemampuan."),
   ("He should be moved to a more advanced class.", "Tidak ada usul pindah kelas. Contoh: “He should move up a class.” = Ia sebaiknya naik kelas."),
   ("He spends too many hours on his coding project.", "Itu komentar ayah sebagai contoh, bukan keluhan guru. Contoh: “He spends too long on his project.” = Ia terlalu lama mengerjakan proyeknya.")],
  "Guru tidak berkata “he is lazy about boring subjects”, tetapi nilainya “excellent whenever the topic interests him” dan PR tidak dikerjakan bila tidak: kemampuannya ada, usahanya bergantung minat.",
  [("He works hard only on things he enjoys.", "Ia hanya bekerja keras pada hal yang ia sukai."), ("He’s bright, but he needs to be more motivated.", "Ia cerdas, tetapi perlu lebih termotivasi.")],
  ["The trouble is that … = masalahnya adalah …: tanda keluhan utama.", "whenever = kapan pun; ia menunjukkan syarat yang berulang."])))

DIALOGS.append(dict(id='d3', title='Dialog 3: An evening course at work', topic='Dua rekan kerja membahas kursus analisis data yang biayanya diganti perusahaan',
 intro='Dialogue three.',
 lines=[('f', "Are you really going to do that data analysis course in the evenings?", "Kamu sungguh akan mengikuti kursus analisis data itu pada malam hari?"),
        ('m', "I’ve signed up. It’s ten weeks, two hours a week, and the company will refund the whole fee, but only if I pass the final assessment.", "Sudah saya daftarkan. Lamanya sepuluh minggu, dua jam seminggu, dan perusahaan akan mengganti seluruh biayanya, tetapi hanya jika saya lulus penilaian akhir."),
        ('f', "Then you’d better start revising now!", "Kalau begitu sebaiknya kamu mulai belajar sekarang!")],
 q=Q("Under what condition will the company refund the fee?", 'tersurat: syarat',
  "If he passes the final assessment.",
  [("If he finishes the course within ten weeks.", "Sepuluh minggu adalah lama kursus, bukan syarat penggantian. Contoh: “The course lasts ten weeks.” = Kursusnya berlangsung sepuluh minggu."),
   ("If he attends every session.", "Kehadiran penuh tidak disebut. Contoh: “You must attend every session.” = Anda harus hadir di setiap sesi."),
   ("If he gets a promotion afterwards.", "Promosi tidak disebut. Contoh: “You’ll be repaid if you get promoted.” = Biaya diganti bila Anda dipromosikan.")],
  "“The company will refund the whole fee, but only if I pass the final assessment.” = diganti hanya bila ia lulus penilaian akhir.",
  [("We’ll reimburse you only if you pass.", "Kami akan mengganti biayanya hanya jika Anda lulus."), ("The fee is repaid on condition that you finish.", "Biaya dikembalikan dengan syarat Anda menyelesaikannya.")],
  ["only if = hanya jika: syarat satu-satunya; dengarkan kata but sebelumnya.", "refund / reimburse = mengganti biaya; revise (BrE) = belajar ulang untuk ujian."])))

DIALOGS.append(dict(id='d4', title='Dialog 4: The language app streak', topic='Dua teman membahas rekor harian aplikasi belajar bahasa Spanyol',
 intro='Dialogue four.',
 lines=[('f', "I’ve just reached a two-hundred-day streak on my Spanish app. I haven’t missed a single day.", "Saya baru mencapai rekor dua ratus hari berturut-turut di aplikasi bahasa Spanyol saya. Tidak ada satu hari pun yang terlewat."),
        ('m', "Impressive. So, can you order a coffee in Spanish yet?", "Mengesankan. Jadi, apakah kamu sudah bisa memesan kopi dalam bahasa Spanyol?"),
        ('f', "Well… I can tell you that the bear drinks milk.", "Ya… saya bisa memberitahumu bahwa beruang minum susu.")],
 q=Q("What does the man’s question imply?", 'tersirat: keraguan pembicara',
  "He doubts that the streak has given her useful real-life skills.",
  [("He is learning Spanish with the same app.", "Tidak ada petunjuk ia memakai aplikasi itu. Contoh: “I use the same app.” = Saya memakai aplikasi yang sama."),
   ("He thinks she should stop learning Spanish.", "Ia memuji (“Impressive”) dan hanya menguji kegunaannya. Contoh: “You should give up.” = Kamu sebaiknya menyerah."),
   ("He would like to go for a coffee with her.", "Itu bukan ajakan; pertanyaannya menguji kemampuan. Contoh: “Shall we go for a coffee?” = Mau minum kopi?")],
  "Ia tidak berkata “I doubt it is useful”, tetapi setelah memuji ia bertanya apakah ia “can order a coffee yet”: ia meragukan rekor harian itu menghasilkan kemampuan praktis, dan jawabannya yang lucu membenarkannya.",
  [("But can you actually hold a conversation?", "Tetapi apakah kamu benar-benar bisa bercakap-cakap?"), ("All that practice, and you still can’t order lunch?", "Sudah latihan sebanyak itu, tapi masih tak bisa memesan makan siang?")],
  ["So, … yet? = pertanyaan menguji; yet menyiratkan “setelah semua itu”.", "Contoh kalimat aplikasi yang absurd (the bear drinks milk) sering jadi bahan lelucon."])))

DIALOGS.append(dict(id='d5', title='Dialog 5: The registrar’s office', topic='Mahasiswi menanyakan cara pindah dari kuliah penuh waktu ke paruh waktu di kantor akademik',
 intro='Dialogue five.',
 lines=[('f', "I’d like to switch from full-time to part-time study next term. Is that possible?", "Saya ingin pindah dari kuliah penuh waktu ke paruh waktu semester depan. Apakah bisa?"),
        ('m', "Yes, but you must hand in the form by the first of March. Bear in mind that part-time students aren’t eligible for the maintenance loan.", "Bisa, tetapi Anda harus menyerahkan formulirnya paling lambat tanggal satu Maret. Perlu diingat, mahasiswa paruh waktu tidak berhak atas pinjaman biaya hidup."),
        ('f', "Oh. I’ll need to think about that before I sign anything.", "Oh. Saya perlu memikirkannya sebelum menandatangani apa pun.")],
 q=Q("What would be a consequence of switching to part-time study?", 'tersurat: konsekuensi',
  "She would no longer qualify for the maintenance loan.",
  [("She would have to pay a fee to the registrar.", "Biaya administrasi tidak disebut. Contoh: “You must pay a fee to the registrar.” = Anda harus membayar biaya kepada registrar."),
   ("She would miss the deadline of the first of March.", "Tanggal itu batas menyerahkan formulir, bukan akibat pindah. Contoh: “You’ll miss the deadline.” = Anda akan melewatkan tenggat."),
   ("She would have to start her course again.", "Tidak ada kewajiban mengulang. Contoh: “You’ll have to start again.” = Anda harus mulai dari awal.")],
  "“Part-time students aren’t eligible for the maintenance loan.” = tidak berhak atas pinjaman biaya hidup.",
  [("Part-timers aren’t entitled to a grant.", "Mahasiswa paruh waktu tidak berhak atas hibah."), ("Only full-time students are eligible for the loan.", "Hanya mahasiswa penuh waktu yang berhak atas pinjaman.")],
  ["be eligible for = berhak/memenuhi syarat untuk; bear in mind = ingat/pertimbangkan.", "hand in = menyerahkan (tugas, formulir)."])))

CLIPS.append(dict(id='c1', topic='Pesan suara dari pusat bahasa tentang pindahnya ruang kelas',
 lines=[('f', "Hello, Mr Santos, it’s Clara from Westbridge Language Centre. Your Tuesday Italian class has moved to room twelve. It still starts at half past six. Please bring last week’s worksheet.",
         "Halo, Pak Santos, ini Clara dari Westbridge Language Centre. Kelas bahasa Italia Anda hari Selasa dipindahkan ke ruang dua belas. Kelas tetap dimulai pukul setengah tujuh. Mohon bawa lembar kerja minggu lalu.")],
 q=Q("What has changed about Mr Santos’s Tuesday class?", 'tersurat: perubahan',
  "It has moved to a different room.",
  [("It starts at a later time.", "Waktu mulai tetap: “It still starts at half past six.” Contoh: “The class starts later this week.” = Kelas dimulai lebih lambat minggu ini."),
   ("It will be taught by a new teacher.", "Guru tidak disebut. Contoh: “You have a new teacher.” = Anda punya guru baru."),
   ("It has been moved to Wednesday.", "Harinya tetap Selasa. Contoh: “The class is now on Wednesday.” = Kelasnya sekarang hari Rabu.")],
  "“Your Tuesday Italian class has moved to room twelve.” = hanya ruangnya yang berubah.",
  [("The meeting has moved to the conference room.", "Rapat dipindahkan ke ruang konferensi."), ("Our lesson is now in room four.", "Pelajaran kami sekarang di ruang empat.")],
  ["still = tetap/masih: tanda bagian yang tidak berubah.", "Klip hanya diputar sekali: catat apa yang berubah dan apa yang tetap."])))

CLIPS.append(dict(id='c2', topic='Iklan radio sekolah pemrograman daring dengan jaminan uang kembali',
 lines=[('m', "Want a new career but can’t leave your job? CodeBridge offers evening courses you can take from your sofa. If you haven’t found work within six months of finishing, we’ll refund your fees.",
         "Ingin karier baru tetapi tak bisa meninggalkan pekerjaan? CodeBridge menawarkan kursus malam yang bisa Anda ikuti dari sofa. Jika Anda belum menemukan pekerjaan dalam enam bulan setelah selesai, kami akan mengembalikan biaya Anda.")],
 q=Q("What does the refund offer suggest about CodeBridge?", 'tersirat: pesan iklan',
  "It is confident that most graduates will find work.",
  [("It expects very few students to finish the course.", "Jaminan berlaku setelah lulus; tidak ada soal penyelesaian. Contoh: “Few students finish the course.” = Sedikit siswa menyelesaikan kursus."),
   ("Its fees are lower than those of other schools.", "Harga tidak dibandingkan. Contoh: “Our fees are the lowest.” = Biaya kami yang terendah."),
   ("It only accepts students who already have jobs.", "Iklan menyasar yang ingin berpindah karier, bukan syarat sudah bekerja. Contoh: “We only accept employed students.” = Kami hanya menerima siswa yang bekerja.")],
  "Iklan tidak berkata “our graduates always get jobs”, tetapi berani mengembalikan biaya bila tak dapat kerja dalam enam bulan: ia yakin sebagian besar lulusan akan bekerja.",
  [("They wouldn’t offer a refund if they weren’t sure.", "Mereka tak akan menawarkan pengembalian uang jika tak yakin."), ("They’re clearly proud of their results.", "Mereka jelas bangga akan hasil mereka.")],
  ["Jaminan uang kembali = bukti keyakinan penawar (strategi iklan).", "within six months of finishing = dalam enam bulan sesudah selesai."])))

CLIPS.append(dict(id='c3', topic='Pengumuman kantor tentang pelatihan keamanan siber wajib',
 lines=[('m', "A reminder to all staff: the compulsory cybersecurity training must be completed by the end of this month. It takes about forty minutes, and you can pause whenever you like.",
         "Pengingat bagi seluruh staf: pelatihan keamanan siber yang wajib harus diselesaikan paling lambat akhir bulan ini. Pelatihan itu memakan waktu sekitar empat puluh menit, dan Anda boleh berhenti sejenak kapan pun.")],
 q=Q("How long does the training take?", 'tersurat: durasi',
  "About forty minutes.",
  [("About fourteen minutes.", "Fourteen dan forty mudah tertukar; yang disebut forty. Contoh: “It takes fourteen minutes.” = Memakan empat belas menit."),
   ("About four hours.", "Satuannya menit, bukan jam. Contoh: “The course takes four hours.” = Kursusnya empat jam."),
   ("About half an hour.", "Setengah jam tidak disebut; empat puluh menit lebih lama. Contoh: “It takes half an hour.” = Memakan setengah jam.")],
  "“It takes about forty minutes.” = sekitar empat puluh menit.",
  [("The session lasts about forty minutes.", "Sesinya berlangsung sekitar empat puluh menit."), ("It should take you around forty minutes.", "Seharusnya memakan waktu sekitar empat puluh menit.")],
  ["Bedakan fourteen /fɔːrˈtiːn/ dan forty /ˈfɔːrti/ (tak ada e dan tekanan di awal).", "compulsory = wajib; pause = berhenti sejenak."])))

CLIPS.append(dict(id='c4', topic='Dua teman membicarakan hasil ujian yang baru keluar',
 lines=[('f', "I’ve just got my result: sixty-one per cent, and I studied for weeks!", "Hasil saya baru keluar: enam puluh satu persen, dan saya belajar berminggu-minggu!"),
        ('m', "Don’t be so hard on yourself. The pass mark is forty, and last year’s average was fifty-five.", "Jangan terlalu keras pada dirimu sendiri. Nilai kelulusan empat puluh, dan rata-rata tahun lalu lima puluh lima.")],
 q=Q("What is the man trying to do?", 'tersirat: maksud pembicara',
  "Reassure her that her result is a good one.",
  [("Persuade her to retake the exam.", "Ia menyebut nilai lulus dan rata-rata, bukan menyuruh mengulang. Contoh: “You should retake it.” = Kamu sebaiknya mengulangnya."),
   ("Compare his own score with hers.", "Ia tidak menyebut nilainya sendiri. Contoh: “I got seventy per cent.” = Saya mendapat tujuh puluh persen."),
   ("Warn her to study harder next time.", "Tidak ada peringatan. Contoh: “You must study harder.” = Kamu harus belajar lebih keras.")],
  "Ia tidak berkata “your result is good”, tetapi menenangkannya (“Don’t be so hard on yourself”) dengan fakta: nilai 61 jauh di atas batas lulus 40 dan rata-rata 55.",
  [("You’ve done better than most people.", "Kamu berhasil lebih baik daripada kebanyakan orang."), ("That’s a decent score, you know.", "Itu nilai yang lumayan, lho.")],
  ["be hard on yourself = terlalu keras menyalahkan diri; kalimat ini menenangkan.", "pass mark = nilai batas lulus; average = rata-rata."])))

CLIPS.append(dict(id='c5', topic='Pengumuman kampus tentang perpustakaan yang tutup lebih awal',
 lines=[('m', "Attention, students. The library will close at six tonight instead of ten because of building work. Study rooms in the Hamilton Building will stay open until eleven, and you can book them online.",
         "Perhatian, para mahasiswa. Perpustakaan akan tutup pukul enam malam ini, bukan pukul sepuluh, karena ada pekerjaan konstruksi. Ruang belajar di Gedung Hamilton tetap buka sampai pukul sebelas, dan dapat dipesan secara daring.")],
 q=Q("Where can students study after six o’clock tonight?", 'tersurat: lokasi',
  "In the study rooms of the Hamilton Building.",
  [("In the library, until ten o’clock.", "Perpustakaan tutup pukul enam, bukan sepuluh. Contoh: “The library stays open until ten.” = Perpustakaan buka sampai pukul sepuluh."),
   ("In the student café, until eleven.", "Kafe tidak disebut; pukul sebelas adalah jam tutup ruang belajar. Contoh: “The café closes at eleven.” = Kafe tutup pukul sebelas."),
   ("In the main hall, without booking.", "Aula tidak disebut, dan ruang belajar perlu dipesan. Contoh: “The hall is open to everyone.” = Aula terbuka bagi semua orang.")],
  "“Study rooms in the Hamilton Building will stay open until eleven, and you can book them online.” = ruang belajar Gedung Hamilton.",
  [("The labs in the east wing will stay open late.", "Laboratorium di sayap timur akan buka sampai larut."), ("You can reserve a desk online.", "Anda dapat memesan meja secara daring.")],
  ["instead of = bukan; because of + nomina = karena (nomina).", "Dua jam disebut: six (tutup perpustakaan) dan eleven (tutup ruang belajar); jangan tertukar."])))

for c in CLIPS:
    c['q']['why'] = [w if w is not None else 'Benar.' for w in c['q']['why']]

GRAMMAR = [
 dict(h="She suggested taking a part-time course.  /  He admitted that he had struggled.  /  They insisted on paying the fees.  /  The tutor advised us to read more.",
  mean="<b>Kata kerja pelapor (reporting verbs) dan polanya</b>: <i>suggest, recommend, admit, deny, mention</i> + V-ing atau <i>that</i>-clause; <i>insist on, apologise for, accuse … of</i> + V-ing; <i>agree, refuse, promise, offer, threaten</i> + <i>to</i> V1; <i>advise, warn, remind, persuade, encourage</i> + objek + <i>to</i> V1. Dalam ucapan tak langsung, tense biasanya mundur satu langkah (<i>“I am struggling” → he said he was struggling</i>) bila kata kerja pelapor berbentuk lampau.",
  ex=[("The lecturer denied having copied the essay.", "Dosen itu menyangkal telah menyalin esai tersebut."), ("Her mentor persuaded her to apply for the scheme.", "Pembimbingnya membujuknya untuk mendaftar program itu."), ("He admitted that he had never attended an oral exam before.", "Ia mengakui bahwa ia belum pernah mengikuti ujian lisan sebelumnya.")],
  note="Formal: <i>The committee recommended that the fee be reduced.</i> Sehari-hari: <i>They said we should pay less.</i> Jangan: <i>She suggested me to take</i>; benar: <i>She suggested that I take / taking</i>. Jangan: <i>He denied to have done</i>; benar: <i>He denied doing it</i>."),
 dict(h="If I had studied harder at school, I would have a better job now.  /  If she weren’t so shy, she would have asked more questions in the seminar.",
  mean="<b>Mixed conditionals (pengandaian campuran)</b>: <i>If + past perfect, would + V1</i> = syarat di masa lalu yang tidak terjadi, hasilnya terasa sekarang; <i>If + past simple, would have + V3</i> = keadaan yang tetap (sifat, situasi) yang mempengaruhi hasil di masa lalu. Bentuk <i>were</i> dipakai untuk semua subjek pada pengandaian formal.",
  ex=[("If Raymond hadn’t enrolled on the course, he would be unemployed now.", "Seandainya Raymond tidak mendaftar kursus itu, ia kini menganggur."), ("If the course weren’t so expensive, more people would have signed up.", "Seandainya kursusnya tidak semahal itu, lebih banyak orang yang akan mendaftar."), ("If I had listened to my parents, I wouldn’t be on an apprenticeship today.", "Seandainya saya mendengarkan orang tua saya, saya tidak akan menjalani magang hari ini.")],
  note="Formal: <i>Had she accepted the offer, she would now be earning a salary.</i> Sehari-hari: <i>If I’d taken it, I’d be earning money by now.</i> Jangan: <i>If I would have studied …</i>; benar: <i>If I had studied …</i>."),
 dict(h="Not only did he pass, but he also earned a distinction.  /  Rarely do adult learners get a second chance like this.  /  Only after she had finished the course did she realise how much she had learned.",
  mean="<b>Inversi untuk penekanan</b>: bila kalimat dibuka kata keterangan negatif atau pembatas (<i>not only, never, rarely, seldom, hardly … when, no sooner … than, only after/when/if, under no circumstances</i>), subjek dan auxiliary dibalik seperti kalimat tanya: <i>auxiliary + subjek + V</i>. Tanpa auxiliary, pakai <i>do/does/did</i>.",
  ex=[("Never had Raymond felt so nervous before an exam.", "Raymond belum pernah segugup itu sebelum ujian."), ("No sooner had the results come out than the offers arrived.", "Begitu hasil keluar, tawaran pun berdatangan."), ("Only when you try can you find out what you are capable of.", "Hanya ketika kamu mencoba, kamu dapat mengetahui kemampuanmu.")],
  note="Formal: <i>Under no circumstances will late submissions be accepted.</i> Sehari-hari: <i>We won’t take late work, whatever happens.</i> Jangan: <i>Rarely he reads</i>; benar: <i>Rarely does he read</i>. Dipakai di tulisan formal dan pidato, jarang di percakapan santai."),
]

VOCAB = [
 ("upskill", "/ʌpˈskɪl/", "meningkatkan keterampilan"),
 ("reskill", "/ˌriːˈskɪl/", "dilatih ulang untuk keterampilan baru"),
 ("apprenticeship", "/əˈpren.tɪs.ʃɪp/", "magang (pelatihan sambil bekerja)"),
 ("qualification", "/ˌkwɑː.lə.fɪˈkeɪ.ʃən/", "kualifikasi; ijazah"),
 ("tuition fees", "/tuˈɪʃ.ən fiːz/", "biaya kuliah"),
 ("curriculum", "/kəˈrɪk.jə.ləm/", "kurikulum"),
 ("assessment", "/əˈses.mənt/", "penilaian"),
 ("vocational", "/voʊˈkeɪ.ʃən.əl/", "kejuruan"),
 ("mentor", "/ˈmen.tɔːr/", "pembimbing; mentor"),
 ("distinction", "/dɪˈstɪŋk.ʃən/", "predikat istimewa"),
 ("scholarship", "/ˈskɑː.lɚ.ʃɪp/", "beasiswa"),
 ("lifelong learning", "/ˌlaɪfˈlɔːŋ ˈlɝː.nɪŋ/", "belajar sepanjang hayat"),
 ("drop out", "/drɑːp aʊt/", "putus sekolah; berhenti"),
 ("sign up for", "/saɪn ʌp fɔːr/", "mendaftar untuk"),
 ("brush up on", "/brʌʃ ʌp ɑːn/", "menyegarkan kembali (keterampilan)"),
 ("keep up with", "/kiːp ʌp wɪð/", "mengikuti perkembangan"),
 ("fall behind", "/fɔːl bɪˈhaɪnd/", "tertinggal"),
 ("take up", "/teɪk ʌp/", "mulai menekuni"),
]
