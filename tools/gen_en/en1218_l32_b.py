# -*- coding: utf-8 -*-
"""Data Listening 32 bagian B (5 dialog x 1 soal), bagian C (5 klip x 1 soal), grammar, vocab. Tema housing, gentrification, and urban living."""
from en1218_qlib import Q

DIALOGS = []
CLIPS = []

DIALOGS.append(dict(id='d1', title='Dialog 1: Viewing a flat', topic='Melihat flat sewaan dan menanyakan biaya di luar sewa',
 intro='Dialogue one.',
 lines=[('f', "The flat is lovely, and nine hundred and fifty pounds a month is within our budget. Does that include the bills?", "Flatnya bagus, dan sembilan ratus lima puluh pound sebulan masih dalam anggaran kami. Apakah itu sudah termasuk tagihan?"),
        ('m', "Water is included, but electricity and internet aren’t. There’s also a monthly service charge of eighty-five pounds, which covers the lift and the cleaning of the hallways.", "Air sudah termasuk, tetapi listrik dan internet tidak. Ada juga biaya layanan bulanan delapan puluh lima pound, yang mencakup lift dan kebersihan lorong."),
        ('f', "So it’s really more than a thousand before we’ve switched on a single light. Let me talk it over with my partner.", "Jadi sebenarnya lebih dari seribu sebelum kami menyalakan satu lampu pun. Biar saya bicarakan dengan pasangan saya.")],
 q=Q("Besides the rent, which cost does the agent mention?", 'tersurat: biaya tambahan',
  "A monthly service charge for the lift and cleaning.",
  [("A one-off fee for registering with the agency.", "Biaya pendaftaran tidak disebut. Contoh: “There’s a registration fee.” = Ada biaya pendaftaran."),
   ("A yearly payment for water.", "Air justru sudah termasuk. Contoh: “Water is included in the rent.” = Air termasuk dalam sewa."),
   ("A deposit of two months’ rent.", "Uang jaminan tidak disebut. Contoh: “The deposit is two months’ rent.” = Jaminannya sewa dua bulan.")],
  "“There’s also a monthly service charge of eighty-five pounds, which covers the lift and the cleaning of the hallways.” = biaya layanan bulanan.",
  [("The service charge covers the shared areas.", "Biaya layanan mencakup area bersama."), ("Utilities are not included in the rent.", "Utilitas tidak termasuk dalam sewa.")],
  ["service charge = biaya layanan gedung; the bills = tagihan listrik, air, dan sebagainya.", "Dengarkan kata also: ia menandai tambahan."])))

DIALOGS.append(dict(id='d2', title='Dialog 2: The site manager’s promises', topic='Tetangga mengeluhkan pengeboran proyek bangunan yang mulai terlalu pagi',
 intro='Dialogue two.',
 lines=[('m', "Sorry to knock so early, but the drilling started at seven again. I’m beginning to think about writing to the council.", "Maaf mengetuk sepagi ini, tetapi pengeboran mulai pukul tujuh lagi. Saya mulai berpikir untuk menulis kepada dewan kota."),
        ('f', "Don’t apologise. The site manager swore nothing would start before eight, and that’s the third time he’s sworn it.", "Jangan minta maaf. Manajer proyek bersumpah tidak ada yang mulai sebelum pukul delapan, dan itu sudah ketiga kalinya ia bersumpah."),
        ('m', "Right. Then a letter it is.", "Baik. Kalau begitu surat saja.")],
 q=Q("What does the woman imply about the site manager?", 'tersirat: penilaian terhadap orang',
  "His promises cannot be trusted.",
  [("He has been very helpful to the neighbours.", "Ia berulang kali ingkar, bukan membantu. Contoh: “He’s been really helpful.” = Ia sangat membantu."),
   ("He is new to the job and still learning.", "Tidak ada petunjuk ia baru. Contoh: “He’s only just started.” = Ia baru mulai."),
   ("He has already moved to another site.", "Ia masih bertugas di proyek itu. Contoh: “He’s left the project.” = Ia sudah meninggalkan proyek.")],
  "Ia tidak berkata “he lies”, tetapi menyebut manajer bersumpah tiga kali bahwa pekerjaan tidak mulai sebelum pukul delapan, padahal pengeboran tetap mulai pukul tujuh: janjinya tak dapat dipercaya.",
  [("He says one thing and does another.", "Ia mengatakan satu hal dan melakukan hal lain."), ("That’s the third broken promise.", "Itu janji ketiga yang dilanggar.")],
  ["swear (swore, sworn) = bersumpah; knock = mengetuk.", "Kunci: “that’s the third time” = pola janji yang berulang diingkari."])))

