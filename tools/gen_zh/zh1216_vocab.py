"""Halaman Vocab-26 Mandarin (Rabu 16 Des 2026): Bepergian: Naik Kendaraan."""
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zhlib
from zhlib import *
from zh1216_v_s import *
from zh1216_v import *
ROOT = '/home/claude/vocab-1'
OUT = ROOT + '/vocab-26/2026-12/vocab-26_rabu_16_12_2026.html'
VD = {v[0]: v for v in V}
def _ex(hz, py, ar, s, tr):
    VD[hz] = (hz, py, ar, '', s, tr, '')
_ex('家', 'jiā', 'rumah; keluarga', S('我 在 家 。'), '{我:Aku} {在:di} {家:rumah}.')
_ex('学校', 'xué xiào', 'sekolah', S('我 在 学校 学习 。'), '{我:Aku} {在:di} {学校:sekolah} {学习:belajar}.')
_ex('商店', 'shāng diàn', 'toko', S('我 想 去 商店 。'), '{我:Aku} {想:ingin} {去:pergi} ke {商店:toko}.')
_ex('医院', 'yī yuàn', 'rumah sakit', S('我 在 医院 工作 。'), '{我:Aku} {在:di} {医院:rumah sakit} {工作:bekerja}.')
_ex('什么', 'shén me', 'apa', S('你 想 吃 什么 ？'), '{你:Kamu} {想:ingin} {吃:makan} {什么:apa}?')
_ex('哪里', 'nǎ lǐ', 'di mana', S('你 住 在 哪里 ？'), '{你:Kamu} {住:tinggal} {在:di} {哪里:mana}?')
_ex('几', 'jǐ', 'berapa (jumlah kecil)', S('现在 几 点 ？'), '{现在:Sekarang} {几:jam} {点:berapa}?')
_ex('会', 'huì', 'bisa; mampu', S('我 会 说 汉语 。'), '{我:Aku} {会:bisa} {说:berbicara} {汉语:bahasa Mandarin}.')
_ex('做', 'zuò', 'membuat; memasak', S('妈妈 在 做 饭 。'), '{妈妈:Ibu} {在:sedang} {做:memasak} {饭:nasi}.')
_ex('看', 'kàn', 'melihat; menonton', S('我们 去 电影院 看 电影 吧 。'), '{我们:Kita} {去:pergi} ke {电影院:bioskop} {看:menonton} {电影:film} yuk.')
_ex('这', 'zhè', 'ini', S('这 是 我 的 书 。'), '{这:Ini} {是:adalah} {我:milikku} {书:buku}.')
_ex('都', 'dōu', 'semua; semuanya', S('我们 都 是 学生 。'), '{我们:Kami} {都:semuanya} {是:adalah} {学生:pelajar}.')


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
     (S('请问 ， 坐 出租车 到 饭店 要 多少 钱 ？'), '', 'Formal: bertanya tarif dengan sopan (请问 = permisi)', S('坐 出租车 到 饭店 多少 钱 ？'), '', 'Sehari-hari: 请问 dan 要 dihilangkan, singkat dan langsung'),
     (S('您 好 ， 请问 火车 几 点 到 ？'), '', 'Formal: menyapa dulu dengan 您 (Anda), lalu bertanya waktu tiba', S('火车 几 点 到 ？'), '', 'Sehari-hari: langsung ke inti pertanyaan, tanpa sapaan'),
     (S('请 坐 ， 请 喝 茶 。'), '', 'Formal: mempersilakan tamu duduk dan minum, memakai 请 dua kali', S('坐 吧 ， 喝 茶 吧 。'), '', 'Sehari-hari: 吧 di akhir kalimat membuat ajakan terdengar santai'),
    ]
    r = ''.join('<tr><td>%s<br><span class="ir">%s</span><br><span class="ir" lang="id">%s</span></td><td>%s<br><span class="ir">%s</span><br><span class="ir" lang="id">%s</span></td></tr>' % (a.glyph(), a.py, an, b.glyph(), b.py, bn) for a, ap, an, b, bp, bn in rows)
    return '<h3 lang="id">Formal dan sehari-hari</h3><p class="instr" lang="id">Pasangan ungkapan untuk bertanya tarif, jadwal, dan mempersilakan duduk: bentuk sopan dan ucapan santai.</p><div class="tw"><table><thead><tr><th>Formal</th><th>Sehari-hari</th></tr></thead><tbody>%s</tbody></table></div>' % r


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


