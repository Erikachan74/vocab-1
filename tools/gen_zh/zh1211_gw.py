import sys, os, re, json, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zhlib
from zhlib import *
import zh1211_s
from zh1211_s import S, disp
ROOT = '/home/claude/vocab-1'
OUT = ROOT + '/grammar-writing-20/2026-12/grammar-writing-20_jumat_11_12_2026.html'
H1 = json.load(open('/tmp/hsk/New HSK (2025)/hsk_all_words.json'))['hsk1']


def head_glyphs(sents, sep=' / '):
    return sep.join(x if isinstance(x, str) else x.glyph() for x in sents)


def fs(s): return s.glyph() + ' (' + s.py + ')'


def art(heads, mean, exs, note):
    e = ''.join('<div class="exl"><div class="zhq">%s</div><div class="gloss" lang="id">%s</div></div>' % (s.glyph(), s.tr(t)) for s, t in exs)
    return '<article class="gp"><h4 class="gph">%s</h4><p class="mean" lang="id">%s</p><div class="exs">%s</div><p class="note" lang="id">%s</p></article>' % (head_glyphs(heads), mean, e, note)


def pola():
    a1 = art([S('我 喜欢 唱 歌'), S('我 爱 猫')],
        'Pola utama 1: menyatakan kesukaan (butir HSK 1: 动词谓语句 dengan 宾语). Susunan: Subjek + 喜欢/爱 + kata kerja atau kata benda. 喜欢 (xǐ huan) = suka; 爱 (ài) lebih kuat = sangat suka/sayang, sering untuk hobi dan hewan kesayangan. Sesudahnya boleh kata kerja (喜欢唱歌 = suka bernyanyi, 唱 = menyanyi + 歌 = lagu) atau kata benda (爱猫). Negatif: 不喜欢 (bukan 没喜欢). “Sangat”: 很/非常 ditaruh di DEPAN 喜欢. Tanya: 你喜欢…吗？ atau 你喜欢什么？',
        [(S('我 喜欢 唱 歌 。'), '{我:Aku} {喜欢:suka} {唱:menyanyikan} {歌:lagu}.'), (S('妹妹 爱 猫 。'), '{妹妹:Adikku} {爱:sangat sayang} {猫:kucing}.'),
         (S('我 不 喜欢 看 电影 。'), '{我:Aku} tidak {喜欢:suka} menonton {电影:film}.'), (S('我 非常 喜欢 听 歌 。'), '{我:Aku} sangat {喜欢:suka} {听:mendengarkan} {歌:lagu}.'),
         (S('你 喜欢 什么 ？'), '{你:Kamu} {喜欢:suka} apa?')],
        'Formal: ' + fs(S('我 非常 喜欢 看 电影 。')) + ' = Aku sangat menyukai menonton film. Sehari-hari: ' + fs(S('我 爱 看 电影 ！')) + ' = Aku suka banget nonton film! Salah umum: 我喜欢非常看电影 (非常 harus di depan 喜欢: 我非常喜欢看电影) dan 我没喜欢猫 (negatif 喜欢 memakai 不: 我不喜欢猫).')
    a2 = art([S('我 会 写 汉字'), S('你 能 来 吗 ？')],
        'Pola utama 2: 会, 能, dan 可以 (butir HSK 1: 能愿动词 会、能 dan 可以). 会 (huì) = bisa karena sudah belajar/menguasai (keterampilan): 我会写汉字 = aku bisa menulis hanzi. Lawannya 不会 = tidak bisa/belum menguasai. 能 (néng) = bisa karena keadaan atau kemampuan saat ini mengizinkan: 今天我不能去 = hari ini aku tidak bisa pergi. 可以 (kě yǐ) = boleh (izin), sudah kamu pelajari di Kamis. Susunan: Subjek + 会/能/可以 + kata kerja (+ benda). Negatif: 不 SEBELUM 会/能/可以. Tanya: 你会…吗？ Jawab singkat: 会 / 不会.',
        [(S('我 会 说 汉语 。'), '{我:Aku} {会:bisa} {说:berbicara} {汉语:bahasa Mandarin}.'), (S('我 会 写 汉字 ， 不 会 唱 歌 。'), '{我:Aku} {会:bisa} {写:menulis} {汉字:hanzi}, tidak bisa {唱:menyanyi}.'),
         (S('你 会 说 汉语 吗 ？'), '{你:Kamu} {会:bisa} {说:berbicara} {汉语:bahasa Mandarin}?'), (S('今天 我 不 能 去 ， 我 要 工作 。'), '{今天:Hari ini} {我:aku} tidak bisa {去:pergi}, aku harus {工作:bekerja}.'),
         (S('这儿 不 可以 玩 。'), 'Di sini tidak {可以:boleh} {玩:bermain}.')],
        'Formal: ' + fs(S('请问 ， 你 会 说 汉语 吗 ？')) + ' = Permisi, apakah kamu bisa berbahasa Mandarin? Sehari-hari: ' + fs(S('你 会 说 汉语 吧 ？')) + ' = Kamu bisa bahasa Mandarin, kan? Salah umum: 我写会汉字 (会 harus di depan kata kerja: 我会写汉字) dan 我会不唱歌 (negatif di depan: 我不会唱歌).')
    a3 = art([S('一|yì 只 狗'), S('两 本 书')],
        'Pola pendukung 1: kata penggolong (butir HSK 1: 名量词 只、本、个 dalam 数量短语作定语). Susunan: angka + penggolong + benda: 一只狗 (seekor anjing), 三本书 (tiga buku), 两个朋友. Penggolong mengikuti jenis benda: 只 (zhī) untuk hewan, 本 (běn) untuk buku, 个 (gè) penggolong umum. “Dua” sebelum penggolong = 两 (bukan 二). Tanya jumlah: 几 + penggolong + benda. Penunjuk: 这/那 + penggolong + benda (这只猫, 那本书). 一 dibaca yì sebelum 只/本 (nada 1 dan 3) dan yí sebelum 个 (nada 4).',
        [(S('我 有 一|yì 只 狗 。'), '{我:Aku} {有:punya} se{只:ekor} {狗:anjing}.'), (S('她 有 两 只 猫 。'), '{她:Dia} {有:punya} dua {只:ekor} {猫:kucing}.'),
         (S('这 本 书 是 我 的 。'), '{这:Buku ini} milik{我:ku}.'), (S('你 有 几 只 猫 ？'), '{你:Kamu} {有:punya} berapa {只:ekor} {猫:kucing}?'),
         (S('那 只 狗 很 大 。'), '{那:Anjing itu} {很:sangat} {大:besar}.')],
        'Formal: ' + fs(S('请问 ， 这 是 您 的 狗 吗 ？')) + ' = Permisi, apakah ini anjing Anda? Sehari-hari: ' + fs(S('这 是 你 的 狗 吗 ？')) + ' = Ini anjingmu? Salah umum: 我有二只猫 (sebelum penggolong pakai 两: 我有两只猫), 我有三书 (penggolong tidak boleh dihilangkan: 三本书) dan 一个狗 (hewan memakai 只: 一只狗).')
    a4 = art([S('好 听'), S('太 好吃 了')],
        'Pola pendukung 2: 好 + kata kerja = enak/layak …: 好听 (enak didengar), 好看 (enak dilihat, bagus), 好玩儿 (asyik, seru), 好吃 (enak dimakan). Semuanya kata sifat, jadi dipakai TANPA 是: 这本书很好看 (bukan 是很好看). Penguat di depan kata sifat: 很, 非常, 真 (sungguh) dan 太…了 (… sekali, banget; sering berupa seruan). Butir HSK 1: 形容词谓语句 dan 程度副词 很、非常、真、太. Negatif: 不好听. Kata sifat tanpa penguat terasa membandingkan, jadi biasanya pakai 很.',
        [(S('你 唱 歌 真 好听 ！'), '{你:Kamu} {唱:menyanyi} {歌:lagu} {真:sungguh} {好听:merdu}!'), (S('这 本 书 很 好看 。'), '{这:Buku ini} {很:sangat} {好看:bagus}.'),
         (S('这 只 猫 太 好玩儿 了 ！'), '{这:Kucing ini} {太:sangat} {好玩儿:lucu dan seru}!'), (S('苹果 非常 好吃 。'), '{苹果:Apel} {非常:sangat} {好吃:enak}.')],
        'Formal: ' + fs(S('你 唱 歌 非常 好听 。')) + ' = Nyanyianmu sangat merdu. Sehari-hari: ' + fs(S('你 唱 歌 太 好听 了 ！')) + ' = Suaramu bagus banget! Salah umum: 这本书是很好看 (kata sifat tidak memakai 是: 这本书很好看) dan 太好吃 tanpa 了 pada seruan (太好吃了！).')
    a5 = art([S('我 也 喜欢'), S('我们 都 喜欢')],
        'Pola pendukung 3: 也 (yě) = juga dan 都 (dōu) = semua (butir HSK 1: 关联副词 也, 范围副词 都). Keduanya kata keterangan: letaknya SESUDAH subjek dan SEBELUM kata kerja/kata sifat: 我也喜欢猫. 都 merangkum subjek jamak (我们都…, 他们都…, 我和朋友都…), jadi subjeknya harus disebut dulu. Bila dipakai bersama: 也 + 都 (他们也都喜欢狗), 也 lebih dulu. 也 tidak ditaruh di akhir kalimat seperti “juga” dalam bahasa Indonesia, dan sebelum 不 ia ditaruh di depannya (朋友也不会).',
        [(S('我 也 喜欢 猫 。'), '{我:Aku} {也:juga} {喜欢:suka} {猫:kucing}.'), (S('我们 都 喜欢 听 歌 。'), '{我们:Kami} {都:semua} {喜欢:suka} {听:mendengarkan} {歌:lagu}.'),
         (S('我 和 朋友 都 喜欢 看 电影 。'), '{我:Aku} {和:dan} {朋友:temanku} {都:semua} {喜欢:suka} menonton {电影:film}.'), (S('他们 也 都 喜欢 狗 。'), '{他们:Mereka} {也:juga} {都:semua} {喜欢:suka} {狗:anjing}.'),
         (S('我 不 会 唱 歌 ， 朋友 也 不 会 。'), '{我:Aku} tidak bisa {唱:menyanyi}, {朋友:temanku} {也:juga} tidak bisa.')],
        'Formal: ' + fs(S('我 和 朋友 都 喜欢 看 电影 。')) + ' = Aku dan temanku sama-sama suka menonton film. Sehari-hari: ' + fs(S('我 朋友 也 喜欢 看 电影 ！')) + ' = Temanku juga suka nonton film! Salah umum: 我喜欢猫也 (也 harus di depan kata kerja: 我也喜欢猫) dan 都我们喜欢 (都 sesudah subjek: 我们都喜欢).')
    return ('<h3 lang="id">Pola utama: 喜欢/爱 dan 会, 能, 可以; pola pendukung: penggolong 只/本/个, 好 + kata kerja, 也 dan 都</h3><p class="instr" lang="id">Tema sama dengan Listening 21 dan Vocab 20 hari ini: hobi dan hewan peliharaan. Butir resmi HSK 1 (silabus 2025, acuan krmanik/HSK-3.0 “HSK Grammar/HSK 1.txt”): 动词谓语句, 能愿动词 会、能、可以, 名量词 只、本、个, 形容词谓语句 + 程度副词 很、非常、真、太, 范围副词 都, 关联副词 也. Tiap pola ada pasangan Formal dan Sehari-hari.</p>'
            '<div class="exs" style="gap:12px">' + a1 + a2 + a3 + a4 + a5 + '</div>')


