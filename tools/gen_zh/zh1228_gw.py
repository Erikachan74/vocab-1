import sys, os, re, json, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zhlib
from zhlib import *
import zh1214_gw as OLD  # pakai ulang JS Kalimat Vocab dan helper
import zh1228_gw_s
from zh1228_gw_s import S, disp
ROOT = '/home/claude/vocab-1'
OUT = ROOT + '/grammar-writing-42/2026-12/grammar-writing-42_senin_28_12_2026.html'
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
 'A1': ('我 会 游泳 。', '{我:Aku} {会:bisa} {游泳:berenang}.'),
 'A2': ('他 不 会 打 篮球 。', '{他:Dia} {不:tidak} {会:bisa} {打:main} {篮球:basket}.'),
 'A3': ('今天 我 很 累 ， 不 能 去 跑步 。', '{今天:Hari ini} {我:aku} {很:sangat} {累:capek}, {不:tidak} {能:bisa} {去:pergi} {跑步:lari}.'),
 'A4': ('医生 说 ， 你 现在 不 能 运动 。', '{医生:Dokter} {说:bilang}, {你:kamu} {现在:sekarang} {不:tidak} {能:boleh} {运动:olahraga}.'),
 'A5': ('你 会 踢 足球 吗 ？', '{你:Kamu} {会:bisa} {踢:main} {足球:sepak bola}?'),
 'B1': ('我 在 家 休息 。', '{我:Aku} {在:di} {家:rumah} {休息:istirahat}.'),
 'B2': ('他们 在 学校 踢 足球 。', '{他们:Mereka} {在:di} {学校:sekolah} {踢:main} {足球:sepak bola}.'),
 'B3': ('我 正在 看 电视 。', '{我:Aku} {正在:sedang} {看:menonton} {电视:TV}.'),
 'B4': ('他 正在 游泳 。', '{他:Dia} {正在:sedang} {游泳:berenang}.'),
 'B5': ('你 在 做 什么 呢 ？', '{你:Kamu} {在:sedang} {做:melakukan} {什么:apa}?'),
 'C1': ('我 和 朋友 一起 打 篮球 。', '{我:Aku} {和:bersama} {朋友:teman} {一起:sama-sama} {打:main} {篮球:basket}.'),
 'C2': ('明天 我 和 爸爸 一起 去 游泳 。', '{明天:Besok} {我:aku} {和:bersama} {爸爸:ayah} {一起:sama-sama} {去:pergi} {游泳:berenang}.'),
 'C3': ('他们 一起 去 学校 跑步 。', '{他们:Mereka} {一起:bersama} {去:pergi ke} {学校:sekolah} {跑步:lari}.'),
 'C4': ('你 想 和 我 一起 去 跑步 吗 ？', '{你:Kamu} {想:mau} {和:dengan} {我:aku} {一起:bersama} {去:pergi} {跑步:lari}?'),
 'C5': ('她 经常 和 姐姐 一起 跳舞 。', '{她:Dia} {经常:sering} {和:bersama} {姐姐:kakak perempuan} {一起:sama-sama} {跳舞:menari}.'),
 'D1': ('我们 休息 一下 吧 。', '{我们:Kita} {休息:istirahat} {一下:sebentar} yuk.'),
 'D2': ('请 看 一下 。', '{请:Tolong} {看:lihat} {一下:sebentar}.'),
 'D3': ('我 想 看 一下 电视 。', '{我:Aku} {想:ingin} {看:menonton} {一下:sebentar} {电视:TV}.'),
 'D4': ('不要 跑 太 快 。', '{不要:Jangan} {跑:berlari} {太:terlalu} {快:cepat}.'),
 'D5': ('你 太 累 了 ， 不要 打 球 了 。', '{你:Kamu} {太:terlalu} {累:capek}, {不要:jangan} {打:main} {球:bola} lagi.'),
 'E1': ('今天 非常 热 。', '{今天:Hari ini} {非常:sangat} {热:panas}.'),
 'E2': ('我 有点儿 累 。', '{我:Aku} {有点儿:agak} {累:capek}.'),
 'E3': ('他 跑步 很 快 ， 我 有点儿 慢 。', '{他:Dia} {跑步:berlari} {很:sangat} {快:cepat}, {我:aku} {有点儿:agak} {慢:lambat}.'),
 'E4': ('运动 对 身体 好 。', '{运动:Olahraga} {对:bagi} {身体:badan} {好:baik}.'),
 'E5': ('经常 游泳 对 身体 很 好 。', '{经常:Sering} {游泳:berenang} {对:bagi} {身体:badan} {很:sangat} {好:baik}.'),
}


def E(k):
    s, t = EX[k]
    return ex(S(s), t)


def EXL(*ks):
    return [(S(EX[k][0]), EX[k][1]) for k in ks]


