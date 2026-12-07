import sys, os, re
sys.path.insert(0, os.path.dirname(__file__))
import zhlib
from zhlib import *
import zh1208_s
from zh1208_s import S
ROOT = '/home/claude/vocab-1'
OUT = ROOT + '/grammar-writing-14/2026-12/grammar-writing-14_selasa_8_12_2026.html'
zhlib.LEX.update({'电影': 'diàn yǐng', '睡觉': 'shuì jiào', '买': 'mǎi', '书': 'shū', '上班': 'shàng bān', '医生': 'yī shēng'})
# pinyin teks biasa: 哪儿 ditulis nǎr (bukan "nǎ r")
_orig_py = Sent.py.fget
Sent.py = property(lambda self: re.sub(r' r\b', 'r', _orig_py(self)))


def fs(s): return s.glyph() + ' (' + s.py + ')'


def art(heads, mean, exs, note):
    e = ''.join('<div class="exl"><div class="zhq">%s</div><div class="gloss" lang="id">%s</div></div>' % (s.glyph(), s.tr(t)) for s, t in exs)
    return '<article class="gp"><h4 class="gph">%s</h4><p class="mean" lang="id">%s</p><div class="exs">%s</div><p class="note" lang="id">%s</p></article>' % (head_glyphs(heads), mean, e, note)