_RNG = random.Random(1211)


def mcq_g():
    qs = []

    def add(q, items, why, tip):
        """items[0] = jawaban benar; urutan opsi diacak (seed tetap) dan pembahasan ikut diacak."""
        idx = list(range(len(items)))
        _RNG.shuffle(idx)
        opts = [items[i].glyph() for i in idx]
        ans = idx.index(0)
        qs.append(dict(q=q, opts=opts, ans=ans, why=[kw(why[i]) for i in idx], tip=tip))

    add('“Aku suka bernyanyi.” dalam bahasa Mandarin adalah …',
        [S('我 喜欢 唱 歌 。'), S('我 唱 歌 喜欢 。'), S('我 喜欢 非常 唱 歌 。'), S('我 是 喜欢 唱 歌 。')],
        ['Benar. Subjek + {喜欢:喜欢} + kata kerja (+ benda). ' + ex(S('我 喜欢 唱 歌 。'), '{我:Aku} {喜欢:suka} {唱:menyanyikan} {歌:lagu}.'),
         '喜欢 harus di depan kata kerja yang disukai, bukan di akhir. ' + ex(S('我 喜欢 听 歌 。'), '{我:Aku} {喜欢:suka} {听:mendengarkan} {歌:lagu}.'),
         '“Sangat” (非常) ditaruh di depan 喜欢, bukan di antara 喜欢 dan kata kerja. ' + ex(S('我 非常 喜欢 唱 歌 。'), '{我:Aku} sangat {喜欢:suka} {唱:menyanyikan} {歌:lagu}.'),
         '喜欢 sudah kata kerja; 是 tidak diperlukan. ' + ex(S('妹妹 喜欢 看 电影 。'), '{妹妹:Adikku} {喜欢:suka} menonton {电影:film}.')],
        'Rumus: Subjek + 喜欢 + kata kerja/benda. Penguat (很, 非常) di depan 喜欢.')
    add('“Aku tidak suka kucing.” dalam bahasa Mandarin adalah …',
        [S('我 不 喜欢 猫 。'), S('我 没 喜欢 猫 。'), S('我 喜欢 不 猫 。'), S('我 不 是 喜欢 猫 。')],
        ['Benar. Negatif 喜欢 memakai 不, ditaruh di depannya. ' + ex(S('我 不 喜欢 猫 。'), '{我:Aku} tidak {喜欢:suka} {猫:kucing}.'),
         '没 menegasikan 有 atau kejadian yang sudah lewat; sikap suka/tidak suka memakai 不. ' + ex(S('我 没 有 猫 。'), '{我:Aku} tidak {有:punya} {猫:kucing}.'),
         '不 harus di depan 喜欢, bukan di depan benda. ' + ex(S('他 不 喜欢 狗 。'), '{他:Dia} tidak {喜欢:suka} {狗:anjing}.'),
         '喜欢 tidak memakai 是. ' + ex(S('我 爱 猫 。'), '{我:Aku} {爱:sangat sayang} {猫:kucing}.')],
        '不 + 喜欢 = tidak suka. 没 dipakai untuk 有 (没有) dan peristiwa yang sudah lewat.')
    add('“Aku bisa menulis hanzi (karena sudah belajar).” dalam bahasa Mandarin adalah …',
        [S('我 会 写 汉字 。'), S('我 写 会 汉字 。'), S('我 会 不 写 汉字 。'), S('我 想 写 汉字 。')],
        ['Benar. {会:会} + kata kerja = bisa karena sudah belajar. ' + ex(S('我 会 写 汉字 。'), '{我:Aku} {会:bisa} {写:menulis} {汉字:hanzi}.'),
         '会 harus di depan kata kerja 写. ' + ex(S('我 会 说 汉语 。'), '{我:Aku} {会:bisa} {说:berbicara} {汉语:bahasa Mandarin}.'),
         '“会不写” berarti sebaliknya (bisa tetapi tidak mau menulis); negatif 不 harus di depan 会: 不会写. ' + ex(S('我 不 会 写 汉字 。'), '{我:Aku} tidak {会:bisa} {写:menulis} {汉字:hanzi}.'),
         '想 = ingin, bukan “bisa”. Artinya “aku ingin menulis hanzi”. ' + ex(S('我 想 看 电影 。'), '{我:Aku} ingin menonton {电影:film}.')],
        '会 + kata kerja = punya keterampilan (hasil belajar); 想 = keinginan.')
    add('“Aku tidak bisa menyanyi (belum pernah belajar).” dalam bahasa Mandarin adalah …',
        [S('我 不 会 唱 歌 。'), S('我 会 不 唱 歌 。'), S('我 没 会 唱 歌 。'), S('我 不 能 唱 歌 。')],
        ['Benar. 不会 = tidak menguasai keterampilan. ' + ex(S('我 不 会 唱 歌 。'), '{我:Aku} tidak {会:bisa} {唱:menyanyi}.'),
         'Urutan terbalik: 不 harus di depan 会. ' + ex(S('我 不 会 写 汉字 。'), '{我:Aku} tidak {会:bisa} {写:menulis} {汉字:hanzi}.'),
         '没 tidak dipakai di depan 会 (没 untuk 有 dan peristiwa lampau). ' + ex(S('我 没 有 狗 。'), '{我:Aku} tidak {有:punya} {狗:anjing}.'),
         '不能 = tidak dapat karena keadaan (mis. sakit tenggorokan atau dilarang), bukan karena belum belajar. ' + ex(S('我 今天 不 能 唱 歌 。'), '{我:Aku} {今天:hari ini} tidak bisa {唱:menyanyi}.')],
        'Tidak punya keterampilan = 不会; terhalang keadaan = 不能; tidak boleh = 不可以.')
    add('Temanmu mengajak ke bioskop hari ini, tetapi kamu harus bekerja. “Hari ini aku tidak bisa pergi.” dalam bahasa Mandarin adalah …',
        [S('今天 我 不 能 去 。'), S('今天 我 不 会 去 。'), S('今天 我 能 不 去 。'), S('今天 我 不 可以 去 。')],
        ['Benar. 不能 = tidak bisa karena keadaan (ada pekerjaan). ' + ex(S('今天 我 不 能 去 ， 我 要 工作 。'), '{今天:Hari ini} {我:aku} tidak bisa {去:pergi}, aku harus {工作:bekerja}.'),
         '不会去 cenderung berarti “tidak akan pergi/tidak mungkin pergi”, bukan “tidak bisa karena sibuk”. ' + ex(S('我 不 会 唱 歌 。'), '{我:Aku} tidak {会:bisa} {唱:menyanyi}.'),
         '不 harus di depan 能: 不能, bukan 能不. ' + ex(S('你 能 来 吗 ？'), '{你:Kamu} bisa {来:datang}?'),
         '不可以 = tidak boleh (izin), seolah ada yang melarang. Kendala pekerjaan adalah keadaan, jadi 不能. ' + ex(S('这儿 不 可以 玩 。'), 'Di sini tidak {可以:boleh} {玩:bermain}.')],
        '能 = bisa karena keadaan; 会 = bisa karena keterampilan; 可以 = boleh.')
    add('“Aku punya dua ekor kucing.” dalam bahasa Mandarin adalah …',
        [S('我 有 两 只 猫 。'), S('我 有 二 只 猫 。'), S('我 有 两 猫 。'), S('我 有 两 本 猫 。')],
        ['Benar. 两 + {只:只} + {猫:猫}: angka + penggolong + benda. ' + ex(S('我 有 两 只 猫 。'), '{我:Aku} punya dua {只:ekor} {猫:kucing}.'),
         'Sebelum penggolong, “dua” memakai 两, bukan 二. ' + ex(S('她 有 两 只 猫 。'), '{她:Dia} punya dua {只:ekor} {猫:kucing}.'),
         'Penggolong tidak boleh dihilangkan di antara angka dan benda. ' + ex(S('他 有 一|yì 只 狗 。'), '{他:Dia} punya se{只:ekor} {狗:anjing}.'),
         '本 untuk buku, bukan hewan. ' + ex(S('我 有 三 本 书 。'), '{我:Aku} punya tiga {本:buah} {书:buku}.')],
        'Hewan: 只. Buku: 本. Dua sebelum penggolong: 两.')
    add('“Dia punya tiga buku.” dalam bahasa Mandarin adalah …',
        [S('他 有 三 本 书 。'), S('他 有 三 只 书 。'), S('他 有 三 书 。'), S('他 有 书 三 本 。')],
        ['Benar. 三 + {本:本} + {书:书}. ' + ex(S('他 有 三 本 书 。'), '{他:Dia} punya tiga {本:buah} {书:buku}.'),
         '只 dipakai untuk hewan, bukan buku. ' + ex(S('那 只 狗 很 大 。'), '{那:Anjing itu} {很:sangat} {大:besar}.'),
         'Penggolong wajib ada setelah angka. ' + ex(S('我 有 两 个 朋友 。'), '{我:Aku} punya dua {朋友:teman}.'),
         'Angka + penggolong harus di depan benda. ' + ex(S('这 本 书 很 好看 。'), '{这:Buku ini} {很:sangat} {好看:bagus}.')],
        'Rumus: angka + penggolong + benda. 本 untuk buku.')
    add('Memuji temanmu: “Nyanyianmu merdu sekali!” dalam bahasa Mandarin adalah …',
        [S('你 唱 歌 真 好听 ！'), S('你 唱 歌 是 好听 ！'), S('你 唱 歌 好听 真 ！'), S('你 唱 歌 真 好看 ！')],
        ['Benar. {真:真} + {好听:好听}: kata sifat dengan penguat, tanpa 是. ' + ex(S('你 唱 歌 真 好听 ！'), '{你:Kamu} {唱:menyanyi} {歌:lagu} {真:sungguh} {好听:merdu}!'),
         'Kata sifat tidak memakai 是 di depannya. ' + ex(S('这 本 书 很 好看 。'), '{这:Buku ini} {很:sangat} {好看:bagus}.'),
         'Penguat (真, 很, 非常) harus di depan kata sifat. ' + ex(S('苹果 非常 好吃 。'), '{苹果:Apel} {非常:sangat} {好吃:enak}.'),
         '好看 = enak dilihat; untuk suara/lagu pakai 好听. ' + ex(S('这 本 书 很 好看 。'), '{这:Buku ini} {很:sangat} {好看:bagus}.')],
        '好听 = enak didengar, 好看 = enak dilihat, 好吃 = enak dimakan, 好玩儿 = asyik.')
    add('“Apel ini enak sekali!” (seruan) dalam bahasa Mandarin adalah …',
        [S('这 个 苹果 太 好吃 了 ！'), S('这 个 苹果 很 太 好吃 了 ！'), S('这 个 苹果 好吃 太 了 ！'), S('这 个 苹果 是 太 好吃 了 ！')],
        ['Benar. {太:太} + kata sifat + 了 = … sekali. ' + ex(S('这 只 猫 太 好玩儿 了 ！'), '{这:Kucing ini} {太:sangat} {好玩儿:lucu dan seru}!'),
         'Dua penguat sekaligus tidak dipakai. ' + ex(S('苹果 非常 好吃 。'), '{苹果:Apel} {非常:sangat} {好吃:enak}.'),
         '太 harus di depan kata sifat dan 了 di akhir. ' + ex(S('你 唱 歌 太 好听 了 ！'), '{你:Kamu} {唱:menyanyi} {歌:lagu} {太:sangat} {好听:merdu}!'),
         'Kata sifat tidak memakai 是. ' + ex(S('这 本 书 很 好看 。'), '{这:Buku ini} {很:sangat} {好看:bagus}.')],
        '太 + kata sifat + 了 = seruan “sekali/banget”.')
    add('“Aku juga suka kucing.” dalam bahasa Mandarin adalah …',
        [S('我 也 喜欢 猫 。'), S('我 喜欢 猫 也 。'), S('也 我 喜欢 猫 。'), S('我 喜欢 也 猫 。')],
        ['Benar. Subjek + {也:也} + kata kerja. ' + ex(S('我 也 喜欢 猫 。'), '{我:Aku} {也:juga} {喜欢:suka} {猫:kucing}.'),
         '也 tidak ditaruh di akhir kalimat. ' + ex(S('他 也 喜欢 狗 。'), '{他:Dia} {也:juga} {喜欢:suka} {狗:anjing}.'),
         '也 harus sesudah subjek, bukan sebelum subjek. ' + ex(S('我们 也 喜欢 听 歌 。'), '{我们:Kami} {也:juga} {喜欢:suka} {听:mendengarkan} {歌:lagu}.'),
         '也 harus di depan kata kerja, bukan sesudahnya. ' + ex(S('朋友 也 喜欢 看 电影 。'), '{朋友:Temanku} {也:juga} {喜欢:suka} menonton {电影:film}.')],
        'Rumus: Subjek + 也 + kata kerja/kata sifat.')
    add('“Kami semua suka menonton film.” dalam bahasa Mandarin adalah …',
        [S('我们 都 喜欢 看 电影 。'), S('都 我们 喜欢 看 电影 。'), S('我们 喜欢 都 看 电影 。'), S('我们 喜欢 看 电影 都 。')],
        ['Benar. Subjek jamak + {都:都} + kata kerja. ' + ex(S('我们 都 喜欢 看 电影 。'), '{我们:Kami} {都:semua} {喜欢:suka} menonton {电影:film}.'),
         '都 tidak mendahului subjek yang dirangkumnya. ' + ex(S('他们 都 喜欢 狗 。'), '{他们:Mereka} {都:semua} {喜欢:suka} {狗:anjing}.'),
         '都 harus di depan 喜欢 (kata kerja pertama), bukan di tengah. ' + ex(S('我们 都 喜欢 听 歌 。'), '{我们:Kami} {都:semua} {喜欢:suka} {听:mendengarkan} {歌:lagu}.'),
         '都 tidak ditaruh di akhir kalimat. ' + ex(S('我 和 朋友 都 喜欢 狗 。'), '{我:Aku} {和:dan} {朋友:temanku} {都:semua} {喜欢:suka} {狗:anjing}.')],
        'Rumus: Subjek jamak + 都 + kata kerja.')
    add('“Mereka juga semuanya suka anjing.” dalam bahasa Mandarin adalah …',
        [S('他们 也 都 喜欢 狗 。'), S('他们 都 也 喜欢 狗 。'), S('他们 也 喜欢 都 狗 。'), S('也 他们 都 喜欢 狗 。')],
        ['Benar. 也 lebih dulu, lalu 都, lalu kata kerja. ' + ex(S('他们 也 都 喜欢 狗 。'), '{他们:Mereka} {也:juga} {都:semua} {喜欢:suka} {狗:anjing}.'),
         'Urutan 都 + 也 terbalik; yang lazim 也都. ' + ex(S('我们 也 喜欢 狗 。'), '{我们:Kami} {也:juga} {喜欢:suka} {狗:anjing}.'),
         'Kata keterangan 也 dan 都 keduanya harus di depan kata kerja. ' + ex(S('他们 都 喜欢 猫 。'), '{他们:Mereka} {都:semua} {喜欢:suka} {猫:kucing}.'),
         'Kata keterangan tidak mendahului subjek. ' + ex(S('他们 也 喜欢 猫 。'), '{他们:Mereka} {也:juga} {喜欢:suka} {猫:kucing}.')],
        'Urutan kata keterangan: Subjek + 也 + 都 + kata kerja.')
    return dict(t='mcq', title='Pilihan ganda: 喜欢/爱, 会/能/可以, penggolong, 好 + kata kerja, 也 dan 都', instr='Pilih satu jawaban. Pembahasan muncul setelah menjawab.', qs=qs)


