"""Halaman Vocab-48 Mandarin (Kamis 31 Des 2026): Tahun Baru: Kilas Balik dan Rencana."""
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zhlib
from zhlib import *
from zh1231_v_s import *
from zh1231_v import *
ROOT = '/tmp/work-zh'
OUT = ROOT + '/vocab-48/2026-12/vocab-48_kamis_31_12_2026.html'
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
     (S('请问 ， 您 去年 在 哪儿 工作 ？'), '', 'Formal: menanyakan tempat kerja tahun lalu dengan 请问 dan 您', S('你 去年 在 哪儿 工作 ？'), '', 'Sehari-hari: langsung antarteman, tanpa 请问 dan 您'),
     (S('老师 ， 您 新年 快乐 ！'), '', 'Formal: ucapan selamat tahun baru kepada guru dengan 您', S('新年 快乐 ！'), '', 'Sehari-hari: ucapan singkat antarteman atau keluarga'),
     (S('认识 您 很 高兴 ， 请问 您 明年 有 时间 吗 ？'), '', 'Formal: perkenalan dan menanyakan waktu dengan sopan', S('认识 你 很 高兴 ， 明年 你 有 时间 吗 ？'), '', 'Sehari-hari: bentuk 你 yang akrab'),
    ]
    r = ''.join('<tr><td>%s<br><span class="ir">%s</span><br><span class="ir" lang="id">%s</span></td><td>%s<br><span class="ir">%s</span><br><span class="ir" lang="id">%s</span></td></tr>' % (a.glyph(), a.py, an, b.glyph(), b.py, bn) for a, ap, an, b, bp, bn in rows)
    return '<h3 lang="id">Formal dan sehari-hari</h3><p class="instr" lang="id">Pasangan ungkapan seputar tahun baru: bentuk sopan kepada guru atau orang yang baru dikenal, dan ucapan santai antarteman.</p><div class="tw"><table><thead><tr><th>Formal</th><th>Sehari-hari</th></tr></thead><tbody>%s</tbody></table></div>' % r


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
    o, w = arti_q('去年', ['今年', '明年', '年'], 2)
    add('Apa arti %s (qù nián)?' % gl('去年'), [VD[x][2] for x in o], 2, w, '去年 = tahun lalu; 今年 = tahun ini; 明年 = tahun depan; 年 = tahun.')
    o, w = arti_q('家人', ['朋友', '认识', '爱'], 1)
    add('Apa arti %s (jiā rén)?' % gl('家人'), [VD[x][2] for x in o], 1, w, '家人 = anggota keluarga; 朋友 = teman; 认识 = mengenal; 爱 = mencintai.')
    o, w = arti_q('认识', ['学习', '工作', '希望'], 0)
    add('Apa arti %s (rèn shi)?' % gl('认识'), [VD[x][2] for x in o], 0, w, '认识 = mengenal / berkenalan; 学习 = belajar; 工作 = bekerja; 希望 = berharap.')
    o, w = arti_q('钱', ['时间', '新', '爱'], 3)
    add('Apa arti %s (qián)?' % gl('钱'), [VD[x][2] for x in o], 3, w, '钱 = uang; 时间 = waktu; 新 = baru; 爱 = mencintai. 钱 dan 前 (depan) bunyinya sama.')
    o, w = hz_q('新年', 'tahun baru', ['新', '年', '今年'], 1)
    add('Kata untuk “tahun baru” adalah …', [gl(x) for x in o], 1, w, '新年 xīn nián = tahun baru (新 + 年); 新 = baru; 年 = tahun; 今年 = tahun ini.')
    o, w = hz_q('时间', 'waktu', ['年', '钱', '工作'], 2)
    add('Kata untuk “waktu” adalah …', [gl(x) for x in o], 2, w, '时间 shí jiān = waktu; 年 = tahun; 钱 = uang; 工作 = bekerja.')
    o, w = cloze_q('明年', ['今年', '去年', '新年'], 0, 'kata waktu masa depan karena kalimat berisi rencana 想去')
    add('“Tahun depan aku ingin pergi ke Tiongkok.” = ___我想去中国。', [gl(x) for x in o], 0, w, '明年 = tahun depan (rencana); 去年 = tahun lalu; 今年 = tahun ini.')
    o, w = cloze_q('学习', ['工作', '认识', '爱'], 3, 'kata kerja “belajar” sebelum 汉语')
    add('“Aku ingin belajar bahasa Mandarin.” = 我想___汉语。', [gl(x) for x in o], 3, w, '学习汉语 = belajar bahasa Mandarin; 工作汉语 tidak ada artinya.')
    o, w = cloze_q('快乐', ['新', '希望', '高兴'], 1, 'kata sifat “bahagia” sesudah 新年 sebagai ucapan tetap')
    add('“Selamat tahun baru!” = 新年___！', [gl(x) for x in o], 1, w, '新年快乐 = selamat tahun baru (ucapan tetap). 新年高兴 tidak dipakai sebagai ucapan.')
    o, w = cloze_q('爱', ['学习', '工作', '认识'], 2, 'kata kerja “mencintai” dengan objek 家人')
    add('“Aku mencintai keluargaku.” = 我___我的家人。', [gl(x) for x in o], 2, w, '爱 + orang = mencintai; 认识 = mengenal (bukan mencintai).')
    return dict(t='mcq', title='Pilihan ganda: kosakata tahun baru, kilas balik, dan rencana', instr='Pilih satu jawaban. Pembahasan muncul setelah menjawab.', qs=qs)