DIALOGS.append(dict(id='d3', title='Dialog 3: A third housemate', topic='Dua teman serumah menimbang menerima penghuni ketiga',
 intro='Dialogue three.',
 lines=[('f', "A third person would bring us down to six hundred each, but I do like having the kitchen to myself in the mornings.", "Penghuni ketiga akan menurunkan bagian kita menjadi enam ratus per orang, tetapi saya suka memiliki dapur untuk diri sendiri di pagi hari."),
        ('m', "I get that. But we’re paying eight hundred now, and the lease is up in March. Two hundred a month is a lot of mornings.", "Saya paham. Tetapi kita membayar delapan ratus sekarang, dan kontrak habis bulan Maret. Dua ratus sebulan itu banyak pagi."),
        ('f', "When you put it like that, I can’t really argue.", "Kalau kamu bilang begitu, saya tak bisa membantah.")],
 q=Q("What is the man suggesting?", 'tersirat: usulan pembicara',
  "That saving money should matter more than having privacy.",
  [("That they should move to a more expensive flat.", "Tujuannya menurunkan biaya. Contoh: “Let’s find a pricier place.” = Ayo cari tempat yang lebih mahal."),
   ("That the woman should leave the flat in March.", "Tidak ada saran agar ia pergi. Contoh: “You should move out in March.” = Kamu harus pindah bulan Maret."),
   ("That they should pay less rent by cooking at home.", "Penghematan datang dari penghuni tambahan. Contoh: “Cooking at home saves rent.” = Memasak di rumah menghemat sewa.")],
  "Ia tidak berkata “let’s take a third person”, tetapi menyebut sewa kini delapan ratus dan menyebut dua ratus sebulan sebagai “a lot of mornings”: penghematan lebih penting daripada dapur pribadi.",
  [("Two hundred a month beats a quiet kitchen.", "Dua ratus sebulan mengalahkan dapur yang sepi."), ("A little less privacy is a fair price to pay.", "Sedikit berkurangnya privasi adalah harga yang wajar.")],
  ["the lease is up = kontrak hampir berakhir; bring down = menurunkan.", "“A lot of mornings” = ungkapan kiasan: 200 pound sebanding banyak pagi tanpa dapur."])))

DIALOGS.append(dict(id='d4', title='Dialog 4: The waiting list', topic='Pegawai kantor perumahan menjelaskan perkiraan lama antre rumah sewa murah',
 intro='Dialogue four.',
 lines=[('f', "Your application is number three hundred and twelve on the list for a one-bedroom flat. Last year about forty households were housed every month.", "Pengajuan Anda nomor tiga ratus dua belas dalam daftar flat satu kamar. Tahun lalu sekitar empat puluh rumah tangga mendapat tempat tinggal tiap bulan."),
        ('m', "So how long do you think I’ll have to wait?", "Jadi menurut Anda berapa lama saya harus menunggu?"),
        ('f', "Roughly eight months, if the pace stays the same. But I can’t promise anything, because it depends on how many flats become available.", "Kira-kira delapan bulan, jika lajunya sama. Tetapi saya tak bisa menjanjikan apa pun, karena itu bergantung pada berapa banyak flat yang tersedia.")],
 q=Q("What does the officer say about the waiting time?", 'tersurat: perkiraan waktu',
  "It will be about eight months if the pace continues.",
  [("It will be exactly three months.", "Perkiraan yang disebut sekitar delapan bulan. Contoh: “You’ll wait exactly three months.” = Anda menunggu tepat tiga bulan."),
   ("It will be over three hundred months.", "Tiga ratus dua belas adalah nomor antrean, bukan bulan. Contoh: “You’re number three hundred and twelve.” = Anda nomor tiga ratus dua belas."),
   ("It cannot be estimated at all.", "Ia memberi perkiraan, hanya tanpa jaminan. Contoh: “I can’t give any estimate.” = Saya tak bisa memberi perkiraan apa pun.")],
  "“Roughly eight months, if the pace stays the same.” = sekitar delapan bulan jika lajunya sama.",
  [("The waiting time is roughly eight months.", "Waktu tunggunya kira-kira delapan bulan."), ("It depends on how many flats come up.", "Itu bergantung pada berapa banyak flat yang tersedia.")],
  ["roughly = kira-kira; household = rumah tangga; the list = daftar tunggu.", "312 / 40 ≈ 8: angka-angka itu mendasari perkiraan."])))

