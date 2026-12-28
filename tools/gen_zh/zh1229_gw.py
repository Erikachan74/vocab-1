import sys, os, re, json, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zhlib
from zhlib import *
import zh1214_gw as OLD  # pakai ulang JS Kalimat Vocab dan helper
import zh1229_gw_s
from zh1229_gw_s import S, disp
ROOT = '/home/claude/vocab-1'
OUT = ROOT + '/grammar-writing-44/2026-12/grammar-writing-44_selasa_29_12_2026.html'
H1 = json.load(open('/tmp/hsk/New HSK (2025)/hsk_all_words.json'))['hsk1']
KALIMAT_JS = OLD.KALIMAT_JS


def head_glyphs(sents, sep=' / '):
    return sep.join(x if isinstance(x, str) else x.glyph() for x in sents)


def fs(s): return s.glyph() + ' (' + s.py + ')'


def art(heads, mean, exs, note):
    e = ''.join('<div class="exl"><div class="zhq">%s</div><div class="gloss" lang="id">%s</div></div>' % (s.glyph(), s.tr(t)) for s, t in exs)
    return '<article class="gp"><h4 class="gph">%s</h4><p class="mean" lang="id">%s</p><div class="exs">%s</div><p class="note" lang="id">%s</p></article>' % (head_glyphs(heads), mean, e, note)


# contoh berkunci: nama -> (kalimat, terjemahan berkunci)
EX = {
 'A1': ('请 你 帮忙 。', '{请:Tolong} {你:kamu} {帮忙:bantu}.'),
 'A2': ('我 请 哥哥 帮 我 。', '{我:Aku} {请:meminta} {哥哥:kakak} {帮:membantu} aku.'),
 'A3': ('哥哥 帮 我 打开 电脑 。', '{哥哥:Kakak} {帮:membantu} {我:aku} {打开:menyalakan} {电脑:komputer}.'),
 'A4': ('老师 告诉 我 怎么 上网 。', '{老师:Guru} {告诉:memberi tahu} {我:aku} {怎么:cara} {上网:online}.'),
 'A5': ('我 想 问 老师 一 个 问题 。', '{我:Aku} {想:ingin} {问:bertanya pada} {老师:guru} satu {问题:pertanyaan}.'),
 'B1': ('我 学 了 一 个 小时 汉语 。', '{我:Aku} {学:belajar} satu {小时:jam} {汉语:bahasa Mandarin}.'),
 'B2': ('他 玩 了 两 个 小时 手机 。', '{他:Dia} {玩:bermain} dua {小时:jam} {手机:ponsel}.'),
 'B3': ('我 看 完 电影 了 。', '{我:Aku} {看:menonton} {完:selesai} {电影:film}.'),
 'B4': ('你 看 完 了 吗 ？', '{你:Kamu} sudah {看:menonton} {完:selesai}?'),
 'B5': ('我 还 没有 学 完 。', '{我:Aku} {还:masih} {没有:belum} {学:belajar} {完:selesai}.'),
 'C1': ('我 在 网上 买 东西 。', '{我:Aku} {在:di} {网上:internet} {买:membeli} {东西:barang}.'),
 'C2': ('她 在 手机 上 看 电影 。', '{她:Dia} {在:di} {手机:ponsel} {看:menonton} {电影:film}.'),
 'C3': ('我 在 电脑 上 学习 汉语 。', '{我:Aku} {在:di} {电脑:komputer} {学习:belajar} {汉语:bahasa Mandarin}.'),
 'C4': ('你 在 哪儿 上网 ？', '{你:Kamu} {在:di} {哪儿:mana} {上网:online}?'),
 'C5': ('我 不 在 家 上网 。', '{我:Aku} {不:tidak} {在:di} {家:rumah} {上网:online}.'),
 'D1': ('这 是 我 的 手机 。', '{这:Ini} {是:adalah} {手机:ponsel}{我:ku}.'),
 'D2': ('这 是 妈妈 的 新 手机 。', '{这:Ini} {是:adalah} {手机:ponsel} {新:baru} {妈妈:ibu}.'),
 'D3': ('我 的 电脑 有 问题 。', '{电脑:Komputer}{我:ku} {有:ada} {问题:masalah}.'),
 'D4': ('我 妈妈 喜欢 新 手机 。', '{妈妈:Ibu}{我:ku} {喜欢:suka} {手机:ponsel} {新:baru}.'),
 'D5': ('你 的 手机 号 是 多少 ？', '{号:Nomor} {手机:ponsel}{你:mu} {是:adalah} {多少:berapa}?'),
 'E1': ('你 等 一会儿 。', '{你:Kamu} {等:tunggu} {一会儿:sebentar}.'),
 'E2': ('请 你 再 看 一下 。', '{请:Tolong} {你:kamu} {再:lagi} {看:lihat} {一下:sebentar}.'),
 'E3': ('我 忘 了 他 的 号 。', '{我:Aku} {忘:lupa} {号:nomor} {他:dia}.'),
 'E4': ('你 还 记得 我 的 手机 号 吗 ？', '{你:Kamu} {还:masih} {记得:ingat} {号:nomor} {手机:ponsel}{我:ku}?'),
 'E5': ('不要 忘 了 打开 电脑 。', '{不要:Jangan} {忘:lupa} {打开:menyalakan} {电脑:komputer}.'),
}


