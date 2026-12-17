import sys, os, re, json, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zhlib
from zhlib import *
import zh1214_gw as OLD  # pakai ulang JS Kalimat Vocab dan helper
import zh1218_gw_s
from zh1218_gw_s import S, disp
ROOT = '/home/claude/vocab-1'
OUT = ROOT + '/grammar-writing-30/2026-12/grammar-writing-30_jumat_18_12_2026.html'
H1 = json.load(open('/tmp/hsk/New HSK (2025)/hsk_all_words.json'))['hsk1']
KALIMAT_JS = OLD.KALIMAT_JS


def head_glyphs(sents, sep=' / '):
    return sep.join(x if isinstance(x, str) else x.glyph() for x in sents)


def fs(s): return s.glyph() + ' (' + s.py + ')'


def art(heads, mean, exs, note):
    e = ''.join('<div class="exl"><div class="zhq">%s</div><div class="gloss" lang="id">%s</div></div>' % (s.glyph(), s.tr(t)) for s, t in exs)
    return '<article class="gp"><h4 class="gph">%s</h4><p class="mean" lang="id">%s</p><div class="exs">%s</div><p class="note" lang="id">%s</p></article>' % (head_glyphs(heads), mean, e, note)


# contoh yang dipakai ulang: nama -> (kalimat, terjemahan berkunci)
EX = {
 'K1': ('我们 上午 八 点 上课 。', '{我们:Kami} {上午:pagi} {八:delapan} {点:pukul} {上课:mulai kelas}.'),
 'K2': ('我们 十 二 点 下课 。', '{我们:Kami} {十:sepuluh} {二:dua} {点:pukul} {下课:kelas selesai}.'),
 'K3': ('老师 正在 上课 。', '{老师:Guru} {正在:sedang} {上课:mengajar di kelas}.'),
 'K4': ('我们 在 教室 上课 。', '{我们:Kami} {在:di} {教室:ruang kelas} {上课:belajar}.'),
 'K5': ('今天 没有 汉语 课 。', '{今天:Hari ini} {没有:tidak ada} {汉语:bahasa Mandarin} {课:pelajaran}.'),
 'D1': ('我 问 老师 一 个 问题 。', '{我:Aku} {问:bertanya pada} {老师:guru} satu {问题:pertanyaan}.'),
 'D2': ('老师 给 我 一 本 书 。', '{老师:Guru} {给:memberi} {我:aku} satu {书:buku}.'),
 'D3': ('同学 问 我 一 个 问题 。', '{同学:Temanku} {问:bertanya pada} {我:aku} satu {问题:pertanyaan}.'),
 'D4': ('老师 问 我们 一 个 问题 。', '{老师:Guru} {问:bertanya pada} {我们:kami} satu {问题:pertanyaan}.'),
 'D5': ('我 想 问 老师 一 个 问题 。', '{我:Aku} {想:ingin} {问:bertanya pada} {老师:guru} satu {问题:pertanyaan}.'),
 'M1': ('你们 都 会 写 汉字 吗 ？', '{你们:Kalian} {都:semuanya} {会:bisa} {写:menulis} {汉字:hanzi} kah?'),
 'M2': ('她们 都 在 教室 。', '{她们:Mereka} {都:semuanya} {在:ada di} {教室:ruang kelas}.'),
 'M3': ('大家 都 有 书 。', '{大家:Semuanya} {都:semua} {有:punya} {书:buku}.'),
 'M4': ('我们 和 他们 都 是 同学 。', '{我们:Kami} {和:dan} {他们:mereka} {都:semuanya} {是:adalah} {同学:teman sekelas}.'),
 'M5': ('大家 好 ！ 请 坐 。', '{大家:Semuanya}, {好:halo}! {请:Silakan} {坐:duduk}.'),
 'M6': ('我们 都 不 是 学生 。', '{我们:Kami} {都:semuanya} {不:bukan} {是:adalah} {学生:pelajar}.'),
 'W1': ('你 想 学 哪个 汉字 ？', '{你:Kamu} {想:ingin} {学:mempelajari} {哪个:yang mana} {汉字:hanzi}?'),
 'W2': ('哪些 学生 在 教室 里 ？', '{哪些:Pelajar mana saja} {学生:}{在:yang ada di} {教室:kelas}?'.replace('{学生:}', '')),
 'W3': ('这个 是 我 的 书 ， 那个 是 你 的 书 。', '{这个:Yang ini} {是:adalah} {我:aku} punya {书:buku}, yang itu adalah {你:kamu} punya buku.'),
 'W4': ('有些 学生 会 写 汉字 。', '{有些:Sebagian} {学生:pelajar} {会:bisa} {写:menulis} {汉字:hanzi}.'),
 'W5': ('那些 是 我 的 书 。', '{那些:Yang itu} {是:adalah} {我:aku} punya {书:buku}.'),
 'H1': ('这个 汉字 怎么 写 ？', '{这个:Ini} {汉字:hanzi} {怎么:bagaimana} {写:menulis}?'),
 'H2': ('你 会 读 这个 汉字 吗 ？', '{你:Kamu} {会:bisa} {读:membaca} {这个:ini} {汉字:hanzi} kah?'),
 'H3': ('我 可以 问 一下 吗 ？', '{我:Aku} {可以:boleh} {问:bertanya} {一下:sebentar} kah?'),
 'H4': ('请 您 再 说 一下 。', '{请:Mohon} {您:Anda} {再:lagi} {说:ucapkan} {一下:sebentar}.'),
 'H5': ('我 想 学 写 汉字 。', '{我:Aku} {想:ingin} {学:belajar} {写:menulis} {汉字:hanzi}.'),
}


