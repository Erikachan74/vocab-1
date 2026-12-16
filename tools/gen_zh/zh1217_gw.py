import sys, os, re, json, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zhlib
from zhlib import *
import zh1217_gw_s
from zh1217_gw_s import S, disp
import zh1214_gw as OLD  # pakai ulang JS Kalimat Vocab dan helper
ROOT = '/home/claude/vocab-1'
OUT = ROOT + '/grammar-writing-28/2026-12/grammar-writing-28_kamis_17_12_2026.html'
H1 = json.load(open('/tmp/hsk/New HSK (2025)/hsk_all_words.json'))['hsk1']
KALIMAT_JS = OLD.KALIMAT_JS


def head_glyphs(sents, sep=' / '):
    return sep.join(x if isinstance(x, str) else x.glyph() for x in sents)


def fs(s): return s.glyph() + ' (' + s.py + ')'


def art(heads, mean, exs, note):
    e = ''.join('<div class="exl"><div class="zhq">%s</div><div class="gloss" lang="id">%s</div></div>' % (s.glyph(), s.tr(t)) for s, t in exs)
    return '<article class="gp"><h4 class="gph">%s</h4><p class="mean" lang="id">%s</p><div class="exs">%s</div><p class="note" lang="id">%s</p></article>' % (head_glyphs(heads), mean, e, note)


