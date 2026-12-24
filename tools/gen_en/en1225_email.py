# -*- coding: utf-8 -*-
"""Section Email Writing (academic English, B1-C2) untuk Grammar+Writing 41: meminta perpanjangan tenggat ke pembimbing karena sakit, dan surat pengantar revisi naskah ke editor jurnal. Tema Public Health, Mental Wellbeing, and Access to Healthcare."""
NOCON = r"^(?![\s\S]*(n['’]t\b|\bI['’](m|ve|d|ll)\b|\b(it|that|there|here)['’]s\b|\bwon['’]t\b|\bcan['’]t\b))[\s\S]+$"

STRUKTUR = ('<h3 lang="id">Section Email Writing (academic English, level B1 sampai C2): perpanjangan tenggat dan surat pengantar revisi naskah</h3>'
 '<p class="instr" lang="id">Konteks hari ini: kamu menulis kepada <b>pembimbing skripsi</b> untuk meminta perpanjangan tenggat karena sakit, dan kepada <b>editor jurnal</b> untuk mengirim naskah yang sudah direvisi sesudah komentar reviewer (cover letter). Keduanya menuntut email yang <b>jujur, ringkas, dan konkret</b>: apa yang terjadi, apa yang kamu minta, tanggal baru, apa yang sudah kamu lampirkan, dan jalan keluar yang sopan.</p>'
 '<div class="tw"><table><thead><tr><th>Bagian</th><th>Isi</th><th>Contoh</th></tr></thead><tbody>'
 '<tr><td><b>Subject</b></td><td>Spesifik: tujuan + judul atau nomor (3 sampai 8 kata).</td><td>Extension request – dissertation Chapter 3</td></tr>'
 '<tr><td><b>Salutation</b></td><td>Dear + gelar + nama belakang; bila nama editor tak diketahui: Dear Editor,</td><td>Dear Dr Patel,</td></tr>'
 '<tr><td><b>Opening</b></td><td>Tujuan di kalimat pertama; sebut nomor naskah atau nama bab.</td><td>I am writing to ask whether it would be possible to extend the deadline for my draft of Chapter 3.</td></tr>'
 '<tr><td><b>Body</b></td><td>Alasan singkat (tanpa detail medis berlebihan) → permintaan → tanggal baru → lampiran → apa yang kamu kerjakan sementara itu.</td><td>I came down with flu this week. I would be grateful for an extension until 15 January. In the meantime, I will send an outline.</td></tr>'
 '<tr><td><b>Closing</b></td><td>Permintaan maaf singkat, jalan keluar, dan terima kasih.</td><td>I apologise for the inconvenience, and I fully understand if this is not possible.</td></tr>'
 '<tr><td><b>Sign-off</b></td><td>Nama dikenal → Yours sincerely, / Kind regards,; tidak dikenal → Yours faithfully,</td><td>Yours sincerely,<br>Rina Putri</td></tr>'
 '</tbody></table></div><p class="note" lang="id">Hindari kontraksi (I’m, can’t, it’s) di email formal. Untuk alasan kesehatan cukup satu kalimat (<i>I have been unwell with flu</i>) dan lampirkan surat dokter bila diminta; kamu tidak wajib menjelaskan diagnosis. Pada <b>cover letter</b> revisi: ucapkan terima kasih kepada reviewer, ringkas perubahan utama (tabel atau poin), jelaskan dengan sopan saran yang <i>tidak</i> diikuti beserta alasannya, dan sebutkan berkas yang dilampirkan (revised manuscript, response to reviewers).</p>')

