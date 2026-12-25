"""Bagian Vocab dan Pelafalan untuk review-16 (Inggris B2, Sabtu 26 Des 2026)."""
import re
from en1226_lib import *


# ---------------------------------------------------------------- Vocab
def vocab():
    qs = [
        mcq('The report argues that countries must invest in adaptation as well as ___, because some warming can no longer be avoided.',
            ['mitigation', 'curriculum', 'diagnosis', 'sanitation'],
            ['Benar. Mitigation = upaya mengurangi penyebab atau tingkat keparahan perubahan iklim (mis. memangkas emisi); dipasangkan dengan adaptation. Contoh: “Mitigation requires a rapid shift away from coal.” = Mitigasi menuntut peralihan cepat dari batu bara.',
             'Curriculum = isi pelajaran di sekolah; tidak ada hubungannya dengan pemanasan global. Contoh: “The curriculum includes two foreign languages.” = Kurikulumnya mencakup dua bahasa asing.',
             'Diagnosis = penentuan jenis penyakit; bukan upaya terhadap iklim. Contoh: “An early diagnosis saved his life.” = Diagnosis dini menyelamatkan nyawanya.',
             'Sanitation = sistem kebersihan seperti air bersih dan saluran limbah. Contoh: “Better sanitation reduces disease.” = Sanitasi yang lebih baik mengurangi penyakit.'],
            'Pasangan kata yang sering muncul bersama: mitigation and adaptation (mengurangi sebab vs menyesuaikan diri dengan akibat).'),
        mcq('Rather than demolish the old library, the council decided to ___ it with solar panels and better insulation.',
            ['retrofit', 'offset', 'phase out', 'drop out'],
            ['Benar. Retrofit = memasang perlengkapan baru pada bangunan atau mesin lama; objeknya benda yang sudah ada, diikuti with. Contoh: “They retrofitted the school with energy-saving lights.” = Mereka memasang lampu hemat energi pada sekolah itu.',
             'Offset = menebus atau menyeimbangkan dampak dengan hal lain (mis. emisi), bukan memasang perlengkapan. Contoh: “The firm offsets its flights by planting trees.” = Perusahaan itu menebus emisi penerbangannya dengan menanam pohon.',
             'Phase out = menghentikan secara bertahap, bukan memperbarui. Contoh: “Petrol cars will be phased out.” = Mobil bensin akan dihentikan bertahap.',
             'Drop out = putus sekolah atau berhenti sebelum selesai; subjeknya orang. Contoh: “Many students drop out in the first year.” = Banyak mahasiswa putus di tahun pertama.'],
            'Kata kunci: bangunan lama + perlengkapan baru (panels, insulation) = retrofit.'),
        mcq('Without a government ___ on installation costs, few families could afford to put solar panels on their roofs.',
            ['subsidy', 'scholarship', 'credential', 'stigma'],
            ['Benar. Subsidy = bantuan dana dari pemerintah yang menurunkan harga atau biaya. Contoh: “The state pays a subsidy to farmers.” = Negara membayar subsidi kepada petani.',
             'Scholarship = beasiswa untuk belajar, bukan untuk biaya pemasangan. Contoh: “She won a scholarship to study abroad.” = Dia meraih beasiswa untuk kuliah di luar negeri.',
             'Credential = bukti kualifikasi seseorang. Contoh: “Her credentials are impressive.” = Kualifikasinya mengesankan.',
             'Stigma = cap buruk yang melekat pada sesuatu. Contoh: “There is still a stigma around mental illness.” = Masih ada stigma terhadap penyakit mental.'],
            'Tiga kata berakhiran -ship/-sidy sering tertukar: subsidy (negara membantu biaya) vs scholarship (dana belajar) vs apprenticeship (belajar sambil kerja).'),
        mcq('The minister promised to ___ coal-fired power stations by 2035, closing the last one a year earlier than planned.',
            ['phase out', 'bounce back', 'come down with', 'brush up on'],
            ['Benar. Phase out = menghentikan sedikit demi sedikit sampai habis. Contoh: “The company is phasing out plastic packaging.” = Perusahaan itu menghentikan kemasan plastik secara bertahap.',
             'Bounce back = pulih dengan cepat (setelah sakit atau kegagalan); tidak cocok dengan pembangkit listrik. Contoh: “The economy bounced back after the crisis.” = Ekonomi pulih setelah krisis.',
             'Come down with = jatuh sakit karena penyakit ringan, mis. flu. Contoh: “I came down with a cold last night.” = Aku terkena pilek semalam.',
             'Brush up on = menyegarkan kembali pengetahuan. Contoh: “She is brushing up on her French.” = Dia menyegarkan kembali bahasa Prancisnya.'],
            'Empat phrasal verb dari tiga kelas sekaligus. Cocokkan objek dan konteks: pembangkit listrik yang ditutup bertahap = phase out.'),
        mcq('Planting one tree in your garden is nothing but ___ compared with the millions of hectares lost every year.',
            ['a drop in the ocean', 'a steep learning curve', 'under the weather', 'the writing on the wall'],
            ['Benar. A drop in the ocean = jumlah yang terlalu kecil untuk berpengaruh. Contoh: “Ten pounds is a drop in the ocean for a hospital.” = Sepuluh pound hanyalah setetes air di lautan bagi rumah sakit.',
             'A steep learning curve = masa awal belajar yang sulit; bukan soal ukuran yang kecil. Contoh: “Coding was a steep learning curve for me.” = Belajar coding terasa sangat berat bagiku.',
             'Under the weather = kurang enak badan. Contoh: “He is a bit under the weather today.” = Dia agak kurang enak badan hari ini.',
             'The writing is on the wall = tanda jelas bahwa sesuatu akan gagal. Contoh: “The writing was on the wall for the old factory.” = Tanda-tanda sudah jelas bahwa pabrik tua itu akan tutup.'],
            'Kata kunci “one tree … millions of hectares”: perbandingan kecil dan besar menandai a drop in the ocean.'),
        mcq('Unlike a full-time degree, an ___ lets young people earn a wage while they learn a trade on the job.',
            ['apprenticeship', 'aptitude', 'literacy', 'scholarship'],
            ['Benar. Apprenticeship = magang kerja yang menggabungkan upah dan belajar langsung pada ahli. Contoh: “He started a three-year apprenticeship as a carpenter.” = Dia memulai magang tiga tahun sebagai tukang kayu.',
             'Aptitude = bakat alami, bukan program. Contoh: “She has an aptitude for numbers.” = Dia berbakat dengan angka.',
             'Literacy = kemampuan baca-tulis atau kecakapan dasar. Contoh: “Adult literacy classes are free.” = Kelas literasi dewasa gratis.',
             'Scholarship = beasiswa; tidak memberi upah sambil bekerja. Contoh: “The scholarship covers tuition only.” = Beasiswa itu hanya menutup biaya kuliah.'],
            'Petunjuk: “earn a wage while they learn a trade” = belajar sambil bekerja.'),
        mcq('Applicants must provide proof of their English language ___, such as a recent IELTS result.',
            ['proficiency', 'literacy', 'mentor', 'referral'],
            ['Benar. Proficiency = tingkat kemahiran dalam bahasa atau keterampilan; kolokasi: language proficiency, proficiency test. Contoh: “A high level of proficiency is required.” = Dibutuhkan tingkat kemahiran yang tinggi.',
             'Literacy = kemampuan baca-tulis dasar; IELTS mengukur kemahiran, bukan kemampuan membaca dasar. Contoh: “Digital literacy matters in every job.” = Literasi digital penting di setiap pekerjaan.',
             'Mentor = pembimbing, orang, bukan sesuatu yang dibuktikan dengan skor. Contoh: “My mentor gave me excellent advice.” = Mentorku memberiku nasihat yang bagus.',
             'Referral = rujukan ke spesialis. Contoh: “She needs a referral from her GP.” = Dia butuh rujukan dari dokter umumnya.'],
            'Kolokasi: language proficiency / proficiency level / proficiency in English.'),
        mcq('Which sentence uses “transferable skills” correctly?',
            ['After ten years in retail, she applied for an office job and stressed her transferable skills in communication and teamwork.',
             'The transferable skills of the factory were sold to a rival company last year.',
             'He transferable skills his knowledge to the new team every Friday.',
             'Transferable skills is the name of the college where he trained as a plumber.'],
            ['Benar. Transferable skills = keterampilan yang dapat dibawa ke pekerjaan atau bidang lain (komunikasi, kerja sama). Contoh: “Teachers have transferable skills that suit training roles.” = Guru punya keterampilan yang cocok untuk peran pelatihan.',
             'Pabrik tidak punya “keterampilan yang dapat dipindahkan” yang dijual; frasa ini untuk kemampuan orang. Contoh: “The factory’s equipment was sold to a rival.” = Peralatan pabrik dijual kepada pesaing.',
             'Ini frasa kata benda, bukan kata kerja. Contoh: “He transfers his knowledge to the new team.” = Dia mengalihkan pengetahuannya kepada tim baru.',
             'Frasa ini bukan nama tempat; artinya kemampuan yang bisa dipakai di bidang lain. Contoh: “The college is called Eastfield.” = Kampus itu bernama Eastfield.'],
            'Transferable skills selalu jamak dan menyangkut kemampuan orang: communication, teamwork, problem-solving.'),
        mcq('It took the new nurse about a month to ___ on the busy surgical ward.',
            ['learn the ropes', 'drop out', 'bounce back', 'phase out'],
            ['Benar. Learn the ropes = mempelajari cara kerja suatu pekerjaan atau tempat baru. Contoh: “It takes time to learn the ropes in a new job.” = Butuh waktu untuk memahami cara kerja pekerjaan baru.',
             'Drop out = berhenti sebelum selesai; tidak cocok dengan kerangka “took a month to … on the ward”. Contoh: “He dropped out of the course.” = Dia berhenti dari kursus itu.',
             'Bounce back = pulih setelah kesulitan. Contoh: “She bounced back after the operation.” = Dia pulih setelah operasi.',
             'Phase out = menghentikan bertahap; objeknya sistem atau produk, bukan pengalaman seseorang. Contoh: “The ward phased out paper records.” = Bangsal itu menghentikan catatan kertas.'],
            'Idiom “learn the ropes” dipakai untuk orang baru yang sedang menyesuaikan diri dengan pekerjaan.'),
        mcq('Cholera spreads easily in places that lack clean water, toilets and waste disposal; in other words, where ___ is poor.',
            ['sanitation', 'resilience', 'stigma', 'wellbeing'],
            ['Benar. Sanitation = sistem kebersihan: air bersih, toilet, dan pembuangan limbah. Contoh: “Investment in sanitation saves lives.” = Investasi pada sanitasi menyelamatkan nyawa.',
             'Resilience = daya lenting; bukan sistem kebersihan. Contoh: “Her resilience helped her recover.” = Daya lentingnya membantunya pulih.',
             'Stigma = cap buruk yang melekat. Contoh: “The stigma stops people seeking help.” = Stigma membuat orang enggan mencari bantuan.',
             'Wellbeing = kesejahteraan; memang berhubungan dengan kesehatan tetapi bukan penyebab langsung kolera. Contoh: “Staff wellbeing is a priority.” = Kesejahteraan staf menjadi prioritas.'],
            'Petunjuk definisi: “clean water, toilets and waste disposal” = sanitation.'),
        mcq('After her GP wrote a ___, she spent five months on a ___ before the specialist could see her.',
            ['referral / waiting list', 'diagnosis / scholarship', 'outbreak / curriculum', 'stigma / referral'],
            ['Benar. Referral = surat atau proses merujuk pasien ke spesialis; waiting list = daftar tunggu untuk layanan. Contoh: “The waiting list for knee surgery is a year long.” = Daftar tunggu operasi lutut sepanjang setahun.',
             'Diagnosis boleh ditulis dokter, tetapi “scholarship” (beasiswa) tidak bisa menjadi tempat menunggu spesialis. Contoh: “She received a scholarship to study medicine.” = Dia mendapat beasiswa untuk kuliah kedokteran.',
             'Outbreak (wabah) tidak ditulis oleh dokter, dan curriculum bukan antrean. Contoh: “An outbreak of measles was reported.” = Wabah campak dilaporkan.',
             'Stigma tidak ditulis dokter dan referral bukan tempat menunggu. Contoh: “The stigma is slowly fading.” = Stigmanya perlahan memudar.'],
            'Alur layanan kesehatan: GP → referral → waiting list → specialist.'),
        mcq('Remote island communities are often ___: residents may have to travel for hours to see a doctor.',
            ['underserved', 'preventive', 'chronic', 'derelict'],
            ['Benar. Underserved = kekurangan layanan penting seperti klinik dan transportasi; dipakai untuk wilayah atau kelompok. Contoh: “Underserved areas need more clinics.” = Wilayah yang kurang terlayani butuh lebih banyak klinik.',
             'Preventive = bersifat pencegahan, dipakai untuk tindakan atau perawatan, bukan wilayah. Contoh: “Preventive care is cheaper than treatment.” = Perawatan pencegahan lebih murah daripada pengobatan.',
             'Chronic = berlangsung lama (penyakit atau masalah); bukan sifat komunitas. Contoh: “She has chronic back pain.” = Dia punya nyeri punggung kronis.',
             'Derelict = terbengkalai (bangunan). Contoh: “A derelict hospital stood on the hill.” = Sebuah rumah sakit terbengkalai berdiri di bukit.'],
            'Underserved = under (kurang) + served (dilayani): kekurangan layanan. Bandingkan dengan overcrowded (terlalu padat).'),
        mcq('Teachers say that activities which teach children to cope with failure help to build ___ for later life.',
            ['resilience', 'literacy', 'aptitude', 'sanitation'],
            ['Benar. Resilience = daya lenting, kemampuan pulih dari kesulitan. Contoh: “Strong friendships build resilience.” = Persahabatan yang kuat membangun daya lenting.',
             'Literacy = kemampuan baca-tulis; “cope with failure” tidak melatihnya. Contoh: “Literacy rates have risen.” = Angka melek huruf naik.',
             'Aptitude = bakat bawaan, bukan hasil latihan menghadapi kegagalan. Contoh: “He showed an aptitude for music.” = Dia menunjukkan bakat musik.',
             'Sanitation = kebersihan umum. Contoh: “The village improved its sanitation.” = Desa itu memperbaiki sanitasinya.'],
            'Petunjuk: “cope with failure” = resilience. Kata benda yang berpasangan dengan adjektiva resilient.'),
    ]

    def f(q, ans, show, e, hint, tip):
        return dict(q=q, ans=ans, show=show, e=e, hint=hint, tip=tip)
    fs = [
        f('Scientists warn that if the ice sheets melt beyond a certain ___ point, the change may be impossible to reverse.', ['tipping'], '<b>tipping</b> (tipping point)',
          'Tipping point = titik kritis ketika perubahan kecil memicu perubahan besar. Contoh: “The city has reached a tipping point on traffic.” = Kota itu mencapai titik kritis soal lalu lintas.', 'kata ber-ing, 7 huruf', 'Kolokasi: reach / pass a tipping point.'),
        f('New rules aim to ___ the growth of short-haul flights. (restrict or control)', ['curb'], '<b>curb</b>',
          'Curb (kata kerja) = membatasi atau mengendalikan sesuatu yang tak diinginkan. Contoh: “The law curbs the sale of cheap plastic bags.” = Aturan itu membatasi penjualan kantong plastik murah.', 'kata kerja, 4 huruf', 'Ejaan: curb (kata kerja) vs kerb (tepi trotoar, Inggris Britania).'),
        f('Financial ___ means understanding how loans, interest and savings work.', ['literacy'], '<b>literacy</b>',
          'Literacy = kecakapan dasar di suatu bidang; kolokasi: financial / digital / health literacy. Contoh: “Digital literacy is taught from age seven.” = Literasi digital diajarkan sejak usia tujuh tahun.', 'kata benda, 8 huruf', 'Tekanan: LIT-er-a-cy; bedakan dari literary.'),
        f('Before the audit, she had to ___ up on the new tax rules. (refresh her knowledge)', ['brush'], '<b>brush</b> (brush up on)',
          'Brush up on = menyegarkan kembali pengetahuan yang mulai terlupa. Contoh: “I need to brush up on my maths.” = Aku perlu menyegarkan matematikaku.', 'phrasal verb, 5 huruf', 'Pola: brush up on + hal.'),
        f('Candidates must be ___ in at least two languages. (PROFICIENCY)', ['proficient'], '<b>proficient</b>',
          'Setelah “be” dibutuhkan adjektiva: proficiency (n) → proficient (adj). Contoh: “He is proficient in Spanish.” = Dia mahir berbahasa Spanyol.', 'word formation, adjektiva', 'Akhiran -ency → -ent; sering diikuti in.'),
        f('Cases of cholera fell sharply after the town improved its water supply and ___. (SANITARY)', ['sanitation'], '<b>sanitation</b>',
          'Setelah “and” dibutuhkan kata benda sejajar dengan “water supply”: sanitary (adj) → sanitation (n). Contoh: “Sanitation in the camp is basic.” = Sanitasi di kamp itu sangat dasar.', 'word formation, kata benda', 'Akhiran -ary → -ation.'),
        f('Children usually ___ back from minor illnesses within a few days. (recover quickly)', ['bounce'], '<b>bounce</b> (bounce back)',
          'Bounce back = pulih dengan cepat setelah sakit atau kesulitan. Contoh: “The team bounced back from the defeat.” = Tim itu bangkit dari kekalahan.', 'phrasal verb, 6 huruf', 'Bentuk: bounce back (from).'),
    ]
    return {'id': 'vocab', 'label': '3 · Vocab', 'blocks': [
        {'t': 'mcq', 'title': 'Vocab: pilihan ganda (13 soal baru, kata B2 dari Vocab 33, 37, dan 41)', 'instr': 'Urutan opsi diacak. Pilih satu jawaban.', 'qs': qs},
        {'t': 'fill', 'title': 'Vocab: isian (7 soal)', 'instr': 'Ketik satu kata lalu tekan Periksa. Huruf besar tidak berpengaruh.', 'qs': fs}]}


