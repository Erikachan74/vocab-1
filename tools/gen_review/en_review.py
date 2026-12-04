#!/usr/bin/env python3
"""Generator Evaluasi Sabtu 5 Des 2026: Inggris B2 (review-4).

Basis: shell halaman data (grammar-writing-11) + tools/gen_review/shell_patch.py (blok 'sumry').
Isi: diambil dan diadaptasi dari Listening 8 dan 12, Vocab 7 dan 11, Grammar+Writing 7 dan 11 (minggu 30 Nov-4 Des 2026);
Reading dan beberapa soal Grammar baru. Tanpa highlight warna (Inggris).
Pakai: python3 tools/gen_review/en_review.py
"""
import os, re, json, html, random, shutil, sys
from bs4 import BeautifulSoup

ROOT = '/home/claude/vocab-1'
sys.path.insert(0, ROOT + '/tools/gen_review')
from shell_patch import patch

OUTDIR = ROOT + '/review-4/2026-12'
OUT = OUTDIR + '/review-4_sabtu_5_12_2026.html'
SHELL = ROOT + '/grammar-writing-11/2026-12/grammar-writing-11_jumat_4_12_2026.html'
V7 = ROOT + '/vocab-7/2026-12/vocab-7_rabu_2_12_2026.html'
V11 = ROOT + '/vocab-11/2026-12/vocab-11_jumat_4_12_2026.html'
G7 = ROOT + '/grammar-writing-7/2026-12/grammar-writing-7_rabu_2_12_2026.html'
G11 = ROOT + '/grammar-writing-11/2026-12/grammar-writing-11_jumat_4_12_2026.html'
L8 = ROOT + '/listening-8/2026-12/listening-8_rabu_2_12_2026.html'
L12 = ROOT + '/listening-12/2026-12/listening-12_jumat_4_12_2026.html'
RND = random.Random(5122026)


def data_of(path):
    s = open(path, encoding='utf-8').read()
    return json.loads(re.search(r'<script type="application/json" id="data">(.*?)</script>', s, re.S).group(1))


def blocks(path, tab, t):
    d = data_of(path)
    return [b for tb in d['tabs'] if tb['id'] == tab for b in tb['blocks'] if b['t'] == t]


def shuf(q):
    idx = list(range(len(q['opts'])))
    RND.shuffle(idx)
    q = dict(q)
    q['opts'] = [q['opts'][i] for i in idx]
    q['why'] = [q['why'][i] for i in idx]
    q['ans'] = idx.index(q['ans'])
    return q


def copy_audio(src, name):
    os.makedirs(OUTDIR + '/audio', exist_ok=True)
    if not os.path.exists(src):
        raise FileNotFoundError(src)
    shutil.copy(src, OUTDIR + '/audio/' + name)
    return 'audio/' + name


# ---------------------------------------------------------------- Listening
def transcript(path):
    s = BeautifulSoup(open(path, encoding='utf-8').read(), 'html.parser')
    return str(s.select_one('.shared .turns'))


