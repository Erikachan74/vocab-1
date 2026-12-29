# -*- coding: utf-8 -*-
"""Section Email Writing (academic English, B1-C2) untuk Grammar+Writing 47: meminta masukan kuesioner ke dosen, dan menanggapi hasil review naskah ke editor jurnal. Tema Food Systems, Nutrition, and Food Waste."""
NOCON = r"^(?![\s\S]*(n['’]t\b|\bI['’](m|ve|d|ll)\b|\b(it|that|there|here)['’]s\b|\bwon['’]t\b|\bcan['’]t\b))[\s\S]+$"
SIGN = r'(yours\s+(sincerely|faithfully)|kind\s+regards|best\s+regards|best\s+wishes|with\s+best\s+wishes|respectfully|sincerely)'

STRUKTUR = ('<h3 lang="id">Section Email Writing (academic English, level B1 sampai C2): meminta masukan atas kuesioner dan menanggapi hasil review naskah</h3>'
 '<p class="instr" lang="id">Konteks hari ini: kamu menulis kepada <b>dosen</b> untuk meminta masukan atas kuesioner penelitian tentang sampah makanan di kampus, dan kepada <b>editor jurnal</b> untuk menanggapi hasil review naskahmu sambil meminta perpanjangan waktu. Keduanya memakai gaya academic English: sopan, jelas, ringkas, tanpa kontraksi, dan dengan struktur tetap.</p>'
 '<div class="tw"><table><thead><tr><th>Bagian</th><th>Isi</th><th>Contoh</th></tr></thead><tbody>'
 '<tr><td><b>Subject</b></td><td>Spesifik: tujuan + objek (3 sampai 8 kata).</td><td>Request for feedback on draft questionnaire</td></tr>'
 '<tr><td><b>Salutation</b></td><td>Dear + gelar + nama belakang; editor tanpa nama: Dear Editor,</td><td>Dear Dr Okafor,</td></tr>'
 '<tr><td><b>Opening</b></td><td>Tujuan di kalimat pertama; sebut proyek atau nomor naskah.</td><td>I am writing to ask for your comments on the draft questionnaire for my dissertation.</td></tr>'
 '<tr><td><b>Body</b></td><td>Latar singkat → permintaan atau tanggapan → alasan → apa yang sudah kamu lakukan atau lampirkan.</td><td>I have attached the questionnaire. I would be grateful if you could check the wording of questions 5 to 8.</td></tr>'
 '<tr><td><b>Closing</b></td><td>Tenggat, tawaran bertemu, dan terima kasih.</td><td>I would be happy to meet at a time that suits you. Thank you for your advice.</td></tr>'
 '<tr><td><b>Sign-off</b></td><td>Nama dikenal → Yours sincerely, / Kind regards,; tidak dikenal → Yours faithfully,</td><td>Kind regards,<br>Rina Putri</td></tr>'
 '</tbody></table></div><p class="note" lang="id">Hindari kontraksi (I’m, can’t, it’s) di email formal. Untuk menanggapi review, urutannya: terima kasih → ringkasan perubahan → tanggapan sopan atas poin yang tidak kamu setujui (dengan alasan dan bukti) → permintaan (misalnya perpanjangan waktu). Jangan defensif; pakai <i>although</i>, <i>while</i>, dan <i>would it be possible to</i>.</p>')

