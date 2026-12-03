import sys, os, re
sys.path.insert(0, os.path.dirname(__file__))
import zhlib
from zhlib import *
from zh1204_s import *
ROOT = '/home/claude/vocab-1'
OUT = ROOT + '/vocab-10/2026-12/vocab-10_jumat_4_12_2026.html'
VD = {v[0]: v for v in V}


def gl(hz):
    return word(hz, VD[hz][1] if hz in VD else None).glyph()


def col(hz):
    return word(hz).toks[0]['col']


def cards():
    h = ''
    for hz, py, ar, cls, s, tr, note in V:
        c = col(hz)
        h += ('<div class="vc"><div class="vh">%s</div><div class="vb"><p><b><span class="hw w%d">%s</span></b> · <span lang="id" class="hw w%d">%s</span> <span class="ir" lang="id">(%s)</span></p>'
              '<p class="exl2">%s<br><span class="ir tr" lang="id">%s</span></p></div></div>') % (word(hz, py).glyph(), c, py, c, ar, cls, s.glyph(), s.tr(tr))
    return h


def form_table():
    rows = [
     (S('五 元'), 'wǔ yuán', 'Formal/tulis: harga di label, struk, tulisan', S('五 块'), 'wǔ kuài', 'Sehari-hari: saat bicara di toko'),
     (S('请问 ， 这个 多少 钱 ？'), 'Qǐng wèn, zhè ge duō shao qián?', 'Formal/sopan: bertanya pada penjual', S('这个 多少 钱 ？'), 'Zhè ge duō shao qián?', 'Sehari-hari: langsung tanya harga'),
     (S('谢谢 您 。'), 'Xiè xie nín.', 'Formal: terima kasih (hormat)', S('谢谢 ！'), 'Xiè xie!', 'Sehari-hari: terima kasih singkat'),
    ]
    r = ''.join('<tr><td>%s<br><span class="ir">%s</span><br><span class="ir" lang="id">%s</span></td><td>%s<br><span class="ir">%s</span><br><span class="ir" lang="id">%s</span></td></tr>' % (a.glyph(), ap, an, b.glyph(), bp, bn) for a, ap, an, b, bp, bn in rows)
    return '<h3 lang="id">Formal dan sehari-hari</h3><p class="instr" lang="id">Pasangan ungkapan untuk belanja: bentuk resmi dan ucapan santai.</p><div class="tw"><table><thead><tr><th>Formal</th><th>Sehari-hari</th></tr></thead><tbody>%s</tbody></table></div>' % r


def ex_for(hz):
    v = VD[hz]
    return ex(v[4], v[5])


def mean_q(target, ans_gloss, opts, ask='arti', correct_hz=None):
    """opts: daftar hanzi sumber (kata V). ask='arti': tanya arti target (opsi = arti). ask='hanzi': opsi = hanzi."""
    why = []
    for o in opts:
        v = VD[o]
        if ask == 'arti':
            if o == target: why.append('Benar. {%s:%s (%s)} = %s. %s' % (o, o, v[1], v[2], ex_for(o)))
            else: why.append('“%s” adalah {%s:%s (%s)}, bukan %s (%s). %s' % (v[2], o, o, v[1], target, VD[target][1], ex_for(o)))
        else:
            if o == target: why.append('Benar. {%s:%s (%s)} = %s. %s' % (o, o, v[1], v[2], ex_for(o)))
            else: why.append('{%s:%s (%s)} = %s, bukan “%s”. %s' % (o, o, v[1], v[2], ans_gloss, ex_for(o)))
    return [kw(w) for w in why]


