import sys, os, re
sys.path.insert(0, os.path.dirname(__file__))
import zhlib
from zhlib import *
from zh1207_s import *
from zh1207_v import *
ROOT = '/home/claude/vocab-1'
OUT = ROOT + '/vocab-12/2026-12/vocab-12_senin_7_12_2026.html'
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
     (S('您 想 喝 什么 ？'), 'Nín xiǎng hē shén me?', 'Formal/sopan: menawari tamu atau orang yang dihormati', S('你 喝 什么 ？'), 'Nǐ hē shén me?', 'Sehari-hari: kepada teman'),
     (S('请 喝 茶 。'), 'Qǐng hē chá.', 'Formal: mempersilakan tamu minum teh', S('喝 茶 吧 。'), 'Hē chá ba.', 'Sehari-hari: ajakan santai'),
     (S('这个 菜 非常 好吃 。'), 'Zhè ge cài fēi cháng hǎo chī.', 'Formal: memuji masakan dengan sopan', S('太 好吃 了 ！'), 'Tài hǎo chī le!', 'Sehari-hari: seruan spontan'),
    ]
    r = ''.join('<tr><td>%s<br><span class="ir">%s</span><br><span class="ir" lang="id">%s</span></td><td>%s<br><span class="ir">%s</span><br><span class="ir" lang="id">%s</span></td></tr>' % (a.glyph(), ap, an, b.glyph(), bp, bn) for a, ap, an, b, bp, bn in rows)
    return '<h3 lang="id">Formal dan sehari-hari</h3><p class="instr" lang="id">Pasangan ungkapan untuk makan dan minum: bentuk sopan dan ucapan santai.</p><div class="tw"><table><thead><tr><th>Formal</th><th>Sehari-hari</th></tr></thead><tbody>%s</tbody></table></div>' % r


def ex_for(hz):
    v = VD[hz]
    return ex(v[4], v[5])


def arti_q(target, distract, pos):
    """Tanya arti target; opsi = arti (Indonesia). target ditaruh di indeks pos."""
    order = list(distract); order.insert(pos, target)
    why = []
    for o in order:
        v = VD[o]
        if o == target: why.append('Benar. {%s:%s (%s)} = %s. %s' % (o, o, v[1], v[2], ex_for(o)))
        else: why.append('“%s” adalah arti {%s:%s (%s)}, bukan %s (%s). %s' % (v[2], o, o, v[1], target, VD[target][1], ex_for(o)))
    return order, [kw(w) for w in why]


def hz_q(target, gloss, distract, pos):
    order = list(distract); order.insert(pos, target)
    why = []
    for o in order:
        v = VD[o]
        if o == target: why.append('Benar. {%s:%s (%s)} = %s. %s' % (o, o, v[1], v[2], ex_for(o)))
        else: why.append('{%s:%s (%s)} = %s, bukan “%s”. %s' % (o, o, v[1], v[2], gloss, ex_for(o)))
    return order, [kw(w) for w in why]