def listening():
    a8 = copy_audio(ROOT + '/listening-8/2026-12/audio/l8-en.mp3', 'r4-l8-en.mp3')
    a12 = copy_audio(ROOT + '/listening-12/2026-12/audio/l12-en.mp3', 'r4-l12-en.mp3')
    intro = (
        '<h3 lang="id">Listening: dua dialog minggu ini</h3>'
        '<p class="instr" lang="id">Audio dipakai ulang dari Listening 8 (Rabu) dan Listening 12 (Jumat). Putar dulu, jawab 5 soal, baru buka transkrip di bawah. Boleh diputar ulang.</p>'
        '<div class="prow"><div class="top"><span class="pw">Dialog A · Work-life balance</span><span class="ir">Maya dan Daniel, Listening 8 (soal 1-2)</span></div>'
        '<audio controls preload="metadata" src="%s"></audio><a class="dl" href="%s" download>Unduh mp3</a></div>'
        '<div class="prow" style="margin-top:10px"><div class="top"><span class="pw">Dialog B · Misinformation</span><span class="ir">Hannah dan Leo, Listening 12 (soal 3-5)</span></div>'
        '<audio controls preload="metadata" src="%s"></audio><a class="dl" href="%s" download>Unduh mp3</a></div>' % (a8, a8, a12, a12))
    qs = [
        dict(q='<b>Dialog A.</b> According to Daniel, what contributed most to his burnout last year?',
             opts=['Answering emails at midnight', 'An unsupportive manager', 'His long daily commute', 'Too many team lunches'], ans=2,
             why=['Email tengah malam terjadi “last week”, bukan sebab burnout tahun lalu; ini pengecoh waktu. Contoh: “I answered emails at midnight three times last week.” = Minggu lalu saya menjawab email tengah malam tiga kali.',
                  'Atasan tidak dikritik di dialog; Maya justru menyarankan Daniel bicara dengannya. Contoh: “My manager has always been supportive.” = Atasan saya selalu mendukung.',
                  'Benar. Daniel berkata “If I hadn’t spent two hours commuting every day last year, I wouldn’t have burned out.” Kalimat conditional tipe 3 ini menyebut sebab yang benar-benar terjadi. Contoh: “If I hadn’t worked so late, I wouldn’t have burned out.” = Kalau saya tidak bekerja selarut itu, saya tidak akan burnout.',
                  'Makan siang tim disebut Maya sebagai hal yang berguna, bukan sebab burnout. Contoh: “Team lunches help new staff feel welcome.” = Makan siang tim membantu staf baru merasa diterima.'],
             tip='If I hadn’t + V3, I wouldn’t have + V3 = sebab nyata di masa lalu. Waspadai pengecoh yang benar tetapi di waktu lain (last week vs last year).'),
        dict(q='<b>Dialog A.</b> How does Maya stop work from taking over her evenings?',
             opts=['She never checks her email at weekends', 'She asks her manager to reduce her workload', 'She only works on the days she is in the office', 'She switches off her laptop at six and keeps it in another room'], ans=3,
             why=['Akhir pekan tidak disebut; aturan Maya berlaku pukul enam setiap hari. Contoh: “I never check my email at weekends.” = Saya tidak pernah membuka email di akhir pekan.',
                  'Yang disarankan bicara dengan atasan adalah Daniel, bukan Maya. Contoh: “You should ask your manager to reduce your workload.” = Sebaiknya kamu meminta atasanmu mengurangi beban kerjamu.',
                  'Maya tidak berkata ia hanya bekerja di hari kantor; ia hanya bilang ke kantor dua hari seminggu. Contoh: “She only works on the days she is in the office.” = Dia hanya bekerja pada hari-hari dia berada di kantor.',
                  'Benar. Maya: “I draw the line at six o’clock. Unless something is truly urgent, I switch off my laptop and leave it in another room.” Contoh: “Unless it’s urgent, I don’t answer calls after dinner.” = Kecuali mendesak, saya tidak menjawab telepon setelah makan malam.'],
             tip='“Draw the line” = menetapkan batas yang tidak dilanggar; “unless” = kecuali.'),
        dict(q='<b>Dialog B.</b> Why did Leo share the post?',
             opts=['He had checked the source himself.', 'His cousin assured him that it was reliable.', 'The minister had announced the tax on television.', 'Hannah had asked him to pass it on.'], ans=1,
             why=['Leo justru belum memeriksa sumbernya; ia berkata “I should have checked it before sharing.” Contoh: “I checked the source myself before posting.” = Saya memeriksa sumbernya sendiri sebelum memposting.',
                  'Benar. Leo: “my cousin insisted it was true. She said it had been confirmed by a reliable source.” Contoh: “She assured me that the website was reliable.” = Dia meyakinkan saya bahwa situs itu tepercaya.',
                  'Menteri tidak mengumumkan pajak itu; pemerintah malah membantahnya (“the government has apparently denied it”). Contoh: “The minister announced a new policy on television.” = Menteri mengumumkan kebijakan baru di televisi.',
                  'Hannah tidak meminta Leo; ia justru menegurnya. Contoh: “She asked me to pass on the message.” = Dia meminta saya meneruskan pesan itu.'],
             tip='“Insist (that)” = ngotot. Dengarkan siapa yang berbicara: alasan Leo disebut Leo sendiri.'),
        dict(q='<b>Dialog B.</b> How does Leo feel about sharing the post now?',
             opts=['He regrets not checking it first.', 'He is annoyed with his cousin.', 'He is proud of spreading the news.', 'He is sure that the tax really exists.'], ans=0,
             why=['Benar. Leo: “I suppose I should have checked it before sharing” dan “I’ll delete the post and admit that I got it wrong.” Contoh: “I regret not asking for help.” = Saya menyesal tidak meminta bantuan.',
                  'Leo tidak marah pada sepupunya; ia malah ingin memperingatkannya dengan baik-baik. Contoh: “I’m annoyed with my brother for forgetting.” = Saya kesal pada adik saya karena lupa.',
                  'Leo tidak bangga; ia akan menghapus postingan dan mengaku salah. Contoh: “She was proud of her article.” = Dia bangga pada artikelnya.',
                  'Leo justru ragu (“now I’m not so sure”) lalu mengaku salah. Contoh: “He is sure that the meeting is on Monday.” = Dia yakin rapatnya hari Senin.'],
             tip='“Should have + V3” = penyesalan. Pada soal sikap, cari kata kerja atau modal yang menunjukkan perasaan.'),
        dict(q='<b>Dialog B.</b> Why does Hannah suggest checking the story together?',
             opts=['She wants Leo’s cousin to learn how to write news articles.', 'She thinks Leo’s cousin might react badly to being told off.', 'She does not trust the fact-checking website.', 'She believes the story may still turn out to be true.'], ans=1,
             why=['Menulis berita tidak dibahas sama sekali. Contoh: “The workshop teaches students how to write news articles.” = Lokakarya itu mengajari siswa menulis artikel berita.',
                  'Benar (inferensi). Hannah: “If you told her she had been fooled, she’d probably get defensive. Suggest checking the story together instead.” Contoh: “If you blamed her, she’d probably get defensive.” = Kalau kamu menyalahkannya, dia mungkin jadi defensif.',
                  'Hannah justru memakai situs pengecek fakta itu dan Leo akan mengirimkannya. Contoh: “I don’t trust that website.” = Saya tidak percaya situs itu.',
                  'Hannah yakin postingan itu salah (pemerintah sudah membantah dan dokumen aslinya tidak ada). Contoh: “It may still turn out to be true.” = Itu mungkin masih terbukti benar.'],
             tip='Alasan tersirat sering ada di kalimat “If you …, she’d …”. “Get defensive” = bersikap membela diri.'),
    ]
    tr = ('<h3 lang="id">Transkrip dan terjemahan</h3><p class="instr" lang="id">Baca setelah semua soal dijawab. Terjemahan bisa dimatikan dengan tombol di atas.</p>'
          '<h4 lang="id" style="margin:10px 0 6px">Dialog A · Listening 8</h4>' + transcript(L8) +
          '<h4 lang="id" style="margin:14px 0 6px">Dialog B · Listening 12</h4>' + transcript(L12))
    return {'id': 'listening', 'label': '1 · Listening', 'blocks': [
        {'t': 'html', 'html': intro},
        {'t': 'mcq', 'title': 'Listening: 5 soal (campuran detail, sikap, dan inferensi)', 'instr': 'Pilih satu jawaban. Pembahasan muncul setelah menjawab.', 'qs': qs},
        {'t': 'html', 'html': tr}]}