def E(k):
    s, t = EX[k]
    return ex(S(s), t)


def EXL(*ks):
    return [(S(EX[k][0]), EX[k][1]) for k in ks]


def pola():
    a1 = art([S('我们 八 点 上课'), S('十 二 点 下课')],
        'Pola utama 1: 上课 dan 下课 adalah kata kerja terpisah (离合词; butir HSK 1: 看病, 睡觉, 说话, 上课, 下课, 上班, 下班, 生病). 上课 (shàng kè) = masuk kelas / mulai pelajaran; 下课 (xià kè) = kelas selesai. Kata waktu ditaruh SEBELUM kata kerja: 我们上午八点上课. Tempat dengan 在 juga sebelum kata kerja: 我们在教室上课. 正在 (zhèng zài, butir HSK 1: 时间副词) = sedang: 老师正在上课. Karena 课 sudah “objek” di dalam kata, 上课 tidak diikuti objek lagi: salah 上课汉语; yang benar 上汉语课 (naik kelas bahasa Mandarin) atau 学汉语. Negasi “tidak ada pelajaran”: 没有课 (有字句).',
        EXL('K1', 'K2', 'K3', 'K4', 'K5'),
        'Formal: ' + fs(S('请问 ， 今天 几 点 上课 ？')) + ' = Permisi, hari ini pukul berapa kelas mulai? Sehari-hari: ' + fs(S('今天 几 点 上课 ？')) + ' = Hari ini kelas jam berapa? Salah umum: 我们上课八点 (kata waktu sebelum kata kerja: 我们八点上课) dan 上课汉语 (objek tidak boleh sesudah 上课: 上汉语课).')
    a2 = art([S('我 问 老师 一 个 问题'), S('老师 给 我 一 本 书')],
        'Pola utama 2: kalimat dua objek (双宾语句; butir HSK 1: 主语 + 动词 + 宾语1 + 宾语2). Beberapa kata kerja mengambil DUA objek berurutan: orang dulu, baru hal atau benda. 问 (wèn) + guru + pertanyaan: 我问老师一个问题 = aku bertanya pada guru satu pertanyaan. 给 (gěi) + penerima + benda: 老师给我一本书 = guru memberiku sebuah buku. Penerima (orang) SELALU di depan, tidak boleh dibalik. Ini berbeda dari 给 pada kelas telepon (给 + orang + 打电话), di mana 给 berarti “kepada” dan kata kerja utamanya 打电话 datang sesudah; di sini 给 sendiri adalah kata kerjanya. Untuk meminta izin, taruh 想 atau 可以 sebelum kata kerja: 我想问老师一个问题.',
        EXL('D1', 'D2', 'D3', 'D4', 'D5'),
        'Formal: ' + fs(S('老师 ， 我 可以 问 您 一 个 问题 吗 ？')) + ' = Guru, bolehkah saya mengajukan satu pertanyaan kepada Anda? Sehari-hari: ' + fs(S('我 问 你 一 个 问题 ， 好 吗 ？')) + ' = Aku tanya satu hal ya? Salah umum: 我问一个问题老师 (orang dulu: 我问老师一个问题) dan 老师给一本书我 (老师给我一本书).')
    a3 = art([S('你们 都 是 学生'), S('大家 好')],
        'Pola utama 3: akhiran 们, 大家, dan 都 (butir HSK 1: 后缀 —们; 人称代词 你们, 她们, 他们, 大家; 范围副词 都). 们 (men) menjadikan kata ganti orang jamak: 我们, 你们, 他们, 她们. 她们 hanya untuk kelompok perempuan; bila campuran, pakai 他们. 大家 (dà jiā) = semua orang dalam kelompok (termasuk pembicara) dan sudah jamak, jadi TIDAK diberi 们: 大家好 benar, 大家们好 salah. 都 (dōu) = semuanya, ditaruh sebelum kata kerja dan merangkum subjek jamak: 你们都会写汉字吗？ Negasi: 都不 = semuanya tidak (我们都不是学生); 不都 = tidak semuanya.',
        EXL('M1', 'M2', 'M3', 'M4', 'M5'),
        'Formal: ' + fs(S('请 大家 坐 。')) + ' = Silakan duduk, semuanya. Sehari-hari: ' + fs(S('大家 坐 吧 。')) + ' = Duduk yuk, semua. Salah umum: 大家们好 (大家 sudah jamak, tanpa 们) dan 你们学生都是 (都 sebelum kata kerja: 你们都是学生).')
    a4 = art([S('哪个 是 你 的 书'), S('有些 学生')],
        'Pola pendukung 1: kata tanya 哪个/哪些 dan penunjuk 有些 (butir HSK 1: 疑问代词 哪, 哪些; 指示代词 这些, 那些, 有些, 这个, 那个; kalimat tanya khusus 特指问句). 哪 (nǎ, nada 3) = mana; 哪个 = yang mana (satu), 哪些 = yang mana saja (beberapa). Jawabannya memakai 这个/那个 (yang ini/itu) atau 这些/那些. Kata tanya TETAP di tempat jawaban berada: 你想学哪个汉字？ (jawab: 我想学这个汉字). Hati-hati: 哪 nǎ (nada 3, bertanya) dan 那 nà (nada 4, “itu”) hanya beda nada dan hanzi. 有些 (yǒu xiē) = sebagian/beberapa, di awal kalimat sebagai subjek: 有些学生会写汉字.',
        EXL('W1', 'W2', 'W3', 'W4', 'W5'),
        'Formal: ' + fs(S('请问 ， 哪个 是 您 的 书 ？')) + ' = Permisi, yang mana buku Anda? Sehari-hari: ' + fs(S('哪个 是 你 的 书 ？')) + ' = Yang mana bukumu? Salah umum: 那个是你的书？ untuk bertanya (那 nà = itu, bukan “mana”: 哪个是你的书？) dan 有些学生们 (有些 + kata benda tanpa 们: 有些学生).')
    a5 = art([S('这个 汉字 怎么 写'), S('请 您 再 说 一下')],
        'Pola pendukung 2: 怎么 + kata kerja, kata kerja modal, dan 一下 (butir HSK 1: 疑问代词 怎么; 能愿动词 会, 想, 可以; 动量补语 一下). 怎么 (zěn me) + kata kerja menanyakan CARA: 这个汉字怎么读？ = hanzi ini bagaimana cara bacanya? 怎么写？ = bagaimana menulisnya? 会 (bisa karena sudah belajar), 想 (ingin), dan 可以 (boleh) ditaruh sebelum kata kerja: 你会读这个汉字吗？ 我可以问一下吗？ 一下 sesudah kata kerja = sebentar / coba, melunakkan permintaan: 请您再说一下 = mohon ucapkan sekali lagi.',
        EXL('H1', 'H2', 'H3', 'H4', 'H5'),
        'Formal: ' + fs(S('请问 ， 这个 汉字 怎么 读 ？')) + ' = Permisi, bagaimana cara membaca hanzi ini? Sehari-hari: ' + fs(S('这个 汉字 怎么 读 ？')) + ' = Hanzi ini dibaca gimana? Salah umum: 这个汉字读怎么 (怎么 sebelum kata kerja: 怎么读) dan 我问一下可以吗 (可以 sebelum kata kerja: 我可以问一下吗？).')
    return ('<h3 lang="id">Pola utama: 上课/下课 (kata kerja terpisah), kalimat dua objek 问 + orang + hal, 们/大家/都; pola pendukung: 哪个/哪些/有些, 怎么 + kata kerja dan 一下</h3><p class="instr" lang="id">Tema sama dengan Listening 31 dan Vocab 30 hari ini: di kelas, belajar bersama. Butir resmi HSK 1 (silabus 2025, acuan krmanik/HSK-3.0 “HSK Grammar/HSK 1.txt”): 离合词 (上课, 下课), 双宾语句, 后缀 们 dan 人称代词 大家, 范围副词 都, 疑问代词 哪/哪些/怎么, 指示代词 有些, 能愿动词 会/想/可以, 动量补语 一下, 时间副词 正在. Semua kata yang dipakai ada di HSK 1; 教室 dan 懂 di Vocab 30 adalah tambahan HSK 2 yang ditandai.</p>'
            '<div class="exs" style="gap:12px">' + a1 + a2 + a3 + a4 + a5 + '</div>')