DIALOGS.append(dict(id='d5', title='Dialog 5: Going home for a while', topic='Seorang teman bercerita ingin pindah kembali ke kota asal karena biaya tempat tinggal',
 intro='Dialogue five.',
 lines=[('m', "So you’re really moving back to Leeds?", "Jadi kamu benar-benar pindah kembali ke Leeds?"),
        ('f', "My landlord wants another hundred pounds a month for a bedsit where I can touch both walls. My cousin has a spare room there, and my firm lets me work remotely.", "Pemilik kontrakan meminta tambahan seratus pound sebulan untuk kamar sempit tempat saya bisa menyentuh kedua dinding. Sepupu saya punya kamar kosong di sana, dan kantor saya mengizinkan bekerja jarak jauh."),
        ('m', "Is it for good?", "Untuk selamanya?"),
        ('f', "Let’s say it’s a year to catch my breath.", "Anggap saja setahun untuk mengatur napas.")],
 q=Q("What can be inferred about the woman’s decision?", 'tersirat: kesimpulan keputusan',
  "It is driven by housing costs and is probably temporary.",
  [("She has lost her job in the city.", "Kantornya mengizinkan kerja jarak jauh; ia tidak kehilangan pekerjaan. Contoh: “I’ve been laid off.” = Saya kena PHK."),
   ("She is moving because she dislikes her cousin.", "Sepupunya justru membantu dengan kamar kosong. Contoh: “I can’t stand my cousin.” = Saya tak tahan dengan sepupu saya."),
   ("She is leaving the city for good.", "Ia berkata “a year to catch my breath”, jadi sementara. Contoh: “I’m leaving for good.” = Saya pergi selamanya.")],
  "Ia tidak berkata “I can’t afford it”, tetapi menyebut kenaikan seratus pound untuk kamar sempit, kamar kosong sepupunya, dan “a year to catch my breath”: biaya tempat tinggal menjadi pemicu dan rencananya sementara.",
  [("It’s a stopgap, not a permanent move.", "Ini solusi sementara, bukan kepindahan permanen."), ("The rent rise pushed me to go.", "Kenaikan sewa mendorong saya pergi.")],
  ["bedsit = kamar sewa sempit satu ruang (BrE); catch one’s breath = mengatur napas, istirahat.", "for good = selamanya; kebalikannya: for a year."])))

CLIPS.append(dict(id='c1', topic='Pesan suara dari pemilik rumah tentang pemeriksaan',
 lines=[('m', "Hi, it’s Mr Patel, your landlord. I’ll be dropping by on Tuesday between ten and noon to inspect the boiler and the smoke alarms. If that doesn’t suit you, please text me by Monday evening.",
         "Halo, ini Pak Patel, pemilik rumah Anda. Saya akan mampir pada hari Selasa antara pukul sepuluh dan siang untuk memeriksa boiler dan alarm asap. Jika waktu itu tidak cocok, mohon kirim pesan sebelum Senin malam.")],
 q=Q("Why is the landlord going to visit?", 'tersurat: tujuan kunjungan',
  "To inspect the boiler and the smoke alarms.",
  [("To collect the rent in cash.", "Sewa tidak disebut. Contoh: “I’ll collect the rent on Tuesday.” = Saya akan mengambil sewa hari Selasa."),
   ("To show the flat to a new tenant.", "Penyewa baru tidak disebut. Contoh: “I’m bringing a new tenant round.” = Saya membawa penyewa baru."),
   ("To paint the walls of the flat.", "Pengecatan tidak disebut. Contoh: “I’ll paint the walls next week.” = Saya akan mengecat dinding minggu depan.")],
  "“I’ll be dropping by on Tuesday … to inspect the boiler and the smoke alarms.” = memeriksa boiler dan alarm asap.",
  [("He’s coming round to check the heating.", "Ia datang untuk memeriksa pemanas."), ("The landlord must inspect the alarms every year.", "Pemilik rumah wajib memeriksa alarm tiap tahun.")],
  ["drop by = mampir; inspect = memeriksa; suit = cocok.", "Kalimat kedua memberi tujuan; kalimat ketiga memberi tindakan jika waktunya tak cocok."])))

