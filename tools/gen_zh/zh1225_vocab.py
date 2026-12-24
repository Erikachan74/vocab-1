"""Halaman Vocab-40 Mandarin (Jumat 25 Des 2026): Jalan-jalan: Tiket, Hotel, dan Oleh-oleh."""
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zhlib
from zhlib import *
from zh1225_v_s import *
from zh1225_v import *
ROOT = '/home/claude/work-zh'
OUT = ROOT + '/vocab-40/2026-12/vocab-40_jumat_25_12_2026.html'
VD = {v[0]: v for v in V}


def gl(hz):
    return word(hz, VD[hz][1] if hz in VD else None).glyph()


def col(hz):
    return word(hz).toks[0]['col']


def P(hz):
    return disp(VD[hz][1])


def cards():
    h = ''
    for hz, py, ar, cls, s, tr, note in V:
        c = col(hz)
        h += ('<div class="vc"><div class="vh">%s</div><div class="vb"><p><b><span class="hw w%d">%s</span></b> · <span lang="id" class="hw w%d">%s</span> <span class="ir" lang="id">(%s)</span></p>'
              '<p class="exl2">%s<br><span class="ir tr" lang="id">%s</span></p></div></div>') % (word(hz, py).glyph(), c, disp(py), c, ar, cls, s.glyph(), s.tr(tr))
    return h


def form_table():
    rows = [
     (S('请问 ， 酒店 离 机场 远 吗 ？'), '', 'Formal: bertanya sopan kepada petugas dengan 请问 dan 离……远吗', S('酒店 离 机场 远 吗 ？'), '', 'Sehari-hari: 酒店离机场远吗？ langsung, antarteman'),
     (S('请问 ， 这里 卖 水果 吗 ？'), '', 'Formal: bertanya sopan kepada penjual dengan 请问 dan 卖', S('这里 卖 水果 吗 ？'), '', 'Sehari-hari: 这里卖水果吗？ tanpa 请问'),
     (S('我们 想 坐 地铁 去 酒店 。'), '', 'Formal: menyatakan rencana dengan 想 + kata kerja', S('我们 坐 地铁 去 酒店 吧 。'), '', 'Sehari-hari: ajakan santai dengan 吧 (“yuk naik MRT ke hotel”)'),
    ]
    r = ''.join('<tr><td>%s<br><span class="ir">%s</span><br><span class="ir" lang="id">%s</span></td><td>%s<br><span class="ir">%s</span><br><span class="ir" lang="id">%s</span></td></tr>' % (a.glyph(), a.py, an, b.glyph(), b.py, bn) for a, ap, an, b, bp, bn in rows)
    return '<h3 lang="id">Formal dan sehari-hari</h3><p class="instr" lang="id">Pasangan ungkapan saat bepergian: bentuk sopan kepada petugas atau penjual, dan ucapan santai antarteman.</p><div class="tw"><table><thead><tr><th>Formal</th><th>Sehari-hari</th></tr></thead><tbody>%s</tbody></table></div>' % r


def ex_for(hz):
    v = VD[hz]
    return ex(v[4], v[5])


def arti_q(target, distract, pos):
    order = list(distract); order.insert(pos, target)
    why = []
    for o in order:
        v = VD[o]
        if o == target: why.append('Benar. {%s:%s (%s)} = %s. %s' % (o, o, P(o), v[2], ex_for(o)))
        else: why.append('“%s” adalah arti {%s:%s (%s)}, bukan %s (%s). %s' % (v[2], o, o, P(o), VD[target][2], P(target), ex_for(o)))
    return order, [kw(w) for w in why]


def hz_q(target, gloss, distract, pos):
    order = list(distract); order.insert(pos, target)
    why = []
    for o in order:
        v = VD[o]
        if o == target: why.append('Benar. {%s:%s (%s)} = %s. %s' % (o, o, P(o), v[2], ex_for(o)))
        else: why.append('{%s:%s (%s)} = %s, bukan “%s”. %s' % (o, o, P(o), v[2], gloss, ex_for(o)))
    return order, [kw(w) for w in why]


