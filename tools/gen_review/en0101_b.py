"""Bagian Vocab dan Pelafalan untuk review-20 (Evaluasi Fase 1, Inggris B2)."""
import re, glob
from en0101_lib import *


def vcls(n):
    return glob.glob('%s/vocab-%d/2026-12/*.html' % (ROOT, n))[0]


def vdata(n):
    return data_of(vcls(n))


# ---------------------------------------------------------------- Vocab
def vocab():
    qs = [
        mcq('After months of working late every night, she suffered from ___ and had to take a long holiday.',
            ['burnout', 'a deadline', 'a commute', 'a boundary'],
            ['Benar (Vocab 7). Burnout = kelelahan fisik dan mental akibat stres kerja berkepanjangan; kolokasi: suffer from / experience burnout. Contoh: “Nurses are at high risk of burnout.” = Perawat berisiko tinggi mengalami burnout.',
             'Deadline = tenggat; orang tidak “menderita dari” sebuah tenggat dalam arti ini. Contoh: “The deadline is Friday.” = Tenggatnya hari Jumat.',
             'Commute = perjalanan pulang-pergi ke tempat kerja. Contoh: “My commute takes an hour.” = Perjalanan ke kantorku satu jam.',
             'Boundary = batas yang kita tetapkan, mis. antara kerja dan istirahat. Contoh: “Set clear boundaries with your manager.” = Tetapkan batas yang jelas dengan atasanmu.'],
            'Petunjuk: “working late every night … long holiday” = kelelahan akibat kerja = burnout.'),
        mcq('The newspaper had to ___ the story after it emerged that the photograph had been faked.',
            ['retract', 'verify', 'bias', 'hoax'],
            ['Benar (Vocab 11). Retract = menarik kembali pernyataan atau berita secara resmi karena ternyata salah. Contoh: “The magazine retracted the article.” = Majalah itu menarik artikelnya.',
             'Verify = memeriksa kebenaran sesuatu; dilakukan sebelum menerbitkan. Contoh: “Verify the source before you share.” = Periksa sumbernya sebelum membagikan.',
             'Bias = kecenderungan berpihak; kata benda, bukan kata kerja di sini. Contoh: “The report shows political bias.” = Laporan itu menunjukkan keberpihakan politik.',
             'Hoax = berita atau lelucon bohong yang disengaja (kata benda). Contoh: “The moon-landing hoax theory is false.” = Teori tipuan pendaratan bulan itu keliru.'],
            'Pola: retract + statement / story / claim. Kata kerja yang cocok dengan “had to … the story”.'),
        mcq('Many brands are accused of ___ when they advertise themselves as eco-friendly without changing how their products are made.',
            ['greenwashing', 'fast fashion', 'landfill', 'upcycling'],
            ['Benar (Vocab 13). Greenwashing = pencitraan palsu ramah lingkungan. Contoh: “The oil firm was accused of greenwashing.” = Perusahaan minyak itu dituduh greenwashing.',
             'Fast fashion = pakaian murah yang cepat usang. Contoh: “Fast fashion creates huge amounts of waste.” = Fast fashion menghasilkan limbah sangat banyak.',
             'Landfill = tempat pembuangan sampah akhir. Contoh: “Most plastic ends up in landfill.” = Sebagian besar plastik berakhir di tempat pembuangan.',
             'Upcycling = mengubah barang bekas menjadi barang bernilai lebih tinggi. Contoh: “She is upcycling old doors into tables.” = Dia mengubah pintu bekas jadi meja.'],
            'Petunjuk definisi: “advertise as eco-friendly without changing” = greenwashing (green + whitewash).'),
        mcq('The city plans to introduce a tourist ___ on overnight stays to pay for cleaning and repairing the old streets.',
            ['levy', 'itinerary', 'livelihood', 'heritage'],
            ['Benar (Vocab 17). Levy = pungutan resmi yang dikenakan untuk tujuan tertentu. Contoh: “A small levy funds the city’s parks.” = Pungutan kecil membiayai taman kota.',
             'Itinerary = rencana perjalanan. Contoh: “Our itinerary includes three cities.” = Rencana perjalanan kami mencakup tiga kota.',
             'Livelihood = sumber penghidupan. Contoh: “Fishing is their livelihood.” = Menangkap ikan adalah mata pencaharian mereka.',
             'Heritage = warisan budaya. Contoh: “The castle is part of our heritage.” = Kastil itu bagian dari warisan kita.'],
            'Kata kunci: “introduce … on overnight stays to pay for” = pungutan = levy.'),
        mcq('Critics describe the system as a ___: no one outside the company knows how it reaches its decisions.',
            ['black box', 'game changer', 'double-edged sword', 'oversight'],
            ['Benar (Vocab 21). Black box = sistem yang bagian dalamnya tidak dapat dilihat atau dijelaskan. Contoh: “The algorithm is a black box to users.” = Algoritme itu kotak hitam bagi pengguna.',
             'Game changer = hal yang mengubah keadaan secara besar-besaran. Contoh: “The vaccine was a game changer.” = Vaksin itu mengubah keadaan.',
             'Double-edged sword = hal yang punya manfaat sekaligus risiko. Contoh: “Social media is a double-edged sword.” = Media sosial bagaikan pedang bermata dua.',
             'Oversight = pengawasan (atau kelalaian karena terlewat). Contoh: “Independent oversight is needed.” = Dibutuhkan pengawasan independen.'],
            'Petunjuk: “no one knows how it reaches its decisions” = kurang transparan = black box.'),
        mcq('He is taking a six-month ___ to write a book before he returns to the university.',
            ['sabbatical', 'burnout', 'commute', 'workload'],
            ['Benar (Vocab 23). Sabbatical = cuti panjang untuk riset, menulis, atau beristirahat. Contoh: “She spent her sabbatical in Kyoto.” = Dia menghabiskan cuti panjangnya di Kyoto.',
             'Burnout = kelelahan kerja; bukan cuti yang diambil. Contoh: “Burnout can last for months.” = Burnout bisa berlangsung berbulan-bulan.',
             'Commute = perjalanan harian ke tempat kerja. Contoh: “A long commute is tiring.” = Perjalanan harian yang jauh melelahkan.',
             'Workload = jumlah pekerjaan yang harus dikerjakan. Contoh: “Her workload doubled.” = Beban kerjanya berlipat dua.'],
            'Kolokasi: take / go on a sabbatical.'),
        mcq('She went into her ___ when the bank paid out more money than she had in her account.',
            ['overdraft', 'mortgage', 'deposit', 'instalment'],
            ['Benar (Vocab 27). Overdraft = saldo minus yang diizinkan bank; kolokasi: go into / be in overdraft. Contoh: “He is £200 into his overdraft.” = Dia minus £200 di rekeningnya.',
             'Mortgage = pinjaman untuk membeli rumah. Contoh: “They took out a mortgage.” = Mereka mengambil KPR.',
             'Deposit = uang muka atau setoran. Contoh: “She paid a deposit on the flat.” = Dia membayar uang muka flat itu.',
             'Instalment = cicilan. Contoh: “Pay in three monthly instalments.” = Bayar dalam tiga cicilan bulanan.'],
            'Petunjuk: “paid out more than she had” = saldo minus = overdraft.'),
        mcq('Tenants who cannot pay the rent for several months may face ___ from their homes.',
            ['eviction', 'regeneration', 'sprawl', 'amenities'],
            ['Benar (Vocab 31). Eviction = pengusiran penghuni dari tempat tinggal secara hukum. Contoh: “The family fought their eviction.” = Keluarga itu melawan pengusiran mereka.',
             'Regeneration = peremajaan kawasan. Contoh: “Urban regeneration revived the docks.” = Peremajaan kota menghidupkan kembali dermaga.',
             'Sprawl = perluasan kota tak terkendali. Contoh: “Urban sprawl swallows farmland.” = Perluasan kota menelan lahan pertanian.',
             'Amenities = fasilitas umum. Contoh: “The flat has good local amenities.” = Flat itu punya fasilitas sekitar yang baik.'],
            'Kolokasi: face eviction / be evicted from.'),
        mcq('Farmers lost most of their crops during the long ___ last summer.',
            ['drought', 'levy', 'sabbatical', 'hoax'],
            ['Benar (Vocab 33). Drought = kemarau panjang. Contoh: “The drought killed the harvest.” = Kemarau panjang menggagalkan panen.',
             'Levy = pungutan resmi. Contoh: “A new levy was announced.” = Pungutan baru diumumkan.',
             'Sabbatical = cuti panjang. Contoh: “He is on sabbatical.” = Dia sedang cuti panjang.',
             'Hoax = berita bohong. Contoh: “The call was a hoax.” = Telepon itu tipuan.'],
            'Petunjuk: “lost crops … long … last summer” = kemarau.'),
        mcq('At the end of the course you will receive a ___ that proves you are qualified to teach adults.',
            ['credential', 'aptitude', 'mentor', 'curriculum'],
            ['Benar (Vocab 37). Credential = bukti kualifikasi, mis. sertifikat atau gelar. Contoh: “Her credentials include a master’s degree.” = Kualifikasinya mencakup gelar magister.',
             'Aptitude = bakat. Contoh: “He has an aptitude for languages.” = Dia berbakat berbahasa.',
             'Mentor = pembimbing (orang). Contoh: “My mentor is a retired teacher.” = Mentorku seorang guru pensiunan.',
             'Curriculum = isi pelajaran. Contoh: “The curriculum covers grammar.” = Kurikulum itu mencakup tata bahasa.'],
            'Benda yang “diterima dan membuktikan” kualifikasi = credential.'),
        mcq('A ___ condition such as diabetes needs treatment over many years.',
            ['chronic', 'preventive', 'underserved', 'derelict'],
            ['Benar (Vocab 41). Chronic = berlangsung lama atau terus-menerus (penyakit). Contoh: “She has chronic back pain.” = Dia mengalami nyeri punggung kronis.',
             'Preventive = bersifat pencegahan, untuk tindakan atau perawatan. Contoh: “Preventive care saves money.” = Perawatan pencegahan menghemat biaya.',
             'Underserved = kekurangan layanan (wilayah atau kelompok). Contoh: “Underserved areas lack clinics.” = Wilayah kurang terlayani tak punya klinik.',
             'Derelict = terbengkalai (bangunan). Contoh: “A derelict hospital.” = Rumah sakit terbengkalai.'],
            'Chronic (lama) berlawanan dengan acute (mendadak dan singkat).'),
        mcq('The company admitted that a data ___ had exposed the personal details of two million customers.',
            ['breach', 'consent', 'phishing', 'encryption'],
            ['Benar (Vocab 43). Breach = pelanggaran atau kebocoran keamanan; kolokasi: data breach. Contoh: “The breach was discovered in May.” = Kebocoran itu ditemukan bulan Mei.',
             'Consent = persetujuan. Contoh: “You must give your consent.” = Kamu harus memberi persetujuan.',
             'Phishing = penipuan lewat pesan palsu untuk mencuri data. Contoh: “Phishing emails look genuine.” = Email phishing tampak asli.',
             'Encryption = penyandian data agar tidak terbaca pihak lain. Contoh: “Encryption protects messages.” = Enkripsi melindungi pesan.'],
            'Kolokasi tetap: data breach (kebocoran data).'),
        mcq('Droughts reduced the ___ of wheat per hectare by almost a fifth.',
            ['yield', 'intake', 'compost', 'famine'],
            ['Benar (Vocab 47). Yield = hasil panen per satuan lahan. Contoh: “Higher yields feed more people.” = Hasil panen lebih tinggi memberi makan lebih banyak orang.',
             'Intake = jumlah yang dimakan atau dikonsumsi. Contoh: “Reduce your sugar intake.” = Kurangi asupan gulamu.',
             'Compost = kompos dari sisa organik. Contoh: “Add compost to the soil.” = Tambahkan kompos ke tanah.',
             'Famine = kelaparan massal. Contoh: “Famine followed the drought.” = Kelaparan menyusul kemarau.'],
            'Kata kunci: “per hectare” = hasil panen = yield.'),
        mcq('Using AI in hiring is a ___: it saves time, but it can also repeat old biases.',
            ['double-edged sword', 'game changer', 'black box', 'tipping point'],
            ['Benar (Vocab 21). A double-edged sword = sesuatu yang punya keuntungan dan kerugian sekaligus. Contoh: “Fame is a double-edged sword.” = Ketenaran bagaikan pedang bermata dua.',
             'A game changer = hal yang mengubah segalanya, biasanya positif; tidak menunjukkan sisi buruk. Contoh: “The new engine is a game changer.” = Mesin baru itu mengubah segalanya.',
             'A black box = sistem yang tak transparan; tidak menyatakan manfaat dan risiko sekaligus. Contoh: “The model is a black box.” = Modelnya kotak hitam.',
             'A tipping point = titik kritis ketika perubahan kecil memicu perubahan besar. Contoh: “We reached a tipping point.” = Kita sampai di titik kritis.'],
            'Struktur “it …, but it can also …” = dua sisi = double-edged sword.'),
        mcq('We should ___ on rice and tinned food before the shops close for the holiday.',
            ['stock up', 'cut down', 'keep track', 'sign up'],
            ['Benar (Vocab 47). Stock up on = menimbun persediaan. Contoh: “She stocked up on batteries.” = Dia menimbun baterai.',
             'Cut down on = mengurangi; tidak cocok dengan toko yang akan tutup. Contoh: “Cut down on sugar.” = Kurangi gula.',
             'Keep track of = memantau perkembangan; tidak memakai on. Contoh: “Keep track of your spending.” = Pantau pengeluaranmu.',
             'Sign up for = mendaftar; tidak berhubungan dengan belanja. Contoh: “Sign up for the course.” = Daftarlah untuk kursus itu.'],
            'Petunjuk: “before the shops close” = menimbun persediaan = stock up on.'),
        mcq('He has been ___ at both ends for months, working all day and studying all night.',
            ['burning the candle', 'clocking off', 'micromanaging', 'detaching'],
            ['Benar (Vocab 23). Burn the candle at both ends = bekerja atau begadang berlebihan sehingga kelelahan. Contoh: “She burns the candle at both ends.” = Dia memeras tenaga dari dua arah.',
             'Clock off = berhenti bekerja dan pulang. Contoh: “I clock off at six.” = Aku selesai kerja pukul enam.',
             'Micromanage = mengawasi pekerjaan orang secara berlebihan. Contoh: “Don’t micromanage the team.” = Jangan mengatur tim sampai hal terkecil.',
             'Detach = melepaskan diri secara emosional. Contoh: “He detached himself from the quarrel.” = Dia menjauhkan diri dari pertengkaran.'],
            'Idiom lengkap: burn the candle at both ends; petunjuk “at both ends” hanya cocok dengan satu opsi.'),
    ]

    def f(q, ans, show, e, hint, tip):
        return dict(q=q, ans=ans, show=show, e=e, hint=hint, tip=tip)
    fs = [
        f('She has always been ___ with money, buying second-hand clothes and cooking at home to save.', ['frugal'], '<b>frugal</b>',
          'Frugal = hemat dan berhati-hati membelanjakan uang. Contoh: “A frugal lifestyle saves money.” = Gaya hidup hemat menyimpan uang.', 'adjektiva, 6 huruf (Vocab 27)', 'Bandingkan: stingy (pelit, nada negatif) dan thrifty (hemat, nada positif).'),
        f('The shop sells ___ phones: they have been repaired and tested, and cost less than new ones.', ['refurbished'], '<b>refurbished</b>',
          'Refurbished = diperbaiki dan dibersihkan agar seperti baru. Contoh: “A refurbished laptop is cheaper.” = Laptop yang diperbaiki lebih murah.', 'adjektiva (Vocab 13), 11 huruf', 'Awalan re- (lagi) + furbish (menggosok).'),
        f('Campaigners want greater ___ about how the algorithm makes its decisions. (TRANSPARENT)', ['transparency'], '<b>transparency</b>',
          'Setelah “greater” dibutuhkan kata benda: transparent (adj) → transparency (n). Contoh: “The law demands transparency.” = Hukum itu menuntut keterbukaan.', 'word formation, kata benda (Vocab 21)', 'Akhiran -ent → -ency.'),
        f('Visitors are advised to ___ clear of the main square at noon, when it is most crowded. (avoid)', ['steer'], '<b>steer</b> (steer clear of)',
          'Steer clear of = menghindari. Contoh: “Steer clear of the busy road.” = Hindari jalan yang ramai itu.', 'phrasal idiom, 5 huruf (Vocab 17)', 'Pola: steer clear of + hal.'),
        f('The government has promised to cut ___ from transport by 2035. (EMIT)', ['emissions'], '<b>emissions</b>',
          'Kata benda jamak setelah “cut”: emit (v) → emission/emissions. Contoh: “Emissions fell last year.” = Emisi turun tahun lalu.', 'word formation, kata benda jamak (Vocab 33)', 'Kata ini hampir selalu jamak untuk gas.'),
        f('Staff must use two-step ___ every time they log in to the company system. (AUTHENTICATE)', ['authentication'], '<b>authentication</b>',
          'Kata benda: authenticate (v) → authentication (n). Contoh: “Two-step authentication adds protection.” = Autentikasi dua langkah menambah perlindungan.', 'word formation, kata benda (Vocab 43)', 'Akhiran -ate → -ation.'),
        f('The doctor recommended a change in her ___ habits, with more fibre and less sugar. (DIET)', ['dietary'], '<b>dietary</b>',
          'Sebelum kata benda “habits” dibutuhkan adjektiva: diet (n) → dietary (adj). Contoh: “Dietary advice is free.” = Saran pola makan gratis.', 'word formation, adjektiva (Vocab 47)', 'Akhiran -ary membentuk adjektiva.'),
        f('Try to ___ off your phone after six o’clock so that you can really rest. (stop using it)', ['switch'], '<b>switch</b> (switch off)',
          'Switch off = mematikan perangkat, juga berarti berhenti memikirkan pekerjaan. Contoh: “I can’t switch off at night.” = Aku tak bisa melepas pikiran di malam hari.', 'phrasal verb, 6 huruf (Vocab 7)', 'Pola: switch off + benda; atau switch off tanpa objek.'),
    ]
    return {'id': 'vocab', 'label': '3 · Vocab', 'blocks': [
        {'t': 'mcq', 'title': 'Vocab: pilihan ganda (16 soal baru, kata B2 dari Vocab 7 sampai 47)', 'instr': 'Urutan opsi diacak. Pilih satu jawaban.', 'qs': qs},
        {'t': 'fill', 'title': 'Vocab: isian (8 soal)', 'instr': 'Ketik satu kata lalu tekan Periksa. Huruf besar tidak berpengaruh.', 'qs': fs}]}


