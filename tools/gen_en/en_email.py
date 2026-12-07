# -*- coding: utf-8 -*-
"""Section Email Writing (academic English, B1-C2): panduan, tangga register, frasa, MCQ, dua tugas Writing. Dipakai Grammar+Writing Inggris."""
from html import escape as e

NOCONTR = r"^(?![\s\S]*(n['’]t\b|\bI['’](m|ve|d|ll)\b|\b(it|that|there|here)['’]s\b|\bwon['’]t\b|\bcan['’]t\b))[\s\S]+$"
CLOSING = r"(yours\s+(sincerely|faithfully)|kind\s+regards|best\s+regards|best\s+wishes|with\s+best\s+wishes|respectfully|sincerely)"

def tbl(head, rows):
    h = ''.join('<th>%s</th>' % x for x in head)
    b = ''.join('<tr>%s</tr>' % ''.join('<td>%s</td>' % c for c in r) for r in rows)
    return '<div class="tw"><table><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (h, b)

STRUKTUR = ('<h3 lang="id">Section baru: Email Writing (academic English, level B1 sampai C2)</h3>'
 '<p class="instr" lang="id">Email akademik dipakai untuk menghubungi dosen, pembimbing, panitia konferensi, atau editor jurnal. Topik bebas; di sini contohnya urusan kampus. Aturan utamanya: jelas, sopan, ringkas, dan registernya tepat. Level B1 cukup dengan pola dasar; C1 sampai C2 menambah hedging (kalimat melunak), nominalisasi, dan penghubung formal.</p>'
 + tbl(['Bagian', 'Isi', 'Contoh'], [
  ['<b>Subject</b>', 'Singkat dan spesifik (3 sampai 8 kata); jangan kosong atau terlalu umum.', 'Request for an extension – Essay 2'],
  ['<b>Salutation</b>', 'Dear + gelar + nama belakang (Dear Dr Hughes,). Nama tak diketahui: Dear Sir or Madam,', 'Dear Professor Almeida,'],
  ['<b>Opening</b>', 'Tujuan di kalimat pertama (I am writing to …) dan siapa kamu bila belum kenal.', 'I am writing to ask whether it would be possible to …'],
  ['<b>Body</b>', 'Satu paragraf = satu ide: alasan, lalu permintaan; sebut tanggal dan lampiran dengan tepat.', 'I attach a copy of my doctor’s note.'],
  ['<b>Closing</b>', 'Ucapan terima kasih + harapan balasan.', 'Thank you for considering my request. I look forward to hearing from you.'],
  ['<b>Sign-off</b>', 'Nama dikenal → Yours sincerely, (BrE) / Sincerely, (AmE). Nama tidak dikenal → Yours faithfully,', 'Yours sincerely,<br>Maya Putri'],
 ])
 + '<p class="note" lang="id">Hindari kontraksi (I’m, don’t, can’t) di email formal, hindari tanda seru berlebihan, dan jangan memulai dengan Hi guys atau Hey. Satu email, satu tujuan.</p>')

TANGGA = ('<h3 lang="id">Satu pesan, empat level: meminta perpanjangan tenggat</h3>'
 '<p class="instr" lang="id">Isinya sama (minta perpanjangan sampai Rabu). Perhatikan bagaimana kalimat makin tentatif, padat, dan formal dari B1 ke C2.</p>'
 + tbl(['Level', 'Kalimat permintaan', 'Yang berubah'], [
  ['<b>B1</b>', 'I am sorry, but I am ill. Can I give you my essay on Wednesday, please?', '<span lang="id">Kalimat sederhana, alasan dan permintaan langsung.</span>'],
  ['<b>B2</b>', 'I was unwell last week, so I have not been able to finish my essay. Would it be possible to submit it on Wednesday instead?', '<span lang="id">Would it be possible, so + akibat, present perfect.</span>'],
  ['<b>C1</b>', 'Owing to illness, I have been unable to complete the essay by the deadline, and I would be grateful if you would consider allowing me to submit it on Wednesday.', '<span lang="id">Owing to + nomina, modal tentatif, klausa bertingkat.</span>'],
  ['<b>C2</b>', 'Having been laid up for most of last week, I find myself unable to do justice to the essay by Friday; might I therefore trespass on your goodwill and ask for an extension until Wednesday?', '<span lang="id">Participle klausa, idiom (laid up, do justice to), register tinggi tapi tetap sopan.</span>'],
 ])
 + '<p class="note" lang="id">Formal: <i>I would be grateful if you could …</i> Sehari-hari (ke teman sekelas): <i>Could you send me the notes?</i> Level tinggi tidak otomatis lebih baik: pilih register yang cocok dengan penerima, dan jangan sampai kalimatnya kaku atau bertele-tele.</p>')

