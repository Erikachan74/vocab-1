import sys, os, re, json, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zhlib
from zhlib import *
import zh1215_gw_s
from zh1215_gw_s import S, disp
import zh1214_gw as OLD  # pakai ulang JS Kalimat Vocab dan helper
ROOT = '/home/claude/vocab-1'
OUT = ROOT + '/grammar-writing-24/2026-12/grammar-writing-24_selasa_15_12_2026.html'
H1 = json.load(open('/tmp/hsk/New HSK (2025)/hsk_all_words.json'))['hsk1']
KALIMAT_JS = OLD.KALIMAT_JS


def head_glyphs(sents, sep=' / '):
    return sep.join(x if isinstance(x, str) else x.glyph() for x in sents)


def fs(s): return s.glyph() + ' (' + s.py + ')'


def art(heads, mean, exs, note):
    e = ''.join('<div class="exl"><div class="zhq">%s</div><div class="gloss" lang="id">%s</div></div>' % (s.glyph(), s.tr(t)) for s, t in exs)
    return '<article class="gp"><h4 class="gph">%s</h4><p class="mean" lang="id">%s</p><div class="exs">%s</div><p class="note" lang="id">%s</p></article>' % (head_glyphs(heads), mean, e, note)


def pola():
    a1 = art([S('手机 在 桌子 上'), S('我 在 房间 里')],
        'Pola utama 1: kata arah + tempat (butir HSK 1: 方位名词 上、下、里、外、前、后, juga 方位短语 dan akhiran 边). Urutannya KEBALIKAN dari bahasa Indonesia: benda atau tempat DULU, baru kata arah. “Di atas meja” = 桌子 + 上 = 桌子上; “di dalam kamar” = 房间 + 里 = 房间里. Kata arah satu suku kata (上, 下, 里) menempel langsung di benda; kalau dipakai sendiri atau butuh bentuk lebih lengkap, tambah 边: 上边, 下边, 前边, 后边, 外边. Dengan 在 (berada di): Benda + 在 + tempat + kata arah.',
        [(S('手机 在 桌子 上 。'), '{手机:Ponsel} {在:berada} di {上:atas} {桌子:meja}.'), (S('我 的 书 在 椅子 上 。'), '{书:Buku}{我:ku} berada di {上:atas} {椅子:kursi}.'),
         (S('我 在 房间 里 。'), '{我:Aku} {在:berada} di {里:dalam} {房间:kamar}.'), (S('猫 在 椅子 下边 。'), '{猫:Kucing} berada di {下边:bawah} {椅子:kursi}.'),
         (S('他 在 学校 外边 。'), '{他:Dia} berada di {外边:luar} {学校:sekolah}.')],
        'Formal: ' + fs(S('我 的 手机 在 桌子 上边 。')) + ' = Ponsel saya ada di atas meja. Sehari-hari: ' + fs(S('手机 在 桌子 上 。')) + ' = Ponselnya di meja. Salah umum: 手机 在 上 桌子 (kata arah SETELAH benda: 桌子上) dan 我 在 里 房间 (房间里, bukan 里房间).')
    a2 = art([S('桌子 上 有 书'), S('书 在 桌子 上')],
        'Pola utama 2: 有 dan 在 untuk letak benda (butir HSK 1: 在 sebagai 介词 pengantar tempat, dan 有). Dua pola ini sering tertukar. Tempat + 有 + benda = “di (tempat) ADA (benda)”: kita menyebut isi sebuah tempat, bendanya biasanya baru atau umum (一本书, 书, 很多东西). Benda + 在 + tempat = “(benda) BERADA di (tempat)”: bendanya sudah diketahui atau tertentu (我的手机, 那本书, 他). Tanya isi: 桌子上有什么？ Tanya letak: 我的手机在哪里？ Negatif: 没有 (tidak ada) dan 不在 (tidak berada).',
        [(S('桌子 上 有 一 本 书 和 一 个 杯子 。'), '{上:Di atas} {桌子:meja} {有:ada} satu {本:buah} {书:buku} {和:dan} satu {个:buah} {杯子:gelas}.'),
         (S('我 的 手机 在 桌子 上 。'), '{手机:Ponsel}{我:ku} {在:berada} di {上:atas} {桌子:meja}.'),
         (S('房间 里 有 椅子 ， 没有 电视 。'), 'Di {里:dalam} {房间:kamar} {有:ada} {椅子:kursi}, {没有:tidak ada} {电视:TV}.'),
         (S('我 的 书 不 在 这里 。'), '{书:Buku}{我:ku} {不:tidak} {在:berada} di {这里:sini}.'),
         (S('椅子 下边 有 一 只 猫 。'), 'Di {下边:bawah} {椅子:kursi} {有:ada} satu {只:ekor} {猫:kucing}.')],
        'Formal: ' + fs(S('请问 ， 您 的 手机 在 哪里 ？')) + ' = Permisi, di mana ponsel Anda? Sehari-hari: ' + fs(S('你 的 手机 在 哪儿 ？')) + ' = Ponselmu di mana? Salah umum: 桌子 上 在 一 本 书 (isi tempat yang baru disebut = 有, bukan 在) dan 我 的 手机 有 桌子 上 (benda tertentu + tempat = 在, bukan 有).')
    a3 = art([S('这些 书'), S('那里'), S('有的 大 ， 有的 小')],
        'Pola pendukung 1: kata tunjuk (butir HSK 1: 指示代词 这里、那里、这些、那些、有的 dan 疑问代词 哪里、哪些). 这里 = di/ke sini, 那里 = di/ke sana, 哪里 = di mana (sehari-hari 这儿, 那儿, 哪儿); 这边 / 那边 = sisi sini / sisi sana. 这些 / 那些 = ini-ini / itu-itu (jamak) dan langsung diikuti benda tanpa 们: 这些书, 那些东西. 哪些 = yang mana saja. 有的 …， 有的 … = ada yang …, ada yang ….',
        [(S('我 住 在 这里 。'), '{我:Aku} {住:tinggal} di {这里:sini}.'), (S('桌子 在 这边 ， 椅子 在 那边 。'), '{桌子:Meja} di {这边:sisi sini}, {椅子:kursi} di {那边:sisi sana}.'),
         (S('这些 书 都 是 我 的 。'), '{这些:Ini} {书:buku} {都:semuanya} {是:adalah} milikku.'),
         (S('那些 东西 是 谁 的 ？'), '{那些:Itu} {东西:barang} {是:adalah} milik {谁:siapa}?'),
         (S('房间 里 有 很 多 书 ， 有的 大 ， 有的 小 。'), 'Di {里:dalam} {房间:kamar} {有:ada} {很:sangat} {多:banyak} {书:buku}, {有的:ada yang} {大:besar}, {有的:ada yang} {小:kecil}.')],
        'Formal: ' + fs(S('请 来 这里 。')) + ' = Silakan datang kemari. Sehari-hari: ' + fs(S('来 这儿 。')) + ' = Sini! Salah umum: 这些 书们 (benda tidak memakai 们, dan 这些 sudah jamak: 这些书) dan 这里 手机 untuk “ponsel ini” (这里 = tempat; ponsel ini = 这个手机).')
    a4 = art([S('我 的 手机'), S('我 住 在 这里')],
        'Pola pendukung 2: 的 untuk kepemilikan dan 住 + 在 + tempat (butir HSK 1: 结构助词 的, 介词 在). Pemilik + 的 + benda: 我的手机 (ponselku), 老师的书 (buku guru), 谁的东西 (barang siapa). Pemilik SELALU di depan benda. Untuk keluarga dan tempat yang sangat dekat, 的 sering dihilangkan: 我家, 我妈妈. 住 (tinggal) diikuti 在 + tempat: 我住在这里. Tanya milik: 这是谁的…？',
        [(S('这 是 我 的 手机 。'), '{这:Ini} {是:adalah} {手机:ponsel}{我:ku}.'), (S('那 是 老师 的 书 。'), '{那:Itu} {是:adalah} {书:buku} {老师:guru}.'),
         (S('这 是 谁 的 东西 ？'), '{这:Ini} {是:adalah} {东西:barang} {谁:siapa}?'),
         (S('我 住 在 学校 后边 。'), '{我:Aku} {住:tinggal} di {后边:belakang} {学校:sekolah}.'),
         (S('他 住 在 这里 ， 不 住 在 那里 。'), '{他:Dia} {住:tinggal} di {这里:sini}, {不:tidak} {住:tinggal} di {那里:sana}.')],
        'Formal: ' + fs(S('我 住 在 学校 后边 。')) + ' = Saya tinggal di belakang sekolah. Sehari-hari: ' + fs(S('我 家 在 学校 后边 。')) + ' = Rumahku di belakang sekolah. Salah umum: 手机 我 的 (pemilik DI DEPAN benda: 我的手机) dan 我 住 这里 在 (在 harus sebelum tempat: 我住在这里).')
    a5 = art([S('你 在 找 什么 ？'), S('我 的 手机 在 哪里 ？')],
        'Pola pendukung 3: 找 dan pertanyaan letak (butir HSK 1: 时间副词 在 / 正在 untuk “sedang”, 疑问代词 哪里, 语气助词 呢). 找 = mencari. 在 + kata kerja = sedang melakukannya: 我在找手机 (aku sedang mencari ponsel), tanpa 了. Tanya apa yang dicari: 你在找什么？ Tanya letak: …在哪里？ Cara cepat dan santai: 我的手机呢？ (呢 = “…mana?”). Menanyakan apakah sudah terlihat: 你看见 …了吗？',
        [(S('你 在 找 什么 ？'), '{你:Kamu} {在:sedang} {找:mencari} {什么:apa}?'), (S('我 在 找 我 的 书 。'), '{我:Aku} {在:sedang} {找:mencari} {书:buku}ku.'),
         (S('请问 ， 我 的 书 在 哪里 ？'), '{请问:Permisi}, {书:buku}ku di {哪里:mana}?'), (S('你 看见 我 的 手机 了 吗 ？'), '{你:Kamu} {看见:melihat} {手机:ponsel}ku?'),
         (S('没有 ， 我 没 看见 。'), '{没有:Tidak}, {我:aku} {没:tidak} {看见:melihat}.')],
        'Formal: ' + fs(S('请问 ， 您 看见 我 的 手机 了 吗 ？')) + ' = Permisi, apakah Anda melihat ponsel saya? Sehari-hari: ' + fs(S('我 的 手机 呢 ？')) + ' = Mana ponselku? Salah umum: 我 在 找 了 手机 (sedang mencari = 在找, tanpa 了) dan 我 的 手机 在 什么 (tanya tempat pakai 哪里/哪儿, bukan 什么).')
    return ('<h3 lang="id">Pola utama: kata arah (桌子上, 房间里) dan 有 vs 在; pola pendukung: 这里/那里/这些/那些/有的, 的 dan 住在, 找 dan 哪里</h3><p class="instr" lang="id">Tema sama dengan Listening 25 dan Vocab 24 hari ini: di rumah, kamar dan barang. Butir resmi HSK 1 (silabus 2025, acuan krmanik/HSK-3.0 “HSK Grammar/HSK 1.txt”): 方位名词 上、下、里、外、前、后; 在 (介词, 时间副词); 指示代词 这里、那里、这些、那些、有的; 疑问代词 哪里、哪些; 结构助词 的; 语气助词 呢. Tiap pola ada pasangan Formal dan Sehari-hari.</p>'
            '<div class="exs" style="gap:12px">' + a1 + a2 + a3 + a4 + a5 + '</div>')