CLIPS.append(dict(id='c2', topic='Iklan radio hunian co-living',
 lines=[('f', "Tired of renting a room in a flat full of strangers? At Lumen Co-living, you get your own studio, a shared garden and a gym, and one monthly payment that includes every bill.",
         "Lelah menyewa kamar di flat penuh orang asing? Di Lumen Co-living, Anda mendapat studio sendiri, kebun bersama, dan gym, dengan satu pembayaran bulanan yang sudah mencakup semua tagihan.")],
 q=Q("What does the advertisement suggest that renters want?", 'tersirat: kebutuhan yang disiratkan',
  "Privacy and a single, predictable monthly cost.",
  [("A very large flat in the city centre.", "Iklan tidak menyebut flat besar atau pusat kota. Contoh: “A huge flat downtown.” = Flat besar di pusat kota."),
   ("The cheapest room available anywhere.", "Iklan tidak menyebut murah. Contoh: “The cheapest rooms in town.” = Kamar termurah di kota."),
   ("A landlord who lives in the building.", "Pemilik yang tinggal di gedung tidak disebut. Contoh: “The landlord lives upstairs.” = Pemilik rumah tinggal di lantai atas.")],
  "Iklan tidak berkata “you want privacy”, tetapi menanyakan apakah Anda lelah dengan orang asing, menawarkan studio sendiri, dan satu pembayaran dengan semua tagihan: privasi dan biaya yang mudah diprediksi.",
  [("Renters value their own space and simple payments.", "Penyewa menghargai ruang sendiri dan pembayaran yang sederhana."), ("No surprise bills is part of the appeal.", "Tidak ada tagihan kejutan merupakan bagian dari daya tariknya.")],
  ["Pertanyaan retoris di awal iklan menyiratkan masalah yang dikeluhkan.", "includes every bill = all-inclusive."])))

CLIPS.append(dict(id='c3', topic='Pengumuman bus tentang perubahan halte akibat perbaikan jalan',
 lines=[('f', "Passengers are advised that the number twelve bus will not stop at Market Square this weekend because of roadworks. Please use the temporary stop on Church Lane, two minutes’ walk away.",
         "Para penumpang diberi tahu bahwa bus nomor dua belas tidak akan berhenti di Market Square akhir pekan ini karena perbaikan jalan. Mohon gunakan halte sementara di Church Lane, dua menit berjalan kaki.")],
 q=Q("Where should passengers catch the bus this weekend?", 'tersurat: detail pengumuman',
  "At a temporary stop on Church Lane.",
  [("At Market Square as usual.", "Bus tidak berhenti di Market Square. Contoh: “The bus stops at Market Square.” = Bus berhenti di Market Square."),
   ("At the main station two miles away.", "Stasiun utama tidak disebut. Contoh: “Go to the main station.” = Pergilah ke stasiun utama."),
   ("On any street along the route.", "Harus di halte sementara. Contoh: “You can board anywhere.” = Anda boleh naik di mana saja.")],
  "“Please use the temporary stop on Church Lane, two minutes’ walk away.” = halte sementara di Church Lane.",
  [("The service is diverted because of roadworks.", "Layanan dialihkan karena perbaikan jalan."), ("Use the temporary stop instead.", "Gunakan halte sementara sebagai gantinya.")],
  ["roadworks = perbaikan jalan (BrE); temporary = sementara.", "Perintah di akhir pengumuman: “Please use …”."])))