def mcq_vocab():
    qs = []
    def add(q, opts, ans, why, tip): qs.append(dict(q=q, opts=opts, ans=ans, why=why, tip=tip))
    o, w = arti_q('吃', ['喝', '茶', '饭'], 2)
    add('Apa arti %s (chī)?' % gl('吃'), [VD[x][2] for x in o], 2, w, '吃 = makan (kata kerja); 喝 = minum. Hidangannya: 饭, 菜, 面包; minumannya: 水, 茶, 牛奶.')
    o, w = arti_q('牛奶', ['鸡蛋', '面包', '水'], 0)
    add('Apa arti %s (niú nǎi)?' % gl('牛奶'), [VD[x][2] for x in o], 0, w, '牛 = sapi, 奶 = susu. 牛奶 = susu sapi, diminum (喝牛奶).')
    o, w = hz_q('喝', 'minum', ['吃', '饭', '茶'], 1)
    add('Kata kerja untuk “minum” adalah …', [gl(x) for x in o], 1, w, '喝 + minuman (喝茶, 喝水, 喝牛奶); 吃 + makanan (吃饭, 吃面包, 吃饺子).')
    o, w = hz_q('鸡蛋', 'telur', ['牛奶', '面包', '饺子'], 2)
    add('Kata benda untuk “telur ayam” adalah …', [gl(x) for x in o], 2, w, '鸡 = ayam, 蛋 = telur. Penggolongnya 个: 一个鸡蛋.')
    o, w = hz_q('杯子', 'gelas', ['水', '菜', '饭店'], 3)
    add('Kata benda untuk “gelas; cangkir” adalah …', [gl(x) for x in o], 3, w, 'Tempat minum = 杯子; isinya 水, 茶, 牛奶.')
    o, w = hz_q('饭店', 'restoran', ['杯子', '米饭', '茶'], 1)
    add('Kata untuk “restoran” adalah …', [gl(x) for x in o], 1, w, '饭 (makanan) + 店 (toko/tempat) = 饭店 (tempat makan; juga bisa berarti hotel).')
    o, w = hz_q('早饭', 'sarapan', ['晚饭', '米饭', '饭店'], 2)
    add('Kata untuk “sarapan” adalah …', [gl(x) for x in o], 2, w, '早 = pagi; 晚 = malam. 早饭 sarapan, 晚饭 makan malam.')
    # kolokasi 吃
    s = lambda t, tr: ex(S(t), tr)
    why = ['{茶:茶 (chá)} adalah minuman, jadi kata kerjanya 喝, bukan 吃. ' + s('我 喝 茶 。', '{我:Aku} {喝:minum} {茶:teh}.'),
           '{牛奶:牛奶 (niú nǎi)} adalah minuman, jadi dipasangkan dengan 喝. ' + s('我 喝 牛奶 。', '{我:Aku} {喝:minum} {牛奶:susu}.'),
           'Benar. {面包:面包 (miàn bāo)} adalah makanan: 吃面包. ' + s('我 吃 面包 。', '{我:Aku} {吃:makan} {面包:roti}.'),
           '{水:水 (shuǐ)} diminum: 喝水, bukan 吃水. ' + s('我 想 喝 水 。', '{我:Aku} {想:ingin} {喝:minum} {水:air}.')]
    add('我吃___。 (“Aku makan …”) Mana yang cocok?', [gl(x) for x in ['茶', '牛奶', '面包', '水']], 2, [kw(x) for x in why], 'Pasangan tetap: 吃 + makanan, 喝 + minuman.')
    why = ['{饺子:饺子 (jiǎo zi)} adalah makanan: 吃饺子. ' + s('我 想 吃 饺子 。', '{我:Aku} {想:ingin} {吃:makan} {饺子:pangsit}.'),
           '{米饭:米饭 (mǐ fàn)} dimakan: 吃米饭. ' + s('我 吃 米饭 。', '{我:Aku} {吃:makan} {米饭:nasi}.'),
           'Benar. {牛奶:牛奶 (niú nǎi)} diminum: 喝牛奶. ' + s('孩子 喜欢 喝 牛奶 。', '{孩子:Anak} {喜欢:suka} {喝:minum} {牛奶:susu}.'),
           '{面包:面包 (miàn bāo)} dimakan: 吃面包. ' + s('早上 我 吃 面包 。', '{早上:Pagi hari} {我:aku} {吃:makan} {面包:roti}.')]
    add('我喝___。 (“Aku minum …”) Mana yang cocok?', [gl(x) for x in ['饺子', '米饭', '牛奶', '面包']], 2, [kw(x) for x in why], '喝 hanya untuk cairan: 水, 茶, 牛奶.')
    why = ['Salah: 想 bukan “sudah”. Untuk “sudah”, Mandarin memakai 了 di akhir. ' + s('我 吃 饭 了 。', 'Aku sudah makan.'),
           'Benar. {想:想 (xiǎng)} + kata kerja = ingin melakukan sesuatu: 你想吃什么？ = “Kamu ingin makan apa?”. ' + s('你 想 吃 什么 ？', '{你:Kamu} {想:ingin} {吃:makan} {什么:apa}?'),
           'Salah: “tidak” adalah 不, yang ditaruh sebelum kata kerja. ' + s('我 不|bù 想 吃 。', '{我:Aku} {不:tidak} {想:ingin} {吃:makan}.'),
           'Salah: “harus” bukan arti 想. Kata kerja bantu 想 menyatakan keinginan, bukan kewajiban. ' + s('我 想 喝 茶 。', '{我:Aku} {想:ingin} {喝:minum} {茶:teh}.')]
    add('Dalam 你想吃什么？, kata 想 berarti …', ['sudah', 'ingin', 'tidak', 'harus'], 1, [kw(x) for x in why], '想 + kata kerja = ingin; ditaruh sebelum kata kerja utama.')
    return dict(t='mcq', title='Pilihan ganda: kosakata makanan dan minuman', instr='Pilih satu jawaban. Pembahasan muncul setelah menjawab.', qs=qs)


