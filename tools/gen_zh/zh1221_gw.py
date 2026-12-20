import sys, os, re, json, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zhlib
from zhlib import *
import zh1214_gw as OLD  # pakai ulang JS Kalimat Vocab dan helper
import zh1221_gw_s
from zh1221_gw_s import S, disp
ROOT = '/home/claude/vocab-1'
OUT = ROOT + '/grammar-writing-32/2026-12/grammar-writing-32_senin_21_12_2026.html'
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
 'A1': ('我 在 公司 工作 。', '{我:Aku} {在:di} {公司:perusahaan} {工作:bekerja}.'),
 'A2': ('王医生 在 医院 工作 。', '{王医生:Dokter Wang} {在:di} {医院:rumah sakit} {工作:bekerja}.'),
 'A3': ('你 做 什么 工作 ？', '{你:Kamu} {做:melakukan} {什么:apa} {工作:pekerjaan}?'),
 'A4': ('我 是 老师 ， 在 学校 工作 。', '{我:Aku} {是:adalah} {老师:guru}, {在:di} {学校:sekolah} {工作:bekerja}.'),
 'A5': ('我 的 工作 很 忙 。', '{我:Aku} punya {工作:pekerjaan} yang {很:sangat} {忙:sibuk}.'),
 'B1': ('我 上午 上班 ， 下午 还 学习 汉语 。', '{我:Aku} {上午:pagi} {上班:masuk kerja}, {下午:sore} {还:juga} {学习:belajar} {汉语:bahasa Mandarin}.'),
 'B2': ('他 是 医生 ， 也 是 我 的 朋友 。', '{他:Dia} {是:adalah} {医生:dokter}, {也:juga} {是:adalah} {我:aku} punya {朋友:teman}.'),
 'B3': ('我 吃 面条儿 ， 还 吃 饺子 。', '{我:Aku} {吃:makan} {面条儿:mi}, {还:juga} {吃:makan} {饺子:pangsit}.'),
 'B4': ('她 星期六 上班 ， 星期天 也 上班 。', '{她:Dia} {星期六:hari Sabtu} {上班:masuk kerja}, {星期天:hari Minggu} {也:juga} {上班:masuk kerja}.'),
 'B5': ('饭店 里 有 米饭 ， 还 有 饺子 。', 'Di {饭店:restoran} {有:ada} {米饭:nasi}, {还:juga} {有:ada} {饺子:pangsit}.'),
 'C1': ('我 今天 工作 了 八 个 小时 。', '{我:Aku} {今天:hari ini} sudah {工作:bekerja} {八:delapan} {小时:jam}.'),
 'C2': ('他 生病 了 ， 没有 上班 。', '{他:Dia} {生病:sakit}, {没有:tidak} {上班:masuk kerja}.'),
 'C3': ('我 喝 了 一 杯 茶 。', '{我:Aku} sudah {喝:minum} {一:satu} {杯:cangkir} {茶:teh}.'),
 'C4': ('我 下班 了 ， 我 想 回家 。', '{我:Aku} sudah {下班:pulang kerja}, {我:aku} {想:ingin} {回家:pulang}.'),
 'C5': ('我 没有 休息 。', '{我:Aku} {没有:tidak} {休息:istirahat}.'),
 'D1': ('今天 是 第 一 天 。', '{今天:Hari ini} {是:adalah} hari {第:ke-}{一:1}.'),
 'D2': ('第 二 天 ， 我 不 忙 。', '{第:Hari ke-}{二:2}, {我:aku} {不:tidak} {忙:sibuk}.'),
 'D3': ('星期一 是 第 一 天 ， 星期二 是 第 二 天 。', '{星期一:Hari Senin} {是:adalah} hari {第:ke-}{一:1}, {星期二:hari Selasa} {是:adalah} hari {第:ke-}{二:2}.'),
 'D4': ('明天 是 星期四 ， 我 休息 。', '{明天:Besok} {是:adalah} {星期四:hari Kamis}, {我:aku} {休息:libur}.'),
 'D5': ('今天 星期一 ， 我 九 点 上班 。', '{今天:Hari ini} {星期一:hari Senin}, {我:aku} {九:sembilan} {点:pukul} {上班:masuk kerja}.'),
 'E1': ('请问 ， 您 能 再 说 一下 吗 ？', '{请问:Permisi}, {您:Anda} {能:bisa} {再:lagi} {说:ucapkan} {一下:sebentar} kah?'),
 'E2': ('我 明天 能 上班 。', '{我:Aku} {明天:besok} {能:bisa} {上班:masuk kerja}.'),
 'E3': ('我 会 做饭 ， 也 会 说 汉语 。', '{我:Aku} {会:bisa} {做饭:memasak}, {也:juga} {会:bisa} {说:berbicara} {汉语:bahasa Mandarin}.'),
 'E4': ('您 好 ， 请 坐 。', '{您:Anda} {好:baik}, {请:silakan} {坐:duduk}.'),
 'E5': ('我 可以 休息 吗 ？', '{我:Aku} {可以:boleh} {休息:istirahat} kah?'),
}


