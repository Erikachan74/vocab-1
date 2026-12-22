# -*- coding: utf-8 -*-
"""Data Grammar+Writing 37 (Inggris B2+, Rabu 23 Des 2026): narrative tenses dan kebiasaan masa lalu (utama); suggest that / would rather / it's high time / as if (pendukung); penghubung wacana untuk esai (pendukung). Tema education, lifelong learning, and the future of skills."""
from html import escape as e

def ex(en, idn): return '<div class="exl"><div>%s</div><div class="gloss tr" lang="id">%s</div></div>' % (en, idn)
def art(head, mean, exs, note):
    return '<article class="gp"><h4 class="gph">%s</h4><p class="mean" lang="id">%s</p><div class="exs">%s</div><p class="note" lang="id">%s</p></article>' % (head, mean, ''.join(ex(a, b) for a, b in exs), note)

POLA1 = ('<h3 lang="id">Pola utama: narrative tenses dan kebiasaan masa lalu (past continuous, past perfect, used to, would, be used to, get used to)</h3>'
 '<p class="instr" lang="id">Level B2 sampai C1. Tema sama dengan Listening 38 dan Vocab 37 hari ini: pendidikan dan pembelajaran sepanjang hayat. Untuk bercerita tentang pengalaman belajar kita memakai kombinasi tenses supaya urutan kejadian jelas: <b>apa yang sedang berlangsung</b> (past continuous), <b>apa yang sudah terjadi lebih dulu</b> (past perfect), <b>apa yang dulu rutin</b> (used to / would), dan <b>apa yang sudah terbiasa</b> (be used to / get used to + V-ing).</p>'
 '<div class="tw"><table><thead><tr><th>Fungsi</th><th>Pola</th><th>Contoh</th></tr></thead><tbody>'
 '<tr><td lang="id">Kejadian utama berurutan</td><td>past simple</td><td>She enrolled in an evening course and started in September.</td></tr>'
 '<tr><td lang="id">Latar yang sedang berlangsung</td><td>past continuous (was / were + V-ing)</td><td>While the tutor was explaining the task, a student walked in.</td></tr>'
 '<tr><td lang="id">Sudah terjadi lebih dulu</td><td>past perfect (had + V3)</td><td>By the time the results came out, she had completed three assignments.</td></tr>'
 '<tr><td lang="id">Proses yang berlangsung sampai titik lampau</td><td>past perfect continuous (had been + V-ing)</td><td>She had been working in a bakery for ten years before she enrolled.</td></tr>'
 '<tr><td lang="id">Kebiasaan atau keadaan dulu</td><td>used to + V1 (kebiasaan dan keadaan); would + V1 (hanya kebiasaan)</td><td>We used to have a small library. We would read there every Friday.</td></tr>'
 '<tr><td lang="id">Sudah terbiasa</td><td>be used to + V-ing / nomina</td><td>I am used to studying late at night.</td></tr>'
 '<tr><td lang="id">Menjadi terbiasa</td><td>get / become used to + V-ing / nomina</td><td>She soon got used to taking notes in lectures.</td></tr>'
 '</tbody></table></div><div class="exs" style="gap:12px;margin-top:12px">'
 + art('Narrative tenses: past simple, past continuous, past perfect, past perfect continuous',
  'Cerita yang jelas punya <b>tulang punggung</b> (past simple: kejadian utama berurutan), <b>latar</b> (past continuous: yang sedang berlangsung saat kejadian terjadi), dan <b>kejadian lebih awal</b> (past perfect: sudah selesai sebelum kejadian utama). Past perfect continuous menekankan <b>lamanya proses</b> sebelum titik itu: <i>She had been preparing for six months when the exam was cancelled</i>. Jangan memakai past perfect bila urutan sudah jelas dari kata <i>after / before</i>, kecuali ingin menekankan.',
  [('While the lecturer was giving the instructions, a student walked in late.', 'Ketika dosen sedang memberi instruksi, seorang mahasiswa masuk terlambat.'), ('By the time the results arrived, she had already applied for a scholarship.', 'Pada saat hasilnya keluar, ia sudah mengajukan beasiswa.'), ('He had been studying for three hours when the power went off.', 'Ia sudah belajar tiga jam ketika listrik padam.')],
  'Formal: <i>Prior to enrolling, she had worked in catering for a decade.</i> Sehari-hari: <i>She’d been working in a café for ages before she started the course.</i> Jangan: <i>When I arrived, the class already started</i>; benar: <i>had already started</i>. Jangan: <i>I was knowing</i>; kata kerja keadaan (know, understand, belong) tidak dipakai dengan bentuk -ing.')
 + art('Kebiasaan masa lalu: used to dan would',
  '<i>Used to + V1</i> menyatakan <b>kebiasaan dan keadaan</b> yang sudah tidak berlaku: <i>We used to have a library</i> (keadaan), <i>He used to walk to school</i> (kebiasaan). <i>Would + V1</i> hanya untuk <b>kebiasaan berulang</b>, bukan keadaan: <i>Every Friday we would read together</i>, tetapi bukan <i>We would have a library</i>. Bentuk negatif dan tanya: <i>didn’t use to / Did you use to …?</i> (tanpa d). Gunakan <i>used to</i> lebih dulu untuk membuka konteks, lalu <i>would</i> untuk rincian.',
  [('When my grandfather was a boy, pupils used to learn poems by rote.', 'Ketika kakek saya kecil, murid-murid dulu belajar puisi dengan menghafal.'), ('Our teacher would start every lesson with a short quiz and then hand back the homework.', 'Guru kami biasa memulai setiap pelajaran dengan kuis singkat lalu membagikan kembali PR.'), ('There used to be a vocational school on this street, but it closed in 2015.', 'Dulu ada sekolah kejuruan di jalan ini, tetapi sekolah itu tutup pada 2015.')],
  'Formal: <i>In the past, students were accustomed to learning by rote.</i> Sehari-hari: <i>We used to cram the night before.</i> Jangan: <i>I used to studying</i>; benar: <i>I used to study</i> (kebiasaan lampau) atau <i>I am used to studying</i> (sudah terbiasa). Jangan: <i>We would live in a village</i> (keadaan); benar: <i>We used to live</i>.')
 + art('Terbiasa: be used to dan get used to + V-ing',
  '<i>Be used to + V-ing / nomina</i> berarti <b>sudah terbiasa</b>: <i>She is used to living on campus</i>. <i>Get / become used to + V-ing</i> berarti <b>proses menjadi terbiasa</b>: <i>It took her a month to get used to the workload</i>. Perhatikan bahwa <i>to</i> di sini adalah preposisi, jadi sesudahnya <b>V-ing atau nomina</b>, bukan V1. Bandingkan: <i>I used to walk</i> (dulu, V1) dan <i>I am used to walking</i> (terbiasa, V-ing).',
  [('At first she was not used to sitting in a classroom for six hours a day.', 'Pada awalnya ia belum terbiasa duduk di kelas selama enam jam sehari.'), ('International students usually get used to the new system within a few weeks.', 'Mahasiswa internasional biasanya terbiasa dengan sistem baru dalam beberapa minggu.'), ('Learning a new language as an adult takes time, but you will get used to making mistakes.', 'Belajar bahasa baru saat dewasa memerlukan waktu, tetapi kamu akan terbiasa membuat kesalahan.')],
  'Formal: <i>Students must become accustomed to the demands of independent study.</i> Sehari-hari: <i>You’ll get the hang of it soon.</i> Jangan: <i>I am used to get up early</i>; benar: <i>I am used to getting up early</i>. Jangan: <i>I got used to the course</i> dengan arti dulu rutin; itu berarti <i>menjadi terbiasa</i>.')
 + '</div>')

