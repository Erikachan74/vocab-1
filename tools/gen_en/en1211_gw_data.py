# -*- coding: utf-8 -*-
"""Data Grammar+Writing 21 (Inggris B2+, Jumat 11 Des 2026): inversion (utama), passive reporting structures dan mixed conditionals (pendukung). Tema AI dalam kehidupan sehari-hari."""
from html import escape as e

def ex(en, idn): return '<div class="exl"><div>%s</div><div class="gloss tr" lang="id">%s</div></div>' % (en, idn)
def art(head, mean, exs, note):
    return '<article class="gp"><h4 class="gph">%s</h4><p class="mean" lang="id">%s</p><div class="exs">%s</div><p class="note" lang="id">%s</p></article>' % (head, mean, ''.join(ex(a, b) for a, b in exs), note)

POLA1 = ('<h3 lang="id">Pola utama: inversion (pembalikan subjek dan kata bantu) untuk penekanan</h3>'
 '<p class="instr" lang="id">Level B2 sampai C1. Tema sama dengan Listening 22 dan Vocab 21 hari ini: kecerdasan buatan (AI) dalam kehidupan sehari-hari. Bila kalimat diawali ungkapan negatif atau pembatas (<i>never, rarely, not only, only after, no sooner</i>), urutan kata dibalik seperti dalam pertanyaan: <b>ungkapan + kata bantu + subjek + kata kerja</b>. Efeknya formal dan menekankan. Tanpa kata bantu, tambahkan <i>do/does/did</i>.</p>'
 '<div class="tw"><table><thead><tr><th>Urutan biasa</th><th>Dengan inversion</th><th>Catatan</th></tr></thead><tbody>'
 '<tr><td>Algorithms rarely explain themselves.</td><td>Rarely do algorithms explain themselves.</td><td lang="id">rarely/seldom/never + do/does/did</td></tr>'
 '<tr><td>She had never seen so many robots.</td><td>Never had she seen so many robots.</td><td lang="id">kata bantu sudah ada: dibalik saja</td></tr>'
 '<tr><td>The system rejected him, and it gave no reason.</td><td>Not only did the system reject him, but it also gave no reason.</td><td lang="id">not only … but (also): inversi di klausa pertama</td></tr>'
 '<tr><td>The bank reviewed the case only after he complained.</td><td>Only after he complained did the bank review the case.</td><td lang="id">only + keterangan: inversi di klausa utama</td></tr>'
 '<tr><td>We had hardly started when the power went off.</td><td>Hardly had we started when the power went off.</td><td lang="id">hardly/scarcely … when; no sooner … than</td></tr>'
 '</tbody></table></div><div class="exs" style="gap:12px;margin-top:12px">'
 + art('Never, rarely, seldom, little, hardly ever',
  'Kata yang bermakna “hampir tidak pernah” di awal kalimat memicu inversi. <i>Little</i> di awal biasanya bermakna “hampir tidak” (<i>Little did they know …</i>). Dipakai di tulisan formal, pidato, dan berita.',
  [('Rarely do customers read the terms of a smart device.', 'Pelanggan jarang sekali membaca ketentuan perangkat pintar.'), ('Never before had a machine written such a convincing letter.', 'Belum pernah sebelumnya mesin menulis surat yang begitu meyakinkan.'), ('Little did Daniel suspect that his postcode was the problem.', 'Daniel sama sekali tak menyangka bahwa kode posnyalah masalahnya.')],
  'Formal: <i>Seldom has technology changed daily life so quickly.</i> Sehari-hari: <i>Technology has hardly ever changed daily life this fast.</i> Jangan: <i>Rarely algorithms explain</i> (tanpa inversi).')
 + art('Not only … but also; no sooner … than; hardly … when',
  '<i>Not only</i> di awal klausa pertama membalik klausa itu; klausa kedua (<i>but … also</i>) tetap urutan biasa. <i>No sooner … than</i> dan <i>hardly/scarcely … when</i> menyatakan dua kejadian berurutan sangat cepat; kejadian pertama memakai past perfect dan dibalik.',
  [('Not only does the app translate speech, but it also corrects your accent.', 'Aplikasi itu bukan hanya menerjemahkan ucapan, tetapi juga memperbaiki aksenmu.'), ('No sooner had the robots arrived than the first jobs began to change.', 'Begitu robot-robot tiba, pekerjaan-pekerjaan pertama langsung berubah.'), ('Hardly had she opened the file when the system crashed.', 'Baru saja ia membuka berkas ketika sistem mogok.')],
  'Formal: <i>No sooner had the model been released than errors were reported.</i> Sehari-hari: <i>As soon as they released the model, people reported errors.</i> Pasangan: no sooner … THAN, hardly/scarcely … WHEN.')
 + art('Only + keterangan; under no circumstances; on no account',
  '<i>Only after/when/if/then/by …</i> di awal kalimat membalik klausa utama (bukan klausa setelah only). Ungkapan larangan seperti <i>under no circumstances, on no account, at no time</i> juga memicu inversi dan terdengar sangat tegas.',
  [('Only when users can see the reasons does trust in the system grow.', 'Hanya bila pengguna bisa melihat alasannya, kepercayaan pada sistem tumbuh.'), ('Under no circumstances should staff share their passwords.', 'Dalam keadaan apa pun staf tidak boleh membagikan kata sandi mereka.'), ('Only then did she realise the recording had been saved.', 'Baru saat itulah ia sadar rekaman telah tersimpan.')],
  'Formal: <i>On no account must the report be sent without a human check.</i> Sehari-hari: <i>Whatever you do, don’t send the report without someone checking it.</i> Perhatikan: <i>Only after he complained did the bank …</i> (inversi di klausa utama, bukan di klausa after).')
 + '</div>')

