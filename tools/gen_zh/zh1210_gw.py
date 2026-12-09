import sys, os, re, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zhlib
from zhlib import *
import zh1210_s
from zh1210_s import S, disp
ROOT = '/home/claude/vocab-1'
OUT = ROOT + '/grammar-writing-18/2026-12/grammar-writing-18_kamis_10_12_2026.html'
zhlib.LEX.update({'学习': 'xué xí', '请': 'qǐng', '二': 'èr'})
H1 = json.load(open('/tmp/hsk/New HSK (2025)/hsk_all_words.json'))['hsk1']


def head_glyphs(sents, sep=' / '):
    return sep.join(x if isinstance(x, str) else x.glyph() for x in sents)


def fs(s): return s.glyph() + ' (' + s.py + ')'


def art(heads, mean, exs, note):
    e = ''.join('<div class="exl"><div class="zhq">%s</div><div class="gloss" lang="id">%s</div></div>' % (s.glyph(), s.tr(t)) for s, t in exs)
    return '<article class="gp"><h4 class="gph">%s</h4><p class="mean" lang="id">%s</p><div class="exs">%s</div><p class="note" lang="id">%s</p></article>' % (head_glyphs(heads), mean, e, note)


def pola():
    a1 = art([S('我 六 点 起床'), S('现在 几 点 ？')],
        'Pola utama 1: jam dan waktu ditaruh SEBELUM kata kerja. Susunan: Subjek + (bagian hari) + jam + kata kerja. Jam = angka + 点 (diǎn), setengah = 半 (bàn): 六点半 = 06.30. Tanya jam dengan 几点？ (bukan 什么点). Pukul (点) berbeda dari lama waktu (小时, 分钟): pukul ditaruh sebelum kata kerja (我六点起床), lama waktu sesudah kata kerja (我工作三个小时). Bagian hari: 早上 (pagi), 中午 (siang), 下午 (sore), 晚上 (malam).',
        [(S('我 早上 六 点 起床 。'), '{我:Aku} {早上:pagi} jam enam {起床:bangun}.'), (S('爸爸 七 点 半 开车 去 上班 。'), '{爸爸:Ayah} pukul setengah delapan {开车:mengemudi} pergi bekerja.'),
         (S('下午 四 点 下课 。'), '{下午:Sore} pukul empat {下课:kelas selesai}.'), (S('现在 几 点 了 ？'), '{现在:Sekarang} jam berapa?'), (S('我 工作 三 个 小时 。'), '{我:Aku} bekerja tiga {小时:jam}.')],
        'Formal: ' + fs(S('请问 ， 现在 几 点 ？')) + ' = Permisi, sekarang pukul berapa? Sehari-hari: ' + fs(S('现在 几 点 了 ？')) + ' = Sekarang jam berapa nih? Salah umum: 我起床六点 (jam harus di depan kata kerja), 现在什么点 (pakai 几点) dan 我三个小时工作 (lama waktu sesudah kata kerja).')
    a2 = art(['在 + kata kerja', '正在 + kata kerja + 呢'],
        'Pola utama 2: aksi yang sedang berlangsung (butir HSK 1: 进行态 “在/正在 + 动词 (+呢)”). Susunan: Subjek + 在/正在 + kata kerja (+ 呢). 在 = sedang; 正在 lebih menekankan “tepat sekarang”; 呢 di akhir menambah nuansa santai. Tanya: 你在做什么？ Negatif: 没(有) + 在 + kata kerja (我没在看电视). Hati-hati: 在 + tempat (妈妈在家 = ibu ada di rumah) berbeda dengan 在 + kata kerja (妈妈在做饭 = ibu sedang memasak).',
        [(S('你 在 做 什么 ？'), '{你:Kamu} sedang {做:melakukan} apa?'.replace('{做:melakukan}', '{做:membuat}').replace('sedang {做:membuat} apa', 'sedang membuat apa')), (S('我 正在 看 电视 呢 。'), '{我:Aku} {正在:sedang} menonton {电视:televisi}.'),
         (S('儿子 在 玩 电脑 。'), '{儿子:Putraku} sedang main {电脑:komputer}.'), (S('妈妈 在 家 做饭 。'), '{妈妈:Ibu} di rumah {做饭:memasak}.'), (S('我 没 在 看 电视 。'), '{我:Aku} tidak sedang menonton {电视:televisi}.')],
        'Formal: ' + fs(S('他 正在 工作 。')) + ' = Dia sedang bekerja. Sehari-hari: ' + fs(S('他 在 工作 呢 。')) + ' = Dia lagi kerja nih. Salah umum: 我看电视在 (在 harus di depan kata kerja) dan 我不在看电视 (negatif 在 memakai 没).')
    a3 = art([S('开车 去 上班'), S('回 家 吃 饭')],
        'Pola pendukung 1: dua kata kerja berurutan (butir HSK 1: 连动句). Urutan kata kerja mengikuti urutan kejadian atau cara dulu baru tujuan: 开车去上班 (cara: mengemudi, tujuan: bekerja), 坐火车回家 (naik kereta, pulang), 回家吃饭 (pulang, lalu makan). Tidak perlu kata penghubung dan subjeknya hanya satu.',
        [(S('我 开车 去 上班 。'), '{我:Aku} {开车:mengemudi} pergi bekerja.'), (S('我 坐 火车 回 家 。'), '{我:Aku} naik {火车:kereta} pulang ke rumah.'),
         (S('你 回 家 吃 饭 吧 。'), '{你:Kamu} pulanglah untuk makan.'), (S('我们 下午 去 商店 买 东西 。'), '{我们:Kami} {下午:sore} pergi ke toko membeli barang.')],
        'Formal: ' + fs(S('我 坐 火车 去 学校 。')) + ' = Aku naik kereta pergi ke sekolah. Sehari-hari: ' + fs(S('我 坐 火车 去 上课 。')) + ' = Aku naik kereta berangkat kuliah. Salah umum: 我去上班开车 (urutan kejadian terbalik) dan 我坐火车在回家 (jangan menambah 在).')
    a4 = art(['可以 + kata kerja + 吗 ？', 'kata kerja + 一下'],
        'Pola pendukung 2: izin dan “sebentar”. 可以 (kě yǐ) = boleh; 可以…吗？ meminta izin, jawabannya 可以 atau 不可以 (butir HSK 1: 能愿动词 可以). 一下 (yí xià) ditaruh sesudah kata kerja = melakukan sebentar/mencoba, dan melembutkan permintaan: 看一下, 坐一下 (butir HSK 1: 动量补语). Lama waktu yang tepat memakai 小时/分钟: 看半个小时.',
        [(S('我 可以 看 电视 吗 ？'), '{我:Aku} {可以:boleh} menonton {电视:televisi}?'), (S('现在 不 可以 看 电视 。'), '{现在:Sekarang} tidak {可以:boleh} menonton {电视:televisi}.'),
         (S('请 你 看 一下 。'), '{请:Tolong} {你:kamu} lihat {一下:sebentar}.'), (S('请 坐 一下 。'), '{请:Silakan} duduk {一下:sebentar}.')],
        'Formal: ' + fs(S('请问 ， 我 可以 坐 这儿 吗 ？')) + ' = Permisi, bolehkah aku duduk di sini? Sehari-hari: ' + fs(S('我 可以 看 电视 吗 ？')) + ' = Boleh nonton TV? Salah umum: 我看电视可以吗 (可以 di depan kata kerja) dan 看一下半个小时 (一下 = sebentar, tidak dipadukan dengan lama waktu).')
    return ('<h3 lang="id">Pola utama: jam sebelum kata kerja, 在/正在; pola pendukung: 连动句, 可以 dan 一下</h3><p class="instr" lang="id">Tema sama dengan Listening 19 dan Vocab 18 hari ini: rutinitas harian. Butir resmi HSK 1 (silabus 2025, acuan krmanik/HSK-3.0 “HSK Grammar/HSK 1.txt”): 钟点表示法 (点, 半), 疑问代词 几, 进行态 在/正在 + 动词 (+呢), 连动句, 能愿动词 可以, 动量补语 一下. Tiap pola ada pasangan Formal dan Sehari-hari.</p>'
            '<div class="exs" style="gap:12px">' + a1 + a2 + a3 + a4 + '</div>')