def mcq_vocab():
    qs = []
    def add(q, opts, ans, why, tip):
        qs.append(dict(q=q, opts=opts, ans=ans, why=why, tip=tip))
    a = ['卖', '买', '给', '要']  # opsi arti: 买 benar di indeks 1 -> susun
    # 1 arti 买
    o = ['买', '卖', '给', '要']
    add('Apa arti %s (mǎi)?' % gl('买'), [VD[x][2] for x in o], 0, mean_q('买', None, o), 'Ingat: 买 (mǎi, nada 3) = membeli, 卖 (mài, nada 4) = menjual. Nadanya yang membedakan.')
    o = ['便宜', '贵', '太', '钱']
    add('Apa arti %s (guì)?' % gl('贵'), [VD[x][2] for x in o], 1, mean_q('贵', None, o), '贵 = mahal; lawannya 便宜 (murah). 太 = “terlalu”, bukan sifat.')
    o = ['买', '给', '卖', '要']
    add('Kata untuk “menjual” adalah …', [gl(x) for x in o], 2, mean_q('卖', 'menjual', o, ask='hanzi'), 'Pasangan lawan: 买 (membeli) – 卖 (menjual).')
    o = ['块', '元', '钱', '个']
    why = mean_q('钱', 'uang', o, ask='hanzi')
    add('Kata benda untuk “uang” adalah …', [gl(x) for x in o], 2, why, '钱 = uang (kata benda umum); 块 dan 元 adalah satuan hitung, dipasang di belakang angka.')
    # 5 penggolong
    s_ge = S('我 吃 两 个 苹果 。'); s_kuai = S('五 块 钱 。'); s_yuan = S('十 元 。'); s_liang = S('我 买 两 个 苹果 。')
    why = [kw('Benar. {个:个 (gè)} adalah penggolong umum untuk benda: angka + 个 + benda. ' + ex(s_ge, '{我:Aku} {吃:makan} {两:dua} {个:buah} {苹果:apel}.')),
           kw('{块:块 (kuài)} adalah satuan uang, bukan penggolong untuk apel. ' + ex(s_kuai, '{五:Lima} {块:kuai} {钱:uang}.')),
           kw('{元:元 (yuán)} adalah satuan uang (tulisan), bukan penggolong untuk apel. ' + ex(s_yuan, '{十:Sepuluh} {元:yuan}.')),
           kw('{两:两 (liǎng)} berarti “dua” (bilangan). Setelah angka 三 tidak boleh ada bilangan lagi; yang dibutuhkan penggolong. ' + ex(s_liang, '{我:Aku} {买:membeli} {两:dua} {个:buah} {苹果:apel}.'))]
    add('我要三___苹果。 (“Aku mau tiga buah apel.”)', [gl(x) for x in ['个', '块', '元', '两']], 0, why, 'Pola: 要/买 + angka + 个 + benda. Uang memakai 块/元, benda memakai 个.')
    # 6 urutan 太…了
    sp = [S('贵 太 了 ！'), S('太 贵 了 ！'), S('太 了 贵 ！'), S('了 太 贵 ！')]
    ex_ok = S('太 好 了 ！')
    why = [kw('Urutan salah: 贵 tidak boleh di depan 太. Pola tetap {太:太} + kata sifat + 了. ' + ex(ex_ok, '{好:Bagus} {太:sekali}!')),
           kw('Benar. Pola {太:太} + kata sifat + 了 = “terlalu …!”. ' + ex(S('太 贵 了 ！'), '{太:Terlalu} {贵:mahal}!')),
           kw('Urutan salah: 了 harus di akhir, setelah kata sifat. Pola {太:太} + sifat + 了. ' + ex(ex_ok, '{好:Bagus} {太:sekali}!')),
           kw('Urutan salah: 了 tidak boleh di depan. Pola {太:太} + sifat + 了. ' + ex(ex_ok, '{好:Bagus} {太:sekali}!'))]
    add('Kalimat yang benar untuk “Terlalu mahal!” adalah …', [s.glyph() for s in sp], 1, why, '太 + kata sifat + 了: 太贵了, 太好了, 太大了.')
    # 7 tiga yuan lisan
    s1, s2, s3, s4 = S('三 元'), S('三 块'), S('三 钱'), S('三 个')
    why = [kw('{元:三元 (sān yuán)} benar sebagai bentuk TULIS/formal, tetapi bukan yang paling lazim diucapkan di toko. ' + ex(S('这个 三 元 。'), '{这个:Ini} {三:tiga} {元:yuan}.')),
           kw('Benar. Saat bicara orang memakai {块:块 (kuài)}: 三块 = tiga yuan. ' + ex(S('这个 三 块 。'), '{这个:Ini} {三:tiga} {块:kuai}.')),
           kw('三钱 bukan cara menyebut harga: {钱:钱 (qián)} adalah kata “uang”, bukan satuan di belakang angka. Contoh yang benar: 三块钱 (sān kuài qián) = tiga yuan.'),
           kw('{个:三个 (sān gè)} = tiga buah (benda), bukan uang. ' + ex(S('三 个 苹果 。'), '{三:Tiga} {个:buah} {苹果:apel}.'))]
    add('“Tiga yuan” yang paling lazim diucapkan dalam percakapan sehari-hari adalah …', [s.glyph() for s in (s1, s2, s3, s4)], 1, why, 'Lisan: 块. Tulisan dan label resmi: 元.')
    # 8 memberi
    o = ['买', '卖', '给', '要']
    add('我___你五块钱。 (“Aku memberimu lima kuai.”)', [gl(x) for x in o], 2, mean_q('给', 'memberi', o, ask='hanzi'), '给 + orang + benda: 给你五块钱 (memberimu lima kuai). Pola kalimat ganda objek.')
    # 9 lawan kata
    o = ['便宜', '太', '钱', '多少']
    add('Lawan kata (antonim) 贵 adalah …', [gl(x) for x in o], 0, [kw(w) for w in [
        'Benar. {便宜:便宜 (pián yi)} = murah, lawan 贵 (mahal). ' + ex_for('便宜'),
        '{太:太 (tài)} = terlalu; ini kata keterangan, bukan sifat berlawanan. ' + ex_for('太'),
        '{钱:钱 (qián)} = uang; ini kata benda, bukan lawan 贵. ' + ex_for('钱'),
        '{多少:多少 (duō shao)} = berapa; kata tanya, bukan lawan 贵. ' + ex_for('多少')]], 'Pasangan lawan: 贵 – 便宜, 买 – 卖, 大 – 小.')
    return dict(t='mcq', title='Pilihan ganda: kosakata belanja', instr='Pilih satu jawaban. Pembahasan muncul setelah menjawab.', qs=qs)


