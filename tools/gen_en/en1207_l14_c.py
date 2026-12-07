# -*- coding: utf-8 -*-
"""Data Listening 14 bagian C: lima klip pendek (10-15 detik) x 1 soal. Pertanyaan tidak dibacakan; ada di layar."""
CLIPS = []

CLIPS.append(dict(id='c1', topic='Pesan suara dari klinik gigi',
 lines=[('f', "Hi Dan, it’s Maria from the dental clinic. Your appointment has moved from Tuesday morning to Thursday at three. If that doesn’t suit you, ring us before Monday.",
         "Hai Dan, ini Maria dari klinik gigi. Janji temumu dipindah dari Selasa pagi ke Kamis jam tiga. Kalau itu tidak cocok untukmu, telepon kami sebelum hari Senin.")],
 q=dict(q="What should Dan do if Thursday doesn’t suit him?",
  o=["Come in on Tuesday as planned", "Phone the clinic before Monday", "Wait for a letter with a new date", "Cancel the appointment online"], a=1, kind='tersurat: instruksi dalam pesan suara',
  why=["Selasa pagi adalah jadwal lama yang sudah dipindah. Contoh: “The class has moved from Tuesday to Thursday.” = Kelasnya dipindah dari Selasa ke Kamis.",
       None,
       "Tidak ada surat yang disebut; pembicara meminta ia menelepon. Contoh: “We’ll send you a letter with the new date.” = Kami akan mengirim surat berisi tanggal baru.",
       "Pembatalan online tidak disebut. Contoh: “You can cancel online up to a day before.” = Kamu bisa membatalkan online sampai sehari sebelumnya."],
  right="Maria berkata “If that doesn’t suit you, ring us before Monday.” = kalau tidak cocok, telepon klinik sebelum hari Senin.",
  ex=[("Ring me if you’re running late.", "Telepon aku kalau kamu terlambat."), ("That time doesn’t suit me.", "Waktu itu tidak cocok untukku.")],
  tip=["“ring” (Inggris Britania) = menelepon, sama dengan “call”.", "Soal instruksi: cari kalimat “If …, (do) …” dan syarat waktunya (before Monday)."])))

CLIPS.append(dict(id='c2', topic='Pengumuman di bandara',
 lines=[('m', "Attention, passengers for flight two oh four to Madrid. Boarding has been delayed because of a technical fault. Please stay in the departure lounge and listen for further announcements.",
         "Perhatian, para penumpang penerbangan 204 tujuan Madrid. Boarding ditunda karena gangguan teknis. Harap tetap berada di ruang tunggu keberangkatan dan dengarkan pengumuman berikutnya.")],
 q=dict(q="What are the passengers asked to do?",
  o=["Go straight to the gate", "Rebook at the ticket desk", "Wait in the departure lounge", "Check the departure board"], a=2, kind='tersurat: permintaan pengumuman',
  why=["Boarding ditunda, jadi penumpang tidak diminta langsung ke gerbang. Contoh: “Please go straight to gate twelve.” = Silakan langsung ke gerbang dua belas.",
       "Tidak ada kata soal pemesanan ulang; penerbangannya hanya tertunda. Contoh: “You can rebook at the ticket desk.” = Kamu bisa memesan ulang di loket tiket.",
       None,
       "Papan keberangkatan tidak disebut; yang diminta adalah “listen for further announcements”. Contoh: “Check the board for your gate.” = Periksa papan untuk gerbangmu."],
  right="Pengumuman berkata “Please stay in the departure lounge and listen for further announcements.” = tetap di ruang tunggu dan dengarkan pengumuman berikutnya.",
  ex=[("Please stay in your seats.", "Harap tetap di tempat dudukmu."), ("Boarding has been delayed.", "Boarding telah ditunda.")],
  tip=["Dengar kata kerja sesudah “Please”: itu inti permintaannya.", "“further announcements” = pengumuman lanjutan; bukan melihat papan."])))