def mcq_g():
    qs = []
    def add(q, opts, ans, why, tip): qs.append(dict(q=q, opts=opts, ans=ans, why=[kw(w) for w in why], tip=tip))
    o = [S('我 早上 六 点 起床 。'), S('我 起床 早上 六 点 。'), S('早上 起床 我 六 点 。'), S('我 起床 六 点 早上 。')]
    add('“Aku bangun pukul enam pagi.” dalam bahasa Mandarin adalah …', [x.glyph() for x in o], 0,
        ['Benar. Waktu (早上, 六点) ditaruh SEBELUM kata kerja {起床:起床}. ' + ex(S('我 早上 六 点 起床 。'), '{我:Aku} {早上:pagi} jam enam {起床:bangun}.'),
         'Kata waktu tidak boleh di belakang kata kerja. ' + ex(S('下午 四 点 下课 。'), '{下午:Sore} pukul empat {下课:kelas selesai}.'),
         'Subjek 我 harus di depan, bukan di tengah. ' + ex(S('我 十 点 睡觉 。'), '{我:Aku} pukul sepuluh tidur.'),
         'Jam dan bagian hari di belakang kata kerja salah urutan. ' + ex(S('爸爸 七 点 半 上班 。'), '{爸爸:Ayah} pukul setengah delapan {上班:berangkat kerja}.')],
        'Rumus: Subjek + waktu + kata kerja. Pukul sebelum kata kerja, lama waktu sesudah kata kerja.')
    o = [S('现在 几 点 了 ？'), S('现在 什么 点 ？'), S('现在 几 点 吗 ？'), S('几 点 现在 ？')]
    add('“Sekarang jam berapa?” dalam bahasa Mandarin adalah …', [x.glyph() for x in o], 0,
        ['Benar. 几 + 点 menanyakan pukul berapa. ' + ex(S('现在 几 点 了 ？'), '{现在:Sekarang} jam berapa?'),
         'Pukul ditanyakan dengan 几点, bukan 什么点. ' + ex(S('你 几 点 下班 ？'), '{你:Kamu} jam berapa {下班:pulang kerja}?'),
         'Kalimat dengan kata tanya 几 tidak ditambah 吗. ' + ex(S('你 几 点 起床 ？'), '{你:Kamu} jam berapa {起床:bangun}?'),
         'Susunan biasa: topik/waktu di depan, 几点 di akhir. ' + ex(S('你 几 点 下课 ？'), '{你:Kamu} jam berapa {下课:pulang}?')],
        'Kata tanya (几, 什么, 谁) tidak memakai 吗.')
    o = [S('他 正在 看 电视 。'), S('他 看 正在 电视 。'), S('他 在 家 看 电视 了 。'), S('他 看 电视 在 。')]
    add('“Dia sedang menonton televisi.” dalam bahasa Mandarin adalah …', [x.glyph() for x in o], 0,
        ['Benar. {正在:正在} + kata kerja = sedang. ' + ex(S('他 正在 看 电视 。'), '{他:Dia} {正在:sedang} menonton {电视:televisi}.'),
         '正在 harus di depan kata kerja. ' + ex(S('我 正在 看 电视 呢 。'), '{我:Aku} {正在:sedang} menonton {电视:televisi}.'),
         '在家看电视了 adalah kalimat benar tetapi maknanya “sudah menonton / berubah keadaan”, bukan “sedang”. ' + ex(S('他 在 家 看 电视 。'), '{他:Dia} di rumah menonton {电视:televisi}.'),
         '在 tidak boleh di akhir kalimat. ' + ex(S('儿子 在 玩 电脑 。'), '{儿子:Putraku} sedang main {电脑:komputer}.')],
        '在/正在 selalu sebelum kata kerja; 了 di akhir menandakan sudah/berubah.')
    o = [S('我 在 吃 饭 呢 。'), S('我 在 家 。'), S('我 想 吃 饭 。'), S('我 吃 了 饭 。')]
    add('Temanmu menelepon: 你在做什么？ (Kamu sedang apa?). Jawaban “Aku sedang makan.” adalah …', [x.glyph() for x in o], 0,
        ['Benar. 在 + 吃饭 + 呢 menjawab “sedang apa”. ' + ex(S('我 在 吃 饭 呢 。'), '{我:Aku} sedang makan.'),
         '在家 (di rumah) menjawab pertanyaan tempat, bukan kegiatan. ' + ex(S('妈妈 在 家 做饭 。'), '{妈妈:Ibu} di rumah {做饭:memasak}.'),
         '想吃饭 = ingin makan; itu keinginan, bukan yang sedang dilakukan. ' + ex(S('我 想 看 电视 。'), '{我:Aku} ingin menonton {电视:televisi}.'),
         '吃了饭 = sudah makan; aksi sudah selesai, bukan sedang berlangsung. ' + ex(S('我 吃 了 午饭 。'), '{我:Aku} sudah makan {午饭:makan siang}.')],
        'Jawaban 你在做什么？ memakai 在 / 正在 + kata kerja (+呢).')
    o = [S('爸爸 开车 去 上班 。'), S('爸爸 去 上班 开车 。'), S('爸爸 开车 上班 去 。'), S('爸爸 去 开车 上班 。')]
    add('“Ayah mengemudi pergi bekerja.” dalam bahasa Mandarin adalah …', [x.glyph() for x in o], 0,
        ['Benar. Cara ({开车:开车}) dulu, lalu tujuan (去上班). ' + ex(S('爸爸 开车 去 上班 。'), '{爸爸:Ayah} {开车:mengemudi} pergi bekerja.'),
         'Urutan kata kerja terbalik: cara/tahap awal harus lebih dulu. ' + ex(S('我 坐 火车 回 家 。'), '{我:Aku} naik {火车:kereta} pulang ke rumah.'),
         '去 harus di depan tujuan: 去上班, bukan 上班去. ' + ex(S('我 去 学校 。'), 'Aku pergi ke sekolah.'),
         '去开车上班 berarti “pergi (ke tempat mobil) lalu mengemudi bekerja”, bukan “mengemudi pergi bekerja”. ' + ex(S('我们 去 商店 买 东西 。'), '{我们:Kami} pergi ke toko membeli barang.')],
        '连动句: cara + tujuan atau tahap 1 + tahap 2, urutan kejadian.')
    o = [S('我 坐 火车 回 家 。'), S('我 回 家 坐 火车 。'), S('我 火车 坐 回 家 。'), S('我 开 火车 回 家 。')]
    add('“Aku naik kereta pulang ke rumah.” dalam bahasa Mandarin adalah …', [x.glyph() for x in o], 0,
        ['Benar. 坐 + {火车:火车} + 回家. ' + ex(S('我 坐 火车 回 家 。'), '{我:Aku} naik {火车:kereta} pulang ke rumah.'),
         '回家坐火车 berarti “pulang dulu, lalu naik kereta”; urutannya berbeda. ' + ex(S('你 回 家 吃 饭 吧 。'), '{你:Kamu} pulanglah untuk makan.'),
         'Kata kerja 坐 harus di depan bendanya (坐火车), bukan sesudahnya. ' + ex(S('我 坐 出租车 去 学校 。'), 'Aku naik taksi ke sekolah.'),
         '开火车 = mengemudikan kereta (sebagai masinis); penumpang memakai 坐. ' + ex(S('爸爸 开车 去 上班 。'), '{爸爸:Ayah} {开车:mengemudi} pergi bekerja.')],
        '坐 + kendaraan = naik sebagai penumpang; 开 + kendaraan = mengemudikan.')
    o = [S('我 可以 看 电视 吗 ？'), S('可以 我 看 电视 吗 ？'), S('我 可以 看 电视 。'), S('我 看 电视 吗 可以 ？')]
    add('“Bolehkah aku menonton televisi?” dalam bahasa Mandarin adalah …', [x.glyph() for x in o], 0,
        ['Benar. 我 + {可以:可以} + kata kerja + 吗. ' + ex(S('我 可以 看 电视 吗 ？'), '{我:Aku} {可以:boleh} menonton {电视:televisi}?'),
         '可以 harus di depan kata kerja, sesudah subjek. ' + ex(S('现在 不 可以 看 电视 。'), '{现在:Sekarang} tidak {可以:boleh} menonton {电视:televisi}.'),
         'Tanpa 吗 dan dengan tanda titik, ini pernyataan (“aku boleh menonton”), bukan pertanyaan. ' + ex(S('你 可以 看 电视 。'), '{你:Kamu} {可以:boleh} menonton {电视:televisi}.'),
         '吗 ditaruh di akhir kalimat dan hanya sekali. ' + ex(S('你 想 看 电视 吗 ？'), '{你:Kamu} mau menonton {电视:televisi}?')],
        '可以…吗？ meminta izin; jawab 可以 / 不可以.')
    o = [S('请 你 看 一下 。'), S('请 你 一下 看 。'), S('请 你 看 半 个 小时 。'), S('请 一下 你 看 。')]
    add('“Tolong lihat sebentar.” dalam bahasa Mandarin adalah …', [x.glyph() for x in o], 0,
        ['Benar. Kata kerja + {一下:一下} = sebentar. ' + ex(S('请 你 看 一下 。'), '{请:Tolong} {你:kamu} lihat {一下:sebentar}.'),
         '一下 harus di belakang kata kerja. ' + ex(S('请 坐 一下 。'), '{请:Silakan} duduk {一下:sebentar}.'),
         '看半个小时 = melihat selama setengah jam: lama waktu yang tepat, bukan “sebentar”. ' + ex(S('我 想 看 半 个 小时 。'), 'Aku mau melihat setengah jam.'),
         '一下 tidak boleh di depan subjek atau kata kerja. ' + ex(S('请 你 坐 一下 。'), '{请:Tolong} {你:kamu} duduk {一下:sebentar}.')],
        '看一下 / 坐一下 / 听一下: kata kerja + 一下 = melakukan sebentar, lebih sopan.')
    o = [S('我 工作 三 个 小时 。'), S('我 工作 三 点 。'), S('我 三 个 小时 工作 。'), S('我 工作 三 个 点 。')]
    add('“Aku bekerja tiga jam.” dalam bahasa Mandarin adalah …', [x.glyph() for x in o], 0,
        ['Benar. Lama waktu ({小时:小时}) ditaruh SESUDAH kata kerja. ' + ex(S('我 工作 三 个 小时 。'), '{我:Aku} bekerja tiga {小时:jam}.'),
         '三点 = pukul tiga (titik waktu), bukan lama waktu. ' + ex(S('我 三 点 下班 。'), '{我:Aku} pukul tiga {下班:pulang kerja}.'),
         'Lama waktu tidak ditaruh sebelum kata kerja. ' + ex(S('火车 要 三 个 小时 。'), '{火车:Kereta} memerlukan tiga {小时:jam}.'),
         '点 (pukul) tidak memakai 个 dan bukan satuan lama waktu. ' + ex(S('现在 六 点 。'), 'Sekarang pukul enam.')],
        'Pukul: sebelum kata kerja (六点起床). Lama: sesudah kata kerja (工作三个小时).')
    o = [S('我 没 在 看 电视 。'), S('我 不 在 看 电视 。'), S('我 在 没 看 电视 。'), S('我 没 看 电视 了 。')]
    add('“Aku tidak sedang menonton televisi.” dalam bahasa Mandarin adalah …', [x.glyph() for x in o], 0,
        ['Benar. Negatif “sedang” memakai 没 (在) + kata kerja. ' + ex(S('我 没 在 看 电视 。'), '{我:Aku} tidak sedang menonton {电视:televisi}.'),
         '不 + 在 + kata kerja tidak lazim untuk menegasikan “sedang”; 不在 lebih sering berarti “tidak berada (di tempat)”. ' + ex(S('妈妈 不 在 家 。'), '{妈妈:Ibu} tidak ada di rumah.'),
         '没 harus di depan 在, bukan di tengah. ' + ex(S('我 没 在 玩 电脑 。'), 'Aku tidak sedang main {电脑:komputer}.'),
         '没…了 mengubah arti (“sudah tidak …”/perubahan), bukan “tidak sedang”. ' + ex(S('我 没 看 电视 。'), 'Aku tidak menonton {电视:televisi}.')],
        '没 (在) + kata kerja = tidak sedang melakukan; 不在 + tempat = tidak berada di tempat.')
    return dict(t='mcq', title='Pilihan ganda: jam, 在/正在, 连动句, 可以 dan 一下', instr='Pilih satu jawaban. Pembahasan muncul setelah menjawab.', qs=qs)