def mcq_vocab():
    qs = []
    def add(q, opts, ans, why, tip): qs.append(dict(q=q, opts=opts, ans=ans, why=why, tip=tip))
    o, w = arti_q('飞机', ['火车', '出租车', '电影院'], 2)
    add('Apa arti %s (fēi jī)?' % gl('飞机'), [VD[x][2] for x in o], 2, w, '飞机 = pesawat (飞 = terbang); 火车 = kereta api (火 = api); 出租车 = taksi. Ingat satu kata kunci tiap hanzi.')
    o, w = arti_q('坐', ['开', '回', '到'], 1)
    add('Apa arti %s (zuò) dalam 坐火车?' % gl('坐'), [VD[x][2] for x in o], 1, w, '坐 + kendaraan = naik: 坐火车, 坐飞机, 坐出租车. 开车 = menyetir sendiri; 回家 = pulang; 到学校 = tiba di sekolah.')
    o, w = hz_q('火车', 'kereta api', ['飞机', '出租车', '车'], 3)
    add('Kata untuk “kereta api” adalah …', [gl(x) for x in o], 3, w, '火车 huǒ chē = kereta api (api + kendaraan). 车 chē berdiri sendiri = mobil/kendaraan, jadi bukan kereta api.')
    o, w = hz_q('半', 'setengah', ['分钟', '小时', '点'], 0)
    add('Kata untuk “setengah” (八点半 = 8.30) adalah …', [gl(x) for x in o], 0, w, '八点半 = 8.30: jam + 半. 分钟 = menit, 小时 = jam (lama), 点 = pukul. Jangan tertukar antara 点 (pukul) dan 小时 (lama waktu).')
    o, w = hz_q('电影院', 'bioskop', ['饭店', '学校', '商店'], 1)
    add('Tempat menonton film adalah …', [gl(x) for x in o], 1, w, '电影院 = 电影 (film) + 院 (gedung) = bioskop. 饭店 = restoran atau hotel; 商店 = toko.')
    why = ['{什么:什么 (shén me)} = apa; “你什么去学校” salah pola, 什么 menanyakan benda, bukan cara. ' + ex_for('什么'),
           '{哪里:哪里 (nǎ lǐ)} = di mana (tempat); “你哪里去学校” tidak dipakai, 哪里 menanyakan lokasi, bukan cara. ' + ex_for('哪里'),
           'Benar. {怎么:怎么 (zěn me)} + kata kerja = bertanya CARA: 你怎么去学校? = kamu pergi ke sekolah dengan cara apa (naik apa)? ' + ex_for('怎么'),
           '{几:几 (jǐ)} = berapa (jumlah kecil), dipakai dengan angka atau satuan: 几点 = jam berapa. Bukan untuk bertanya cara. ' + ex_for('几')]
    add('“Kamu pergi ke sekolah bagaimana (naik apa)?” = 你___去学校？', ['什么', '哪里', '怎么', '几'], 2, [kw(x) for x in why], '怎么 + kata kerja = bagaimana (cara). 什么 = apa, 哪里 = di mana, 几 = berapa.')
    why = ['{坐:坐 (zuò)} = duduk / naik; 坐家 bukan kata dan tidak bermakna “pulang”. ' + ex_for('坐'),
           'Benar. {回:回 (huí)} + tempat = pulang/kembali ke tempat itu: 回家 = pulang. ' + ex_for('回'),
           '{开:开 (kāi)} = berangkat / membuka / menyalakan; 开家 bukan “pulang” (开 menunjuk benda yang dibuka atau kendaraan yang berangkat). ' + ex_for('开'),
           '{半:半 (bàn)} = setengah; 半家 tidak bermakna dan tidak dipakai. ' + ex_for('半')]
    add('“Aku ingin pulang.” = 我想___家。', ['坐', '回', '开', '半'], 1, [kw(x) for x in why], '回家 = pulang. 回 = kembali; 到家 = tiba di rumah; 去家 tidak dipakai.')
    why = ['{怎么:怎么 (zěn me)} = bagaimana (cara), kata tanya; kalimat ini adalah pernyataan, bukan pertanyaan cara. ' + ex_for('怎么'),
           '{分钟:分钟 (fēn zhōng)} = menit, satuan lama waktu; “九点分钟学校” tidak bermakna. ' + ex_for('分钟'),
           '{小时:小时 (xiǎo shí)} = jam (lama waktu), bukan kata kerja; tidak bisa berdiri di depan 学校 sebagai “tiba”. ' + ex_for('小时'),
           'Benar. {到:到 (dào)} + tempat = tiba di tempat itu: 我九点到学校 = aku tiba di sekolah pukul sembilan. ' + ex_for('到')]
    add('“Aku tiba di sekolah pukul sembilan.” = 我九点___学校。', ['怎么', '分钟', '小时', '到'], 3, [kw(x) for x in why], '到 + tempat = tiba di; 回 + tempat = kembali ke; 去 + tempat = pergi ke.')
    why = ['Benar. {分钟:分钟 (fēn zhōng)} = menit. 十分钟 = sepuluh menit (lama waktu). ' + ex_for('分钟'),
           '{小时:小时 (xiǎo shí)} = jam (lama waktu); 十小时 = sepuluh jam, bukan sepuluh menit. ' + ex_for('小时'),
           '{点:点 (diǎn)} = pukul pada jam; 十点 = pukul sepuluh, bukan lama waktu. ' + ex_for('点'),
           '{半:半 (bàn)} = setengah; “十半” tidak dipakai setelah bilangan seperti ini. ' + ex_for('半')]
    add('“Naik taksi butuh sepuluh menit.” = 坐出租车要十___。', ['分钟', '小时', '点', '半'], 0, [kw(x) for x in why], '分钟 = menit, 小时 = jam (durasi); 点 = pukul. Durasi memakai 分钟/小时, pukul memakai 点.')
    why = ['{坐:坐 (zuò)} = duduk / naik; “火车几点坐” berarti “jam berapa naik kereta”, bukan keberangkatan kereta itu sendiri. ' + ex_for('坐'),
           '{到:到 (dào)} = tiba; 火车几点到 = kereta tiba jam berapa. Soal menanyakan keberangkatan, jadi bukan 到. ' + ex_for('到'),
           'Benar. {开:开 (kāi)} = berangkat; 火车几点开 = kereta berangkat jam berapa. ' + ex_for('开'),
           '{回:回 (huí)} = kembali; 火车几点回 menanyakan kereta kembali jam berapa, bukan berangkat. ' + ex_for('回')]
    add('“Kereta berangkat jam berapa?” = 火车几点___？', ['坐', '到', '开', '回'], 2, [kw(x) for x in why], '开 = berangkat (kendaraan), 到 = tiba. Pasangan sering ditanya: 几点开, 几点到.')
    why = ['{坐:坐 (zuò)} + 车 = naik kendaraan sebagai penumpang (坐车). Soal ini menyetir sendiri, jadi bukan 坐. ' + ex(S('我 坐 出租车 回 家 。'), '{我:Aku} {坐:naik} {出租车:taksi} {回:pulang} {家:ke rumah}.'),
           'Benar. {开车:开 + 车 (kāi chē)} = menyetir. 爸爸开车去上班 = ayah menyetir ke kantor. ' + ex_for('开车'),
           '{到:到 (dào)} = tiba; “到车” bukan kata yang dipakai untuk menyetir. ' + ex_for('到'),
           '{回:回 (huí)} = pulang; “回车去上班” tidak bermakna menyetir. ' + ex_for('回')]
    add('“Ayah menyetir sendiri ke kantor.” = 爸爸___车去上班。', ['坐', '开', '到', '回'], 1, [kw(x) for x in why], '开车 = menyetir (pengemudi); 坐车 = naik kendaraan (penumpang).')
    return dict(t='mcq', title='Pilihan ganda: kosakata bepergian', instr='Pilih satu jawaban. Pembahasan muncul setelah menjawab.', qs=qs)