def pola():
    a1 = art(['会 + V (bisa karena belajar)', '能 + V (bisa/boleh karena keadaan)', '不会 / 不能'],
        'Pola utama 1 (butir HSK 1: 能愿动词 会、能). Dua-duanya sering diterjemahkan “bisa”, tetapi maknanya beda. 会 = punya kemampuan karena BELAJAR: 我会游泳 = aku bisa berenang (sudah belajar). 不会 = tidak punya kemampuan itu: 他不会打篮球 = dia tidak bisa main basket (belum belajar). 能 = mampu atau boleh karena KEADAAN (sehat, ada waktu, diizinkan): 今天我很累，不能去跑步 = hari ini aku capek, jadi tidak bisa pergi lari. Dokter bilang 你现在不能运动 = kamu sekarang tidak boleh olahraga. Kata kerja langsung sesudah 会/能, tanpa 去 tambahan: 我会游泳. Pertanyaan: 你会踢足球吗？',
        EXL('A1', 'A2', 'A3', 'A4', 'A5'),
        'Formal: ' + fs(S('请问 ， 您 会 游泳 吗 ？')) + ' = Permisi, apakah Anda bisa berenang? Sehari-hari: ' + fs(S('你 会 游泳 吗 ？')) + ' = Kamu bisa renang? Salah umum: 我能游泳 untuk “aku sudah belajar berenang” (kemampuan hasil belajar = 会: 我会游泳), 我今天不会去跑步 untuk “aku tidak bisa hari ini karena capek” (keadaan = 能: 我今天不能去跑步), dan 我游泳会 (会 sebelum kata kerja: 我会游泳).')
    a2 = art(['在 + tempat + V', '正在 + V', '(在/正在) + V + 呢'],
        'Pola utama 2 (butir HSK 1: 在 sebagai kata depan tempat; 时间副词 在、正在; 进行态 在/正在 + V (+ 呢)). Ada dua fungsi 在. (1) 在 + tempat + kata kerja = melakukan sesuatu DI tempat itu: 他们在学校踢足球 (tempat sebelum kata kerja!). (2) 在 / 正在 + kata kerja = SEDANG melakukan: 我正在看电视 = aku sedang menonton TV. 呢 di akhir kalimat memperjelas suasana “sedang berlangsung” dan melembutkan pertanyaan: 你在做什么呢？ = kamu lagi apa? Kalimat dengan 在/正在 tidak memakai 了: tindakan masih berjalan, belum selesai.',
        EXL('B1', 'B2', 'B3', 'B4', 'B5'),
        'Formal: ' + fs(S('请问 ， 您 现在 在 做 什么 ？')) + ' = Permisi, apa yang sedang Anda lakukan sekarang? Sehari-hari: ' + fs(S('你 在 做 什么 呢 ？')) + ' = Lagi ngapain? Salah umum: 他们踢足球在学校 (tempat sebelum kata kerja: 他们在学校踢足球), 我看正在电视 (正在 sebelum kata kerja: 我正在看电视), dan 我正在看了电视 (sedang berlangsung tidak memakai 了).')
    a3 = art(['和 + orang + 一起 + V', '去 + tempat + V'],
        'Pola pendukung 1 (butir HSK 1: 介词 和1 “bersama” yang memperkenalkan teman; 连动句1 “去 + tempat + V”). 和 + orang + 一起 + kata kerja = melakukan sesuatu BERSAMA seseorang: 我和朋友一起打篮球. Semua bagian itu ditaruh sebelum kata kerja. 一起 (HSK 2, tambahan) = sama-sama, bersama; ia boleh dipakai tanpa 和: 他们一起去学校跑步. Pola kedua adalah kalimat berurutan: 去 + tempat + kegiatan = pergi ke suatu tempat untuk melakukan sesuatu: 他们去学校跑步. Bandingkan 和 sebagai kata sambung benda “dan” (爸爸和妈妈) dengan 和 sebagai “bersama”.',
        EXL('C1', 'C2', 'C3', 'C4', 'C5'),
        'Formal: ' + fs(S('我 想 和 您 一起 去 运动 。')) + ' = Saya ingin berolahraga bersama Anda. Sehari-hari: ' + fs(S('我们 一起 去 运动 吧 。')) + ' = Yuk olahraga bareng. Salah umum: 我打篮球和朋友一起 (和 + orang + 一起 sebelum kata kerja: 我和朋友一起打篮球), 我和一起朋友打篮球 (一起 sesudah orangnya), dan 他们跑步去学校 (artinya lari menuju sekolah; untuk “pergi ke sekolah untuk lari” pakai 去学校跑步).')
    a4 = art(['V + 一下', '不要 + V', '……吧'],
        'Pola pendukung 2 (butir HSK 1: 动词 + 动量补语 一下; 否定副词 不要; 语气助词 吧1). 一下 sesudah kata kerja = “sebentar / sekali saja”, membuat permintaan lebih ringan: 请看一下, 休息一下. 不要 + kata kerja = “jangan” (larangan atau saran): 不要跑太快. 不要 berbeda dari 不 (tidak mau / tidak biasa) dan 没有 (belum / tidak terjadi). 吧 di akhir kalimat = ajakan atau saran halus: 我们休息一下吧 = yuk kita istirahat sebentar. Gabungan: 你太累了，不要打球了 = kamu terlalu capek, jangan main bola lagi.',
        EXL('D1', 'D2', 'D3', 'D4', 'D5'),
        'Formal: ' + fs(S('请 您 休息 一下 。')) + ' = Silakan Anda beristirahat sebentar. Sehari-hari: ' + fs(S('休息 一下 吧 。')) + ' = Istirahat dulu yuk. Salah umum: 我们一下休息吧 (一下 sesudah kata kerja: 我们休息一下吧), 没有跑太快 untuk “jangan lari terlalu cepat” (larangan = 不要: 不要跑太快), dan 不要太跑快 (太 sebelum kata sifat: 不要跑太快).')
    a5 = art(['很 / 非常 / 太 / 有点儿 + kata sifat', '对 + 身体 + 好'],
        'Pola pendukung 3 (butir HSK 1: 程度副词 非常、很、太、有(一)点儿; 介词 对 “bagi”). Kata sifat tidak memakai 是 dan biasanya diberi kata tingkat: 很 (sangat, paling netral), 非常 (sangat sekali), 太 (terlalu; dengan 了: 太累了), 有点儿 (agak, biasanya untuk hal yang kurang enak): 今天非常热, 我有点儿累. Tinggi rendahnya: 有点儿 < 很 < 非常 < 太. Jangan menumpuk dua kata tingkat (非常很热 salah). Pola 对 + benda + 好 = baik bagi …: 运动对身体好, 经常游泳对身体很好. 对 menunjuk sasaran yang menerima manfaat.',
        EXL('E1', 'E2', 'E3', 'E4', 'E5'),
        'Formal: ' + fs(S('经常 运动 对 身体 非常 好 。')) + ' = Sering berolahraga sangat baik bagi tubuh. Sehari-hari: ' + fs(S('运动 对 身体 很 好 。')) + ' = Olahraga bagus buat badan. Salah umum: 今天是非常热 (kata sifat tanpa 是: 今天非常热), 我很有点儿累 (satu kata tingkat saja: 我有点儿累), dan 运动好对身体 (对 + sasaran sebelum 好: 运动对身体好).')
    return ('<h3 lang="id">Pola utama: 会 vs 能 (bisa karena belajar vs karena keadaan), 在 / 正在 + V (+ 呢); pola pendukung: 和 + orang + 一起 + V dan 去 + tempat + V, V + 一下 / 不要 / 吧, 很 / 非常 / 太 / 有点儿 + kata sifat dan 对身体好</h3>'
            '<p class="instr" lang="id">Tema sama dengan Listening 43 dan Vocab 42 hari ini: olahraga dan badan sehat. Butir resmi HSK 1 (silabus 2025, acuan krmanik/HSK-3.0 “HSK Grammar/HSK 1.txt”): 能愿动词 会、能; 时间副词 在、正在; 进行态 (在/正在 + 动词 + 呢); 介词 在、和1、对; 连动句1; 动词 + 动量补语; 否定副词 不要; 语气助词 吧1、呢; 程度副词 非常、很、太、有(一)点儿. 一起 adalah kata tambahan HSK 2 (ditandai). Kata yang dipakai ada di HSK 1; kata baru HSK 2 dari Vocab 42 (运动, 跑步, 游泳, 篮球, 足球, 球, 打, 踢, 跳舞, 身体, 累, 快, 经常, 开始, 跑, 慢) ditandai di kelas Vocab.</p>'
            '<div class="exs" style="gap:12px">' + a1 + a2 + a3 + a4 + a5 + '</div>')


