"""Halaman Vocab-44 Mandarin (Selasa 29 Des 2026): Teknologi: Ponsel, Komputer, dan Internet."""
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zhlib
from zhlib import *
from zh1229_v_s import *
from zh1229_v import *
ROOT = '/home/claude/vocab-1'
OUT = ROOT + '/vocab-44/2026-12/vocab-44_selasa_29_12_2026.html'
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
     (S('请问 ， 您 可以 帮 我 一下 吗 ？'), '', 'Formal: meminta bantuan dengan sopan memakai 请问, 您, dan 吗', S('你 可以 帮 我 吗 ？'), '', 'Sehari-hari: 你可以帮我吗？ langsung, antarteman'),
     (S('对不起 ， 我 忘 了 您 的 电话 号码 。'), '', 'Formal: minta maaf sopan karena lupa nomor telepon (号码 = nomor)', S('不好意思 ， 我 忘 了 你 的 号 。'), '', 'Sehari-hari: 不好意思 lebih ringan, dan 号 cukup untuk “nomor”'),
     (S('请 您 等 一会儿 ， 好 吗 ？'), '', 'Formal: meminta menunggu dengan sopan memakai 请 dan 好吗', S('等 一会儿 吧 。'), '', 'Sehari-hari: ajakan santai dengan 吧 (“tunggu bentar ya”)'),
    ]
    r = ''.join('<tr><td>%s<br><span class="ir">%s</span><br><span class="ir" lang="id">%s</span></td><td>%s<br><span class="ir">%s</span><br><span class="ir" lang="id">%s</span></td></tr>' % (a.glyph(), a.py, an, b.glyph(), b.py, bn) for a, ap, an, b, bp, bn in rows)
    return '<h3 lang="id">Formal dan sehari-hari</h3><p class="instr" lang="id">Pasangan ungkapan seputar ponsel dan komputer: bentuk sopan kepada orang yang baru dikenal atau guru, dan ucapan santai antarteman.</p><div class="tw"><table><thead><tr><th>Formal</th><th>Sehari-hari</th></tr></thead><tbody>%s</tbody></table></div>' % r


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
    o, w = arti_q('上网', ['打开', '帮忙', '告诉'], 2)
    add('Apa arti %s (shàng wǎng)?' % gl('上网'), [VD[x][2] for x in o], 2, w, '上网 = online / masuk internet. 打开 = membuka, 帮忙 = membantu, 告诉 = memberi tahu.')
    o, w = arti_q('忘', ['记得', '告诉', '帮'], 0)
    add('Apa arti %s (wàng)?' % gl('忘'), [VD[x][2] for x in o], 0, w, '忘 wàng = lupa; lawannya 记得 jì de = ingat.')
    o, w = hz_q('手表', 'jam tangan', ['手机', '手', '电脑'], 1)
    add('Kata untuk “jam tangan” adalah …', [gl(x) for x in o], 1, w, '手表 shǒu biǎo = jam tangan; 手机 shǒu jī = ponsel; 手 shǒu = tangan.')
    o, w = hz_q('打开', 'membuka; menyalakan', ['上网', '完', '帮'], 3)
    add('Kata kerja untuk “membuka; menyalakan” adalah …', [gl(x) for x in o], 3, w, '打开 dǎ kāi = membuka/menyalakan (komputer, pintu, buku).')
    o, w = hz_q('告诉', 'memberi tahu', ['问题', '忘', '记得'], 0)
    add('Kata kerja untuk “memberi tahu” adalah …', [gl(x) for x in o], 0, w, '告诉 gào su + orang = memberi tahu seseorang. 问 wèn = bertanya.')
    o, w = arti_q('一会儿', ['完', '准备', '意思'], 1)
    add('Apa arti %s (yí huì r)?' % gl('一会儿'), [VD[x][2] for x in o], 1, w, '一会儿 = sebentar; 等一会儿 = tunggu sebentar. 完 = selesai, 准备 = bersiap, 意思 = arti.')
    o, w = cloze_q('完', ['玩', '忘', '帮'], 2, 'pelengkap “selesai” sesudah kata kerja 看')
    add('“Aku selesai menonton film.” = 我看___电影了。', [gl(x) for x in o], 2, w, '看完 = selesai menonton. 玩 wán (bermain) bunyinya sama dengan 完 wán, tetapi artinya beda.')
    o, w = cloze_q('帮忙', ['准备', '告诉', '记得'], 0, 'kata kerja “membantu” sesudah 请你')
    add('“Aku ingin meminta kamu membantu.” = 我想请你___。', [gl(x) for x in o], 0, w, '请 + orang + 帮忙 = meminta seseorang membantu.')
    o, w = cloze_q('网上', ['手', '手机', '电脑'], 3, 'tempat “di internet” sesudah 在')
    add('“Aku membeli sebuah buku di internet.” = 我在___买了一本书。', [gl(x) for x in o], 3, w, '在网上 = di internet. 手机 dan 电脑 adalah benda, jadi butuh 上 bila dipakai sebagai tempat (在电脑上).')
    o, w = cloze_q('记得', ['忘', '告诉', '准备'], 1, 'kata kerja “ingat” sesudah 还')
    add('“Kamu masih ingat aku?” = 你还___我吗？', [gl(x) for x in o], 1, w, '记得 = ingat. 忘 = lupa (lawan), 告诉 = memberi tahu, 准备 = bersiap.')
    return dict(t='mcq', title='Pilihan ganda: kosakata teknologi', instr='Pilih satu jawaban. Pembahasan muncul setelah menjawab.', qs=qs)


