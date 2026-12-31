"""Bagian Email (disalin dari generator Review 12: topik supervisor dan editor jurnal) untuk review-20 (Evaluasi Fase 1, Inggris)."""
import html, re
from en0101_lib import *


# ---------------------------------------------------------------- Email
NOCONTR = r"^(?![\s\S]*(n['’]t\b|\bI['’](m|ve|d|ll)\b|\b(it|that|there|here)['’]s\b|\bwon['’]t\b|\bcan['’]t\b))[\s\S]+$"
CLOSING = r"(yours\s+(sincerely|faithfully)|kind\s+regards|best\s+regards|best\s+wishes|with\s+best\s+wishes|respectfully|sincerely)"

REKAP = ('<h3 lang="id">Email Writing (academic English, B1 sampai C2): supervisor dan editor jurnal</h3>'
         '<p class="instr" lang="id">Section ini boleh berlevel B1 sampai C2 (pengecualian dari aturan B2 minimal). Topik evaluasi ini: meminta memindahkan pertemuan bimbingan ke daring karena mogok kereta (B1 sampai B2), dan meminta perpanjangan revisi naskah plus klarifikasi komentar reviewer kepada editor jurnal (C1 sampai C2). Pelajari rekap di bawah, kerjakan pilihan ganda, lalu tulis dua email.</p>'
         '<div class="tw"><table><thead><tr><th>Bagian</th><th>Isi</th><th>Contoh</th></tr></thead><tbody>'
         '<tr><td><b>Subject</b></td><td>Spesifik, 4 sampai 9 kata: urusan + hal yang diminta.</td><td>Request to hold Thursday’s meeting online</td></tr>'
         '<tr><td><b>Salutation</b></td><td>Dear + gelar + nama belakang.</td><td>Dear Dr Patel,</td></tr>'
         '<tr><td><b>Opening</b></td><td>Tujuan di kalimat pertama.</td><td>I am writing to ask whether we could hold our meeting by video call.</td></tr>'
         '<tr><td><b>Body</b></td><td>Alasan, permintaan, alternatif, lampiran.</td><td>The rail union has announced a strike, so I cannot travel on Thursday.</td></tr>'
         '<tr><td><b>Closing</b></td><td>Terima kasih dan harapan balasan.</td><td>Thank you for your understanding. I look forward to hearing from you.</td></tr>'
         '<tr><td><b>Sign-off</b></td><td>Nama diketahui: Kind regards / Yours sincerely.</td><td>Kind regards,<br>Dina Putri</td></tr>'
         '</tbody></table></div>')
TANGGA = ('<h3 lang="id">Satu pesan, empat level: memindahkan pertemuan ke daring</h3>'
          '<div class="tw"><table><thead><tr><th>Level</th><th>Kalimat permintaan</th><th>Yang berubah</th></tr></thead><tbody>'
          '<tr><td><b>B1</b></td><td>There is a train strike on Thursday. Can we have the meeting online?</td><td><span lang="id">Kalimat pendek dan langsung.</span></td></tr>'
          '<tr><td><b>B2</b></td><td>I am afraid that there is a train strike on Thursday, so I would like to ask whether we could meet by video call instead.</td><td><span lang="id">I am afraid that, so, would like to ask whether.</span></td></tr>'
          '<tr><td><b>C1</b></td><td>As a rail strike has been announced for Thursday, I would be grateful if we could hold our meeting online, should that be convenient for you.</td><td><span lang="id">As + alasan, would be grateful if, should that be convenient.</span></td></tr>'
          '<tr><td><b>C2</b></td><td>In view of the industrial action planned for Thursday, I should be most obliged if you would consider conducting our meeting remotely, an arrangement I would, of course, be glad to adapt to your diary.</td><td><span lang="id">In view of, should be most obliged, an arrangement I would … be glad to.</span></td></tr>'
          '</tbody></table></div><p class="note" lang="id">Sehari-hari (ke teman satu kelompok): <i>Trains are off on Thursday, can we do it on Zoom?</i> Untuk dosen, pakai bentuk B2 atau lebih formal, tanpa kontraksi.</p>')
