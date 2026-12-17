# -*- coding: utf-8 -*-
"""Section Email Writing (academic English, B1-C2) untuk Grammar+Writing 31: meminta perpanjangan kamar ke kantor akomodasi universitas, dan meminta kunjungan riset serta bantuan tempat tinggal ke profesor tamu. Tema perumahan dan kehidupan kota."""

STRUKTUR = ('<h3 lang="id">Section Email Writing (academic English, level B1 sampai C2): kantor akomodasi dan profesor tamu</h3>'
 '<p class="instr" lang="id">Konteks hari ini berbeda dari kelas sebelumnya: kamu menulis kepada kantor akomodasi universitas (Accommodation Office) untuk meminta perpanjangan kamar asrama karena sidang tesis diundur, dan kepada seorang profesor di universitas lain untuk meminta kunjungan riset singkat sekaligus saran tempat tinggal sementara. Aturan dasarnya tetap:</p>'
 '<div class="tw"><table><thead><tr><th>Bagian</th><th>Isi</th><th>Contoh</th></tr></thead><tbody>'
 '<tr><td><b>Subject</b></td><td>Spesifik: urusan + nomor kamar atau acara (3 sampai 8 kata).</td><td>Request to extend room contract – Room 214</td></tr>'
 '<tr><td><b>Salutation</b></td><td>Dear + gelar + nama belakang; bila tidak tahu penerima: Dear Sir or Madam,</td><td>Dear Professor Marsh,</td></tr>'
 '<tr><td><b>Opening</b></td><td>Tujuan di kalimat pertama + identitas (nama, program, nomor kamar).</td><td>I am writing to ask whether my room contract could be extended by two months.</td></tr>'
 '<tr><td><b>Body</b></td><td>Latar singkat → permintaan dan alasan → tawaran atau alternatif → lampiran.</td><td>My thesis defence has been postponed until 12 March, so I will still need accommodation until then.</td></tr>'
 '<tr><td><b>Closing</b></td><td>Terima kasih + kesediaan memberi informasi tambahan.</td><td>Thank you for considering my request. I would be happy to provide any further details.</td></tr>'
 '<tr><td><b>Sign-off</b></td><td>Nama dikenal → Yours sincerely, / Kind regards,; tidak dikenal → Yours faithfully,</td><td>Yours faithfully,<br>Maya Putri</td></tr>'
 '</tbody></table></div><p class="note" lang="id">Hindari kontraksi (I’m, can’t, it’s) di email formal. Jangan menjelaskan masalah pribadi atau keuangan secara berlebihan; cukup alasan akademik yang jelas (postponed defence, research visit). Tawarkan solusi, misalnya membayar sewa tambahan atau memberi seminar singkat, bukan hanya meminta.</p>')

TANGGA = ('<h3 lang="id">Satu pesan, empat level: meminta perpanjangan kamar</h3>'
 '<p class="instr" lang="id">Isinya sama: sidang tesismu diundur dan kamu perlu tinggal dua bulan lebih lama. Perhatikan bagaimana kalimat makin tentatif, padat, dan formal dari B1 ke C2.</p>'
 '<div class="tw"><table><thead><tr><th>Level</th><th>Kalimat permintaan</th><th>Yang berubah</th></tr></thead><tbody>'
 '<tr><td><b>B1</b></td><td>My thesis exam is later. Can I stay in my room two more months, please?</td><td><span lang="id">Kalimat pendek, alasan dan permintaan langsung.</span></td></tr>'
 '<tr><td><b>B2</b></td><td>I am afraid that my thesis defence has been postponed, so I would like to ask whether I could extend my room contract by two months.</td><td><span lang="id">I am afraid that, has been postponed, would like to ask whether, extend.</span></td></tr>'
 '<tr><td><b>C1</b></td><td>As my defence has been rescheduled for March, I would be grateful if you would consider extending my tenancy by two months, for which I would be happy to pay the standard rate.</td><td><span lang="id">As + alasan, would be grateful if, for which (tawaran pembayaran).</span></td></tr>'
 '<tr><td><b>C2</b></td><td>In view of the postponement of my defence until March, I should be most obliged if the Office could see its way to extending my tenancy for a further two months, an arrangement I would, of course, be glad to settle at the standard rate.</td><td><span lang="id">In view of, should be most obliged, see its way to, nominalisasi (the postponement of).</span></td></tr>'
 '</tbody></table></div><p class="note" lang="id">Formal: <i>I would be grateful if you could consider …</i> Sehari-hari (ke teman satu rumah): <i>Any chance I can stay a bit longer?</i> Struktur <i>see its way to</i> dan <i>should be most obliged</i> cocok di C2, tetapi jangan dipaksakan bila membuat kalimat berbelit.</p>')

