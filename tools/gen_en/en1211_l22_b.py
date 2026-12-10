# -*- coding: utf-8 -*-
"""Data Listening 22 bagian B (5 dialog x 1 soal), bagian C (5 klip x 1 soal), grammar, vocab. Tema AI sehari-hari."""
from en1211_qlib import Q

DIALOGS = []
CLIPS = []

DIALOGS.append(dict(id='d1', title='Dialog 1: A call to the helpdesk', topic='Chatbot layanan pelanggan dan pembatalan kontrak',
 intro='Dialogue one.',
 lines=[('m', "Hello. I’ve spent twenty minutes with your chatbot, and it keeps offering me a new phone when all I want is to cancel my contract.", "Halo. Saya sudah dua puluh menit bersama chatbot Anda, dan ia terus menawari saya ponsel baru padahal saya hanya ingin membatalkan kontrak."),
        ('f', "I’m sorry about that. The chatbot is only set up for billing questions. Cancellations have to be handled by a person, so I’ll take care of it for you now. Could I have your account number?", "Mohon maaf. Chatbot itu hanya disiapkan untuk pertanyaan tagihan. Pembatalan harus ditangani manusia, jadi saya akan mengurusnya sekarang. Boleh saya minta nomor akun Anda?")],
 q=Q("What will the woman do?", 'tersurat: tindakan petugas',
  "Deal with the cancellation herself.",
  [("Send him a new phone.", "Ponsel baru justru ditawarkan chatbot yang tidak ia inginkan. Contoh: “We can send you a new phone.” = Kami bisa mengirimi Anda ponsel baru."),
   ("Reset the chatbot for him.", "Tidak ada tawaran mengatur ulang chatbot. Contoh: “Let me reset the system.” = Biar saya atur ulang sistemnya."),
   ("Ask him to wait twenty more minutes.", "Dua puluh menit adalah lamanya ia memakai chatbot. Contoh: “Please wait twenty minutes.” = Mohon tunggu dua puluh menit.")],
  "“Cancellations have to be handled by a person, so I’ll take care of it for you now.” = pembatalan harus oleh manusia, maka ia mengurusnya sendiri.",
  [("I’ll take care of it personally.", "Saya akan mengurusnya sendiri."), ("A person has to handle this request.", "Seorang manusia harus menangani permintaan ini.")],
  ["take care of = mengurus, menangani.", "be set up for = disiapkan untuk (fungsi tertentu)."])))

DIALOGS.append(dict(id='d2', title='Dialog 2: After the meeting', topic='Ringkasan rapat buatan AI',
 intro='Dialogue two.',
 lines=[('f', "Did you read the minutes that the AI tool produced for yesterday’s meeting?", "Sudahkah kamu membaca notulen yang dibuat alat AI untuk rapat kemarin?"),
        ('m', "I did. They were very tidy, but they say we agreed to cut the budget by ten percent. Nobody agreed to that. We only discussed it.", "Sudah. Notulennya sangat rapi, tetapi tertulis kita setuju memotong anggaran sepuluh persen. Tidak ada yang setuju. Kita hanya membahasnya."),
        ('f', "Exactly. That’s why I never send those summaries out without reading them first.", "Tepat. Itulah sebabnya saya tak pernah mengirim ringkasan seperti itu tanpa membacanya dulu.")],
 q=Q("What does the woman imply?", 'tersirat: maksud pembicara',
  "AI summaries should be checked by a person before they are shared.",
  [("The meeting should never have been held.", "Ia tidak mempersoalkan rapatnya. Contoh: “The meeting was a waste of time.” = Rapat itu buang waktu."),
   ("The budget was cut by ten percent.", "Pemotongan itu hanya ditulis alat AI; tidak pernah disepakati. Contoh: “We cut the budget by ten percent.” = Kami memotong anggaran sepuluh persen."),
   ("The tool should be deleted at once.", "Ia tetap memakai alatnya, hanya memeriksanya. Contoh: “Delete the app immediately.” = Hapus aplikasinya segera.")],
  "“I never send those summaries out without reading them first” = ia selalu memeriksa dulu. Tidak diucapkan sebagai nasihat, tetapi jelas maksudnya.",
  [("Never trust a summary you haven’t read.", "Jangan percaya ringkasan yang belum kamu baca."), ("Always double-check before sending it out.", "Selalu periksa ulang sebelum mengirimkannya.")],
  ["without + V-ing = tanpa (melakukan).", "Soal tersirat: lihat kebiasaan pembicara (I never …) untuk menebak sarannya."])))