def fills():
    qs = []
    def add(q, ans, show, hz, hint, tip):
        v = VD[hz]
        qs.append(dict(q=q, ans=ans, show=show, e=kw('“%s” = {%s:%s}. ' % (v[2].split(';')[0], hz, hz)) + ex(v[4], v[5]), hint=hint, tip=tip))
    add('请你___我你的手机号。 (memberi tahu; dua suku kata; pinyin tanpa nada atau hanzi)', ['gaosu', '告诉', 'gao su'], 'gào su (告诉)', '告诉', 'tanpa nada, spasi boleh', '告诉 = memberi tahu; 请告诉我 = tolong beri tahu aku.')
    add('对不起，我___了。 (lupa; satu huruf; tulis hanzi)', ['忘'], 'wàng (忘)', '忘', 'hanzi, satu huruf', '忘 wàng (nada 4) berbeda dari 网 wǎng (nada 3, internet).')
    add('我经常晚上___。 (online; dua suku kata; pinyin tanpa nada atau hanzi)', ['shangwang', '上网', 'shang wang'], 'shàng wǎng (上网)', '上网', 'tanpa nada, spasi boleh', '上网 = masuk internet; 在网上 = di internet.')
    add('爸爸给我买了一块___。 (jam tangan; dua suku kata; pinyin tanpa nada atau hanzi)', ['shoubiao', '手表', 'shou biao'], 'shǒu biǎo (手表)', '手表', 'tanpa nada, spasi boleh', '手表 = jam tangan; penghitungnya 块.')
    add('我的手机在___里。 (tangan; satu huruf; tulis hanzi)', ['手'], 'shǒu (手)', '手', 'hanzi, satu huruf', '手 shǒu = tangan; jangan tertukar dengan 书 shū (buku).')
    return dict(t='fill', title='Isian', instr='Ketik jawaban lalu tekan Periksa. Pinyin tanpa nada diterima, kecuali soal yang meminta hanzi.', qs=qs)