# ---------------------------------------------------------------- Reading
READING = [
    'When Priya Nair finished her shift at a logistics company last spring, she rarely switched off. Her workload had piled up, her inbox kept growing, and the only time she could relax was late in the evening, when she scrolled through her phone in bed. During one of these midnight sessions she shared a post claiming that a popular cough medicine had been withdrawn from pharmacies. She had not read beyond the headline. Within an hour the claim had been debunked, and Priya deleted the post, feeling embarrassed.',
    'Her experience is far from unusual. A university research team surveyed 1,200 office workers about their sharing habits. The researchers found that employees who regularly worked more than ten hours a day were almost twice as likely to share an unverified post as those who finished on time. Crucially, the heavy workers did not consider themselves gullible; most said they were confident about spotting a hoax. The study\'s lead author argues that exhaustion, not stupidity, is the problem: tired people take mental shortcuts, and a dramatic headline offers an easy one.',
    'However, the researchers are careful not to claim that long hours cause misinformation to spread. They point out that the survey cannot show why the two things are connected, and that people who are anxious about their jobs may also be more anxious about the news. Some critics have gone further, suggesting that the results may simply reflect the kind of employees who agreed to take part.',
    'Even so, several companies have already acted. One firm has introduced a "quiet hour" after six o\'clock, during which staff are discouraged from using work devices, and it has added a short course on verifying sources to its induction programme. Priya\'s employer has not gone that far, but she has changed her own habits. "I now wait until the morning before I share anything," she says. "If it\'s genuinely important, it will still be important then."',
]
READING_ID = [
    'Ketika Priya Nair selesai bekerja di sebuah perusahaan logistik musim semi lalu, ia hampir tidak pernah benar-benar berhenti memikirkan kerja. Beban kerjanya menumpuk, kotak masuk emailnya terus bertambah, dan satu-satunya waktu santai adalah larut malam saat ia menggulir ponsel di tempat tidur. Pada salah satu sesi tengah malam itu ia membagikan postingan yang mengklaim bahwa obat batuk populer ditarik dari apotek. Ia tidak membaca lebih dari judulnya. Dalam sejam klaim itu dibongkar, dan Priya menghapus postingannya dengan rasa malu.',
    'Pengalamannya jauh dari kasus langka. Tim peneliti universitas menyurvei 1.200 pekerja kantoran tentang kebiasaan membagikan konten. Hasilnya: karyawan yang rutin bekerja lebih dari sepuluh jam sehari hampir dua kali lebih mungkin membagikan postingan yang belum diverifikasi dibanding yang pulang tepat waktu. Yang penting, para pekerja berat itu tidak menganggap diri mudah tertipu; kebanyakan yakin bisa mengenali hoaks. Penulis utama studi berpendapat bahwa masalahnya kelelahan, bukan kebodohan: orang lelah mengambil jalan pintas mental, dan judul dramatis menawarkan satu jalan pintas yang mudah.',
    'Namun, para peneliti berhati-hati untuk tidak mengklaim bahwa jam kerja panjang menyebabkan misinformasi menyebar. Mereka menunjukkan bahwa survei tidak bisa menjelaskan mengapa keduanya berhubungan, dan bahwa orang yang cemas soal pekerjaan mungkin juga lebih cemas soal berita. Sebagian kritikus bahkan menduga hasilnya hanya mencerminkan jenis karyawan yang bersedia ikut serta.',
    'Meski begitu, beberapa perusahaan sudah bertindak. Satu perusahaan memperkenalkan “jam tenang” setelah pukul enam, ketika staf dianjurkan tidak memakai perangkat kerja, dan menambahkan kursus singkat tentang memverifikasi sumber ke program pengenalan karyawan. Atasan Priya belum sejauh itu, tetapi ia sendiri mengubah kebiasaannya. “Sekarang saya menunggu sampai pagi sebelum membagikan apa pun,” katanya. “Kalau memang penting, besok pun masih penting.”',
]


