import sys, os, re, json, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zhlib
from zhlib import *
import zh1214_gw as OLD  # pakai ulang JS Kalimat Vocab dan helper
import zh1222_gw_s
from zh1222_gw_s import S, disp
ROOT = '/home/claude/work-zh'
OUT = ROOT + '/grammar-writing-34/2026-12/grammar-writing-34_selasa_22_12_2026.html'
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
 'A1': ('去年 我 在 学校 学习 汉语 。', '{去年:Tahun lalu} {我:aku} {在:di} {学校:sekolah} {学习:belajar} {汉语:bahasa Mandarin}.'),
 'A2': ('今年 我 二 十 岁 。', '{今年:Tahun ini} {我:aku} {二:dua} {十:puluh} {岁:tahun}.'),
 'A3': ('明年 我 想 去 中国 。', '{明年:Tahun depan} {我:aku} {想:ingin} {去:pergi} {中国:Tiongkok}.'),
 'A4': ('我 学习 汉语 一|yì 年 了 。', '{我:Aku} {学习:belajar} {汉语:bahasa Mandarin} {一:satu} {年:tahun} sudah.'),
 'A5': ('你 今年 多 大 ？', '{你:Kamu} {今年:tahun ini} {多:berapa} {大:besar (umur)}?'),
 'B1': ('我 觉得 汉语 非常 好玩儿 。', '{我:Aku} {觉得:merasa} {汉语:bahasa Mandarin} {非常:sangat} {好玩儿:menyenangkan}.'),
 'B2': ('我 知道 她 的 名字 。', '{我:Aku} {知道:tahu} {她:dia} punya {名字:nama}.'),
 'B3': ('这 是 一 本 书 ， 太 贵 了 。', '{这:Ini} {是:adalah} {一:sebuah} {书:buku}, {太:terlalu} {贵:mahal}.'),
 'B4': ('她 真 漂亮 ！', '{她:Dia} {真:sungguh} {漂亮:cantik}!'),
 'B5': ('我 不 知道 他 在 哪儿 。', '{我:Aku} {不:tidak} {知道:tahu} {他:dia} {在:di} {哪儿:mana}.'),
 'C1': ('我 买 了 一些 书 。', '{我:Aku} sudah {买:membeli} {一些:beberapa} {书:buku}.'),
 'C2': ('我 会 说 一点儿 汉语 。', '{我:Aku} {会:bisa} {说:berbicara} {一点儿:sedikit} {汉语:bahasa Mandarin}.'),
 'C3': ('这里 的 人 很 少 。', '{这里:Di sini} orang {很:sangat} {少:sedikit}.'),
 'C4': ('这里 的 人 很 多 。', '{这里:Di sini} orang {很:sangat} {多:banyak}.'),
 'C5': ('我 只|zhǐ 有 一些 钱 。', '{我:Aku} {只:hanya} {有:punya} {一些:sedikit} {钱:uang}.'),
 'D1': ('你 看见 我 的 手机 了 吗 ？', '{你:Kamu} {看见:melihat} {我:aku} punya {手机:ponsel} sudahkah?'),
 'D2': ('我 没有 听见 。', '{我:Aku} {没有:tidak} {听见:mendengar}.'),
 'D3': ('我 看见 他 了 。', '{我:Aku} {看见:melihat} {他:dia} sudah.'),
 'D4': ('我 在 书店 看见 一 个 朋友 。', '{我:Aku} {在:di} {书店:toko buku} {看见:melihat} {一:seorang} {朋友:teman}.'),
 'D5': ('你 听见 了 吗 ？', '{你:Kamu} sudah {听见:mendengar}?'),
 'E1': ('这 个 字 怎么 读 ？', '{这:Huruf} {个:ini} {字:} {怎么:bagaimana} {读:dibaca}?'),
 'E2': ('我 想 学习 汉字 。', '{我:Aku} {想:ingin} {学习:belajar} {汉字:aksara Han}.'),
 'E3': ('我 也 会 写 我 的 名字 。', '{我:Aku} {也:juga} {会:bisa} {写:menulis} {我:aku} punya {名字:nama}.'),
 'E4': ('我们 都 想 去 中国 。', '{我们:Kami} {都:semuanya} {想:ingin} {去:pergi} {中国:Tiongkok}.'),
 'E5': ('请问 ， 这 个 字 怎么 写 ？', '{请问:Permisi}, {字:huruf} ini {怎么:bagaimana} {写:ditulis}?'),
}
# E1 perlu terjemahan tanpa kunci kosong
EX['E1'] = ('这 个 字 怎么 读 ？', 'Huruf ini {怎么:bagaimana} {读:dibaca}?')


