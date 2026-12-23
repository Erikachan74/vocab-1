"""Halaman Vocab-38 Mandarin (Kamis 24 Des 2026): Di Restoran: Memesan Makanan."""
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zhlib
from zhlib import *
from zh1224_v_s import *
from zh1224_v import *
ROOT = '/home/claude/work-zh'
OUT = ROOT + '/vocab-38/2026-12/vocab-38_kamis_24_12_2026.html'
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
     (S('请问 ， 您 几 位 ？'), '', 'Formal: pelayan bertanya sopan jumlah tamu, dengan 请问 dan 您', S('几 位 ？'), '', 'Sehari-hari: 几位？ singkat saja; pelayan di tempat ramai sering hanya berkata begini'),
     (S('请问 ， 您 想 点 什么 菜 ？'), '', 'Formal: menanyakan pesanan dengan 请问, 您, dan 点菜', S('你 想 吃 什么 ？'), '', 'Sehari-hari: 你想吃什么？ langsung, antarteman'),
     (S('不好意思 ， 请问 洗手间 在 哪里 ？'), '', 'Formal: menyapa dengan 不好意思 lalu bertanya sopan dengan 请问', S('洗手间 在 哪里 ？'), '', 'Sehari-hari: 洗手间在哪里？ tanpa 不好意思 dan 请问'),
    ]
    r = ''.join('<tr><td>%s<br><span class="ir">%s</span><br><span class="ir" lang="id">%s</span></td><td>%s<br><span class="ir">%s</span><br><span class="ir" lang="id">%s</span></td></tr>' % (a.glyph(), a.py, an, b.glyph(), b.py, bn) for a, ap, an, b, bp, bn in rows)
    return '<h3 lang="id">Formal dan sehari-hari</h3><p class="instr" lang="id">Pasangan ungkapan di restoran: bentuk sopan dari pelayan atau kepada pelayan, dan ucapan santai antarteman.</p><div class="tw"><table><thead><tr><th>Formal</th><th>Sehari-hari</th></tr></thead><tbody>%s</tbody></table></div>' % r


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
    o, w = arti_q('饭馆', ['午饭', '包子', '洗手间'], 1)
    add('Apa arti %s (fàn guǎn)?' % gl('饭馆'), [VD[x][2] for x in o], 1, w, '饭馆 = restoran. 午饭 = makan siang, 包子 = bakpao, 洗手间 = toilet.')
    o, w = arti_q('位', ['最', '就', '慢'], 2)
    add('Apa fungsi %s (wèi) dalam 几位？' % gl('位'), [VD[x][2] for x in o], 2, w, '位 = penggolong sopan untuk orang: 几位？ = berapa orang? 最 = paling, 就 = kalau begitu, 慢 = pelan.')
    o, w = hz_q('绿茶', 'teh hijau', ['奶茶', '咖啡', '面'], 3)
    add('Kata untuk “teh hijau” adalah …', [gl(x) for x in o], 3, w, '绿茶 lǜ chá = teh hijau; 奶茶 = teh susu; 咖啡 = kopi.')
    o, w = hz_q('洗手间', 'toilet', ['饭馆', '午饭', '包子'], 0)
    add('Kata untuk “toilet; kamar kecil” adalah …', [gl(x) for x in o], 0, w, '洗手间 = ruang cuci tangan = toilet. 饭馆 = restoran.')
    o, w = arti_q('肉', ['鱼', '面', '包子'], 1)
    add('Apa arti %s (ròu)?' % gl('肉'), [VD[x][2] for x in o], 1, w, '肉 = daging. 鱼 = ikan, 面 = mi, 包子 = bakpao.')
    o, w = hz_q('不好意思', 'permisi; maaf (ringan)', ['好吃', '多少', '菜'], 2)
    add('Ungkapan untuk memanggil pelayan atau minta maaf ringan adalah …', [gl(x) for x in o], 2, w, '不好意思 = permisi/maaf ringan, lebih ringan daripada 对不起.')
    o, w = cloze_q('最', ['就', '慢', '位'], 0, 'kata “paling” sebelum 喜欢')
    add('“Aku paling suka ikan.” = 我___喜欢吃鱼。', [gl(x) for x in o], 0, w, '最 + 喜欢 = paling suka. 最 diletakkan sebelum kata sifat atau kata kerja perasaan.')
    o, w = cloze_q('慢', ['最', '就', '位'], 2, 'kata “pelan” sebelum 一点儿')
    add('“Tolong bicara pelan sedikit.” = 请___一点儿说。', [gl(x) for x in o], 2, w, '慢一点儿 = pelan sedikit. Lawannya 快 (cepat).')
    o, w = cloze_q('位', ['最', '就', '面'], 1, 'penggolong sopan untuk orang')
    add('“Permisi, berapa orang?” = 请问，几___？', [gl(x) for x in o], 1, w, '几位 = berapa orang (sopan). 位 adalah penggolong, bukan kata sifat atau kata keterangan.')
    o, w = cloze_q('就', ['最', '慢', '肉'], 3, 'kata “kalau begitu” sebelum 要')
    add('“Kalau begitu aku ambil yang ini.” = 我___要这个。', [gl(x) for x in o], 3, w, '就 + 要 = langsung mau / kalau begitu mau. 就 dan 九 (jiǔ, sembilan) hanya beda nada.')
    return dict(t='mcq', title='Pilihan ganda: kosakata di restoran', instr='Pilih satu jawaban. Pembahasan muncul setelah menjawab.', qs=qs)