POLA2 = ('<h3 lang="id">Pola pendukung 1: saran, keinginan, dan perbandingan tidak nyata (suggest that, would rather, it’s high time, as if)</h3>'
 '<p class="instr" lang="id">Dalam esai dan diskusi tentang pendidikan kita sering memberi saran atau mengkritik keadaan sekarang. Beberapa struktur memakai bentuk kata kerja yang <b>tidak sesuai kala</b>: bentuk dasar (V1) sesudah <i>suggest / recommend / insist / demand that</i>, dan <b>past simple</b> untuk situasi sekarang atau mendatang sesudah <i>it’s (high) time</i>, <i>would rather</i>, dan <i>as if / as though</i>.</p>'
 '<div class="tw"><table><thead><tr><th>Pola</th><th>Contoh</th><th>Makna</th></tr></thead><tbody>'
 '<tr><td>suggest / recommend / insist / demand + (that) + subjek + (should) + V1</td><td>The report recommends that every school introduce a mentoring scheme.</td><td lang="id">saran atau tuntutan formal (V1 untuk semua subjek)</td></tr>'
 '<tr><td>It is (high / about) time + subjek + past simple</td><td>It is high time schools took digital literacy seriously.</td><td lang="id">seharusnya sudah dilakukan sekarang</td></tr>'
 '<tr><td>would rather + V1 (subjek sama)</td><td>I would rather study in the morning.</td><td lang="id">lebih suka</td></tr>'
 '<tr><td>would rather + subjek baru + past simple</td><td>I would rather you handed in the essay on Monday.</td><td lang="id">lebih suka orang lain melakukan</td></tr>'
 '<tr><td>had better + V1</td><td>You had better check the deadline today.</td><td lang="id">sebaiknya (peringatan)</td></tr>'
 '<tr><td>as if / as though + past simple</td><td>He talks as if he knew everything about the subject.</td><td lang="id">seolah-olah (tidak benar)</td></tr>'
 '</tbody></table></div><div class="exs" style="gap:12px;margin-top:12px">'
 + art('Memberi saran dan tuntutan: suggest, recommend, insist, demand + that',
  'Setelah <i>suggest, recommend, propose, insist, demand, request</i>, klausa <i>that</i> memakai <b>bentuk dasar (V1) untuk semua subjek</b>, tanpa -s dan tanpa kala: <i>The tutor insisted that she resubmit the essay</i>. Dalam bahasa Inggris Britania sering dipakai <i>should + V1</i>: <i>recommended that she should resubmit</i>. Setelah <i>suggest</i> juga mungkin V-ing: <i>She suggested taking a break</i>, tetapi bukan <i>suggested me to take</i>.',
  [('The committee proposed that the exam be postponed until the following week.', 'Panitia mengusulkan agar ujian ditunda sampai minggu berikutnya.'), ('She insisted that every student attend the first workshop.', 'Ia bersikeras agar setiap mahasiswa menghadiri lokakarya pertama.'), ('Employers have demanded that universities teach more transferable skills.', 'Para pemberi kerja menuntut agar universitas mengajarkan lebih banyak keterampilan yang dapat dialihkan.')],
  'Formal: <i>It is recommended that applicants submit their credentials by 1 March.</i> Sehari-hari: <i>They said we should send our certificates by March.</i> Jangan: <i>suggested that he takes</i>; benar: <i>suggested that he take / should take</i>. Jangan: <i>suggested me to apply</i>; benar: <i>suggested that I apply</i>.')
 + art('Kritik dan keinginan: it’s high time, would rather, as if',
  '<i>It is (high / about) time + subjek + past simple</i> berarti <b>sudah waktunya (bahkan terlambat)</b>, walau maknanya sekarang: <i>It is high time we reformed the curriculum</i>. <i>Would rather + subjek baru + past simple</i> menyatakan <b>lebih suka orang lain melakukan</b>: <i>I would rather you didn’t use your phone in class</i>. <i>As if / as though + past simple</i> menyatakan perbandingan <b>tidak nyata</b>: <i>He behaves as if he owned the school</i>. Past simple di sini tidak menunjukkan masa lalu, melainkan jarak dari kenyataan.',
  [('It is about time the government invested in adult education.', 'Sudah waktunya pemerintah berinvestasi pada pendidikan orang dewasa.'), ('I would rather you didn’t rely on rote learning before the test.', 'Saya lebih suka kamu tidak bergantung pada hafalan sebelum ujian.'), ('She speaks as though she had studied in Paris, but she has never left the country.', 'Ia berbicara seolah-olah pernah belajar di Paris, padahal ia tidak pernah meninggalkan negaranya.')],
  'Formal: <i>It is imperative that the curriculum be revised.</i> Sehari-hari: <i>It’s about time they changed the exams.</i> Jangan: <i>It is time that we change</i> untuk kritik; lebih tepat <i>It is high time we changed</i>. Jangan: <i>I would rather you to go</i>; benar: <i>I would rather you went</i>.')
 + '</div>')

