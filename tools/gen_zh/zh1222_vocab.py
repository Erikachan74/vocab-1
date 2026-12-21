"""Halaman Vocab-34 Mandarin (Selasa 22 Des 2026): Belajar Mandarin dan Mengenal Tiongkok."""
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zhlib
from zhlib import *
from zh1222_v_s import *
from zh1222_v import *
ROOT = '/home/claude/work-zh'
OUT = ROOT + '/vocab-34/2026-12/vocab-34_selasa_22_12_2026.html'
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
     (S('请问 ， 您 学习 汉语 吗 ？'), '', 'Formal: menanyakan apakah orang yang dihormati belajar bahasa Mandarin, dengan 请问 dan 您', S('你 学习 汉语 吗 ？'), '', 'Sehari-hari: 你学习汉语吗？ langsung, tanpa 请问 dan 您'),
     (S('我 觉得 汉语 非常 好玩儿 。'), '', 'Formal: pendapat dengan 非常 (sangat)', S('我 觉得 汉语 很 好玩儿 。'), '', 'Sehari-hari: 很 lebih umum dalam percakapan'),
     (S('请问 ， 您 知道 他 的 名字 吗 ？'), '', 'Formal: menanyakan sopan apakah ia tahu nama seseorang', S('你 知道 他 叫 什么 吗 ？'), '', 'Sehari-hari: 你知道他叫什么吗？ = kamu tahu dia bernama siapa?'),
    ]
    r = ''.join('<tr><td>%s<br><span class="ir">%s</span><br><span class="ir" lang="id">%s</span></td><td>%s<br><span class="ir">%s</span><br><span class="ir" lang="id">%s</span></td></tr>' % (a.glyph(), a.py, an, b.glyph(), b.py, bn) for a, ap, an, b, bp, bn in rows)
    return '<h3 lang="id">Formal dan sehari-hari</h3><p class="instr" lang="id">Pasangan ungkapan seputar belajar bahasa Mandarin: bentuk sopan kepada orang yang dihormati dan ucapan santai antarteman.</p><div class="tw"><table><thead><tr><th>Formal</th><th>Sehari-hari</th></tr></thead><tbody>%s</tbody></table></div>' % r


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
    o, w = arti_q('学习', ['写', '少', '朋友'], 1)
    add('Apa arti %s (xué xí)?' % gl('学习'), [VD[x][2] for x in o], 1, w, '学习 = belajar. 写 = menulis, 少 = sedikit, 朋友 = teman: bukan kegiatan belajar.')
    o, w = arti_q('少', ['一些', '非常', '知道'], 3)
    add('Apa arti %s (shǎo) dalam 这里的人很少?' % gl('少'), [VD[x][2] for x in o], 3, w, '少 = sedikit (lawan 多). 一些 = beberapa, 非常 = sangat, 知道 = tahu.')
    o, w = hz_q('去年', 'tahun lalu', ['今年', '明年', '年'], 0)
    add('Kata untuk “tahun lalu” adalah …', [gl(x) for x in o], 0, w, '去年 qù nián = tahun lalu; 今年 = tahun ini; 明年 = tahun depan; 年 = tahun (umum).')
    o, w = hz_q('知道', 'tahu', ['觉得', '认识', '看见'], 2)
    add('Kata untuk “tahu” adalah …', [gl(x) for x in o], 2, w, '知道 = tahu (informasi). 觉得 = merasa, 认识 = berkenalan, 看见 = melihat.')
    o, w = hz_q('非常', 'sangat', ['少', '一些', '学习'], 3)
    add('Kata untuk “sangat” adalah …', [gl(x) for x in o], 3, w, '非常 fēi cháng = sangat, ditaruh sebelum kata sifat: 非常好.')
    o, w = cloze_q('觉得', ['知道', '看见', '认识'], 0, 'kata kerja untuk menyatakan pendapat (merasa)')
    add('“Aku merasa bahasa Mandarin menyenangkan.” = 我___汉语很好玩儿。', [gl(x) for x in o], 0, w, '觉得 = merasa / menurutku; dipakai sebelum pendapat.')
    o, w = cloze_q('一些', ['少', '非常', '国'], 1, 'kata jumlah sebelum kata benda (beberapa)')
    add('“Aku tahu beberapa aksara Han.” = 我知道___汉字。', [gl(x) for x in o], 1, w, '一些 + kata benda = beberapa …. 少 dipakai sebagai kata sifat: 人很少.')
    o, w = cloze_q('明年', ['去年', '今年', '年'], 3, 'kata waktu “tahun depan”')
    add('“Tahun depan aku ingin pergi ke Tiongkok.” = ___我想去中国。', [gl(x) for x in o], 3, w, 'Urutan: 去年 (lalu) → 今年 (ini) → 明年 (depan).')
    o, w = cloze_q('国', ['年', '少', '汉字'], 2, 'kata benda “negara”')
    add('“Kamu orang negara mana?” = 你是哪___人？', [gl(x) for x in o], 2, w, '哪国人 = orang negara mana; 中国人 = orang Tiongkok.')
    o, w = cloze_q('年', ['国', '少', '朋友'], 0, 'penggolong waktu “tahun” (lama belajar)')
    add('“Aku sudah belajar bahasa Mandarin satu tahun.” = 我学习汉语一___了。', [gl(x) for x in o], 0, w, '一年 = satu tahun (lama waktu); 岁 dipakai untuk umur: 二十岁.')
    return dict(t='mcq', title='Pilihan ganda: kosakata belajar bahasa Mandarin dan Tiongkok', instr='Pilih satu jawaban. Pembahasan muncul setelah menjawab.', qs=qs)