_RNG = random.Random(1218)


def mcq_g():
    qs = []

    def add(q, items, why, tip):
        """items[0] = jawaban benar; urutan opsi diacak (seed tetap) dan pembahasan ikut diacak."""
        idx = list(range(len(items)))
        _RNG.shuffle(idx)
        opts = [items[i].glyph() for i in idx]
        ans = idx.index(0)
        qs.append(dict(q=q, opts=opts, ans=ans, why=[kw(why[i]) for i in idx], tip=tip))

    add('“Kami mulai kelas pukul delapan pagi.” dalam bahasa Mandarin adalah …',
        [S('我们 上午 八 点 上课 。'), S('我们 上课 上午 八 点 。'), S('我们 上午 上课 八 点 。'), S('上课 我们 八 点 上午 。')],
        ['Benar. Kata waktu ({上午:上午}八点) sebelum kata kerja ({上课:上课}). ' + E('K2'),
         'Kata waktu tidak ditaruh sesudah kata kerja. ' + E('K1'),
         'Jam “八点” tidak dipisah dari 上午; urutan: hari/bagian hari, jam, lalu kata kerja. ' + E('K2'),
         'Susunan kacau: subjek (我们) di depan, waktu, baru kata kerja. ' + E('K4')],
        'Subjek + waktu + kata kerja: 我们上午八点上课.')
    add('“Guru sedang mengajar di kelas.” dalam bahasa Mandarin adalah …',
        [S('老师 正在 上课 。'), S('老师 上课 正在 。'), S('正在 老师 上课 。'), S('老师 上课 在 。')],
        ['Benar. {正在:正在} sebelum kata kerja: 老师正在上课. ' + E('K4'),
         '正在 tidak ditaruh sesudah kata kerja. ' + E('K3'),
         'Subjek (老师) harus di depan; 正在 menyusul sebelum kata kerja. ' + E('K3'),
         '在 sendiri sebelum kata kerja berarti “sedang/di”, bukan di akhir kalimat. ' + E('K4')],
        '正在 + kata kerja = sedang … .')
    add('“Aku bertanya pada guru satu pertanyaan.” dalam bahasa Mandarin adalah …',
        [S('我 问 老师 一 个 问题 。'), S('我 问 一 个 问题 老师 。'), S('我 一 个 问题 问 老师 。'), S('我 给 老师 问 一 个 问题 。')],
        ['Benar. Kalimat dua objek: {问:问} + orang (老师) + hal (一个{问题:问题}). ' + E('D3'),
         'Orang harus di depan hal. ' + E('D4'),
         'Kata kerja 问 harus sebelum kedua objek. ' + E('D1'),
         '给 tidak diperlukan di sini; 问 sendiri sudah mengambil dua objek. ' + E('D2')],
        '问 + orang + hal: 我问老师一个问题.')
    add('“Guru memberiku sebuah buku.” dalam bahasa Mandarin adalah …',
        [S('老师 给 我 一 本 书 。'), S('老师 给 一 本 书 我 。'), S('老师 我 给 一 本 书 。'), S('老师 给 一 本 我 书 。')],
        ['Benar. {给:给} + penerima (我) + benda (一本书). ' + E('D4'),
         'Penerima tidak ditaruh di akhir. ' + E('D2'),
         '给 harus di depan penerima (给我), bukan sesudahnya. ' + E('D1'),
         '本 (penggolong buku) harus bersama 书: 一本书, tidak dipisah oleh 我. ' + E('D3')],
        '给 + orang + benda; orang selalu dulu.')
    add('“Kalian semua adalah pelajar.” dalam bahasa Mandarin adalah …',
        [S('你们 都 是 学生 。'), S('你们 是 都 学生 。'), S('你 都 是 学生 。'), S('都 你们 是 学生 。')],
        ['Benar. Subjek jamak ({你们:你们}) + {都:都} + kata kerja. ' + E('M4'),
         '都 harus sebelum kata kerja 是, bukan sesudahnya. ' + E('M2'),
         '你 hanya satu orang, sedangkan 都 butuh subjek jamak: 你们. ' + E('M1'),
         '都 tidak boleh di awal kalimat sebelum subjek. ' + E('M3')],
        '你们 + 都 + kata kerja.')
    add('“Kami semua bukan pelajar.” dalam bahasa Mandarin adalah …',
        [S('我们 都 不 是 学生 。'), S('我们 不 都 是 学生 。'), S('我们 是 都 不 学生 。'), S('我们 都 是 不 学生 。')],
        ['Benar. {都:都} + 不 + 是: semuanya bukan. ' + E('M6'),
         '不都 berarti “tidak semuanya”: sebagian adalah pelajar. Bukan “semua bukan”. ' + E('M4'),
         'Susunan kacau: negasi 不 harus tepat di depan 是. ' + E('M6'),
         '不 harus di depan 是, bukan sesudahnya. ' + E('M4')],
        '都不 = semuanya tidak; 不都 = tidak semuanya.')
    add('“Yang mana bukumu?” dalam bahasa Mandarin adalah …',
        [S('哪个 是 你 的 书 ？'), S('那个 是 你 的 书 ？'), S('哪个 你 的 书 是 ？'), S('什么 是 你 的 书 ？')],
        ['Benar. {哪个:哪个} = yang mana; nǎ nada 3. ' + E('W1'),
         '那个 (nà ge) = yang itu, menunjuk, bukan bertanya. ' + E('W3'),
         'Kata kerja 是 harus di tengah antara dua frasa. ' + E('W5'),
         '什么 (shén me) menanyakan benda/jenis, bukan memilih satu dari beberapa. ' + ex(S('你 想 学 什么 ？'), '{你:Kamu} {想:ingin} {学:belajar} {什么:apa}?')],
        '哪个 (nǎ) = mana; 那个 (nà) = itu.')
    add('“Bagaimana cara menulis hanzi ini?” dalam bahasa Mandarin adalah …',
        [S('这个 汉字 怎么 写 ？'), S('这个 汉字 写 怎么 ？'), S('这个 汉字 什么 写 ？'), S('这个 怎么 汉字 写 ？')],
        ['Benar. {怎么:怎么} sebelum kata kerja: 怎么写. ' + E('H2'),
         '怎么 tidak ditaruh di akhir; harus sebelum kata kerja. ' + E('H1'),
         '什么 menanyakan “apa”, bukan cara. ' + ex(S('你 想 学 什么 ？'), '{你:Kamu} {想:ingin} {学:belajar} {什么:apa}?'),
         '怎么 harus tepat sebelum kata kerjanya, bukan sebelum 汉字. ' + E('H5')],
        '怎么 + kata kerja = bagaimana cara ….')
    add('“Bolehkah aku bertanya sebentar?” dalam bahasa Mandarin adalah …',
        [S('我 可以 问 一下 吗 ？'), S('我 问 可以 一下 吗 ？'), S('我 可以 一下 问 吗 ？'), S('我 会 问 一下 吗 ？')],
        ['Benar. {可以:可以} sebelum kata kerja, {一下:一下} sesudahnya. ' + E('H4'),
         '可以 harus sebelum kata kerja 问. ' + E('H3'),
         '一下 sesudah kata kerja (问一下), bukan sebelumnya. ' + E('H4'),
         '会 = bisa (karena sudah belajar); meminta izin memakai 可以. ' + E('H2')],
        '可以 + kata kerja + 一下: minta izin dengan sopan.')
    add('“Sebagian pelajar bisa menulis hanzi.” dalam bahasa Mandarin adalah …',
        [S('有些 学生 会 写 汉字 。'), S('学生 有些 会 写 汉字 。'), S('有些 会 学生 写 汉字 。'), S('有些 学生 写 会 汉字 。')],
        ['Benar. {有些:有些} + kata benda sebagai subjek, lalu 会 + kata kerja. ' + E('M1'),
         '有些 harus tepat di depan kata benda (有些学生). ' + E('W5'),
         '会 harus sebelum kata kerja 写, bukan sesudahnya. ' + E('H5'),
         '会 harus sebelum kata kerja 写, bukan sesudahnya. ' + E('W1')],
        '有些 + kata benda = sebagian ….')
    return dict(t='mcq', title='Pilihan ganda: 上课/下课, 问 + orang + hal, 们/大家/都, 哪个/有些, 怎么 + kata kerja, 一下', instr='Pilih satu jawaban. Pembahasan muncul setelah menjawab.', qs=qs)