def fills():
    qs = []
    def add(q, ans, show, e, hint, tip):
        qs.append(dict(q=q, ans=ans, show=show, e=kw(e), hint=hint, tip=tip))
    add('我想坐___去中国。 (pesawat; pinyin tanpa nada atau hanzi)', ['feiji', '飞机'], 'fēi jī (飞机)', '“Pesawat” = {飞机:飞机}. ' + ex(S('我 想 坐 飞机 去 中国 。'), '{我:Aku} {想:ingin} {坐:naik} {飞机:pesawat} {去:pergi} ke {中国:Tiongkok}.'), 'tanpa nada, spasi boleh', '飞机 = pesawat; 火车 = kereta api. Keduanya dinaiki dengan 坐.')
    add('火车几点___？ (berangkat; pinyin tanpa nada atau hanzi)', ['kai', '开'], 'kāi (开)', '“Berangkat” = {开:开}. ' + ex(S('请问 ， 火车 几 点 开 ？'), '{请问:Permisi}, {火车:kereta api} {开:berangkat} {几:jam} {点:berapa}?'), 'tanpa nada, spasi boleh', '开 = berangkat; 到 = tiba.')
    add('我想___家。 (pulang; pinyin tanpa nada atau hanzi)', ['hui', '回'], 'huí (回)', '“Pulang” = {回:回}. ' + ex(S('我 想 回 家 。'), '{我:Aku} {想:ingin} {回:pulang} {家:ke rumah}.'), 'tanpa nada, spasi boleh', '回 huí (nada 2) vs 会 huì (nada 4, bisa).')
    add('现在八点___。 (setengah, jadi 8.30; pinyin tanpa nada atau hanzi)', ['ban', '半'], 'bàn (半)', '“Setengah” = {半:半}. ' + ex(S('现在 八 点 半 。'), '{现在:Sekarang} pukul {八:delapan} {半:lewat tiga puluh menit} (8.30).'), 'tanpa nada, spasi boleh', '八点半 = 8.30 (urutan: jam lalu 半).')
    add('你___去学校？ (bagaimana; tulis dua suku kata; pinyin tanpa nada atau hanzi)', ['zenme', '怎么'], 'zěn me (怎么)', '“Bagaimana (cara)” = {怎么:怎么}. ' + ex(S('你 怎么 去 学校 ？'), '{你:Kamu} {怎么:bagaimana} {去:pergi} ke {学校:sekolah}?'), 'tanpa nada, spasi boleh', '怎么 + kata kerja = bertanya cara. 什么 = apa.')
    add('坐火车要两个___。 (jam; tulis dua suku kata; pinyin tanpa nada atau hanzi)', ['xiaoshi', '小时'], 'xiǎo shí (小时)', '“Jam (lama waktu)” = {小时:小时}. ' + ex(S('坐 火车 要 两 个 小时 。'), '{坐:Naik} {火车:kereta api} {要:butuh} {两:dua} {小时:jam}.'), 'tanpa nada, spasi boleh', '小时 = lama (dua jam); 点 = pukul (pukul dua).')
    return dict(t='fill', title='Isian', instr='Ketik jawaban lalu tekan Periksa. Pinyin tanpa nada diterima.', qs=qs)