POLA2 = ('<h3 lang="id">Pola pendukung 1: passive reporting structures</h3>'
 '<p class="instr" lang="id">Untuk melaporkan pendapat atau kabar umum tanpa menyebut siapa yang berpendapat: <i>say, believe, think, report, expect, consider, know, claim</i>. Dua pola: <b>It is said that + klausa</b> dan <b>Subjek + is said + to-infinitive</b>. Pilihan bentuk infinitifnya mengikuti waktu kejadian.</p>'
 '<div class="tw"><table><thead><tr><th>Waktu kejadian</th><th>Pola dengan subjek</th><th>Contoh</th></tr></thead><tbody>'
 '<tr><td lang="id">sekarang / umum</td><td>is said + to V1</td><td>The software is said to be accurate.</td></tr>'
 '<tr><td lang="id">sedang berlangsung</td><td>is said + to be V-ing</td><td>The bank is reported to be testing its model.</td></tr>'
 '<tr><td lang="id">lebih dulu (lampau)</td><td>is said + to have V3</td><td>The model is believed to have been trained on old data.</td></tr>'
 '<tr><td lang="id">pola dengan it</td><td>It is said that + klausa</td><td>It is expected that robots will take over routine tasks.</td></tr>'
 '</tbody></table></div><div class="exs" style="gap:12px;margin-top:12px">'
 + art('It is said/believed/expected that … dan subjek + is said to …',
  'Kedua pola bermakna sama; pola dengan subjek lebih ringkas. Kata kerja pelaporan yang umum: <i>say, believe, think, consider, know, report, expect, claim, understand, suppose</i>. Past: <i>was said to</i> bila pelaporannya sendiri di masa lalu.',
  [('It is widely believed that automation will change most office jobs.', 'Banyak yang meyakini bahwa otomatisasi akan mengubah sebagian besar pekerjaan kantor.'), ('Automation is widely believed to be changing most office jobs.', 'Otomatisasi diyakini sedang mengubah sebagian besar pekerjaan kantor.'), ('The company was said to have ignored several warnings.', 'Perusahaan itu dikatakan telah mengabaikan beberapa peringatan.')],
  'Formal: <i>The system is reported to have made over a thousand errors.</i> Sehari-hari: <i>People say the system made over a thousand errors.</i> Jangan: <i>It is said to be a mistake</i> bila subjek <i>it</i> tidak jelas; pakai <i>It is said that it was a mistake</i>.')
 + art('Memilih bentuk: to V1, to be V-ing, to have V3',
  'Bandingkan waktu kejadian dengan waktu pelaporan. Bila kejadian sama waktu: <i>to V1</i>; sedang berlangsung: <i>to be V-ing</i>; lebih dulu: <i>to have V3</i>. Pasif di dalamnya juga mungkin: <i>to have been trained</i>.',
  [('The tool is believed to save hours every week.', 'Alat itu diyakini menghemat berjam-jam tiap minggu.'), ('Three firms are understood to be developing similar systems.', 'Tiga perusahaan dipahami sedang mengembangkan sistem serupa.'), ('The algorithm is known to have favoured some postcodes.', 'Algoritma itu diketahui telah menguntungkan beberapa kode pos.')],
  'Formal: <i>The data is thought to have been collected without consent.</i> Sehari-hari: <i>They think the data was taken without anyone agreeing to it.</i> Tanpa subjek yang tepat, kalimat menjadi tidak jelas: tentukan dulu apa yang dibicarakan.')
 + '</div>')

