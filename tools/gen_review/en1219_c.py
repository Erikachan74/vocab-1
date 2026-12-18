"""Bagian Grammar, Writing (esai dan 5 kalimat vocab), dan Email untuk review-12."""
import html
from en1219_lib import *


# ---------------------------------------------------------------- Grammar
def grammar():
    qs = [
        mcq('The lights in the office were still on at midnight, so the team ___ late again.',
            ['must have worked', 'can’t have worked', 'needn’t have worked', 'should work'],
            ['Benar. Must have + V3 = kesimpulan hampir pasti tentang masa lampau berdasarkan bukti (lampu masih menyala). Contoh: “The floor is wet, so it must have rained.” = Lantainya basah, jadi pasti tadi hujan.',
             'Can’t have + V3 menyatakan hampir pasti TIDAK terjadi; bukti lampu menyala justru menunjukkan mereka bekerja. Contoh: “He can’t have forgotten; he set three alarms.” = Mustahil dia lupa; dia memasang tiga alarm.',
             'Needn’t have + V3 berarti sudah dilakukan tetapi ternyata tidak perlu; bukan deduksi. Contoh: “We needn’t have hurried; the train was late.” = Kami tak perlu buru-buru; keretanya terlambat.',
             'Should work merujuk ke masa kini atau depan, bukan deduksi tentang semalam. Contoh: “You should work less.” = Kamu sebaiknya bekerja lebih sedikit.'],
            'Bukti sekarang + kesimpulan tentang masa lalu: must have + V3 (positif), can’t have + V3 (negatif), might have + V3 (mungkin).'),
        mcq('We booked a meeting room, but everyone joined online. We ___ it.',
            ['needn’t have booked', 'didn’t need booking', 'mustn’t have booked', 'shouldn’t need to book'],
            ['Benar. Needn’t have + V3 = sudah dilakukan, tetapi ternyata tidak perlu. Contoh: “I needn’t have brought an umbrella; it stayed dry.” = Aku tak perlu membawa payung; cuacanya kering.',
             '“Didn’t need booking” bentuknya salah; yang benar didn’t need to book, dan itu berarti memang tidak dilakukan. Contoh: “We didn’t need to book; there were plenty of rooms.” = Kami tak perlu memesan; ruangannya banyak.',
             'Mustn’t have + V3 tidak dipakai untuk deduksi negatif; gunakan can’t have. Contoh: “She can’t have booked it.” = Mustahil dia memesannya.',
             '“Shouldn’t need to book” menunjuk masa depan atau kebiasaan, bukan peristiwa lampau. Contoh: “You shouldn’t need to book in advance.” = Kamu seharusnya tak perlu memesan lebih dulu.'],
            'Needn’t have + V3 ≠ didn’t need to: yang pertama berarti tindakan memang dilakukan tetapi sia-sia.'),
        mcq('By the time you arrive tonight, I ___ the report.',
            ['will have finished', 'will finish', 'have finished', 'would finish'],
            ['Benar. Future perfect (will have + V3) untuk sesuatu yang sudah selesai sebelum titik waktu di masa depan; setelah by the time dipakai present simple (you arrive). Contoh: “By the time we get there, the film will have started.” = Saat kami tiba, filmnya sudah mulai.',
             'Will finish (future simple) menyatakan akan selesai kapan saja, tanpa menekankan sudah tuntas sebelum kedatanganmu. Contoh: “I will finish it tomorrow.” = Aku akan menyelesaikannya besok.',
             'Present perfect (have finished) merujuk pada masa kini, bukan sebelum titik di masa depan. Contoh: “I have finished my homework.” = Aku sudah selesai mengerjakan PR.',
             'Would finish adalah pengandaian atau masa depan dalam konteks lampau. Contoh: “She said she would finish by noon.” = Dia bilang akan selesai sebelum siang.'],
            'By + waktu / by the time + present simple → will have + V3.'),
        mcq('___ the long commute, Maya enjoys her new job.',
            ['Despite', 'Although', 'Whereas', 'However'],
            ['Benar. Despite diikuti kata benda atau V-ing (the long commute). Contoh: “Despite the rain, we went out.” = Meski hujan, kami keluar.',
             'Although harus diikuti klausa lengkap (subjek + kata kerja). Contoh: “Although the commute is long, Maya enjoys her job.” = Meski perjalanannya jauh, Maya menikmati pekerjaannya.',
             'Whereas membandingkan dua hal yang berlawanan, dengan klausa. Contoh: “Maya likes the office, whereas Tom prefers home.” = Maya suka kantor, sedangkan Tom lebih suka rumah.',
             'However adalah kata penghubung antarkalimat, bukan pembuka frasa seperti ini. Contoh: “The commute is long. However, she enjoys it.” = Perjalanannya jauh. Namun, dia menikmatinya.'],
            'Despite / in spite of + noun atau V-ing; although / even though + klausa.'),
        mcq('The company accepted the proposal, albeit ___.',
            ['reluctantly', 'it was reluctant', 'that they were reluctant', 'to be reluctantly'],
            ['Benar. Albeit (formal) diikuti kata sifat, adverbia, atau frasa pendek, bukan klausa lengkap: albeit reluctantly. Contoh: “The progress was slow, albeit steady.” = Kemajuannya lambat, walau mantap.',
             'Albeit tidak diikuti klausa dengan subjek dan kata kerja. Contoh yang benar: “albeit reluctant”.',
             'Struktur “that + klausa” tidak dipakai setelah albeit. Contoh: “although they were reluctant” (pakai although untuk klausa).',
             '“To be reluctantly” salah: adverbia tidak mengikuti to be, dan to-infinitive tidak cocok di sini. Contoh: “to be reluctant”.'],
            'Albeit + adjektiva/adverbia/frasa pendek (tanpa subjek dan kata kerja).'),
        mcq('Please remember ___ your bank statement to the meeting tomorrow.',
            ['to bring', 'bringing', 'to bringing', 'bring'],
            ['Benar. Remember + to V1 = ingat untuk melakukan sesuatu (tugas yang belum dikerjakan). Contoh: “Remember to lock the door.” = Ingat mengunci pintu.',
             'Remember + V-ing berarti mengingat peristiwa yang sudah terjadi. Contoh: “I remember bringing it yesterday.” = Aku ingat membawanya kemarin.',
             '“To bringing” mencampur to-infinitive dan gerund; tidak ada pola seperti itu setelah remember. Contoh: “look forward to bringing” (to di situ preposisi).',
             'Bentuk dasar tanpa to tidak dipakai setelah remember. Contoh: “Let him bring it.” (let + V1).'],
            'Remember / forget / regret + to V1 (belum dilakukan) vs + V-ing (sudah terjadi).'),
        mcq('We regret ___ you that your application has been unsuccessful.',
            ['to inform', 'informing', 'to informing', 'inform'],
            ['Benar. Regret + to V1 (formal) = dengan menyesal harus menyampaikan kabar buruk. Contoh: “We regret to announce a delay.” = Dengan menyesal kami umumkan adanya keterlambatan.',
             'Regret + V-ing = menyesali hal yang sudah dilakukan. Contoh: “I regret telling her.” = Aku menyesal telah memberi tahunya.',
             'To informing tidak berpola. Contoh: “We look forward to informing you.” (to di situ preposisi).',
             'Bentuk dasar tanpa to tidak dipakai setelah regret. Contoh: “We regret that we cannot inform you.”'],
            'Regret to inform/tell/announce = menyampaikan kabar buruk (formal); regret + V-ing = menyesali masa lalu.'),
        mcq('She is having her kitchen ___ next month.',
            ['redesigned', 'redesign', 'redesigning', 'to redesign'],
            ['Benar. Causative: have + objek + V3 = menyuruh atau membayar orang lain mengerjakannya. Contoh: “I had my hair cut yesterday.” = Rambutku dipotong kemarin.',
             'Have + objek + V1 (tanpa to) dipakai dengan orang sebagai objek (had the designer redesign it), bukan benda. Contoh: “She had the architect redesign it.” = Dia menyuruh arsitek merancang ulang.',
             'Redesigning (V-ing) tidak membentuk causative pasif. Contoh: “She is having trouble redesigning it.” (pola lain).',
             'To redesign tidak dipakai setelah objek benda pada have. Contoh: “She got him to redesign it.” (get + orang + to V1).'],
            'Have/get + benda + V3 = jasa yang dikerjakan orang lain atau hal yang menimpa kita.'),
        mcq('The longer the loan, ___ the total interest.',
            ['the higher', 'higher', 'the highest', 'more higher'],
            ['Benar. Pola the + comparative …, the + comparative …: kedua klausa memakai the. Contoh: “The sooner you start, the better.” = Makin cepat kamu mulai, makin baik.',
             'Tanpa the, pola “makin … makin …” tidak lengkap. Contoh: salah “the longer the loan, higher the interest”.',
             'Superlative (the highest) tidak dipakai dalam pola ini. Contoh: “The highest bill was in January.” = Tagihan tertinggi ada pada Januari.',
             '“More higher” adalah komparatif ganda yang salah; higher sudah komparatif. Contoh: “much higher”.'],
            'The + komparatif, the + komparatif. Jangan menambah more pada kata yang sudah berakhiran -er.'),
        mcq('I wish I ___ the tenancy agreement more carefully before I signed it.',
            ['had read', 'read', 'would read', 'have read'],
            ['Benar. Wish + past perfect = penyesalan tentang masa lalu. Contoh: “I wish I had saved more.” = Andai dulu aku menabung lebih banyak.',
             'Wish + past simple menyatakan keinginan bertentangan dengan keadaan sekarang, bukan masa lalu. Contoh: “I wish I lived nearer.” = Andai aku tinggal lebih dekat.',
             'Wish + would dipakai untuk keluhan terhadap orang lain, dan tidak untuk diri sendiri. Contoh: “I wish he would stop.” = Andai dia mau berhenti.',
             'Have read (present perfect) tidak dipakai setelah wish. Contoh: “I wish I had read it.” (past perfect).'],
            'Wish + had + V3 untuk penyesalan masa lalu; wish + past simple untuk keadaan sekarang.'),
        mcq('There are three hundred flats in the block, a third of ___ are vacant.',
            ['which', 'them', 'that', 'whom'],
            ['Benar. Quantifier + of which (benda) membuka klausa relatif non-defining: a third of which are vacant. Contoh: “She has ten books, most of which are novels.” = Dia punya sepuluh buku, kebanyakan novel.',
             'Them adalah pronomina objek, bukan kata relatif; ia tidak dapat menyambungkan dua klausa tanpa kata hubung. Contoh: “a third of them are vacant” (kalimat baru).',
             'That tidak bisa mengikuti preposisi of. Contoh: salah “a third of that are vacant”.',
             'Whom dipakai untuk orang, sedangkan flat adalah benda. Contoh: “Several tenants, most of whom were students, signed.” = Beberapa penyewa, kebanyakan mahasiswa, menandatangani.'],
            'Quantifier + of whom (orang) / of which (benda) setelah koma.'),
        mcq('A number of residents ___ complained about the noise, but the number of complaints ___ small.',
            ['have / is', 'has / is', 'have / are', 'has / are'],
            ['Benar. A number of + nomina jamak memakai kata kerja jamak (have); the number of memakai kata kerja tunggal (is) karena yang dibahas jumlahnya. Contoh: “A number of students are late; the number of absences is low.” = Sejumlah siswa terlambat; jumlah ketidakhadiran rendah.',
             'Has salah untuk a number of residents (jamak). Contoh: “A number of residents have left.”',
             'Are salah untuk the number of complaints (jumlah = tunggal). Contoh: “The number of complaints is small.”',
             'Kedua kata kerja salah: a number of → have, the number of → is. Contoh: “The number of visitors has risen.” = Jumlah pengunjung naik.'],
            'A number of + jamak → kata kerja jamak. The number of + jamak → kata kerja tunggal.'),
    ]

    def f(q, ans, show, e, tip, hint='2 sampai 5 kata'):
        return dict(q=q, ans=ans, show=show, e=e, hint=hint, tip=tip)
    fs = [
        f('I am sure the team worked late again last night. (MUST) → The team ___ late again last night.',
          ['must have worked', 'must have been working'], '<b>must have worked</b> (atau must have been working)',
          'Deduksi masa lampau: must have + V3. Contoh: “She must have missed the bus.” = Dia pasti ketinggalan bus.', 'must + have + V3.', '3 kata'),
        f('It was a mistake to ignore the warning signs. (SHOULD) → You ___ the warning signs.',
          ['should not have ignored', 'shouldn’t have ignored', 'shouldn\'t have ignored'], '<b>should not have ignored</b> (atau shouldn’t have ignored)',
          'Kritik atas tindakan lampau: should not (shouldn’t) have + V3. Contoh: “He shouldn’t have shouted.” = Seharusnya dia tidak berteriak.', 'should + not + have + V3.', '4 kata'),
        f('We will finish the project before June. (HAVE) → By June, we ___ the project.',
          ['will have finished'], '<b>will have finished</b>',
          'Future perfect: will have + V3 untuk hal yang selesai sebelum titik waktu di masa depan. Contoh: “By Friday, she will have left.” = Pada Jumat, dia sudah pergi.', 'will + have + V3.', '3 kata'),
        f('Although the pay was low, she accepted the job. (DESPITE) → ___ the low pay, she accepted the job.',
          ['despite', 'in spite of'], '<b>Despite</b> (atau In spite of)',
          'Despite / in spite of diikuti kata benda: Despite the low pay. Contoh: “Despite the delay, we arrived on time.” = Meski terlambat, kami tiba tepat waktu.', 'Despite + noun.', '1 sampai 3 kata'),
        f('A plumber fixed our boiler last week. (HAD) → We ___ fixed last week.',
          ['had our boiler'], '<b>had our boiler</b>',
          'Causative: have + objek + V3. Contoh: “I had my passport renewed.” = Paspor saya diperpanjang.', 'have + objek + V3.', '3 kata'),
        f('She does not own a house, and she is sorry about that now. (WISH) → She ___ a house.',
          ['wishes she owned', 'wishes she had', 'wishes that she owned', 'wishes that she had', 'wishes she had bought', 'wishes that she had bought'], '<b>wishes she owned</b> (kini) atau <b>wishes she had bought</b> (penyesalan lampau)',
          'Wish + past simple untuk keadaan sekarang yang tidak sesuai harapan. Contoh: “I wish I owned a car.” = Andai aku punya mobil.', 'wishes + subjek + past.', '3 sampai 4 kata'),
        f('Each of the tenants ___ a separate key.',
          ['has'], '<b>has</b>',
          'Each of + nomina jamak memakai kata kerja tunggal: Each of the tenants has. Contoh: “Each of the rooms has a window.” = Setiap kamar punya jendela.', 'Each → kata kerja tunggal.', '1 kata'),
        f('The tenants, ___ flat was damaged, were rehoused last winter.',
          ['whose'], '<b>whose</b>',
          'Whose menyatakan kepemilikan dan langsung diikuti kata benda: whose flat. Contoh: “A neighbour whose dog barks all night” = Tetangga yang anjingnya menggonggong semalaman.', 'kata relatif kepemilikan.', '1 kata'),
        f('A number of residents ___ complained about the plan.',
          ['have'], '<b>have</b>',
          'A number of + nomina jamak memakai kata kerja jamak. Contoh: “A number of flats have been sold.” = Sejumlah flat telah terjual.', 'jamak.', '1 kata'),
        f('Tired ___ she was, she answered every message.',
          ['as', 'though'], '<b>as</b> (atau though)',
          'Adjektiva + as/though + subjek + verb mengungkapkan konsesi dengan penekanan. Contoh: “Young as he was, he led the team.” = Meski muda, dia memimpin tim.', 'Adjective + as + subject + verb.', '1 kata'),
    ]
    return {'id': 'gram', 'label': '5 · Grammar', 'blocks': [
        {'t': 'mcq', 'title': 'Grammar: pilihan ganda (12 soal baru: modal perfects, future perfect, concessive clauses, gerund/infinitive, causative, perbandingan, wishes, klausa relatif, quantifiers)', 'instr': 'Pilih satu jawaban. Urutan opsi diacak.', 'qs': qs},
        {'t': 'fill', 'title': 'Grammar: key word transformation dan open cloze (10 soal)', 'instr': 'Soal 1 sampai 6: lengkapi kalimat kedua dengan kata kunci yang diberikan (2 sampai 5 kata, termasuk kata kunci). Soal 7 sampai 10: open cloze, satu kata. Skor dihitung otomatis. Bentuk kontraksi diterima.', 'qs': fs}]}


