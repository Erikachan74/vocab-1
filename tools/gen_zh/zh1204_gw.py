import sys, os, re
sys.path.insert(0, os.path.dirname(__file__))
import zhlib
from zhlib import *
from zh1204_s import *
ROOT = '/home/claude/vocab-1'
OUT = ROOT + '/grammar-writing-10/2026-12/grammar-writing-10_jumat_4_12_2026.html'
zhlib.LEX.update({'几个':'jǐ gè','不太':'bú tài','没':'méi'})


def art(heads, mean, exs, note):
    e = ''.join('<div class="exl"><div class="zhq">%s</div><div class="gloss" lang="id">%s</div></div>' % (s.glyph(), s.tr(t)) for s, t in exs)
    return '<article class="gp"><h4 class="gph">%s</h4><p class="mean" lang="id">%s</p><div class="exs">%s</div><p class="note" lang="id">%s</p></article>' % (head_glyphs(heads), mean, e, note)


def pola():
    a1 = art([S('苹果 多少 钱 ？'), S('两 块 五')],
        'Pola utama: tanya dan sebut harga (钱数表示法). Tanya: benda + 多少 + 钱？ Jawab: angka + 块 (+ angka kecil). Harga per satuan: benda/penggolong + harga, mis. 一个两块五. Tidak ada kata kerja: 是 tidak dipakai di sini. Angka sesudah 块 = pecahan (两块五 = 2,5 yuan; 三块五 = 3,5 yuan). Tulisan resmi memakai 元 (五元).',
        [(S('苹果 一|yí 个 多少 钱 ？'), '{苹果:Apel} {一:satu} {个:buah} {多少:berapa} {钱:harganya}?'), (S('两 块 五 一|yí 个 。'), '{两:Dua} {块:kuai} {五:lima} {一:satu} {个:buah}. (2,5 yuan per buah)'), (S('十 块 钱 。'), '{十:Sepuluh} {块:kuai} {钱:uang}. (10 yuan)')],
        'Formal: ' + S('请问 ， 这个 苹果 多少 钱 ？').glyph() + ' (Qǐng wèn, zhè ge píng guǒ duō shao qián?) Jawab tulis: ' + S('五 元').glyph() + ' (wǔ yuán). Sehari-hari: ' + S('一|yí 个 多少 钱 ？').glyph() + ' (Yí gè duō shao qián?) Jawab lisan: ' + S('五 块').glyph() + ' (wǔ kuài). Salah umum: 钱多少 / 多少个钱.')
    a2 = art([S('两 个 苹果'), S('几 个')],
        'Pola pendukung 1: angka + penggolong + benda (数量短语). Untuk benda dipakai 个; untuk uang dipakai 块/元. “Dua” di depan 个 dan 块 memakai 两 (liǎng), sedangkan 二 dipakai dalam deretan angka (二十, 十二, nomor). Tanya jumlah: 几个？ (jumlah kecil). Kata benda tidak berubah untuk jamak.',
        [(S('我 买 三 个 水果 。'), '{我:Aku} {买:membeli} {三:tiga} {个:buah} {水果:buah-buahan}.'), (S('他 要 两 个 苹果 。'), '{他:Dia} {要:mau} {两:dua} {个:buah} {苹果:apel}.'), (S('你 要 几 个 ？'), '{你:Kamu} {要:mau} {几:berapa} {个:buah}?')],
        'Formal: ' + S('请问 ， 您 要 几 个 ？').glyph() + ' (Qǐng wèn, nín yào jǐ gè?) Sehari-hari: ' + S('要 几 个 ？').glyph() + ' (Yào jǐ gè?). Salah umum: 二个 (seharusnya 两个), 二块 (seharusnya 两块).')
    a3 = art([S('太 贵 了'), S('不|bú 太 贵')],
        'Pola pendukung 2: menilai dengan kata sifat tanpa 是. 太 + sifat + 了 = terlalu (keluhan atau seruan); 很 + sifat = sangat/cukup; 不 + sifat = tidak (不 jadi bú sebelum nada 4: bú guì); 不太 + sifat = tidak terlalu. Untuk 有 dipakai 没 (没有), bukan 不: 我没有钱.',
        [(S('这个 太 便宜 了 ！'), '{这个:Ini} {太:terlalu} {便宜:murah}!'), (S('苹果 不|bú 太 贵 。'), '{苹果:Apel} {不:tidak} {太:terlalu} {贵:mahal}.'), (S('我 没有 钱 。'), '{我:Aku} {没有:tidak punya} {钱:uang}.')],
        'Formal: ' + S('这个 苹果 很 贵 。').glyph() + ' (Zhè ge píng guǒ hěn guì.) Sehari-hari: ' + S('太 贵 了 ！').glyph() + ' (Tài guì le!). Salah umum: 不有钱 (seharusnya 没有钱), 太贵 tanpa 了 sebagai seruan.')
    return ('<h3 lang="id">Pola utama: harga dan jumlah (钱数表示法)</h3><p class="instr" lang="id">Tema sama dengan Listening 11 dan Vocab 10 hari ini. Butir resmi HSK 1 (silabus 2025): 钱数表示法; kata satuan 块/元 dan penggolong 个; kata tanya 多少 dan 几; 程度副词 太 dan 很; 否定副词 不 dan 没(有). Beda dengan bahasa Indonesia: penggolong wajib antara angka dan benda (三个苹果), dan kata sifat langsung jadi predikat (苹果很贵, tanpa “adalah”).</p>'
            '<div class="exs" style="gap:12px">' + a1 + a2 + a3 + '</div>')