_RNG = random.Random(1228)


def mcq_g():
    qs = []

    def add(q, items, why, tip):
        """items[0] = jawaban benar; urutan opsi diacak (seed tetap) dan pembahasan ikut diacak."""
        idx = list(range(len(items)))
        _RNG.shuffle(idx)
        opts = [items[i].glyph() for i in idx]
        ans = idx.index(0)
        qs.append(dict(q=q, opts=opts, ans=ans, why=[kw(why[i]) for i in idx], tip=tip))

    add('Kamu belajar berenang dari ayah, sekarang kamu bisa. “Aku bisa berenang.” dalam bahasa Mandarin adalah …',
        [S('我 会 游泳 。'), S('我 游泳 会 。'), S('会 我 游泳 。'), S('我 游泳 会 了 。')],
        ['Benar. {会:会} + kata kerja = bisa karena sudah belajar. ' + E('A1'),
         '会 harus sebelum kata kerja, bukan sesudahnya. ' + E('A1'),
         '会 mengikuti subjek, tidak boleh di depan kalimat. ' + E('A2'),
         '会 sebelum kata kerja; 会了 di akhir tidak membentuk kalimat yang benar. ' + E('A5')],
        '会 + V: kemampuan hasil belajar.')
    add('Kamu sakit hari ini, jadi tidak boleh berenang. “Hari ini aku tidak bisa berenang (karena sakit).” dalam bahasa Mandarin adalah …',
        [S('我 今天 不 能 游泳 。'), S('我 今天 不 会 游泳 。'), S('我 今天 没有 游泳 。'), S('我 今天 不 要 游泳 。')],
        ['Benar. Keadaan (sakit) membuat tidak bisa = 不{能:能}. ' + E('A3'),
         '不会 berarti “tidak punya kemampuan” (tidak pandai berenang), bukan “tidak bisa karena keadaan”. ' + E('A2'),
         '没有 + V hanya melaporkan bahwa tindakan tidak terjadi, tanpa makna “tidak boleh/tidak bisa”. ' + E('A3'),
         '不要 berarti “jangan / tidak mau”, bukan “tidak bisa karena sakit”. ' + E('D4')],
        '能 = bisa/boleh karena keadaan; 会 = bisa karena belajar.')
    add('Dokter bilang kamu belum boleh berolahraga. “Kamu sekarang tidak boleh olahraga.” dalam bahasa Mandarin adalah …',
        [S('你 现在 不 能 运动 。'), S('你 现在 不 会 运动 。'), S('你 现在 不 想 运动 。'), S('你 现在 没有 运动 。')],
        ['Benar. Larangan karena keadaan kesehatan = 不{能:能}. ' + E('A4'),
         '不会 = tidak punya keterampilan; bukan larangan dokter. ' + E('A2'),
         '不想 = tidak ingin; bukan “tidak boleh”. ' + E('C4'),
         '没有 运动 = tidak (sedang) berolahraga sebagai fakta, bukan “tidak boleh”. ' + E('A3')],
        '不能 untuk larangan atau halangan keadaan.')
    add('“Mereka main sepak bola di sekolah.” dalam bahasa Mandarin adalah …',
        [S('他们 在 学校 踢 足球 。'), S('他们 踢 足球 在 学校 。'), S('他们 在 踢 足球 学校 。'), S('他们 学校 在 踢 足球 。')],
        ['Benar. {在:在} + tempat + kata kerja: tempat sebelum kata kerja. ' + E('B2'),
         'Tempat tidak boleh di akhir; taruh 在 + tempat sebelum kata kerja. ' + E('B2'),
         '在 menempel pada tempatnya (在学校), bukan pada kata kerja. ' + E('B1'),
         '在 + tempat dahulu, baru kata kerja; 学校 tidak berdiri sebagai subjek kedua. ' + E('B2')],
        '在 + tempat + V.')
    add('“Dia sedang menonton TV.” dalam bahasa Mandarin adalah …',
        [S('他 正在 看 电视 。'), S('他 看 正在 电视 。'), S('他 正在 电视 看 。'), S('正在 他 看 电视 。')],
        ['Benar. {正在:正在} + kata kerja = sedang. ' + E('B3'),
         '正在 harus sebelum kata kerja 看. ' + E('B3'),
         'Objek (电视) sesudah kata kerja, bukan sebelumnya. ' + E('B3'),
         'Subjek (他) di depan, baru 正在. ' + E('B4')],
        '正在 + V (tanpa 了).')
    add('“Kamu lagi ngapain?” (sedang berlangsung, santai) dalam bahasa Mandarin adalah …',
        [S('你 在 做 什么 呢 ？'), S('你 做 什么 在 呢 ？'), S('你 什么 在 做 呢 ？'), S('你 在 做 呢 什么 ？')],
        ['Benar. 在 + kata kerja + kata tanya + {呢:呢} di akhir. ' + E('B5'),
         '在 harus sebelum kata kerja 做. ' + E('B5'),
         'Kata tanya 什么 sesudah kata kerja 做 (做什么), tidak sebelumnya. ' + E('B5'),
         '呢 ditaruh di akhir kalimat. ' + E('B5')],
        '你在做什么呢？ = lagi apa?')
    add('“Aku bermain basket bersama teman.” dalam bahasa Mandarin adalah …',
        [S('我 和 朋友 一起 打 篮球 。'), S('我 一起 和 朋友 打 篮球 。'), S('我 和 一起 朋友 打 篮球 。'), S('我 打 篮球 和 朋友 一起 。')],
        ['Benar. {和:和} + orang + 一起 + kata kerja. ' + E('C1'),
         '和 + orang dahulu, baru 一起. ' + E('C1'),
         '一起 ditaruh sesudah “和 + orang”. ' + E('C4'),
         'Teman perjalanan sebelum kata kerja, bukan di akhir. ' + E('C1')],
        '和 + orang + 一起 + V.')
    add('“Besok kami pergi ke sekolah untuk berlari.” dalam bahasa Mandarin adalah …',
        [S('明天 我们 去 学校 跑步 。'), S('明天 我们 跑步 去 学校 。'), S('明天 我们 去 跑步 学校 。'), S('我们 明天 学校 去 跑步 。')],
        ['Benar. 去 + tempat + kegiatan (连动句). ' + E('C3'),
         'Urutan ini berarti “berlari menuju sekolah”, jadi maknanya berubah. ' + E('C3'),
         'Tempat harus sesudah 去, bukan sesudah kegiatan. ' + E('C3'),
         'Tempat tidak boleh di depan 去; pola: 去 + tempat + kegiatan. ' + E('C2')],
        '去 + tempat + V.')
    add('“Yuk kita istirahat sebentar.” dalam bahasa Mandarin adalah …',
        [S('我们 休息 一下 吧 。'), S('我们 一下 休息 吧 。'), S('我们 休息 吧 一下 。'), S('一下 我们 休息 吧 。')],
        ['Benar. Kata kerja + {一下:一下} + 吧 di akhir. ' + E('D1'),
         '一下 harus sesudah kata kerja. ' + E('D2'),
         '吧 ditaruh di akhir kalimat. ' + E('D1'),
         '一下 mengikuti kata kerja, tidak boleh di depan kalimat. ' + E('D3')],
        'V + 一下 + 吧.')
    add('“Jangan berlari terlalu cepat.” dalam bahasa Mandarin adalah …',
        [S('不要 跑 太 快 。'), S('不要 太 跑 快 。'), S('不要 跑 快 太 。'), S('没有 跑 太 快 。')],
        ['Benar. {不要:不要} + kata kerja + 太 + kata sifat. ' + E('D4'),
         '太 harus sebelum kata sifat 快. ' + E('D4'),
         '太 sebelum kata sifat, bukan sesudahnya. ' + E('D4'),
         '没有 hanya menyatakan bahwa sesuatu tidak terjadi, bukan larangan. ' + E('D5')],
        '不要 = jangan.')
    add('“Aku agak capek.” dalam bahasa Mandarin adalah …',
        [S('我 有点儿 累 。'), S('我 累 有点儿 。'), S('我 有点儿 很 累 。'), S('我 是 有点儿 累 。')],
        ['Benar. {有点儿:有点儿} + kata sifat. ' + E('E2'),
         '有点儿 harus sebelum kata sifat. ' + E('E2'),
         'Satu kata tingkat saja; 有点儿 dan 很 tidak ditumpuk. ' + E('E1'),
         'Kata sifat tidak memakai 是. ' + E('E1')],
        '有点儿 + kata sifat = agak.')
    add('“Berolahraga baik untuk badan.” dalam bahasa Mandarin adalah …',
        [S('运动 对 身体 好 。'), S('运动 身体 对 好 。'), S('运动 好 对 身体 。'), S('对 运动 身体 好 。')],
        ['Benar. {对:对} + sasaran + 好. ' + E('E4'),
         '对 harus sebelum 身体 (对身体). ' + E('E4'),
         '好 ditaruh di akhir, sesudah 对身体. ' + E('E5'),
         '对 + 身体 harus berdampingan dan sesudah subjek. ' + E('E4')],
        '对 + 身体 + 好.')
    return dict(t='mcq', title='Pilihan ganda: 会 vs 能, 在/正在/呢, 和…一起, 一下/不要/吧, 有点儿 dan 对…好', instr='Pilih satu jawaban. Pembahasan muncul setelah menjawab.', qs=qs)