def fills():
    qs = []
    def add(q, ans, show, e, hint, tip):
        qs.append(dict(q=q, ans=ans, show=show, e=kw(e), hint=hint, tip=tip))
    add('中午，我在饭馆吃___。 (makan siang; tulis dua suku kata; pinyin tanpa nada atau hanzi)', ['wufan', '午饭', 'wu fan'], 'wǔ fàn (午饭)', '“Makan siang” = {午饭:午饭}. ' + ex(S('中午 ， 我 在 饭馆 吃 午饭 。'), '{中午:Siang hari}, {我:aku} {在:di} {饭馆:restoran} {吃:makan} {午饭:makan siang}.'), 'tanpa nada, spasi boleh', '午饭 = makan siang.')
    add('我们去___吃午饭。 (restoran; tulis dua suku kata; pinyin tanpa nada atau hanzi)', ['fanguan', '饭馆', 'fan guan'], 'fàn guǎn (饭馆)', '“Restoran” = {饭馆:饭馆}. ' + ex(S('我们 去 饭馆 吃 午饭 。'), '{我们:Kami} {去:pergi ke} {饭馆:restoran} {吃:makan} {午饭:makan siang}.'), 'tanpa nada, spasi boleh', '饭馆 = restoran.')
    add('我想喝___，你呢？ (kopi; tulis dua suku kata; pinyin tanpa nada atau hanzi)', ['kafei', '咖啡', 'ka fei'], 'kā fēi (咖啡)', '“Kopi” = {咖啡:咖啡}. ' + ex(S('我 想 喝 咖啡 ， 你 呢 ？'), '{我:Aku} {想:ingin} {喝:minum} {咖啡:kopi}, {你:kamu}?'), 'tanpa nada, spasi boleh', '咖啡 = kopi.')
    add('我最喜欢吃___。 (ikan; satu huruf; pinyin tanpa nada atau hanzi)', ['yu', '鱼'], 'yú (鱼)', '“Ikan” = {鱼:鱼}. ' + ex(S('我 最 喜欢 吃 鱼 。'), '{我:Aku} {最:paling} {喜欢:suka} {吃:makan} {鱼:ikan}.'), 'tanpa nada', '鱼 = ikan (yú), bukan 雨 yǔ (hujan).')
    add('请问，___在哪里？ (toilet; tulis tiga suku kata; pinyin tanpa nada atau hanzi)', ['xishoujian', '洗手间', 'xi shou jian'], 'xǐ shǒu jiān (洗手间)', '“Toilet” = {洗手间:洗手间}. ' + ex(S('请问 ， 洗手间 在 哪里 ？'), '{请问:Permisi}, {洗手间:toilet} {在:ada} di {哪里:mana}?'), 'tanpa nada, spasi boleh', '洗手间 = toilet.')
    add('我要两个___。 (bakpao; tulis dua suku kata; pinyin tanpa nada atau hanzi)', ['baozi', '包子', 'bao zi'], 'bāo zi (包子)', '“Bakpao” = {包子:包子}. ' + ex(S('我 要 两 个 包子 。'), '{我:Aku} {要:mau} {两:dua} {个:buah} {包子:bakpao}.'), 'tanpa nada, spasi boleh', '包子 = bakpao.')
    return dict(t='fill', title='Isian', instr='Ketik jawaban lalu tekan Periksa. Pinyin tanpa nada diterima.', qs=qs)