# ---------------------------------------------------------------- Writing
VOCAB_RE = (r'commute|burnout|sabbatical|overwhelmed|productivity|boundaries|detach|hybrid|isolation|workload|micromanage|resilient|clock off|work-life balance|'
            r'inflation|overdraft|mortgage|frugal|afford|instalment|deposit|budget|splurge|make ends meet|expenditure|disposable income|tuition|break even|bargain|'
            r'tenancy|eviction|skyrocket|vacant|suburb|sprawl|overcrowded|infrastructure|amenities|derelict|regeneration|lease|price[sd]? out|property ladder|roof over your head')

MODEL1 = ("Remote work has brought new life to small towns, but it has also created problems that nobody predicted. On the one hand, newcomers who can afford larger homes support local shops and schools. "
          "Despite these benefits, house prices have skyrocketed, which means that young people from the area are being priced out. On the other hand, it would be unfair to blame remote workers alone. "
          "Many of them must have believed that they were helping the community, whereas the real cause is a shortage of affordable homes. Councils should have built more houses years ago, and employers could help by funding local housing schemes. "
          "I wish governments would treat this as an urgent matter, since families whose roots go back generations deserve a place to live. It is high time that towns invested in infrastructure and homes together. "
          "In conclusion, although individuals can behave responsibly, it is councils and employers that must solve the problem, because only they have the power to change the rules.")


