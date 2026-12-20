# -*- coding: utf-8 -*-
"""Data Listening 34 bagian B (5 dialog x 1 soal), bagian C (5 klip x 1 soal), grammar, vocab. Tema climate change and the energy transition."""
from en1221_qlib import Q

DIALOGS = []
CLIPS = []

DIALOGS.append(dict(id='d1', title='Dialog 1: At the car showroom', topic='Calon pembeli menanyakan mobil listrik dan biaya tambahan di showroom',
 intro='Dialogue one.',
 lines=[('f', "The range of two hundred and eighty miles is plenty for me, and charging at home overnight sounds cheap. Is there anything I should know before I decide?", "Jarak tempuh dua ratus delapan puluh mil sudah lebih dari cukup bagi saya, dan mengisi daya di rumah semalaman kedengarannya murah. Adakah yang perlu saya ketahui sebelum memutuskan?"),
        ('m', "Only one thing. You will need a home charger, and fitting it costs about nine hundred pounds, which isn’t included in the price of the car.", "Hanya satu hal. Anda perlu pengisi daya di rumah, dan pemasangannya sekitar sembilan ratus pound, yang tidak termasuk dalam harga mobil."),
        ('f', "I see. Then I’ll need to add that to my budget.", "Begitu. Kalau begitu saya perlu menambahkannya ke anggaran saya.")],
 q=Q("Which extra cost does the salesman mention?", 'tersurat: biaya tambahan',
  "Fitting a charger at home.",
  [("Yearly insurance for the battery.", "Asuransi baterai tidak disebut. Contoh: “Battery insurance is extra.” = Asuransi baterai biaya tambahan."),
   ("A monthly subscription for public chargers.", "Langganan pengisi daya umum tidak disebut. Contoh: “There’s a monthly charging subscription.” = Ada langganan pengisian bulanan."),
   ("A tax on cars with a long range.", "Pajak jarak tempuh tidak disebut. Contoh: “Long-range cars pay a higher tax.” = Mobil berjarak jauh membayar pajak lebih tinggi.")],
  "“You will need a home charger, and fitting it costs about nine hundred pounds, which isn’t included in the price of the car.” = biaya pemasangan pengisi daya di rumah.",
  [("The charger is sold separately.", "Pengisi dayanya dijual terpisah."), ("Installation isn’t covered by the price.", "Pemasangan tidak termasuk dalam harga.")],
  ["fit/install a charger = memasang; included in the price = termasuk dalam harga.", "Dengarkan kata only dan which: ia menandai hal tambahan yang penting."])))

DIALOGS.append(dict(id='d2', title='Dialog 2: The train to Lisbon', topic='Dua teman membahas perjalanan kereta panjang sebagai pengganti penerbangan',
 intro='Dialogue two.',
 lines=[('f', "I’ve decided not to fly to Lisbon this summer. I’m taking the train instead.", "Saya memutuskan tidak terbang ke Lisbon musim panas ini. Saya naik kereta saja."),
        ('m', "Instead? That’s eighteen hours each way. You’d spend half your holiday on the way there.", "Naik kereta saja? Itu delapan belas jam sekali jalan. Separuh liburanmu habis di perjalanan."),
        ('f', "I know. But I’ll have finished two books by the time I arrive.", "Saya tahu. Tapi saya sudah menamatkan dua buku saat tiba.")],
 q=Q("What does the man’s reaction suggest?", 'tersirat: sikap pembicara',
  "He thinks the journey is too long to be practical.",
  [("He admires her for choosing the train.", "Nadanya keberatan, bukan kagum. Contoh: “I really admire your choice.” = Saya sungguh kagum atas pilihanmu."),
   ("He wants to travel with her.", "Tidak ada ajakan ikut. Contoh: “Can I come with you?” = Bolehkah saya ikut?"),
   ("He has never travelled by train.", "Tidak ada petunjuk itu. Contoh: “I’ve never taken a train.” = Saya belum pernah naik kereta.")],
  "Ia tidak berkata “that’s impractical”, tetapi “Instead? Eighteen hours each way” dan “half your holiday on the way there”: ia menilai perjalanan itu terlalu lama untuk praktis.",
  [("It sounds exhausting to me.", "Kedengarannya melelahkan bagi saya."), ("I’d never have the time for that.", "Saya tak akan punya waktu untuk itu.")],
  ["Intonasi naik pada “Instead?” menunjukkan tak percaya atau keberatan.", "each way = sekali jalan; on the way there = dalam perjalanan ke sana."])))