def pola():
    a1 = art([S('我 在 学校'), S('你 在 哪儿 ？')],
        'Pola utama 1: 在 + tempat. Susunan: Subjek + 在 + Tempat. 在 di sini = kata kerja “berada di”, jadi wajib ada (tidak boleh dihilangkan seperti “aku di sekolah” dalam bahasa Indonesia: 我学校 salah). Untuk menanyakan lokasi, ganti tempat dengan kata tanya 哪儿 (di mana): 你在哪儿？ Kata tanya tetap di tempat jawabannya, jadi jawabannya tinggal mengganti 哪儿 dengan tempat. 这儿 = di sini, 那儿 = di sana. Negatif: 不在 (bukan 没在 pada kalimat lokasi biasa): 他不在家 = dia tidak ada di rumah. Butir resmi HSK 1: 介词 在 (引出处所), 疑问代词 哪儿, 指示代词 这儿、那儿.',
        [(S('我 在 学校 。'), '{我:Aku} {在:ada di} {学校:sekolah}.'), (S('你 在 哪儿 ？'), '{你:Kamu} {在:ada} di {哪儿:mana}?'),
         (S('我 在 书店 。'), '{我:Aku} {在:ada di} {书店:toko buku}.'), (S('商店 在 那儿 。'), '{商店:Toko} {在:ada} di {那儿:sana}.'),
         (S('他 不|bú 在 家 。'), '{他:Dia} {不:tidak} {在:ada di} {家:rumah}.')],
        'Formal: ' + fs(S('请问 ， 医院 在 哪儿 ？')) + ' = Permisi, di mana rumah sakit? Sehari-hari: ' + fs(S('医院 在 哪儿 ？')) + ' dan jawaban singkat ' + fs(S('在 那儿 。')) + ' Salah umum: 我学校 (kurang 在) dan 我在去学校 (在 dan 去 tidak ditumpuk). 哪 tanpa 儿 dipakai dengan penggolong (哪个 = yang mana), jadi “di mana” harus 哪儿.')
    a2 = art([S('我 去 商店'), S('我 想 去 电影院')],
        'Pola utama 2: 去 / 回 + tempat. Susunan: Subjek + 去 (pergi) / 回 (pulang, kembali) + Tempat. Tidak ada kata “ke” sendiri: 去商店 = pergi ke toko (jangan ditulis 去到商店 atau 去在商店). 回 dipakai untuk kembali ke tempat asal (回家 = pulang); 去 dipakai untuk pergi ke tempat lain. Menanyakan tujuan: 你去哪儿？ (kamu pergi ke mana?). Keinginan: 想 + 去 + tempat (pola 想 + kata kerja dari kelas Senin), negatif 不去 / 不想去. Beda 在 dan 去: 我在学校 = aku sedang di sekolah (posisi); 我去学校 = aku pergi ke sekolah (perpindahan).',
        [(S('我 去 商店 。'), '{我:Aku} {去:pergi} ke {商店:toko}.'), (S('我 回 家 。'), '{我:Aku} {回:pulang} ke {家:rumah}.'),
         (S('你 去 哪儿 ？'), '{你:Kamu} {去:pergi} ke {哪儿:mana}?'), (S('我 想 去 电影院 。'), '{我:Aku} {想:ingin} {去:pergi} ke {电影院:bioskop}.'),
         (S('他 不|bú 去 医院 。'), '{他:Dia} {不:tidak} {去:pergi} ke {医院:rumah sakit}.')],
        'Formal: ' + fs(S('您 想 去 哪儿 ？')) + ' = Anda ingin pergi ke mana? Sehari-hari: ' + fs(S('去 哪儿 ？')) + ' dijawab ' + fs(S('回 家 。')) + ' Salah umum: 我去家 (untuk rumah sendiri pakai 回家), 我想去到书店 (去 tidak butuh 到), dan 我去在学校 (buang 在).')
    a3 = art([S('医院 在 学校 前边'), S('我 在 商店 里')],
        'Pola pendukung: tempat + 方位 (arah letak). Kata 里 (dalam), 外 (luar), 前 (depan), 后 (belakang) dengan akhiran 边 menjadi 外边 (luar), 前边 (depan), 后边 (belakang); butir resmi HSK 1: 方位名词 上、下、里、外、前、后 dan 后缀 —边. Susunan: A + 在 + B + 前边 = A ada di depan B. Tempat B ditulis lebih dulu, baru kata arah (学校前边, bukan 前边学校). Dengan 里: 在 + tempat + 里 = di dalam tempat itu (在商店里). Hati-hati arah: 医院在学校前边 = rumah sakit ada di depan sekolah (sekolah di belakang rumah sakit).',
        [(S('医院 在 学校 前边 。'), '{医院:Rumah sakit} {在:ada} di {前边:depan} {学校:sekolah}.'), (S('书店 在 电影院 后边 。'), '{书店:Toko buku} {在:ada} di {后边:belakang} {电影院:bioskop}.'),
         (S('我 在 商店 里 。'), '{我:Aku} {在:ada} di dalam {商店:toko}.'), (S('妈妈 在 外边 。'), '{妈妈:Ibu} {在:ada} di {外边:luar}.')],
        'Formal: ' + fs(S('医院 在 学校 的 前边 。')) + ' (dengan 的). Sehari-hari: ' + fs(S('医院 在 学校 前边 。')) + ' (tanpa 的). Salah umum: 医院在前边学校 (urutan terbalik) dan 医院学校前边 (tanpa 在).')
    return ('<h3 lang="id">Pola utama: 在 + tempat, 哪儿, 去 / 回 + tempat</h3><p class="instr" lang="id">Tema sama dengan Listening 15 dan Vocab 14 hari ini: tempat dan arah. Butir resmi HSK 1 (silabus 2025, acuan krmanik/HSK-3.0 “HSK Grammar/HSK 1.txt”): 介词 在 (引出处所), 疑问代词 哪儿, 指示代词 这儿、那儿, 方位名词 里、外、前、后 + 后缀 边, dan 能愿动词 想. Beda dengan bahasa Indonesia: tidak ada kata “ke” dan “di” terpisah (在 dan 去 sudah membawa maknanya), kata tanya 哪儿 tetap di tempat jawabannya, dan kata arah ditulis sesudah tempat.</p>'
            '<div class="exs" style="gap:12px">' + a1 + a2 + a3 + '</div>')