TANGGA = ('<h3 lang="id">Satu pesan, empat level: meminta dosen memeriksa kuesioner</h3>'
 '<p class="instr" lang="id">Isinya sama: kamu meminta dosen memeriksa kata-kata pada beberapa pertanyaan kuesioner. Perhatikan bagaimana kalimat makin tentatif, padat, dan formal dari B1 ke C2.</p>'
 '<div class="tw"><table><thead><tr><th>Level</th><th>Kalimat permintaan</th><th>Yang berubah</th></tr></thead><tbody>'
 '<tr><td><b>B1</b></td><td>I made a questionnaire. Can you look at questions five to eight? Please tell me if they are good.</td><td><span lang="id">Kalimat pendek, pertanyaan langsung.</span></td></tr>'
 '<tr><td><b>B2</b></td><td>I have written a questionnaire, so I was wondering whether you could check the wording of questions five to eight, because I am not sure they are clear.</td><td><span lang="id">so (akibat), I was wondering whether, because.</span></td></tr>'
 '<tr><td><b>C1</b></td><td>As some of the items may be ambiguous, I should be most grateful if you would comment on the wording of questions five to eight before I begin the pilot study.</td><td><span lang="id">As + alasan, should be most grateful if, before + klausa.</span></td></tr>'
 '<tr><td><b>C2</b></td><td>Given that several items appear open to more than one interpretation, I should be grateful for your guidance on whether questions five to eight might be reworded prior to the pilot, lest they should compromise the validity of the responses.</td><td><span lang="id">Given that, open to interpretation, prior to, lest … should.</span></td></tr>'
 '</tbody></table></div><p class="note" lang="id">Formal: <i>I should be grateful if you would advise me on this matter.</i> Sehari-hari (ke teman sekelompok): <i>Could you take a look at questions 5 to 8? I think they’re confusing.</i> Struktur C2 tidak perlu dipakai bila pesan B2 sudah jelas.</p>')

FRASA = ('<h3 lang="id">Frasa berguna per fungsi (dosen dan editor jurnal)</h3>'
 '<div class="tw"><table><thead><tr><th>Fungsi</th><th>B1 sampai B2</th><th>C1 sampai C2</th><th>Sehari-hari (bukan untuk dosen)</th></tr></thead><tbody>'
 '<tr><td>Meminta masukan</td><td>Could you check my questionnaire, please?</td><td>I should be most grateful if you could comment on the wording of the items.</td><td>Can you have a quick look at this?</td></tr>'
 '<tr><td>Berterima kasih atas review</td><td>Thank you for the comments on my article.</td><td>I should like to thank the reviewers for their careful and constructive comments.</td><td>Thanks for the feedback!</td></tr>'
 '<tr><td>Meringkas perubahan</td><td>I have changed the introduction and added a new table.</td><td>In response to the reviewers’ comments, the introduction has been shortened and a summary table has been added.</td><td>I’ve fixed the intro and added a table.</td></tr>'
 '<tr><td>Tidak setuju dengan sopan</td><td>I do not agree that more households are needed, but I understand the point.</td><td>While I appreciate Reviewer 2’s concern, I would respectfully argue that the sample is adequate for an exploratory study.</td><td>I get the point, but I don’t think we need more people.</td></tr>'
 '<tr><td>Meminta perpanjangan waktu</td><td>Could I have two more weeks to send the new version?</td><td>Would it be possible to extend the deadline by two weeks, so that the revisions may be completed thoroughly?</td><td>Any chance of a bit more time?</td></tr>'
 '<tr><td>Menyarankan</td><td>I think the same reviewers should read it again.</td><td>I would suggest that the revised version be returned to the original reviewers.</td><td>Maybe the same people can look at it again?</td></tr>'
 '<tr><td>Menawarkan data</td><td>I can send the raw data.</td><td>Should it be of assistance, I would be glad to supply the anonymised data set.</td><td>Happy to send the data if you want it.</td></tr>'
 '</tbody></table></div>')

