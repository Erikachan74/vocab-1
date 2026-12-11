"""Bagian Grammar dan Writing (essay, email, 5 kalimat vocab) untuk review-8."""
import html
from en1212_lib import *


# ---------------------------------------------------------------- Grammar
def grammar():
    qs = [
        mcq('Not only ___ the label misleading, but it also broke the advertising rules.',
            ['was', 'did', 'has', 'were'],
            ['Benar. Setelah Not only di awal kalimat, subjek dan kata kerja dibalik. Karena kata kerjanya be (past), be dipindah ke depan subjek: Not only was the label misleading. Contoh: “Not only is the coat expensive, but it is also poorly made.” = Mantel itu tidak hanya mahal, tetapi juga dibuat asal-asalan.',
             'Did hanya dipakai bila kata kerja utamanya kata kerja biasa (Not only did the firm mislead customers). Di sini kata kerjanya be, sehingga did + misleading salah. Contoh: “Not only did the firm lie, but it also hid the data.” = Perusahaan itu tidak hanya berbohong, tetapi juga menyembunyikan data.',
             'Has + misleading tidak membentuk kalimat yang benar (has + V3 diperlukan: has been). Contoh: “Not only has the label misled buyers, but …”',
             'Were tidak cocok dengan subjek tunggal “the label”. Contoh: “Not only were the labels misleading, …” (subjek jamak).'],
            'Not only + be/auxiliary + subjek, but (also) + urutan biasa. Kata kerja be pindah ke depan subjek.'),
        mcq('Hardly ___ the app when it asked for access to my contacts.',
            ['had I installed', 'I had installed', 'did I install', 'have I installed'],
            ['Benar. Hardly … when diikuti inversi dan past perfect untuk dua kejadian yang berurutan sangat cepat: Hardly had I installed the app when it asked … Contoh: “Hardly had we arrived when the sale ended.” = Baru saja kami tiba, penjualan berakhir.',
             'Tanpa inversi (I had installed) salah setelah Hardly di awal kalimat. Contoh: salah “Hardly I had left …”; benar “Hardly had I left …”.',
             '“did I install” memakai past simple; pola hardly … when butuh past perfect pada kejadian pertama. Contoh: “Hardly had she sat down when the phone rang.” = Baru saja dia duduk, telepon berdering.',
             'Present perfect (have I installed) tidak cocok dengan klausa kedua yang bertense lampau (asked). Contoh: “Never have I seen such a mess.” (present perfect memang benar dipakai bila seluruh kalimat bersifat sekarang).'],
            'Hardly/scarcely + had + subjek + V3 … when + past simple. No sooner had … than … dipakai sama.'),
        mcq('Only after the review was published ___ about the problem.',
            ['did the board learn', 'the board learned', 'had the board learned', 'learned the board'],
            ['Benar. Only after + klausa di awal kalimat membalik klausa utama; past simple tanpa auxiliary memakai did + subjek + V1: did the board learn. Contoh: “Only after he complained did the bank review the case.” = Baru setelah ia mengeluh, bank meninjau kasusnya.',
             'Urutan biasa (the board learned) salah setelah Only after di awal kalimat. Contoh: “The board learned about the problem only after the review.” (urutan biasa dengan only di tengah).',
             'Past perfect (had the board learned) tidak sesuai: kejadiannya urut dan sederhana, tidak ada kejadian yang lebih dulu. Contoh: “Only after the review had been published did the board …” (memerlukan konteks lebih awal).',
             '“learned the board” menukar kata kerja dan subjek tanpa kata bantu; di Inggris modern pembalikan seperti ini hanya memakai auxiliary. Contoh: “Only then did she smile.” = Baru saat itu ia tersenyum.'],
            'Only + after/when/if/then di awal kalimat → inversi di klausa utama (kata bantu + subjek + V1).'),
        mcq('___ the prices that put me off, not the quality of the clothes.',
            ['It was', 'What was', 'That was', 'There was'],
            ['Benar. It-cleft: It was + bagian yang ditekankan + that … : It was the prices that put me off. Contoh: “It was the label that misled me.” = Label itulah yang menyesatkan saya.',
             'What was + … membentuk wh-cleft tetapi susunannya berbeda (What put me off was the prices). Contoh: “What put me off was the price.” = Yang membuat saya enggan adalah harganya.',
             '“That was” menunjuk pada sesuatu yang sudah disebut dan tidak membentuk cleft di sini. Contoh: “That was a good idea.” = Itu ide yang bagus.',
             '“There was … that” bukan pola cleft; there was memperkenalkan sesuatu yang ada. Contoh: “There was a problem with the website.” = Ada masalah pada situs itu.'],
            'It is/was + yang ditekankan + that/who + sisa kalimat. Cocokkan dengan “that put me off” di akhir.'),
        mcq('It was only when residents complained ___ the council acted.',
            ['that', 'when', 'which', 'what'],
            ['Benar. It was only when … that … adalah pola it-cleft dengan keterangan waktu: “that” menghubungkan bagian yang ditekankan dengan sisa kalimat. Contoh: “It wasn’t until last year that the law changed.” = Baru tahun lalu hukumnya berubah.',
             '“when” sudah dipakai di klausa yang ditekankan; mengulanginya tidak benar sebelum bagian utama. Contoh: salah “It was only when … when the council acted”.',
             '“which” menunjuk benda dan tidak cocok untuk keterangan waktu. Contoh: “It was the report which started the debate.” (benda).',
             '“what” tidak dipakai setelah bagian yang ditekankan dalam it-cleft. Contoh: salah “It was the label what misled me”; benar “that”.'],
            'It-cleft selalu diikuti that (atau who untuk orang), juga setelah keterangan waktu.'),
        mcq('___ by the crowds, the tourists left the old square early.',
            ['Overwhelmed', 'Overwhelming', 'Having overwhelmed', 'To overwhelm'],
            ['Benar. Participle klausa dengan makna pasif memakai V3: Overwhelmed by the crowds = Karena kewalahan oleh keramaian. Subjeknya (the tourists) yang kewalahan. Contoh: “Frightened by the noise, the dog ran away.” = Ketakutan oleh suara itu, anjing itu lari.',
             'Overwhelming (V-ing) bermakna aktif: turis yang “membuat kewalahan”, padahal mereka yang kewalahan. Contoh: “Overwhelming the staff, the crowd entered.” (kerumunan yang membuat kewalahan).',
             'Having overwhelmed bermakna aktif dan lampau: turis yang telah membuat kewalahan; tidak cocok dengan “by the crowds”. Contoh: “Having overwhelmed the staff, the crowd left.”',
             'To overwhelm menyatakan tujuan, bukan sebab. Contoh: “To avoid the crowds, we left early.” = Untuk menghindari keramaian, kami pulang awal.'],
            'Participle klausa: V-ing = aktif; V3 = pasif; Having + V3 = sudah selesai lebih dulu. Subjek klausa partisip harus sama dengan subjek klausa utama.'),
        mcq('Which sentence is grammatically correct?',
            ['Walking along the harbour, we noticed a small street market.',
             'Walking along the harbour, a small street market caught our eye.',
             'Walked along the harbour, we noticed a small street market.',
             'To walk along the harbour, we noticed a small street market.'],
            ['Benar. Subjek klausa partisip (we) sama dengan subjek klausa utama (we noticed). Contoh: “Waiting for the bus, I read the news.” = Sambil menunggu bus, saya membaca berita.',
             'Salah (dangling participle): yang “berjalan” bukan pasar, melainkan orang; subjek klausa utama “a street market” tidak sama. Contoh benar: “Walking along the harbour, we saw a market.”',
             'Walked (V3) bermakna pasif, tidak cocok untuk kegiatan yang dilakukan sendiri secara aktif. Contoh: “Built in 1900, the hotel is famous.” (pasif benar).',
             'To walk menyatakan tujuan, bukan kegiatan yang berlangsung bersamaan. Contoh: “To get a seat, we arrived early.” = Supaya dapat tempat duduk, kami tiba awal.'],
            'Cek “siapa yang melakukan”: subjek setelah koma harus pelaku dari klausa partisip.'),
        mcq('Visitors ___ after four o’clock pay half price.',
            ['arriving', 'arrived', 'who arriving', 'having arrived'],
            ['Benar. Reduced relative clause aktif memakai V-ing: Visitors arriving after four = Visitors who arrive after four. Contoh: “Residents living near the harbour complain about the noise.” = Warga yang tinggal dekat pelabuhan mengeluh soal kebisingan.',
             'Arrived (V3) bermakna pasif atau selesai; pengunjung itu aktif tiba, jadi bukan V3. Contoh: “The ban introduced last year …” (pasif).',
             '“who arriving” mencampur pronomina relatif dengan V-ing; salah satunya harus dibuang. Contoh: “Visitors who arrive …” atau “Visitors arriving …”.',
             'Having arrived menyatakan kejadian tunggal yang sudah selesai; kalimat ini menyatakan aturan umum. Contoh: “Having arrived late, we missed the tour.”'],
            'Klausa relatif aktif → V-ing; pasif → V3; pronomina relatif + be dibuang.'),
        mcq('The loan system ___ to have rejected thousands of valid applications last year.',
            ['is reported', 'is reporting', 'has reported', 'reports'],
            ['Benar. Passive reporting: subjek + is reported + to have + V3 untuk kejadian lampau. Contoh: “The model is believed to have been trained on old data.” = Model itu diyakini dilatih dengan data lama.',
             'Is reporting (aktif) berarti sistemnya yang melaporkan; subjek sistem tidak “melaporkan” dirinya. Contoh: “The bank is reporting record profits.” = Bank itu melaporkan laba rekor.',
             'Has reported (aktif) tidak memakai to have rejected. Contoh: “The firm has reported a loss.” = Perusahaan itu melaporkan kerugian.',
             'Reports (aktif) tidak cocok dengan to have rejected. Contoh: “The newspaper reports that the system failed.” = Surat kabar itu melaporkan bahwa sistemnya gagal.'],
            'Subjek + is said/believed/reported + to have + V3 (kejadian lebih dulu); to V1 (sama waktu).'),
        mcq('We ___ our luggage taken to the room by the porter.',
            ['had', 'made', 'let', 'took'],
            ['Benar. Causative: have + objek + V3 = mengatur agar sesuatu dikerjakan orang lain: We had our luggage taken to the room. Contoh: “I had my passport checked at the border.” = Paspor saya diperiksa di perbatasan.',
             'Made harus diikuti objek + V1 tanpa to (made the porter carry it), bukan V3 setelah objek benda. Contoh: “She made him apologise.” = Dia membuatnya meminta maaf.',
             'Let + objek + V1 berarti “mengizinkan”; bukan pola V3. Contoh: “They let us leave early.” = Mereka mengizinkan kami pulang lebih awal.',
             'Took + objek + V3 tidak membentuk causative. Contoh: “We took our luggage upstairs.” = Kami membawa bagasi ke atas.'],
            'have/get + benda + V3 = benda itu “dikerjakan orang lain”. Waspadai: had cleaned (past perfect) ≠ had it cleaned (causative).'),
        mcq('If the council had introduced a levy years ago, the old town ___ so crowded now.',
            ['wouldn’t be', 'wouldn’t have been', 'hadn’t been', 'won’t be'],
            ['Benar. Mixed conditional (lampau → sekarang): If + past perfect, would + V1. Klausa hasil terjadi “now”, jadi pakai wouldn’t be. Contoh: “If she had taken the job, she would be rich now.” = Seandainya dia menerima pekerjaan itu, dia sekarang kaya.',
             'Wouldn’t have been dipakai untuk akibat yang juga di masa lampau (conditional tipe 3). Di sini ada “now”, jadi akibatnya sekarang. Contoh: “If I had known, I wouldn’t have gone.” = Seandainya aku tahu, aku tidak akan pergi.',
             'Hadn’t been adalah past perfect, bukan modal hasil; klausa utama butuh would. Contoh: “If it hadn’t been cold, we would have swum.”',
             'Won’t be adalah future simple untuk kemungkinan nyata; tidak cocok dengan pengandaian yang berlawanan dengan kenyataan. Contoh: “If it rains, the event won’t be held.”'],
            'Cek keterangan waktu: years ago → klausa if lampau (had + V3); now → klausa hasil sekarang (would + V1).'),
    ]

    def f(q, ans, show, e, tip, hint='2 sampai 5 kata'):
        return dict(q=q, ans=ans, show=show, e=e, hint=hint, tip=tip)
    fs = [
        f('She had never seen such a misleading advert. (NEVER) → ___ such a misleading advert.',
          ['never had she seen'], '<b>Never had she seen</b>',
          'Never di awal kalimat → inversi: Never + had + subjek + V3. Contoh: “Never had they been so busy.” = Mereka belum pernah sesibuk itu.', 'Never + had + subjek + V3.', '3 kata'),
        f('People believe the firm destroyed evidence. (BELIEVED) → The firm ___ destroyed evidence.',
          ['is believed to have'], '<b>is believed to have</b>',
          'Passive reporting untuk kejadian lampau: is believed to have + V3. Contoh: “The painting is said to have been stolen in 1990.” = Lukisan itu dikabarkan dicuri tahun 1990.', 'Subjek + is believed + to have + V3.', '4 kata'),
        f('The lack of transparency annoys me most. (WHAT) → ___ is the lack of transparency.',
          ['what annoys me most'], '<b>What annoys me most</b>',
          'Wh-cleft: What + klausa + is + bagian yang ditekankan. Contoh: “What really worries me is the lack of evidence.” = Yang sungguh mengkhawatirkan saya adalah kurangnya bukti.', 'What + klausa + is + yang ditekankan.', '4 kata'),
        f('Because she had missed the last train, she stayed in Lisbon overnight. (HAVING) → ___ the last train, she stayed in Lisbon overnight.',
          ['having missed'], '<b>Having missed</b>',
          'Perfect participle untuk kejadian yang selesai lebih dulu dan menjadi sebab: Having + V3. Contoh: “Having booked online, she skipped the queue.” = Karena sudah memesan online, dia melewati antrean.', 'Having + V3 (aktif).', '2 kata'),
        f('A technician repaired our boiler yesterday. (HAD) → We ___ repaired yesterday.',
          ['had our boiler'], '<b>had our boiler</b>',
          'Causative: have + objek + V3. Contoh: “She had her wallet stolen on the train.” = Dompetnya dicuri di kereta.', 'have + objek + V3.', '3 kata'),
        f('If the bank had tested its model, it would not be facing complaints now. (HAD) → ___ its model, it would not be facing complaints now.',
          ['had the bank tested'], '<b>Had the bank tested</b>',
          'Inversi if-clause: Had + subjek + V3 menggantikan If + subjek + had + V3. Contoh: “Had I known, I would have called.” = Seandainya aku tahu, aku akan menelepon.', 'Buang if; had ke depan subjek.', '4 kata'),
        f('Not only did the app collect users’ locations, but it ___ shared them with advertisers.',
          ['also'], '<b>also</b>',
          'Pola Not only … but … also: but it also shared … Contoh: “Not only was the food cold, but it was also expensive.” = Makanannya tidak hanya dingin, tetapi juga mahal.', 'Not only … but … also.', '1 kata'),
        f('It was the algorithm, not the staff, ___ made the mistake.',
          ['that', 'which'], '<b>that</b> (atau which)',
          'It-cleft untuk benda: It was + bagian yang ditekankan + that. Contoh: “It was the label that misled me.” = Label itulah yang menyesatkan saya. Untuk orang boleh who.', 'It was … that/who/which.', '1 kata'),
        f('Little ___ they know that the report was about to be published.',
          ['did'], '<b>did</b>',
          'Little di awal kalimat (makna “sama sekali tidak”) → inversi: Little did + subjek + V1. Contoh: “Little did Daniel suspect that his postcode was the problem.” = Daniel sama sekali tak menyangka kode posnya jadi masalah.', 'Little + did + subjek + V1.', '1 kata'),
        f('So great ___ the demand for tickets that the museum added extra opening hours.',
          ['was'], '<b>was</b>',
          'So + adjektiva di awal kalimat → inversi dengan be: So great was the demand that … Contoh: “So severe was the damage that production stopped.” = Kerusakannya begitu parah sehingga produksi berhenti.', 'So + adjektiva + be + subjek + that.', '1 kata'),
    ]
    return {'id': 'gram', 'label': '5 · Grammar', 'blocks': [
        {'t': 'mcq', 'title': 'Grammar: pilihan ganda (11 soal baru: inversion, cleft, participle, reduced relative, passive reporting, causative, mixed conditional)', 'instr': 'Pilih satu jawaban. Urutan opsi diacak.', 'qs': qs},
        {'t': 'fill', 'title': 'Grammar: key word transformation dan open cloze (10 soal)', 'instr': 'Soal 1 sampai 6: lengkapi kalimat kedua dengan kata kunci yang diberikan (2 sampai 5 kata, termasuk kata kunci). Soal 7 sampai 10: open cloze, satu kata. Skor 0 atau 1; huruf besar dan tanda baca tidak berpengaruh. Jawaban lain yang benar mungkin ada: bandingkan dengan pembahasan.', 'qs': fs}]}