CLIPS.append(dict(id='c4', topic='Dua tetangga membicarakan biaya izin parkir yang naik',
 lines=[('f', "Eighty pounds a year for a parking permit now? It was forty when we moved in.", "Delapan puluh pound setahun untuk izin parkir sekarang? Dulu empat puluh saat kita pindah."),
        ('m', "And half our old neighbours have already sold up. I wonder who this street is for these days.", "Dan separuh tetangga lama kita sudah menjual rumahnya. Saya heran jalan ini untuk siapa sekarang.")],
 q=Q("What is the man suggesting?", 'tersirat: pesan tersirat',
  "That rising costs are pushing long-term residents out.",
  [("That the parking permits are good value.", "Nadanya mengeluh, bukan memuji. Contoh: “It’s a bargain for forty.” = Itu murah untuk empat puluh."),
   ("That he wants to buy a second car.", "Mobil tidak dibahas. Contoh: “I’m buying a second car.” = Saya membeli mobil kedua."),
   ("That the neighbours have become friendlier.", "Tetangga lama justru pergi. Contoh: “The neighbours are friendlier now.” = Tetangga kini lebih ramah.")],
  "Ia tidak berkata “people are being priced out”, tetapi menyebut separuh tetangga lama telah menjual dan bertanya “who this street is for these days”: kenaikan biaya mengusir penghuni lama.",
  [("Longstanding residents can’t keep up with the costs.", "Penghuni lama tak sanggup mengimbangi biaya."), ("The area is changing, and not for the people who live here.", "Kawasan ini berubah, bukan untuk orang yang tinggal di sini.")],
  ["sell up = menjual semua (rumah/usaha) lalu pergi; permit = izin.", "Pertanyaan retoris “who is it for?” menyiratkan jawabannya: bukan untuk kita."])))

CLIPS.append(dict(id='c5', topic='Pesan otomatis dari agen properti tentang uang jaminan penahan',
 lines=[('m', "Thank you for registering with Parkview Lettings. A flat matching your search is now available. Viewings are by appointment only, and a holding deposit of one week’s rent is needed to reserve it.",
         "Terima kasih telah mendaftar di Parkview Lettings. Sebuah flat yang sesuai pencarian Anda kini tersedia. Kunjungan hanya dengan janji temu, dan uang jaminan penahan sebesar sewa satu minggu diperlukan untuk memesannya.")],
 q=Q("What must a customer pay to reserve the flat?", 'tersurat: syarat memesan',
  "A holding deposit of one week’s rent.",
  [("The full first month’s rent in advance.", "Yang disebut sewa satu minggu, bukan satu bulan. Contoh: “Pay one month’s rent upfront.” = Bayar sewa sebulan di muka."),
   ("A registration fee of fifty pounds.", "Biaya pendaftaran tidak disebut. Contoh: “There’s a fifty-pound fee.” = Ada biaya lima puluh pound."),
   ("Nothing, because viewings are free.", "Ada uang jaminan penahan untuk memesan. Contoh: “It’s free to reserve.” = Memesannya gratis.")],
  "“A holding deposit of one week’s rent is needed to reserve it.” = uang jaminan penahan sebesar sewa satu minggu.",
  [("A holding deposit secures the flat.", "Uang jaminan penahan mengamankan flat itu."), ("Viewings are by appointment only.", "Kunjungan hanya dengan janji temu.")],
  ["holding deposit = uang tanda jadi sebelum kontrak; by appointment = dengan janji temu.", "needed to + V1 = diperlukan untuk."])))

for c in CLIPS:
    c['q']['why'] = [w if w is not None else 'Benar.' for w in c['q']['why']]

