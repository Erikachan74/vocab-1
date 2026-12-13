# -*- coding: utf-8 -*-
"""Data Grammar+Writing 23 (Inggris B2+, Senin 14 Des 2026): modal perfects (utama), future perfect simple/continuous dan concessive clauses (pendukung). Tema remote work, burnout, dan work-life balance."""
from html import escape as e

def ex(en, idn): return '<div class="exl"><div>%s</div><div class="gloss tr" lang="id">%s</div></div>' % (en, idn)
def art(head, mean, exs, note):
    return '<article class="gp"><h4 class="gph">%s</h4><p class="mean" lang="id">%s</p><div class="exs">%s</div><p class="note" lang="id">%s</p></article>' % (head, mean, ''.join(ex(a, b) for a, b in exs), note)

POLA1 = ('<h3 lang="id">Pola utama: modal perfects (must have, can’t have, might have, should have, needn’t have)</h3>'
 '<p class="instr" lang="id">Level B2 sampai C1. Tema sama dengan Listening 24 dan Vocab 23 hari ini: remote work, burnout, dan work-life balance. Rumus: <b>modal + have + V3</b> (bentuk berlangsung: <b>modal + have been + V-ing</b>). Dua fungsi besar: (1) <b>deduksi tentang masa lampau</b> (seberapa yakin kita) dan (2) <b>kritik, penyesalan, atau hal yang tidak perlu</b> pada kejadian lampau.</p>'
 '<div class="tw"><table><thead><tr><th>Bentuk</th><th>Contoh</th><th>Fungsi</th></tr></thead><tbody>'
 '<tr><td>must have + V3</td><td>She must have been exhausted after the deadline.</td><td lang="id">hampir pasti (positif)</td></tr>'
 '<tr><td>can’t / couldn’t have + V3</td><td>He can’t have read the email; he never replied.</td><td lang="id">hampir pasti tidak</td></tr>'
 '<tr><td>may / might / could have + V3</td><td>They might have burned out without noticing.</td><td lang="id">mungkin (tidak yakin)</td></tr>'
 '<tr><td>should / shouldn’t have + V3</td><td>You should have taken a break earlier.</td><td lang="id">kritik atau penyesalan</td></tr>'
 '<tr><td>needn’t have + V3</td><td>We needn’t have rushed; the meeting was cancelled.</td><td lang="id">dilakukan, tetapi tidak perlu</td></tr>'
 '<tr><td>could have + V3</td><td>I could have worked from home, but I chose the office.</td><td lang="id">kemungkinan yang tidak terjadi</td></tr>'
 '</tbody></table></div><div class="exs" style="gap:12px;margin-top:12px">'
 + art('Deduksi masa lampau: must have, can’t have, might have',
  'Kita menyimpulkan apa yang terjadi berdasarkan bukti sekarang. <i>Must have</i> dipakai bila hampir pasti (tidak ada lawannya <i>mustn’t have</i> untuk deduksi; pakai <i>can’t have</i>). <i>May/might/could have</i> menyatakan kemungkinan. Bentuk berlangsung: <i>must have been working</i>.',
  [('The lights are still on, so the team must have worked late again.', 'Lampunya masih menyala, jadi tim itu pasti kerja lembur lagi.'), ('She can’t have forgotten the deadline; she set three reminders.', 'Mustahil ia lupa tenggatnya; ia memasang tiga pengingat.'), ('He might have been working on the report all night.', 'Mungkin ia mengerjakan laporan itu sepanjang malam.')],
  'Formal: <i>The staff cannot have been unaware of the risks.</i> Sehari-hari: <i>There’s no way they didn’t know.</i> Jangan: <i>She mustn’t have forgotten</i> untuk deduksi negatif; pakai <i>can’t have forgotten</i>.')
 + art('Kritik, penyesalan, dan hal yang tidak perlu: should have, shouldn’t have, needn’t have',
  '<i>Should have + V3</i>: seharusnya (tetapi tidak dilakukan). <i>Shouldn’t have + V3</i>: seharusnya tidak (tetapi dilakukan). <i>Needn’t have + V3</i>: sudah dilakukan, ternyata tidak perlu. Bandingkan <i>didn’t need to</i>: tidak perlu dan memang tidak dilakukan (atau tidak diketahui).',
  [('You should have set boundaries before the workload got out of hand.', 'Seharusnya kamu menetapkan batas sebelum beban kerja tak terkendali.'), ('He shouldn’t have answered emails at midnight.', 'Seharusnya ia tidak membalas email tengah malam.'), ('We needn’t have booked a meeting room; everyone joined online.', 'Sebenarnya kita tak perlu memesan ruang rapat; semua bergabung daring.')],
  'Formal: <i>The manager ought to have intervened earlier.</i> Sehari-hari: <i>She really should’ve said something.</i> Beda: <i>I didn’t need to go</i> (tidak perlu, mungkin tidak pergi) vs <i>I needn’t have gone</i> (pergi, sia-sia).')
 + art('Could have dan bentuk berlangsung (must have been V-ing)',
  '<i>Could have + V3</i> bermakna sebenarnya bisa, tetapi tidak dilakukan; kadang berarti mungkin sudah terjadi. Bentuk berlangsung dipakai untuk kegiatan yang berlangsung lama: <i>must have been working</i>, <i>can’t have been sleeping</i>.',
  [('She could have taken a sabbatical, but she kept working.', 'Sebenarnya ia bisa mengambil cuti panjang, tetapi ia terus bekerja.'), ('They must have been working non-stop for weeks.', 'Mereka pasti bekerja tanpa henti selama berminggu-minggu.'), ('He can’t have been sleeping much; he looks drained.', 'Ia pasti tidak banyak tidur; ia tampak terkuras.')],
  'Formal: <i>The employee could have requested a transfer but did not.</i> Sehari-hari: <i>She could’ve just asked for a break.</i> Hati-hati: <i>could have + V3</i> untuk “bisa tapi tidak”; <i>was able to</i> untuk “berhasil melakukan”.')
 + '</div>')