def E(k):
    s, t = EX[k]
    return ex(S(s), t)


def EXL(*ks):
    return [(S(EX[k][0]), EX[k][1]) for k in ks]


def pola():
    a1 = art([S('我 在 公司 工作'), S('你 做 什么 工作')],
        'Pola utama 1: 在 + tempat + 工作 dan 做 + 什么 + 工作 (butir HSK 1: 介词 在 引出处所; 疑问代词 什么; “是”字句 表示等同或类属). 在 (zài) + tempat ditaruh SEBELUM kata kerja: 我在公司工作 = aku bekerja di perusahaan. 工作 bisa jadi kata kerja (bekerja) atau kata benda (pekerjaan): 我的工作很忙. Menanyakan pekerjaan: 你做什么工作？ (做 = melakukan, 什么 = apa). Jawab dengan 是 + profesi, lalu tempatnya: 我是老师，在学校工作. Kata sifat sebagai predikat memakai 很 tanpa 是: 工作很忙.',
        EXL('A1', 'A2', 'A3', 'A4', 'A5'),
        'Formal: ' + fs(S('请问 ， 您 做 什么 工作 ？')) + ' = Permisi, Anda bekerja sebagai apa? Sehari-hari: ' + fs(S('你 做 什么 工作 ？')) + ' = Kamu kerja apa? Salah umum: 我工作在公司 (在 + tempat sebelum kata kerja: 我在公司工作) dan 我的工作是很忙 (kata sifat tanpa 是: 我的工作很忙).')
    a2 = art([S('上午 上班 ， 下午 还 学习'), S('是 医生 ， 也 是 朋友')],
        'Pola utama 2: 还 dan 也 untuk menambah (butir HSK 1: 并列复句 ……，也……; ……，还……; 关联副词 还, 也). Keduanya ditaruh SEBELUM kata kerja atau kata sifat. 也 (yě) = juga, menyamakan SUBJEK atau keadaan: 他是医生，也是我的朋友; 星期六上班，星期天也上班. 还 (hái) = juga / lagi, menambah HAL atau kegiatan lain oleh subjek yang sama: 我吃面条儿，还吃饺子; 上午上班，下午还学习汉语. Bila ada 也 dan 还, pakai 也 untuk subjek baru dan 还 untuk tambahan kegiatan. Dengan 都 (semua) urutannya: 也都 (mereka juga semuanya).',
        EXL('B1', 'B2', 'B3', 'B4', 'B5'),
        'Formal: ' + fs(S('我 上午 上班 ， 下午 还 学习 汉语 。')) + ' = Pagi aku masuk kerja, sore juga belajar bahasa Mandarin. Sehari-hari: ' + fs(S('我 吃 面条儿 ， 还 吃 饺子 。')) + ' = Aku makan mi, juga pangsit. Salah umum: 我吃面条儿，吃还饺子 (还 sebelum kata kerja: 还吃饺子) dan 我也吃饺子 untuk “makan pangsit lagi” (那 berarti orang lain juga: pakai 还).')
    a3 = art([S('工作 了'), S('没有 休息')],
        'Pola utama 3: 了 dan 没有 (butir HSK 1: 动态助词 了1 完成态; 语气助词 了2 变化态; 否定副词 没(有)). 了1 sesudah kata kerja menandai tindakan selesai, sering dengan jumlah: 工作了八个小时 (sudah bekerja delapan jam), 喝了一杯茶. 了2 di akhir kalimat menandai perubahan keadaan: 他生病了 (dia jadi sakit), 我下班了 (aku sudah pulang kerja). Negatif tindakan lampau memakai 没(有) dan TANPA 了: 我没有休息 (aku tidak istirahat), bukan 我没休息了. Untuk tidak mau atau kebiasaan, pakai 不: 我星期六不上班.',
        EXL('C1', 'C2', 'C3', 'C4', 'C5'),
        'Formal: ' + fs(S('请问 ， 您 喝 了 茶 吗 ？')) + ' = Permisi, apakah Anda sudah minum teh? Sehari-hari: ' + fs(S('你 喝 茶 了 吗 ？')) + ' = Sudah minum teh? Salah umum: 我没有喝了茶 (negatif tanpa 了: 我没有喝茶) dan 我不喝了一杯茶 (tindakan lampau memakai 没有).')
    a4 = art([S('第 一 天'), S('星期一')],
        'Pola pendukung 1: 第 + angka dan hari dalam seminggu (butir HSK 1: 序数表达法 第+数词; 年、月、日、星期表示法). 第 (dì) + angka = urutan: 第一 (pertama), 第二 (kedua); 第一天 = hari pertama. 第 selalu di depan angka. Hari: 星期一 (Senin), 星期二 (Selasa), 星期三 (Rabu), 星期四 (Kamis), 星期五 (Jumat), 星期六 (Sabtu), 星期天 (Minggu). Kata hari ditaruh sebelum kata kerja: 星期一上班, 星期天休息. Nama hari dipakai tanpa 是 bila hanya menyebut hari: 今天星期一.',
        EXL('D1', 'D2', 'D3', 'D4', 'D5'),
        'Formal: ' + fs(S('今天 是 星期一 ， 九 点 上班 。')) + ' = Hari ini hari Senin, masuk kerja pukul sembilan. Sehari-hari: ' + fs(S('今天 星期一 ， 我 九 点 上班 。')) + ' = Hari ini Senin, aku masuk jam sembilan. Salah umum: 今天是一第天 (第 di depan angka: 第一天) dan 星期上班一 (星期一 satu kata, di depan kata kerja: 星期一上班).')
    a5 = art([S('请问 ， 您 能 再 说 一下 吗'), S('我 可以 休息 吗')],
        'Pola pendukung 2: 请问, 您, dan kata kerja modal 能/会/可以 (butir HSK 1: 人称代词 您; 能愿动词 会, 能, 可以; 动量补语 一下). 请问 (qǐng wèn) = permisi, mau bertanya, dan 您 (nín) = Anda (sopan) dipakai kepada orang yang dihormati di tempat kerja. 能 (néng) = bisa karena keadaan memungkinkan: 我明天能上班. 会 (huì) = bisa karena sudah belajar: 我会做饭. 可以 (kě yǐ) = boleh (izin): 我可以休息吗？ Ketiganya ditaruh SEBELUM kata kerja. 一下 sesudah kata kerja melunakkan permintaan: 再说一下.',
        EXL('E1', 'E2', 'E3', 'E4', 'E5'),
        'Formal: ' + fs(S('请问 ， 您 能 再 说 一下 吗 ？')) + ' = Permisi, bisakah Anda mengatakannya sekali lagi? Sehari-hari: ' + fs(S('你 再 说 一下 ， 好 吗 ？')) + ' = Bilang sekali lagi ya? Salah umum: 您能说再一下吗 (再 sebelum kata kerja, 一下 sesudahnya: 再说一下) dan 我能做饭 untuk “aku bisa memasak karena sudah belajar” (kemampuan hasil belajar: 我会做饭).')
    return ('<h3 lang="id">Pola utama: 在 + tempat + 工作 dan 做什么工作, 还/也 menambah, 了 dan 没有; pola pendukung: 第 + angka dan hari, 请问/您 + 能/会/可以</h3><p class="instr" lang="id">Tema sama dengan Listening 33 dan Vocab 32 hari ini: pekerjaan dan tempat kerja. Butir resmi HSK 1 (silabus 2025, acuan krmanik/HSK-3.0 “HSK Grammar/HSK 1.txt”): 介词 在, 疑问代词 什么, “是”字句, 关联副词 还 dan 也, 动态助词 了1, 语气助词 了2, 否定副词 没(有) dan 不, 序数表达法 第+数词, 星期表示法, 人称代词 您, 能愿动词 会/能/可以, 动量补语 一下. Semua kata yang dipakai ada di HSK 1.</p>'
            '<div class="exs" style="gap:12px">' + a1 + a2 + a3 + a4 + a5 + '</div>')