FRASA = ('<h3 lang="id">Frasa berguna per fungsi (supervisor dan editor jurnal)</h3>'
         '<div class="tw"><table><thead><tr><th>Fungsi</th><th>B1 sampai B2</th><th>C1 sampai C2</th><th>Sehari-hari</th></tr></thead><tbody>'
         '<tr><td>Meminta</td><td>Could we meet online instead?</td><td>I should like to enquire whether it might be possible to meet remotely.</td><td>Can we just do it online?</td></tr>'
         '<tr><td>Menjelaskan alasan</td><td>The trains are on strike, so I cannot come.</td><td>Owing to the planned industrial action, I will be unable to travel to campus.</td><td>The trains are off, so I’m stuck.</td></tr>'
         '<tr><td>Meminta perpanjangan</td><td>Could I have two more weeks for the revision?</td><td>I would be most grateful if the deadline for the revised manuscript could be extended by three weeks.</td><td>Can I get a bit longer?</td></tr>'
         '<tr><td>Meminta klarifikasi</td><td>I did not understand the second comment. Could you explain it?</td><td>I should be grateful if you could clarify the intention behind the second reviewer’s comment.</td><td>What did the reviewer mean?</td></tr>'
         '<tr><td>Menutup</td><td>Thank you for your help. I look forward to your reply.</td><td>Thank you for considering my request; I would be happy to supply any further information.</td><td>Thanks a lot!</td></tr>'
         '</tbody></table></div>')

