"""Bagian Vocab dan Pelafalan untuk review-12 (Inggris B2, Sabtu 19 Des 2026)."""
import re
from en1219_lib import *


# ---------------------------------------------------------------- Vocab
def vocab():
    qs = [
        mcq('Her manager checks every email she writes and corrects tiny details. In other words, he ___ her.',
            ['micromanages', 'augments', 'detaches', 'budgets'],
            ['Benar. Micromanage = mengawasi dan mengatur detail kecil pekerjaan orang lain secara berlebihan. Contoh: “A good leader trusts the team instead of micromanaging it.” = Pemimpin yang baik mempercayai timnya, bukan mengawasi tiap detail.',
             'Augment = menambah atau memperkuat sesuatu; tidak berarti mengawasi. Contoh: “The app augments the teacher’s lessons.” = Aplikasi itu memperkuat pelajaran guru.',
             'Detach = melepaskan diri secara mental; subjek “he” tidak sedang melepaskan dirinya dari pekerjaan. Contoh: “She finds it hard to detach from work at night.” = Dia sulit melepaskan diri dari pekerjaan di malam hari.',
             'Budget (kata kerja) = menyusun anggaran; tidak ada kaitannya dengan mengoreksi email. Contoh: “We budget carefully each month.” = Kami menyusun anggaran dengan cermat tiap bulan.'],
            'Kunci: pengawasan detail kecil secara berlebihan = micromanage.'),
        mcq('After ten years in the same job, the professor took a six-month ___ to write a book.',
            ['sabbatical', 'commute', 'instalment', 'tenancy'],
            ['Benar. Sabbatical = cuti panjang untuk belajar, meneliti, atau memulihkan diri. Contoh: “He is on sabbatical in Japan this year.” = Ia sedang cuti panjang di Jepang tahun ini.',
             'Commute = perjalanan pulang-pergi ke tempat kerja; bukan masa cuti. Contoh: “Her commute takes ninety minutes.” = Perjalanan kantornya sembilan puluh menit.',
             'Instalment = satu kali pembayaran cicilan. Contoh: “The last instalment is due in May.” = Cicilan terakhir jatuh tempo pada Mei.',
             'Tenancy = masa atau perjanjian menyewa rumah. Contoh: “The tenancy ends in June.” = Masa sewa berakhir pada Juni.'],
            'Sabbatical dipakai untuk cuti panjang akademik atau profesional, biasanya setelah bertahun-tahun bekerja.'),
        mcq('He went into his ___ three days before payday, and the bank charged him interest.',
            ['overdraft', 'deposit', 'bargain', 'mortgage'],
            ['Benar. Overdraft = saldo minus yang diizinkan bank dan dikenai bunga. Contoh: “Students often rely on an overdraft.” = Mahasiswa sering bergantung pada saldo minus.',
             'Deposit = uang muka atau setoran; menyetor uang tidak membuat bank membebankan bunga kepadanya. Contoh: “We paid a deposit on the flat.” = Kami membayar uang muka flat itu.',
             'Bargain = barang dengan harga jauh di bawah wajar. Contoh: “At half price, it was a bargain.” = Dengan harga setengah, itu murah sekali.',
             'Mortgage = pinjaman jangka panjang untuk membeli rumah, bukan saldo minus rekening. Contoh: “They took out a twenty-year mortgage.” = Mereka mengambil KPR dua puluh tahun.'],
            'Kolokasi: go into / be in your overdraft.'),
        mcq('Growing up in a large family made him extremely ___: he never bought anything he did not need.',
            ['frugal', 'overwhelmed', 'vacant', 'derelict'],
            ['Benar. Frugal = hemat, berhati-hati dalam membelanjakan uang. Contoh: “She lives a frugal life.” = Dia menjalani hidup hemat.',
             'Overwhelmed = kewalahan; menggambarkan perasaan, bukan kebiasaan belanja. Contoh: “He felt overwhelmed by the paperwork.” = Dia merasa kewalahan oleh dokumen.',
             'Vacant = kosong; dipakai untuk tempat, bukan sifat orang. Contoh: “The flat has been vacant for months.” = Flat itu kosong berbulan-bulan.',
             'Derelict = terbengkalai dan rusak (bangunan atau lahan). Contoh: “A derelict factory stood by the river.” = Sebuah pabrik terbengkalai berdiri di tepi sungai.'],
            'Frugal menggambarkan orang yang hemat; bandingkan dengan splurge (berfoya-foya).'),
        mcq('You can pay for the laptop in twelve monthly ___ with no extra charge.',
            ['instalments', 'amenities', 'boundaries', 'infrastructures'],
            ['Benar. Instalment = satu kali pembayaran dari beberapa cicilan; jamak instalments. Contoh: “We paid the fee in three instalments.” = Kami membayar biaya itu dalam tiga cicilan.',
             'Amenities = fasilitas pendukung suatu tempat, bukan pembayaran. Contoh: “The hotel has excellent amenities.” = Hotel itu punya fasilitas yang sangat baik.',
             'Boundaries = batas yang kita tetapkan; tidak berkaitan dengan pembayaran. Contoh: “Set clear boundaries at work.” = Tetapkan batas yang jelas di kantor.',
             'Infrastructures tidak lazim sebagai kata jamak; infrastructure biasanya tak terhitung, dan artinya prasarana, bukan cicilan. Contoh: “Better infrastructure is needed.” = Dibutuhkan prasarana yang lebih baik.'],
            '“In monthly instalments” adalah kolokasi tetap untuk membayar dengan cicilan.'),
        mcq('After months of careful saving, she decided to ___ on a weekend in Paris.',
            ['splurge', 'budget', 'afford', 'lease'],
            ['Benar. Splurge (on) = menghamburkan uang untuk sesuatu yang mewah atau menyenangkan. Contoh: “I splurged on a pair of boots.” = Aku berfoya-foya membeli sepasang sepatu bot.',
             'Budget (on) tidak dipakai dengan “on a weekend” untuk arti ini; budget = menyusun anggaran. Contoh: “We budget for holidays each year.” = Kami menganggarkan liburan tiap tahun.',
             'Afford diikuti to + kata kerja atau objek tanpa “on”. Contoh: “She cannot afford a holiday.” = Dia tak mampu berlibur.',
             'Lease = menyewa berkontrak, bukan berbelanja mewah. Contoh: “They lease a van for the business.” = Mereka menyewa van secara kontrak untuk usahanya.'],
            'Splurge on + sesuatu: pengeluaran besar yang disengaja untuk kesenangan, setelah berhemat.'),
        mcq('On one low salary, many families struggle to ___ every month.',
            ['make ends meet', 'break even', 'price out', 'burn out'],
            ['Benar. Make ends meet = mencukupi kebutuhan dengan penghasilan yang pas-pasan. Contoh: “He works two jobs to make ends meet.” = Ia bekerja dua pekerjaan untuk mencukupi kebutuhan.',
             'Break even = mencapai titik impas pada usaha atau proyek, bukan keuangan rumah tangga sehari-hari. Contoh: “The café broke even in its first year.” = Kafe itu impas pada tahun pertama.',
             'Price out = membuat orang tak mampu membeli karena harga naik, dan butuh objek. Contoh: “Rising rents price out young families.” = Sewa yang naik membuat keluarga muda tak mampu.',
             'Burn out = kelelahan akibat bekerja terlalu keras; bukan soal uang. Contoh: “She burned out after the project.” = Dia kehabisan tenaga setelah proyek itu.'],
            'Make ends meet adalah idiom keuangan; cari petunjuk “low salary” dan “struggle to”.'),
        mcq('Rents in the city centre have ___ over the last five years, and many tenants can no longer pay them.',
            ['skyrocketed', 'evicted', 'sprawled', 'detached'],
            ['Benar. Skyrocket = melonjak tajam (harga, jumlah). Contoh: “House prices skyrocketed after the new station opened.” = Harga rumah melonjak setelah stasiun baru dibuka.',
             'Evict = mengusir penyewa dari tempat tinggalnya, dan butuh objek orang. Contoh: “The landlord evicted the tenants.” = Pemilik rumah mengusir para penyewa.',
             'Sprawl = meluas tak terkendali (kota). Contoh: “The suburbs sprawl for miles.” = Pinggiran kota meluas berkilo-kilometer.',
             'Detach = melepaskan; tidak bisa dipakai untuk harga. Contoh: “The sticker detached from the box.” = Stiker itu lepas dari kotak.'],
            'Skyrocket cocok untuk kenaikan angka yang sangat cepat; subjeknya harga, sewa, atau jumlah.'),
        mcq('Families facing ___ from their flats can ask the law centre for free advice.',
            ['eviction', 'regeneration', 'productivity', 'inflation'],
            ['Benar. Eviction = pengusiran penyewa dari tempat tinggalnya. Contoh: “She received an eviction notice.” = Ia menerima surat pengusiran.',
             'Regeneration = peremajaan suatu kawasan kota; bukan ancaman bagi tiap keluarga. Contoh: “The regeneration of the docks took ten years.” = Peremajaan kawasan dermaga memakan waktu sepuluh tahun.',
             'Productivity = hasil kerja dalam waktu tertentu. Contoh: “Productivity rose by five per cent.” = Produktivitas naik lima persen.',
             'Inflation = kenaikan harga secara umum; tidak diikuti “from their flats”. Contoh: “Inflation is now at four per cent.” = Inflasi kini empat persen.'],
            'Kolokasi: face eviction / an eviction notice / be at risk of eviction.'),
        mcq('The council wants to turn a ___ warehouse by the river into a library and café.',
            ['derelict', 'resilient', 'disposable', 'overcrowded'],
            ['Benar. Derelict = terbengkalai dan rusak, tidak dipakai. Contoh: “The derelict cinema was finally demolished.” = Bioskop terbengkalai itu akhirnya dirobohkan.',
             'Resilient = tangguh (orang atau sistem). Contoh: “Children are often more resilient than adults.” = Anak sering lebih tangguh daripada orang dewasa.',
             'Disposable = sekali pakai; gudang tidak lazim disebut demikian. Contoh: “disposable gloves” = sarung tangan sekali pakai.',
             'Overcrowded = terlalu padat; gudang yang akan diubah fungsinya digambarkan tak terpakai, bukan sesak. Contoh: “The overcrowded bus was late.” = Bus yang sesak itu terlambat.'],
            'Derelict digambarkan untuk bangunan atau lahan yang ditinggalkan dan rusak; sering muncul dalam topik regeneration.'),
        mcq('Rapidly rising prices have ___ many young people ___ the city, so they now live with their parents.',
            ['priced / out of', 'spent / on', 'put / aside', 'made / up for'],
            ['Benar. Price someone out (of) = membuat seseorang tak mampu membeli atau menyewa karena harga naik. Contoh: “Luxury flats are pricing locals out of the area.” = Flat mewah membuat warga setempat tak mampu tinggal di kawasan itu.',
             'Spend on + benda; “spent many young people on the city” tidak bermakna. Contoh: “She spent a lot on shoes.” = Dia menghabiskan banyak uang untuk sepatu.',
             'Put aside = menyisihkan (uang); objeknya uang, bukan orang. Contoh: “He puts aside ten pounds a week.” = Dia menyisihkan sepuluh pound seminggu.',
             'Make up for = menebus; tidak cocok dengan “young people … the city”. Contoh: “She made up for the lost time.” = Dia menebus waktu yang hilang.'],
            'Pola: price + orang + out of + tempat.'),
        mcq('Without better ___ such as roads, drains and public transport, new housing estates will cause chaos.',
            ['infrastructure', 'tuition', 'expenditure', 'workload'],
            ['Benar. Infrastructure = prasarana dasar (jalan, saluran, listrik, transportasi). Contoh: “The country needs investment in infrastructure.” = Negara itu butuh investasi pada prasarana.',
             'Tuition = biaya kuliah atau pengajaran. Contoh: “Tuition fees have risen again.” = Biaya kuliah naik lagi.',
             'Expenditure = jumlah uang yang dikeluarkan; “such as roads” menunjuk benda fisik, bukan angka pengeluaran. Contoh: “Government expenditure has risen.” = Pengeluaran pemerintah naik.',
             'Workload = jumlah pekerjaan seseorang. Contoh: “Her workload doubled last year.” = Beban kerjanya berlipat dua tahun lalu.'],
            '“such as roads, drains and public transport” adalah contoh dari satu kata payung: infrastructure.'),
        mcq('Which sentence uses “work-life balance” correctly?',
            ['Many graduates now rank work-life balance above salary when choosing a job.',
             'The work-life balance of the bank is two million pounds.',
             'He work-life balances his bags before every flight.',
             'My work-life balance closes at five o’clock every day.'],
            ['Benar. Work-life balance = keseimbangan antara waktu kerja dan kehidupan pribadi; dipakai sebagai kata benda yang bisa dibandingkan dengan gaji. Contoh: “Remote work can improve your work-life balance.” = Kerja jarak jauh dapat memperbaiki keseimbangan kerja dan hidupmu.',
             'Bukan neraca keuangan; yang dimaksud itu bank balance (saldo). Contoh: “The bank balance fell to ten pounds.” = Saldo bank turun menjadi sepuluh pound.',
             'Ini bukan kata kerja. Contoh: “He balances the budget every month.” = Dia menyeimbangkan anggaran tiap bulan.',
             'Work-life balance bukan tempat atau tempat yang bisa “tutup”. Contoh: “The office closes at five.” = Kantor itu tutup pukul lima.'],
            'Work-life balance adalah frasa kata benda untuk keseimbangan, sering dipakai dengan achieve, improve, or prioritise.'),
    ]

    def f(q, ans, show, e, hint, tip):
        return dict(q=q, ans=ans, show=show, e=e, hint=hint, tip=tip)
    fs = [
        f('Working from home saves me a two-hour ___ every day.', ['commute'], '<b>commute</b>',
          'Commute (kata benda) = perjalanan pulang-pergi antara rumah dan tempat kerja. Contoh: “His daily commute is exhausting.” = Perjalanan harian ke kantornya melelahkan.', 'kata benda, diawali com-', 'Tekanan: comMUTE (suku kedua).'),
        f('They took out a twenty-five-year ___ to buy their first flat.', ['mortgage'], '<b>mortgage</b>',
          'Mortgage = pinjaman jangka panjang untuk membeli rumah (KPR). Ejaan: huruf t tidak dibaca (/ˈmɔːrɡɪdʒ/). Contoh: “Interest rates on mortgages have risen.” = Bunga KPR naik.', 'kata benda, 8 huruf', 'Ingat: huruf t diam.'),
        f('Government ___ on health has risen faster than on defence this year.', ['expenditure'], '<b>expenditure</b>',
          'Expenditure = jumlah uang yang dikeluarkan; lebih formal daripada spending. Contoh: “Household expenditure rose by three per cent.” = Pengeluaran rumah tangga naik tiga persen.', 'kata benda formal', 'Pasangan: income (pendapatan) ≠ expenditure.'),
        f('Hundreds of flats in the area have been left ___ for years because the owner cannot be traced.', ['vacant'], '<b>vacant</b>',
          'Vacant = kosong, tidak dihuni. Contoh: “There are two vacant seats at the front.” = Ada dua kursi kosong di depan.', 'adjektiva, 6 huruf', 'Beda dari vacation (liburan).'),
        f('The ___ of the old docks has attracted new shops and cafés. (REGENERATE)', ['regeneration'], '<b>regeneration</b>',
          'Setelah “The” dan sebelum “of” dibutuhkan kata benda: regenerate (v) → regeneration. Contoh: “Urban regeneration can create jobs.” = Peremajaan perkotaan dapat menciptakan lapangan kerja.', 'word formation, kata benda', 'Akhiran -ate → -ation.'),
        f('Staff who feel supported tend to be more ___ when the workload gets heavy. (RESILIENCE)', ['resilient'], '<b>resilient</b>',
          'Setelah “be more” dibutuhkan adjektiva: resilience (n) → resilient (adj). Contoh: “A resilient team recovers quickly.” = Tim yang tangguh cepat pulih.', 'word formation, adjektiva', 'Akhiran -ence → -ent.'),
        f('Many young people cannot ___ to rent a flat in the city centre.', ['afford'], '<b>afford</b>',
          'Afford to + kata kerja = mampu secara finansial untuk melakukan sesuatu. Contoh: “We cannot afford to move.” = Kami tak mampu pindah.', 'kata kerja, 6 huruf', 'Biasanya dipakai dengan can / cannot.'),
    ]
    return {'id': 'vocab', 'label': '3 · Vocab', 'blocks': [
        {'t': 'mcq', 'title': 'Vocab: pilihan ganda (13 soal baru, kata B2 dari Vocab 23, 27, dan 31)', 'instr': 'Urutan opsi diacak. Pilih satu jawaban.', 'qs': qs},
        {'t': 'fill', 'title': 'Vocab: isian (7 soal)', 'instr': 'Ketik satu kata lalu tekan Periksa. Huruf besar tidak berpengaruh.', 'qs': fs}]}