def fill_g():
    qs = []

    def add(q, ans, show, e, hint, tip): qs.append(dict(q=q, ans=ans, show=show, e=kw(e), hint=hint, tip=tip))
    add('我___唱歌。 (suka; hanzi atau pinyin)', ['xihuan', '喜欢', 'xi huan'], 'xǐ huan (喜欢)', '{喜欢:喜欢} + kata kerja = suka melakukan. ' + ex(S('我 喜欢 唱 歌 。'), '{我:Aku} {喜欢:suka} {唱:menyanyikan} {歌:lagu}.'), 'tanpa nada, spasi boleh', 'Penguat (很, 非常) di depan 喜欢.')
    add('我___写汉字。 (bisa karena sudah belajar; hanzi atau pinyin)', ['hui', '会'], 'huì (会)', '{会:会} + kata kerja = punya keterampilan. ' + ex(S('我 会 写 汉字 。'), '{我:Aku} {会:bisa} {写:menulis} {汉字:hanzi}.'), 'tanpa nada', '不会 = tidak bisa (belum menguasai).')
    add('我有两___猫。 (penggolong hewan; hanzi atau pinyin)', ['zhi', '只'], 'zhī (只)', '{只:只} = penggolong untuk hewan. ' + ex(S('她 有 两 只 猫 。'), '{她:Dia} punya dua {只:ekor} {猫:kucing}.'), 'tanpa nada', 'Dua sebelum penggolong = 两.')
    add('这___书很好看。 (penggolong buku; hanzi atau pinyin)', ['ben', '本'], 'běn (本)', '{本:本} = penggolong untuk buku. ' + ex(S('这 本 书 很 好看 。'), '{这:Buku ini} {很:sangat} {好看:bagus}.'), 'tanpa nada', 'Angka/penunjuk + 本 + 书.')
    add('你唱歌真___！ (enak didengar; hanzi atau pinyin)', ['haoting', '好听', 'hao ting'], 'hǎo tīng (好听)', '{好听:好听} = enak didengar. ' + ex(S('你 唱 歌 真 好听 ！'), '{你:Kamu} {唱:menyanyi} {歌:lagu} {真:sungguh} {好听:merdu}!'), 'tanpa nada, spasi boleh', '好看 = enak dilihat; 好吃 = enak dimakan.')
    add('我喜欢狗，他___喜欢狗。 (juga; hanzi atau pinyin)', ['ye', '也'], 'yě (也)', '也 di depan kata kerja = juga. ' + ex(S('他 也 喜欢 狗 。'), '{他:Dia} {也:juga} {喜欢:suka} {狗:anjing}.'), 'tanpa nada', '也 tidak ditaruh di akhir kalimat.')
    add('我们___喜欢听歌。 (semua; hanzi atau pinyin)', ['dou', '都'], 'dōu (都)', '都 merangkum subjek jamak di depan kata kerja. ' + ex(S('我们 都 喜欢 听 歌 。'), '{我们:Kami} {都:semua} {喜欢:suka} {听:mendengarkan} {歌:lagu}.'), 'tanpa nada', 'Subjek jamak dulu, baru 都.')
    return dict(t='fill', title='Isian', instr='Ketik jawaban lalu tekan Periksa. Pinyin tanpa nada diterima.', qs=qs)