def mcq_g():
    qs = []
    def add(q, opts, ans, why, tip): qs.append(dict(q=q, opts=opts, ans=ans, why=[kw(w) for w in why], tip=tip))
    o = [S('多少 钱 这个 苹果 ？'), S('这个 苹果 多少 钱 ？'), S('这个 苹果 多少 个 钱 ？'), S('这个 苹果 几 钱 ？')]
    add('Kalimat yang benar untuk “Berapa harga apel ini?”', [x.glyph() for x in o], 1,
        ['Urutan salah: kata tanya 多少 tetap di tempat jawaban (sesudah benda), bukan di depan. ' + ex(S('这个 多少 钱 ？'), '{这个:Ini} {多少:berapa} {钱:harganya}?'),
         'Benar. Benda + {多少:多少} + {钱:钱}. ' + ex(S('这个 苹果 多少 钱 ？'), '{这个:Apel} {苹果:ini} {多少:berapa} {钱:harganya}?'),
         'Penggolong 个 tidak dipakai di antara 多少 dan 钱. ' + ex(S('苹果 一|yí 个 多少 钱 ？'), '{苹果:Apel} {一:satu} {个:buah} {多少:berapa} {钱:harganya}?'),
         '几 dipakai untuk jumlah kecil (几个), dan 几钱 bukan cara menanyakan harga. ' + ex(S('你 要 几 个 ？'), 'Kamu {要:mau} {几:berapa} {个:buah}?')],
        'Tanya harga: 多少钱？. Tanya jumlah kecil: 几个？.')
    o = [S('二 块 五'), S('两 块 五'), S('两 五 块'), S('五 块 两')]
    add('Cara lisan standar untuk “2,5 yuan” adalah …', [x.glyph() for x in o], 1,
        ['二块五 tidak standar: di depan 块 “dua” memakai 两. ' + ex(S('两 块 。'), '{两:Dua} {块:kuai}.'),
         'Benar. 两 + 块 + 五: dua kuai lima (2,5 yuan). ' + ex(S('两 块 五 。'), '{两:Dua} {块:kuai} {五:lima}.'),
         'Satuan harus langsung sesudah angka bulat: 两块五, bukan 两五块. ' + ex(S('三 块 五 。'), '{三:Tiga} {块:kuai} {五:lima}.'),
         'Urutan terbalik: 五块两 = 5,2 yuan, bukan 2,5. ' + ex(S('五 块 。'), '{五:Lima} {块:kuai}.')],
        'Dua di depan 块/个 = 两. Dua dalam 二十 atau 十二 = 二.')
    o = [S('二 个'), S('两 个'), S('两 块'), S('二 块')]
    add('我要___苹果。 (“Aku mau dua buah apel.”)', [x.glyph() for x in o], 1,
        ['二个 tidak standar: pakai 两个. ' + ex(S('我 买 两 个 苹果 。'), '{我:Aku} {买:membeli} {两:dua} {个:buah} {苹果:apel}.'),
         'Benar. 两 + 个 + benda. ' + ex(S('他 要 两 个 苹果 。'), '{他:Dia} {要:mau} {两:dua} {个:buah} {苹果:apel}.'),
         '两块 = dua kuai (uang), bukan dua buah. ' + ex(S('两 块 钱 。'), '{两:Dua} {块:kuai} {钱:uang}.'),
         '二块 salah dua kali: satuan uang dan bentuk “二”. ' + ex(S('两 块 钱 。'), '{两:Dua} {块:kuai} {钱:uang}.')],
        'Benda → 个; uang → 块/元. Lalu “dua” → 两.')
    o = [S('不|bú 太 贵 。'), S('太 不|bú 贵 。'), S('不|bú 贵 太 。'), S('没 太 贵 。')]
    add('“Tidak terlalu mahal” dalam bahasa Mandarin adalah …', [x.glyph() for x in o], 0,
        ['Benar. 不太 + sifat = tidak terlalu …. ' + ex(S('苹果 不|bú 太 贵 。'), '{苹果:Apel} {不:tidak} {太:terlalu} {贵:mahal}.'),
         'Urutan salah: 不 harus mendahului 太 (不太), bukan sesudahnya. ' + ex(S('这个 太 便宜 了 。'), '{这个:Ini} {太:terlalu} {便宜:murah}.'),
         'Kata sifat tidak boleh di depan 太; pola tetap 不太 + sifat. ' + ex(S('这个 不|bú 太 便宜 。'), '{这个:Ini} {不:tidak} {太:terlalu} {便宜:murah}.'),
         '没 menegasikan 有 atau peristiwa lampau, bukan kata sifat. ' + ex(S('我 没有 钱 。'), '{我:Aku} {没有:tidak punya} {钱:uang}.')],
        '不 untuk sifat dan kebiasaan; 没(有) untuk “tidak punya” dan peristiwa lampau.')
    o = [S('十 块'), S('七 块'), S('五 块'), S('两 块')]
    add('小红买五个苹果，一个两块。Berapa uang yang harus ia bayar?', [x.glyph() for x in o], 0,
        ['Benar. 5 × 2 = 10: 十块. ' + ex(S('五 个 两 块 ， 十 块 。'), '{五:Lima} {个:buah} {两:dua} {块:kuai}, {十:sepuluh} {块:kuai}.'),
         '七块 = 7 yuan; itu hasil 2 + 5 (menjumlah), bukan 5 × 2. ' + ex(S('七 块 。'), '{七:Tujuh} {块:kuai}.'),
         '五块 = 5 yuan; 五 adalah jumlah buah, bukan uang. ' + ex(S('五 个 苹果 。'), '{五:Lima} {个:buah} {苹果:apel}.'),
         '两块 = harga satu buah, belum dikali jumlahnya. ' + ex(S('一|yí 个 两 块 。'), '{一:Satu} {个:buah} {两:dua} {块:kuai}.')],
        'Harga satuan × jumlah = total. Baca angka lalu satuannya.')
    o = [S('多少 钱 ？'), S('请问 ， 这个 多少 钱 ？'), S('这个 钱 ？'), S('多少 个 ？')]
    add('Kalimat yang paling sopan untuk menanyakan harga kepada penjual adalah …', [x.glyph() for x in o], 1,
        ['{多少:多少钱？} benar tetapi pendek sekali, tanpa sapaan; cocok untuk lisan akrab. ' + ex(S('这个 多少 钱 ？'), '{这个:Ini} {多少:berapa} {钱:harganya}?'),
         'Benar. {请问:请问} (permisi) di awal membuat pertanyaan sopan. ' + ex(S('请问 ， 这个 多少 钱 ？'), '{请问:Permisi}, {这个:ini} {多少:berapa} {钱:harganya}?'),
         '这个钱？ tidak lengkap: tidak ada kata tanya 多少. ' + ex(S('这个 多少 钱 ？'), '{这个:Ini} {多少:berapa} {钱:harganya}?'),
         '多少个？ menanyakan jumlah buah, bukan harga. ' + ex(S('你 要 几 个 ？'), 'Kamu {要:mau} {几:berapa} {个:buah}?')],
        'Sopan: 请问 + pertanyaan; tambahkan 您 untuk orang yang dihormati.')
    o = [S('我 不|bù 有 钱 。'), S('我 没有 钱 。'), S('我 不|bù 钱 。'), S('我 钱 没有 。')]
    add('“Aku tidak punya uang.” dalam bahasa Mandarin adalah …', [x.glyph() for x in o], 1,
        ['有 tidak dinegasikan dengan 不. Pakai 没有. ' + ex(S('我 没有 钱 。'), '{我:Aku} {没有:tidak punya} {钱:uang}.'),
         'Benar. 没有 menegasikan 有. ' + ex(S('我 没有 钱 。'), '{我:Aku} {没有:tidak punya} {钱:uang}.'),
         'Tanpa kata kerja 有 kalimat tidak lengkap. ' + ex(S('我 有 钱 。'), '{我:Aku} 有 {钱:uang}.'),
         'Urutan terbalik: subjek + 没有 + benda. ' + ex(S('他 没有 水果 。'), '{他:Dia} {没有:tidak punya} {水果:buah}.')],
        '有 → 没有; sifat/kata kerja lain → 不.')
    return dict(t='mcq', title='Pilihan ganda: harga, jumlah, dan penilaian', instr='Pilih satu jawaban. Pembahasan muncul setelah menjawab.', qs=qs)