_RNG = random.Random(1221)


def mcq_g():
    qs = []

    def add(q, items, why, tip):
        """items[0] = jawaban benar; urutan opsi diacak (seed tetap) dan pembahasan ikut diacak."""
        idx = list(range(len(items)))
        _RNG.shuffle(idx)
        opts = [items[i].glyph() for i in idx]
        ans = idx.index(0)
        qs.append(dict(q=q, opts=opts, ans=ans, why=[kw(why[i]) for i in idx], tip=tip))

    add('“Aku bekerja di perusahaan.” dalam bahasa Mandarin adalah …',
        [S('我 在 公司 工作 。'), S('我 工作 在 公司 。'), S('我 公司 在 工作 。'), S('在 我 公司 工作 。')],
        ['Benar. Subjek, lalu {在:在} + tempat, baru kata kerja {工作:工作}. ' + E('A2'),
         '在 + tempat tidak ditaruh sesudah kata kerja. ' + E('A1'),
         'Urutan kacau: 在 harus tepat di depan tempat (在公司). ' + E('A4'),
         'Subjek (我) harus di depan kalimat. ' + E('A2')],
        'Subjek + 在 + tempat + kata kerja: 我在公司工作.')
    add('“Kamu bekerja sebagai apa?” dalam bahasa Mandarin adalah …',
        [S('你 做 什么 工作 ？'), S('你 什么 做 工作 ？'), S('你 工作 做 什么 ？'), S('做 你 什么 工作 ？')],
        ['Benar. {做:做} + {什么:什么} + {工作:工作}: melakukan apa pekerjaan. ' + E('A1'),
         '什么 harus tepat di depan benda yang ditanya (什么工作). ' + E('A3'),
         '工作 di sini kata benda (pekerjaan) dan harus sesudah 什么: 什么工作. ' + E('A4'),
         'Subjek (你) harus di depan, sebelum kata kerja 做. ' + E('A3')],
        '做什么工作 = bekerja sebagai apa; jawab 我是 + profesi.')
    add('“Aku masuk kerja pukul sembilan pagi.” dalam bahasa Mandarin adalah …',
        [S('我 上午 九 点 上班 。'), S('我 上班 上午 九 点 。'), S('我 九 点 上午 上班 。'), S('上班 我 上午 九 点 。')],
        ['Benar. Kata waktu ({上午:上午}九点) sebelum kata kerja ({上班:上班}). ' + E('D5'),
         'Kata waktu tidak ditaruh sesudah kata kerja. ' + E('D5'),
         'Urutan waktu: bagian hari (上午) lebih dulu, lalu jam (九点). ' + E('D5'),
         'Subjek (我) harus di depan kalimat. ' + E('A1')],
        'Subjek + waktu + kata kerja: 我上午九点上班.')
    add('“Aku makan mi, juga makan pangsit.” dalam bahasa Mandarin adalah …',
        [S('我 吃 面条儿 ， 还 吃 饺子 。'), S('我 吃 面条儿 ， 吃 还 饺子 。'), S('我 吃 面条儿 还 ， 吃 饺子 。'), S('还 我 吃 面条儿 ， 吃 饺子 。')],
        ['Benar. {还:还} sebelum kata kerja yang ditambahkan: 还吃饺子. ' + E('B5'),
         '还 harus sebelum kata kerja 吃, bukan sesudahnya. ' + E('B3'),
         '还 tidak boleh berdiri sebelum tanda koma; ia menempel pada kegiatan tambahan. ' + E('B1'),
         '还 tidak ditaruh di awal kalimat sebelum subjek. ' + E('B3')],
        '……，还 + kata kerja = …, juga ….')
    add('“Dia dokter, juga temanku.” dalam bahasa Mandarin adalah …',
        [S('他 是 医生 ， 也 是 我 的 朋友 。'), S('他 是 医生 ， 是 也 我 的 朋友 。'), S('他 也 医生 ， 是 我 的 朋友 。'), S('他 是 医生 ， 我 的 朋友 也 。')],
        ['Benar. {也:也} sebelum kata kerja 是: 也是. ' + E('B4'),
         '也 harus sebelum kata kerja 是, bukan sesudahnya. ' + E('B2'),
         '也 menempel pada 是 di bagian kedua; bagian pertama tetap 是医生. ' + E('B2'),
         '也 tidak ditaruh di akhir kalimat. ' + E('B4')],
        '也 + kata kerja = juga …; ditaruh sebelum kata kerja.')
    add('“Hari ini aku sudah bekerja delapan jam.” dalam bahasa Mandarin adalah …',
        [S('我 今天 工作 了 八 个 小时 。'), S('我 今天 了 工作 八 个 小时 。'), S('我 今天 工作 八 个 了 小时 。'), S('我 工作 今天 了 八 个 小时 。')],
        ['Benar. {了:了} langsung sesudah kata kerja 工作, sebelum jumlah. ' + E('C3'),
         '了 harus sesudah kata kerja, bukan sebelumnya. ' + E('C1'),
         '了 tidak dipisah dari kata kerjanya oleh jumlah (八个). ' + E('C3'),
         'Kata waktu (今天) sebelum kata kerja 工作. ' + E('C1')],
        'Kata kerja + 了 + jumlah + benda: 工作了八个小时.')
    add('“Aku tidak minum air.” (tidak melakukan tindakan itu) dalam bahasa Mandarin adalah …',
        [S('我 没有 喝 水 。'), S('我 不 喝 了 水 。'), S('我 没有 喝 了 水 。'), S('我 喝 没有 水 。')],
        ['Benar. Negatif tindakan lampau memakai {没有:没有} dan tanpa 了. ' + E('C5'),
         '不 + 了 tidak dipakai untuk meniadakan tindakan lampau. ' + E('C2'),
         'Setelah 没有, 了 tidak dipakai. ' + E('C3'),
         '没有 harus sebelum kata kerja 喝, bukan sesudahnya. ' + E('C5')],
        '没有 + kata kerja = tidak (melakukan); tanpa 了.')
    add('“Dia sakit, tidak masuk kerja.” dalam bahasa Mandarin adalah …',
        [S('他 生病 了 ， 没有 上班 。'), S('他 生病 了 ， 不 有 上班 。'), S('他 生病 ， 没有 了 上班 。'), S('他 生病 了 ， 上班 没有 。')],
        ['Benar. 了 untuk perubahan keadaan (生病了), 没有 + kata kerja untuk tidak melakukan. ' + E('C2'),
         '有 tidak dinegasikan dengan 不; kebalikan 有 adalah 没有. ' + E('C5'),
         '了 tidak dipakai sesudah 没有. ' + E('C5'),
         '没有 harus sebelum kata kerja 上班. ' + E('C2')],
        '了 di akhir klausa = keadaan berubah; 没有 + kata kerja = tidak (melakukan).')
    add('“Hari ini hari pertama.” dalam bahasa Mandarin adalah …',
        [S('今天 是 第 一 天 。'), S('今天 是 一 第 天 。'), S('今天 第 是 一 天 。'), S('今天 是 一 天 第 。')],
        ['Benar. {第:第} selalu di depan angka: 第一天. ' + E('D3'),
         '第 harus di depan angka, bukan sesudahnya. ' + E('D1'),
         '第 menempel pada angka, bukan pada 是. ' + E('D2'),
         '第 tidak ditaruh di akhir kalimat. ' + E('D3')],
        '第 + angka + (penggolong) = ke-: 第一天.')
    add('“Permisi, bisakah Anda mengatakannya sekali lagi?” dalam bahasa Mandarin adalah …',
        [S('请问 ， 您 能 再 说 一下 吗 ？'), S('请问 ， 您 再 能 说 一下 吗 ？'), S('请问 ， 您 说 能 再 一下 吗 ？'), S('请问 ， 能 您 再 说 一下 吗 ？')],
        ['Benar. 能 dan 再 sebelum kata kerja, {一下:一下} sesudahnya. ' + E('E1'),
         '能 harus sebelum 再 (kata keterangan): 能再说. ' + E('E2'),
         '能 dan 再 harus sebelum kata kerja 说, bukan sesudahnya. ' + E('E1'),
         '您 (subjek) harus sebelum 能. ' + E('E3')],
        '请问 + 您 + 能 + 再 + kata kerja + 一下 + 吗.')
    return dict(t='mcq', title='Pilihan ganda: 在 + tempat + 工作, 还/也, 了 dan 没有, 第 + angka, 请问 + 能', instr='Pilih satu jawaban. Pembahasan muncul setelah menjawab.', qs=qs)


