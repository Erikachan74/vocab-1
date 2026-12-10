# -*- coding: utf-8 -*-
"""Section Email Writing 11 Des (academic English, B1-C2): pembimbing skripsi dan komite etik penelitian; topik AI untuk penelitian. Memakai fungsi bantu dari en_email."""
from en_email import tbl, NOCONTR, CLOSING

STRUKTUR = ('<h3 lang="id">Section Email Writing (academic English, level B1 sampai C2): pembimbing dan komite etik penelitian</h3>'
 '<p class="instr" lang="id">Hari ini konteksnya baru: kamu menulis kepada pembimbing skripsi atau tesis dan kepada komite etik penelitian. Aturan dasarnya tetap: jelas, sopan, ringkas, dan register tepat. Untuk komite etik, tambahkan nomor protokol, rincian perubahan, dan jaminan perlindungan data. Tema hari ini mengikuti kelas: alat AI dalam penelitian.</p>'
 + tbl(['Bagian', 'Isi', 'Contoh'], [
  ['<b>Subject</b>', 'Spesifik: urusan + nomor protokol atau nama (3 sampai 8 kata).', 'Request to amend protocol 2026/118'],
  ['<b>Salutation</b>', 'Dear + gelar + nama belakang; komite: Dear Members of the Ethics Committee,', 'Dear Dr Hughes,'],
  ['<b>Opening</b>', 'Tujuan di kalimat pertama + identitas (nama, program, nomor protokol).', 'I am writing to request an amendment to my approved protocol (2026/118).'],
  ['<b>Body</b>', 'Perubahan yang diusulkan → alasan → perlindungan terhadap risiko → permintaan.', 'I would like to use an AI transcription tool; all audio will be deleted within 30 days.'],
  ['<b>Closing</b>', 'Terima kasih + kesediaan memberi informasi tambahan.', 'I would be happy to provide any further information the Committee may require.'],
  ['<b>Sign-off</b>', 'Nama dikenal → Yours sincerely, / Kind regards,; komite umum → Yours faithfully,', 'Yours faithfully,<br>Maya Putri'],
 ])
 + '<p class="note" lang="id">Hindari kontraksi (I’m, can’t, it’s) di email formal. Sebut nomor protokol atau kode proyek supaya mudah dilacak. Pada permintaan perubahan protokol, jelaskan risiko dan cara mengatasinya sebelum meminta persetujuan.</p>')

TANGGA = ('<h3 lang="id">Satu pesan, empat level: meminta izin memakai alat AI untuk transkripsi wawancara</h3>'
 '<p class="instr" lang="id">Isinya sama: kamu ingin memakai alat AI untuk mengubah rekaman wawancara menjadi teks, dan perlu persetujuan. Perhatikan bagaimana kalimat makin tentatif, padat, dan formal dari B1 ke C2.</p>'
 + tbl(['Level', 'Kalimat permintaan', 'Yang berubah'], [
  ['<b>B1</b>', 'I want to use an AI tool for my interviews. It writes the text. Can I use it, please?', '<span lang="id">Kalimat pendek, tujuan dan permintaan langsung.</span>'],
  ['<b>B2</b>', 'I would like to use an AI tool to transcribe my interviews, because it would save me many hours. Would it be possible to get your approval?', '<span lang="id">would like to, because + alasan, Would it be possible.</span>'],
  ['<b>C1</b>', 'Given the volume of audio data, I would be grateful if you would consider approving the use of an AI transcription tool, provided that all recordings are anonymised and deleted after thirty days.', '<span lang="id">Given + nomina, would be grateful, provided that + syarat.</span>'],
  ['<b>C2</b>', 'Were the Committee minded to approve the use of automated transcription, I should be glad to demonstrate that participants’ anonymity would be safeguarded at every stage of data handling, and to submit any supplementary documentation that may be required.', '<span lang="id">Inversi (Were …), hedging (minded to, I should be glad), nominalisasi, register tinggi tetapi tetap sopan.</span>'],
 ])
 + '<p class="note" lang="id">Formal: <i>I would be grateful if you could …</i> Sehari-hari (ke teman satu lab): <i>Can I run my interviews through that AI tool?</i> Inversi (Were the Committee minded …) cocok di C2, tetapi jangan memaksakannya bila membuat kalimat berbelit.</p>')