FRASA = ('<h3 lang="id">Frasa berguna per fungsi (kantor akomodasi dan profesor tamu)</h3>'
 '<div class="tw"><table><thead><tr><th>Fungsi</th><th>B1 sampai B2</th><th>C1 sampai C2</th><th>Sehari-hari (bukan untuk dosen)</th></tr></thead><tbody>'
 '<tr><td>Membuka</td><td>I am writing about my room contract.</td><td>I am writing with regard to my tenancy at Hall B, Room 214, which is due to expire at the end of January.</td><td>Hi, quick question about my room.</td></tr>'
 '<tr><td>Menjelaskan alasan</td><td>My defence is later, so I need the room longer.</td><td>Owing to the rescheduling of my defence, I will require accommodation beyond the current expiry date.</td><td>My exam got pushed back, so I’m stuck.</td></tr>'
 '<tr><td>Meminta</td><td>Could I extend my contract by two months?</td><td>I should like to enquire whether it would be possible to extend my tenancy by two months.</td><td>Can I stay a bit longer?</td></tr>'
 '<tr><td>Menawarkan solusi</td><td>I can pay the same rent for the extra months.</td><td>I would, of course, be willing to pay the standard rate for the additional period and to sign any revised agreement.</td><td>I’ll pay the same rent, no problem.</td></tr>'
 '<tr><td>Meminta saran tempat tinggal</td><td>Do you know a cheap place near the university?</td><td>I would be most grateful for any advice on short-term accommodation within walking distance of the department.</td><td>Know anywhere cheap nearby?</td></tr>'
 '<tr><td>Menutup</td><td>Thank you for your help. I look forward to your reply.</td><td>Thank you for considering my request; I would be happy to supply any further information that may be required.</td><td>Thanks a lot!</td></tr>'
 '</tbody></table></div>')

