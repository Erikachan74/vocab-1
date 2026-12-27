# -*- coding: utf-8 -*-
"""Section Email Writing (academic English, B1-C2) untuk Grammar+Writing 43: menanyakan penyimpanan rekaman wawancara ke pembimbing, dan menanggapi kebocoran data peserta konferensi ke penyelenggara. Tema Digital Privacy, Data, and Cybersecurity."""
NOCON = r"^(?![\s\S]*(n['’]t\b|\bI['’](m|ve|d|ll)\b|\b(it|that|there|here)['’]s\b|\bwon['’]t\b|\bcan['’]t\b))[\s\S]+$"

STRUKTUR = ('<h3 lang="id">Section Email Writing (academic English, level B1 sampai C2): menanyakan penyimpanan data penelitian dan menanggapi kebocoran data</h3>'
 '<p class="instr" lang="id">Konteks hari ini: kamu menulis kepada <b>pembimbing</b> untuk menanyakan cara menyimpan rekaman wawancara penelitian dengan aman, dan kepada <b>penyelenggara konferensi</b> untuk menyampaikan keprihatinan karena data pribadi peserta terkirim ke semua orang secara tidak sengaja. Keduanya memakai gaya academic English: sopan, jelas, ringkas, tanpa kontraksi, dan dengan struktur tetap.</p>'
 '<div class="tw"><table><thead><tr><th>Bagian</th><th>Isi</th><th>Contoh</th></tr></thead><tbody>'
 '<tr><td><b>Subject</b></td><td>Spesifik: tujuan + topik (3 sampai 8 kata).</td><td>Question about storing interview recordings</td></tr>'
 '<tr><td><b>Salutation</b></td><td>Dear + gelar + nama belakang; nama tak diketahui: Dear Organiser,</td><td>Dear Dr Patel,</td></tr>'
 '<tr><td><b>Opening</b></td><td>Tujuan di kalimat pertama; sebut proyek, acara, atau berkas.</td><td>I am writing to ask how the audio recordings from my interviews should be stored.</td></tr>'
 '<tr><td><b>Body</b></td><td>Latar singkat → pertanyaan atau keprihatinan → usul atau permintaan → apa yang sudah kamu lakukan.</td><td>All ten participants have signed consent forms. I would be grateful if you could advise me on whether the files must be encrypted.</td></tr>'
 '<tr><td><b>Closing</b></td><td>Tawaran bertemu atau membantu, jalan keluar, dan terima kasih.</td><td>I would be happy to meet at a time that suits you. Thank you for your advice.</td></tr>'
 '<tr><td><b>Sign-off</b></td><td>Nama dikenal → Yours sincerely, / Kind regards,; tidak dikenal → Yours faithfully,</td><td>Kind regards,<br>Rina Putri</td></tr>'
 '</tbody></table></div><p class="note" lang="id">Hindari kontraksi (I’m, can’t, it’s) di email formal. Untuk insiden data, sebut fakta dahulu (apa yang terjadi), baru keprihatinan, baru permintaan. Jangan menuduh; pakai bahasa tentatif seperti <i>I understand that this was inadvertent</i> dan <i>would it be possible to</i>.</p>')

TANGGA = ('<h3 lang="id">Satu pesan, empat level: menanyakan penyimpanan rekaman wawancara</h3>'
 '<p class="instr" lang="id">Isinya sama: kamu bertanya apakah rekaman wawancara boleh disimpan di laptop pribadi. Perhatikan bagaimana kalimat makin tentatif, padat, dan formal dari B1 ke C2.</p>'
 '<div class="tw"><table><thead><tr><th>Level</th><th>Kalimat permintaan</th><th>Yang berubah</th></tr></thead><tbody>'
 '<tr><td><b>B1</b></td><td>I have recordings from my interviews. Can I keep them on my laptop? Please tell me.</td><td><span lang="id">Kalimat pendek, pertanyaan langsung.</span></td></tr>'
 '<tr><td><b>B2</b></td><td>I have recorded ten interviews, so I was wondering whether I am allowed to keep the files on my own laptop or whether I should use the university drive.</td><td><span lang="id">so (akibat), I was wondering whether, whether … or whether.</span></td></tr>'
 '<tr><td><b>C1</b></td><td>As the recordings contain participants’ voices, I should be most grateful if you would advise me whether they may be stored on a personal device, or whether encrypted university storage is required.</td><td><span lang="id">As + alasan, should be most grateful if, pasif dengan modal.</span></td></tr>'
 '<tr><td><b>C2</b></td><td>Given that the recordings are, by their nature, identifiable, I should like to enquire whether storage on a personal device would be compatible with the data management plan, or whether it would be advisable that the files be held exclusively on the university’s encrypted server.</td><td><span lang="id">Given that, by their nature, compatible with, subjunctive be held.</span></td></tr>'
 '</tbody></table></div><p class="note" lang="id">Formal: <i>I should be grateful if you would advise me on this matter.</i> Sehari-hari (ke teman satu kelompok): <i>Can I keep the recordings on my laptop, or does it have to be the uni drive?</i> Struktur C2 tidak perlu dipakai bila pesan B2 sudah jelas.</p>')