def mcq_g():
    qs = []
    def add(q, opts, ans, why, tip): qs.append(dict(q=q, opts=opts, ans=ans, why=[kw(w) for w in why], tip=tip))
    o = [S('我 在 学校 。'), S('我 学校 在 。'), S('在 我 学校 。'), S('我 是 学校 。')]
    add('“Aku ada di sekolah.” dalam bahasa Mandarin adalah …', [x.glyph() for x in o], 0,
        ['Benar. Subjek + {在:在} + tempat. ' + ex(S('我 在 学校 。'), '{我:Aku} {在:ada di} {学校:sekolah}.'),
         'Urutan salah: 在 harus di depan tempat. ' + ex(S('妈妈 在 家 。'), '{妈妈:Ibu} {在:ada di} {家:rumah}.'),
         'Subjek harus di depan: 我在…. ' + ex(S('我 在 书店 。'), '{我:Aku} {在:ada di} {书店:toko buku}.'),
         '是 berarti “adalah” (menyamakan dua hal), bukan “berada di”. 我是学校 = “aku adalah sekolah”. ' + ex(S('我 是 学生 。'), '{我:Aku} {是:adalah} {学生:pelajar}.')],
        'Lokasi: Subjek + 在 + tempat. Jangan pakai 是 untuk “berada di”.')
    o = [S('你 在 哪儿 ？'), S('你 哪儿 在 ？'), S('你 在 什么 ？'), S('哪儿 你 在 ？')]
    add('“Kamu ada di mana?” dalam bahasa Mandarin adalah …', [x.glyph() for x in o], 0,
        ['Benar. {哪儿:哪儿} ada di tempat jawabannya, sesudah 在. ' + ex(S('你 在 哪儿 ？'), '{你:Kamu} {在:ada} di {哪儿:mana}?'),
         '哪儿 tidak dipindah ke depan 在. ' + ex(S('商店 在 哪儿 ？'), '{商店:Toko} {在:ada} di {哪儿:mana}?'),
         '什么 menanyakan benda (apa), bukan tempat. ' + ex(S('你 想 吃 什么 ？'), '{你:Kamu} {想:ingin} {吃:makan} {什么:apa}?'),
         'Kata tanya tidak boleh di awal kalimat seperti dalam “Di mana kamu?”. ' + ex(S('你 去 哪儿 ？'), '{你:Kamu} {去:pergi} ke {哪儿:mana}?')],
        'Tanya lokasi: 在哪儿？ Tanya tujuan: 去哪儿？')
    o = [S('我 去 在 商店 。'), S('我 去 商店 。'), S('我 商店 去 。'), S('我 去 到 在 商店 。')]
    add('“Aku pergi ke toko.” dalam bahasa Mandarin adalah …', [x.glyph() for x in o], 1,
        ['去 dan 在 tidak ditumpuk; 去 sudah berarti “pergi ke”. ' + ex(S('我 去 学校 。'), '{我:Aku} {去:pergi} ke {学校:sekolah}.'),
         'Benar. {去:去} + tempat, tanpa kata “ke”. ' + ex(S('我 去 商店 。'), '{我:Aku} {去:pergi} ke {商店:toko}.'),
         'Tempat harus sesudah 去. ' + ex(S('我 去 书店 。'), '{我:Aku} {去:pergi} ke {书店:toko buku}.'),
         'Terlalu banyak kata: 去 sudah cukup membawa makna arah. ' + ex(S('我 去 医院 。'), '{我:Aku} {去:pergi} ke {医院:rumah sakit}.')],
        'Tujuan: 去 + tempat. Tidak ada padanan kata “ke”.')
    o = [S('妈妈 在 不|bú 家 。'), S('妈妈 不|bù 是 家 。'), S('妈妈 家 不|bú 在 。'), S('妈妈 不|bú 在 家 。')]
    add('“Ibu tidak ada di rumah.” dalam bahasa Mandarin adalah …', [x.glyph() for x in o], 3,
        ['不 harus di depan 在, bukan sesudahnya. ' + ex(S('他 不|bú 在 学校 。'), '{他:Dia} {不:tidak} {在:ada di} {学校:sekolah}.'),
         '不是 = bukan (menyamakan), jadi 妈妈不是家 = “ibu bukan rumah”. ' + ex(S('我 不|bú 是 老师 。'), '{我:Aku} {不:bukan} {是:adalah} {老师:guru}.'),
         'Tempat 家 harus sesudah 在. ' + ex(S('妈妈 在 家 。'), '{妈妈:Ibu} {在:ada di} {家:rumah}.'),
         'Benar. Subjek + {不:不} + {在:在} + tempat. (不 dibaca bú sebelum nada 4.) ' + ex(S('他 不|bú 在 医院 。'), '{他:Dia} {不:tidak} {在:ada di} {医院:rumah sakit}.')],
        'Negatif lokasi: 不在 + tempat.')
    o = [S('我 想 去 电影院 。'), S('我 去 想 电影院 。'), S('我 想 电影院 去 。'), S('想 我 去 电影院 。')]
    add('“Aku ingin pergi ke bioskop.” dalam bahasa Mandarin adalah …', [x.glyph() for x in o], 0,
        ['Benar. Subjek + {想:想} + {去:去} + tempat. ' + ex(S('我 想 去 电影院 。'), '{我:Aku} {想:ingin} {去:pergi} ke {电影院:bioskop}.'),
         '想 harus di depan 去 (kata kerja bantu sebelum kata kerja). ' + ex(S('我 想 去 商店 。'), '{我:Aku} {想:ingin} {去:pergi} ke {商店:toko}.'),
         'Tempat harus sesudah 去. ' + ex(S('我 想 去 书店 。'), '{我:Aku} {想:ingin} {去:pergi} ke {书店:toko buku}.'),
         'Subjek di depan: 我想…. ' + ex(S('我 想 回 家 。'), '{我:Aku} {想:ingin} {回:pulang} ke {家:rumah}.')],
        'Susunan: Subjek + 想 + 去 + tempat.')
    o = [S('我 在 书店 。'), S('书店 很 大 。'), S('我 去 书店 。'), S('我 回 书店 。')]
    add('Teman bertanya 你去哪儿？ (Kamu pergi ke mana?). Jawaban yang paling tepat adalah …', [x.glyph() for x in o], 2,
        ['在书店 = aku sedang berada di toko buku (menjawab 你在哪儿？), bukan tujuan perjalanan. ' + ex(S('我 在 书店 。'), '{我:Aku} {在:ada di} {书店:toko buku}.'),
         '书店很大 = toko buku besar; ini komentar, bukan tujuan. ' + ex(S('学校 很 大 。'), '{学校:Sekolah} {很:sangat} {大:besar}.'),
         'Benar. Pertanyaan 去哪儿 dijawab 去 + tempat. ' + ex(S('我 去 书店 。'), '{我:Aku} {去:pergi} ke {书店:toko buku}.'),
         '回 dipakai untuk kembali ke tempat asal (rumah, sekolah sendiri); toko buku bukan tempat asal. ' + ex(S('我 回 学校 。'), '{我:Aku} {回:kembali} ke {学校:sekolah}.')],
        'Cocokkan kata kerja: tanya 在哪儿 → jawab 在…; tanya 去哪儿 → jawab 去….')
    o = [S('我 去 家 。'), S('我 回 家 。'), S('我 回 在 家 。'), S('我 在 回 家 。')]
    add('Sore hari kamu pulang ke rumahmu sendiri. Kalimat yang paling tepat adalah …', [x.glyph() for x in o], 1,
        ['去家 terdengar seperti pergi ke rumah orang lain; untuk rumah sendiri pakai 回家. ' + ex(S('我 去 朋友 家 。'), '{我:Aku} {去:pergi} ke rumah {朋友:teman}.'),
         'Benar. {回:回} = pulang atau kembali ke tempat asal. ' + ex(S('我 回 家 。'), '{我:Aku} {回:pulang} ke {家:rumah}.'),
         '回 sudah berarti “pulang ke”; jangan tambah 在. ' + ex(S('我 回 学校 。'), '{我:Aku} {回:kembali} ke {学校:sekolah}.'),
         '在 menunjukkan posisi, bukan perpindahan. ' + ex(S('我 在 家 。'), '{我:Aku} {在:ada di} {家:rumah}.')],
        '回家 = pulang; 去 + tempat lain = pergi.')
    o = [S('医院 在 学校 前边 。'), S('学校 在 医院 前边 。'), S('医院 在 前边 学校 。'), S('医院 学校 在 前边 。')]
    add('“Rumah sakit ada di depan sekolah.” dalam bahasa Mandarin adalah …', [x.glyph() for x in o], 0,
        ['Benar. A + 在 + B + {前边:前边}: A ada di depan B. ' + ex(S('医院 在 学校 前边 。'), '{医院:Rumah sakit} {在:ada} di {前边:depan} {学校:sekolah}.'),
         'Arah terbalik: ini berarti sekolah ada di depan rumah sakit. ' + ex(S('学校 在 医院 前边 。'), '{学校:Sekolah} {在:ada} di {前边:depan} {医院:rumah sakit}.'),
         'Tempat acuan (学校) harus ditulis sebelum 前边. ' + ex(S('书店 在 商店 后边 。'), '{书店:Toko buku} {在:ada} di {后边:belakang} {商店:toko}.'),
         'Tanpa 在 kalimat tidak lengkap. ' + ex(S('医院 在 学校 后边 。'), '{医院:Rumah sakit} {在:ada} di {后边:belakang} {学校:sekolah}.')],
        'Rumus: A 在 B 前边 / 后边 = A di depan / belakang B.')
    o = [S('爸爸 在 商店 里 。'), S('爸爸 里 商店 在 。'), S('爸爸 商店 里 在 。'), S('爸爸 在 里 商店 。')]
    add('“Ayah ada di dalam toko.” dalam bahasa Mandarin adalah …', [x.glyph() for x in o], 0,
        ['Benar. 在 + tempat + {里:里} = di dalam tempat itu. ' + ex(S('爸爸 在 商店 里 。'), '{爸爸:Ayah} {在:ada} di dalam {商店:toko}.'),
         '在 harus di depan tempat, dan 里 sesudah tempat. ' + ex(S('我 在 学校 里 。'), '{我:Aku} {在:ada} di dalam {学校:sekolah}.'),
         'Kata kerja 在 tidak boleh di akhir. ' + ex(S('妈妈 在 家 里 。'), '{妈妈:Ibu} {在:ada} di dalam {家:rumah}.'),
         '里 tidak boleh di depan tempat. ' + ex(S('他 在 医院 里 。'), '{他:Dia} {在:ada} di dalam {医院:rumah sakit}.')],
        'Di dalam: 在 + tempat + 里. Di luar: 在 + 外边.')
    o = [S('书店 在 这儿 。'), S('书店 在 那儿 。'), S('书店 在 哪儿 。'), S('书店 那儿 在 。')]
    add('Kamu menunjuk toko buku yang jauh di seberang jalan: “Toko buku ada di sana.” Mana yang tepat?', [x.glyph() for x in o], 1,
        ['这儿 = di sini (dekat pembicara). ' + ex(S('我 在 这儿 。'), '{我:Aku} {在:ada} di {这儿:sini}.'),
         'Benar. {那儿:那儿} = di sana (jauh dari pembicara). ' + ex(S('书店 在 那儿 。'), '{书店:Toko buku} {在:ada} di {那儿:sana}.'),
         '哪儿 = di mana (kata tanya), bukan jawaban. ' + ex(S('书店 在 哪儿 ？'), '{书店:Toko buku} {在:ada} di {哪儿:mana}?'),
         'Urutan salah: 那儿 harus sesudah 在. ' + ex(S('商店 在 那儿 。'), '{商店:Toko} {在:ada} di {那儿:sana}.')],
        '这儿 = sini, 那儿 = sana, 哪儿 = mana.')
    return dict(t='mcq', title='Pilihan ganda: 在, 哪儿, 去 / 回, arah tempat', instr='Pilih satu jawaban. Pembahasan muncul setelah menjawab.', qs=qs)