DIALOGS.append(dict(id='d3', title='Dialog 3: The wind farm consultation', topic='Warga menanyakan cara menyampaikan keberatan pada konsultasi publik ladang angin',
 intro='Dialogue three.',
 lines=[('m', "I’d like to object to the wind farm plan on the hill. Can I just send an email to the council?", "Saya ingin menyampaikan keberatan terhadap rencana ladang angin di bukit. Bisakah saya mengirim email saja kepada dewan?"),
        ('f', "I’m afraid not. Objections must be made in writing by post or through the form on our website, and the consultation closes on the ninth.", "Maaf, tidak bisa. Keberatan harus diajukan tertulis lewat pos atau melalui formulir di situs kami, dan konsultasi ditutup tanggal sembilan."),
        ('m', "The website form it is, then.", "Kalau begitu formulir di situs saja.")],
 q=Q("How may residents send in an objection?", 'tersurat: cara mengajukan',
  "By post or by using the website form.",
  [("By email to the council.", "Pegawai berkata email tidak diterima. Contoh: “Send it by email.” = Kirim lewat email."),
   ("By telephone, before the ninth.", "Telepon tidak disebut. Contoh: “Call us before Friday.” = Hubungi kami sebelum Jumat."),
   ("In person, at the town hall.", "Datang langsung tidak disebut. Contoh: “Come in person.” = Datanglah langsung.")],
  "“Objections must be made in writing by post or through the form on our website.” = lewat pos atau formulir situs.",
  [("Applications must be submitted online.", "Permohonan harus diajukan lewat daring."), ("Complaints can be made in writing only.", "Keluhan hanya dapat disampaikan secara tertulis.")],
  ["in writing = tertulis; the consultation closes on = konsultasi ditutup pada.", "I’m afraid not = maaf, tidak: menolak dengan sopan."])))

DIALOGS.append(dict(id='d4', title='Dialog 4: The company pledge', topic='Dua rekan kerja menanggapi janji perusahaan menjadi netral karbon',
 intro='Dialogue four.',
 lines=[('f', "Did you read the memo? The company has pledged to be carbon neutral by twenty thirty-five.", "Kamu sudah membaca memonya? Perusahaan berjanji menjadi netral karbon pada tahun dua ribu tiga puluh lima."),
        ('m', "Has it now? They pledged to go paperless by twenty twenty, and the printer on this floor still jams every morning.", "Oh ya? Mereka berjanji tanpa kertas pada tahun dua ribu dua puluh, dan printer di lantai ini masih macet setiap pagi.")],
 q=Q("What does the man imply about the new pledge?", 'tersirat: sikap skeptis',
  "He doubts that the company will keep it.",
  [("He is delighted that the target is so early.", "Nadanya sinis, bukan senang. Contoh: “I’m delighted about the early target.” = Saya senang targetnya cepat."),
   ("He thinks the printers should be replaced.", "Printer hanya contoh janji yang tak terpenuhi. Contoh: “We need new printers.” = Kita butuh printer baru."),
   ("He wants to work at home more often.", "Tidak ada kaitannya dengan bekerja dari rumah. Contoh: “I’d rather work from home.” = Saya lebih suka bekerja dari rumah.")],
  "Ia tidak berkata “I don’t believe it”, tetapi menanggapi dengan “Has it now?” dan mengingatkan janji bebas kertas yang gagal: ia meragukan janji baru akan ditepati.",
  [("I’ll believe it when I see it.", "Saya baru percaya kalau sudah melihatnya."), ("We’ve heard promises like that before.", "Kita sudah sering mendengar janji seperti itu.")],
  ["pledge = janji resmi; carbon neutral = netral karbon.", "Mengulang kata lawan bicara dengan nada sinis = tanda tidak percaya."])))