FRASA = ('<h3 lang="id">Frasa berguna per fungsi (pembimbing dan penyelenggara konferensi)</h3>'
 '<div class="tw"><table><thead><tr><th>Fungsi</th><th>B1 sampai B2</th><th>C1 sampai C2</th><th>Sehari-hari (bukan untuk dosen)</th></tr></thead><tbody>'
 '<tr><td>Menyatakan tujuan</td><td>I am writing to ask about the recordings.</td><td>I am writing to enquire whether the interview data may be stored on a personal device.</td><td>Quick question about the recordings.</td></tr>'
 '<tr><td>Menyampaikan keprihatinan</td><td>I am worried about my phone number being shared.</td><td>I should like to express my concern that delegates’ personal details were circulated without their consent.</td><td>It’s a bit worrying that everyone got our numbers.</td></tr>'
 '<tr><td>Meminta konfirmasi</td><td>Could you tell me what you are going to do?</td><td>I should be grateful if you could confirm what steps are being taken to contain the incident.</td><td>Can you tell us what’s happening?</td></tr>'
 '<tr><td>Menyarankan</td><td>I think you should use blind copy next time.</td><td>I would respectfully suggest that blind copy be used for all future mailings.</td><td>Maybe use bcc next time?</td></tr>'
 '<tr><td>Menawarkan bantuan</td><td>I can help to write a short guide.</td><td>Should it be of any assistance, I would be glad to draft a short guideline on data handling.</td><td>Happy to help if you want.</td></tr>'
 '<tr><td>Mengakui itikad baik</td><td>I know it was a mistake.</td><td>I appreciate that the error was inadvertent and that it was reported promptly.</td><td>I know it was an accident.</td></tr>'
 '<tr><td>Menutup</td><td>Thank you for your help.</td><td>Thank you once again for your time and consideration; I remain at your disposal should you require anything further.</td><td>Thanks!</td></tr>'
 '</tbody></table></div>')

