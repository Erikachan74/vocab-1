"""Bagian Grammar, Writing (esai dan 5 kalimat vocab), dan Email untuk review-16."""
import html
from en1226_lib import *


# ---------------------------------------------------------------- Grammar
def grammar():
    qs = [
        mcq('The council published the full energy data ___ residents could check the figures for themselves.',
            ['so that', 'in order to', 'so as to', 'despite'],
            ['Benar. Subjek klausa kedua (residents) berbeda dari subjek pertama (the council), jadi tujuan dinyatakan dengan so that + subjek + modal (could). Contoh: “She left early so that she could catch the train.” = Dia berangkat awal agar bisa mengejar kereta.',
             'In order to + V1 hanya dipakai bila subjeknya sama; di sini “residents could” membawa subjek baru. Contoh: “She left early in order to catch the train.” = Dia berangkat awal untuk mengejar kereta.',
             'So as to + V1 juga hanya untuk subjek yang sama. Contoh: “He whispered so as not to wake the baby.” = Dia berbisik agar tidak membangunkan bayi.',
             'Despite menyatakan kontras dan diikuti nomina atau V-ing, bukan tujuan. Contoh: “Despite the cost, they bought it.” = Meski mahal, mereka membelinya.'],
            'Tujuan: subjek sama → to / in order to / so as to + V1; subjek berbeda → so that / in order that + subjek + modal.'),
        mcq('Energy prices rose ___ that thousands of households could no longer pay their bills.',
            ['so steeply', 'such steeply', 'such steep', 'too steeply'],
            ['Benar. So + adverbia (steeply) + that menyatakan akibat. Contoh: “She spoke so quickly that nobody understood her.” = Dia bicara begitu cepat sampai tak ada yang paham.',
             'Such tidak dipakai di depan adverbia; such diikuti nomina (such a steep rise). Contoh: “It was such a steep rise that …” = Itu kenaikan yang begitu tajam sehingga ….',
             '“Such steep” harus diikuti nomina (such steep prices), padahal di sini kata kerja “rose” butuh adverbia. Contoh: “Such steep prices shocked everyone.” = Harga yang begitu tinggi mengejutkan semua orang.',
             'Too + adverbia butuh to + V1 (too steeply to …), bukan that. Contoh: “It rose too steeply to ignore.” = Naiknya terlalu tajam untuk diabaikan.'],
            'so + adjektiva/adverbia + that; such + (a/an) + (adjektiva) + nomina + that.'),
        mcq('___ heat pumps are expensive to install, demand for them keeps growing.',
            ['Although', 'Despite', 'In spite of', 'However'],
            ['Benar. Although diikuti klausa lengkap (heat pumps are expensive) dan menyatakan kontras dalam satu kalimat. Contoh: “Although it was raining, we went out.” = Meski hujan, kami pergi keluar.',
             'Despite diikuti nomina atau V-ing, bukan klausa lengkap. Contoh: “Despite the high price, demand keeps growing.” = Meski harganya tinggi, permintaan terus naik.',
             'In spite of juga diikuti nomina atau V-ing. Contoh: “In spite of being expensive, they sell well.” = Meski mahal, produk itu laku.',
             'However adalah adverbia penghubung antarkalimat, ditulis di awal kalimat baru dengan koma. Contoh: “Heat pumps are expensive. However, demand keeps growing.” = Pompa panas mahal. Namun, permintaan terus naik.'],
            'Although / even though + klausa; despite / in spite of + nomina atau V-ing; however = antarkalimat.'),
        mcq('By the time the new law takes effect in 2030, most households ___ their gas boilers.',
            ['will have replaced', 'replaced', 'are replacing', 'would have replaced'],
            ['Benar. Future perfect (will have + V3) untuk hal yang sudah selesai sebelum titik waktu di masa depan (2030). Contoh: “By next year, she will have finished her degree.” = Pada tahun depan, dia sudah menyelesaikan gelarnya.',
             'Past simple (replaced) menunjuk masa lampau, padahal hukumnya baru berlaku 2030. Contoh: “They replaced the boiler last year.” = Mereka mengganti boiler tahun lalu.',
             'Present continuous menyatakan proses yang sedang berjalan, bukan tuntas pada 2030. Contoh: “They are replacing the boiler this week.” = Mereka sedang mengganti boiler minggu ini.',
             'Would have + V3 untuk masa lampau yang tidak terjadi (pengandaian). Contoh: “If I had known, I would have replaced it.” = Andai aku tahu, aku sudah menggantinya.'],
            '“By the time + titik waktu depan” memicu future perfect: will have + V3.'),
        mcq('There has been a significant ___ the number of electric cars on the road since 2020.',
            ['rise in', 'rise of', 'raise in', 'rising of'],
            ['Benar. Nominalisasi: a rise in + hal yang naik (a rise in prices, a rise in the number of …). Contoh: “a sharp rise in emissions” = kenaikan tajam emisi.',
             '“Rise of” tidak dipakai untuk menyatakan hal yang naik; rise of lazim untuk kebangkitan (the rise of populism). Contoh: “the rise of the internet” = bangkitnya internet.',
             'Raise adalah kata kerja (menaikkan sesuatu), bukan kata benda “kenaikan” seperti rise. Contoh: “They raised prices.” = Mereka menaikkan harga.',
             '“Rising of” tidak lazim. Contoh yang benar: “the rising cost of energy”.'],
            'Nomina + in: a rise / increase / fall / reduction / shift in + hal yang berubah.'),
        mcq('When the inspector arrived, the students ___ the experiment for two hours, so the results were nearly ready.',
            ['had been doing', 'were doing', 'did', 'have been doing'],
            ['Benar. Past perfect continuous (had been + V-ing) menekankan lamanya proses sebelum titik masa lampau (kedatangan inspektur). Contoh: “She had been working for ten years before she enrolled.” = Dia sudah bekerja sepuluh tahun sebelum mendaftar.',
             'Past continuous hanya menggambarkan latar saat itu, tanpa menekankan durasi sebelumnya. Contoh: “While the inspector was arriving, the students were working.” = Ketika inspektur datang, para siswa sedang bekerja.',
             'Past simple menyiratkan kejadian singkat dan tidak cocok dengan “for two hours” sebelum titik lampau. Contoh: “They did the experiment yesterday.” = Mereka melakukan eksperimen kemarin.',
             'Present perfect continuous menghubungkan masa lalu dengan sekarang, padahal konteksnya lampau. Contoh: “They have been doing it since nine.” = Mereka sudah mengerjakannya sejak jam sembilan.'],
            'Proses panjang yang berlangsung sampai titik di masa lampau: had been + V-ing.'),
        mcq('After a year of night shifts, I ___ getting up at five, so the early starts no longer bother me.',
            ['am used to', 'used to', 'would', 'use to'],
            ['Benar. Be used to + V-ing = sudah terbiasa. Contoh: “She is used to living alone.” = Dia sudah terbiasa tinggal sendirian.',
             'Used to + V1 menyatakan kebiasaan masa lalu yang sudah berhenti, dan setelahnya kata kerja dasar, bukan getting. Contoh: “I used to get up at six.” = Dulu aku bangun jam enam.',
             'Would + V1 untuk kebiasaan lampau dan tidak diikuti V-ing. Contoh: “Every morning we would walk to school.” = Tiap pagi kami biasa berjalan ke sekolah.',
             '“Use to” tanpa d hanya muncul dalam bentuk negatif dan tanya (didn’t use to). Contoh: “Did you use to live here?” = Dulu kamu tinggal di sini?'],
            'Be/get used to + V-ing (terbiasa); used to + V1 (dulu).'),
        mcq('The report recommends that every secondary school ___ a vocational pathway alongside the academic one.',
            ['offer', 'offers', 'offered', 'to offer'],
            ['Benar. Setelah recommend / suggest / insist / demand + that, dipakai bentuk dasar kata kerja (subjunctive), tanpa -s: that every school offer. Contoh: “She suggested that he apply for the scholarship.” = Dia menyarankan agar ia melamar beasiswa.',
             'Offers (dengan -s) tidak dipakai dalam pola ini; setelah recommend that kata kerja tetap bentuk dasar (atau should offer), walaupun subjeknya tunggal. Contoh: “We recommend that it be approved.” = Kami merekomendasikan agar itu disetujui.',
             'Past simple tidak dipakai setelah recommend that. Contoh: “It’s time we offered more.” = Sudah waktunya kita menawarkan lebih banyak (pola lain: it’s time + past).',
             'Recommend that tidak diikuti to + V1. Contoh: “She recommended me to apply” (pola lain: recommend + objek + to).'],
            'suggest / recommend / insist / demand + that + subjek + (should) + V1 (bentuk dasar).'),
        mcq('It’s high time the government ___ more money in adult education.',
            ['invested', 'invests', 'will invest', 'invest'],
            ['Benar. It’s (high) time + subjek + past simple untuk keadaan sekarang yang seharusnya sudah berubah. Contoh: “It’s high time we left.” = Sudah saatnya kita pergi.',
             'Present simple tidak dipakai setelah it’s high time. Contoh: “The government invests every year.” = Pemerintah berinvestasi tiap tahun (fakta rutin, bukan kritik).',
             'Will invest tidak dipakai di pola ini. Contoh: “The government will invest next year.” = Pemerintah akan berinvestasi tahun depan.',
             'Bentuk dasar muncul setelah it’s time to … atau subjunctive formal, bukan di sini. Contoh: “It’s time to invest.” = Sudah waktunya berinvestasi.'],
            'It’s (high / about) time + subjek + past simple = seharusnya sudah dilakukan.'),
        mcq('Which sentence is correct?',
            ['The uninsured often delay seeking treatment because of the cost.', 'An uninsured often delay seeking treatment because of the cost.', 'The uninsureds often delay seeking treatment because of the cost.', 'Uninsured is often delaying seeking treatment because of the cost.'],
            ['Benar. The + adjektiva mengacu ke kelompok orang dan memakai kata kerja jamak: the uninsured … delay. Contoh: “The poor are less likely to see a dentist.” = Orang miskin lebih jarang ke dokter gigi.',
             'An uninsured bukan bentuk yang lazim untuk satu orang; pakai nomina: an uninsured patient. Contoh: “an elderly man”.',
             'Adjektiva yang dipakai sebagai kelompok tidak diberi -s. Contoh: “the sick”, bukan “the sicks”.',
             'Kelompok ini membutuhkan the dan kata kerja jamak, bukan tunggal. Contoh: “The homeless are given free meals.” = Para tunawisma diberi makan gratis.'],
            'the + adjektiva (the elderly, the sick, the uninsured) = kelompok orang → kata kerja jamak, tanpa -s.'),
        mcq('You ___ show your ID to enter the clinic, but you can do so if you would like a record of your visit.',
            ['don’t have to', 'mustn’t', 'must', 'shouldn’t'],
            ['Benar. Don’t have to = tidak wajib (boleh melakukan atau tidak). Contoh: “You don’t have to wear a mask, but you can.” = Kamu tak wajib memakai masker, tetapi boleh.',
             'Mustn’t = dilarang. Kalimat berikutnya justru membolehkan. Contoh: “You mustn’t smoke in the ward.” = Dilarang merokok di bangsal.',
             'Must = wajib. Bertentangan dengan “but you can do so if you would like”. Contoh: “You must register first.” = Kamu wajib mendaftar dulu.',
             'Shouldn’t = sebaiknya jangan. Contoh: “You shouldn’t skip breakfast.” = Sebaiknya jangan lewatkan sarapan.'],
            'Mustn’t = larangan; don’t have to / needn’t = tidak wajib. Ini perbedaan yang paling sering diuji.'),
        mcq('The report does not explain ___ the waiting lists have grown so quickly.',
            ['why', 'why have', 'why do', 'that why'],
            ['Benar. Dalam pertanyaan tidak langsung urutan kata mengikuti kalimat biasa (why + subjek + kata kerja): why the waiting lists have grown. Contoh: “I wonder why the train is late.” = Aku heran kenapa keretanya terlambat.',
             '“Why have” memakai urutan pertanyaan langsung (kata kerja bantu sebelum subjek), yang salah dalam klausa nomina. Contoh: “Why have the lists grown?” (pertanyaan langsung).',
             '“Why do” juga urutan pertanyaan langsung, dan do tidak diperlukan. Contoh: “Why do lists grow?” (pertanyaan langsung).',
             '“That why” tidak berterima; that dan why tidak dipakai bersama. Contoh: “The report says that waiting lists have grown.” = Laporan menyatakan bahwa daftar tunggu bertambah.'],
            'Pertanyaan tidak langsung: kata tanya + subjek + kata kerja (tanpa do/does dan tanpa inversi).'),
    ]

    def f(q, ans, show, e, tip, hint='2 sampai 5 kata'):
        return dict(q=q, ans=ans, show=show, e=e, hint=hint, tip=tip)
    fs = [
        f('We installed solar panels because we wanted to cut our bills. (ORDER) → We installed solar panels ___ our bills.',
          ['in order to cut'], '<b>in order to cut</b>',
          'Tujuan dengan subjek yang sama: in order to + V1. Contoh: “She trains daily in order to win.” = Dia berlatih tiap hari untuk menang.', 'in order to + V1.', '4 kata'),
        f('The drought was so severe that the harvest failed. (SUCH) → It was ___ drought that the harvest failed.',
          ['such a severe', 'such a serious', 'such a bad'], '<b>such a severe</b>',
          'Such + a/an + adjektiva + nomina + that. Contoh: “It was such a cold night that we stayed in.” = Malamnya begitu dingin sampai kami tinggal di dalam.', 'such + a + adjektiva + nomina.', '3 kata'),
        f('It is likely that prices will rise again next year. (LIKELY) → Prices ___ again next year.',
          ['are likely to rise', 'are likely to go up', 'are likely to increase'], '<b>are likely to rise</b>',
          'Prediksi dengan hedging: be likely to + V1. Contoh: “Costs are likely to fall.” = Biaya kemungkinan besar turun.', 'be likely to + V1.', '4 kata'),
        f('I would prefer you not to tell my manager. (RATHER) → I ___ tell my manager.',
          ['would rather you didn’t', 'would rather you did not', 'would rather you didn\'t'], '<b>would rather you didn’t</b> (atau would rather you did not)',
          'Would rather + subjek berbeda + past simple untuk preferensi sekarang atau masa depan. Contoh: “I’d rather you stayed.” = Aku lebih suka kamu tinggal.', 'would rather + subjek + past.', '4 sampai 5 kata'),
        f('Working at night no longer surprises her. (USED) → She ___ at night.',
          ['is used to working', 'has got used to working', 'has become used to working', 'has gotten used to working', 'is used to work'], '<b>is used to working</b> (atau has got used to working)',
          'Be used to + V-ing = sudah terbiasa; get used to + V-ing = menjadi terbiasa. Contoh: “He is used to cold weather.” = Dia terbiasa dengan cuaca dingin.', 'be / get used to + V-ing.', '4 sampai 5 kata'),
        f('You are not obliged to bring a referral letter. (NEED) → You ___ a referral letter.',
          ['don’t need to bring', 'do not need to bring', 'needn’t bring', 'need not bring', 'don\'t need to bring'], '<b>don’t need to bring</b> (atau needn’t bring)',
          'Tidak wajib: don’t need to / needn’t / don’t have to + V1. Contoh: “You needn’t come early.” = Kamu tak perlu datang awal.', 'need + V1.', '3 sampai 4 kata'),
        f('___ the fall in costs, many families still cannot afford a heat pump.',
          ['despite'], '<b>Despite</b>',
          'Despite + nomina (the fall in costs) menyatakan kontras. Contoh: “Despite the rain, we walked home.” = Meski hujan, kami berjalan pulang.', 'kontras + nomina.', '1 kata'),
        f('It is high time schools ___ more practical skills.',
          ['taught'], '<b>taught</b>',
          'It is high time + subjek + past simple. Contoh: “It is high time we changed the system.” = Sudah waktunya kita mengubah sistem itu.', 'high time + past simple.', '1 kata'),
        f('He spoke to me as ___ I were a child.',
          ['if', 'though'], '<b>if</b> (atau though)',
          'As if / as though + past (were) untuk perbandingan yang tidak nyata. Contoh: “She talks as if she knew everything.” = Dia bicara seolah tahu segalanya.', 'as if / as though.', '1 kata'),
        f('The nurse gave me a useful ___ of advice about sleep.',
          ['piece', 'bit'], '<b>piece</b> (atau bit)',
          'Advice tak terhitung; satu satuannya a piece of advice / a bit of advice. Contoh: “Here is a piece of advice.” = Ini satu nasihat.', 'a ___ of advice.', '1 kata'),
    ]
    return {'id': 'gram', 'label': '5 · Grammar', 'blocks': [
        {'t': 'mcq', 'title': 'Grammar: pilihan ganda (12 soal baru: tujuan, hasil, kontras, future perfect, nominalisasi, narrative tenses, used to, subjunctive, it’s high time, the + adjektiva, modal kewajiban, pertanyaan tidak langsung)', 'instr': 'Pilih satu jawaban. Urutan opsi diacak.', 'qs': qs},
        {'t': 'fill', 'title': 'Grammar: key word transformation dan open cloze (10 soal)', 'instr': 'Soal 1 sampai 6: lengkapi kalimat kedua dengan kata kunci yang diberikan (2 sampai 5 kata, termasuk kata kunci). Soal 7 sampai 10: open cloze, satu kata. Skor dihitung otomatis. Bentuk kontraksi diterima.', 'qs': fs}]}