def writing():
    prompt1 = ('Remote work has allowed many people to move to small towns, but house prices there have risen sharply and local young people are being priced out. Some people say that employers and councils should solve the problem; others say that remote workers themselves should take responsibility. '
               'Discuss both views and give your own opinion. Write 150 to 200 words. Include at least one modal perfect (must / can’t / should / might have + V3), one concessive structure (although, despite, whereas, albeit, much as), '
               'one wish, would rather, or it’s high time structure, one relative clause with whose, which, or whom (for example, a third of which; the families whose …), and at least two words or phrases from this week’s vocabulary. Finish with a clear conclusion.')
    copy1 = ('Tingkat: B2 (Inggris, Evaluasi Sabtu 19 Desember 2026, Review 12)\nSoal: ' + prompt1 + '\n\nJawaban saya:\n{{ANSWER}}\n\n'
             'Tolong koreksi jawaban saya memakai kriteria content, communicative achievement, organisation, dan language. Urutkan: (1) taksiran sebagai rentang plus level CEFR (hanya perkiraan latihan), '
             '(2) 3 sampai 5 perbaikan berbentuk “kalimat saya → kalimat yang lebih baik” dengan alasan singkat, (3) satu paragraf contoh satu level di atas jawaban saya. '
             'Catat juga tiap kesalahan dengan tag kategori/subtipe (mis. grammar/verb-form) dan satu poin yang bisa diuji ulang.')
    modal = r'\b(must|can[’\']?t|cannot|couldn[’\']?t|could|might|may|should|shouldn[’\']?t|needn[’\']?t|ought\s+to)\s+(not\s+)?have\s+(been\s+)?\w+'
    checks1 = [
        dict(label='150 sampai 200 kata', kind='words', min=150, max=200),
        dict(label='8 sampai 18 kalimat', kind='sent', min=8, max=18),
        dict(label='Ada modal perfect (must / can’t / should / might have + V3)', kind='re', re=modal),
        dict(label='Ada struktur konsesi (although / despite / whereas / albeit / much as / even though)', kind='re', re=r'\b(although|though|despite|in spite of|whereas|albeit|much as|even though|while)\b'),
        dict(label='Ada wish / would rather / it’s (high) time / if only', kind='re', re=r'\bwish(es|ed)?\b|\bwould rather\b|\bit(?:[’\']s| is)\s+(?:high\s+|about\s+)?time\b|\bif only\b'),
        dict(label='Ada klausa relatif lanjut (, which / whose / whom / of which / of whom)', kind='re', re=r',\s*(which|whose|who|whom)\b|\b(of|to|for|with|by|from|in)\s+(whom|which)\b|\bwhose\b'),
        dict(label='Memakai minimal dua kata/frasa dari vocab pekan ini (commute, afford, skyrocket, price out, infrastructure, bargain …)', kind='re', re=r'(' + VOCAB_RE + r')[\s\S]*(' + VOCAB_RE + r')'),
        dict(label='Ada kata penghubung: on the one hand / on the other hand / however / in conclusion / first / second', kind='re', re=r'on the one hand|on the other hand|however|in conclusion|\bfirst\b|\bsecond\b|to sum up'),
        dict(label='Tiap kalimat diawali huruf kapital', kind='cap'),
        dict(label='Diakhiri tanda baca . ! ?', kind='end'),
    ]
    model1 = html.escape(MODEL1, quote=False) + '<br><span class="ir tr" lang="id">Ringkasan: kerja jarak jauh menghidupkan kota kecil tetapi menaikkan harga rumah dan menyingkirkan anak muda setempat. Pandangan 1: pendatang membantu toko dan sekolah. Pandangan 2: yang bertanggung jawab adalah dewan kota dan pemberi kerja, bukan individu semata. Opini: individu bisa bersikap bertanggung jawab, tetapi dewan dan pemberi kerja yang harus menyelesaikannya.</span>'
    rubric1 = ['Content (2): dua sudut pandang dibahas, opini jelas, semua poin soal tercakup, kesimpulan.',
               'Communicative achievement (1): register cukup formal, sikap konsisten, pembaca paham posisi penulis.',
               'Organisation (1): paragraf runtut, penghubung (on the one hand, on the other hand, in conclusion).',
               'Language (2): modal perfect dan konsesi dipakai tepat, wish dengan bentuk tense yang benar, klausa relatif (whose, which) berpunctuasi benar, kosakata pekan ini dipakai tepat.']
    sent_items = [
        dict(w='detach', ipa='/dɪˈtætʃ/', pos='verb', mean='melepaskan diri secara mental dari sesuatu (mis. pekerjaan)', ctx='Ceritakan bagaimana kamu melepaskan pikiran dari pekerjaan atau tugas setelah jam kerja.',
             re=r'detach(es|ed|ing|ment)?\b',
             model='After a stressful day at the office, I find it hard to detach from work, so I usually go for a long walk to clear my head.',
             tr='Setelah hari yang penuh tekanan di kantor, aku sulit melepaskan diri dari pekerjaan, jadi biasanya aku berjalan jauh untuk menjernihkan pikiran.',
             note='detach (oneself) from + hal. Kata benda: detachment. Detach juga berarti melepas bagian dari sesuatu (detach the cable).', err='Salah: “detach with work”. Benar: “detach from work”.'),
        dict(w='hybrid', ipa='/ˈhaɪ.brɪd/', pos='adjective / noun', mean='gabungan dua model, mis. sebagian hari di kantor dan sebagian dari rumah', ctx='Jelaskan model kerja (kantor dan rumah) yang menurutmu paling nyaman dan alasannya.',
             re=r'hybrid',
             model='I prefer a hybrid schedule, with three days in the office and two at home, because it gives me both company and quiet.',
             tr='Aku lebih suka jadwal hibrida, tiga hari di kantor dan dua hari di rumah, karena memberiku teman sekaligus ketenangan.',
             note='hybrid working / a hybrid model / hybrid meetings. Sebagai kata benda: a hybrid (campuran, mis. mobil hybrid).', err='Salah: “hybrid of working”. Benar: “hybrid working” atau “a hybrid working model”.'),
        dict(w='bargain', ipa='/ˈbɑːr.ɡɪn/', pos='noun', mean='barang yang dijual jauh di bawah harga wajar; kesepakatan', ctx='Ceritakan barang yang pernah kamu beli dengan harga jauh di bawah wajar.',
             re=r'bargain(s|ed|ing)?\b',
             model='I found a leather jacket in the winter sale for half its normal price, and it was such a bargain that I bought two.',
             tr='Aku menemukan jaket kulit di obral musim dingin dengan harga setengah dari biasanya, dan itu begitu murah sehingga aku membeli dua.',
             note='a bargain / get a bargain / bargain hunting. Kolokasi: a real bargain; “into the bargain” = sebagai tambahan.', err='Salah: “It was a very bargain.” Benar: “It was a real bargain.”'),
        dict(w='amenities', ipa='/əˈmen.ə.tiz/', pos='noun (plural)', mean='fasilitas pendukung di suatu tempat (taman, toko, sekolah)', ctx='Katakan fasilitas apa saja yang kamu cari di lingkungan tempat tinggal.',
             re=r'amenit(y|ies)\b',
             model='When I look for a flat, I always check whether the neighbourhood has basic amenities such as a supermarket, a park and a clinic.',
             tr='Ketika mencari flat, aku selalu memeriksa apakah lingkungannya punya fasilitas dasar seperti supermarket, taman, dan klinik.',
             note='local amenities / basic amenities; hampir selalu jamak dan diikuti kata kerja jamak (the amenities are).', err='Salah: “an amenities”. Benar: “amenities” atau “an amenity” (satu fasilitas).'),
        dict(w='on the property ladder', ipa='/ɑːn ðə ˈprɑː.pɚ.ti ˈlæd.ɚ/', pos='idiom', mean='mulai memiliki properti, yaitu membeli rumah pertama', ctx='Jelaskan mengapa anak muda sulit membeli rumah pertama di kota besar.',
             re=r'property\s+ladder',
             model='Because of high deposits and rising prices, many young people in big cities cannot get on the property ladder before their thirties.',
             tr='Karena uang muka tinggi dan harga naik, banyak anak muda di kota besar tak bisa membeli rumah pertama sebelum usia tiga puluhan.',
             note='get / step onto the property ladder; be on the property ladder. Pola yang sama: move up the property ladder (pindah ke rumah lebih besar).', err='Salah: “climb the ladder of property”. Benar: “get on the property ladder”.'),
    ]
    sent5 = dict(t='sent5', title='5 soal: buat kalimat dari vocab pekan ini (Vocab 23, 27, 31)', level='B2+ (Inggris): satu kalimat lengkap per soal, minimal 10 kata',
                 instr='Pilih bebas isi kalimatmu sesuai konteks. Tulis SATU kalimat dalam bahasa Inggris yang memakai kata target; boleh juga memakai pola grammar pekan ini (modal perfects, concessive clauses, wishes, relative clauses). Centang otomatis hanya memeriksa hal yang bisa dihitung.',
                 items=sent_items,
                 copy_head='Level: B2+ (Inggris, Fase 1)\nKelas: Evaluasi Sabtu 19 Desember 2026 (Review 12)\nBagian: 5 kalimat dari vocab pekan ini (Vocab 23, 27, 31)',
                 copy_tail='Tolong koreksi tiap kalimat saya: tunjukkan kesalahan beserta alasannya dalam bahasa Indonesia santai, beri versi perbaikan, beri skor per kriteria (pemakaian kata target, grammar, kolokasi dan kewajaran, level B2+), lalu tulis 3 catatan prioritas untuk saya perbaiki.')
    blocks_ = [
        dict(t='writing', title='Writing: Who should solve the problems of remote work and rising house prices?', level='B2: opini 150 sampai 200 kata', prompt=prompt1,
             placeholder='Contoh awal: Remote work has brought new life to small towns, but …', checks=checks1, model=model1, rubric=rubric1, copy=copy1),
        sent5]
    return {'id': 'writing', 'label': '6 · Writing', 'blocks': blocks_}, len(MODEL1.split())