def pola():
    a1 = art([S('你 什么 时候 有 时间 ？'), S('我 明天 下午 有 时间 。')],
        'Pola utama 1: 什么时候 + kata kerja, dan 有 + 时间 (butir HSK 1: 疑问代词 什么 dan 几, 时间表示法, 有字句 “表示领有”). 什么时候 (shén me shí hou) = kapan. Seperti kata waktu lain, kata tanya waktu diletakkan SEBELUM kata kerja: 你什么时候有时间？ = kapan kamu punya waktu? 有时间 = punya waktu luang; negatifnya 没有时间. Jawaban memakai kata waktu di tempat yang sama: 我明天下午有时间. Kata waktu dalam sehari: 上午 (pagi), 中午 (siang), 下午 (sore), 晚上 (malam). Urutan umum: hari lalu bagian hari (明天下午).',
        [(S('你 什么 时候 有 时间 ？'), '{你:Kamu} {什么:apa} {时候:waktu} {有:punya} {时间:waktu luang}? (kapan kamu punya waktu?)'),
         (S('我 明天 下午 有 时间 。'), '{我:Aku} {明天:besok} {下午:sore} {有:punya} {时间:waktu luang}.'),
         (S('我们 什么 时候 见 ？'), '{我们:Kita} {什么:apa} {时候:waktu} {见:bertemu}? (kapan kita bertemu?)'),
         (S('他 今天 上午 没有 时间 。'), '{他:Dia} {今天:hari ini} {上午:pagi} {没有:tidak punya} {时间:waktu luang}.'),
         (S('你 什么 时候 来 我 家 ？'), '{你:Kamu} {什么:apa} {时候:waktu} {来:datang} ke {我:rumahku} {家:}?'.replace(' {我:rumahku} {家:}', ' rumahku'))],
        'Formal: ' + fs(S('请问 ， 您 什么 时候 有 时间 ？')) + ' = Permisi, kapan Anda punya waktu? Sehari-hari: ' + fs(S('你 什么 时候 有 时间 ？')) + ' = Kapan kamu ada waktu? Salah umum: 你有时间什么时候？ (kata tanya sebelum kata kerja: 你什么时候有时间？) dan 我有时间明天 (kata waktu sebelum kata kerja: 我明天有时间).')
    a2 = art([S('给 朋友 打电话'), S('我 想 打 一 个 电话')],
        'Pola utama 2: 给 + orang + 打电话 (pola yang muncul di Listening 29; 给 dan 打电话 sama-sama kata HSK 1, tetapi pola ini bukan butir grammar resmi tersendiri, jadi dibahas sebagai pola tambahan). 打电话 = menelepon. Penerima telepon ditaruh DI DEPAN dengan 给 (gěi, “kepada”): 我给朋友打电话 = aku menelepon temanku. Jangan menaruh penerima setelah 打电话: 我打电话朋友 salah. 打电话 adalah kata kerja terpisah (离合词) seperti 睡觉 dan 看病 (Grammar+Writing 22): jumlah boleh disisipkan, 打一个电话 = menelepon satu kali (打 yang berdiri sendiri adalah kata tambahan HSK 2). Saat telepon tersambung: 喂 (wèi) = halo.',
        [(S('我 给 朋友 打电话 。'), '{我:Aku} {给:kepada} {朋友:temanku} {打电话:menelepon}.'),
         (S('你 到 家 给 我 打电话 。'), '{你:Kamu} {到:tiba di} {家:rumah}, {给:kepada} {我:aku} {打电话:telepon}.'),
         (S('昨天 他 给 老师 打电话 。'), '{昨天:Kemarin} {他:dia} {给:kepada} {老师:guru} {打电话:menelepon}.'),
         (S('我 想 打 一 个 电话 。'), '{我:Aku} {想:ingin} {打:menelepon} satu {个:} {电话:telepon}.'.replace(' {个:}', '')),
         (S('喂 ， 你 好 ！'), '{喂:Halo}, {你:kamu} {好:baik}! (Halo, apa kabar!)')],
        'Formal: ' + fs(S('我 可以 给 您 打电话 吗 ？')) + ' = Bolehkah saya menelepon Anda? Sehari-hari: ' + fs(S('我 给 你 打电话 ， 好 吗 ？')) + ' = Aku telepon kamu ya? Salah umum: 我打电话朋友 (penerima harus pakai 给 di depan: 我给朋友打电话).')
    a3 = art([S('和 朋友 一起 去'), S('我们 一起 去 吧')],
        'Pola pendukung 1: 和 + orang + 一起 + kata kerja (butir HSK 1: 介词 和 “引出对象”). 和 (hé) + orang menunjukkan teman melakukan sesuatu dan SELALU sebelum kata kerja: 我想和朋友一起去看电影 = aku ingin pergi menonton film bersama temanku. 一起 (yì qǐ) = bersama; ini kata tambahan dari HSK 2 yang sengaja ditandai karena dipakai terus untuk mengajak; kalimat tanpa 一起 tetap benar (我和朋友去看电影). Ajakan ditutup dengan 吧: 我们一起去吧！ = yuk pergi bersama. Beda dari 和 sebagai “dan” yang menyambung dua benda: 我和你.',
        [(S('我 想 和 朋友 一起 去 看 电影 。'), '{我:Aku} {想:ingin} {和:bersama} {朋友:temanku} {一起:bersama} {去:pergi} {看:menonton} {电影:film}.'),
         (S('我们 一起 去 电影院 吧 ！'), '{我们:Kita} {一起:bersama} {去:pergi} ke {电影院:bioskop}, yuk!'),
         (S('他 和 同学 一起 学习 汉语 。'), '{他:Dia} {和:bersama} {同学:teman sekelasnya} {一起:bersama} {学习:belajar} {汉语:bahasa Mandarin}.'),
         (S('你 想 和 我 一起 吃饭 吗 ？'), '{你:Kamu} {想:ingin} {和:bersama} {我:aku} {一起:bersama} {吃饭:makan}?'),
         (S('我 和 你 都 是 学生 。'), '{我:Aku} {和:dan} {你:kamu} {都:sama-sama} {是:adalah} {学生:pelajar}.')],
        'Formal: ' + fs(S('我 想 和 您 一起 去 医院 。')) + ' = Saya ingin pergi ke rumah sakit bersama Anda. Sehari-hari: ' + fs(S('我们 一起 去 吧 ！')) + ' = Yuk pergi bareng! Salah umum: 我去和朋友 (和 + orang sebelum kata kerja: 我和朋友去) dan 我一起想和朋友去 (urutan: 和 + orang + 一起 + kata kerja).')
    a4 = art([S('请 等 一下'), S('请问')],
        'Pola pendukung 2: 请 + kata kerja + 一下, dan ucapan telepon (butir HSK 1: 动词 + 动量补语 一下; 叹词 喂). 请 (qǐng) + kata kerja = “tolong …” yang sopan: 请等一下 = tolong tunggu sebentar. 一下 (yí xià) sesudah kata kerja = “sebentar / coba”, melunakkan: 问一下, 看一下, 等一下. 等 (děng) = menunggu (kata tambahan HSK 2). Ucapan di telepon: 喂, 请问 + nama + 在吗？ = halo, apakah … ada?; 我找 + nama = aku mencari …; 他不在 = dia tidak ada; 没听见 = tidak terdengar; 对不起 = maaf.',
        [(S('请 等 一下 。'), '{请:Tolong} {等:tunggu} {一下:sebentar}.'),
         (S('喂 ， 请问 小明 在 吗 ？'), '{喂:Halo}, {请问:permisi}, apakah {小明:Xiao Ming} {在:ada}?'),
         (S('我 看 一下 手机 。'), '{我:Aku} {看:lihat} {一下:sebentar} {手机:ponselku}.'),
         (S('我 找 小王 。'), '{我:Aku} {找:mencari} {小王:Xiao Wang}.'),
         (S('对不起 ， 我 没 听见 。'), '{对不起:Maaf}, {我:aku} {没:tidak} {听见:mendengar}.')],
        'Formal: ' + fs(S('请 您 等 一下 ， 好 吗 ？')) + ' = Mohon Anda menunggu sebentar, bisa? Sehari-hari: ' + fs(S('等 一下 吧 。')) + ' = Tunggu bentar ya. Salah umum: 等一下请 (请 di depan kata kerja: 请等一下) dan 我不听见 (negasi 听见 memakai 没: 我没听见).')
    a5 = art([S('十 二 月 十 八 号'), S('几 月 几 号')],
        'Pola pendukung 3: tanggal dengan 月 dan 号, dan 星期 (butir HSK 1: 年、月、日、星期表示法, 时量词 号). Tanggal ditulis besar ke kecil: bulan + 月 + hari + 号: 十二月十八号 = 18 Desember. Tanya dengan 几月几号 (jǐ yuè jǐ hào) = tanggal berapa; hari dengan 星期几. Contoh urutan: 十二月十八号, 星期五. 号 juga berarti nomor: 手机号 = nomor ponsel; angka 一 di nomor telepon dibaca yāo supaya tidak mirip 七. Jawaban 是 boleh dihilangkan: 明天十八号 (名词谓语句).',
        [(S('明天 是 十 二 月 十 八 号 。'), '{明天:Besok} {是:adalah} {十:sepuluh} {二:dua} {月:bulan} {十:sepuluh} {八:delapan} {号:tanggal}. (18 Desember)'),
         (S('今天 几 月 几 号 ？'), '{今天:Hari ini} {几:berapa} {月:bulan} {几:berapa} {号:tanggal}?'),
         (S('星期五 是 十 八 号 。'), '{星期五:Jumat} {是:adalah} tanggal {十:sepuluh} {八:delapan} {号:tanggal}.'),
         (S('你 的 手机 号 是 多少 ？'), '{你:Kamu} punya {手机:ponsel} {号:nomor} {是:adalah} {多少:berapa}?'),
         (S('我们 十 八 号 下午 见 。'), '{我们:Kita} {十:sepuluh} {八:delapan} {号:tanggal} {下午:sore} {见:bertemu}.')],
        'Formal: ' + fs(S('请问 ， 今天 是 几 月 几 号 ？')) + ' = Permisi, hari ini tanggal berapa? Sehari-hari: ' + fs(S('今天 几 号 ？')) + ' = Hari ini tanggal berapa? Salah umum: 十八号十二月 (urutan Indonesia terbalik; di Mandarin bulan dulu: 十二月十八号).')
    return ('<h3 lang="id">Pola utama: 什么时候 + kata kerja / 有时间, 给 + orang + 打电话; pola pendukung: 和 + orang + 一起, 请 + 等 一下, tanggal 月 / 号</h3><p class="instr" lang="id">Tema sama dengan Listening 29 dan Vocab 28 hari ini: telepon dan janji bertemu. Butir resmi HSK 1 (silabus 2025, acuan krmanik/HSK-3.0 “HSK Grammar/HSK 1.txt”): 疑问代词, 有字句, 介词 和, 动量补语 一下, 年月日星期表示法, 叹词 喂. Pola 给 + orang + 打电话 dan kata 等, 一起 ditandai sebagai tambahan HSK 2.</p>'
            '<div class="exs" style="gap:12px">' + a1 + a2 + a3 + a4 + a5 + '</div>')


