import sys, os, re
sys.path.insert(0, os.path.dirname(__file__))
import zhlib
from zhlib import *
from zh1208_s import *
from zh1208_v import *
ROOT = '/home/claude/vocab-1'
OUT = ROOT + '/vocab-14/2026-12/vocab-14_selasa_8_12_2026.html'
VD = {v[0]: v for v in V}
VD['会'] = ('会', 'huì', 'bisa; dapat', '', None, '', '')
VD['学习'] = ('学习', 'xué xí', 'belajar', '', None, '', '')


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
     (S('请问 ， 书店 在 哪儿 ？'), 'Qǐng wèn, shū diàn zài nǎr?', 'Formal: bertanya tempat dengan sopan kepada orang yang tidak dikenal', S('书店 在 哪儿 ？'), 'Shū diàn zài nǎr?', 'Sehari-hari: langsung, kepada teman'),
     (S('您 去 哪儿 ？'), 'Nín qù nǎr?', 'Formal: menanyakan tujuan orang yang dihormati', S('你 去 哪儿 ？'), 'Nǐ qù nǎr?', 'Sehari-hari: kepada teman sebaya'),
     (S('我 现在 在 学校 。'), 'Wǒ xiàn zài zài xué xiào.', 'Formal: pernyataan lengkap dengan 现在 (sekarang)', S('我 在 学校 呢 。'), 'Wǒ zài xué xiào ne.', 'Sehari-hari: 呢 di akhir membuat ucapan terdengar santai dan “sedang”'),
    ]
    r = ''.join('<tr><td>%s<br><span class="ir">%s</span><br><span class="ir" lang="id">%s</span></td><td>%s<br><span class="ir">%s</span><br><span class="ir" lang="id">%s</span></td></tr>' % (a.glyph(), ap, an, b.glyph(), bp, bn) for a, ap, an, b, bp, bn in rows)
    return '<h3 lang="id">Formal dan sehari-hari</h3><p class="instr" lang="id">Pasangan ungkapan untuk bertanya dan menyebut tempat: bentuk sopan dan ucapan santai.</p><div class="tw"><table><thead><tr><th>Formal</th><th>Sehari-hari</th></tr></thead><tbody>%s</tbody></table></div>' % r


def ex_for(hz):
    v = VD[hz]
    return ex(v[4], v[5])


def arti_q(target, distract, pos):
    order = list(distract); order.insert(pos, target)
    why = []
    for o in order:
        v = VD[o]
        if o == target: why.append('Benar. {%s:%s (%s)} = %s. %s' % (o, o, P(o), v[2], ex_for(o)))
        else: why.append('“%s” adalah arti {%s:%s (%s)}, bukan %s (%s). %s' % (v[2], o, o, P(o), target, P(target), ex_for(o)))
    return order, [kw(w) for w in why]


def hz_q(target, gloss, distract, pos):
    order = list(distract); order.insert(pos, target)
    why = []
    for o in order:
        v = VD[o]
        if o == target: why.append('Benar. {%s:%s (%s)} = %s. %s' % (o, o, P(o), v[2], ex_for(o)))
        else: why.append('{%s:%s (%s)} = %s, bukan “%s”. %s' % (o, o, P(o), v[2], gloss, ex_for(o)))
    return order, [kw(w) for w in why]