def E(k):
    s, t = EX[k]
    return ex(S(s), t)


def EXL(*ks):
    return [(S(EX[k][0]), EX[k][1]) for k in ks]


def pola():
    a1 = art(['请 + 人 + V', '帮 + 人 + V', '告诉 + 人 + isi', '问 + 人 + hal'],
        'Pola utama 1 (butir HSK 1: 祈使句 dengan 请; 动词谓语句 dengan dua objek; 帮, 帮忙, dan 告诉 adalah kata baru HSK 2). Empat kata kerja “antarorang” yang sering tertukar: 请 (qǐng) + orang + … = MEMINTA seseorang melakukan sesuatu: 我请哥哥帮我 / 请你帮忙. 帮 (bāng) + orang + kata kerja = MEMBANTU seseorang melakukan sesuatu: 哥哥帮我打开电脑. 告诉 (gào su) + orang + isi = MEMBERI TAHU seseorang: 老师告诉我怎么上网. 问 (wèn) + orang + hal = BERTANYA kepada seseorang: 我想问老师一个问题. Urutannya selalu kata kerja, orang yang dituju, lalu isi atau hal; orang tidak ditaruh di akhir. 帮忙 (bāng máng) adalah kata kerja + objek yang berdiri sendiri: 请你帮忙 = tolong bantu (tanpa kata kerja lain).',
        EXL('A1', 'A2', 'A3', 'A4', 'A5'),
        'Formal: ' + fs(S('请问 ， 您 可以 帮 我 一下 吗 ？')) + ' = Permisi, bolehkah Anda membantu saya sebentar? Sehari-hari: ' + fs(S('请 你 帮忙 。')) + ' = Tolong bantu dong. Salah umum: 我 请 帮忙 哥哥 (orang sebelum 帮忙: 我请哥哥帮忙), 老师 告诉 怎么 上网 我 (orang segera sesudah 告诉: 老师告诉我怎么上网), 我 问 一 个 问题 老师 (问 + orang + hal: 我问老师一个问题).')
    a2 = art(['V + 了 + lama waktu + O', 'V + 完 (+ 了)', '还 没有 + V + 完'],
        'Pola utama 2 (butir HSK 1: 动态助词 了1; 时量词 小时、分钟; 完 adalah kata baru HSK 2). Ada dua hal yang diceritakan dengan 了. (1) Kata kerja + 了 + lama waktu + objek = sudah melakukan selama itu: 我学了一个小时汉语 = aku belajar bahasa Mandarin satu jam. Lama waktu (一个小时) ditaruh sesudah 了 dan sebelum objek. (2) Kata kerja + 完 (wán) = selesai melakukan: 我看完电影了 = aku sudah selesai menonton film. Untuk bertanya: 你看完了吗？ Untuk menyangkal: 我还没有学完 = aku belum selesai belajar (没有 + kata kerja + 完, tanpa 了).',
        EXL('B1', 'B2', 'B3', 'B4', 'B5'),
        'Formal: ' + fs(S('请问 ， 您 看 完 了 吗 ？')) + ' = Permisi, apakah Anda sudah selesai membaca/melihat? Sehari-hari: ' + fs(S('你 看 完 了 吗 ？')) + ' = Udah selesai belum? Salah umum: 我 学 一 个 小时 了 汉语 (了 sesudah kata kerja, sebelum lama waktu: 我学了一个小时汉语), 我 没有 学 完 了 (penyangkalan memakai 没有 tanpa 了: 我没有学完), 我 看 电影 完 (完 menempel pada kata kerja: 看完电影).')
    a3 = art(['在 + 网上 + V', '在 + 手机 / 电脑 + 上 + V', '在 + 哪儿 + V'],
        'Pola pendukung 1 (butir HSK 1: 介词 在; 方位名词 上; 网上 adalah kata baru HSK 2). Tempat/media kegiatan ditaruh sesudah 在 dan sebelum kata kerja. Untuk internet dipakai 网上 (wǎng shàng) langsung: 在网上买东西 = berbelanja di internet. Untuk benda (ponsel, komputer) benda itu diberi 上 (di atas/pada): 在手机上看电影 = menonton film di ponsel, 在电脑上学习汉语 = belajar bahasa Mandarin di komputer. Bertanya tempat: 在哪儿 + kata kerja. Penyangkalan 不 ditaruh sebelum 在: 我不在家上网.',
        EXL('C1', 'C2', 'C3', 'C4', 'C5'),
        'Formal: ' + fs(S('请问 ， 您 在 哪儿 上网 ？')) + ' = Permisi, di mana Anda biasanya online? Sehari-hari: ' + fs(S('你 在 哪儿 上网 ？')) + ' = Kamu online di mana? Salah umum: 我 买 东西 在 网上 (在 + tempat sebelum kata kerja: 我在网上买东西), 我 在 手机 看 电影 (benda butuh 上: 在手机上看电影), 我 在 上网 家 (在家上网).')
    a4 = art(['A + 的 + B', '我 + kerabat (tanpa 的)', '手机 + 号 (tanpa 的)'],
        'Pola pendukung 2 (butir HSK 1: 结构助词 的1; 名词谓语句 dan “是”字句 untuk menyatakan kepemilikan). 的 (de) menghubungkan pemilik/sifat dengan benda: 我的手机 = ponselku, 妈妈的新手机 = ponsel baru ibu. Dengan kerabat dekat dan lembaga, 的 sering dibuang: 我妈妈, 我家. Dua kata benda yang sudah menjadi satu istilah juga tanpa 的: 手机号 = nomor ponsel (bukan 手机的号). 这是 + benda = ini adalah …: 这是我的手机. Kata sifat sebagai pelengkap benda baru boleh tanpa 的: 新手机.',
        EXL('D1', 'D2', 'D3', 'D4', 'D5'),
        'Formal: ' + fs(S('请问 ， 您 的 手机 号 是 多少 ？')) + ' = Permisi, berapa nomor ponsel Anda? Sehari-hari: ' + fs(S('你 的 手机 号 是 多少 ？')) + ' = Nomor ponselmu berapa? Salah umum: 我 的 妈妈 喜欢 新 手机 (untuk kerabat dekat cukup 我妈妈), 手机 的 号 untuk “nomor ponsel” (cukup 手机号), 这 是 手机 我 (milik di depan: 这是我的手机).')
    a5 = art(['一会儿 / 再 + V + 一下', '记得 / 忘 + 了', '不要 + 忘 + 了'],
        'Pola pendukung 3 (butir HSK 1: 动量补语 一下; 副词 再; 否定副词 不要; 一会儿, 记得, dan 忘 adalah kata baru HSK 2). 一会儿 (yí huì r) = sebentar (waktu): 你等一会儿. 再 + kata kerja + 一下 = melakukan sekali lagi dan sebentar: 请你再看一下. 记得 (jì de) = ingat, sering dipakai dalam pertanyaan 你还记得……吗？; 忘 (wàng) + 了 = lupa (sudah terjadi): 我忘了他的号. 不要 + 忘 + 了 + kata kerja = jangan lupa melakukan: 不要忘了打开电脑.',
        EXL('E1', 'E2', 'E3', 'E4', 'E5'),
        'Formal: ' + fs(S('请 您 再 看 一下 。')) + ' = Silakan Anda melihat sekali lagi. Sehari-hari: ' + fs(S('你 再 看 一下 。')) + ' = Lihat lagi bentar. Salah umum: 我 忘 他 的 号 (忘 sudah menjadi hal yang terjadi, tambah 了: 我忘了他的号), 你 一会儿 等 (一会儿 sesudah kata kerja: 你等一会儿), 请 一下 你 看 (一下 sesudah kata kerja: 请你看一下).')
    return ('<h3 lang="id">Pola utama: 请 / 帮 / 告诉 / 问 + orang; V + 了 + lama waktu dan V + 完; pola pendukung: 在 + 网上 / 手机上 + V, 的 dan tanpa 的, 一会儿 / 再 + V + 一下 dengan 记得 / 忘 + 了</h3>'
            '<p class="instr" lang="id">Tema sama dengan Listening 45 dan Vocab 44 hari ini: teknologi (ponsel, komputer, dan internet). Butir resmi HSK 1 (silabus 2025, acuan krmanik/HSK-3.0 “HSK Grammar/HSK 1.txt”): 祈使句; 动态助词 了1; 时量词; 介词 在; 方位名词 上; 结构助词 的1; “是”字句1; 动量补语 一下; 副词 再; 否定副词 不要、没(有). Kata baru HSK 2 yang ditandai: 帮, 帮忙, 告诉, 完, 网上, 上网, 打开, 一会儿, 记得, 忘 (semuanya kata inti Vocab 44). Tiap pola punya bentuk Formal dan Sehari-hari serta contoh salah umum.</p>'
            '<div class="exs" style="gap:12px">' + a1 + a2 + a3 + a4 + a5 + '</div>')