_RNG = random.Random(1217)


def mcq_g():
    qs = []

    def add(q, items, why, tip):
        """items[0] = jawaban benar; urutan opsi diacak (seed tetap) dan pembahasan ikut diacak."""
        idx = list(range(len(items)))
        _RNG.shuffle(idx)
        opts = [items[i].glyph() for i in idx]
        ans = idx.index(0)
        qs.append(dict(q=q, opts=opts, ans=ans, why=[kw(why[i]) for i in idx], tip=tip))

    add('“Kapan kamu punya waktu?” dalam bahasa Mandarin adalah …',
        [S('你 什么 时候 有 时间 ？'), S('你 有 时间 什么 时候 ？'), S('你 怎么 有 时间 ？'), S('什么 时候 你 时间 有 ？')],
        ['Benar. {什么:什么}{时候:时候} + kata kerja ({有:有}) + 时间. ' + ex(S('我们 什么 时候 见 ？'), '{我们:Kita} {什么:apa} {时候:waktu} {见:bertemu}? (kapan kita bertemu?)'),
         'Kata tanya waktu tidak ditaruh di akhir; letakkan sebelum kata kerja. ' + ex(S('你 什么 时候 来 ？'), '{你:Kamu} {什么:apa} {时候:waktu} {来:datang}?'),
         '怎么 (zěn me) menanyakan cara, bukan waktu. ' + ex(S('你 怎么 去 学校 ？'), '{你:Kamu} {怎么:bagaimana} {去:pergi} ke {学校:sekolah}?'),
         'Susunan kata kacau: subjek (你) dulu, lalu kata tanya waktu, kata kerja, objek. ' + ex(S('你 明天 有 时间 吗 ？'), '{你:Kamu} {明天:besok} {有:punya} {时间:waktu luang} kah?')],
        'Kata tanya waktu sebelum kata kerja: 你什么时候有时间？')
    add('“Besok aku punya waktu.” dalam bahasa Mandarin adalah …',
        [S('我 明天 有 时间 。'), S('我 有 时间 明天 。'), S('我 有 明天 时间 。'), S('明天 我 时间 有 。')],
        ['Benar. Kata waktu ({明天:明天}) sebelum kata kerja ({有:有}). ' + ex(S('我 下午 有 时间 。'), '{我:Aku} {下午:sore} {有:punya} {时间:waktu luang}.'),
         'Kata waktu tidak ditaruh di akhir kalimat. ' + ex(S('他 今天 没有 时间 。'), '{他:Dia} {今天:hari ini} {没有:tidak punya} {时间:waktu luang}.'),
         'Kata waktu tidak ditaruh di antara kata kerja dan objek. ' + ex(S('我们 明天 见 。'), '{我们:Kita} {明天:besok} {见:bertemu}.'),
         'Kata kerja 有 harus sebelum objek 时间. ' + ex(S('我 有 一 个 手机 。'), '{我:Aku} {有:punya} satu {手机:ponsel}.')],
        'Subjek + kata waktu + kata kerja + objek.')
    add('“Aku menelepon temanku.” dalam bahasa Mandarin adalah …',
        [S('我 给 朋友 打电话 。'), S('我 打电话 朋友 。'), S('我 朋友 给 打电话 。'), S('我 和 朋友 打电话 。')],
        ['Benar. {给:给} + penerima + {打电话:打电话}. ' + ex(S('昨天 他 给 老师 打电话 。'), '{昨天:Kemarin} {他:dia} {给:kepada} {老师:guru} {打电话:menelepon}.'),
         'Penerima tidak boleh berada sesudah 打电话 tanpa 给. ' + ex(S('你 到 家 给 我 打电话 。'), '{你:Kamu} {到:tiba di} {家:rumah}, {给:kepada} {我:aku} {打电话:telepon}.'),
         '给 harus langsung di depan penerima, bukan sesudahnya. ' + ex(S('我 给 他 打电话 。'), '{我:Aku} {给:kepada} {他:dia} {打电话:menelepon}.'),
         '和 + orang = bersama orang itu, jadi “aku dan temanku menelepon (orang lain)”, bukan “aku menelepon temanku”. ' + ex(S('我 和 朋友 一起 去 。'), '{我:Aku} {和:bersama} {朋友:temanku} {一起:bersama} {去:pergi}.')],
        'Menelepon seseorang: 给 + orang + 打电话.')
    add('“Kalau sudah sampai rumah, telepon aku.” dalam bahasa Mandarin adalah …',
        [S('你 到 家 给 我 打电话 。'), S('你 给 我 到 家 打电话 。'), S('你 到 家 打电话 我 。'), S('你 到 家 我 给 打电话 。')],
        ['Benar. Urutan kejadian: {到:到} + tempat, lalu {给:给} + 我 + {打电话:打电话}. ' + ex(S('我 到 学校 给 你 打电话 。'), '{我:Aku} {到:tiba di} {学校:sekolah}, {给:kepada} {你:kamu} {打电话:menelepon}.'),
         '给 + 我 harus langsung di depan 打电话; 到家 tidak boleh disisipkan di tengah. ' + ex(S('你 给 我 打电话 。'), '{你:Kamu} {给:kepada} {我:aku} {打电话:menelepon}.'),
         '打电话 + 我 tanpa 给 tidak dipakai. ' + ex(S('我 给 朋友 打电话 。'), '{我:Aku} {给:kepada} {朋友:temanku} {打电话:menelepon}.'),
         '我 harus sesudah 给, bukan sebelum. ' + ex(S('他 给 老师 打电话 。'), '{他:Dia} {给:kepada} {老师:guru} {打电话:menelepon}.')],
        '到家 dulu (syarat), lalu 给我打电话.')
    add('“Aku ingin pergi menonton film bersama temanku.” dalam bahasa Mandarin adalah …',
        [S('我 想 和 朋友 一起 去 看 电影 。'), S('我 想 去 看 电影 和 朋友 一起 。'), S('我 想 一起 和 朋友 去 看 电影 。'), S('我 想 朋友 和 一起 去 看 电影 。')],
        ['Benar. {想:想} + {和:和} + orang + {一起:一起} + kata kerja. ' + ex(S('他 和 同学 一起 学习 汉语 。'), '{他:Dia} {和:bersama} {同学:teman sekelasnya} {一起:bersama} {学习:belajar} {汉语:bahasa Mandarin}.'),
         '和 + orang + 一起 harus sebelum kata kerja, bukan di akhir. ' + ex(S('你 想 和 我 一起 吃饭 吗 ？'), '{你:Kamu} {想:ingin} {和:bersama} {我:aku} {一起:bersama} {吃饭:makan}?'),
         'Urutan 一起 dan 和 terbalik: yang benar 和 朋友 一起. ' + ex(S('我们 一起 去 电影院 吧 ！'), '{我们:Kita} {一起:bersama} {去:pergi} ke {电影院:bioskop}, yuk!'),
         '和 harus tepat di depan orangnya (和朋友), bukan sesudahnya. ' + ex(S('我 和 你 都 是 学生 。'), '{我:Aku} {和:dan} {你:kamu} {都:sama-sama} {是:adalah} {学生:pelajar}.')],
        '和 + orang + 一起 + kata kerja.')
    add('“Tolong tunggu sebentar.” dalam bahasa Mandarin adalah …',
        [S('请 等 一下 。'), S('等 请 一下 。'), S('请 一下 等 。'), S('等 一下 请 。')],
        ['Benar. {请:请} + kata kerja + {一下:一下}. ' + ex(S('我 看 一下 手机 。'), '{我:Aku} {看:lihat} {一下:sebentar} {手机:ponselku}.'),
         '请 harus di depan kata kerja. ' + ex(S('请 问 一下 。'), '{请:Tolong} {问:tanya} {一下:sebentar}.'),
         '一下 harus langsung sesudah kata kerja (等一下), bukan sebelumnya. ' + ex(S('我 想 问 一下 老师 。'), '{我:Aku} {想:ingin} {问:bertanya} {一下:sebentar} pada {老师:guru}.'),
         '请 tidak ditaruh di akhir kalimat. ' + ex(S('请 坐 ， 请 喝 茶 。'), '{请:Silakan} {坐:duduk}, {请:silakan} {喝:minum} {茶:teh}.')],
        '请 + kata kerja + 一下.')
    add('Di telepon: “Halo, permisi, apakah Xiao Ming ada?” dalam bahasa Mandarin adalah …',
        [S('喂 ， 请问 小明 在 吗 ？'), S('喂 ， 小明 请问 在 吗 ？'), S('请问 喂 ， 小明 在 吗 ？'), S('喂 ， 请问 在 小明 吗 ？')],
        ['Benar. {喂:喂}, lalu {请问:请问} + nama + {在:在} + 吗. ' + ex(S('喂 ， 李老师 在 吗 ？'), '{喂:Halo}, {李老师:Bu Li} {在:ada} kah?'),
         '请问 harus sebelum nama orang. ' + ex(S('请问 ， 医院 在 哪儿 ？'), '{请问:Permisi}, {医院:rumah sakit} {在:di} {哪儿:mana}?'),
         '喂 dipakai membuka telepon, ditaruh paling depan. ' + ex(S('喂 ， 你 好 ！'), '{喂:Halo}, {你:kamu} {好:baik}!'),
         '在 + tempat = berada di; untuk menanyakan keberadaan orang: nama + 在吗. ' + ex(S('他 在 家 吗 ？'), '{他:Dia} {在:ada} di {家:rumah} kah?')],
        'Buka telepon: 喂, 请问 + nama + 在吗？')
    add('“Besok tanggal 18 Desember.” dalam bahasa Mandarin adalah …',
        [S('明天 是 十 二 月 十 八 号 。'), S('明天 是 十 八 号 十 二 月 。'), S('明天 是 十 二 号 十 八 月 。'), S('明天 是 月 十 二 号 十 八 。')],
        ['Benar. Bulan dulu ({十:十}{二:二}{月:月}), lalu tanggal (十八{号:号}). ' + ex(S('今天 是 十 二 月 十 七 号 。'), '{今天:Hari ini} {是:adalah} {十:sepuluh} {二:dua} {月:bulan} {十:sepuluh} {七:tujuh} {号:tanggal}.'),
         'Urutan Mandarin besar ke kecil: bulan sebelum hari; 十八号 tidak boleh sebelum 十二月. ' + ex(S('星期五 是 十 八 号 。'), '{星期五:Jumat} {是:adalah} tanggal {十:sepuluh} {八:delapan} {号:tanggal}.'),
         'Angkanya tertukar: 十二号十八月 berarti “tanggal 12 bulan 18” (tidak ada). 月 selalu mengikuti angka bulan (1-12). ' + ex(S('十 二 月 有 三 十 一 天 。'), 'Bulan Desember {有:ada} 31 hari.'.replace('{有:ada}', 'ada')),
         '月 harus sesudah angka bulan (十二月), bukan di depannya. ' + ex(S('我们 十 八 号 下午 见 。'), '{我们:Kita} {十:sepuluh} {八:delapan} {号:tanggal} {下午:sore} {见:bertemu}.')],
        'Tanggal: bulan + 月 + hari + 号 (besar ke kecil).')
    add('“Hari ini tanggal berapa?” dalam bahasa Mandarin adalah …',
        [S('今天 几 月 几 号 ？'), S('今天 什么 号 ？'), S('今天 多少 月 号 ？'), S('今天 几 号 几 月 ？')],
        ['Benar. {几:几}{月:月}{几:几}{号:号}: bulan lalu tanggal. ' + ex(S('明天 几 号 ？'), '{明天:Besok} {几:berapa} {号:tanggal}?'),
         '什么 menanyakan benda; untuk angka kecil/tanggal pakai 几. ' + ex(S('你 想 吃 什么 ？'), '{你:Kamu} {想:ingin} {吃:makan} {什么:apa}?'),
         '多少 dipakai untuk jumlah besar atau harga; tanggal dan bulan memakai 几. ' + ex(S('这 个 多少 钱 ？'), 'Ini berapa {钱:uang}?'),
         'Urutan terbalik: bulan (几月) harus sebelum tanggal (几号). ' + ex(S('十 二 月 十 八 号 ， 星期五 。'), '{十:sepuluh} {二:dua} {月:bulan} {十:sepuluh} {八:delapan} {号:tanggal}, {星期五:Jumat}.')],
        'Tanya tanggal: 几月几号？ Tanya hari: 星期几？')
    add('“Aku tidak mendengar kamu bicara.” dalam bahasa Mandarin adalah …',
        [S('我 没 听见 你 说话 。'), S('我 不 听见 你 说话 。'), S('我 听见 没 你 说话 。'), S('我 没 听见 说话 你 。')],
        ['Benar. Negasi 听见 memakai {没:没}: 没听见. ' + ex(S('对不起 ， 我 没 听见 。'), '{对不起:Maaf}, {我:aku} {没:tidak} {听见:mendengar}.'),
         '不 dipakai untuk kehendak/kebiasaan; “tidak terdengar” (hasil) memakai 没, jadi 没听见. ' + ex(S('我 不 想 说话 。'), '{我:Aku} {不:tidak} {想:ingin} {说话:berbicara}.'),
         '没 harus sebelum kata kerja (没听见), bukan sesudahnya. ' + ex(S('他 没 说话 。'), '{他:Dia} {没:tidak} {说话:berbicara}.'),
         '说话 harus sesudah 你 (“kamu bicara”), bukan sebelumnya. ' + ex(S('老师 在 说话 ， 我们 听 。'), '{老师:Guru} {在:sedang} {说话:berbicara}, {我们:kita} {听:mendengarkan}.')],
        'Negasi 听见: 没听见. 不 untuk kemauan atau kebiasaan.')
    add('Mengajak: “Yuk kita bertemu besok!” dalam bahasa Mandarin adalah …',
        [S('我们 明天 见 吧 ！'), S('我们 明天 见 吗 ！'), S('我们 明天 见 了 ！'), S('我们 见 明天 吧 ！')],
        ['Benar. 吧 di akhir = ajakan atau saran. ' + ex(S('我们 一起 去 吧 ！'), '{我们:Kita} {一起:bersama} {去:pergi}, yuk!'),
         '吗 membentuk pertanyaan ya/tidak, bukan ajakan. ' + ex(S('你 明天 有 时间 吗 ？'), '{你:Kamu} {明天:besok} {有:punya} {时间:waktu luang} kah?'),
         '了 menunjukkan sesuatu sudah terjadi, bukan ajakan. ' + ex(S('我 到 家 了 。'), '{我:Aku} sudah {到:tiba di} {家:rumah}.'),
         'Kata waktu (明天) sebelum kata kerja (见), bukan sesudahnya. ' + ex(S('明天 见 ！'), '{明天:Besok} {见:bertemu}!')],
        'Ajakan: kalimat + 吧.')
    return dict(t='mcq', title='Pilihan ganda: 什么时候, 给 + 打电话, 和 + 一起, 请 + 一下, tanggal 月/号', instr='Pilih satu jawaban. Pembahasan muncul setelah menjawab.', qs=qs)