def fills():
    qs = []
    def add(q, ans, show, e, hint, tip):
        qs.append(dict(q=q, ans=ans, show=show, e=kw(e), hint=hint, tip=tip))
    add('我在学校___汉语。 (belajar; tulis dua suku kata; pinyin tanpa nada atau hanzi)', ['xuexi', '学习', 'xue xi'], 'xué xí (学习)', '“Belajar” = {学习:学习}. ' + ex(S('我 在 学校 学习 汉语 。'), '{我:Aku} {在:di} {学校:sekolah} {学习:belajar} {汉语:bahasa Mandarin}.'), 'tanpa nada, spasi boleh', '学习 = belajar.')
    add('你会说___吗？ (bahasa Mandarin; tulis dua suku kata; pinyin tanpa nada atau hanzi)', ['hanyu', '汉语', 'han yu'], 'hàn yǔ (汉语)', '“Bahasa Mandarin” = {汉语:汉语}. ' + ex(S('你 会 说 汉语 吗 ？'), '{你:Kamu} {会:bisa} {说:berbicara} {汉语:bahasa Mandarin} kah?'), 'tanpa nada, spasi boleh', '汉语 = bahasa Mandarin.')
    add('___我在中国。 (tahun lalu; tulis dua suku kata; pinyin tanpa nada atau hanzi)', ['quunian', 'qunian', '去年', 'qu nian'], 'qù nián (去年)', '“Tahun lalu” = {去年:去年}. ' + ex(S('去年 我 在 学校 。'), '{去年:Tahun lalu} {我:aku} {在:di} {学校:sekolah}.'), 'tanpa nada, spasi boleh', '去年 = tahun lalu.')
    add('我___她的名字。 (tahu; tulis dua suku kata; pinyin tanpa nada atau hanzi)', ['zhidao', '知道', 'zhi dao'], 'zhī dao (知道)', '“Tahu” = {知道:知道}. ' + ex(S('我 知道 她 的 名字 。'), '{我:Aku} {知道:tahu} {她:dia} punya {名字:nama}.'), 'tanpa nada, spasi boleh', '知道 = tahu.')
    add('今天天气___好。 (sangat; tulis dua suku kata; pinyin tanpa nada atau hanzi)', ['feichang', '非常', 'fei chang'], 'fēi cháng (非常)', '“Sangat” = {非常:非常}. ' + ex(S('今天 天气 非常 好 。'), '{今天:Hari ini} {天气:cuaca} {非常:sangat} {好:baik}.'), 'tanpa nada, spasi boleh', '非常 + kata sifat.')
    add('这里的人很___。 (sedikit; pinyin tanpa nada atau hanzi)', ['shao', '少'], 'shǎo (少)', '“Sedikit” = {少:少}. ' + ex(S('这里 的 人 很 少 。'), '{这里:Di sini} orang {很:sangat} {少:sedikit}.'), 'tanpa nada', '少 = sedikit; 多 = banyak.')
    return dict(t='fill', title='Isian', instr='Ketik jawaban lalu tekan Periksa. Pinyin tanpa nada diterima.', qs=qs)