POLA2 = ('<h3 lang="id">Pola pendukung 1: future perfect simple dan continuous</h3>'
 '<p class="instr" lang="id">Dipakai untuk menyatakan sesuatu yang <b>sudah selesai (atau sudah berlangsung selama X)</b> pada suatu titik di masa depan. Penanda: <i>by + waktu, by the time, by then, by next year</i>. Simple menekankan <b>hasil selesai</b>; continuous menekankan <b>lamanya proses</b>.</p>'
 '<div class="tw"><table><thead><tr><th>Bentuk</th><th>Contoh</th><th>Makna</th></tr></thead><tbody>'
 '<tr><td>will have + V3</td><td>By June, she will have finished the project.</td><td lang="id">selesai sebelum titik di masa depan</td></tr>'
 '<tr><td>will have been + V-ing</td><td>By June, she will have been working here for ten years.</td><td lang="id">durasi sampai titik itu</td></tr>'
 '<tr><td>won’t have + V3</td><td>I won’t have answered all the emails by five.</td><td lang="id">belum selesai pada saat itu</td></tr>'
 '<tr><td>will have + V3 (dugaan)</td><td>You will have heard the news by now.</td><td lang="id">dugaan tentang sekarang</td></tr>'
 '</tbody></table></div><div class="exs" style="gap:12px;margin-top:12px">'
 + art('Future perfect simple: hasil selesai pada titik di masa depan',
  'Rumus <i>will have + V3</i>. Dengan <i>by + waktu</i> atau <i>by the time + klausa present simple</i>. Setelah <i>by the time</i>, kata kerja memakai present simple (bukan will).',
  [('By the time you wake up, I will have left for the office.', 'Saat kamu bangun, aku sudah berangkat ke kantor.'), ('By next spring, the firm will have introduced a four-day week.', 'Pada musim semi depan, perusahaan itu sudah memperkenalkan pekan kerja empat hari.'), ('Will you have finished the report by Friday?', 'Apakah kamu sudah menyelesaikan laporannya pada hari Jumat?')],
  'Formal: <i>By the end of the year, the organisation will have implemented the new policy.</i> Sehari-hari: <i>I’ll have it done by Friday.</i> Jangan: <i>By the time you will arrive</i>; pakai <i>By the time you arrive</i>.')
 + art('Future perfect continuous: lamanya proses sampai titik di masa depan',
  'Rumus <i>will have been + V-ing</i>. Menekankan berapa lama kegiatan berlangsung hingga titik waktu itu; sering dengan <i>for + durasi</i>. Kata kerja stative (know, own) tidak memakai bentuk continuous.',
  [('By December, I will have been commuting for six years.', 'Pada Desember, aku sudah pulang-pergi kerja selama enam tahun.'), ('In March, he will have been working remotely for exactly three years.', 'Pada Maret, ia sudah bekerja jarak jauh tepat tiga tahun.'), ('By the time the meeting ends, we will have been talking for four hours.', 'Saat rapat berakhir, kami sudah berbicara empat jam.')],
  'Formal: <i>By 2030, the company will have been operating a hybrid model for a decade.</i> Sehari-hari: <i>By then I’ll have been here ten years.</i> Bedakan: <i>will have worked</i> (hasil/jumlah) vs <i>will have been working</i> (lama proses).')
 + '</div>')