def fill_g():
    qs = []

    def add(q, ans, show, e, hint, tip): qs.append(dict(q=q, ans=ans, show=show, e=kw(e), hint=hint, tip=tip))
    add('你___有时间？ (kapan; tulis 4 suku kata; hanzi atau pinyin)', ['shenmeshihou', '什么时候', 'shenme shihou'], 'shén me shí hou (什么时候)', '{什么:什么}{时候:时候} = kapan. ' + ex(S('你 什么 时候 来 ？'), '{你:Kamu} {什么:apa} {时候:waktu} {来:datang}?'), 'tanpa nada, spasi boleh', '什么时候 sebelum kata kerja.')
    add('我___朋友打电话。 (kepada; hanzi atau pinyin)', ['gei', '给'], 'gěi (给)', '{给:给} + penerima + 打电话. ' + ex(S('我 给 朋友 打电话 。'), '{我:Aku} {给:kepada} {朋友:temanku} {打电话:menelepon}.'), 'tanpa nada', '给 + orang + 打电话.')
    add('我想___朋友一起去看电影。 (bersama; hanzi atau pinyin)', ['he', '和'], 'hé (和)', '{和:和} + orang + 一起 + kata kerja. ' + ex(S('他 和 同学 一起 学习 汉语 。'), '{他:Dia} {和:bersama} {同学:teman sekelasnya} {一起:bersama} {学习:belajar} {汉语:bahasa Mandarin}.'), 'tanpa nada', '和 + orang sebelum kata kerja.')
    add('我们___去吧！ (bersama; tulis 2 suku kata; hanzi atau pinyin; kata tambahan HSK 2)', ['yiqi', '一起', 'yi qi'], 'yì qǐ (一起)', '{一起:一起} = bersama. ' + ex(S('我们 一起 去 电影院 吧 ！'), '{我们:Kita} {一起:bersama} {去:pergi} ke {电影院:bioskop}, yuk!'), 'tanpa nada, spasi boleh', '一起 + kata kerja; ajakan + 吧.')
    add('请___一下。 (tunggu; hanzi atau pinyin; kata tambahan HSK 2)', ['deng', '等'], 'děng (等)', '请 + {等:等} + 一下. ' + ex(S('请 等 一下 。'), '{请:Tolong} {等:tunggu} {一下:sebentar}.'), 'tanpa nada', '请等一下.')
    add('明天是十二月十八___。 (tanggal; hanzi atau pinyin)', ['hao', '号'], 'hào (号)', '{号:号} = tanggal. ' + ex(S('明天 是 十 二 月 十 八 号 。'), '{明天:Besok} {是:adalah} {十:sepuluh} {二:dua} {月:bulan} {十:sepuluh} {八:delapan} {号:tanggal}.'), 'tanpa nada', '月 + 号, besar ke kecil.')
    add('对不起，我___听见。 (tidak; hanzi atau pinyin)', ['mei', '没'], 'méi (没)', '听见 dinegasikan dengan {没:没}. ' + ex(S('对不起 ， 我 没 听见 。'), '{对不起:Maaf}, {我:aku} {没:tidak} {听见:mendengar}.'), 'tanpa nada', '没听见.')
    add('我看___手机。 (sebentar; tulis 2 suku kata; hanzi atau pinyin)', ['yixia', '一下', 'yi xia'], 'yí xià (一下)', '{一下:一下} sesudah kata kerja = sebentar. ' + ex(S('我 看 一下 手机 。'), '{我:Aku} {看:lihat} {一下:sebentar} {手机:ponselku}.'), 'tanpa nada, spasi boleh', '看一下, 问一下, 等一下.')
    return dict(t='fill', title='Isian', instr='Ketik jawaban lalu tekan Periksa. Pinyin tanpa nada diterima.', qs=qs)