# ---------------------------------------------------------------- Writing
VOCAB_RE = (r'emissions|renewable|mitigation|drought|resilien(t|ce)|deforestation|offset|fossil fuel|retrofit|subsidy|curb|tipping point|phase[sd]? out|drop in the ocean|'
            r'curriculum|vocational|literacy|apprenticeship|scholarship|credential|aptitude|proficien(t|cy)|mentor|transferable skills|rote learning|drop(s|ped)? out|brush(es|ed)? up|learn the ropes|learning curve|'
            r'outbreak|epidemic|sanitation|chronic|diagnosis|referral|waiting list|underserved|wellbeing|stigma|preventive|come[s]? down with|bounce[sd]? back|under the weather')

MODEL1 = ("Towns that once depended on coal now face a double challenge: workers need new skills, and homes must be adapted to a hotter climate. On the one hand, it is reasonable to argue that governments should pay, because only they can fund retraining and retrofit schemes on a large scale. "
          "A subsidy for apprenticeships, for instance, helps young people qualify so that they can find secure jobs. On the other hand, employers and households also have a role. Although public money is limited, firms that benefit from a skilled workforce should contribute to training in order to protect their own future. "
          "Moreover, the elderly are likely to suffer most from heatwaves, which is why a shift towards better insulation cannot wait. The change was so rapid that some towns left families without support for years. "
          "I would rather see the costs shared than left to individuals, and it is high time that governments set clear long-term plans. In conclusion, the state must lead, but employers and local communities will have to contribute if the transition is to be fair.")