_RNG = random.Random(1229)


def mcq_g():
    qs = []

    def add(q, items, why, tip):
        """items[0] = jawaban benar; urutan opsi diacak (seed tetap) dan pembahasan ikut diacak."""
        idx = list(range(len(items)))
        _RNG.shuffle(idx)
        opts = [items[i].glyph() for i in idx]
        ans = idx.index(0)
        qs.append(dict(q=q, opts=opts, ans=ans, why=[kw(why[i]) for i in idx], tip=tip))

    add('“Tolong bantu aku.” (meminta bantuan) dalam bahasa Mandarin adalah …',
        [S('请 你 帮忙 。'), S('请 帮忙 你 。'), S('你 请 帮忙 。'), S('帮忙 请 你 。')],
        ['Benar. {请:请} + orang + {帮忙:帮忙}. ' + E('A1'),
         '帮忙 harus sesudah orang yang diminta (请你帮忙). ' + E('A1'),
         '请 menjadi kata kerja pertama dari permintaan; subjek “kamu” ditaruh sesudah 请. ' + E('A2'),
         '请 di depan, lalu orang, lalu 帮忙; urutannya tidak dibalik. ' + E('A1')],
        '请 + orang + 帮忙.')
    add('“Kakak membantuku menyalakan komputer.” dalam bahasa Mandarin adalah …',
        [S('哥哥 帮 我 打开 电脑 。'), S('哥哥 打开 帮 我 电脑 。'), S('哥哥 帮 打开 我 电脑 。'), S('帮 哥哥 我 打开 电脑 。')],
        ['Benar. {帮:帮} + orang + kata kerja + objek. ' + E('A3'),
         '帮 + orang harus berdampingan sebelum kata kerja 打开. ' + E('A3'),
         'Orang yang dibantu (我) sesudah 帮, baru kata kerja 打开. ' + E('A3'),
         'Subjek (哥哥) di depan, baru 帮. ' + E('A2')],
        '帮 + orang + V.')
    add('“Guru memberi tahu aku cara online.” dalam bahasa Mandarin adalah …',
        [S('老师 告诉 我 怎么 上网 。'), S('老师 告诉 怎么 上网 我 。'), S('老师 我 告诉 怎么 上网 。'), S('老师 怎么 告诉 我 上网 。')],
        ['Benar. {告诉:告诉} + orang + isi (怎么 + kata kerja). ' + E('A4'),
         'Orang yang diberi tahu (我) segera sesudah 告诉, bukan di akhir. ' + E('A4'),
         'Subjek 老师 dulu, lalu kata kerja 告诉, baru orangnya. ' + E('A4'),
         '怎么 menempel pada kata kerja yang ditanyakan caranya (怎么上网). ' + E('A4')],
        '告诉 + orang + isi.')
    add('“Aku ingin bertanya satu pertanyaan kepada guru.” dalam bahasa Mandarin adalah …',
        [S('我 想 问 老师 一 个 问题 。'), S('我 想 问 一 个 问题 老师 。'), S('我 想 老师 问 一 个 问题 。'), S('我 问 想 老师 一 个 问题 。')],
        ['Benar. {问:问} + orang + hal. ' + E('A5'),
         'Orang (老师) harus sesudah 问 dan sebelum hal yang ditanyakan. ' + E('A5'),
         '想 + kata kerja: 想问, bukan 想老师问. ' + E('A5'),
         '想 sebelum kata kerja 问. ' + E('A5')],
        '问 + orang + hal.')
    add('“Aku belajar bahasa Mandarin satu jam.” dalam bahasa Mandarin adalah …',
        [S('我 学 了 一 个 小时 汉语 。'), S('我 学 一 个 小时 了 汉语 。'), S('我 学 汉语 一 个 小时 了 了 。'), S('我 了 学 一 个 小时 汉语 。')],
        ['Benar. Kata kerja + {了:了} + lama waktu + objek. ' + E('B1'),
         '了 harus langsung sesudah kata kerja, sebelum lama waktu. ' + E('B1'),
         'Satu 了 sesudah kata kerja sudah cukup; objek ditaruh sesudah lama waktu. ' + E('B2'),
         '了 tidak boleh di depan kata kerja. ' + E('B2')],
        'V + 了 + lama waktu + O.')
    add('“Dia bermain ponsel dua jam.” dalam bahasa Mandarin adalah …',
        [S('他 玩 了 两 个 小时 手机 。'), S('他 玩 了 二 个 小时 手机 。'), S('他 玩 了 两 小时 个 手机 。'), S('他 玩 手机 了 两 个 小时 手机 。')],
        ['Benar. Sebelum penghitung 个, “dua” = {两:两}. ' + E('B2'),
         'Sebelum 个 dipakai 两 (liǎng), bukan 二. ' + E('B2'),
         '两 个 小时 harus berurutan: angka + 个 + 小时. ' + E('B2'),
         'Objek (手机) hanya disebut sekali, sesudah lama waktu. ' + E('B1')],
        '两个小时 = dua jam.')
    add('“Aku sudah selesai menonton film.” dalam bahasa Mandarin adalah …',
        [S('我 看 完 电影 了 。'), S('我 看 电影 完 了 。'), S('我 完 看 电影 了 。'), S('我 看 了 完 电影 。')],
        ['Benar. Kata kerja + {完:完} + objek + 了. ' + E('B3'),
         '完 menempel pada kata kerja (看完), bukan sesudah objek. ' + E('B3'),
         '完 mengikuti kata kerja, tidak berdiri di depannya. ' + E('B3'),
         '看完 harus berdampingan; 了 di akhir kalimat. ' + E('B4')],
        'V + 完.')
    add('“Aku belum selesai belajar.” dalam bahasa Mandarin adalah …',
        [S('我 还 没有 学 完 。'), S('我 还 没有 学 完 了 。'), S('我 不 学 完 。'), S('我 还 学 完 没有 。')],
        ['Benar. 还 + {没有:没有} + kata kerja + 完 (tanpa 了). ' + E('B5'),
         'Penyangkalan 没有 tidak dipakai bersama 了. ' + E('B5'),
         '不 menyangkal kebiasaan/keinginan; untuk “belum selesai” dipakai 没有. ' + E('B5'),
         '没有 ditaruh sebelum kata kerja, bukan di akhir. ' + E('B5')],
        '还没有 + V + 完 = belum selesai.')
    add('“Aku membeli barang di internet.” dalam bahasa Mandarin adalah …',
        [S('我 在 网上 买 东西 。'), S('我 买 东西 在 网上 。'), S('我 在 买 网上 东西 。'), S('我 网上 在 买 东西 。')],
        ['Benar. {在:在} + tempat + kata kerja. ' + E('C1'),
         'Tempat tidak boleh di akhir; taruh 在 + tempat sebelum kata kerja. ' + E('C1'),
         '在 menempel pada tempatnya (在网上). ' + E('C1'),
         '在 di depan tempat, bukan sesudahnya. ' + E('C1')],
        '在 + 网上 + V.')
    add('“Dia menonton film di ponsel.” dalam bahasa Mandarin adalah …',
        [S('她 在 手机 上 看 电影 。'), S('她 在 手机 看 电影 。'), S('她 手机 上 在 看 电影 。'), S('她 看 电影 在 手机 上 。')],
        ['Benar. 在 + benda + {上:上} + kata kerja. ' + E('C2'),
         'Benda (手机) membutuhkan 上 bila dipakai sebagai tempat. ' + E('C2'),
         '在 harus di depan benda. ' + E('C3'),
         'Tempat sebelum kata kerja, bukan di akhir. ' + E('C3')],
        '在 + benda + 上 + V.')
    add('“Ini ponsel baru ibu.” dalam bahasa Mandarin adalah …',
        [S('这 是 妈妈 的 新 手机 。'), S('这 是 妈妈 新 的 手机 。'), S('这 妈妈 是 的 新 手机 。'), S('这 是 新 手机 妈妈 的 。')],
        ['Benar. {的:的} sesudah pemilik: 妈妈的 + 新手机. ' + E('D2'),
         'Kata sifat 新 menempel pada 手机 (新手机); 的 sesudah pemilik. ' + E('D2'),
         '是 mengikuti 这; pemilik di depan benda. ' + E('D1'),
         'Pemilik harus sebelum benda. ' + E('D1')],
        'pemilik + 的 + (sifat) + benda.')
    add('“Berapa nomor ponselmu?” dalam bahasa Mandarin adalah …',
        [S('你 的 手机 号 是 多少 ？'), S('你 的 手机 的 号 是 多少 ？'), S('你 手机 号 多少 是 ？'), S('多少 你 的 手机 号 是 ？')],
        ['Benar. 你的 + 手机号 (tanpa 的 di tengah) + 是 + {多少:多少}. ' + E('D5'),
         '手机号 sudah satu istilah, cukup tanpa 的 di tengah. ' + E('D5'),
         '是 sebelum kata tanya 多少. ' + E('D5'),
         'Kata tanya 多少 ditaruh di akhir. ' + E('D5')],
        '手机号 = nomor ponsel.')
    add('“Tunggu sebentar.” dalam bahasa Mandarin adalah …',
        [S('你 等 一会儿 。'), S('你 一会儿 等 。'), S('你 等 吧 一会儿 。'), S('等 你 一会儿 。')],
        ['Benar. Kata kerja + {一会儿:一会儿}. ' + E('E1'),
         '一会儿 ditaruh sesudah kata kerja. ' + E('E1'),
         '一会儿 ditaruh sesudah kata kerja; 吧 (jika dipakai) di akhir kalimat. ' + E('E1'),
         'Subjek 你 di depan kata kerja. ' + E('E1')],
        '等 + 一会儿.')
    add('“Kamu masih ingat nomor ponselku?” dalam bahasa Mandarin adalah …',
        [S('你 还 记得 我 的 手机 号 吗 ？'), S('你 记得 还 我 的 手机 号 吗 ？'), S('你 还 记得 吗 我 的 手机 号 ？'), S('你 还 我 的 手机 号 记得 吗 ？')],
        ['Benar. 还 + {记得:记得} + objek + 吗. ' + E('E4'),
         '还 harus sebelum 记得. ' + E('E4'),
         '吗 di akhir kalimat. ' + E('E4'),
         'Objek sesudah kata kerja 记得, bukan sebelumnya. ' + E('E4')],
        '还记得……吗？')
    return dict(t='mcq', title='Pilihan ganda: 请/帮/告诉/问, 了 + lama waktu dan 完, 在 + 网上/手机上, 的, 一会儿/记得/忘', instr='Pilih satu jawaban. Pembahasan muncul setelah menjawab.', qs=qs)