def fill_g():
    qs = []

    def add(q, ans, show, e, hint, tip): qs.append(dict(q=q, ans=ans, show=show, e=kw(e), hint=hint, tip=tip))
    add('我们上午八点___。 (mulai kelas; tulis 2 suku kata; hanzi atau pinyin)', ['shangke', '上课', 'shang ke'], 'shàng kè (上课)', '{上课:上课} = mulai kelas. ' + E('K1'), 'tanpa nada, spasi boleh', '上课 lawan 下课.')
    add('老师___上课。 (sedang; tulis 2 suku kata; hanzi atau pinyin)', ['zhengzai', '正在', 'zheng zai'], 'zhèng zài (正在)', '正在 + kata kerja = sedang. ' + E('K3'), 'tanpa nada, spasi boleh', '正在 sebelum kata kerja.')
    add('我问___一个问题。 (guru; tulis 2 suku kata; hanzi atau pinyin)', ['laoshi', '老师', 'lao shi'], 'lǎo shī (老师)', '问 + {老师:老师} + 一个问题. ' + E('D1'), 'tanpa nada, spasi boleh', '问 + orang + hal.')
    add('老师给我一___书。 (penggolong buku; hanzi atau pinyin)', ['ben', '本'], 'běn (本)', '一{本:本}书 = sebuah buku. ' + E('D2'), 'tanpa nada', '本 = penggolong buku.')
    add('你们___是学生吗？ (semuanya; hanzi atau pinyin)', ['dou', '都'], 'dōu (都)', '{都:都} sebelum kata kerja. ' + E('M1'), 'tanpa nada', '你们都….')
    add('___个是你的书？ (yang mana; satu huruf; hanzi atau pinyin)', ['na', '哪'], 'nǎ (哪)', '{哪个:哪}个 = yang mana (nada 3, bertanya). ' + E('W1'), 'tanpa nada', '哪 nǎ = mana; 那 nà = itu.')
    add('这个汉字___读？ (bagaimana; tulis 2 suku kata; hanzi atau pinyin)', ['zenme', '怎么', 'zen me'], 'zěn me (怎么)', '{怎么:怎么} + kata kerja. ' + E('H1'), 'tanpa nada, spasi boleh', '怎么 sebelum kata kerja.')
    add('我可以问___吗？ (sebentar; tulis 2 suku kata; hanzi atau pinyin)', ['yixia', '一下', 'yi xia'], 'yí xià (一下)', '问{一下:一下} = bertanya sebentar. ' + E('H3'), 'tanpa nada, spasi boleh', '一下 sesudah kata kerja.')
    return dict(t='fill', title='Isian', instr='Ketik jawaban lalu tekan Periksa. Pinyin tanpa nada diterima.', qs=qs)


