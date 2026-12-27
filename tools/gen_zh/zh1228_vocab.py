"""Halaman Vocab-42 Mandarin (Senin 28 Des 2026): Olahraga dan Badan Sehat."""
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zhlib
from zhlib import *
from zh1228_v_s import *
from zh1228_v import *
ROOT = '/home/claude/vocab-1'
OUT = ROOT + '/vocab-42/2026-12/vocab-42_senin_28_12_2026.html'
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
     (S('请问 ， 你 会 游泳 吗 ？'), '', 'Formal: bertanya sopan tentang kemampuan dengan 请问 dan 会', S('你 会 游泳 吗 ？'), '', 'Sehari-hari: 你会游泳吗？ langsung, antarteman'),
     (S('我 非常 喜欢 运动 。'), '', 'Formal: menyatakan kesukaan dengan 非常 (sangat)', S('我 很 喜欢 运动 。'), '', 'Sehari-hari: 很 lebih ringan dan santai'),
     (S('我们 休息 一下 ， 好 吗 ？'), '', 'Formal: mengajak dengan sopan memakai 好吗', S('我们 休息 一下 吧 。'), '', 'Sehari-hari: ajakan santai dengan 吧 (“istirahat bentar yuk”)'),
    ]
    r = ''.join('<tr><td>%s<br><span class="ir">%s</span><br><span class="ir" lang="id">%s</span></td><td>%s<br><span class="ir">%s</span><br><span class="ir" lang="id">%s</span></td></tr>' % (a.glyph(), a.py, an, b.glyph(), b.py, bn) for a, ap, an, b, bp, bn in rows)
    return '<h3 lang="id">Formal dan sehari-hari</h3><p class="instr" lang="id">Pasangan ungkapan seputar olahraga: bentuk sopan kepada orang yang baru dikenal atau guru, dan ucapan santai antarteman.</p><div class="tw"><table><thead><tr><th>Formal</th><th>Sehari-hari</th></tr></thead><tbody>%s</tbody></table></div>' % r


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
    o, w = arti_q('运动', ['游泳', '跑步', '篮球'], 2)
    add('Apa arti %s (yùn dòng)?' % gl('运动'), [VD[x][2] for x in o], 2, w, '运动 = olahraga (umum). 游泳 = berenang, 跑步 = berlari, 篮球 = bola basket adalah jenis-jenisnya.')
    o, w = arti_q('累', ['快', '慢', '热'], 0)
    add('Apa arti %s (lèi)?' % gl('累'), [VD[x][2] for x in o], 0, w, '累 lèi = lelah. 快 kuài = cepat, 慢 màn = lambat, 热 rè = panas.')
    o, w = hz_q('篮球', 'bola basket', ['足球', '球', '跳舞'], 1)
    add('Kata untuk “bola basket” adalah …', [gl(x) for x in o], 1, w, '篮球 lán qiú = bola basket; 足球 zú qiú = sepak bola; 球 qiú = bola (umum).')
    o, w = hz_q('踢', 'menendang; bermain (sepak bola)', ['打', '跑', '游泳'], 3)
    add('Kata kerja untuk “menendang; bermain (sepak bola)” adalah …', [gl(x) for x in o], 3, w, '踢 tī = menendang (踢足球); 打 dǎ = memainkan/memukul (打篮球).')
    o, w = hz_q('身体', 'badan; tubuh', ['运动', '累', '休息'], 0)
    add('Kata untuk “badan; tubuh” adalah …', [gl(x) for x in o], 0, w, '身体 shēn tǐ = badan; 对身体好 = baik untuk badan.')
    o, w = arti_q('经常', ['开始', '一起', '快'], 1)
    add('Apa arti %s (jīng cháng)?' % gl('经常'), [VD[x][2] for x in o], 1, w, '经常 = sering (sebelum kata kerja). 开始 = mulai, 一起 = bersama, 快 = cepat.')
    o, w = cloze_q('打', ['踢', '跑', '游泳'], 2, 'kata kerja untuk bola basket (bola yang dipukul/dilempar)')
    add('“Aku suka bermain basket.” = 我喜欢___篮球。', [gl(x) for x in o], 2, w, '打篮球 = bermain basket; 踢足球 = bermain sepak bola.')
    o, w = cloze_q('踢', ['打', '跑', '游泳'], 0, 'kata kerja untuk sepak bola (bola yang ditendang)')
    add('“Minggu kami bermain sepak bola di sekolah.” = 星期天我们在学校___足球。', [gl(x) for x in o], 0, w, '踢足球 = bermain sepak bola. 打 dipakai untuk basket.')
    o, w = cloze_q('快', ['慢', '累', '热'], 3, 'kata sifat “cepat” setelah 很')
    add('“Ayah berenang sangat cepat.” = 爸爸游泳很___。', [gl(x) for x in o], 3, w, '很快 = sangat cepat; lawannya 很慢 = sangat lambat.')
    o, w = cloze_q('开始', ['经常', '休息', '一起'], 1, 'kata kerja “mulai” sebelum 学')
    add('“Tahun ini aku mulai belajar berenang.” = 我今年___学游泳。', [gl(x) for x in o], 1, w, '开始 + kata kerja = mulai melakukan; 经常 = sering (frekuensi), 一起 = bersama.')
    return dict(t='mcq', title='Pilihan ganda: kosakata olahraga', instr='Pilih satu jawaban. Pembahasan muncul setelah menjawab.', qs=qs)