FRASA = ('<h3 lang="id">Frasa berguna per fungsi</h3>'
 + tbl(['Fungsi', 'B1 sampai B2', 'C1 sampai C2', 'Sehari-hari (bukan untuk dosen)'], [
  ['Membuka', 'I am writing to ask about …', 'I am writing with regard to …; I am writing to enquire whether …', 'Hi, just a quick question about …'],
  ['Meminta', 'Could you tell me …? Would it be possible to …?', 'I would be most grateful if you could …; I was wondering whether you might …', 'Can you send me …?'],
  ['Memberi alasan', 'Unfortunately, I was ill, so …', 'Owing to unforeseen circumstances, …; In light of …', 'I was sick, so …'],
  ['Melampirkan', 'I attach my essay. / Please find attached …', 'I have appended a two-page outline for your consideration.', 'Here’s my essay.'],
  ['Mengakui kesibukan', 'I know you are very busy.', 'I fully appreciate the demands on your time; I am aware that you must receive many requests.', 'Sorry to bother you!'],
  ['Menutup', 'Thank you for your help. I look forward to hearing from you.', 'Thank you for your time and consideration. I would welcome the opportunity to discuss this further.', 'Thanks! Talk soon.'],
 ]))

MCQ = [
 dict(q="You must email a lecturer to ask for an extension. Which subject line is the best?", opts=["Help!!!", "Request for an extension – Essay 2 (Maya Putri)", "Hello, I have a question about something", "Extension"], ans=1,
  why=["Terlalu emosional dan tidak jelas. Contoh benar: “Question about seminar attendance.”",
       "Benar. Spesifik (apa, untuk tugas apa) dan memuat nama. Contoh: “Enquiry about dissertation supervision.”",
       "Terlalu kabur: dosen tidak tahu isinya sebelum membuka. Contoh benar: “Query about Friday’s deadline.”",
       "Satu kata tidak cukup; tidak menyebut tugas atau pengirimnya. Contoh benar: “Extension request – Essay 2.”"],
  tip="Subject yang baik menjawab: apa dan untuk apa, dalam 3 sampai 8 kata."),
 dict(q="You are writing to Dr Anna Hughes, a lecturer you have never met. Which salutation is the most suitable?", opts=["Hi Anna,", "Dear Dr Hughes,", "Hey Dr!", "To Anna Hughes,"], ans=1,
  why=["Terlalu akrab untuk dosen yang belum dikenal. Contoh benar untuk teman: “Hi Anna,”.",
       "Benar. Dear + gelar + nama belakang adalah standar email akademik. Contoh: “Dear Professor Almeida,”.",
       "Terlalu santai dan tidak menyebut nama. Contoh benar: “Dear Dr Hughes,”.",
       "“To …” tidak lazim sebagai salam email; terdengar seperti memo. Contoh benar: “Dear Ms Chen,”."],
  tip="Gelar + nama belakang bila nama dikenal; Dear Sir or Madam bila tidak."),
 dict(q="Which sentence is the most polite way to ask for more time?", opts=["Give me another week.", "I want an extension.", "Would it be possible to submit the essay on Wednesday?", "You must extend the deadline."], ans=2,
  why=["Perintah langsung, terdengar kasar. Contoh benar: “Could I have another week, please?”",
       "I want terdengar menuntut. Contoh benar: “I would like to ask for an extension.”",
       "Benar. Would it be possible to … adalah permintaan tentatif yang sopan. Contoh: “Would it be possible to meet on Monday?”",
       "You must … memerintah dosen. Contoh benar: “I would be grateful if you could extend the deadline.”"],
  tip="Gunakan would/could + please atau I would be grateful if … untuk permintaan."),
 dict(q="The email begins “Dear Professor Almeida,”. Which sign-off is correct (British English)?", opts=["Yours faithfully,", "Cheers,", "Yours sincerely,", "Best regard from me,"], ans=2,
  why=["Yours faithfully dipakai bila salam “Dear Sir or Madam” (nama tidak diketahui). Contoh: “Dear Sir or Madam, … Yours faithfully,”",
       "Terlalu santai untuk dosen. Contoh benar: “Cheers,” hanya ke teman.",
       "Benar. Nama dikenal → Yours sincerely (BrE) / Sincerely (AmE). Contoh: “Dear Dr Hughes, … Yours sincerely,”",
       "Salah tata bahasa dan kurang baku. Bentuk benar: “Best regards,” atau “Kind regards,”."],
  tip="Dear + nama → Yours sincerely. Dear Sir or Madam → Yours faithfully."),
 dict(q="Which sentence in an email best acknowledges the professor’s busy schedule?", opts=["I know you do not have much to do anyway.", "I fully appreciate the demands on your time, so I shall be brief.", "Reply quickly because I am in a hurry.", "I will wait for you to be free."], ans=1,
  why=["Menyiratkan dosen tidak sibuk; tidak sopan. Contoh benar: “I realise you are very busy.”",
       "Benar (C1). Mengakui kesibukan lalu berjanji singkat. Contoh: “I am aware that you receive many requests at this time of year.”",
       "Memerintah dan mendesak. Contoh benar: “I would be grateful for a reply by Friday, if possible.”",
       "Terdengar pasif-agresif dan tidak jelas. Contoh benar: “Please let me know when would be convenient.”"],
  tip="Akui waktu penerima + batasi permintaanmu = kesan menghargai."),
 dict(q="Which is the best formal rewrite of “I don’t get your feedback”?", opts=["I have a problem with your feedback.", "I am writing to seek clarification regarding the comments on my methodology section.", "Your feedback is not clear to me, sorry.", "I did not understand it so please explain again."], ans=1,
  why=["Terdengar menuduh dan tidak jelas bagian mana yang bermasalah. Contoh benar: “I have a query about the second comment.”",
       "Benar (C1 sampai C2). Tujuan jelas (seek clarification), spesifik (methodology section), dan nada netral. Contoh: “I would appreciate further guidance on the literature review.”",
       "Kurang spesifik dan terlalu santai (“sorry” di akhir). Contoh benar: “Could you clarify what you mean by ‘unclear argument’?”",
       "Tidak sopan dan memakai kontraksi/perintah (explain again). Contoh benar: “Might I ask you to elaborate on that point?”"],
  tip="Email akademik: nyatakan tujuan (seek clarification), sebut bagian spesifik, jaga nada netral."),
 dict(q="Which phrase is too informal for an email to a professor?", opts=["Please find attached my draft.", "I look forward to hearing from you.", "Thanks a bunch!", "I would be grateful for your advice."], ans=2,
  why=["Formal dan lazim. Contoh: “Please find attached the form.”",
       "Formal dan lazim sebagai penutup. Contoh: “I look forward to meeting you.”",
       "Benar. Thanks a bunch adalah ungkapan santai; ganti dengan “Thank you very much.” Contoh santai: “Thanks a bunch for the lift!”",
       "Formal dan sopan. Contoh: “I would be grateful for any suggestions.”"],
  tip="Ucapan santai (thanks a bunch, cheers, no worries) simpan untuk teman."),
]