def writing():
    m = S('我们 上午 八 点 上课 ， 十 二 点 下课 。 我们 在 教室 学习 汉语 。 大家 都 是 好 朋友 。 我 会 读 汉字 ， 也 会 写 汉字 。 我 想 问 老师 一 个 问题 。')
    tr = '{我们:Kami} {上午:pagi} {八:delapan} {点:pukul} {上课:mulai kelas}, {十:sepuluh} {二:dua} {点:pukul} {下课:kelas selesai}. {我们:Kami} {在:di} {教室:ruang kelas} {学习:belajar} {汉语:bahasa Mandarin}. {大家:Semuanya} {都:semua} {是:adalah} {好:baik} {朋友:teman}. {我:Aku} {会:bisa} {读:membaca} {汉字:hanzi}, {也:juga} {会:bisa} {写:menulis} {汉字:hanzi}. {我:Aku} {想:ingin} {问:bertanya pada} {老师:guru} satu {问题:pertanyaan}.'
    prompt = ('Ceritakan kelas Mandarinmu. Tulis 3 sampai 6 kalimat sederhana: (1) jam kelas mulai dan selesai (我们……点上课，……点下课), (2) di mana kamu belajar (我们在教室学习汉语), (3) teman sekelas dengan 都 atau 们 (大家都是……, 他们都……), (4) satu hal yang kamu bisa (我会读汉字 / 我会写汉字) dan (5) satu pertanyaan untuk guru (我想问老师一个问题 / 老师，我不懂). '
              'Pakai kata hari ini bila bisa (教室, 上课, 下课, 问题, 大家, 你们, 她们, 哪个, 有些, 小朋友, 读, 写, 汉字, 懂, 学) dan kata lama (我们, 在, 学习, 汉语, 老师, 同学, 朋友, 会, 想, 点).')
    copy = ('Tingkat: HSK 1 (Mandarin, Fase 1)\nKelas: Grammar+Writing 30, Jumat 18 Desember 2026\nSoal: ' + prompt + '\n\nJawaban saya:\n{{ANSWER}}\n\n'
            'Tolong koreksi jawaban saya: tunjukkan setiap kesalahan beserta alasannya, tuliskan versi perbaikannya (hanzi plus pinyin), beri skor per kriteria (isi, pola, kosakata, hanzi dan tanda baca), dan beri 3 catatan prioritas untuk latihan berikutnya.')
    return dict(t='writing', title='Writing: bercerita tentang kelas Mandarinku', level='HSK 1: 3 sampai 6 kalimat sederhana', prompt=prompt, placeholder='Contoh awal: 我们上午八点上课，……',
        checks=[dict(label='3 sampai 6 kalimat', kind='sent', min=3, max=6),
                dict(label='Menyebut jam (点)', kind='re', re='点'),
                dict(label='Memakai 上课 atau 下课', kind='re', re='上课|下课'),
                dict(label='Memakai 都, 们, atau 大家', kind='re', re='都|们|大家'),
                dict(label='Memakai 会, 想, atau 可以', kind='re', re='会|想|可以'),
                dict(label='Menyebut guru atau pertanyaan (老师 atau 问)', kind='re', re='老师|问'),
                dict(label='Berakhir dengan tanda baca (。！？)', kind='end')],
        model=m.glyph() + '<br><span class="ir" lang="id">' + m.tr(tr) + '</span><br><span class="ir">' + m.py + '</span>',
        rubric=['Isi (2 poin): jam kelas mulai dan selesai, tempat belajar, teman sekelas, satu kemampuan, dan satu pertanyaan atau pernyataan kepada guru.',
                'Pola (2 poin): kata waktu SEBELUM kata kerja (我们八点上课); 在 + tempat sebelum kata kerja; 都 sebelum kata kerja dan 大家 tanpa 们; 问 + orang + hal (我问老师一个问题); 会/想/可以 sebelum kata kerja.',
                'Kosakata (1 poin): memakai kata dari kelas hari ini (教室, 上课, 下课, 问题, 大家, 你们, 她们, 哪个, 有些, 小朋友, 读, 写, 汉字, 学).'],
        copy=copy)