def fills():
    qs = []
    def add(q, ans, show, hz, hint, tip):
        v = VD[hz]
        qs.append(dict(q=q, ans=ans, show=show, e=kw('“%s” = {%s:%s}. ' % (v[2].split(';')[0], hz, hz)) + ex(v[4], v[5]), hint=hint, tip=tip))
    add('运动对___好。 (badan; dua suku kata; pinyin tanpa nada atau hanzi)', ['shenti', '身体', 'shen ti'], 'shēn tǐ (身体)', '身体', 'tanpa nada, spasi boleh', '身体 = badan; 对身体好 = baik untuk badan.')
    add('星期天我们在学校___足球。 (menendang / bermain; satu huruf; tulis hanzi)', ['踢'], 'tī (踢)', '踢', 'hanzi, satu huruf', '踢 tī untuk sepak bola; 打 dǎ untuk basket.')
    add('我喜欢___篮球。 (memainkan; satu huruf; tulis hanzi)', ['打'], 'dǎ (打)', '打', 'hanzi, satu huruf', '打 dǎ (nada 3) berbeda dari 大 dà (besar, nada 4).')
    add('我今天很___，想休息。 (lelah; satu huruf; tulis hanzi)', ['累'], 'lèi (累)', '累', 'hanzi, satu huruf', '累 lèi = lelah; 很累 = sangat lelah.')
    add('星期六我和爸爸一起去___。 (berenang; dua suku kata; pinyin tanpa nada atau hanzi)', ['youyong', '游泳', 'you yong'], 'yóu yǒng (游泳)', '游泳', 'tanpa nada, spasi boleh', '游泳 = berenang; 去游泳 = pergi berenang.')
    return dict(t='fill', title='Isian', instr='Ketik jawaban lalu tekan Periksa. Pinyin tanpa nada diterima, kecuali soal yang meminta hanzi.', qs=qs)