def pron_mcq():
    qs = []
    def add(q, opts, ans, why, tip): qs.append(dict(q=q, opts=opts, ans=ans, why=[kw(w) for w in why], tip=tip))
    add('Pinyin yang tepat untuk %s (taksi) adalah …' % gl('出租车'), ['chū zhū chē', 'chū zū chē', 'chú zū chē', 'cū zū chē'], 1,
        ['zhū memakai zh- (lidah menggulung); 租 memakai z- (lidah rata): zū.',
         'Benar. 出租车 = chū zū chē: tiga nada 1 berurutan, semuanya tinggi datar. ch- menggulung berhembus, z- rata tanpa hembusan. ' + ex(S('我 坐 出租车 回 家 。'), '{我:Aku} {坐:naik} {出租车:taksi} {回:pulang} {家:ke rumah}.'),
         'chú (nada 2) salah; 出 bernada 1 (datar).',
         'cū memakai c- (lidah rata, berhembus); 出 memakai ch- (lidah menggulung).'], '出租车: tiga nada 1 berturut-turut tetap datar semua. ch- (出) menggulung, z- (租) rata.')
    add('坐 (naik) dan 做 (membuat) dibaca …', ['zuò dan zuǒ', 'zuó dan zuò', 'sama persis: zuò dan zuò', 'zuò dan zhuò'], 2,
        ['Tidak ada nada 3 (zuǒ) pada 做; keduanya nada 4.',
         'Keduanya bernada 4; tidak ada yang bernada 2.',
         'Benar. 坐 dan 做 sama persis: zuò (nada 4). Dibedakan lewat hanzi dan konteks: 坐火车 (naik kereta), 做饭 (memasak). ' + ex(S('妈妈 在 做 饭 。'), '{妈妈:Ibu} {在:sedang} {做:memasak} {饭:nasi}.'),
         'zhuò memakai zh- (lidah menggulung); 做 dan 坐 memakai z- (lidah rata), jadi tidak ada beda konsonan.'], 'Homofon: 坐 = 做 = zuò. Hanzi dan kata di sekitarnya yang membedakan.')
    add('Pinyin yang tepat untuk %s (jam, lama waktu) adalah …' % gl('小时'), ['xiāo shí', 'xiǎo shí', 'xiào shí', 'xiǎo shì'], 1,
        ['xiāo (nada 1) salah; 小 “kecil” selalu bernada 3 (xiǎo).',
         'Benar. 小时 = xiǎo shí: nada 3 lalu nada 2 (rendah, lalu naik). ' + ex(S('坐 火车 要 两 个 小时 。'), '{坐:Naik} {火车:kereta api} {要:butuh} {两:dua} {小时:jam}.'),
         'xiào (nada 4) salah; 小 bernada 3.',
         'shì (nada 4) salah untuk 时; 时 bernada 2 (shí).'], 'xiǎo shí: rendah lalu naik. x- lidah rata, bibir tersenyum; sh- lidah menggulung.')
    add('Pinyin yang tepat untuk %s (bagaimana) adalah …' % gl('怎么'), ['zěn me', 'zhěn me', 'zèn me', 'zěn mó'], 0,
        ['Benar. 怎么 = zěn me: nada 3 pada 怎, 么 netral (ringan dan pendek). ' + ex(S('你 怎么 去 学校 ？'), '{你:Kamu} {怎么:bagaimana} {去:pergi} ke {学校:sekolah}?'),
         'zhěn memakai zh- (lidah menggulung); 怎 memakai z- (lidah rata).',
         'zèn (nada 4) salah; 怎 bernada 3.',
         'mó (nada 2) salah; 么 selalu ringan (netral), me.'], '怎么 = zěn me. Suku kedua netral: pendek dan ringan, tanpa tanda nada.')
    add('Pinyin yang tepat untuk %s (pesawat) adalah …' % gl('飞机'), ['fěi jī', 'huī jī', 'fēi jī', 'féi jī'], 2,
        ['fěi (nada 3) salah; 飞 bernada 1 (tinggi datar).',
         'huī memakai h- (hembusan tenggorokan); 飞 memakai f- (gigi atas menyentuh bibir bawah).',
         'Benar. 飞机 = fēi jī: dua nada 1 berurutan, tinggi datar. ' + ex(S('我 想 坐 飞机 去 中国 。'), '{我:Aku} {想:ingin} {坐:naik} {飞机:pesawat} {去:pergi} ke {中国:Tiongkok}.'),
         'féi (nada 2) salah; 飞 bernada 1.'], 'f- = gigi atas ke bibir bawah; h- = hembusan dari tenggorokan. 飞 fēi ≠ 回 huí.')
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
        rows += '<tr><td>%s</td><td>%s</td><td lang="id">%s<br><audio controls preload="metadata" src="audio/v26-zh-fitur%d.mp3" style="width:100%%;margin-top:6px"></audio></td></tr>' % (t, cells, note, n)
    return ('<h3 lang="id">Nada dan bunyi yang perlu dijaga</h3><p class="instr" lang="id">Tiap baris punya audio contoh cara ngomongnya: dengarkan, lalu tirukan saat jeda.</p>'
            '<div class="tw"><table><thead><tr><th>Fitur</th><th>Contoh hari ini</th><th>Catatan</th></tr></thead><tbody>%s</tbody></table></div>'
            '<p class="instr" lang="id">Pasangan yang paling sering tertukar hari ini: 回 (huí) dan 会 (huì), 坐 (zuò) dan 做 (zuò, bunyinya sama persis), 开 (kāi) dan 看 (kàn), serta 车 (chē) dan 这 (zhè). Latihan ada di bawah.</p>') % rows


