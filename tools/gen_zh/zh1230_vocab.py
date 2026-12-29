"""Halaman Vocab-46 Mandarin (Rabu 30 Des 2026): Film, Musik, dan Waktu Luang."""
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zhlib
from zhlib import *
from zh1230_v_s import *
from zh1230_v import *
ROOT = '/tmp/work-zh'
OUT = ROOT + '/vocab-46/2026-12/vocab-46_rabu_30_12_2026.html'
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
     (S('请问 ， 您 想 看 什么 电影 ？'), '', 'Formal: menanyakan film pilihan dengan sopan memakai 请问 dan 您', S('你 想 看 什么 电影 ？'), '', 'Sehari-hari: 你想看什么电影？ langsung, antarteman'),
     (S('对不起 ， 我 没 听见 ， 请 您 再 说 一下 ， 好 吗 ？'), '', 'Formal: minta maaf dan meminta pengulangan dengan sopan (请 您 再 说 一下)', S('我 没 听见 ， 你 再 说 一下 吧 。'), '', 'Sehari-hari: 你再说一下吧 = “ulangi dong” antarteman'),
     (S('请 您 休息 一下 ， 好 吗 ？'), '', 'Formal: mempersilakan seseorang beristirahat dengan sopan', S('你 休息 一下 吧 。'), '', 'Sehari-hari: ajakan santai dengan 吧 (“istirahat dulu ya”)'),
    ]
    r = ''.join('<tr><td>%s<br><span class="ir">%s</span><br><span class="ir" lang="id">%s</span></td><td>%s<br><span class="ir">%s</span><br><span class="ir" lang="id">%s</span></td></tr>' % (a.glyph(), a.py, an, b.glyph(), b.py, bn) for a, ap, an, b, bp, bn in rows)
    return '<h3 lang="id">Formal dan sehari-hari</h3><p class="instr" lang="id">Pasangan ungkapan seputar film, musik, dan waktu luang: bentuk sopan kepada orang yang baru dikenal atau guru, dan ucapan santai antarteman.</p><div class="tw"><table><thead><tr><th>Formal</th><th>Sehari-hari</th></tr></thead><tbody>%s</tbody></table></div>' % r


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
    o, w = arti_q('电影院', ['饭店', '电视', '歌'], 2)
    add('Apa arti %s (diàn yǐng yuàn)?' % gl('电影院'), [VD[x][2] for x in o], 2, w, '电影院 = bioskop; 饭店 = restoran; 电视 = TV; 歌 = lagu.')
    o, w = arti_q('好听', ['好看', '休息', '开始'], 1)
    add('Apa arti %s (hǎo tīng)?' % gl('好听'), [VD[x][2] for x in o], 1, w, '好听 = enak didengar (lagu, suara); 好看 = bagus dilihat; 休息 = beristirahat; 开始 = mulai.')
    o, w = arti_q('听见', ['听', '开始', '唱'], 0)
    add('Apa arti %s (tīng jiàn)?' % gl('听见'), [VD[x][2] for x in o], 0, w, '听见 = mendengar (hasil); 听 = mendengarkan (sengaja); 唱 = menyanyi.')
    o, w = arti_q('票', ['歌', '晚饭', '电视'], 3)
    add('Apa arti %s (piào)?' % gl('票'), [VD[x][2] for x in o], 3, w, '票 = tiket; 电影票 = tiket film. 歌 = lagu, 晚饭 = makan malam, 电视 = TV.')
    o, w = hz_q('电视', 'TV', ['电影', '电影院', '歌'], 2)
    add('Kata untuk “TV; televisi” adalah …', [gl(x) for x in o], 2, w, '电视 diàn shì = TV; 电影 diàn yǐng = film; 电影院 = bioskop.')
    o, w = hz_q('休息', 'beristirahat', ['开始', '听见', '好玩儿'], 0)
    add('Kata kerja untuk “beristirahat” adalah …', [gl(x) for x in o], 0, w, '休息 xiū xi = beristirahat; 休息一下 = istirahat sebentar.')
    o, w = cloze_q('好看', ['好听', '好玩儿', '开始'], 1, 'kata sifat “bagus dilihat” untuk film')
    add('“Film ini seru/bagus sekali!” = 这个电影真___！', [gl(x) for x in o], 1, w, '好看 dipakai untuk yang dilihat (film, baju); 好听 untuk yang didengar (lagu, suara).')
    o, w = cloze_q('好听', ['好看', '好玩儿', '休息'], 3, 'kata sifat “enak didengar” untuk lagu')
    add('“Lagu ini enak sekali didengar.” = 这个歌真___。', [gl(x) for x in o], 3, w, '歌 = lagu → 好听. Jangan pakai 好看 untuk lagu.')
    o, w = cloze_q('开始', ['休息', '听见', '唱'], 2, 'kata kerja “mulai” sesudah 三点')
    add('“Film mulai pukul tiga.” = 电影三点___。', [gl(x) for x in o], 2, w, '开始 = mulai; lawan konteksnya 休息 (istirahat).')
    o, w = cloze_q('听见', ['听', '唱', '开始'], 0, 'hasil “mendengar” sesudah 没')
    add('“Maaf, aku tidak mendengarnya.” = 对不起，我没___。', [gl(x) for x in o], 0, w, '没听见 = tidak mendengar (hasil). 没听 berarti “tidak sempat/tidak mendengarkan”, bukan “tidak terdengar”.')
    return dict(t='mcq', title='Pilihan ganda: kosakata film, musik, dan waktu luang', instr='Pilih satu jawaban. Pembahasan muncul setelah menjawab.', qs=qs)