# ---------- 5 soal: buat kalimat dari vocab hari ini ----------
KAL = [
 dict(hz='上课', py='shàng kè', ar='masuk kelas; mulai belajar di kelas', cls='kata kerja', ctx='Katakan pukul berapa kelas Mandarinmu mulai besok.', re='上课', minc=6,
      model=S('明天 上午 九 点 上课 。'), tr='{明天:Besok} {上午:pagi} {九:sembilan} {点:pukul} {上课:mulai kelas}.',
      note='上课 adalah kata kerja terpisah: kata waktu sebelum kata kerja, dan tidak diikuti objek (上汉语课, bukan 上课汉语).', err='我们 上课 九 点 (kata waktu sebelum kata kerja: 我们九点上课).'),
 dict(hz='问题', py='wèn tí', ar='pertanyaan; masalah', cls='kata benda', ctx='Katakan kepada gurumu bahwa kamu punya satu pertanyaan.', re='问题', minc=6,
      model=S('老师 ， 我 有 一 个 问题 。'), tr='{老师:Guru}, {我:aku} {有:punya} satu {问题:pertanyaan}.',
      note='有 + 一个 + 问题 = punya satu pertanyaan. Bisa juga 我问老师一个问题 (问 + orang + hal).', err='我 问题 有 一 个 (我有一个问题: kata kerja 有 sebelum objek).'),
 dict(hz='大家', py='dà jiā', ar='semuanya; semua orang', cls='kata ganti', ctx='Sapa semua temanmu di kelas dan ajak mereka mulai belajar.', re='大家', minc=6,
      model=S('大家 好 ， 我们 上课 吧 。'), tr='{大家:Semuanya}, {好:halo}, {我们:kita} {上课:mulai belajar} yuk.'.replace('{上课:mulai belajar}', '{上课:mulai kelas}'),
      note='大家好 = halo semuanya. 大家 sudah jamak sehingga tidak diberi 们; 吧 di akhir untuk mengajak.', err='大家们 好 (大家 sudah jamak: 大家好).'),
 dict(hz='读', py='dú', ar='membaca (dengan suara)', cls='kata kerja', ctx='Minta temanmu membaca hanzi ini sebentar.', re='读', minc=6,
      model=S('请 你 读 一下 这个 汉字 。'), tr='{请:Tolong} {你:kamu} {读:baca} {一下:sebentar} {这个:hanzi} {汉字:ini}.'.replace('{这个:hanzi} {汉字:ini}', '{这个:ini} {汉字:hanzi}'),
      note='请 + kata kerja + 一下 = tolong … sebentar. 读 = membaca bersuara; 一下 langsung sesudah kata kerja.', err='请 你 一下 读 汉字 (一下 sesudah kata kerja: 读一下).'),
 dict(hz='小朋友', py='xiǎo péng you', ar='anak kecil; adik-adik', cls='kata benda', ctx='Tanyakan umur seorang anak kecil di kelas.', re='小朋友', minc=6,
      model=S('小朋友 ， 你 几 岁 ？'), tr='{小朋友:Adik kecil}, {你:kamu} {几:berapa} {岁:tahun}?',
      note='小朋友 untuk menyapa anak kecil; umur anak ditanya dengan 几岁 (berapa tahun usianya).', err='你 几 年 (untuk umur pakai 几岁, bukan 几年).'),
]