def reading():
    ps = ''.join('<p lang="en"><b>[%d]</b> %s</p><p class="ir tr" lang="id">%s</p>' % (i + 1, html.escape(p, quote=False), t) for i, (p, t) in enumerate(zip(READING, READING_ID)))
    wc = sum(len(p.split()) for p in READING)
    intro = ('<h3 lang="id">Reading: The midnight scroll</h3><p class="instr" lang="id">Baca teks (%d kata), lalu jawab 5 soal. Tema gabungan minggu ini: work-life balance dan misinformasi. Teks dan datanya dibuat sendiri untuk latihan (penelitian di dalamnya fiktif). Terjemahan Indonesia bisa dimatikan dengan tombol di atas.</p>' % wc) + '<div class="mdl">' + ps + '</div>'
    TFNG = ['True', 'False', 'Not Given']
    qs = [
        dict(q='<b>Paragraph 1.</b> What is the main purpose of the first paragraph?',
             opts=['To describe a personal incident that introduces the topic of the text',
                   'To warn readers that a popular cough medicine is dangerous',
                   'To criticise logistics companies for overworking their staff',
                   'To prove that most social media posts contain false claims'], ans=0,
             why=['Benar. Paragraf 1 menceritakan kejadian Priya (lelah, scroll tengah malam, membagikan klaim palsu) sebagai pembuka topik. Contoh: “An article often opens with a short anecdote before presenting research.” = Artikel sering dibuka dengan anekdot singkat sebelum menyajikan penelitian.',
                  'Obat batuk hanyalah isi klaim palsu; klaimnya malah dibongkar dalam sejam. Contoh: “The post warned about a product that turned out to be safe.” = Postingan itu memperingatkan produk yang ternyata aman.',
                  'Perusahaan logistik hanya latar tempat Priya bekerja; tidak ada kritik pada perusahaan di paragraf ini. Contoh: “The report criticised the company for ignoring safety rules.” = Laporan itu mengkritik perusahaan karena mengabaikan aturan keselamatan.',
                  'Teks tidak mengatakan sebagian besar postingan salah; paragraf hanya menunjukkan satu kasus. Contoh: “Most of the posts we checked were accurate.” = Sebagian besar postingan yang kami periksa akurat.'],
             tip='Soal “main purpose” menanyakan fungsi paragraf, bukan detailnya. Tanya: paragraf ini membuka, menjelaskan, atau membantah?'),
        dict(q='<b>True / False / Not Given.</b> Employees who worked long hours admitted that they were easily fooled by hoaxes.',
             opts=TFNG, ans=1,
             why=['Bukan True: teks menyatakan kebalikannya.',
                  'Benar. Paragraf 2: “the heavy workers did not consider themselves gullible; most said they were confident about spotting a hoax.” Jadi mereka tidak mengaku mudah tertipu. Contoh: “Most drivers said they were confident behind the wheel.” = Kebanyakan sopir mengaku percaya diri saat menyetir.',
                  'Bukan Not Given: teks membahas persis hal ini, dan jawabannya bertentangan dengan pernyataan.'],
             tip='False = teks bertentangan dengan pernyataan; Not Given = teks tidak membahasnya sama sekali. Di sini teks membahas dan membantah.'),
        dict(q='<b>True / False / Not Given.</b> Most of the 1,200 people in the survey worked in the logistics industry.',
             opts=TFNG, ans=2,
             why=['Bukan True: tidak ada kalimat yang menyatakannya.',
                  'Bukan False: tidak ada kalimat yang membantahnya.',
                  'Benar. Teks hanya menyebut “1,200 office workers”; industri tempat mereka bekerja tidak dikatakan. Logistik hanya tempat kerja Priya (paragraf 1), bukan keterangan tentang sampel survei. Contoh: “The survey included staff from many sectors” tidak bisa disimpulkan dari teks ini.'],
             tip='Jangan menyambungkan dua informasi yang terpisah (Priya di logistik dan survei pekerja kantoran). Yang tidak dikatakan teks = Not Given.'),
        dict(q='<b>Paragraph 3.</b> What do some critics suggest about the survey results?',
             opts=['The people who took part may not represent all employees.',
                   'The survey was too short to produce reliable data.',
                   'Anxious people tend to read more news than other people.',
                   'Long working hours have no effect on people’s behaviour.'], ans=0,
             why=['Benar. Kritikus menduga hasilnya “may simply reflect the kind of employees who agreed to take part”, yaitu sampelnya bisa bias. Contoh: “Only volunteers answered, so the sample may be unrepresentative.” = Hanya sukarelawan yang menjawab, jadi sampelnya mungkin tidak mewakili.',
                  'Panjang survei tidak dibahas oleh siapa pun di teks. Contoh: “The questionnaire was too short to cover every topic.” = Kuesionernya terlalu pendek untuk mencakup semua topik.',
                  'Kecemasan disebut oleh para peneliti sebagai penjelasan lain yang mungkin, bukan oleh kritikus, dan teks tidak menyebut orang cemas membaca lebih banyak berita. Contoh: “Anxious people often check the news more frequently.” = Orang yang cemas sering memeriksa berita lebih sering.',
                  'Teks menyatakan ada hubungan antara jam kerja dan membagikan konten tak terverifikasi; peneliti hanya tidak mengklaim sebab-akibat. Contoh: “The study found no link between the two factors.” = Studi itu tidak menemukan hubungan antara kedua faktor.'],
             tip='Pastikan siapa yang berpendapat: para peneliti atau para kritikus. Opsi benar sering memparafrasekan kalimat teks (“kind of employees who agreed to take part” = “people who took part may not represent all”).'),
        dict(q='<b>Vocabulary in context.</b> In paragraph 2, “Crucially” is closest in meaning to …',
             opts=['most importantly', 'unexpectedly', 'eventually', 'fortunately'], ans=0,
             why=['Benar. Crucially = yang terpenting; ia menandai temuan kunci (pekerja berat tidak merasa mudah tertipu). Contoh: “Crucially, the vaccine was safe for children.” = Yang terpenting, vaksin itu aman untuk anak-anak.',
                  'Unexpectedly = tak terduga. Temuan itu mungkin mengejutkan, tetapi kata “crucially” menekankan pentingnya, bukan kejutan. Contoh: “Unexpectedly, the shop closed early.” = Tak terduga, toko tutup lebih awal.',
                  'Eventually = akhirnya, setelah waktu yang lama; “crucially” tidak berkaitan dengan waktu. Contoh: “Eventually, she found the answer.” = Akhirnya, dia menemukan jawabannya.',
                  'Fortunately = untungnya; menyatakan nasib baik, padahal temuan ini tidak membicarakan keberuntungan. Contoh: “Fortunately, nobody was hurt.” = Untungnya, tidak ada yang terluka.'],
             tip='Pada soal “closest in meaning”, ganti kata itu dengan tiap opsi dan lihat mana yang menjaga fungsi kalimat (di sini: menandai poin penting).'),
    ]
    return {'id': 'reading', 'label': '2 · Reading', 'blocks': [
        {'t': 'html', 'html': intro},
        {'t': 'mcq', 'title': 'Reading: 5 soal (multiple choice, True/False/Not Given, vocabulary in context)', 'instr': 'Pilih satu jawaban. Pada True/False/Not Given, pembahasan menjelaskan apa persisnya yang dikatakan atau tidak dikatakan teks.', 'qs': qs}]}, wc


# ---------------------------------------------------------------- Vocab
def vocab():
    m7 = blocks(V7, 'pilihan', 'mcq')[0]['qs']
    m11 = blocks(V11, 'pilihan', 'mcq')[0]['qs']
    qs = [m7[i] for i in (0, 2, 4, 5, 6, 7)] + [m11[i] for i in (0, 1, 3, 4, 6, 8)]
    qs = [shuf(q) for q in qs]
    RND.shuffle(qs)
    f7 = blocks(V7, 'isian', 'fill')[0]['qs']
    f11 = blocks(V11, 'isian', 'fill')[0]['qs']
    fs = [f7[1], f7[3], f11[0], f11[1], f11[3]]
    return {'id': 'vocab', 'label': '3 · Vocab', 'blocks': [
        {'t': 'mcq', 'title': 'Vocab: pilihan ganda (12 soal, kata B2 dari Vocab 7 dan 11)', 'instr': 'Urutan opsi diacak. Pilih satu jawaban.', 'qs': qs},
        {'t': 'fill', 'title': 'Vocab: isian (5 soal)', 'instr': 'Ketik satu kata (atau dua kata bila diminta) lalu tekan Periksa.', 'qs': fs}]}