def fills():
    qs = []
    def add(q, ans, show, hz, hint, tip):
        v = VD[hz]
        qs.append(dict(q=q, ans=ans, show=show, e=kw('“%s” = {%s:%s}. ' % (v[2].split(';')[0], hz, hz)) + ex(v[4], v[5]), hint=hint, tip=tip))
    add('___年我在学校学习。 (tahun lalu; satu huruf di depan 年; pinyin tanpa nada atau hanzi)', ['qu', '去'], 'qù (去) → 去年 qù nián', '去年', 'tanpa nada', '去年 = tahun lalu; 去 = pergi.')
    add('新年___！ (bahagia; dua suku kata; pinyin tanpa nada atau hanzi)', ['kuaile', '快乐', 'kuai le'], 'kuài lè (快乐)', '快乐', 'tanpa nada, spasi boleh', '新年快乐 = selamat tahun baru.')
    add('明天你有___吗？ (waktu; dua suku kata; pinyin tanpa nada atau hanzi)', ['shijian', '时间', 'shi jian'], 'shí jiān (时间)', '时间', 'tanpa nada, spasi boleh', '有时间 = punya waktu.')
    add('我___很多新朋友。 (mengenal / berkenalan dengan; dua suku kata; pinyin tanpa nada atau hanzi)', ['renshi', '认识', 'ren shi'], 'rèn shi (认识)', '认识', 'tanpa nada, spasi boleh', '认识 + orang = mengenal atau berkenalan.')
    add('我想去中国___汉语。 (belajar; dua suku kata; pinyin tanpa nada atau hanzi)', ['xuexi', '学习', 'xue xi'], 'xué xí (学习)', '学习', 'tanpa nada, spasi boleh', '学习汉语 = belajar bahasa Mandarin.')
    return dict(t='fill', title='Isian', instr='Ketik jawaban lalu tekan Periksa. Pinyin tanpa nada diterima, kecuali soal yang meminta hanzi.', qs=qs)