def writing():
    prompt1 = ('Many towns are changing fast: coal-based industries are closing, workers need new skills, and older residents need protection from extreme heat. Some people say that governments should pay for retraining and for adapting homes; others say that employers and individuals should carry most of the cost. '
               'Discuss both views and give your own opinion. Write 150 to 200 words. Include at least one purpose clause (in order to / so that), one result structure (so … that / such … that), one concessive structure (although, despite, whereas), '
               'one hedged prediction or nominalisation (is likely to, is set to, will have + V3, a rise in, a shift towards), one would rather / it’s high time / suggest that structure, the + adjective for a group (the elderly, the poor), and at least two words or phrases from this week’s vocabulary. Finish with a clear conclusion.')
    copy1 = ('Tingkat: B2 (Inggris, Evaluasi Sabtu 26 Desember 2026, Review 16)\nSoal: ' + prompt1 + '\n\nJawaban saya:\n{{ANSWER}}\n\n'
             'Tolong koreksi jawaban saya memakai kriteria content, communicative achievement, organisation, dan language. Urutkan: (1) taksiran sebagai rentang plus level CEFR (hanya perkiraan latihan), '
             '(2) 3 sampai 5 perbaikan berbentuk “kalimat saya → kalimat yang lebih baik” dengan alasan singkat, (3) satu paragraf contoh satu level di atas jawaban saya. '
             'Catat juga tiap kesalahan dengan tag kategori/subtipe (mis. grammar/verb-form) dan satu poin yang bisa diuji ulang.')
    checks1 = [
        dict(label='150 sampai 200 kata', kind='words', min=150, max=200),
        dict(label='8 sampai 18 kalimat', kind='sent', min=8, max=18),
        dict(label='Ada klausa tujuan (in order to / so as to / so that / in order that)', kind='re', re=r'\b(in order (not )?to|so as (not )?to|so that|in order that)\b'),
        dict(label='Ada struktur hasil (so … that / such … that)', kind='re', re=r'\bso\s+\w+\s+(\w+\s+)?that\b|\bsuch\s+(an?\s+)?(\w+\s+){1,3}that\b'),
        dict(label='Ada struktur konsesi (although / despite / whereas / even though / in spite of)', kind='re', re=r'\b(although|though|despite|in spite of|whereas|even though)\b'),
        dict(label='Ada prediksi berhati-hati atau nominalisasi (is likely to / is set to / will have + V3 / a rise in / a shift towards)', kind='re', re=r'\b(is|are|was|were)\s+(likely|set|bound|expected)\s+to\b|\bwill\s+have\s+\w+|\ba\s+(rise|increase|reduction|fall|shift|decline|growth|drop)\s+(in|towards?)\b|\bmay well\b|\btend(s)? to\b'),
        dict(label='Ada would rather / it’s (high) time / suggest that / as if', kind='re', re=r'\bwould rather\b|\bit(?:[’\']s| is)\s+(?:high\s+|about\s+)?time\b|\b(suggest|recommend|insist|propose)(s|ed)?\s+(that\b)?|\bas (if|though)\b'),
        dict(label='Ada the + adjektiva untuk kelompok (the elderly / the poor / the sick …)', kind='re', re=r'\bthe\s+(elderly|poor|sick|young|old|rich|unemployed|homeless|vulnerable|uninsured|disabled)\b'),
        dict(label='Memakai minimal dua kata/frasa dari vocab pekan ini (retrofit, subsidy, apprenticeship, resilience, underserved, mitigation …)', kind='re', re=r'(' + VOCAB_RE + r')[\s\S]*(' + VOCAB_RE + r')'),
        dict(label='Ada kata penghubung: on the one hand / on the other hand / however / moreover / for instance / in conclusion', kind='re', re=r'on the one hand|on the other hand|however|moreover|for instance|in conclusion|that said|as a result|to sum up'),
        dict(label='Tiap kalimat diawali huruf kapital', kind='cap'),
        dict(label='Diakhiri tanda baca . ! ?', kind='end'),
    ]
    model1 = html.escape(MODEL1, quote=False) + '<br><span class="ir tr" lang="id">Ringkasan: kota bekas tambang batu bara menghadapi dua tantangan, yaitu pekerja butuh keterampilan baru dan rumah harus disesuaikan dengan iklim yang lebih panas. Pandangan 1: pemerintah yang harus membayar karena hanya mereka yang bisa mendanai skala besar. Pandangan 2: pemberi kerja dan rumah tangga juga punya peran. Opini: negara memimpin, tetapi pemberi kerja dan komunitas ikut menanggung agar peralihan ini adil.</span>'
    rubric1 = ['Content (2): dua sudut pandang dibahas, opini jelas, semua poin soal tercakup, kesimpulan.',
               'Communicative achievement (1): register cukup formal, sikap konsisten, pembaca paham posisi penulis.',
               'Organisation (1): paragraf runtut, penghubung (on the one hand, on the other hand, moreover, in conclusion).',
               'Language (2): klausa tujuan, hasil, dan konsesi dipakai tepat; hedging dan nominalisasi benar; would rather / it’s high time dengan bentuk tense yang benar; the + adjektiva dengan kata kerja jamak; kosakata pekan ini dipakai tepat.']
    sent_items = [
        dict(w='retrofit', ipa='/ˈret.roʊ.fɪt/', pos='verb', mean='memasang perlengkapan baru pada bangunan atau mesin lama', ctx='Ceritakan bagaimana sebuah bangunan lama (rumah, sekolah, kantor) bisa dibuat lebih hemat energi.',
             re=r'retrofit(s|ted|ting)?\b',
             model='The council plans to retrofit the old town hall with better insulation and solar panels because it wants to cut its energy bills.',
             tr='Dewan kota berencana memasang insulasi yang lebih baik dan panel surya pada balai kota tua karena ingin menurunkan tagihan energinya.',
             note='retrofit + bangunan + with + perlengkapan baru. Kata benda: a retrofit. Bentuk lampau: retrofitted (juga retrofit).', err='Salah: “retrofit the panels”. Benar: “retrofit the building with panels”.'),
        dict(w='a drop in the ocean', ipa='/ə ˌdrɑːp ɪn ði ˈoʊ.ʃən/', pos='idiom', mean='jumlah yang terlalu kecil untuk berpengaruh', ctx='Ceritakan kontribusi kecil (uang, tenaga, waktu) yang terasa tak berarti dibandingkan masalah besar.',
             re=r'drop\s+in\s+the\s+ocean',
             model='Although I recycle every bottle I use, it feels like a drop in the ocean when factories produce thousands of tonnes of plastic each day.',
             tr='Meski aku mendaur ulang setiap botol yang kupakai, rasanya hanya setetes air di lautan ketika pabrik menghasilkan ribuan ton plastik setiap hari.',
             note='be / feel like a drop in the ocean; sering diikuti compared with + hal yang besar. Idiom tetap: jangan ganti drop dengan kata lain.', err='Salah: “a drop of the ocean”. Benar: “a drop in the ocean”.'),
        dict(w='apprenticeship', ipa='/əˈpren.tɪs.ʃɪp/', pos='noun', mean='magang kerja; masa belajar sambil bekerja pada seorang ahli', ctx='Jelaskan mengapa magang kerja bisa lebih baik daripada kuliah penuh untuk sebagian orang.',
             re=r'apprenticeship(s)?\b',
             model='For many young people, an apprenticeship is more attractive than a degree because they can earn a wage while they gain practical experience.',
             tr='Bagi banyak anak muda, magang kerja lebih menarik daripada gelar sarjana karena mereka dapat memperoleh upah sambil memperoleh pengalaman praktik.',
             note='do / start / complete an apprenticeship (in + bidang, with + perusahaan). Orangnya: an apprentice. Tekanan: apPREN-tice-ship.', err='Salah: “an apprentice of three years” untuk program. Benar: “a three-year apprenticeship”.'),
        dict(w='underserved', ipa='/ˌʌn.dɚˈsɝːvd/', pos='adjective', mean='kurang terlayani; wilayah atau kelompok yang kekurangan layanan penting', ctx='Jelaskan wilayah atau kelompok yang menurutmu kekurangan layanan kesehatan atau transportasi.',
             re=r'underserved',
             model='Remote villages are often underserved, so patients may have to travel for several hours just to see a nurse.',
             tr='Desa-desa terpencil sering kurang terlayani, sehingga pasien mungkin harus menempuh perjalanan beberapa jam hanya untuk bertemu seorang perawat.',
             note='underserved areas / communities / populations; dipakai sebagai adjektiva, dan the underserved = kelompok yang kurang terlayani (kata kerja jamak).', err='Salah: “an underserve area”. Benar: “an underserved area”.'),
        dict(w='bounce back', ipa='/baʊns bæk/', pos='phrasal verb', mean='pulih dengan cepat setelah sakit, kegagalan, atau kesulitan', ctx='Ceritakan seseorang (atau dirimu) yang bangkit cepat setelah masa sulit.',
             re=r'bounc(e|es|ed|ing)\s+back',
             model='After failing her first exam, my cousin bounced back quickly and passed the retake with the highest mark in her class.',
             tr='Setelah gagal pada ujian pertamanya, sepupuku bangkit dengan cepat dan lulus ujian ulang dengan nilai tertinggi di kelasnya.',
             note='bounce back (from + kesulitan). Tidak butuh objek. Kata benda terkait: resilience; kata sifat: resilient.', err='Salah: “bounce back the problem”. Benar: “bounce back from the problem”.'),
    ]
    sent5 = dict(t='sent5', title='5 soal: buat kalimat dari vocab pekan ini (Vocab 33, 37, 41)', level='B2+ (Inggris): satu kalimat lengkap per soal, minimal 10 kata',
                 instr='Pilih bebas isi kalimatmu sesuai konteks. Tulis SATU kalimat dalam bahasa Inggris yang memakai kata target; boleh juga memakai pola grammar pekan ini (klausa tujuan dan hasil, narrative tenses, the + adjektiva, modal kewajiban). Centang otomatis hanya memeriksa hal yang bisa dihitung.',
                 items=sent_items,
                 copy_head='Level: B2+ (Inggris, Fase 1)\nKelas: Evaluasi Sabtu 26 Desember 2026 (Review 16)\nBagian: 5 kalimat dari vocab pekan ini (Vocab 33, 37, 41)',
                 copy_tail='Tolong koreksi tiap kalimat saya: tunjukkan kesalahan beserta alasannya dalam bahasa Indonesia santai, beri versi perbaikan, beri skor per kriteria (pemakaian kata target, grammar, kolokasi dan kewajaran, level B2+), lalu tulis 3 catatan prioritas untuk saya perbaiki.')
    blocks_ = [
        dict(t='writing', title='Writing: Who should pay for retraining workers and protecting residents in changing towns?', level='B2: opini 150 sampai 200 kata', prompt=prompt1,
             placeholder='Contoh awal: Towns that once depended on coal now face …', checks=checks1, model=model1, rubric=rubric1, copy=copy1),
        sent5]
    return {'id': 'writing', 'label': '6 · Writing', 'blocks': blocks_}, len(MODEL1.split())