def kalimat():
    items = []
    for i, k in enumerate(KAL, 1):
        wh = word(k['hz'], k['py']).glyph()
        try:
            trh = k['model'].tr(k['tr'])
        except KeyError:
            trh = re.sub(r'\{([^:{}]+):([^{}]*)\}', r'\2', k['tr'])
        items.append(dict(hz=k['hz'], wh=wh + ' <span class="hw w%d"><b>%s</b></span> · <span lang="id">%s</span> <span class="ir" lang="id">(%s)</span>' % (word(k['hz']).toks[0]['col'], disp(k['py']), k['ar'], k['cls']),
                          ctx=k['ctx'], re=k['re'], minc=k['minc'],
                          model=k['model'].glyph() + '<br><span class="ir">%s</span><br><span class="ir" lang="id">%s</span>' % (k['model'].py, trh),
                          note=k['note'], err=k['err'], plain='%s (%s, %s)' % (k['hz'], disp(k['py']), k['ar'])))
    allowed = ''.join(sorted(set(''.join(H1))))
    head = ('Tingkat: HSK 1 (Mandarin, Fase 1)\nKelas: Grammar+Writing 30, Jumat 18 Desember 2026 (tema Di Kelas: Belajar Bersama)\n'
            'Latihan: buat SATU kalimat HSK 1 dalam bahasa Mandarin untuk tiap kata vocab hari ini (boleh memakai pola grammar hari ini).\n')
    tail = ('\nTolong koreksi tiap kalimat saya: tunjukkan kesalahan beserta alasannya, tuliskan versi perbaikannya (hanzi plus pinyin), beri skor per kriteria (kata target dipakai dengan tepat, pola/urutan kata, kosakata HSK 1, hanzi dan tanda baca), '
            'lalu beri 3 catatan prioritas untuk latihan berikutnya.')
    return dict(t='kalimat', title='Buat kalimat dari vocab hari ini', level='HSK 1: 5 kalimat, satu kata per soal',
                intro='Tulis SATU kalimat bahasa Mandarin yang memakai kata target di tiap soal. Boleh juga memakai pola grammar hari ini (上课/下课, 问 + orang + hal, 们/大家/都, 哪个/有些, 怎么 + kata kerja, 一下). Cek mandiri hanya berupa centang per kriteria karena kalimat bebas tidak bisa dinilai benar/salah mutlak; hasil lengkapnya dikoreksi Claude lewat tombol salin di bawah.',
                items=items, allowed=allowed, copy_head=head, copy_tail=tail)