# ---------------------------------------------------------------- Writing
VOCAB_RE = (r'greenwashing|carbon footprint|fast fashion|landfill|biodegradable|durable|disposable|planned obsolescence|refurbished|upcycl|ethically sourced|cut down on|buy into|make do with|pay lip service|'
            r'overtourism|carrying capacity|footfall|gentrification|itinerary|tourist trap|levy|livelihood|heritage|displace|put a strain on|steer clear of|get away from it all|tip of the iceberg|peak season|'
            r'algorithm|bias|automation|redundant|upskill|surveillance|transparen|accountab|augment|oversight|black box|opt out|double-edged|game changer|keep pace with')

MODEL1 = ("Both governments and individuals have a part to play, but I believe that clear rules matter more. On the one hand, individuals can make a difference. "
          "Having read about greenwashing, many shoppers now check labels carefully, and tourists steering clear of crowded squares help to protect fragile towns. "
          "On the other hand, personal choices are limited when the information is unreliable. Rarely do customers have time to investigate every claim, "
          "and travel firms are reported to advertise their services as sustainable without any evidence. It is transparency that builds trust, and only laws can require it. "
          "Not only do clear regulations protect honest businesses, but they also force algorithms and apps to treat everyone fairly. "
          "Had earlier governments limited visitors to the carrying capacity of popular cities, many residents would not have been displaced. "
          "What worries me most is that responsibility is passed from one side to the other. "
          "In conclusion, individuals should cut down on wasteful habits, yet it is firms and authorities that must set the standard.")