# ---------------------------------------------------------------- Email
NOCONTR = r"^(?![\s\S]*(n['’]t\b|\bI['’](m|ve|d|ll)\b|\b(it|that|there|here)['’]s\b|\bwon['’]t\b|\bcan['’]t\b))[\s\S]+$"
CLOSING = r"(yours\s+(sincerely|faithfully)|kind\s+regards|best\s+regards|best\s+wishes|with\s+best\s+wishes|respectfully|sincerely)"

REKAP = ('<h3 lang="id">Email Writing (academic English, B1 sampai C2): panitia konferensi dan calon tuan rumah kunjungan riset</h3>'
         '<p class="instr" lang="id">Section ini boleh berlevel B1 sampai C2 (pengecualian dari aturan B2 minimal). Topik evaluasi ini: meminta panitia konferensi memperpanjang batas pendaftaran karena janji visa (B1 sampai B2), dan menulis kepada profesor yang belum dikenal untuk menanyakan kemungkinan kunjungan riset tiga bulan (C1 sampai C2). Pelajari rekap di bawah, kerjakan pilihan ganda, lalu tulis dua email.</p>'
         '<div class="tw"><table><thead><tr><th>Bagian</th><th>Isi</th><th>Contoh</th></tr></thead><tbody>'
         '<tr><td><b>Subject</b></td><td>Spesifik, 4 sampai 10 kata: urusan + hal yang diminta (+ nomor atau nama bila ada).</td><td>Request to extend registration deadline – abstract 214</td></tr>'
         '<tr><td><b>Salutation</b></td><td>Dear + gelar + nama belakang.</td><td>Dear Ms Tan,</td></tr>'
         '<tr><td><b>Opening</b></td><td>Siapa kamu (bila belum dikenal) dan tujuan di kalimat pertama.</td><td>I am writing about my accepted poster at the conference.</td></tr>'
         '<tr><td><b>Body</b></td><td>Alasan, permintaan, alternatif, lampiran.</td><td>My visa appointment falls after the deadline, so I would be grateful for a short extension.</td></tr>'
         '<tr><td><b>Closing</b></td><td>Terima kasih dan harapan balasan.</td><td>Thank you for your understanding. I look forward to hearing from you.</td></tr>'
         '<tr><td><b>Sign-off</b></td><td>Nama diketahui: Kind regards / Yours sincerely.</td><td>Kind regards,<br>Dina Putri</td></tr>'
         '</tbody></table></div>')