DIALOGS.append(dict(id='d5', title='Dialog 5: Turning the thermostat down', topic='Tetangga membandingkan penghematan energi setelah menurunkan termostat',
 intro='Dialogue five.',
 lines=[('f', "Since we turned the thermostat down by one degree, our heating bill has fallen by about eight per cent. We hardly notice the difference.", "Sejak kami menurunkan termostat satu derajat, tagihan pemanas kami turun sekitar delapan persen. Kami hampir tidak merasakan bedanya."),
        ('m', "Only one degree? We’ve gone down two, but we’ve had to wear jumpers indoors, so I’m not sure it’s worth it.", "Hanya satu derajat? Kami sudah turun dua derajat, tetapi kami harus memakai sweter di dalam rumah, jadi saya tidak yakin itu sepadan.")],
 q=Q("By how much has the woman’s heating bill fallen?", 'tersurat: besar penurunan',
  "By about eight per cent.",
  [("By about eighteen per cent.", "Eighteen dan eight berbeda; yang disebut eight. Contoh: “Prices fell by eighteen per cent.” = Harga turun delapan belas persen."),
   ("By about two per cent.", "Dua adalah jumlah derajat yang diturunkan pria itu, bukan persentase. Contoh: “We lowered it by two degrees.” = Kami menurunkannya dua derajat."),
   ("By about eighty per cent.", "Terlalu besar. Contoh: “The company cut eighty per cent of its waste.” = Perusahaan memangkas delapan puluh persen limbahnya.")],
  "“Our heating bill has fallen by about eight per cent.” = turun sekitar delapan persen.",
  [("Costs have dropped by eight per cent since June.", "Biaya turun delapan persen sejak Juni."), ("Our bill is down by a tenth.", "Tagihan kami turun sepersepuluh.")],
  ["fall by + persen = turun sebesar; by dipakai untuk selisih.", "Bedakan satu derajat (wanita), dua derajat (pria), dan delapan persen (tagihan)."])))

CLIPS.append(dict(id='c1', topic='Pesan suara dari penyedia energi tentang pemasangan meteran pintar',
 lines=[('m', "Hello, this is Brightside Energy. Your smart meter will be fitted on Thursday between eight and twelve. Please make sure someone is at home. If the time doesn’t suit you, call us before Tuesday.",
         "Halo, ini Brightside Energy. Meteran pintar Anda akan dipasang hari Kamis antara pukul delapan dan dua belas. Pastikan ada orang di rumah. Jika waktunya tidak cocok, hubungi kami sebelum hari Selasa.")],
 q=Q("What should a customer do if Thursday morning is inconvenient?", 'tersurat: tindakan pelanggan',
  "Call the company before Tuesday.",
  [("Leave the key with a neighbour.", "Tidak disebut soal kunci. Contoh: “Leave a key with a neighbour.” = Titip kunci pada tetangga."),
   ("Come to the office on Thursday afternoon.", "Tidak ada kunjungan ke kantor. Contoh: “Visit our office.” = Kunjungi kantor kami."),
   ("Send an email on Wednesday.", "Yang diminta menelepon sebelum Selasa, bukan Rabu lewat email. Contoh: “Email us by Wednesday.” = Kirim email sebelum Rabu.")],
  "“If the time doesn’t suit you, call us before Tuesday.” = hubungi sebelum Selasa.",
  [("Call us if the date doesn’t suit you.", "Hubungi kami bila tanggalnya tidak cocok."), ("Please ring back before Monday.", "Mohon telepon balik sebelum Senin.")],
  ["doesn’t suit you = tidak cocok untukmu; before + hari = paling lambat sebelum hari itu.", "Klip hanya diputar sekali: catat hari dan jam saat disebut."])))

