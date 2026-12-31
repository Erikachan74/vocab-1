"""Bagian Grammar dan Writing (esai dan 5 kalimat vocab) untuk review-20 (Evaluasi Fase 1, Inggris B2). Email: en0101_email.py."""
import html
from en0101_lib import *


# ---------------------------------------------------------------- Grammar
def grammar():
    qs = [
        mcq('If she ___ the job offer last year, she would be earning much more now.',
            ['had accepted', 'accepted', 'would have accepted', 'accepts'],
            ['Benar (G7, conditional campuran). Sebab di masa lampau (if + past perfect) dan akibat sekarang (would + V1). Contoh: “If I had taken that course, I would be a nurse now.” = Seandainya dulu kuambil kursus itu, kini aku jadi perawat.',
             'If + past simple untuk situasi sekarang yang tidak nyata, bukan untuk peristiwa lampau tertentu (“last year”). Contoh: “If she lived here, she would help.” = Seandainya dia tinggal di sini, dia pasti membantu.',
             'Would have + V3 tidak dipakai dalam klausa if. Contoh: “If she had accepted, she would have moved.” = Seandainya dia menerima, dia pasti pindah.',
             'If + present simple untuk kemungkinan nyata di masa depan, bukan peristiwa lampau. Contoh: “If she accepts, she will move.” = Kalau dia menerima, dia akan pindah.'],
            'Conditional campuran: penanda waktu “last year” (lampau) + “now” (sekarang) → if + past perfect, would + V1.'),
        mcq('The minister is said ___ the plan, although no evidence has been published.',
            ['to have approved', 'having approved', 'that approved', 'approved'],
            ['Benar (G11 dan G21, passive reporting). Tindakan lebih lampau daripada “is said” memakai to have + V3. Contoh: “He is believed to have left the country.” = Dia dipercaya telah meninggalkan negara itu.',
             'Having approved bukan bentuk yang dipakai setelah is said. Contoh: “Having approved the plan, he left.” = Setelah menyetujui rencana itu, dia pergi.',
             'That approved tidak berpola: kalau memakai that, subjek harus muncul (is said that he approved). Contoh: “It is said that he approved the plan.” = Konon dia menyetujui rencana itu.',
             'Approved sendirian tidak bisa mengikuti is said tanpa to have. Contoh: “The plan was approved.” = Rencana itu disetujui.'],
            'Pola: S + is/was said/believed/thought + to have + V3 (kejadian lebih dulu) atau to + V1 (kejadian bersamaan).'),
        mcq('Not only ___ the deadline, but she also exceeded the targets.',
            ['did she meet', 'she met', 'she did meet', 'met she'],
            ['Benar (G13, inversion). Setelah Not only di awal kalimat, subjek dan auksiliari dibalik: did + subjek + V1. Contoh: “Not only did he apologise, but he also paid.” = Dia tidak hanya minta maaf, tetapi juga membayar.',
             'Tanpa inversi tidak berterima setelah Not only di awal. Contoh: “She not only met it but also …” (urutan biasa).',
             'She did meet menekankan, tetapi tidak membalik urutan. Contoh: “She did meet the deadline.” = Dia memang memenuhi tenggat.',
             'Met she (membalik tanpa auksiliari) tidak dipakai di Inggris modern. Contoh: “Did she meet it?” = Apakah dia memenuhinya?'],
            'Not only / Never / Hardly / No sooner di awal kalimat → auksiliari + subjek + kata kerja.'),
        mcq('___ I need is a quiet room where I can concentrate.',
            ['What', 'That', 'Which', 'It'],
            ['Benar (G13, cleft sentence). What + klausa + is menekankan hal yang dibutuhkan. Contoh: “What she wants is more time.” = Yang dia inginkan adalah lebih banyak waktu.',
             'That tidak membentuk pseudo-cleft di awal kalimat. Contoh: “It is a room that I need.” (pola it-cleft).',
             'Which butuh antecedent sebelumnya. Contoh: “a room which is quiet” = ruangan yang sunyi.',
             'It memakai pola it is … that. Contoh: “It is a quiet room that I need.” = Ruangan sunyilah yang kubutuhkan.'],
            'Pseudo-cleft: What + S + V + is/was + hal yang ditekankan.'),
        mcq('___ the report twice, he still found several errors.',
            ['Having read', 'Having been read', 'Been reading', 'To have read'],
            ['Benar (G17, participle clause). Subjek sama (he), tindakan membaca lebih dulu: Having + V3. Contoh: “Having checked the figures, she signed.” = Setelah memeriksa angka, dia menandatangani.',
             'Having been read = pasif; subjeknya “he” tidak “dibaca”. Contoh: “Having been warned, he left.” = Setelah diperingatkan, dia pergi.',
             'Been reading tanpa Having tidak lengkap. Contoh: “Having been reading for hours, she was tired.” = Karena telah membaca berjam-jam, dia lelah.',
             'To have read tidak dipakai sebagai klausa pembuka. Contoh: “He is said to have read it.” = Dia konon telah membacanya.'],
            'Participle clause perfect: Having + V3 = “setelah melakukan”; subjek klausa utama harus sama.'),
        mcq('Hardly ___ the meeting begun when the fire alarm went off.',
            ['had', 'has', 'did', 'was'],
            ['Benar (G13 dan G21, inversion). Hardly + had + subjek + V3 + when. Contoh: “Hardly had we left when it rained.” = Baru saja kami berangkat ketika hujan turun.',
             'Has dipakai untuk present perfect, tetapi kalimat ini lampau (went off). Contoh: “Hardly has the meeting begun.” = (peristiwa sekarang).',
             'Did + V1, bukan V3; “begun” menuntut had. Contoh: “Hardly did he speak.” = Hampir tak sepatah pun dia bicara.',
             'Was tidak cocok dengan “begun” (bukan pasif). Contoh: “The meeting was begun by the chair.” = Rapat dibuka oleh ketua.'],
            'Hardly/Scarcely + had + S + V3 + when / No sooner + had + S + V3 + than.'),
        mcq('The streets are wet, so it ___ during the night.',
            ['must have rained', 'can’t have rained', 'needn’t have rained', 'should rain'],
            ['Benar (G23, modal perfect). Must have + V3 = kesimpulan hampir pasti tentang masa lampau berdasarkan bukti. Contoh: “The lights are on, so he must have come home.” = Lampu menyala, jadi dia pasti sudah pulang.',
             'Can’t have + V3 menyatakan hampir pasti TIDAK terjadi; jalanan basah justru bukti hujan. Contoh: “He can’t have left; his coat is here.” = Dia pasti belum pergi; mantelnya di sini.',
             'Needn’t have + V3 = tak perlu dilakukan, tetapi sudah dilakukan; bukan tebakan. Contoh: “You needn’t have waited.” = Sebenarnya tak perlu menunggu.',
             'Should rain menyatakan kewajiban atau harapan, bukan kesimpulan masa lampau. Contoh: “It should rain tomorrow.” = Besok seharusnya hujan.'],
            'Bukti sekarang + kesimpulan tentang masa lampau → must have + V3.'),
        mcq('By the time you arrive, we ___ the report.',
            ['will have finished', 'will finish', 'are finishing', 'would finish'],
            ['Benar (G23, future perfect). By the time + present simple + will have + V3: selesai sebelum titik waktu di masa depan. Contoh: “By next June, she will have graduated.” = Pada Juni nanti, dia sudah lulus.',
             'Will finish menyatakan tindakan di masa depan tanpa kesan “sudah selesai sebelum”. Contoh: “We will finish at six.” = Kami selesai pukul enam.',
             'Are finishing menyatakan sedang berlangsung. Contoh: “We are finishing now.” = Kami sedang menyelesaikannya.',
             'Would finish untuk masa depan dalam konteks lampau atau hipotesis. Contoh: “He said we would finish.” = Dia bilang kami akan selesai.'],
            'By the time / By + waktu mendatang → future perfect (will have + V3).'),
        mcq('We had the roof ___ last winter after the storm.',
            ['repaired', 'repair', 'repairing', 'to repair'],
            ['Benar (G27, causative). have + objek + V3 = meminta orang lain melakukannya untuk kita. Contoh: “She had her hair cut.” = Dia memotong rambut (di salon).',
             'Have + objek + V1 dipakai bila menyebut pelakunya (had the builder repair the roof). Contoh: “We had a builder repair it.” = Kami menyuruh tukang memperbaikinya.',
             'Repairing tidak dipakai untuk makna meminta orang lain. Contoh: “We had them repairing it all day.” = Mereka memperbaikinya sepanjang hari (makna berbeda).',
             'To repair tidak dipakai setelah have + objek untuk causative. Contoh: “We hired someone to repair it.” = Kami menyewa orang untuk memperbaikinya.'],
            'Causative: have + benda + V3 (tanpa pelaku); have + orang + V1 (dengan pelaku).'),
        mcq('She regretted ___ her manager that the figures were wrong, because it caused an argument.',
            ['telling', 'to tell', 'tell', 'told'],
            ['Benar (G27, gerund dan infinitive). Regret + V-ing = menyesali sesuatu yang sudah dilakukan. Contoh: “I regret buying that car.” = Aku menyesal membeli mobil itu.',
             'Regret + to + V1 = menyesal harus menyampaikan kabar buruk (sekarang). Contoh: “I regret to inform you that …” = Dengan menyesal kami beritahukan bahwa ….',
             'Bentuk dasar tell tidak dipakai setelah regretted. Contoh: “She regretted what she said.” = Dia menyesali ucapannya.',
             'Told adalah bentuk lampau dan tidak mengikuti regretted. Contoh: “She told her manager.” = Dia memberi tahu manajernya.'],
            'regret + V-ing (sudah terjadi) berbeda dari regret + to V (menyampaikan kabar buruk).'),
        mcq('I wish I ___ more time to prepare for tomorrow’s interview.',
            ['had', 'have', 'would have', 'will have'],
            ['Benar (G31, wishes). Wish + past simple untuk keadaan sekarang atau mendatang yang tidak nyata. Contoh: “I wish I had a car.” = Andai aku punya mobil.',
             'Wish + present simple tidak dipakai; harus mundur satu tense. Contoh: “I hope I have enough time.” = Kuharap aku cukup waktu.',
             'Would have tidak dipakai setelah wish untuk subjek I. Contoh: “I wish you would listen.” = Andai kamu mau mendengar.',
             'Will have tidak mengikuti wish. Contoh: “I will have time later.” = Aku akan punya waktu nanti.'],
            'Wish + past simple (sekarang), wish + past perfect (menyesali masa lampau), wish + would (keluhan tentang kebiasaan orang lain).'),
        mcq('The researcher, ___ study was published last month, will speak at the conference.',
            ['whose', 'who', 'which', 'whom'],
            ['Benar (G31, relative clause). Whose menyatakan kepemilikan: whose study = studinya. Contoh: “The woman whose car was stolen called the police.” = Wanita yang mobilnya dicuri menelepon polisi.',
             'Who menggantikan subjek, bukan kepemilikan. Contoh: “The researcher who published it …” = Peneliti yang menerbitkannya ….',
             'Which untuk benda, bukan orang. Contoh: “The study, which was long, …” = Studi itu, yang panjang, ….',
             'Whom untuk objek orang. Contoh: “The researcher whom I met …” = Peneliti yang kutemui ….'],
            'Whose + nomina = “milik …”, dipakai untuk orang maupun benda.'),
        mcq('___ unemployed need more support from the government than they currently receive.',
            ['The', 'A', 'An', 'Each'],
            ['Benar (G41, the + adjektiva). The + adjektiva menyatakan kelompok orang dan memakai kata kerja jamak. Contoh: “The elderly need care.” = Para lansia membutuhkan perawatan.',
             'A tidak dipakai di depan adjektiva yang menyebut kelompok. Contoh: “An unemployed man” = seorang penganggur (A/an + adjektiva + nomina).',
             'An menuntut nomina setelah adjektiva. Contoh: “An unemployed teacher” = guru yang menganggur.',
             'Each menuntut nomina tunggal. Contoh: “Each unemployed person” = tiap penganggur.'],
            'The + adjektiva (the poor, the elderly, the unemployed) = kelompok orang, kata kerja jamak.'),
        mcq('The committee insisted that the report ___ before the end of the month.',
            ['be submitted', 'is submitted', 'was submitted', 'will be submitted'],
            ['Benar (G43, subjunctive). Setelah insist, suggest, recommend, demand + that, dipakai bentuk dasar (be submitted), juga should be submitted. Contoh: “They demanded that he resign.” = Mereka menuntut agar dia mundur.',
             'Is submitted memakai bentuk indikatif; tidak dipakai setelah insist that dalam makna menuntut. Contoh: “The report is submitted monthly.” = Laporan itu diserahkan tiap bulan.',
             'Was submitted menyatakan peristiwa lampau, bukan tuntutan. Contoh: “The report was submitted yesterday.” = Laporan diserahkan kemarin.',
             'Will be submitted tidak dipakai pada pola subjunctive. Contoh: “The report will be submitted soon.” = Laporan akan segera diserahkan.'],
            'Insist / suggest / recommend / demand + that + S + V1 (atau should + V1).'),
        mcq('The more data the company collects, ___ difficult it becomes to protect.',
            ['the more', 'more', 'the most', 'most'],
            ['Benar (G47, perbandingan paralel). The + komparatif …, the + komparatif …. Contoh: “The longer we wait, the worse it gets.” = Makin lama kita menunggu, makin buruk keadaannya.',
             'More tanpa the tidak memenuhi pola paralel. Contoh: “It becomes more difficult.” = Itu menjadi lebih sulit.',
             'The most adalah superlatif, bukan komparatif paralel. Contoh: “the most difficult task” = tugas tersulit.',
             'Most tanpa the tidak berpola. Contoh: “most people” = kebanyakan orang.'],
            'Pola “the + komparatif, the + komparatif” menyatakan dua hal yang berubah bersamaan.'),
        mcq('When we arrived at the stadium, the match ___ for twenty minutes.',
            ['had been going on', 'has been going on', 'was go on', 'went on'],
            ['Benar (G37, narrative tenses). Past perfect continuous (had been + V-ing) untuk kegiatan yang sudah berlangsung sebelum titik lampau lain. Contoh: “She had been waiting for an hour when he came.” = Dia sudah menunggu satu jam ketika dia datang.',
             'Has been going on adalah present perfect continuous, tidak cocok dengan “when we arrived” (lampau). Contoh: “It has been raining all day.” = Hujan sepanjang hari (sampai sekarang).',
             'Was go on tidak gramatikal. Contoh: “The match was going on.” = Pertandingan sedang berlangsung.',
             'Went on menyatakan peristiwa lampau tunggal, tanpa kesan “sudah berjalan dua puluh menit sebelumnya”. Contoh: “The match went on after the rain.” = Pertandingan berlanjut setelah hujan.'],
            'Kegiatan berlangsung sebelum kedatangan (titik lampau) + “for twenty minutes” → had been + V-ing.')]

    def f(q, ans, show, e, tip, hint='2 sampai 5 kata'):
        return dict(q=q, ans=ans, show=show, e=e, hint=hint, tip=tip)
    fs = [
        f('I regret not studying harder at school. (WISH) → I ___ harder at school.',
          ['wish i had studied', 'wish i’d studied', 'wish i\'d studied'], '<b>wish I had studied</b> (atau wish I’d studied)',
          'Penyesalan tentang masa lampau: wish + past perfect. Contoh: “I wish I had listened.” = Andai aku mendengarkan.', 'wish + past perfect.', '4 kata'),
        f('People say that the company lost millions last year. (SAID) → The company ___ millions last year.',
          ['is said to have lost'], '<b>is said to have lost</b>',
          'Passive reporting dengan kejadian lampau: is said + to have + V3. Contoh: “He is thought to have escaped.” = Dia diduga telah melarikan diri.', 'is said + to have + V3.', '5 kata'),
        f('It was a mistake to open that email. (SHOULD) → I ___ that email.',
          ['should not have opened', 'shouldn’t have opened', 'shouldn\'t have opened'], '<b>shouldn’t have opened</b> (atau should not have opened)',
          'Should not have + V3 = penyesalan atau kritik atas tindakan lampau. Contoh: “You shouldn’t have said that.” = Seharusnya kamu tak mengatakannya.', 'should + not + have + V3.', '4 kata'),
        f('We will complete the project before December. (HAVE) → By December we ___ the project.',
          ['will have completed', 'will have finished'], '<b>will have completed</b> (atau will have finished)',
          'Future perfect: will have + V3 untuk selesai sebelum titik waktu mendatang. Contoh: “She will have left by noon.” = Dia sudah berangkat pada tengah hari.', 'will have + V3.', '3 kata'),
        f('She had barely sat down when the phone rang. (HARDLY) → Hardly ___ the phone rang.',
          ['had she sat down when'], '<b>had she sat down when</b>',
          'Inversion: Hardly + had + subjek + V3 + when. Contoh: “Hardly had he left when it rained.” = Baru saja dia pergi, hujan turun.', 'Hardly + had + S + V3 + when.', '5 kata'),
        f('I paid someone to repair my car. (HAD) → I ___ repaired.',
          ['had my car'], '<b>had my car</b>',
          'Causative: have + benda + V3. Contoh: “I had my phone fixed.” = Ponselku diperbaiki (oleh orang lain).', 'had + benda + (V3).', '3 kata'),
        f('She suggested that he ___ a doctor before the trip.',
          ['see', 'consult'], '<b>see</b> (atau consult)',
          'Subjunctive setelah suggest that: bentuk dasar tanpa -s. Contoh: “I suggest that she wait.” = Kusarankan dia menunggu.', 'bentuk dasar kata kerja.', '1 kata'),
        f('___ it not been for the rain, we would have won the match.',
          ['had'], '<b>Had</b>',
          'Conditional ketiga terbalik: Had + S + (not) + V3 menggantikan If + S + had + V3. Contoh: “Had I known, I would have called.” = Seandainya kutahu, pasti kutelepon.', 'conditional tipe 3 terbalik.', '1 kata'),
        f('He asked me ___ I had finished the report.',
          ['whether', 'if'], '<b>whether</b> (atau if)',
          'Pertanyaan ya/tidak dalam reported speech memakai whether atau if. Contoh: “She asked if I was ready.” = Dia bertanya apakah aku siap.', 'whether / if.', '1 kata'),
        f('The more we study, the ___ we understand.',
          ['better', 'more'], '<b>better</b> (atau more)',
          'Perbandingan paralel: the + komparatif, the + komparatif. Contoh: “The harder you work, the luckier you get.” = Makin keras bekerja, makin beruntung.', 'the + komparatif.', '1 kata'),
    ]
    return {'id': 'gram', 'label': '5 · Grammar', 'blocks': [
        {'t': 'mcq', 'title': 'Grammar: pilihan ganda (16 soal baru: conditional campuran, passive reporting, inversion, cleft, participle clauses, modal perfects, future perfect, causative, gerund dan infinitive, wishes, relative clauses, the + adjektiva, subjunctive, perbandingan paralel, narrative tenses)', 'instr': 'Pilih satu jawaban. Urutan opsi diacak.', 'qs': qs},
        {'t': 'fill', 'title': 'Grammar: key word transformation dan open cloze (10 soal)', 'instr': 'Soal 1 sampai 6: lengkapi kalimat kedua dengan kata kunci yang diberikan (2 sampai 5 kata, termasuk kata kunci). Soal 7 sampai 10: open cloze, satu kata. Skor dihitung otomatis. Bentuk kontraksi diterima.', 'qs': fs}]}