def pron_blocks():
    items = [dict(w='Semua kata berurutan', m='listen and repeat penuh', n='Satu file: tiap kata, kalimat contohnya, lalu jeda untuk menirukan.', a='audio/v26-zh-semua.mp3')]
    for i, (hz, py, ar, cls, s, tr, note) in enumerate(V, 1):
        items.append(dict(w=word(hz, py).glyph(), m=ar, rd=[[hz, disp(py), ar, col(hz)]], n=note, a='audio/v26-zh-w%02d.mp3' % i))
    b1 = dict(t='pron', title='Dengar lalu tirukan: 15 kata + 4 kata pendukung', instr='Setiap audio: kata, jeda, kalimat contoh, jeda untuk menirukan, lalu kata sekali lagi. Putar ulang sesukamu.', items=items)
    pit = []
    for n, ((t, its), nt) in enumerate(zip(PAIRS, PAIR_NOTES), 1):
        w = ''.join(word(it[0], it[1]).glyph() for it in its)
        rd = [[hz, disp(py), ar, col(hz)] for hz, py, ar, s in its]
        pit.append(dict(w=w, m=t, rd=rd, n=nt + ' Tiap kata diikuti kalimat pendek.', a='audio/v26-zh-pair%d.mp3' % n))
    chk = ['Saya membedakan ch- (出租车 chū, 车 chē), zh- (分钟 zhōng), dan z- (租 zū, 坐 zuò).',
           'Saya membedakan akhiran -n (分 fēn, 院 yuàn, 怎 zěn) dan -ng (钟 zhōng, 影 yǐng).',
           'Saya mengucap 我想 sebagai wó xiǎng dan 你好 sebagai ní hǎo (dua nada 3 berurutan).',
           'Saya mengucap 一半 sebagai yí bàn dan 一点儿 sebagai yì diǎnr; 不坐 sebagai bú zuò.',
           'Saya mengucap 么 pada 怎么 dan 们 pada 我们 dengan ringan dan pendek (netral).',
           'Saya bisa mengucap 我想坐火车去学校, 你怎么去学校, dan 火车几点开 dengan lancar tanpa melihat teks.']
    b2 = dict(t='pron', title='Pasangan bunyi mirip', instr='Dengarkan perbedaannya, lalu tirukan.', items=pit, check=chk)
    return b1, b2