DIALOGS.append(dict(id='d3', title='Dialog 3: A talk with a teacher', topic='Memakai AI untuk esai kuliah',
 intro='Dialogue three.',
 lines=[('f', "Your essay is well organised, but the second half sounds very different from the first. Did you use an AI tool?", "Esaimu tersusun baik, tetapi paruh kedua terdengar sangat berbeda dari paruh pertama. Apakah kamu memakai alat AI?"),
        ('m', "Only to brainstorm ideas and to check my grammar. I wrote every sentence myself.", "Hanya untuk mencari ide dan memeriksa tata bahasa. Setiap kalimatnya saya tulis sendiri."),
        ('f', "That’s acceptable as long as you say so. Next time, please add a short note at the end explaining how you used it.", "Itu dapat diterima asalkan kamu mengatakannya. Lain kali, tolong tambahkan catatan singkat di akhir yang menjelaskan cara kamu memakainya.")],
 q=Q("What does the teacher ask the student to do in future?", 'tersurat: permintaan guru',
  "Add a note explaining how AI was used.",
  [("Stop using grammar checkers completely.", "Ia mengatakan pemakaian itu dapat diterima. Contoh: “Don’t use any tools.” = Jangan pakai alat apa pun."),
   ("Rewrite the first half of the essay.", "Tidak ada permintaan menulis ulang. Contoh: “Rewrite the introduction.” = Tulis ulang pendahuluannya."),
   ("Submit the essay a week earlier.", "Tenggat tidak dibahas. Contoh: “Hand it in a week earlier.” = Kumpulkan seminggu lebih awal.")],
  "“Next time, please add a short note at the end explaining how you used it.” = lain kali tambahkan catatan singkat tentang cara memakai AI.",
  [("Please state clearly which tools you used.", "Tolong sebutkan dengan jelas alat apa yang kamu pakai."), ("Add a footnote about the software.", "Tambahkan catatan kaki tentang perangkat lunaknya.")],
  ["as long as = asalkan (syarat).", "brainstorm = mengumpulkan ide secara spontan."])))

DIALOGS.append(dict(id='d4', title='Dialog 4: At the radiology desk', topic='Pemindaian medis dan peran dokter',
 intro='Dialogue four.',
 lines=[('m', "Is it true that a computer will look at my scan before the doctor does?", "Benarkah komputer akan melihat hasil pindai saya sebelum dokter?"),
        ('f', "Yes, it highlights anything unusual so that nothing is missed. But Dr Reyes makes the final decision, and she will go through the results with you tomorrow at nine.", "Ya, ia menandai apa pun yang tidak biasa supaya tidak ada yang terlewat. Tetapi Dr Reyes yang mengambil keputusan akhir, dan beliau akan membahas hasilnya bersama Anda besok pukul sembilan."),
        ('m', "Good. I’d feel uneasy if it were left to a machine alone.", "Bagus. Saya akan merasa tidak tenang jika diserahkan kepada mesin saja.")],
 q=Q("What can we infer about the man?", 'tersirat: sikap pasien',
  "He is more comfortable because a doctor will make the final decision.",
  [("He refuses to have the scan.", "Ia tidak menolak; ia hanya bertanya lalu merasa lega. Contoh: “I refuse to have the scan.” = Saya menolak dipindai."),
   ("He prefers a computer to a doctor.", "Ia justru tidak nyaman bila hanya mesin. Contoh: “I trust machines more than people.” = Saya lebih percaya mesin daripada orang."),
   ("He wants the appointment moved to tonight.", "Jadwal tidak diubah; besok pukul sembilan. Contoh: “Can we meet tonight?” = Bisakah kita bertemu malam ini?")],
  "“I’d feel uneasy if it were left to a machine alone” = ia tak nyaman jika hanya mesin. Karena dokter memutuskan, ia lebih tenang; ini inferensi, bukan kalimat langsung.",
  [("I’m glad a real person is in charge.", "Saya senang ada orang sungguhan yang bertanggung jawab."), ("A human has the last word.", "Manusia punya keputusan akhir.")],
  ["I’d feel uneasy if it were … = kalimat pengandaian: ia tidak mau pengandaian itu terjadi.", "have the last word = punya keputusan akhir."])))