def fills():
    qs = []
    def add(q, ans, show, e, hint, tip):
        qs.append(dict(q=q, ans=ans, show=show, e=kw(e), hint=hint, tip=tip))
    add('我想___茶。 (minum; pinyin tanpa nada atau hanzi)', ['he', '喝'], 'hē (喝)', '“Minum” = {喝:喝}. ' + ex(S('你 喝 茶 吗 ？'), '{你:Kamu} {喝:minum} {茶:teh}?'), 'tanpa nada', '喝 untuk minuman, 吃 untuk makanan.')
    add('早上我吃___。 (roti; pinyin tanpa nada atau hanzi)', ['mianbao', '面包'], 'miàn bāo (面包)', '“Roti” = {面包:面包}. ' + ex(S('早上 我 吃 面包 。'), '{早上:Pagi hari} {我:aku} {吃:makan} {面包:roti}.'), 'tanpa nada, spasi boleh', '面包 dimakan: 吃面包.')
    add('杯子里有___。 (air; pinyin tanpa nada atau hanzi)', ['shui', '水'], 'shuǐ (水)', '“Air” = {水:水}. ' + ex(S('杯子 里 有 水 。'), '{杯子:Gelas} {里:di dalam} {有:ada} {水:air}.'), 'tanpa nada', '水 shuǐ (nada 3) berbeda dari 睡 shuì (tidur).')
    add('你想吃___？ (apa; pinyin tanpa nada atau hanzi)', ['shenme', '什么'], 'shén me (什么)', 'Kata tanya “apa” = {什么:什么}, ditaruh di tempat jawabannya. ' + ex(S('你 想 吃 什么 ？'), '{你:Kamu} {想:ingin} {吃:makan} {什么:apa}?'), 'tanpa nada, spasi boleh', '什么 tidak dipindah ke depan kalimat.')
    add('我们去___吃饭。 (restoran; pinyin tanpa nada atau hanzi)', ['fandian', '饭店'], 'fàn diàn (饭店)', '“Restoran” = {饭店:饭店}. ' + ex(S('我们 去 饭店 吃 饭 。'), '{我们:Kita} {去:pergi} ke {饭店:restoran}, {吃:makan} {饭:(nasi)}.'), 'tanpa nada, spasi boleh', '饭店 = tempat makan; juga bisa berarti hotel.')
    add('孩子喜欢喝___。 (susu; pinyin tanpa nada atau hanzi)', ['niunai', '牛奶'], 'niú nǎi (牛奶)', '“Susu” = {牛奶:牛奶}. ' + ex(S('孩子 喜欢 喝 牛奶 。'), '{孩子:Anak} {喜欢:suka} {喝:minum} {牛奶:susu}.'), 'tanpa nada, spasi boleh', '牛 sapi + 奶 susu.')
    return dict(t='fill', title='Isian', instr='Ketik jawaban lalu tekan Periksa. Pinyin tanpa nada diterima.', qs=qs)


def fitur_table():
    rows = ''
    for n, (t, nar, exs, note) in enumerate(FITUR, 1):
        cells = ', '.join('<span class="hw w%d">%s %s</span>' % (col(e), e, zhlib.LEX[e]) for e in exs)
        rows += '<tr><td>%s</td><td>%s</td><td lang="id">%s<br><audio controls preload="metadata" src="audio/v12-zh-fitur%d.mp3" style="width:100%%;margin-top:6px"></audio></td></tr>' % (t, cells, note, n)
    return ('<h3 lang="id">Nada dan bunyi yang perlu dijaga</h3><p class="instr" lang="id">Tiap baris punya audio contoh cara ngomongnya: dengarkan, lalu tirukan saat jeda.</p>'
            '<div class="tw"><table><thead><tr><th>Fitur</th><th>Contoh hari ini</th><th>Catatan</th></tr></thead><tbody>%s</tbody></table></div>'
            '<p class="instr" lang="id">Pasangan yang paling sering tertukar hari ini: 水 (shuǐ) dan 睡 (shuì), 饺子 dan 包子, 吃 (chī) dan 七 (qī), serta 茶 (chá) dan 菜 (cài). Latihan ada di bawah.</p>') % rows