def fill_g():
    qs = []
    def add(q, ans, show, e, tip): qs.append(dict(q=q, ans=ans, show=show, e=kw(e), hint='tanpa nada', tip=tip))
    add('我___学校。 (ada di; hanzi atau pinyin)', ['zai', '在'], 'zài (在)', 'Kata kerja {在:在} + tempat. ' + ex(S('我 在 学校 。'), '{我:Aku} {在:ada di} {学校:sekolah}.'), '在 + tempat = berada di.')
    add('你在___？ (di mana; hanzi atau pinyin)', ['nar', '哪儿'], 'nǎr (哪儿)', 'Kata tanya {哪儿:哪儿} ditaruh di tempat jawabannya. ' + ex(S('你 在 哪儿 ？'), '{你:Kamu} {在:ada} di {哪儿:mana}?'), '哪儿 = di mana / ke mana.')
    add('我想___商店。 (pergi ke; hanzi atau pinyin)', ['qu', '去'], 'qù (去)', '想 + {去:去} + tempat. ' + ex(S('我 想 去 商店 。'), '{我:Aku} {想:ingin} {去:pergi} ke {商店:toko}.'), '去 + tempat = pergi ke.')
    add('下班了，我___家。 (pulang ke; hanzi atau pinyin)', ['hui', '回'], 'huí (回)', '{回:回} + 家 = pulang. ' + ex(S('我 回 家 。'), '{我:Aku} {回:pulang} ke {家:rumah}.'), '回家 = pulang.')
    add('书店在电影院___。 (belakang; hanzi atau pinyin tanpa spasi)', ['houbian', '后边', '后面', 'houmian'], 'hòu bian (后边)', '{后边:后边} = belakang. ' + ex(S('书店 在 电影院 后边 。'), '{书店:Toko buku} {在:ada} di {后边:belakang} {电影院:bioskop}.'), '前边 = depan, 后边 = belakang.')
    add('他___在医院。 (tidak; hanzi atau pinyin)', ['bu', '不'], 'bú (不)', '{不:不} + 在 = tidak ada di. ' + ex(S('他 不|bú 在 医院 。'), '{他:Dia} {不:tidak} {在:ada di} {医院:rumah sakit}.'), '不在 = tidak ada di.')
    return dict(t='fill', title='Isian', instr='Ketik jawaban lalu tekan Periksa. Pinyin tanpa nada diterima.', qs=qs)