DIALOGS.append(dict(id='d5', title='Dialog 5: On the way to a wedding', topic='Aplikasi navigasi dan rute yang lebih panjang',
 intro='Dialogue five.',
 lines=[('f', "The app says we should take the coast road, but that adds twenty minutes.", "Aplikasinya menyuruh kita lewat jalan pantai, tetapi itu menambah dua puluh menit."),
        ('m', "It’s probably avoiding the roadworks on the motorway. Last month it saved me from a two-hour jam.", "Mungkin ia menghindari perbaikan jalan di jalan tol. Bulan lalu ia menyelamatkan saya dari macet dua jam."),
        ('f', "Fine, I’ll trust it. But if we’re late for the ceremony, you’re the one explaining to my aunt.", "Baiklah, aku percaya. Tapi kalau kita terlambat ke upacara, kamu yang menjelaskan kepada bibiku.")],
 q=Q("Why does the man trust the app?", 'tersurat: alasan percaya',
  "It once helped him avoid a long traffic jam.",
  [("It is always faster than the motorway.", "Rute pantai malah menambah dua puluh menit. Contoh: “It’s faster by the motorway.” = Lebih cepat lewat jalan tol."),
   ("His aunt recommended it.", "Bibinya hanyalah orang yang akan ia jelaskan keterlambatan. Contoh: “My aunt recommended this café.” = Bibi saya merekomendasikan kafe ini."),
   ("It is free to download.", "Harga aplikasi tidak dibahas. Contoh: “The app is free.” = Aplikasinya gratis.")],
  "“Last month it saved me from a two-hour jam.” = bulan lalu aplikasi itu menyelamatkannya dari macet dua jam; dari pengalaman itulah ia percaya.",
  [("It saved us from a huge delay.", "Itu menyelamatkan kami dari keterlambatan besar."), ("I trust it because it worked last time.", "Saya percaya karena sebelumnya berhasil.")],
  ["save someone from + noun = menyelamatkan dari.", "roadworks = perbaikan jalan (BrE); jam = kemacetan."])))

# ---------- Bagian C: klip 10-15 detik ----------
CLIPS.append(dict(id='c1', topic='Pengingat otomatis dari klinik gigi',
 lines=[('f', "Hello, this is an automated reminder from Bright Smile Dental. Your appointment is tomorrow at ten thirty. If you cannot attend, please press two, or a missed-visit fee will be added to your account.",
         "Halo, ini pengingat otomatis dari Bright Smile Dental. Janji temu Anda besok pukul sepuluh tiga puluh. Jika tidak bisa hadir, tekan dua, atau biaya ketidakhadiran akan ditambahkan ke akun Anda.")],
 q=Q("What happens if the patient neither attends nor presses two?", 'tersurat: konsekuensi',
  "A fee is added to the account.",
  [("The appointment is moved automatically.", "Pesan tidak menyebut penjadwalan ulang otomatis. Contoh: “We will rebook you automatically.” = Kami akan menjadwalkan ulang Anda secara otomatis."),
   ("The dentist calls the patient at home.", "Tidak ada janji menelepon. Contoh: “The dentist will call you.” = Dokter gigi akan menelepon Anda."),
   ("Nothing happens.", "Ada konsekuensi: biaya. Contoh: “There is no charge.” = Tidak ada biaya.")],
  "“please press two, or a missed-visit fee will be added to your account” = jika tak menekan dua (dan tak hadir), biaya ditambahkan.",
  [("A late fee will be added to your bill.", "Denda keterlambatan akan ditambahkan ke tagihan Anda."), ("Press one to confirm, or we will release your slot.", "Tekan satu untuk konfirmasi, atau kami lepas jadwal Anda.")],
  ["or di sini = kalau tidak, (konsekuensi).", "fee = biaya layanan; fine = denda."])))

