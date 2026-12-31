"""Bagian Listening dan Reading untuk review-20 (Evaluasi Fase 1, Inggris B2, Jumat 1 Jan 2027)."""
import html, glob
from bs4 import BeautifulSoup
from en0101_lib import *


def cls_path(n):
    return glob.glob('%s/listening-%d/2026-12/*.html' % (ROOT, n))[0]


def page_rel(n):
    return '../../listening-%d/2026-12/%s' % (n, os.path.basename(cls_path(n)))


# kunci: (label, kelas, file audio sumber, nama audio di review, bagian transkrip)
LA = {
    'l8': ('Rabu 2 Des · Listening 8 · Dialog: kebijakan kerja hibrida dan burnout', 8, 'l8-en.mp3', 'r20-l8-en.mp3', None),
    'l12': ('Jumat 4 Des · Listening 12 · Dialog: posting viral tentang pajak streaming', 12, 'l12-en.mp3', 'r20-l12-en.mp3', None),
    'l18': ('Rabu 9 Des · Listening 18 · Cerita 2: The tour guide who started again', 18, 'l18-en-s2.mp3', 'r20-l18-en-s2.mp3', 'Cerita 2'),
    'l24': ('Senin 14 Des · Listening 24 · Dialog 4: negosiasi jam kerja fleksibel', 24, 'l24-en-d4.mp3', 'r20-l24-en-d4.mp3', 'Dialog 4'),
    'l32': ('Jumat 18 Des · Listening 32 · Cerita 3: The 6:42 to the city', 32, 'l32-en-s3.mp3', 'r20-l32-en-s3.mp3', 'Cerita 3'),
    'l42': ('Jumat 25 Des · Listening 42 · Dialog 3: janji temu dengan dokter umum', 42, 'l42-en-d3.mp3', 'r20-l42-en-d3.mp3', 'Dialog 3'),
    'l44': ('Senin 28 Des · Listening 44 · Klip 1: pesan suara tim penipuan bank', 44, 'l44-en-c1.mp3', 'r20-l44-en-c1.mp3', 'Klip 1'),
    'l48': ('Rabu 30 Des · Listening 48 · Cerita 2: The restaurant that weighed its rubbish', 48, 'l48-en-s2.mp3', 'r20-l48-en-s2.mp3', 'Cerita 2'),
}
_done = {}


def aud(k):
    lab, n, src, dst, _ = LA[k]
    if k not in _done:
        _done[k] = copy_audio('%s/listening-%d/2026-12/audio/%s' % (ROOT, n, src), dst)
    a = _done[k]
    return ('<span style="display:block;margin:0 0 10px"><b lang="id">%s</b><audio controls preload="metadata" src="%s" style="display:block;width:100%%;margin:6px 0 2px"></audio>'
            '<a class="dl" href="%s" download lang="id">Unduh mp3</a> · <a href="%s" lang="id">transkrip di kelas aslinya</a></span>') % (lab, a, a, page_rel(n))


def transcript_of(k):
    lab, n, src, dst, prefix = LA[k]
    s = BeautifulSoup(open(cls_path(n), encoding='utf-8').read(), 'html.parser')
    if prefix is None:
        body = str(s.select_one('.shared .turns'))
    else:
        body = None
        for h in s.select('.shared h4'):
            if h.get_text(strip=True).startswith(prefix):
                body = str(h.find_next_sibling('div'))
                break
        assert body, (n, prefix)
    return '<h4 lang="id" style="margin:14px 0 6px">%s</h4>%s' % (lab, body)