def fill_g():
    qs = []

    def add(q, ans, show, e, hint, tip): qs.append(dict(q=q, ans=ans, show=show, e=kw(e), hint=hint, tip=tip))
    add('我___公司工作。 (di; satu huruf; hanzi atau pinyin)', ['zai', '在'], 'zài (在)', '{在:在} + tempat + kata kerja. ' + E('A1'), 'tanpa nada', '在 sebelum kata kerja.')
    add('你做什么___？ (pekerjaan; tulis 2 suku kata; hanzi atau pinyin)', ['gongzuo', '工作', 'gong zuo'], 'gōng zuò (工作)', '做什么{工作:工作} = bekerja sebagai apa. ' + E('A3'), 'tanpa nada, spasi boleh', '做什么工作？')
    add('我上午上班，下午___学习汉语。 (juga/lagi; satu huruf; hanzi atau pinyin)', ['hai', '还'], 'hái (还)', '{还:还} + kata kerja = menambah kegiatan. ' + E('B1'), 'tanpa nada', '还 sebelum kata kerja.')
    add('他是医生，___是我的朋友。 (juga; satu huruf; hanzi atau pinyin)', ['ye', '也'], 'yě (也)', '{也:也} sebelum kata kerja 是. ' + E('B2'), 'tanpa nada', '也 = juga.')
    add('我今天工作___八个小时。 (penanda tindakan selesai; satu huruf; hanzi atau pinyin)', ['le', '了'], 'le (了)', 'Kata kerja + 了 + jumlah. ' + E('C1'), 'tanpa nada', '工作了 = sudah bekerja.')
    add('我___有休息。 (tidak; satu huruf; hanzi atau pinyin)', ['mei', '没'], 'méi (没)', '{没有:没有} + kata kerja = tidak (melakukan). ' + E('C5'), 'tanpa nada', '没有 tanpa 了.')
    add('今天是___一天。 (ke-; satu huruf; hanzi atau pinyin)', ['di', '第'], 'dì (第)', '{第:第} + angka. ' + E('D1'), 'tanpa nada', '第一天 = hari pertama.')
    add('请问，您___再说一下吗？ (bisa; satu huruf; hanzi atau pinyin)', ['neng', '能'], 'néng (能)', '{能:能} sebelum 再 dan kata kerja. ' + E('E1'), 'tanpa nada', '您能……吗？')
    return dict(t='fill', title='Isian', instr='Ketik jawaban lalu tekan Periksa. Pinyin tanpa nada diterima.', qs=qs)