GRAMMAR = [
 dict(h="Future rents would be set “in line with the market”. / The building has been bought by an investment company. / The flats are being refurbished.",
  mean="<b>Passive dengan modal dan aspek</b>: <i>be + past participle</i> untuk menyoroti objek/hasil. Bentuk: <i>would be set</i> (modal), <i>has been bought</i> (perfect), <i>are being refurbished</i> (continuous), <i>is said to have been</i> (pelaporan). Pelaku disebut dengan <i>by</i> hanya bila penting.",
  ex=[("Rents will be reviewed every spring.", "Sewa akan ditinjau setiap musim semi."), ("The estate has been sold to a developer.", "Kompleks itu telah dijual kepada pengembang."), ("The tower is said to have been built in 1965.", "Menara itu konon dibangun pada tahun 1965.")],
  note="Formal: <i>Tenants are required to be informed in writing.</i> Sehari-hari: <i>They’re doing up the whole block.</i> Hindari passive bila pelaku penting: <i>The landlord raised the rent</i> lebih jelas daripada <i>The rent was raised</i>."),
 dict(h="Built in the nineteen-sixties, the block was shabby but friendly. / Having signed the lease, she felt relieved.",
  mean="<b>Klausa participle</b> menggantikan klausa dengan subjek sama: <i>V-ing</i> (aktif, bersamaan), <i>V3</i> (pasif), <i>having + V3</i> (selesai lebih dulu). Subjek klausa participle harus sama dengan subjek klausa utama.",
  ex=[("Lined with cafés, the street attracts tourists.", "Dipenuhi kafe, jalan itu menarik wisatawan."), ("Having lost her job, she moved back home.", "Setelah kehilangan pekerjaan, ia pindah kembali ke rumah."), ("Not knowing the rules, he signed at once.", "Tidak mengetahui aturannya, ia langsung menandatangani.")],
  note="Formal: <i>Having reviewed the evidence, the council rejected the plan.</i> Sehari-hari: <i>After we’d looked at it, we said no.</i> Hindari <i>dangling participle</i>: <i>Walking down the road, the shop looked closed</i> keliru; subjek harus orangnya."),
 dict(h="What the napkin did not show was the season ticket. / It was the rent that finally pushed her to leave.",
  mean="<b>Kalimat belah (cleft sentences)</b> menyoroti satu bagian: <i>It is/was + bagian yang disorot + that/who …</i> dan <i>What + klausa + is/was …</i>. Dipakai untuk menekankan alasan, hasil, atau kontras dalam penjelasan atau esai.",
  ex=[("It was the lack of affordable flats that worried them.", "Kurangnya flat terjangkaulah yang mengkhawatirkan mereka."), ("What surprised me was how quickly prices rose.", "Yang mengejutkan saya adalah betapa cepatnya harga naik."), ("All she wanted was a quiet street.", "Yang ia inginkan hanyalah jalan yang tenang.")],
  note="Formal: <i>It is the cumulative cost, not the headline rent, that determines affordability.</i> Sehari-hari: <i>What I hate is the noise.</i> Pakai secukupnya; terlalu banyak cleft membuat tulisan terdengar berlebihan."),
]

VOCAB = [
 ("gentrification", "/ˌdʒen.trə.fɪˈkeɪ.ʃən/", "gentrifikasi (kawasan lama menjadi mahal dan menggusur penghuni lama)"),
 ("tenant", "/ˈten.ənt/", "penyewa"),
 ("landlord", "/ˈlænd.lɔːrd/", "pemilik rumah sewa"),
 ("lease", "/liːs/", "kontrak sewa; menyewakan"),
 ("eviction", "/ɪˈvɪk.ʃən/", "pengusiran dari tempat tinggal"),
 ("refurbish", "/ˌriːˈfɜːr.bɪʃ/", "merenovasi"),
 ("freehold", "/ˈfriː.hoʊld/", "hak milik penuh atas tanah dan bangunan"),
 ("service charge", "/ˈsɝː.vɪs tʃɑːrdʒ/", "biaya layanan gedung"),
 ("deposit", "/dɪˈpɑː.zɪt/", "uang jaminan; menyetor"),
 ("commute", "/kəˈmjuːt/", "bolak-balik ke tempat kerja"),
 ("affordable", "/əˈfɔːr.də.bəl/", "terjangkau"),
 ("displace", "/dɪsˈpleɪs/", "menggusur"),
 ("waiting list", "/ˈweɪ.tɪŋ lɪst/", "daftar tunggu"),
 ("in line with", "/ɪn laɪn wɪð/", "sejalan dengan; sesuai"),
 ("petition", "/pəˈtɪʃ.ən/", "petisi"),
 ("shabby", "/ˈʃæb.i/", "lusuh"),
 ("sell up", "/sel ʌp/", "menjual seluruh harta lalu pergi"),
 ("drop by", "/drɑːp baɪ/", "mampir"),
]