def fill_g():
    qs = []

    def add(q, ans, show, e, hint, tip): qs.append(dict(q=q, ans=ans, show=show, e=kw(e), hint=hint, tip=tip))
    add('我___游泳。 (bisa karena belajar; satu huruf; hanzi atau pinyin)', ['hui', '会'], 'huì (会)', '我{会:会}游泳 = aku bisa berenang. ' + E('A1'), 'tanpa nada', '会 = kemampuan hasil belajar.')
    add('今天我很累，不___去跑步。 (tidak bisa karena keadaan; satu huruf; hanzi atau pinyin)', ['neng', '能'], 'néng (能)', '不{能:能}去跑步 = tidak bisa pergi lari. ' + E('A3'), 'tanpa nada', '能 = karena keadaan.')
    add('他___看电视。 (sedang; dua huruf; hanzi atau pinyin)', ['zhengzai', '正在', 'zheng zai'], 'zhèng zài (正在)', '{正在:正在}看电视 = sedang menonton TV. ' + E('B3'), 'tanpa nada, spasi boleh', '正在 + V.')
    add('我___学校踢足球。 (di; satu huruf; hanzi atau pinyin)', ['zai', '在'], 'zài (在)', '{在:在}学校踢足球 = main sepak bola di sekolah. ' + E('B2'), 'tanpa nada', '在 + tempat + V.')
    add('你在做什么___？ (partikel suasana “lagi”; satu huruf; hanzi atau pinyin)', ['ne', '呢'], 'ne (呢)', '你在做什么{呢:呢}？ ' + E('B5'), 'tanpa nada', '呢 di akhir kalimat.')
    add('我___朋友一起打篮球。 (bersama; satu huruf; hanzi atau pinyin)', ['he', '和'], 'hé (和)', '{和:和}朋友一起打篮球. ' + E('C1'), 'tanpa nada', '和 + orang + 一起 + V.')
    add('我们休息___吧。 (sebentar; dua huruf; hanzi atau pinyin)', ['yixia', '一下', 'yi xia'], 'yí xià (一下)', '休息{一下:一下}吧 = istirahat sebentar yuk. ' + E('D1'), 'tanpa nada, spasi boleh', 'V + 一下.')
    add('___跑太快。 (jangan; dua huruf; hanzi atau pinyin)', ['buyao', '不要', 'bu yao'], 'bú yào (不要)', '{不要:不要}跑太快 = jangan berlari terlalu cepat. ' + E('D4'), 'tanpa nada, spasi boleh', '不要 + V.')
    add('运动___身体好。 (bagi; satu huruf; hanzi atau pinyin)', ['dui', '对'], 'duì (对)', '运动{对:对}身体好 = olahraga baik bagi badan. ' + E('E4'), 'tanpa nada', '对 + sasaran + 好.')
    add('今天___热。 (sangat sekali; dua huruf; hanzi atau pinyin)', ['feichang', '非常', 'fei chang'], 'fēi cháng (非常)', '今天{非常:非常}热 = hari ini panas sekali. ' + E('E1'), 'tanpa nada, spasi boleh', '非常 + kata sifat.')
    return dict(t='fill', title='Isian', instr='Ketik jawaban lalu tekan Periksa. Pinyin tanpa nada diterima, kecuali soal yang meminta hanzi.', qs=qs)