def fills():
    qs = []
    def add(q, ans, show, hz, hint, tip):
        v = VD[hz]
        qs.append(dict(q=q, ans=ans, show=show, e=kw('“%s” = {%s:%s}. ' % (v[2].split(';')[0], hz, hz)) + ex(v[4], v[5]), hint=hint, tip=tip))
    add('我们去___看电影。 (bioskop; tiga suku kata; pinyin tanpa nada atau hanzi)', ['dianyingyuan', '电影院', 'dian ying yuan'], 'diàn yǐng yuàn (电影院)', '电影院', 'tanpa nada, spasi boleh', '电影院 = bioskop; 去电影院看电影 = pergi ke bioskop menonton film.')
    add('这个歌真___。 (enak didengar; dua suku kata; pinyin tanpa nada atau hanzi)', ['haoting', '好听', 'hao ting'], 'hǎo tīng (好听)', '好听', 'tanpa nada, spasi boleh', '好听 = enak didengar; untuk lagu dan suara.')
    add('你累了，___一下吧。 (beristirahat; dua suku kata; pinyin tanpa nada atau hanzi)', ['xiuxi', '休息', 'xiu xi'], 'xiū xi (休息)', '休息', 'tanpa nada, spasi boleh', '休息一下 = istirahat sebentar.')
    add('我没___你说话。 (mendengar; dua suku kata; pinyin tanpa nada atau hanzi)', ['tingjian', '听见', 'ting jian'], 'tīng jiàn (听见)', '听见', 'tanpa nada, spasi boleh', '没听见 = tidak mendengar (hasil).')
    add('电影三点___。 (mulai; dua suku kata; pinyin tanpa nada atau hanzi)', ['kaishi', '开始', 'kai shi'], 'kāi shǐ (开始)', '开始', 'tanpa nada, spasi boleh', '开始 = mulai; 电影三点开始.')
    return dict(t='fill', title='Isian', instr='Ketik jawaban lalu tekan Periksa. Pinyin tanpa nada diterima, kecuali soal yang meminta hanzi.', qs=qs)