TANGGA = ('<h3 lang="id">Satu pesan, empat level: meminta perpanjangan tenggat satu minggu</h3>'
 '<p class="instr" lang="id">Isinya sama: kamu sakit flu dan meminta pembimbing memperpanjang tenggat draf bab dari 8 Januari ke 15 Januari. Perhatikan bagaimana kalimat makin tentatif, padat, dan formal dari B1 ke C2.</p>'
 '<div class="tw"><table><thead><tr><th>Level</th><th>Kalimat permintaan</th><th>Yang berubah</th></tr></thead><tbody>'
 '<tr><td><b>B1</b></td><td>I am sick. I cannot send my chapter on 8 January. Can I send it on 15 January, please?</td><td><span lang="id">Kalimat pendek, permintaan langsung.</span></td></tr>'
 '<tr><td><b>B2</b></td><td>I have come down with flu, so I was wondering whether it would be possible to submit my chapter on 15 January instead of 8 January.</td><td><span lang="id">so (akibat), I was wondering whether, it would be possible to.</span></td></tr>'
 '<tr><td><b>C1</b></td><td>As I have been unwell with flu, I should be most grateful if you would allow me an extension until 15 January, a medical certificate being attached for your reference.</td><td><span lang="id">As + alasan, should be most grateful if, allow me an extension, absolute construction.</span></td></tr>'
 '<tr><td><b>C2</b></td><td>Having been advised by my doctor to rest for a week, I should like to enquire whether you might see your way to extending the deadline to 15 January, an arrangement which would enable me to submit work of the standard that you expect.</td><td><span lang="id">Having been + V3, should like to enquire whether, see your way to, klausa relatif which.</span></td></tr>'
 '</tbody></table></div><p class="note" lang="id">Formal: <i>I should be grateful if you would grant me an extension.</i> Sehari-hari (ke teman satu kelompok): <i>Can I get a bit more time? I’m ill.</i> Struktur C2 tidak perlu dipakai bila pesan B2 sudah jelas dan sopan; bahasa yang wajar lebih baik daripada bahasa yang berbelit.</p>')

FRASA = ('<h3 lang="id">Frasa berguna per fungsi (pembimbing dan editor jurnal)</h3>'
 '<div class="tw"><table><thead><tr><th>Fungsi</th><th>B1 sampai B2</th><th>C1 sampai C2</th><th>Sehari-hari (bukan untuk dosen)</th></tr></thead><tbody>'
 '<tr><td>Menyatakan alasan</td><td>I came down with flu this week.</td><td>I have been unwell for several days, and my doctor has advised complete rest.</td><td>I’ve been under the weather.</td></tr>'
 '<tr><td>Meminta perpanjangan</td><td>Could I send my chapter on 15 January?</td><td>I should be grateful for an extension of one week, should that be acceptable to you.</td><td>Can I get more time?</td></tr>'
 '<tr><td>Melampirkan</td><td>I have attached a medical certificate.</td><td>Please find attached the revised manuscript together with a point-by-point response to the reviewers’ comments.</td><td>I’ve attached the doc.</td></tr>'
 '<tr><td>Menawarkan jalan tengah</td><td>In the meantime, I will send an outline.</td><td>In the interim, I would be happy to share a detailed outline so that you can comment on the structure.</td><td>Meanwhile I’ll send a rough plan.</td></tr>'
 '<tr><td>Meringkas revisi</td><td>I added a new analysis and made the text shorter.</td><td>In response to the reviewers, we have added a sensitivity analysis, clarified the sampling procedure, and condensed the discussion.</td><td>We fixed most of what they asked.</td></tr>'
 '<tr><td>Tidak mengikuti saran</td><td>We did not add this because we do not have the data.</td><td>While we appreciate this suggestion, an urban comparison lies beyond the scope of the present data; we have, however, acknowledged it as a limitation.</td><td>We couldn’t do that one.</td></tr>'
 '<tr><td>Menutup</td><td>Thank you for your understanding.</td><td>Thank you once again for your time and consideration; I remain at your disposal should you require any further information.</td><td>Thanks!</td></tr>'
 '</tbody></table></div>')