def fills():
    qs = []
    def add(q, ans, show, e, hint, tip):
        qs.append(dict(q=q, ans=ans, show=show, e=kw(e), hint=hint, tip=tip))
    add('我___苹果。 (membeli; pinyin tanpa nada atau hanzi)', ['mai', '买'], 'mǎi (买)', '“Membeli” = {买:买}. ' + ex(S('我 买 一|yí 个 苹果 。'), '{我:Aku} {买:membeli} {一:satu} {个:buah} {苹果:apel}.'), 'tanpa nada', '买 (mǎi, nada 3) = membeli; jangan tertukar dengan 卖 (menjual).')
    add('这个太___了！ (mahal)', ['gui', '贵'], 'guì (贵)', '太 + sifat + 了: “mahal” = {贵:贵}. ' + ex(S('这个 太 贵 了 。'), '{这个:Ini} {太:terlalu} {贵:mahal}.'), 'tanpa nada', '贵 = mahal, 便宜 = murah.')
    add('三___五。 (satuan uang lisan; pinyin tanpa nada atau hanzi)', ['kuai', '块'], 'kuài (块)', 'Harga lisan: angka + {块:块} + angka kecil. ' + ex(S('三 块 五 。'), '{三:Tiga} {块:kuai} {五:lima} (3,5 yuan).'), 'tanpa nada', '块 (lisan) dan 元 (tulisan) sama-sama “yuan”.')
    add('我要___个苹果。 (dua; hanzi atau pinyin)', ['liang', '两'], 'liǎng (两)', 'Di depan penggolong 个 “dua” memakai {两:两}, bukan 二. ' + ex(S('我 买 两 个 苹果 。'), '{我:Aku} {买:membeli} {两:dua} {个:buah} {苹果:apel}.'), 'tanpa nada', '两个, 两块; tetapi 二十, 十二 tetap memakai 二.')
    add('那个很___。 (murah; pinyin tanpa nada, spasi boleh)', ['pianyi', '便宜'], 'pián yi (便宜)', '“Murah” = {便宜:便宜}. ' + ex(S('那个 很 便宜 。'), '{那个:Yang itu} {很:sangat} {便宜:murah}.'), 'tanpa nada', '便宜 dibaca pián yi, suku kedua netral.')
    add('这个苹果___钱？ (berapa; pinyin tanpa nada atau hanzi)', ['duoshao', '多少'], 'duō shao (多少)', 'Tanya harga: {多少:多少} + {钱:钱}. ' + ex(S('这个 苹果 多少 钱 ？'), '{这个:Apel} {苹果:ini} {多少:berapa} {钱:harganya}?'), 'tanpa nada', '多少钱？ = berapa harganya? Jawab dengan angka + 块.')
    return dict(t='fill', title='Isian', instr='Ketik jawaban lalu tekan Periksa. Pinyin tanpa nada diterima.', qs=qs)