CLIPS.append(dict(id='c2', topic='Iklan radio skema energi surya komunitas',
 lines=[('f', "Why wait for the sun to shine on your neighbour’s roof? Join Sunfield Community Energy and own a share in a local solar farm from just fifty pounds. Your share earns a return, and the power stays in the village.",
         "Mengapa menunggu matahari menyinari atap tetanggamu? Bergabunglah dengan Sunfield Community Energy dan miliki saham di ladang surya setempat mulai dari lima puluh pound saja. Sahammu menghasilkan imbal hasil, dan listriknya tetap di desa.")],
 q=Q("What is the smallest amount needed to join the scheme?", 'tersurat: syarat minimum',
  "Fifty pounds.",
  [("Fifteen pounds.", "Fifteen dan fifty mudah tertukar; yang disebut fifty. Contoh: “It’s only fifteen pounds a month.” = Hanya lima belas pound sebulan."),
   ("Five hundred pounds.", "Terlalu besar; yang disebut lima puluh. Contoh: “A share costs five hundred.” = Satu saham lima ratus."),
   ("One hundred pounds.", "Seratus tidak disebut. Contoh: “Membership is one hundred pounds.” = Keanggotaan seratus pound.")],
  "“Own a share in a local solar farm from just fifty pounds.” = mulai dari lima puluh pound.",
  [("Tickets start from just fifty pounds.", "Tiket mulai dari lima puluh pound saja."), ("You can invest from as little as fifty.", "Anda dapat berinvestasi mulai dari lima puluh saja.")],
  ["from just + jumlah = mulai dari sekecil; share = saham/bagian.", "Bedakan fifteen /fɪfˈtiːn/ dan fifty /ˈfɪfti/."])))

CLIPS.append(dict(id='c3', topic='Dua rekan kerja membicarakan gelombang panas dan pendingin udara kantor',
 lines=[('f', "That’s the fourth heatwave warning this summer, and the air conditioning in our office still isn’t fixed.", "Itu peringatan gelombang panas keempat musim panas ini, dan pendingin udara di kantor kita masih belum diperbaiki."),
        ('m', "At this rate, we’ll be holding our meetings in the car park.", "Kalau begini terus, rapat kita akan diadakan di tempat parkir.")],
 q=Q("What is the man suggesting?", 'tersirat: pesan tersirat',
  "That the office is becoming too hot to work in.",
  [("That meetings should be held outdoors permanently.", "Itu candaan, bukan usul serius. Contoh: “We should hold meetings outdoors.” = Kita sebaiknya rapat di luar."),
   ("That the car park is cooler than the office.", "Tidak ada perbandingan suhu yang disebut. Contoh: “It’s cooler outside.” = Di luar lebih sejuk."),
   ("That the heatwave warnings are exaggerated.", "Ia tidak meremehkan peringatan itu. Contoh: “The warnings are exaggerated.” = Peringatan itu berlebihan.")],
  "Ia tidak berkata “it is too hot”, tetapi bercanda bahwa mereka akan rapat di tempat parkir: kantor sudah terlalu panas dan keluhan tak ditanggapi.",
  [("It’s so hot in here that I can’t think.", "Begitu panas di sini sampai saya tak bisa berpikir."), ("We’ll melt if they don’t fix it.", "Kita akan meleleh bila tidak diperbaiki.")],
  ["At this rate = kalau terus begini; candaan ironis menyiratkan keluhan.", "Satu klip, satu pesan: cari inti keluhannya."])))