def pron_mcq():
    qs = []
    def add(q, opts, ans, why, tip): qs.append(dict(q=q, opts=opts, ans=ans, why=[kw(w) for w in why], tip=tip))
    add('Pinyin yang tepat untuk %s (uang) adalah …' % gl('钱'), ['qián', 'qiān', 'jián', 'xián'], 0,
        ['Benar. 钱 = qián: q- berhembus, nada 2 (naik), -ian = “yen”. ' + ex(S('今年 我 有 一些 钱 。'), '{今年:Tahun ini} {我:aku} {有:punya} {一些:sedikit} {钱:uang}.'),
         'qiān (nada 1, datar) adalah bunyi 千 (ribu); 钱 bernada 2 (naik).',
         'jián memakai j- (tanpa hembusan); 钱 memakai q- (berhembus).',
         'xián memakai x- (tidak berhembus, desis); 钱 memakai q- (letupan berhembus).'], '钱 qián: q- berhembus, naik; bunyinya sama dengan 前 qián.')
    add('Pinyin yang tepat untuk %s (baru) adalah …' % gl('新'), ['xīn', 'xīng', 'shīn', 'xín'], 0,
        ['Benar. 新 = xīn: x- lidah rata, nada 1 (tinggi datar), berakhir -n. ' + ex(S('我 有 一 个 新 手机 。'), '{我:Aku} {有:punya} satu {手机:ponsel} {新:baru}.'),
         'xīng berakhir -ng; 新 berakhir -n. xīng adalah bunyi 星 (bintang; 星期).',
         'shīn memakai sh- (lidah menggulung); 新 memakai x- (lidah rata, bibir tersenyum).',
         'xín (nada 2) salah; 新 bernada 1 (tinggi datar).'], '新 xīn: x-, nada 1, akhiran -n.')
    add('Pinyin yang tepat untuk %s (tahun lalu) adalah …' % gl('去年'), ['qù nián', 'qù niǎn', 'jù nián', 'qú nián'], 0,
        ['Benar. 去年 = qù nián: qù nada 4 (turun) + nián nada 2 (naik). ' + ex(S('去年 我 在 学校 学习 。'), '{去年:Tahun lalu} {我:aku} {在:di} {学校:sekolah} {学习:belajar}.'),
         'niǎn (nada 3) salah; 年 bernada 2 (naik).',
         'jù memakai j- (tanpa hembusan); 去 memakai q- (berhembus): qù.',
         'qú (nada 2) salah; 去 bernada 4 (turun tegas).'], '去年 qù nián: turun lalu naik.')
    add('Pinyin yang tepat untuk %s (belajar) adalah …' % gl('学习'), ['xué xí', 'xuě xí', 'xué xì', 'sué xí'], 0,
        ['Benar. 学习 = xué xí: dua nada 2 (naik) berurutan; x- lidah rata. ' + ex(S('我 想 学习 汉语 。'), '{我:Aku} {想:ingin} {学习:belajar} {汉语:bahasa Mandarin}.'),
         'xuě (nada 3) salah; 学 bernada 2 (naik).',
         'xì (nada 4) salah; 习 bernada 2 (naik): xí.',
         'sué memakai s- (desis gigi); 学 memakai x- (lidah rata, bibir tersenyum).'], '学习 xué xí: naik, naik; x- lidah rata.')
    add('Pinyin yang tepat untuk %s (bahagia; selamat) adalah …' % gl('快乐'), ['kuài lè', 'kuài yuè', 'guài lè', 'kuǎi lè'], 0,
        ['Benar. 快乐 = kuài lè: dua nada 4 (turun) berurutan; k- berhembus. ' + ex(S('新年 快乐 ！'), '{新年:Tahun baru} {快乐:bahagia}! (= Selamat tahun baru!)'),
         'yuè adalah bacaan lain 乐 pada 音乐 (musik); pada 快乐 dibaca lè.',
         'guài memakai g- (tanpa hembusan); 快 memakai k- (berhembus): kuài.',
         'kuǎi (nada 3) salah; 快 bernada 4 (turun).'], '快乐 kuài lè: dua nada turun; 乐 di sini dibaca lè.')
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
        rows += '<tr><td>%s</td><td>%s</td><td lang="id">%s<br><audio controls preload="metadata" src="audio/v48-zh-fitur%d.mp3" style="width:100%%;margin-top:6px"></audio></td></tr>' % (t, cells, note, n)
    return ('<h3 lang="id">Nada dan bunyi yang perlu dijaga</h3><p class="instr" lang="id">Tiap baris punya audio contoh cara ngomongnya: dengarkan, lalu tirukan saat jeda.</p>'
            '<div class="tw"><table><thead><tr><th>Fitur</th><th>Contoh hari ini</th><th>Catatan</th></tr></thead><tbody>%s</tbody></table></div>'
            '<p class="instr" lang="id">Pasangan yang paling sering tertukar hari ini: 今年 (jīn nián) dan 今天 (jīn tiān), 钱 (qián) dan 前 (qián), 新 (xīn) dan 星期 (xīng qī), serta 学 (xué) dan 写 (xiě). Latihan ada di bawah.</p>') % rows