def pron_blocks():
    items = [dict(w='Semua kata berurutan', m='listen and repeat penuh', n='Satu file: tiap kata, kalimat contohnya, lalu jeda untuk menirukan.', a='audio/v12-zh-semua.mp3')]
    for i, (hz, py, ar, cls, s, tr, note) in enumerate(V, 1):
        items.append(dict(w=word(hz, py).glyph(), m=ar, rd=[[hz, py, ar, col(hz)]], n=note, a='audio/v12-zh-w%02d.mp3' % i))
    b1 = dict(t='pron', title='Dengar lalu tirukan: 15 kata + 4 kata pendukung', instr='Setiap audio: kata, jeda, kalimat contoh, jeda untuk menirukan, lalu kata sekali lagi. Putar ulang sesukamu.', items=items)
    pit = []
    for n, ((t, its), nt) in enumerate(zip(PAIRS, PAIR_NOTES), 1):
        w = ''.join(it[3].glyph() for it in its)
        rd = [[hz, py, ar, col(hz)] for hz, py, ar, s in its]
        pit.append(dict(w=w, m=t, rd=rd, n=nt + ' Tiap kata diikuti kalimat pendek.', a='audio/v12-zh-pair%d.mp3' % n))
    chk = ['Saya membedakan 吃 chī (ch- lidah menggulung) dan 菜 cài (c- lidah datar).',
           'Saya membedakan 水 shuǐ (nada 3) dan 睡 shuì (nada 4).',
           'Saya mengucap 我想 sebagai wó xiǎng (nada 3 pertama naik) dan 你想 sebagai ní xiǎng.',
           'Saya mengucap 杯子 dan 饺子 dengan suku kedua netral (pendek dan ringan).',
           'Saya bisa mengucap 我想吃饺子, 你想喝什么, dan 杯子里有水 dengan lancar tanpa melihat teks.']
    b2 = dict(t='pron', title='Pasangan bunyi mirip', instr='Dengarkan perbedaannya, lalu tirukan.', items=pit, check=chk)
    return b1, b2


def pron_mcq():
    qs = []
    def add(q, opts, ans, why, tip): qs.append(dict(q=q, opts=opts, ans=ans, why=[kw(w) for w in why], tip=tip))
    add('Pinyin yang tepat untuk %s (makan)?' % gl('吃'), ['chī', 'chí', 'chǐ', 'chì'], 0,
        ['Benar. 吃 ditulis chī: nada 1 (tinggi datar). ' + ex_for('吃'),
         'chí (nada 2, naik) salah; 吃 bernada 1. ' + ex(S('我们 吃 面包 。'), '{我们:Kita} {吃:makan} {面包:roti}.'),
         'chǐ (nada 3, rendah) salah; 吃 bernada 1. ' + ex(S('我们 吃 面包 。'), '{我们:Kita} {吃:makan} {面包:roti}.'),
         'chì (nada 4, turun) salah; 吃 bernada 1. ' + ex(S('我们 吃 面包 。'), '{我们:Kita} {吃:makan} {面包:roti}.')], 'Nada 1 tidak punya lengkung: tinggi dan datar (ˉ).')
    add('Cara mengucap %s (wǒ xiǎng) yang wajar adalah …' % S('我 想').glyph(), ['wǒ xiǎng, keduanya nada 3 penuh', 'wó xiǎng (suku pertama naik seperti nada 2)', 'wò xiǎng (suku pertama turun)', 'wō xiǎng (suku pertama tinggi datar)'], 1,
        ['Dua nada 3 berurutan tidak dibaca penuh keduanya; suku pertama menjadi naik. ' + ex_for('想'),
         'Benar. Dua nada 3 berurutan: suku pertama dibaca naik (wó xiǎng), tulisan pinyin tetap wǒ xiǎng. ' + ex(S('我 想 喝 水 。'), '{我:Aku} {想:ingin} {喝:minum} {水:air}.'),
         'wò (nada 4) salah; 我 berubah menjadi naik, bukan turun. ' + ex_for('想'),
         'wō (nada 1) salah; 我 bukan tinggi datar. ' + ex_for('想')], 'Aturan: 3 + 3 → 2 + 3. Contoh lain: 你好 dibaca ní hǎo.')
    add('Kata mana yang berawalan c- (lidah datar, bukan menggulung)?', [gl('吃'), gl('茶'), gl('菜'), gl('水')], 2,
        ['{吃:吃 (chī)} berawalan ch- (lidah menggulung), bukan c-. ' + ex_for('吃'),
         '{茶:茶 (chá)} berawalan ch- (lidah menggulung), bukan c-. ' + ex_for('茶'),
         'Benar. {菜:菜 (cài)} berawalan c-: ujung lidah datar di belakang gigi. ' + ex_for('菜'),
         '{水:水 (shuǐ)} berawalan sh-, bukan c-. ' + ex_for('水')], 'ch- = lidah menggulung; c- = lidah datar; keduanya berhembus.')
    add('Nada 茶 (chá) adalah …', ['nada 1: tinggi datar', 'nada 2: naik', 'nada 3: rendah', 'nada 4: turun tegas'], 1,
        ['Nada 1 itu tinggi datar; chá tidak datar. ' + ex_for('茶'),
         'Benar. 茶 chá nada 2: naik seperti bertanya “hah?”. ' + ex_for('茶'),
         'Nada 3 itu rendah; itu milik 水 (shuǐ). ' + ex_for('水'),
         'Nada 4 itu turun tegas; itu milik 菜 (cài). ' + ex_for('菜')], 'Nada 2 ditandai tanda naik (á): chá, niú, shén.')
    return dict(t='mcq', title='Pilihan ganda: pelafalan', instr='Pilih satu jawaban. Pembahasan muncul setelah menjawab.', qs=qs)