POLA3 = ('<h3 lang="id">Pola pendukung 2: mixed conditionals dan inversi if-clause</h3>'
 '<p class="instr" lang="id">Mixed conditional menggabungkan waktu yang berbeda di klausa <i>if</i> dan klausa hasil. Dua pola paling umum: (a) <b>If + past perfect, would + V1</b> (kejadian lampau yang tak terjadi → akibat sekarang); (b) <b>If + past simple, would have + V3</b> (keadaan umum sekarang → akibat lampau). Dalam bahasa formal, <i>if</i> bisa dibuang dan kata bantu dibalik: <i>Had …, Were …, Should …</i>.</p>'
 '<div class="tw"><table><thead><tr><th>Pola</th><th>Contoh</th><th>Arti</th></tr></thead><tbody>'
 '<tr><td>If + had V3, would + V1</td><td>If the bank had tested its model, it wouldn’t be facing complaints now.</td><td lang="id">lampau → sekarang</td></tr>'
 '<tr><td>If + V2, would have + V3</td><td>If I weren’t so busy, I would have read the report yesterday.</td><td lang="id">keadaan sekarang → lampau</td></tr>'
 '<tr><td>Had + subjek + V3, …</td><td>Had the model been audited, the error would be obvious by now.</td><td lang="id">inversi formal pengganti if</td></tr>'
 '<tr><td>Were + subjek + to V1, … / Should + subjek + V1, …</td><td>Were the system to fail, staff would work manually. / Should you need help, call us.</td><td lang="id">inversi: hipotetis / kemungkinan kecil</td></tr>'
 '</tbody></table></div><div class="exs" style="gap:12px;margin-top:12px">'
 + art('Lampau → sekarang: If + past perfect, would + V1',
  'Dipakai bila kejadian lampau yang tidak terjadi (atau terjadi) menentukan keadaan sekarang. Klausa hasil memakai <i>would/could/might + V1</i> (tanpa have) dan sering ada keterangan waktu sekarang: <i>now, today, by now</i>.',
  [('If Marta had refused the training, she would be unemployed today.', 'Andai Marta menolak pelatihan itu, ia akan menganggur sekarang.'), ('If the engineer had been honest, the staff would trust him more now.', 'Andai sang insinyur jujur, para staf akan lebih percaya padanya sekarang.'), ('If Daniel hadn’t complained, he wouldn’t have his second van now.', 'Andai Daniel tidak mengeluh, ia tak akan punya van keduanya sekarang.')],
  'Formal: <i>Had the company been more transparent, it would enjoy greater public trust.</i> Sehari-hari: <i>If they’d been more open, people would trust them more.</i> Jangan: <i>If I would have known</i> (pakai had known).')
 + art('Sekarang → lampau: If + past simple, would have + V3',
  'Dipakai bila keadaan atau sifat yang berlaku sekarang menjelaskan mengapa sesuatu terjadi (atau tidak) di masa lampau. Klausa <i>if</i> memakai past simple (di sini <i>were</i> untuk semua subjek dalam bahasa formal).',
  [('If she weren’t afraid of technology, she would have bought the smart speaker last year.', 'Andai ia tidak takut pada teknologi, ia sudah membeli pengeras suara pintar tahun lalu.'), ('If he were more careful, he wouldn’t have shared his password.', 'Andai ia lebih berhati-hati, ia tak akan membagikan kata sandinya.'), ('If I spoke Korean, I would have applied for that job.', 'Andai saya bisa berbahasa Korea, saya sudah melamar pekerjaan itu.')],
  'Formal: <i>Were she less sceptical, she would have adopted the tool earlier.</i> Sehari-hari: <i>If she weren’t so doubtful, she’d have tried it ages ago.</i> Bandingkan conditional 3: <i>If she hadn’t been afraid, she would have bought it</i> (keduanya lampau).')
 + art('Inversi dengan Had, Were, Should',
  'Pada bahasa tertulis formal, <i>if</i> dibuang: <i>Had + subjek + V3</i> (= if … had V3), <i>Were + subjek + to V1</i> atau <i>Were + subjek + adjektiva</i> (= if … were), <i>Should + subjek + V1</i> (= if … should/happen to). Bentuk negatif: <i>Had it not been for …</i> (jika bukan karena).',
  [('Had it not been for the review, the error would have gone unnoticed.', 'Seandainya bukan karena tinjauan itu, kesalahannya akan lolos tanpa disadari.'), ('Were the system to fail, humans would take over.', 'Seandainya sistem gagal, manusia akan mengambil alih.'), ('Should you wish to opt out, please use the form below.', 'Bila Anda ingin memilih keluar, silakan gunakan formulir di bawah.')],
  'Formal: <i>Should any problems arise, please contact the helpdesk.</i> Sehari-hari: <i>If anything goes wrong, just call the helpdesk.</i> Tidak ada kontraksi dengan inversi: <i>Hadn’t she known …</i> tidak dipakai; pakai <i>Had she not known …</i>.')
 + '</div>')