def fill_g():
    qs = []

    def add(q, ans, show, e, hint, tip): qs.append(dict(q=q, ans=ans, show=show, e=kw(e), hint=hint, tip=tip))
    add('我___哥哥帮忙。 (meminta; satu huruf; hanzi atau pinyin)', ['qing', '请'], 'qǐng (请)', '我{请:请}哥哥帮忙 = aku meminta kakak membantu. ' + E('A2'), 'tanpa nada', '请 + orang + 帮忙.')
    add('哥哥___我打开电脑。 (membantu; satu huruf; hanzi atau pinyin)', ['bang', '帮'], 'bāng (帮)', '哥哥{帮:帮}我打开电脑. ' + E('A3'), 'tanpa nada', '帮 + orang + V.')
    add('老师___我怎么上网。 (memberi tahu; dua huruf; hanzi atau pinyin)', ['gaosu', '告诉', 'gao su'], 'gào su (告诉)', '老师{告诉:告诉}我怎么上网. ' + E('A4'), 'tanpa nada, spasi boleh', '告诉 + orang + isi.')
    add('我想___老师一个问题。 (bertanya kepada; satu huruf; hanzi atau pinyin)', ['wen', '问'], 'wèn (问)', '我想{问:问}老师一个问题. ' + E('A5'), 'tanpa nada', '问 + orang + hal.')
    add('我学了一个___汉语。 (jam; dua huruf; hanzi atau pinyin)', ['xiaoshi', '小时', 'xiao shi'], 'xiǎo shí (小时)', '我学了一个{小时:小时}汉语. ' + E('B1'), 'tanpa nada, spasi boleh', 'V + 了 + lama waktu + O.')
    add('我看___电影了。 (selesai; satu huruf; hanzi atau pinyin)', ['wan', '完'], 'wán (完)', '我看{完:完}电影了. ' + E('B3'), 'tanpa nada', 'V + 完.')
    add('我___没有学完。 (masih; satu huruf; hanzi atau pinyin)', ['hai', '还'], 'hái (还)', '我{还:还}没有学完 = aku belum selesai belajar. ' + E('B5'), 'tanpa nada', '还没有 = belum.')
    add('我在___买东西。 (di internet; dua huruf; hanzi atau pinyin)', ['wangshang', '网上', 'wang shang'], 'wǎng shàng (网上)', '我在{网上:网上}买东西. ' + E('C1'), 'tanpa nada, spasi boleh', '在 + 网上 + V.')
    add('她在手机___看电影。 (di atas; satu huruf; hanzi atau pinyin)', ['shang', '上'], 'shàng (上)', '她在手机{上:上}看电影. ' + E('C2'), 'tanpa nada', '在 + benda + 上 + V.')
    add('你___手机号是多少？ (milikmu; satu huruf; hanzi atau pinyin)', ['ni', '你'], 'nǐ (你)', '{你:你}的{手机:手机}号是多少? ' + E('D5'), 'tanpa nada', '你的 + 手机号.')
    add('你等___。 (sebentar; tiga huruf; hanzi atau pinyin)', ['yihuier', '一会儿', 'yi hui er', 'yihuir', 'yi hui r'], 'yí huì r (一会儿)', '你等{一会儿:一会儿}. ' + E('E1'), 'tanpa nada, spasi boleh', '一会儿 = sebentar.')
    add('对不起，我___了他的号。 (lupa; satu huruf; hanzi atau pinyin)', ['wang', '忘'], 'wàng (忘)', '我{忘:忘}了他的号. ' + E('E3'), 'tanpa nada', '忘 + 了 = lupa.')
    return dict(t='fill', title='Isian', instr='Ketik jawaban lalu tekan Periksa. Pinyin tanpa nada diterima, kecuali soal yang meminta hanzi.', qs=qs)