def pron_blocks():
    items = [dict(w='Semua kata berurutan', m='listen and repeat penuh', n='Satu file: tiap kata, kalimat contohnya, lalu jeda untuk menirukan.', a='audio/v48-zh-semua.mp3')]
    for i, (hz, py, ar, cls, s, tr, note) in enumerate(V, 1):
        items.append(dict(w=word(hz, py).glyph(), m=ar, rd=[[hz, disp(py), ar, col(hz)]], n=note, a='audio/v48-zh-w%02d.mp3' % i))
    b1 = dict(t='pron', title='Dengar lalu tirukan: 15 kata + 4 kata pendukung', instr='Setiap audio: kata, jeda, kalimat contoh, jeda untuk menirukan, lalu kata sekali lagi. Putar ulang sesukamu.', items=items)
    pit = []
    for n, ((t, its), nt) in enumerate(zip(PAIRS, PAIR_NOTES), 1):
        w = ''.join(word(it[0], it[1]).glyph() for it in its)
        rd = [[hz, disp(py), ar, col(hz)] for hz, py, ar, s in its]
        pit.append(dict(w=w, m=t, rd=rd, n=nt + ' Tiap kata diikuti kalimat pendek.', a='audio/v48-zh-pair%d.mp3' % n))
    chk = ['Saya membedakan 今年 jīn nián dari 今天 jīn tiān (suku kedua nián naik, tiān datar), dan 新 xīn (-n) dari 星 xīng (-ng).',
           'Saya mengucap 钱 qián (q- berhembus, naik) dengan jelas, dan tahu bahwa 前 qián bunyinya sama.',
           'Saya mengucap 不 sebagai bú sebelum nada 4 (不去 bú qù, 不爱 bú ài) dan bù sebelum nada 3 (不想 bù xiǎng).',
           'Saya mengucap 一年 sebagai yì nián, 一些 sebagai yì xiē, dan 一个 sebagai yí gè (一 berubah nada sesuai suku kata sesudahnya).',
           'Saya mengucap 你好 sebagai ní hǎo, 很想 sebagai hén xiǎng, dan 我想 sebagai wó xiǎng (dua nada 3 berurutan).',
           'Saya bisa mengucap 去年我在学校学习, 今年我在公司工作, 明年我想去中国, dan 新年快乐 dengan lancar tanpa melihat teks.']
    b2 = dict(t='pron', title='Pasangan bunyi mirip', instr='Dengarkan perbedaannya, lalu tirukan.', items=pit, check=chk)
    return b1, b2