TANGGA = ('<h3 lang="id">Satu pesan, empat level: meminta perpanjangan batas pendaftaran</h3>'
          '<div class="tw"><table><thead><tr><th>Level</th><th>Kalimat permintaan</th><th>Yang berubah</th></tr></thead><tbody>'
          '<tr><td><b>B1</b></td><td>My visa is late. Can you give me one more week to register?</td><td><span lang="id">Kalimat pendek dan langsung.</span></td></tr>'
          '<tr><td><b>B2</b></td><td>Unfortunately, my visa appointment is after the deadline, so I would like to ask whether you could extend it by a week.</td><td><span lang="id">Unfortunately, so, would like to ask whether.</span></td></tr>'
          '<tr><td><b>C1</b></td><td>As my visa appointment falls after the registration deadline, I would be grateful if you could consider extending it by one week, should that be possible.</td><td><span lang="id">As + alasan, would be grateful if, should that be possible.</span></td></tr>'
          '<tr><td><b>C2</b></td><td>In view of a visa appointment that I am unable to bring forward, I should be most obliged if the committee would consider a brief extension to the registration deadline, an arrangement for which I would, of course, be very thankful.</td><td><span lang="id">In view of, should be most obliged, an arrangement for which.</span></td></tr>'
          '</tbody></table></div><p class="note" lang="id">Sehari-hari (ke teman satu panitia): <i>My visa’s late, can I register next week?</i> Untuk panitia konferensi, pakai bentuk B2 atau lebih formal, tanpa kontraksi.</p>')