_RNG = random.Random(1215)


def mcq_g():
    qs = []

    def add(q, items, why, tip):
        """items[0] = jawaban benar; urutan opsi diacak (seed tetap) dan pembahasan ikut diacak."""
        idx = list(range(len(items)))
        _RNG.shuffle(idx)
        opts = [items[i].glyph() for i in idx]
        ans = idx.index(0)
        qs.append(dict(q=q, opts=opts, ans=ans, why=[kw(why[i]) for i in idx], tip=tip))

    add('“Ponsel ada di atas meja.” dalam bahasa Mandarin adalah …',
        [S('手机 在 桌子 上 。'), S('手机 在 上 桌子 。'), S('手机 桌子 在 上 。'), S('手机 有 桌子 上 。')],
        ['Benar. Benda + 在 + {桌子:桌子} + kata arah {上:上}: tempatnya dulu, baru kata arah. ' + ex(S('我 的 书 在 椅子 上 。'), '{书:Buku}{我:ku} {在:berada} di {上:atas} {椅子:kursi}.'),
         'Kata arah harus SETELAH benda (桌子上), bukan sebelum. ' + ex(S('我 在 房间 里 。'), '{我:Aku} {在:berada} di {里:dalam} {房间:kamar}.'),
         '在 harus berada di depan tempat, dan kata arah menutup frasa tempat: 在 桌子 上. ' + ex(S('猫 在 椅子 下边 。'), '{猫:Kucing} {在:berada} di {下边:bawah} {椅子:kursi}.'),
         '有 dipakai untuk “ada” di suatu tempat dengan susunan tempat + 有 + benda; “ponselku di meja” memakai 在. ' + ex(S('房间 里 有 椅子 。'), 'Di {里:dalam} {房间:kamar} {有:ada} {椅子:kursi}.')],
        'Rumus: benda + 在 + tempat + kata arah (桌子上, 房间里).')
    add('“Di dalam kamar ada komputer.” dalam bahasa Mandarin adalah …',
        [S('房间 里 有 电脑 。'), S('电脑 有 房间 里 。'), S('房间 里 在 电脑 。'), S('里 房间 有 电脑 。')],
        ['Benar. Tempat + 有 + benda: {房间:房间} + {里:里} + 有 + 电脑. ' + ex(S('桌子 上 有 书 。'), '{上:Di atas} {桌子:meja} ada {书:buku}.'),
         'Benda baru disebut setelah 有, bukan sebelum. ' + ex(S('椅子 下边 有 一 只 猫 。'), 'Di {下边:bawah} {椅子:kursi} {有:ada} satu {只:ekor} {猫:kucing}.'),
         '在 menempatkan benda tertentu di sebuah tempat (电脑 在 房间 里); setelah tempat tidak bisa langsung diikuti 在 + benda. ' + ex(S('电脑 在 房间 里 。'), '{电脑:Komputer} {在:berada} di {里:dalam} {房间:kamar}.'),
         '里 (kata arah) harus SETELAH 房间. ' + ex(S('我 在 房间 里 。'), '{我:Aku} {在:berada} di {里:dalam} {房间:kamar}.')],
        'Isi sebuah tempat: tempat + 有 + benda.')
    add('“Di mana ponselku?” dalam bahasa Mandarin adalah …',
        [S('我 的 手机 在 哪里 ？'), S('我 的 手机 有 哪里 ？'), S('哪里 在 我 的 手机 ？'), S('我 的 手机 在 什么 ？')],
        ['Benar. Benda tertentu + 在 + {哪里:哪里}. ' + ex(S('请问 ， 我 的 书 在 哪里 ？'), '{请问:Permisi}, {书:buku}ku di {哪里:mana}?'),
         '有 tidak dipakai untuk menanyakan letak benda tertentu; pakai 在. ' + ex(S('房间 里 有 什么 ？'), 'Di {里:dalam} {房间:kamar} {有:ada} {什么:apa}?'),
         '哪里 harus berada di tempat jawaban (setelah 在), bukan di depan kalimat. ' + ex(S('你 住 在 哪里 ？'), '{你:Kamu} {住:tinggal} di {哪里:mana}?'),
         '什么 menanyakan “apa”, bukan tempat. Untuk tempat pakai 哪里/哪儿. ' + ex(S('你 在 找 什么 ？'), '{你:Kamu} {在:sedang} {找:mencari} {什么:apa}?')],
        'Tanya letak: … 在 哪里/哪儿 ？ Tanya isi: … 有 什么 ？')
    add('“Di atas meja ada apa?” dalam bahasa Mandarin adalah …',
        [S('桌子 上 有 什么 ？'), S('桌子 上 在 什么 ？'), S('什么 有 桌子 上 ？'), S('桌子 有 上 什么 ？')],
        ['Benar. Tempat + 有 + {什么:什么}: menanyakan isi tempat. ' + ex(S('房间 里 有 什么 ？'), 'Di {里:dalam} {房间:kamar} {有:ada} {什么:apa}?'),
         '在 dipakai untuk benda tertentu yang dicari letaknya, bukan untuk menanyakan isi. ' + ex(S('我 的 书 在 桌子 上 。'), '{书:Buku}{我:ku} {在:berada} di {上:atas} {桌子:meja}.'),
         'Kata tanya 什么 harus setelah 有 (di posisi benda). ' + ex(S('你 在 找 什么 ？'), '{你:Kamu} {在:sedang} {找:mencari} {什么:apa}?'),
         '上 harus langsung menempel setelah 桌子 sebagai frasa tempat. ' + ex(S('猫 在 椅子 下边 。'), '{猫:Kucing} {在:berada} di {下边:bawah} {椅子:kursi}.')],
        'Tanya isi: tempat + 有 + 什么？ (桌子上有什么？)')
    add('“Di bawah kursi ada seekor kucing.” dalam bahasa Mandarin adalah …',
        [S('椅子 下边 有 一 只 猫 。'), S('椅子 下边 在 一 只 猫 。'), S('一 只 猫 有 椅子 下边 。'), S('一 只 猫 在 椅子 下边 。')],
        ['Benar. Isi tempat yang baru disebut: tempat + 有 + {一 只 猫:一只猫}. ' + ex(S('桌子 上 有 一 本 书 。'), '{上:Di atas} {桌子:meja} {有:ada} satu {本:buah} {书:buku}.'),
         '在 tidak diikuti benda baru; setelah 在 harus ada tempat. ' + ex(S('猫 在 椅子 下边 。'), '{猫:Kucing} {在:berada} di {下边:bawah} {椅子:kursi}.'),
         '有 tidak dipakai dengan benda di depan lalu tempat. ' + ex(S('房间 里 有 椅子 。'), 'Di {里:dalam} {房间:kamar} {有:ada} {椅子:kursi}.'),
         '“一只猫” baru dan tidak tertentu, jadi biasanya tidak dijadikan pokok kalimat dengan 在. Untuk kucing tertentu: 我的猫在椅子下边. ' + ex(S('我 的 书 不 在 这里 。'), '{书:Buku}{我:ku} {不:tidak} {在:berada} di {这里:sini}.')],
        'Benda baru/umum dalam sebuah tempat → 有. Benda tertentu → 在.')
    add('“Aku tinggal di sini.” dalam bahasa Mandarin adalah …',
        [S('我 住 在 这里 。'), S('我 住 有 这里 。'), S('这里 住 在 我 。'), S('我 住 在 哪里 。')],
        ['Benar. {住:住} + 在 + tempat. ' + ex(S('我 住 在 学校 后边 。'), '{我:Aku} {住:tinggal} di {后边:belakang} {学校:sekolah}.'),
         '有 berarti “ada/punya”, bukan kata depan tempat; yang dipakai 在. ' + ex(S('桌子 上 有 书 。'), '{上:Di atas} {桌子:meja} ada {书:buku}.'),
         'Subjek 我 harus di depan kata kerja 住; “di sini” sebagai tempat berada setelah 住在. ' + ex(S('他 住 在 那里 。'), '{他:Dia} {住:tinggal} di {那里:sana}.'),
         '哪里 menanyakan tempat (“di mana”), bukan menyatakan “di sini”. ' + ex(S('你 住 在 哪里 ？'), '{你:Kamu} {住:tinggal} di {哪里:mana}?')],
        '住 + 在 + tempat. Tanya: 你住在哪里？')
    add('“Barang-barang itu milik dia.” dalam bahasa Mandarin adalah …',
        [S('那些 东西 是 他 的 。'), S('那 东西 们 是 他 的 。'), S('那里 东西 是 他 的 。'), S('有的 东西 是 他 的 。')],
        ['Benar. {那些:那些} sudah jamak dan langsung diikuti benda. ' + ex(S('这些 书 都 是 我 的 。'), '{这些:Ini} {书:buku} {都:semuanya} {是:adalah} milikku.'),
         '们 hanya dipakai untuk orang (我们, 朋友们), bukan untuk benda. ' + ex(S('我们 都 在 房间 里 。'), '{我们:Kami} {都:semuanya} {在:berada} di {里:dalam} {房间:kamar}.'),
         '那里 berarti “di sana” (tempat), bukan “itu” untuk benda jamak. ' + ex(S('他 住 在 那里 。'), '{他:Dia} {住:tinggal} di {那里:sana}.'),
         '有的 = sebagian/ada yang, maknanya berubah menjadi “sebagian barang milik dia”. ' + ex(S('有的 大 ， 有的 小 。'), '{有的:Ada yang} {大:besar}, {有的:ada yang} {小:kecil}.')],
        'Jamak benda: 这些/那些 + benda (tanpa 们).')
    add('“Ada yang kecil, ada yang besar.” dalam bahasa Mandarin adalah …',
        [S('有的 小 ， 有的 大 。'), S('这些 小 ， 那些 大 。'), S('有 小 ， 有 大 。'), S('那里 小 ， 这里 大 。')],
        ['Benar. {有的:有的} … 有的 … = ada yang …, ada yang …. ' + ex(S('房间 里 有 很 多 书 ， 有的 大 ， 有的 小 。'), 'Di {里:dalam} {房间:kamar} {有:ada} {很:sangat} {多:banyak} {书:buku}, {有的:ada yang} {大:besar}, {有的:ada yang} {小:kecil}.'),
         '这些 … 那些 … menunjuk dua kelompok tertentu (“yang ini kecil, yang itu besar”), bukan “sebagian”. ' + ex(S('这些 书 都 是 我 的 。'), '{这些:Ini} {书:buku} {都:semuanya} {是:adalah} milikku.'),
         '有 saja tidak bisa menjadi “ada yang”; harus 有的. ' + ex(S('桌子 上 有 书 。'), '{上:Di atas} {桌子:meja} {有:ada} {书:buku}.'),
         '那里/这里 = tempat (di sana/di sini), bukan “sebagian”. ' + ex(S('我 住 在 这里 。'), '{我:Aku} {住:tinggal} di {这里:sini}.')],
        '有的 …，有的 … = ada yang …, ada yang ….')
    add('“Aku sedang mencari ponselku.” dalam bahasa Mandarin adalah …',
        [S('我 在 找 我 的 手机 。'), S('我 找 在 我 的 手机 。'), S('我 的 手机 在 找 我 。'), S('我 在 找 在 我 的 手机 。')],
        ['Benar. 在 + {找:找} = sedang mencari. ' + ex(S('你 在 找 什么 ？'), '{你:Kamu} {在:sedang} {找:mencari} {什么:apa}?'),
         '在 untuk “sedang” harus di depan kata kerja 找. ' + ex(S('我 在 找 我 的 书 。'), '{我:Aku} {在:sedang} {找:mencari} {书:buku}ku.'),
         'Susunan subjek terbalik: ini berarti “ponselku sedang mencariku”. ' + ex(S('我 的 手机 在 桌子 上 。'), '{手机:Ponsel}{我:ku} {在:berada} di {上:atas} {桌子:meja}.'),
         '在 tidak diulang dua kali; satu 在 untuk “sedang”, tempat dinyatakan terpisah bila perlu. ' + ex(S('他 在 学校 外边 。'), '{他:Dia} {在:berada} di {外边:luar} {学校:sekolah}.')],
        'Sedang melakukan: 在 + kata kerja, tanpa 了.')
    add('“Ini ponselnya (milik dia).” dalam bahasa Mandarin adalah …',
        [S('这 是 他 的 手机 。'), S('这 是 手机 他 的 。'), S('这 的 是 他 手机 。'), S('这 是 他 手机 的 。')],
        ['Benar. Pemilik + 的 + {手机:手机}. ' + ex(S('那 是 老师 的 书 。'), '{那:Itu} {是:adalah} {书:buku} {老师:guru}.'),
         'Pemilik harus di depan benda, bukan sesudahnya. ' + ex(S('这 是 我 的 手机 。'), '{这:Ini} {是:adalah} {手机:ponsel}{我:ku}.'),
         '的 harus berada di antara pemilik dan benda, bukan setelah 这. ' + ex(S('这 是 谁 的 东西 ？'), '{这:Ini} {是:adalah} {东西:barang} {谁:siapa}?'),
         '的 tidak ditaruh di akhir setelah benda; urutannya pemilik + 的 + benda. ' + ex(S('那 是 我 的 书 。'), '{那:Itu} {是:adalah} {书:buku}{我:ku}.')],
        'Pemilik + 的 + benda: 他的手机, 老师的书.')
    add('“Aku ada di dalam kamar.” dalam bahasa Mandarin adalah …',
        [S('我 在 房间 里 。'), S('我 在 里 房间 。'), S('我 里 房间 在 。'), S('我 有 房间 里 。')],
        ['Benar. 在 + {房间:房间} + {里:里}. ' + ex(S('我 的 猫 在 椅子 下边 。'), '{猫:Kucing}{我:ku} {在:berada} di {下边:bawah} {椅子:kursi}.'),
         'Kata arah SETELAH tempat: 房间里, bukan 里房间. ' + ex(S('手机 在 桌子 上 。'), '{手机:Ponsel} {在:berada} di {上:atas} {桌子:meja}.'),
         '在 harus di depan frasa tempat, bukan di akhir. ' + ex(S('他 在 学校 外边 。'), '{他:Dia} {在:berada} di {外边:luar} {学校:sekolah}.'),
         '有 dipakai untuk “ada/punya” dengan tempat di depan: 房间里有… . ' + ex(S('房间 里 有 电视 。'), 'Di {里:dalam} {房间:kamar} {有:ada} {电视:TV}.')],
        'Orang/benda + 在 + tempat + kata arah.')
    return dict(t='mcq', title='Pilihan ganda: kata arah, 有 vs 在, 这里/那里/这些/那些/有的, 的, 住在, 找', instr='Pilih satu jawaban. Pembahasan muncul setelah menjawab.', qs=qs)