EMAIL_MCQ = [
    mcq('Which subject line is the most suitable for an email to your supervisor?',
        ['Request to hold Thursday’s meeting online', 'URGENT!!! READ NOW', 'Hi', 'About that thing we talked about'],
        ['Benar. Spesifik, singkat, dan menyebut urusan serta permintaannya. Contoh: “Question about chapter two draft”.',
         'Huruf kapital dan tanda seru terlihat panik dan tidak profesional. Contoh benar: “Request for feedback on chapter two”.',
         'Terlalu singkat; penerima tak tahu isinya. Contoh benar: “Question about Thursday’s meeting”.',
         'Terlalu samar. Contoh benar: “Follow-up on our discussion of 12 December”.'],
        'Subject: urusan + hal yang diminta dalam 4 sampai 9 kata.'),
    mcq('Which sentence is the most appropriate in a formal email to a lecturer?',
        ['I would be grateful if we could meet online on Thursday.', 'Can we do it on Zoom Thursday? Thanks.', 'We gotta meet online, the trains are off.', 'I’m not coming on Thursday, so do it online.'],
        ['Benar. Tentatif, sopan, dan tanpa kontraksi. Contoh: “I was wondering whether it might be possible to meet online.”',
         'Terlalu singkat dan santai untuk email resmi. Contoh benar: “Could we hold the meeting online on Thursday?”',
         'Gotta dan frasa the trains are off terlalu informal. Contoh benar: “The trains will be on strike.”',
         'Menuntut dan memakai kontraksi (I’m). Contoh benar: “I will be unable to attend in person.”'],
        'Gunakan would be grateful if / could we / I was wondering whether untuk permintaan sopan.'),
    mcq('You do not know the name of the person who will read your enquiry to a university office. How should you open and close?',
        ['Dear Sir or Madam, … Yours faithfully,', 'Dear Dr Patel, … Yours faithfully,', 'Hi there, … Cheers,', 'To whom, … Best,'],
        ['Benar. Penerima tak dikenal: Dear Sir or Madam … Yours faithfully. Contoh: “Dear Ms Lee, … Yours sincerely,” bila nama diketahui.',
         'Dr Patel dikenal namanya, jadi penutup yang tepat Yours sincerely atau Kind regards, dan lagi pula ia bukan penerima di sini. Contoh: “Dear Dr Patel, … Kind regards,”.',
         'Terlalu santai untuk korespondensi resmi. Contoh benar: “Dear Sir or Madam,”.',
         '“To whom” tidak lengkap. Contoh benar: “To whom it may concern,”.'],
        'Dear Sir or Madam → Yours faithfully; Dear + nama → Yours sincerely / Kind regards.'),
    mcq('You ask a journal editor for more time. Which sentence gives the reason most professionally?',
        ['The second reviewer has asked for an extra analysis, for which I need data that will only be available on 7 January.', 'I was too busy over Christmas to finish.', 'The reviewers were unreasonable, so I need more time.', 'I just do not feel like rushing it.'],
        ['Benar. Alasan faktual dan akademik, dengan tanggal yang jelas. Contoh: “The analysis requires data that I can only collect in January.”',
         'Terdengar seperti alasan pribadi dan tidak menunjukkan komitmen. Contoh benar: “Owing to a heavy teaching load, I need two more weeks.”',
         'Menyalahkan reviewer tidak sopan dan merusak hubungan. Contoh benar: “I would appreciate more time to address the second comment.”',
         'Tidak profesional dan tidak memberi alasan akademik. Contoh benar: “I would prefer to submit a thorough revision.”'],
        'Alasan di email akademik: faktual, spesifik, dan terkait pekerjaan.'),
    mcq('Which is the best way to end an email in which you make a request?',
        ['Thank you for considering my request; I would be happy to supply any further information.', 'Reply ASAP.', 'Hope you say yes lol.', 'Bye.'],
        ['Benar. Berterima kasih dan menawarkan informasi tambahan. Contoh: “I look forward to hearing from you.”',
         'ASAP terdengar menuntut. Contoh benar: “I would be grateful for a reply at your earliest convenience.”',
         'Lol terlalu santai. Contoh benar: “I hope that this is possible.”',
         'Terlalu singkat dan tidak berterima kasih. Contoh benar: “Thank you for your time.”'],
        'Penutup: terima kasih + tawaran informasi tambahan + harapan balasan.'),
    mcq('Which pair shows the same request at B1 and at C1 level?',
        ['B1: Can I have more time? C1: I would be most grateful if the deadline could be extended.', 'B1: I would be most grateful if the deadline could be extended. C1: Can I have more time?', 'B1: Give me more time. C1: Give me more time, please.', 'B1: Could you please extend it? C1: Extend it.'],
        ['Benar. Level meningkat dengan struktur tentatif dan pasif (would be grateful if … could be extended). Contoh C1 lain: “I should be obliged if you would consider an extension.”',
         'Urutannya terbalik: kalimat pertama itu sudah formal, kalimat kedua lebih sederhana. Contoh: B1 “Can I have more time?”.',
         'Kedua kalimat sama-sama memerintah; tambahan please tidak mengubah level. Contoh C1: “I would appreciate it if you would extend the deadline.”',
         'Kalimat kedua justru menjadi perintah singkat. Contoh B1 yang sopan: “Could you please extend it?”.'],
        'Naik level: dari kalimat langsung ke struktur tentatif, pasif, dan frasa formal.'),
]