def cloze_q(target, distract, pos, need):
    """Kalimat rumpang: jawaban benar = target; pilihan lain dijelaskan artinya dan kenapa tidak cocok."""
    order = list(distract); order.insert(pos, target)
    why = []
    for o in order:
        v = VD[o]
        if o == target: why.append('Benar. {%s:%s (%s)} = %s; %s. %s' % (o, o, P(o), v[2], need, ex_for(o)))
        else: why.append('{%s:%s (%s)} = %s; tidak cocok di sini karena kalimat membutuhkan %s. %s' % (o, o, P(o), v[2], need, ex_for(o)))
    return order, [kw(w) for w in why]


def mcq_vocab():
    qs = []
    def add(q, opts, ans, why, tip): qs.append(dict(q=q, opts=opts, ans=ans, why=why, tip=tip))
    o, w = arti_q('机场', ['机票', '酒店', '商店'], 2)
    add('Apa arti %s (jī chǎng)?' % gl('机场'), [VD[x][2] for x in o], 2, w, '机场 = bandara. 机票 = tiket pesawat, 酒店 = hotel, 商店 = toko.')
    o, w = arti_q('离', ['从', '远', '卖'], 0)
    add('Apa arti %s (lí) dalam 我家离商店不远？' % gl('离'), [VD[x][2] for x in o], 0, w, '离 = berjarak dari: A 离 B 远/近. 从 = dari (titik awal), 远 = jauh, 卖 = menjual.')
    o, w = hz_q('酒店', 'hotel', ['机场', '商店', '地铁'], 1)
    add('Kata untuk “hotel” adalah …', [gl(x) for x in o], 1, w, '酒店 jiǔ diàn = hotel. 机场 = bandara, 商店 = toko, 地铁 = MRT.')
    o, w = hz_q('地铁', 'kereta bawah tanah; MRT', ['机票', '走路', '水果'], 3)
    add('Kata untuk “kereta bawah tanah; MRT” adalah …', [gl(x) for x in o], 3, w, '地铁 dì tiě = MRT; dipakai dengan 坐: 坐地铁.')
    o, w = hz_q('水果', 'buah-buahan', ['商店', '家人', '便宜'], 0)
    add('Kata untuk “buah-buahan” adalah …', [gl(x) for x in o], 0, w, '水果 shuǐ guǒ = buah-buahan (kata umum). 苹果 = apel.')
    o, w = arti_q('卖', ['买', '贵', '便宜'], 1)
    add('Apa arti %s (mài, nada 4)?' % gl('卖'), [VD[x][2] for x in o], 1, w, '卖 mài (nada 4) = menjual; 买 mǎi (nada 3) = membeli. Hanya nadanya yang beda.')
    o, w = cloze_q('从', ['离', '贵', '远'], 2, 'kata depan “dari” yang menandai titik awal')
    add('“Dari sini ke hotel, kami jalan kaki.” = ___这里到酒店，我们走路。', [gl(x) for x in o], 2, w, '从 A 到 B = dari A sampai ke B. 离 dipakai untuk jarak: A 离 B 远/近.')
    o, w = cloze_q('离', ['从', '远', '贵'], 0, 'kata depan “berjarak dari” sebelum tempat')
    add('“Rumahku tidak jauh dari toko.” = 我家___商店不远。', [gl(x) for x in o], 0, w, 'A 离 B + 远/近 = A jauh/dekat dari B. 离 tidak dipakai untuk titik awal gerakan; itu tugas 从.')
    o, w = cloze_q('便宜', ['贵', '远', '卖'], 3, 'kata sifat “murah” setelah 很')
    add('“Buah di sini murah sekali.” = 这里的水果很___。', [gl(x) for x in o], 3, w, '很便宜 = murah sekali; lawannya 贵 (mahal).')
    o, w = cloze_q('贵', ['便宜', '远', '卖'], 0, 'kata sifat “mahal” setelah 太')
    add('“Barang di bandara mahal sekali.” = 机场的东西太___了。', [gl(x) for x in o], 0, w, '太贵了 = mahal sekali. 贵 guì (nada 4) dan 国 guó (negara) hanya mirip bunyinya.')
    return dict(t='mcq', title='Pilihan ganda: kosakata jalan-jalan', instr='Pilih satu jawaban. Pembahasan muncul setelah menjawab.', qs=qs)