# ---------------------------------------------------------------- Writing
VOCAB_RE = (r'burnout|commute|hybrid|sabbatical|boundar(y|ies)|greenwashing|retrofit|levy|overtourism|gentrification|footfall|livelihood|algorithm|transparency|surveillance|breach|phishing|consent|encryption|'
            r'overdraft|mortgage|frugal|eviction|tenancy|amenities|subsidy|drought|resilien(t|ce)|curriculum|apprenticeship|credential|chronic|stigma|wellbeing|debunk|misinformation|credible|yield|famine|stock(s|ed)? up|double-edged sword')

MODEL1 = ("Remote work, tourism and digital technology are changing the way people live in towns and cities, and opinions are divided about whether the results are positive. On the one hand, remote work is widely believed to have given new life to small communities. "
          "Had the council not limited holiday lets, the old centre would have been emptied of residents, whereas now newcomers fill the empty flats. Not only do they spend money in local shops, but they also support the schools. "
          "On the other hand, the same changes create serious risks. Having installed cameras to count visitors, some towns now hold data that residents never agreed to share, and a single breach could expose it. "
          "What worries me most is that the elderly and the poor are often left behind, because they cannot afford the rising rents and some even face eviction. "
          "In my opinion, the benefits outweigh the problems, provided that the authorities protect privacy and keep housing affordable. It is high time that governments set clear rules, so that technology serves communities rather than the other way round.")