def writing():
    m = S('我 经常 和 朋友 一起 踢 足球 。 我 会 游泳 ， 也 喜欢 跑步 。 今天 我 有点儿 累 ， 现在 在 家 休息 。 运动 对 身体 很 好 。')
    tr = ('{我:Aku} {经常:sering} {和:bersama} {朋友:teman} {一起:sama-sama} {踢:main} {足球:sepak bola}. {我:Aku} {会:bisa} {游泳:berenang}, {也:juga} {喜欢:suka} {跑步:lari}. '
          '{今天:Hari ini} {我:aku} {有点儿:agak} {累:capek}, {现在:sekarang} {在:di} {家:rumah} {休息:istirahat}. {运动:Olahraga} {对:bagi} {身体:badan} {很:sangat} {好:baik}.')
    prompt = ('Ceritakan kebiasaan olahragamu. Tulis 3 sampai 6 kalimat sederhana: (1) olahraga apa yang kamu suka atau sering lakukan, dengan siapa (我经常和……一起……), (2) apa yang kamu bisa (我会游泳 / 我不会打篮球), (3) keadaanmu sekarang (我有点儿累, 我现在在家休息) atau apa yang tidak bisa kamu lakukan karena keadaan (今天我不能……), dan bila bisa (4) mengapa olahraga baik (运动对身体好). '
              'Pakai kata hari ini bila bisa (运动, 跑步, 游泳, 篮球, 足球, 踢, 打, 跳舞, 身体, 累, 经常, 开始, 休息, 一起) dan kata lama (想, 喜欢, 和, 朋友, 家, 学校).')
    copy = ('Tingkat: HSK 1 (Mandarin, Fase 1)\nKelas: Grammar+Writing 42, Senin 28 Desember 2026\nSoal: ' + prompt + '\n\nJawaban saya:\n{{ANSWER}}\n\n'
            'Tolong koreksi jawaban saya: tunjukkan setiap kesalahan beserta alasannya, tuliskan versi perbaikannya (hanzi plus pinyin), beri skor per kriteria (isi, pola, kosakata, hanzi dan tanda baca), dan beri 3 catatan prioritas untuk latihan berikutnya.')
    return dict(t='writing', title='Writing: olahraga dan badan sehat', level='HSK 1: 3 sampai 6 kalimat sederhana', prompt=prompt, placeholder='Contoh awal: 我经常和朋友一起打篮球。',
        checks=[dict(label='3 sampai 6 kalimat', kind='sent', min=3, max=6),
                dict(label='Menyebut olahraga (运动, 跑步, 游泳, 篮球, 足球, 跳舞, 踢, atau 打)', kind='re', re='运动|跑步|游泳|篮球|足球|跳舞|踢|打'),
                dict(label='Memakai 会 atau 能 untuk “bisa”', kind='re', re='会|能'),
                dict(label='Menyebut teman atau keluarga (和……一起, 朋友, 爸爸, 姐姐, atau 哥哥)', kind='re', re='一起|朋友|爸爸|妈妈|姐姐|哥哥'),
                dict(label='Menyebut keadaan atau tempat (累, 热, 休息, 在, 家, atau 学校)', kind='re', re='累|热|休息|在|家|学校'),
                dict(label='Memakai 很, 非常, 太, atau 有点儿 dengan kata sifat', kind='re', re='很|非常|太|有点儿'),
                dict(label='Berakhir dengan tanda baca (。！？)', kind='end')],
        model=m.glyph() + '<br><span class="ir" lang="id">' + m.tr(tr) + '</span><br><span class="ir">' + m.py + '</span>',
        rubric=['Isi (2 poin): olahraga yang dilakukan dan dengan siapa, apa yang bisa atau tidak bisa, dan keadaan sekarang atau alasan olahraga baik bagi badan.',
                'Pola (2 poin): 会 (kemampuan) dan 能 (keadaan) dipakai dengan tepat; 在 + tempat + V atau 正在 + V; 和 + orang + 一起 + V; V + 一下 atau 不要 + V; 很/非常/太/有点儿 + kata sifat; 对 + 身体 + 好.',
                'Kosakata (1 poin): memakai kata dari kelas hari ini (运动, 跑步, 游泳, 篮球, 足球, 踢, 打, 跳舞, 身体, 累, 经常, 开始, 休息, 一起).'],
        copy=copy)