W1 = dict(
 title="Writing 1: Email to a lecturer (B1 sampai B2)", level="B1–B2: email 110 sampai 140 kata",
 prompt="You missed a seminar because you were ill, and your essay is due this Friday. Write an email to your lecturer, Dr Hughes. Write 110 to 140 words. Include a subject line, a polite request for an extension until next Wednesday, one reason, and a closing.",
 placeholder="Subject: …\n\nDear Dr Hughes,\n\n…",
 checks=[
  dict(label="110 sampai 140 kata", kind="words", min=110, max=140),
  dict(label="6 sampai 14 kalimat", kind="sent", min=6, max=14),
  dict(label="Ada baris Subject:", kind="re", re=r"subject\s*:"),
  dict(label="Salam: Dear Dr / Professor / Ms / Mr + nama", kind="re", re=r"dear\s+(dr|professor|prof|ms|mr|mrs|miss)\b"),
  dict(label="Permintaan sopan (would it be possible / I would be grateful / could I / I was wondering)", kind="re", re=r"would it be possible|i would be (very |most )?grateful|could i\b|i was wondering (if|whether)|would you mind|i would appreciate"),
  dict(label="Ada alasan (ill / unwell / doctor / sick)", kind="re", re=r"\bill\b|illness|unwell|doctor|\bsick\b"),
  dict(label="Penutup: Yours sincerely / Kind regards / Best regards", kind="re", re=CLOSING),
  dict(label="Tanpa kontraksi (formal): tidak ada I’m, don’t, can’t, it’s", kind="re", re=NOCONTR),
  dict(label="Tiap kalimat diawali huruf kapital", kind="cap"),
 ],
 model=("Subject: Request for an extension – Essay 2<br><br>Dear Dr Hughes,<br><br>"
  "I am writing to ask whether it would be possible to extend the deadline for my essay on urban planning. Unfortunately, I was unwell last week and missed the seminar on Thursday. My doctor advised me to rest, so I have not been able to finish the final section.<br><br>"
  "I would be very grateful if I could submit the essay next Wednesday instead of this Friday. I would also appreciate it if you could tell me where I can find the slides from the seminar that I missed.<br><br>"
  "I attach a copy of my doctor’s note. Thank you very much for considering my request.<br><br>Yours sincerely,<br>Maya Putri"
  "<br><span class=\"ir tr\" lang=\"id\">Ringkasan: minta perpanjangan tenggat esai sampai Rabu karena sakit, minta slide seminar yang terlewat, lampirkan surat dokter, tutup dengan sopan.</span>"),
 rubric=[
  "Content (2): ada subject, alasan, permintaan perpanjangan dengan tanggal jelas, dan satu permintaan tambahan.",
  "Communicative achievement (1): register formal, sopan, tidak memerintah.",
  "Organisation (1): urutan salam, tujuan, alasan, permintaan, penutup; paragraf pendek.",
  "Language (2): would it be possible / I would be grateful if …, tanpa kontraksi, ejaan dan tanda baca benar.",
 ])