def fill_g():
    qs = []
    def add(q, ans, show, e, tip): qs.append(dict(q=q, ans=ans, show=show, e=kw(e), hint='tanpa nada', tip=tip))
    add('一个苹果三块五，两个苹果___块。 (7; hanzi atau pinyin)', ['qi', '七'], 'qī (七)', '2 × 3,5 = 7. ' + ex(S('两 个 七 块 。'), '{两:Dua} {个:buah} {七:tujuh} {块:kuai}.'), 'Kalikan harga satuan dengan jumlah, lalu baca angkanya.')
    add('这个___贵了！ (terlalu; hanzi atau pinyin)', ['tai', '太'], 'tài (太)', 'Pola {太:太} + sifat + 了. ' + ex(S('太 贵 了 ！'), '{太:Terlalu} {贵:mahal}!'), '太 … 了 adalah satu pola: 太好了, 太贵了.')
    add('我___有钱。 (tidak punya; hanzi atau pinyin)', ['mei', '没'], 'méi (没)', '有 dinegasikan dengan 没: 没有. ' + ex(S('我 没有 钱 。'), '{我:Aku} {没有:tidak punya} {钱:uang}.'), '不 untuk sifat, 没 untuk 有.')
    add('我买___个苹果。 (dua; hanzi atau pinyin)', ['liang', '两'], 'liǎng (两)', 'Di depan 个 “dua” = {两:两}. ' + ex(S('我 买 两 个 苹果 。'), '{我:Aku} {买:membeli} {两:dua} {个:buah} {苹果:apel}.'), '两个, 两块; 二十, 十二.')
    add('请问，这个___钱？ (berapa; hanzi atau pinyin tanpa spasi)', ['duoshao', '多少'], 'duō shao (多少)', 'Tanya harga: {多少:多少} + {钱:钱}. ' + ex(S('请问 ， 这个 多少 钱 ？'), '{请问:Permisi}, {这个:ini} {多少:berapa} {钱:harganya}?'), '多少钱？')
    return dict(t='fill', title='Isian', instr='Ketik jawaban lalu tekan Periksa. Pinyin tanpa nada diterima.', qs=qs)