# ---------------------------------------------------------------- Email
NOCONTR = r"^(?![\s\S]*(n['’]t\b|\bI['’](m|ve|d|ll)\b|\b(it|that|there|here)['’]s\b|\bwon['’]t\b|\bcan['’]t\b))[\s\S]+$"
CLOSING = r"(yours\s+(sincerely|faithfully)|kind\s+regards|best\s+regards|best\s+wishes|with\s+best\s+wishes|respectfully|sincerely)"

REKAP = ('<h3 lang="id">Email Writing (academic English, B1 sampai C2): supervisor dan editor jurnal</h3>'
         '<p class="instr" lang="id">Section ini boleh berlevel B1 sampai C2 (pengecualian dari aturan B2 minimal). Topik pekan ini: meminta memindahkan pertemuan bimbingan ke daring karena mogok kereta (B1 sampai B2), dan meminta perpanjangan revisi naskah plus klarifikasi komentar reviewer kepada editor jurnal (C1 sampai C2). Pelajari rekap di bawah, kerjakan pilihan ganda, lalu tulis dua email.</p>'
         '<div class="tw"><table><thead><tr><th>Bagian</th><th>Isi</th><th>Contoh</th></tr></thead><tbody>'
         '<tr><td><b>Subject</b></td><td>Spesifik, 4 sampai 9 kata: urusan + hal yang diminta.</td><td>Request to hold Thursday’s meeting online</td></tr>'
         '<tr><td><b>Salutation</b></td><td>Dear + gelar + nama belakang.</td><td>Dear Dr Patel,</td></tr>'
         '<tr><td><b>Opening</b></td><td>Tujuan di kalimat pertama.</td><td>I am writing to ask whether we could hold our meeting by video call.</td></tr>'
         '<tr><td><b>Body</b></td><td>Alasan, permintaan, alternatif, lampiran.</td><td>The rail union has announced a strike, so I cannot travel on Thursday.</td></tr>'
         '<tr><td><b>Closing</b></td><td>Terima kasih dan harapan balasan.</td><td>Thank you for your understanding. I look forward to hearing from you.</td></tr>'
         '<tr><td><b>Sign-off</b></td><td>Nama diketahui: Kind regards / Yours sincerely.</td><td>Kind regards,<br>Dina Putri</td></tr>'
         '</tbody></table></div>')
