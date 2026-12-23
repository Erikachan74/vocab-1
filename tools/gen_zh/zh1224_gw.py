import sys, os, re, json, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zhlib
from zhlib import *
import zh1214_gw as OLD  # pakai ulang JS Kalimat Vocab dan helper
import zh1224_gw_s
from zh1224_gw_s import S, disp
ROOT = '/home/claude/work-zh'
OUT = ROOT + '/grammar-writing-38/2026-12/grammar-writing-38_kamis_24_12_2026.html'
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
 'A1': ('我 想 吃 面 。', '{我:Aku} {想:ingin} {吃:makan} {面:mi}.'),
 'A2': ('我 要 一 个 包子 。', '{我:Aku} {要:mau} {一:satu} {个:buah} {包子:bakpao}.'),
 'A3': ('你 想 喝 什么 ？', '{你:Kamu} {想:ingin} {喝:minum} {什么:apa}?'),
 'A4': ('我 不 想 吃 肉 ， 我 想 吃 鱼 。', '{我:Aku} {不:tidak} {想:ingin} {吃:makan} {肉:daging}, {我:aku} {想:ingin} {吃:makan} {鱼:ikan}.'),
 'A5': ('我 不 要 面 ， 我 要 米饭 。', '{我:Aku} {不:tidak} {要:mau} {面:mi}, {我:aku} {要:mau} {米饭:nasi}.'),
 'B1': ('我 要 两 个 包子 。', '{我:Aku} {要:mau} {两:dua} {个:buah} {包子:bakpao}.'),
 'B2': ('他 想 喝 一 杯 咖啡 。', '{他:Dia} {想:ingin} {喝:minum} {一:satu} {杯:gelas} {咖啡:kopi}.'),
 'B3': ('我们 三 位 。', '{我们:Kami} {三:tiga} {位:orang}. (Kami bertiga.)'),
 'B4': ('这 杯 咖啡 二 十 块 。', '{这:Ini} {杯:gelas} {咖啡:kopi}: {二:20} {块:yuan}.'),
 'B5': ('一 个 包子 多少 钱 ？', '{一:Satu} {个:buah} {包子:bakpao} {多少:berapa} {钱:harga}?'),
 'C1': ('你 吃 不 吃 肉 ？', '{你:Kamu} {吃:makan} {不:atau tidak} {吃:makan} {肉:daging}?'),
 'C2': ('你 要 不 要 咖啡 ？', '{你:Kamu} {要:mau} {不:atau tidak} {要:mau} {咖啡:kopi}?'),
 'C3': ('这 个 菜 好吃 不 好吃 ？', '{菜:Hidangan} {这:ini} {好吃:enak} {不:atau tidak} {好吃:enak}?'),
 'C4': ('你们 这里 有 没有 洗手间 ？', '{你们:Kalian} {这里:di sini} {有:ada} {没有:atau tidak} {洗手间:toilet}?'),
 'C5': ('你 吃 肉 吗 ？', '{你:Kamu} {吃:makan} {肉:daging}? (pakai 吗)'),
 'D1': ('我 最 喜欢 吃 鱼 。', '{我:Aku} {最:paling} {喜欢:suka} {吃:makan} {鱼:ikan}.'),
 'D2': ('这 个 菜 最 好吃 。', '{菜:Hidangan} {这:ini} {最:paling} {好吃:enak}.'),
 'D3': ('我 就 要 这 个 。', '{我:Aku} {就:kalau begitu} {要:ambil} {这:yang ini}.'),
 'D4': ('请 你 说 慢 一点儿 。', '{请:Tolong} {你:kamu} {说:bicara} {慢:lebih pelan} {一点儿:sedikit}.'),
 'D5': ('我 就 喝 茶 ， 不 喝 咖啡 。', '{我:Aku} {就:saja} {喝:minum} {茶:teh}, {不:tidak} {喝:minum} {咖啡:kopi}.'),
 'E1': ('请 给 我 一 杯 茶 。', '{请:Tolong} {给:beri} {我:aku} {一:satu} {杯:gelas} {茶:teh}.'),
 'E2': ('请 给 我 两 个 包子 。', '{请:Tolong} {给:beri} {我:aku} {两:dua} {个:buah} {包子:bakpao}.'),
 'E3': ('请 再 给 我 一 杯 水 。', '{请:Tolong} {再:lagi} {给:beri} {我:aku} {一:satu} {杯:gelas} {水:air}.'),
 'E4': ('我 还 要 一 个 菜 。', '{我:Aku} {还:masih} {要:mau} {一:satu} {个:buah} {菜:hidangan}.'),
 'E5': ('你 还 要 什么 ？', '{你:Kamu} {还:masih} {要:mau} {什么:apa}?'),
}



