# -*- coding: utf-8 -*-
"""Section Email Writing 14 Des (academic English, B1-C2): dosen dan ketua program: perpanjangan tenggat, cuti akademik, dan beban kerja. Memakai fungsi bantu dari en_email."""
from en_email import tbl, NOCONTR, CLOSING

STRUKTUR = ('<h3 lang="id">Section Email Writing (academic English, level B1 sampai C2): dosen dan ketua program studi</h3>'
 '<p class="instr" lang="id">Hari ini konteksnya baru: kamu menulis kepada dosen untuk meminta perpanjangan tenggat dan kepada ketua program studi (Head of Programme) untuk meminta cuti akademik atau pengaturan belajar yang lebih fleksibel. Aturan dasarnya tetap: jelas, sopan, ringkas, dan register tepat. Untuk permintaan seperti ini, sebutkan alasan secara singkat dan profesional (tanpa dramatis), tawarkan solusi dengan tanggal konkret, dan lampirkan bukti bila perlu. Tema hari ini mengikuti kelas: beban kerja, burnout, dan keseimbangan kerja-hidup.</p>'
 + tbl(['Bagian', 'Isi', 'Contoh'], [
  ['<b>Subject</b>', 'Spesifik: urusan + mata kuliah atau nomor mahasiswa (3 sampai 8 kata).', 'Request for deadline extension – Research Methods essay'],
  ['<b>Salutation</b>', 'Dear + gelar + nama belakang; bila tidak tahu: Dear Sir or Madam,', 'Dear Professor Clarke,'],
  ['<b>Opening</b>', 'Tujuan di kalimat pertama + identitas (nama, program, mata kuliah).', 'I am writing to ask whether it might be possible to extend the deadline for my essay.'],
  ['<b>Body</b>', 'Alasan singkat → solusi dan tanggal usulan → bukti atau lampiran.', 'My workload has become unmanageable; I could submit by Friday 19 December.'],
  ['<b>Closing</b>', 'Terima kasih + kesediaan menyesuaikan.', 'Thank you for considering my request. I would be glad to discuss it further.'],
  ['<b>Sign-off</b>', 'Nama dikenal → Yours sincerely, / Kind regards,; tidak dikenal → Yours faithfully,', 'Kind regards,<br>Maya Putri'],
 ])
 + '<p class="note" lang="id">Hindari kontraksi (I’m, can’t, it’s) di email formal. Jangan menjelaskan alasan terlalu pribadi; cukup “health reasons” atau “an unusually heavy workload”. Tawarkan tanggal baru yang realistis, bukan hanya meminta “lebih lama”.</p>')

TANGGA = ('<h3 lang="id">Satu pesan, empat level: meminta perpanjangan tenggat karena beban kerja</h3>'
 '<p class="instr" lang="id">Isinya sama: kamu belum bisa menyelesaikan esai pada tenggat karena beban kerja, dan meminta tambahan waktu. Perhatikan bagaimana kalimat makin tentatif, padat, dan formal dari B1 ke C2.</p>'
 + tbl(['Level', 'Kalimat permintaan', 'Yang berubah'], [
  ['<b>B1</b>', 'I have too much work. I cannot finish my essay on time. Can I have more time, please?', '<span lang="id">Kalimat pendek, alasan dan permintaan langsung.</span>'],
  ['<b>B2</b>', 'I am afraid I have been overwhelmed by my workload this month, so I would like to ask whether I could submit the essay on Friday instead.', '<span lang="id">I am afraid, overwhelmed, would like to ask whether, instead.</span>'],
  ['<b>C1</b>', 'Owing to an unusually heavy workload, I would be grateful if you would consider granting me a short extension until Friday 19 December, by which time I will have completed all the revisions.', '<span lang="id">Owing to + nomina, would be grateful if, future perfect (by which time I will have …).</span>'],
  ['<b>C2</b>', 'Much as I regret having to ask, I should be most obliged if you could see your way to extending the deadline to Friday 19 December, albeit on the understanding that the essay will meet the standard you would expect.', '<span lang="id">Much as I regret, see your way to, albeit; hedging dan konsesi formal.</span>'],
 ])
 + '<p class="note" lang="id">Formal: <i>I would be grateful if you could consider …</i> Sehari-hari (ke teman satu kelas): <i>Any chance you could give me a couple of extra days?</i> Struktur <i>albeit</i> dan <i>much as</i> cocok di C2, tetapi jangan memaksakannya bila membuat kalimat berbelit.</p>')