POLA3 = ('<h3 lang="id">Pola pendukung 2: penghubung wacana untuk esai (moreover, for instance, that said, as a result, in short)</h3>'
 '<p class="instr" lang="id">Esai B2 sampai C1 dinilai dari <b>organisation</b>: gagasan harus mengalir dan dihubungkan dengan jelas. Pilih penghubung menurut <b>fungsinya</b> dan perhatikan posisi serta tanda baca: penghubung di awal kalimat diikuti koma, sedangkan <i>however / therefore</i> di tengah dipisah dua koma atau titik koma.</p>'
 '<div class="tw"><table><thead><tr><th>Fungsi</th><th>Penghubung</th><th>Contoh</th></tr></thead><tbody>'
 '<tr><td lang="id">Menambah</td><td>moreover, furthermore, in addition, what is more</td><td>Moreover, apprenticeships give young people a salary while they learn.</td></tr>'
 '<tr><td lang="id">Memberi contoh</td><td>for instance, for example, such as, in particular</td><td>Many skills, for instance teamwork, transfer easily between jobs.</td></tr>'
 '<tr><td lang="id">Mengakui lalu menyanggah</td><td>that said, even so, nevertheless, admittedly … but</td><td>Rote learning is boring. That said, it is useful for basic facts.</td></tr>'
 '<tr><td lang="id">Menyatakan akibat</td><td>as a result, consequently, therefore, hence</td><td>Fees have risen. As a result, fewer students can afford to study abroad.</td></tr>'
 '<tr><td lang="id">Mengurutkan</td><td>firstly, secondly, finally; to begin with; subsequently</td><td>To begin with, schools should teach digital literacy.</td></tr>'
 '<tr><td lang="id">Menyimpulkan</td><td>in short, to sum up, on balance, in conclusion</td><td>On balance, the benefits of vocational training outweigh its drawbacks.</td></tr>'
 '</tbody></table></div><div class="exs" style="gap:12px;margin-top:12px">'
 + art('Menambah, memberi contoh, dan mengakui lawan pendapat',
  '<i>Moreover / furthermore / in addition</i> menambah argumen yang <b>sejalan</b> dan biasanya di awal kalimat dengan koma. <i>For instance / for example</i> memperkenalkan contoh, boleh di awal atau tengah kalimat dengan koma. Untuk membuat argumen terasa seimbang, gunakan <i>that said / even so / admittedly</i> sesudah mengakui poin lawan. Satu penghubung yang tepat lebih baik daripada tiga penghubung berturut-turut.',
  [('Many employers value attitude as well as grades. Moreover, they expect new staff to learn quickly.', 'Banyak pemberi kerja menghargai sikap sekaligus nilai. Selain itu, mereka mengharapkan staf baru cepat belajar.'), ('Some subjects, for instance coding and statistics, are now taught in primary schools.', 'Beberapa mata pelajaran, misalnya pemrograman dan statistik, kini diajarkan di sekolah dasar.'), ('Online courses are cheap and flexible. That said, many learners drop out before the final module.', 'Kursus daring murah dan fleksibel. Meski begitu, banyak peserta putus sebelum modul terakhir.')],
  'Formal: <i>Furthermore, it should be noted that …</i> Sehari-hari: <i>Plus, …</i> / <i>Also, …</i> Jangan: <i>Moreover, but …</i>; penghubung dan <i>but</i> tidak digabung. Jangan: <i>For example: teamwork</i> dengan titik dua dalam esai; benar: <i>for example, teamwork</i>.')
 + art('Akibat, urutan, dan kesimpulan',
  '<i>As a result / consequently / therefore</i> menunjukkan <b>akibat</b>: <i>Costs rose. Consequently, fewer students applied</i>. <i>Therefore</i> sering di tengah klausa dengan dua koma: <i>Costs rose; fewer students, therefore, applied</i>. Urutan: <i>To begin with … In addition … Finally …</i>. Kesimpulan: <i>On balance / In short / To sum up</i>; jangan memperkenalkan argumen baru di paragraf kesimpulan. Hindari mengawali setiap kalimat dengan penghubung.',
  [('Students were given little guidance. As a result, many of them dropped out in the first term.', 'Mahasiswa mendapat sedikit bimbingan. Akibatnya, banyak dari mereka putus pada semester pertama.'), ('To begin with, the curriculum should include practical skills; finally, schools should offer mentors.', 'Pertama, kurikulum harus memuat keterampilan praktis; terakhir, sekolah harus menyediakan mentor.'), ('On balance, the advantages of lifelong learning outweigh the cost.', 'Secara keseluruhan, keuntungan pembelajaran sepanjang hayat melebihi biayanya.')],
  'Formal: <i>It follows that further investment is required.</i> Sehari-hari: <i>So, basically, we need more money.</i> Jangan: <i>Because of this, therefore …</i> (dua penghubung akibat); pilih satu. Jangan: <i>In conclusion, firstly …</i>; <i>in conclusion</i> hanya untuk paragraf terakhir.')
 + '</div>')