def fill_g():
    qs = []
    def add(q, ans, show, e, hint, tip): qs.append(dict(q=q, ans=ans, show=show, e=kw(e), hint=hint, tip=tip))
    add('现在___点了？ (berapa; hanzi atau pinyin)', ['ji', '几'], 'jǐ (几)', '几 + 点 = pukul berapa. ' + ex(S('现在 几 点 了 ？'), '{现在:Sekarang} jam berapa?'), 'tanpa nada', '几 untuk bilangan/jam kecil; tanpa 吗.')
    add('他___看电视。 (sedang; hanzi atau pinyin)', ['zhengzai', '正在', 'zai', '在'], 'zhèng zài (正在) atau zài (在)', '{正在:正在} + kata kerja = sedang. ' + ex(S('他 正在 看 电视 。'), '{他:Dia} {正在:sedang} menonton {电视:televisi}.'), 'tanpa nada', '在 dan 正在 sama-sama benar; 正在 lebih menekankan “tepat sekarang”.')
    add('我坐火车___家。 (pulang; hanzi atau pinyin)', ['hui', '回'], 'huí (回)', '回 + 家 = pulang ke rumah. ' + ex(S('我 坐 火车 回 家 。'), '{我:Aku} naik {火车:kereta} pulang ke rumah.'), 'tanpa nada', '坐火车回家: dua kata kerja berurutan.')
    add('我可以看电视___？ (partikel tanya; hanzi atau pinyin)', ['ma', '吗'], 'ma (吗)', '吗 di akhir kalimat membuat pertanyaan ya/tidak. ' + ex(S('我 可以 看 电视 吗 ？'), '{我:Aku} {可以:boleh} menonton {电视:televisi}?'), 'tanpa nada', '可以…吗？ = bolehkah …?')
    add('请你看___。 (sebentar; hanzi atau pinyin)', ['yixia', '一下', 'yi xia'], 'yí xià (一下)', 'Kata kerja + {一下:一下} = sebentar. ' + ex(S('请 你 看 一下 。'), '{请:Tolong} {你:kamu} lihat {一下:sebentar}.'), 'tanpa nada, spasi boleh', '一 sebelum 下 (nada 4) dibaca yí.')
    add('我六点___。 (bangun tidur; hanzi atau pinyin)', ['qichuang', '起床'], 'qǐ chuáng (起床)', '{起床:起床} = bangun tidur. ' + ex(S('我 早上 六 点 起床 。'), '{我:Aku} {早上:pagi} jam enam {起床:bangun}.'), 'tanpa nada, spasi boleh', 'Jam di depan kata kerja: 六点起床.')
    return dict(t='fill', title='Isian', instr='Ketik jawaban lalu tekan Periksa. Pinyin tanpa nada diterima.', qs=qs)