def listening():
    Q = []
    Q.append(mcq(aud('l8') + '<b>Dialog (Listening 8).</b> Why does Daniel say that he is “wary” of going back to the office more often?',
        ['Commuting for two hours a day last year left him burned out, and he fears it could happen again.',
         'He thinks that the weekly team lunches are a waste of time.',
         'His manager has refused to let him work from home on any day.',
         'The new hybrid email changed his deadlines, so he is now behind with his work.'],
        ['Benar (tersirat). Daniel berkata “If I hadn’t spent two hours commuting every day last year, I wouldn’t have burned out, and I wouldn’t be so wary of going back now.” Kewaspadaannya berasal dari pengalaman burnout akibat perjalanan panjang. Contoh: “Since the crash, she has been wary of driving at night.” = Sejak kecelakaan itu, dia waspada mengemudi malam hari.',
         'Makan siang tim justru dinilai Maya “surprisingly useful”, dan Daniel tidak menolaknya. Contoh: “Team lunches help colleagues keep in touch.” = Makan siang tim membantu rekan tetap saling terhubung.',
         'Manajernya belum pernah ditanya; Daniel baru akan membicarakannya hari Jumat. Contoh: “My manager turned down my request.” = Manajerku menolak permintaanku.',
         'Beban kerjanya menumpuk karena ia terus menerima tugas tambahan, bukan karena email kebijakan. Contoh: “The email moved the deadline to Monday.” = Email itu memajukan tenggat ke hari Senin.'],
        'Kalimat if-clause tipe campuran (If I hadn’t … I wouldn’t be …) menghubungkan sebab di masa lampau dengan keadaan sekarang. Cari sebab lampau itu.'))
    Q.append(mcq('<b>Dialog (Listening 8).</b> Under what condition will Daniel talk to his manager about his workload on Friday?',
        ['If she is not too busy.', 'If Maya agrees to come with him.', 'If the hybrid policy is cancelled.', 'If he is given more tasks that week.'],
        ['Benar (tersurat). Daniel berkata “I’ll bring it up on Friday, provided she isn’t too busy.” Provided (that) = asalkan. Contoh: “You can borrow it, provided you return it tomorrow.” = Boleh kamu pinjam, asalkan dikembalikan besok.',
         'Maya hanya menyarankan; ia tidak ikut berbicara dengan manajer. Contoh: “I’ll come with you.” = Aku temani kamu.',
         'Kebijakan hibrida bukan syarat; kebijakan itu justru sudah ada. Contoh: “If the policy changes, I’ll call you.” = Kalau kebijakannya berubah, kukabari.',
         'Tugas tambahan adalah masalahnya, bukan syaratnya. Contoh: “If I take on more work, I will burn out.” = Kalau aku menerima lebih banyak kerjaan, aku akan burnout.'],
        'Kata penanda syarat: provided (that), as long as, unless. Catat kata sesudahnya.'))
    Q.append(mcq(aud('l12') + '<b>Dialog (Listening 12).</b> What does Hannah recommend doing before believing a story online?',
        ['Checking who published it and looking for two independent sources.',
         'Sharing it first to see whether other people believe it.',
         'Trusting it when it has been viewed by millions of people.',
         'Asking relatives whether the headline sounds true.'],
        ['Benar (tersurat). Hannah menyarankan melihat siapa penerbitnya dan apakah media lain melaporkan hal yang sama, dan ia selalu mencari “two independent sources”. Contoh: “Verify a claim with two independent sources.” = Verifikasi klaim dengan dua sumber independen.',
         'Membagikan dulu justru menyebarkan kabar yang belum terbukti; itu kesalahan Leo. Contoh: “Think before you share.” = Pikir dulu sebelum membagikan.',
         'Jumlah tayangan bukan bukti kebenaran: posting itu dilihat dua juta kali, tetapi dokumen aslinya tak ditemukan. Contoh: “Being popular does not make it true.” = Populer tidak berarti benar.',
         'Sepupu Leo justru sumber yang tidak terverifikasi. Contoh: “My cousin told me, so it must be true.” = Sepupuku yang bilang, jadi pasti benar.'],
        'Saran biasanya disebut dengan “look at …”, “try to …”, “I always …”. Tulis tindakan konkretnya.'))
    Q.append(mcq('<b>Dialog (Listening 12).</b> Why does Hannah suggest that Leo should check the story “together” with his cousin?',
        ['Because people who are told they have been fooled often become defensive.',
         'Because his cousin works for the government and knows the truth.',
         'Because the fact-checking website can only be used by two people.',
         'Because Leo is not able to delete the post by himself.'],
        ['Benar (tersirat). Hannah berkata “If you told her she had been fooled, she’d probably get defensive.” Memeriksa bersama menghindari kesan menyalahkan. Contoh: “Let’s look at the data together.” = Mari kita lihat datanya bersama-sama.',
         'Sepupunya tidak disebut bekerja di pemerintah; pemerintahlah yang membantah kabar itu. Contoh: “She works at the ministry.” = Dia bekerja di kementerian.',
         'Tidak ada batas pengguna situs; Hannah hanya menyebut situs yang ia pakai. Contoh: “The website is free for everyone.” = Situs itu gratis untuk semua orang.',
         'Leo sendiri sudah berkata akan menghapus posting itu. Contoh: “I’ll delete it right away.” = Akan segera kuhapus.'],
        'Perhatikan kalimat if tipe 2 (If you told her … she’d …): itu alasan yang tidak diucapkan sebagai “karena”.'))
    Q.append(mcq(aud('l18') + '<b>Cerita (Listening 18).</b> What does the guide mean when he says, “I’m not sure tourism itself is the problem”?',
        ['The damage comes mainly from everyone crowding into the same few places, not from visitors as such.',
         'Tourism is harmless as long as tour groups pay more for their tickets.',
         'He believes that local people exaggerate the problems caused by tourists.',
         'He thinks tourism should be stopped completely in the old town.'],
        ['Benar (tersirat). Kalimat berikutnya: “I think it’s the way we all pile into the same few places.” Masalahnya adalah penumpukan di titik yang sama, bukan wisata itu sendiri. Contoh: “It is not the cars but the congestion that is the problem.” = Masalahnya bukan mobil, melainkan kemacetan.',
         'Harga tiket tidak dikaitkan dengan masalah; tur barunya memang lebih mahal, tetapi itu bukan argumennya. Contoh: “Higher prices keep the crowds away.” = Harga lebih tinggi menjauhkan keramaian.',
         'Ia justru mengakui dampak nyata: toko roti tutup dan pusat kota kosong penghuni. Contoh: “Residents are overreacting.” = Warga berlebihan.',
         'Ia tidak menyerukan penghentian; ia mengubah cara memandu dengan kelompok kecil. Contoh: “Tourism should be banned.” = Pariwisata harus dilarang.'],
        'Kalimat penutup cerita sering memuat pesan tersirat. Baca kalimat sesudah “I’m not sure …” sebagai penjelasannya.'))
    Q.append(mcq(aud('l24') + '<b>Dialog 4 (Listening 24).</b> What does the man’s reply “That’s more than I was hoping for” suggest?',
        ['He had expected the answer to be less positive than a one-month trial.',
         'He is disappointed because the trial lasts only a month.',
         'He wanted to finish work later than three o’clock.',
         'He is surprised that his manager works until five.'],
        ['Benar (tersirat). Manajer menawarkan percobaan satu bulan; “more than I was hoping for” berarti hasilnya lebih baik daripada harapannya. Contoh: “The pay rise is more than I expected.” = Kenaikan gajinya lebih dari yang kuduga.',
         'Ia berterima kasih, jadi bukan kecewa. Contoh: “That’s less than I hoped for.” = Itu kurang dari harapanku (nada kecewa).',
         'Ia ingin mulai pukul tujuh dan selesai pukul tiga, jadi tidak ingin pulang lebih lambat. Contoh: “I’d like to leave early.” = Aku ingin pulang lebih awal.',
         'Jam kerja manajer tidak dibahas; yang disebut jam telepon klien (tiga sampai lima). Contoh: “Clients call between three and five.” = Klien menelepon antara pukul tiga dan lima.'],
        'Ungkapan perbandingan “more than I was hoping for” menunjukkan harapan yang lebih rendah sebelumnya.'))
    Q.append(mcq(aud('l32') + '<b>Cerita (Listening 32).</b> The Brooks family pay £500 a month less in rent after their move. Once Tom’s season ticket is included, how much do they really save each month?',
        ['About £100', 'About £500', 'About £900', 'About £400'],
        ['Benar (tersurat, perlu dihitung). Sewa turun dari £1.600 ke £1.100 (hemat £500), tetapi tiket langganan £4.800 per tahun = £400 per bulan, jadi hemat bersih hanya sekitar £100. Contoh: “After travel costs, we save only a little.” = Setelah ongkos perjalanan, kami hanya menghemat sedikit.',
         '£500 adalah selisih sewa saja, belum dikurangi tiket kereta (“What the napkin did not show was the season ticket”). Contoh: “The rent is £500 lower.” = Sewanya £500 lebih murah.',
         '£900 tidak muncul dan tidak cocok dengan perhitungan apa pun dalam cerita. Contoh: “Nine hundred pounds a month” = Sembilan ratus pound per bulan.',
         '£400 adalah biaya tiket per bulan, bukan penghematan. Contoh: “The season ticket costs £400 a month.” = Tiket langganan £400 sebulan.'],
        'Soal hitung: tulis tiap angka lalu tanyakan apa yang dikurangkan dari apa (hemat sewa − biaya tiket).'))
    Q.append(mcq(aud('l42') + '<b>Dialog 3 (Listening 42).</b> Why does the man choose the telephone consultation?',
        ['It is available the same day, and the doctor can then decide whether he needs to come in.',
         'He is unable to travel to the surgery because of his cough.',
         'Telephone consultations are cheaper than face-to-face ones.',
         'The surgery does not see patients with a cough in person.'],
        ['Benar (tersirat). Janji tatap muka tiga minggu lagi, sedangkan telepon hari itu pukul dua; ia berkata dokter bisa menilai “whether I need to come in”. Contoh: “A phone slot today beats a visit next month.” = Slot telepon hari ini lebih baik daripada kunjungan bulan depan.',
         'Ia tidak mengatakan tak mampu datang; yang jadi masalah waktu tunggu. Contoh: “I can’t get to the clinic.” = Aku tak bisa ke klinik.',
         'Biaya tidak dibahas. Contoh: “Online visits cost less.” = Kunjungan daring lebih murah.',
         'Resepsionis justru menawarkan janji tatap muka (tiga minggu lagi). Contoh: “We only see coughs by phone.” = Kami hanya menangani batuk lewat telepon.'],
        'Alasan sering tersirat dalam kontras dua pilihan: bandingkan waktu dan manfaat masing-masing.'))
    Q.append(mcq(aud('l44') + '<b>Klip (Listening 44).</b> Why does the bank’s message include the sentence “We’ll never ask for your PIN”?',
        ['To help customers recognise a fraudster, because the bank itself would not ask for it.',
         'To ask customers to confirm their PIN by return call.',
         'To announce a new security system for all cards.',
         'To explain why the payment of two hundred euros was blocked.'],
        ['Benar (tersirat). Bank menegaskan tidak akan pernah meminta PIN, sehingga siapa pun yang memintanya patut dicurigai; pesan ditutup dengan anjuran menelepon nomor di kartu. Contoh: “We would never ask you to transfer money.” = Kami tak akan pernah menyuruhmu mentransfer uang.',
         'Pesan itu justru melarang berbagi PIN; pelanggan hanya diminta menelepon nomor di kartu bila transaksi bukan miliknya. Contoh: “Never share your PIN.” = Jangan pernah bagikan PIN.',
         'Sistem keamanan baru tidak disebut. Contoh: “Cards now use a new chip.” = Kartu kini memakai cip baru.',
         'Alasan pemblokiran sudah dijelaskan di kalimat sebelumnya (transaksi di luar negeri), bukan di kalimat tentang PIN. Contoh: “It was blocked because it was made abroad.” = Diblokir karena dilakukan di luar negeri.'],
        'Tanyakan fungsi kalimat: menginformasikan, memerintah, atau melindungi pendengar? Janji “never” biasanya melindungi.'))
    Q.append(mcq(aud('l48') + '<b>Cerita (Listening 48).</b> What surprised Priya Nair most when she weighed the bins?',
        ['Almost half of the waste was food that customers had left on their plates.',
         'Most of the waste came from vegetable trimmings and spoiled stock.',
         'The bins weighed far less than the owner had predicted.',
         'Her staff were throwing away food they had cooked for themselves.'],
        ['Benar (tersurat). Hampir separuh limbah adalah makanan sisa di piring pelanggan, terutama kentang goreng, roti, dan salad pendamping. Contoh: “Half of the waste was plate waste.” = Separuh limbah berasal dari sisa piring.',
         'Pangkasan sayur dan stok busuk justru disebut BUKAN penyebab utama (“not trimmings or spoiled stock”). Contoh: “Trimmings made up a small share.” = Pangkasan hanya porsi kecil.',
         'Hasilnya mengejutkannya karena sampahnya banyak, bukan sedikit. Contoh: “The result shocked her.” = Hasilnya mengejutkannya.',
         'Makanan staf tidak disebut. Contoh: “The staff meal was wasted.” = Makan staf terbuang.'],
        'Kata “not … ; it was …” menandai koreksi: informasi penting ada setelah titik koma.'))
    Q.append(mcq('<b>Cerita (Listening 48).</b> What does Priya’s final comment, “people enjoy a challenge they can see themselves winning”, suggest about reducing waste?',
        ['Staff are more motivated when they can see the progress, which is why the weekly total is shown on a whiteboard.',
         'Customers will only pay more if the restaurant gives them smaller portions.',
         'Staff should be punished when the weekly total goes up.',
         'The restaurant should stop weighing the bins once waste has fallen.'],
        ['Benar (tersirat). Skala diletakkan di dekat pass dan total mingguan ditulis di papan agar semua staf melihat kemajuannya; itu menjadikan target terasa bisa dimenangkan. Contoh: “Visible targets keep teams motivated.” = Target yang terlihat menjaga motivasi tim.',
         'Soal harga tidak dibahas; porsi dikurangi sekitar sepersepuluh dan sayur boleh ditambah gratis. Contoh: “Smaller portions cost less.” = Porsi kecil lebih murah.',
         'Priya mengatakan “Nobody likes being told to waste less”, jadi ia menghindari paksaan dan hukuman. Contoh: “Penalties rarely change habits.” = Hukuman jarang mengubah kebiasaan.',
         'Timbangan tetap dipakai dan totalnya diperlihatkan tiap minggu. Contoh: “We keep the scales next to the pass.” = Timbangan kami taruh di dekat pass.'],
        'Kutipan penutup biasanya merangkum prinsip cerita. Hubungkan dengan perubahan nyata yang disebut sebelumnya (papan putih, total mingguan).'))
    intro = ('<h3 lang="id">Listening: 11 soal dari 8 audio kelas Inggris Fase 1</h3>'
             '<p class="instr" lang="id">Audio dipakai ulang dari kelas Listening 8, 12, 18, 24, 32, 42, 44, dan 48 (Desember 2026; dua dialog panjang, tiga cerita, dua dialog singkat, dan satu klip pendek), tetapi pertanyaannya BARU. Putar audio di tiap soal (boleh diulang), jawab, lalu baca transkrip di bawah. '
             'Pertanyaan tidak dibacakan; baca di layar. Soal campuran tersurat (detail yang disebut langsung) dan tersirat (pesan yang harus disimpulkan). Mulai 30 November 2026 level Inggris di kelas ini adalah B2 ke atas (menggantikan rencana A1 sampai B2 bertahap).</p>')
    tr = ('<h3 lang="id">Transkrip dan terjemahan</h3><p class="instr" lang="id">Baca setelah semua soal dijawab. Terjemahan bisa dimatikan dengan tombol di atas.</p>' + ''.join(transcript_of(k) for k in ['l8', 'l12', 'l18', 'l24', 'l32', 'l42', 'l44', 'l48']))
    return {'id': 'listening', 'label': '1 · Listening', 'blocks': [
        {'t': 'html', 'html': intro},
        {'t': 'mcq', 'title': 'Listening: 11 soal (7 tersirat dan 4 tersurat)', 'instr': 'Pilih satu jawaban. Pembahasan muncul setelah menjawab.', 'qs': Q},
        {'t': 'html', 'html': tr}]}