def pron_mcq():
    qs = []
    def add(q, opts, ans, why, tip): qs.append(dict(q=q, opts=opts, ans=ans, why=[kw(w) for w in why], tip=tip))
    add('Pinyin yang tepat untuk %s (enak didengar) adalah …' % gl('好听'), ['hǎo tīng', 'hào tīng', 'hǎo tiān', 'háo tīng'], 0,
        ['Benar. 好听 = hǎo tīng: nada 3 (rendah) lalu nada 1 (tinggi datar); tīng berakhir -ing. ' + ex(S('这个 歌 真 好听 。'), '{歌:Lagu} {这个:ini} {真:sungguh} {好听:enak didengar}.'),
         'hào (nada 4) salah; 好 bernada 3 (rendah): hǎo.',
         'tiān berakhir -ian; 听 berakhir -ing: tīng. tiān adalah bunyi 天 (hari).',
         'háo (nada 2) salah; 好 bernada 3. Nada 2 hanya terjadi bila dua nada 3 berurutan (nǐ hǎo → ní hǎo), bukan di sini.'], '好听 hǎo tīng: rendah lalu tinggi datar. 听 berakhir -ing, bukan -ian.')
    add('Pinyin yang tepat untuk %s (menyanyi) adalah …' % gl('唱'), ['chàng', 'qàng', 'cháng', 'chāng'], 0,
        ['Benar. 唱 = chàng: ch- lidah menggulung, berhembus kuat; nada 4 (turun); berakhir -ng. ' + ex(S('我 想 唱 一 个 歌 。'), '{我:Aku} {想:ingin} {唱:menyanyikan} satu {歌:lagu}.'),
         'qàng memakai q- (lidah rata, bibir tersenyum); 唱 memakai ch- (lidah menggulung). qǐng adalah bunyi 请.',
         'cháng (nada 2) salah; 唱 bernada 4 (turun). cháng adalah bunyi 常 (sering) pada 经常.',
         'chāng (nada 1) salah; 唱 turun tegas, bukan datar tinggi.'], '唱 chàng: ch- lidah menggulung + -ang + turun.')
    add('Pinyin yang tepat untuk %s (mulai) adalah …' % gl('开始'), ['kāi shǐ', 'kāi chǐ', 'gāi shǐ', 'kāi sì'], 0,
        ['Benar. 开始 = kāi shǐ: nada 1 lalu nada 3; k- berhembus, sh- lidah menggulung. ' + ex(S('电影 三 点 开始 。'), '{电影:Film} mulai pukul tiga: {开始:mulai}.'),
         'chǐ memakai ch- (berhembus kuat); 始 memakai sh- (lidah menggulung tanpa hembusan): shǐ.',
         'gāi memakai g- (tanpa hembusan); 开 memakai k- (berhembus): kāi. gāi adalah bunyi 该.',
         'sì memakai s- (lidah rata) dan nada 4; 始 memakai sh- dan nada 3: shǐ.'], '开始 kāi shǐ: k- berhembus, sh- lidah menggulung, lalu turun-naik rendah.')
    add('Pinyin yang tepat untuk %s (mendengar) adalah …' % gl('听见'), ['tīng jiàn', 'tīng qiàn', 'tīng jiān', 'tīn jiàn'], 0,
        ['Benar. 听见 = tīng jiàn: tīng nada 1 berakhir -ing; jiàn nada 4, j- bibir tersenyum tanpa hembusan. ' + ex(S('我 没 听见 你 说话 。'), '{我:Aku} {没:tidak} {听见:mendengar} {你:kamu} {说话:berbicara}.'),
         'qiàn memakai q- (berhembus); 见 memakai j- (tanpa hembusan): jiàn.',
         'jiān (nada 1) salah; 见 bernada 4 (turun).',
         'tīn berakhir -n; 听 berakhir -ng: tīng.'], '听见 tīng jiàn: -ing lalu j- tanpa hembusan, turun.')
    add('Pinyin yang tepat untuk %s (makan malam) adalah …' % gl('晚饭'), ['wǎn fàn', 'wān fàn', 'wǎng fàn', 'wǎn fān'], 0,
        ['Benar. 晚饭 = wǎn fàn: nada 3 (rendah) lalu nada 4 (turun); keduanya berakhir -n. ' + ex(S('妈妈 在 做 晚饭 。'), '{妈妈:Ibu} {在:sedang} {做:memasak} {晚饭:makan malam}.'),
         'wān (nada 1) salah; 晚 bernada 3 (rendah).',
         'wǎng berakhir -ng; 晚 berakhir -n. wǎng adalah bunyi 网 (internet).',
         'fān (nada 1) salah; 饭 bernada 4 (turun): fàn.'], '晚饭 wǎn fàn: rendah lalu turun; akhiran -n pada kedua suku.')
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
        rows += '<tr><td>%s</td><td>%s</td><td lang="id">%s<br><audio controls preload="metadata" src="audio/v46-zh-fitur%d.mp3" style="width:100%%;margin-top:6px"></audio></td></tr>' % (t, cells, note, n)
    return ('<h3 lang="id">Nada dan bunyi yang perlu dijaga</h3><p class="instr" lang="id">Tiap baris punya audio contoh cara ngomongnya: dengarkan, lalu tirukan saat jeda.</p>'
            '<div class="tw"><table><thead><tr><th>Fitur</th><th>Contoh hari ini</th><th>Catatan</th></tr></thead><tbody>%s</tbody></table></div>'
            '<p class="instr" lang="id">Pasangan yang paling sering tertukar hari ini: 玩 (wán) dan 完 (wán), 网 (wǎng) dan 忘 (wàng), 帮 (bāng) dan 半 (bàn), serta 手 (shǒu) dan 书 (shū). Latihan ada di bawah.</p>') % rows


