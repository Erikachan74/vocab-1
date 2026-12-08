# -*- coding: utf-8 -*-
"""Section Email Writing 9 Des (academic English, B1-C2): topik konferensi dan editor jurnal. Memakai fungsi bantu dari en_email."""
from en_email import tbl, NOCONTR, CLOSING

STRUKTUR = ('<h3 lang="id">Section Email Writing (academic English, level B1 sampai C2): konferensi dan editor jurnal</h3>'
 '<p class="instr" lang="id">Hari ini konteksnya berbeda dari email ke dosen: kamu menulis kepada panitia konferensi dan editor jurnal. Aturan dasarnya sama: jelas, sopan, ringkas, dan register tepat. Pada level lebih tinggi, tambahkan hedging, nominalisasi, dan penghubung formal. Tema hari ini mengikuti kelas: perjalanan yang tertunda (flight dibatalkan) dan keperluan akademik.</p>'
 + tbl(['Bagian', 'Isi', 'Contoh'], [
  ['<b>Subject</b>', 'Spesifik: urusan + kode atau nama (3 sampai 8 kata).', 'Change of presentation slot – Paper 214'],
  ['<b>Salutation</b>', 'Dear + gelar + nama belakang; panitia: Dear Organising Committee, / Dear Dr Okafor,', 'Dear Organising Committee,'],
  ['<b>Opening</b>', 'Tujuan di kalimat pertama + identitas (nama, nomor makalah).', 'I am writing regarding my paper (ID 214), which is scheduled for Thursday.'],
  ['<b>Body</b>', 'Alasan → permintaan tepat → alternatif yang kamu tawarkan.', 'My flight has been cancelled, so I would be grateful if I could present on Friday morning.'],
  ['<b>Closing</b>', 'Terima kasih + kesediaan menyesuaikan diri.', 'I appreciate your flexibility and would be happy to adapt to any available slot.'],
  ['<b>Sign-off</b>', 'Nama dikenal → Yours sincerely, / Kind regards,; panitia umum → Yours faithfully,', 'Kind regards,<br>Maya Putri'],
 ])
 + '<p class="note" lang="id">Hindari kontraksi (I’m, can’t, it’s) di email formal. Sebutkan nomor makalah atau naskah supaya mudah dilacak. Satu email, satu permintaan utama, dan beri alternatif supaya penerima mudah menyetujui.</p>')

TANGGA = ('<h3 lang="id">Satu pesan, empat level: meminta jadwal presentasi diundur</h3>'
 '<p class="instr" lang="id">Isinya sama: kamu tidak bisa hadir Kamis karena pesawat dibatalkan dan minta presentasi dipindah ke Jumat pagi. Perhatikan bagaimana kalimat makin tentatif, padat, dan formal dari B1 ke C2.</p>'
 + tbl(['Level', 'Kalimat permintaan', 'Yang berubah'], [
  ['<b>B1</b>', 'My flight is cancelled. I cannot come on Thursday. Can I speak on Friday morning, please?', '<span lang="id">Kalimat pendek, alasan dan permintaan langsung.</span>'],
  ['<b>B2</b>', 'My flight has been cancelled, so I will not arrive until Thursday evening. Would it be possible to present on Friday morning instead?', '<span lang="id">Present perfect pasif, so + akibat, Would it be possible.</span>'],
  ['<b>C1</b>', 'Owing to the cancellation of my flight, I shall be unable to arrive before Thursday evening, and I would therefore be grateful if you could consider rescheduling my presentation for Friday morning.', '<span lang="id">Owing to + nomina, modal tentatif, klausa bertingkat.</span>'],
  ['<b>C2</b>', 'Having been informed that my connection has been withdrawn, I find myself unable to reach the venue in time for Thursday’s session; might I therefore take the liberty of asking whether a Friday slot could be arranged?', '<span lang="id">Participle clause, nominalisasi, hedging (might I … take the liberty), register tinggi tetapi tetap sopan.</span>'],
 ])
 + '<p class="note" lang="id">Formal: <i>I would be grateful if you could …</i> Sehari-hari (ke teman satu panitia): <i>Could you swap my slot to Friday?</i> Kalimat partisip (Having been informed …) cocok di C2, tetapi jangan memaksakannya bila membuat kalimat berbelit.</p>')