# ---------------------------------------------------------------- Pelafalan
def lafal():
    def fix(s):
        return s.replace('audio/v7-en-', 'audio/r4-v7-').replace('audio/v11-en-', 'audio/r4-v11-')
    t7 = blocks(V7, 'lafal', 'html')[0]['html'] if blocks(V7, 'lafal', 'html') else ''
    t11 = blocks(V11, 'lafal', 'html')[0]['html'] if blocks(V11, 'lafal', 'html') else ''
    def table_only(h):
        m = re.search(r'<div class="tw">.*?</div>', h, re.S)
        return m.group(0)
    intro = ('<h3 lang="id">Bunyi dan tekanan yang perlu dijaga (minggu ini)</h3>'
             '<p class="instr" lang="id">Tiap baris punya audio contoh cara ngomongnya: dengarkan, lalu tirukan saat jeda. Tabel pertama dari Vocab 7 (Rabu), tabel kedua dari Vocab 11 (Jumat).</p>'
             '<h4 lang="id">Work-life balance (Vocab 7)</h4>' + fix(table_only(t7)) +
             '<h4 lang="id" style="margin-top:14px">Misinformation (Vocab 11)</h4>' + fix(table_only(t11)))
    items7 = {it['a']: it for b in blocks(V7, 'lafal', 'pron') for it in b['items']}
    items11 = {it['a']: it for b in blocks(V11, 'lafal', 'pron') for it in b['items']}
    pick_w = [(items7, 'audio/v7-en-w03.mp3'), (items7, 'audio/v7-en-w05.mp3'), (items7, 'audio/v7-en-w08.mp3'), (items7, 'audio/v7-en-w09.mp3'),
              (items11, 'audio/v11-en-w01.mp3'), (items11, 'audio/v11-en-w02.mp3'), (items11, 'audio/v11-en-w03.mp3'),
              (items11, 'audio/v11-en-w08.mp3'), (items11, 'audio/v11-en-w09.mp3'), (items11, 'audio/v11-en-w10.mp3')]
    pick_p = [(items7, 'audio/v7-en-pair1.mp3'), (items7, 'audio/v7-en-pair3.mp3'), (items11, 'audio/v11-en-pair1.mp3'),
              (items11, 'audio/v11-en-pair2.mp3'), (items11, 'audio/v11-en-pair4.mp3')]

    def mk(picks):
        out = []
        for d, a in picks:
            it = dict(d[a])
            assert it.get('rd'), a
            it['a'] = fix(it['a'])
            out.append(it)
        return out
    words, pairs = mk(pick_w), mk(pick_p)
    # salin semua audio yang dipakai
    for d, a in pick_w + pick_p:
        src_dir = ROOT + ('/vocab-7/2026-12/' if 'v7-' in a else '/vocab-11/2026-12/')
        copy_audio(src_dir + a, os.path.basename(fix(a)))
    for pre, vd in (('v7', 'vocab-7'), ('v11', 'vocab-11')):
        for n in range(1, 6):
            nm = '%s-en-fitur%d.mp3' % (pre, n)
            copy_audio('%s/%s/2026-12/audio/%s' % (ROOT, vd, nm), 'r4-%s-fitur%d.mp3' % (pre, n))
    check = ['Saya mengucap commute dengan tekanan di suku kedua (com-MUTE).',
             'Saya mengucap overwhelmed /ˌoʊ.vɚˈwelmd/ dengan -ed menjadi /d/, tanpa suku kata tambahan.',
             'Saya membedakan work /wɝːk/ dan walk /wɔːk/.',
             'Saya mengucap misinformation dengan tekanan di -MA- (mis-in-for-MA-tion).',
             'Saya mengucap hoax /hoʊks/ dan retract /rɪˈtrækt/ dengan dua konsonan di akhir, tanpa tambahan vokal.',
             'Saya membedakan lid /lɪd/ dan lead /liːd/ dari panjang vokalnya, serta vine /v/ dan fine /f/.']
    pm = blocks(V7, 'lafal', 'mcq')[0]['qs']
    pm11 = blocks(V11, 'lafal', 'mcq')[0]['qs']
    qs = [shuf(q) for q in (pm[0], pm[1], pm[2], pm11[1], pm11[2], pm11[3])]
    return {'id': 'lafal', 'label': '4 · Pelafalan', 'blocks': [
        {'t': 'html', 'html': intro},
        {'t': 'pron', 'title': 'Listen and repeat: 10 kata dari minggu ini', 'instr': 'Tiap audio: kata, jeda 2 detik, kata lagi, jeda 2 detik. Tirukan keras-keras saat jeda. Bacaan dan arti tiap kata selalu tampil di kartu.', 'items': words,
         'check': check},
        {'t': 'pron', 'title': 'Pasangan bunyi dan tekanan yang mirip', 'instr': 'Dengarkan perbedaan tiap pasangan, lalu tirukan.', 'items': pairs},
        {'t': 'mcq', 'title': 'Pelafalan: pilihan ganda (6 soal)', 'instr': 'Soal tentang tekanan kata, akhiran -ed, dan bunyi sulit. Pilih satu jawaban.', 'qs': qs}]}