def build():
    b1, b2 = pron_blocks()
    data = {'tabs': [
        {'id': 'kartu', 'label': '1 · Kartu', 'blocks': [
            {'t': 'html', 'html': '<h3 lang="id">15 kata tema “Makanan dan minuman” (+4 kata pendukung)</h3><p class="instr" lang="id">Tema sama dengan Listening 13 dan Grammar+Writing 12 hari ini. 15 kata inti: 吃, 喝, 饭, 米饭, 菜, 水, 茶, 好吃, 饭店, 杯子, 面包, 鸡蛋, 牛奶, 饺子, dan 想. Empat kartu terakhir (要, 什么, 早饭, 晚饭) adalah kata pendukung. Semua kata ada di daftar HSK 1 silabus 2025. Pinyin memakai tanda nada; suku kata netral ditulis tanpa tanda (bēi zi). Warna tiap kata sama di hanzi, pinyin, arti, dan contoh.</p><div class="vcs">' + cards() + '</div>'},
            {'t': 'html', 'html': form_table()}]},
        {'id': 'pilihan', 'label': '2 · Pilihan ganda', 'blocks': [mcq_vocab()]},
        {'id': 'isian', 'label': '3 · Isian', 'blocks': [fills()]},
        {'id': 'lafal', 'label': '4 · Pelafalan', 'blocks': [{'t': 'html', 'html': fitur_table()}, b1, b2, pron_mcq()]},
    ]}
    shell = ROOT + '/vocab-8/2026-12/vocab-8_kamis_3_12_2026.html'
    sub = 'Fase 1, Senin 7 Desember 2026. 15 kata tema makanan dan minuman (sama dengan Listening 13 hari ini) plus 4 kata pendukung, pilihan ganda, isian, dan bagian Pelafalan dengan audio “dengar lalu tirukan”.'
    how = ['Mulai dari tab Kartu: baca kata, pinyin, dan contoh. Tombol Pinyin On/Off menyembunyikan pinyin supaya kamu menguji diri; tombol Terjemahan menyembunyikan arti Indonesia. Warna kata tetap.',
           'Kerjakan Pilihan ganda dan Isian. Setiap jawaban salah dibahas: kenapa salah, jawaban benar, contoh, dan tip.',
           'Buka tab Pelafalan: putar audio, tirukan keras-keras, lalu centang daftar periksa. Daftar itu penilaian mandiri, bukan penilaian suara otomatis.']
    footer = ('Sumber/acuan: kosakata HSK 1 silabus 2025 (acuan daftar krmanik/HSK-3.0, dicek otomatis: semua kata ada di HSK 1); pinyin dan arti ditulis sendiri dan dicek ke daftar Mandarin Bean. '
              'Kata pembanding di tab Pelafalan (睡, 包子, 七) hanya untuk latihan bunyi dan juga ada di HSK 1. Audio: Kokoro TTS v1.1-zh (suara bawaan Mandarin); kualitas nada dari mesin TTS, jadi cocokkan juga dengan pinyin tertulis. Kelas dibuat dengan bantuan Claude.')
    shell_data_page(shell, OUT, 'Vocab 12 · Mandarin HSK 1 · Makanan dan Minuman', 'Vocab 12: Mandarin HSK 1 · Makanan dan Minuman', sub, how, footer, data)
    s = open(OUT, encoding='utf-8').read()
    old = """'<li><b>'+x[0]+'</b> <span class="rdr">'"""
    assert old in s
    s = s.replace(old, """'<li class="rw'+(x[3]?' w'+x[3]:'')+'"><b>'+x[0]+'</b> <span class="rdr">'""")
    open(OUT, 'w', encoding='utf-8').write(s)
    print('ok', OUT, len(s))


if __name__ == '__main__':
    os.makedirs(os.path.dirname(OUT), exist_ok=True); build()