POLA3 = ('<h3 lang="id">Pola pendukung 2: concessive clauses (although, whereas, despite, albeit, much as, … as)</h3>'
 '<p class="instr" lang="id">Klausa konsesi menyatakan kontras atau “walaupun”. Pilihan kata menentukan struktur setelahnya: <b>although / though / even though + klausa</b>; <b>despite / in spite of + noun atau V-ing</b>; <b>whereas / while + klausa</b> (kontras dua hal); <b>albeit + kata sifat, adverbia, atau frasa pendek</b> (formal); <b>much as + klausa</b>; <b>adjektiva + as + subjek + verb</b>.</p>'
 '<div class="tw"><table><thead><tr><th>Kata</th><th>Contoh</th><th>Setelahnya</th></tr></thead><tbody>'
 '<tr><td>although / even though</td><td>Although she was exhausted, she kept working.</td><td lang="id">klausa lengkap</td></tr>'
 '<tr><td>despite / in spite of</td><td>Despite the long commute, he enjoys the job.</td><td lang="id">noun / V-ing / the fact that …</td></tr>'
 '<tr><td>whereas / while</td><td>Some thrive at home, whereas others feel isolated.</td><td lang="id">klausa; kontras dua pihak</td></tr>'
 '<tr><td>albeit</td><td>The recovery was slow, albeit steady.</td><td lang="id">adj / adverbia / frasa (formal)</td></tr>'
 '<tr><td>much as; Adj + as</td><td>Much as I love my job, I need a holiday. / Tired as she was, she smiled.</td><td lang="id">klausa; penekanan</td></tr>'
 '</tbody></table></div><div class="exs" style="gap:12px;margin-top:12px">'
 + art('Although, despite, whereas: memilih kata dan struktur',
  '<i>Although</i> tidak boleh dipasangkan dengan <i>but</i> dalam satu kalimat. <i>Despite/in spite of</i> diikuti noun atau V-ing, bukan klausa; untuk klausa pakai <i>despite the fact that</i>. <i>Whereas/while</i> membandingkan dua hal yang berlawanan.',
  [('Although the salary was high, she resigned because of the stress.', 'Meskipun gajinya tinggi, ia mengundurkan diri karena stres.'), ('Despite working remotely, he never felt disconnected from the team.', 'Meski bekerja jarak jauh, ia tak pernah merasa terputus dari tim.'), ('Her brother loves the office, whereas she prefers working at home.', 'Kakaknya menyukai kantor, sedangkan ia lebih suka bekerja di rumah.')],
  'Formal: <i>Notwithstanding the benefits, the policy was withdrawn.</i> Sehari-hari: <i>Even though it had its good points, they dropped it.</i> Jangan: <i>Although it was late, but he kept working</i> (hapus but); <i>Despite he was tired</i> (pakai Despite being tired / Although he was tired).')
 + art('Albeit, much as, dan adjektiva + as',
  '<i>Albeit</i> (= although it is/was) bersifat formal dan diikuti kata sifat, adverbia, atau frasa tanpa subjek: <i>a small albeit significant change</i>. <i>Much as</i> = sekalipun sangat; <i>Adj/adv + as + subjek + verb</i> mengangkat kata sifat ke depan untuk penekanan (<i>Tired as she was …</i>).',
  [('Employers have begun to respond, albeit slowly.', 'Para pemberi kerja mulai merespons, walaupun lambat.'), ('Much as I admire her dedication, I think she should rest.', 'Sekalipun aku sangat mengagumi dedikasinya, kupikir ia harus beristirahat.'), ('Exhausted as he was, he still replied to the late-night message.', 'Sekalipun kelelahan, ia tetap membalas pesan larut malam itu.')],
  'Formal: <i>A modest albeit welcome reduction in working hours was announced.</i> Sehari-hari: <i>It’s a small change, but it helps.</i> Jangan: <i>albeit he was tired</i> (albeit tidak diikuti klausa lengkap); pakai <i>albeit tired</i>.')
 + '</div>')