def writing():
    m = S('我 喜欢 唱 歌 ， 也 喜欢 听 歌 。 我 会 写 汉字 。 我 有 一|yì 只 狗 ， 它 真 好玩儿 。 我 朋友 也 喜欢 狗 。 你 喜欢 猫 吗 ？')
    tr = '{我:Aku} {喜欢:suka} {唱:menyanyikan} {歌:lagu}, {也:juga} suka {听:mendengarkan} lagu. {我:Aku} {会:bisa} {写:menulis} {汉字:hanzi}. {我:Aku} punya seekor {狗:anjing}, {它:dia} {真:sungguh} {好玩儿:seru}. {我:Aku} {朋友:temanku} juga suka anjing. Apakah kamu suka kucing?'
    prompt = ('Kamu berkenalan dengan teman baru dan bercerita tentang hobimu. Tulis 3 sampai 6 kalimat sederhana: (1) apa yang kamu suka (我喜欢… atau 我爱…), (2) satu hal yang kamu bisa (我会…), (3) hewan peliharaan: sebut jumlahnya dengan penggolong (我有一只狗, 我有两只猫) atau katakan tidak punya (我没有…), (4) satu hal yang menurutmu bagus (好听, 好看, 好玩儿, atau 好吃, dengan 很/真/太…了), dan (5) tutup dengan 也 atau 都 (mis. 我朋友也喜欢…) atau pertanyaan 你喜欢…吗？ Pakai kata hari ini bila bisa (喜欢, 爱, 唱, 歌, 玩, 电影, 听, 狗, 猫, 只, 写).')
    copy = ('Tingkat: HSK 1 (Mandarin, Fase 1)\nKelas: Grammar+Writing 20, Jumat 11 Desember 2026\nSoal: ' + prompt + '\n\nJawaban saya:\n{{ANSWER}}\n\n'
            'Tolong koreksi jawaban saya: tunjukkan setiap kesalahan beserta alasannya, tuliskan versi perbaikannya (hanzi plus pinyin), beri skor per kriteria (isi, pola, kosakata, hanzi dan tanda baca), dan beri 3 catatan prioritas untuk latihan berikutnya.')
    return dict(t='writing', title='Writing: ceritakan hobimu kepada teman baru', level='HSK 1: 3 sampai 6 kalimat sederhana', prompt=prompt, placeholder='Contoh awal: 我喜欢唱歌，也喜欢……',
        checks=[dict(label='3 sampai 6 kalimat', kind='sent', min=3, max=6),
                dict(label='Memakai 喜欢 atau 爱', kind='re', re='喜欢|爱'),
                dict(label='Memakai 会 (mis. 我会写汉字)', kind='re', re='会'),
                dict(label='Angka + penggolong 只/本/个 (mis. 一只狗)', kind='re', re='[一二两三四五六七八九十几][只本个]'),
                dict(label='Memakai 好听/好看/好玩儿/好吃', kind='re', re='好(听|看|玩|吃)'),
                dict(label='Memakai 也 atau 都', kind='re', re='也|都'),
                dict(label='Berakhir dengan tanda baca (。！？)', kind='end')],
        model=m.glyph() + '<br><span class="ir" lang="id">' + m.tr(tr) + '</span><br><span class="ir">' + m.py + '</span>',
        rubric=['Isi (2 poin): hal yang kamu suka, satu hal yang kamu bisa, hewan peliharaan dengan jumlah, penilaian (bagus/merdu/seru), dan penutup 也/都 atau pertanyaan.',
                'Pola (2 poin): 喜欢/爱 + kata kerja atau benda; 会 di depan kata kerja; angka + 只/本/个 + benda (dua = 两); penguat sebelum 好听/好看/好玩儿; 也/都 sesudah subjek.',
                'Kosakata (1 poin): memakai kata dari kelas hari ini (喜欢, 爱, 唱, 歌, 玩, 好玩儿, 电影, 听, 好听, 狗, 猫, 只, 它, 写, 星期天).'],
        copy=copy)