def writing():
    m = S('你好 ！ 你 在 哪儿 ？ 我 在 学校 。 我 想 去 书店 ， 书店 在 医院 前边 。 我们 去 吧 ！')
    tr = '{你好:Halo}! {你:Kamu} {在:ada} di {哪儿:mana}? {我:Aku} {在:ada di} {学校:sekolah}. {我:Aku} {想:ingin} {去:pergi} ke {书店:toko buku}, {书店:toko buku} {在:ada} di {前边:depan} {医院:rumah sakit}. {我们:Kita} {去:pergi} yuk!'
    prompt = ('Kamu menelepon temanmu untuk mengajak pergi ke suatu tempat. Tulis 3 sampai 6 kalimat sederhana: (1) sapa temanmu dan tanya dia ada di mana dengan 你在哪儿？, (2) bilang kamu ada di mana dengan 我在 + tempat, (3) bilang kamu ingin pergi ke mana dengan 我想去 + tempat, (4) sebut letak tempat itu dengan 前边 / 后边 / 里 / 外边 (mis. 书店在医院前边), dan (5) ajak temanmu dengan 吧. Akhiri dengan tanda baca (。！？). Pakai hanzi, bukan huruf latin.')
    copy = ('Tingkat: HSK 1 (Mandarin, Fase 1)\nKelas: Grammar+Writing 14, Selasa 8 Desember 2026\nSoal: ' + prompt + '\n\nJawaban saya:\n{{ANSWER}}\n\n'
            'Tolong koreksi jawaban saya: tunjukkan setiap kesalahan beserta alasannya, tuliskan versi perbaikannya (hanzi plus pinyin), beri skor per kriteria (isi, pola, kosakata, hanzi dan tanda baca), dan beri 3 catatan prioritas untuk latihan berikutnya.')
    return dict(t='writing', title='Writing: mengajak teman pergi', level='HSK 1: 3 sampai 6 kalimat sederhana', prompt=prompt, placeholder='Contoh awal: 你好！你在哪儿？我在……',
        checks=[dict(label='3 sampai 6 kalimat', kind='sent', min=3, max=6),
                dict(label='Bertanya lokasi dengan 哪儿', kind='re', re='哪儿'),
                dict(label='Memakai 在 + tempat', kind='re', re='在(家|学校|商店|书店|医院|电影院)'),
                dict(label='Memakai 想去 atau 去 + tempat', kind='re', re='(想去|去|回)(家|学校|商店|书店|医院|电影院)'),
                dict(label='Menyebut letak (前边, 后边, 外边, 里)', kind='re', re='前边|后边|外边|里'),
                dict(label='Mengajak dengan 吧', kind='re', re='吧'),
                dict(label='Berakhir dengan tanda baca (。！？)', kind='end')],
        model=m.glyph() + '<br><span class="ir" lang="id">' + m.tr(tr) + '</span><br><span class="ir">' + m.py + '</span>',
        rubric=['Isi (2 poin): menyapa, bertanya lokasi teman, menyebut posisi sendiri, menyebut tujuan, dan mengajak.',
                'Pola (2 poin): 在 + tempat (tidak lupa 在); 去 / 回 + tempat tanpa kata “ke”; 想 sebelum 去; 哪儿 di tempat jawaban; letak ditulis tempat + 前边/后边; 吧 di akhir ajakan.',
                'Kosakata (1 poin): memakai kata dari kelas hari ini (在, 哪儿, 去, 回, 学校, 医院, 商店, 书店, 电影院, 前边, 后边, 里, 外边).'],
        copy=copy)