def fills():
    qs = []
    def add(q, ans, show, e, hint, tip):
        qs.append(dict(q=q, ans=ans, show=show, e=kw(e), hint=hint, tip=tip))
    add('我们坐___去酒店。 (kereta bawah tanah; dua suku kata; pinyin tanpa nada atau hanzi)', ['ditie', '地铁', 'di tie'], 'dì tiě (地铁)', '“MRT” = {地铁:地铁}. ' + ex(S('我 坐 地铁 去 上班 。'), '{我:Aku} {坐:naik} {地铁:kereta bawah tanah} {去:pergi} {上班:bekerja}.'), 'tanpa nada, spasi boleh', '地铁 = kereta bawah tanah; dipakai dengan 坐.')
    add('去北京的___多少钱？ (tiket pesawat; dua suku kata; pinyin tanpa nada atau hanzi)', ['jipiao', '机票', 'ji piao'], 'jī piào (机票)', '“Tiket pesawat” = {机票:机票}. ' + ex(S('去 北京 的 机票 多少 钱 ？'), '{机票:Tiket pesawat} {去:ke} Beijing {多少:berapa} {钱:harganya}?'), 'tanpa nada, spasi boleh', '机票 = tiket pesawat.')
    add('这里的水果很___。 (murah; dua suku kata; pinyin tanpa nada atau hanzi)', ['pianyi', '便宜', 'pian yi'], 'pián yi (便宜)', '“Murah” = {便宜:便宜}. ' + ex(S('这里 的 水果 很 便宜 。'), '{水果:Buah} di {这里:sini} {很:sangat} {便宜:murah}.'), 'tanpa nada, spasi boleh', '便宜 = murah; lawannya 贵.')
    add('我家___商店不远。 (berjarak dari; satu huruf; tulis hanzi)', ['离'], 'lí (离)', '“Berjarak dari” = {离:离}. ' + ex(S('我 家 离 商店 不 远 。'), '{我:Aku} {家:rumah} {离:dari} {商店:toko} tidak {远:jauh}.'), 'hanzi, satu huruf', '离 (lí) berbeda dari 里 (lǐ, di dalam).')
    add('他在商店___水果，我去买水果。 (menjual; satu huruf; tulis hanzi)', ['卖'], 'mài (卖)', '“Menjual” = {卖:卖}. ' + ex(S('他 在 商店 卖 水果 ， 我 去 买 水果 。'), '{他:Dia} di {商店:toko} {卖:menjual} {水果:buah}, {我:aku} {去:pergi} {买:membeli} buah.'), 'hanzi, satu huruf', '卖 mài = menjual (nada 4); 买 mǎi = membeli (nada 3).')
    return dict(t='fill', title='Isian', instr='Ketik jawaban lalu tekan Periksa. Pinyin tanpa nada diterima, kecuali soal yang meminta hanzi.', qs=qs)