CLIPS.append(dict(id='c4', topic='Pengumuman toko tentang penghentian kantong plastik',
 lines=[('m', "Attention, shoppers. From the first of January, we will no longer provide plastic bags at the till. Reusable bags cost fifty pence, and paper bags cost ten.",
         "Perhatian, para pembeli. Mulai tanggal satu Januari, kami tidak lagi menyediakan kantong plastik di kasir. Kantong yang dapat dipakai ulang harganya lima puluh pence, dan kantong kertas sepuluh.")],
 q=Q("How much will a paper bag cost?", 'tersurat: harga',
  "Ten pence.",
  [("Fifty pence.", "Itu harga kantong yang dapat dipakai ulang. Contoh: “A reusable bag costs fifty pence.” = Kantong pakai ulang lima puluh pence."),
   ("Nothing, because paper bags are free.", "Kantong kertas dikenai biaya. Contoh: “Paper bags are free.” = Kantong kertas gratis."),
   ("One pound.", "Satu pound tidak disebut. Contoh: “A bag costs one pound.” = Satu kantong satu pound.")],
  "“Reusable bags cost fifty pence, and paper bags cost ten.” = kantong kertas sepuluh pence.",
  [("Paper bags cost ten pence each.", "Kantong kertas sepuluh pence per buah."), ("Plastic bags will be withdrawn on the first of January.", "Kantong plastik akan ditarik pada 1 Januari.")],
  ["no longer = tidak lagi; the till = kasir (BrE).", "Dua harga disebut berurutan: catat mana untuk kantong apa."])))

CLIPS.append(dict(id='c5', topic='Pasangan yang penerbangannya dibatalkan karena badai',
 lines=[('f', "That’s our flight cancelled again because of the storm, and it’s the third time this year.", "Penerbangan kita dibatalkan lagi karena badai, dan ini ketiga kalinya tahun ini."),
        ('m', "Honestly, maybe we should just take our holiday somewhere a lot closer to home next year.", "Jujur saja, mungkin tahun depan kita sebaiknya berlibur di tempat yang jauh lebih dekat dari rumah.")],
 q=Q("What does the man suggest?", 'tersirat: usul tersirat',
  "That staying nearer to home may be wiser.",
  [("That they should book a more expensive flight.", "Tidak ada usul membeli tiket mahal. Contoh: “Let’s book a business-class flight.” = Mari pesan kelas bisnis."),
   ("That the airline should pay them back.", "Ganti rugi tidak disebut. Contoh: “We want a refund.” = Kami ingin uang kembali."),
   ("That storms never happen at home.", "Tidak ada klaim itu. Contoh: “There are no storms here.” = Tidak ada badai di sini.")],
  "Ia tidak berkata “let’s stay in the country”, tetapi “maybe we should just take our holiday somewhere a lot closer to home”: setelah tiga pembatalan, liburan dekat rumah lebih masuk akal.",
  [("Perhaps a holiday nearby would be less stressful.", "Mungkin liburan di dekat sini kurang menegangkan."), ("We could try somewhere we can drive to.", "Kita bisa mencoba tempat yang bisa dijangkau dengan mobil.")],
  ["maybe we should … = usul halus; closer to home = dekat dari rumah.", "Fakta (dibatalkan tiga kali) mengarah pada saran di akhir."])))

for c in CLIPS:
    c['q']['why'] = [w if w is not None else 'Benar.' for w in c['q']['why']]