def E(k):
    s, t = EX[k]
    return ex(S(s), t)


def EXL(*ks):
    return [(S(EX[k][0]), EX[k][1]) for k in ks]


def pola():
    a1 = art(['想 + kata kerja', '要 + benda / 要 + kata kerja', '不想 / 不要'],
        'Pola utama 1: dua kata kerja bantu 想 dan 要 (butir HSK 1: 能愿动词 想、要). 想 (xiǎng) = ingin/berencana, dan diikuti kata kerja: 我想吃面 = aku ingin makan mi. 要 (yào) = mau; di restoran 要 + (angka + penggolong) + benda dipakai untuk MEMESAN: 我要一个包子 = aku pesan satu bakpao. Bandingkan nuansanya: 想 lebih lunak dan sopan (keinginan), 要 lebih langsung (permintaan). Negatif 想 = 不想 (tidak ingin): 我不想吃肉. Negatif 要 pada arti “tidak mau” = 不要 + benda: 我不要面, tetapi 不要 + kata kerja pada kalimat perintah = “jangan” (sudah dipelajari 23 Desember).',
        EXL('A1', 'A2', 'A3', 'A4', 'A5'),
        'Formal: ' + fs(S('请问 ， 您 想 喝 什么 ？')) + ' = Permisi, Anda ingin minum apa? Sehari-hari: ' + fs(S('你 要 喝 什么 ？')) + ' = Kamu mau minum apa? Salah umum: 我想一个包子 (想 harus diikuti kata kerja: 我想吃一个包子, atau pakai 要 + benda: 我要一个包子) dan 我吃想面 (想 sebelum kata kerja: 我想吃面).')
    a2 = art(['angka + penggolong + benda', '两 vs 二', '多少钱 / 块'],
        'Pola utama 2: frasa bilangan di restoran (butir HSK 1: 数量短语; 名量词 个、位 dan 借用名量词 杯; 数词 二/两; 钱数表示法 块/元; 疑问代词 多少). Urutan: angka + penggolong + benda: 两个包子, 一杯咖啡 (杯 = gelas/cangkir, penggolong pinjaman dari kata benda), 三位 (位 = penggolong sopan untuk orang; 位 termasuk kata HSK 2). 2 sebelum penggolong dibaca 两 (liǎng): 两个, 两杯; pada hitungan dan angka besar dipakai 二: 二十块. Harga: angka + 块 (lisan) atau 元 (tulis); bertanya 多少钱？ Pada tabel harga bacaan 块 dan 元 sama-sama “yuan”.',
        EXL('B1', 'B2', 'B3', 'B4', 'B5'),
        'Formal: ' + fs(S('请问 ， 您 要 几 个 包子 ？')) + ' = Permisi, Anda mau berapa bakpao? Sehari-hari: ' + fs(S('要 几 个 ？')) + ' = Mau berapa? Salah umum: 我要二个包子 (sebelum penggolong dipakai 两: 我要两个包子), 一茶杯 (angka + penggolong sebelum benda: 一杯茶), dan 十二块 untuk 20 yuan (20 = 二十块; 十二块 = 12 yuan).')
    a3 = art(['V + 不 + V', '好吃不好吃', '有没有'],
        'Pola utama 3: pertanyaan pilihan “ya atau tidak” dengan kata kerja yang diulang (butir HSK 1: 正反问句; 疑问句 yang tidak memakai 吗). Bentuk: kata kerja/kata sifat + 不 + kata kerja/kata sifat yang sama: 吃不吃, 要不要, 好吃不好吃. Untuk 有 pasangannya 有没有 (bukan 有不有). Pertanyaan ini TIDAK dipakai bersama 吗: tidak 吃不吃吗. Bandingkan dengan 吗: 你吃肉吗？ (ya/tidak, netral) dan 你吃不吃肉？ (menekankan pilihan; sedikit lebih tegas).',
        EXL('C1', 'C2', 'C3', 'C4', 'C5'),
        'Formal: ' + fs(S('请问 ， 您 吃 不 吃 肉 ？')) + ' = Permisi, Anda makan daging atau tidak? Sehari-hari: ' + fs(S('吃 肉 吗 ？')) + ' = Makan daging? Salah umum: 你吃不吃肉吗 (V不V tidak memakai 吗), 你有不有咖啡 (pasangan 有 adalah 没有: 你有没有咖啡), dan 你吃肉不吃 (kata benda sesudah pasangan kata kerja: 你吃不吃肉).')
    a4 = art(['最 + kata sifat / kata kerja', '就 + kata kerja', 'kata sifat + 一点儿'],
        'Pola pendukung 1 (pola tambahan HSK 2; 最 dan 就 ditandai kata baru di Vocab 38): 最 (zuì) = paling, ditaruh sebelum kata sifat atau kata kerja perasaan: 最好吃, 最喜欢. 就 (jiù) = “kalau begitu / saja / langsung”, ditaruh sebelum kata kerja: 我就要这个, 我就喝茶. Dari butir resmi HSK 1: kata sifat + 一点儿 (butir 一点儿 pada kata sifat: 慢一点儿 = sedikit lebih pelan), dipakai untuk meminta: 请你说慢一点儿.',
        EXL('D1', 'D2', 'D3', 'D4', 'D5'),
        'Formal: ' + fs(S('请 您 说 慢 一点儿 。')) + ' = Mohon Anda berbicara sedikit lebih pelan. Sehari-hari: ' + fs(S('慢 一点儿 ！')) + ' = Pelan dikit! Salah umum: 我喜欢最吃鱼 (最 sebelum kata kerja perasaan: 我最喜欢吃鱼), 我要就这个 (就 sebelum 要: 我就要这个), dan 一点儿慢 (kata sifat dulu: 慢一点儿).')
    a5 = art(['请 + 给 + 我 + angka + penggolong + benda', '还 / 再 + 要'],
        'Pola pendukung 2: meminta tambahan dengan sopan (butir HSK 1: 双宾语句1: 主语 + 动词 + 宾语1 + 宾语2; 祈使句; 关联副词 还1; 频率副词 再1; 助词 dan penggolong). 给 + 我 + (angka + penggolong + benda): 请给我一杯茶 = tolong beri saya segelas teh. Tambah 再 untuk “lagi”: 请再给我一杯水. Untuk tambahan pesanan pakai 还 sebelum 要: 我还要一个菜 = aku masih mau satu hidangan lagi; pelayan bertanya 你还要什么？ (masih mau apa?).',
        EXL('E1', 'E2', 'E3', 'E4', 'E5'),
        'Formal: ' + fs(S('请 您 再 给 我 一 杯 水 。')) + ' = Mohon Anda beri saya satu gelas air lagi. Sehari-hari: ' + fs(S('再 来 一 杯 水 。')) + ' = Satu air lagi (来 + jumlah dipakai pelanggan untuk memesan cepat). Salah umum: 请给一杯茶我 (penerima sebelum benda: 请给我一杯茶), 我要还一个菜 (还 sebelum 要: 我还要一个菜), dan 我再要一杯 untuk “masih mau” (再 = melakukan lagi di masa depan; untuk menambah pakai 还 atau 再 + kata kerja, sesuai konteks).')
    return ('<h3 lang="id">Pola utama: 想 vs 要, angka + penggolong (个 杯 位) + 块, pertanyaan V + 不 + V; pola pendukung: 最 / 就 / 一点儿, 请 + 给 我 + benda, 还 + 要</h3><p class="instr" lang="id">Tema sama dengan Listening 39 dan Vocab 38 hari ini: di restoran dan memesan makanan. Butir resmi HSK 1 (silabus 2025, acuan krmanik/HSK-3.0 “HSK Grammar/HSK 1.txt”): 能愿动词 想、要; 数量短语; 名量词 个、杯 (借用名量词); 数词 二/两; 钱数表示法; 疑问代词 什么、几、多少; 正反问句; 双宾语句1; 祈使句; 关联副词 还1; 频率副词 再1; 否定副词 不、没(有). 最 dan 就 adalah pola tambahan (HSK 2). Kata yang dipakai ada di HSK 1; kata baru HSK 2 dari Vocab 38 (饭馆, 位, 咖啡, 奶茶, 绿茶, 鱼, 肉, 面, 最, 就, 慢, 不好意思, 洗手间) ditandai di kelas Vocab.</p>'
            '<div class="exs" style="gap:12px">' + a1 + a2 + a3 + a4 + a5 + '</div>')