FRASA = ('<h3 lang="id">Frasa berguna per fungsi (pembimbing dan komite etik)</h3>'
 + tbl(['Fungsi', 'B1 sampai B2', 'C1 sampai C2', 'Sehari-hari (bukan untuk dosen atau komite)'], [
  ['Membuka', 'I am writing about my research (Protocol 2026/118).', 'I am writing with regard to my approved protocol (2026/118), for which I wish to propose an amendment.', 'Hi, quick question about my project.'],
  ['Meminta persetujuan', 'Would it be possible to use a new tool?', 'I would be most grateful if the Committee could consider approving …', 'Can I use this tool?'],
  ['Menjelaskan alasan', 'It will save time, so I can finish the analysis.', 'Given the volume of data, manual transcription would be impracticable within the project timeline.', 'It’s way faster than typing everything.'],
  ['Meyakinkan soal risiko', 'The files will be deleted after 30 days.', 'All recordings will be anonymised at source and permanently deleted within thirty days, in accordance with the approved data-management plan.', 'Don’t worry, the files will go.'],
  ['Menawarkan informasi tambahan', 'I can send more information if you need it.', 'I would be happy to supply any supplementary documentation the Committee may require.', 'Just tell me if you need anything.'],
  ['Menutup', 'Thank you for your help. I look forward to your reply.', 'Thank you for your time and for your consideration of this request.', 'Thanks! Speak soon.'],
 ]))