def writing():
    m = S('喂 ， 小红 ， 你 明天 有 时间 吗 ？ 我 想 和 你 一起 去 电影院 看 电影 。 下午 三 点 ， 我们 在 电影院 见 ， 好 吗 ？ 明天 见 ！')
    tr = '{喂:Halo}, Xiao Hong, {你:kamu} {明天:besok} {有:punya} {时间:waktu luang} kah? {我:Aku} {想:ingin} {和:bersama} {你:kamu} {一起:bersama} {去:pergi} ke {电影院:bioskop} {看:menonton} {电影:film}. {下午:Sore} {三:tiga} {点:pukul}, {我们:kita} {在:di} {电影院:bioskop} {见:bertemu}, {好:baik} kah? {明天:Besok} {见:bertemu}!'
    prompt = ('Kamu menelepon temanmu untuk mengajaknya bertemu. Tulis 3 sampai 6 kalimat sederhana: (1) buka telepon dengan 喂 dan sebut nama (喂，小红), (2) tanyakan apakah ia punya waktu (你明天有时间吗？ / 你什么时候有时间？), (3) ajak dengan 我想和你一起去…… atau 我们一起去……吧, (4) tentukan jam dan tempat (下午三点，我们在电影院见) dan (5) tutup dengan 明天见. '
              'Pakai kata hari ini bila bisa (喂, 电话, 号, 问, 说话, 听见, 时候, 现在, 上午, 昨天, 时间, 对, 认识, 等, 一起) dan kata lama (去, 来, 点, 看, 吃饭, 明天, 朋友, 在, 见, 好).')
    copy = ('Tingkat: HSK 1 (Mandarin, Fase 1)\nKelas: Grammar+Writing 28, Kamis 17 Desember 2026\nSoal: ' + prompt + '\n\nJawaban saya:\n{{ANSWER}}\n\n'
            'Tolong koreksi jawaban saya: tunjukkan setiap kesalahan beserta alasannya, tuliskan versi perbaikannya (hanzi plus pinyin), beri skor per kriteria (isi, pola, kosakata, hanzi dan tanda baca), dan beri 3 catatan prioritas untuk latihan berikutnya.')
    return dict(t='writing', title='Writing: mengajak teman bertemu lewat telepon', level='HSK 1: 3 sampai 6 kalimat sederhana', prompt=prompt, placeholder='Contoh awal: 喂，小红，你明天有时间吗？……',
        checks=[dict(label='3 sampai 6 kalimat', kind='sent', min=3, max=6),
                dict(label='Membuka telepon (喂 atau 请问)', kind='re', re='喂|请问'),
                dict(label='Menanyakan waktu (时间 atau 什么时候)', kind='re', re='时间|什么时候'),
                dict(label='Mengajak (一起 atau 吧)', kind='re', re='一起|吧'),
                dict(label='Menyebut jam (点)', kind='re', re='点'),
                dict(label='Memakai 见 (bertemu / 明天见)', kind='re', re='见'),
                dict(label='Berakhir dengan tanda baca (。！？)', kind='end')],
        model=m.glyph() + '<br><span class="ir" lang="id">' + m.tr(tr) + '</span><br><span class="ir">' + m.py + '</span>',
        rubric=['Isi (2 poin): membuka telepon, menanyakan waktu luang, mengajak, menentukan jam dan tempat, dan menutup dengan 明天见.',
                'Pola (2 poin): 什么时候 / kata waktu SEBELUM kata kerja; 和 + orang + 一起 + kata kerja; 给 + orang + 打电话 (bila dipakai); 请 + kata kerja + 一下; jam angka + 点; ajakan ditutup 吧.',
                'Kosakata (1 poin): memakai kata dari kelas hari ini (喂, 电话, 号, 问, 说话, 听见, 时候, 现在, 上午, 昨天, 时间, 对, 认识, 等, 一起).'],
        copy=copy)