TANGGA = ('<h3 lang="id">Satu pesan, empat level: memindahkan pertemuan ke daring</h3>'
          '<div class="tw"><table><thead><tr><th>Level</th><th>Kalimat permintaan</th><th>Yang berubah</th></tr></thead><tbody>'
          '<tr><td><b>B1</b></td><td>There is a train strike on Thursday. Can we have the meeting online?</td><td><span lang="id">Kalimat pendek dan langsung.</span></td></tr>'
          '<tr><td><b>B2</b></td><td>I am afraid that there is a train strike on Thursday, so I would like to ask whether we could meet by video call instead.</td><td><span lang="id">I am afraid that, so, would like to ask whether.</span></td></tr>'
          '<tr><td><b>C1</b></td><td>As a rail strike has been announced for Thursday, I would be grateful if we could hold our meeting online, should that be convenient for you.</td><td><span lang="id">As + alasan, would be grateful if, should that be convenient.</span></td></tr>'
          '<tr><td><b>C2</b></td><td>In view of the industrial action planned for Thursday, I should be most obliged if you would consider conducting our meeting remotely, an arrangement I would, of course, be glad to adapt to your diary.</td><td><span lang="id">In view of, should be most obliged, an arrangement I would … be glad to.</span></td></tr>'
          '</tbody></table></div><p class="note" lang="id">Sehari-hari (ke teman satu kelompok): <i>Trains are off on Thursday, can we do it on Zoom?</i> Untuk dosen, pakai bentuk B2 atau lebih formal, tanpa kontraksi.</p>')