def E(k):
    s, t = EX[k]
    return ex(S(s), t)


def EXL(*ks):
    return [(S(EX[k][0]), EX[k][1]) for k in ks]


def pola():
    a1 = art(['去年 / 今年 / 明年 + 年, 岁'],
        'Pola utama 1: kata waktu 去年 / 今年 / 明年 dan lama waktu 年, 岁 (butir HSK 1: 时量词 年, 岁; 年、月、日、星期表示法). 去年 (qù nián) = tahun lalu, 今年 (jīn nián) = tahun ini, 明年 (míng nián) = tahun depan. Kata waktu ditaruh SEBELUM kata kerja (atau di awal kalimat): 去年我在学校学习汉语. Umur memakai 岁: 我今年二十岁; menanyakan umur: 你今年多大？ Lama waktu ditaruh SESUDAH kata kerja dan benda: 我学习汉语一年了 (sudah satu tahun; 了 di akhir menandai keadaan berubah).',
        EXL('A1', 'A2', 'A3', 'A4', 'A5'),
        'Formal: ' + fs(S('请问 ， 您 今年 多 大 ？')) + ' = Permisi, tahun ini Anda berumur berapa? Sehari-hari: ' + fs(S('你 今年 多 大 ？')) + ' = Kamu umur berapa tahun ini? Salah umum: 我学习汉语去年 (kata waktu sebelum kata kerja: 去年我学习汉语) dan 我二十今年岁 (今年我二十岁).')
    a2 = art(['觉得 + kalimat', '知道 + objek'],
        'Pola utama 2: 觉得 dan 知道 + kata keterangan derajat (butir HSK 1: 程度副词 非常, 很, 太, 真; 形容词谓语句). 觉得 (jué de) = merasa / menurutku, diikuti kalimat penuh: 我觉得汉语非常好玩儿. 知道 (zhī dao) = tahu, diikuti objek atau kalimat: 我知道她的名字; negatif 不知道. Kata sifat sebagai predikat memakai 很 / 非常 / 太 / 真 tanpa 是: 汉语非常好玩儿. 太…了 = terlalu …, 真 = sungguh (seru).',
        EXL('B1', 'B2', 'B3', 'B4', 'B5'),
        'Formal: ' + fs(S('我 觉得 汉语 非常 好玩儿 。')) + ' = Saya merasa bahasa Mandarin sangat menyenangkan. Sehari-hari: ' + fs(S('我 觉得 汉语 很 好玩儿 。')) + ' = Aku rasa bahasa Mandarin seru. Salah umum: 我觉得是汉语非常好玩儿 (tanpa 是: 我觉得汉语非常好玩儿) dan 我知道不他 (negatif sebelum kata kerja: 我不知道他).')
    a3 = art(['一些 + kata benda', '会 说 一点儿', '很 少 / 很 多'],
        'Pola utama 3: 一些, 一点儿, 少, 多 untuk jumlah (butir HSK 1: 数量短语; 程度副词 有(一)点儿; 形容词谓语句). 一些 (yì xiē) = beberapa / sedikit, dipakai SEBELUM kata benda: 一些书. 一点儿 (yì diǎn r) = sedikit sekali, biasanya sesudah kata kerja atau sebelum kata benda tak terhitung: 会说一点儿汉语. 少 (shǎo) = sedikit dan 多 (duō) = banyak adalah kata sifat, dipakai dengan 很: 人很少, 人很多. Kata sifat tanpa 是.',
        EXL('C1', 'C2', 'C3', 'C4', 'C5'),
        'Formal: ' + fs(S('我 只|zhǐ 会 说 一点儿 汉语 。')) + ' = Saya hanya bisa berbicara sedikit bahasa Mandarin. Sehari-hari: ' + fs(S('我 会 说 一点儿 。')) + ' = Aku bisa dikit. Salah umum: 我买了书一些 (一些 sebelum kata benda: 我买了一些书) dan 这里的人是很少 (kata sifat tanpa 是: 这里的人很少).')
    a4 = art([S('看见'), S('听见')],
        'Pola pendukung 1: 看见 dan 听见 (kosakata HSK 1; catatan tambahan: 见 menandai hasil tindakan). 看 (kàn) = melihat (kegiatan), 看见 (kàn jiàn) = melihat dan sudah terlihat; 听见 (tīng jiàn) = mendengar dan sudah terdengar. Negatif memakai 没有 tanpa 了: 我没有听见 (butir HSK 1: 否定副词 没(有); 动态助词 了1). Pertanyaan: ……了吗？ Posisi tempat: 在 + tempat sebelum kata kerja: 在书店看见朋友.',
        EXL('D1', 'D2', 'D3', 'D4', 'D5'),
        'Formal: ' + fs(S('请问 ， 您 看见 我 的 手机 了 吗 ？')) + ' = Permisi, apakah Anda melihat ponsel saya? Sehari-hari: ' + fs(S('你 看见 我 的 手机 了 吗 ？')) + ' = Lihat ponselku nggak? Salah umum: 我不听见 (hasil yang gagal: 我没有听见) dan 我看见了没有 (pertanyaan: 你看见了吗).')
    a5 = art(['怎么 + kata kerja', '想 / 会 + kata kerja', '也 / 都'],
        'Pola pendukung 2: 怎么, 想, 会, 也, 都(butir HSK 1: 疑问代词 怎么; 能愿动词 想, 会; 关联副词 也; 范围副词 都). 怎么 (zěn me) + kata kerja = bagaimana melakukannya: 怎么读, 怎么写. 想 (xiǎng) + kata kerja = ingin: 我想学习汉字. 会 (huì) + kata kerja = bisa karena sudah belajar: 我会写我的名字. 也 (yě) = juga dan 都 (dōu) = semuanya, ditaruh SEBELUM kata kerja dan sesudah subjek: 我们都想去中国. Urutan: 也 + 都 → 也都.',
        EXL('E1', 'E2', 'E3', 'E4', 'E5'),
        'Formal: ' + fs(S('请问 ， 这 个 字 怎么 写 ？')) + ' = Permisi, huruf ini ditulis bagaimana? Sehari-hari: ' + fs(S('这 个 字 怎么 写 ？')) + ' = Huruf ini nulisnya gimana? Salah umum: 怎么写这个字 untuk pertanyaan (这个字怎么写) dan 我们想都去 (都 sebelum 想: 我们都想去中国).')
    return ('<h3 lang="id">Pola utama: 去年/今年/明年 + 年/岁, 觉得/知道 + 非常/很/太/真, 一些/一点儿/少/多; pola pendukung: 看见/听见 + 没有, 怎么/想/会 + 也/都</h3><p class="instr" lang="id">Tema sama dengan Listening 35 dan Vocab 34 hari ini: belajar bahasa Mandarin dan mengenal Tiongkok. Butir resmi HSK 1 (silabus 2025, acuan krmanik/HSK-3.0 “HSK Grammar/HSK 1.txt”): 时量词 年, 岁; 年、月、日、星期表示法; 程度副词 非常, 很, 太, 真, 有(一)点儿; 形容词谓语句; 数量短语; 否定副词 没(有); 动态助词 了1; 疑问代词 怎么; 能愿动词 想, 会; 关联副词 也; 范围副词 都. Semua kata yang dipakai ada di HSK 1.</p>'
            '<div class="exs" style="gap:12px">' + a1 + a2 + a3 + a4 + a5 + '</div>')