def pron_blocks():
    items = [dict(w='Semua kata berurutan', m='listen and repeat penuh', n='Satu file: tiap kata, kalimat contohnya, lalu jeda untuk menirukan.', a='audio/v46-zh-semua.mp3')]
    for i, (hz, py, ar, cls, s, tr, note) in enumerate(V, 1):
        items.append(dict(w=word(hz, py).glyph(), m=ar, rd=[[hz, disp(py), ar, col(hz)]], n=note, a='audio/v46-zh-w%02d.mp3' % i))
    b1 = dict(t='pron', title='Dengar lalu tirukan: 15 kata + 4 kata pendukung', instr='Setiap audio: kata, jeda, kalimat contoh, jeda untuk menirukan, lalu kata sekali lagi. Putar ulang sesukamu.', items=items)
    pit = []
    for n, ((t, its), nt) in enumerate(zip(PAIRS, PAIR_NOTES), 1):
        w = ''.join(word(it[0], it[1]).glyph() for it in its)
        rd = [[hz, disp(py), ar, col(hz)] for hz, py, ar, s in its]
        pit.append(dict(w=w, m=t, rd=rd, n=nt + ' Tiap kata diikuti kalimat pendek.', a='audio/v46-zh-pair%d.mp3' % n))
    chk = ['Saya membedakan 唱 chàng (ch-, lidah menggulung) dari 请 qǐng (q-, lidah rata), dan 听 tīng (-ing) dari 天 tiān (-ian).',
           'Saya mengucap 歌 gē (nada 1) berbeda dari 个 gè (nada 4), dan 好听 hǎo tīng dengan 好 rendah lalu 听 tinggi datar.',
           'Saya mengucap 不 sebagai bú sebelum nada 4 (不看 bú kàn, 不唱 bú chàng) dan bù sebelum nada 1 (不听 bù tīng).',
           'Saya mengucap 一下 sebagai yí xià, 一个 sebagai yí gè, dan 一起 sebagai yì qǐ (一 berubah nada sesuai suku kata sesudahnya).',
           'Saya mengucap 你好 sebagai ní hǎo, 很好 sebagai hén hǎo, dan 我想 sebagai wó xiǎng (dua nada 3 berurutan).',
           'Saya bisa mengucap 我们去电影院看电影, 这个歌真好听, 我没听见你说话, dan 电影三点开始 dengan lancar tanpa melihat teks.']
    b2 = dict(t='pron', title='Pasangan bunyi mirip', instr='Dengarkan perbedaannya, lalu tirukan.', items=pit, check=chk)
    return b1, b2