FRASA = ('<h3 lang="id">Frasa berguna per fungsi (dosen dan ketua program studi)</h3>'
 + tbl(['Fungsi', 'B1 sampai B2', 'C1 sampai C2', 'Sehari-hari (bukan untuk dosen)'], [
  ['Membuka', 'I am writing about my essay for Research Methods.', 'I am writing with regard to the essay due on 12 December, for which I wish to request an extension.', 'Hi, quick question about the essay.'],
  ['Meminta perpanjangan', 'Could I submit it on Friday?', 'I would be most grateful if you would consider granting a short extension until Friday 19 December.', 'Can I have a few more days?'],
  ['Menjelaskan alasan', 'I have had a very heavy workload this month.', 'Owing to an unusually heavy workload and the resulting fatigue, I have been unable to complete the revisions.', 'I’ve been swamped and burnt out.'],
  ['Menawarkan solusi', 'I can send the first half now.', 'In the meantime, I would be happy to submit a partial draft so that you can see my progress.', 'I can send what I’ve got so far.'],
  ['Meminta cuti atau pengaturan fleksibel', 'I would like to ask about a break from my studies.', 'I should like to enquire whether a one-semester interruption of studies would be possible, with a view to resuming in September.', 'Is it okay to take a semester off?'],
  ['Menutup', 'Thank you for your help. I look forward to your reply.', 'Thank you for your understanding and for considering this request.', 'Thanks so much!'],
 ]))