def mcq_vocab():
    qs = []
    def add(q, opts, ans, why, tip): qs.append(dict(q=q, opts=opts, ans=ans, why=why, tip=tip))
    s = lambda t, tr: ex(S(t), tr)
    o, w = arti_q('医院', ['学校', '商店', '书店'], 2)
    add('Apa arti %s (yī yuàn)?' % gl('医院'), [VD[x][2] for x in o], 2, w, '院 = gedung/kompleks. 医院 = rumah sakit; 电影院 = bioskop (gedung film).')
    o, w = arti_q('电影院', ['书店', '商店', '医院'], 0)
    add('Apa arti %s (diàn yǐng yuàn)?' % gl('电影院'), [VD[x][2] for x in o], 0, w, '电影 = film; 院 = gedung. Kata kerja yang cocok: 去电影院 (pergi ke bioskop).')
    o, w = hz_q('这儿', 'di sini', ['那儿', '哪儿', '里'], 1)
    add('Kata untuk “di sini” adalah …', [gl(x) for x in o], 1, w, '这 = ini → 这儿 di sini; 那 = itu → 那儿 di sana; 哪 = mana → 哪儿 di mana.')
    o, w = hz_q('哪儿', 'di mana', ['那儿', '这儿', '去'], 2)
    add('Kata tanya untuk “di mana” adalah …', [gl(x) for x in o], 2, w, '哪儿 (nada 3) = di mana? Jawabannya memakai 这儿 atau 那儿 atau nama tempat.')
    o, w = hz_q('回', 'pulang', ['去', '在', '到'], 3)
    add('Kata kerja untuk “pulang; kembali (ke)” adalah …', [gl(x) for x in o], 3, w, '回家 = pulang ke rumah; 去 = pergi ke tempat lain (去学校).')
    o, w = hz_q('里', 'di dalam', ['外边', '前', '后'], 0)
    add('Kata arah untuk “di dalam” adalah …', [gl(x) for x in o], 0, w, '里 = dalam; 外边 = luar; 前边 = depan; 后边 = belakang. Semuanya ditaruh sesudah tempat.')
    o, w = hz_q('书店', 'toko buku', ['商店', '学校', '医院'], 2)
    add('Kata benda untuk “toko buku” adalah …', [gl(x) for x in o], 2, w, '书 = buku, 店 = toko. 商店 = toko umum.')
    why = ['{去:去 (qù)} berarti “pergi (ke)”, ditaruh langsung sebelum tempat. ' + s('我 去 学校 。', '{我:Aku} {去:pergi} ke {学校:sekolah}.'),
           '{在:在 (zài)} berarti “berada di”: menyatakan posisi, bukan berpindah. ' + s('妈妈 在 家 。', '{妈妈:Ibu} {在:ada di} {家:rumah}.'),
           'Benar jika kalimatnya “Aku pergi ke sekolah”: 我去学校 memakai 去 + tempat. ' + s('我 去 学校 。', '{我:Aku} {去:pergi} ke {学校:sekolah}.'),
           '{哪儿:哪儿 (nǎr)} adalah kata tanya “di mana”, bukan kata kerja. ' + s('你 在 哪儿 ？', '{你:Kamu} {在:ada} di {哪儿:mana}?')]
    why[2] = why[2].replace('Benar jika kalimatnya “Aku pergi ke sekolah”: ', 'Benar. ')
    # urutan opsi: 在, 哪儿, 去, 里 -> jawab 去 di indeks 2
    why = [kw(why[1]), kw(why[3]), kw(why[2]), '{里:里 (lǐ)} berarti “di dalam”, kata arah yang ditaruh sesudah tempat, bukan kata kerja. ' + s('孩子 在 家 里 。', '{孩子:Anak} {在:ada} {里:di dalam} {家:rumah}.')]
    why[3] = kw(why[3])
    add('“Aku pergi ke sekolah” = 我___学校。 Mana yang tepat?', [gl(x) for x in ['在', '哪儿', '去', '里']], 2, why, '去 + tempat = pergi ke tempat itu; 在 + tempat = berada di tempat itu.')
    why = ['{去:去 (qù)} = pergi ke tempat lain. Untuk pulang ke rumah dipakai 回, bukan 去 (我去家 janggal). ' + s('我 去 学校 。', '{我:Aku} {去:pergi} ke {学校:sekolah}.'),
           'Benar. {回:回 (huí)} + 家 = pulang ke rumah. ' + s('我 回 家 。', '{我:Aku} {回:pulang} ke {家:rumah}.'),
           '{在:在 (zài)} = berada di, bukan pulang. 我在家 = “Aku ada di rumah”. ' + s('妈妈 在 家 。', '{妈妈:Ibu} {在:ada di} {家:rumah}.'),
           '{到:到 (dào)} = tiba di; tidak dipakai untuk “pulang” tanpa tempat tujuan yang disebut. ' + s('我 到 学校 了 。', '{我:Aku} {到:tiba di} {学校:sekolah}.')]
    add('“Aku pulang ke rumah” = 我___家。 Mana yang tepat?', [gl(x) for x in ['去', '回', '在', '到']], 1, [kw(x) for x in why], '回 = kembali ke tempat asal (家, 学校 dari sudut siswa).')
    why = ['{什么:什么 (shén me)} = apa; menanyakan benda, bukan tempat. ' + s('你 喝 什么 ？', '{你:Kamu} minum {什么:apa}?'),
           'Benar. {哪儿:哪儿 (nǎr)} = di mana: 你在哪儿？ ' + s('你 在 哪儿 ？', '{你:Kamu} {在:ada} di {哪儿:mana}?'),
           '{谁:谁 (shéi)} = siapa; menanyakan orang, bukan tempat. ' + s('他 是 谁 ？', '{他:Dia} adalah {谁:siapa}?'),
           '{几:几 (jǐ)} = berapa (jumlah kecil), bukan tempat. ' + s('你 几 岁 ？', '{你:Kamu} {几:berapa} tahun?')]
    add('“Kamu ada di mana?” = 你在___？ Mana yang tepat?', ['什么', '哪儿', '谁', '几'], 1, [kw(x) for x in why], 'Tempat ditanyakan dengan 哪儿, tanpa dipindah ke depan kalimat.')
    why = ['Benar. 里 ditaruh sesudah tempat: 学校里 = di dalam sekolah. ' + s('书店 在 学校 里 。', '{书店:Toko buku} {在:ada} {里:di dalam} {学校:sekolah}.'),
           'Salah: “di luar” adalah 外边. ' + s('他 在 学校 外边 。', '{他:Dia} {在:ada} {外边:di luar} {学校:sekolah}.'),
           'Salah: “di depan” adalah 前边. ' + s('医院 在 学校 前边 。', '{医院:Rumah sakit} {在:ada} {前边:di depan} {学校:sekolah}.'),
           'Salah: “di belakang” adalah 后边. ' + s('书店 在 医院 后边 。', '{书店:Toko buku} {在:ada} {后边:di belakang} {医院:rumah sakit}.')]
    add('Dalam 书店在学校里, kata 里 berarti …', ['di dalam', 'di luar', 'di depan', 'di belakang'], 0, [kw(x) for x in why], 'Kata arah ditaruh SESUDAH nama tempat: 学校里, 学校外边, 学校前边.')
    why = ['Salah: itu terjemahan 医院在学校后边 (belakang). ' + s('书店 在 医院 后边 。', '{书店:Toko buku} {在:ada} {后边:di belakang} {医院:rumah sakit}.'),
           'Benar. 医院在学校前边 = Rumah sakit di depan sekolah. ' + s('医院 在 学校 前边 。', '{医院:Rumah sakit} {在:ada} {前边:di depan} {学校:sekolah}.'),
           'Salah: kalimat itu tidak menyebut “di dalam”; itu 里. ' + s('孩子 在 家 里 。', '{孩子:Anak} {在:ada} {里:di dalam} {家:rumah}.'),
           'Salah: kalimat itu tidak menyebut “di luar”; itu 外边. ' + s('他 在 学校 外边 。', '{他:Dia} {在:ada} {外边:di luar} {学校:sekolah}.')]
    add('Arti 医院在学校前边 adalah …', ['Rumah sakit di belakang sekolah', 'Rumah sakit di depan sekolah', 'Rumah sakit di dalam sekolah', 'Rumah sakit di luar sekolah'], 1, [kw(x) for x in why], '前 = depan, 后 = belakang. Ditaruh sesudah tempat acuan.')
    return dict(t='mcq', title='Pilihan ganda: kosakata tempat dan arah', instr='Pilih satu jawaban. Pembahasan muncul setelah menjawab.', qs=qs)