def pron_mcq():
    qs = []
    def add(q, opts, ans, why, tip): qs.append(dict(q=q, opts=opts, ans=ans, why=[kw(w) for w in why], tip=tip))
    add('Pinyin yang tepat untuk %s (online) adalah …' % gl('上网'), ['shàng wǎng', 'shàng wàng', 'sàng wǎng', 'shāng wǎng'], 0,
        ['Benar. 上网 = shàng wǎng: nada 4 (turun) lalu nada 3 (rendah); sh- lidah menggulung. ' + ex(S('我 经常 晚上 上网 。'), '{我:Aku} {经常:sering} {晚上:malam} {上网:online}.'),
         'wàng (nada 4) salah; 网 bernada 3 (rendah): wǎng. wàng adalah 忘 (lupa).',
         'sàng memakai s- (lidah rata); 上 memakai sh- (lidah menggulung): shàng.',
         'shāng (nada 1) salah; 上 bernada 4 (turun): shàng. shāng adalah bunyi 商 (pada 商店).'], '上网 shàng wǎng: turun lalu rendah. sh- lidah menggulung.')
    add('Pinyin yang tepat untuk %s (lupa) adalah …' % gl('忘'), ['wàng', 'wǎng', 'wāng', 'wán'], 0,
        ['Benar. 忘 = wàng: nada 4 (turun), berakhir -ng. ' + ex(S('对不起 ， 我 忘 了 你 的 号 。'), '{对不起:Maaf}, {我:aku} {忘:lupa} nomormu.'),
         'wǎng (nada 3) salah; itu bunyi 网 (internet). 忘 bernada 4.',
         'wāng (nada 1) salah; 忘 turun tegas, bukan datar tinggi.',
         'wán berakhir -n; itu bunyi 完 (selesai) dan 玩 (bermain). 忘 berakhir -ng.'], '忘 wàng (turun) vs 网 wǎng (rendah). Akhiran -ng, bukan -n.')
    add('Pinyin yang tepat untuk %s (membantu) adalah …' % gl('帮忙'), ['bāng máng', 'bàng máng', 'bān máng', 'bāng mǎng'], 0,
        ['Benar. 帮忙 = bāng máng: nada 1 (tinggi datar) lalu nada 2 (naik); keduanya berakhir -ng. ' + ex(S('我 想 请 你 帮忙 。'), '{我:Aku} {想:ingin} {请:meminta} kamu {帮忙:membantu}.'),
         'bàng (nada 4) salah; 帮 bernada 1 (tinggi datar).',
         'bān berakhir -n; 帮 berakhir -ng: bāng.',
         'mǎng (nada 3) salah; 忙 bernada 2 (naik): máng.'], '帮忙 bāng máng: tinggi datar lalu naik; dua-duanya berakhir -ng.')
    add('Pinyin yang tepat untuk %s (bersiap) adalah …' % gl('准备'), ['zhǔn bèi', 'jǔn bèi', 'zhǔn bēi', 'zhuǎn bèi'], 0,
        ['Benar. 准备 = zhǔn bèi: nada 3 (rendah) lalu nada 4 (turun); zh- lidah menggulung. ' + ex(S('我 准备 明天 去 商店 买 手机 。'), '{我:Aku} {准备:berencana} besok pergi ke toko membeli ponsel.'),
         'jǔn memakai j- (lidah rata, bibir tersenyum); 准 memakai zh- (lidah menggulung): zhǔn.',
         'bēi (nada 1) salah; 备 bernada 4 (turun): bèi.',
         'zhuǎn berakhir -uan (“zhuan”); 准 berakhir -un (“zhuen”). zhuǎn adalah bunyi 转.'], '准 zhǔn: lidah menggulung dan berakhir -un; 备 bèi turun.')
    add('Pinyin yang tepat untuk %s (jam tangan) adalah …' % gl('手表'), ['shǒu biǎo', 'shōu biǎo', 'shǒu piǎo', 'sǒu biǎo'], 0,
        ['Benar. 手表 = shǒu biǎo: dua nada 3 berurutan, suku pertama diucapkan naik (shóu biǎo). ' + ex(S('爸爸 给 我 买 了 一 块 手表 。'), '{爸爸:Ayah} membelikanku sebuah {手表:jam tangan}.'),
         'shōu (nada 1) salah; 手 bernada 3 (rendah).',
         'piǎo memakai p- (berhembus); 表 memakai b- (tanpa hembusan): biǎo.',
         'sǒu memakai s- (lidah rata); 手 memakai sh- (lidah menggulung): shǒu.'], '手表 shǒu biǎo ditulis dua nada 3, diucapkan shóu biǎo.')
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
        rows += '<tr><td>%s</td><td>%s</td><td lang="id">%s<br><audio controls preload="metadata" src="audio/v44-zh-fitur%d.mp3" style="width:100%%;margin-top:6px"></audio></td></tr>' % (t, cells, note, n)
    return ('<h3 lang="id">Nada dan bunyi yang perlu dijaga</h3><p class="instr" lang="id">Tiap baris punya audio contoh cara ngomongnya: dengarkan, lalu tirukan saat jeda.</p>'
            '<div class="tw"><table><thead><tr><th>Fitur</th><th>Contoh hari ini</th><th>Catatan</th></tr></thead><tbody>%s</tbody></table></div>'
            '<p class="instr" lang="id">Pasangan yang paling sering tertukar hari ini: 玩 (wán) dan 完 (wán), 网 (wǎng) dan 忘 (wàng), 帮 (bāng) dan 半 (bàn), serta 手 (shǒu) dan 书 (shū). Latihan ada di bawah.</p>') % rows