W2 = dict(
 title="Writing 2: Email to a professor (C1 sampai C2, topik bebas)", level="C1–C2: email 190 sampai 230 kata",
 prompt="You are a postgraduate student. You have read a recent article by Professor Almeida and would like her to supervise your dissertation. Choose any academic topic you like. Write an email of 190 to 230 words in which you introduce yourself, summarise your proposed research, mention an attachment, acknowledge her time constraints, and make a tentative request.",
 placeholder="Subject: …\n\nDear Professor Almeida,\n\n…",
 checks=[
  dict(label="190 sampai 230 kata", kind="words", min=190, max=230),
  dict(label="8 sampai 18 kalimat", kind="sent", min=8, max=18),
  dict(label="Ada baris Subject:", kind="re", re=r"subject\s*:"),
  dict(label="Salam: Dear Professor / Dr + nama", kind="re", re=r"dear\s+(dr|professor|prof)\b"),
  dict(label="Permintaan tentatif (would you consider / I would be most grateful / I was wondering whether / I would welcome the opportunity)", kind="re", re=r"would you consider|would it be possible|i would (therefore )?be (very |most |extremely )?grateful|i was wondering (if|whether)|i would welcome the opportunity|i hope you might"),
  dict(label="Mengakui kesibukan (appreciate / aware / demands on your time / time constraints)", kind="re", re=r"appreciate|aware (that|of)|demands on your time|time constraints|i realise|i understand that you"),
  dict(label="Kosakata akademik (dissertation / methodology / framework / literature / research question / empirical)", kind="re", re=r"dissertation|thesis|methodology|framework|literature|research question|empirical|hypothesis|scholarship"),
  dict(label="Penghubung formal (moreover / furthermore / in addition / nevertheless / consequently / regarding / with regard to / in light of)", kind="re", re=r"moreover|furthermore|in addition|nevertheless|consequently|regarding|with regard to|in light of|owing to"),
  dict(label="Menyebut lampiran (attach / enclosed / appended)", kind="re", re=r"attach|enclos|append"),
  dict(label="Penutup: Yours sincerely / Kind regards / Best regards", kind="re", re=CLOSING),
  dict(label="Tanpa kontraksi (formal)", kind="re", re=NOCONTR),
  dict(label="Tiap kalimat diawali huruf kapital", kind="cap"),
 ],
 model=("Subject: Enquiry about possible dissertation supervision<br><br>Dear Professor Almeida,<br><br>"
  "I hope this email finds you well. I am a final-year Master’s student in Sociology, and I am writing to enquire whether you would consider supervising my dissertation.<br><br>"
  "Having read your recent article on digital labour in Southeast Asia, I was struck by your argument that platform work reproduces, rather than dissolves, existing inequalities. My proposed research asks how gig workers in Jakarta negotiate this tension in everyday practice. I intend to combine semi-structured interviews with a small-scale survey, and I have attached a two-page outline of the research question, the theoretical framework, and the methodology.<br><br>"
  "I am well aware that you must receive many requests at this point in the academic year, and I fully appreciate the demands on your time. I would therefore be most grateful if you could let me know whether the topic falls within your current interests, even if you are unable to take on further students. Moreover, I would welcome any suggestions of colleagues who might be better placed to advise me. I would be happy to meet at your convenience, either in person or online.<br><br>"
  "Thank you for your time and consideration. I look forward to hearing from you.<br><br>Yours sincerely,<br>Maya Putri"
  "<br><span class=\"ir tr\" lang=\"id\">Ringkasan: mahasiswa pascasarjana memperkenalkan diri, merangkum rencana penelitian tentang pekerja gig, melampirkan outline, mengakui kesibukan profesor, dan meminta kesediaan membimbing dengan nada tentatif.</span>"),
 rubric=[
  "Content (2): perkenalan, ringkasan penelitian yang spesifik, lampiran, pengakuan waktu penerima, dan permintaan.",
  "Communicative achievement (1): register akademik, tentatif, tidak menuntut; memberi jalan keluar (saran kolega lain).",
  "Organisation (1): paragraf runtut dengan penghubung formal (moreover, therefore); pembuka dan penutup efisien.",
  "Language (2): variasi struktur (participle clause: Having read …; nominalisasi), hedging (would you consider, I would be most grateful), kosakata akademik tepat, tanpa kontraksi.",
 ])