# ---------------------------------------------------------------- Pelafalan
def lafal():
    tables = ''
    titles = {11: 'Misinformation dan media literacy (Vocab 11, Jumat 4 Des)', 21: 'Artificial intelligence in everyday life (Vocab 21, Jumat 11 Des)',
              31: 'Housing and urban living (Vocab 31, Jumat 18 Des)', 47: 'Food systems, nutrition, and food waste (Vocab 47, Rabu 30 Des)'}
    for n in (11, 21, 31, 47):
        t = blocks('V%d' % n, 'lafal', 'html')[0]['html']
        m = re.search(r'<div class="tw">.*?</div>', t, re.S).group(0)
        for old in sorted(set(re.findall(r'audio/[\w.-]*fitur\d+\.mp3', m))):
            base = old.split('/')[-1]
            copy_audio('%s/vocab-%d/2026-12/%s' % (ROOT, n, old), 'r20-' + base)
            m = m.replace(old, 'audio/r20-' + base)
        tables += '<h4 lang="id"%s>%s</h4>' % (' style="margin-top:14px"' if tables else '', titles[n]) + m
    intro = ('<h3 lang="id">Bunyi dan tekanan yang perlu dijaga (pilihan dari empat pekan)</h3>'
             '<p class="instr" lang="id">Tiap baris punya audio contoh cara ngomongnya: dengarkan, lalu tirukan saat jeda. Empat tabel diambil dari Vocab 11 (minggu pertama), 21 (minggu kedua), 31 (minggu ketiga), dan 47 (minggu kelima). '
             'Di bawahnya ada 16 kata dari delapan kelas, empat pasangan bunyi mirip, daftar periksa mandiri (bukan penilaian suara), dan soal pilihan ganda.</p>')
    picks_w = {7: ['w01', 'w08'], 13: ['w05', 'w09'], 17: ['w04', 'w05'], 27: ['w03', 'w07'], 37: ['w04', 'w06'], 41: ['w03', 'w11'], 43: ['w05', 'w07'], 47: ['w02', 'w03']}
    picks_p = {11: ['pair1'], 17: ['pair3'], 27: ['pair3'], 31: ['pair2']}
    pw, pp = [], []
    for n, nms in list(picks_w.items()) + list(picks_p.items()):
        items = {it['a'].split('/')[-1]: it for b in vdata(n)['tabs'] if b['id'] == 'lafal' for bb in b['blocks'] if bb['t'] == 'pron' for it in bb['items']}
        for nm in nms:
            key = [k for k in items if k.endswith('-%s.mp3' % nm)]
            assert key, (n, nm)
            it = dict(items[key[0]])
            assert it.get('rd'), (n, nm)
            copy_audio('%s/vocab-%d/2026-12/%s' % (ROOT, n, it['a']), 'r20-v%d-%s.mp3' % (n, nm))
            it['a'] = 'audio/r20-v%d-%s.mp3' % (n, nm)
            (pw if nm.startswith('w') else pp).append(it)
    check = ['Saya mengucap productivity dengan tekanan di -TIV- (pro-duc-TIV-i-ty) dan authentication dengan tekanan di -CA- (au-then-ti-CA-tion).',
             'Saya mengucap -tion, -tious, dan -ssi- sebagai /ʃ/ pada nutritious dan gentrification, bukan “tion”.',
             'Saya tidak membunyikan t pada mortgage dan membunyikan g sebagai /dʒ/.',
             'Saya menekan anonymous di suku kedua (a-NON-y-mous) dan perishable di suku pertama (PER-ish-a-ble).',
             'Saya membedakan /v/ dan /f/ pada vine – fine, dan vokal pendek /ʊ/ – panjang /uː/ pada foot – food.',
             'Saya membedakan /s/ dan /z/ pada rice – rise.',
             'Saya mengucap akhiran -ed sebagai /t/, /d/, atau /ɪd/ sesuai bunyi sebelumnya (processed /t/, fortified /d/, wanted /ɪd/).']

    def mk(q, opts, why, tip):
        return mcq(q, opts, why, tip)
    qs = [
        mk('Where is the main stress in “productivity” /ˌprɑː.dʌkˈtɪv.ə.ti/?',
           ['on the third syllable: pro-duc-TIV-i-ty', 'on the first syllable: PRO-duc-tiv-i-ty', 'on the second syllable: pro-DUC-tiv-i-ty', 'on the last syllable: pro-duc-tiv-i-TY'],
           ['Benar. Akhiran -ity menarik tekanan ke suku tepat sebelumnya: pro-duc-TIV-i-ty. Bandingkan productive = pro-DUC-tive. Contoh lain: possiBILity, creaTIVity.',
            'Suku pertama hanya mendapat tekanan sekunder. Contoh: “PROduct”, tetapi “proDUCtivity”.',
            'Tekanan di -DUC- adalah pola kata productive, bukan productivity. Contoh: “proDUCtive” (adj) vs “productiVITy” (n).',
            'Akhiran -ity tidak menerima tekanan; -y di akhir lemah. Contoh: “activity” = ac-TIV-i-ty.'],
           'Aturan: akhiran -ity, -ic, -tion menarik tekanan ke suku di depannya.'),
        mk('Which word contains the /ʃ/ sound (as in “sheep”)?',
           ['nutritious', 'mortgage', 'deposit', 'itinerary'],
           ['Benar. nutritious /nuːˈtrɪʃ.əs/: huruf -ti- sebelum vokal dibaca /ʃ/. Contoh lain: ambitious, delicious.',
            'mortgage /ˈmɔːr.ɡɪdʒ/ memuat /dʒ/ (g lembut), bukan /ʃ/. Contoh: “bridge /brɪdʒ/”.',
            'deposit /dɪˈpɑː.zɪt/ memuat /z/ pada s di tengah. Contoh: “position /pəˈzɪʃ.ən/”.',
            'itinerary /aɪˈtɪn.ə.rer.i/ tidak memuat /ʃ/. Contoh: “library”.'],
           'Huruf -ti-, -ci-, -ssi- sebelum vokal sering dibaca /ʃ/.'),
        mk('Which letter is silent in “mortgage” /ˈmɔːr.ɡɪdʒ/?',
           ['the t', 'the m', 'the o', 'the g'],
           ['Benar. Huruf t tidak dibunyikan: mor-gij. Contoh lain: castle /ˈkæs.əl/, listen /ˈlɪs.ən/.',
            'Huruf m dibaca /m/ di awal kata. Contoh: “money”.',
            'Huruf o dibaca /ɔː/ pada suku pertama. Contoh: “morning”.',
            'Huruf g dibaca /dʒ/ (g lembut) di akhir. Contoh: “bridge”.'],
           'Beberapa kata punya huruf bisu: mortgage (t), debt (b), castle (t), listen (t).'),
        mk('Where is the main stress in “anonymous” /əˈnɑː.nə.məs/?',
           ['on the second syllable: a-NON-y-mous', 'on the first syllable: AN-on-y-mous', 'on the third syllable: a-non-Y-mous', 'on the last syllable: a-non-y-MOUS'],
           ['Benar. Suku pertama /ə/ lemah, tekanan jatuh di suku kedua: a-NON-y-mous. Contoh lain: aBOUT, aGAIN.',
            'Suku pertama berupa /ə/ lemah dan tidak ditekan. Contoh: “aBOVE”, bukan “Above”.',
            'Suku ketiga /nə/ ringan dan melemah. Contoh: “aNONymous” lebih alami daripada “anonYmous”.',
            'Akhiran -mous /məs/ tidak ditekan. Contoh: “dangerous” = DAN-ger-ous.'],
           'Kata berawalan a- yang lemah biasanya ditekan di suku kedua.'),
        mk('Which pair is distinguished by /v/ versus /f/?',
           ['vine – fine', 'foot – food', 'peak – pick', 'bad – bed'],
           ['Benar. vine /vaɪn/ memakai /v/ (bergetar), fine /faɪn/ memakai /f/ (tanpa getar). Contoh: “very – ferry”.',
            'foot – food berbeda pada vokal pendek /ʊ/ dan panjang /uː/, bukan /v/ dan /f/. Contoh: “full – fool”.',
            'peak – pick berbeda pada vokal panjang /iː/ dan pendek /ɪ/. Contoh: “beat – bit”.',
            'bad – bed berbeda pada vokal /æ/ dan /e/. Contoh: “man – men”.'],
           'Pasangan minimal: temukan satu bunyi pembeda dan namai bunyi itu.'),
        mk('Where is the main stress in “perishable” /ˈper.ɪ.ʃə.bəl/?',
           ['on the first syllable: PER-ish-a-ble', 'on the second syllable: per-ISH-a-ble', 'on the third syllable: per-ish-A-ble', 'on the last syllable: per-ish-a-BLE'],
           ['Benar. Akhiran -able tidak menggeser tekanan; tekanan kata dasar perish tetap: PER-ish-a-ble. Contoh lain: COMfortable.',
            'Suku kedua -ish- melemah menjadi /ɪ/. Contoh: “FINish”, bukan “finISH”.',
            'Suku ketiga -a- adalah /ə/ lemah. Contoh: “a-BOUT”: /ə/ tidak ditekan.',
            'Akhiran -ble tidak menerima tekanan. Contoh: “TERrible”.'],
           'Akhiran -able, -ment, -ness, -ful tidak menggeser tekanan kata dasar.'),
        mk('Which word ends with the /t/ sound, although it is spelled “-ed”?',
           ['processed', 'fortified', 'decided', 'dried'],
           ['Benar. processed /ˈprɑː.sest/: setelah bunyi tak bersuara /s/, akhiran -ed dibaca /t/. Contoh lain: washed /wɑːʃt/, stopped /stɑːpt/.',
            'fortified /ˈfɔːr.tə.faɪd/ berakhir /d/ karena didahului bunyi bersuara /aɪ/. Contoh: “tried /traɪd/”.',
            'decided /dɪˈsaɪ.dɪd/ berakhir /ɪd/ karena kata dasar berakhir /d/. Contoh: “wanted /ˈwɑːn.tɪd/”.',
            'dried /draɪd/ berakhir /d/ (didahului bunyi bersuara). Contoh: “played /pleɪd/”.'],
           'Aturan -ed: /t/ setelah bunyi tak bersuara (p, k, s, ʃ, tʃ, f), /ɪd/ setelah t atau d, dan /d/ di tempat lain.'),
    ]
    return {'id': 'lafal', 'label': '4 · Pelafalan', 'blocks': [
        {'t': 'html', 'html': intro + tables},
        {'t': 'pron', 'title': 'Listen and repeat: 16 kata dari delapan kelas', 'instr': 'Tiap audio: kata, jeda 2 detik, kata lagi, jeda 2 detik. Tirukan keras-keras saat jeda. Bacaan dan arti tiap kata selalu tampil di kartu.', 'items': pw, 'check': check},
        {'t': 'pron', 'title': 'Pasangan bunyi dan tekanan yang mirip', 'instr': 'Dengarkan perbedaan tiap pasangan, lalu tirukan.', 'items': pp},
        {'t': 'mcq', 'title': 'Pelafalan: pilihan ganda (7 soal baru)', 'instr': 'Soal tentang tekanan kata, bunyi /ʃ/, huruf bisu, pasangan bunyi, dan akhiran -ed. Pilih satu jawaban.', 'qs': qs}]}