# ---------------------------------------------------------------- Reading
READING = [
    'When cruise ships first began to call at Marrowby, a harbour town of eleven thousand people, the council celebrated. Within a decade, however, footfall on the quayside had tripled in summer, and what had been a blessing for the cafés became a burden for everyone else. Rents in the old town doubled, short-term lets replaced the flats above the shops, and the bakery that had served three generations of families closed because its landlord wanted to convert the building into holiday accommodation. By 2024, fewer than six hundred people lived permanently within the old walls, compared with nearly two thousand in 1995. The mayor of the time, who had campaigned on a promise of jobs, later admitted that nobody had ever measured how many visitors the old town could absorb.',
    'The turning point came in the winter of 2025, when the council, under pressure from a residents’ petition, introduced a modest levy on overnight visitors and limited the number of days a property could be let to tourists to ninety a year. Critics predicted disaster. “Visitors will simply go elsewhere,” warned the chairman of the hoteliers’ association. In fact, bookings fell by only four per cent, and the revenue paid for a new bus route and for the retrofitting of the library with insulation and solar panels.',
    'The limit on holiday lets had an unintended consequence. Landlords who could no longer rent to tourists for most of the year began to offer longer tenancies, and a surprising number of the new tenants turned out to be remote workers who had left the cities when their employers adopted hybrid schedules. Several of them now share a co-working space in the old fish market, where a former sailor, Dan Pryce, runs a free evening class on digital security. “People assume that a quiet town is a safe town,” he says, “but half of my students have already received a phishing email.”',
    'Not everyone is convinced. Marian Hale, who has run a guesthouse on the seafront for thirty years, says the new rules have made her business harder, although she admits that the town feels more alive in November than it used to. The council’s own survey suggests that residents are divided: just over half believe the changes have improved daily life, while a third say it is too early to tell. A further complaint concerns the cameras on the quay, which were installed to count visitors. The footage is deleted after thirty days, but some residents would rather the cameras had never been fitted.',
    'Whether Marrowby’s experiment can be copied is uncertain. Delegations from two other resorts have visited, yet the town’s geography, with a single harbour and a single road in, makes it easier to monitor than most. Supporters say the same measures could work in any town willing to count its visitors honestly, but sceptics note that Marrowby also had a well-organised residents’ group, which is rare. The council’s planner, Ines Okafor, is careful not to overstate the results. “We have bought ourselves time,” she says. “The real test will come when the next generation of ships arrives, because they will carry twice as many passengers.”',
]
READING_ID = [
    'Ketika kapal pesiar pertama kali mulai singgah di Marrowby, kota pelabuhan berpenduduk sebelas ribu orang, dewan kota bersuka cita. Namun dalam satu dekade, arus pejalan kaki di dermaga naik tiga kali lipat pada musim panas, dan apa yang tadinya berkah bagi kafe berubah menjadi beban bagi semua orang lain. Sewa di kota tua berlipat dua, sewa jangka pendek menggantikan flat di atas toko-toko, dan toko roti yang melayani tiga generasi keluarga tutup karena pemilik gedungnya ingin mengubah bangunan itu menjadi penginapan liburan. Pada 2024, kurang dari enam ratus orang tinggal menetap di dalam tembok kota tua, dibandingkan hampir dua ribu pada 1995. Wali kota saat itu, yang berkampanye dengan janji lapangan kerja, kemudian mengakui bahwa tak seorang pun pernah mengukur berapa banyak pengunjung yang sanggup ditampung kota tua.',
    'Titik baliknya terjadi pada musim dingin 2025, ketika dewan kota, di bawah tekanan petisi warga, memberlakukan pungutan kecil bagi pengunjung yang menginap dan membatasi jumlah hari sebuah properti boleh disewakan kepada wisatawan menjadi sembilan puluh hari setahun. Para pengkritik meramalkan bencana. “Pengunjung akan pergi ke tempat lain saja,” kata ketua asosiasi hotelier. Nyatanya, pemesanan turun hanya empat persen, dan penerimaannya membiayai satu rute bus baru serta pemasangan insulasi dan panel surya pada perpustakaan (retrofit).',
    'Pembatasan sewa liburan itu menimbulkan akibat yang tak terduga. Para pemilik yang tidak lagi bisa menyewakan kepada wisatawan sepanjang sebagian besar tahun mulai menawarkan masa sewa lebih panjang, dan sejumlah mengejutkan penyewa baru ternyata pekerja jarak jauh yang meninggalkan kota besar ketika perusahaan mereka menerapkan jadwal hibrida. Beberapa dari mereka kini berbagi ruang kerja bersama di bekas pasar ikan, tempat seorang mantan pelaut, Dan Pryce, mengadakan kelas malam gratis tentang keamanan digital. “Orang mengira kota yang sepi adalah kota yang aman,” katanya, “tetapi separuh muridku sudah pernah menerima email phishing.”',
    'Tidak semua orang yakin. Marian Hale, yang mengelola wisma di tepi laut selama tiga puluh tahun, mengatakan aturan baru membuat usahanya lebih sulit, meski ia mengakui kota terasa lebih hidup pada bulan November daripada dulu. Survei dewan kota sendiri menunjukkan warga terbelah: lebih dari separuh percaya perubahan itu memperbaiki kehidupan sehari-hari, sementara sepertiga mengatakan masih terlalu dini untuk menilai. Keluhan lain menyangkut kamera di dermaga, yang dipasang untuk menghitung pengunjung. Rekamannya dihapus setelah tiga puluh hari, tetapi sebagian warga lebih suka kamera itu tak pernah dipasang.',
    'Apakah eksperimen Marrowby bisa ditiru masih belum pasti. Delegasi dari dua resor lain telah berkunjung, namun geografi kota itu, dengan satu pelabuhan dan satu jalan masuk, membuatnya lebih mudah dipantau daripada kebanyakan tempat. Pendukung berkata langkah yang sama bisa berhasil di kota mana pun yang mau menghitung pengunjungnya dengan jujur, tetapi kaum skeptis mencatat bahwa Marrowby juga punya kelompok warga yang terorganisasi baik, hal yang jarang. Perencana dewan kota, Ines Okafor, berhati-hati agar tidak melebih-lebihkan hasilnya. “Kami telah membeli waktu,” katanya. “Ujian sesungguhnya akan datang ketika generasi kapal berikutnya tiba, karena mereka akan membawa dua kali lipat penumpang.”',
]