MCQ = [
 dict(q="You are asking your supervisor about data storage. Which subject line is the best?",
  opts=["Hi!!", "Question about storing interview recordings", "Dr Patel", "I do not know what to do with my files"], ans=1,
  why=["Tidak menyebut topik. Contoh benar: “Question about storing interview recordings.”",
       "Benar. Spesifik: apa yang ditanyakan dan tentang apa. Contoh: “Data storage query – Chapter 2 interviews.”",
       "Hanya nama; tidak menyebut keperluan. Contoh benar: “Query about data management plan.”",
       "Terlalu pribadi dan tidak spesifik. Contoh benar: “Question about interview data.”"],
  tip="Subject: tujuan + topik dalam 3 sampai 8 kata."),
 dict(q="You are writing to a conference organiser whose name you do not know. How should you begin and end the email?",
  opts=["Hey, … Later,", "Dear Organiser, … Yours faithfully,", "Dear Organiser, … Yours sincerely,", "Dear Dr Organiser, … Cheers,"], ans=1,
  why=["Terlalu santai untuk korespondensi akademik. Contoh benar: “Dear Organiser, … Yours faithfully,”.",
       "Benar. Nama tak diketahui → Dear Organiser (atau Dear Sir or Madam) dan Yours faithfully. Contoh: “Dear Sir or Madam, … Yours faithfully,”.",
       "Yours sincerely dipasangkan dengan nama yang diketahui. Contoh: “Dear Professor Moreau, … Yours sincerely,”.",
       "Dear Dr Organiser bukan sapaan yang benar, dan Cheers terlalu informal. Contoh: “Dear Organiser, … Yours faithfully,”."],
  tip="Dear + nama → Yours sincerely; Dear Organiser / Sir or Madam → Yours faithfully."),
 dict(q="Which sentence asks about storage in the most appropriate academic register?",
  opts=["Tell me where to put the files.", "I was wondering whether the recordings could be stored on a personal laptop.", "Can I keep the files on my laptop? Thx.", "You must say yes to my laptop."], ans=1,
  why=["Memerintah. Contoh benar: “Could you advise me where the files should be stored?”",
       "Benar. I was wondering whether + pasif dengan modal = tentatif dan sopan. Contoh: “I was wondering whether the data could be anonymised.”",
       "Santai dan memakai singkatan; cocok untuk teman, bukan pembimbing. Contoh benar: “May I keep the files on my laptop?”",
       "Menuntut dan tidak sopan. Contoh benar: “I should be grateful if you would allow me to use my laptop.”"],
  tip="Permintaan: I was wondering whether … / I should be grateful if … / Would it be possible to …?"),
 dict(q="The organiser sent everyone’s phone numbers by mistake. Which sentence raises a concern without blaming?",
  opts=["Your carelessness has put everybody at risk.", "You should be ashamed of this.", "I appreciate that the error was inadvertent, but I should like to express my concern that our personal details were circulated.", "I will report you to the authorities tomorrow."], ans=2,
  why=["Menyalahkan dan memojokkan. Contoh benar: “I understand that this was a mistake.”",
       "Menghina dan tidak profesional. Contoh benar: “I would be grateful if this could be addressed.”",
       "Benar. Mengakui itikad baik, lalu menyampaikan keprihatinan. Contoh: “I understand that this was accidental, but I am concerned about the consequences.”",
       "Ancaman langsung tanpa memberi kesempatan menjelaskan. Contoh benar: “I would like to know what steps are being taken.”"],
  tip="Keprihatinan: akui itikad baik → sebut fakta → sampaikan dampak → minta langkah."),
 dict(q="Which sentence uses the subjunctive correctly to make a polite suggestion?",
  opts=["I suggest that blind copy is used in future.", "I suggest that blind copy be used in future.", "I suggest that blind copy to be used in future.", "I suggest blind copy used in future."], ans=1,
  why=["is used membuat kalimat bukan subjunctive. Contoh benar: “I suggest that it be used.”",
       "Benar. suggest that + subjek + be + V3 (subjunctive pasif). Contoh: “I suggest that the files be deleted.”",
       "to be used tidak dipakai sesudah suggest that. Contoh benar: “suggest that it be used”.",
       "Tanpa that atau kata kerja bantu, kalimat tidak lengkap. Contoh benar: “I suggest using blind copy.”"],
  tip="suggest / recommend that + subjek + (should) V1 atau be + V3."),
 dict(q="Which version removes contractions and sounds appropriate for a formal email?",
  opts=["I’m writing because I can’t find the policy.", "I am writing because I am unable to find the policy.", "It’s just that I couldn’t find it, sorry.", "I’ve looked but it’s not there."], ans=1,
  why=["Memakai kontraksi I’m dan can’t. Contoh benar: “I am writing because I cannot find the policy.”",
       "Benar. Tanpa kontraksi, sopan, dan jelas. Contoh: “I am writing to ask where I can find the policy.”",
       "Santai dan penuh kontraksi. Contoh benar: “I was unable to find it, and I apologise.”",
       "Kontraksi dan terlalu singkat. Contoh benar: “I have looked, but it is not there.”"],
  tip="Email formal: tulis penuh (I am, cannot, it is) dan gunakan struktur sopan."),
]