MCQ = [
 dict(q="You are writing to the Accommodation Office to ask for a longer room contract. Which subject line is the best?",
  opts=["Help!!!", "Request to extend room contract – Room 214", "Room", "Please read this carefully and answer me today"], ans=1,
  why=["Terlalu dramatis dan tidak informatif. Contoh benar: “Request to extend room contract – Room 214.”",
       "Benar. Spesifik: apa yang diminta dan nomor kamar. Contoh: “Query about tenancy end date – Hall B.”",
       "Terlalu singkat; penerima tak tahu isinya. Contoh benar: “Question about room contract.”",
       "Terlalu panjang dan menuntut. Contoh benar: “Request for extension – Room 214 (ID 3321).”"],
  tip="Subject: urusan + nomor kamar atau acara dalam 3 sampai 8 kata."),
 dict(q="You do not know the name of the person at the Accommodation Office. How should you begin and end the email?",
  opts=["Hi guys, … Cheers,", "Dear Sir or Madam, … Yours faithfully,", "Dear Professor Marsh, … Yours faithfully,", "To whom, … Best,"], ans=1,
  why=["Terlalu santai untuk email resmi. Contoh benar: “Dear Sir or Madam,”.",
       "Benar. Penerima tak dikenal: Dear Sir or Madam … Yours faithfully. Contoh: “Dear Ms Patel, … Yours sincerely,” bila nama diketahui.",
       "Professor Marsh adalah profesor di universitas lain, bukan staf kantor akomodasi; salam harus cocok dengan penerima. Contoh benar: “Dear Professor Marsh, … Kind regards,”.",
       "“To whom” tidak lengkap. Contoh benar: “To whom it may concern,” (lebih kaku)."],
  tip="Dear Sir or Madam → Yours faithfully; Dear + nama → Yours sincerely / Kind regards."),
 dict(q="Which sentence is the most appropriate for a formal email to the Accommodation Office?",
  opts=["My exam got pushed back, so I’m stuck. Fix it.", "I would be grateful if you could consider extending my tenancy by two months.", "Give me the room until March, OK?", "I can’t leave, so you must let me stay."], ans=1,
  why=["Terlalu santai (got pushed back, I’m) dan menuntut. Contoh benar: “My defence has been postponed.”",
       "Benar. Tentatif, sopan, dan tanpa kontraksi. Contoh: “I was wondering whether it might be possible to extend my contract.”",
       "Perintah langsung dan tidak sopan. Contoh benar: “Could you extend my contract until March?”",
       "Menuntut (you must) dan memakai kontraksi. Contoh benar: “Would it be possible to remain until March?”"],
  tip="Gunakan would / could / I was wondering whether untuk meminta secara sopan."),
 dict(q="Which sentence gives a reason professionally, without over-sharing?",
  opts=["My boyfriend dumped me and I have nowhere else to go.", "As my defence has been postponed until March, I will need accommodation for a further two months.", "I just don’t feel like moving at the moment.", "The new room is awful and my roommate is annoying."], ans=1,
  why=["Terlalu pribadi dan emosional. Contoh benar: “My circumstances have changed.”",
       "Benar. Singkat, faktual, dan akademik. Contoh: “Owing to the rescheduling of my defence, I will require accommodation until March.”",
       "Alasan tidak meyakinkan dan terkesan malas. Contoh benar: “It would be difficult to move at this stage of my research.”",
       "Mengeluh tentang kamar atau teman; tidak menjawab permintaan. Contoh benar: “I would be grateful if I could remain in my current room.”"],
  tip="Alasan cukup satu klausa akademik: postponed defence / research visit / fieldwork."),
 dict(q="Choose the C1-level version of: “Can I stay for two more months? I will pay the same rent.”",
  opts=["Can I stay longer? Same money, OK?", "As my defence has been rescheduled, I would be grateful if you would consider extending my tenancy, for which I would pay the standard rate.", "Give me two more months and I pay.", "I stay two more months, please."], ans=1,
  why=["Terlalu singkat dan tak formal. Contoh benar: “Could I extend my tenancy by two months?”",
       "Benar. Alasan dengan As + klausa, permintaan tentatif would be grateful if, dan for which. Contoh: “Given the postponement of my defence, I should like to enquire about …”.",
       "Terdengar menuntut dan gramatikalnya lemah. Contoh benar: “I would be happy to pay the standard rate.”",
       "Terlalu sederhana dan kurang sopan. Contoh benar: “Would it be possible to stay for two more months?”"],
  tip="C1: alasan (As / Given / Owing to) + permintaan tentatif (would be grateful if)."),
 dict(q="You write to Professor Marsh to ask for a research visit. Which offer in return is most suitable?",
  opts=["I will buy you a gift if you accept.", "I would be glad to give a short seminar to your research group during my stay.", "I will complain to the dean if you refuse.", "I will visit anyway, maybe."], ans=1,
  why=["Hadiah terdengar seperti suap. Contoh benar: “I would be happy to contribute to your seminar series.”",
       "Benar. Menawarkan kontribusi akademik yang nyata. Contoh: “I could share my data with your group.”",
       "Ancaman; tidak profesional. Contoh benar: “I would be grateful for your consideration.”",
       "Tidak sopan dan tidak jelas. Contoh benar: “I would, of course, abide by your schedule.”"],
  tip="Tawarkan sesuatu yang nyata dan terbatas: seminar, data, atau bantuan teknis."),
 dict(q="Which closing sentence is the most polite and professional?",
  opts=["Reply fast.", "Thank you for considering my request; I would be happy to supply any further information.", "Tell me ASAP!!!", "Hope you say yes lol."], ans=1,
  why=["Terlalu singkat dan memerintah. Contoh benar: “I look forward to hearing from you.”",
       "Benar. Berterima kasih dan menawarkan informasi tambahan. Contoh: “I would be glad to discuss it further.”",
       "Mendesak dan memakai tanda seru berlebihan. Contoh benar: “I would be grateful for a reply at your earliest convenience.”",
       "Terlalu santai (lol). Contoh benar: “I hope that this is possible.”"],
  tip="Penutup: terima kasih + kesediaan memberi informasi + harapan balasan."),
]