_RNG = random.Random(1222)


def mcq_g():
    qs = []

    def add(q, items, why, tip):
        """items[0] = jawaban benar; urutan opsi diacak (seed tetap) dan pembahasan ikut diacak."""
        idx = list(range(len(items)))
        _RNG.shuffle(idx)
        opts = [items[i].glyph() for i in idx]
        ans = idx.index(0)
        qs.append(dict(q=q, opts=opts, ans=ans, why=[kw(why[i]) for i in idx], tip=tip))

    add('“Tahun lalu aku belajar bahasa Mandarin di sekolah.” dalam bahasa Mandarin adalah …',
        [S('去年 我 在 学校 学习 汉语 。'), S('我 学习 汉语 在 学校 去年 。'), S('我 在 学校 汉语 学习 去年 。'), S('去年 学习 我 在 学校 汉语 。')],
        ['Benar. Kata waktu {去年:去年} di depan, lalu subjek, 在 + tempat, kata kerja, objek. ' + E('A1'),
         'Kata waktu dan 在 + tempat tidak ditaruh di belakang kata kerja. ' + E('A1'),
         'Objek (汉语) harus sesudah kata kerja 学习. ' + E('A4'),
         'Subjek (我) harus di depan kata kerja. ' + E('A3')],
        'Kata waktu + subjek + 在 + tempat + kata kerja + objek.')
    add('“Tahun ini aku berumur dua puluh tahun.” dalam bahasa Mandarin adalah …',
        [S('今年 我 二 十 岁 。'), S('今年 我 岁 二 十 。'), S('我 二 十 岁 今年 。'), S('今年 二 十 我 岁 。')],
        ['Benar. {今年:今年} + subjek + angka + {岁:岁}. ' + E('A2'),
         '岁 harus sesudah angka, bukan sebelumnya. ' + E('A2'),
         'Kata waktu tidak ditaruh di akhir kalimat. ' + E('A5'),
         'Angka harus langsung di depan 岁. ' + E('A2')],
        'Umur: subjek + angka + 岁; kata waktu di depan.')
    add('“Tahun depan aku ingin pergi ke Tiongkok.” dalam bahasa Mandarin adalah …',
        [S('明年 我 想 去 中国 。'), S('我 去 中国 想 明年 。'), S('明年 想 我 去 中国 。'), S('去 中国 明年 我 想 。')],
        ['Benar. {明年:明年} di depan, lalu 我 + 想 + 去 + tempat. ' + E('A3'),
         '想 (kata kerja modal) harus sebelum kata kerja 去. ' + E('E2'),
         'Subjek (我) harus sebelum 想. ' + E('E4'),
         'Kata kerja 去 dan tujuan tidak ditaruh di depan subjek. ' + E('A3')],
        'Kata waktu + subjek + 想 + kata kerja + tujuan.')
    add('“Aku merasa bahasa Mandarin sangat menyenangkan.” dalam bahasa Mandarin adalah …',
        [S('我 觉得 汉语 非常 好玩儿 。'), S('我 觉得 汉语 好玩儿 非常 。'), S('汉语 觉得 我 非常 好玩儿 。'), S('我 觉得 是 汉语 非常 好玩儿 。')],
        ['Benar. {觉得:觉得} + kalimat; {非常:非常} sebelum kata sifat. ' + E('B1'),
         '非常 harus sebelum kata sifat, bukan sesudahnya. ' + E('B1'),
         'Subjek yang merasa (我) harus di depan 觉得. ' + E('B2'),
         'Kata sifat tidak memakai 是: 汉语非常好玩儿. ' + E('B4')],
        '觉得 + subjek baru + 非常 + kata sifat (tanpa 是).')
    add('“Aku tidak tahu namanya.” dalam bahasa Mandarin adalah …',
        [S('我 不 知道 她 的 名字 。'), S('我 知道 不 她 的 名字 。'), S('我 没有 知道 她 的 名字 。'), S('我 不 她 的 名字 知道 。')],
        ['Benar. {不:不} sebelum kata kerja {知道:知道}. ' + E('B5'),
         '不 harus sebelum kata kerja, bukan sesudahnya. ' + E('B2'),
         '没有 tidak dipakai dengan 知道 (keadaan, bukan tindakan). Pakai 不知道. ' + E('B5'),
         'Objek (她的名字) sesudah kata kerja. ' + E('B2')],
        'Negatif 知道 = 不知道; 不 sebelum kata kerja.')
    add('“Aku sudah membeli beberapa buku.” dalam bahasa Mandarin adalah …',
        [S('我 买 了 一些 书 。'), S('我 买 一些 了 书 。'), S('我 一些 买 了 书 。'), S('我 买 了 书 一些 。')],
        ['Benar. Kata kerja + {了:了} + {一些:一些} + kata benda. ' + E('C1'),
         '了 harus langsung sesudah kata kerja 买. ' + E('C1'),
         '一些 harus sebelum kata benda, bukan sebelum kata kerja. ' + E('C5'),
         '一些 tidak ditaruh sesudah kata benda. ' + E('C1')],
        'Kata kerja + 了 + 一些 + kata benda.')
    add('“Aku bisa berbicara sedikit bahasa Mandarin.” dalam bahasa Mandarin adalah …',
        [S('我 会 说 一点儿 汉语 。'), S('我 会 一点儿 说 汉语 。'), S('我 说 会 一点儿 汉语 。'), S('我 会 说 汉语 一点儿 的 。')],
        ['Benar. {会:会} sebelum kata kerja 说, lalu {一点儿:一点儿} + objek. ' + E('C2'),
         '一点儿 tidak ditaruh sebelum kata kerja. ' + E('C2'),
         '会 harus sebelum kata kerja 说. ' + E('E3'),
         '一点儿 tidak ditaruh sesudah objek, dan 的 tidak diperlukan. ' + E('C2')],
        '会 + kata kerja + 一点儿 + objek.')
    add('“Orang di sini sangat sedikit.” dalam bahasa Mandarin adalah …',
        [S('这里 的 人 很 少 。'), S('这里 的 人 是 很 少 。'), S('这里 的 人 少 很 。'), S('这里 很 的 人 少 。')],
        ['Benar. Kata sifat {少:少} dengan {很:很}, tanpa 是. ' + E('C3'),
         'Kata sifat sebagai predikat tidak memakai 是. ' + E('C4'),
         '很 harus sebelum kata sifat. ' + E('C3'),
         '很 menempel pada kata sifat 少, bukan pada 的. ' + E('C4')],
        'Subjek + 很 + kata sifat: 人很少.')
    add('“Aku tidak mendengar.” dalam bahasa Mandarin adalah …',
        [S('我 没有 听见 。'), S('我 不 听见 了 。'), S('我 没有 听见 了 。'), S('我 听见 没有 。')],
        ['Benar. {没有:没有} + {听见:听见}: tidak berhasil mendengar. ' + E('D2'),
         '不 + 了 tidak dipakai untuk hasil tindakan yang lampau. ' + E('D3'),
         'Setelah 没有, 了 tidak dipakai. ' + E('D2'),
         '没有 harus sebelum kata kerja. ' + E('D5')],
        '没有 + 听见/看见 = tidak terdengar/terlihat; tanpa 了.')
    add('“Permisi, huruf ini ditulis bagaimana?” dalam bahasa Mandarin adalah …',
        [S('请问 ， 这 个 字 怎么 写 ？'), S('请问 ， 这 个 字 写 怎么 ？'), S('请问 ， 怎么 这 个 字 写 ？'), S('请问 ， 这 个 怎么 字 写 ？')],
        ['Benar. Benda ({字:字}) dulu, lalu {怎么:怎么} + kata kerja. ' + E('E5'),
         '怎么 harus sebelum kata kerja 写, bukan sesudahnya. ' + E('E1'),
         'Benda yang ditanya (这个字) ditaruh di depan 怎么. ' + E('E5'),
         '个 harus langsung sesudah 这 dan sebelum 字. ' + E('E1')],
        'Benda + 怎么 + kata kerja: 这个字怎么写.')
    return dict(t='mcq', title='Pilihan ganda: waktu 去年/今年/明年, 觉得/知道, 一些/一点儿, 没有 + 听见, 怎么 + kata kerja', instr='Pilih satu jawaban. Pembahasan muncul setelah menjawab.', qs=qs)