CLOZE_TEXT = ("Few technologies have spread into everyday life as quickly as artificial intelligence. Rarely (1) ____ a week pass without a new product that promises to write, translate or diagnose faster than any human. Companies are said (2) ____ billions of dollars on such tools last year alone, and it is easy to see why. Not only (3) ____ the software save time, but it also reduces routine errors. Yet critics point out that many systems are a black box, and that nobody can say exactly how a decision was reached. Had developers (4) ____ their programs on a wider range of data, many of the early mistakes would never have occurred. It is widely (5) ____ that workers in routine jobs face the greatest risk, although experts disagree about how many roles will actually disappear. Some employers have already begun to (6) ____ their staff, paying for courses in data skills. Only after the bank had explained its decision (7) ____ Daniel feel less helpless. If the industry (8) ____ more open from the start, it would have far less distrust to overcome today.")
CLOZE_QS = [
 dict(q="Gap 1: “Rarely (1) ____ a week pass without a new product…”", opts=["does", "is", "has", "do"], ans=0,
  why=["Benar. Rarely di awal → inversi: Rarely does + subjek + V1. Contoh: “Rarely does he arrive on time.” = Ia jarang sekali datang tepat waktu.", "is tidak cocok: bukan pasif atau be. Contoh: “Rarely is a week quiet.” (be + adjektiva) memerlukan adjektiva, bukan V1.", "has memerlukan V3 (Rarely has a week passed). Di sini kata kerja pass sudah bentuk dasar, jadi bukan has. Contoh: “Rarely has a week passed …” (benar, bentuk lain).", "do tidak cocok dengan subjek tunggal a week. Contoh: “Rarely do weeks pass …” (subjek jamak)."],
  tip="Rarely/Never/Seldom + do/does/did + subjek + V1."),
 dict(q="Gap 2: “Companies are said (2) ____ billions of dollars on such tools last year alone…”", opts=["to have spent", "to spend", "spending", "that they spent"], ans=0,
  why=["Benar. Pelaporan tentang kejadian yang sudah lampau (last year) → to have + V3. Contoh: “He is said to have left early.” = Dikatakan ia pulang lebih awal.", "to spend menyatakan kejadian sekarang atau umum; di sini kejadiannya last year. Contoh: “They are said to spend a lot.” = Mereka dikatakan banyak mengeluarkan uang (kebiasaan).", "spending tidak bisa mengikuti is said. Contoh: “They are said to be spending …” (berlangsung).", "that they spent memerlukan pola it is said that. Contoh: “It is said that they spent billions.” (bukan Companies are said that)."],
  tip="Kejadian lebih dulu daripada pelaporan → to have + V3."),
 dict(q="Gap 3: “Not only (3) ____ the software save time, but it also reduces routine errors.”", opts=["does", "do", "is", "has"], ans=0,
  why=["Benar. Not only di awal klausa → inversi; present simple tanpa auxiliary → does + subjek + V1. Contoh: “Not only does she sing, but she also dances.” = Ia bukan hanya menyanyi, tetapi juga menari.", "do untuk subjek jamak; the software tunggal. Contoh: “Not only do students pay, …” (jamak).", "is membutuhkan V-ing atau adjektiva. Contoh: “Not only is it fast, but …” (adjektiva).", "has membutuhkan V3. Contoh: “Not only has it saved time, …” (perfect)."],
  tip="Not only + does/do/did + subjek + V1, but … also …"),
 dict(q="Gap 4: “Had developers (4) ____ their programs on a wider range of data, many of the early mistakes would never have occurred.”", opts=["tested", "test", "tests", "to test"], ans=0,
  why=["Benar. Had + subjek + V3 = if developers had tested (conditional 3 dengan inversi). Contoh: “Had she known, she would have called.” = Seandainya ia tahu, ia sudah menelepon.", "test (bentuk dasar) tidak bisa mengikuti Had inversi. Contoh: “Should developers test …” (pakai should).", "tests salah bentuk setelah Had. Contoh: “If developer tests …” (tidak cocok dengan konteks).", "to test (infinitif) tidak bisa mengikuti Had + subjek. Contoh: “They want to test the program.” = Mereka ingin menguji program itu."],
  tip="Had + subjek + V3 = If + subjek + had V3."),
 dict(q="Gap 5: “It is widely (5) ____ that workers in routine jobs face the greatest risk…”", opts=["believed", "believe", "believing", "belief"], ans=0,
  why=["Benar. It is widely believed that … = pola pelaporan pasif. Contoh: “It is widely known that smoking is harmful.” = Diketahui luas bahwa merokok berbahaya.", "believe (V1) tidak bisa setelah is dalam pasif. Contoh: “Many believe that …” (aktif).", "believing bermakna aktif/berlangsung. Contoh: “She is believing it.” (tidak lazim untuk kata kerja stative).", "belief = kata benda. Contoh: “It is a common belief that …” (pola lain)."],
  tip="It is + V3 (said/believed/thought/known) + that-clause."),
 dict(q="Gap 6: “Some employers have already begun to (6) ____ their staff, paying for courses in data skills.”", opts=["upskill", "downsize", "overlook", "outsource"], ans=0,
  why=["Benar. upskill = meningkatkan keterampilan; sesuai konteks membayar kursus. Contoh: “We upskill our nurses every year.” = Kami meningkatkan keterampilan perawat kami tiap tahun.", "downsize = mengurangi jumlah pegawai; berlawanan dengan membayar kursus. Contoh: “The firm downsized last year.” = Perusahaan merampingkan pegawai tahun lalu.", "overlook = mengabaikan. Contoh: “They overlooked the error.” = Mereka mengabaikan kesalahan itu.", "outsource = menyerahkan pekerjaan ke pihak luar. Contoh: “They outsource their IT.” = Mereka mengalihdayakan TI."],
  tip="upskill staff = beri pelatihan; downsize = kurangi pegawai."),
 dict(q="Gap 7: “Only after the bank had explained its decision (7) ____ Daniel feel less helpless.”", opts=["did", "does", "has", "is"], ans=0,
  why=["Benar. Only after + klausa → inversi di klausa utama; past simple → did + subjek + V1. Contoh: “Only after she apologised did he calm down.” = Baru setelah ia meminta maaf, ia tenang.", "does present simple; konteks lampau (had explained). Contoh: “Only now does he understand.” (sekarang).", "has + V3; setelah has harus V3 (felt). Contoh: “Only recently has he felt better.” (perfect).", "is butuh adjektiva/V-ing. Contoh: “Only after lunch is he calm.” (be + adjektiva)."],
  tip="Only after/when + klausa + did/does + subjek + V1."),
 dict(q="Gap 8: “If the industry (8) ____ more open from the start, it would have far less distrust to overcome today.”", opts=["had been", "were", "was being", "has been"], ans=0,
  why=["Benar. Mixed conditional: If + past perfect (had been) → akibat sekarang (would have … today). Contoh: “If I had slept, I would feel better now.” = Andai saya tidur, saya akan lebih segar sekarang.", "were bermakna keadaan sekarang; sedangkan “from the start” lampau. Contoh: “If the industry were open now, …” (conditional 2).", "was being menyatakan proses; tidak cocok. Contoh: “If it was being tested, …” (kontinu).", "has been tidak dipakai dalam klausa if untuk pengandaian tak nyata. Contoh: “If it has been tested, we’ll know.” (kondisi nyata)."],
  tip="Lampau yang tidak terjadi → akibat sekarang: had V3 … would V1."),
]