def pron_mcq():
    qs = []
    def add(q, opts, ans, why, tip): qs.append(dict(q=q, opts=opts, ans=ans, why=[kw(w) for w in why], tip=tip))
    add('Pinyin yang tepat untuk %s (olahraga) adalah …' % gl('运动'), ['yùn dòng', 'yún dòng', 'yùn dǒng', 'wèn dòng'], 0,
        ['Benar. 运动 = yùn dòng: dua nada 4 (turun) berurutan; yùn memakai ü (bibir bulat). ' + ex(S('我 喜欢 运动 ， 你 呢 ？'), '{我:Aku} {喜欢:suka} {运动:olahraga}, kamu?'),
         'yún (nada 2) salah; 运 bernada 4 (turun), jangan dicampur dengan 云 yún.',
         'dǒng (nada 3) salah; 动 bernada 4 (turun): dòng.',
         'wèn memakai w- dan e; 运 memakai y- + ü + n: yùn.'], 'yùn dòng: turun, turun. ü = bibir bulat.')
    add('Pinyin yang tepat untuk %s (berlari) adalah …' % gl('跑步'), ['pǎo bù', 'pào bù', 'pǎo bǔ', 'bǎo bù'], 0,
        ['Benar. 跑步 = pǎo bù: nada 3 (rendah) lalu nada 4 (turun); p- berhembus. ' + ex(S('我 经常 早上 去 学校 跑步 。'), '{我:Aku} {经常:sering} {早上:pagi} {去:pergi} ke {学校:sekolah} {跑步:berlari}.'),
         'pào (nada 4) salah; 跑 bernada 3 (rendah): pǎo.',
         'bǔ (nada 3) salah; 步 bernada 4 (turun): bù.',
         'bǎo memakai b- (tanpa hembusan); 跑 memakai p- (berhembus): pǎo.'], '跑步 pǎo bù: rendah lalu turun. p- berhembus.')
    add('Pinyin yang tepat untuk %s (berenang) adalah …' % gl('游泳'), ['yóu yǒng', 'yōu yǒng', 'yóu yòng', 'yǒu yǒng'], 0,
        ['Benar. 游泳 = yóu yǒng: nada 2 (naik) lalu nada 3 (rendah). ' + ex(S('星期六 我 和 爸爸 一起 去 游泳 。'), '{星期六:Sabtu} {我:aku} dan {爸爸:ayah} {一起:bersama} {去:pergi} {游泳:berenang}.'),
         'yōu (nada 1) salah; 游 bernada 2 (naik): yóu.',
         'yòng (nada 4) salah; 泳 bernada 3 (rendah): yǒng.',
         'yǒu (nada 3) adalah bunyi 有 (ada); 游 bernada 2 (naik): yóu.'], '游泳 yóu yǒng: naik lalu rendah.')
    add('Pinyin yang tepat untuk %s (badan) adalah …' % gl('身体'), ['shēn tǐ', 'shēng tǐ', 'shēn tí', 'shēn dǐ'], 0,
        ['Benar. 身体 = shēn tǐ: nada 1 (tinggi datar) lalu nada 3 (rendah); 身 berakhir -n. ' + ex(S('运动 对 身体 好 。'), '{运动:Olahraga} {对:untuk} {身体:badan} {好:baik}.'),
         'shēng berakhir -ng; 身 berakhir -n: shēn.',
         'tí (nada 2) salah; 体 bernada 3 (rendah): tǐ.',
         'dǐ memakai d- (tanpa hembusan); 体 memakai t- (berhembus): tǐ.'], '身 shēn berakhir -n (ujung lidah di gigi atas); 体 tǐ rendah.')
    add('Pinyin yang tepat untuk %s (sering) adalah …' % gl('经常'), ['jīng cháng', 'jīn cháng', 'jīng chǎng', 'qīng cháng'], 0,
        ['Benar. 经常 = jīng cháng: nada 1 (tinggi datar) lalu nada 2 (naik); keduanya berakhir -ng. ' + ex(S('我 经常 和 朋友 一起 打 篮球 。'), '{我:Aku} {经常:sering} {和:bersama} {朋友:teman} {一起:bersama} {打:main} {篮球:basket}.'),
         'jīn berakhir -n; 经 berakhir -ng: jīng.',
         'chǎng (nada 3) salah; 常 bernada 2 (naik): cháng.',
         'qīng memakai q- (berhembus); 经 memakai j- (tanpa hembusan): jīng.'], '经常 jīng cháng: tinggi datar lalu naik; dua-duanya berakhir -ng.')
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
        rows += '<tr><td>%s</td><td>%s</td><td lang="id">%s<br><audio controls preload="metadata" src="audio/v42-zh-fitur%d.mp3" style="width:100%%;margin-top:6px"></audio></td></tr>' % (t, cells, note, n)
    return ('<h3 lang="id">Nada dan bunyi yang perlu dijaga</h3><p class="instr" lang="id">Tiap baris punya audio contoh cara ngomongnya: dengarkan, lalu tirukan saat jeda.</p>'
            '<div class="tw"><table><thead><tr><th>Fitur</th><th>Contoh hari ini</th><th>Catatan</th></tr></thead><tbody>%s</tbody></table></div>'
            '<p class="instr" lang="id">Pasangan yang paling sering tertukar hari ini: 打 (dǎ) dan 大 (dà), 快 (kuài) dan 块 (kuài), 游 (yóu) dan 有 (yǒu), serta 踢 (tī) dan 吃 (chī). Latihan ada di bawah.</p>') % rows