MCQ = [
 dict(q="You need an extension because you are ill. Which subject line is the best?",
  opts=["Help me please!!!", "Extension request – dissertation Chapter 3", "Hello Dr Patel", "I am sick and cannot work"], ans=1,
  why=["Terlalu emosional dan tidak informatif. Contoh benar: “Extension request – dissertation Chapter 3.”",
       "Benar. Spesifik: apa yang diminta dan untuk bagian mana. Contoh: “Deadline extension – Chapter 3 draft.”",
       "Tidak menyebut keperluan. Contoh benar: “Question about my Chapter 3 deadline.”",
       "Informasi terlalu pribadi dan tidak menyebut permintaan. Contoh benar: “Extension request – Chapter 3.”"],
  tip="Subject: permintaan + bagian atau nomor naskah dalam 3 sampai 8 kata."),
 dict(q="You are writing to a journal editor whose name you do not know. How should you begin and end the email?",
  opts=["Hi there, … Cheers,", "Dear Editor, … Yours faithfully,", "Dear Editor, … Yours sincerely,", "Dear Dr Editor, … Best,"], ans=1,
  why=["Terlalu santai untuk korespondensi akademik. Contoh benar: “Dear Editor, … Yours faithfully,”.",
       "Benar. Nama tak diketahui → Dear Editor (atau Dear Sir or Madam) dan Yours faithfully. Contoh: “Dear Sir or Madam, … Yours faithfully,”.",
       "Yours sincerely dipasangkan dengan nama yang diketahui. Contoh: “Dear Professor Moreau, … Yours sincerely,”.",
       "Dear Dr Editor bukan sapaan yang benar, dan Best terlalu informal. Contoh: “Dear Editor, … Yours faithfully,”."],
  tip="Dear + nama → Yours sincerely; Dear Editor / Sir or Madam → Yours faithfully."),
 dict(q="Which sentence asks for an extension in the most appropriate academic register?",
  opts=["Give me one more week or I will fail.", "I was wondering whether it would be possible to submit the chapter on 15 January.", "Can I get more time? I’m ill.", "You must accept my late chapter."], ans=1,
  why=["Menekan dan tidak sopan. Contoh benar: “I would be grateful for an extension.”",
       "Benar. I was wondering whether + it would be possible to = tentatif dan sopan. Contoh: “I was wondering whether you might extend the deadline.”",
       "Santai dan memakai kontraksi; cocok untuk teman, bukan pembimbing. Contoh benar: “Could I have more time? I am ill.”",
       "Memerintah. Contoh benar: “I should be grateful if you could accept a late submission.”"],
  tip="Permintaan: I was wondering whether … / I should be grateful if … / Would it be possible to …?"),
 dict(q="A reviewer asked you to add an urban comparison, but your data are only rural. Which sentence declines politely?",
  opts=["That is a silly suggestion.", "We will not do it.", "While we appreciate this suggestion, an urban comparison lies beyond the scope of our data, and we have noted this as a limitation.", "Our data can’t do this, sorry."], ans=2,
  why=["Tidak sopan dan menyerang reviewer. Contoh benar: “We thank the reviewer for this suggestion.”",
       "Terlalu singkat dan tanpa alasan. Contoh benar: “We have not added this because …”.",
       "Benar. Mengakui saran, memberi alasan, dan menunjukkan tindak lanjut. Contoh: “While we agree this would be valuable, it lies beyond the scope of this study.”",
       "Memakai kontraksi dan nadanya terlalu santai. Contoh benar: “Our data cannot support this analysis.”"],
  tip="Menolak saran reviewer: terima kasih → alasan → apa yang dilakukan sebagai gantinya."),
 dict(q="Which sentence removes unnecessary medical detail and still sounds professional?",
  opts=["I have been unwell with flu, and my doctor has advised me to rest.", "I have a terrible fever, a cough, and I was vomiting all night.", "I am too sick to do anything at all.", "My health is none of your business, but I need more time."], ans=0,
  why=["Benar. Cukup satu kalimat tentang alasan dan saran dokter. Contoh: “I have been unwell and have been advised to rest.”",
       "Terlalu detail dan tidak perlu untuk email akademik. Contoh benar: “I have been unwell this week.”",
       "Berlebihan dan tidak menjelaskan permintaan. Contoh benar: “I have been unable to work this week.”",
       "Agresif dan tidak sopan. Contoh benar: “For personal health reasons, I need more time.”"],
  tip="Alasan kesehatan cukup singkat; lampirkan surat dokter bila diminta."),
 dict(q="Which version removes contractions and sounds appropriate for a formal email?",
  opts=["I’m writing because I can’t send it on time.", "I am writing because I am unable to submit it on time.", "It’s just that I couldn’t finish it, sorry.", "I’ve been ill so it’s late."], ans=1,
  why=["Memakai kontraksi I’m dan can’t. Contoh benar: “I am writing because I cannot send it on time.”",
       "Benar. Tanpa kontraksi, sopan, dan jelas. Contoh: “I am writing to explain why I will be late.”",
       "Santai dan penuh kontraksi. Contoh benar: “I was unable to finish it, and I apologise.”",
       "Kontraksi dan alasan yang terlalu singkat. Contoh benar: “I have been ill, so the work is late.”"],
  tip="Email formal: tulis penuh (I am, cannot, it is) dan gunakan struktur sopan."),
]