MODEL2 = ("Subject: Request for a short extension – tourism survey report<br><br>"
          "Dear Dr Evans,<br><br>"
          "I am writing about the survey report that is due on Friday. I have collected responses from sixty visitors in the old town, "
          "but several interviews had to be postponed because of heavy rain last week. For this reason, I would be very grateful if I could submit the final version on the following Wednesday instead.<br><br>"
          "I have attached a one-page summary of the data so far, together with a draft of the introduction. "
          "Would it be possible to discuss my results briefly on Thursday afternoon or Monday morning? I would appreciate your advice on how to present the findings clearly.<br><br>"
          "Thank you very much for your time and understanding.<br><br>"
          "Yours sincerely,<br>Sam Taylor")


def writing():
    prompt1 = ('Many popular places face overcrowding, misleading green claims, and biased software. Some people argue that governments and companies, not individuals, should be responsible for solving these problems. '
               'Others believe that individuals must change their own habits first. Discuss both views and give your own opinion. '
               'Write 150 to 200 words. Include at least one inversion (Never / Rarely / Not only / Only after / Hardly … when), one cleft sentence (It is … that … or What … is …), '
               'one participle clause or reduced relative clause (Having read …; visitors arriving …), one passive reporting structure (X is said / believed / reported to …) or one conditional with had (Had …; If … had …), '
               'and at least two words or phrases from this week’s vocabulary. Finish with a clear conclusion.')
    copy1 = ('Tingkat: B2 (Inggris, Evaluasi Sabtu 12 Desember 2026, Review 8)\nSoal: ' + prompt1 + '\n\nJawaban saya:\n{{ANSWER}}\n\n'
             'Tolong koreksi jawaban saya memakai kriteria content, communicative achievement, organisation, dan language. Urutkan: (1) taksiran sebagai rentang plus level CEFR (hanya perkiraan latihan), '
             '(2) 3 sampai 5 perbaikan berbentuk “kalimat saya → kalimat yang lebih baik” dengan alasan singkat, (3) satu paragraf contoh satu level di atas jawaban saya. '
             'Catat juga tiap kesalahan dengan tag kategori/subtipe (mis. grammar/verb-form) dan satu poin yang bisa diuji ulang.')
    checks1 = [
        dict(label='150 sampai 200 kata', kind='words', min=150, max=200),
        dict(label='8 sampai 18 kalimat', kind='sent', min=8, max=18),
        dict(label='Ada inversion di awal kalimat (Never / Rarely / Not only / Only after / Hardly / Little / So … was)', kind='re',
             re=r'(^|[.!?]\s+)(never|rarely|seldom|little|hardly|scarcely|no sooner|not only|only (after|when|if|then)|so \w+ (is|was|are|were)|such (is|was))\b'),
        dict(label='Ada cleft sentence (It is/was … that/who … atau What … is/was …)', kind='re',
             re=r'\bit\s+(is|was|has been)\b[^.!?]{1,70}\b(that|who)\b|\bwhat\b[^.!?]{1,70}\b(is|was)\b|\ball\b[^.!?]{1,30}\b(is|was)\b'),
        dict(label='Ada participle clause atau reduced relative (Having read …; Overwhelmed by …; tourists steering …)', kind='re',
             re=r'(^|[.!?]\s+)(having|not\s+\w+ing|\w+ing|\w+ed)\b[^.!?]{3,70},|\b(visitors|tourists|residents|people|shoppers|families|workers|customers|travellers)\s+(\w+ing|\w+ed)\b'),
        dict(label='Ada passive reporting (is said / believed / reported to …) atau conditional dengan had (Had …; If … had …)', kind='re',
             re=r'\b(is|are|was|were)\s+(widely\s+|often\s+|generally\s+)?(said|believed|thought|reported|expected|known|claimed|considered|understood|alleged)\s+to\b|\bit\s+(is|was)\s+(widely\s+)?(said|believed|thought|reported|expected|known|claimed|considered)\s+that\b|\bif\b[^.!?]*\bhad\b|(^|[.!?]\s+)had\s+\w+'),
        dict(label='Memakai minimal dua kata/frasa dari vocab pekan ini (greenwashing, carrying capacity, algorithm, bias, transparency, cut down on …)', kind='re',
             re=r'(' + VOCAB_RE + r')[\s\S]*(' + VOCAB_RE + r')'),
        dict(label='Ada kata penghubung: on the one hand / on the other hand / however / in conclusion / first / second', kind='re', re=r'on the one hand|on the other hand|however|in conclusion|\bfirst\b|\bsecond\b|to sum up'),
        dict(label='Tiap kalimat diawali huruf kapital', kind='cap'),
        dict(label='Diakhiri tanda baca . ! ?', kind='end'),
    ]
    model1 = html.escape(MODEL1, quote=False) + '<br><span class="ir tr" lang="id">Ringkasan: keduanya berperan, tetapi aturan yang jelas lebih penting. Pandangan 1: individu bisa membuat perbedaan (membaca label, menghindari tempat yang penuh). Pandangan 2: pilihan pribadi terbatas bila informasinya tidak dapat dipercaya; hukum dapat menuntut transparansi dan perlakuan adil dari algoritma. Kesimpulan: individu mengurangi kebiasaan boros, tetapi perusahaan dan pemerintah yang menetapkan standar.</span>'
    rubric1 = ['Content (2): dua sudut pandang dibahas, opini jelas, semua poin soal tercakup, kesimpulan.',
               'Communicative achievement (1): register cukup formal, sikap konsisten, pembaca paham posisi penulis.',
               'Organisation (1): paragraf runtut, penghubung (on the one hand, however, in conclusion).',
               'Language (2): inversion benar (kata bantu sebelum subjek), cleft tepat (that/who), participle dengan subjek sama, passive reporting atau had-inversion benar, kosakata pekan ini dipakai tepat.']
    prompt2 = ('You have missed the deadline for a university report because heavy rain delayed your survey interviews. Write an email to your lecturer, Dr Evans. Write 100 to 140 words. '
               'Include a subject line, the reason for the delay, a polite request for a short extension, two possible times to discuss your results, a mention of an attachment (a one-page summary), and a closing.')
    copy2 = ('Tingkat: B1–B2 (Email, Inggris, Evaluasi Sabtu 12 Desember 2026, Review 8)\nSoal: ' + prompt2 + '\n\nJawaban saya:\n{{ANSWER}}\n\n'
             'Tolong koreksi email saya: (1) taksiran level dan kriteria content, communicative achievement, organisation, language, (2) 3 sampai 5 perbaikan berbentuk “kalimat saya → kalimat yang lebih baik” (perhatikan register akademik dan kesopanan), '
             '(3) versi email yang lebih baik, (4) tag kesalahan kategori/subtipe dan satu poin yang bisa diuji ulang.')
    checks2 = [
        dict(label='100 sampai 140 kata', kind='words', min=100, max=140),
        dict(label='6 sampai 14 kalimat', kind='sent', min=6, max=14),
        dict(label='Ada baris Subject:', kind='re', re=r'subject\s*:'),
        dict(label='Salam: Dear Dr / Professor + nama', kind='re', re=r'dear\s+(dr|professor|prof|ms|mr)\b'),
        dict(label='Permintaan sopan (would it be possible / I would be grateful / could we / I was wondering)', kind='re',
             re=r'would it be possible|i would be (very |most )?grateful|could (we|i)\b|i was wondering (if|whether)|would you mind|i would appreciate'),
        dict(label='Ada alasan (rain / interviews / survey / postponed / delay)', kind='re', re=r'rain|interview|survey|postpone|delay'),
        dict(label='Dua waktu usulan (Monday / Tuesday / … dan or / either)', kind='re',
             re=r'(?=[\s\S]*\b(monday|tuesday|wednesday|thursday|friday)\b)(?=[\s\S]*\b(or|either|alternatively)\b)'),
        dict(label='Menyebut lampiran (attach / attached / enclosed)', kind='re', re=r'attach|enclos'),
        dict(label='Penutup: Yours sincerely / Kind regards / Best regards', kind='re', re=r'(yours\s+(sincerely|faithfully)|kind\s+regards|best\s+regards|best\s+wishes|respectfully|sincerely)'),
        dict(label='Tanpa kontraksi (formal): tidak ada I’m, don’t, can’t, it’s', kind='re',
             re=r"^(?![\s\S]*(n['’]t\b|\bI['’](m|ve|d|ll)\b|\b(it|that|there|here)['’]s\b|\bwon['’]t\b|\bcan['’]t\b))[\s\S]+$"),
        dict(label='Tiap kalimat diawali huruf kapital', kind='cap'),
    ]
    model2 = MODEL2 + '<br><br><span class="ir tr" lang="id">Ringkasan: meminta perpanjangan singkat untuk laporan survei karena beberapa wawancara tertunda hujan deras; mengusulkan pengumpulan hari Rabu berikutnya, melampirkan ringkasan satu halaman, dan mengusulkan dua waktu diskusi (Kamis sore atau Senin pagi).</span>'
    rubric2 = ['Content (2): subject jelas, alasan penundaan, permintaan sopan, dua waktu, lampiran, penutup.',
               'Communicative achievement (1): register formal-akademik (tanpa kontraksi), nada sopan dan tidak menuntut.',
               'Organisation (1): salam, pembuka (tujuan email), isi, penutup, tanda tangan.',
               'Language (2): would be grateful / would it be possible dipakai tepat, kalimat lengkap, ejaan dan tanda baca benar.']

    sent_items = [
        dict(w='make do with', ipa='/meɪk duː wɪð/', pos='idiom', mean='mencukupkan diri dengan apa yang ada', ctx='Ceritakan apa yang kamu lakukan ketika kamu tidak mau membeli barang baru (mis. ponsel atau jaket lama).',
             re=r'mak(e|es|ing)\s+do\s+with|made\s+do\s+with',
             model='Instead of buying a new winter jacket, I decided to make do with my old one, because it still keeps me warm and costs nothing.',
             tr='Daripada membeli jaket musim dingin baru, saya memutuskan mencukupkan diri dengan yang lama, karena masih menghangatkan dan tidak perlu biaya.',
             note='make do with + benda yang ada. Bentuk lampau: made do with. Tidak dipakai tanpa “with”.', err='Salah: “make do without a new coat” (artinya berbeda: tidak punya). Benar: “make do with the old coat”.'),
        dict(w='upcycle', ipa='/ˈʌp.saɪ.kəl/', pos='verb', mean='mengolah barang bekas menjadi sesuatu yang bernilai lebih', ctx='Jelaskan satu barang bekas yang bisa diubah menjadi sesuatu yang berguna di rumah.',
             re=r'upcycl(e|es|ed|ing)\b',
             model='My neighbour likes to upcycle old wooden pallets into garden benches, which she then sells at the weekend market.',
             tr='Tetangga saya suka mengolah palet kayu bekas menjadi bangku taman, yang lalu dijualnya di pasar akhir pekan.',
             note='upcycle + benda bekas + into + hasil baru. Kata benda: upcycling. Beda dari recycle (dilebur lalu dibuat ulang).', err='Salah: “upcycle to a table”. Benar: “upcycle … into a table”.'),
        dict(w='livelihood', ipa='/ˈlaɪv.li.hʊd/', pos='noun', mean='mata pencaharian', ctx='Katakan bagaimana pembatasan pengunjung bisa mempengaruhi orang yang bekerja di sektor pariwisata.',
             re=r'livelihood(s)?\b',
             model='If the council limits cruise ships too strictly, the livelihoods of local guides and café owners could be threatened.',
             tr='Jika dewan kota membatasi kapal pesiar terlalu ketat, mata pencaharian para pemandu dan pemilik kafe lokal bisa terancam.',
             note='livelihood bisa jamak (livelihoods) bila merujuk banyak orang. Kolokasi: earn a livelihood, threaten/protect livelihoods.', err='Salah: “my live hood”. Benar: “my livelihood”.'),
        dict(w='put a strain on', ipa='/pʊt ə ˈstreɪn ɑːn/', pos='collocation', mean='membebani', ctx='Jelaskan dampak ribuan wisatawan pada layanan di kota kecil.',
             re=r'(put|puts|putting)\s+(a\s+)?(great\s+|heavy\s+|serious\s+)?strain\s+on',
             model='During peak season, thousands of day-trippers put a serious strain on the town’s water supply and public transport.',
             tr='Pada musim ramai, ribuan pelancong harian sangat membebani pasokan air dan transportasi umum kota.',
             note='put a strain on + sumber daya atau layanan. Boleh diberi kata sifat: a heavy/serious strain. Bentuk lampau: put (tidak berubah).', err='Salah: “put strain to”. Benar: “put a strain on”.'),
        dict(w='accountable', ipa='/əˈkaʊn.t̬ə.bəl/', pos='adjective', mean='bertanggung jawab; dapat dimintai pertanggungjawaban', ctx='Katakan siapa yang menurutmu harus bertanggung jawab ketika sistem otomatis membuat keputusan yang salah.',
             re=r'accountab(le|ility)\b',
             model='When an automated system makes an unfair decision, the company that uses it should be held accountable, not the customer.',
             tr='Ketika sistem otomatis membuat keputusan yang tidak adil, perusahaan yang memakainya harus dimintai pertanggungjawaban, bukan pelanggan.',
             note='be/held accountable for + hal; accountable to + pihak. Kata benda: accountability.', err='Salah: “accountable of the mistake”. Benar: “accountable for the mistake”.'),
    ]
    sent5 = dict(t='sent5', title='5 soal: buat kalimat dari vocab pekan ini (Vocab 13, 17, 21)', level='B2+ (Inggris): satu kalimat lengkap per soal, minimal 10 kata',
                 instr='Pilih bebas isi kalimatmu sesuai konteks. Tulis SATU kalimat dalam bahasa Inggris yang memakai kata target; boleh juga memakai pola grammar pekan ini (inversion, cleft, participle clause, passive reporting). Centang otomatis hanya memeriksa hal yang bisa dihitung.',
                 items=sent_items,
                 copy_head='Level: B2+ (Inggris, Fase 1)\nKelas: Evaluasi Sabtu 12 Desember 2026 (Review 8)\nBagian: 5 kalimat dari vocab pekan ini (Vocab 13, 17, 21)',
                 copy_tail='Tolong koreksi tiap kalimat saya: tunjukkan kesalahan beserta alasannya dalam bahasa Indonesia santai, beri versi perbaikan, beri skor per kriteria (pemakaian kata target, grammar, kolokasi dan kewajaran, level B2+), lalu tulis 3 catatan prioritas untuk saya perbaiki.')
    blocks_ = [
        dict(t='writing', title='Writing 1: Who should fix overcrowding, greenwashing, and biased software?', level='B2: opini 150 sampai 200 kata', prompt=prompt1,
             placeholder='Contoh awal: Both governments and individuals …', checks=checks1, model=model1, rubric=rubric1, copy=copy1),
        dict(t='writing', title='Writing 2: Email to your lecturer (B1 sampai B2)', level='B1–B2: email 100 sampai 140 kata', prompt=prompt2,
             placeholder='Subject: …\n\nDear Dr Evans,\n\n…', checks=checks2, model=model2, rubric=rubric2, copy=copy2),
        sent5]
    return {'id': 'writing', 'label': '6 · Writing', 'blocks': blocks_}, len(MODEL1.split()), len(re_strip(MODEL2).split())


def re_strip(s):
    import re
    s = re.sub(r'<br>', ' ', s)
    return s