def writing():
    prompt1 = ('Remote work, tourism and digital technology are changing how people live in towns and cities. Some people think that these changes bring more benefits than problems; others disagree. '
               'Discuss both views and give your own opinion. Write 150 to 200 words. Include at least one conditional (an if-sentence, or an inverted one with Had …), one passive reporting structure (is said / believed / thought to …), '
               'one inversion (Not only do …, Hardly had …, No sooner had …), one participle clause (Having + V3 …), one cleft sentence (What … is …, It is … that …), one concessive structure (although, despite, whereas), '
               'and at least two words or phrases from the Fase 1 vocabulary (for example breach, eviction, levy, gentrification, burnout, transparency). Finish with a clear conclusion.')
    copy1 = ('Tingkat: B2 (Inggris, Evaluasi Fase 1, Jumat 1 Januari 2027, Review 20)\nSoal: ' + prompt1 + '\n\nJawaban saya:\n{{ANSWER}}\n\n'
             'Tolong koreksi jawaban saya memakai kriteria content, communicative achievement, organisation, dan language. Urutkan: (1) taksiran sebagai rentang plus level CEFR (hanya perkiraan latihan), '
             '(2) 3 sampai 5 perbaikan berbentuk “kalimat saya → kalimat yang lebih baik” dengan alasan singkat, (3) satu paragraf contoh satu level di atas jawaban saya. '
             'Catat juga tiap kesalahan dengan tag kategori/subtipe (mis. grammar/verb-form) dan satu poin yang bisa diuji ulang.')
    checks1 = [
        dict(label='150 sampai 200 kata', kind='words', min=150, max=200),
        dict(label='8 sampai 18 kalimat', kind='sent', min=8, max=18),
        dict(label='Ada kalimat kondisional (if / Had … not … would have / unless / provided)', kind='re', re=r'\bif\b[^.!?]*\b(would|could|might)\b|\bhad\s+(it|the|she|he|they|we|I|you)\s+(not\s+)?\w+[^.!?]*\bwould have\b|\bunless\b|\bprovided\b'),
        dict(label='Ada passive reporting (is / are believed / said / thought to …)', kind='re', re=r'\b(is|are|was|were)\s+(widely\s+|often\s+|generally\s+)?(said|believed|thought|expected|reported|known|considered)\s+to\b'),
        dict(label='Ada inversion (Not only do … / Hardly had … / No sooner had … / Never have …)', kind='re', re=r'\bnot only\s+(do|does|did|is|are|was|were|have|has|had|will|can)\b|\bhardly\s+had\b|\bno sooner\b|\bnever\s+(before\s+)?(have|has|had|did|do)\b|\bseldom\b|\brarely\b|\blittle\s+(did|do)\b'),
        dict(label='Ada participle clause (Having + V3 …)', kind='re', re=r'\bhaving\s+(been\s+)?\w+'),
        dict(label='Ada cleft sentence (What … is … / It is … that …)', kind='re', re=r'\bwhat\s+\w+(\s+\w+){0,3}\s+(is|was)\b|\bit\s+(is|was)\s+\w+(\s+\w+){0,3}\s+(that|who)\b'),
        dict(label='Ada struktur konsesi (although / despite / whereas / even though / in spite of)', kind='re', re=r'\b(although|though|despite|in spite of|whereas|even though)\b'),
        dict(label='Memakai minimal dua kata/frasa dari vocab Fase 1 (breach, eviction, levy, gentrification, burnout, transparency …)', kind='re', re=r'(' + VOCAB_RE + r')[\s\S]*(' + VOCAB_RE + r')'),
        dict(label='Ada kata penghubung: on the one hand / on the other hand / however / moreover / in my opinion / in conclusion', kind='re', re=r'on the one hand|on the other hand|however|moreover|in my opinion|in conclusion|that said|as a result|to sum up'),
        dict(label='Tiap kalimat diawali huruf kapital', kind='cap'),
        dict(label='Diakhiri tanda baca . ! ?', kind='end'),
    ]
    model1 = html.escape(MODEL1, quote=False) + ('<br><span class="ir tr" lang="id">Ringkasan: kerja jarak jauh, pariwisata, dan teknologi digital mengubah cara hidup di kota. Sisi positif: kerja jarak jauh menghidupkan komunitas kecil, dan para pendatang berbelanja serta mendukung sekolah. '
                                              'Sisi negatif: data pengunjung dari kamera bisa bocor, dan kaum lansia serta miskin tergusur karena sewa naik. Opini: manfaat lebih besar asalkan privasi dan perumahan terjangkau dijaga; sudah waktunya pemerintah membuat aturan yang jelas.</span>')
    rubric1 = ['Content (2): dua sudut pandang dibahas, opini jelas, semua pola yang diminta tercakup, kesimpulan.',
               'Communicative achievement (1): register cukup formal, sikap konsisten, pembaca paham posisi penulis.',
               'Organisation (1): paragraf runtut, penghubung (on the one hand, on the other hand, in my opinion).',
               'Language (2): conditional (juga bentuk terbalik Had …), passive reporting dengan to have + V3 bila perlu, inversion dengan auksiliari, participle clause dengan subjek yang sama, cleft sentence, dan kosakata Fase 1 dipakai tepat.']
    sent_items = [
        dict(w='debunk', ipa='/ˌdiːˈbʌŋk/', pos='verb', mean='membuktikan bahwa klaim atau mitos itu salah', ctx='Ceritakan bagaimana kamu atau temanmu membuktikan bahwa sebuah kabar viral itu bohong.',
             re=r'debunk(s|ed|ing)?\b',
             model='After two hours of checking the original sources, my sister managed to debunk the rumour that had been spreading in our neighbourhood.',
             tr='Setelah dua jam memeriksa sumber aslinya, adikku berhasil membantah kabar burung yang menyebar di lingkungan kami.',
             note='debunk + klaim / mitos / rumor. Pelakunya biasanya peneliti atau pemeriksa fakta. Kata benda: debunking.', err='Salah: “debunk a person”. Benar: “debunk a claim” (atau “expose a liar”).'),
        dict(w='a double-edged sword', ipa='/ə ˌdʌb.əl.edʒd ˈsɔːrd/', pos='idiom', mean='hal yang punya manfaat sekaligus risiko', ctx='Ceritakan satu teknologi atau kebiasaan yang menurutmu menguntungkan sekaligus berbahaya.',
             re=r'double-edged\s+sword',
             model='Although social media helps me stay in touch with old friends, it is also a double-edged sword because it steals so much of my time.',
             tr='Meski media sosial membantuku tetap berhubungan dengan teman lama, ia juga bagaikan pedang bermata dua karena menyita begitu banyak waktuku.',
             note='be a double-edged sword; idiom tetap, jangan mengubah double-edged menjadi “two-edged”. Sering dipakai dengan although atau but.', err='Salah: “a double edge sword” (tanpa -ed dan tanda hubung). Benar: “a double-edged sword”.'),
        dict(w='frugal', ipa='/ˈfruː.ɡəl/', pos='adjective', mean='hemat dan berhati-hati membelanjakan uang', ctx='Ceritakan seseorang di keluargamu yang hemat dan cara ia menghemat.',
             re=r'frugal(ly)?\b',
             model='My grandmother has always been extremely frugal, which is why she reuses every jar and still cooks all of her meals at home.',
             tr='Nenekku selalu sangat hemat, itulah sebabnya ia memakai ulang setiap toples dan masih memasak semua makanannya di rumah.',
             note='be frugal with money / a frugal lifestyle; nada positif (berbeda dari stingy yang negatif). Kata benda: frugality.', err='Salah: “He is frugality.” Benar: “He is frugal.”'),
        dict(w='breach', ipa='/briːtʃ/', pos='noun', mean='pelanggaran atau kebocoran (aturan, keamanan data)', ctx='Ceritakan sebuah perusahaan yang mengalami kebocoran data dan apa yang harus dilakukannya.',
             re=r'breach(es|ed|ing)?\b',
             model='When the company discovered a data breach, it immediately warned its customers and asked everyone to change their passwords.',
             tr='Ketika perusahaan itu menemukan kebocoran data, ia segera memperingatkan pelanggannya dan meminta semua orang mengganti kata sandi.',
             note='a data / security breach; juga kata kerja: breach the rules. Kolokasi: report / suffer / investigate a breach.', err='Salah: “a data beach” (ejaan dan bunyi berbeda: beach /biːtʃ/). Benar: “a data breach” /briːtʃ/.'),
        dict(w='stock up on', ipa='/stɑːk ʌp ɑːn/', pos='phrasal verb', mean='menimbun persediaan', ctx='Ceritakan apa yang kamu atau keluargamu beli dalam jumlah banyak sebelum liburan atau badai.',
             re=r'stock(s|ed|ing)?\s+up\b',
             model='Before the long holiday, my parents always stock up on rice, noodles and tinned fish because most of the shops stay closed for three days.',
             tr='Sebelum libur panjang, orang tuaku selalu menimbun beras, mi, dan ikan kaleng karena sebagian besar toko tutup selama tiga hari.',
             note='stock up on + benda (rice, medicine). Tanpa objek: “We need to stock up.” Bentuk lampau: stocked up on.', err='Salah: “stock up the rice”. Benar: “stock up on rice”.'),
    ]
    sent5 = dict(t='sent5', title='5 soal: buat kalimat dari vocab Fase 1 (Vocab 11, 21, 27, 43, 47)', level='B2+ (Inggris): satu kalimat lengkap per soal, minimal 10 kata',
                 instr='Pilih bebas isi kalimatmu sesuai konteks. Tulis SATU kalimat dalam bahasa Inggris yang memakai kata target; boleh juga memakai pola grammar Fase 1 (conditional campuran, passive reporting, inversion, cleft, participle clause). Centang otomatis hanya memeriksa hal yang bisa dihitung.',
                 items=sent_items,
                 copy_head='Level: B2+ (Inggris, Fase 1)\nKelas: Evaluasi Fase 1, Jumat 1 Januari 2027 (Review 20)\nBagian: 5 kalimat dari vocab Fase 1 (Vocab 11, 21, 27, 43, 47)',
                 copy_tail='Tolong koreksi tiap kalimat saya: tunjukkan kesalahan beserta alasannya dalam bahasa Indonesia santai, beri versi perbaikan, beri skor per kriteria (pemakaian kata target, grammar, kolokasi dan kewajaran, level B2+), lalu tulis 3 catatan prioritas untuk saya perbaiki.')
    blocks_ = [
        dict(t='writing', title='Writing: Do remote work, tourism and technology bring more benefits than problems to towns and cities?', level='B2: opini 150 sampai 200 kata', prompt=prompt1,
             placeholder='Contoh awal: Remote work, tourism and digital technology are changing …', checks=checks1, model=model1, rubric=rubric1, copy=copy1),
        sent5]
    return {'id': 'writing', 'label': '6 · Writing', 'blocks': blocks_}, len(MODEL1.split())