def pron_mcq():
    qs = []
    def add(q, opts, ans, why, tip): qs.append(dict(q=q, opts=opts, ans=ans, why=[kw(w) for w in why], tip=tip))
    add('Pinyin yang tepat untuk %s (kopi) adalah …' % gl('咖啡'), ['kā fēi', 'kǎ fēi', 'kā féi', 'gā fēi'], 0,
        ['Benar. 咖啡 = kā fēi: dua nada 1 (tinggi datar, tinggi datar). ' + ex(S('我 想 喝 咖啡 ， 你 呢 ？'), '{我:Aku} {想:ingin} {喝:minum} {咖啡:kopi}, {你:kamu}?'),
         'kǎ (nada 3) salah; 咖 bernada 1 (tinggi datar).',
         'féi (nada 2) salah; 啡 bernada 1 (tinggi datar).',
         'gā memakai g- (tanpa hembusan); 咖 memakai k- (berhembus kuat).'], 'kā fēi: dua nada tinggi datar. k- berhembus kuat.')
    add('Pinyin yang tepat untuk %s (teh hijau) adalah …' % gl('绿茶'), ['lǜ chá', 'lù chá', 'lǚ chá', 'lǜ cá'], 0,
        ['Benar. 绿茶 = lǜ chá: 绿 nada 4 dengan ü (bibir bulat), 茶 nada 2. ' + ex(S('爸爸 喜欢 喝 绿茶 。'), '{爸爸:Ayah} {喜欢:suka} {喝:minum} {绿茶:teh hijau}.'),
         'lù memakai u biasa; 绿 memakai ü (bibir bulat, lidah di depan), ditulis lǜ.',
         'lǚ (nada 3) salah; 绿 bernada 4 (turun).',
         'cá memakai c- (lidah rata); 茶 memakai ch- (lidah menggulung): chá.'], '绿 lǜ: l- + ü, nada 4. 茶 chá: ch- menggulung, nada 2.')
    add('Pinyin yang tepat untuk %s (ikan) adalah …' % gl('鱼'), ['yú', 'yǔ', 'yù', 'yū'], 0,
        ['Benar. 鱼 = yú: nada 2 (naik). ' + ex(S('我 最 喜欢 吃 鱼 。'), '{我:Aku} {最:paling} {喜欢:suka} {吃:makan} {鱼:ikan}.'),
         'yǔ (nada 3) adalah bunyi 雨 (hujan); 鱼 bernada 2 (naik).',
         'yù (nada 4) salah; 鱼 bernada 2 (naik).',
         'yū (nada 1) salah; 鱼 bernada 2 (naik).'], '鱼 yú naik; 雨 yǔ rendah. Sama-sama ü, beda nada.')
    add('洗手间 (xǐ shǒu jiān) diucapkan …', ['xí shǒu jiān', 'xǐ shǒu jiān', 'xí shóu jiān', 'xì shǒu jiān'], 0,
        ['Benar. Dua nada 3 berurutan (xǐ shǒu): suku pertama dibaca nada 2 (xí), suku kedua tetap rendah; jiān nada 1. ' + ex(S('请问 ， 洗手间 在 哪里 ？'), '{请问:Permisi}, {洗手间:toilet} {在:ada} di {哪里:mana}?'),
         'Ditulis xǐ shǒu jiān, tetapi diucapkan xí shǒu jiān karena dua nada 3 berurutan.',
         'shóu salah; suku kedua tetap nada 3 rendah (shǒu).',
         'xì (nada 4) salah; 洗 aslinya nada 3 dan berubah menjadi nada 2, bukan nada 4.'], 'Dua nada 3 berurutan: yang pertama naik. xǐ shǒu → xí shǒu.')
    add('不好意思 (bù hǎo yì si) diucapkan …', ['bù hǎo yì si', 'bú hǎo yì si', 'bù hǎo yì sì', 'bù háo yì si'], 0,
        ['Benar. 不 tetap bù sebelum nada 3 (hǎo); yì nada 4 dan si netral. ' + ex(S('不好意思 ， 我们 要 点 菜 。'), '{不好意思:Permisi}, {我们:kami} {要:mau} {点:memesan} {菜:makanan}.'),
         'bú hanya dipakai sebelum nada 4 (misalnya 不要 bú yào); sebelum hǎo tetap bù.',
         'Suku terakhir 思 si netral, ringan dan pendek, bukan nada 4.',
         '好 hǎo bernada 3 (rendah); hǎo tidak berubah di sini karena suku sesudahnya nada 4.'], '不 + nada 4 → bú; selain itu bù. 不好意思 = bù hǎo yì si.')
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
        rows += '<tr><td>%s</td><td>%s</td><td lang="id">%s<br><audio controls preload="metadata" src="audio/v38-zh-fitur%d.mp3" style="width:100%%;margin-top:6px"></audio></td></tr>' % (t, cells, note, n)
    return ('<h3 lang="id">Nada dan bunyi yang perlu dijaga</h3><p class="instr" lang="id">Tiap baris punya audio contoh cara ngomongnya: dengarkan, lalu tirukan saat jeda.</p>'
            '<div class="tw"><table><thead><tr><th>Fitur</th><th>Contoh hari ini</th><th>Catatan</th></tr></thead><tbody>%s</tbody></table></div>'
            '<p class="instr" lang="id">Pasangan yang paling sering tertukar hari ini: 再 (zài, lagi) dan 在 (zài, di; bunyinya sama persis), 送 (sòng) dan 说 (shuō), 过 (guò) dan 国 (guó), serta 大 (dà) dan 太 (tài). Latihan ada di bawah.</p>') % rows