def pron_mcq():
    qs = []
    def add(q, opts, ans, why, tip): qs.append(dict(q=q, opts=opts, ans=ans, why=[kw(w) for w in why], tip=tip))
    add('Pinyin yang tepat untuk %s (bandara) adalah …' % gl('机场'), ['jī chǎng', 'jí chǎng', 'jī cháng', 'jī chāng'], 0,
        ['Benar. 机场 = jī chǎng: nada 1 (tinggi datar) lalu nada 3 (rendah). ' + ex(S('机场 里 有 一 个 商店 。'), '{机场:Bandara} {里:di dalam} ada satu {商店:toko}.'),
         'jí (nada 2) salah; 机 bernada 1 (tinggi datar).',
         'cháng (nada 2) salah; 场 bernada 3 (rendah).',
         'chāng (nada 1) salah; 场 bernada 3 (rendah).'], 'jī chǎng: tinggi datar, lalu rendah. ch- lidah menggulung dengan hembusan.')
    add('Pinyin yang tepat untuk %s (berwisata) adalah …' % gl('旅游'), ['lǚ yóu', 'lù yóu', 'lǚ yǒu', 'lǔ yóu'], 0,
        ['Benar. 旅游 = lǚ yóu: 旅 memakai ü (bibir bulat), nada 3; 游 nada 2 (naik). ' + ex(S('明年 我 想 和 家人 去 北京 旅游 。'), '{明年:Tahun depan} {我:aku} {想:ingin} {和:bersama} {家人:keluarga} {去:pergi} ke Beijing {旅游:berwisata}.'),
         'lù memakai u biasa dan nada 4; 旅 memakai ü dan bernada 3, ditulis lǚ.',
         'yǒu (nada 3) salah; 游 bernada 2 (naik): yóu.',
         'lǔ memakai u biasa; 旅 memakai ü: lǚ.'], '旅 lǚ: l- + ü, nada 3. 游 yóu: naik.')
    add('Pinyin yang tepat untuk %s (murah) adalah …' % gl('便宜'), ['pián yi', 'piàn yi', 'pián yí', 'biàn yi'], 0,
        ['Benar. 便宜 = pián yi: 便 nada 2 (naik), 宜 netral (ringan dan pendek). ' + ex(S('这里 的 水果 很 便宜 。'), '{水果:Buah} di {这里:sini} {很:sangat} {便宜:murah}.'),
         'piàn (nada 4) salah; pada 便宜, 便 dibaca pián (nada 2).',
         'yí (nada 2) salah; 宜 netral dan tidak diberi nada sendiri: yi.',
         'biàn memakai b- (tanpa hembusan); 便宜 memakai p- (berhembus): pián.'], '便宜 = pián yi: naik lalu ringan. p- berhembus.')
    add('水果 (shuǐ guǒ) diucapkan …', ['shuí guǒ', 'shuǐ guǒ', 'shuí guó', 'shuì guǒ'], 0,
        ['Benar. Dua nada 3 berurutan (shuǐ guǒ): suku pertama dibaca nada 2 (shuí), suku kedua tetap rendah. ' + ex(S('我 想 给 家人 买 水果 。'), '{我:Aku} {想:ingin} {给:untuk} {家人:keluarga} {买:membeli} {水果:buah}.'),
         'Ditulis shuǐ guǒ, tetapi diucapkan shuí guǒ karena dua nada 3 berurutan.',
         'guó (nada 2) salah; suku kedua tetap nada 3 rendah (guǒ).',
         'shuì (nada 4) salah; 水 aslinya nada 3 dan berubah menjadi nada 2, bukan nada 4.'], 'Dua nada 3 berurutan: yang pertama naik. shuǐ guǒ → shuí guǒ.')
    add('Pinyin yang tepat untuk %s (menjual) adalah …' % gl('卖'), ['mài', 'mǎi', 'mái', 'mā'], 0,
        ['Benar. 卖 = mài: nada 4 (turun). ' + ex(S('他 在 商店 卖 水果 。'), '{他:Dia} di {商店:toko} {卖:menjual} {水果:buah}.'),
         'mǎi (nada 3) adalah bunyi 买 (membeli); 卖 bernada 4 (turun).',
         'mái (nada 2) salah; 卖 bernada 4 (turun).',
         'mā (nada 1) salah; 卖 bernada 4 (turun).'], '卖 mài turun (menjual); 买 mǎi rendah (membeli).')
    return dict(t='mcq', title='Pilihan ganda: pelafalan', instr='Pilih satu jawaban. Pembahasan muncul setelah menjawab.', qs=qs)


def cellfor(e):
    if e in FITUR_PY:
        return '<b>%s</b> <span class="ir">%s</span>' % (e, FITUR_PY[e])
    try:
        w = word(e)
        c = w.toks[0]['col']
        return '<span class="hw w%d">%s %s</span>' % (c, e, disp(zhlib.LEX[e]))
    except Exception:
        return '<b>%s</b> <span class="ir">%s</span>' % (e, FITUR_PY.get(e, ''))