def reading():
    ps = ''.join('<p lang="en"><b>[%d]</b> %s</p><p class="ir tr" lang="id">%s</p>' % (i + 1, html.escape(p, quote=False), t) for i, (p, t) in enumerate(zip(READING, READING_ID)))
    wc = sum(len(p.split()) for p in READING)
    intro = ('<h3 lang="id">Reading: The town that said “enough”</h3><p class="instr" lang="id">Baca teks (%d kata), lalu jawab 10 soal. Tema gabungan Fase 1: pariwisata berlebih dan kota yang tergusur, perubahan iklim dan retrofit, kerja jarak jauh dan hibrida, serta privasi dan keamanan digital. '
             'Teks, kota, dan tokoh di dalamnya fiktif untuk latihan. Terjemahan Indonesia ada di bawah tiap paragraf dan bisa dimatikan dengan tombol di atas.</p>' % wc) + ps
    TFNG = ['True', 'False', 'Not Given']

    def tf(q, ans, why, tip):
        return dict(q=q, opts=list(TFNG), ans=ans, why=why, tip=tip)
    qs = [
        mcq('<b>Paragraph 1.</b> What had happened in Marrowby by 2024?',
            ['Growth in tourism, once welcomed, had made the old town unaffordable and driven residents out.',
             'The cruise ships had stopped calling because the quayside was too crowded.',
             'The council had closed the bakery in order to build holiday flats.',
             'The population of the whole town had fallen from two thousand to six hundred.'],
            ['Benar. Sewa berlipat dua, sewa jangka pendek menggantikan flat, dan penghuni tetap kota tua turun dari hampir dua ribu menjadi kurang dari enam ratus. Contoh: “Rising rents have pushed many families out of the centre.” = Sewa yang naik mendorong banyak keluarga keluar dari pusat kota.',
             'Kapal tidak berhenti singgah; masalahnya justru pengunjung yang bertambah. Contoh: “The ships still dock every week.” = Kapal masih merapat tiap minggu.',
             'Yang menutup toko roti adalah pemilik gedung yang ingin menjadikannya penginapan, bukan dewan kota. Contoh: “The landlord converted the shop into flats.” = Pemilik gedung mengubah toko jadi flat.',
             'Angka dua ribu dan enam ratus hanya untuk penghuni di dalam tembok kota tua, bukan seluruh kota (sebelas ribu orang). Contoh: “Only the old walled centre lost residents.” = Hanya pusat kota bertembok yang kehilangan penghuni.'],
            'Waspadai jebakan cakupan: angka itu berlaku untuk bagian kota (old town), bukan seluruh kota.'),
        mcq('<b>Paragraph 2.</b> What was the outcome of the levy and the limit on holiday lets?',
            ['Bookings fell only slightly, and the money paid for improvements in the town.',
             'Hoteliers were proved right: visitors went elsewhere in large numbers.',
             'The council had to cancel the levy after a year.',
             'The library was closed so that the harbour wall could be repaired.'],
            ['Benar. Pemesanan turun hanya empat persen, dan penerimaan membiayai rute bus baru serta retrofit perpustakaan. Contoh: “The tax raised enough to fund a new bus service.” = Pajak itu menghasilkan dana untuk layanan bus baru.',
             'Ramalan ketua asosiasi hotelier tidak terbukti; penurunannya hanya empat persen. Contoh: “Few visitors stayed away.” = Hanya sedikit pengunjung yang menjauh.',
             'Pembatalan pungutan tidak disebut. Contoh: “The levy was withdrawn.” = Pungutan itu dicabut.',
             'Perpustakaan justru diberi insulasi dan panel surya, bukan ditutup; dinding pelabuhan tidak disebut. Contoh: “The library was retrofitted.” = Perpustakaan itu di-retrofit.'],
            'Pilih ringkasan yang cocok dengan angka (four per cent) dan penggunaan dana (bus, library).'),
        tf('<b>True / False / Not Given.</b> The council introduced the levy before the residents presented their petition.', 1,
           ['Bukan True: urutannya terbalik.',
            'Benar. Paragraf 2: dewan kota bertindak “under pressure from a residents’ petition”, jadi petisi lebih dulu. Contoh: “She resigned under pressure from the board.” = Dia mundur karena ditekan dewan; tekanan datang lebih dulu.',
            'Bukan Not Given: teks menyebut hubungan urutan itu dengan jelas.'],
           'False = teks memuat informasinya, tetapi bertentangan. Cari frasa waktu atau sebab (under pressure from).'),
        tf('<b>True / False / Not Given.</b> The number of overnight visitors fell by more than ten per cent after the levy.', 1,
           ['Bukan True: angka sebenarnya jauh lebih kecil.',
            'Benar. Teks: “bookings fell by only four per cent”. Empat persen bukan lebih dari sepuluh persen. Contoh: “Sales fell by four per cent, not ten.” = Penjualan turun empat persen, bukan sepuluh.',
            'Bukan Not Given: teks menyebut angka penurunannya.'],
           'Bandingkan angka di soal dengan angka di teks; “more than ten” bertentangan dengan “only four”.'),
        tf('<b>True / False / Not Given.</b> Dan Pryce used to work for a cybersecurity company.', 2,
           ['Bukan True: tidak ada kalimat yang menyatakannya.',
            'Bukan False: tidak ada kalimat yang membantahnya.',
            'Benar. Teks hanya menyebut ia mantan pelaut yang kini mengajar kelas keamanan digital; pekerjaan lamanya di perusahaan keamanan siber tidak dibahas. Contoh: “He once worked for a bank” akan menjadi informasi baru yang tidak ada di teks.'],
           'Not Given = teks tidak membahas hal itu. Jangan menebak dari “wajar kalau ia ahli keamanan”.'),
        mcq('<b>Paragraph 3.</b> What was the “unintended consequence” of limiting holiday lets?',
            ['Landlords offered longer tenancies, which attracted remote workers to the town.',
             'Remote workers opened new guesthouses along the seafront.',
             'Tourists began renting rooms in the old fish market.',
             'Hybrid schedules were banned in the town.'],
            ['Benar. Pemilik rumah yang tak bisa menyewakan ke wisatawan menawarkan sewa lebih panjang, dan banyak penyewa ternyata pekerja jarak jauh. Contoh: “The new rule had an unexpected side effect.” = Aturan baru itu punya efek samping tak terduga.',
             'Pekerja jarak jauh menyewa tempat tinggal dan berbagi ruang kerja, bukan membuka wisma. Contoh: “She opened a guesthouse.” = Dia membuka wisma.',
             'Bekas pasar ikan menjadi ruang kerja bersama untuk penduduk, bukan penginapan turis. Contoh: “The market now hosts a co-working space.” = Pasar itu kini jadi ruang kerja bersama.',
             'Jadwal hibrida adalah alasan mereka meninggalkan kota besar, bukan hal yang dilarang. Contoh: “Employers adopted hybrid schedules.” = Perusahaan menerapkan jadwal hibrida.'],
            'Frasa “unintended consequence” diikuti penjelasan; baca kalimat berikutnya untuk rantai sebab-akibatnya.'),
        mcq('<b>Paragraph 4.</b> What is Marian Hale’s attitude towards the new rules?',
            ['Mixed: they have made her business harder, but she accepts that the town is livelier.',
             'Hostile: she thinks the town was better before the levy.',
             'Enthusiastic: she believes her guesthouse has never been busier.',
             'Indifferent: she has no opinion about the changes.'],
            ['Benar. Ia berkata usahanya lebih sulit, “although she admits” kota lebih hidup bulan November. Itu sikap campuran. Contoh: “It has hurt my profits, but I admit it is a nicer place now.” = Labaku terpukul, tetapi harus kuakui tempat ini lebih menyenangkan.',
             'Ia tidak sepenuhnya menolak; ia mengakui sisi positif. Contoh: “I hated every change.” = Aku benci semua perubahan.',
             'Ia justru mengatakan bisnisnya lebih sulit. Contoh: “Business has never been better.” = Bisnis tak pernah sebaik ini.',
             'Ia punya pendapat jelas dan mengungkapkannya. Contoh: “I don’t mind either way.” = Aku tak keberatan atas pilihan mana pun.'],
            'Kata “although” menandai dua sisi dalam satu kalimat: sikap campuran, bukan satu arah.'),
        mcq('<b>Paragraph 5.</b> Why is it uncertain that other towns can copy Marrowby’s approach?',
            ['The town’s geography makes it easier to control than most places.',
             'Other resorts have refused to send delegations.',
             'The council’s planner disagrees with the survey results.',
             'The next ships will carry fewer passengers than before.'],
            ['Benar. Teks: satu pelabuhan dan satu jalan masuk membuat kota itu “easier to monitor than most”. Contoh: “An island is easier to police than a big city.” = Pulau lebih mudah diawasi daripada kota besar.',
             'Dua resor justru sudah berkunjung. Contoh: “Two delegations came last month.” = Dua delegasi datang bulan lalu.',
             'Planner tidak menentang survei; ia hanya berhati-hati menyatakan hasil. Contoh: “She disputed the figures.” = Dia menyangkal angkanya.',
             'Kapal generasi berikut akan membawa DUA KALI lipat penumpang, bukan lebih sedikit. Contoh: “Larger ships are expected next year.” = Kapal yang lebih besar diperkirakan tahun depan.'],
            'Pertanyaan “why is it uncertain” biasanya dijawab oleh kalimat setelah “yet” atau “but”.'),
        mcq('<b>Vocabulary in context.</b> In paragraph 5, “overstate” is closest in meaning to …',
            ['exaggerate', 'ignore', 'repeat', 'postpone'],
            ['Benar. Overstate = menyatakan sesuatu lebih besar atau lebih baik daripada kenyataannya. Contoh: “It would be wrong to overstate the benefits.” = Keliru bila melebih-lebihkan manfaatnya.',
             'Ignore = mengabaikan; Ines tidak mengabaikan hasil, ia berhati-hati menyampaikannya. Contoh: “She ignored the warning.” = Dia mengabaikan peringatan.',
             'Repeat = mengulang; tidak cocok dengan “careful not to …”. Contoh: “He repeated the question.” = Dia mengulang pertanyaan.',
             'Postpone = menunda; yang ditunda adalah acara, bukan hasil yang dinyatakan. Contoh: “They postponed the vote.” = Mereka menunda pemungutan suara.'],
            'Awalan over- sering berarti “terlalu”: overstate, overestimate, overspend.'),
        mcq('<b>Whole text.</b> Which of the following best sums up the text?',
            ['A harbour town has used a levy and limits on holiday lets to slow the loss of residents, though the results are still disputed.',
             'A harbour town has banned cruise ships and replaced tourism with remote work.',
             'A group of landlords has persuaded the council to remove all tourist taxes.',
             'Remote workers have taken over a harbour town and forced its guesthouses to close.'],
            ['Benar. Pungutan dan batas sewa liburan memperlambat hilangnya penghuni; hasilnya dinilai berbeda-beda (survei terbelah, planner berhati-hati). Contoh: “The policy worked, but opinion is split.” = Kebijakannya berhasil, tetapi pendapat terbelah.',
             'Kapal pesiar tidak dilarang; “the next generation of ships arrives” menunjukkan kapal masih datang. Contoh: “The town still welcomes ships.” = Kota masih menerima kapal.',
             'Pungutan tidak dicabut; justru dewan kota yang memberlakukannya. Contoh: “The tax was introduced, not repealed.” = Pajak diberlakukan, bukan dicabut.',
             'Pekerja jarak jauh disebut sebagai efek samping, bukan pengambil alih; hanya satu wisma yang disebut dan ia tidak tutup. Contoh: “Newcomers helped the town feel more alive.” = Pendatang membuat kota terasa lebih hidup.'],
            'Soal ringkasan: pilih opsi yang mencakup gagasan utama dan nada keseluruhan (hasil menggembirakan tetapi belum pasti).')]
    return {'id': 'reading', 'label': '2 · Reading', 'blocks': [
        {'t': 'html', 'html': intro},
        {'t': 'mcq', 'title': 'Reading: 10 soal (multiple choice, True/False/Not Given, writer’s attitude, vocabulary in context, summary)', 'instr': 'Pilih satu jawaban. Pada True/False/Not Given, pembahasan menjelaskan apa persisnya yang dikatakan atau tidak dikatakan teks.', 'qs': qs}]}, wc