def fills():
    qs = []
    def add(q, ans, show, e, hint, tip):
        qs.append(dict(q=q, ans=ans, show=show, e=kw(e), hint=hint, tip=tip))
    add('我去___。 (sekolah; pinyin tanpa nada atau hanzi)', ['xuexiao', '学校'], 'xué xiào (学校)', '“Sekolah” = {学校:学校}. ' + ex(S('我 去 学校 。'), '{我:Aku} {去:pergi} ke {学校:sekolah}.'), 'tanpa nada, spasi boleh', '去 + tempat = pergi ke tempat itu.')
    add('妈妈在___。 (rumah sakit; pinyin tanpa nada atau hanzi)', ['yiyuan', '医院'], 'yī yuàn (医院)', '“Rumah sakit” = {医院:医院}. ' + ex(S('妈妈 在 医院 。'), '{妈妈:Ibu} {在:ada di} {医院:rumah sakit}.'), 'tanpa nada, spasi boleh', 'yuan dibaca “yüan”; ejaan tanpa nada: yiyuan.')
    add('你想去___？ (mana; pinyin tanpa nada atau hanzi)', ['nar', 'na r', '哪儿', '哪'], 'nǎr (哪儿)', 'Kata tanya tempat = {哪儿:哪儿}. ' + ex(S('你 想 去 哪儿 ？'), '{你:Kamu} {想:mau} {去:pergi} ke {哪儿:mana}?'), 'tanpa nada', '哪儿 tetap di akhir kalimat, tidak dipindah ke depan.')
    add('我们去___吧。 (bioskop; pinyin tanpa nada atau hanzi)', ['dianyingyuan', '电影院'], 'diàn yǐng yuàn (电影院)', '“Bioskop” = {电影院:电影院}. ' + ex(S('我们 去 电影院 吧 。'), 'Ayo {我们:kita} {去:pergi} ke {电影院:bioskop}.'), 'tanpa nada, spasi boleh', '吧 di akhir = ajakan (“ayo”).')
    add('孩子在家___。 (di dalam; pinyin tanpa nada atau hanzi)', ['li', '里'], 'lǐ (里)', '“Di dalam” = {里:里}, ditaruh sesudah tempat. ' + ex(S('孩子 在 家 里 。'), '{孩子:Anak} {在:ada} {里:di dalam} {家:rumah}.'), 'tanpa nada', '家里 = di dalam rumah.')
    add('我___家。 (pulang; pinyin tanpa nada atau hanzi)', ['hui', '回'], 'huí (回)', '“Pulang” = {回:回}. ' + ex(S('我 回 家 。'), '{我:Aku} {回:pulang} ke {家:rumah}.'), 'tanpa nada', '回 huí (nada 2) ≠ 会 huì (nada 4, bisa).')
    return dict(t='fill', title='Isian', instr='Ketik jawaban lalu tekan Periksa. Pinyin tanpa nada diterima.', qs=qs)