FRASA = ('<h3 lang="id">Frasa berguna per fungsi (supervisor dan editor jurnal)</h3>'
         '<div class="tw"><table><thead><tr><th>Fungsi</th><th>B1 sampai B2</th><th>C1 sampai C2</th><th>Sehari-hari</th></tr></thead><tbody>'
         '<tr><td>Meminta</td><td>Could we meet online instead?</td><td>I should like to enquire whether it might be possible to meet remotely.</td><td>Can we just do it online?</td></tr>'
         '<tr><td>Menjelaskan alasan</td><td>The trains are on strike, so I cannot come.</td><td>Owing to the planned industrial action, I will be unable to travel to campus.</td><td>The trains are off, so I’m stuck.</td></tr>'
         '<tr><td>Meminta perpanjangan</td><td>Could I have two more weeks for the revision?</td><td>I would be most grateful if the deadline for the revised manuscript could be extended by three weeks.</td><td>Can I get a bit longer?</td></tr>'
         '<tr><td>Meminta klarifikasi</td><td>I did not understand the second comment. Could you explain it?</td><td>I should be grateful if you could clarify the intention behind the second reviewer’s comment.</td><td>What did the reviewer mean?</td></tr>'
         '<tr><td>Menutup</td><td>Thank you for your help. I look forward to your reply.</td><td>Thank you for considering my request; I would be happy to supply any further information.</td><td>Thanks a lot!</td></tr>'
         '</tbody></table></div>')