def fitur_table():
    rows = ''
    for n, (t, nar, exs, note) in enumerate(FITUR, 1):
        cells = ', '.join(cellfor(e) for e in exs)
        rows += '<tr><td>%s</td><td>%s</td><td lang="id">%s<br><audio controls preload="metadata" src="audio/v40-zh-fitur%d.mp3" style="width:100%%;margin-top:6px"></audio></td></tr>' % (t, cells, note, n)
    return ('<h3 lang="id">Nada dan bunyi yang perlu dijaga</h3><p class="instr" lang="id">Tiap baris punya audio contoh cara ngomongnya: dengarkan, lalu tirukan saat jeda.</p>'
            '<div class="tw"><table><thead><tr><th>Fitur</th><th>Contoh hari ini</th><th>Catatan</th></tr></thead><tbody>%s</tbody></table></div>'
            '<p class="instr" lang="id">Pasangan yang paling sering tertukar hari ini: 买 (mǎi) dan 卖 (mài), 远 (yuǎn) dan 院 (yuàn), 贵 (guì) dan 国 (guó), serta 离 (lí) dan 里 (lǐ). Latihan ada di bawah.</p>') % rows


def pron_blocks():
    items = [dict(w='Semua kata berurutan', m='listen and repeat penuh', n='Satu file: tiap kata, kalimat contohnya, lalu jeda untuk menirukan.', a='audio/v40-zh-semua.mp3')]
    for i, (hz, py, ar, cls, s, tr, note) in enumerate(V, 1):
        items.append(dict(w=word(hz, py).glyph(), m=ar, rd=[[hz, disp(py), ar, col(hz)]], n=note, a='audio/v40-zh-w%02d.mp3' % i))
    b1 = dict(t='pron', title='Dengar lalu tirukan: 15 kata + 4 kata pendukung', instr='Setiap audio: kata, jeda, kalimat contoh, jeda untuk menirukan, lalu kata sekali lagi. Putar ulang sesukamu.', items=items)
    pit = []
    for n, ((t, its), nt) in enumerate(zip(PAIRS, PAIR_NOTES), 1):
        w = ''.join(word(it[0], it[1]).glyph() for it in its)
        rd = [[hz, disp(py), ar, col(hz)] for hz, py, ar, s in its]
        pit.append(dict(w=w, m=t, rd=rd, n=nt + ' Tiap kata diikuti kalimat pendek.', a='audio/v40-zh-pair%d.mp3' % n))
    chk = ['Saya membedakan 买 mǎi (nada 3) dari 卖 mài (nada 4), dan 离 lí (nada 2) dari 里 lǐ (nada 3).',
           'Saya mengucap ü dengan bibir bulat pada 旅游 lǚ yóu, 鱼 yú, dan 女朋友 nǚ péng you, bukan “lu” atau “yu” biasa.',
           'Saya mengucap 不 sebagai bù sebelum nada 1, 2, 3 (不远) dan bú sebelum nada 4 (不贵 bú guì, 不卖 bú mài).',
           'Saya mengucap 水果 sebagai shuí guǒ, 你好 sebagai ní hǎo, dan 很远 sebagai hén yuǎn (dua nada 3 berurutan).',
           'Saya mengucap suku netral pada 便宜 pián yi, 东西 dōng xi, dan 朋友 péng you dengan ringan dan pendek.',
           'Saya bisa mengucap 机场里有一个商店, 从这里到酒店我们走路, 我家离商店不远, dan 这里的水果很便宜 dengan lancar tanpa melihat teks.']
    b2 = dict(t='pron', title='Pasangan bunyi mirip', instr='Dengarkan perbedaannya, lalu tirukan.', items=pit, check=chk)
    return b1, b2