CLIPS.append(dict(id='c2', topic='Iklan radio aplikasi pengedit foto',
 lines=[('m', "Spending hours editing holiday photos? With SnapFix, our smart app removes strangers and fixes the lighting in one tap. Download it free today, and your best memories will look their best.",
         "Menghabiskan berjam-jam mengedit foto liburan? Dengan SnapFix, aplikasi pintar kami menghapus orang asing dan memperbaiki pencahayaan dalam satu ketukan. Unduh gratis hari ini, dan kenangan terbaikmu akan tampil terbaik.")],
 q=Q("What is the advertisement’s main selling point?", 'tersirat: nilai jual iklan',
  "It saves time and effort.",
  [("It is the cheapest camera on the market.", "Yang dijual aplikasi, bukan kamera. Contoh: “The cheapest camera in town.” = Kamera termurah di kota."),
   ("It teaches people to take better photos.", "Tidak ada pelajaran memotret; aplikasi mengedit untuk Anda. Contoh: “Learn to take better photos.” = Belajar memotret lebih baik."),
   ("It stores photos for fifty years.", "Penyimpanan jangka panjang tidak disebut. Contoh: “We store your photos safely.” = Kami menyimpan foto Anda dengan aman.")],
  "Iklan tidak berkata “saves time”, tetapi membuka dengan “Spending hours editing …?” lalu menjanjikan “in one tap”. Itu menjual kecepatan dan kemudahan.",
  [("Editing made effortless in one tap.", "Mengedit jadi tanpa usaha dalam satu ketukan."), ("No more hours at the computer.", "Tak perlu lagi berjam-jam di depan komputer.")],
  ["Iklan sering membuka dengan pertanyaan tentang masalah, lalu menawarkan solusi.", "in one tap = hanya dengan satu sentuhan (cepat)."])))

CLIPS.append(dict(id='c3', topic='Instruksi di kantor tentang asisten menulis',
 lines=[('m', "Team, a quick reminder. The new writing assistant is fine for first drafts, but anything going to a client must be read and approved by a person before it leaves the building.",
         "Tim, sekadar pengingat. Asisten menulis yang baru boleh dipakai untuk draf pertama, tetapi apa pun yang dikirim ke klien harus dibaca dan disetujui oleh seseorang sebelum keluar dari kantor.")],
 q=Q("What must happen before a document goes to a client?", 'tersurat: aturan kantor',
  "A person must read and approve it.",
  [("The assistant must rewrite it twice.", "Aturan tidak menyebut penulisan ulang. Contoh: “Rewrite it twice.” = Tulis ulang dua kali."),
   ("The client must sign a form first.", "Klien tidak diminta apa pun. Contoh: “The client must sign the form.” = Klien harus menandatangani formulir."),
   ("It must be printed and stored.", "Pencetakan tidak disebut. Contoh: “Print and file it.” = Cetak dan arsipkan.")],
  "“anything going to a client must be read and approved by a person.” = dokumen untuk klien harus dibaca dan disetujui manusia.",
  [("Every report must be signed off by a manager.", "Setiap laporan harus disetujui manajer."), ("A human has to check it first.", "Seorang manusia harus memeriksanya dulu.")],
  ["must be + V3 = kewajiban pasif.", "sign off on = menyetujui secara resmi."])))