W1 = dict(
 title='Writing 1: Email asking a supervisor for an extension (B1 sampai B2)',
 level='B1–B2: email 100 sampai 130 kata',
 prompt='You are a master’s student writing a dissertation on mental wellbeing among university students. You came down with flu this week, and your doctor has advised you to rest for seven days, so you cannot send your draft of Chapter 3 by the deadline of 8 January. Write an email to your supervisor, Dr Patel, asking for an extension until 15 January. Write 100 to 130 words. Include a subject line, the purpose of the email, the reason (illness), a polite request, the new date, a mention of an attachment (a medical certificate), what you will do in the meantime, an apology, a polite way out if the extension is not possible, thanks, and a closing.',
 placeholder='Subject: …\n\nDear Dr Patel,\n\n…',
 checks=[
  dict(label='100 sampai 130 kata', kind='words', min=100, max=130),
  dict(label='6 sampai 14 kalimat', kind='sent', min=6, max=14),
  dict(label='Ada baris Subject:', kind='re', re=r'subject\s*:'),
  dict(label='Salam: Dear Dr Patel / Dear + gelar', kind='re', re=r'dear\s+(sir|madam|ms|mr|dr|professor|prof)\b'),
  dict(label='Permintaan sopan (would it be possible / I was wondering whether / I would be grateful if / could I)', kind='re', re=r'would it be possible|i was wondering (if|whether)|i would be (very |most )?grateful|could i\b|would you mind|i would appreciate|i should be grateful|would you be (willing|able)'),
  dict(label='Menyebut sakit (flu / ill / unwell / doctor)', kind='re', re=r'\bflu\b|\bill\b|unwell|doctor|sick'),
  dict(label='Menyebut tanggal baru (15 January / extension)', kind='re', re=r'15 january|extension|extend'),
  dict(label='Menyebut lampiran (attach / attached / medical certificate)', kind='re', re=r'attach|enclos|certificate'),
  dict(label='Apa yang kamu kerjakan sementara itu (in the meantime / outline / progress)', kind='re', re=r'in the meantime|meanwhile|outline|progress|in the interim'),
  dict(label='Permintaan maaf (apologise / sorry / regret / inconvenience)', kind='re', re=r'apologi[sz]e|sorry|regret|inconvenience'),
  dict(label='Jalan keluar yang sopan (understand if / appreciate that / if this is not possible)', kind='re', re=r'understand if|appreciate that|if (this|that|it) is not possible|should this not be possible|if you are unable|if your schedule'),
  dict(label='Penutup: Yours sincerely / Kind regards', kind='re', re=r'(yours\s+(sincerely|faithfully)|kind\s+regards|best\s+regards|best\s+wishes|with\s+best\s+wishes|respectfully|sincerely)'),
  dict(label='Tanpa kontraksi (formal): tidak ada I’m, don’t, can’t, it’s', kind='re', re=NOCON),
  dict(label='Tiap kalimat diawali huruf kapital', kind='cap'),
 ],
 model='Subject: Extension request – dissertation Chapter 3<br><br>Dear Dr Patel,<br><br>I am writing to ask whether it would be possible to extend the deadline for my draft of Chapter 3, which is due on 8 January. I came down with flu earlier this week, and my doctor has advised me to rest for seven days. I have attached a medical certificate for your reference.<br><br>I would be very grateful if you would allow me to submit the chapter on 15 January. In the meantime, I will send you a short outline of the argument so that you can see my progress. I apologise for the inconvenience, and I fully understand if this is not possible.<br><br>Thank you for your understanding.<br><br>Yours sincerely,<br>Rina Putri',
 rubric=['Content (2): tujuan, alasan sakit, permintaan, tanggal baru, lampiran, hal yang dikerjakan sementara itu, permintaan maaf, jalan keluar, dan penutup.', 'Communicative achievement (1): register formal-sopan, jujur dan ringkas, tanpa detail medis berlebihan.', 'Organisation (1): paragraf runtut (tujuan dan alasan, permintaan dan tanggal, penutup).', 'Language (2): permintaan tentatif (would it be possible / I would be grateful if), tanpa kontraksi, kalimat jelas dan bervariasi.'],
)