W1 = dict(
    title='Writing 1: Email to your supervisor (B1 sampai B2)', level='B1–B2: email 100 sampai 140 kata',
    prompt='A rail strike is planned on the day of your supervision meeting with Dr Patel, so you cannot travel to campus. Write an email to Dr Patel. Write 100 to 140 words. Include a subject line, the reason, a polite request to hold the meeting by video call, two alternative times in case Thursday is not possible, a mention of an attachment (a two-page progress summary), and a closing.',
    placeholder='Subject: …\n\nDear Dr Patel,\n\n…',
    checks=[
        dict(label='100 sampai 140 kata', kind='words', min=100, max=140),
        dict(label='6 sampai 14 kalimat', kind='sent', min=6, max=14),
        dict(label='Ada baris Subject:', kind='re', re=r'subject\s*:'),
        dict(label='Salam: Dear Dr Patel', kind='re', re=r'dear\s+(dr|professor|prof|ms|mr)\b'),
        dict(label='Permintaan sopan (would be grateful / could we / would it be possible / I was wondering)', kind='re', re=r'would it be possible|i would be (very |most )?grateful|could (we|i)\b|i was wondering (if|whether)|would you mind|i would appreciate|i would like to ask'),
        dict(label='Menyebut alasan (strike / train / travel / campus)', kind='re', re=r'strike|train|rail|travel|campus'),
        dict(label='Menyebut video call atau online', kind='re', re=r'video call|online|remote|zoom|teams'),
        dict(label='Dua waktu alternatif (hari + or / either)', kind='re', re=r'(?=[\s\S]*\b(monday|tuesday|wednesday|thursday|friday)\b)(?=[\s\S]*\b(or|either|alternatively)\b)'),
        dict(label='Menyebut lampiran (attach / attached / enclosed)', kind='re', re=r'attach|enclos'),
        dict(label='Penutup: Kind regards / Yours sincerely', kind='re', re=CLOSING),
        dict(label='Tanpa kontraksi (formal): tidak ada I’m, don’t, can’t, it’s', kind='re', re=NOCONTR),
        dict(label='Tiap kalimat diawali huruf kapital', kind='cap'),
    ],
    model=('Subject: Request to move Thursday’s supervision meeting online<br><br>Dear Dr Patel,<br><br>'
           'I am writing about our supervision meeting, which is scheduled for Thursday at ten o’clock. Unfortunately, the rail union has announced a strike on that day, so I will not be able to travel to the campus. '
           'For this reason, I would be very grateful if we could hold the meeting by video call instead.<br><br>'
           'If Thursday does not suit you online, would Friday morning or Monday afternoon be possible? I have attached a two-page summary of my progress so far, together with the questions that I would like to discuss, so that we can use the time efficiently.<br><br>'
           'Thank you for your understanding. I look forward to hearing from you.<br><br>Kind regards,<br>Dina Putri'),
    rubric=['Content (2): subject, alasan, permintaan daring, dua waktu alternatif, lampiran, dan penutup.', 'Communicative achievement (1): register formal, sopan, tanpa kontraksi.', 'Organisation (1): salam, tujuan, alasan, alternatif, lampiran, penutup.', 'Language (2): would be grateful, could we, unfortunately; ejaan dan tanda baca benar.'],
)