def build():
    b1, b2 = pron_blocks()
    data = {'tabs': [
        {'id': 'kartu', 'label': '1 · Kartu', 'blocks': [
            {'t': 'html', 'html': '<h3 lang="id">15 kata tema “Tahun Baru: Kilas Balik dan Rencana” (+4 kata pendukung)</h3><p class="instr" lang="id">Tema sama dengan Listening 49 dan Grammar+Writing 48 hari ini. 15 kata inti: 13 kata HSK 1 (今年, 去年, 明年, 新, 新年, 年, 家人, 学习, 工作, 时间, 认识, 爱, 钱) dan 2 kata baru HSK 2 yang ditandai di kartu: 快乐 dan 希望. 新年 adalah kata majemuk dari 新 + 年 (keduanya HSK 1). Empat kartu terakhir (朋友, 高兴, 想, 现在) adalah kata pendukung HSK 1 yang sudah pernah diajarkan. Perhatikan urutan 去年 (lalu), 今年 (ini), 明年 (depan) dan dua arti 想 (ingin dan merindukan). Pinyin memakai tanda nada; suku kata netral ditulis tanpa tanda (rèn shi). Warna tiap kata sama di hanzi, pinyin, arti, dan contoh.</p><div class="vcs">' + cards() + '</div>'},
            {'t': 'html', 'html': form_table()}]},
        {'id': 'pilihan', 'label': '2 · Pilihan ganda', 'blocks': [mcq_vocab()]},
        {'id': 'isian', 'label': '3 · Isian', 'blocks': [fills()]},
        {'id': 'lafal', 'label': '4 · Pelafalan', 'blocks': [{'t': 'html', 'html': fitur_table()}, b1, b2, pron_mcq()]},
    ]}
    shell = ROOT + '/vocab-8/2026-12/vocab-8_kamis_3_12_2026.html'
    sub = 'Fase 1, Kamis 31 Desember 2026. 15 kata tema tahun baru, kilas balik, dan rencana (sama dengan Listening 49 hari ini) plus 4 kata pendukung, pilihan ganda, isian, dan bagian Pelafalan dengan audio “dengar lalu tirukan”.'
    how = ['Mulai dari tab Kartu: baca kata, pinyin, dan contoh. Tombol Pinyin On/Off menyembunyikan pinyin supaya kamu menguji diri; tombol Terjemahan menyembunyikan arti Indonesia. Warna kata tetap.',
           'Kerjakan Pilihan ganda dan Isian. Setiap jawaban salah dibahas: kenapa salah, jawaban benar, contoh, dan tip.',
           'Buka tab Pelafalan: putar audio, tirukan keras-keras, lalu centang daftar periksa. Daftar itu penilaian mandiri, bukan penilaian suara otomatis.']
    footer = ('Sumber/acuan: kosakata HSK 1 silabus 2025 (acuan daftar krmanik/HSK-3.0, dicek otomatis: 13 dari 15 kata inti ada di HSK 1; 快乐 dan 希望 adalah kata baru HSK 2 dan ditandai; 新年 = 新 + 年); pinyin dan arti ditulis sendiri dan dicek ulang dengan pengetahuan sendiri. '
              'Kata pembanding di tab Pelafalan (今天, 前, 星期, 写) hanya untuk latihan bunyi dan semuanya kata HSK 1. Audio: Kokoro TTS v1.1-zh (suara bawaan Mandarin); kualitas nada dari mesin TTS, jadi cocokkan juga dengan pinyin tertulis. Kelas dibuat dengan bantuan Claude.')
    shell_data_page(shell, OUT, 'Vocab 48 · Mandarin HSK 1 · Tahun Baru: Kilas Balik dan Rencana', 'Vocab 48: Mandarin HSK 1 · Tahun Baru: Kilas Balik dan Rencana', sub, how, footer, data)
    s = open(OUT, encoding='utf-8').read()
    old = """'<li><b>'+x[0]+'</b> <span class="rdr">'"""
    assert old in s
    s = s.replace(old, """'<li class="rw'+(x[3]?' w'+x[3]:'')+'"><b>'+x[0]+'</b> <span class="rdr">'""")
    open(OUT, 'w', encoding='utf-8').write(s)
    print('ok', OUT, len(s))


if __name__ == '__main__':
    os.makedirs(os.path.dirname(OUT), exist_ok=True); build()