def writing():
    m = S('我 早上 六 点 半 起床 。 我 坐 火车 去 上班 。 中午 我 在 公司 吃 午饭 。 现在 我 正在 做饭 ， 你 可以 来 吃 饭 吗 ？')
    tr = '{我:Aku} {早上:pagi} pukul setengah tujuh {起床:bangun}. {我:Aku} naik {火车:kereta} pergi bekerja. {中午:Siang hari} {我:aku} makan {午饭:makan siang} di perusahaan. {现在:Sekarang} {我:aku} {正在:sedang} {做饭:memasak}, apakah kamu {可以:boleh} datang makan?'
    prompt = ('Kamu bercerita kepada temanmu tentang harimu. Tulis 3 sampai 6 kalimat sederhana: (1) jam berapa kamu bangun (我…点起床), (2) bagaimana kamu pergi ke sekolah atau kantor memakai dua kata kerja berurutan (我坐火车去…, 我开车去…), (3) apa yang sedang kamu lakukan sekarang (在 atau 正在 + kata kerja), dan (4) tutup dengan pertanyaan 可以…吗？ atau ajakan 吧. Pakai kata hari ini bila bisa (起床, 上班, 下班, 做饭, 火车, 电视, 小时).')
    copy = ('Tingkat: HSK 1 (Mandarin, Fase 1)\nKelas: Grammar+Writing 18, Kamis 10 Desember 2026\nSoal: ' + prompt + '\n\nJawaban saya:\n{{ANSWER}}\n\n'
            'Tolong koreksi jawaban saya: tunjukkan setiap kesalahan beserta alasannya, tuliskan versi perbaikannya (hanzi plus pinyin), beri skor per kriteria (isi, pola, kosakata, hanzi dan tanda baca), dan beri 3 catatan prioritas untuk latihan berikutnya.')
    return dict(t='writing', title='Writing: ceritakan hari ini kepada teman', level='HSK 1: 3 sampai 6 kalimat sederhana', prompt=prompt, placeholder='Contoh awal: 我早上六点起床。我坐火车去……',
        checks=[dict(label='3 sampai 6 kalimat', kind='sent', min=3, max=6),
                dict(label='Menyebut jam dengan 点 (mis. 六点)', kind='re', re='点'),
                dict(label='Memakai 起床 atau kata kegiatan hari ini', kind='re', re='起床|上班|下班|做饭|读书|下课|上学|睡觉'),
                dict(label='Dua kata kerja berurutan (坐/开车 … 去/回)', kind='re', re='(坐|开车).{0,8}(去|回)|回家.{0,4}[吃做看]'),
                dict(label='Memakai 在 atau 正在 + kata kerja', kind='re', re='(正在|在).{0,4}[吃做看读玩听写工作]'),
                dict(label='Menutup dengan 可以…吗 atau 吧', kind='re', re='可以|吧'),
                dict(label='Berakhir dengan tanda baca (。！？)', kind='end')],
        model=m.glyph() + '<br><span class="ir" lang="id">' + m.tr(tr) + '</span><br><span class="ir">' + m.py + '</span>',
        rubric=['Isi (2 poin): jam bangun, cara pergi, kegiatan yang sedang dilakukan, dan penutup berupa pertanyaan izin atau ajakan.',
                'Pola (2 poin): jam dan waktu sebelum kata kerja; 坐/开车 + 去/回 dalam urutan benar; 在/正在 di depan kata kerja; 可以…吗 dengan 吗 di akhir.',
                'Kosakata (1 poin): memakai kata dari kelas hari ini (起床, 上班, 下班, 做饭, 读书, 开车, 电视, 电脑, 时间, 小时, 分钟, 火车).'],
        copy=copy)