MCQ = [
 dict(q="You need an extension for your Research Methods essay. Which subject line is the best?", opts=["Help!!!", "Request for extension – Research Methods essay", "Essay", "I have a problem and need you to read this email now"], ans=1,
  why=["Terlalu dramatis dan tidak informatif. Contoh benar: “Request for extension – Research Methods essay.”",
       "Benar. Spesifik: apa yang diminta dan untuk apa. Contoh: “Query about essay topic – Research Methods.”",
       "Terlalu singkat; dosen tak tahu isinya. Contoh benar: “Question about essay deadline.”",
       "Terlalu panjang dan menuntut. Contoh benar: “Request for short extension – essay due 12 December.”"],
  tip="Subject: urusan + mata kuliah dalam 3 sampai 8 kata."),
 dict(q="You are writing to Professor Clarke, whom you know by name. Which salutation and sign-off are correct?", opts=["Hey Prof, … / Cheers,", "Dear Professor Clarke, … / Yours sincerely,", "Dear Sir or Madam, … / Yours sincerely,", "Dear Clarke, … / Best,"], ans=1,
  why=["Terlalu santai untuk dosen. Contoh benar untuk teman: “Hi Ana, … Cheers,”.",
       "Benar. Nama dikenal → Dear + gelar + nama belakang; sign-off Yours sincerely (BrE). Contoh: “Dear Dr Hughes, … Kind regards,”.",
       "Dear Sir or Madam dipakai bila nama tidak diketahui, dan dipasangkan dengan Yours faithfully. Contoh: “Dear Sir or Madam, … Yours faithfully,”.",
       "Menyebut nama belakang tanpa gelar tidak sopan. Contoh benar: “Dear Professor Clarke,”."],
  tip="Nama dikenal: Dear + gelar + nama + Yours sincerely. Nama tidak dikenal: Dear Sir or Madam + Yours faithfully."),
 dict(q="Which sentence is the most polite way to ask for more time?", opts=["Give me until Friday.", "I need more time, so please extend it.", "I would be grateful if you would consider granting me a short extension until Friday.", "I can’t finish, sorry."], ans=2,
  why=["Perintah langsung yang kasar. Contoh benar: “Would it be possible to submit on Friday?”",
       "Menuntut tanpa alasan dan tanpa tanggal. Contoh benar: “I would like to ask whether I could submit on Friday 19 December.”",
       "Benar. I would be grateful if you would consider … = tentatif dan sopan, dengan tanggal yang jelas. Contoh: “I would be grateful if you could confirm receipt.”",
       "Singkat, memakai kontraksi, dan tanpa solusi. Contoh benar: “I am afraid I cannot finish by the deadline.”"],
  tip="would be grateful if + you would/could + consider + permintaan dengan tanggal."),
 dict(q="Which reason is the most appropriate and professional in an email to a lecturer?", opts=["I have been burning the candle at both ends and I am completely dead.", "Owing to an unusually heavy workload this month, I have been unable to complete the revisions.", "My boss is a nightmare and keeps giving me tasks.", "I just couldn’t be bothered this week."], ans=1,
  why=["Terlalu santai dan emosional (dead). Contoh benar: “I have been under considerable pressure.”",
       "Benar. Singkat, netral, dan menyebut akibat konkret. Contoh: “Owing to illness, I was unable to attend.” = Karena sakit, saya tidak dapat hadir.",
       "Menyalahkan atasan tidak profesional. Contoh benar: “I have had to take on additional duties at work.”",
       "Jujur tetapi tidak sopan dan tidak meyakinkan. Contoh benar: “I underestimated how long the revisions would take.”"],
  tip="Alasan: singkat, netral, tanpa drama; hindari idiom santai di email formal."),
 dict(q="You want to offer a solution while asking for more time. Which sentence is the best?", opts=["I’ll send it when I can.", "In the meantime, I would be happy to submit a partial draft so that you can see my progress.", "Whatever, just wait.", "You will get it eventually."], ans=1,
  why=["Tidak ada tanggal dan memakai kontraksi (I’ll). Contoh benar: “I shall send it by Friday 19 December.”",
       "Benar. Menawarkan sesuatu yang konkret (partial draft) sambil menunggu. Contoh: “I can send the outline today.” = Saya dapat mengirim kerangkanya hari ini.",
       "Tidak sopan. Contoh benar: “I appreciate your patience.”",
       "Tidak pasti dan terdengar menyepelekan. Contoh benar: “You will receive it no later than Friday.”"],
  tip="Tawarkan sesuatu yang konkret: draf sebagian, tanggal pasti, atau bukti."),
 dict(q="Which phrase is too informal for an email to the Head of Programme?", opts=["I should like to enquire whether an interruption of studies is possible.", "Thank you for your understanding.", "No worries if it’s a pain!", "I would be happy to provide any supporting documents."], ans=2,
  why=["Formal dan lazim. Contoh: “I should like to enquire about the process.”",
       "Formal dan lazim sebagai penutup. Contoh: “Thank you for your consideration.”",
       "Benar. “No worries” dan “a pain” terlalu santai, ditambah kontraksi it’s. Ganti: “I fully understand if this is not possible.” Contoh santai: “No worries, catch you later!”",
       "Formal dan sopan. Contoh: “I can supply a medical certificate if needed.”"],
  tip="Ungkapan santai (no worries, a pain, swamped) simpan untuk teman."),
 dict(q="You are asking the Head of Programme about a one-semester break. Which sentence is the most suitable?", opts=["I wanna take a semester off.", "I should like to enquire whether a one-semester interruption of studies would be possible, with a view to resuming in September.", "Can you let me take a break?", "Tell me if a semester off is okay."], ans=1,
  why=["Terlalu santai (wanna). Contoh benar: “I would like to take a semester off.”",
       "Benar. I should like to enquire whether … + would be possible + with a view to … = formal dan tentatif. Contoh: “I wish to enquire about the deadline.”",
       "Terlalu pendek dan terdengar meminta izin sembarangan. Contoh benar: “Would it be possible to take a break?”",
       "Perintah terselubung. Contoh benar: “I would be grateful if you could advise me.”"],
  tip="I should like to enquire whether … + would be possible + with a view to + V-ing."),
]