def fill_g():
    qs = []

    def add(q, ans, show, e, hint, tip): qs.append(dict(q=q, ans=ans, show=show, e=kw(e), hint=hint, tip=tip))
    add('___我二十岁。 (tahun ini; tulis dua suku kata; hanzi atau pinyin)', ['jinnian', '今年', 'jin nian'], 'jīn nián (今年)', '{今年:今年} = tahun ini. ' + E('A2'), 'tanpa nada, spasi boleh', '今年 = tahun ini.')
    add('我学习汉语一___了。 (tahun; satu huruf; hanzi atau pinyin)', ['nian', '年'], 'nián (年)', '一{年:年} = satu tahun. ' + E('A4'), 'tanpa nada', '一年 = lama satu tahun.')
    add('___我想去中国。 (tahun depan; tulis dua suku kata; hanzi atau pinyin)', ['mingnian', '明年', 'ming nian'], 'míng nián (明年)', '{明年:明年} = tahun depan. ' + E('A3'), 'tanpa nada, spasi boleh', '明年 = tahun depan.')
    add('我___汉语非常好玩儿。 (merasa; tulis dua suku kata; hanzi atau pinyin)', ['juede', '觉得', 'jue de'], 'jué de (觉得)', '{觉得:觉得} + kalimat. ' + E('B1'), 'tanpa nada, spasi boleh', '觉得 = merasa.')
    add('我不___她的名字。 (tahu; tulis dua suku kata; hanzi atau pinyin)', ['zhidao', '知道', 'zhi dao'], 'zhī dao (知道)', '不{知道:知道} = tidak tahu. ' + E('B5'), 'tanpa nada, spasi boleh', '不 sebelum kata kerja.')
    add('这里的人很___。 (sedikit; satu huruf; hanzi atau pinyin)', ['shao', '少'], 'shǎo (少)', '很{少:少} = sangat sedikit. ' + E('C3'), 'tanpa nada', '少 = sedikit.')
    add('我买了___书。 (beberapa; tulis dua suku kata; hanzi atau pinyin)', ['yixie', '一些', 'yi xie'], 'yì xiē (一些)', '{一些:一些} + kata benda. ' + E('C1'), 'tanpa nada, spasi boleh', '一些 sebelum kata benda.')
    add('我没有___。 (mendengar; tulis dua suku kata; hanzi atau pinyin)', ['tingjian', '听见', 'ting jian'], 'tīng jiàn (听见)', '没有{听见:听见} = tidak mendengar. ' + E('D2'), 'tanpa nada, spasi boleh', '没有 tanpa 了.')
    return dict(t='fill', title='Isian', instr='Ketik jawaban lalu tekan Periksa. Pinyin tanpa nada diterima.', qs=qs)