def pron_blocks():
    items = [dict(w='Semua kata berurutan', m='listen and repeat penuh', n='Satu file: tiap kata, kalimat contohnya, lalu jeda untuk menirukan.', a='audio/v44-zh-semua.mp3')]
    for i, (hz, py, ar, cls, s, tr, note) in enumerate(V, 1):
        items.append(dict(w=word(hz, py).glyph(), m=ar, rd=[[hz, disp(py), ar, col(hz)]], n=note, a='audio/v44-zh-w%02d.mp3' % i))
    b1 = dict(t='pron', title='Dengar lalu tirukan: 15 kata + 4 kata pendukung', instr='Setiap audio: kata, jeda, kalimat contoh, jeda untuk menirukan, lalu kata sekali lagi. Putar ulang sesukamu.', items=items)
    pit = []
    for n, ((t, its), nt) in enumerate(zip(PAIRS, PAIR_NOTES), 1):
        w = ''.join(word(it[0], it[1]).glyph() for it in its)
        rd = [[hz, disp(py), ar, col(hz)] for hz, py, ar, s in its]
        pit.append(dict(w=w, m=t, rd=rd, n=nt + ' Tiap kata diikuti kalimat pendek.', a='audio/v44-zh-pair%d.mp3' % n))
    chk = ['Saya membedakan 玩 wán dari 完 wán (bunyi sama, huruf beda), dan 网 wǎng (nada 3) dari 忘 wàng (nada 4).',
           'Saya mengucap 帮 bāng dengan akhiran -ng dan membedakannya dari 半 bàn (akhiran -n).',
           'Saya mengucap 不 sebagai bú sebelum nada 4 (不记得 bú jì de, 不告诉 bú gào su) dan bù sebelum nada 1 (不帮忙 bù bāng máng).',
           'Saya mengucap 一会儿 sebagai yí huìr dan 一起 sebagai yì qǐ (一 berubah nada sesuai suku kata sesudahnya).',
           'Saya mengucap 手表 sebagai shóu biǎo, 你好 sebagai ní hǎo, dan 很好 sebagai hén hǎo (dua nada 3 berurutan).',
           'Saya bisa mengucap 我经常晚上上网, 请告诉我你的手机号, 你等一会儿, dan 我看完电影了 dengan lancar tanpa melihat teks.']
    b2 = dict(t='pron', title='Pasangan bunyi mirip', instr='Dengarkan perbedaannya, lalu tirukan.', items=pit, check=chk)
    return b1, b2