# ---------- 5 soal: buat kalimat dari vocab hari ini ----------
KAL = [
 dict(hz='读书', py='dú shū', ar='belajar; membaca buku', cls='kata kerja', ctx='Ceritakan kegiatanmu di malam hari: kamu belajar di rumah.', re='读书', minc=5,
      model=S('我 晚上 在 家 读书 。'), tr='{我:Aku} {晚上:malam} di rumah {读书:belajar}.',
      note='读书 = belajar/membaca; waktu (晚上) dan tempat (在家) ditaruh sebelum kata kerja.', err='我 读书 在 家 晚上 (waktu dan tempat harus di depan kata kerja: 我晚上在家读书).'),
 dict(hz='电脑', py='diàn nǎo', ar='komputer', cls='kata benda', ctx='Katakan bahwa temanmu sedang bermain komputer sekarang.', re='电脑', minc=5,
      model=S('他 正在 玩 电脑 。'), tr='{他:Dia} {正在:sedang} main {电脑:komputer}.',
      note='电脑 = komputer; “sedang” = 在/正在 + kata kerja (玩 + 电脑).', err='他 玩 电脑 正在 (正在 harus di depan kata kerja: 他正在玩电脑).'),
 dict(hz='分钟', py='fēn zhōng', ar='menit', cls='kata benda (satuan waktu)', ctx='Katakan berapa lama kamu belajar tadi malam.', re='分钟', minc=5,
      model=S('我 学习 二 十 分钟 。'), tr='{我:Aku} belajar dua puluh {分钟:menit}.',
      note='Angka + 分钟 tanpa 个; lama waktu ditaruh sesudah kata kerja.', err='我 二 十 分钟 学习 (lama waktu harus sesudah kata kerja: 我学习二十分钟).'),
 dict(hz='没事', py='méi shì', ar='tidak apa-apa', cls='ungkapan', ctx='Temanmu minta maaf karena datang terlambat. Jawablah dengan santai.', re='没事', minc=4,
      model=S('没事 ， 请 坐 吧 。'), tr='{没事:Tidak apa-apa}, silakan duduk.',
      note='没事 = jawaban santai atas permintaan maaf; versi formal 没关系. Boleh dilanjutkan ajakan dengan 吧.', err='我 没事 了 对不起 (urutan salah: yang minta maaf 对不起, yang menjawab 没事).'),
 dict(hz='下课', py='xià kè', ar='pulang sekolah; kelas selesai', cls='kata kerja', ctx='Katakan jam berapa kelasmu selesai hari ini.', re='下课', minc=6,
      model=S('我们 下午 四 点 下课 。'), tr='{我们:Kami} {下午:sore} pukul empat {下课:kelas selesai}.',
      note='Bagian hari + jam ditaruh sebelum 下课; lawan katanya 上课 (kelas mulai).', err='我们 下课 四 点 (jam harus di depan kata kerja: 我们四点下课).'),
]