def fill_g():
    qs = []

    def add(q, ans, show, e, hint, tip): qs.append(dict(q=q, ans=ans, show=show, e=kw(e), hint=hint, tip=tip))
    add('手机在桌子___。 (di atas; hanzi atau pinyin)', ['shang', '上', 'shangbian', '上边', 'shang bian'], 'shàng (上)', '{上:上} setelah benda = di atas. ' + ex(S('我 的 书 在 椅子 上 。'), '{书:Buku}{我:ku} {在:berada} di {上:atas} {椅子:kursi}.'), 'tanpa nada, spasi boleh', 'Benda + 在 + tempat + 上.')
    add('房间___有桌子和椅子。 (di dalam; hanzi atau pinyin)', ['li', '里', 'libian', '里边'], 'lǐ (里)', '{里:里} setelah tempat = di dalam. ' + ex(S('我 在 房间 里 。'), '{我:Aku} {在:berada} di {里:dalam} {房间:kamar}.'), 'tanpa nada', '房间里, 学校里, 家里.')
    add('我的猫在椅子___。 (di bawah; hanzi atau pinyin)', ['xia', '下', 'xiabian', '下边', 'xia bian'], 'xià (下)', '{下:下} atau 下边 = bawah. ' + ex(S('猫 在 椅子 下边 。'), '{猫:Kucing} {在:berada} di {下边:bawah} {椅子:kursi}.'), 'tanpa nada, spasi boleh', '上 ↔ 下, 前 ↔ 后, 里 ↔ 外.')
    add('我住___这里。 (di; hanzi atau pinyin)', ['zai', '在'], 'zài (在)', '住 + {在:在} + tempat. ' + ex(S('我 住 在 学校 后边 。'), '{我:Aku} {住:tinggal} di {后边:belakang} {学校:sekolah}.'), 'tanpa nada', '住在 + tempat.')
    add('桌子上___一本书。 (ada; hanzi atau pinyin)', ['you', '有'], 'yǒu (有)', 'Tempat + {有:有} + benda baru. ' + ex(S('房间 里 有 椅子 。'), 'Di {里:dalam} {房间:kamar} {有:ada} {椅子:kursi}.'), 'tanpa nada', 'Isi tempat = 有; benda tertentu = 在.')
    add('我的手机在___？ (di mana; hanzi atau pinyin)', ['nali', '哪里', 'nar', '哪儿', 'na li', 'nar'], 'nǎlǐ (哪里) atau nǎr (哪儿)', '{哪里:哪里} = di mana. ' + ex(S('你 住 在 哪里 ？'), '{你:Kamu} {住:tinggal} di {哪里:mana}?'), 'tanpa nada, spasi boleh', '哪里 (formal), 哪儿 (sehari-hari).')
    add('___书都是我的。 (buku-buku ini, jamak; hanzi atau pinyin)', ['zhexie', '这些', 'zhe xie'], 'zhèxiē (这些)', '{这些:这些} + benda = ini-ini (jamak). ' + ex(S('那些 东西 是 谁 的 ？'), '{那些:Itu} {东西:barang} {是:adalah} milik {谁:siapa}?'), 'tanpa nada, spasi boleh', '这些书, 那些东西, tanpa 们.')
    add('你在___什么？ (mencari; hanzi atau pinyin)', ['zhao', '找'], 'zhǎo (找)', '在 + {找:找} = sedang mencari. ' + ex(S('我 在 找 我 的 书 。'), '{我:Aku} {在:sedang} {找:mencari} {书:buku}ku.'), 'tanpa nada', '找 = mencari.')
    return dict(t='fill', title='Isian', instr='Ketik jawaban lalu tekan Periksa. Pinyin tanpa nada diterima.', qs=qs)