FRASA = ('<h3 lang="id">Frasa berguna per fungsi (panitia konferensi dan calon tuan rumah riset)</h3>'
         '<div class="tw"><table><thead><tr><th>Fungsi</th><th>B1 sampai B2</th><th>C1 sampai C2</th><th>Sehari-hari</th></tr></thead><tbody>'
         '<tr><td>Memperkenalkan diri</td><td>I am a doctoral student at a university in Jakarta.</td><td>I am a third-year doctoral candidate whose research focuses on access to healthcare.</td><td>I’m a PhD student working on health access.</td></tr>'
         '<tr><td>Meminta</td><td>Could you extend the deadline by one week?</td><td>I should like to enquire whether it might be possible to extend the deadline by a week.</td><td>Any chance of a bit more time?</td></tr>'
         '<tr><td>Menjelaskan alasan</td><td>My visa appointment is after the deadline.</td><td>Owing to a visa appointment that falls after the deadline, I will be unable to complete my registration in time.</td><td>My visa’s too late for the deadline.</td></tr>'
         '<tr><td>Menawarkan lampiran atau informasi</td><td>I have attached my CV and a short proposal.</td><td>Please find attached my curriculum vitae and a two-page outline of the proposed project.</td><td>CV and proposal are attached.</td></tr>'
         '<tr><td>Menutup</td><td>Thank you for your help. I look forward to your reply.</td><td>Thank you for considering my request; I would be delighted to provide any further information.</td><td>Thanks a lot!</td></tr>'
         '</tbody></table></div>')