_RNG = random.Random(1224)


def mcq_g():
    qs = []

    def add(q, items, why, tip):
        """items[0] = jawaban benar; urutan opsi diacak (seed tetap) dan pembahasan ikut diacak."""
        idx = list(range(len(items)))
        _RNG.shuffle(idx)
        opts = [items[i].glyph() for i in idx]
        ans = idx.index(0)
        qs.append(dict(q=q, opts=opts, ans=ans, why=[kw(why[i]) for i in idx], tip=tip))

    add('Memesan: “Aku mau satu bakpao.” dalam bahasa Mandarin adalah …',
        [S('我 要 一 个 包子 。'), S('我 要 包子 一 个 。'), S('我 一 个 要 包子 。'), S('我 个 一 要 包子 。')],
        ['Benar. {要:要} + angka + penggolong + benda. ' + E('A2'),
         'Angka dan penggolong (一个) harus sebelum bendanya (包子). ' + E('B1'),
         '要 harus sebelum angka, bukan sesudahnya. ' + E('A2'),
         'Urutan angka + penggolong tidak boleh dibalik: 一个, bukan 个一. ' + E('B1')],
        '要 + angka + penggolong + benda.')
    add('“Aku ingin makan mi.” dalam bahasa Mandarin adalah …',
        [S('我 想 吃 面 。'), S('我 想 面 吃 。'), S('我 吃 想 面 。'), S('想 我 吃 面 。')],
        ['Benar. {想:想} + kata kerja + benda. ' + E('A1'),
         'Kata kerja (吃) harus sebelum bendanya (面). ' + E('A1'),
         '想 harus sebelum kata kerja yang diinginkan (吃), bukan sesudahnya. ' + E('A3'),
         'Subjek (我) ditaruh di depan, lalu 想. ' + E('A1')],
        '想 + kata kerja = ingin melakukan.')
    add('“Aku tidak ingin makan daging.” dalam bahasa Mandarin adalah …',
        [S('我 不 想 吃 肉 。'), S('我 吃 不 想 肉 。'), S('我 不 吃 想 肉 。'), S('不 我 想 吃 肉 。')],
        ['Benar. {不:不}想 + kata kerja: negatif ditaruh sebelum 想. ' + E('A4'),
         'Urutan harus 不 + 想 + kata kerja. ' + E('A4'),
         '想 harus sebelum kata kerja 吃. ' + E('A1'),
         'Subjek harus di depan; 不 sesudah subjek. ' + E('A4')],
        '不想 + kata kerja = tidak ingin.')
    add('“Kopi ini 20 yuan.” dalam bahasa Mandarin adalah …',
        [S('这 杯 咖啡 二 十 块 。'), S('这 杯 咖啡 两 十 块 。'), S('这 咖啡 杯 二 十 块 。'), S('这 杯 咖啡 十 二 块 。')],
        ['Benar. Angka besar memakai 二: {二:二}十块 = 20 yuan. ' + E('B4'),
         '两 hanya dipakai sebelum penggolong (两个, 两杯), bukan dalam 二十. ' + E('B1'),
         'Penggolong 杯 harus sebelum benda (这杯咖啡). ' + E('B2'),
         '十二块 = 12 yuan; 20 yuan = 二十块. ' + E('B4')],
        '二十块 = 20 yuan; 两个 = dua buah.')
    add('“Kami bertiga.” (jawaban untuk 几位？) dalam bahasa Mandarin adalah …',
        [S('我们 三 位 。'), S('我们 位 三 。'), S('我们 三 个 位 。'), S('三 我们 位 。')],
        ['Benar. Angka + {位:位}: 三位 = tiga orang (sopan). ' + E('B3'),
         'Angka harus sebelum penggolong. ' + E('B3'),
         '位 sudah penggolong; tidak ditambah 个. ' + E('B3'),
         'Subjek (我们) ditaruh di depan. ' + E('B3')],
        '位 = penggolong sopan untuk orang: 三位.')
    add('“Aku mau dua bakpao.” dalam bahasa Mandarin adalah …',
        [S('我 要 两 个 包子 。'), S('我 要 二 个 包子 。'), S('我 要 两 包子 个 。'), S('我 两 要 个 包子 。')],
        ['Benar. Sebelum penggolong, angka 2 dibaca {两:两}: 两个. ' + E('B1'),
         '二 tidak dipakai sebelum penggolong; pakai 两. ' + E('B1'),
         'Penggolong 个 harus sebelum benda 包子. ' + E('B1'),
         '要 harus sebelum angka. ' + E('A2')],
        '2 + penggolong = 两 (两个, 两杯); 二十, 二月 memakai 二.')
    add('“Kamu makan daging atau tidak?” (正反问句) dalam bahasa Mandarin adalah …',
        [S('你 吃 不 吃 肉 ？'), S('你 吃 肉 不 吃 ？'), S('你 不 吃 吃 肉 ？'), S('你 吃 不 肉 吃 ？')],
        ['Benar. Kata kerja + {不:不} + kata kerja yang sama, lalu benda. ' + E('C1'),
         'Pasangan 吃不吃 harus berdekatan sebelum benda. ' + E('C1'),
         'Urutan harus 吃 + 不 + 吃, bukan 不 + 吃 + 吃. ' + E('C1'),
         'Benda (肉) ditaruh sesudah 吃不吃. ' + E('C2')],
        'V + 不 + V + benda.')
    add('“Apakah hidangan ini enak?” (dengan pola V + 不 + V) dalam bahasa Mandarin adalah …',
        [S('这 个 菜 好吃 不 好吃 ？'), S('这 个 菜 好吃 不 好吃 吗 ？'), S('这 个 菜 不 好吃 好吃 ？'), S('这 个 菜 好吃 好吃 不 ？')],
        ['Benar. Kata sifat + {不:不} + kata sifat yang sama: 好吃不好吃. ' + E('C3'),
         'Pola V不V tidak memakai 吗 di akhir. ' + E('C5'),
         'Urutan harus 好吃 + 不 + 好吃. ' + E('C3'),
         '不 harus di tengah pasangan kata sifat. ' + E('C3')],
        'V不V tidak memakai 吗.')
    add('“Aku paling suka ikan.” dalam bahasa Mandarin adalah …',
        [S('我 最 喜欢 吃 鱼 。'), S('我 喜欢 最 吃 鱼 。'), S('最 我 喜欢 吃 鱼 。'), S('我 喜欢 吃 鱼 最 。')],
        ['Benar. {最:最} sebelum 喜欢. ' + E('D1'),
         '最 harus sebelum kata kerja perasaan (喜欢). ' + E('D1'),
         'Subjek (我) harus di depan 最. ' + E('D2'),
         '最 tidak ditaruh di akhir kalimat. ' + E('D2')],
        '最 + kata sifat / kata kerja perasaan.')
    add('“Tolong beri saya segelas teh.” dalam bahasa Mandarin adalah …',
        [S('请 给 我 一 杯 茶 。'), S('请 给 一 杯 茶 我 。'), S('请 我 给 一 杯 茶 。'), S('给 请 我 一 杯 茶 。')],
        ['Benar. {请:请} + 给 + penerima (我) + benda (一杯茶). ' + E('E1'),
         'Penerima harus sebelum benda. ' + E('E1'),
         '给 harus sebelum penerima: 给我. ' + E('E2'),
         '请 harus di depan kalimat permintaan. ' + E('E1')],
        '请 + 给 + 我 + angka + penggolong + benda.')
    add('“Tolong bicara sedikit lebih pelan.” dalam bahasa Mandarin adalah …',
        [S('请 你 说 慢 一点儿 。'), S('请 你 说 一点儿 慢 。'), S('请 你 一点儿 说 慢 。'), S('请 说 你 慢 一点儿 。')],
        ['Benar. Kata sifat + {一点儿:一点儿}: 慢一点儿. ' + E('D4'),
         'Kata sifat (慢) dulu, baru 一点儿. ' + E('D4'),
         '一点儿 harus menempel di belakang 慢, bukan sebelum 说. ' + E('D4'),
         'Subjek (你) harus sebelum 说. ' + E('D4')],
        'kata sifat + 一点儿 = sedikit lebih ….')
    add('“Aku masih mau satu hidangan lagi.” dalam bahasa Mandarin adalah …',
        [S('我 还 要 一 个 菜 。'), S('我 要 还 一 个 菜 。'), S('我 还 一 个 要 菜 。'), S('还 我 要 一 个 菜 。')],
        ['Benar. {还:还} sebelum 要. ' + E('E4'),
         '还 harus sebelum kata kerja 要. ' + E('E4'),
         'Angka dan penggolong harus sesudah 要. ' + E('E4'),
         'Subjek (我) harus di depan 还. ' + E('E5')],
        '还 + 要 = masih mau (tambahan).')
    return dict(t='mcq', title='Pilihan ganda: 想/要, angka + penggolong, V不V, 最/就/一点儿, 请给我', instr='Pilih satu jawaban. Pembahasan muncul setelah menjawab.', qs=qs)