def kalimat():
    items = []
    plain = ''
    for i, k in enumerate(KAL, 1):
        wh = word(k['hz'], k['py']).glyph()
        try:
            trh = k['model'].tr(k['tr'])
        except KeyError:
            trh = re.sub(r'\{([^:{}]+):([^{}]+)\}', r'\2', k['tr'])
        items.append(dict(hz=k['hz'], wh=wh + ' <span class="hw w%d"><b>%s</b></span> · <span lang="id">%s</span> <span class="ir" lang="id">(%s)</span>' % (word(k['hz']).toks[0]['col'], disp(k['py']), k['ar'], k['cls']),
                          ctx=k['ctx'], re=k['re'], minc=k['minc'],
                          model=k['model'].glyph() + '<br><span class="ir">%s</span><br><span class="ir" lang="id">%s</span>' % (k['model'].py, trh),
                          note=k['note'], err=k['err'], plain='%s (%s, %s)' % (k['hz'], disp(k['py']), k['ar'])))
    allowed = ''.join(sorted(set(''.join(H1))))
    head = ('Tingkat: HSK 1 (Mandarin, Fase 1)\nKelas: Grammar+Writing 18, Kamis 10 Desember 2026 (tema Rutinitas Harian)\n'
            'Latihan: buat SATU kalimat HSK 1 dalam bahasa Mandarin untuk tiap kata vocab hari ini (boleh memakai pola grammar hari ini).\n')
    tail = ('\nTolong koreksi tiap kalimat saya: tunjukkan kesalahan beserta alasannya, tuliskan versi perbaikannya (hanzi plus pinyin), beri skor per kriteria (kata target dipakai dengan tepat, pola/urutan kata, kosakata HSK 1, hanzi dan tanda baca), '
            'lalu beri 3 catatan prioritas untuk latihan berikutnya.')
    return dict(t='kalimat', title='Buat kalimat dari vocab hari ini', level='HSK 1: 5 kalimat, satu kata per soal',
                intro='Tulis SATU kalimat bahasa Mandarin yang memakai kata target di tiap soal. Boleh juga memakai pola grammar hari ini (jam sebelum kata kerja, 在/正在, dua kata kerja berurutan, 可以, 一下). Cek mandiri hanya berupa centang per kriteria karena kalimat bebas tidak bisa dinilai benar/salah mutlak; hasil lengkapnya dikoreksi Claude lewat tombol salin di bawah.',
                items=items, allowed=allowed, copy_head=head, copy_tail=tail)