def writing():
    m = S('我 住 在 一 个 小 房间 里 。 房间 里 有 桌子 和 椅子 。 桌子 上 有 我 的 电脑 和 书 。 我 的 手机 在 椅子 上 。 这些 都 是 我 的 东西 。')
    tr = '{我:Aku} {住:tinggal} di sebuah {小:kecil} {房间:kamar}. Di {房间:kamar} ada {桌子:meja} dan {椅子:kursi}. Di {上:atas} {桌子:meja} ada komputer dan {书:buku}ku. {手机:Ponsel}{我:ku} ada di {上:atas} {椅子:kursi}. {这些:Ini semua} {都:semuanya} {是:adalah} {东西:barang}ku.'
    prompt = ('Kamu memperkenalkan kamarmu kepada teman lewat pesan. Tulis 3 sampai 6 kalimat sederhana: (1) kamu tinggal di mana (我住在……), (2) apa yang ada di kamarmu dengan tempat + 有 + benda (房间里有桌子和椅子), (3) letak satu benda dengan kata arah (桌子上有……, 我的手机在椅子上), dan (4) bila bisa, tutup dengan 这些/那些 atau 有的……，有的……. '
              'Pakai kata hari ini bila bisa (房间, 桌子, 椅子, 手机, 东西, 住, 找, 这里, 那里, 哪里, 这边, 那边, 这些, 那些, 有的) dan kata lama (电脑, 杯子, 书, 家, 电视, 的, 在, 有).')
    copy = ('Tingkat: HSK 1 (Mandarin, Fase 1)\nKelas: Grammar+Writing 24, Selasa 15 Desember 2026\nSoal: ' + prompt + '\n\nJawaban saya:\n{{ANSWER}}\n\n'
            'Tolong koreksi jawaban saya: tunjukkan setiap kesalahan beserta alasannya, tuliskan versi perbaikannya (hanzi plus pinyin), beri skor per kriteria (isi, pola, kosakata, hanzi dan tanda baca), dan beri 3 catatan prioritas untuk latihan berikutnya.')
    return dict(t='writing', title='Writing: ceritakan kamarmu kepada teman', level='HSK 1: 3 sampai 6 kalimat sederhana', prompt=prompt, placeholder='Contoh awal: 我住在……',
        checks=[dict(label='3 sampai 6 kalimat', kind='sent', min=3, max=6),
                dict(label='Memakai 住 (tinggal) atau 房间', kind='re', re='住|房间'),
                dict(label='Memakai kata arah (上/下/里/外/前/后)', kind='re', re='[上下里外前后]'),
                dict(label='Memakai 有 (isi tempat) atau 在 (letak benda)', kind='re', re='有|在'),
                dict(label='Memakai 的 (milik)', kind='re', re='的'),
                dict(label='Memakai 这些/那些/这里/那里/有的', kind='re', re='这些|那些|这里|那里|有的|这边|那边'),
                dict(label='Berakhir dengan tanda baca (。！？)', kind='end')],
        model=m.glyph() + '<br><span class="ir" lang="id">' + m.tr(tr) + '</span><br><span class="ir">' + m.py + '</span>',
        rubric=['Isi (2 poin): tinggal di mana, apa saja isi kamar, letak satu atau dua benda, dan penutup dengan kata tunjuk.',
                'Pola (2 poin): kata arah SETELAH benda (桌子上, 房间里); 房间里有 + benda (isi) dan 手机在 + tempat (letak); 住在 + tempat; pemilik + 的 + benda; 这些 + benda tanpa 们.',
                'Kosakata (1 poin): memakai kata dari kelas hari ini (房间, 桌子, 椅子, 手机, 东西, 住, 找, 这里, 那里, 哪里, 这边, 那边, 这些, 那些, 有的).'],
        copy=copy)