def build():
    b1, b2 = pron_blocks()
    data = {'tabs': [
        {'id': 'kartu', 'label': '1 · Kartu', 'blocks': [
            {'t': 'html', 'html': '<h3 lang="id">15 kata tema “Jalan-jalan: Tiket, Hotel, dan Oleh-oleh” (+4 kata pendukung)</h3><p class="instr" lang="id">Tema sama dengan Listening 41 dan Grammar+Writing 40 hari ini. 15 kata inti: 旅游, 机场, 机票, 酒店, 地铁, 走路, 离, 远, 从, 商店, 卖, 便宜, 贵, 水果, dan 家人. Empat kartu terakhir (买, 东西, 好玩儿, 手机) adalah kata pendukung yang sudah pernah diajarkan. Kata baru dari level HSK 2 ditandai di kartu: 旅游, 机场, 机票, 酒店, 地铁, 走路, 离, 远, dan 从; enam kata inti lain (商店, 卖, 便宜, 贵, 水果, 家人) adalah HSK 1. Catatan: 公园 (taman), 照片 (foto), 礼物 (hadiah), 门票 (tiket masuk), dan 近 (dekat) baru muncul di level yang lebih tinggi atau belum diajarkan, jadi hari ini kita bercerita lewat bandara, hotel, kereta, dan toko oleh-oleh dengan kata yang sudah ada; 近 hanya disebut sebagai lawan 远. Pinyin memakai tanda nada; suku kata netral ditulis tanpa tanda (pián yi). Warna tiap kata sama di hanzi, pinyin, arti, dan contoh.</p><div class="vcs">' + cards() + '</div>'},
            {'t': 'html', 'html': form_table()}]},
        {'id': 'pilihan', 'label': '2 · Pilihan ganda', 'blocks': [mcq_vocab()]},
        {'id': 'isian', 'label': '3 · Isian', 'blocks': [fills()]},
        {'id': 'lafal', 'label': '4 · Pelafalan', 'blocks': [{'t': 'html', 'html': fitur_table()}, b1, b2, pron_mcq()]},
    ]}
    shell = ROOT + '/vocab-8/2026-12/vocab-8_kamis_3_12_2026.html'
    sub = 'Fase 1, Jumat 25 Desember 2026. 15 kata tema jalan-jalan, tiket, hotel, dan oleh-oleh (sama dengan Listening 41 hari ini) plus 4 kata pendukung, pilihan ganda, isian, dan bagian Pelafalan dengan audio “dengar lalu tirukan”.'
    how = ['Mulai dari tab Kartu: baca kata, pinyin, dan contoh. Tombol Pinyin On/Off menyembunyikan pinyin supaya kamu menguji diri; tombol Terjemahan menyembunyikan arti Indonesia. Warna kata tetap.',
           'Kerjakan Pilihan ganda dan Isian. Setiap jawaban salah dibahas: kenapa salah, jawaban benar, contoh, dan tip.',
           'Buka tab Pelafalan: putar audio, tirukan keras-keras, lalu centang daftar periksa. Daftar itu penilaian mandiri, bukan penilaian suara otomatis.']
    footer = ('Sumber/acuan: kosakata HSK 1 silabus 2025 (acuan daftar krmanik/HSK-3.0, dicek otomatis: 商店, 卖, 便宜, 贵, 水果, 家人 ada di HSK 1; 9 kata inti lain adalah kata baru HSK 2 dan ditandai); pinyin dan arti ditulis sendiri dan dicek ulang dengan pengetahuan sendiri. '
              'Kata pembanding di tab Pelafalan (院, 国, 里) hanya untuk latihan bunyi (院 dari 医院; 国 dan 里 sudah diajarkan). Audio: Kokoro TTS v1.1-zh (suara bawaan Mandarin); kualitas nada dari mesin TTS, jadi cocokkan juga dengan pinyin tertulis. Kelas dibuat dengan bantuan Claude.')
    shell_data_page(shell, OUT, 'Vocab 40 · Mandarin HSK 1 · Jalan-jalan: Tiket, Hotel, dan Oleh-oleh', 'Vocab 40: Mandarin HSK 1 · Jalan-jalan: Tiket, Hotel, dan Oleh-oleh', sub, how, footer, data)
    s = open(OUT, encoding='utf-8').read()
    old = """'<li><b>'+x[0]+'</b> <span class="rdr">'"""
    assert old in s
    s = s.replace(old, """'<li class="rw'+(x[3]?' w'+x[3]:'')+'"><b>'+x[0]+'</b> <span class="rdr">'""")
    open(OUT, 'w', encoding='utf-8').write(s)
    print('ok', OUT, len(s))


if __name__ == '__main__':
    os.makedirs(os.path.dirname(OUT), exist_ok=True); build()