# ---------------------------------------------------------------- Grammar
def grammar():
    g7 = blocks(G7, 'latihan', 'mcq')
    g11 = blocks(G11, 'latihan', 'mcq')
    old = []
    for b in g7 + g11:
        old.append(b)
    # cari blok yang sesuai judulnya
    q7 = [b for b in g7 if 'conditionals' in b['title']][0]['qs']
    q11 = [b for b in g11 if 'reported speech' in b['title']][0]['qs']
    new = [
        dict(q='If she ___ the job offer last year, she would be earning much more now.',
             opts=['had accepted', 'accepted', 'would accept', 'has accepted'], ans=0,
             why=['Benar. Mixed conditional (lampau → sekarang): If + past perfect, would + base verb. “had accepted” menyatakan hal lampau yang tidak terjadi, hasilnya terasa sekarang (would be earning). Contoh: “If I had studied medicine, I would be a doctor now.” = Seandainya dulu saya kuliah kedokteran, sekarang saya jadi dokter.',
                  '“accepted” (past simple) membentuk conditional tipe 2 untuk situasi sekarang; “last year” menunjukkan masa lampau yang sudah lewat, jadi butuh past perfect. Contoh: “If she accepted the offer, she would earn more.” = Kalau dia menerima tawaran itu, dia akan berpenghasilan lebih (pengandaian sekarang).',
                  '“would” tidak dipakai di klausa if. Contoh: salah “If she would accept”; benar “If she accepted”.',
                  '“has accepted” (present perfect) menyatakan fakta, bukan pengandaian yang berlawanan dengan kenyataan. Contoh: “She has accepted the offer, so she will earn more.” = Dia sudah menerima tawaran itu, jadi dia akan berpenghasilan lebih.'],
             tip='“last year” + akibat “now” = mixed conditional: had + V3 di klausa if, would + V1 di klausa hasil.'),
        dict(q='___ the company noticed the error sooner, it would not have lost the client.',
             opts=['Had', 'Has', 'If had', 'Would'], ans=0,
             why=['Benar. Inversi formal tipe 3: Had + subjek + V3 = If + subjek + had + V3. Contoh: “Had I known, I would have called.” = Seandainya aku tahu, aku akan menelepon.',
                  '“Has” (present perfect) bukan bentuk inversi conditional lampau. Contoh: “Has the company noticed the error?” = Apakah perusahaan sudah menyadari kesalahan itu? (pertanyaan, bukan pengandaian)',
                  '“If had” bukan struktur yang benar: “if” dan inversi tidak dipakai bersamaan; pilih “If the company had noticed” atau “Had the company noticed”. Contoh: “If I had known, …” atau “Had I known, …”.',
                  '“Would” di awal membentuk pertanyaan atau permintaan, bukan inversi conditional. Contoh: “Would you help me?” = Maukah kamu membantu saya?'],
             tip='Inversi: buang “if”, pindahkan had ke depan subjek (Had I / Had we / Had the company …).'),
        dict(q='My manager asked me ___ I had read the new policy.',
             opts=['whether', 'that', 'what', 'did'], ans=0,
             why=['Benar. Pertanyaan ya/tidak dilaporkan dengan whether atau if, lalu urutan kata kembali normal (subjek + kata kerja). Contoh: “She asked whether he had finished.” = Dia bertanya apakah dia sudah selesai.',
                  '“that” dipakai untuk melaporkan pernyataan, bukan pertanyaan ya/tidak. Contoh: “She said that he had finished.” = Dia bilang dia sudah selesai.',
                  '“what” butuh pertanyaan tentang benda (“What did you read?”); kalimat ini menanyakan ya/tidak. Contoh: “She asked me what I had read.” = Dia bertanya apa yang sudah kubaca.',
                  '“did” adalah kata bantu pertanyaan langsung; dalam kalimat tidak langsung tidak dipakai. Contoh: salah “asked me did I read”; benar “asked me whether I had read”.'],
             tip='Pertanyaan tidak langsung: whether/if + subjek + kata kerja (tanpa do/does/did, tanpa tanda tanya).'),
        dict(q='The photo ___ in 2015, according to experts.',
             opts=['is believed to have been taken', 'is believed to be taken', 'believes to have been taken', 'is believed being taken'], ans=0,
             why=['Benar. Passive reporting: X is believed + to have + V3 untuk peristiwa yang lebih dulu dari saat dilaporkan; photo + passive “to have been taken”. Contoh: “The painting is said to have been stolen in 1990.” = Lukisan itu dikabarkan dicuri tahun 1990.',
                  '“to be taken” menunjuk peristiwa yang sedang atau akan terjadi, tidak cocok dengan “in 2015” (lampau). Contoh: “The photo is believed to be taken tomorrow” salah; “The photo is expected to be taken tomorrow” benar.',
                  '“believes” (aktif) tidak cocok karena foto tidak bisa “percaya”; subjeknya foto, maka kata kerja pelapor harus pasif. Contoh: “The experts believe that the photo was taken in 2015.” = Para ahli yakin foto itu diambil tahun 2015.',
                  '“being taken” bukan infinitive; pola yang benar memakai to + have + V3. Contoh: “She is said to have left early.” = Dia dikabarkan pulang lebih awal.'],
             tip='Peristiwa lampau: is said/believed to have + V3. Peristiwa sekarang: is said/believed to + V1.'),
    ]
    old_pick = [shuf(q7[3]), shuf(q7[7]), shuf(q11[5]), shuf(q11[7])]
    qs = [shuf(q) for q in new] + old_pick
    RND.shuffle(qs)

    def f(q, ans, show, e, tip, hint='2 sampai 5 kata'):
        return dict(q=q, ans=ans, show=show, e=e, hint=hint, tip=tip)
    fs = [
        f('She regrets not asking for help. (WISH) → She ___ for help.',
          ['wishes she had asked', 'wishes she’d asked', 'wishes that she had asked'], '<b>wishes she had asked</b>',
          'Penyesalan masa lalu = wish + past perfect: wishes she had asked. Contoh: “I wish I had told him the truth.” = Andai aku jujur padanya.', 'wish + had + V3 = menyesali hal lampau.'),
        f('It’s a pity I didn’t know about the deadline. (HAD) → ___ about the deadline, I would have started earlier.',
          ['had i known', 'had i known about', 'Had I known'], '<b>Had I known</b>',
          'Inversi tipe 3: Had + subjek + V3 menggantikan If I had known. Contoh: “Had they left earlier, they would have caught the train.” = Seandainya mereka berangkat lebih awal, mereka sempat naik kereta.', 'Inversi: buang if, had ke depan subjek.'),
        f('People say the company is losing money. (SAID) → The company ___ losing money.',
          ['is said to be'], '<b>is said to be</b>',
          'Passive reporting dengan keadaan sekarang: X is said to + be/V1. Contoh: “The minister is said to be furious.” = Menteri dikabarkan sangat marah.', 'Sekarang: is said to be; lampau: is said to have been.', hint='3 sampai 4 kata'),
        f('“Where have you been?” my manager asked me. (BEEN) → My manager asked me where I ___.',
          ['had been'], '<b>had been</b>',
          'Pertanyaan tidak langsung: present perfect mundur menjadi past perfect, urutan subjek + kata kerja. Contoh: “She asked where he had gone.” = Dia bertanya ke mana dia pergi.', 'Present perfect → past perfect; tanpa tanda tanya.', hint='2 kata'),
        f('They said the minister had hidden the plan. (ACCUSED) → They ___ hiding the plan.',
          ['accused the minister of'], '<b>accused the minister of</b>',
          'Pola accuse + orang + of + -ing. Contoh: “The headline accused the firm of lying.” = Judul itu menuduh perusahaan berbohong.', 'accuse sb of + -ing (bukan “accuse sb to”).', hint='3 sampai 4 kata'),
    ]
    return {'id': 'gram', 'label': '5 · Grammar', 'blocks': [
        {'t': 'mcq', 'title': 'Grammar: pilihan ganda (8 soal: conditional lanjut, reported speech, passive reporting)', 'instr': 'Pilih satu jawaban. Urutan opsi diacak.', 'qs': qs},
        {'t': 'fill', 'title': 'Grammar: key word transformation (5 soal)', 'instr': 'Lengkapi kalimat kedua dengan 2 sampai 5 kata (termasuk kata kunci). Di halaman ini skor 0 atau 1; ejaan bebas huruf besar dan tanda baca. Jawaban lain yang benar mungkin ada: bandingkan dengan jawaban di pembahasan.', 'qs': fs}]}