def writing():
    m = S('我 有 一 个 新 手机 ， 也 有 一 个 电脑 。 我 经常 晚上 上网 ， 在 网上 学习 汉语 。 昨天 我 学 了 两 个 小时 ， 有点儿 累 。 我 不 知道 的 时候 ， 请 老师 告诉 我 。 上网 很 有意思 。')
    tr = ('{我:Aku} {有:punya} satu {手机:ponsel} {新:baru}, {也:juga} {有:punya} satu {电脑:komputer}. {我:Aku} {经常:sering} {晚上:malam} {上网:online}, {在:di} {网上:internet} {学习:belajar} {汉语:bahasa Mandarin}. '
          '{昨天:Kemarin} {我:aku} {学:belajar} dua {小时:jam}, {有点儿:agak} {累:capek}. {我:Aku} {不:tidak} {知道:tahu}, {请:meminta} {老师:guru} {告诉:memberi tahu} {我:aku}. {上网:Online} {很:sangat} {有意思:menarik}.')
    prompt = ('Ceritakan bagaimana kamu memakai ponsel, komputer, atau internet. Tulis 3 sampai 6 kalimat sederhana: (1) apa yang kamu punya (我有一个手机 / 一个新电脑), (2) apa yang sering kamu lakukan di internet atau ponsel, dan di mana (我经常在网上学习汉语), (3) berapa lama kamu melakukannya (我学了两个小时), (4) siapa yang kamu minta tolong atau yang memberi tahu kamu (我请哥哥帮忙 / 老师告诉我……), dan bila bisa (5) perasaanmu (很有意思, 有点儿累, 很高兴). '
              'Pakai kata hari ini bila bisa (上网, 网上, 打开, 帮, 帮忙, 告诉, 忘, 记得, 手, 手表, 完, 一会儿, 有意思, 意思, 准备) dan kata lama (手机, 电脑, 问题, 玩, 学习, 汉语, 经常, 老师, 朋友).')
    copy = ('Tingkat: HSK 1 (Mandarin, Fase 1)\nKelas: Grammar+Writing 44, Selasa 29 Desember 2026\nSoal: ' + prompt + '\n\nJawaban saya:\n{{ANSWER}}\n\n'
            'Tolong koreksi jawaban saya: tunjukkan setiap kesalahan beserta alasannya, tuliskan versi perbaikannya (hanzi plus pinyin), beri skor per kriteria (isi, pola, kosakata, hanzi dan tanda baca), dan beri 3 catatan prioritas untuk latihan berikutnya.')
    return dict(t='writing', title='Writing: ponsel, komputer, dan internet', level='HSK 1: 3 sampai 6 kalimat sederhana', prompt=prompt, placeholder='Contoh awal: 我有一个新手机。',
        checks=[dict(label='3 sampai 6 kalimat', kind='sent', min=3, max=6),
                dict(label='Menyebut perangkat atau internet (手机, 电脑, 上网, atau 网上)', kind='re', re='手机|电脑|上网|网上'),
                dict(label='Memakai 在 (di/sedang) atau 了 (sudah/lama waktu)', kind='re', re='在|了'),
                dict(label='Meminta tolong atau memberi tahu (请, 帮, 帮忙, 告诉, atau 问)', kind='re', re='请|帮|告诉|问'),
                dict(label='Menyebut waktu atau lama (晚上, 昨天, 今天, 经常, 小时, 分钟, atau 一会儿)', kind='re', re='晚上|昨天|今天|经常|小时|分钟|一会儿'),
                dict(label='Memakai 很, 非常, 太, atau 有点儿 dengan kata sifat (有意思, 累, 高兴, dll.)', kind='re', re='很|非常|太|有点儿'),
                dict(label='Berakhir dengan tanda baca (。！？)', kind='end')],
        model=m.glyph() + '<br><span class="ir" lang="id">' + m.tr(tr) + '</span><br><span class="ir">' + m.py + '</span>',
        rubric=['Isi (2 poin): perangkat yang dimiliki, kegiatan di internet atau ponsel, berapa lama atau kapan, dan siapa yang dimintai tolong atau memberi tahu.',
                'Pola (2 poin): 请/帮/告诉/问 + orang dengan urutan benar; V + 了 + lama waktu atau V + 完; 在 + 网上 / 手机上 / 电脑上 + V; 的 untuk pemilik; 一会儿, 记得, atau 忘 + 了.',
                'Kosakata (1 poin): memakai kata dari kelas hari ini (上网, 网上, 打开, 帮, 帮忙, 告诉, 忘, 记得, 手, 手表, 完, 一会儿, 有意思, 意思, 准备).'],
        copy=copy)