KALIMAT_JS = r"""
function kalimat(card,b){
  card.innerHTML='';
  card.appendChild(el('h3',null,b.title));
  card.appendChild(el('div','blk','<p class="pill">Tingkat</p><p>'+b.level+'</p>'));
  card.appendChild(el('p','sub',b.intro));
  var tas=[];
  b.items.forEach(function(it,i){
    var box=el('div','blk','');box.style.marginTop='14px';
    box.appendChild(el('p','pill','Soal '+(i+1)+' dari '+b.items.length));
    box.appendChild(el('div',null,'<div class="zhq">'+it.wh+'</div><p class="sub" lang="id">Konteks: '+it.ctx+'</p>'));
    var ta=el('textarea','wr');ta.setAttribute('aria-label','Kalimatmu '+(i+1));ta.placeholder='Tulis satu kalimat dengan '+it.hz+'...';ta.rows=2;box.appendChild(ta);tas.push(ta);
    var cnt=el('p','sub','');box.appendChild(cnt);
    var labels=['Memakai kata target '+it.hz,'Kalimat lengkap (minimal '+it.minc+' karakter hanzi)','Diakhiri tanda baca (。！？)','Tanpa huruf latin atau spasi kosong (tulis dengan hanzi)','Hanya memakai hanzi yang sudah diajarkan (peringatan lembut)'];
    var ul=el('ul','ck');labels.forEach(function(l){ul.appendChild(el('li',null,l))});box.appendChild(ul);
    function run(){
      var t=ta.value;var hz=t.match(/[一-鿿]/g)||[];cnt.textContent=hz.length+' karakter hanzi';
      var unk=hz.filter(function(c,j){return b.allowed.indexOf(c)<0&&hz.indexOf(c)===j});
      var res=[new RegExp(it.re).test(t),hz.length>=it.minc,/[。！？]\s*$/.test(t.trim()),!/[A-Za-z]/.test(t)&&!/^\s*$/.test(t),unk.length===0];
      res.forEach(function(ok,k){var li=ul.children[k];li.className=t.trim()?(ok?'ok':'no'):'';});
      ul.children[4].textContent=labels[4]+(unk.length&&t.trim()?': di luar daftar HSK 1 → '+unk.join(' '):'');
    }
    ta.addEventListener('input',run);run();
    var det=el('details','det','<summary>Contoh kalimat model, catatan, dan kesalahan umum</summary><div class="mdl" style="margin-top:8px">'+it.model+'</div><div class="blk" style="margin-top:8px"><p class="pill">Catatan pemakaian</p><p>'+it.note+'</p></div><div class="blk" style="margin-top:8px"><p class="pill">Kesalahan umum</p><p>'+it.err+'</p></div>');
    box.appendChild(det);card.appendChild(box);
  });
  card.appendChild(el('div','summary','<b>Koreksi oleh Claude.</b> Halaman ini tidak bisa mengoreksi kalimat bebas, dan skor kelas tidak dihitung dari soal ini. Tekan tombol di bawah, lalu tempel hasilnya di Project khusus (mis. “Koreksi Writing”) di aplikasi Claude.'));
  var cb=el('button','btn','Salin untuk dikoreksi Claude');cb.type='button';
  var msg=el('p','sub','');msg.setAttribute('aria-live','polite');
  cb.addEventListener('click',function(){
    var txt=b.copy_head+'\n';
    b.items.forEach(function(it,i){txt+=(i+1)+'. Kata target: '+it.plain+'\n   Konteks: '+it.ctx+'\n   Kalimat saya: '+(tas[i].value.trim()||'(belum ditulis)')+'\n'});
    txt+=b.copy_tail;
    function ok(){msg.textContent='Tersalin. Tempel di Project koreksi Writing.'}
    function fb(){var t=el('textarea');t.value=txt;t.style.position='fixed';t.style.opacity='0';document.body.appendChild(t);t.select();try{document.execCommand('copy');ok()}catch(e){msg.textContent='Gagal menyalin. Blok teksnya manual.'}document.body.removeChild(t)}
    if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(txt).then(ok,fb)}else{fb()}
  });
  card.appendChild(cb);card.appendChild(msg);
}
"""