# ---------------------------------------------------------------- Pelafalan
def lafal():
    srcs = [('V33', 'vocab-33-', 'vocab-33', 'r16-v33-'), ('V37', 'vocab-37-', 'vocab-37', 'r16-v37-'), ('V41', 'vocab-41-', 'vocab-41', 'r16-v41-')]
    intro = ('<h3 lang="id">Bunyi dan tekanan yang perlu dijaga (pekan ini)</h3>'
             '<p class="instr" lang="id">Tiap baris punya audio contoh cara ngomongnya: dengarkan, lalu tirukan saat jeda. Tabel pertama dari Vocab 33 (Senin: perubahan iklim dan transisi energi), kedua dari Vocab 37 (Rabu: pendidikan dan keterampilan masa depan), ketiga dari Vocab 41 (Jumat: kesehatan masyarakat dan akses layanan kesehatan).</p>')
    tables = ''
    pw, pp = [], []
    picks_w = {'V33': ['w01', 'w04', 'w11', 'w14'], 'V37': ['w03', 'w06', 'w08', 'w13'], 'V41': ['w03', 'w05', 'w08', 'w12']}
    picks_p = {'V33': ['pair1', 'pair3'], 'V37': ['pair2', 'pair4'], 'V41': ['pair1', 'pair3']}
    titles = {'V33': 'Climate change and the energy transition (Vocab 33)', 'V37': 'Education, lifelong learning, and the future of skills (Vocab 37)', 'V41': 'Public health, mental wellbeing, and access to healthcare (Vocab 41)'}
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
    check = ['Saya mengucap deforestation dengan tekanan di -TA- (de-for-es-TA-tion) dan emissions dengan tekanan di -MI- (e-MI-ssions).',
             'Saya mengucap drought dengan gugus /dr/ tanpa menyisipkan vokal, dan curb sebagai satu vokal panjang /ɝː/ (bukan dua suku).',
             'Saya membedakan aptitude /ˈæp.tə.tuːd/ dari attitude /ˈæt.ə.tuːd/, dan literacy dari literary.',
             'Saya mengucap huruf -ti-, -ci-, dan -ssi- sebagai /ʃ/ pada credential, proficiency, dan emissions.',
             'Saya menekan referral di suku kedua (re-FER-ral) dan stigma di suku pertama (STIG-ma).',
             'Saya mengucap chronic dengan /k/ di awal, dan resilience dengan /z/ (re-ZIL-ience).',
             'Saya menyambung phase out menjadi fay-ZAUT dan brush up on menjadi brush-UP-on tanpa jeda antar kata.']

    def mk(q, opts, why, tip):
        return mcq(q, opts, why, tip)
    qs = [
        mk('Where is the main stress in “deforestation” /diːˌfɔːr.ɪˈsteɪ.ʃən/?',
           ['on the fourth syllable: de-for-es-TA-tion', 'on the first syllable: DE-for-es-ta-tion', 'on the second syllable: de-FOR-es-ta-tion', 'on the last syllable: de-for-es-ta-TION'],
           ['Benar. Kata berakhiran -tion ditekan tepat sebelum akhiran: de-for-es-TA-tion. Suku pertama hanya memiliki tekanan sekunder. Contoh lain: mitiGAtion, eduCAtion.',
            'Suku pertama hanya mendapat tekanan sekunder, bukan tekanan utama. Contoh: “eduCAtion”, bukan “EDucation”.',
            'Suku kedua -for- memiliki tekanan sekunder (tanda ˌ), bukan tekanan utama. Contoh: “reLAtion”, bukan “RElation”.',
            'Akhiran -tion tidak pernah menerima tekanan utama. Contoh: “emisSION” salah; yang benar eMIssion.'],
           'Aturan -tion/-sion: tekanan utama pada suku tepat sebelum akhiran.'),
        mk('Which word contains the /ʃ/ sound (as in “sheep”) in the middle?',
           ['credential', 'curriculum', 'literacy', 'stigma'],
           ['Benar. credential /krɪˈden.ʃəl/: huruf -ti- (dan -ci-) sebelum vokal dibaca /ʃ/. Contoh lain: potential, essential.',
            'curriculum /kəˈrɪk.jə.ləm/ tidak memuat /ʃ/; huruf c dibaca /k/. Contoh: “cut /kʌt/”.',
            'literacy /ˈlɪt.ɚ.ə.si/: huruf c dibaca /s/, bukan /ʃ/. Contoh: “fancy /ˈfæn.si/”.',
            'stigma /ˈstɪɡ.mə/ tidak memuat /ʃ/. Contoh: “enigma /ɪˈnɪɡ.mə/”.'],
           'Huruf -ti-, -ci-, -ssi- di depan vokal sering dibaca /ʃ/ (sh).'),
        mk('Which statement about “offset” is correct?',
           ['The noun is stressed on OFF-, and the verb on -SET.', 'Both the noun and the verb are stressed on -SET.', 'Both the noun and the verb are stressed on OFF-.', 'The noun is stressed on -SET, and the verb on OFF-.'],
           ['Benar. Banyak kata dua suku: kata benda ditekan di suku pertama (an OFFset), kata kerja di suku kedua (to offSET). Contoh: “an INcrease” (n) vs “to inCREASE” (v).',
            'Tekanan di -SET untuk kedua kelas kata tidak lazim; kata benda berpola awal. Contoh: “a REcord” (n) vs “to reCORD” (v).',
            'Kata kerjanya ditekan di akhir, bukan awal. Contoh: “to preSENT” (v), bukan “to PREsent”.',
            'Pola terbalik: kata benda di awal, kata kerja di akhir. Contoh: “a PROject” (n) vs “to proJECT” (v).'],
           'Pola umum kata dua suku: kata benda → tekanan awal; kata kerja → tekanan akhir.'),
        mk('Which pair differs only because one word has an extra /p/ sound?',
           ['aptitude – attitude', 'drought – doubt', 'curb – curve', 'stigma – enigma'],
           ['Benar. aptitude /ˈæp.tə.tuːd/ memuat /p/ yang tidak ada di attitude /ˈæt.ə.tuːd/. Contoh: “Her aptitude for music” vs “a positive attitude”.',
            'drought – doubt berbeda karena drought memuat /r/ (/draʊt/ vs /daʊt/), bukan /p/. Contoh: “a long drought”, “no doubt”.',
            'curb – curve berbeda pada konsonan akhir /b/ vs /v/. Contoh: “curb emissions”, “a curve”.',
            'stigma – enigma berbeda pada bunyi awal dan tekanan: STIG-ma vs e-NIG-ma. Contoh: “a stigma”, “an enigma”.'],
           'Pasangan minimal: cari satu bunyi yang menjadi pembeda. Aptitude punya /p/.'),
        mk('Which word contains the diphthong /aʊ/ as in “drought”?',
           ['outbreak', 'chronic', 'stigma', 'wellbeing'],
           ['Benar. outbreak /ˈaʊt.breɪk/: suku pertama memakai /aʊ/ (gerak dari /a/ ke /ʊ/). Contoh lain: house, sound.',
            'chronic /ˈkrɑː.nɪk/ memakai vokal panjang /ɑː/, bukan diftong. Contoh: “not /nɑːt/”.',
            'stigma /ˈstɪɡ.mə/ memakai vokal pendek /ɪ/. Contoh: “sit /sɪt/”.',
            'wellbeing /ˌwelˈbiː.ɪŋ/ memakai /e/ dan /iː/. Contoh: “bed /bed/”.'],
           'Diftong adalah gerak dari satu bunyi vokal ke bunyi lain dalam satu suku kata: /aʊ/, /eɪ/, /aɪ/, /oʊ/, /ɔɪ/.'),
        mk('Where is the main stress in “epidemic” /ˌep.əˈdem.ɪk/?',
           ['on the third syllable: ep-i-DEM-ic', 'on the first syllable: EP-i-dem-ic', 'on the second syllable: ep-I-dem-ic', 'on the last syllable: ep-i-dem-IC'],
           ['Benar. Akhiran -ic menarik tekanan ke suku tepat sebelumnya: ep-i-DEM-ic. Contoh lain: pandEMic, eCONomic.',
            'Suku pertama hanya mendapat tekanan sekunder (tanda ˌ). Contoh: “EPisode” memang ditekan di awal, tetapi tidak berakhiran -ic.',
            'Suku kedua melemah menjadi /ə/ dan tidak ditekan. Contoh: “about /əˈbaʊt/”: suku pertama lemah.',
            'Akhiran -ic tidak ditekan. Contoh: “chronic” ditekan di awal, “economic” di suku ketiga.'],
           'Akhiran -ic / -ical / -ity / -tion: tekanan tepat sebelum akhiran.'),
        mk('Which word starts with the /k/ sound, although it is spelled “ch”?',
           ['chronic', 'church', 'machine', 'change'],
           ['Benar. chronic /ˈkrɑː.nɪk/: ch dibaca /k/ pada kata berakar Yunani. Contoh lain: chemistry, character.',
            'church /tʃɝːtʃ/: ch dibaca /tʃ/ (seperti “c” dalam “cuci”). Contoh: “cheap /tʃiːp/”.',
            'machine /məˈʃiːn/: ch dibaca /ʃ/ (seperti sh). Contoh: “chef /ʃef/”.',
            'change /tʃeɪndʒ/: ch dibaca /tʃ/. Contoh: “chair /tʃer/”.'],
           'Kata sains dan medis dari Yunani (chronic, chemistry, chaos) memakai ch = /k/.'),
    ]
    return {'id': 'lafal', 'label': '4 · Pelafalan', 'blocks': [
        {'t': 'html', 'html': intro + tables},
        {'t': 'pron', 'title': 'Listen and repeat: 12 kata dari pekan ini', 'instr': 'Tiap audio: kata, jeda 2 detik, kata lagi, jeda 2 detik. Tirukan keras-keras saat jeda. Bacaan dan arti tiap kata selalu tampil di kartu.', 'items': pw, 'check': check},
        {'t': 'pron', 'title': 'Pasangan bunyi dan tekanan yang mirip', 'instr': 'Dengarkan perbedaan tiap pasangan, lalu tirukan.', 'items': pp},
        {'t': 'mcq', 'title': 'Pelafalan: pilihan ganda (7 soal baru)', 'instr': 'Soal tentang tekanan kata, bunyi /ʃ/, diftong, dan huruf yang dibaca tidak seperti ejaan. Pilih satu jawaban.', 'qs': qs}]}