def pron_blocks():
    items = [dict(w='Semua kata berurutan', m='listen and repeat penuh', n='Satu file: tiap kata, kalimat contohnya, lalu jeda untuk menirukan.', a='audio/v42-zh-semua.mp3')]
    for i, (hz, py, ar, cls, s, tr, note) in enumerate(V, 1):
        items.append(dict(w=word(hz, py).glyph(), m=ar, rd=[[hz, disp(py), ar, col(hz)]], n=note, a='audio/v42-zh-w%02d.mp3' % i))
    b1 = dict(t='pron', title='Dengar lalu tirukan: 15 kata + 4 kata pendukung', instr='Setiap audio: kata, jeda, kalimat contoh, jeda untuk menirukan, lalu kata sekali lagi. Putar ulang sesukamu.', items=items)
    pit = []
    for n, ((t, its), nt) in enumerate(zip(PAIRS, PAIR_NOTES), 1):
        w = ''.join(word(it[0], it[1]).glyph() for it in its)
        rd = [[hz, disp(py), ar, col(hz)] for hz, py, ar, s in its]
        pit.append(dict(w=w, m=t, rd=rd, n=nt + ' Tiap kata diikuti kalimat pendek.', a='audio/v42-zh-pair%d.mp3' % n))
    chk = ['Saya membedakan 打 dǎ (nada 3) dari 大 dà (nada 4), dan 游 yóu (nada 2) dari 有 yǒu (nada 3).',
           'Saya mengucap ü dengan bibir bulat pada 运动 yùn dòng, 女朋友 nǚ péng you, dan 鱼 yú, bukan “un”, “nu”, atau “yu” biasa.',
           'Saya mengucap 不 sebagai bú sebelum nada 4 (不累 bú lèi, 不快 bú kuài) dan bù sebelum nada 3 (不打 bù dǎ).',
           'Saya mengucap 你好 sebagai ní hǎo, 很好 sebagai hén hǎo, dan 水果 sebagai shuí guǒ (dua nada 3 berurutan).',
           'Saya membedakan akhiran -n dan -ng pada 身体 shēn tǐ, 运动 yùn dòng, dan 经常 jīng cháng.',
           'Saya bisa mengucap 我喜欢打篮球, 星期天我们在学校踢足球, 爸爸游泳很快, dan 运动对身体好 dengan lancar tanpa melihat teks.']
    b2 = dict(t='pron', title='Pasangan bunyi mirip', instr='Dengarkan perbedaannya, lalu tirukan.', items=pit, check=chk)
    return b1, b2