# ---------------------------------------------------------------- Writing
MODEL = ("I largely agree that being constantly connected makes us tired and easier to mislead. First, endless notifications leave little time to recover. "
         "If employees had clear boundaries, they would not feel so overwhelmed, yet many are expected to reply to messages at midnight. "
         "Exhausted people are said to take mental shortcuts, and a shocking headline offers an easy one. "
         "A recent study is reported to have found that overworked staff share unverified posts far more often than their colleagues. "
         "Second, constant scrolling replaces the habit of checking a source. Unless we pause before sharing, we may spread misinformation without realising it. "
         "Had I verified more claims in the past, I would have avoided several embarrassing mistakes. "
         "Of course, some critics argue that technology also helps us stay informed and flexible. That is true, provided that we use it deliberately. "
         "However, I wish more companies would protect their employees' evenings, because rested people are simply more careful readers. "
         "In conclusion, the problem is not the technology itself but the lack of limits around it, and clear rules would benefit both workers and the public.")


def writing():
    prompt = ('Some people believe that being constantly connected to work and social media makes us tired and easier to mislead. To what extent do you agree? '
              'Write 150 to 200 words giving your opinion. Include at least one third or mixed conditional (if … had … / Had I …), one of unless / provided that / as long as, '
              'one passive reporting structure (X is said / believed / reported to …) or a reported speech sentence, and one sentence with wish or if only. '
              'Mention one opposing view and finish with a clear conclusion.')
    copy = ('Tingkat: B2 (Inggris, Evaluasi Sabtu 5 Desember 2026, Review 4)\nSoal: ' + prompt + '\n\nJawaban saya:\n{{ANSWER}}\n\n'
            'Tolong koreksi jawaban saya memakai kriteria content, communicative achievement, organisation, dan language. Urutkan: (1) taksiran sebagai rentang plus level CEFR (hanya perkiraan latihan), '
            '(2) 3 sampai 5 perbaikan berbentuk “kalimat saya → kalimat yang lebih baik” dengan alasan singkat, (3) satu paragraf contoh satu level di atas jawaban saya. '
            'Catat juga tiap kesalahan dengan tag kategori/subtipe (mis. grammar/verb-form) dan satu poin yang bisa diuji ulang.')
    checks = [
        dict(label='150 sampai 200 kata', kind='words', min=150, max=200),
        dict(label='8 sampai 18 kalimat', kind='sent', min=8, max=18),
        dict(label='Conditional lampau atau campuran (if … had … / Had I …)', kind='re', re=r'\bif\b[^.!?]*\bhad\b|\bhad\s+(I|we|you|he|she|they|it)\b'),
        dict(label='Memakai unless / provided that / as long as', kind='re', re=r'\bunless\b|provided that|as long as'),
        dict(label='Passive reporting atau reported speech (is said / believed to …; argued / said that …)', kind='re',
             re=r'\b(is|are|was|were)\s+(often\s+)?(said|believed|thought|reported|known|claimed|alleged|estimated)\b|\b(said|told|admitted|argued|claimed|explained|warned)\b[^.!?]*\bthat\b'),
        dict(label='Memakai wish atau if only', kind='re', re=r'\bwish(es)?\b|if only'),
        dict(label='Ada kata penghubung: however / first / second / on the other hand / in conclusion', kind='re', re=r'however|\bfirst\b|\bsecond\b|on the other hand|in conclusion|to sum up'),
        dict(label='Tiap kalimat diawali huruf kapital', kind='cap'),
        dict(label='Diakhiri tanda baca . ! ?', kind='end'),
    ]
    model = html.escape(MODEL, quote=False) + '<br><span class="ir tr" lang="id">Ringkasan: setuju sebagian besar. Alasan 1: notifikasi tanpa henti membuat lelah dan kewalahan; orang lelah mengambil jalan pintas mental. Alasan 2: scroll terus-menerus menggantikan kebiasaan memeriksa sumber. Pandangan lawan: teknologi juga membantu tetap terinformasi dan fleksibel, asalkan dipakai dengan sengaja. Kesimpulan: masalahnya bukan teknologi, tetapi tidak adanya batas.</span>'
    rubric = ['Content (2): opini jelas, dua alasan, satu pandangan lawan, kesimpulan, semua poin soal tercakup.',
              'Communicative achievement (1): register cukup formal, sikap konsisten, pembaca paham posisi penulis.',
              'Organisation (1): paragraf runtut, penghubung (first, second, however, in conclusion).',
              'Language (2): conditional tepat (tanpa would di klausa if; had + V3), unless tanpa negatif ganda, wish + bentuk yang benar, passive reporting memakai to + V1/have V3, kosakata minggu ini (burnout, boundaries, misinformation, verify, overwhelmed).']
    return {'id': 'writing', 'label': '6 · Writing', 'blocks': [
        dict(t='writing', title='Writing: always connected, always tired?', level='B2: opini 150 sampai 200 kata', prompt=prompt,
             placeholder='Contoh awal: I largely agree that …', checks=checks, model=model, rubric=rubric, copy=copy)]}, len(MODEL.split())