FRASA = ('<h3 lang="id">Frasa berguna per fungsi (konferensi dan editor jurnal)</h3>'
 + tbl(['Fungsi', 'B1 sampai B2', 'C1 sampai C2', 'Sehari-hari (bukan untuk panitia atau editor)'], [
  ['Membuka', 'I am writing about my paper (ID 214).', 'I am writing with regard to my submission (ID 214), scheduled for Thursday.', 'Hi, quick question about my slot.'],
  ['Meminta perubahan', 'Would it be possible to change my slot?', 'I would be most grateful if you could consider rescheduling …', 'Can you move me?'],
  ['Memberi alasan', 'My flight was cancelled, so …', 'Owing to unforeseen travel disruption, …; In view of the cancellation, …', 'My flight got cancelled, so …'],
  ['Menawarkan alternatif', 'I could present on Friday morning.', 'I would be happy to adapt to any slot that suits the programme.', 'Any time works for me.'],
  ['Menanggapi ulasan (editor)', 'I have changed the section as you suggested.', 'I have revised the methodology section in line with Reviewer 2’s comments, as detailed in the attached response letter.', 'I fixed what the reviewer said.'],
  ['Menutup', 'Thank you for your help. I look forward to hearing from you.', 'Thank you for your understanding and for your continued consideration of my manuscript.', 'Thanks! Talk soon.'],
 ]))

MCQ = [
 dict(q="You need to ask a conference committee to move your presentation. Which subject line is the best?", opts=["Urgent!!! Please help", "Request to reschedule presentation – Paper 214", "Question", "About my talk and other things"], ans=1,
  why=["Terlalu emosional dan tidak menjelaskan isi. Contoh benar: “Query regarding registration – Paper 214.”",
       "Benar. Spesifik (apa) dan memuat kode makalah. Contoh: “Change of presentation slot – Paper 214.”",
       "Terlalu umum; panitia tidak tahu urusannya. Contoh benar: “Question about visa letter.”",
       "Kabur dan memuat dua urusan sekaligus. Contoh benar: “Request for an invoice – Registration 88.”"],
  tip="Subject yang baik menyebut urusan dan nomor makalah dalam 3 sampai 8 kata."),
 dict(q="You do not know the name of the person who will read your email to the conference office. Which salutation and sign-off are correct?", opts=["Hi guys, … / Cheers,", "Dear Sir or Madam, … / Yours faithfully,", "To whom, … / Best,", "Dear Dr, … / Yours sincerely,"], ans=1,
  why=["Terlalu santai untuk panitia. Contoh benar untuk teman: “Hi Tom, … Cheers,”.",
       "Benar. Nama tidak diketahui → Dear Sir or Madam / Yours faithfully. Contoh: “Dear Organising Committee, … Kind regards,” juga lazim.",
       "“To whom” tidak lengkap dan “Best,” terlalu singkat. Contoh benar: “To whom it may concern,”.",
       "Dear Dr tanpa nama tidak benar; dan Yours sincerely dipakai bila nama dikenal. Contoh: “Dear Dr Okafor, … Yours sincerely,”."],
  tip="Nama tidak dikenal: Dear Sir or Madam + Yours faithfully."),
 dict(q="Which sentence is the most polite way to ask for a different time slot?", opts=["Give me Friday.", "Move my talk to Friday now.", "I would be grateful if you could consider rescheduling my presentation to Friday morning.", "I want a Friday slot because Thursday is bad."], ans=2,
  why=["Perintah langsung yang kasar. Contoh benar: “Could I have a Friday slot, please?”",
       "now menambah desakan; tidak sopan. Contoh benar: “Would it be possible to move my talk to Friday?”",
       "Benar. I would be grateful if you could consider … adalah bentuk tentatif dan sopan. Contoh: “I would be grateful if you could confirm the date.”",
       "I want terdengar menuntut dan alasan kurang jelas. Contoh benar: “Owing to a cancelled flight, I would prefer a Friday slot.”"],
  tip="would be grateful if you could + consider/confirm/let me know."),
 dict(q="Which sentence best gives a reason in formal register?", opts=["My flight got cancelled, so yeah.", "Owing to the cancellation of my flight, I shall be unable to arrive before Thursday evening.", "My flight is a disaster and I am so annoyed.", "I couldn’t come because of the flight."], ans=1,
  why=["Terlalu santai dan tidak lengkap (“so yeah”). Contoh benar: “My flight was cancelled, so I will arrive late.”",
       "Benar. Owing to + nomina, modal formal (shall/will be unable). Contoh: “Owing to the strike, the train was cancelled.” = Karena mogok, kereta dibatalkan.",
       "Terlalu emosional untuk email akademik. Contoh benar: “Unfortunately, my flight has been cancelled.”",
       "Memakai kontraksi (couldn’t) dan kalimat sangat umum. Contoh benar: “I was unable to attend because of the flight cancellation.”"],
  tip="Alasan formal: owing to / due to / in view of + nomina."),
 dict(q="You are replying to a journal editor and want to acknowledge a reviewer’s comment politely. Which sentence is best?", opts=["The reviewer was wrong, so I ignored the comment.", "I have revised the methodology section in line with Reviewer 2’s comments, as detailed in the attached response letter.", "I fixed it.", "Reviewer 2 did not understand my paper."], ans=1,
  why=["Menolak dengan kasar tanpa argumen. Contoh benar: “I respectfully disagree, and I have explained why in the response letter.”",
       "Benar (C1 sampai C2). Menyebut bagian naskah, penelaah, dan lampiran dengan sopan. Contoh: “I have clarified the argument as suggested.”",
       "Terlalu singkat dan tidak informatif. Contoh benar: “I have corrected the figures in Table 2.”",
       "Menyalahkan penelaah tidak profesional. Contoh benar: “I have clarified this point to avoid misunderstanding.”"],
  tip="Tanggapan ke penelaah: sebut bagian yang diubah dan tunjuk lampiran."),
 dict(q="Which phrase is too informal for an email to a conference organiser?", opts=["Please find attached the revised abstract.", "I look forward to hearing from you.", "No worries if you can’t!", "I would be happy to adapt to any available slot."], ans=2,
  why=["Formal dan lazim. Contoh: “Please find attached my paper.”",
       "Formal dan lazim sebagai penutup. Contoh: “I look forward to your reply.”",
       "Benar. “No worries” dan kontraksi can’t terlalu santai. Ganti dengan: “I fully understand if this is not possible.” Contoh santai: “No worries, see you later!”",
       "Formal dan sopan. Contoh: “I am happy to be flexible.”"],
  tip="Ungkapan santai (no worries, cheers) simpan untuk teman."),
]