EMAIL_MCQ = [
    mcq('Which subject line is the most suitable for an email to a conference organiser?',
        ['Request to extend registration deadline – abstract 214', 'Please help!!!', 'Question', 'Regarding the thing from before'],
        ['Benar. Spesifik, ringkas, dan menyebut permintaan serta nomor abstrak. Contoh: “Question about poster size – abstract 120”.',
         'Tanda seru berulang terlihat panik dan tidak spesifik. Contoh benar: “Request for a revised presentation slot”.',
         'Satu kata terlalu umum; penerima tak tahu urusannya. Contoh benar: “Question about travel grant eligibility”.',
         'Terlalu samar dan mengandalkan ingatan penerima. Contoh benar: “Follow-up on my email of 3 February”.'],
        'Subject yang baik menyebut urusan dan hal yang diminta dalam beberapa kata.'),
    mcq('You are writing to a professor whom you have never met. Which opening sentence is the most appropriate?',
        ['I am a third-year doctoral student, and I am writing to enquire whether you might consider hosting a short research visit.', 'Hey Professor, I really want to join your lab!', 'I saw your website, so give me a place in your lab.', 'Hi, you don’t know me, but can you help me with something?'],
        ['Benar. Memperkenalkan diri, menyatakan tujuan, dan memakai nada tentatif (might consider). Contoh: “I am writing to ask whether you would be willing to supervise my project.”',
         'Terlalu akrab dan terdengar menuntut. Contoh benar: “I would be honoured to join your research group.”',
         'Perintah langsung tidak pantas untuk orang yang belum dikenal. Contoh benar: “I would be grateful if you could advise me on how to apply.”',
         'Kontraksi dan nada santai kurang tepat; juga tidak menyebut tujuan jelas. Contoh benar: “I am writing to enquire about a possible collaboration.”'],
        'Email pertama ke orang asing: perkenalan singkat + tujuan jelas + nada tentatif.'),
    mcq('Which phrase makes a request the most tentative and polite?',
        ['I was wondering whether it might be possible to extend the deadline.', 'I want you to extend the deadline.', 'Extend the deadline, please.', 'You have to extend the deadline.'],
        ['Benar. Was wondering + whether + might be possible adalah permintaan berlapis yang sangat sopan. Contoh: “I was wondering whether you could send me the programme.”',
         'I want you to … menuntut dan terdengar memerintah. Contoh benar: “I would appreciate it if you could extend it.”',
         'Perintah, meski diberi please, tetap terlalu langsung untuk email akademik. Contoh benar: “Could you please extend it?”',
         'You have to … adalah kewajiban yang dibebankan pada penerima. Contoh benar: “It would be very helpful if the deadline could be extended.”'],
        'Naikkan kesopanan dengan modal dan struktur tidak langsung: could / would / I was wondering whether / it might be possible.'),
    mcq('You are writing to Ms Tan, whose name you know. Which closing is the most appropriate?',
        ['Kind regards, Dina Putri', 'Yours faithfully, Dina Putri', 'Cheers, Dina', 'Love, Dina'],
        ['Benar. Nama penerima diketahui: Kind regards atau Yours sincerely. Contoh: “Dear Ms Tan, … Yours sincerely,”.',
         'Yours faithfully dipakai (menurut konvensi Britania) bila penerima tidak diketahui namanya (Dear Sir or Madam). Contoh: “Dear Sir or Madam, … Yours faithfully,”.',
         'Cheers terlalu santai untuk panitia konferensi. Contoh benar: “Best wishes,” bila sudah akrab.',
         'Love tidak pantas untuk email akademik. Contoh benar: “Warm regards,” untuk kenalan dekat.'],
        'Dear + nama → Yours sincerely / Kind regards; Dear Sir or Madam → Yours faithfully.'),
    mcq('Which sentence gives the reason for a request most professionally?',
        ['My visa appointment is scheduled for 12 February, which is after the deadline, so I would be grateful for a short extension.', 'The embassy is slow, so it is not my fault that I am late.', 'I forgot to book the appointment early enough.', 'Everybody else got their visas on time, so it is unfair.'],
        ['Benar. Alasan faktual dengan tanggal, lalu permintaan yang sopan. Contoh: “The analysis needs data that I can only collect in March.”',
         'Menyalahkan pihak lain dan membela diri terdengar defensif. Contoh benar: “The embassy could not offer an earlier date.”',
         'Mengaku lupa melemahkan permintaan tanpa memberi alasan yang bisa diterima. Contoh benar: “The earliest available appointment is on 12 February.”',
         'Membandingkan dengan orang lain tidak profesional. Contoh benar: “I would appreciate your understanding of this circumstance.”'],
        'Alasan di email akademik: faktual, spesifik, dan tanpa menyalahkan.'),
    mcq('Which pair shows the same request at B2 and at C1 level?',
        ['B2: Could you please send me the programme? C1: I should be grateful if you could forward the provisional programme at your earliest convenience.', 'B2: I should be grateful if you could forward the provisional programme. C1: Send me the programme.', 'B2: Send the programme. C1: Please send the programme.', 'B2: Could you send it? C1: Can you send it now?'],
        ['Benar. Level naik lewat struktur tentatif, kata benda formal, dan frasa tetap (at your earliest convenience). Contoh C1 lain: “I would be obliged if you would confirm receipt.”',
         'Urutannya terbalik: kalimat pertama sudah C1, kalimat kedua menjadi perintah. Contoh B2: “Could you please send it?”',
         'Kedua kalimat adalah perintah; tambahan please tidak mengubah level. Contoh C1: “I would appreciate it if you could send it.”',
         'Kedua kalimat sederhana dan langsung, tanpa kenaikan level. Contoh C1: “It would be most helpful if the programme could be sent.”'],
        'Naik level: dari kalimat langsung ke struktur tentatif, pasif, dan frasa formal.'),
]