W1 = dict(
 title='Writing 1: Email to the Accommodation Office (B1 sampai B2)',
 level='B1–B2: email 110 sampai 140 kata',
 prompt='You live in Room 214 at Hall B, and your contract ends on 31 January. Your thesis defence has been postponed until 12 March. Write an email to the Accommodation Office. Write 110 to 140 words. Include a subject line, the purpose of the email, your room number and contract end date, the reason, a polite request to extend your contract by two months, an offer to pay the standard rent, a mention of an attachment (the letter from your supervisor), and a closing.',
 placeholder='Subject: …\n\nDear Sir or Madam,\n\n…',
 checks=[
  dict(label='110 sampai 140 kata', kind='words', min=110, max=140),
  dict(label='6 sampai 14 kalimat', kind='sent', min=6, max=14),
  dict(label='Ada baris Subject:', kind='re', re=r'subject\s*:'),
  dict(label='Salam: Dear Sir or Madam / Dear + nama', kind='re', re=r'dear\s+(sir|madam|ms|mr|dr|professor|prof)\b'),
  dict(label='Permintaan sopan (would it be possible / I would be grateful / could I / I was wondering / I would like to ask)', kind='re', re=r'would it be possible|i would be (very |most )?grateful|could (we|i)\b|i was wondering (if|whether)|would you mind|i would appreciate|i would like to ask'),
  dict(label='Menyebut kamar dan tanggal (room / 214 / 31 January / contract)', kind='re', re=r'room|214|31 january|contract'),
  dict(label='Menyebut alasan (defence / thesis / postponed / 12 March)', kind='re', re=r'defen[cs]e|thesis|postpone|12 march'),
  dict(label='Menyebut perpanjangan dua bulan (extend / extension / two months)', kind='re', re=r'extend|extension|two months'),
  dict(label='Menyebut tawaran bayar (rent / pay / standard)', kind='re', re=r'rent|pay|standard'),
  dict(label='Menyebut lampiran (attach / attached / enclosed)', kind='re', re=r'attach|enclos'),
  dict(label='Penutup: Yours faithfully / Yours sincerely / Kind regards', kind='re', re=r'(yours\s+(sincerely|faithfully)|kind\s+regards|best\s+regards|best\s+wishes|with\s+best\s+wishes|respectfully|sincerely)'),
  dict(label='Tanpa kontraksi (formal): tidak ada I’m, don’t, can’t, it’s', kind='re', re=r"^(?![\s\S]*(n['’]t\b|\bI['’](m|ve|d|ll)\b|\b(it|that|there|here)['’]s\b|\bwon['’]t\b|\bcan['’]t\b))[\s\S]+$"),
  dict(label='Tiap kalimat diawali huruf kapital', kind='cap'),
 ],
 model='Subject: Request to extend room contract – Room 214<br><br>Dear Sir or Madam,<br><br>I am writing to ask whether my contract for Room 214 in Hall B, which ends on 31 January, could be extended by two months. My thesis defence has been postponed until 12 March, so I will still need accommodation until then.<br><br>I would be happy to pay the standard rent for the extra period, and I can sign a new agreement at your convenience. I have attached a letter from my supervisor confirming the new date of the defence.<br><br>Would it be possible to receive your answer before the end of next week? Thank you for considering my request. I look forward to hearing from you.<br><br>Kind regards,<br>Maya Putri<br><span class="ir tr" lang="id">Ringkasan: meminta perpanjangan kamar 214 sebesar dua bulan karena sidang tesis diundur ke 12 Maret, menawarkan membayar sewa standar, melampirkan surat pembimbing, dan menutup dengan sopan.</span>',
 rubric=['Content (2): ada subject, tujuan, kamar dan tanggal, alasan, tawaran bayar, lampiran, dan penutup.', 'Communicative achievement (1): register formal, sopan, tidak menuntut; alasan disampaikan faktual.', 'Organisation (1): urutan salam, tujuan, alasan, tawaran, lampiran, penutup; paragraf pendek.', 'Language (2): I am afraid …, would it be possible …, I would be happy to …, tanpa kontraksi, ejaan dan tanda baca benar.'],
)