def fill_g():
    qs = []

    def add(q, ans, show, e, hint, tip): qs.append(dict(q=q, ans=ans, show=show, e=kw(e), hint=hint, tip=tip))
    add('我___吃面。 (ingin; satu huruf; hanzi atau pinyin)', ['xiang', '想'], 'xiǎng (想)', '{想:想} + kata kerja = ingin. ' + E('A1'), 'tanpa nada', '想 + kata kerja.')
    add('我___一个包子。 (mau/memesan; satu huruf; hanzi atau pinyin)', ['yao', '要'], 'yào (要)', '{要:要} + angka + penggolong + benda. ' + E('A2'), 'tanpa nada', '要 + benda = memesan.')
    add('这杯咖啡二十___。 (yuan, lisan; satu huruf; hanzi atau pinyin)', ['kuai', '块'], 'kuài (块)', '二十{块:块} = 20 yuan. ' + E('B4'), 'tanpa nada', '块 (lisan) = 元 (tulis).')
    add('我们三___。 (penggolong sopan untuk orang; satu huruf; hanzi atau pinyin)', ['wei', '位'], 'wèi (位)', '三{位:位} = tiga orang. ' + E('B3'), 'tanpa nada', '位 = penggolong sopan untuk orang.')
    add('我要___个包子。 (dua, sebelum penggolong; satu huruf; hanzi atau pinyin)', ['liang', '两'], 'liǎng (两)', '{两:两}个包子. ' + E('B1'), 'tanpa nada', '2 + penggolong = 两.')
    add('你吃___吃肉？ (tulis satu huruf: “atau tidak”; hanzi atau pinyin)', ['bu', '不'], 'bù (不)', '吃{不:不}吃 = makan atau tidak. ' + E('C1'), 'tanpa nada', 'V + 不 + V.')
    add('我___喜欢吃鱼。 (paling; satu huruf; hanzi atau pinyin)', ['zui', '最'], 'zuì (最)', '{最:最} + 喜欢. ' + E('D1'), 'tanpa nada', '最 = paling.')
    add('请___我一杯茶。 (beri; satu huruf; hanzi atau pinyin)', ['gei', '给'], 'gěi (给)', '请{给:给}我一杯茶. ' + E('E1'), 'tanpa nada', '给 + penerima + benda.')
    add('你___要什么？ (masih; satu huruf; hanzi atau pinyin)', ['hai', '还'], 'hái (还)', '{还:还} + 要 = masih mau. ' + E('E5'), 'tanpa nada', '还 sebelum 要.')
    return dict(t='fill', title='Isian', instr='Ketik jawaban lalu tekan Periksa. Pinyin tanpa nada diterima.', qs=qs)