def fitur_table():
    rows = ''
    for n, (t, nar, exs, note) in enumerate(FITUR, 1):
        cells = ', '.join('<span class="hw w%d">%s %s</span>' % (col(e), e, disp(zhlib.LEX[e])) for e in exs)
        rows += '<tr><td>%s</td><td>%s</td><td lang="id">%s<br><audio controls preload="metadata" src="audio/v14-zh-fitur%d.mp3" style="width:100%%;margin-top:6px"></audio></td></tr>' % (t, cells, note, n)
    return ('<h3 lang="id">Nada dan bunyi yang perlu dijaga</h3><p class="instr" lang="id">Tiap baris punya audio contoh cara ngomongnya: dengarkan, lalu tirukan saat jeda.</p>'
            '<div class="tw"><table><thead><tr><th>Fitur</th><th>Contoh hari ini</th><th>Catatan</th></tr></thead><tbody>%s</tbody></table></div>'
            '<p class="instr" lang="id">Pasangan yang paling sering tertukar hari ini: 哪儿 (nǎr) dan 那儿 (nàr), 商店 dan 书店, 回 (huí) dan 会 (huì), serta 学校 dan 学习. Latihan ada di bawah.</p>') % rows


def pron_blocks():
    items = [dict(w='Semua kata berurutan', m='listen and repeat penuh', n='Satu file: tiap kata, kalimat contohnya, lalu jeda untuk menirukan.', a='audio/v14-zh-semua.mp3')]
    for i, (hz, py, ar, cls, s, tr, note) in enumerate(V, 1):
        items.append(dict(w=word(hz, py).glyph(), m=ar, rd=[[hz, disp(py), ar, col(hz)]], n=note, a='audio/v14-zh-w%02d.mp3' % i))
    b1 = dict(t='pron', title='Dengar lalu tirukan: 15 kata + 4 kata pendukung', instr='Setiap audio: kata, jeda, kalimat contoh, jeda untuk menirukan, lalu kata sekali lagi. Putar ulang sesukamu.', items=items)
    pit = []
    for n, ((t, its), nt) in enumerate(zip(PAIRS, PAIR_NOTES), 1):
        w = ''.join(word(it[0], it[1]).glyph() for it in its)
        rd = [[hz, disp(py), ar, col(hz)] for hz, py, ar, s in its]
        pit.append(dict(w=w, m=t, rd=rd, n=nt + ' Tiap kata diikuti kalimat pendek.', a='audio/v14-zh-pair%d.mp3' % n))
    chk = ['Saya membedakan 哪儿 nǎr (nada 3, bertanya) dan 那儿 nàr (nada 4, “di sana”).',
           'Saya membedakan 回 huí (nada 2) dan 会 huì (nada 4).',
           'Saya mengucap 儿 sebagai -r yang menyatu: nǎr, zhèr, nàr (satu suku kata).',
           'Saya mengucap 去 qù dan 前 qián dengan q- berhembus, lidah rata, bibir tersenyum.',
           'Saya bisa mengucap 你在哪儿, 我去学校, dan 书店在学校里 dengan lancar tanpa melihat teks.']
    b2 = dict(t='pron', title='Pasangan bunyi mirip', instr='Dengarkan perbedaannya, lalu tirukan.', items=pit, check=chk)
    return b1, b2