MCQ = [
 dict(q="You are writing to your lecturer to ask for feedback on a questionnaire. Which subject line is best?",
  opts=["Hello", "Request for feedback on draft questionnaire", "Please read this immediately!!!", "My project and many other things"], ans=1,
  why=["Tidak menyebut keperluan. Contoh benar: “Request for feedback on draft questionnaire.”",
       "Benar. Spesifik: tujuan (request for feedback) dan objek (draft questionnaire). Contoh: “Query about sample size.”",
       "Terlalu menuntut dan tidak sopan. Contoh benar: “Request for brief feedback this week.”",
       "Terlalu umum dan tidak spesifik. Contoh benar: “Question about survey design.”"],
  tip="Subject: tujuan + objek dalam 3 sampai 8 kata."),
 dict(q="You are replying to a journal editor whose name you cannot find. How should you begin and end the email?",
  opts=["Hi there, … Cheers,", "Dear Editor, … Yours faithfully,", "Dear Editor, … Yours sincerely,", "Dear Dr Editor, … Best,"], ans=1,
  why=["Terlalu santai untuk editor jurnal. Contoh benar: “Dear Editor, … Yours faithfully,”.",
       "Benar. Nama tak diketahui → Dear Editor dan Yours faithfully. Contoh: “Dear Sir or Madam, … Yours faithfully,”.",
       "Yours sincerely dipasangkan dengan nama yang diketahui. Contoh: “Dear Dr Lindqvist, … Yours sincerely,”.",
       "Dear Dr Editor bukan sapaan yang benar dan Best terlalu informal. Contoh: “Dear Editor, … Yours faithfully,”."],
  tip="Dear + nama → Yours sincerely; Dear Editor / Sir or Madam → Yours faithfully."),
 dict(q="Which sentence asks for an extension in the most appropriate academic register?",
  opts=["Give me two more weeks.", "Would it be possible to extend the deadline by two weeks?", "Can I get more time? Thx.", "I will take two more weeks, OK?"], ans=1,
  why=["Memerintah. Contoh benar: “Could you grant me two more weeks?”",
       "Benar. Would it be possible to … = tentatif dan sopan. Contoh: “Would it be possible to submit the revision by 14 January?”",
       "Santai dan memakai singkatan. Contoh benar: “Could I request a short extension?”",
       "Memberi pernyataan sepihak, bukan permintaan. Contoh benar: “I should be grateful for an extension.”"],
  tip="Permintaan: Would it be possible to …? / I should be grateful if … / Could I request …?"),
 dict(q="You disagree with a reviewer’s suggestion. Which sentence expresses disagreement politely?",
  opts=["The reviewer is wrong about the sample.", "While I appreciate the reviewer’s concern, I would respectfully argue that the sample is adequate for an exploratory study.", "That comment is not useful at all.", "I refuse to change anything."], ans=1,
  why=["Menuduh dan tidak diplomatis. Contoh benar: “I understand the concern about the sample.”",
       "Benar. Mengakui (while I appreciate …), lalu argumen dengan hedging (would respectfully argue). Contoh: “Although the point is valid, I believe …”.",
       "Menghina dan tidak profesional. Contoh benar: “I found this comment thought-provoking.”",
       "Menolak tanpa alasan. Contoh benar: “I have retained the original wording for the following reason: …”."],
  tip="Tidak setuju: akui poin → argumen dengan bukti → hedging (would respectfully argue, may well)."),
 dict(q="Which sentence uses the subjunctive correctly to make a polite suggestion?",
  opts=["I suggest that the revised version is sent to the same reviewers.", "I suggest that the revised version be sent to the same reviewers.", "I suggest that the revised version to be sent to the same reviewers.", "I suggest the revised version sent to the same reviewers."], ans=1,
  why=["is sent bukan subjunctive. Contoh benar: “I suggest that it be sent.”",
       "Benar. suggest that + subjek + be + V3. Contoh: “I suggest that the file be deleted.”",
       "to be sent tidak dipakai setelah suggest that. Contoh benar: “suggest that it be sent”.",
       "Tanpa that atau kata kerja bantu, kalimat tidak lengkap. Contoh benar: “I suggest sending the version to the same reviewers.”"],
  tip="suggest / recommend that + subjek + (should) V1 atau be + V3."),
 dict(q="Which version removes contractions and sounds appropriate for a formal email?",
  opts=["I’m writing because I can’t finish by Friday.", "I am writing because I am unable to finish by Friday.", "It’s just that I won’t manage it, sorry.", "I’ve tried hard but it’s not ready."], ans=1,
  why=["Memakai kontraksi I’m dan can’t. Contoh benar: “I am writing because I cannot finish by Friday.”",
       "Benar. Tanpa kontraksi, sopan, dan jelas. Contoh: “I am writing to request an extension.”",
       "Santai dan penuh kontraksi. Contoh benar: “I am afraid that I will not be able to finish it.”",
       "Kontraksi dan terlalu singkat. Contoh benar: “I have tried hard, but it is not yet ready.”"],
  tip="Email formal: tulis penuh (I am, cannot, it is) dan gunakan struktur sopan."),
]