def build():
    b1, b2 = pron_blocks()
    data = {'tabs': [
        {'id': 'kartu', 'label': '1 · Kartu', 'blocks': [
            {'t': 'html', 'html': '<h3 lang="id">15 kata tema “Teknologi: Ponsel, Komputer, dan Internet” (+4 kata pendukung)</h3><p class="instr" lang="id">Tema sama dengan Listening 45 dan Grammar+Writing 44 hari ini. 15 kata inti, semuanya kata baru level HSK 2 yang ditandai di kartu: 上网, 网上, 打开, 帮, 帮忙, 告诉, 忘, 记得, 手, 手表, 完, 一会儿, 有意思, 意思, dan 准备. Empat kartu terakhir (手机, 电脑, 问题, 玩) adalah kata pendukung HSK 1 yang sudah pernah diajarkan. Perhatikan pasangan 上网 (online) dan 网上 (di internet), serta 玩 dan 完 yang bunyinya sama. Pinyin memakai tanda nada; suku kata netral ditulis tanpa tanda (gào su). Warna tiap kata sama di hanzi, pinyin, arti, dan contoh.</p><div class="vcs">' + cards() + '</div>'},
            {'t': 'html', 'html': form_table()}]},
        {'id': 'pilihan', 'label': '2 · Pilihan ganda', 'blocks': [mcq_vocab()]},
        {'id': 'isian', 'label': '3 · Isian', 'blocks': [fills()]},
        {'id': 'lafal', 'label': '4 · Pelafalan', 'blocks': [{'t': 'html', 'html': fitur_table()}, b1, b2, pron_mcq()]},
    ]}
    shell = ROOT + '/vocab-8/2026-12/vocab-8_kamis_3_12_2026.html'
    sub = 'Fase 1, Selasa 29 Desember 2026. 15 kata tema teknologi: ponsel, komputer, dan internet (sama dengan Listening 45 hari ini) plus 4 kata pendukung, pilihan ganda, isian, dan bagian Pelafalan dengan audio “dengar lalu tirukan”.'
    how = ['Mulai dari tab Kartu: baca kata, pinyin, dan contoh. Tombol Pinyin On/Off menyembunyikan pinyin supaya kamu menguji diri; tombol Terjemahan menyembunyikan arti Indonesia. Warna kata tetap.',
           'Kerjakan Pilihan ganda dan Isian. Setiap jawaban salah dibahas: kenapa salah, jawaban benar, contoh, dan tip.',
           'Buka tab Pelafalan: putar audio, tirukan keras-keras, lalu centang daftar periksa. Daftar itu penilaian mandiri, bukan penilaian suara otomatis.']
    footer = ('Sumber/acuan: kosakata HSK 1 silabus 2025 (acuan daftar krmanik/HSK-3.0, dicek otomatis: 手机, 电脑, 问题, 玩 ada di HSK 1; ke-15 kata inti adalah kata baru HSK 2 dan ditandai); pinyin dan arti ditulis sendiri dan dicek ulang dengan pengetahuan sendiri. '
              'Kata pembanding di tab Pelafalan (半, 书) hanya untuk latihan bunyi dan semuanya kata HSK 1. Audio: Kokoro TTS v1.1-zh (suara bawaan Mandarin); kualitas nada dari mesin TTS, jadi cocokkan juga dengan pinyin tertulis. Kelas dibuat dengan bantuan Claude.')
    shell_data_page(shell, OUT, 'Vocab 44 · Mandarin HSK 1 · Teknologi: Ponsel, Komputer, dan Internet', 'Vocab 44: Mandarin HSK 1 · Teknologi: Ponsel, Komputer, dan Internet', sub, how, footer, data)
    s = open(OUT, encoding='utf-8').read()
    old = """'<li><b>'+x[0]+'</b> <span class="rdr">'"""
    assert old in s
    s = s.replace(old, """'<li class="rw'+(x[3]?' w'+x[3]:'')+'"><b>'+x[0]+'</b> <span class="rdr">'""")
    open(OUT, 'w', encoding='utf-8').write(s)
    print('ok', OUT, len(s))


if __name__ == '__main__':
    os.makedirs(os.path.dirname(OUT), exist_ok=True); build()