def pron_mcq():
    qs = []
    def add(q, opts, ans, why, tip): qs.append(dict(q=q, opts=opts, ans=ans, why=[kw(w) for w in why], tip=tip))
    s = lambda t, tr: ex(S(t), tr)
    add('Pinyin yang tepat untuk %s (di mana?)' % gl('哪儿'), ['nǎr', 'nàr', 'nár', 'nār'], 0,
        ['Benar. 哪儿 = nǎr: nada 3 (rendah), kata tanya “di mana”. ' + ex_for('哪儿'),
         'nàr (nada 4) = 那儿 “di sana”, bukan kata tanya. ' + ex_for('那儿'),
         'nár (nada 2) salah; 哪儿 bernada 3. ' + ex_for('哪儿'),
         'nār (nada 1) salah; 哪儿 bernada 3. ' + ex_for('哪儿')], 'Kata tanya 哪 (nǎ) bernada 3; penunjuk 那 (nà) bernada 4.')
    add('回 (huí, “pulang”) dan 会 (huì, “bisa”) dibedakan oleh …', ['nada saja: huí nada 2, huì nada 4', 'huruf awal: h- vs k-', 'jumlah suku kata', 'tidak ada bedanya sama sekali'], 0,
        ['Benar. Bunyi huruf sama, nada beda: 回 huí naik (nada 2), 会 huì turun (nada 4). ' + ex(S('我 回 家 。'), '{我:Aku} {回:pulang} ke {家:rumah}.'),
         'Salah: keduanya berawalan h-. Yang beda hanya nada. ' + ex(S('我 会 做饭 。'), 'Aku bisa memasak.'),
         'Salah: keduanya satu suku kata. ' + ex(S('我 回 家 。'), '{我:Aku} {回:pulang} ke {家:rumah}.'),
         'Salah: bedanya ada, yaitu nada, dan arti beda total. ' + ex(S('我 会 做饭 。'), 'Aku bisa memasak.')], 'Dengarkan nadanya: naik (huí) vs turun (huì).')
    add('Kata mana yang berawalan q- (lidah rata, berhembus, bibir tersenyum)?', [gl('学校'), gl('去'), gl('在'), gl('医院')], 1,
        ['{学校:学校 (xué xiào)} berawalan x- (desis lembut), bukan q-. ' + ex_for('学校'),
         'Benar. {去:去 (qù)} berawalan q-. ' + ex_for('去'),
         '{在:在 (zài)} berawalan z- (tanpa hembusan), bukan q-. ' + ex_for('在'),
         '{医院:医院 (yī yuàn)} berawalan y-, bukan q-. ' + ex_for('医院')], 'q- berhembus dan bibir tersenyum; x- mirip tetapi desis, tanpa letupan.')
    add('Cara mengucap %s (nǐ hǎo) yang wajar adalah …' % S('你 好').glyph(), ['nǐ hǎo, keduanya nada 3 penuh', 'ní hǎo (suku pertama naik seperti nada 2)', 'nì hǎo (suku pertama turun)', 'nī hǎo (suku pertama tinggi datar)'], 1,
        ['Dua nada 3 berurutan tidak dibaca penuh keduanya; suku pertama menjadi naik. ' + ex(S('你 好 ！'), '{你:Kamu} {好:baik}!'),
         'Benar. Dua nada 3 berurutan: suku pertama dibaca naik (ní hǎo), tulisan pinyin tetap nǐ hǎo. ' + ex(S('你 好 ！'), '{你:Kamu} {好:baik}!'),
         'nì (nada 4) salah; 你 berubah menjadi naik, bukan turun. ' + ex(S('你 好 ！'), '{你:Kamu} {好:baik}!'),
         'nī (nada 1) salah; 你 bukan tinggi datar. ' + ex(S('你 好 ！'), '{你:Kamu} {好:baik}!')], 'Aturan: 3 + 3 → 2 + 3. Contoh lain: 我想 dibaca wó xiǎng.')
    return dict(t='mcq', title='Pilihan ganda: pelafalan', instr='Pilih satu jawaban. Pembahasan muncul setelah menjawab.', qs=qs)