def build():
    data = {'tabs': [{'id': 'pola', 'label': '1 · Pola', 'blocks': [{'t': 'html', 'html': pola()}]},
                     {'id': 'latihan', 'label': '2 · Latihan', 'blocks': [mcq_g(), fill_g()]},
                     {'id': 'writing', 'label': '3 · Writing', 'blocks': [writing()]},
                     {'id': 'kalimat', 'label': '4 · Kalimat Vocab', 'blocks': [kalimat()]}]}
    shell = ROOT + '/grammar-writing-8/2026-12/grammar-writing-8_kamis_3_12_2026.html'
    sub = 'Fase 1, Kamis 10 Desember 2026. Pola utama jam dan waktu sebelum kata kerja (点, 半, 几点) dan 在/正在 + kata kerja; pola pendukung 连动句 (开车去上班), 可以 dan 一下. Tema rutinitas harian sama dengan Listening 19 dan Vocab 18. Latihan, tugas Writing, lalu 5 soal membuat kalimat dari vocab hari ini.'
    how = ['Baca tab Pola dulu. Ada bentuk Formal dan Sehari-hari.', 'Kerjakan Latihan (pilihan ganda dan isian). Jawaban salah dibahas lengkap.', 'Tulis di tab Writing dan tab Kalimat Vocab, cek mandiri, lalu salin untuk dikoreksi Claude di Project khusus.']
    footer = ('Sumber/acuan: silabus HSK 3.0 (2025), butir grammar HSK 1 (repo krmanik/HSK-3.0, “HSK Grammar/HSK 1.txt”): 钟点表示法 点/半; 疑问代词 几; 进行态 在/正在 + 动词 (+呢); 连动句; 能愿动词 可以; 动量补语 一下. '
              'Penjelasan dan contoh ditulis sendiri. Kata yang dipakai hanya dari kosakata HSK 1, Vocab 18, dan kelas sebelumnya. Kelas dibuat dengan bantuan Claude.')
    shell_data_page(shell, OUT, 'Grammar+Writing 18 · Mandarin HSK 1 · Jam, 在/正在, 连动句, 可以 dan 一下', 'Grammar+Writing 18: Mandarin HSK 1 · Jam, 在/正在, 连动句, 可以 dan 一下', sub, how, footer, data)
    s = open(OUT, encoding='utf-8').read()
    a = "var tabs=D.tabs;"
    assert a in s
    s = s.replace(a, KALIMAT_JS + a, 1)
    b = "else if(b.t==='writing')writing(card,b);"
    assert b in s
    s = s.replace(b, b + "else if(b.t==='kalimat')kalimat(card,b);", 1)
    open(OUT, 'w', encoding='utf-8').write(s)
    print('ok', OUT, len(s))


if __name__ == '__main__':
    os.makedirs(os.path.dirname(OUT), exist_ok=True); build()