def fitur_table():
    rows = ''
    for n, (t, nar, exs, note) in enumerate(FITUR, 1):
        cells = ', '.join('<span class="hw w%d">%s %s</span>' % (col(e) if e in zhlib.FIX else 1, e, zhlib.LEX[e]) for e in exs)
        rows += '<tr><td>%s</td><td>%s</td><td lang="id">%s<br><audio controls preload="metadata" src="audio/v10-zh-fitur%d.mp3" style="width:100%%;margin-top:6px"></audio></td></tr>' % (t, cells, note, n)
    return ('<h3 lang="id">Nada dan bunyi yang perlu dijaga</h3><p class="instr" lang="id">Tiap baris punya audio contoh cara ngomongnya: dengarkan, lalu tirukan saat jeda.</p>'
            '<div class="tw"><table><thead><tr><th>Fitur</th><th>Contoh hari ini</th><th>Catatan</th></tr></thead><tbody>%s</tbody></table></div>'
            '<p class="instr" lang="id">Pasangan yang paling sering tertukar hari ini: 买 (mǎi) dan 卖 (mài), 贵 (guì) dan 块 (kuài), serta 太 (tài) dan 大 (dà). Latihan ada di bawah.</p>') % rows


def pron_blocks():
    items = [dict(w='Semua kata berurutan', m='listen and repeat penuh', n='Satu file: tiap kata, kalimat contohnya, lalu jeda untuk menirukan.', a='audio/v10-zh-semua.mp3')]
    for i, (hz, py, ar, cls, s, tr, note) in enumerate(V, 1):
        items.append(dict(w=word(hz, py).glyph(), m=ar, rd=[[hz, py, ar, col(hz)]], n=note, a='audio/v10-zh-w%02d.mp3' % i))
    b1 = dict(t='pron', title='Dengar lalu tirukan: 15 kata + 4 kata pendukung', instr='Setiap audio: kata, jeda, kalimat contoh, jeda untuk menirukan, lalu kata sekali lagi. Putar ulang sesukamu.', items=items)
    notes = ['买 rendah, 卖 turun tegas. Huruf hampir sama; nadanya yang membedakan arti.', 'Telapak tangan di depan mulut: 块 harus terasa hembusan napas, 贵 tidak.', '太 turun tegas dengan t berhembus; 大 juga nada 4 tetapi d tanpa hembusan.', '两 berakhir -ng dan nada 3 rendah; 二十 diawali èr (nada 4) lalu shí (nada 2).']
    pit = []
    for n, ((t, its), nt) in enumerate(zip(PAIRS, notes), 1):
        w = ''.join(it[3].glyph() for it in its)
        rd = []
        for hz, py, ar, s in its: rd.append([hz, py, ar, col(hz) if hz in zhlib.FIX else (col(hz[0]) if hz[0] in zhlib.FIX else 1)])
        pit.append(dict(w=w, m=t, rd=rd, n=nt + ' Tiap kata diikuti kalimat pendek.', a='audio/v10-zh-pair%d.mp3' % n))
    chk = ['Saya membedakan 买 mǎi (nada 3) dan 卖 mài (nada 4): 我买苹果 vs 他卖苹果.',
           'Saya membedakan 贵 guì (g tanpa hembusan) dan 块 kuài (k berhembus).',
           'Saya membaca 水果 sebagai shuí guǒ (nada 3 pertama naik) dan 苹果 dengan píng nada 2.',
           'Saya mengucap 便宜 dan 多少 dengan suku kata kedua netral (pendek dan ringan).',
           'Saya bisa mengucap 三块五, 两块, dan 太贵了 dengan lancar tanpa melihat teks.']
    b2 = dict(t='pron', title='Pasangan bunyi mirip', instr='Dengarkan perbedaannya, lalu tirukan.', items=pit, check=chk)
    return b1, b2