def build():
    data = {'tabs': [{'id': 'pola', 'label': '1 · Pola', 'blocks': [{'t': 'html', 'html': pola()}]},
                     {'id': 'latihan', 'label': '2 · Latihan', 'blocks': [mcq_g(), fill_g()]},
                     {'id': 'writing', 'label': '3 · Writing', 'blocks': [writing()]},
                     {'id': 'kalimat', 'label': '4 · Kalimat Vocab', 'blocks': [kalimat()]}]}
    shell = ROOT + '/grammar-writing-8/2026-12/grammar-writing-8_kamis_3_12_2026.html'
    sub = 'Fase 1, Jumat 18 Desember 2026. Pola utama 上课/下课 (kata kerja terpisah) + waktu dan 正在, kalimat dua objek 问/给 + orang + hal, dan 们/大家/都; pola pendukung 哪个/哪些/有些 dan 怎么 + kata kerja, 一下. Tema Di Kelas: Belajar Bersama, sama dengan Listening 31 dan Vocab 30. Latihan, tugas Writing, lalu 5 soal membuat kalimat dari vocab hari ini.'
    how = ['Baca tab Pola dulu. Ada bentuk Formal dan Sehari-hari.', 'Kerjakan Latihan (pilihan ganda dan isian). Jawaban salah dibahas lengkap.', 'Tulis di tab Writing dan tab Kalimat Vocab, cek mandiri, lalu salin untuk dikoreksi Claude di Project khusus.']
    footer = ('Sumber/acuan: silabus HSK 3.0 (2025), butir grammar HSK 1 (repo krmanik/HSK-3.0, “HSK Grammar/HSK 1.txt”): 离合词 (上课, 下课); 双宾语句; 后缀 们 dan 人称代词 大家; 范围副词 都; 疑问代词 哪, 哪些, 怎么; 指示代词 有些; 能愿动词; 动量补语 一下; 时间副词 正在. '
              'Ide topik perbandingan dari halaman indeks grammar Mandarin Bean (哪个 vs 那个, 都, 怎么); penjelasan dan contoh ditulis sendiri. Kata yang dipakai hanya dari kosakata HSK 1, Vocab 30, dan kelas sebelumnya (教室 dan 懂 = tambahan HSK 2 yang ditandai di Vocab 30). Kelas dibuat dengan bantuan Claude.')
    T = '上课/下课, 问 + orang + hal, 们/大家/都, 哪个, 怎么'
    shell_data_page(shell, OUT, 'Grammar+Writing 30 · Mandarin HSK 1 · ' + T, 'Grammar+Writing 30: Mandarin HSK 1 · ' + T, sub, how, footer, data)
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