# ---------- 5 soal: buat kalimat dari vocab hari ini ----------
KAL = [
 dict(hz='上网', py='shàng wǎng', ar='online, masuk internet', cls='kata kerja (HSK 2, baru)', ctx='Katakan kapan atau di mana kamu biasanya online.', re='上网', minc=6,
      model=S('我 经常 晚上 在 家 上网 。'), tr='{我:Aku} {经常:sering} {晚上:malam} {在:di} {家:rumah} {上网:online}.',
      note='上网 sudah berarti “online”; tempat dan waktu ditaruh sebelum 上网: 在家上网, 晚上上网. Jangan tambahkan 在 sebelum 上网 untuk arti “sedang”.', err='我 上网 晚上 (keterangan waktu sebelum kata kerja: 我晚上上网).'),
 dict(hz='打开', py='dǎ kāi', ar='membuka, menyalakan', cls='kata kerja (HSK 2, baru)', ctx='Minta temanmu menyalakan komputer.', re='打开', minc=6,
      model=S('请 你 打开 电脑 ， 好 吗 ？'), tr='{请:Tolong} {你:kamu} {打开:nyalakan} {电脑:komputer}, ya?',
      note='打开 + benda: 打开电脑, 打开门, 打开书. Permintaan sopan: 请 + orang + 打开 + benda.', err='请 打开 你 电脑 (pemilik dengan 的: 请打开你的电脑).'),
 dict(hz='手表', py='shǒu biǎo', ar='jam tangan', cls='kata benda (HSK 2, baru)', ctx='Katakan seseorang membelikanmu jam tangan.', re='手表', minc=6,
      model=S('爸爸 给 我 买 了 一 块 手表 。'), tr='{爸爸:Ayah} {给:untuk} {我:aku} {买:membeli} satu {手表:jam tangan}.',
      note='Penghitung jam tangan adalah 块: 一块手表. 给 + penerima + 买 = membelikan untuk seseorang.', err='爸爸 给 买 我 一 块 手表 (penerima sesudah 给: 爸爸给我买).'),
 dict(hz='有意思', py='yǒu yì si', ar='menarik, seru', cls='kata sifat (HSK 2, baru)', ctx='Katakan sebuah film atau lagu menarik menurutmu.', re='有意思', minc=6,
      model=S('这个 电影 很 有意思 ， 我 喜欢 。'), tr='{这个:Film} {电影:ini} {很:sangat} {有意思:menarik}, {我:aku} {喜欢:suka}.',
      note='有意思 adalah kata sifat, jadi dipakai dengan 很 / 非常 tanpa 是: 很有意思. Lawannya 没意思 (membosankan).', err='这个 电影 是 有意思 (kata sifat tanpa 是: 这个电影很有意思).'),
 dict(hz='一会儿', py='yí huì r', ar='sebentar', cls='kata keterangan (HSK 2, baru)', ctx='Katakan kamu akan menelepon temanmu sebentar lagi.', re='一会儿', minc=6,
      model=S('你 等 一会儿 ， 我 给 你 打电话 。'), tr='{你:Kamu} {等:tunggu} {一会儿:sebentar}, {我:aku} {给:kepada} {你:kamu} {打电话:menelepon}.',
      note='等 + 一会儿 = tunggu sebentar. 我给你打电话 = aku menelepon kamu (给 + orang + 打电话).', err='你 一会儿 等 (一会儿 sesudah kata kerja 等: 你等一会儿).'),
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
    allowed = ''.join(sorted(set(''.join(H1) + '上网打开帮忙告诉忘记得手表完会儿有意思准备经常一起等累快慢')))
    head = ('Tingkat: HSK 1 (Mandarin, Fase 1)\nKelas: Grammar+Writing 44, Selasa 29 Desember 2026 (tema Teknologi: Ponsel, Komputer, dan Internet)\n'
            'Latihan: buat SATU kalimat HSK 1 dalam bahasa Mandarin untuk tiap kata vocab hari ini (boleh memakai pola grammar hari ini).\n')
    tail = ('\nTolong koreksi tiap kalimat saya: tunjukkan kesalahan beserta alasannya, tuliskan versi perbaikannya (hanzi plus pinyin), beri skor per kriteria (kata target dipakai dengan tepat, pola/urutan kata, kosakata HSK 1, hanzi dan tanda baca), '
            'lalu beri 3 catatan prioritas untuk latihan berikutnya.')
    return dict(t='kalimat', title='Buat kalimat dari vocab hari ini', level='HSK 1: 5 kalimat, satu kata per soal',
                intro='Tulis SATU kalimat bahasa Mandarin yang memakai kata target di tiap soal. Boleh juga memakai pola grammar hari ini (请/帮/告诉/问 + orang, V + 了 + lama waktu dan V + 完, 在 + 网上 / 手机上, 的, 一会儿 / 记得 / 忘). Cek mandiri hanya berupa centang per kriteria karena kalimat bebas tidak bisa dinilai benar/salah mutlak; hasil lengkapnya dikoreksi Claude lewat tombol salin di bawah.',
                items=items, allowed=allowed, copy_head=head, copy_tail=tail)


def build():
    data = {'tabs': [{'id': 'pola', 'label': '1 · Pola', 'blocks': [{'t': 'html', 'html': pola()}]},
                     {'id': 'latihan', 'label': '2 · Latihan', 'blocks': [mcq_g(), fill_g()]},
                     {'id': 'writing', 'label': '3 · Writing', 'blocks': [writing()]},
                     {'id': 'kalimat', 'label': '4 · Kalimat Vocab', 'blocks': [kalimat()]}]}
    shell = ROOT + '/grammar-writing-8/2026-12/grammar-writing-8_kamis_3_12_2026.html'
    sub = 'Fase 1, Selasa 29 Desember 2026. Pola utama 请 / 帮 / 告诉 / 问 + orang (meminta, membantu, memberi tahu, bertanya) dan V + 了 + lama waktu dengan V + 完; pola pendukung 在 + 网上 / 手机上 + V, 的 dan tanpa 的, serta 一会儿 / 再 + V + 一下 dengan 记得 / 忘 + 了. Tema Teknologi: Ponsel, Komputer, dan Internet, sama dengan Listening 45 dan Vocab 44. Latihan, tugas Writing, lalu 5 soal membuat kalimat dari vocab hari ini.'
    how = ['Baca tab Pola dulu. Ada bentuk Formal dan Sehari-hari.', 'Kerjakan Latihan (pilihan ganda dan isian). Jawaban salah dibahas lengkap.', 'Tulis di tab Writing dan tab Kalimat Vocab, cek mandiri, lalu salin untuk dikoreksi Claude di Project khusus.']
    footer = ('Sumber/acuan: silabus HSK 3.0 (2025), butir grammar HSK 1 (repo krmanik/HSK-3.0, “HSK Grammar/HSK 1.txt”): 祈使句; 动态助词 了1; 时量词; 介词 在; 方位名词 上; 结构助词 的1; “是”字句1; 动量补语 一下; 副词 再; 否定副词 不要、没(有). '
              'Ide topik perbandingan dari halaman indeks grammar Mandarin Bean (的, 了, 不 vs 没); penjelasan dan contoh ditulis sendiri. Kata yang dipakai dari kosakata HSK 1, Vocab 44 (kata baru HSK 2: 上网, 网上, 打开, 帮, 帮忙, 告诉, 忘, 记得, 手, 手表, 完, 一会儿, 有意思, 意思, 准备), dan kelas sebelumnya. Kelas dibuat dengan bantuan Claude.')
    T = 'Teknologi: 请/帮/告诉/问, 了 + lama waktu dan 完, 在 + 网上, 的, 一会儿/记得/忘'
    shell_data_page(shell, OUT, 'Grammar+Writing 44 · Mandarin HSK 1 · ' + T, 'Grammar+Writing 44: Mandarin HSK 1 · ' + T, sub, how, footer, data)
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