W2 = dict(
 title='Writing 2: Cover letter to a journal editor with a revised manuscript (C1 sampai C2)',
 level='C1–C2: email 180 sampai 230 kata',
 prompt='Your article “Access to primary care in underserved rural communities” (manuscript JCH-2026-0412) received comments from two reviewers. Write an email to the editor of the Journal of Community Health, Professor Elena Moreau, submitting the revised manuscript. Write 180 to 230 words. Include a subject line with the manuscript number, thanks to the reviewers, a summary of the main changes (a sensitivity analysis, a clearer description of the sampling, a shorter discussion), one suggestion that you did not adopt with polite reasons (an urban comparison, beyond the scope of your rural data, now acknowledged as a limitation), a tentative question (whether the revised text may exceed the word limit by about 200 words), a mention of the attachments, a polite way out, thanks, and a closing. Avoid contractions.',
 placeholder='Subject: …\n\nDear Professor Moreau,\n\n…',
 checks=[
  dict(label='180 sampai 230 kata', kind='words', min=180, max=230),
  dict(label='8 sampai 18 kalimat', kind='sent', min=8, max=18),
  dict(label='Ada baris Subject: dengan nomor naskah (JCH-2026-0412)', kind='re', re=r'subject\s*:[^\n]*(jch|0412|manuscript)'),
  dict(label='Salam: Dear Professor Moreau / Dear Editor', kind='re', re=r'dear\s+(editor|sir|madam|professor|prof|dr)\b'),
  dict(label='Berterima kasih kepada reviewer (thank / grateful / appreciate + reviewers)', kind='re', re=r'(thank|grateful|appreciat)[\s\S]{0,80}reviewer|reviewer[\s\S]{0,80}(thank|grateful|appreciat)'),
  dict(label='Meringkas perubahan (sensitivity analysis / sampling / shortened / condensed / revised)', kind='re', re=r'sensitivity|sampling|shorten|condens|revis'),
  dict(label='Saran yang tidak diikuti dengan alasan (urban / beyond the scope / limitation / while … appreciate)', kind='re', re=r'urban|beyond the scope|limitation|while we (appreciate|agree)|although we (appreciate|agree)'),
  dict(label='Pertanyaan tentatif (I was wondering whether / would it be acceptable / I should be grateful if / would it be possible)', kind='re', re=r'i was wondering (if|whether)|would it be (acceptable|possible)|i should (like|be)|i would be (very |most |extremely )?grateful'),
  dict(label='Menyebut batas kata (word limit / 200 words / exceed)', kind='re', re=r'word limit|200 words|exceed'),
  dict(label='Menyebut lampiran (attached / enclosed / response to reviewers)', kind='re', re=r'attach|enclos|response (letter|to (the )?reviewers)|point-by-point'),
  dict(label='Klausa relatif (, which / whose / in which) atau hedging (may well / would seem to / appears to)', kind='re', re=r',\s*(which|whose|who|whom)\b|\b(of|to|for|with|by|from|in)\s+(whom|which)\b|\bwhose\b|\bmay well\b|\bappears? to\b|\bwould seem\b|\bseems? to\b'),
  dict(label='Jalan keluar yang sopan (understand if / appreciate that / should you prefer / if you would rather)', kind='re', re=r'understand if|appreciate that|should you (prefer|require|wish)|if you (would rather|prefer)|if it is not possible'),
  dict(label='Penutup: Yours sincerely / Kind regards', kind='re', re=r'(yours\s+(sincerely|faithfully)|kind\s+regards|best\s+regards|best\s+wishes|with\s+best\s+wishes|respectfully|sincerely)'),
  dict(label='Tanpa kontraksi (formal)', kind='re', re=NOCON),
  dict(label='Tiap kalimat diawali huruf kapital', kind='cap'),
 ],
 model='Subject: Revised manuscript JCH-2026-0412 – access to primary care in rural communities<br><br>Dear Professor Moreau,<br><br>Thank you for the opportunity to revise our manuscript, and please convey our gratitude to the two reviewers, whose careful comments have improved the article considerably. I am pleased to submit the revised manuscript, together with a point-by-point response to the reviewers, both of which are attached.<br><br>In response to their comments, we have added a sensitivity analysis, clarified the sampling procedure, and condensed the discussion section. While we appreciate the second reviewer’s suggestion that we include an urban comparison, such an analysis lies beyond the scope of the present data, which were collected exclusively in rural districts; we have, however, acknowledged this as a limitation and proposed it as a direction for future research.<br><br>I was wondering whether it would be acceptable for the revised text to exceed the word limit by roughly 200 words, an increase that results mainly from the additional analysis. I fully appreciate that this may not be possible, and we would gladly shorten the text further should you prefer.<br><br>Thank you once again for your time and consideration.<br><br>Yours sincerely,<br>Rina Putri',
 rubric=['Content (2): terima kasih kepada reviewer, ringkasan perubahan, saran yang tidak diikuti beserta alasan, pertanyaan batas kata, lampiran, jalan keluar, dan penutup.', 'Communicative achievement (1): register akademik-formal, tentatif, ringkas, menghargai reviewer meski tidak setuju.', 'Organisation (1): paragraf runtut (pembuka dan lampiran, perubahan dan penolakan, permintaan, penutup) dengan penghubung formal.', 'Language (2): variasi struktur (klausa relatif dengan whose/which, while + klausa kontras, hedging), tanpa kontraksi, kalimat padat tetapi jernih.'],
)