def writing():
    m = S('我 叫 小红 ， 我 在 公司 工作 。 我 早上 八 点 半 上班 ， 晚上 六 点 下班 。 星期六 和 星期天 我 休息 。 今天 公司 很 忙 ， 我 也 很 高兴 。')
    tr = '{我:Aku} {叫:bernama} {小红:Xiao Hong}, {我:aku} {在:di} {公司:perusahaan} {工作:bekerja}. {我:Aku} {早上:pagi} {八:delapan} {点:pukul} {半:setengah} {上班:masuk kerja}, {晚上:malam} {六:enam} {点:pukul} {下班:pulang kerja}. {星期六:Hari Sabtu} {和:dan} {星期天:Minggu} {我:aku} {休息:libur}. {今天:Hari ini} {公司:perusahaan} {很:sangat} {忙:sibuk}, {我:aku} {也:juga} {很:sangat} {高兴:senang}.'
    prompt = ('Ceritakan pekerjaanmu (atau pekerjaan orang yang kamu kenal). Tulis 3 sampai 6 kalimat sederhana: (1) bekerja sebagai apa atau di mana (我是……, 我在……工作), (2) jam masuk dan pulang kerja (……点上班, ……点下班), (3) hari libur (星期……休息), (4) satu keadaan atau perasaan (今天很忙 / 我很高兴), dan bila bisa (5) satu tambahan dengan 也 atau 还 (我也……, 还……). '
              'Pakai kata hari ini bila bisa (工作, 公司, 忙, 事, 先生, 女士, 您, 请问, 名字, 高兴, 再见, 做, 还, 能, 第) dan kata lama (上班, 下班, 休息, 医生, 老师, 学校, 医院, 星期, 点, 半).')
    copy = ('Tingkat: HSK 1 (Mandarin, Fase 1)\nKelas: Grammar+Writing 32, Senin 21 Desember 2026\nSoal: ' + prompt + '\n\nJawaban saya:\n{{ANSWER}}\n\n'
            'Tolong koreksi jawaban saya: tunjukkan setiap kesalahan beserta alasannya, tuliskan versi perbaikannya (hanzi plus pinyin), beri skor per kriteria (isi, pola, kosakata, hanzi dan tanda baca), dan beri 3 catatan prioritas untuk latihan berikutnya.')
    return dict(t='writing', title='Writing: bercerita tentang pekerjaanku', level='HSK 1: 3 sampai 6 kalimat sederhana', prompt=prompt, placeholder='Contoh awal: 我在公司工作，……',
        checks=[dict(label='3 sampai 6 kalimat', kind='sent', min=3, max=6),
                dict(label='Menyebut tempat atau profesi (在 atau 是)', kind='re', re='在|是'),
                dict(label='Menyebut pekerjaan (工作 atau 上班)', kind='re', re='工作|上班|下班'),
                dict(label='Menyebut jam (点)', kind='re', re='点'),
                dict(label='Menyebut hari atau libur (星期 atau 休息)', kind='re', re='星期|休息'),
                dict(label='Memakai 很, 也, atau 还', kind='re', re='很|也|还'),
                dict(label='Berakhir dengan tanda baca (。！？)', kind='end')],
        model=m.glyph() + '<br><span class="ir" lang="id">' + m.tr(tr) + '</span><br><span class="ir">' + m.py + '</span>',
        rubric=['Isi (2 poin): pekerjaan atau tempat kerja, jam masuk dan pulang, hari libur, dan satu keadaan atau perasaan.',
                'Pola (2 poin): 在 + tempat SEBELUM kata kerja (我在公司工作); kata waktu sebelum kata kerja (八点半上班); 也/还 sebelum kata kerja; kata sifat dengan 很 tanpa 是 (公司很忙); negatif dengan 没有 tanpa 了.',
                'Kosakata (1 poin): memakai kata dari kelas hari ini (工作, 公司, 忙, 事, 先生, 女士, 您, 请问, 名字, 高兴, 再见, 做, 还, 能, 第).'],
        copy=copy)