EMAIL_MCQ = [
    mcq('Which subject line is the most suitable for an email to your supervisor?',
        ['Request to hold Thursday’s meeting online', 'URGENT!!! READ NOW', 'Hi', 'About that thing we talked about'],
        ['Benar. Spesifik, singkat, dan menyebut urusan serta permintaannya. Contoh: “Question about chapter two draft”.',
         'Huruf kapital dan tanda seru terlihat panik dan tidak profesional. Contoh benar: “Request for feedback on chapter two”.',
         'Terlalu singkat; penerima tak tahu isinya. Contoh benar: “Question about Thursday’s meeting”.',
         'Terlalu samar. Contoh benar: “Follow-up on our discussion of 12 December”.'],
        'Subject: urusan + hal yang diminta dalam 4 sampai 9 kata.'),
    mcq('Which sentence is the most appropriate in a formal email to a lecturer?',
        ['I would be grateful if we could meet online on Thursday.', 'Can we do it on Zoom Thursday? Thanks.', 'We gotta meet online, the trains are off.', 'I’m not coming on Thursday, so do it online.'],
        ['Benar. Tentatif, sopan, dan tanpa kontraksi. Contoh: “I was wondering whether it might be possible to meet online.”',
         'Terlalu singkat dan santai untuk email resmi. Contoh benar: “Could we hold the meeting online on Thursday?”',
         'Gotta dan frasa the trains are off terlalu informal. Contoh benar: “The trains will be on strike.”',
         'Menuntut dan memakai kontraksi (I’m). Contoh benar: “I will be unable to attend in person.”'],
        'Gunakan would be grateful if / could we / I was wondering whether untuk permintaan sopan.'),
    mcq('You do not know the name of the person who will read your enquiry to a university office. How should you open and close?',
        ['Dear Sir or Madam, … Yours faithfully,', 'Dear Dr Patel, … Yours faithfully,', 'Hi there, … Cheers,', 'To whom, … Best,'],
        ['Benar. Penerima tak dikenal: Dear Sir or Madam … Yours faithfully. Contoh: “Dear Ms Lee, … Yours sincerely,” bila nama diketahui.',
         'Dr Patel dikenal namanya, jadi penutup yang tepat Yours sincerely atau Kind regards, dan lagi pula ia bukan penerima di sini. Contoh: “Dear Dr Patel, … Kind regards,”.',
         'Terlalu santai untuk korespondensi resmi. Contoh benar: “Dear Sir or Madam,”.',
         '“To whom” tidak lengkap. Contoh benar: “To whom it may concern,”.'],
        'Dear Sir or Madam → Yours faithfully; Dear + nama → Yours sincerely / Kind regards.'),
    mcq('You ask a journal editor for more time. Which sentence gives the reason most professionally?',
        ['The second reviewer has asked for an extra analysis, for which I need data that will only be available on 7 January.', 'I was too busy over Christmas to finish.', 'The reviewers were unreasonable, so I need more time.', 'I just do not feel like rushing it.'],
        ['Benar. Alasan faktual dan akademik, dengan tanggal yang jelas. Contoh: “The analysis requires data that I can only collect in January.”',
         'Terdengar seperti alasan pribadi dan tidak menunjukkan komitmen. Contoh benar: “Owing to a heavy teaching load, I need two more weeks.”',
         'Menyalahkan reviewer tidak sopan dan merusak hubungan. Contoh benar: “I would appreciate more time to address the second comment.”',
         'Tidak profesional dan tidak memberi alasan akademik. Contoh benar: “I would prefer to submit a thorough revision.”'],
        'Alasan di email akademik: faktual, spesifik, dan terkait pekerjaan.'),
    mcq('Which is the best way to end an email in which you make a request?',
        ['Thank you for considering my request; I would be happy to supply any further information.', 'Reply ASAP.', 'Hope you say yes lol.', 'Bye.'],
        ['Benar. Berterima kasih dan menawarkan informasi tambahan. Contoh: “I look forward to hearing from you.”',
         'ASAP terdengar menuntut. Contoh benar: “I would be grateful for a reply at your earliest convenience.”',
         'Lol terlalu santai. Contoh benar: “I hope that this is possible.”',
         'Terlalu singkat dan tidak berterima kasih. Contoh benar: “Thank you for your time.”'],
        'Penutup: terima kasih + tawaran informasi tambahan + harapan balasan.'),
    mcq('Which pair shows the same request at B1 and at C1 level?',
        ['B1: Can I have more time? C1: I would be most grateful if the deadline could be extended.', 'B1: I would be most grateful if the deadline could be extended. C1: Can I have more time?', 'B1: Give me more time. C1: Give me more time, please.', 'B1: Could you please extend it? C1: Extend it.'],
        ['Benar. Level meningkat dengan struktur tentatif dan pasif (would be grateful if … could be extended). Contoh C1 lain: “I should be obliged if you would consider an extension.”',
         'Urutannya terbalik: kalimat pertama itu sudah formal, kalimat kedua lebih sederhana. Contoh: B1 “Can I have more time?”.',
         'Kedua kalimat sama-sama memerintah; tambahan please tidak mengubah level. Contoh C1: “I would appreciate it if you would extend the deadline.”',
         'Kalimat kedua justru menjadi perintah singkat. Contoh B1 yang sopan: “Could you please extend it?”.'],
        'Naik level: dari kalimat langsung ke struktur tentatif, pasif, dan frasa formal.'),
]

W1 = dict(
    title='Writing 1: Email to your supervisor (B1 sampai B2)', level='B1–B2: email 100 sampai 140 kata',
    prompt='A rail strike is planned on the day of your supervision meeting with Dr Patel, so you cannot travel to campus. Write an email to Dr Patel. Write 100 to 140 words. Include a subject line, the reason, a polite request to hold the meeting by video call, two alternative times in case Thursday is not possible, a mention of an attachment (a two-page progress summary), and a closing.',
    placeholder='Subject: …\n\nDear Dr Patel,\n\n…',
    checks=[
        dict(label='100 sampai 140 kata', kind='words', min=100, max=140),
        dict(label='6 sampai 14 kalimat', kind='sent', min=6, max=14),
        dict(label='Ada baris Subject:', kind='re', re=r'subject\s*:'),
        dict(label='Salam: Dear Dr Patel', kind='re', re=r'dear\s+(dr|professor|prof|ms|mr)\b'),
        dict(label='Permintaan sopan (would be grateful / could we / would it be possible / I was wondering)', kind='re', re=r'would it be possible|i would be (very |most )?grateful|could (we|i)\b|i was wondering (if|whether)|would you mind|i would appreciate|i would like to ask'),
        dict(label='Menyebut alasan (strike / train / travel / campus)', kind='re', re=r'strike|train|rail|travel|campus'),
        dict(label='Menyebut video call atau online', kind='re', re=r'video call|online|remote|zoom|teams'),
        dict(label='Dua waktu alternatif (hari + or / either)', kind='re', re=r'(?=[\s\S]*\b(monday|tuesday|wednesday|thursday|friday)\b)(?=[\s\S]*\b(or|either|alternatively)\b)'),
        dict(label='Menyebut lampiran (attach / attached / enclosed)', kind='re', re=r'attach|enclos'),
        dict(label='Penutup: Kind regards / Yours sincerely', kind='re', re=CLOSING),
        dict(label='Tanpa kontraksi (formal): tidak ada I’m, don’t, can’t, it’s', kind='re', re=NOCONTR),
        dict(label='Tiap kalimat diawali huruf kapital', kind='cap'),
    ],
    model=('Subject: Request to move Thursday’s supervision meeting online<br><br>Dear Dr Patel,<br><br>'
           'I am writing about our supervision meeting, which is scheduled for Thursday at ten o’clock. Unfortunately, the rail union has announced a strike on that day, so I will not be able to travel to the campus. '
           'For this reason, I would be very grateful if we could hold the meeting by video call instead.<br><br>'
           'If Thursday does not suit you online, would Friday morning or Monday afternoon be possible? I have attached a two-page summary of my progress so far, together with the questions that I would like to discuss, so that we can use the time efficiently.<br><br>'
           'Thank you for your understanding. I look forward to hearing from you.<br><br>Kind regards,<br>Dina Putri'),
    rubric=['Content (2): subject, alasan, permintaan daring, dua waktu alternatif, lampiran, dan penutup.', 'Communicative achievement (1): register formal, sopan, tanpa kontraksi.', 'Organisation (1): salam, tujuan, alasan, alternatif, lampiran, penutup.', 'Language (2): would be grateful, could we, unfortunately; ejaan dan tanda baca benar.'],
)