# ---------- 5 soal: buat kalimat dari vocab hari ini ----------
KAL = [
 dict(hz='踢', py='tī', ar='menendang; main (sepak bola)', cls='kata kerja (HSK 2, baru)', ctx='Katakan kamu atau temanmu bermain sepak bola di suatu tempat.', re='踢', minc=6,
      model=S('我 和 朋友 在 学校 踢 足球 。'), tr='{我:Aku} {和:bersama} {朋友:teman} {在:di} {学校:sekolah} {踢:main} {足球:sepak bola}.',
      note='踢足球 = main sepak bola (memakai kaki), sedangkan basket memakai 打: 打篮球. Tempat 在 + tempat ditaruh sebelum 踢.', err='我 打 足球 (sepak bola pakai 踢: 我踢足球).'),
 dict(hz='游泳', py='yóu yǒng', ar='berenang', cls='kata kerja (HSK 2, baru)', ctx='Katakan kamu ingin pergi berenang bersama ayah atau temanmu.', re='游泳', minc=6,
      model=S('我 想 和 爸爸 一起 去 游泳 。'), tr='{我:Aku} {想:ingin} {和:bersama} {爸爸:ayah} {一起:sama-sama} {去:pergi} {游泳:berenang}.',
      note='去游泳 = pergi berenang; 会游泳 = bisa berenang. 游泳 sudah berarti “berenang”, tidak perlu kata lain.', err='我 去 游泳 在 学校 (tempat sebelum kata kerja: 我在学校游泳).'),
 dict(hz='累', py='lèi', ar='capek, lelah', cls='kata sifat (HSK 2, baru)', ctx='Katakan kamu capek hari ini dan ingin istirahat sebentar.', re='累', minc=6,
      model=S('今天 我 有点儿 累 ， 想 休息 一下 。'), tr='{今天:Hari ini} {我:aku} {有点儿:agak} {累:capek}, {想:ingin} {休息:istirahat} {一下:sebentar}.',
      note='累 kata sifat: pakai 很 / 有点儿 / 太 dan tanpa 是. 太累了 = capek sekali.', err='我 是 累 (kata sifat tanpa 是: 我很累).'),
 dict(hz='经常', py='jīng cháng', ar='sering', cls='kata keterangan (HSK 2, baru)', ctx='Katakan seberapa sering kamu berolahraga dan olahraga apa.', re='经常', minc=6,
      model=S('我 经常 和 朋友 一起 跑步 。'), tr='{我:Aku} {经常:sering} {和:bersama} {朋友:teman} {一起:sama-sama} {跑步:lari}.',
      note='经常 ditaruh sesudah subjek dan sebelum kata kerja (atau sebelum 和…一起).', err='我 跑步 经常 (keterangan sebelum kata kerja: 我经常跑步).'),
 dict(hz='身体', py='shēn tǐ', ar='badan, tubuh', cls='kata benda (HSK 2, baru)', ctx='Katakan satu olahraga yang baik untuk badan.', re='身体', minc=6,
      model=S('跑步 对 身体 很 好 。'), tr='{跑步:Berlari} {对:bagi} {身体:badan} {很:sangat} {好:baik}.',
      note='对 + 身体 + 好 = baik bagi badan. 身体 juga dipakai pada 身体好 (sehat).', err='跑步 好 对 身体 (对身体 dulu, baru 好: 跑步对身体好).'),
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
    allowed = ''.join(sorted(set(''.join(H1) + '运动跑步游泳篮球足球打踢跳舞身体累快经常开始慢一起')))
    head = ('Tingkat: HSK 1 (Mandarin, Fase 1)\nKelas: Grammar+Writing 42, Senin 28 Desember 2026 (tema Olahraga dan Badan Sehat)\n'
            'Latihan: buat SATU kalimat HSK 1 dalam bahasa Mandarin untuk tiap kata vocab hari ini (boleh memakai pola grammar hari ini).\n')
    tail = ('\nTolong koreksi tiap kalimat saya: tunjukkan kesalahan beserta alasannya, tuliskan versi perbaikannya (hanzi plus pinyin), beri skor per kriteria (kata target dipakai dengan tepat, pola/urutan kata, kosakata HSK 1, hanzi dan tanda baca), '
            'lalu beri 3 catatan prioritas untuk latihan berikutnya.')
    return dict(t='kalimat', title='Buat kalimat dari vocab hari ini', level='HSK 1: 5 kalimat, satu kata per soal',
                intro='Tulis SATU kalimat bahasa Mandarin yang memakai kata target di tiap soal. Boleh juga memakai pola grammar hari ini (会 vs 能, 在/正在 + V, 和…一起, V + 一下 dan 不要, 有点儿 dan 对…好). Cek mandiri hanya berupa centang per kriteria karena kalimat bebas tidak bisa dinilai benar/salah mutlak; hasil lengkapnya dikoreksi Claude lewat tombol salin di bawah.',
                items=items, allowed=allowed, copy_head=head, copy_tail=tail)


def build():
    data = {'tabs': [{'id': 'pola', 'label': '1 · Pola', 'blocks': [{'t': 'html', 'html': pola()}]},
                     {'id': 'latihan', 'label': '2 · Latihan', 'blocks': [mcq_g(), fill_g()]},
                     {'id': 'writing', 'label': '3 · Writing', 'blocks': [writing()]},
                     {'id': 'kalimat', 'label': '4 · Kalimat Vocab', 'blocks': [kalimat()]}]}
    shell = ROOT + '/grammar-writing-8/2026-12/grammar-writing-8_kamis_3_12_2026.html'
    sub = 'Fase 1, Senin 28 Desember 2026. Pola utama 会 vs 能 (bisa karena belajar vs karena keadaan) dan 在 / 正在 + V (+ 呢); pola pendukung 和 + orang + 一起 + V dengan 去 + tempat + V, V + 一下 / 不要 / 吧, serta 很 / 非常 / 太 / 有点儿 + kata sifat dan 对 身体 好. Tema Olahraga dan Badan Sehat, sama dengan Listening 43 dan Vocab 42. Latihan, tugas Writing, lalu 5 soal membuat kalimat dari vocab hari ini.'
    how = ['Baca tab Pola dulu. Ada bentuk Formal dan Sehari-hari.', 'Kerjakan Latihan (pilihan ganda dan isian). Jawaban salah dibahas lengkap.', 'Tulis di tab Writing dan tab Kalimat Vocab, cek mandiri, lalu salin untuk dikoreksi Claude di Project khusus.']
    footer = ('Sumber/acuan: silabus HSK 3.0 (2025), butir grammar HSK 1 (repo krmanik/HSK-3.0, “HSK Grammar/HSK 1.txt”): 能愿动词 会、能; 时间副词 在、正在; 进行态 在/正在 + 动词 (+ 呢); 介词 在、和1、对; 连动句1; 动词 + 动量补语; 否定副词 不要; 语气助词 吧1、呢; 程度副词 非常、很、太、有(一)点儿. '
              '一起 adalah kata tambahan HSK 2 (ditandai). Ide topik perbandingan dari halaman indeks grammar Mandarin Bean (会 vs 能, 在 vs 正在 vs 呢, 一下); penjelasan dan contoh ditulis sendiri. Kata yang dipakai dari kosakata HSK 1, Vocab 42 (kata baru HSK 2: 运动, 跑步, 游泳, 篮球, 足球, 球, 打, 踢, 跳舞, 身体, 累, 快, 经常, 开始, 跑, 慢), dan kelas sebelumnya. Kelas dibuat dengan bantuan Claude.')
    T = 'Olahraga dan Badan Sehat: 会 vs 能, 在/正在, 和…一起, 一下/不要, 对…好'
    shell_data_page(shell, OUT, 'Grammar+Writing 42 · Mandarin HSK 1 · ' + T, 'Grammar+Writing 42: Mandarin HSK 1 · ' + T, sub, how, footer, data)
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