W1 = dict(
 title='Writing 1: Email asking a supervisor about storing interview recordings (B1 sampai B2)',
 level='B1–B2: email 100 sampai 130 kata',
 prompt='You are a final-year student researching how young adults use social media. You have recorded ten interviews, and every participant has signed a consent form. Write an email to your supervisor, Dr Patel. Explain that you have the audio recordings, ask whether you may keep them on your personal laptop or must use the university’s encrypted drive, ask how long the recordings should be kept before they are deleted, and suggest a short meeting on Thursday. Thank her for her advice. Write 100 to 130 words, with a Subject line, a salutation, and a sign-off, and do not use contractions.',
 placeholder='Subject: …\n\nDear Dr Patel,\n\n…',
 checks=[
  dict(label='100 sampai 130 kata', kind='words', min=100, max=130),
  dict(label='6 sampai 14 kalimat', kind='sent', min=6, max=14),
  dict(label='Ada baris Subject:', kind='re', re=r'subject\s*:'),
  dict(label='Salam: Dear Dr Patel / Dear + gelar', kind='re', re=r'dear\s+(sir|madam|ms|mr|dr|professor|prof)\b'),
  dict(label='Permintaan sopan (would it be possible / I was wondering whether / I would be grateful if / could you / may I)', kind='re', re=r'would it be possible|i was wondering (if|whether)|i would be (very |most )?grateful|could (you|i)\b|may i\b|would you mind|i would appreciate|i should be grateful'),
  dict(label='Menyebut rekaman dan formulir persetujuan (recordings / consent form)', kind='re', re=r'(?=[\s\S]*recording)(?=[\s\S]*consent)'),
  dict(label='Menanyakan tempat penyimpanan (laptop / encrypted / drive / stored)', kind='re', re=r'laptop|encrypt|drive|stor(e|ed|age)'),
  dict(label='Menanyakan berapa lama disimpan (how long / kept / deleted)', kind='re', re=r'how long|kept|keep|delet'),
  dict(label='Mengusulkan pertemuan (meeting / meet / Thursday)', kind='re', re=r'meeting|\bmeet\b|thursday'),
  dict(label='Terima kasih (thank you / grateful / appreciate)', kind='re', re=r'thank|grateful|appreciate'),
  dict(label='Penutup: Yours sincerely / Kind regards', kind='re', re=r'(yours\s+(sincerely|faithfully)|kind\s+regards|best\s+regards|best\s+wishes|with\s+best\s+wishes|respectfully|sincerely)'),
  dict(label='Tanpa kontraksi (formal): tidak ada I’m, don’t, can’t, it’s', kind='re', re=NOCON),
  dict(label='Tiap kalimat diawali huruf kapital', kind='cap'),
 ],
 model='Subject: Question about storing interview recordings<br><br>Dear Dr Patel,<br><br>I am writing to ask about the audio recordings from my research project. I have recorded ten interviews, and every participant has signed a consent form. I was wondering whether I may keep the files on my personal laptop, or whether I must use the university’s encrypted drive. I would also like to know how long the recordings should be kept before they are deleted.<br><br>Would it be possible to meet for ten minutes on Thursday so that we can discuss this? I would be grateful for any advice you can give me.<br><br>Thank you for your time.<br><br>Kind regards,<br>Rina Putri',
 rubric=['Content (2): tujuan, rekaman dan persetujuan peserta, pertanyaan penyimpanan, pertanyaan lama penyimpanan, usul pertemuan, dan terima kasih.', 'Communicative achievement (1): register formal-sopan, ringkas, dan tidak menuntut.', 'Organisation (1): Subject, salam, paragraf (latar dan pertanyaan, lalu usul), penutup yang tepat.', 'Language (2): pertanyaan tidak langsung (whether), kata kerja modal, tanpa kontraksi, dan ejaan tepat.']
)