# ---------- 5 soal: buat kalimat dari vocab hari ini ----------
KAL = [
 dict(hz='时间', py='shí jiān', ar='waktu; waktu luang', cls='kata benda', ctx='Tanyakan kepada temanmu apakah besok ia punya waktu luang.', re='时间', minc=6,
      model=S('你 明天 有 时间 吗 ？'), tr='{你:Kamu} {明天:besok} {有:punya} {时间:waktu luang} kah?',
      note='有时间 = punya waktu luang; kata waktu (明天) sebelum kata kerja, 吗 di akhir untuk pertanyaan ya/tidak.', err='你 有 时间 明天 吗 (kata waktu sebelum kata kerja: 你明天有时间吗？).'),
 dict(hz='问', py='wèn', ar='bertanya', cls='kata kerja', ctx='Katakan bahwa kamu ingin bertanya sesuatu kepada gurumu.', re='问', minc=6,
      model=S('我 想 问 一下 老师 。'), tr='{我:Aku} {想:ingin} {问:bertanya} {一下:sebentar} pada {老师:guru}.',
      note='问 + orang = bertanya kepada seseorang; 一下 sesudah kata kerja melunakkan. 请问 = permisi.', err='我 想 问 老师 一下 (一下 langsung sesudah kata kerja: 问一下老师).'),
 dict(hz='认识', py='rèn shi', ar='kenal; mengenal', cls='kata kerja', ctx='Katakan bahwa kamu kenal Xiao Wang, teman sekelasmu.', re='认识', minc=6,
      model=S('我 认识 小王 ， 他 是 我 的 同学 。'), tr='{我:Aku} {认识:kenal} Xiao Wang, dia adalah teman sekelasku.',
      note='认识 + orang = kenal seseorang. Bedakan dari 知道 (tahu suatu fakta).', err='我 认识 在 小王 (认识 + orang langsung, tanpa 在).'),
 dict(hz='听见', py='tīng jiàn', ar='mendengar; terdengar', cls='kata kerja', ctx='Katakan sambil meminta maaf bahwa kamu tidak mendengar temanmu.', re='听见', minc=6,
      model=S('对不起 ， 我 没 听见 。'), tr='{对不起:Maaf}, {我:aku} {没:tidak} {听见:mendengar}.',
      note='Negasi 听见 memakai 没: 没听见 (tidak terdengar). 不听见 tidak dipakai.', err='对不起 ， 我 不 听见 (negasi hasil memakai 没: 我没听见).'),
 dict(hz='昨天', py='zuó tiān', ar='kemarin', cls='kata keterangan waktu', ctx='Katakan bahwa kemarin kamu menelepon temanmu.', re='昨天', minc=6,
      model=S('昨天 我 给 朋友 打电话 。'), tr='{昨天:Kemarin} {我:aku} {给:kepada} {朋友:temanku} {打电话:menelepon}.',
      note='Kata waktu (昨天) di awal atau sebelum kata kerja; 给 + penerima + 打电话.', err='我 打电话 朋友 昨天 (penerima pakai 给 di depan, kata waktu sebelum kata kerja: 昨天我给朋友打电话).'),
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
    head = ('Tingkat: HSK 1 (Mandarin, Fase 1)\nKelas: Grammar+Writing 28, Kamis 17 Desember 2026 (tema Telepon dan Janji Bertemu)\n'
            'Latihan: buat SATU kalimat HSK 1 dalam bahasa Mandarin untuk tiap kata vocab hari ini (boleh memakai pola grammar hari ini).\n')
    tail = ('\nTolong koreksi tiap kalimat saya: tunjukkan kesalahan beserta alasannya, tuliskan versi perbaikannya (hanzi plus pinyin), beri skor per kriteria (kata target dipakai dengan tepat, pola/urutan kata, kosakata HSK 1, hanzi dan tanda baca), '
            'lalu beri 3 catatan prioritas untuk latihan berikutnya.')
    return dict(t='kalimat', title='Buat kalimat dari vocab hari ini', level='HSK 1: 5 kalimat, satu kata per soal',
                intro='Tulis SATU kalimat bahasa Mandarin yang memakai kata target di tiap soal. Boleh juga memakai pola grammar hari ini (什么时候 + kata kerja, 给 + orang + 打电话, 和 + orang + 一起, 请 + 等 一下, tanggal 月/号). Cek mandiri hanya berupa centang per kriteria karena kalimat bebas tidak bisa dinilai benar/salah mutlak; hasil lengkapnya dikoreksi Claude lewat tombol salin di bawah.',
                items=items, allowed=allowed, copy_head=head, copy_tail=tail)


def build():
    data = {'tabs': [{'id': 'pola', 'label': '1 · Pola', 'blocks': [{'t': 'html', 'html': pola()}]},
                     {'id': 'latihan', 'label': '2 · Latihan', 'blocks': [mcq_g(), fill_g()]},
                     {'id': 'writing', 'label': '3 · Writing', 'blocks': [writing()]},
                     {'id': 'kalimat', 'label': '4 · Kalimat Vocab', 'blocks': [kalimat()]}]}
    shell = ROOT + '/grammar-writing-8/2026-12/grammar-writing-8_kamis_3_12_2026.html'
    sub = 'Fase 1, Kamis 17 Desember 2026. Pola utama 什么时候 + 有时间 (menanyakan waktu), 给 + orang + 打电话, dan 和 + orang + 一起; pola pendukung 请 + 等一下/问一下 dan tanggal 月/号. Tema Telepon dan Janji Bertemu, sama dengan Listening 29 dan Vocab 28. Latihan, tugas Writing, lalu 5 soal membuat kalimat dari vocab hari ini.'
    how = ['Baca tab Pola dulu. Ada bentuk Formal dan Sehari-hari.', 'Kerjakan Latihan (pilihan ganda dan isian). Jawaban salah dibahas lengkap.', 'Tulis di tab Writing dan tab Kalimat Vocab, cek mandiri, lalu salin untuk dikoreksi Claude di Project khusus.']
    footer = ('Sumber/acuan: silabus HSK 3.0 (2025), butir grammar HSK 1 (repo krmanik/HSK-3.0, “HSK Grammar/HSK 1.txt”): 疑问代词 什么; 介词 和 (引出对象); 时量词 号; 年、月、日、星期表示法; 离合词 (说话 dst.). '
              'Pola 给 + orang + 打电话 adalah pola tambahan (bukan butir resmi); 一起 dan 等 adalah kata tambahan HSK 2 yang ditandai di halaman. Ide topik perbandingan dari halaman indeks grammar Mandarin Bean; penjelasan dan contoh ditulis sendiri. Kata yang dipakai hanya dari kosakata HSK 1, Vocab 28, dan kelas sebelumnya. Kelas dibuat dengan bantuan Claude.')
    T = '什么时候, 给 + 打电话, 和 + 一起, 请 + 等一下, 月/号'
    shell_data_page(shell, OUT, 'Grammar+Writing 28 · Mandarin HSK 1 · ' + T, 'Grammar+Writing 28: Mandarin HSK 1 · ' + T, sub, how, footer, data)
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