def pron_mcq():
    qs = []
    def add(q, opts, ans, why, tip): qs.append(dict(q=q, opts=opts, ans=ans, why=[kw(w) for w in why], tip=tip))
    add('Pinyin yang tepat untuk %s (membeli)?' % gl('买'), ['mǎi', 'mái', 'mài', 'māi'], 0,
        ['Benar. 买 ditulis mǎi: nada 3 (rendah). ' + ex(S('我 买 苹果 。'), '{我:Aku} {买:membeli} {苹果:apel}.'),
         'mái (nada 2) salah; 买 bernada 3, bukan naik. ' + ex(S('我 买 一|yí 个 苹果 。'), '{我:Aku} {买:membeli} {一:satu} {个:buah} {苹果:apel}.'),
         'mài (nada 4) adalah 卖 (menjual), bukan 买. ' + ex(S('他 卖 水果 。'), '{他:Dia} {卖:menjual} {水果:buah}.'),
         'māi (nada 1) tidak sesuai; 买 bernada 3. ' + ex(S('我 买 苹果 。'), '{我:Aku} {买:membeli} {苹果:apel}.')], 'Nada 3 = rendah; nada 4 = turun tegas. 买 rendah, 卖 turun.')
    add('Kata mana yang berawalan g (tanpa hembusan napas)?', [gl('块'), gl('贵'), gl('钱'), gl('太')], 1,
        ['{块:块 (kuài)} berawalan k, yang berhembus. ' + ex_for('块'),
         'Benar. {贵:贵 (guì)} berawalan g: tanpa hembusan napas. ' + ex_for('贵'),
         '{钱:钱 (qián)} berawalan q (berhembus), bukan g. ' + ex_for('钱'),
         '{太:太 (tài)} berawalan t (berhembus), bukan g. ' + ex_for('太')], 'Uji dengan telapak tangan di depan mulut: k, q, t terasa hembusan; g, j, d tidak.')
    add('Cara membaca %s (shuǐ guǒ) yang wajar adalah …' % gl('水果'), ['shuǐ guǒ, keduanya nada 3 penuh', 'shuí guǒ (suku pertama naik seperti nada 2)', 'shuì guǒ (suku pertama turun)', 'shuī guǒ (suku pertama tinggi datar)'], 1,
        ['Dua nada 3 berurutan tidak dibaca penuh keduanya; suku pertama menjadi naik. ' + ex_for('水果'),
         'Benar. Dua nada 3 berurutan: suku pertama dibaca naik (shuí guǒ), tulisan pinyin tetap shuǐ guǒ. ' + ex_for('水果'),
         'shuì (nada 4) salah; 水 bernada 3 dan berubah menjadi naik, bukan turun. ' + ex_for('水果'),
         'shuī (nada 1) salah; 水 bukan tinggi datar. ' + ex_for('水果')], 'Aturan: 3 + 3 → 2 + 3. Contoh lain: 你好 dibaca ní hǎo.')
    add('Nada 卖 (mài) adalah …', ['nada 1: tinggi datar', 'nada 2: naik', 'nada 3: rendah', 'nada 4: turun tegas'], 3,
        ['Nada 1 itu tinggi datar; mài tidak datar. ' + ex_for('卖'), 'Nada 2 itu naik; mài justru turun. ' + ex_for('卖'),
         'Nada 3 itu rendah dan itu milik 买 (mǎi). ' + ex_for('买'), 'Benar. 卖 mài nada 4: turun tegas dari tinggi ke rendah. ' + ex_for('卖')], 'Tanda nada 4 adalah tanda miring turun (à): mài, guì, kuài, tài.')
    return dict(t='mcq', title='Pilihan ganda: pelafalan', instr='Pilih satu jawaban. Pembahasan muncul setelah menjawab.', qs=qs)