MCQ = [
 dict(q="You are writing to the Research Ethics Committee about a change to your approved study. Which subject line is the best?", opts=["Hello", "Request to amend approved protocol 2026/118", "Urgent!!! Please read now", "A few questions about my thesis and other things"], ans=1,
  why=["Terlalu umum; komite tidak tahu urusannya. Contoh benar: “Query about consent form – Protocol 2026/118.”",
       "Benar. Spesifik (apa) dan memuat nomor protokol. Contoh: “Request for extension – Protocol 2026/118.”",
       "Tanda seru dan nada mendesak tidak profesional. Contoh benar: “Request for expedited review – Protocol 2026/118.”",
       "Kabur dan memuat banyak urusan. Contoh benar: “Question about data storage – Protocol 2026/118.”"],
  tip="Subject yang baik menyebut urusan dan nomor protokol dalam 3 sampai 8 kata."),
 dict(q="You do not know who will read your email to the committee. Which salutation and sign-off are correct?", opts=["Hi all, … / Cheers,", "Dear Members of the Committee, … / Yours faithfully,", "Dear Dr, … / Yours sincerely,", "To committee, … / Best,"], ans=1,
  why=["Terlalu santai untuk komite. Contoh benar untuk teman: “Hi Ana, … Cheers,”.",
       "Benar. Penerima tidak dikenal secara pribadi → Dear Members of the Committee / Yours faithfully. Contoh: “Dear Sir or Madam, … Yours faithfully,”.",
       "Dear Dr tanpa nama tidak benar; Yours sincerely dipakai bila nama dikenal. Contoh: “Dear Dr Hughes, … Yours sincerely,”.",
       "“To committee” tidak lazim dan “Best,” terlalu singkat. Contoh benar: “To whom it may concern,”."],
  tip="Nama tidak dikenal: Dear Sir or Madam / Dear Members of … + Yours faithfully."),
 dict(q="Which sentence is the most polite way to ask for approval?", opts=["Approve my change now.", "I need you to approve this by Friday.", "I would be grateful if the Committee could consider approving the proposed amendment.", "I want the amendment approved because it is better."], ans=2,
  why=["Perintah langsung yang kasar. Contoh benar: “Could you approve the change, please?”",
       "Mendesak dan menuntut. Contoh benar: “Would it be possible to receive a decision by Friday?”",
       "Benar. I would be grateful if … could consider … adalah bentuk tentatif dan sopan. Contoh: “I would be grateful if you could confirm receipt.”",
       "I want terdengar menuntut dan alasan lemah. Contoh benar: “The amendment would allow us to complete the study on time.”"],
  tip="would be grateful if + could/would + consider/confirm/approve."),
 dict(q="Which sentence best reassures the committee about privacy in formal register?", opts=["Don’t worry, nobody will see the files.", "All recordings will be anonymised at source and permanently deleted within thirty days.", "The files are safe, I promise!", "I’ll delete everything soon."], ans=1,
  why=["Terlalu santai dan tanpa detail. Contoh benar: “No unauthorised person will have access to the files.”",
       "Benar. Menyebut langkah konkret (anonymised, deleted, thirty days) dengan pasif formal. Contoh: “Data will be stored on an encrypted server.” = Data akan disimpan di server terenkripsi.",
       "Janji emosional tanpa rincian. Contoh benar: “Participants’ identities will not be recorded.”",
       "Memakai kontraksi (I’ll) dan tidak spesifik (soon). Contoh benar: “I shall delete the files within thirty days.”"],
  tip="Jaminan formal = langkah konkret + waktu + pasif (will be anonymised)."),
 dict(q="Your supervisor, Dr Hughes, wants a draft by Friday, but you will need two more days. Which sentence is the best way to ask?", opts=["I can’t do Friday, sorry.", "I am afraid I shall need until Monday to complete the draft; would that be acceptable?", "Friday is too soon for me.", "Give me two more days, please."], ans=1,
  why=["Terlalu singkat dan memakai kontraksi (can’t). Contoh benar: “I am afraid I cannot finish by Friday.”",
       "Benar. I am afraid + alasan + tawaran tanggal + pertanyaan sopan. Contoh: “Would Tuesday be possible instead?”",
       "Hanya menolak tanpa solusi. Contoh benar: “I would prefer to submit on Monday.”",
       "Perintah halus yang terdengar menuntut. Contoh benar: “Might I have two more days?”"],
  tip="Tolak sopan: I am afraid + alasan + alternatif + pertanyaan tentatif."),
 dict(q="Which phrase is too informal for an email to a research ethics committee?", opts=["Please find attached the revised consent form.", "I look forward to hearing from you.", "No worries if it’s a hassle!", "I would be happy to supply any further information."], ans=2,
  why=["Formal dan lazim. Contoh: “Please find attached the information sheet.”",
       "Formal dan lazim sebagai penutup. Contoh: “I look forward to your decision.”",
       "Benar. “No worries” dan kontraksi it’s terlalu santai. Ganti: “I fully understand if this is not possible.” Contoh santai: “No worries, see you later!”",
       "Formal dan sopan. Contoh: “I am happy to clarify.”"],
  tip="Ungkapan santai (no worries, hassle, cheers) simpan untuk teman."),
 dict(q="You want to propose a change but admit a possible risk. Which sentence is the best?", opts=["There is no risk at all.", "Although automated transcription may carry a small risk of error, every transcript will be checked manually.", "The risk is not my problem.", "Errors happen, so whatever."], ans=1,
  why=["Terlalu mutlak dan tidak jujur; komite menyukai penilaian risiko yang realistis. Contoh benar: “The risk is minimal.”",
       "Benar. Mengakui risiko (may carry a small risk) lalu menawarkan mitigasi (checked manually) dengan Although. Contoh: “Although the tool is fast, it will not replace human review.”",
       "Mengabaikan tanggung jawab. Contoh benar: “I will take full responsibility for checking.”",
       "Tidak profesional. Contoh benar: “Any errors will be corrected at the review stage.”"],
  tip="Akui risiko + beri mitigasi: Although … may …, … will …"),
]