# ---------- 5 soal: buat kalimat dari vocab hari ini ----------
KAL = [
 dict(hz='工作', py='gōng zuò', ar='bekerja; pekerjaan', cls='kata kerja; kata benda', ctx='Katakan di mana kamu (atau orang tuamu) bekerja.', re='工作', minc=6,
      model=S('我 在 饭店 工作 。'), tr='{我:Aku} {在:di} {饭店:restoran} {工作:bekerja}.',
      note='在 + tempat ditaruh sebelum kata kerja 工作: 在饭店工作.', err='我 工作 在 饭店 (在 + tempat sebelum kata kerja: 我在饭店工作).'),
 dict(hz='忙', py='máng', ar='sibuk', cls='kata sifat', ctx='Katakan bahwa hari ini kamu sangat sibuk.', re='忙', minc=5,
      model=S('今天 我 很 忙 。'), tr='{今天:Hari ini} {我:aku} {很:sangat} {忙:sibuk}.',
      note='Kata sifat sebagai predikat memakai 很 dan tanpa 是: 我很忙.', err='我 是 很 忙 (kata sifat tanpa 是: 我很忙).'),
 dict(hz='请问', py='qǐng wèn', ar='permisi, mau bertanya', cls='ungkapan sopan', ctx='Tanyakan dengan sopan apakah Bu Wang ada di perusahaan.', re='请问', minc=7,
      model=S('请问 ， 王女士 在 公司 吗 ？'), tr='{请问:Permisi}, apakah {王女士:Bu Wang} {在:ada} di {公司:perusahaan}?',
      note='请问 di awal kalimat, lalu pertanyaannya berakhir 吗; 在 di sini = berada.', err='王女士 在 公司 请问 吗 (请问 harus di awal).'),
 dict(hz='第', py='dì', ar='ke- (penanda urutan)', cls='awalan angka', ctx='Katakan bahwa hari ini hari pertama kamu bekerja.', re='第', minc=6,
      model=S('今天 是 我 工作 的 第 一 天 。'), tr='{今天:Hari ini} {是:adalah} hari {第:ke-}{一:1} {我:aku} {工作:bekerja}.',
      note='第 + angka + 天 = hari ke-…: 第一天. 第 selalu di depan angka.', err='今天 是 一 第 天 (第 di depan angka: 第一天).'),
 dict(hz='休息', py='xiū xi', ar='istirahat; libur', cls='kata kerja', ctx='Katakan hari apa kamu libur.', re='休息', minc=5,
      model=S('我 星期天 休息 。'), tr='{我:Aku} {星期天:hari Minggu} {休息:libur}.',
      note='休息 = istirahat atau libur; kata hari ditaruh sebelum kata kerja.', err='我 休息 星期天 (kata waktu sebelum kata kerja: 我星期天休息).'),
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
    head = ('Tingkat: HSK 1 (Mandarin, Fase 1)\nKelas: Grammar+Writing 32, Senin 21 Desember 2026 (tema Pekerjaan dan Tempat Kerja)\n'
            'Latihan: buat SATU kalimat HSK 1 dalam bahasa Mandarin untuk tiap kata vocab hari ini (boleh memakai pola grammar hari ini).\n')
    tail = ('\nTolong koreksi tiap kalimat saya: tunjukkan kesalahan beserta alasannya, tuliskan versi perbaikannya (hanzi plus pinyin), beri skor per kriteria (kata target dipakai dengan tepat, pola/urutan kata, kosakata HSK 1, hanzi dan tanda baca), '
            'lalu beri 3 catatan prioritas untuk latihan berikutnya.')
    return dict(t='kalimat', title='Buat kalimat dari vocab hari ini', level='HSK 1: 5 kalimat, satu kata per soal',
                intro='Tulis SATU kalimat bahasa Mandarin yang memakai kata target di tiap soal. Boleh juga memakai pola grammar hari ini (在 + tempat + 工作, 还/也, 了 dan 没有, 第 + angka, 请问 + 您 + 能). Cek mandiri hanya berupa centang per kriteria karena kalimat bebas tidak bisa dinilai benar/salah mutlak; hasil lengkapnya dikoreksi Claude lewat tombol salin di bawah.',
                items=items, allowed=allowed, copy_head=head, copy_tail=tail)


def build():
    data = {'tabs': [{'id': 'pola', 'label': '1 · Pola', 'blocks': [{'t': 'html', 'html': pola()}]},
                     {'id': 'latihan', 'label': '2 · Latihan', 'blocks': [mcq_g(), fill_g()]},
                     {'id': 'writing', 'label': '3 · Writing', 'blocks': [writing()]},
                     {'id': 'kalimat', 'label': '4 · Kalimat Vocab', 'blocks': [kalimat()]}]}
    shell = ROOT + '/grammar-writing-8/2026-12/grammar-writing-8_kamis_3_12_2026.html'
    sub = 'Fase 1, Senin 21 Desember 2026. Pola utama 在 + tempat + 工作 dan 做什么工作, 还/也 untuk menambah, dan 了 dengan 没有; pola pendukung 第 + angka dan hari dalam seminggu, serta 请问/您 + 能/会/可以. Tema Pekerjaan dan Tempat Kerja, sama dengan Listening 33 dan Vocab 32. Latihan, tugas Writing, lalu 5 soal membuat kalimat dari vocab hari ini.'
    how = ['Baca tab Pola dulu. Ada bentuk Formal dan Sehari-hari.', 'Kerjakan Latihan (pilihan ganda dan isian). Jawaban salah dibahas lengkap.', 'Tulis di tab Writing dan tab Kalimat Vocab, cek mandiri, lalu salin untuk dikoreksi Claude di Project khusus.']
    footer = ('Sumber/acuan: silabus HSK 3.0 (2025), butir grammar HSK 1 (repo krmanik/HSK-3.0, “HSK Grammar/HSK 1.txt”): 介词 在; 疑问代词 什么; “是”字句; 关联副词 还, 也 (并列复句); 动态助词 了1 dan 语气助词 了2; 否定副词 没(有), 不; 序数表达法 第+数词; 星期表示法; 人称代词 您; 能愿动词 会, 能, 可以; 动量补语 一下. '
              'Ide topik perbandingan dari halaman indeks grammar Mandarin Bean (又/还/再, 了, 不 vs 没); penjelasan dan contoh ditulis sendiri. Kata yang dipakai hanya dari kosakata HSK 1, Vocab 32, dan kelas sebelumnya. Kelas dibuat dengan bantuan Claude.')
    T = '在 + tempat + 工作, 还/也, 了 dan 没有, 第 + angka, 请问 + 能'
    shell_data_page(shell, OUT, 'Grammar+Writing 32 · Mandarin HSK 1 · ' + T, 'Grammar+Writing 32: Mandarin HSK 1 · ' + T, sub, how, footer, data)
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