W1 = dict(
 title="Writing 1: Email to your lecturer (B1 sampai B2)", level="B1–B2: email 110 sampai 140 kata",
 prompt="You cannot finish your Research Methods essay (due Friday 12 December) because of a very heavy workload. Write an email to your lecturer, Professor Clarke. Write 110 to 140 words. Include a subject line, a short reason, a polite request for an extension until Friday 19 December, an offer to send a partial draft now, a mention of an attachment (your outline), and a closing.",
 placeholder="Subject: …\n\nDear Professor Clarke,\n\n…",
 checks=[
  dict(label="110 sampai 140 kata", kind="words", min=110, max=140),
  dict(label="6 sampai 14 kalimat", kind="sent", min=6, max=14),
  dict(label="Ada baris Subject:", kind="re", re=r"subject\s*:"),
  dict(label="Salam: Dear Professor / Dr + nama", kind="re", re=r"dear\s+(dr|professor|prof|ms|mr)\b"),
  dict(label="Permintaan sopan (would it be possible / I would be grateful / could I / I was wondering / I would like to ask)", kind="re", re=r"would it be possible|i would be (very |most )?grateful|could (we|i)\b|i was wondering (if|whether)|would you mind|i would appreciate|i would like to ask"),
  dict(label="Ada alasan (workload / overwhelmed / busy / pressure / heavy)", kind="re", re=r"workload|overwhelm|pressure|heavy|unmanageable|busy"),
  dict(label="Menyebut tanggal usulan (Friday / 19 December)", kind="re", re=r"\bfriday\b|19\s+december|december\s+19"),
  dict(label="Menawarkan draf sebagian (partial draft / outline / first part)", kind="re", re=r"partial|draft|outline|first (half|part|section)"),
  dict(label="Menyebut lampiran (attach / attached / enclosed)", kind="re", re=r"attach|enclos"),
  dict(label="Penutup: Yours sincerely / Kind regards / Best regards", kind="re", re=CLOSING),
  dict(label="Tanpa kontraksi (formal): tidak ada I’m, don’t, can’t, it’s", kind="re", re=NOCONTR),
  dict(label="Tiap kalimat diawali huruf kapital", kind="cap"),
 ],
 model=("Subject: Request for extension – Research Methods essay<br><br>Dear Professor Clarke,<br><br>"
  "I am writing about my essay for Research Methods, which is due this Friday, 12 December. I am afraid I have been overwhelmed by an unusually heavy workload this month, and I will not be able to complete the final revisions to the standard I would like.<br><br>"
  "Would it be possible to submit the essay on Friday 19 December instead? In the meantime, I would be happy to send a partial draft so that you can see my progress. I have attached my outline and the list of sources I have used so far.<br><br>"
  "Thank you for considering my request. I would be glad to discuss it further if that would help.<br><br>Kind regards,<br>Maya Putri"
  "<br><span class=\"ir tr\" lang=\"id\">Ringkasan: meminta perpanjangan tenggat esai ke 19 Desember dengan alasan beban kerja berat, menawarkan draf sebagian, melampirkan kerangka, dan menutup dengan sopan.</span>"),
 rubric=[
  "Content (2): ada subject, alasan singkat, permintaan dengan tanggal, tawaran draf, lampiran, dan penutup.",
  "Communicative achievement (1): register formal, sopan, tidak menuntut; alasan profesional.",
  "Organisation (1): urutan salam, tujuan, alasan, permintaan, tawaran, lampiran, penutup; paragraf pendek.",
  "Language (2): I am afraid …, would it be possible …, I would be happy to …, tanpa kontraksi, ejaan dan tanda baca benar.",
 ])

