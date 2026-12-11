"""Bagian Vocab dan Pelafalan untuk review-8 (Inggris B2, Sabtu 12 Des 2026)."""
import re
from en1212_lib import *


# ---------------------------------------------------------------- Vocab
def vocab():
    qs = [
        mcq('The advert shows green fields, yet only the box is recycled. This is a typical example of ___.',
            ['greenwashing', 'upcycling', 'planned obsolescence', 'ethical sourcing'],
            ['Benar. Greenwashing = klaim ramah lingkungan yang dilebih-lebihkan atau menyesatkan (di sini: kesan “hijau”, padahal hanya kotaknya yang didaur ulang). Contoh: “The brand was accused of greenwashing.” = Merek itu dituduh melakukan greenwashing.',
             'Upcycling = mengolah barang bekas menjadi barang yang lebih bernilai; tidak ada kaitannya dengan iklan yang menyesatkan. Contoh: “She upcycles old jeans into bags.” = Dia mengolah jins bekas menjadi tas.',
             'Planned obsolescence = merancang produk agar cepat rusak atau usang supaya orang membeli lagi. Contoh: “A battery that cannot be replaced is planned obsolescence.” = Baterai yang tidak bisa diganti adalah planned obsolescence.',
             'Ethical sourcing = memasok bahan secara etis; iklan ini justru tidak jujur. Contoh: “The coffee is ethically sourced.” = Kopi itu dipasok secara etis.'],
            'Kata kunci: kesan ramah lingkungan yang tidak sesuai kenyataan = greenwashing.'),
        mcq('I would rather buy one ___ coat that lasts ten years than three cheap ones that fall apart.',
            ['durable', 'disposable', 'biodegradable', 'refurbished'],
            ['Benar. Durable = tahan lama, awet; cocok dengan “lasts ten years”. Contoh: “These boots are durable enough for the mountains.” = Sepatu bot ini cukup awet untuk dipakai di gunung.',
             'Disposable = sekali pakai; bertentangan dengan “lasts ten years”. Contoh: “Disposable cups are banned here.” = Gelas sekali pakai dilarang di sini.',
             'Biodegradable = dapat terurai alami; tidak menyatakan seberapa awet. Contoh: “The bag is biodegradable.” = Kantong itu dapat terurai alami.',
             'Refurbished = diperbarui lalu dijual kembali; mantel yang awet tidak harus bekas. Contoh: “She bought a refurbished laptop.” = Dia membeli laptop refurbished.'],
            'Bandingkan dengan klausa kedua (“cheap ones that fall apart”): lawan dari yang cepat rusak adalah durable.'),
        mcq('Politicians often ___ to climate targets without changing a single policy.',
            ['pay lip service', 'make do', 'buy into', 'cut down'],
            ['Benar. Pay lip service to = menyatakan dukungan tanpa benar-benar berbuat apa pun. Contoh: “The firm only pays lip service to equality.” = Perusahaan itu hanya berpura-pura mendukung kesetaraan.',
             'Make do (with) = mencukupkan diri dengan yang ada; tidak berkaitan dengan janji kosong. Contoh: “We made do with one car.” = Kami mencukupkan diri dengan satu mobil.',
             'Buy into = mempercayai suatu gagasan; setelah itu tidak memakai “to” bersama target seperti ini dan artinya berbeda. Contoh: “Few people buy into that claim.” = Sedikit orang yang percaya klaim itu.',
             'Cut down (on) = mengurangi; “cut down to climate targets” tidak bermakna. Contoh: “We cut down on plastic.” = Kami mengurangi plastik.'],
            'Pola: pay lip service to + hal yang “didukung” hanya di mulut.'),
        mcq('Many shoppers have stopped ___ the idea that a single green label makes a product harmless.',
            ['buying into', 'making do with', 'cutting down on', 'paying lip service to'],
            ['Benar. Buy into = mempercayai atau menerima suatu gagasan. Contoh: “I never bought into the fast-fashion myth.” = Saya tak pernah percaya mitos fast fashion.',
             'Making do with = berpuas diri dengan yang ada; tidak cocok dengan “the idea that …”. Contoh: “She made do with an old phone.” = Dia mencukupkan diri dengan ponsel lama.',
             'Cutting down on = mengurangi; yang dikurangi adalah benda atau kebiasaan, bukan gagasan. Contoh: “He is cutting down on sugar.” = Dia mengurangi gula.',
             'Paying lip service to = berpura-pura mendukung; pelakunya pihak yang berjanji, bukan pembeli yang menolak percaya. Contoh: “They pay lip service to quality.” = Mereka hanya berpura-pura peduli kualitas.'],
            'Buy into + the idea/claim/myth = percaya pada gagasan itu.'),
        mcq('The island has exceeded its ___, so the council wants to limit the number of visitors.',
            ['carrying capacity', 'itinerary', 'footfall', 'livelihood'],
            ['Benar. Carrying capacity = jumlah pengunjung maksimum yang dapat ditampung tanpa kerusakan. Contoh: “The reef has reached its carrying capacity.” = Terumbu itu telah mencapai daya tampungnya.',
             'Itinerary = rencana perjalanan; bukan batas pengunjung. Contoh: “Our itinerary includes three cities.” = Rencana perjalanan kami mencakup tiga kota.',
             'Footfall = jumlah orang yang datang atau lewat; ia menggambarkan arus, bukan batas yang “dilampaui”. Contoh: “Footfall has doubled since the museum opened.” = Arus pengunjung berlipat sejak museum dibuka.',
             'Livelihood = mata pencaharian; tidak cocok dengan “exceeded”. Contoh: “Fishing is their livelihood.” = Memancing adalah mata pencaharian mereka.'],
            '“Exceed its ___” menuntut batas maksimum: carrying capacity.'),
        mcq('Rising rents have ___ many long-term residents from the old town.',
            ['displaced', 'displayed', 'disposed', 'discouraged'],
            ['Benar. Displace = memindahkan paksa seseorang dari tempat asalnya. Contoh: “Floods displaced thousands of families.” = Banjir membuat ribuan keluarga mengungsi.',
             'Displayed = memamerkan atau menampilkan; bentuknya mirip tetapi artinya lain. Contoh: “The shop displayed the new coats.” = Toko itu memajang mantel baru.',
             'Disposed (of) = membuang atau menyingkirkan benda. Contoh: “The waste was disposed of safely.” = Limbah itu dibuang dengan aman.',
             'Discouraged = membuat enggan; tidak menyiratkan pindah paksa. Contoh: “High prices discouraged visitors.” = Harga tinggi membuat pengunjung enggan.'],
            'Waspadai kata yang mirip bentuk (displace / display / dispose / discourage). Maknanya dilihat dari konteks: warga terusir karena sewa naik.'),
        mcq('The new hotel will ___ the town’s already limited water supply.',
            ['put a strain on', 'steer clear of', 'make do with', 'get away from'],
            ['Benar. Put a strain on = membebani (sumber daya, layanan). Contoh: “More cars put a strain on the roads.” = Lebih banyak mobil membebani jalan.',
             'Steer clear of = menghindari; hotel bukan menghindari pasokan air. Contoh: “Steer clear of the main square at noon.” = Hindari alun-alun utama pada siang hari.',
             'Make do with = mencukupkan diri dengan; hotel tidak “berpuas diri” dengan air. Contoh: “We made do with little water.” = Kami mencukupkan diri dengan sedikit air.',
             'Get away from = menjauh dari; tidak cocok dengan hubungan hotel dan pasokan air. Contoh: “She wants to get away from the city.” = Dia ingin menjauh dari kota.'],
            'Kolokasi: put a strain on + resources / services / relationships.'),
        mcq('Locals advised us to ___ the main square at noon, when the tour groups arrive.',
            ['steer clear of', 'buy into', 'opt out of', 'keep pace with'],
            ['Benar. Steer clear of = menjauhi, menghindari sesuatu yang bermasalah. Contoh: “Steer clear of the tourist traps.” = Jauhi jebakan turis.',
             'Buy into = mempercayai gagasan; tidak cocok dengan tempat. Contoh: “Few people bought into the plan.” = Sedikit orang percaya pada rencana itu.',
             'Opt out of = memilih tidak ikut serta dalam program atau pengumpulan data; bukan menghindari tempat. Contoh: “You can opt out of tracking.” = Kamu dapat memilih keluar dari pelacakan.',
             'Keep pace with = bergerak secepat sesuatu yang lain; maknanya berbeda. Contoh: “Wages must keep pace with prices.” = Upah harus mengimbangi harga.'],
            'Steer clear of + tempat atau orang yang ingin dihindari. Biasanya dipakai dalam saran.'),
        mcq('Several loan decisions were unfair because of a built-in ___ against some postcodes.',
            ['bias', 'oversight', 'surveillance', 'automation'],
            ['Benar. Bias = kecenderungan berat sebelah yang tidak adil; kolokasi “a bias against”. Contoh: “The test showed a bias against older applicants.” = Pengujian menunjukkan bias terhadap pelamar yang lebih tua.',
             'Oversight = pengawasan; atau kekeliruan karena lupa. Keduanya tidak berarti “berat sebelah”. Contoh: “Human oversight is essential.” = Pengawasan manusia itu penting.',
             'Surveillance = pengawasan ketat dengan kamera atau data; tidak menyatakan ketidakadilan. Contoh: “The street is under surveillance.” = Jalan itu diawasi ketat.',
             'Automation = penggunaan mesin untuk menggantikan kerja manusia. Contoh: “Automation has changed the factory.” = Otomatisasi telah mengubah pabrik.'],
            'Kolokasi: bias against / towards / in favour of.'),
        mcq('Workers who ___ by learning data analysis are less likely to lose their jobs when automation arrives.',
            ['upskill', 'augment', 'opt out', 'displace'],
            ['Benar. Upskill = meningkatkan keterampilan sendiri atau orang lain (di sini intransitif: workers upskill). Contoh: “She upskilled by taking evening courses.” = Dia meningkatkan keterampilan dengan kursus malam.',
             'Augment = menambah atau memperkuat sesuatu; membutuhkan objek (augment the team), jadi tidak pas dengan “by learning”. Contoh: “The tool augments the doctor’s judgement.” = Alat itu memperkuat penilaian dokter.',
             'Opt out = memilih tidak ikut; berlawanan dengan konteks belajar. Contoh: “He opted out of the survey.” = Dia memilih tidak ikut survei.',
             'Displace = menyingkirkan dari tempat; ini justru yang dikhawatirkan terjadi pada pekerja. Contoh: “Machines displaced many clerks.” = Mesin menggeser banyak juru tulis.'],
            'Upskill = naik keterampilan; ingat lawan kata “reskill” (belajar keterampilan baru).'),
        mcq('Nobody can explain how the model reached its decision: it is a complete ___.',
            ['black box', 'game changer', 'tourist trap', 'double-edged sword'],
            ['Benar. Black box = sistem yang masukan dan keluarannya terlihat, tetapi cara kerjanya tak bisa dipahami. Contoh: “Deep-learning models are often a black box.” = Model deep learning sering kali sebuah kotak hitam.',
             'Game changer = sesuatu yang mengubah situasi secara mendasar; tidak menyatakan ketidakjelasan. Contoh: “The app was a game changer.” = Aplikasi itu pengubah permainan.',
             'Tourist trap = tempat wisata yang mahal dan mengecewakan; tidak ada hubungannya dengan model AI. Contoh: “The café is a tourist trap.” = Kafe itu jebakan turis.',
             'Double-edged sword = sesuatu yang menguntungkan sekaligus berbahaya; ini tidak menjelaskan bahwa keputusannya tak bisa dijelaskan. Contoh: “Social media is a double-edged sword.” = Media sosial bagai pedang bermata dua.'],
            'Kalau cara kerjanya tidak bisa dijelaskan, itu black box.'),
        mcq('Developers must be held ___ for the harm that their systems cause.',
            ['accountable', 'transparent', 'redundant', 'durable'],
            ['Benar. Hold someone accountable (for) = menuntut pertanggungjawaban. Contoh: “The manager was held accountable for the mistake.” = Manajer itu diminta bertanggung jawab atas kesalahan itu.',
             'Transparent = terbuka atau tembus pandang; “held transparent” bukan kolokasi. Contoh: “The process should be transparent.” = Prosesnya harus transparan.',
             'Redundant = diberhentikan karena tak lagi dibutuhkan (BrE); tidak cocok dengan “held ___ for harm”. Contoh: “She was made redundant.” = Dia diberhentikan karena posisinya ditiadakan.',
             'Durable = awet; tidak masuk akal untuk manusia. Contoh: “These shoes are durable.” = Sepatu ini awet.'],
            'Kolokasi: be held accountable for + hal yang dilakukan.'),
        mcq('Which phrase is closest in meaning to “livelihood”?',
            ['a way of earning a living', 'a place to live', 'a short break away from work', 'the cost of renting a flat'],
            ['Benar. Livelihood = mata pencaharian: cara seseorang mencari nafkah. Contoh: “Tourism is the livelihood of the whole village.” = Pariwisata adalah mata pencaharian seluruh desa.',
             'A place to live = tempat tinggal; padahal kata ini tidak berkaitan dengan rumah. Contoh: “She is looking for a place to live.” = Dia mencari tempat tinggal.',
             'A short break away from work = jeda singkat dari pekerjaan, mirip “get away from it all”. Contoh: “They took a short break in the mountains.” = Mereka rehat sebentar di pegunungan.',
             'The cost of renting a flat = biaya sewa; kata untuk itu adalah rent. Contoh: “The rent has doubled.” = Uang sewa menjadi dua kali lipat.'],
            'Livelihood bukan “live + life” biasa: maknanya pekerjaan atau sumber nafkah.'),
    ]

    def f(q, ans, show, e, hint, tip):
        return dict(q=q, ans=ans, show=show, e=e, hint=hint, tip=tip)
    fs = [
        f('The festival has banned ___ plastic cups; visitors must bring their own reusable ones.', ['disposable'], '<b>disposable</b>',
          'Disposable = sekali pakai, dibuat untuk dibuang. Contoh: “Disposable razors create a lot of waste.” = Pisau cukur sekali pakai menghasilkan banyak sampah.', 'adjektiva (sekali pakai)', 'Lawan: reusable atau durable.'),
        f('She bought a ___ laptop for half the price of a new one; it had been repaired and tested.', ['refurbished'], '<b>refurbished</b>',
          'Refurbished = diperbarui atau diperbaiki lalu dijual kembali. Contoh: “Refurbished phones are cheaper and greener.” = Ponsel refurbished lebih murah dan lebih ramah lingkungan.', 'adjektiva, diawali re-', 'Tekanan: reFURbished (suku kedua).'),
        f('The council plans to ___ a small charge on every overnight stay.', ['levy'], '<b>levy</b>',
          'Levy (kata kerja) = memungut pajak atau biaya; kata bendanya juga levy. Contoh: “The government will levy a tax on sugary drinks.” = Pemerintah akan memungut pajak atas minuman manis.', 'kata kerja, 4 huruf', 'Pola: levy a charge/tax on + sesuatu.'),
        f('This one village is only the tip of the ___: dozens of other towns face the same problem.', ['iceberg'], '<b>iceberg</b>',
          'The tip of the iceberg = hanya bagian kecil yang terlihat dari masalah yang jauh lebih besar. Contoh: “The complaints are just the tip of the iceberg.” = Keluhan itu hanya puncak gunung es.', 'idiom, benda', 'Ejaan: ice + berg.'),
        f('Staff can ___ out of the data-collection scheme simply by ticking a box.', ['opt'], '<b>opt</b>',
          'Opt out (of) = memilih keluar atau tidak ikut serta. Contoh: “You can opt out of the newsletter at any time.” = Kamu dapat berhenti dari buletin kapan saja.', 'satu kata', 'Lawan: opt in.'),
        f('Without proper human ___, an automated system can repeat the same mistake thousands of times.', ['oversight'], '<b>oversight</b>',
          'Oversight = pengawasan atau supervisi. Contoh: “The project needs stronger oversight.” = Proyek itu membutuhkan pengawasan yang lebih kuat.', 'kata benda, diawali over-', 'Waspada: oversight juga bisa berarti kekeliruan karena lupa.'),
        f('The report praised the company’s ___ about how its software makes decisions. (TRANSPARENT)', ['transparency'], '<b>transparency</b>',
          'Setelah “the company’s” dibutuhkan kata benda: transparent (adj) → transparency (noun). Contoh: “Greater transparency builds trust.” = Keterbukaan yang lebih besar membangun kepercayaan.', 'word formation, kata benda', 'Akhiran -ent → -ency: transparent → transparency.'),
    ]
    return {'id': 'vocab', 'label': '3 · Vocab', 'blocks': [
        {'t': 'mcq', 'title': 'Vocab: pilihan ganda (13 soal baru, kata B2 dari Vocab 13, 17, dan 21)', 'instr': 'Urutan opsi diacak. Pilih satu jawaban.', 'qs': qs},
        {'t': 'fill', 'title': 'Vocab: isian (7 soal)', 'instr': 'Ketik satu kata lalu tekan Periksa. Huruf besar tidak berpengaruh.', 'qs': fs}]}