def writing():
    m = S('我 叫 小明 。 去年 我 认识 了 一 个 中国 朋友 ， 今年 我 学习 汉语 。 我 知道 一些 汉字 ， 也 会 说 一点儿 汉语 。 我 觉得 汉语 非常 好玩儿 ， 明年 我 想 去 中国 。')
    tr = '{我:Aku} {叫:bernama} {小明:Xiao Ming}. {去年:Tahun lalu} {我:aku} {认识:berkenalan} sudah {一:seorang} {个:} {中国:Tiongkok} {朋友:teman}, {今年:tahun ini} {我:aku} {学习:belajar} {汉语:bahasa Mandarin}. {我:Aku} {知道:tahu} {一些:beberapa} {汉字:aksara Han}, {也:juga} {会:bisa} {说:berbicara} {一点儿:sedikit} {汉语:bahasa Mandarin}. {我:Aku} {觉得:merasa} {汉语:bahasa Mandarin} {非常:sangat} {好玩儿:menyenangkan}, {明年:tahun depan} {我:aku} {想:ingin} {去:pergi} {中国:Tiongkok}.'
    tr = tr.replace(' {个:}', '')
    prompt = ('Ceritakan perjalanan belajar bahasa Mandarinmu. Tulis 3 sampai 6 kalimat sederhana: (1) satu hal yang terjadi tahun lalu atau tahun ini (去年 / 今年 ...), (2) apa yang kamu tahu atau bisa (我知道一些……, 我会说一点儿……), (3) pendapatmu (我觉得……非常 / 很……), dan bila bisa (4) rencana tahun depan (明年我想……). '
              'Pakai kata hari ini bila bisa (学习, 汉语, 中文, 中国, 国, 年, 去年, 今年, 明年, 知道, 觉得, 非常, 看见, 一些, 少) dan kata lama (汉字, 写, 朋友, 认识, 会, 想, 很).')
    copy = ('Tingkat: HSK 1 (Mandarin, Fase 1)\nKelas: Grammar+Writing 34, Selasa 22 Desember 2026\nSoal: ' + prompt + '\n\nJawaban saya:\n{{ANSWER}}\n\n'
            'Tolong koreksi jawaban saya: tunjukkan setiap kesalahan beserta alasannya, tuliskan versi perbaikannya (hanzi plus pinyin), beri skor per kriteria (isi, pola, kosakata, hanzi dan tanda baca), dan beri 3 catatan prioritas untuk latihan berikutnya.')
    return dict(t='writing', title='Writing: perjalanan belajar bahasa Mandarinku', level='HSK 1: 3 sampai 6 kalimat sederhana', prompt=prompt, placeholder='Contoh awal: 去年我……，今年我……',
        checks=[dict(label='3 sampai 6 kalimat', kind='sent', min=3, max=6),
                dict(label='Menyebut waktu (去年, 今年, atau 明年)', kind='re', re='去年|今年|明年'),
                dict(label='Menyebut yang kamu tahu atau bisa (知道 atau 会)', kind='re', re='知道|会'),
                dict(label='Menyatakan pendapat (觉得)', kind='re', re='觉得'),
                dict(label='Memakai 非常, 很, 一些, atau 一点儿', kind='re', re='非常|很|一些|一点儿'),
                dict(label='Menyebut bahasa atau negara (汉语, 中文, atau 中国)', kind='re', re='汉语|中文|中国'),
                dict(label='Berakhir dengan tanda baca (。！？)', kind='end')],
        model=m.glyph() + '<br><span class="ir" lang="id">' + m.tr(tr) + '</span><br><span class="ir">' + m.py + '</span>',
        rubric=['Isi (2 poin): satu kejadian tahun lalu atau tahun ini, hal yang kamu tahu atau bisa, satu pendapat, dan (bila bisa) rencana tahun depan.',
                'Pola (2 poin): kata waktu sebelum kata kerja (去年我认识了……); 觉得 + kalimat; 非常/很 + kata sifat tanpa 是; 一些 sebelum kata benda; 会 + kata kerja; negatif dengan 不 atau 没有.',
                'Kosakata (1 poin): memakai kata dari kelas hari ini (学习, 汉语, 中文, 中国, 国, 年, 去年, 今年, 明年, 知道, 觉得, 非常, 看见, 一些, 少).'],
        copy=copy)