W2 = dict(
    title='Writing 2: Email to a journal editor (C1 sampai C2)', level='C1–C2: email 180 sampai 230 kata',
    prompt='You have received reviewers’ comments on your manuscript. You need a short extension for the revision and clarification of two contradictory comments. Write an email of 180 to 230 words to the editor, Professor Ito. Thank the editor, ask tentatively for an extension of three weeks (explain the reason), propose a timeline, ask for clarification about the reviewers’ contradictory views on the sample size (use at least one concessive structure: although, whereas, albeit, or much as), offer a detailed response letter, apologise for the inconvenience, and thank the editor for considering your request.',
    placeholder='Subject: …\n\nDear Professor Ito,\n\n…',
    checks=[
        dict(label='180 sampai 230 kata', kind='words', min=180, max=230),
        dict(label='8 sampai 18 kalimat', kind='sent', min=8, max=18),
        dict(label='Ada baris Subject:', kind='re', re=r'subject\s*:'),
        dict(label='Salam: Dear Professor Ito', kind='re', re=r'dear\s+(professor|prof|dr)\b'),
        dict(label='Permintaan tentatif (would it be possible / it might be possible / I should be grateful / I would be most grateful)', kind='re', re=r'would it be possible|might it be possible|it might be possible|i would (therefore )?be (very |most |extremely )?grateful|i should be (very |most )?grateful|i was wondering (if|whether)|i should like to (enquire|ask)'),
        dict(label='Menyebut perpanjangan (extend / extension / deadline)', kind='re', re=r'extend|extension|deadline'),
        dict(label='Menyebut reviewer dan sample size', kind='re', re=r'(?=[\s\S]*reviewer)(?=[\s\S]*(sample|size))'),
        dict(label='Ada jadwal usulan (by / within / on + tanggal atau minggu)', kind='re', re=r'\bby\s+\d|\bby\s+(the\s+)?(end|next)|\bwithin\b|\b\d{1,2}\s+(january|february|march)\b|\bweeks?\b'),
        dict(label='Ada struktur konsesi (although / whereas / albeit / much as / while)', kind='re', re=r'\b(although|though|whereas|albeit|much as|even though|while)\b'),
        dict(label='Menawarkan response letter dan meminta maaf (response letter / apologise / inconvenience)', kind='re', re=r'(?=[\s\S]*(response|letter))(?=[\s\S]*(apologi[sz]e|inconvenien|regret))'),
        dict(label='Penutup: Yours sincerely / Kind regards', kind='re', re=CLOSING),
        dict(label='Tanpa kontraksi (formal)', kind='re', re=NOCONTR),
        dict(label='Tiap kalimat diawali huruf kapital', kind='cap'),
    ],
    model=('Subject: Request for a short extension and clarification – revised manuscript<br><br>Dear Professor Ito,<br><br>'
           'Thank you for sending the reviewers’ comments on my manuscript, which I found both fair and constructive. I am writing to ask whether it might be possible to extend the deadline for the revised version by three weeks, from 15 January to 5 February.<br><br>'
           'Although I have already addressed most of the comments, the second reviewer has asked for an additional analysis, which requires data that I can only obtain from the university archive after it reopens on 7 January. '
           'I would, of course, prefer to submit a thorough revision rather than a rushed one. By 22 January, I would be able to send you the new analysis, so that you could see the progress before the final version arrives.<br><br>'
           'I should also be grateful if you could clarify one point. The first reviewer suggests that the sample size is too small, whereas the second considers it adequate. Would you advise me which view should take priority?<br><br>'
           'I would be glad to provide a detailed response letter, and I apologise for any inconvenience that the delay may cause. Thank you very much for considering my request.<br><br>Yours sincerely,<br>Dina Putri'),
    rubric=['Content (2): terima kasih, permintaan perpanjangan beralasan, jadwal, klarifikasi komentar reviewer, response letter, permintaan maaf, dan terima kasih.', 'Communicative achievement (1): register akademik-formal, tentatif, sopan, tidak mendesak.', 'Organisation (1): paragraf runtut dengan penghubung formal (although, whereas, so that).', 'Language (2): hedging (it might be possible, I should be grateful), variasi struktur, tanpa kontraksi.'],
)


def email():
    def wcopy(W, lvl):
        return ('Level: %s (Inggris, section Email Writing)\nKelas: Evaluasi Jumat 1 Januari 2027 (Review 20, Evaluasi Fase 1)\nSoal: %s\n\nMy answer:\n{{ANSWER}}\n\n'
                'Tolong koreksi email saya: taksir sebagai rentang plus level CEFR, beri skor per kriteria (content, communicative achievement, organisation, language), tunjukkan 3 sampai 5 perbaikan dalam bentuk “kalimat saya → kalimat lebih baik” dengan alasan dalam bahasa Indonesia santai, periksa juga subject line, salam, penutup, dan register (hindari kontraksi), lalu beri satu paragraf contoh satu level di atasnya.') % (lvl, W['prompt'])

    def wb(W, lvl):
        return dict(t='writing', title=W['title'], level=W['level'], prompt=W['prompt'], placeholder=W['placeholder'], checks=W['checks'], model=W['model'], rubric=W['rubric'], copy=wcopy(W, lvl))
    return {'id': 'email', 'label': '7 · Email', 'blocks': [
        {'t': 'html', 'html': REKAP + TANGGA + FRASA},
        {'t': 'mcq', 'title': 'Email: pilihan ganda register dan frasa (6 soal)', 'instr': 'Pilih satu jawaban. Pembahasan muncul setelah menjawab.', 'qs': EMAIL_MCQ},
        wb(W1, 'B1-B2'), wb(W2, 'C1-C2')]}, len(re_strip(W1['model']).split()), len(re_strip(W2['model']).split())


def re_strip(s):
    import re
    return re.sub(r'<br>', ' ', s)