def writing():
    m = S('您好 ！ 我 要 买 三 个 苹果 。 苹果 多少 钱 ？ 两 块 一|yí 个 。 太 便宜 了 ！ 谢谢 。')
    tr = '{您好:Halo}! {我:Aku} {要:mau} {买:membeli} {三:tiga} {个:buah} {苹果:apel}. {苹果:Apel} {多少:berapa} {钱:harganya}? {两:Dua} {块:kuai} {一:satu} {个:buah}. {太:Terlalu} {便宜:murah}! {谢谢:Terima kasih}.'
    prompt = ('Kamu di toko buah. Tulis 3 sampai 6 kalimat sederhana: (1) sebut apa yang mau kamu beli dengan 我要买 + angka + 个 + buah (mis. 我要买三个苹果), (2) tanya harga dengan 多少钱, (3) beri komentar dengan 太……了 atau 很便宜/很贵, (4) ucapkan 谢谢, dan (5) akhiri dengan tanda baca (。！？). Pakai angka hanzi (一二三…), bukan angka Arab.')
    copy = ('Tingkat: HSK 1 (Mandarin, Fase 1)\nKelas: Grammar+Writing 10, Jumat 4 Desember 2026\nSoal: ' + prompt + '\n\nJawaban saya:\n{{ANSWER}}\n\n'
            'Tolong koreksi jawaban saya: tunjukkan setiap kesalahan beserta alasannya, tuliskan versi perbaikannya (hanzi plus pinyin), beri skor per kriteria (isi, pola, kosakata, hanzi dan tanda baca), dan beri 3 catatan prioritas untuk latihan berikutnya.')
    return dict(t='writing', title='Writing: di toko buah', level='HSK 1: 3 sampai 6 kalimat sederhana', prompt=prompt, placeholder='Contoh awal: 您好！我要买……',
        checks=[dict(label='3 sampai 6 kalimat', kind='sent', min=3, max=6),
                dict(label='Menyebut yang dibeli (买/要 + angka + 个)', kind='re', re='(买|要).*[一二两三四五六七八九十]+个'),
                dict(label='Menanyakan harga (多少钱)', kind='re', re='多少.*钱'),
                dict(label='Ada penilaian (太……了, 很贵, 很便宜, atau 不贵)', kind='re', re='太.*了|很.*(贵|便宜)|不.{0,2}贵'),
                dict(label='Ada 谢谢', kind='re', re='谢谢'),
                dict(label='Berakhir dengan tanda baca (。！？)', kind='end')],
        model=m.glyph() + '<br><span class="ir" lang="id">' + m.tr(tr) + '</span><br><span class="ir">' + m.py + '</span>',
        rubric=['Isi (2 poin): menyebut benda yang dibeli dan jumlahnya, bertanya harga, memberi komentar, dan berterima kasih.',
                'Pola (2 poin): angka + 个 + benda (两 bukan 二 di depan 个); 多少钱 untuk menanyakan harga; 太 + sifat + 了 atau 不太 + sifat; 没有 (bukan 不有).',
                'Kosakata (1 poin): memakai kata dari kelas hari ini (买, 要, 个, 两, 钱, 多少, 块, 贵, 便宜, 太, 苹果, 水果, 给).'],
        copy=copy)