CLOZE_TEXT = ("When Amara left school at sixteen, she never imagined that she (1) ____ again. For years she worked in a bakery, where she (2) ____ up at four every morning, and she had almost forgotten what a classroom looked like. Then the bakery closed down. Her former manager suggested that she (3) ____ an evening course in business, so she enrolled, although she was not used (4) ____ in a classroom. At first she struggled; while her classmates were taking notes quickly, she (5) ____ to understand the vocabulary. By the end of the term, however, she (6) ____ three assignments, and her tutor said that it was high time she (7) ____ her own company. “I would rather we (8) ____ about it after the exams,” Amara replied with a smile. She had learned the ropes of the course, and she no longer felt like an outsider among the younger students. Many of them later asked her for advice, and she gladly became their informal mentor.")
CLOZE_QS = [
 dict(q="Gap 1: “…she never imagined that she (1) ____ again.”", opts=["would study", "was studying", "had studied", "will study"], ans=0,
  why=["Benar. would + V1 = future in the past (masa depan dari sudut pandang lampau): imagined that she would study. Contoh: “She knew she would win.”",
       "was studying (past continuous) menyatakan proses yang sedang berlangsung, bukan prediksi. Contoh: “She was studying when I called.”",
       "had studied berarti sudah belajar sebelum titik lampau itu; konteksnya justru tentang masa depan. Contoh: “She had studied before she left.”",
       "will study memakai kala sekarang-depan dan tidak cocok dengan imagined (lampau). Contoh: “She says she will study.”"],
  tip="Kata kerja pelaporan lampau (imagined, thought, knew) + would + V1 untuk masa depan dalam cerita."),
 dict(q="Gap 2: “…a bakery, where she (2) ____ up at four every morning…”", opts=["used to get", "was used to get", "used to getting", "got used to get"], ans=0,
  why=["Benar. used to + V1 = kebiasaan lampau. Contoh: “She used to get up at five.”",
       "was used to harus diikuti V-ing (was used to getting), bukan V1. Contoh: “She was used to getting up early.”",
       "used to getting mencampur dua pola; benar used to get (kebiasaan) atau be used to getting (terbiasa). Contoh: “I am used to getting up early.”",
       "got used to + V-ing berarti menjadi terbiasa, bukan got used to get. Contoh: “She got used to getting up early.”"],
  tip="used to + V1 (dulu) ≠ be/get used to + V-ing (terbiasa)."),
 dict(q="Gap 3: “Her former manager suggested that she (3) ____ an evening course in business…”", opts=["take", "taking", "to take", "will take"], ans=0,
  why=["Benar. suggested that + subjek + V1 (bentuk dasar), bukan takes atau took. Contoh: “She suggested that he apply.”",
       "taking dipakai tanpa that: suggested taking. Contoh: “She suggested taking a course.”",
       "to take tidak dipakai setelah suggest; gunakan that-clause atau V-ing. Contoh: “She suggested that I take a course.”",
       "will take memakai kala yang tidak sesuai dengan suggested. Contoh: “She said that she will take.”"],
  tip="suggest / recommend / insist that + subjek + V1 (atau should + V1)."),
 dict(q="Gap 4: “…although she was not used (4) ____ in a classroom.”", opts=["to sitting", "to sit", "sitting", "for sitting"], ans=0,
  why=["Benar. be used to + V-ing: to adalah preposisi. Contoh: “I am used to sitting for hours.”",
       "to sit (V1) dipakai pada used to (kebiasaan lampau), bukan be used to. Contoh: “I used to sit at the back.”",
       "sitting tanpa to tidak lengkap; pola tetap be used to + V-ing. Contoh: “She was not used to it.”",
       "for sitting tidak membentuk pola be used to. Contoh: “a chair for sitting”."],
  tip="be used to + V-ing / nomina; to = preposisi."),
 dict(q="Gap 5: “…while her classmates were taking notes quickly, she (5) ____ to understand the vocabulary.”", opts=["was still trying", "still tried", "had still tried", "has still been trying"], ans=0,
  why=["Benar. was still trying (past continuous) = latar yang sedang berlangsung bersamaan dengan were taking. Contoh: “While he was cooking, she was reading.”",
       "still tried (past simple) menyatakan kejadian utama, bukan proses paralel. Contoh: “She still tried again yesterday.”",
       "had still tried menyatakan lebih dulu dari titik lampau lain; tidak ada titik itu. Contoh: “She had tried before.”",
       "has still been trying memakai present perfect continuous yang tidak cocok dalam cerita lampau. Contoh: “She has been trying since morning.”"],
  tip="while + past continuous untuk dua proses paralel di masa lalu."),
 dict(q="Gap 6: “By the end of the term, however, she (6) ____ three assignments…”", opts=["had completed", "has completed", "was completing", "would complete"], ans=0,
  why=["Benar. by + titik lampau → past perfect (had completed). Contoh: “By June, he had finished the book.”",
       "has completed (present perfect) menunjukkan hasil sekarang, tidak cocok dengan cerita lampau. Contoh: “She has completed the form.”",
       "was completing menyatakan proses yang sedang berlangsung, bukan hasil sampai akhir semester. Contoh: “She was completing it when I came.”",
       "would complete menyatakan kebiasaan atau masa depan dalam cerita. Contoh: “She said she would complete it.”"],
  tip="By the end of + masa lampau → had + V3."),
 dict(q="Gap 7: “…her tutor said that it was high time she (7) ____ her own company.”", opts=["started", "start", "will start", "starting"], ans=0,
  why=["Benar. It is / was high time + subjek + past simple. Contoh: “It is high time you went home.”",
       "start (V1) tidak dipakai setelah high time. Contoh: “It is time to start.” (it’s time + to V1 tanpa subjek).",
       "will start tidak dipakai setelah high time. Contoh: “It is time we left.”",
       "starting tidak membentuk klausa lengkap. Contoh: “It is high time for starting.” (tidak lazim)."],
  tip="It is (high) time + subjek + past simple; atau It is time to + V1."),
 dict(q="Gap 8: “‘I would rather we (8) ____ about it after the exams,’ Amara replied…”", opts=["talked", "talk", "will talk", "to talk"], ans=0,
  why=["Benar. would rather + subjek baru + past simple (arti sekarang atau mendatang). Contoh: “I would rather you waited.”",
       "talk (V1) dipakai pada would rather + V1 dengan subjek yang sama. Contoh: “I would rather talk later.”",
       "will talk tidak dipakai setelah would rather. Contoh: “I would rather we discussed it.”",
       "to talk tidak dipakai setelah would rather. Contoh: “I would rather not go.”"],
  tip="would rather + V1 (subjek sama); would rather + subjek baru + past simple."),
]