def build():
    b1, b2 = pron_blocks()
    data = {'tabs': [
        {'id': 'kartu', 'label': '1 · Kartu', 'blocks': [
            {'t': 'html', 'html': '<h3 lang="id">15 kata tema “Tempat dan arah” (+4 kata pendukung)</h3><p class="instr" lang="id">Tema sama dengan Listening 15 dan Grammar+Writing 14 hari ini. 15 kata inti: 在, 哪儿, 这儿, 那儿, 去, 回, 学校, 医院, 商店, 书店, 电影院, 里, 外边, 前, dan 后. Empat kartu terakhir (到, 坐, 出租车, 超市) adalah kata pendukung. Semua kata ada di daftar HSK 1 silabus 2025 (前 dan 后 dipakai bersama 边 sebagai 前边 dan 后边; 边 juga HSK 1). Pinyin memakai tanda nada; suku kata netral ditulis tanpa tanda (wài bian); 儿 ditulis menyatu: nǎr. Warna tiap kata sama di hanzi, pinyin, arti, dan contoh.</p><div class="vcs">' + cards() + '</div>'},
            {'t': 'html', 'html': form_table()}]},
        {'id': 'pilihan', 'label': '2 · Pilihan ganda', 'blocks': [mcq_vocab()]},
        {'id': 'isian', 'label': '3 · Isian', 'blocks': [fills()]},
        {'id': 'lafal', 'label': '4 · Pelafalan', 'blocks': [{'t': 'html', 'html': fitur_table()}, b1, b2, pron_mcq()]},
    ]}
    shell = ROOT + '/vocab-8/2026-12/vocab-8_kamis_3_12_2026.html'
    sub = 'Fase 1, Selasa 8 Desember 2026. 15 kata tema tempat dan arah (sama dengan Listening 15 hari ini) plus 4 kata pendukung, pilihan ganda, isian, dan bagian Pelafalan dengan audio “dengar lalu tirukan”.'
    how = ['Mulai dari tab Kartu: baca kata, pinyin, dan contoh. Tombol Pinyin On/Off menyembunyikan pinyin supaya kamu menguji diri; tombol Terjemahan menyembunyikan arti Indonesia. Warna kata tetap.',
           'Kerjakan Pilihan ganda dan Isian. Setiap jawaban salah dibahas: kenapa salah, jawaban benar, contoh, dan tip.',
           'Buka tab Pelafalan: putar audio, tirukan keras-keras, lalu centang daftar periksa. Daftar itu penilaian mandiri, bukan penilaian suara otomatis.']
    footer = ('Sumber/acuan: kosakata HSK 1 silabus 2025 (acuan daftar krmanik/HSK-3.0, dicek otomatis: semua kata ada di HSK 1); pinyin dan arti ditulis sendiri dan dicek ke daftar Mandarin Bean. '
              'Kata pembanding di tab Pelafalan (会, 学习) hanya untuk latihan bunyi dan juga ada di HSK 1. Audio: Kokoro TTS v1.1-zh (suara bawaan Mandarin); kualitas nada dari mesin TTS, jadi cocokkan juga dengan pinyin tertulis. Kelas dibuat dengan bantuan Claude.')
    shell_data_page(shell, OUT, 'Vocab 14 · Mandarin HSK 1 · Tempat dan Arah', 'Vocab 14: Mandarin HSK 1 · Tempat dan Arah', sub, how, footer, data)
    s = open(OUT, encoding='utf-8').read()
    old = """'<li><b>'+x[0]+'</b> <span class="rdr">'"""
    assert old in s
    s = s.replace(old, """'<li class="rw'+(x[3]?' w'+x[3]:'')+'"><b>'+x[0]+'</b> <span class="rdr">'""")
    open(OUT, 'w', encoding='utf-8').write(s)
    print('ok', OUT, len(s))


if __name__ == '__main__':
    os.makedirs(os.path.dirname(OUT), exist_ok=True); build()