CLIPS.append(dict(id='c4', topic='Dua orang membicarakan kasir mandiri',
 lines=[('f', "Did the self-checkout accept your coupon?", "Apakah kasir mandiri menerima kuponmu?"),
        ('m', "No, it froze twice, so I joined the queue at the till. Honestly, I’d rather wait for a real cashier than argue with a machine.", "Tidak, ia macet dua kali, jadi aku antre di kasir biasa. Jujur, aku lebih suka menunggu kasir sungguhan daripada berdebat dengan mesin.")],
 q=Q("What does the man imply?", 'tersirat: maksud pembicara',
  "Human cashiers are less frustrating than the machines.",
  [("The coupon had already expired.", "Penyebab ia pindah antrean adalah mesin macet. Contoh: “The coupon has expired.” = Kuponnya kedaluwarsa."),
   ("The queue at the till was very short.", "Panjang antrean tidak disebut. Contoh: “There was no queue.” = Tak ada antrean."),
   ("He enjoys using self-checkouts.", "Ia lebih suka kasir sungguhan. Contoh: “I love self-checkouts.” = Saya suka kasir mandiri.")],
  "“I’d rather wait for a real cashier than argue with a machine” = ia lebih memilih kasir manusia meskipun harus menunggu. Mesin membuatnya jengkel.",
  [("I’d rather deal with a person than a machine.", "Saya lebih suka berurusan dengan orang daripada mesin."), ("The machine drove me mad.", "Mesin itu membuatku gila.")],
  ["would rather + V1 + than + V1 = lebih memilih A daripada B.", "till = kasir (BrE); queue = antre."])))

CLIPS.append(dict(id='c5', topic='Pengumuman di perpustakaan',
 lines=[('f', "Attention, please. This afternoon’s workshop on AI research tools has been moved from Room Four to the main hall, because so many people have signed up. It will begin at two o’clock, as planned.",
         "Perhatian, mohon. Lokakarya sore ini tentang alat riset AI dipindahkan dari Ruang Empat ke aula utama, karena begitu banyak orang yang mendaftar. Acara dimulai pukul dua, sesuai rencana.")],
 q=Q("What can be inferred from the announcement?", 'tersirat: kesimpulan dari pengumuman',
  "The workshop is more popular than expected.",
  [("The workshop has been cancelled.", "Acara tetap berjalan, hanya pindah ruang. Contoh: “The workshop is cancelled.” = Lokakarya dibatalkan."),
   ("The workshop will start later than planned.", "Waktu tetap pukul dua. Contoh: “It will start an hour later.” = Acara dimulai sejam lebih lambat."),
   ("The library is closing early today.", "Jam tutup tidak disebut. Contoh: “The library closes at noon.” = Perpustakaan tutup tengah hari.")],
  "Kalimat “because so many people have signed up” menunjukkan peminat melebihi dugaan sehingga ruangan diganti: lokakarya lebih populer daripada perkiraan.",
  [("The event drew a bigger crowd than we expected.", "Acara itu menarik kerumunan lebih besar dari perkiraan."), ("They had to find a larger room.", "Mereka harus mencari ruang lebih besar.")],
  ["sign up (for) = mendaftar; be moved from A to B = dipindah dari A ke B.", "as planned = sesuai rencana (waktu tidak berubah)."])))

for c in CLIPS:
    c['q']['why'] = [w if w is not None else 'Benar.' for w in c['q']['why']]