def pron_mcq():
    qs = []
    def add(q, opts, ans, why, tip): qs.append(dict(q=q, opts=opts, ans=ans, why=[kw(w) for w in why], tip=tip))
    add('Pinyin yang tepat untuk %s (bahasa Mandarin) adalah …' % gl('汉语'), ['hàn yǔ', 'hán yǔ', 'hàn yú', 'kàn yǔ'], 0,
        ['Benar. 汉语 = hàn yǔ: hàn nada 4 (turun), yǔ nada 3 (rendah). ' + ex(S('你 会 说 汉语 吗 ？'), '{你:Kamu} {会:bisa} {说:berbicara} {汉语:bahasa Mandarin} kah?'),
         'hán (nada 2) salah; 汉 bernada 4 (turun).',
         'yú (nada 2) salah; 语 bernada 3 (rendah).',
         'kàn memakai k- (berhembus); 汉 memakai h- (dari tenggorokan).'], 'hàn yǔ: turun lalu rendah. h- bukan k-.')
    add('Pinyin yang tepat untuk %s (tahun lalu) adalah …' % gl('去年'), ['qù nián', 'qú nián', 'qù nín', 'jù nián'], 0,
        ['Benar. 去年 = qù nián: qù nada 4 (turun), nián nada 2 (naik). ' + ex(S('去年 我 在 学校 。'), '{去年:Tahun lalu} {我:aku} {在:di} {学校:sekolah}.'),
         'qú (nada 2) salah; 去 bernada 4 (turun).',
         'nín berakhir -n tanpa “ia”; 年 dibaca nián (-ian = “yen”).',
         'jù memakai j- (tanpa hembusan); 去 memakai q- (dengan hembusan).'], 'qù nián: turun lalu naik. q- berhembus, nián = “nyen”.')
    add('Pinyin yang tepat untuk %s (sedikit) adalah …' % gl('少'), ['shǎo', 'xiǎo', 'shāo', 'sào'], 0,
        ['Benar. 少 = shǎo: nada 3 (rendah), sh- lidah menggulung. ' + ex(S('这里 的 人 很 少 。'), '{这里:Di sini} orang {很:sangat} {少:sedikit}.'),
         'xiǎo adalah 小 (kecil); 少 memakai sh-, bukan x-.',
         'shāo (nada 1) salah; 少 bernada 3 (rendah).',
         'sào memakai s- (rata) dan nada 4; 少 memakai sh- dan nada 3.'], '少 shǎo (sedikit) lawan 小 xiǎo (kecil): sh- lawan x-.')
    add('Pinyin yang tepat untuk %s (melihat) adalah …' % gl('看见'), ['kàn jiàn', 'gàn jiàn', 'kàn qiàn', 'kān jiàn'], 0,
        ['Benar. 看见 = kàn jiàn: dua nada 4 (turun, turun). ' + ex(S('我 看见 他 了 。'), '{我:Aku} {看见:melihat} {他:dia} sudah.'),
         'gàn memakai g- (tanpa hembusan); 看 memakai k- (berhembus kuat).',
         'qiàn memakai q-; 见 memakai j-: jiàn.',
         'kān (nada 1) salah; 看 bernada 4 (turun).'], 'kàn jiàn: k- berhembus, j- tanpa hembusan; keduanya nada 4.')
    add('很少 (hěn shǎo) diucapkan …', ['hén shǎo', 'hěn sháo', 'hèn shǎo', 'hēn shǎo'], 0,
        ['Benar. Dua nada 3 berurutan: suku pertama berubah menjadi nada 2 (hén), suku kedua tetap nada 3 (shǎo). ' + ex(S('这里 的 人 很 少 。'), '{这里:Di sini} orang {很:sangat} {少:sedikit}.'),
         'Suku kedua tidak berubah nada; yang berubah suku pertama.',
         'Tidak ada perubahan ke nada 4; nada 3 + nada 3 menjadi nada 2 + nada 3.',
         'Nada 1 tidak terjadi; aturannya: nada 3 + nada 3 → nada 2 + nada 3.'], 'Nada 3 + nada 3: yang pertama naik. Sama pada 你好 ní hǎo.')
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
        rows += '<tr><td>%s</td><td>%s</td><td lang="id">%s<br><audio controls preload="metadata" src="audio/v34-zh-fitur%d.mp3" style="width:100%%;margin-top:6px"></audio></td></tr>' % (t, cells, note, n)
    return ('<h3 lang="id">Nada dan bunyi yang perlu dijaga</h3><p class="instr" lang="id">Tiap baris punya audio contoh cara ngomongnya: dengarkan, lalu tirukan saat jeda.</p>'
            '<div class="tw"><table><thead><tr><th>Fitur</th><th>Contoh hari ini</th><th>Catatan</th></tr></thead><tbody>%s</tbody></table></div>'
            '<p class="instr" lang="id">Pasangan yang paling sering tertukar hari ini: 做 (zuò) dan 坐 (zuò, bunyinya sama persis), 事 (shì) dan 是 (shì, sama persis), 能 (néng) dan 您 (nín), serta 先生 (xiān sheng) dan 学生 (xué sheng). Latihan ada di bawah.</p>') % rows