W1 = dict(
 title="Writing 1: Email to your supervisor (B1 sampai B2)", level="B1–B2: email 110 sampai 140 kata",
 prompt="You are writing your thesis and want to use an AI tool to transcribe your interview recordings. Write an email to your supervisor, Dr Hughes. Write 110 to 140 words. Include a subject line, the reason you want to use the tool, a polite request for a short meeting, two possible times, a mention of an attachment (a one-page summary), and a closing.",
 placeholder="Subject: …\n\nDear Dr Hughes,\n\n…",
 checks=[
  dict(label="110 sampai 140 kata", kind="words", min=110, max=140),
  dict(label="6 sampai 14 kalimat", kind="sent", min=6, max=14),
  dict(label="Ada baris Subject:", kind="re", re=r"subject\s*:"),
  dict(label="Salam: Dear Dr / Professor + nama", kind="re", re=r"dear\s+(dr|professor|prof|ms|mr)\b"),
  dict(label="Permintaan sopan (would it be possible / I would be grateful / could we / I was wondering)", kind="re", re=r"would it be possible|i would be (very |most )?grateful|could (we|i)\b|i was wondering (if|whether)|would you mind|i would appreciate"),
  dict(label="Ada alasan (transcribe / interviews / recordings / save time / hours)", kind="re", re=r"transcri|interview|recording|save (me )?(time|hours)|hours"),
  dict(label="Dua waktu usulan (Monday / Tuesday / Wednesday / Thursday / Friday / morning / afternoon / o’clock)", kind="re", re=r"(?=[\s\S]*\b(monday|tuesday|wednesday|thursday|friday)\b)(?=[\s\S]*\b(or|either|alternatively)\b)"),
  dict(label="Menyebut lampiran (attach / attached / enclosed)", kind="re", re=r"attach|enclos"),
  dict(label="Penutup: Yours sincerely / Kind regards / Best regards", kind="re", re=CLOSING),
  dict(label="Tanpa kontraksi (formal): tidak ada I’m, don’t, can’t, it’s", kind="re", re=NOCONTR),
  dict(label="Tiap kalimat diawali huruf kapital", kind="cap"),
 ],
 model=("Subject: Request for a short meeting – AI transcription of interviews<br><br>Dear Dr Hughes,<br><br>"
  "I am writing about the interviews for my thesis. I have recorded twenty-four hours of audio, and transcribing it by hand would take me almost two months. For this reason, I would like to use an AI tool to produce the first version of each transcript, and I would then check every line myself.<br><br>"
  "Would it be possible to meet for fifteen minutes to discuss this idea? I am free on Tuesday afternoon or on Thursday morning, whichever suits you better. I have attached a one-page summary of how the tool would be used and how the files would be deleted afterwards.<br><br>"
  "Thank you for your time. I look forward to hearing from you.<br><br>Kind regards,<br>Maya Putri"
  "<br><span class=\"ir tr\" lang=\"id\">Ringkasan: memberi tahu pembimbing alasan memakai alat AI untuk transkrip (hemat waktu), meminta pertemuan singkat dengan dua pilihan waktu, menyebut lampiran, dan menutup dengan sopan.</span>"),
 rubric=[
  "Content (2): ada subject, alasan, permintaan pertemuan, dua waktu usulan, lampiran, dan penutup.",
  "Communicative achievement (1): register formal, sopan, tidak menuntut; menawarkan pilihan waktu.",
  "Organisation (1): urutan salam, tujuan, alasan, permintaan, lampiran, penutup; paragraf pendek.",
  "Language (2): would it be possible / I would like to …, tanpa kontraksi, ejaan dan tanda baca benar.",
 ])