W1 = dict(
 title="Writing 1: Email to a conference organiser (B1 sampai B2)", level="B1–B2: email 110 sampai 140 kata",
 prompt="You are due to present a paper (ID 214) at a conference on Thursday, but your flight has been cancelled and you will not arrive until Thursday evening. Write an email to the Organising Committee. Write 110 to 140 words. Include a subject line, the reason, a polite request to present on Friday morning instead, an alternative if that is not possible, and a closing.",
 placeholder="Subject: …\n\nDear Organising Committee,\n\n…",
 checks=[
  dict(label="110 sampai 140 kata", kind="words", min=110, max=140),
  dict(label="6 sampai 14 kalimat", kind="sent", min=6, max=14),
  dict(label="Ada baris Subject:", kind="re", re=r"subject\s*:"),
  dict(label="Salam: Dear + Organising Committee / Sir or Madam / Dr / Professor", kind="re", re=r"dear\s+(organising|organizing|sir|madam|dr|professor|prof|ms|mr)\b"),
  dict(label="Permintaan sopan (would it be possible / I would be grateful / could I / I was wondering)", kind="re", re=r"would it be possible|i would be (very |most )?grateful|could i\b|i was wondering (if|whether)|would you mind|i would appreciate"),
  dict(label="Ada alasan (flight / cancelled / cancellation / delay)", kind="re", re=r"flight|cancel|delay"),
  dict(label="Ada alternatif (if that is not possible / alternatively / I would be happy to)", kind="re", re=r"if (that|this|it) is not possible|alternatively|i would be (happy|glad|willing) to|any (other )?slot"),
  dict(label="Penutup: Yours faithfully / Yours sincerely / Kind regards / Best regards", kind="re", re=CLOSING),
  dict(label="Tanpa kontraksi (formal): tidak ada I’m, don’t, can’t, it’s", kind="re", re=NOCONTR),
  dict(label="Tiap kalimat diawali huruf kapital", kind="cap"),
 ],
 model=("Subject: Request to reschedule presentation – Paper 214<br><br>Dear Organising Committee,<br><br>"
  "I am writing regarding my paper (ID 214), which is scheduled for Thursday afternoon. Unfortunately, my flight has been cancelled because of a technical problem, and the airline has rebooked me on a flight that arrives on Thursday evening. As a result, I will not be able to present at the planned time.<br><br>"
  "Would it be possible to move my presentation to Friday morning instead? If that is not possible, I would be happy to present in any other available slot, or to join the session online.<br><br>"
  "I apologise for the inconvenience and would be very grateful for your help. Thank you for your understanding. I look forward to hearing from you.<br><br>Yours faithfully,<br>Maya Putri"
  "<br><span class=\"ir tr\" lang=\"id\">Ringkasan: memberi tahu panitia bahwa penerbangan dibatalkan, meminta presentasi dipindah ke Jumat pagi, menawarkan alternatif (slot lain atau online), dan menutup dengan sopan.</span>"),
 rubric=[
  "Content (2): ada subject berisi kode makalah, alasan, permintaan jelas (Jumat pagi), alternatif, dan penutup.",
  "Communicative achievement (1): register formal, sopan, tidak menuntut; menawarkan solusi.",
  "Organisation (1): urutan salam, tujuan, alasan, permintaan, alternatif, penutup; paragraf pendek.",
  "Language (2): would it be possible / I would be grateful if …, tanpa kontraksi, ejaan dan tanda baca benar.",
 ])