def build():
    b1, b2 = pron_blocks()
    data = {'tabs': [
        {'id': 'kartu', 'label': '1 · Kartu', 'blocks': [
            {'t': 'html', 'html': '<h3 lang="id">15 kata tema “Belanja dan harga” (+4 kata pendukung)</h3><p class="instr" lang="id">Tema sama dengan Listening 11 hari ini. 15 kata inti: 买, 卖, 钱, 多少, 块, 元, 贵, 便宜, 太, 苹果, 水果, 个, 两, 要, dan 给. Empat kartu terakhir (请问, 这个, 那个, 谢谢) adalah kata pendukung dalam dialog. Semua kata ada di daftar HSK 1 silabus 2025. Pinyin memakai tanda nada; suku kata netral ditulis tanpa tanda (duō shao). Warna tiap kata sama di hanzi, pinyin, arti, dan contoh.</p><div class="vcs">' + cards() + '</div>'},
            {'t': 'html', 'html': form_table()}]},
        {'id': 'pilihan', 'label': '2 · Pilihan ganda', 'blocks': [mcq_vocab()]},
        {'id': 'isian', 'label': '3 · Isian', 'blocks': [fills()]},
        {'id': 'lafal', 'label': '4 · Pelafalan', 'blocks': [{'t': 'html', 'html': fitur_table()}, b1, b2, pron_mcq()]},
    ]}
    shell = ROOT + '/vocab-8/2026-12/vocab-8_kamis_3_12_2026.html'
    sub = 'Fase 1, Jumat 4 Desember 2026. 15 kata tema belanja dan harga (sama dengan Listening 11 hari ini) plus 4 kata pendukung, pilihan ganda, isian, dan bagian Pelafalan dengan audio “dengar lalu tirukan”.'
    how = ['Mulai dari tab Kartu: baca kata, pinyin, dan contoh. Tombol Pinyin On/Off menyembunyikan pinyin supaya kamu menguji diri; tombol Terjemahan menyembunyikan arti Indonesia. Warna kata tetap.',
           'Kerjakan Pilihan ganda dan Isian. Setiap jawaban salah dibahas: kenapa salah, jawaban benar, contoh, dan tip.',
           'Buka tab Pelafalan: putar audio, tirukan keras-keras, lalu centang daftar periksa. Daftar itu penilaian mandiri, bukan penilaian suara otomatis.']
    footer = ('Sumber/acuan: kosakata HSK 1 silabus 2025 (acuan daftar krmanik/HSK-3.0, dicek otomatis: semua kata ada di HSK 1); pinyin dan arti ditulis sendiri. '
              'Kata pembanding di tab Pelafalan hanya untuk latihan bunyi. Audio: Kokoro TTS v1.1-zh (suara bawaan Mandarin); kualitas nada dari mesin TTS, jadi cocokkan juga dengan pinyin tertulis. Kelas dibuat dengan bantuan Claude.')
    shell_data_page(shell, OUT, 'Vocab 10 · Mandarin HSK 1 · Belanja dan Harga', 'Vocab 10: Mandarin HSK 1 · Belanja dan Harga', sub, how, footer, data)
    s = open(OUT, encoding='utf-8').read()
    old = """'<li><b>'+x[0]+'</b> <span class="rdr">'"""
    assert old in s
    s = s.replace(old, """'<li class="rw'+(x[3]?' w'+x[3]:'')+'"><b>'+x[0]+'</b> <span class="rdr">'""")
    open(OUT, 'w', encoding='utf-8').write(s)
    print('ok', OUT, len(s))


if __name__ == '__main__':
    os.makedirs(os.path.dirname(OUT), exist_ok=True); build()