W2 = dict(
 title="Writing 2: Email to a research ethics committee (C1 sampai C2)", level="C1–C2: email 190 sampai 230 kata",
 prompt="Your research project (Protocol 2026/118) has been approved, but you now wish to use an AI transcription tool for participants’ interviews. Write an email of 190 to 230 words to the Research Ethics Committee. Explain the proposed amendment, justify it, reassure the committee about data privacy and participants’ consent (including the option to opt out), acknowledge a possible risk and how you will handle it, and ask tentatively whether an expedited review would be possible.",
 placeholder="Subject: …\n\nDear Members of the Ethics Committee,\n\n…",
 checks=[
  dict(label="190 sampai 230 kata", kind="words", min=190, max=230),
  dict(label="8 sampai 18 kalimat", kind="sent", min=8, max=18),
  dict(label="Ada baris Subject:", kind="re", re=r"subject\s*:"),
  dict(label="Salam: Dear Members / Sir or Madam / Dr / Professor", kind="re", re=r"dear\s+(members|committee|sir|madam|dr|professor|prof)\b"),
  dict(label="Permintaan tentatif (would it be possible / I would be most grateful / I was wondering whether / might I)", kind="re", re=r"would it be possible|i would (therefore )?be (very |most |extremely )?grateful|i was wondering (if|whether)|might i\b|i would welcome the opportunity|i should be (glad|grateful)"),
  dict(label="Menyebut perlindungan data (anonymis / delete / privacy / confidential / consent / opt out / encrypt)", kind="re", re=r"anonymis|anonymiz|delet|privacy|confidential|consent|opt out|encrypt"),
  dict(label="Mengakui risiko dan mitigasi (although / may carry / risk / checked manually / safeguard)", kind="re", re=r"although|risk|safeguard|checked manually|mitigat"),
  dict(label="Penghubung formal (moreover / furthermore / however / nevertheless / consequently / regarding / with regard to / in light of / given)", kind="re", re=r"moreover|furthermore|however|nevertheless|consequently|regarding|with regard to|in light of|given\b|owing to"),
  dict(label="Menyebut nomor protokol atau lampiran (2026/118 / attach / enclosed)", kind="re", re=r"2026/118|attach|enclos"),
  dict(label="Penutup: Yours faithfully / Yours sincerely / Kind regards", kind="re", re=CLOSING),
  dict(label="Tanpa kontraksi (formal)", kind="re", re=NOCONTR),
  dict(label="Tiap kalimat diawali huruf kapital", kind="cap"),
 ],
 model=("Subject: Request to amend approved protocol 2026/118 – automated transcription<br><br>Dear Members of the Ethics Committee,<br><br>"
  "I am writing with regard to my approved study (Protocol 2026/118), for which I wish to propose a minor amendment. I would like to use an AI transcription tool to produce first drafts of the interview transcripts, which I would then correct manually.<br><br>"
  "Given the volume of audio data, transcribing every recording by hand would be impracticable within the project timeline. Moreover, the tool would allow me to return transcripts to participants more quickly, so that they can check their own words.<br><br>"
  "I am conscious that automated processing raises legitimate privacy concerns. Accordingly, all recordings will be anonymised at source, stored on an encrypted university server, and permanently deleted within thirty days. Participants will be informed in writing and may opt out of automated transcription at any time, in which case their interview will be transcribed by hand. Although the software may carry a small risk of error, every transcript will be checked against the original audio.<br><br>"
  "I have attached the revised information sheet and consent form. Would it be possible for the Committee to consider an expedited review, as the next round of interviews begins in January? I would be happy to supply any further documentation that may be required.<br><br>Yours faithfully,<br>Maya Putri"
  "<br><span class=\"ir tr\" lang=\"id\">Ringkasan: mengajukan perubahan protokol untuk memakai alat transkripsi AI, memberi alasan (volume data, transkrip lebih cepat dikembalikan), menjamin privasi dan hak opt out, mengakui risiko kesalahan beserta pemeriksaan manual, melampirkan dokumen, dan meminta tinjauan dipercepat dengan nada tentatif.</span>"),
 rubric=[
  "Content (2): perubahan yang diusulkan, alasan, jaminan privasi dan opt out, pengakuan risiko dan mitigasinya, lampiran, serta permintaan tinjauan dipercepat.",
  "Communicative achievement (1): register akademik-formal, tentatif, sopan; risiko diakui dengan jujur.",
  "Organisation (1): paragraf runtut (perubahan, alasan, perlindungan, permintaan) dengan penghubung formal (given, moreover, accordingly, although).",
  "Language (2): variasi struktur (Given …; pasif formal; Although …), hedging (I would be happy to, would it be possible), kosakata riset tepat, tanpa kontraksi.",
 ])