# ---------- 5 soal: buat kalimat dari vocab hari ini ----------
KAL = [
 dict(hz='学习', py='xué xí', ar='belajar', cls='kata kerja', ctx='Katakan bahwa tahun ini kamu belajar bahasa Mandarin (atau bahasa lain).', re='学习', minc=6,
      model=S('今年 我 学习 汉语 。'), tr='{今年:Tahun ini} {我:aku} {学习:belajar} {汉语:bahasa Mandarin}.',
      note='学习 + objek: 学习汉语. Kata waktu ditaruh sebelum kata kerja.', err='我 汉语 学习 今年 (kata waktu dan kata kerja sebelum objek: 今年我学习汉语).'),
 dict(hz='觉得', py='jué de', ar='merasa; menurutku', cls='kata kerja', ctx='Katakan pendapatmu tentang bahasa Mandarin (mis. menyenangkan).', re='觉得', minc=7,
      model=S('我 觉得 汉语 很 好玩儿 。'), tr='{我:Aku} {觉得:merasa} {汉语:bahasa Mandarin} {很:sangat} {好玩儿:menyenangkan}.',
      note='觉得 + kalimat penuh; kata sifat dengan 很 tanpa 是.', err='我 觉得 是 汉语 很 好玩儿 (tanpa 是: 我觉得汉语很好玩儿).'),
 dict(hz='去年', py='qù nián', ar='tahun lalu', cls='kata waktu', ctx='Katakan sesuatu yang terjadi tahun lalu (mis. berkenalan dengan seseorang).', re='去年', minc=7,
      model=S('去年 我 认识 了 一 个 朋友 。'), tr='{去年:Tahun lalu} {我:aku} {认识:berkenalan} sudah seorang {朋友:teman}.',
      note='去年 ditaruh di depan kalimat atau sebelum kata kerja; 了 sesudah kata kerja menandai selesai.', err='我 认识 了 一 个 朋友 去年 (kata waktu di depan: 去年我认识了一个朋友).'),
 dict(hz='非常', py='fēi cháng', ar='sangat', cls='kata keterangan', ctx='Katakan bahwa sebuah buku (atau film) sangat bagus.', re='非常', minc=6,
      model=S('这 本 书 非常 好看 。'), tr='Buku ini {非常:sangat} {好看:bagus}.',
      note='非常 ditaruh sebelum kata sifat; kata sifat tanpa 是.', err='这 本 书 好看 非常 (非常 sebelum kata sifat: 这本书非常好看).'),
 dict(hz='一些', py='yì xiē', ar='beberapa; sedikit', cls='kata bilangan', ctx='Katakan bahwa kamu membeli beberapa buku (atau tahu beberapa huruf).', re='一些', minc=7,
      model=S('我 买 了 一些 汉语 书 。'), tr='{我:Aku} sudah {买:membeli} {一些:beberapa} {汉语:bahasa Mandarin} {书:buku}.',
      note='一些 ditaruh sebelum kata benda: 一些书; 了 langsung sesudah kata kerja.', err='我 买 了 书 一些 (一些 sebelum kata benda: 我买了一些书).'),
]
KAL[3]['tr'] = 'Buku ini {非常:sangat} {好看:bagus}.'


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
    head = ('Tingkat: HSK 1 (Mandarin, Fase 1)\nKelas: Grammar+Writing 34, Selasa 22 Desember 2026 (tema Belajar Mandarin dan Mengenal Tiongkok)\n'
            'Latihan: buat SATU kalimat HSK 1 dalam bahasa Mandarin untuk tiap kata vocab hari ini (boleh memakai pola grammar hari ini).\n')
    tail = ('\nTolong koreksi tiap kalimat saya: tunjukkan kesalahan beserta alasannya, tuliskan versi perbaikannya (hanzi plus pinyin), beri skor per kriteria (kata target dipakai dengan tepat, pola/urutan kata, kosakata HSK 1, hanzi dan tanda baca), '
            'lalu beri 3 catatan prioritas untuk latihan berikutnya.')
    return dict(t='kalimat', title='Buat kalimat dari vocab hari ini', level='HSK 1: 5 kalimat, satu kata per soal',
                intro='Tulis SATU kalimat bahasa Mandarin yang memakai kata target di tiap soal. Boleh juga memakai pola grammar hari ini (去年/今年/明年, 觉得 + kalimat, 一些/一点儿, 没有 + 听见, 怎么 + kata kerja). Cek mandiri hanya berupa centang per kriteria karena kalimat bebas tidak bisa dinilai benar/salah mutlak; hasil lengkapnya dikoreksi Claude lewat tombol salin di bawah.',
                items=items, allowed=allowed, copy_head=head, copy_tail=tail)