def pron_blocks():
    items = [dict(w='Semua kata berurutan', m='listen and repeat penuh', n='Satu file: tiap kata, kalimat contohnya, lalu jeda untuk menirukan.', a='audio/v34-zh-semua.mp3')]
    for i, (hz, py, ar, cls, s, tr, note) in enumerate(V, 1):
        items.append(dict(w=word(hz, py).glyph(), m=ar, rd=[[hz, disp(py), ar, col(hz)]], n=note, a='audio/v34-zh-w%02d.mp3' % i))
    b1 = dict(t='pron', title='Dengar lalu tirukan: 15 kata + 4 kata pendukung', instr='Setiap audio: kata, jeda, kalimat contoh, jeda untuk menirukan, lalu kata sekali lagi. Putar ulang sesukamu.', items=items)
    pit = []
    for n, ((t, its), nt) in enumerate(zip(PAIRS, PAIR_NOTES), 1):
        w = ''.join(word(it[0], it[1]).glyph() for it in its)
        rd = [[hz, disp(py), ar, col(hz)] for hz, py, ar, s in its]
        pit.append(dict(w=w, m=t, rd=rd, n=nt + ' Tiap kata diikuti kalimat pendek.', a='audio/v34-zh-pair%d.mp3' % n))
    chk = ['Saya membedakan x- (学 xué, 写 xiě) dan sh- (少 shǎo), serta zh- (中 zhōng, 知 zhī) dan z- (字 zì).',
           'Saya membedakan akhiran -n (今年 jīn nián, 您 nín) dan -ng (明年 míng nián, 非常 fēi cháng).',
           'Saya mengucap 很少 sebagai hén shǎo dan 你好 sebagai ní hǎo (dua nada 3 berurutan).',
           'Saya mengucap 一 sebagai yì sebelum nada 1, 2, 3 (一些 yì xiē, 一年 yì nián) dan yí sebelum nada 4 (一个 yí ge).',
           'Saya mengucap suku netral pada 知道 zhī dao, 觉得 jué de, dan 朋友 péng you dengan ringan dan pendek.',
           'Saya bisa mengucap 我学习汉语, 去年我在学校, 明年我想去中国, dan 我觉得汉语很好玩儿 dengan lancar tanpa melihat teks.']
    b2 = dict(t='pron', title='Pasangan bunyi mirip', instr='Dengarkan perbedaannya, lalu tirukan.', items=pit, check=chk)
    return b1, b2