def pron_blocks():
    items = [dict(w='Semua kata berurutan', m='listen and repeat penuh', n='Satu file: tiap kata, kalimat contohnya, lalu jeda untuk menirukan.', a='audio/v38-zh-semua.mp3')]
    for i, (hz, py, ar, cls, s, tr, note) in enumerate(V, 1):
        items.append(dict(w=word(hz, py).glyph(), m=ar, rd=[[hz, disp(py), ar, col(hz)]], n=note, a='audio/v38-zh-w%02d.mp3' % i))
    b1 = dict(t='pron', title='Dengar lalu tirukan: 15 kata + 4 kata pendukung', instr='Setiap audio: kata, jeda, kalimat contoh, jeda untuk menirukan, lalu kata sekali lagi. Putar ulang sesukamu.', items=items)
    pit = []
    for n, ((t, its), nt) in enumerate(zip(PAIRS, PAIR_NOTES), 1):
        w = ''.join(word(it[0], it[1]).glyph() for it in its)
        rd = [[hz, disp(py), ar, col(hz)] for hz, py, ar, s in its]
        pit.append(dict(w=w, m=t, rd=rd, n=nt + ' Tiap kata diikuti kalimat pendek.', a='audio/v38-zh-pair%d.mp3' % n))
    chk = ['Saya membedakan 鱼 yú (nada 2) dari 雨 yǔ (nada 3), dan 就 jiù (nada 4) dari 九 jiǔ (nada 3).',
           'Saya mengucap ü dengan bibir bulat pada 绿茶 lǜ chá, 鱼 yú, dan 女朋友 nǚ péng you, bukan “lu” atau “yu” biasa.',
           'Saya mengucap 不 sebagai bù sebelum nada 1, 2, 3 (不吃, 不好意思) dan bú sebelum nada 4 (不要 bú yào).',
           'Saya mengucap 洗手间 sebagai xí shǒu jiān, 你好 sebagai ní hǎo, dan 很好 sebagai hén hǎo (dua nada 3 berurutan).',
           'Saya mengucap suku netral pada 包子 bāo zi, 饺子 jiǎo zi, dan 不好意思 bù hǎo yì si dengan ringan dan pendek.',
           'Saya bisa mengucap 我们去饭馆吃午饭, 请问洗手间在哪里, 我最喜欢吃鱼, dan 请慢一点儿说 dengan lancar tanpa melihat teks.']
    b2 = dict(t='pron', title='Pasangan bunyi mirip', instr='Dengarkan perbedaannya, lalu tirukan.', items=pit, check=chk)
    return b1, b2