def build():
    b1, b2 = pron_blocks()
    data = {'tabs': [
        {'id': 'kartu', 'label': '1 · Kartu', 'blocks': [
            {'t': 'html', 'html': '<h3 lang="id">15 kata tema “Olahraga dan Badan Sehat” (+4 kata pendukung)</h3><p class="instr" lang="id">Tema sama dengan Listening 43 dan Grammar+Writing 42 hari ini. 15 kata inti, semuanya kata baru level HSK 2 yang ditandai di kartu: 运动, 跑步, 游泳, 篮球, 足球, 球, 打, 踢, 跳舞, 身体, 累, 快, 经常, 开始, dan 跑. Empat kartu terakhir (休息, 一起, 热, 慢) adalah kata pendukung yang sudah pernah diajarkan. Perhatikan pasangan kata kerja bola: 打 dǎ untuk basket dan 踢 tī untuk sepak bola. Pinyin memakai tanda nada; suku kata netral ditulis tanpa tanda (xiū xi). Warna tiap kata sama di hanzi, pinyin, arti, dan contoh.</p><div class="vcs">' + cards() + '</div>'},
            {'t': 'html', 'html': form_table()}]},
        {'id': 'pilihan', 'label': '2 · Pilihan ganda', 'blocks': [mcq_vocab()]},
        {'id': 'isian', 'label': '3 · Isian', 'blocks': [fills()]},
        {'id': 'lafal', 'label': '4 · Pelafalan', 'blocks': [{'t': 'html', 'html': fitur_table()}, b1, b2, pron_mcq()]},
    ]}
    shell = ROOT + '/vocab-8/2026-12/vocab-8_kamis_3_12_2026.html'
    sub = 'Fase 1, Senin 28 Desember 2026. 15 kata tema olahraga dan badan sehat (sama dengan Listening 43 hari ini) plus 4 kata pendukung, pilihan ganda, isian, dan bagian Pelafalan dengan audio “dengar lalu tirukan”.'
    how = ['Mulai dari tab Kartu: baca kata, pinyin, dan contoh. Tombol Pinyin On/Off menyembunyikan pinyin supaya kamu menguji diri; tombol Terjemahan menyembunyikan arti Indonesia. Warna kata tetap.',
           'Kerjakan Pilihan ganda dan Isian. Setiap jawaban salah dibahas: kenapa salah, jawaban benar, contoh, dan tip.',
           'Buka tab Pelafalan: putar audio, tirukan keras-keras, lalu centang daftar periksa. Daftar itu penilaian mandiri, bukan penilaian suara otomatis.']
    footer = ('Sumber/acuan: kosakata HSK 1 silabus 2025 (acuan daftar krmanik/HSK-3.0, dicek otomatis: 休息 dan 热 ada di HSK 1; ke-15 kata inti adalah kata baru HSK 2 dan ditandai; 一起 dan 慢 adalah kata HSK 2 yang sudah diajarkan); pinyin dan arti ditulis sendiri dan dicek ulang dengan pengetahuan sendiri. '
              'Kata pembanding di tab Pelafalan (大, 块, 有, 吃) hanya untuk latihan bunyi dan semuanya kata HSK 1. Audio: Kokoro TTS v1.1-zh (suara bawaan Mandarin); kualitas nada dari mesin TTS, jadi cocokkan juga dengan pinyin tertulis. Kelas dibuat dengan bantuan Claude.')
    shell_data_page(shell, OUT, 'Vocab 42 · Mandarin HSK 1 · Olahraga dan Badan Sehat', 'Vocab 42: Mandarin HSK 1 · Olahraga dan Badan Sehat', sub, how, footer, data)
    s = open(OUT, encoding='utf-8').read()
    old = """'<li><b>'+x[0]+'</b> <span class="rdr">'"""
    assert old in s
    s = s.replace(old, """'<li class="rw'+(x[3]?' w'+x[3]:'')+'"><b>'+x[0]+'</b> <span class="rdr">'""")
    open(OUT, 'w', encoding='utf-8').write(s)
    print('ok', OUT, len(s))


if __name__ == '__main__':
    os.makedirs(os.path.dirname(OUT), exist_ok=True); build()