CLIPS.append(dict(id='c3', topic='Dua orang bicara sebelum penerbangan',
 lines=[('f', "Shouldn’t you be at the airport by now?", "Bukankah seharusnya kamu sudah di bandara sekarang?"),
        ('m', "I would be, if I hadn’t gone back for my passport. Check-in closes in forty minutes and the traffic’s terrible.",
         "Seharusnya begitu, kalau saja aku tidak kembali mengambil paspor. Check-in tutup empat puluh menit lagi dan lalu lintasnya parah.")],
 q=dict(q="What is the man most worried about?",
  o=["Missing his connecting flight", "Having forgotten his ticket", "Losing his passport", "Arriving too late to check in"], a=3, kind='tersirat: kekhawatiran pembicara',
  why=["Penerbangan sambungan tidak disebut. Contoh: “I might miss my connecting flight.” = Aku mungkin ketinggalan penerbangan sambunganku.",
       "Yang ia lupakan adalah paspor, bukan tiket. Contoh: “I left my ticket at home.” = Aku meninggalkan tiketku di rumah.",
       "Paspornya tidak hilang; ia sudah kembali mengambilnya. Contoh: “I’ve lost my passport.” = Aku kehilangan paspor.",
       None],
  right="Ia tidak berkata “aku khawatir”, tetapi menyebut check-in tutup empat puluh menit lagi dan lalu lintas parah. Itu menunjukkan ia takut terlambat check-in.",
  ex=[("The traffic is terrible this morning.", "Lalu lintas pagi ini parah sekali."), ("Check-in closes at six.", "Check-in tutup jam enam.")],
  tip=["Soal tersirat: gabungkan dua fakta (batas waktu + macet) untuk menebak perasaan.", "I would be, if I hadn’t … = pengandaian masa lalu yang berakibat sekarang (mixed conditional)."])))

CLIPS.append(dict(id='c4', topic='Iklan radio toko pakaian',
 lines=[('f', "Tired of throwaway fashion? At Second Thread, every jacket has had a previous life. Everything costs half the price of new, and every purchase keeps clothes out of landfill.",
         "Lelah dengan fashion sekali pakai? Di Second Thread, setiap jaket sudah pernah punya kehidupan sebelumnya. Semuanya setengah harga barang baru, dan setiap pembelian menjaga pakaian tetap keluar dari tempat pembuangan sampah.")],
 q=dict(q="What is the advertisement mainly encouraging people to do?",
  o=["Buy second-hand clothes", "Donate their old jackets", "Recycle plastic packaging", "Repair clothes at home"], a=0, kind='tersirat: tujuan iklan',
  why=[None,
       "Donasi tidak disebut; yang dijual adalah jaket bekas. Contoh: “Please donate your old coats to charity.” = Mohon donasikan mantel lamamu ke badan amal.",
       "Kemasan plastik tidak dibicarakan. Contoh: “Recycle your plastic bottles here.” = Daur ulang botol plastikmu di sini.",
       "Perbaikan di rumah tidak disebut. Contoh: “You can repair a torn sleeve at home.” = Kamu bisa memperbaiki lengan robek di rumah."],
  right="Iklan tidak menyebut “buy second-hand”, tetapi “every jacket has had a previous life” dan “half the price of new” menunjukkan pakaian bekas yang ingin dijual.",
  ex=[("Everything is half the price of new.", "Semuanya setengah harga barang baru."), ("It keeps waste out of landfill.", "Itu menjaga sampah tetap keluar dari tempat pembuangan.")],
  tip=["“has had a previous life” = eufemisme untuk barang bekas.", "Soal tujuan iklan: tanyakan “apa yang dijual dan apa untungnya?”"])))

CLIPS.append(dict(id='c5', topic='Pengumuman kantor sebelum pulang',
 lines=[('m', "Before you leave tonight, lock your laptops in the cabinet. Anything left on desks will be collected by security, and you can only get it back from facilities on Monday.",
         "Sebelum pulang malam ini, kunci laptopmu di dalam lemari. Apa pun yang tertinggal di meja akan diambil oleh petugas keamanan, dan kamu baru bisa mengambilnya kembali dari bagian fasilitas hari Senin.")],
 q=dict(q="What will happen to laptops left on desks?",
  o=["Staff will lock them in the cabinet", "Security will take them away", "Facilities will repair them", "They will be returned on Friday"], a=1, kind='tersurat: konsekuensi aturan',
  why=["Yang mengunci lemari adalah karyawan sendiri, bukan staf. Contoh: “Please lock your laptop in the cabinet.” = Mohon kunci laptopmu di dalam lemari.",
       None,
       "Perbaikan tidak disebut; fasilitas hanya tempat mengambil kembali. Contoh: “Facilities will repair the broken chair.” = Bagian fasilitas akan memperbaiki kursi yang rusak.",
       "Pengembalian paling cepat hari Senin, bukan Jumat. Contoh: “You can collect it on Monday.” = Kamu bisa mengambilnya hari Senin."],
  right="Pengumuman berkata “Anything left on desks will be collected by security.” = barang yang tertinggal di meja akan diambil oleh petugas keamanan.",
  ex=[("Anything left behind will be collected.", "Apa pun yang tertinggal akan diambil."), ("You can only get it back on Monday.", "Kamu baru bisa mengambilnya kembali hari Senin.")],
  tip=["“be collected by” (pasif) = diambil oleh; pelaku ada sesudah by.", "“only … on Monday” membatasi waktu: jangan pilih hari lain."])))

for c in CLIPS:
    q = c['q']
    q['why'] = [w if w is not None else 'Benar.' for w in q['why']]
assert len(CLIPS) == 5