def build():
    data = {'tabs': [{'id': 'pola', 'label': '1 · Pola', 'blocks': [{'t': 'html', 'html': pola()}]},
                     {'id': 'latihan', 'label': '2 · Latihan', 'blocks': [mcq_g(), fill_g()]},
                     {'id': 'writing', 'label': '3 · Writing', 'blocks': [writing()]}]}
    shell = ROOT + '/grammar-writing-8/2026-12/grammar-writing-8_kamis_3_12_2026.html'
    sub = 'Fase 1, Selasa 8 Desember 2026. Pola utama 在 + tempat, 哪儿, dan 去 / 回 + tempat; pola pendukung 前边, 后边, 里, 外边 (arah letak) dan 想 + 去. Tema tempat dan arah sama dengan Listening 15 dan Vocab 14. Latihan lalu tugas Writing.'
    how = ['Baca tab Pola dulu. Ada bentuk Formal dan Sehari-hari.', 'Kerjakan Latihan (pilihan ganda dan isian). Jawaban salah dibahas lengkap.', 'Tulis di tab Writing, cek mandiri, lalu salin untuk dikoreksi Claude di Project khusus.']
    footer = ('Sumber/acuan: silabus HSK 3.0 (2025), butir grammar HSK 1 (repo krmanik/HSK-3.0, “HSK Grammar/HSK 1.txt”): 介词 在 (引出处所); 疑问代词 哪儿; 指示代词 这儿、那儿; 方位名词 上、下、里、外、前、后 dan 后缀 边; 能愿动词 想. '
              'Ide pembahasan dari daftar topik Mandarin Bean (在 sebagai kata kerja dan preposisi, 吗/呢/吧). 去 dan 回 termasuk kosakata HSK 1 (bukan butir grammar tersendiri). Kata yang dipakai hanya dari kosakata HSK 1, Vocab 14, dan kelas sebelumnya. Kelas dibuat dengan bantuan Claude.')
    shell_data_page(shell, OUT, 'Grammar+Writing 14 · Mandarin HSK 1 · 在, 哪儿, 去 dan Arah Tempat', 'Grammar+Writing 14: Mandarin HSK 1 · 在, 哪儿, 去 dan Arah Tempat', sub, how, footer, data)
    print('ok', OUT)


if __name__ == '__main__':
    os.makedirs(os.path.dirname(OUT), exist_ok=True); build()