# ---------- 5 soal: buat kalimat dari vocab hari ini ----------
KAL = [
 dict(hz='喜欢', py='xǐ huan', ar='suka', cls='kata kerja', ctx='Ceritakan satu hal yang kamu suka lakukan di akhir pekan.', re='喜欢', minc=5,
      model=S('我 喜欢 看 电影 。'), tr='{我:Aku} {喜欢:suka} menonton {电影:film}.',
      note='喜欢 + kata kerja atau benda. “Sangat suka” = 很/非常 di DEPAN 喜欢; negatif = 不喜欢.', err='我 喜欢 很 看 电影 (很 harus di depan 喜欢: 我很喜欢看电影).'),
 dict(hz='猫', py='māo', ar='kucing', cls='kata benda', ctx='Katakan kepada temanmu bahwa kamu punya dua ekor kucing.', re='猫', minc=5,
      model=S('我 有 两 只 猫 。'), tr='{我:Aku} {有:punya} dua {只:ekor} {猫:kucing}.',
      note='Angka + 只 + 猫 (hewan memakai 只). Sebelum penggolong, “dua” = 两, bukan 二.', err='我 有 二 猫 (penggolong hilang dan 二 salah: 我有两只猫).'),
 dict(hz='好听', py='hǎo tīng', ar='merdu; enak didengar', cls='kata sifat', ctx='Pujilah nyanyian temanmu.', re='好听', minc=4,
      model=S('你 唱 歌 真 好听 ！'), tr='{你:Kamu} {唱:menyanyi} {歌:lagu} {真:sungguh} {好听:merdu}!',
      note='Kata sifat tanpa 是, dengan penguat di depannya (真, 很, 非常, atau 太…了).', err='你 唱 歌 是 好听 (kata sifat tidak memakai 是: 你唱歌真好听).'),
 dict(hz='写', py='xiě', ar='menulis', cls='kata kerja', ctx='Katakan bahwa kamu bisa menulis hanzi.', re='写', minc=5,
      model=S('我 会 写 汉字 。'), tr='{我:Aku} {会:bisa} {写:menulis} {汉字:hanzi}.',
      note='会 + 写 untuk keterampilan hasil belajar; belum bisa = 不会写.', err='我 写 会 汉字 (会 harus di depan kata kerja: 我会写汉字).'),
 dict(hz='星期天', py='xīng qī tiān', ar='hari Minggu', cls='kata benda waktu', ctx='Katakan apa yang kamu lakukan di rumah pada hari Minggu.', re='星期天|星期日', minc=6,
      model=S('星期天 我 在 家 玩 电脑 。'), tr='{星期天:Hari Minggu} {我:aku} di rumah {玩:bermain} komputer.',
      note='Kata waktu ditaruh di depan kalimat (atau sesudah subjek) dan SEBELUM kata kerja. 星期日 sama artinya dan lebih formal.', err='我 在 家 玩 电脑 星期天 (kata waktu harus sebelum kata kerja: 星期天我在家玩电脑).'),
]