# ---------------------------------------------------------------- Ringkasan
def ringkasan(counts):
    how = ('<h3 lang="id">Ringkasan evaluasi Inggris B2</h3>'
           '<p class="instr" lang="id">Pengulangan materi Rabu 2 Desember (work-life balance, conditional lanjut) dan Jumat 4 Desember (misinformasi dan literasi media, reported speech, passive reporting). '
           'Kelas Senin 30 November (level A1) tidak dipakai karena materi Inggris sekarang minimal B2. Semua tipe soal ada: Listening, Reading, Vocab, Pelafalan, Grammar, dan Writing.</p>'
           '<ul lang="id"><li>Listening: %d soal dari dua dialog (audio dipakai ulang).</li><li>Reading: %d soal dari teks %d kata.</li><li>Vocab: %d pilihan ganda + %d isian.</li>'
           '<li>Pelafalan: %d soal, audio, dan daftar periksa mandiri (bukan penilaian suara).</li><li>Grammar: %d pilihan ganda + %d key word transformation.</li>'
           '<li>Writing: 1 tugas 150 sampai 200 kata, dikoreksi lewat Project Claude (tombol salin).</li></ul>'
           % (counts['lis'], counts['read'], counts['wc'], counts['voc'], counts['vocf'], counts['laf'], counts['gram'], counts['gramf']))
    sm = {'t': 'sumry', 'title': 'Skor per bagian', 'instr': 'Terisi otomatis saat kamu menjawab. Bagian di bawah 70% muncul di “Yang masih lemah”.', 'rows': [
        dict(label='Listening', key='listening-1', tip='putar ulang audio per dialog, lalu baca transkrip dan pembahasan “kenapa salah”.'),
        dict(label='Reading', key='reading-1', tip='ulangi dengan menandai kalimat bukti di teks; untuk Not Given, tanya: apakah teks membahasnya sama sekali?'),
        dict(label='Vocab pilihan ganda', key='vocab-0', tip='ulangi kartu Vocab 7 dan 11, fokus pada phrasal verb dan kolokasi.'),
        dict(label='Vocab isian', key='vocab-1', tip='tulis ulang kata yang salah dalam kalimat sendiri; perhatikan ejaan dan bentuk kata (word formation).'),
        dict(label='Pelafalan', key='lafal-3', tip='dengar ulang tabel bunyi dan tekanan, tirukan keras-keras, lalu centang daftar periksa.'),
        dict(label='Grammar pilihan ganda', key='gram-0', tip='baca ulang pola Grammar+Writing 7 (conditional lanjut) dan 11 (reported speech, passive reporting).'),
        dict(label='Grammar key word transformation', key='gram-1', tip='latih transformasi: tulis dulu pola kalimat aslinya, lalu cocokkan kata kunci.')]}
    return {'id': 'ring', 'label': '0 · Ringkasan', 'blocks': [{'t': 'html', 'html': how}, sm]}


# ---------------------------------------------------------------- Halaman
def jdump(o):
    return json.dumps(o, ensure_ascii=False).replace('</', '<\\/')


def build():
    lis = listening()
    rd, wc = reading()
    voc = vocab()
    laf = lafal()
    gra = grammar()
    wr, mwc = writing()
    counts = dict(lis=len(lis['blocks'][1]['qs']), read=len(rd['blocks'][1]['qs']), wc=wc, voc=len(voc['blocks'][0]['qs']), vocf=len(voc['blocks'][1]['qs']),
                  laf=len(laf['blocks'][3]['qs']), gram=len(gra['blocks'][0]['qs']), gramf=len(gra['blocks'][1]['qs']))
    tabs = [ringkasan(counts), lis, rd, voc, laf, gra, wr]
    data = {'tabs': tabs}
    s = open(SHELL, encoding='utf-8').read()
    s = patch(s)
    title = 'Review 4 · Inggris B2 · Evaluasi Sabtu 5 Des 2026'
    s = re.sub(r'<title>.*?</title>', '<title>%s</title>' % html.escape(title), s, 1, flags=re.S)
    m = re.search(r'<div class="tools">.*?</div>', s, re.S)
    tools = m.group(0)
    sub = ('Sabtu, 5 Desember 2026. Evaluasi pengulangan pekan 30 November sampai 4 Desember (materi Inggris B2: work-life balance, misinformasi dan literasi media). '
           'Lengkap dengan Listening, Reading, Vocab, Pelafalan, Grammar, dan Writing.')
    how = ['Mulai dari tab Ringkasan, lalu kerjakan tab 1 sampai 6 sesuai urutan. Skor per bagian dan total terisi otomatis.',
           'Jawaban salah dibahas lengkap: kenapa pilihanmu salah, jawaban benar, dan tip. Tombol Ulangi ada di tiap bagian.',
           'Writing dikoreksi lewat Project khusus di aplikasi Claude (tombol salin); halaman ini hanya cek mandiri.']
    head = ('<main class="wrap">\n  <div style="display:flex;flex-direction:column;gap:10px">\n    <h1>Review 4: Inggris B2 · Evaluasi Sabtu</h1>\n    <p class="sub" lang="id">%s</p>\n    <ol class="how" lang="id">%s</ol>\n    %s\n  </div>\n  '
            % (sub, ''.join('<li>%s</li>' % x for x in how), tools))
    a = s.index('<main class="wrap">')
    b = s.index('<nav class="tabs"')
    s = s[:a] + head + s[b:]
    footer = ('Sumber/acuan: CEFR B2 (Cambridge English Profile; pola soal setara Cambridge B2 First: multiple choice, True/False/Not Given, key word transformation, open writing; semua soal orisinal atau diadaptasi dari kelas sendiri). '
              'Isi diambil dan diadaptasi dari Listening 8 dan 12, Vocab 7 dan 11, serta Grammar+Writing 7 dan 11 (2 dan 4 Desember 2026); teks Reading dan beberapa soal Grammar dibuat baru, dan penelitian di teks Reading fiktif untuk latihan. '
              'Audio: Kokoro TTS, suara bawaan af_heart (narator dan penutur wanita) dan am_adam (penutur pria); audio dipakai ulang dari kelas asal. Kelas dibuat dengan bantuan Claude.')
    s = re.sub(r'<footer class="ft".*?</footer>', lambda _: '<footer class="ft" lang="id">%s</footer>' % footer, s, 1, flags=re.S)
    s = re.sub(r'<script type="application/json" id="data">.*?</script>', lambda _: '<script type="application/json" id="data">%s</script>' % jdump(data), s, 1, flags=re.S)
    os.makedirs(OUTDIR, exist_ok=True)
    open(OUT, 'w', encoding='utf-8').write(s)
    print('ok', OUT, counts, 'model words', mwc)


if __name__ == '__main__':
    build()