def build():
    b1, b2 = pron_blocks()
    data = {'tabs': [
        {'id': 'kartu', 'label': '1 · Kartu', 'blocks': [
            {'t': 'html', 'html': '<h3 lang="id">15 kata tema “Film, Musik, dan Waktu Luang” (+4 kata pendukung)</h3><p class="instr" lang="id">Tema sama dengan Listening 47 dan Grammar+Writing 46 hari ini. 15 kata inti: 13 kata HSK 1 (电影院, 电影, 电视, 歌, 唱, 听, 好听, 好看, 好玩儿, 休息, 听见, 晚饭, 女朋友) dan 2 kata baru HSK 2 yang ditandai di kartu: 票 dan 开始. Empat kartu terakhir (星期天, 喜欢, 朋友, 饭店) adalah kata pendukung HSK 1 yang sudah pernah diajarkan. Perhatikan pola 好 + kata kerja (好听, 好看, 好玩儿) dan pasangan 听 (mendengarkan) dengan 听见 (mendengar). Pinyin memakai tanda nada; suku kata netral ditulis tanpa tanda (xiū xi). Warna tiap kata sama di hanzi, pinyin, arti, dan contoh.</p><div class="vcs">' + cards() + '</div>'},
            {'t': 'html', 'html': form_table()}]},
        {'id': 'pilihan', 'label': '2 · Pilihan ganda', 'blocks': [mcq_vocab()]},
        {'id': 'isian', 'label': '3 · Isian', 'blocks': [fills()]},
        {'id': 'lafal', 'label': '4 · Pelafalan', 'blocks': [{'t': 'html', 'html': fitur_table()}, b1, b2, pron_mcq()]},
    ]}
    shell = ROOT + '/vocab-8/2026-12/vocab-8_kamis_3_12_2026.html'
    sub = 'Fase 1, Rabu 30 Desember 2026. 15 kata tema film, musik, dan waktu luang (sama dengan Listening 47 hari ini) plus 4 kata pendukung, pilihan ganda, isian, dan bagian Pelafalan dengan audio “dengar lalu tirukan”.'
    how = ['Mulai dari tab Kartu: baca kata, pinyin, dan contoh. Tombol Pinyin On/Off menyembunyikan pinyin supaya kamu menguji diri; tombol Terjemahan menyembunyikan arti Indonesia. Warna kata tetap.',
           'Kerjakan Pilihan ganda dan Isian. Setiap jawaban salah dibahas: kenapa salah, jawaban benar, contoh, dan tip.',
           'Buka tab Pelafalan: putar audio, tirukan keras-keras, lalu centang daftar periksa. Daftar itu penilaian mandiri, bukan penilaian suara otomatis.']
    footer = ('Sumber/acuan: kosakata HSK 1 silabus 2025 (acuan daftar krmanik/HSK-3.0, dicek otomatis: 13 dari 15 kata inti ada di HSK 1; 票 dan 开始 adalah kata baru HSK 2 dan ditandai); pinyin dan arti ditulis sendiri dan dicek ulang dengan pengetahuan sendiri. '
              'Kata pembanding di tab Pelafalan (请, 天, 个) hanya untuk latihan bunyi dan semuanya kata HSK 1. Audio: Kokoro TTS v1.1-zh (suara bawaan Mandarin); kualitas nada dari mesin TTS, jadi cocokkan juga dengan pinyin tertulis. Kelas dibuat dengan bantuan Claude.')
    shell_data_page(shell, OUT, 'Vocab 46 · Mandarin HSK 1 · Film, Musik, dan Waktu Luang', 'Vocab 46: Mandarin HSK 1 · Film, Musik, dan Waktu Luang', sub, how, footer, data)
    s = open(OUT, encoding='utf-8').read()
    old = """'<li><b>'+x[0]+'</b> <span class="rdr">'"""
    assert old in s
    s = s.replace(old, """'<li class="rw'+(x[3]?' w'+x[3]:'')+'"><b>'+x[0]+'</b> <span class="rdr">'""")
    open(OUT, 'w', encoding='utf-8').write(s)
    print('ok', OUT, len(s))


if __name__ == '__main__':
    os.makedirs(os.path.dirname(OUT), exist_ok=True); build()
