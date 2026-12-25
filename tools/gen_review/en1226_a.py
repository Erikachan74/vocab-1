"""Bagian Listening dan Reading untuk review-16 (Inggris B2, Sabtu 26 Des 2026)."""
import html
from bs4 import BeautifulSoup
from en1226_lib import *

# ---------------------------------------------------------------- Listening
PG34 = '../../listening-34/2026-12/listening-34_senin_21_12_2026.html'
PG38 = '../../listening-38/2026-12/listening-38_rabu_23_12_2026.html'
PG42 = '../../listening-42/2026-12/listening-42_jumat_25_12_2026.html'
LA = {
    'a': ('Senin 21 Des · Listening 34 · Cerita 2: The last shift at the power station', 'listening-34/2026-12/audio/l34-en-s2.mp3', 'r16-l34-en-s2.mp3', PG34),
    'b': ('Rabu 23 Des · Listening 38 · Cerita 1: The machinist who went back to school', 'listening-38/2026-12/audio/l38-en-s1.mp3', 'r16-l38-en-s1.mp3', PG38),
    'c': ('Rabu 23 Des · Listening 38 · Dialog 3: kursus analisis data yang biayanya diganti perusahaan', 'listening-38/2026-12/audio/l38-en-d3.mp3', 'r16-l38-en-d3.mp3', PG38),
    'd': ('Jumat 25 Des · Listening 42 · Cerita 3: The evening clinic in Eastholme', 'listening-42/2026-12/audio/l42-en-s3.mp3', 'r16-l42-en-s3.mp3', PG42),
    'e': ('Jumat 25 Des · Listening 42 · Klip 3: pengumuman HRD tentang petugas pertolongan pertama kesehatan mental', 'listening-42/2026-12/audio/l42-en-c3.mp3', 'r16-l42-en-c3.mp3', PG42),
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
    qs.append(mcq(aud('a') + '<b>Cerita 2.</b> What was the situation at the offshore-wind factory by December?',
        ['It had hired fewer than half of the promised workers, and half of those came from outside the town.',
         'It had hired all four hundred workers, but most of them lived outside the town.',
         'It had hired one hundred and fifty local people and planned to hire more in spring.',
         'It had not yet opened because the retraining scheme was still being organised.'],
        ['Benar (tersurat). Dewan menjanjikan empat ratus pekerjaan, tetapi sampai Desember pabrik baru mempekerjakan seratus lima puluh orang (kurang dari separuh janji) dan separuhnya dari luar kota. Contoh: “Fewer than half of the promised posts had been filled.” = Kurang dari separuh lowongan yang dijanjikan terisi.',
         'Angka empat ratus adalah janji, bukan jumlah yang sudah direkrut. Contoh: “The firm promised four hundred jobs but created far fewer.” = Perusahaan menjanjikan empat ratus pekerjaan tetapi menciptakan jauh lebih sedikit.',
         'Seratus lima puluh adalah seluruh pekerja yang direkrut, dan separuhnya dari luar kota, jadi pekerja lokal hanya sekitar tujuh puluh lima orang. Cerita juga tidak menyebut rencana merekrut lagi. Contoh: “Half of the new staff commute from other towns.” = Separuh staf baru datang dari kota lain.',
         'Pabrik sudah beroperasi dan sudah mempekerjakan orang; yang diluncurkan segera adalah program pelatihan ulang. Contoh: “The plant opened last spring.” = Pabrik itu dibuka musim semi lalu.'],
        'Soal angka: bedakan janji (400) dari kenyataan (150) lalu hitung bagian lokalnya (separuh dari 150). Jangan memilih angka pertama yang kamu dengar.'),
    )
    qs.append(mcq(aud('b') + '<b>Cerita 1.</b> What does Raymond mean when he says he had to stop believing that “learning was something that happened to other people”?',
        ['He had assumed that studying was not meant for someone with his background.',
         'He had believed that other people did all the teaching in the factory.',
         'He had thought that exam results depended entirely on luck.',
         'He had felt that his classmates were learning more than he was.'],
        ['Benar (tersirat). Ia putus sekolah pada usia enam belas tanpa kualifikasi dan mengira tak ada yang akan mempekerjakannya lagi; jadi ia menganggap belajar “urusan orang lain”, bukan dirinya. Contoh: “She never thought university was for people like her.” = Dia tak pernah mengira kuliah itu untuk orang sepertinya.',
         'Kalimat itu bicara tentang belajar, bukan siapa yang mengajar di pabrik. Contoh: “Experienced operators trained the new staff.” = Operator berpengalaman melatih staf baru.',
         'Keberuntungan tidak disebut; ia ragu karena latar belakangnya. Contoh: “The result was down to luck.” = Hasilnya hanya soal untung-untungan.',
         'Perbandingan dengan teman sekelas tidak dibahas; justru ia membantu Tomasz dengan keahlian praktiknya. Contoh: “He compared himself unfavourably with the others.” = Ia membandingkan dirinya yang kalah dengan yang lain.'],
        'Ungkapan kiasan di akhir cerita biasanya merangkum perubahan sikap tokoh. Hubungkan dengan awal cerita: putus sekolah, tanpa kualifikasi, ragu.'))
    qs.append(mcq(aud('c') + '<b>Dialog 3.</b> Why does the woman say “Then you’d better start revising now!”?',
        ['Because the company will only pay him back if he passes the final assessment.',
         'Because the course starts tomorrow and he is not yet registered.',
         'Because she thinks that the course is too hard for him.',
         'Because the company will cancel the course if too few people enrol.'],
        ['Benar (tersirat). Si pria berkata perusahaan mengganti seluruh biaya “but only if I pass the final assessment”; si wanita menyimpulkan ia harus segera belajar. “You’d better” = sebaiknya kamu (nada saran mendesak). Contoh: “You’d better leave now, or you’ll miss the train.” = Sebaiknya kamu berangkat sekarang, atau ketinggalan kereta.',
         'Ia sudah mendaftar (“I’ve signed up”), dan kursus berlangsung sepuluh minggu, bukan mulai besok. Contoh: “I haven’t registered yet.” = Aku belum mendaftar.',
         'Wanita itu tidak meragukan kemampuannya; ia hanya menanggapi syarat penggantian biaya. Contoh: “It’s too difficult for you.” = Itu terlalu sulit bagimu.',
         'Pembatalan kursus tidak pernah dibahas. Contoh: “The course will be cancelled if numbers are low.” = Kursus dibatalkan bila peminat sedikit.'],
        'Nada bercanda atau saran sering menyimpulkan syarat yang baru disebut. Cari syarat (only if …) lalu tanyakan: apa konsekuensinya bagi pembicara?'))
    qs.append(mcq(aud('d') + '<b>Cerita 3.</b> Coverage of the measles vaccine in Eastholme has now reached ninety-three per cent. How much further does it still need to rise to reach the level that experts recommend?',
        ['Two percentage points', 'Eleven percentage points', 'Nine percentage points', 'Five percentage points'],
        ['Benar (tersurat, perlu dihitung). Para ahli menyebut sembilan puluh lima persen; cakupan kini sembilan puluh tiga, jadi kurang dua poin persentase. Dr Singh sendiri berkata “two more percentage points are still needed”. Contoh: “We are two points short of the target.” = Kita kurang dua poin dari target.',
         'Sebelas adalah jumlah kasus campak dalam dua minggu musim dingin lalu, bukan selisih target. Contoh: “Eleven cases were reported.” = Sebelas kasus dilaporkan.',
         'Sembilan adalah kenaikan dari delapan puluh empat ke sembilan puluh tiga, yaitu kemajuan yang sudah dicapai, bukan sisa yang dibutuhkan. Contoh: “Coverage has risen by nine points.” = Cakupan telah naik sembilan poin.',
         'Lima tidak muncul dalam cerita. Contoh: “Only five clinics took part.” = Hanya lima klinik yang ikut.'],
        'Dengarkan tiga angka: awal (84), sekarang (93), dan target (95). Soal tentang “how much further” menanyakan target dikurangi sekarang.'))
    qs.append(mcq(aud('e') + '<b>Klip 3.</b> Why does the speaker stress that “anything you tell them stays confidential”?',
        ['To reassure staff that they can ask for support without worrying about other people finding out.',
         'To warn staff that they should not discuss their health with colleagues.',
         'To explain that the first-aiders are allowed to keep company records private.',
         'To remind staff that the intranet is only for managers.'],
        ['Benar (tersirat). Kalimat jaminan kerahasiaan dipakai agar karyawan tidak takut mencari bantuan; ini menyiratkan bahwa rasa takut dibicarakan orang bisa menghalangi mereka. Contoh: “You can talk freely; nothing will leave this room.” = Bicaralah dengan bebas; tak ada yang keluar dari ruangan ini.',
         'Pengumuman justru mengundang staf bicara dengan petugas, bukan melarang membicarakan kesehatan. Contoh: “Please do not discuss this with colleagues.” = Mohon jangan membahas ini dengan rekan kerja.',
         'Yang dirahasiakan adalah cerita karyawan, bukan arsip perusahaan. Contoh: “The report is kept in the company archive.” = Laporan itu disimpan di arsip perusahaan.',
         'Intranet hanya disebut sebagai tempat nomor meja petugas, untuk seluruh staf. Contoh: “Desk numbers are listed on the intranet.” = Nomor meja ada di intranet.'],
        'Tanyakan fungsi kalimat: untuk memberi informasi, memperingatkan, atau menenangkan? Jaminan kerahasiaan biasanya menenangkan.'))
    intro = ('<h3 lang="id">Listening: 5 audio dari kelas Senin, Rabu, dan Jumat</h3>'
             '<p class="instr" lang="id">Audio dipakai ulang dari Listening 34, 38, dan 42 (cerita, dialog singkat, dan klip pendek), tetapi pertanyaannya BARU. Putar audio di tiap soal (boleh diulang), jawab, lalu baca transkrip di bawah. Pertanyaan tidak dibacakan: cukup baca di layar.</p>')
    tr = ('<h3 lang="id">Transkrip dan terjemahan</h3><p class="instr" lang="id">Baca setelah semua soal dijawab. Terjemahan bisa dimatikan dengan tombol di atas.</p>' +
          transcript_sec('L34', 'Cerita 2') + transcript_sec('L38', 'Cerita 1') + transcript_sec('L38', 'Dialog 3') +
          transcript_sec('L42', 'Cerita 3') + transcript_sec('L42', 'Klip 3'))
    return {'id': 'listening', 'label': '1 · Listening', 'blocks': [
        {'t': 'html', 'html': intro},
        {'t': 'mcq', 'title': 'Listening: 5 soal (3 cerita, 1 dialog, 1 klip; 2 tersurat dan 3 tersirat)', 'instr': 'Pilih satu jawaban. Pembahasan muncul setelah menjawab.', 'qs': qs},
        {'t': 'html', 'html': tr}]}


# ---------------------------------------------------------------- Reading
READING = [
    'For most of the twentieth century, the terraced houses of Ashworth Vale were designed to keep the heat in. Built by the colliery for its miners, they have thick brick walls, small windows and almost no ventilation, which was a blessing during the long Pennine winters. Today it is a liability. During last July’s heatwave, indoor temperatures in some bedrooms stayed above thirty degrees for nine consecutive nights, and the town’s only GP practice recorded a threefold increase in emergency appointments from patients over seventy-five. “We were treating people for heat exhaustion in a town where it rains two hundred days a year,” says Dr Hannah Cole, one of the partners. “Nobody had planned for it.”',
    'The response began not in the surgery but in the town’s further-education college, where the vocational department had just lost most of its students. Its head, Marcus Bell, noticed that the skills which former miners had carried into electrical work, such as reading building plans, working in confined spaces and spotting a fault by its sound, were exactly those needed to retrofit old houses with insulation, ventilation and heat pumps. Within a year the college had launched a two-year apprenticeship in domestic retrofit, funded partly by a regional subsidy and partly by the local health trust, which had calculated that every pound spent on cooling a vulnerable household saved four in hospital costs.',
    'The first cohort of twenty-two apprentices, whose ages range from nineteen to fifty-eight, has now fitted shutters, loft ventilation or air-source heat pumps in nearly three hundred homes. Priority goes to households on a waiting list drawn up jointly by the practice and the council, on which patients with chronic respiratory or heart conditions come first. Danny Walsh, who spent eleven years on a warehouse floor before joining, says the work has changed how he sees his own town. “You go into a front room and there is a woman in her eighties sitting in a cardigan with every window shut because she is afraid of burglars,” he says. “You realise that you are not just fitting a vent.”',
    'The results are encouraging but hard to prove. Emergency calls from the over-seventy-fives fell by a quarter this summer, although the weather was also cooler than the year before, so the practice is reluctant to claim all the credit. Critics add that the scheme can reach only about one hundred homes a year, while the Vale has more than four thousand. Some residents have declined a visit altogether, either because they distrust unfamiliar workers or because they do not wish to admit that they struggle in the heat. “There is a stigma about being seen as frail,” Dr Cole says. “The apprentices often spend half an hour drinking tea before anyone will let them look at a window.”',
    'Even so, other councils are watching. A delegation from two former steel towns visited last month, and the college has been asked to share its curriculum. Bell is cautious about expanding. “We could train a hundred people tomorrow,” he says, “but without a longer-term commitment from government, we would be training them for a scheme that might not exist in three years.” For him, the real test is whether retrofit stops being a pilot project and becomes ordinary maintenance, as unremarkable as repairing a roof. If that happens, he believes, the town will have found something rarer than a cure: a way of being ready for the next heatwave before it arrives.',
]
READING_ID = [
    'Sepanjang sebagian besar abad ke-20, rumah-rumah petak di Ashworth Vale dirancang untuk menahan panas di dalam. Dibangun oleh perusahaan tambang bagi para penambangnya, rumah-rumah itu bertembok bata tebal, berjendela kecil, dan nyaris tanpa ventilasi, yang menjadi berkah pada musim dingin Pennine yang panjang. Kini hal itu menjadi beban. Pada gelombang panas Juli lalu, suhu dalam ruangan di beberapa kamar tidur bertahan di atas tiga puluh derajat selama sembilan malam berturut-turut, dan satu-satunya praktik dokter umum di kota itu mencatat kenaikan tiga kali lipat janji temu darurat dari pasien berusia di atas tujuh puluh lima tahun. “Kami merawat orang yang kepanasan di kota yang hujan dua ratus hari setahun,” kata Dr Hannah Cole, salah satu mitra praktik. “Tidak ada yang merencanakannya.”',
    'Tanggapannya tidak bermula di ruang praktik, melainkan di perguruan tinggi pendidikan lanjutan kota itu, yang jurusan kejuruannya baru kehilangan sebagian besar mahasiswanya. Kepalanya, Marcus Bell, menyadari bahwa keterampilan yang dibawa mantan penambang ke pekerjaan listrik, seperti membaca denah bangunan, bekerja di ruang sempit, dan mendeteksi kerusakan dari bunyinya, persis yang dibutuhkan untuk memasang perlengkapan baru pada rumah tua berupa insulasi, ventilasi, dan pompa panas. Dalam setahun, kampus itu meluncurkan magang dua tahun di bidang retrofit rumah tinggal, dibiayai sebagian oleh subsidi daerah dan sebagian oleh badan kesehatan setempat, yang telah menghitung bahwa setiap satu pound untuk mendinginkan rumah tangga rentan menghemat empat pound biaya rumah sakit.',
    'Angkatan pertama yang terdiri dari dua puluh dua peserta magang, berusia sembilan belas hingga lima puluh delapan tahun, kini telah memasang kerai, ventilasi loteng, atau pompa panas udara-ke-udara di hampir tiga ratus rumah. Prioritas diberikan kepada rumah tangga dalam daftar tunggu yang disusun bersama oleh praktik dokter dan dewan kota, dengan pasien berpenyakit kronis pernapasan atau jantung di urutan pertama. Danny Walsh, yang sebelas tahun bekerja di lantai gudang sebelum bergabung, mengatakan pekerjaan ini mengubah caranya memandang kotanya sendiri. “Kamu masuk ke ruang depan dan ada seorang perempuan delapan puluhan duduk dengan kardigan, semua jendela tertutup karena takut pencuri,” katanya. “Kamu sadar bahwa kamu tidak sekadar memasang ventilasi.”',
    'Hasilnya menggembirakan tetapi sulit dibuktikan. Panggilan darurat dari lansia di atas tujuh puluh lima turun seperempat musim panas ini, meski cuaca juga lebih sejuk daripada tahun sebelumnya, sehingga praktik itu enggan mengklaim seluruh jasanya. Para pengkritik menambahkan bahwa program ini hanya sanggup menjangkau sekitar seratus rumah per tahun, sedangkan Vale punya lebih dari empat ribu. Sebagian warga menolak kunjungan sama sekali, entah karena tak percaya pada pekerja asing atau karena tak mau mengakui bahwa mereka kesulitan menghadapi panas. “Ada stigma bila terlihat rapuh,” kata Dr Cole. “Para peserta magang sering harus minum teh setengah jam dulu sebelum ada yang mengizinkan mereka melihat jendela.”',
    'Meski begitu, dewan-dewan kota lain memperhatikan. Sebuah delegasi dari dua kota baja bekas berkunjung bulan lalu, dan kampus diminta berbagi kurikulumnya. Bell berhati-hati soal perluasan. “Kami bisa melatih seratus orang besok,” katanya, “tetapi tanpa komitmen jangka panjang dari pemerintah, kami akan melatih mereka untuk program yang mungkin tak ada lagi dalam tiga tahun.” Baginya, ujian sebenarnya adalah apakah retrofit berhenti menjadi proyek percontohan dan menjadi perawatan biasa, sebiasa memperbaiki atap. Jika itu terjadi, katanya, kota itu akan menemukan sesuatu yang lebih langka daripada obat: cara untuk siap menghadapi gelombang panas berikutnya sebelum ia tiba.',
]


def reading():
    ps = ''.join('<p lang="en"><b>[%d]</b> %s</p><p class="ir tr" lang="id">%s</p>' % (i + 1, html.escape(p, quote=False), t) for i, (p, t) in enumerate(zip(READING, READING_ID)))
    wc = sum(len(p.split()) for p in READING)
    intro = ('<h3 lang="id">Reading: Keeping the Vale cool</h3><p class="instr" lang="id">Baca teks (%d kata), lalu jawab 8 soal. Tema gabungan pekan ini: perubahan iklim dan energi, pendidikan dan keterampilan, serta kesehatan masyarakat. Teks, tokoh, dan datanya dibuat sendiri untuk latihan (kota, lembaga, dan tokoh di dalamnya fiktif). Terjemahan Indonesia ada di bawah tiap paragraf dan bisa dimatikan dengan tombol di atas.</p>' % wc) + ps
    TFNG = ['True', 'False', 'Not Given']

    def tf(q, ans, why, tip):
        return dict(q=q, opts=list(TFNG), ans=ans, why=why, tip=tip)
    qs = [
        mcq('<b>Paragraph 1.</b> Why have the old terraced houses become a problem for the town?',
            ['Their design, which once helped in winter, now traps dangerous heat in summer.',
             'They were built so cheaply that they cannot be repaired.',
             'Too many elderly people share each house.',
             'They stand too close to the colliery, where temperatures are higher.'],
            ['Benar. Tembok tebal dan ventilasi minim “was a blessing” di musim dingin, tetapi kini “a liability” karena suhu kamar bisa lebih dari tiga puluh derajat. Contoh: “The same design that kept us warm now keeps us hot.” = Rancangan yang dulu menghangatkan kini membuat kami kepanasan.',
             'Teks tidak mengatakan rumah itu murahan; justru tembok bata tebal. Contoh: “The houses were built from poor materials.” = Rumah itu dibangun dari bahan buruk.',
             'Jumlah penghuni tidak dibahas; yang disebut hanya pasien lansia yang terdampak. Contoh: “Several families live in each house.” = Beberapa keluarga tinggal di tiap rumah.',
             'Lokasi dekat tambang tidak dikaitkan dengan suhu. Contoh: “The pit raised the temperature of the valley.” = Tambang menaikkan suhu lembah.'],
            'Kata “liability” di akhir menandai kontras dengan “blessing”: sesuatu yang dulu menguntungkan kini merugikan.'),
        mcq('<b>Paragraph 2.</b> What did Marcus Bell realise about the former miners?',
            ['The skills they already had could be reused in a new kind of work.',
             'They would have to be replaced by younger apprentices.',
             'They had no qualifications that employers would recognise.',
             'They preferred electrical work to building work.'],
            ['Benar (tersirat). Keahlian membaca denah, bekerja di ruang sempit, dan mendeteksi kerusakan dari bunyi “were exactly those needed to retrofit” rumah. Itu contoh transferable skills. Contoh: “Her teaching skills transfer well to training new staff.” = Keterampilan mengajarnya cocok untuk melatih staf baru.',
             'Teks tidak mengatakan mereka harus digantikan; peserta magang justru berusia sembilan belas sampai lima puluh delapan. Contoh: “Older workers were replaced by graduates.” = Pekerja senior digantikan lulusan baru.',
             'Kualifikasi mereka tidak dibahas. Contoh: “None of them held a certificate.” = Tak satu pun punya sertifikat.',
             'Preferensi pekerjaan tidak disebut. Contoh: “Most of them preferred working outdoors.” = Kebanyakan lebih suka bekerja di luar ruangan.'],
            'Soal “realise” biasanya menanyakan gagasan kunci kalimat itu; di sini, “exactly those needed” = keterampilan lama cocok untuk pekerjaan baru.'),
        tf('<b>True / False / Not Given.</b> The apprenticeship is paid for entirely by the local health trust.', 1,
           ['Bukan True: teks tidak menyatakan dana seluruhnya dari badan kesehatan.',
            'Benar. Paragraf 2: magang itu dibiayai “partly by a regional subsidy and partly by the local health trust”, jadi bukan sepenuhnya oleh badan kesehatan. Contoh: “Funded partly by the council” tidak sama dengan “funded entirely by the council”.',
            'Bukan Not Given: teks menyebut sumber dana secara jelas.'],
           'False = teks memuat informasinya, tetapi bertentangan. Kata “entirely” sering menjadi jebakan; cari kata “partly”.'),
        tf('<b>True / False / Not Given.</b> The practice and the council together decide which households are visited first.', 0,
           ['Benar. Paragraf 3: daftar tunggu “drawn up jointly by the practice and the council”, dengan pasien kronis di urutan pertama. Contoh: “The list was compiled jointly by two agencies.” = Daftar itu disusun bersama oleh dua lembaga.',
            'Bukan False: tidak ada kalimat yang membantah.',
            'Bukan Not Given: teks menyebut siapa yang menyusun daftarnya.'],
           'Cari frasa yang berarti “bersama-sama” (jointly) lalu cocokkan pelaku dan tugasnya dengan soal.'),
        tf('<b>True / False / Not Given.</b> Danny Walsh intends to start his own retrofit company after he finishes the apprenticeship.', 2,
           ['Bukan True: tidak ada kalimat yang menyatakannya.',
            'Bukan False: tidak ada kalimat yang membantahnya.',
            'Benar. Teks hanya menyebut pekerjaan lamanya (gudang) dan bagaimana pekerjaan ini mengubah pandangannya; rencana masa depannya tidak dibahas. Contoh: “He plans to open his own firm” akan menjadi informasi baru yang tidak ada di teks.'],
           'Not Given = teks tidak membahas hal itu. Jangan menebak dari “wajar saja kalau dia ingin usaha sendiri”.'),
        mcq('<b>Paragraph 4.</b> Why is the practice unwilling to claim all the credit for the fall in emergency calls?',
            ['The summer was also cooler than the year before, so the weather may have contributed.',
             'The scheme has reached only about one hundred homes, which is too few to count.',
             'Some residents refused to let the apprentices into their homes.',
             'The health trust has not yet published its figures.'],
            ['Benar. Teks: panggilan darurat turun seperempat, “although the weather was also cooler”, jadi praktik enggan mengklaim seluruh jasanya. Contoh: “Sales rose, although the weather may also have helped.” = Penjualan naik, meski cuaca mungkin ikut membantu.',
             'Jumlah rumah yang terjangkau adalah kritik terpisah tentang skala, bukan alasan keraguan terhadap sebab penurunan. Contoh: “The scheme is too small to solve the problem.” = Program itu terlalu kecil untuk menyelesaikan masalah.',
             'Penolakan sebagian warga disebut sebagai hambatan, bukan alasan keengganan klaim. Contoh: “Some tenants declined the offer.” = Beberapa penyewa menolak tawaran.',
             'Publikasi data badan kesehatan tidak disebut. Contoh: “The report will appear in spring.” = Laporannya terbit musim semi.'],
            'Cari kata penghubung kontras (although) dalam kalimat yang sama dengan hasil: di sana biasanya tersimpan alasan keraguan.'),
        mcq('<b>Paragraph 5.</b> What is Bell’s attitude towards expanding the scheme?',
            ['Cautious: he wants a long-term commitment from government before training more people.',
             'Enthusiastic: he plans to train a hundred apprentices immediately.',
             'Doubtful: he thinks that the scheme should be closed within three years.',
             'Indifferent: he believes that the decision belongs to other councils.'],
            ['Benar. Ia berkata “we could train a hundred people tomorrow”, tetapi tanpa komitmen jangka panjang pemerintah, pelatihan itu bisa sia-sia. Itu sikap hati-hati. Contoh: “I’m willing to grow, but only if the funding is secure.” = Aku mau berkembang, tetapi hanya jika dananya aman.',
             'Ia mampu melatih seratus orang, tetapi sengaja menahan diri; bukan antusias tanpa syarat. Contoh: “We will start tomorrow.” = Kami mulai besok.',
             'Ia tidak ingin menutup program; ia khawatir tanpa dukungan program itu mungkin tak ada lagi. Contoh: “The scheme should be abandoned.” = Program itu sebaiknya ditinggalkan.',
             'Ia peduli sekali, terlihat dari uraiannya tentang ujian sebenarnya. Contoh: “It is not my concern.” = Itu bukan urusanku.'],
            'Soal “attitude” menilai nada: kata “but” setelah kemampuan (“could train a hundred … but without …”) menandai kehati-hatian.'),
        mcq('<b>Vocabulary in context.</b> In paragraph 1, “a liability” is closest in meaning to …',
            ['a disadvantage', 'a guarantee', 'a legal duty', 'a tradition'],
            ['Benar. Liability di sini = sesuatu yang menjadi beban atau kelemahan; kontras dengan “blessing”. Contoh: “Poor maps are a liability on a long hike.” = Peta yang buruk menjadi beban dalam pendakian panjang.',
             'Guarantee = jaminan; maknanya berlawanan dengan konteks. Contoh: “The shop offers a five-year guarantee.” = Toko itu memberi garansi lima tahun.',
             'Liability memang bisa berarti tanggung jawab hukum, tetapi di kalimat ini rumah adalah subjek yang menjadi masalah, bukan pihak yang bertanggung jawab. Contoh: “The firm admitted liability for the accident.” = Perusahaan mengakui tanggung jawab atas kecelakaan itu.',
             'Tradition = kebiasaan turun-temurun; tidak sesuai dengan kontras “blessing” dan “today”. Contoh: “It is a local tradition.” = Itu tradisi setempat.'],
            'Kata dengan lebih dari satu arti: pilih arti yang cocok dengan kontras kalimat (“a blessing … Today it is a liability”).'),
    ]
    return {'id': 'reading', 'label': '2 · Reading', 'blocks': [
        {'t': 'html', 'html': intro},
        {'t': 'mcq', 'title': 'Reading: 8 soal (multiple choice, True/False/Not Given, writer’s attitude, vocabulary in context)', 'instr': 'Pilih satu jawaban. Pada True/False/Not Given, pembahasan menjelaskan apa persisnya yang dikatakan atau tidak dikatakan teks.', 'qs': qs}]}, wc