def build():
    b1, b2 = pron_blocks()
    data = {'tabs': [
        {'id': 'kartu', 'label': '1 · Kartu', 'blocks': [
            {'t': 'html', 'html': '<h3 lang="id">15 kata tema “Di Restoran: Memesan Makanan” (+4 kata pendukung)</h3><p class="instr" lang="id">Tema sama dengan Listening 39 dan Grammar+Writing 38 hari ini. 15 kata inti: 饭馆, 午饭, 包子, 位, 咖啡, 奶茶, 绿茶, 鱼, 肉, 面, 最, 就, 慢, 不好意思, dan 洗手间. Empat kartu terakhir (菜, 要, 好吃, 多少) adalah kata pendukung yang sudah pernah diajarkan. Kata baru dari level HSK 2 ditandai di kartu: semua kata inti kecuali 午饭 dan 包子 (keduanya HSK 1). Catatan: 菜单 (càidān, menu) dan 服务员 (fúwùyuán, pelayan) baru muncul di level yang lebih tinggi, jadi hari ini kita memakai 点 + 菜 untuk memesan dan 请问 untuk memanggil pelayan; 一杯 (satu gelas) dan 好喝 juga belum diajarkan. Pinyin memakai tanda nada; suku kata netral ditulis tanpa tanda (bāo zi). Warna tiap kata sama di hanzi, pinyin, arti, dan contoh.</p><div class="vcs">' + cards() + '</div>'},
            {'t': 'html', 'html': form_table()}]},
        {'id': 'pilihan', 'label': '2 · Pilihan ganda', 'blocks': [mcq_vocab()]},
        {'id': 'isian', 'label': '3 · Isian', 'blocks': [fills()]},
        {'id': 'lafal', 'label': '4 · Pelafalan', 'blocks': [{'t': 'html', 'html': fitur_table()}, b1, b2, pron_mcq()]},
    ]}
    shell = ROOT + '/vocab-8/2026-12/vocab-8_kamis_3_12_2026.html'
    sub = 'Fase 1, Kamis 24 Desember 2026. 15 kata tema di restoran dan memesan makanan (sama dengan Listening 39 hari ini) plus 4 kata pendukung, pilihan ganda, isian, dan bagian Pelafalan dengan audio “dengar lalu tirukan”.'
    how = ['Mulai dari tab Kartu: baca kata, pinyin, dan contoh. Tombol Pinyin On/Off menyembunyikan pinyin supaya kamu menguji diri; tombol Terjemahan menyembunyikan arti Indonesia. Warna kata tetap.',
           'Kerjakan Pilihan ganda dan Isian. Setiap jawaban salah dibahas: kenapa salah, jawaban benar, contoh, dan tip.',
           'Buka tab Pelafalan: putar audio, tirukan keras-keras, lalu centang daftar periksa. Daftar itu penilaian mandiri, bukan penilaian suara otomatis.']
    footer = ('Sumber/acuan: kosakata HSK 1 silabus 2025 (acuan daftar krmanik/HSK-3.0, dicek otomatis: 午饭 dan 包子 ada di HSK 1; 13 kata inti lain adalah kata baru HSK 2 dan ditandai); pinyin dan arti ditulis sendiri dan dicek ulang dengan pengetahuan sendiri. '
              'Kata pembanding di tab Pelafalan (雨, 九, 忙, 晚饭) hanya untuk latihan bunyi dan ada di HSK 1. Audio: Kokoro TTS v1.1-zh (suara bawaan Mandarin); kualitas nada dari mesin TTS, jadi cocokkan juga dengan pinyin tertulis. Kelas dibuat dengan bantuan Claude.')
    shell_data_page(shell, OUT, 'Vocab 38 · Mandarin HSK 1 · Di Restoran: Memesan Makanan', 'Vocab 38: Mandarin HSK 1 · Di Restoran: Memesan Makanan', sub, how, footer, data)
    s = open(OUT, encoding='utf-8').read()
    old = """'<li><b>'+x[0]+'</b> <span class="rdr">'"""
    assert old in s
    s = s.replace(old, """'<li class="rw'+(x[3]?' w'+x[3]:'')+'"><b>'+x[0]+'</b> <span class="rdr">'""")
    open(OUT, 'w', encoding='utf-8').write(s)
    print('ok', OUT, len(s))


if __name__ == '__main__':
    os.makedirs(os.path.dirname(OUT), exist_ok=True); build()