# ---------- 5 soal: buat kalimat dari vocab hari ini ----------
KAL = [
 dict(hz='住', py='zhù', ar='tinggal', cls='kata kerja', ctx='Katakan di mana kamu tinggal (di belakang sekolah, atau tempat lain yang kamu pilih).', re='住', minc=5,
      model=S('我 住 在 学校 后边 。'), tr='{我:Aku} {住:tinggal} di {后边:belakang} {学校:sekolah}.',
      note='住 + 在 + tempat. Tanya: 你住在哪里？ Kata arah (后边, 前边, 里) SETELAH tempat.', err='我 住 学校 后边 在 (在 harus sebelum tempat: 我住在学校后边).'),
 dict(hz='找', py='zhǎo', ar='mencari', cls='kata kerja', ctx='Katakan bahwa kamu sedang mencari bukumu.', re='找', minc=6,
      model=S('我 在 找 我 的 书 。'), tr='{我:Aku} {在:sedang} {找:mencari} {书:buku}ku.',
      note='在 + 找 = sedang mencari (tanpa 了). Tanya: 你在找什么？ Benda milikmu: 我的书.', err='我 找 在 我 的 书 (在 untuk “sedang” harus di depan 找: 我在找我的书).'),
 dict(hz='手机', py='shǒu jī', ar='ponsel', cls='kata benda', ctx='Katakan bahwa ponselmu ada di atas meja.', re='手机', minc=6,
      model=S('我 的 手机 在 桌子 上 。'), tr='{手机:Ponsel}{我:ku} {在:berada} di {上:atas} {桌子:meja}.',
      note='Benda tertentu + 在 + tempat + kata arah. Pemilik + 的 + 手机 (我的手机).', err='手机 有 桌子 上 (benda tertentu pakai 在, bukan 有).'),
 dict(hz='这里', py='zhè lǐ', ar='di sini', cls='kata tunjuk tempat', ctx='Katakan bahwa di sini ada banyak buku.', re='这里', minc=6,
      model=S('这里 有 很 多 书 。'), tr='{这里:Di sini} {有:ada} {很:sangat} {多:banyak} {书:buku}.',
      note='这里 = di sini (sehari-hari 这儿). Di awal kalimat menjadi tempat: 这里 + 有 + benda.', err='这里 书 有 很 多 (tempat + 有 + benda: 这里有很多书).'),
 dict(hz='有的', py='yǒu de', ar='ada yang; sebagian', cls='kata tunjuk', ctx='Katakan bahwa di mejamu ada beberapa gelas, ada yang besar, ada yang kecil.', re='有的', minc=10,
      model=S('桌子 上 有 杯子 ， 有的 大 ， 有的 小 。'), tr='{上:Di atas} {桌子:meja} ada {杯子:gelas}, {有的:ada yang} {大:besar}, {有的:ada yang} {小:kecil}.',
      note='有的 … 有的 … = ada yang …, ada yang …. 有的 langsung diikuti kata sifat atau benda; tidak pakai 们.', err='有 大 ， 有 小 (harus 有的: 有的大，有的小).'),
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
    head = ('Tingkat: HSK 1 (Mandarin, Fase 1)\nKelas: Grammar+Writing 24, Selasa 15 Desember 2026 (tema Di Rumah: Kamar dan Barang)\n'
            'Latihan: buat SATU kalimat HSK 1 dalam bahasa Mandarin untuk tiap kata vocab hari ini (boleh memakai pola grammar hari ini).\n')
    tail = ('\nTolong koreksi tiap kalimat saya: tunjukkan kesalahan beserta alasannya, tuliskan versi perbaikannya (hanzi plus pinyin), beri skor per kriteria (kata target dipakai dengan tepat, pola/urutan kata, kosakata HSK 1, hanzi dan tanda baca), '
            'lalu beri 3 catatan prioritas untuk latihan berikutnya.')
    return dict(t='kalimat', title='Buat kalimat dari vocab hari ini', level='HSK 1: 5 kalimat, satu kata per soal',
                intro='Tulis SATU kalimat bahasa Mandarin yang memakai kata target di tiap soal. Boleh juga memakai pola grammar hari ini (kata arah, 有 vs 在, 这里/那里/这些/有的, 的, 住在, 在 + 找). Cek mandiri hanya berupa centang per kriteria karena kalimat bebas tidak bisa dinilai benar/salah mutlak; hasil lengkapnya dikoreksi Claude lewat tombol salin di bawah.',
                items=items, allowed=allowed, copy_head=head, copy_tail=tail)


def build():
    data = {'tabs': [{'id': 'pola', 'label': '1 · Pola', 'blocks': [{'t': 'html', 'html': pola()}]},
                     {'id': 'latihan', 'label': '2 · Latihan', 'blocks': [mcq_g(), fill_g()]},
                     {'id': 'writing', 'label': '3 · Writing', 'blocks': [writing()]},
                     {'id': 'kalimat', 'label': '4 · Kalimat Vocab', 'blocks': [kalimat()]}]}
    shell = ROOT + '/grammar-writing-8/2026-12/grammar-writing-8_kamis_3_12_2026.html'
    sub = 'Fase 1, Selasa 15 Desember 2026. Pola utama kata arah (桌子上, 房间里) dan 有 vs 在; pola pendukung 这里/那里/这些/那些/有的, 的 dan 住在, serta 在 + 找 dan 哪里. Tema di rumah, kamar dan barang, sama dengan Listening 25 dan Vocab 24. Latihan, tugas Writing, lalu 5 soal membuat kalimat dari vocab hari ini.'
    how = ['Baca tab Pola dulu. Ada bentuk Formal dan Sehari-hari.', 'Kerjakan Latihan (pilihan ganda dan isian). Jawaban salah dibahas lengkap.', 'Tulis di tab Writing dan tab Kalimat Vocab, cek mandiri, lalu salin untuk dikoreksi Claude di Project khusus.']
    footer = ('Sumber/acuan: silabus HSK 3.0 (2025), butir grammar HSK 1 (repo krmanik/HSK-3.0, “HSK Grammar/HSK 1.txt”): 方位名词 上、下、里、外、前、后; 介词 在; 指示代词 这里、那里、这些、那些、有的; 疑问代词 哪里、哪些; 结构助词 的; 语气助词 呢. '
              'Ide topik perbandingan 有 vs 在 dari halaman indeks grammar Mandarin Bean; penjelasan dan contoh ditulis sendiri. Kata yang dipakai hanya dari kosakata HSK 1, Vocab 24, dan kelas sebelumnya. Kelas dibuat dengan bantuan Claude.')
    T = 'kata arah, 有 vs 在, 这里/那里/这些/有的, 的, 住在, 找'
    shell_data_page(shell, OUT, 'Grammar+Writing 24 · Mandarin HSK 1 · ' + T, 'Grammar+Writing 24: Mandarin HSK 1 · ' + T, sub, how, footer, data)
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