def build():
    b1, b2 = pron_blocks()
    data = {'tabs': [
        {'id': 'kartu', 'label': '1 · Kartu', 'blocks': [
            {'t': 'html', 'html': '<h3 lang="id">15 kata tema “Bepergian: Naik Kendaraan” (+4 kata pendukung)</h3><p class="instr" lang="id">Tema sama dengan Listening 27 dan Grammar+Writing 26 hari ini. 15 kata inti: 飞机, 火车, 出租车, 车, 开车, 坐, 到, 开, 回, 分钟, 小时, 怎么, 半, 电影院, dan 饭店. Empat kartu terakhir (去, 来, 点, 钱) adalah kata pendukung yang sudah pernah diajarkan. Semua kata ada di daftar HSK 1 silabus 2025. Pinyin memakai tanda nada; suku kata netral ditulis tanpa tanda (zěn me). Warna tiap kata sama di hanzi, pinyin, arti, dan contoh.</p><div class="vcs">' + cards() + '</div>'},
            {'t': 'html', 'html': form_table()}]},
        {'id': 'pilihan', 'label': '2 · Pilihan ganda', 'blocks': [mcq_vocab()]},
        {'id': 'isian', 'label': '3 · Isian', 'blocks': [fills()]},
        {'id': 'lafal', 'label': '4 · Pelafalan', 'blocks': [{'t': 'html', 'html': fitur_table()}, b1, b2, pron_mcq()]},
    ]}
    shell = ROOT + '/vocab-8/2026-12/vocab-8_kamis_3_12_2026.html'
    sub = 'Fase 1, Rabu 16 Desember 2026. 15 kata tema bepergian: naik kendaraan (sama dengan Listening 27 hari ini) plus 4 kata pendukung, pilihan ganda, isian, dan bagian Pelafalan dengan audio “dengar lalu tirukan”.'
    how = ['Mulai dari tab Kartu: baca kata, pinyin, dan contoh. Tombol Pinyin On/Off menyembunyikan pinyin supaya kamu menguji diri; tombol Terjemahan menyembunyikan arti Indonesia. Warna kata tetap.',
           'Kerjakan Pilihan ganda dan Isian. Setiap jawaban salah dibahas: kenapa salah, jawaban benar, contoh, dan tip.',
           'Buka tab Pelafalan: putar audio, tirukan keras-keras, lalu centang daftar periksa. Daftar itu penilaian mandiri, bukan penilaian suara otomatis.']
    footer = ('Sumber/acuan: kosakata HSK 1 silabus 2025 (acuan daftar krmanik/HSK-3.0, dicek otomatis: semua kata ada di HSK 1); pinyin dan arti ditulis sendiri dan dicek ulang dengan pengetahuan sendiri. '
              'Kata pembanding di tab Pelafalan (会, 做, 看, 这) hanya untuk latihan bunyi dan juga ada di HSK 1. Audio: Kokoro TTS v1.1-zh (suara bawaan Mandarin); kualitas nada dari mesin TTS, jadi cocokkan juga dengan pinyin tertulis. Kelas dibuat dengan bantuan Claude.')
    shell_data_page(shell, OUT, 'Vocab 26 · Mandarin HSK 1 · Bepergian: Naik Kendaraan', 'Vocab 26: Mandarin HSK 1 · Bepergian: Naik Kendaraan', sub, how, footer, data)
    s = open(OUT, encoding='utf-8').read()
    old = """'<li><b>'+x[0]+'</b> <span class="rdr">'"""
    assert old in s
    s = s.replace(old, """'<li class="rw'+(x[3]?' w'+x[3]:'')+'"><b>'+x[0]+'</b> <span class="rdr">'""")
    open(OUT, 'w', encoding='utf-8').write(s)
    print('ok', OUT, len(s))


if __name__ == '__main__':
    os.makedirs(os.path.dirname(OUT), exist_ok=True); build()