W2 = dict(
 title="Writing 2: Email to a journal editor (C1 sampai C2, topik bebas)", level="C1–C2: email 190 sampai 230 kata",
 prompt="You have received reviewers’ comments on your manuscript on a topic of your choice. Write an email of 190 to 230 words to the journal editor, Dr Okafor. Say that you attach the revised manuscript and a response letter, summarise the main changes, politely explain why you disagreed with one reviewer comment, acknowledge the editor’s time constraints, and ask tentatively whether a short extension for the final proofs would be possible.",
 placeholder="Subject: …\n\nDear Dr Okafor,\n\n…",
 checks=[
  dict(label="190 sampai 230 kata", kind="words", min=190, max=230),
  dict(label="8 sampai 18 kalimat", kind="sent", min=8, max=18),
  dict(label="Ada baris Subject:", kind="re", re=r"subject\s*:"),
  dict(label="Salam: Dear Dr / Professor + nama", kind="re", re=r"dear\s+(dr|professor|prof)\b"),
  dict(label="Permintaan tentatif (would it be possible / I would be most grateful / I was wondering whether / might I)", kind="re", re=r"would it be possible|i would (therefore )?be (very |most |extremely )?grateful|i was wondering (if|whether)|might i\b|i would welcome the opportunity"),
  dict(label="Mengakui waktu editor (appreciate / aware / demands on your time / time constraints)", kind="re", re=r"appreciate|aware (that|of)|demands on your time|time constraints|i realise|i understand that you"),
  dict(label="Kosakata akademik (manuscript / reviewer / revision / methodology / argument / response letter / proofs)", kind="re", re=r"manuscript|reviewer|revision|revised|methodology|argument|response letter|proofs"),
  dict(label="Penghubung formal (moreover / furthermore / however / nevertheless / consequently / regarding / with regard to / in light of)", kind="re", re=r"moreover|furthermore|however|nevertheless|consequently|regarding|with regard to|in light of|owing to"),
  dict(label="Menyebut lampiran (attach / enclosed / appended)", kind="re", re=r"attach|enclos|append"),
  dict(label="Penutup: Yours sincerely / Kind regards / Best regards", kind="re", re=CLOSING),
  dict(label="Tanpa kontraksi (formal)", kind="re", re=NOCONTR),
  dict(label="Tiap kalimat diawali huruf kapital", kind="cap"),
 ],
 model=("Subject: Revised manuscript and response letter – submission 5821<br><br>Dear Dr Okafor,<br><br>"
  "Thank you for your email of 3 December and for the constructive comments from the reviewers. I am pleased to attach the revised manuscript together with a detailed response letter.<br><br>"
  "In light of the feedback, I have restructured the literature review, clarified the sampling procedure in the methodology section, and added a table summarising the interview data. Having considered Reviewer 2’s suggestion to remove the comparison with the Thai case, I have decided to retain it, since it supports the central argument about seasonal migration. I have explained my reasoning in the response letter, and I hope the revised text makes the link clearer.<br><br>"
  "I am well aware that you must be handling many submissions at this time of year, and I fully appreciate the demands on your time. I would therefore be most grateful if you could let me know whether a short extension of a few days for the final proofs would be possible, as I will be travelling to a conference next week. Moreover, I would welcome any further guidance on the formatting of the references.<br><br>"
  "Thank you for your time and consideration. I look forward to hearing from you.<br><br>Yours sincerely,<br>Maya Putri"
  "<br><span class=\"ir tr\" lang=\"id\">Ringkasan: mengirim naskah revisi dan surat tanggapan, merangkum perubahan utama, menjelaskan dengan sopan alasan mempertahankan perbandingan yang dikritik penelaah, mengakui kesibukan editor, dan meminta perpanjangan singkat untuk proof dengan nada tentatif.</span>"),
 rubric=[
  "Content (2): lampiran, ringkasan perubahan, alasan tidak setuju satu komentar, pengakuan waktu editor, dan permintaan perpanjangan.",
  "Communicative achievement (1): register akademik, tentatif, sopan; perbedaan pendapat disampaikan dengan hormat.",
  "Organisation (1): paragraf runtut dengan penghubung formal (in light of, moreover, therefore); pembuka dan penutup efisien.",
  "Language (2): variasi struktur (Having considered …; nominalisasi), hedging (I would be most grateful, would it be possible), kosakata akademik tepat, tanpa kontraksi.",
 ])