W2 = dict(
 title="Writing 2: Email to the Head of Programme (C1 sampai C2)", level="C1–C2: email 190 sampai 230 kata",
 prompt="You are a postgraduate student who is working part-time, and you have been advised by your doctor to reduce your workload because of exhaustion. Write an email of 190 to 230 words to the Head of Programme, Dr Rahman. Explain your situation briefly and professionally, ask tentatively whether a one-semester interruption of studies (or a part-time arrangement) would be possible, explain how you would catch up (use at least one future perfect, e.g. By September I will have …), acknowledge a possible drawback, offer to provide supporting documents, and thank him for his understanding.",
 placeholder="Subject: …\n\nDear Dr Rahman,\n\n…",
 checks=[
  dict(label="190 sampai 230 kata", kind="words", min=190, max=230),
  dict(label="8 sampai 18 kalimat", kind="sent", min=8, max=18),
  dict(label="Ada baris Subject:", kind="re", re=r"subject\s*:"),
  dict(label="Salam: Dear Dr Rahman / Professor", kind="re", re=r"dear\s+(dr|professor|prof)\b"),
  dict(label="Permintaan tentatif (would it be possible / I should like to enquire / I would be grateful / I was wondering whether)", kind="re", re=r"would it be possible|i would (therefore )?be (very |most |extremely )?grateful|i was wondering (if|whether)|i should like to (enquire|ask)|i would like to (enquire|ask)|i should be (glad|grateful)"),
  dict(label="Menyebut alasan kesehatan atau beban kerja (health / doctor / exhaustion / workload / burnout)", kind="re", re=r"health|doctor|exhaust|workload|burnout|burn out|fatigue|medical"),
  dict(label="Future perfect (will have + V3 / will have been + V-ing)", kind="re", re=r"\b(will|shall)\s+have\s+(been\s+)?\w+"),
  dict(label="Mengakui kekurangan atau risiko (although / albeit / despite / drawback / delay / may mean)", kind="re", re=r"although|albeit|despite|drawback|delay|may mean|whereas|much as"),
  dict(label="Menyebut dokumen pendukung (supporting / medical certificate / documentation / attach)", kind="re", re=r"supporting|certificate|documentation|attach|enclos"),
  dict(label="Penghubung formal (moreover / furthermore / however / consequently / regarding / with regard to / given / owing to)", kind="re", re=r"moreover|furthermore|however|nevertheless|consequently|regarding|with regard to|in light of|given\b|owing to"),
  dict(label="Penutup: Yours sincerely / Kind regards", kind="re", re=CLOSING),
  dict(label="Tanpa kontraksi (formal)", kind="re", re=NOCONTR),
  dict(label="Tiap kalimat diawali huruf kapital", kind="cap"),
 ],
 model=("Subject: Enquiry about a one-semester interruption of studies<br><br>Dear Dr Rahman,<br><br>"
  "I am writing with regard to my studies on the MSc programme. Over the past year I have combined the course with a part-time job, and my doctor has recently advised me to reduce my workload because of exhaustion. I should therefore like to enquire whether a one-semester interruption of studies would be possible.<br><br>"
  "Given the demands of the second semester, I believe that continuing at the current pace would harm both my health and the quality of my work. If the request were approved, I would use the time to recover and to complete my part-time contract. By September I will have fully rested, and I will have drafted the literature review so that I can resume the dissertation without delay. Although the interruption may delay my graduation by six months, I am convinced that it is preferable to withdrawing altogether.<br><br>"
  "I would be happy to provide a medical certificate and any other supporting documents that may be required. Would it be possible to arrange a short meeting to discuss the options? Thank you very much for your understanding.<br><br>Yours sincerely,<br>Maya Putri"
  "<br><span class=\"ir tr\" lang=\"id\">Ringkasan: menanyakan kemungkinan cuti satu semester karena kelelahan atas saran dokter, menjelaskan rencana mengejar ketertinggalan (future perfect), mengakui kemungkinan keterlambatan lulus, menawarkan dokumen pendukung, dan berterima kasih atas pengertian.</span>"),
 rubric=[
  "Content (2): situasi singkat, permintaan cuti atau pengaturan paruh waktu, rencana mengejar, pengakuan risiko, dokumen pendukung, dan terima kasih.",
  "Communicative achievement (1): register akademik-formal, tentatif, sopan; alasan disampaikan profesional.",
  "Organisation (1): paragraf runtut (situasi, alasan dan rencana, dokumen, penutup) dengan penghubung formal (given, although, therefore).",
  "Language (2): variasi struktur (future perfect, Although …, Given …), hedging (I should like to enquire, would it be possible), tanpa kontraksi.",
 ])