OPEN_TEXT = ("Lifelong learning, once seen as a hobby for retired people, (1) ____ become a necessity. Technology is changing so quickly (2) ____ skills learned at school are often out of date within a decade. As a result, many employers expect their staff to brush up (3) ____ their knowledge regularly. When my father was young, he (4) ____ to stay in the same job for forty years, but nobody can expect that nowadays. Experts therefore recommend (5) ____ workers set aside a few hours each week for study. It is high time that governments (6) ____ more in adult education, rather than relying on young people alone to power the economy. Admittedly, not every employee has the time or money to take extra courses. Even so, a short online module or a conversation with a mentor can make a real difference, and workers who invest in their own skills are far less likely to be left behind.")
OPEN_QS = [
 dict(q="Gap 1: “Lifelong learning, once seen as a hobby for retired people, (1) ____ become a necessity.”", ans=["has"], show="<b>has</b>",
  e="present perfect (has + V3) untuk perubahan dari masa lalu sampai sekarang. Contoh: “Education has become expensive.”", hint="satu kata", tip="has / have + V3."),
 dict(q="Gap 2: “Technology is changing so quickly (2) ____ skills learned at school are often out of date…”", ans=["that"], show="<b>that</b>",
  e="so + adverbia + that = begitu … sehingga. Contoh: “She spoke so fast that nobody understood.”", hint="satu kata", tip="so … that."),
 dict(q="Gap 3: “…staff to brush up (3) ____ their knowledge regularly.”", ans=["on"], show="<b>on</b>",
  e="brush up on + bidang = menyegarkan kembali. Contoh: “brush up on your grammar”.", hint="satu kata", tip="brush up on."),
 dict(q="Gap 4: “When my father was young, he (4) ____ to stay in the same job for forty years…”", ans=["used"], show="<b>used</b>",
  e="used to + V1 = kebiasaan lampau yang tidak berlaku lagi. Contoh: “People used to write letters.”", hint="satu kata", tip="used to + V1."),
 dict(q="Gap 5: “Experts therefore recommend (5) ____ workers set aside a few hours each week for study.”", ans=["that"], show="<b>that</b>",
  e="recommend that + subjek + V1 (set). Contoh: “They recommend that students read widely.”", hint="satu kata", tip="recommend that + subjek + V1."),
 dict(q="Gap 6: “It is high time that governments (6) ____ more in adult education…”", ans=["invested"], show="<b>invested</b>",
  e="It is high time + subjek + past simple. Contoh: “It is high time they invested in schools.”", hint="satu kata, kata kerja bentuk lampau", tip="high time + past simple."),
]