def kalimat():
    items = []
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
    head = ('Tingkat: HSK 1 (Mandarin, Fase 1)\nKelas: Grammar+Writing 20, Jumat 11 Desember 2026 (tema Hobi dan Hewan Peliharaan)\n'
            'Latihan: buat SATU kalimat HSK 1 dalam bahasa Mandarin untuk tiap kata vocab hari ini (boleh memakai pola grammar hari ini).\n')
    tail = ('\nTolong koreksi tiap kalimat saya: tunjukkan kesalahan beserta alasannya, tuliskan versi perbaikannya (hanzi plus pinyin), beri skor per kriteria (kata target dipakai dengan tepat, pola/urutan kata, kosakata HSK 1, hanzi dan tanda baca), '
            'lalu beri 3 catatan prioritas untuk latihan berikutnya.')
    return dict(t='kalimat', title='Buat kalimat dari vocab hari ini', level='HSK 1: 5 kalimat, satu kata per soal',
                intro='Tulis SATU kalimat bahasa Mandarin yang memakai kata target di tiap soal. Boleh juga memakai pola grammar hari ini (喜欢/爱, 会, penggolong 只/本, 好 + kata kerja, 也/都). Cek mandiri hanya berupa centang per kriteria karena kalimat bebas tidak bisa dinilai benar/salah mutlak; hasil lengkapnya dikoreksi Claude lewat tombol salin di bawah.',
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
    sub = 'Fase 1, Jumat 11 Desember 2026. Pola utama 喜欢/爱 + kata kerja atau benda, dan 会 / 能 / 可以; pola pendukung penggolong 只/本/个, 好 + kata kerja (好听, 好看, 好玩儿, 好吃) dengan 很/太…了, serta 也 dan 都. Tema hobi dan hewan peliharaan sama dengan Listening 21 dan Vocab 20. Latihan, tugas Writing, lalu 5 soal membuat kalimat dari vocab hari ini.'
    how = ['Baca tab Pola dulu. Ada bentuk Formal dan Sehari-hari.', 'Kerjakan Latihan (pilihan ganda dan isian). Jawaban salah dibahas lengkap.', 'Tulis di tab Writing dan tab Kalimat Vocab, cek mandiri, lalu salin untuk dikoreksi Claude di Project khusus.']
    footer = ('Sumber/acuan: silabus HSK 3.0 (2025), butir grammar HSK 1 (repo krmanik/HSK-3.0, “HSK Grammar/HSK 1.txt”): 动词谓语句; 能愿动词 会、能、可以; 名量词 只、本、个; 形容词谓语句 + 程度副词 很、非常、真、太; 范围副词 都; 关联副词 也. '
              'Ide topik perbandingan 会/能/可以 dan penggolong dari halaman indeks grammar Mandarin Bean; penjelasan dan contoh ditulis sendiri. Kata yang dipakai hanya dari kosakata HSK 1, Vocab 20, dan kelas sebelumnya. Kelas dibuat dengan bantuan Claude.')
    shell_data_page(shell, OUT, 'Grammar+Writing 20 · Mandarin HSK 1 · 喜欢, 会/能/可以, 只/本, 好 + kata kerja, 也 dan 都', 'Grammar+Writing 20: Mandarin HSK 1 · 喜欢, 会/能/可以, 只/本, 好 + kata kerja, 也 dan 都', sub, how, footer, data)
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
