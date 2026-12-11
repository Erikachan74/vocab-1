"""Bagian Listening dan Reading untuk review-8 (Inggris B2, Sabtu 12 Des 2026)."""
import html
from bs4 import BeautifulSoup
from en1212_lib import *

# ---------------------------------------------------------------- Listening
LA = {
    'a': ('Senin 7 Des · Listening 14 · Cerita 2: The repair café', 'listening-14/2026-12/audio/l14-en-s2.mp3', 'r8-l14-en-s2.mp3', '../../listening-14/2026-12/listening-14_senin_7_12_2026.html'),
    'b': ('Senin 7 Des · Listening 14 · Klip 3: dua orang sebelum penerbangan', 'listening-14/2026-12/audio/l14-en-c3.mp3', 'r8-l14-en-c3.mp3', '../../listening-14/2026-12/listening-14_senin_7_12_2026.html'),
    'c': ('Rabu 9 Des · Listening 18 · Dialog 4: pajak wisatawan', 'listening-18/2026-12/audio/l18-en-d4.mp3', 'r8-l18-en-d4.mp3', '../../listening-18/2026-12/listening-18_rabu_9_12_2026.html'),
    'd': ('Jumat 11 Des · Listening 22 · Cerita 2: The loan that the computer refused', 'listening-22/2026-12/audio/l22-en-s2.mp3', 'r8-l22-en-s2.mp3', '../../listening-22/2026-12/listening-22_jumat_11_12_2026.html'),
    'e': ('Jumat 11 Des · Listening 22 · Dialog 2: ringkasan rapat buatan AI', 'listening-22/2026-12/audio/l22-en-d2.mp3', 'r8-l22-en-d2.mp3', '../../listening-22/2026-12/listening-22_jumat_11_12_2026.html'),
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
    qs.append(mcq(aud('a') + '<b>Cerita 2.</b> What does the speaker say pleases him most about the repair café?',
        ['Seeing people realise that they can understand how a machine works.',
         'The money that visitors save on new appliances.',
         'The chance to use the library’s 3D printer.',
         'Repairing unusual items such as a wedding dress.'],
        ['Benar. Ia berkata yang paling membuatnya senang adalah saat orang yang selalu disuruh membeli barang baru menyadari bahwa mereka bisa memahami cara kerja mesin (“the moment when somebody … realises that they can understand how a machine works”). Contoh: “She realised that she could mend the lamp herself.” = Dia menyadari bahwa dia bisa memperbaiki lampu itu sendiri.',
         'Uang yang dihemat memang disebut, tetapi ia justru berkata “What pleases me most isn’t the money people save, although it adds up.” Jadi uang bukan yang terutama. Contoh: “The main benefit isn’t the money, although it adds up.” = Manfaat utamanya bukan uang, meskipun jumlahnya lumayan.',
         'Printer 3D hanya alat untuk membuat satu suku cadang blender (dua puluh menit); ia tidak menyebutnya sebagai hal yang paling ia sukai. Contoh: “We printed a replacement part on the 3D printer.” = Kami mencetak suku cadang pengganti dengan printer 3D.',
         'Gaun pengantin hanya salah satu contoh barang yang dibawa orang (toaster, lampu, gaun). Itu bukan hal yang membuatnya paling senang. Contoh: “People bring all sorts of broken things, even a wedding dress with a split seam.” = Orang membawa berbagai barang rusak, bahkan gaun pengantin dengan jahitan robek.'],
        'Soal “pleases him most” mencari penilaian pembicara, bukan daftar fakta. Kalimat dengan “isn’t … although …” menandakan hal yang disebut itu kurang utama.'))
    qs.append(mcq(aud('b') + '<b>Klip 3.</b> Why isn’t the man at the airport yet?',
        ['He went back home to fetch his passport.',
         'His flight has been cancelled.',
         'He misunderstood the time of check-in.',
         'He decided to take a later flight.'],
        ['Benar (tersirat). “I would be, if I hadn’t gone back for my passport” = Aku sudah di sana kalau tidak kembali mengambil paspor. Ini conditional campuran: ia belum sampai karena harus kembali (paspornya tertinggal). Contoh: “I would be home by now if I hadn’t missed the bus.” = Aku sudah di rumah sekarang kalau tidak ketinggalan bus.',
         'Tidak ada pembatalan; check-in masih dibuka dan ia berusaha tiba dalam empat puluh menit. Contoh: “The flight has been cancelled because of fog.” = Penerbangan dibatalkan karena kabut.',
         'Ia tahu persis bahwa check-in tutup empat puluh menit lagi, jadi ia tidak salah paham soal waktu. Contoh: “I misunderstood the time of the meeting.” = Aku salah paham soal jam rapat.',
         'Ia justru berusaha mengejar penerbangan yang sama (“Check-in closes in forty minutes”). Contoh: “I decided to take a later train.” = Aku memutuskan naik kereta yang lebih lambat.'],
        'Struktur “would be …, if I hadn’t + V3” menyebut penyebab lampau yang tidak dijelaskan langsung. Dengarkan bagian sesudah “if”.'))
    qs.append(mcq(aud('c') + '<b>Dialog 4.</b> What is the man’s attitude to the new city tax?',
        ['He will accept it provided that the money is spent on public services.',
         'He thinks it is unfair because the city has always had crowds.',
         'He plans to stay in a cheaper town to avoid paying it.',
         'He is sure that the money will be spent properly.'],
        ['Benar. Pria berkata “It’s annoying, but … If the money goes towards cleaning and public transport, I won’t complain.” Ada syaratnya: uang dipakai untuk kebersihan dan transportasi. Contoh: “I’ll pay the fee as long as it improves the park.” = Aku mau membayar biaya itu asalkan taman jadi lebih baik.',
         'Ia justru memahami alasan pajak: kota sudah bertahun-tahun kewalahan oleh keramaian. Ia tidak menyebutnya tidak adil. Contoh: “The tax is unfair because we have always had crowds.” = Pajak itu tidak adil karena kita selalu menghadapi keramaian.',
         'Pindah ke kota yang lebih murah tidak disebut sama sekali. Contoh: “We might stay somewhere cheaper next time.” = Lain kali kami mungkin menginap di tempat yang lebih murah.',
         'Yang meragukan adalah si wanita (“As long as it doesn’t just disappear into the budget somewhere”); pria hanya menyetujui dengan syarat, bukan yakin. Contoh: “I’m sure the money will be used well.” = Aku yakin uangnya akan dipakai dengan baik.'],
        '“If / as long as / provided that” menandai syarat. Sikap bersyarat (“I won’t complain if …”) bukan keyakinan penuh.'))
    qs.append(mcq(aud('d') + '<b>Cerita 2.</b> Why was Daniel’s loan application declined at first?',
        ['The model gave lower scores to applicants from certain postcodes, including his.',
         'His income had fallen over the previous six years.',
         'He had missed several payments in the past.',
         'The adviser had entered his details incorrectly.'],
        ['Benar. Tinjauan manusia menemukan bahwa model memberi skor lebih rendah pada pemohon dari kode pos tertentu, termasuk kode pos Daniel, karena wilayah itu punya riwayat telat bayar; “it had nothing to do with him personally”. Contoh: “The system scored him low because of where he lives.” = Sistem memberinya skor rendah karena tempat tinggalnya.',
         'Kebalikannya: pendapatannya naik setiap tahun (kata akuntannya). Enam tahun adalah lamanya ia bekerja mandiri. Contoh: “His income has risen every year.” = Pendapatannya naik setiap tahun.',
         'Cerita menyatakan ia tidak pernah menunggak (“he had never missed a payment”); riwayat telat bayar milik wilayahnya, bukan miliknya. Contoh: “She has never missed a payment.” = Dia tidak pernah menunggak.',
         'Penasihat bank tidak salah menginput data; ia hanya mengaku tidak bisa melihat perhitungannya (“I can’t see the calculation either”). Contoh: “The adviser entered the wrong figures.” = Penasihat memasukkan angka yang salah.'],
        'Waspadai pengecoh “benar tetapi milik pihak lain”: riwayat telat bayar ada, tetapi milik wilayah, bukan milik pemohon.'))
    qs.append(mcq(aud('e') + '<b>Dialog 2.</b> Why does the woman always read AI-generated summaries before sending them out?',
        ['They may report decisions that were never actually made.',
         'They are usually too long to be useful.',
         'They often leave out the names of the people who attended.',
         'They are not accepted as official minutes.'],
        ['Benar (tersirat). Pria mengeluh ringkasan itu rapi tetapi menulis bahwa mereka sepakat memotong anggaran 10% padahal hanya dibahas; wanita menjawab “Exactly. That’s why I never send those summaries out without reading them first.” Contoh: “The report said we had approved the plan, but we had only discussed it.” = Laporan itu menulis kami menyetujui rencana, padahal baru dibahas.',
         'Panjang ringkasan tidak dibahas; justru dikatakan “very tidy”. Contoh: “The summary was far too long to be useful.” = Ringkasan itu terlalu panjang untuk berguna.',
         'Nama peserta tidak disebut sama sekali. Contoh: “The minutes left out the names of the attendees.” = Notulen itu tidak mencantumkan nama peserta.',
         'Status resmi notulen tidak dibicarakan. Contoh: “These documents are not accepted as official records.” = Dokumen ini tidak diterima sebagai catatan resmi.'],
        '“That’s why …” menunjuk sebab yang baru saja disebut. Untuk soal alasan, cari kalimat sebelum “That’s why”.'))
    intro = ('<h3 lang="id">Listening: 5 audio dari kelas Senin, Rabu, dan Jumat</h3>'
             '<p class="instr" lang="id">Audio dipakai ulang dari Listening 14, 18, dan 22 (cerita, dialog singkat, dan klip pendek), tetapi pertanyaannya BARU. Putar audio di tiap soal (boleh diulang), jawab, lalu baca transkrip di bawah. Pertanyaan tidak dibacakan: cukup baca di layar.</p>')
    tr = ('<h3 lang="id">Transkrip dan terjemahan</h3><p class="instr" lang="id">Baca setelah semua soal dijawab. Terjemahan bisa dimatikan dengan tombol di atas.</p>' +
          transcript_sec('L14', 'Cerita 2') + transcript_sec('L14', 'Klip 3') + transcript_sec('L18', 'Dialog 4') +
          transcript_sec('L22', 'Cerita 2') + transcript_sec('L22', 'Dialog 2'))
    return {'id': 'listening', 'label': '1 · Listening', 'blocks': [
        {'t': 'html', 'html': intro},
        {'t': 'mcq', 'title': 'Listening: 5 soal (2 cerita, 2 dialog, 1 klip; tersurat dan tersirat)', 'instr': 'Pilih satu jawaban. Pembahasan muncul setelah menjawab.', 'qs': qs},
        {'t': 'html', 'html': tr}]}


# ---------------------------------------------------------------- Reading
READING = [
    'When the Dutch start-up GreenRoute launched its travel app two years ago, its founders expected complaints from the tourism industry. Instead, the first criticism came from the app’s own users. The software, which uses an algorithm to rank destinations by their environmental impact, had put a small Portuguese village at the top of its list for the second summer running. Within weeks, residents reported that the narrow streets were jammed with visitors who had never heard of the place before. “We asked people to travel more responsibly,” says co-founder Anika de Vries, “and we ended up sending them all to the same place at the same time.”',
    'The problem, she explains, was not the data but the design. The algorithm treated every traveller as an individual making a separate choice, whereas in practice thousands of people were receiving identical advice. Having recognised this, the team rewrote the system so that it spreads its recommendations across dozens of destinations and lowers the ranking of any place that is close to its carrying capacity. Not only did visitor numbers in the village fall by a fifth, but the average stay also grew from two nights to four, which local businesses welcomed. Critics point out, however, that the app still earns most of its income from commissions on hotel bookings, which gives it an incentive to encourage travel rather than discourage it.',
    'Such tensions are hardly unique to GreenRoute. A survey of three hundred travel companies, carried out by a consultancy last year, found that nearly two thirds described their services as “sustainable” in some way, yet fewer than one in five could produce evidence to support the claim. Researchers describe this gap as a form of greenwashing, although they stress that it is not always deliberate. Many firms simply lack the expertise to measure their emissions, and the labels available to them are inconsistent. A hotel that is said to have halved its water use may still be flying in most of its food.',
    'Some regulators have decided that voluntary promises are no longer enough. From next spring, companies operating in several European countries will be required to publish the method behind any environmental claim, and those that fail to do so may be fined. Industry groups have warned that the rules will burden small firms, which cannot afford specialist auditors. Supporters respond that a clear standard protects honest businesses from being undercut by rivals who simply make the boldest promises. For the moment, nobody knows how strictly the new law will be enforced.',
    'Meanwhile, travellers are left to make their own judgements. De Vries admits that no app can replace common sense. “If a place is already crowded, the greenest thing you can do is go somewhere else, or not go at all,” she says. “Software can point the way, but it cannot make the decision for you.” Whether that message will be enough to change habits remains to be seen, but the village in Portugal, at least, has noticed the difference: this August, for the first time in years, its café owners could find a free table.',
]
READING_ID = [
    'Ketika perusahaan rintisan Belanda GreenRoute meluncurkan aplikasi perjalanannya dua tahun lalu, para pendirinya mengira akan datang keluhan dari industri pariwisata. Ternyata kritik pertama datang dari penggunanya sendiri. Perangkat lunak itu, yang memakai algoritma untuk meranking destinasi menurut dampak lingkungannya, menempatkan sebuah desa kecil di Portugal di puncak daftarnya untuk musim panas kedua berturut-turut. Dalam beberapa minggu, warga melaporkan bahwa jalan-jalan sempit penuh sesak oleh pengunjung yang sebelumnya tak pernah mendengar nama tempat itu. “Kami meminta orang bepergian dengan lebih bertanggung jawab,” kata salah satu pendirinya, Anika de Vries, “dan akhirnya kami mengirim mereka semua ke tempat yang sama pada saat yang sama.”',
    'Masalahnya, jelasnya, bukan pada data tetapi pada rancangannya. Algoritma memperlakukan setiap pelancong sebagai individu yang membuat pilihan sendiri, padahal kenyataannya ribuan orang menerima saran yang sama. Setelah menyadari hal itu, tim menulis ulang sistemnya sehingga rekomendasi disebar ke puluhan destinasi dan menurunkan peringkat tempat mana pun yang mendekati daya tampungnya. Tidak hanya jumlah pengunjung di desa itu turun seperlima, tetapi rata-rata lama menginap juga naik dari dua malam menjadi empat, yang disambut baik oleh pelaku usaha lokal. Namun, para kritikus menunjukkan bahwa aplikasi itu masih memperoleh sebagian besar pendapatannya dari komisi pemesanan hotel, yang memberinya dorongan untuk mendorong orang bepergian, bukan mencegahnya.',
    'Ketegangan seperti itu hampir tidak khas GreenRoute saja. Survei terhadap tiga ratus perusahaan perjalanan, yang dilakukan sebuah firma konsultan tahun lalu, menemukan bahwa hampir dua pertiganya menggambarkan layanannya sebagai “berkelanjutan” dalam satu hal atau lainnya, namun kurang dari satu dari lima yang dapat menunjukkan bukti atas klaim itu. Para peneliti menyebut kesenjangan ini sebagai bentuk greenwashing, meski mereka menegaskan bahwa hal itu tidak selalu disengaja. Banyak perusahaan sekadar tidak punya keahlian untuk mengukur emisinya, dan label yang tersedia bagi mereka tidak konsisten. Sebuah hotel yang dikabarkan telah menghemat separuh pemakaian airnya mungkin masih menerbangkan sebagian besar bahan makanannya.',
    'Sebagian regulator telah memutuskan bahwa janji sukarela tidak lagi cukup. Mulai musim semi depan, perusahaan yang beroperasi di beberapa negara Eropa akan diwajibkan mempublikasikan metode di balik setiap klaim lingkungan, dan yang gagal melakukannya dapat didenda. Kelompok industri memperingatkan bahwa aturan itu akan membebani perusahaan kecil yang tidak sanggup membayar auditor khusus. Para pendukung menjawab bahwa standar yang jelas melindungi bisnis yang jujur dari kalah saing oleh pesaing yang sekadar membuat janji paling berani. Untuk saat ini, tidak ada yang tahu seberapa ketat undang-undang baru itu akan ditegakkan.',
    'Sementara itu, para pelancong dibiarkan membuat penilaian sendiri. De Vries mengaku tidak ada aplikasi yang dapat menggantikan akal sehat. “Kalau suatu tempat sudah ramai, hal paling hijau yang bisa kamu lakukan adalah pergi ke tempat lain, atau tidak pergi sama sekali,” katanya. “Perangkat lunak bisa menunjukkan jalan, tetapi tidak bisa mengambil keputusan untukmu.” Apakah pesan itu cukup untuk mengubah kebiasaan masih harus dilihat, tetapi desa di Portugal itu setidaknya sudah merasakan perbedaannya: Agustus ini, untuk pertama kalinya dalam bertahun-tahun, para pemilik kafenya bisa menemukan meja kosong.',
]


def reading():
    ps = ''.join('<p lang="en"><b>[%d]</b> %s</p><p class="ir tr" lang="id">%s</p>' % (i + 1, html.escape(p, quote=False), t) for i, (p, t) in enumerate(zip(READING, READING_ID)))
    wc = sum(len(p.split()) for p in READING)
    intro = ('<h3 lang="id">Reading: The app that wants you to stay home</h3><p class="instr" lang="id">Baca teks (%d kata), lalu jawab 7 soal. Tema gabungan pekan ini: overtourism, greenwashing, dan algoritma. Teks, tokoh, dan datanya dibuat sendiri untuk latihan (perusahaan, survei, dan peraturan di dalamnya fiktif). Terjemahan Indonesia bisa dimatikan dengan tombol di atas.</p>' % wc) + '<div class="mdl">' + ps + '</div>'
    TFNG = ['True', 'False', 'Not Given']

    def tf(q, ans, why, tip):
        order = [TFNG[0], TFNG[1], TFNG[2]]
        return dict(q=q, opts=order, ans=ans, why=why, tip=tip)
    qs = [
        mcq('<b>Paragraph 1.</b> What problem did the GreenRoute app cause in the Portuguese village?',
            ['Too many users were sent to the same place at the same time.',
             'Local hotels raised their prices during the summer.',
             'The app gave visitors wrong information about public transport.',
             'Visitors damaged some historic buildings in the village.'],
            ['Benar. De Vries berkata “we ended up sending them all to the same place at the same time”, dan warga melaporkan jalan-jalan penuh sesak. Contoh: “The guide app sent all the tourists to the same beach.” = Aplikasi panduan itu mengirim semua turis ke pantai yang sama.',
             'Harga hotel tidak disebut di paragraf ini. Contoh: “Hotels raised their prices in August.” = Hotel menaikkan harga pada bulan Agustus.',
             'Informasi transportasi tidak dibahas; masalahnya adalah penumpukan pengunjung, bukan informasi yang salah. Contoh: “The app showed the wrong bus times.” = Aplikasi itu menampilkan jadwal bus yang salah.',
             'Kerusakan bangunan bersejarah tidak disebut; yang dilaporkan adalah jalan sempit yang macet. Contoh: “Tourists damaged the old church door.” = Turis merusak pintu gereja tua.'],
            'Soal “What problem …” biasanya dijawab oleh kalimat yang berisi keluhan atau akibat. Di sini kalimat penutup kutipan De Vries merangkum masalahnya.'),
        mcq('<b>Paragraph 2.</b> Why do critics doubt that the redesigned app will really discourage travel?',
            ['Because most of its income comes from commissions on hotel bookings.',
             'Because the algorithm still ignores the carrying capacity of destinations.',
             'Because visitors now stay longer than they did before the redesign.',
             'Because local businesses have complained about falling profits.'],
            ['Benar. Para kritikus menunjukkan bahwa aplikasi itu masih memperoleh sebagian besar pendapatannya dari komisi pemesanan hotel, “which gives it an incentive to encourage travel rather than discourage it”. Contoh: “The site earns money every time someone books, so it benefits from more trips.” = Situs itu mendapat uang setiap ada yang memesan, jadi ia diuntungkan oleh lebih banyak perjalanan.',
             'Kebalikannya: sistem yang baru menurunkan peringkat tempat yang mendekati daya tampungnya. Contoh: “The new system takes carrying capacity into account.” = Sistem baru mempertimbangkan daya tampung.',
             'Lama menginap yang bertambah (dua menjadi empat malam) disambut baik oleh pelaku usaha lokal, bukan alasan kritik. Contoh: “Longer stays are good for small cafés.” = Menginap lebih lama menguntungkan kafe kecil.',
             'Teks tidak menyebut pelaku usaha lokal mengeluh soal laba; mereka justru “welcomed” perubahan itu. Contoh: “Shop owners complained about falling profits.” = Pemilik toko mengeluh soal laba yang turun.'],
            'Pertanyaan “Why do critics …” hanya boleh dijawab dengan alasan yang diucapkan kritikus (kalimat setelah “Critics point out, however”), bukan alasan penulis atau pendiri.'),
        tf('<b>True / False / Not Given.</b> After the redesign, visitor numbers in the village fell by more than half.', 1,
           ['Bukan True: angka di teks lebih kecil.',
            'Benar. Paragraf 2: “visitor numbers in the village fall by a fifth”, yaitu seperlima (20%), bukan lebih dari separuh. Contoh: “Prices fell by a fifth, not by half.” = Harga turun seperlima, bukan separuh.',
            'Bukan Not Given: teks menyebut angka penurunannya, dan angka itu bertentangan dengan pernyataan.'],
           'False = teks memuat informasinya tetapi bertentangan. Perhatikan kata pecahan dan angka (a fifth ≠ more than half).'),
        tf('<b>True / False / Not Given.</b> Some of the travel companies in the survey described their services as sustainable without being able to prove it.', 0,
           ['Benar. Paragraf 3: hampir dua pertiga perusahaan menyebut layanannya “sustainable”, tetapi kurang dari satu dari lima yang bisa menunjukkan bukti, jadi sebagian menyebutnya tanpa bukti. Contoh: “Many firms made claims they could not support with evidence.” = Banyak perusahaan membuat klaim yang tidak bisa mereka dukung dengan bukti.',
            'Bukan False: teks tidak membantah, justru mendukung pernyataan ini.',
            'Bukan Not Given: teks membahas persis hal ini (angka dua pertiga dan satu dari lima).'],
           'Hitung dua angka: yang mengklaim (dua pertiga) dan yang punya bukti (kurang dari seperlima). Selisihnya = klaim tanpa bukti.'),
        tf('<b>True / False / Not Given.</b> The consultancy that carried out the survey is based in the Netherlands.', 2,
           ['Bukan True: tidak ada kalimat yang menyatakannya.',
            'Bukan False: tidak ada kalimat yang membantahnya.',
            'Benar. Teks hanya menyebut “a consultancy”; lokasinya tidak disebut. GreenRoute memang perusahaan Belanda (paragraf 1), tetapi itu perusahaan lain dan tidak berkaitan dengan firma konsultan. Contoh: “The research was done by a firm” tidak memberi tahu di mana firma itu berada.'],
           'Jangan menyambungkan dua informasi yang tidak dihubungkan teks (start-up Belanda ≠ firma konsultan). Yang tidak dikatakan teks = Not Given.'),
        mcq('<b>Vocabulary in context.</b> In paragraph 2, “an incentive” is closest in meaning to …',
            ['a reason to do something', 'a penalty for doing something', 'a warning about something', 'an explanation of something'],
            ['Benar. Incentive = dorongan atau alasan untuk melakukan sesuatu (di sini: aplikasi punya alasan finansial untuk mendorong orang bepergian). Contoh: “A small discount is an incentive to book early.” = Diskon kecil adalah dorongan untuk memesan lebih awal.',
             'Penalty = hukuman atau denda; lawan dari incentive. Contoh: “There is a penalty for late payment.” = Ada denda untuk keterlambatan pembayaran.',
             'Warning = peringatan; teks tidak sedang memperingatkan aplikasi. Contoh: “The app sent a warning about the storm.” = Aplikasi itu mengirim peringatan tentang badai.',
             'Explanation = penjelasan; kalimat itu menyatakan motif, bukan memberi penjelasan. Contoh: “She gave an explanation for the delay.” = Dia memberi penjelasan atas keterlambatan.'],
            'Pada soal “closest in meaning”, ganti kata itu dengan tiap opsi dan lihat mana yang menjaga makna kalimat. “which gives it a ___ to encourage travel” → “a reason”.'),
        mcq('<b>Paragraph 4.</b> What is the writer’s attitude to the new European rules on environmental claims?',
            ['Cautious: both sides are presented and the writer admits that the outcome is uncertain.',
             'Enthusiastic: the writer is sure that the rules will end greenwashing.',
             'Dismissive: the writer thinks that the rules will harm small firms.',
             'Hostile: the writer believes that regulators should not interfere.'],
            ['Benar. Penulis memaparkan kekhawatiran kelompok industri dan jawaban para pendukung, lalu menutup dengan “nobody knows how strictly the new law will be enforced”, yaitu hasilnya belum pasti. Contoh: “It is too early to say whether the law will work.” = Masih terlalu dini untuk mengatakan apakah undang-undang itu akan berhasil.',
             'Penulis tidak menyatakan yakin bahwa aturan akan mengakhiri greenwashing; ia hanya melaporkan argumen pendukung. Contoh: “The writer is certain that the plan will succeed.” = Penulis yakin bahwa rencana itu akan berhasil.',
             'Kekhawatiran soal perusahaan kecil adalah pendapat kelompok industri, bukan penulis. Contoh: “Industry groups claim that the rules will cost too much.” = Kelompok industri menyatakan aturan itu akan terlalu mahal.',
             'Tidak ada kalimat yang menyiratkan bahwa regulator sebaiknya tidak ikut campur. Contoh: “The writer thinks regulators should stay out of it.” = Penulis menganggap regulator sebaiknya tidak ikut campur.'],
            'Soal “writer’s attitude” menilai nada keseluruhan. Teks yang menyajikan dua pihak lalu menutup dengan ketidakpastian umumnya bernada hati-hati (cautious/neutral).'),
    ]
    return {'id': 'reading', 'label': '2 · Reading', 'blocks': [
        {'t': 'html', 'html': intro},
        {'t': 'mcq', 'title': 'Reading: 7 soal (multiple choice, True/False/Not Given, vocabulary in context, writer’s attitude)', 'instr': 'Pilih satu jawaban. Pada True/False/Not Given, pembahasan menjelaskan apa persisnya yang dikatakan atau tidak dikatakan teks.', 'qs': qs}]}, wc