def build():
    data = {'tabs': [{'id': 'pola', 'label': '1 · Pola', 'blocks': [{'t': 'html', 'html': pola()}]},
                     {'id': 'latihan', 'label': '2 · Latihan', 'blocks': [mcq_g(), fill_g()]},
                     {'id': 'writing', 'label': '3 · Writing', 'blocks': [writing()]}]}
    shell = ROOT + '/grammar-writing-8/2026-12/grammar-writing-8_kamis_3_12_2026.html'
    sub = 'Fase 1, Jumat 4 Desember 2026. Pola utama harga dan uang (多少钱, 块/元); pola pendukung angka + 个 + benda (两 vs 二) dan 太……了 / 不太 / 没有; tema sama dengan Listening 11. Latihan lalu tugas Writing.'
    how = ['Baca tab Pola dulu. Ada bentuk Formal dan Sehari-hari.', 'Kerjakan Latihan (pilihan ganda dan isian). Jawaban salah dibahas lengkap.', 'Tulis di tab Writing, cek mandiri, lalu salin untuk dikoreksi Claude di Project khusus.']
    footer = ('Sumber/acuan: silabus HSK 3.0 (2025), butir grammar HSK 1 (repo krmanik/HSK-3.0, “HSK Grammar/HSK 1.txt”): 钱数表示法, 量词 (个, 块, 元), 疑问代词 多少/几, 程度副词 太/很, 否定副词 不/没(有); '
              'ide pembahasan dari daftar topik Mandarin Bean (不 vs 没, 太……了). Kata yang dipakai hanya dari Listening 11, Vocab 10, dan kelas sebelumnya. Kelas dibuat dengan bantuan Claude.')
    shell_data_page(shell, OUT, 'Grammar+Writing 10 · Mandarin HSK 1 · Harga dan Jumlah', 'Grammar+Writing 10: Mandarin HSK 1 · Harga dan Jumlah', sub, how, footer, data)
    print('ok', OUT)


if __name__ == '__main__':
    os.makedirs(os.path.dirname(OUT), exist_ok=True); build()