GRAMMAR = [
 dict(h="Rents have gone up so quickly that …  /  It was such a good deal that …  /  He had panels fitted in order to cut his bills.",
  mean="<b>Hasil dan tujuan</b>: <i>so + adjektiva/adverbia + that</i> dan <i>such (a/an) + (adjektiva) + nomina + that</i> menyatakan akibat; <i>to / in order to / so as to + V1</i> dan <i>so that + klausa</i> menyatakan tujuan. Bentuk negatifnya <i>so as not to + V1</i>. Setelah <i>so that</i> sering ada modal (<i>can, could, will, would</i>).",
  ex=[("The price of electricity rose so sharply that he fitted solar panels.", "Harga listrik naik begitu tajam sehingga ia memasang panel surya."), ("It was such an old house that a heat pump alone would not work.", "Rumah itu begitu tua sehingga pompa panas saja tidak akan berhasil."), ("They closed the factory so as not to lose more money.", "Mereka menutup pabrik agar tidak lebih rugi.")],
  note="Formal: <i>The plant was closed in order to reduce emissions.</i> Sehari-hari: <i>They shut it so that they’d save money.</i> Jangan: <i>so a good deal that</i>; benar: <i>such a good deal that</i>. Jangan: <i>in order for to reduce</i>; benar: <i>in order to reduce</i>."),
 dict(h="The scheme is likely to create jobs.  /  The turbines are expected to be fitted by June.  /  By 2035 the firm will have cut its emissions by half.",
  mean="<b>Prediksi dan bahasa berhati-hati (hedging)</b>: <i>is likely to / is bound to / is set to / is expected to + V1</i> untuk perkiraan; <i>will have + V3</i> (future perfect) untuk hal yang sudah selesai pada waktu tertentu; <i>may well, tend to, appear to, seem to, to some extent</i> melunakkan klaim.",
  ex=[("Energy bills are likely to rise again next winter.", "Tagihan energi kemungkinan naik lagi musim dingin depan."), ("Wind power is set to overtake coal by the end of the decade.", "Tenaga angin diperkirakan melampaui batu bara pada akhir dekade ini."), ("The plan appears to have worked, at least to some extent.", "Rencana itu tampaknya berhasil, setidaknya sampai taraf tertentu.")],
  note="Formal: <i>It is widely expected that emissions will have peaked by then.</i> Sehari-hari: <i>It’ll probably get pricier.</i> Jangan menyatakan prediksi seolah fakta: <i>Prices will definitely double</i> kurang aman; tulis <i>are likely to double</i>."),
 dict(h="a sharp rise in emissions  /  a reduction in costs  /  the closure of the plant  /  a growing dependence on imports",
  mean="<b>Nominalisasi dan frasa nomina akademik</b>: kata kerja atau adjektiva diubah menjadi nomina (<i>rise → a rise, reduce → a reduction, close → closure, depend → dependence</i>) dan dipadukan dengan preposisi tetap: <i>a rise in, a reduction in, a demand for, a shift to/towards, a dependence on</i>. Gaya ini membuat tulisan padat dan formal.",
  ex=[("There has been a steady fall in the cost of solar panels.", "Telah terjadi penurunan stabil pada biaya panel surya."), ("The shift towards renewables has created new jobs.", "Peralihan ke energi terbarukan telah menciptakan lapangan kerja baru."), ("Our dependence on gas leaves households exposed to price shocks.", "Ketergantungan kita pada gas membuat rumah tangga rentan terhadap lonjakan harga.")],
  note="Formal: <i>The closure of the plant resulted in a substantial loss of jobs.</i> Sehari-hari: <i>When they shut the plant, loads of people lost their jobs.</i> Jangan: <i>a rise of emissions</i>; benar: <i>a rise in emissions</i>."),
]

VOCAB = [
 ("renewable energy", "/rɪˈnuː.ə.bəl ˈen.ɚ.dʒi/", "energi terbarukan"),
 ("emissions", "/ɪˈmɪʃ.ənz/", "emisi (gas buang)"),
 ("carbon neutral", "/ˈkɑːr.bən ˈnuː.trəl/", "netral karbon"),
 ("fossil fuel", "/ˈfɑː.səl fjuːl/", "bahan bakar fosil"),
 ("grid", "/ɡrɪd/", "jaringan listrik"),
 ("heat pump", "/ˈhiːt pʌmp/", "pompa panas"),
 ("insulation", "/ˌɪn.sjəˈleɪ.ʃən/", "isolasi (panas)"),
 ("retrofit", "/ˈret.roʊ.fɪt/", "memasang perlengkapan baru pada bangunan lama"),
 ("offshore", "/ˌɑːfˈʃɔːr/", "lepas pantai"),
 ("turbine", "/ˈtɝː.baɪn/", "turbin"),
 ("subsidy", "/ˈsʌb.sə.di/", "subsidi"),
 ("grant", "/ɡrænt/", "hibah"),
 ("heatwave", "/ˈhiːt.weɪv/", "gelombang panas"),
 ("surplus", "/ˈsɝː.pləs/", "kelebihan; surplus"),
 ("pledge", "/pledʒ/", "janji resmi; berjanji"),
 ("phase out", "/feɪz aʊt/", "menghentikan secara bertahap"),
 ("cut down on", "/kʌt daʊn ɑːn/", "mengurangi"),
 ("left behind", "/left bɪˈhaɪnd/", "tertinggal"),
]