W1 = dict(
    title='Writing 1: Email to a conference organiser (B1 sampai B2)', level='B1–B2: email 100 sampai 140 kata',
    prompt='Your poster has been accepted at a conference in Singapore, but your visa appointment falls two days after the registration deadline. Write an email to the organiser, Ms Tan. Write 100 to 140 words. Include a subject line, the reason, a polite request to extend the deadline by one week, an alternative in case an extension is not possible (for example, an online presentation), a mention of an attachment (a scan of your appointment confirmation), and a closing.',
    placeholder='Subject: …\n\nDear Ms Tan,\n\n…',
    checks=[
        dict(label='100 sampai 140 kata', kind='words', min=100, max=140),
        dict(label='6 sampai 14 kalimat', kind='sent', min=6, max=14),
        dict(label='Ada baris Subject:', kind='re', re=r'subject\s*:'),
        dict(label='Salam: Dear Ms Tan', kind='re', re=r'dear\s+(ms|mrs|miss|mr|dr|professor|prof)\b'),
        dict(label='Permintaan sopan (would be grateful / could we / would it be possible / I was wondering)', kind='re', re=r'would it be possible|i would be (very |most )?grateful|could (we|i|you)\b|i was wondering (if|whether)|would you mind|i would appreciate|i would like to ask'),
        dict(label='Menyebut alasan (visa / appointment / deadline)', kind='re', re=r'visa|appointment|deadline'),
        dict(label='Menyebut perpanjangan (extend / extension / one week)', kind='re', re=r'extend|extension|one week|a week'),
        dict(label='Menawarkan alternatif (if that is not possible / alternatively / online / instead)', kind='re', re=r'if (that|this|it) is not possible|if not|alternatively|otherwise|online|instead|remote'),
        dict(label='Menyebut lampiran (attach / attached / enclosed)', kind='re', re=r'attach|enclos'),
        dict(label='Penutup: Kind regards / Yours sincerely', kind='re', re=CLOSING),
        dict(label='Tanpa kontraksi (formal): tidak ada I’m, don’t, can’t, it’s', kind='re', re=NOCONTR),
        dict(label='Tiap kalimat diawali huruf kapital', kind='cap'),
    ],
    model=('Subject: Request to extend the registration deadline – abstract 214<br><br>Dear Ms Tan,<br><br>'
           'I am writing about my accepted poster at the Singapore Conference on Public Health. Unfortunately, my visa appointment is on 12 February, which is two days after the registration deadline, so I will not be able to complete the payment on time.<br><br>'
           'I would be very grateful if the deadline could be extended by one week. If that is not possible, could I present my poster online instead? I have attached a scan of my appointment confirmation, together with a short summary of the poster.<br><br>'
           'Thank you for your understanding. I look forward to hearing from you.<br><br>Kind regards,<br>Dina Putri'),
    rubric=['Content (2): subject, alasan, permintaan perpanjangan, alternatif, lampiran, dan penutup.', 'Communicative achievement (1): register formal, sopan, tanpa kontraksi.', 'Organisation (1): salam, tujuan, alasan, permintaan, alternatif, lampiran, penutup.', 'Language (2): would be grateful, could I, unfortunately; ejaan dan tanda baca benar.'],
)

W2 = dict(
    title='Writing 2: Email to a professor about a research visit (C1 sampai C2)', level='C1–C2: email 180 sampai 230 kata',
    prompt='You are a doctoral student and would like to spend three months (March to May) as a visiting researcher in the laboratory of Professor Alvarez, whom you have never met. Write an email of 180 to 230 words. Introduce yourself, explain how your research relates to hers (use at least one concessive structure: although, whereas, albeit, or much as), ask tentatively whether a visit might be possible, mention that a scholarship covers your travel and accommodation, offer to contribute to her current project, mention the attached curriculum vitae and research proposal, suggest a video call, and thank her for considering your request.',
    placeholder='Subject: …\n\nDear Professor Alvarez,\n\n…',
    checks=[
        dict(label='180 sampai 230 kata', kind='words', min=180, max=230),
        dict(label='8 sampai 18 kalimat', kind='sent', min=8, max=18),
        dict(label='Ada baris Subject:', kind='re', re=r'subject\s*:'),
        dict(label='Salam: Dear Professor Alvarez', kind='re', re=r'dear\s+(professor|prof|dr)\b'),
        dict(label='Permintaan tentatif (would it be possible / it might be possible / I should be grateful / I would be most grateful / enquire whether)', kind='re', re=r'would it be possible|might it be possible|it might be possible|i would (therefore )?be (very |most |extremely )?grateful|i should be (very |most )?grateful|i was wondering (if|whether)|i should like to (enquire|ask)|enquire whether|might (consider|be possible)'),
        dict(label='Menyebut periode kunjungan (March / May / three months)', kind='re', re=r'march|three[- ]month|three months|may\b'),
        dict(label='Menyebut beasiswa atau pendanaan (scholarship / funding / grant)', kind='re', re=r'scholarship|funding|funded|grant'),
        dict(label='Ada struktur konsesi (although / whereas / albeit / much as / while)', kind='re', re=r'\b(although|though|whereas|albeit|much as|even though|while)\b'),
        dict(label='Menyebut lampiran (curriculum vitae / CV / proposal / attached)', kind='re', re=r'attach|curriculum vitae|\bcv\b|proposal'),
        dict(label='Menawarkan kontribusi atau video call (contribute / video call / meeting)', kind='re', re=r'contribut|video call|call at|meeting|meet'),
        dict(label='Penutup: Yours sincerely / Kind regards', kind='re', re=CLOSING),
        dict(label='Tanpa kontraksi (formal)', kind='re', re=NOCONTR),
        dict(label='Tiap kalimat diawali huruf kapital', kind='cap'),
    ],
    model=('Subject: Enquiry about a three-month research visit to your laboratory<br><br>Dear Professor Alvarez,<br><br>'
           'I am a third-year doctoral student at a university in Jakarta, and I am writing to enquire whether you might consider hosting me as a visiting researcher between March and May next year. My thesis examines how mobile clinics can improve access to healthcare in underserved communities, and I have followed your work on rural health networks with great interest.<br><br>'
           'Although our methods differ, whereas I rely mainly on surveys and you use geographic modelling, I believe that the two approaches could complement each other. I would, of course, be happy to contribute to your current project, for which I could provide field data from three districts. '
           'A scholarship from my university covers my travel and accommodation, so the visit would place no financial burden on your department.<br><br>'
           'I have attached my curriculum vitae and a two-page research proposal. I should be most grateful if you could let me know whether this might be possible, and I would be glad to arrange a video call at a time that suits you.<br><br>'
           'Thank you very much for considering my request.<br><br>Yours sincerely,<br>Dina Putri'),
    rubric=['Content (2): perkenalan, hubungan penelitian, permintaan tentatif, pendanaan, tawaran kontribusi, lampiran, video call, dan terima kasih.', 'Communicative achievement (1): register akademik-formal, tentatif, sopan, tidak mendesak.', 'Organisation (1): paragraf runtut dengan penghubung formal (although, whereas, so that).', 'Language (2): hedging (might consider, I should be grateful), variasi struktur, tanpa kontraksi.'],
)


def email():
    def wcopy(W, lvl):
        return ('Level: %s (Inggris, section Email Writing)\nKelas: Evaluasi Sabtu 26 Desember 2026 (Review 16)\nSoal: %s\n\nMy answer:\n{{ANSWER}}\n\n'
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