W2 = dict(
    title='Writing 2: Email to a journal editor (C1 sampai C2)', level='C1–C2: email 180 sampai 230 kata',
    prompt='You have received reviewers’ comments on your manuscript. You need a short extension for the revision and clarification of two contradictory comments. Write an email of 180 to 230 words to the editor, Professor Ito. Thank the editor, ask tentatively for an extension of three weeks (explain the reason), propose a timeline, ask for clarification about the reviewers’ contradictory views on the sample size (use at least one concessive structure: although, whereas, albeit, or much as), offer a detailed response letter, apologise for the inconvenience, and thank the editor for considering your request.',
    placeholder='Subject: …\n\nDear Professor Ito,\n\n…',
    checks=[
        dict(label='180 sampai 230 kata', kind='words', min=180, max=230),
        dict(label='8 sampai 18 kalimat', kind='sent', min=8, max=18),
        dict(label='Ada baris Subject:', kind='re', re=r'subject\s*:'),
        dict(label='Salam: Dear Professor Ito', kind='re', re=r'dear\s+(professor|prof|dr)\b'),
        dict(label='Permintaan tentatif (would it be possible / it might be possible / I should be grateful / I would be most grateful)', kind='re', re=r'would it be possible|might it be possible|it might be possible|i would (therefore )?be (very |most |extremely )?grateful|i should be (very |most )?grateful|i was wondering (if|whether)|i should like to (enquire|ask)'),
        dict(label='Menyebut perpanjangan (extend / extension / deadline)', kind='re', re=r'extend|extension|deadline'),
        dict(label='Menyebut reviewer dan sample size', kind='re', re=r'(?=[\s\S]*reviewer)(?=[\s\S]*(sample|size))'),
        dict(label='Ada jadwal usulan (by / within / on + tanggal atau minggu)', kind='re', re=r'\bby\s+\d|\bby\s+(the\s+)?(end|next)|\bwithin\b|\b\d{1,2}\s+(january|february|march)\b|\bweeks?\b'),
        dict(label='Ada struktur konsesi (although / whereas / albeit / much as / while)', kind='re', re=r'\b(although|though|whereas|albeit|much as|even though|while)\b'),
        dict(label='Menawarkan response letter dan meminta maaf (response letter / apologise / inconvenience)', kind='re', re=r'(?=[\s\S]*(response|letter))(?=[\s\S]*(apologi[sz]e|inconvenien|regret))'),
        dict(label='Penutup: Yours sincerely / Kind regards', kind='re', re=CLOSING),
        dict(label='Tanpa kontraksi (formal)', kind='re', re=NOCONTR),
        dict(label='Tiap kalimat diawali huruf kapital', kind='cap'),
    ],
    model=('Subject: Request for a short extension and clarification – revised manuscript<br><br>Dear Professor Ito,<br><br>'
           'Thank you for sending the reviewers’ comments on my manuscript, which I found both fair and constructive. I am writing to ask whether it might be possible to extend the deadline for the revised version by three weeks, from 15 January to 5 February.<br><br>'
           'Although I have already addressed most of the comments, the second reviewer has asked for an additional analysis, which requires data that I can only obtain from the university archive after it reopens on 7 January. '
           'I would, of course, prefer to submit a thorough revision rather than a rushed one. By 22 January, I would be able to send you the new analysis, so that you could see the progress before the final version arrives.<br><br>'
           'I should also be grateful if you could clarify one point. The first reviewer suggests that the sample size is too small, whereas the second considers it adequate. Would you advise me which view should take priority?<br><br>'
           'I would be glad to provide a detailed response letter, and I apologise for any inconvenience that the delay may cause. Thank you very much for considering my request.<br><br>Yours sincerely,<br>Dina Putri'),
    rubric=['Content (2): terima kasih, permintaan perpanjangan beralasan, jadwal, klarifikasi komentar reviewer, response letter, permintaan maaf, dan terima kasih.', 'Communicative achievement (1): register akademik-formal, tentatif, sopan, tidak mendesak.', 'Organisation (1): paragraf runtut dengan penghubung formal (although, whereas, so that).', 'Language (2): hedging (it might be possible, I should be grateful), variasi struktur, tanpa kontraksi.'],
)


def email():
    def wcopy(W, lvl):
        return ('Level: %s (Inggris, section Email Writing)\nKelas: Evaluasi Sabtu 19 Desember 2026 (Review 12)\nSoal: %s\n\nMy answer:\n{{ANSWER}}\n\n'
                'Tolong koreksi email saya: taksir sebagai rentang plus level CEFR, beri skor per kriteria (content, communicative achievement, organisation, language), tunjukkan 3 sampai 5 perbaikan dalam bentuk “kalimat saya → kalimat lebih baik” dengan alasan dalam bahasa Indonesia santai, periksa juga subject line, salam, penutup, dan register (hindari kontraksi), lalu beri satu paragraf contoh satu level di atasnya.') % (lvl, W['prompt'])

    def wb(W, lvl):
        return dict(t='writing', title=W['title'], level=W['level'], prompt=W['prompt'], placeholder=W['placeholder'], checks=W['checks'], model=W['model'], rubric=W['rubric'], copy=wcopy(W, lvl))
    return {'id': 'email', 'label': '7 · Email', 'blocks': [
        {'t': 'html', 'html': REKAP + TANGGA + FRASA},
        {'t': 'mcq', 'title': 'Email: pilihan ganda register dan frasa (6 soal)', 'instr': 'Pilih satu jawaban. Pembahasan muncul setelah menjawab.', 'qs': EMAIL_MCQ},
        wb(W1, 'B1-B2'), wb(W2, 'C1-C2')]}, len(re_strip(W1['model']).split()), len(re_strip(W2['model']).split())


def re_strip(s):
    import re
    return re.sub(r'<br>', ' ', s)