def build():
    b1, b2 = pron_blocks()
    data = {'tabs': [
        {'id': 'kartu', 'label': '1 · Kartu', 'blocks': [
            {'t': 'html', 'html': '<h3 lang="id">15 kata tema “Belajar Mandarin dan Mengenal Tiongkok” (+4 kata pendukung)</h3><p class="instr" lang="id">Tema sama dengan Listening 35 dan Grammar+Writing 34 hari ini. 15 kata inti: 学习, 汉语, 中文, 中国, 国, 年, 去年, 今年, 明年, 知道, 觉得, 非常, 看见, 一些, dan 少. Empat kartu terakhir (汉字, 写, 朋友, 认识) adalah kata pendukung yang sudah pernah diajarkan. Semua kata inti ada di daftar HSK 1 silabus 2025; sebagian (学习, 汉语, 朋友, 认识) pernah muncul sebagai kata pendukung, tetapi belum pernah menjadi kartu inti. Pinyin memakai tanda nada; suku kata netral ditulis tanpa tanda (zhī dao). Warna tiap kata sama di hanzi, pinyin, arti, dan contoh.</p><div class="vcs">' + cards() + '</div>'},
            {'t': 'html', 'html': form_table()}]},
        {'id': 'pilihan', 'label': '2 · Pilihan ganda', 'blocks': [mcq_vocab()]},
        {'id': 'isian', 'label': '3 · Isian', 'blocks': [fills()]},
        {'id': 'lafal', 'label': '4 · Pelafalan', 'blocks': [{'t': 'html', 'html': fitur_table()}, b1, b2, pron_mcq()]},
    ]}
    shell = ROOT + '/vocab-8/2026-12/vocab-8_kamis_3_12_2026.html'
    sub = 'Fase 1, Selasa 22 Desember 2026. 15 kata tema belajar bahasa Mandarin dan mengenal Tiongkok (sama dengan Listening 35 hari ini) plus 4 kata pendukung, pilihan ganda, isian, dan bagian Pelafalan dengan audio “dengar lalu tirukan”.'
    how = ['Mulai dari tab Kartu: baca kata, pinyin, dan contoh. Tombol Pinyin On/Off menyembunyikan pinyin supaya kamu menguji diri; tombol Terjemahan menyembunyikan arti Indonesia. Warna kata tetap.',
           'Kerjakan Pilihan ganda dan Isian. Setiap jawaban salah dibahas: kenapa salah, jawaban benar, contoh, dan tip.',
           'Buka tab Pelafalan: putar audio, tirukan keras-keras, lalu centang daftar periksa. Daftar itu penilaian mandiri, bukan penilaian suara otomatis.']
    footer = ('Sumber/acuan: kosakata HSK 1 silabus 2025 (acuan daftar krmanik/HSK-3.0, dicek otomatis: semua kata inti ada di HSK 1); pinyin dan arti ditulis sendiri dan dicek ulang dengan pengetahuan sendiri. '
              'Kata pembanding di tab Pelafalan (小, 您, 听见) hanya untuk latihan bunyi dan juga ada di HSK 1. Audio: Kokoro TTS v1.1-zh (suara bawaan Mandarin); kualitas nada dari mesin TTS, jadi cocokkan juga dengan pinyin tertulis. Kelas dibuat dengan bantuan Claude.')
    shell_data_page(shell, OUT, 'Vocab 34 · Mandarin HSK 1 · Belajar Mandarin dan Mengenal Tiongkok', 'Vocab 34: Mandarin HSK 1 · Belajar Mandarin dan Mengenal Tiongkok', sub, how, footer, data)
    s = open(OUT, encoding='utf-8').read()
    old = """'<li><b>'+x[0]+'</b> <span class="rdr">'"""
    assert old in s
    s = s.replace(old, """'<li class="rw'+(x[3]?' w'+x[3]:'')+'"><b>'+x[0]+'</b> <span class="rdr">'""")
    open(OUT, 'w', encoding='utf-8').write(s)
    print('ok', OUT, len(s))


if __name__ == '__main__':
    os.makedirs(os.path.dirname(OUT), exist_ok=True); build()