W1 = dict(
 title='Writing 1: Email asking a lecturer to check a draft questionnaire (B1 sampai B2)',
 level='B1–B2: email 100 sampai 130 kata',
 prompt='You are a master’s student researching how university students waste food. You have written a questionnaire with twelve questions and plan to give it to forty students next week. Write an email to your lecturer, Dr Okafor. Explain that you have attached the draft, ask whether she could check the wording of questions 5 to 8, ask how many respondents you need to obtain reliable results, suggest a short meeting on Wednesday, and thank her. Write 100 to 130 words, with a Subject line, a salutation, and a sign-off, and do not use contractions.',
 placeholder='Subject: …\n\nDear Dr Okafor,\n\n…',
 checks=[
  dict(label='100 sampai 130 kata', kind='words', min=100, max=130),
  dict(label='6 sampai 14 kalimat', kind='sent', min=6, max=14),
  dict(label='Ada baris Subject:', kind='re', re=r'subject\s*:'),
  dict(label='Salam: Dear Dr Okafor / Dear + gelar', kind='re', re=r'dear\s+(sir|madam|ms|mr|dr|professor|prof)\b'),
  dict(label='Permintaan sopan (would it be possible / I was wondering whether / I would be grateful if / could you / may I)', kind='re', re=r'would it be possible|i was wondering (if|whether)|i would be (very |most )?grateful|could (you|i)\b|may i\b|would you mind|i would appreciate|i should be grateful'),
  dict(label='Menyebut kuesioner dan lampiran (questionnaire / attached)', kind='re', re=r'(?=[\s\S]*questionnaire)(?=[\s\S]*attach)'),
  dict(label='Meminta memeriksa kata-kata pertanyaan (wording / questions / clear)', kind='re', re=r'wording|questions? (5|five)|clear|ambig'),
  dict(label='Menanyakan jumlah responden (how many / respondents / participants / sample)', kind='re', re=r'how many|respondents|participants|sample'),
  dict(label='Mengusulkan pertemuan (meeting / meet / Wednesday)', kind='re', re=r'meeting|\bmeet\b|wednesday'),
  dict(label='Terima kasih (thank you / grateful / appreciate)', kind='re', re=r'thank|grateful|appreciate'),
  dict(label='Penutup: Yours sincerely / Kind regards', kind='re', re=SIGN),
  dict(label='Tanpa kontraksi (formal): tidak ada I’m, don’t, can’t, it’s', kind='re', re=NOCON),
  dict(label='Tiap kalimat diawali huruf kapital', kind='cap'),
 ],
 model='Subject: Request for feedback on draft questionnaire<br><br>Dear Dr Okafor,<br><br>I am writing about my research project on food waste among university students. I have attached the draft questionnaire, which contains twelve questions and which I plan to give to forty students next week.<br><br>I would be grateful if you could check the wording of questions 5 to 8, as I am not sure whether they are clear enough. I was also wondering how many respondents I would need in order to obtain reliable results.<br><br>Would it be possible to meet for ten minutes on Wednesday to discuss these points? Thank you very much for your time and advice.<br><br>Kind regards,<br>Rina Putri',
 rubric=['Content (2): tujuan, lampiran kuesioner, permintaan memeriksa pertanyaan 5 sampai 8, pertanyaan jumlah responden, usul pertemuan, dan terima kasih.', 'Communicative achievement (1): register formal-sopan, ringkas, dan tidak menuntut.', 'Organisation (1): Subject, salam, paragraf (latar, permintaan, lalu usul), penutup yang tepat.', 'Language (2): pertanyaan tidak langsung (whether, how many), kata kerja modal, tanpa kontraksi, dan ejaan tepat.']
)