W2 = dict(
 title='Writing 2: Email to a conference organiser about a data breach (C1 sampai C2)',
 level='C1–C2: email 180 sampai 230 kata',
 prompt='You attended the conference “Digital Society 2026”. The day afterwards, the organiser, Professor Elena Moreau, accidentally emailed a spreadsheet to all 300 delegates; it contained everyone’s names, email addresses, and mobile numbers. Write an email to her. Acknowledge that the error was inadvertent, express your concern that personal details were circulated without consent, ask her to confirm what steps are being taken, suggest politely (using “suggest that” or “recommend that”) how mailings should be handled in future, state that you have already deleted the file and would rather your number not be shared again, offer to help, and close courteously. Write 180 to 230 words, with a Subject line (mention the conference), a salutation, and a sign-off, and do not use contractions.',
 placeholder='Subject: …\n\nDear Professor Moreau,\n\n…',
 checks=[
  dict(label='180 sampai 230 kata', kind='words', min=180, max=230),
  dict(label='8 sampai 18 kalimat', kind='sent', min=8, max=18),
  dict(label='Ada baris Subject: yang menyebut konferensi (Digital Society / delegate data)', kind='re', re=r'subject\s*:[^\n]*(digital society|conference|delegate|data|breach)'),
  dict(label='Salam: Dear Professor Moreau / Dear Organiser', kind='re', re=r'dear\s+(organi[sz]er|sir|madam|professor|prof|dr)\b'),
  dict(label='Mengakui itikad baik (inadvertent / accidental / mistake / appreciate that / understand that)', kind='re', re=r'inadvertent|accident|mistake|appreciate that|understand that'),
  dict(label='Menyampaikan keprihatinan (concern / worried / breach / privacy / consent)', kind='re', re=r'concern|worr|breach|privacy|consent'),
  dict(label='Meminta konfirmasi langkah (confirm / steps / measures / would it be possible / I should be grateful if)', kind='re', re=r'confirm|steps|measures|would it be possible|i should be grateful|i would be grateful'),
  dict(label='Saran dengan subjunctive: suggest that / recommend that + V1 atau be + V3', kind='re', re=r'(suggest|recommend|propose)\s+that\b'),
  dict(label='Menyebut sudah menghapus berkas dan preferensi nomor (deleted / would rather / not be shared)', kind='re', re=r'(?=[\s\S]*delet)(?=[\s\S]*(would rather|not be shared|not be circulated|not be passed))'),
  dict(label='Menawarkan bantuan (happy to help / glad to / offer / assist)', kind='re', re=r'happy to|glad to|pleased to|offer|assist'),
  dict(label='Klausa relatif (, which / whose / who) atau hedging (may well / appears to / would seem)', kind='re', re=r',\s*(which|whose|who|whom)\b|\b(of|to|for|with|by|from|in)\s+(whom|which)\b|\bwhose\b|\bmay well\b|\bappears? to\b|\bwould seem\b|\bseems? to\b'),
  dict(label='Penutup: Yours sincerely / Kind regards', kind='re', re=r'(yours\s+(sincerely|faithfully)|kind\s+regards|best\s+regards|best\s+wishes|with\s+best\s+wishes|respectfully|sincerely)'),
  dict(label='Tanpa kontraksi (formal)', kind='re', re=NOCON),
  dict(label='Tiap kalimat diawali huruf kapital', kind='cap'),
 ],
 model='Subject: Delegate data sent in error – Digital Society 2026<br><br>Dear Professor Moreau,<br><br>Thank you for organising such a stimulating conference. I am writing about the spreadsheet that was sent to all delegates yesterday, which listed our names, email addresses, and mobile numbers.<br><br>I appreciate that the error was inadvertent, and I understand how easily such a mistake can occur during a busy week. Nevertheless, I should like to express my concern that personal details were circulated without the consent of those concerned. I should be grateful if you could confirm what steps are being taken to limit the consequences, and whether the relevant data protection authority has been informed.<br><br>I have already deleted the file, and I would rather my number not be shared again. I would respectfully suggest that blind copy be used for all future mailings and that registration data be stored in an encrypted system. Should it be of any assistance, I would be glad to help to draft a short guideline on handling delegates’ information.<br><br>I have every confidence that the matter will be handled professionally. Thank you once again for your time and consideration.<br><br>Yours sincerely,<br>Rina Putri',
 rubric=['Content (2): itikad baik, keprihatinan, permintaan konfirmasi langkah, saran, berkas yang sudah dihapus dan preferensi nomor, tawaran bantuan, dan penutup.', 'Communicative achievement (1): register akademik-formal, tentatif, tidak menyalahkan.', 'Organisation (1): Subject, salam, paragraf runtut (konteks, keprihatinan dan permintaan, saran dan tawaran), penutup.', 'Language (2): subjunctive (suggest that … be), klausa relatif atau hedging, kosakata Vocab 43, dan tanpa kontraksi.']
)