# ---------------------------------------------------------------- Pelafalan
def lafal():
    srcs = [('V23', 'vocab-23-', 'vocab-23', 'r12-v23-'), ('V27', 'vocab-27-', 'vocab-27', 'r12-v27-'), ('V31', 'vocab-31-', 'vocab-31', 'r12-v31-')]
    intro = ('<h3 lang="id">Bunyi dan tekanan yang perlu dijaga (pekan ini)</h3>'
             '<p class="instr" lang="id">Tiap baris punya audio contoh cara ngomongnya: dengarkan, lalu tirukan saat jeda. Tabel pertama dari Vocab 23 (Senin: kerja jarak jauh dan burnout), kedua dari Vocab 27 (Rabu: uang dan biaya hidup), ketiga dari Vocab 31 (Jumat: perumahan dan kehidupan kota).</p>')
    tables = ''
    pw, pp = [], []
    picks_w = {'V23': ['w01', 'w06', 'w08', 'w09'], 'V27': ['w03', 'w06', 'w09', 'w13'], 'V31': ['w03', 'w08', 'w11', 'w14']}
    picks_p = {'V23': ['pair1', 'pair3'], 'V27': ['pair1', 'pair3'], 'V31': ['pair1', 'pair4']}
    titles = {'V23': 'Remote work, burnout, and work-life balance (Vocab 23)', 'V27': 'Money, saving, and the cost of living (Vocab 27)', 'V31': 'Housing and urban living (Vocab 31)'}
    for key, pre, vdir, new in srcs:
        t = blocks(key, 'lafal', 'html')[0]['html']
        m = re.search(r'<div class="tw">.*?</div>', t, re.S).group(0)
        for n in range(1, 9):
            old = 'audio/%sfitur%d.mp3' % (pre, n)
            assert old in m, (key, old)
            copy_audio('%s/%s/2026-12/%s' % (ROOT, vdir, old), '%sfitur%d.mp3' % (new, n))
            m = m.replace(old, 'audio/%sfitur%d.mp3' % (new, n))
        tables += '<h4 lang="id"%s>%s</h4>' % (' style="margin-top:14px"' if tables else '', titles[key]) + m
        items = {it['a']: it for b in blocks(key, 'lafal', 'pron') for it in b['items']}
        for nm in picks_w[key] + picks_p[key]:
            a = 'audio/%s%s.mp3' % (pre, nm)
            it = dict(items[a])
            assert it.get('rd'), a
            copy_audio('%s/%s/2026-12/%s' % (ROOT, vdir, a), '%s%s.mp3' % (new, nm))
            it['a'] = 'audio/%s%s.mp3' % (new, nm)
            (pw if nm.startswith('w') else pp).append(it)
    check = ['Saya mengucap productivity dengan tekanan di -TIV- (pro-duc-TIV-i-ty) dan suku lain lemah.',
             'Saya mengucap mortgage /ˈmɔːrɡɪdʒ/ tanpa bunyi t, dan budget dengan /dʒ/ bergetar di akhir.',
             'Saya mengucap -ed pada detached /t/, overwhelmed /d/, dan evicted /ɪd/ dengan benar.',
             'Saya membedakan thirteen (-TEEN, tekanan di akhir) dan thirty (THIR-, tekanan di awal).',
             'Saya mengucap sprawl dan splurge tanpa menyisipkan vokal di antara konsonan awal.',
             'Saya mengucap regeneration dengan tekanan di -RA- dan mengucap suburb → suburban dengan tekanan berpindah.']

    def mk(q, opts, why, tip):
        return mcq(q, opts, why, tip)
    qs = [
        mk('Where is the main stress in “productivity” /ˌproʊ.dʌkˈtɪv.ə.t̬i/?',
           ['on the third syllable: pro-duc-TIV-i-ty', 'on the first syllable: PRO-duc-tiv-i-ty', 'on the second syllable: pro-DUC-tiv-i-ty', 'on the last syllable: pro-duc-tiv-i-TY'],
           ['Benar. Kata berakhiran -ity ditekan pada suku tepat sebelum akhiran: pro-duc-TIV-i-ty. Contoh lain: aBIL-ity → aBILity, reSPONsiBILity.',
            'Suku pertama hanya mendapat tekanan sekunder; tekanan utama ada di -TIV-. Contoh: “PRODuct” (kata lain) berbeda polanya.',
            'Suku kedua -duc- tidak ditekan; ia melemah menjadi /dʌk/ pendek. Contoh: “proDUCtion” ditekan di -DUC- karena akhirannya -tion.',
            'Akhiran -ty tidak pernah ditekan pada kata berakhiran -ity. Contoh: “activity” → acTIVity.'],
           'Akhiran -ity / -ical / -tion menggeser tekanan ke suku sebelum akhiran.'),
        mk('Which word ends with the /ɪd/ sound, as in “wanted”?',
           ['evicted', 'priced', 'overwhelmed', 'detached'],
           ['Benar. evicted /ɪˈvɪk.tɪd/: setelah /t/, akhiran -ed dibaca /ɪd/ dan menambah satu suku kata. Contoh lain: needed, rented.',
            'priced /praɪst/: setelah bunyi tak bergetar /s/, -ed dibaca /t/ tanpa suku tambahan. Contoh: “leased /liːst/”.',
            'overwhelmed /ˌoʊ.vɚˈwelmd/: setelah bunyi bergetar /m/, -ed dibaca /d/. Contoh: “called /kɔːld/”.',
            'detached /dɪˈtætʃt/: setelah /tʃ/ yang tak bergetar, -ed dibaca /t/. Contoh: “watched /wɑːtʃt/”.'],
           'Aturan -ed: /ɪd/ hanya setelah /t/ atau /d/; /t/ setelah bunyi tak bergetar; /d/ setelah bunyi bergetar.'),
        mk('Which letter is silent in “mortgage” /ˈmɔːr.ɡɪdʒ/?',
           ['the t', 'the g', 'the r', 'the a'],
           ['Benar. Huruf t tidak dibunyikan: /ˈmɔːrɡɪdʒ/, dua suku kata. Contoh lain dengan huruf diam: debt /det/ (b diam), castle /ˈkæs.əl/ (t diam).',
            'Huruf g dibunyikan dua kali dalam cara berbeda: /ɡ/ di tengah dan /dʒ/ di akhir (-age). Contoh: “garage /ɡəˈrɑːʒ/”.',
            'Huruf r dibunyikan dalam aksen Amerika (/ɔːr/). Contoh: “port /pɔːrt/”.',
            'Huruf a pada akhiran -age tetap terdengar, tetapi lemah, sebagai bagian dari /ɪdʒ/; ia bukan huruf yang diam. Contoh: “village /ˈvɪl.ɪdʒ/”.'],
           'Hafalkan bentuk lisan: mortgage = “MOR-gij”, bukan “mor-t-gage”.'),
        mk('Which pair is correct for the stress and vowel of “thirteen” and “thirty”?',
           ['thirTEEN /ˌθɝːˈtiːn/ and THIRty /ˈθɝːt̬i/', 'THIRteen /ˈθɝːtiːn/ and thirTY /θɝːˈti/', 'thirTEEN /ˌθɝːˈtiːn/ and thirTY /θɝːˈti/', 'THIRteen /ˈθɝːtiːn/ and THIRty /ˈθɝːt̬i/'],
           ['Benar. -teen ditekan di akhir dengan vokal panjang /iː/; -ty ditekan di awal dengan vokal pendek lemah. Penting untuk harga dan bunga: thirTEEN percent vs THIRty percent.',
            'Pola terbalik: -teen tidak ditekan di awal, dan -ty tidak ditekan di akhir. Contoh: “fifTEEN vs FIFty”.',
            'Bagian kedua salah: -ty tidak ditekan. Contoh: “FORty”, bukan “forTY”.',
            'Bagian pertama salah: pada angka -teen tekanan jatuh di -teen. Contoh: “sixTEEN”.'],
           'Angka -teen: tekan di akhir. Angka puluhan -ty: tekan di awal.'),
        mk('Which statement about “burnout” (noun) and “burn out” (verb) is correct?',
           ['The noun is stressed on BURN-, and the verb phrase on OUT.', 'Both are stressed on OUT.', 'Both are stressed on BURN.', 'The noun is stressed on OUT, and the verb phrase on BURN.'],
           ['Benar. Kata benda majemuk ditekan di bagian pertama (BURNout), sedangkan phrasal verb ditekan pada partikel (burn OUT). Contoh: “a BREAKdown” (kata benda) vs “to break DOWN” (kata kerja).',
            'Kata benda majemuk tidak ditekan di partikel. Contoh: “a LAYoff”, bukan “a lay-OFF”.',
            'Phrasal verb tidak ditekan di kata kerjanya saja; partikel membawa tekanan. Contoh: “switch OFF”.',
            'Pola terbalik. Contoh: “TAKEaway” (kata benda), “take AWAY” (kata kerja).'],
           'Kata benda majemuk: tekanan di bagian pertama. Phrasal verb: tekanan di partikel.'),
        mk('Which pair differs mainly in /dʒ/ versus /tʃ/?',
           ['badge – batch', 'cheap – chip', 'rise – rice', 'lease – less'],
           ['Benar. badge /bædʒ/ berakhir /dʒ/ (bergetar), batch /bætʃ/ berakhir /tʃ/ (tanpa getar). Contoh: “budget” memakai /dʒ/, “church” memakai /tʃ/.',
            'cheap – chip berbeda pada vokal /iː/ vs /ɪ/; konsonan awalnya sama /tʃ/. Contoh: “She is cheap” vs “a chip”.',
            'rise – rice berbeda pada /z/ vs /s/ di akhir (bergetar atau tidak). Contoh: “prices rise” vs “rice prices”.',
            'lease – less berbeda pada vokal /iː/ vs /e/. Contoh: “a lease” vs “less money”.'],
           'Pegang tenggorokan: /dʒ/ dan /z/ bergetar; /tʃ/ dan /s/ tidak.'),
        mk('How does the stress change from “SUBurb” to “suburban” /səˈbɝː.bən/?',
           ['It moves to the second syllable: sub-UR-ban.', 'It stays on the first syllable: SUB-ur-ban.', 'It moves to the last syllable: sub-ur-BAN.', 'There is no stress in the longer word.'],
           ['Benar. Setelah akhiran -an ditambahkan, tekanan pindah ke suku kedua: sub-UR-ban, dan suku pertama melemah menjadi /sə/. Contoh: REgenerate → regeneRAtion.',
            'Tekanan tidak tinggal di suku pertama pada bentuk turunan ini. Contoh: “PHOtograph → phoTOGraphy”.',
            'Tekanan tidak jatuh pada akhiran -ban yang lemah (/bən/). Contoh: “urban /ˈɝː.bən/” ditekan di awal, bukan di -ban.',
            'Setiap kata berbilang suku punya satu tekanan utama. Contoh: “eduCAtion”.'],
           'Akhiran dapat menggeser tekanan: SUBurb → subURban, REgenerate → regeneRAtion.'),
    ]
    return {'id': 'lafal', 'label': '4 · Pelafalan', 'blocks': [
        {'t': 'html', 'html': intro + tables},
        {'t': 'pron', 'title': 'Listen and repeat: 12 kata dari pekan ini', 'instr': 'Tiap audio: kata, jeda 2 detik, kata lagi, jeda 2 detik. Tirukan keras-keras saat jeda. Bacaan dan arti tiap kata selalu tampil di kartu.', 'items': pw, 'check': check},
        {'t': 'pron', 'title': 'Pasangan bunyi dan tekanan yang mirip', 'instr': 'Dengarkan perbedaan tiap pasangan, lalu tirukan.', 'items': pp},
        {'t': 'mcq', 'title': 'Pelafalan: pilihan ganda (7 soal baru)', 'instr': 'Soal tentang tekanan kata, akhiran -ed, huruf diam, dan bunyi sulit. Pilih satu jawaban.', 'qs': qs}]}