GRAMMAR = [
 dict(h="Rarely do algorithms explain themselves. / Not only did the model reject him, but it also gave no reason.",
  mean="<b>Inversion</b> (inversi subjek-kata bantu) setelah ungkapan negatif atau pembatas di awal kalimat untuk menekankan: <i>Never, Rarely, Seldom, Hardly … when, No sooner … than, Not only … but also, Only after/when, Little</i>. Urutannya: <i>ungkapan + auxiliary + subjek + V</i>. Tanpa auxiliary, pakai <i>do/does/did</i>.",
  ex=[("Never had Marta seen so many robots at once.", "Marta belum pernah melihat begitu banyak robot sekaligus."), ("Not only did the system reject him, but it also gave no reason.", "Sistem itu bukan hanya menolaknya, tetapi juga tak memberi alasan."), ("Only after Daniel complained did the bank review the case.", "Barulah setelah Daniel mengeluh, bank meninjau kasusnya.")],
  note="Formal: <i>Rarely do such systems explain their decisions.</i> Sehari-hari: <i>Those systems hardly ever explain what they decide.</i> Jangan membalik klausa kedua pada not only … but also."),
 dict(h="The system is said to have assessed the risk. / It is believed that the model is biased.",
  mean="<b>Passive reporting structures</b>: <i>It is said/believed/reported/expected that + klausa</i> atau <i>Subjek + is said/believed/expected + to V1</i> (kejadian sekarang) / <i>to have + V3</i> (kejadian sebelumnya). Dipakai untuk menyampaikan pendapat umum tanpa menyebut pelakunya, sangat lazim di berita dan tulisan akademik.",
  ex=[("It is believed that the software was trained on old data.", "Diyakini bahwa perangkat lunak itu dilatih dengan data lama."), ("The model is said to have given lower scores to some postcodes.", "Model itu dikatakan telah memberi skor lebih rendah pada beberapa kode pos."), ("Robots are expected to take over many routine tasks.", "Robot diperkirakan akan mengambil alih banyak tugas rutin.")],
  note="Formal: <i>The bank is reported to be testing its software.</i> Sehari-hari: <i>People say the bank is testing its software.</i> Perhatikan: <i>to be + V-ing</i> untuk kejadian berlangsung, <i>to have + V3</i> untuk kejadian lampau."),
 dict(h="If the bank had tested its model, it wouldn’t be facing complaints now.",
  mean="<b>Mixed conditional</b> (pengandaian campuran): menghubungkan masa lalu yang tidak terjadi dengan akibat sekarang: <i>If + past perfect, would + V1</i> (akibat kini). Kebalikannya: <i>If + past simple, would have + V3</i> (sebab kini, akibat lampau).",
  ex=[("If the engineer had been honest, Marta would trust him more today.", "Andai sang insinyur jujur, Marta akan lebih percaya padanya sekarang."), ("If I weren’t so busy, I would have read the report yesterday.", "Andai saya tidak begitu sibuk, saya sudah membaca laporan itu kemarin."), ("Had the bank explained the decision, Daniel wouldn’t have felt so helpless.", "Seandainya bank menjelaskan keputusannya, Daniel tak akan merasa sedemikian tak berdaya.")],
  note="Formal: <i>Had the model been audited, the error would be obvious by now.</i> (inversi menggantikan if). Sehari-hari: <i>If they’d checked it, they’d know about the error already.</i>"),
]

VOCAB = [
 ("autonomous", "/ɔːˈtɑː.nə.məs/", "otonom; bekerja sendiri tanpa kendali langsung"),
 ("distribution centre", "/ˌdɪs.trəˈbjuː.ʃən ˈsen.t̬ɚ/", "pusat distribusi (gudang penyalur barang)"),
 ("redundant", "/rɪˈdʌn.dənt/", "diberhentikan karena tidak lagi dibutuhkan (BrE)"),
 ("early retirement", "/ˌɝː.li rɪˈtaɪr.mənt/", "pensiun dini"),
 ("baffled", "/ˈbæf.əld/", "bingung, tak habis pikir"),
 ("self-employed", "/ˌself.ɪmˈplɔɪd/", "bekerja mandiri; tidak digaji perusahaan"),
 ("entitled to", "/ɪnˈtaɪ.t̬əld tuː/", "berhak atas"),
 ("bias", "/ˈbaɪ.əs/", "bias; kecenderungan berat sebelah yang tidak adil"),
 ("take to (something)", "/teɪk tuː/", "menjadi menyukai; cepat terbiasa"),
 ("uneasy", "/ʌnˈiː.zi/", "gelisah, tidak tenang"),
 ("shrug", "/ʃrʌɡ/", "mengangkat bahu (tanda tak peduli)"),
 ("minutes (of a meeting)", "/ˈmɪn.ɪts/", "notulen rapat"),
 ("brainstorm", "/ˈbreɪn.stɔːrm/", "mengumpulkan ide secara bebas"),
 ("roadworks", "/ˈroʊd.wɝːks/", "perbaikan jalan (BrE)"),
 ("self-checkout", "/ˌself ˈtʃek.aʊt/", "kasir mandiri"),
 ("sign up", "/saɪn ʌp/", "mendaftar"),
 ("do without", "/duː wɪˈðaʊt/", "bisa hidup tanpa"),
]