W2 = dict(
 title='Writing 2: Email to a visiting professor (C1 sampai C2)',
 level='C1–C2: email 190 sampai 230 kata',
 prompt='You are a doctoral student who wishes to spend four weeks in April at the department of Professor Marsh, a researcher at another university, to analyse a dataset together. You have never met her. Write an email of 190 to 230 words. Introduce yourself and your research briefly, ask tentatively whether a visit would be possible, ask for advice on short-term accommodation close to the department (use at least one relative clause with whom, which, or whose, or a wish/would rather structure), offer something in return (for example, a seminar), acknowledge a possible inconvenience, offer to provide supporting documents, and thank her for her consideration.',
 placeholder='Subject: …\n\nDear Professor Marsh,\n\n…',
 checks=[
  dict(label='190 sampai 230 kata', kind='words', min=190, max=230),
  dict(label='8 sampai 18 kalimat', kind='sent', min=8, max=18),
  dict(label='Ada baris Subject:', kind='re', re=r'subject\s*:'),
  dict(label='Salam: Dear Professor Marsh', kind='re', re=r'dear\s+(professor|prof|dr|ms)\b'),
  dict(label='Permintaan tentatif (would it be possible / I should like to enquire / I would be grateful / I was wondering whether)', kind='re', re=r'would it be possible|i would (therefore )?be (very |most |extremely )?grateful|i was wondering (if|whether)|i should like to (enquire|ask)|i would like to (enquire|ask)|i should be (glad|grateful)'),
  dict(label='Menyebut kunjungan riset (visit / stay / four weeks / April / dataset)', kind='re', re=r'visit|stay|four weeks|april|dataset'),
  dict(label='Menyebut akomodasi (accommodation / flat / room / rent / short-term)', kind='re', re=r'accommodation|flat|room|rent|short-term|housing'),
  dict(label='Klausa relatif dengan whom / which / whose, atau wish / would rather', kind='re', re=r',\s*(which|whose|who|whom)\b|\b(of|to|for|with|by|from|in)\s+(whom|which)\b|\bwhose\b|\bwould rather\b|\bwish(ed)?\b'),
  dict(label='Menawarkan imbal balik (seminar / present / share / in return / happy to)', kind='re', re=r'seminar|present|share|in return|happy to|glad to'),
  dict(label='Mengakui kemungkinan ketidaknyamanan (although / albeit / despite / inconvenience / disrupt / may mean)', kind='re', re=r'although|albeit|despite|inconvenien|disrupt|may mean|whereas|much as'),
  dict(label='Menyebut dokumen pendukung (supporting / letter / CV / documentation / attach)', kind='re', re=r'supporting|letter|\bcv\b|curriculum|documentation|attach|enclos'),
  dict(label='Penghubung formal (moreover / furthermore / however / consequently / regarding / with regard to / given / owing to)', kind='re', re=r'moreover|furthermore|however|nevertheless|consequently|regarding|with regard to|in light of|given\b|owing to'),
  dict(label='Penutup: Yours sincerely / Kind regards', kind='re', re=r'(yours\s+(sincerely|faithfully)|kind\s+regards|best\s+regards|best\s+wishes|with\s+best\s+wishes|respectfully|sincerely)'),
  dict(label='Tanpa kontraksi (formal)', kind='re', re=r"^(?![\s\S]*(n['’]t\b|\bI['’](m|ve|d|ll)\b|\b(it|that|there|here)['’]s\b|\bwon['’]t\b|\bcan['’]t\b))[\s\S]+$"),
  dict(label='Tiap kalimat diawali huruf kapital', kind='cap'),
 ],
 model='Subject: Enquiry about a four-week research visit in April<br><br>Dear Professor Marsh,<br><br>I am a doctoral student at the University of Leeds, and my research concerns the effects of urban regeneration on rents in older industrial cities. I should like to ask whether it might be possible to spend four weeks in your department in April, so that we could analyse a dataset together, as your recent article on housing affordability is highly relevant to my work.<br><br>I should also be most grateful for any advice on short-term accommodation within walking distance of the department. I would rather avoid a long commute, given that I will have to read and write intensively during the visit, and rents near the campus have skyrocketed recently.<br><br>In return, I would be glad to give a short seminar to your research group, in which I could present my preliminary findings. Although a visiting student may mean some inconvenience for your team, I will be as independent as possible, and my supervisor, with whom I have discussed the plan, will gladly provide a supporting letter.<br><br>Thank you for considering my request. I would be happy to supply my CV and a short research summary.<br><br>Yours sincerely,<br>Maya Putri<br><span class="ir tr" lang="id">Ringkasan: mahasiswa doktoral memperkenalkan diri dan risetnya, bertanya apakah kunjungan empat minggu mungkin, meminta saran tempat tinggal sementara, menawarkan seminar, mengakui kemungkinan merepotkan, menawarkan surat pendukung, dan berterima kasih.</span>',
 rubric=['Content (2): perkenalan singkat, permintaan kunjungan, saran akomodasi, tawaran imbal balik, pengakuan ketidaknyamanan, dokumen pendukung, dan terima kasih.', 'Communicative achievement (1): register akademik-formal, tentatif, sopan, dan tidak mendesak.', 'Organisation (1): paragraf runtut (perkenalan dan permintaan, akomodasi, tawaran, penutup) dengan penghubung formal (given, although, in return).', 'Language (2): variasi struktur (klausa relatif dengan whom/which, would rather, Although …), hedging (I should like to enquire, would it be possible), tanpa kontraksi.'],
)