def build():
    data = {'tabs': [{'id': 'pola', 'label': '1 · Pola', 'blocks': [{'t': 'html', 'html': pola()}]},
                     {'id': 'latihan', 'label': '2 · Latihan', 'blocks': [mcq_g(), fill_g()]},
                     {'id': 'writing', 'label': '3 · Writing', 'blocks': [writing()]},
                     {'id': 'kalimat', 'label': '4 · Kalimat Vocab', 'blocks': [kalimat()]}]}
    shell = ROOT + '/grammar-writing-8/2026-12/grammar-writing-8_kamis_3_12_2026.html'
    sub = 'Fase 1, Selasa 22 Desember 2026. Pola utama kata waktu 去年/今年/明年 dengan 年 dan 岁, 觉得/知道 dengan 非常/很/太/真, serta 一些/一点儿/少/多; pola pendukung 看见/听见 dengan 没有, dan 怎么/想/会 dengan 也/都. Tema Belajar Mandarin dan Mengenal Tiongkok, sama dengan Listening 35 dan Vocab 34. Latihan, tugas Writing, lalu 5 soal membuat kalimat dari vocab hari ini.'
    how = ['Baca tab Pola dulu. Ada bentuk Formal dan Sehari-hari.', 'Kerjakan Latihan (pilihan ganda dan isian). Jawaban salah dibahas lengkap.', 'Tulis di tab Writing dan tab Kalimat Vocab, cek mandiri, lalu salin untuk dikoreksi Claude di Project khusus.']
    footer = ('Sumber/acuan: silabus HSK 3.0 (2025), butir grammar HSK 1 (repo krmanik/HSK-3.0, “HSK Grammar/HSK 1.txt”): 时量词 年, 岁; 年、月、日、星期表示法; 程度副词 非常, 很, 太, 真, 有(一)点儿; 形容词谓语句; 数量短语; 否定副词 没(有); 动态助词 了1; 疑问代词 怎么; 能愿动词 想, 会; 关联副词 也; 范围副词 都. '
              'Ide topik perbandingan dari halaman indeks grammar Mandarin Bean (不 vs 没, 了, 想/要); penjelasan dan contoh ditulis sendiri. Kata yang dipakai hanya dari kosakata HSK 1, Vocab 34, dan kelas sebelumnya. Kelas dibuat dengan bantuan Claude.')
    T = '去年/今年/明年, 觉得/知道, 一些/一点儿, 没有 + 听见, 怎么 + kata kerja'
    shell_data_page(shell, OUT, 'Grammar+Writing 34 · Mandarin HSK 1 · ' + T, 'Grammar+Writing 34: Mandarin HSK 1 · ' + T, sub, how, footer, data)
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