def writing():
    m = S('中午 ， 我 和 朋友 去 饭馆 吃 午饭 。 我 想 吃 面 ， 朋友 想 吃 包子 。 我们 要 一 个 面 ， 两 个 包子 ， 还 要 两 杯 茶 。 这 个 饭馆 的 菜 很 好吃 ！')
    tr = '{中午:Siang hari}, {我:aku} {和:dengan} {朋友:teman} {去:pergi ke} {饭馆:restoran} {吃:makan} {午饭:makan siang}. {我:Aku} {想:ingin} {吃:makan} {面:mi}, {朋友:temanku} {想:ingin} {吃:makan} {包子:bakpao}. {我们:Kami} {要:memesan} satu {面:mi}, {两:dua} {个:buah} {包子:bakpao}, {还:dan juga} {要:mau} {两:dua} {杯:gelas} {茶:teh}. {菜:Hidangan} {这:di} restoran ini {很:sangat} {好吃:enak}!'
    prompt = ('Ceritakan kamu makan di restoran. Tulis 3 sampai 6 kalimat sederhana: (1) kapan dan dengan siapa kamu pergi ke restoran (我和……去饭馆), (2) apa yang kamu ingin makan atau minum (我想吃……, 我想喝……), (3) apa yang kamu pesan dengan jumlahnya (我们要两个……, 一杯……), dan bila bisa (4) pendapatmu tentang makanannya (很好吃, 最喜欢……). '
              'Pakai kata hari ini bila bisa (饭馆, 午饭, 包子, 位, 咖啡, 奶茶, 绿茶, 鱼, 肉, 面, 最, 就, 慢, 不好意思, 洗手间) dan kata lama (想, 要, 吃, 喝, 菜, 好吃, 多少, 还, 和).')
    copy = ('Tingkat: HSK 1 (Mandarin, Fase 1)\nKelas: Grammar+Writing 38, Kamis 24 Desember 2026\nSoal: ' + prompt + '\n\nJawaban saya:\n{{ANSWER}}\n\n'
            'Tolong koreksi jawaban saya: tunjukkan setiap kesalahan beserta alasannya, tuliskan versi perbaikannya (hanzi plus pinyin), beri skor per kriteria (isi, pola, kosakata, hanzi dan tanda baca), dan beri 3 catatan prioritas untuk latihan berikutnya.')
    return dict(t='writing', title='Writing: makan di restoran', level='HSK 1: 3 sampai 6 kalimat sederhana', prompt=prompt, placeholder='Contoh awal: 中午，我和朋友去饭馆吃午饭。',
        checks=[dict(label='3 sampai 6 kalimat', kind='sent', min=3, max=6),
                dict(label='Menyebut restoran atau makan (饭馆, 午饭, atau 吃)', kind='re', re='饭馆|午饭|吃'),
                dict(label='Memakai 想 atau 要 untuk keinginan atau pesanan', kind='re', re='想|要'),
                dict(label='Menyebut jumlah (个, 杯, 位, atau 两)', kind='re', re='个|杯|位|两'),
                dict(label='Menyebut makanan atau minuman (面, 鱼, 肉, 包子, 茶, 咖啡, 奶茶, 菜, 米饭, atau 水)', kind='re', re='面|鱼|肉|包子|茶|咖啡|奶茶|菜|米饭|水'),
                dict(label='Memakai 很, 最, 好吃, 还, 就, atau 不', kind='re', re='很|最|好吃|还|就|不'),
                dict(label='Berakhir dengan tanda baca (。！？)', kind='end')],
        model=m.glyph() + '<br><span class="ir" lang="id">' + m.tr(tr) + '</span><br><span class="ir">' + m.py + '</span>',
        rubric=['Isi (2 poin): kapan dan dengan siapa, apa yang diinginkan, apa yang dipesan beserta jumlahnya, dan (bila bisa) pendapat tentang makanan.',
                'Pola (2 poin): 想 + kata kerja; 要 + angka + penggolong + benda; angka + penggolong (两个, 一杯); 2 sebelum penggolong = 两; 还/再 sebelum kata kerja; bila bertanya, V不V atau 吗.',
                'Kosakata (1 poin): memakai kata dari kelas hari ini (饭馆, 午饭, 包子, 位, 咖啡, 奶茶, 绿茶, 鱼, 肉, 面, 最, 就, 慢, 不好意思, 洗手间).'],
        copy=copy)