# ---------------------------------------------------------------- Pelafalan
def lafal():
    srcs = [('V13', 'v13-en-', 'vocab-13', 'r8-v13-'), ('V17', 'vocab-17-', 'vocab-17', 'r8-v17-'), ('V21', 'vocab-21-', 'vocab-21', 'r8-v21-')]
    intro = ('<h3 lang="id">Bunyi dan tekanan yang perlu dijaga (pekan ini)</h3>'
             '<p class="instr" lang="id">Tiap baris punya audio contoh cara ngomongnya: dengarkan, lalu tirukan saat jeda. Tabel pertama dari Vocab 13 (Senin: konsumsi berkelanjutan), kedua dari Vocab 17 (Rabu: overtourism), ketiga dari Vocab 21 (Jumat: AI).</p>')
    tables = ''
    pw, pp = [], []
    picks_w = {'V13': ['w01', 'w05', 'w08', 'w09'], 'V17': ['w01', 'w04', 'w05', 'w08'], 'V21': ['w01', 'w06', 'w07', 'w11']}
    picks_p = {'V13': ['pair1', 'pair3'], 'V17': ['pair1', 'pair3'], 'V21': ['pair2', 'pair4']}
    titles = {'V13': 'Sustainable consumption and greenwashing (Vocab 13)', 'V17': 'Overtourism and responsible travel (Vocab 17)', 'V21': 'AI in everyday life (Vocab 21)'}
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
    check = ['Saya mengucap biodegradable dengan tekanan di suku ketiga (bi-o-de-GRADE-a-ble).',
             'Saya mengucap refurbished /ˌriːˈfɝː.bɪʃt/ dengan akhiran /ʃt/, tanpa suku kata tambahan.',
             'Saya membedakan gentrification /dʒ/ (bergetar) dan cheap /tʃ/ (tanpa getar).',
             'Saya mengucap overtourism dengan tekanan di -TOUR- dan tidak menekan akhiran -ism.',
             'Saya mengucap transparency dengan tekanan di -PAR- dan akhiran lemah -en-cy.',
             'Saya membedakan /v/ pada surveillance dan /w/ pada wail, serta /s/ pada bias dan /z/ pada prize.']

    def mk(q, opts, why, tip):
        return mcq(q, opts, why, tip)
    qs = [
        mk('Where is the main stress in “transparency” /trænˈsper.ən.si/?',
           ['on the second syllable: trans-PAR-en-cy', 'on the first syllable: TRANS-par-en-cy', 'on the third syllable: trans-par-EN-cy', 'on the last syllable: trans-par-en-CY'],
           ['Benar. Tekanan jatuh pada suku kedua, tepat sebelum akhiran lemah -en-cy: trans-PAR-en-cy. Contoh lain: aCCOUNTable, surVEILlance.',
            'Suku pertama trans- tidak ditekan; di kata ini awalan itu pendek dan lemah. Contoh: TRANS-fer (kata benda) punya pola berbeda.',
            'Suku ketiga -en- adalah suku lemah dengan schwa /ə/, tidak ditekan. Contoh: “ordinary” juga punya suku lemah di tengah.',
            'Akhiran -cy tidak pernah menjadi tekanan utama pada kata berakhiran -ency. Contoh: “agency”, “emergency” ditekan di suku sebelum -en-.'],
           'Akhiran -ency / -ancy / -ity menggeser tekanan ke suku sebelum akhiran.'),
        mk('Which pair of words differs mainly in /ʃ/ versus /tʃ/?',
           ['wash – watch', 'sink – think', 'vast – fast', 'bad – bed'],
           ['Benar. wash /wɑːʃ/ berbunyi desis /ʃ/; watch /wɑːtʃ/ diawali penutupan lidah lalu dilepas /tʃ/. Contoh: “She washed her car.” vs “She watched her car.”',
            'sink – think berbeda pada /s/ vs /θ/, bukan /ʃ/ vs /tʃ/. Contoh: “I sink” vs “I think”.',
            'vast – fast berbeda pada /v/ vs /f/ (bergetar atau tidak). Contoh: “a vast area” vs “a fast car”.',
            'bad – bed berbeda pada vokal /æ/ vs /e/. Contoh: “a bad idea” vs “a bed”.'],
           'Pasangan /ʃ/ – /tʃ/ yang sering diuji: ship – chip, wash – watch, share – chair.'),
        mk('How is the “-ed” ending pronounced in “refurbished” /ˌriːˈfɝː.bɪʃt/?',
           ['as /t/ (no extra syllable)', 'as /ɪd/ (an extra syllable)', 'as /d/', 'it is silent'],
           ['Benar. Setelah bunyi tak bergetar seperti /ʃ/, akhiran -ed dibaca /t/ dan tidak menambah suku kata: re-FUR-bisht (tiga suku kata). Contoh: “washed” /wɑːʃt/, “watched” /wɑːtʃt/.',
            '/ɪd/ hanya dipakai setelah /t/ atau /d/ (wanted, needed). Setelah /ʃ/ tidak ada suku tambahan. Contoh: “wanted” /ˈwɑːn.t̬ɪd/.',
            '/d/ dipakai setelah bunyi bergetar (played /pleɪd/, called /kɔːld/). Karena /ʃ/ tidak bergetar, akhirannya menjadi /t/, bukan /d/.',
            'Akhiran -ed tidak pernah “hilang”; ia tetap terdengar sebagai /t/ yang pendek. Contoh: “asked” /æskt/.'],
           'Aturan -ed: /t/ setelah bunyi tak bergetar, /d/ setelah bunyi bergetar, /ɪd/ setelah /t/ atau /d/.'),
        mk('In which compound noun is the main stress on the FIRST part?',
           ['TOURist trap', 'tourist TRAP', 'both parts equally', 'on the last syllable only'],
           ['Benar. Pada kata majemuk benda, tekanan utama biasanya di bagian pertama: TOURist trap, GREENwashing, FOOTfall. Contoh: “a BLACK box” (kotak hitam, sistem tertutup).',
            'Menekan bagian kedua membuatnya terdengar seperti frasa biasa (adjektiva + benda), bukan kata majemuk. Contoh: “a black BOX” = kotak yang berwarna hitam.',
            'Tekanan tidak dibagi rata; satu bagian harus lebih kuat. Contoh: “LANDfill”, bukan “land-FILL”.',
            'Tekanan di suku terakhir saja tidak dipakai pada kata majemuk ini. Contoh: “PEAK season”.'],
           'Kata majemuk benda: bagian pertama paling kuat. Frasa adjektiva + benda: bagian kedua yang kuat.'),
        mk('In the phrase “keep pace with”, which words are normally stressed?',
           ['“keep” and “pace”', '“with” only', '“keep” and “with”', '“pace” only'],
           ['Benar. Kata isi (keep, pace) ditekan; kata fungsi “with” lemah dan cepat /wɪð/. Contoh: “KEEP PACE with prices”.',
            'Kata fungsi seperti with justru dilemahkan; menekannya membuat irama janggal. Contoh: “I agree with you” (with lemah).',
            'Tekanan harus ada pada kata isi dulu; “with” tetap lemah. Contoh: “KEEP up with”, bukan “keep up WITH”.',
            'Dua kata isi sama penting dalam frasa ini; hanya menekan “pace” menghilangkan irama “keep pace”. Contoh: “MAKE DO with”.'],
           'Irama Inggris: kata isi kuat, kata fungsi lemah (with, of, a, to).'),
        mk('Which word ends in the /s/ sound, as in “bias” /ˈbaɪ.əs/?',
           ['bias', 'prize', 'rise', 'size'],
           ['Benar. bias berakhir /s/ (tajam, tanpa getar tenggorokan). Contoh: “price” /praɪs/ juga berakhir /s/.',
            'prize /praɪz/ berakhir /z/ (bergetar). Contoh: “first prize”.',
            'rise /raɪz/ berakhir /z/. Contoh: “prices rise”.',
            'size /saɪz/ berakhir /z/. Contoh: “the right size”.'],
           'Letakkan jari di tenggorokan: /z/ bergetar, /s/ tidak.'),
        mk('Which pair differs mainly in /v/ versus /f/?',
           ['vast – fast', 'wash – watch', 'bad – bed', 'then – den'],
           ['Benar. /v/ bergetar (gigi atas menyentuh bibir bawah dengan getar pita suara), /f/ posisinya sama tetapi tanpa getar. Contoh: “a vast area” vs “a fast car”.',
            'wash – watch berbeda pada /ʃ/ vs /tʃ/. Contoh: “wash” vs “watch”.',
            'bad – bed berbeda pada vokal /æ/ vs /e/. Contoh: “bad” vs “bed”.',
            'then – den berbeda pada /ð/ vs /d/. Contoh: “then” vs “den”.'],
           'Tempelkan gigi atas ke bibir bawah, lalu rasakan getaran: ada getar = /v/.'),
    ]
    return {'id': 'lafal', 'label': '4 · Pelafalan', 'blocks': [
        {'t': 'html', 'html': intro + tables},
        {'t': 'pron', 'title': 'Listen and repeat: 12 kata dari pekan ini', 'instr': 'Tiap audio: kata, jeda 2 detik, kata lagi, jeda 2 detik. Tirukan keras-keras saat jeda. Bacaan dan arti tiap kata selalu tampil di kartu.', 'items': pw, 'check': check},
        {'t': 'pron', 'title': 'Pasangan bunyi dan tekanan yang mirip', 'instr': 'Dengarkan perbedaan tiap pasangan, lalu tirukan.', 'items': pp},
        {'t': 'mcq', 'title': 'Pelafalan: pilihan ganda (7 soal baru)', 'instr': 'Soal tentang tekanan kata, akhiran -ed, dan bunyi sulit. Pilih satu jawaban.', 'qs': qs}]}