CLOZE_TEXT = ("When offices closed in 2020, most managers assumed that working from home would be a short-lived experiment. Few (1) ____ that it would still be shaping careers years later. Today, many employees enjoy extra hours with their families, (2) ____ they no longer lose two hours a day on the commute. (3) ____ this clear benefit, some staff say they feel isolated, and a surprising number admit that they struggle to (4) ____ a clear line between work and leisure. By next spring, a quarter of remote workers (5) ____ symptoms of burnout, according to one forecast. Many managers (6) ____ have realised how much stress their constant checking caused, because they were shocked by the survey results. Employers are now responding, albeit (7) ____ . Some have banned emails after six o’clock so that staff can properly (8) ____ from work in the evening, and others are experimenting with sabbaticals for their most loyal employees.")
CLOZE_QS = [
 dict(q="Gap 1: “Few (1) ____ that it would still be shaping careers years later.”", opts=["could have predicted", "can have predicted", "could had predicted", "could have predict"], ans=0,
  why=["Benar. could have + V3 untuk kemungkinan di masa lampau; di sini “hampir tak ada yang bisa memperkirakan”. Contoh: “Nobody could have guessed the result.” = Tak seorang pun bisa menebak hasilnya.",
       "can have + V3 tidak lazim untuk masa lampau; pakai could have. Contoh: “It can’t have been easy.” (hanya dalam negatif dan pertanyaan).",
       "had tidak muncul setelah modal: modal + have + V3. Contoh: “She could have left.” bukan “could had left”.",
       "Setelah have harus V3 (predicted), bukan bentuk dasar. Contoh: “They might have won.” = Mungkin mereka menang."],
  tip="modal + have + V3."),
 dict(q="Gap 2: “…enjoy extra hours with their families, (2) ____ they no longer lose two hours a day on the commute.”", opts=["now that", "as long as", "even if", "in case"], ans=0,
  why=["Benar. now that = karena sekarang (alasan berdasarkan keadaan baru). Contoh: “Now that I work from home, I sleep more.” = Karena sekarang aku kerja dari rumah, aku lebih banyak tidur.",
       "as long as = asalkan (syarat), tidak cocok dengan fakta. Contoh: “You can stay as long as you are quiet.” = Boleh tinggal asalkan tenang.",
       "even if = sekalipun andai (hipotetis). Contoh: “Even if it rains, we’ll go.” = Sekalipun hujan, kita tetap pergi.",
       "in case = untuk berjaga-jaga. Contoh: “Take a coat in case it rains.” = Bawa jaket kalau-kalau hujan."],
  tip="now that + keadaan sekarang = karena sekarang."),
 dict(q="Gap 3: “(3) ____ this clear benefit, some staff say they feel isolated…”", opts=["Despite", "Although", "However", "Whereas"], ans=0,
  why=["Benar. Despite + noun phrase (this clear benefit). Contoh: “Despite the rain, we walked.” = Meski hujan, kami berjalan.",
       "Although harus diikuti klausa lengkap (subjek + verb). Contoh: “Although this benefit is clear, …”.",
       "However adalah adverbia penghubung antarkalimat, biasanya diikuti koma dan klausa. Contoh: “It is clear. However, some feel isolated.”",
       "Whereas membandingkan dua klausa. Contoh: “Some like it, whereas others don’t.” = Sebagian suka, sedangkan lainnya tidak."],
  tip="Despite + noun / V-ing; Although + klausa."),
 dict(q="Gap 4: “…a surprising number admit that they struggle to (4) ____ a clear line between work and leisure.”", opts=["draw", "make", "hold", "do"], ans=0,
  why=["Benar. draw a line between … = menarik garis pemisah (kolokasi). Contoh: “It’s important to draw a line between work and home.” = Penting menarik garis antara kerja dan rumah.",
       "make a line tidak lazim untuk makna batas. Contoh: “make a decision” (make dengan decision).",
       "hold a line tidak dipakai untuk membuat batas; hold the line = bertahan. Contoh: “The union held the line.”",
       "do a line tidak ada. Contoh: “do homework”."],
  tip="draw a line between X and Y; set boundaries."),
 dict(q="Gap 5: “By next spring, a quarter of remote workers (5) ____ symptoms of burnout, according to one forecast.”", opts=["will have developed", "will develop", "would have developed", "are developing"], ans=0,
  why=["Benar. By + waktu di masa depan → future perfect: will have + V3. Contoh: “By 2030, prices will have doubled.” = Pada 2030 harga sudah dua kali lipat.",
       "will develop (future simple) tidak menekankan ‘sudah terjadi pada titik itu’; kurang tepat dengan by next spring. Contoh: “They will develop symptoms soon.” (tidak ada batas waktu).",
       "would have developed = pengandaian lampau. Contoh: “She would have developed symptoms, but she rested.”",
       "are developing menyatakan proses sekarang. Contoh: “Some workers are developing symptoms now.”"],
  tip="by + waktu depan → will have + V3."),
 dict(q="Gap 6: “Many managers (6) ____ have realised how much stress their constant checking caused, because they were shocked by the survey results.”", opts=["can’t", "needn’t", "must", "should"], ans=0,
  why=["Benar. can’t have + V3 = hampir pasti tidak; mereka terkejut, jadi tidak menyadari. Contoh: “He can’t have known; he looked surprised.” = Ia pasti tidak tahu; ia tampak terkejut.",
       "needn’t have + V3 = sudah dilakukan tetapi tidak perlu; tidak cocok. Contoh: “We needn’t have hurried.” = Kita sebenarnya tak perlu terburu-buru.",
       "must have realised = pasti menyadari; bertentangan dengan terkejut. Contoh: “She must have realised; she apologised.”",
       "should have realised = seharusnya menyadari (kritik), bukan deduksi atas fakta terkejut. Contoh: “You should have realised earlier.” = Seharusnya kamu sadar lebih awal."],
  tip="Bukti menunjukkan tidak mungkin → can’t have + V3."),
 dict(q="Gap 7: “Employers are now responding, albeit (7) ____ .”", opts=["slowly", "slow", "slowness", "slowed"], ans=0,
  why=["Benar. albeit + adverbia/ frasa pendek yang mengubah “responding”. Contoh: “He agreed, albeit reluctantly.” = Ia setuju, walau dengan enggan.",
       "slow (adjektiva) tidak menerangkan kata kerja responding. Contoh: “a slow albeit steady recovery” (adjektiva sebelum noun, struktur lain).",
       "slowness = kata benda; tidak cocok setelah albeit di sini. Contoh: “the slowness of the process” = lambatnya proses.",
       "slowed = V2/V3; tidak membentuk frasa yang menerangkan responding. Contoh: “They slowed down.” = Mereka melambat."],
  tip="albeit + adverbia / adjektiva / frasa pendek."),
 dict(q="Gap 8: “…so that staff can properly (8) ____ from work in the evening.”", opts=["detach", "depart", "deduct", "dismiss"], ans=0,
  why=["Benar. detach (oneself) from work = melepaskan diri secara mental (Vocab 23). Contoh: “It is hard to detach from a stressful job.” = Sulit melepaskan diri dari pekerjaan yang menekan.",
       "depart = berangkat (dari tempat). Contoh: “The train departs at six.” = Kereta berangkat pukul enam.",
       "deduct = mengurangi (jumlah). Contoh: “Tax is deducted from your pay.” = Pajak dipotong dari gajimu.",
       "dismiss = memberhentikan atau mengabaikan. Contoh: “He was dismissed for lateness.” = Ia dipecat karena terlambat."],
  tip="detach from = melepaskan diri dari."),
]