# ---------- 5 soal: buat kalimat dari vocab hari ini ----------
KAL = [
 dict(hz='饭馆', py='fàn guǎn', ar='restoran', cls='kata benda (HSK 2, baru)', ctx='Katakan kamu pergi ke restoran bersama seseorang untuk makan siang atau makan malam.', re='饭馆', minc=7,
      model=S('我 和 朋友 去 饭馆 吃 午饭 。'), tr='{我:Aku} {和:dengan} {朋友:teman} {去:pergi ke} {饭馆:restoran} {吃:makan} {午饭:makan siang}.',
      note='去 + 饭馆 + kata kerja: pergi ke restoran untuk makan. 和 + orang + 一起 atau langsung 我和朋友去…', err='我 去 吃 午饭 饭馆 (tempat sebelum kata kerja kedua: 我去饭馆吃午饭).'),
 dict(hz='咖啡', py='kā fēi', ar='kopi', cls='kata benda (HSK 2, baru)', ctx='Pesan kopi kepada pelayan dengan sopan (satu gelas).', re='咖啡', minc=7,
      model=S('请 给 我 一 杯 咖啡 。'), tr='{请:Tolong} {给:beri} {我:aku} {一:satu} {杯:gelas} {咖啡:kopi}.',
      note='请 + 给 + 我 + angka + 杯 + benda. 杯 adalah penggolong pinjaman untuk minuman.', err='请 给 一 咖啡 杯 我 (urutan: 请给我一杯咖啡).'),
 dict(hz='最', py='zuì', ar='paling', cls='kata keterangan (HSK 2, baru)', ctx='Katakan makanan atau minuman yang paling kamu suka.', re='最', minc=7,
      model=S('我 最 喜欢 喝 奶茶 。'), tr='{我:Aku} {最:paling} {喜欢:suka} {喝:minum} {奶茶:teh susu}.',
      note='最 ditaruh sebelum kata kerja perasaan atau kata sifat: 最喜欢, 最好吃.', err='我 喜欢 最 喝 奶茶 (最 sebelum 喜欢: 我最喜欢喝奶茶).'),
 dict(hz='慢', py='màn', ar='pelan; lambat', cls='kata sifat (HSK 2, baru)', ctx='Minta pelayan atau temanmu berbicara lebih pelan.', re='慢', minc=6,
      model=S('请 你 说 慢 一点儿 。'), tr='{请:Tolong} {你:kamu} {说:bicara} {慢:lebih pelan} {一点儿:sedikit}.',
      note='kata sifat + 一点儿 = sedikit lebih …: 慢一点儿. 请 membuat permintaan sopan.', err='请 你 说 一点儿 慢 (kata sifat dulu: 慢一点儿).'),
 dict(hz='不好意思', py='bù hǎo yì si', ar='permisi; maaf', cls='ungkapan (HSK 2, baru)', ctx='Panggil pelayan dengan sopan, lalu minta satu gelas air lagi.', re='不好意思', minc=9,
      model=S('不好意思 ， 请 再 给 我 一 杯 水 。'), tr='{不好意思:Permisi}, {请:tolong} {再:lagi} {给:beri} {我:aku} {一:satu} {杯:gelas} {水:air}.',
      note='不好意思 memanggil dengan sopan, lalu 请再给我 + jumlah + benda.', err='请 不好意思 再 给 我 水 (不好意思 di awal sebagai sapaan: 不好意思，请再给我一杯水).'),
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
    allowed = ''.join(sorted(set(''.join(H1) + '饭馆午包子位咖啡奶茶绿鱼肉面最就慢不好意思洗手间杯')))
    head = ('Tingkat: HSK 1 (Mandarin, Fase 1)\nKelas: Grammar+Writing 38, Kamis 24 Desember 2026 (tema Di Restoran: Memesan Makanan)\n'
            'Latihan: buat SATU kalimat HSK 1 dalam bahasa Mandarin untuk tiap kata vocab hari ini (boleh memakai pola grammar hari ini).\n')
    tail = ('\nTolong koreksi tiap kalimat saya: tunjukkan kesalahan beserta alasannya, tuliskan versi perbaikannya (hanzi plus pinyin), beri skor per kriteria (kata target dipakai dengan tepat, pola/urutan kata, kosakata HSK 1, hanzi dan tanda baca), '
            'lalu beri 3 catatan prioritas untuk latihan berikutnya.')
    return dict(t='kalimat', title='Buat kalimat dari vocab hari ini', level='HSK 1: 5 kalimat, satu kata per soal',
                intro='Tulis SATU kalimat bahasa Mandarin yang memakai kata target di tiap soal. Boleh juga memakai pola grammar hari ini (想/要, angka + penggolong, V不V, 最/就/一点儿, 请给我, 还要). Cek mandiri hanya berupa centang per kriteria karena kalimat bebas tidak bisa dinilai benar/salah mutlak; hasil lengkapnya dikoreksi Claude lewat tombol salin di bawah.',
                items=items, allowed=allowed, copy_head=head, copy_tail=tail)


def build():
    data = {'tabs': [{'id': 'pola', 'label': '1 · Pola', 'blocks': [{'t': 'html', 'html': pola()}]},
                     {'id': 'latihan', 'label': '2 · Latihan', 'blocks': [mcq_g(), fill_g()]},
                     {'id': 'writing', 'label': '3 · Writing', 'blocks': [writing()]},
                     {'id': 'kalimat', 'label': '4 · Kalimat Vocab', 'blocks': [kalimat()]}]}
    shell = ROOT + '/grammar-writing-8/2026-12/grammar-writing-8_kamis_3_12_2026.html'
    sub = 'Fase 1, Kamis 24 Desember 2026. Pola utama 想 vs 要, angka + penggolong (个, 杯, 位) + 块, dan pertanyaan V + 不 + V; pola pendukung 最 / 就 / 一点儿, 请 + 给 我 + benda, dan 还 + 要. Tema Di Restoran: Memesan Makanan, sama dengan Listening 39 dan Vocab 38. Latihan, tugas Writing, lalu 5 soal membuat kalimat dari vocab hari ini.'
    how = ['Baca tab Pola dulu. Ada bentuk Formal dan Sehari-hari.', 'Kerjakan Latihan (pilihan ganda dan isian). Jawaban salah dibahas lengkap.', 'Tulis di tab Writing dan tab Kalimat Vocab, cek mandiri, lalu salin untuk dikoreksi Claude di Project khusus.']
    footer = ('Sumber/acuan: silabus HSK 3.0 (2025), butir grammar HSK 1 (repo krmanik/HSK-3.0, “HSK Grammar/HSK 1.txt”): 能愿动词 想、要; 名量词 个、位 dan 借用名量词 杯; 数词 二/两; 数量短语; 钱数表示法; 疑问代词 什么、几、多少; 正反问句; 双宾语句1; 祈使句; 关联副词 还1; 频率副词 再1. '
              'Pola 最 dan 就 adalah pola tambahan HSK 2 (ditandai). Ide topik perbandingan dari halaman indeks grammar Mandarin Bean (想 vs 要, 两 vs 二, pertanyaan V不V); penjelasan dan contoh ditulis sendiri. Kata yang dipakai dari kosakata HSK 1, Vocab 38 (kata baru HSK 2: 饭馆, 位, 咖啡, 奶茶, 绿茶, 鱼, 肉, 面, 最, 就, 慢, 不好意思, 洗手间), dan kelas sebelumnya. Kelas dibuat dengan bantuan Claude.')
    T = 'Di Restoran: 想/要, angka + penggolong, V不V, 最/就'
    shell_data_page(shell, OUT, 'Grammar+Writing 38 · Mandarin HSK 1 · ' + T, 'Grammar+Writing 38: Mandarin HSK 1 · ' + T, sub, how, footer, data)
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