W2 = dict(
 title='Writing 2: Email to a journal editor responding to reviewers (C1 sampai C2)',
 level='C1–C2: email 180 sampai 230 kata',
 prompt='Your article on household food waste, submitted to the Journal of Food Policy, has been returned with the decision “major revisions”. Write an email to the editor, Dr Lindqvist. Thank her and the reviewers, summarise the main changes you have made (a new summary table and a shorter introduction), respond politely to Reviewer 2’s request for a larger sample by explaining why your sample of 120 households is adequate for an exploratory study and by saying that you have added a limitations paragraph, ask for a two-week extension (using “Would it be possible …” or “I should be grateful if …”), suggest (using “suggest that” or “recommend that” + be / V1) that the revised version be returned to the same reviewers, and offer to supply the anonymised data. Write 180 to 230 words, with a Subject line, a formal salutation, and a sign-off, and do not use contractions. Use at least one concessive structure (although / while / whereas / nevertheless).',
 placeholder='Subject: …\n\nDear Dr Lindqvist,\n\n…',
 checks=[
  dict(label='180 sampai 230 kata', kind='words', min=180, max=230),
  dict(label='8 sampai 18 kalimat', kind='sent', min=8, max=18),
  dict(label='Ada baris Subject: yang menyebut revisi (revision / manuscript / article / reviewers)', kind='re', re=r'subject\s*:[^\n]*(revis|manuscript|article|review|response)'),
  dict(label='Salam: Dear Dr Lindqvist / Dear Editor', kind='re', re=r'dear\s+(editor|sir|madam|professor|prof|dr)\b'),
  dict(label='Berterima kasih kepada editor dan reviewer (thank / grateful / appreciate)', kind='re', re=r'thank|grateful|appreciate'),
  dict(label='Merangkum perubahan (revised / changes / added / shortened / summary table)', kind='re', re=r'(?=[\s\S]*(revis|chang|added|shortened|amend))(?=[\s\S]*(table|introduction))'),
  dict(label='Menyebut Reviewer 2 dan ukuran sampel (Reviewer 2 / sample / 120 households)', kind='re', re=r'(?=[\s\S]*reviewer\s*(2|two))(?=[\s\S]*(sample|120|households))'),
  dict(label='Konsesif: although / while / whereas / nevertheless / however', kind='re', re=r'\b(although|though|while|whereas|nevertheless|however|even though)\b'),
  dict(label='Menyebut paragraf keterbatasan (limitations)', kind='re', re=r'limitation'),
  dict(label='Meminta perpanjangan (extension / extend / two weeks)', kind='re', re=r'extension|extend|two weeks|two more weeks'),
  dict(label='Saran dengan subjunctive: suggest that / recommend that + V1 atau be + V3', kind='re', re=r'(suggest|recommend|propose)\s+that\b'),
  dict(label='Menawarkan data (data / supply / provide / share / happy / glad)', kind='re', re=r'(?=[\s\S]*data)(?=[\s\S]*(supply|provide|share|happy to|glad to|pleased to|send))'),
  dict(label='Permintaan sopan (would it be possible / I should be grateful if / could)', kind='re', re=r'would it be possible|i (should|would) be (very |most )?grateful|could (you|i)\b|i would appreciate'),
  dict(label='Penutup: Yours sincerely / Kind regards', kind='re', re=SIGN),
  dict(label='Tanpa kontraksi (formal)', kind='re', re=NOCON),
  dict(label='Tiap kalimat diawali huruf kapital', kind='cap'),
 ],
 model='Subject: Response to reviewers – revised article on household food waste<br><br>Dear Dr Lindqvist,<br><br>Thank you for your decision on my article and for the careful comments of the two reviewers, which have helped me to improve the manuscript considerably. I am confident that the revised version is much stronger as a result. I should like to summarise the main changes. The introduction has been shortened by about a third, and a new summary table has been added to make the results easier to follow.<br><br>Reviewer 2 asked for a larger sample. While I appreciate this concern, I would respectfully argue that 120 households are adequate for an exploratory study, whose aim is to identify patterns rather than to estimate national figures. Nevertheless, I have added a paragraph on limitations, in which the sample size is discussed openly.<br><br>Would it be possible to extend the deadline by two weeks, so that the remaining revisions may be completed thoroughly? I would also suggest that the revised version be returned to the same reviewers. Should it be of assistance, I would be glad to supply the anonymised data. I remain grateful for your patience throughout this process.<br><br>Yours sincerely,<br>Rina Putri',
 rubric=['Content (2): terima kasih, ringkasan perubahan, tanggapan atas Reviewer 2 dengan alasan, paragraf keterbatasan, permintaan perpanjangan, saran, dan tawaran data.', 'Communicative achievement (1): register akademik-formal, tentatif, tidak defensif.', 'Organisation (1): Subject, salam, paragraf runtut (terima kasih dan perubahan, tanggapan, permintaan dan saran), penutup.', 'Language (2): subjunctive (suggest that … be), struktur konsesif (while / nevertheless), klausa relatif, kosakata Vocab 47, dan tanpa kontraksi.']
)
