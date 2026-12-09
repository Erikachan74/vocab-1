import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zhlib
from zhlib import *
from zh1210_s import *
from zh1210_v import *
ROOT = '/home/claude/vocab-1'
OUT = ROOT + '/vocab-18/2026-12/vocab-18_kamis_10_12_2026.html'
VD = {v[0]: v for v in V}
# kata pembanding / pengecoh yang bukan kata inti hari ini (semua HSK 1)
VD['早上'] = ('早上', 'zǎo shang', 'pagi', '', S('我 早上 六 点 起床 。'), '{我:Aku} {早上:pagi} jam enam {起床:bangun}.', '')
VD['下午'] = ('下午', 'xià wǔ', 'sore; siang setelah tengah hari', '', S('下午 四 点 下课 。'), '{下午:Sore} pukul empat {下课:kelas selesai}.', '')
VD['晚上'] = ('晚上', 'wǎn shang', 'malam', '', S('晚上 十 点 我 睡觉 。'), '{晚上:Malam} pukul sepuluh {我:aku} tidur.', '')
VD['睡觉'] = ('睡觉', 'shuì jiào', 'tidur', '', S('我 十 点 睡觉 。'), '{我:Aku} pukul sepuluh {睡觉:tidur}.', '')
VD['点'] = ('点', 'diǎn', 'pukul; jam (penunjuk waktu)', '', S('现在 六 点 。'), '{现在:Sekarang} pukul enam.', '')
VD['个'] = ('个', 'gè', 'buah (penggolong umum)', '', S('我 有 两 个 孩子 。'), 'Aku punya dua {个:orang} anak.', '')
VD['工作'] = ('工作', 'gōng zuò', 'bekerja; pekerjaan', '', S('我 在 公司 工作 。'), '{我:Aku} bekerja di perusahaan.', '')
zhlib.LEX.update({'点': 'diǎn', '个': 'gè'})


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
     (S('请问 ， 现在 几 点 ？'), 'Qǐng wèn, xiàn zài jǐ diǎn?', 'Formal: bertanya jam dengan sopan (请问 = permisi)', S('现在 几 点 了 ？'), 'Xiàn zài jǐ diǎn le?', 'Sehari-hari: langsung, kepada teman'),
     (S('他 正在 工作 。'), 'Tā zhèng zài gōng zuò.', 'Formal: 正在 menyatakan “sedang” dengan rapi', S('他 在 工作 呢 。'), 'Tā zài gōng zuò ne.', 'Sehari-hari: 在…呢 terdengar akrab (dia lagi kerja nih)'),
     (S('没关系 。'), 'Méi guān xi.', 'Formal: menjawab permintaan maaf dengan sopan', S('没事 ！'), 'Méi shì!', 'Sehari-hari: santai, “nggak apa-apa!”'),
    ]
    r = ''.join('<tr><td>%s<br><span class="ir">%s</span><br><span class="ir" lang="id">%s</span></td><td>%s<br><span class="ir">%s</span><br><span class="ir" lang="id">%s</span></td></tr>' % (a.glyph(), ap, an, b.glyph(), bp, bn) for a, ap, an, b, bp, bn in rows)
    return '<h3 lang="id">Formal dan sehari-hari</h3><p class="instr" lang="id">Pasangan ungkapan untuk bicara soal jam dan kegiatan sehari-hari: bentuk sopan dan ucapan santai.</p><div class="tw"><table><thead><tr><th>Formal</th><th>Sehari-hari</th></tr></thead><tbody>%s</tbody></table></div>' % r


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
    s = lambda t, tr: ex(S(t), tr)
    o, w = arti_q('起床', ['做饭', '开车', '读书'], 0)
    add('Apa arti %s (qǐ chuáng)?' % gl('起床'), [VD[x][2] for x in o], 0, w, '起 = bangkit, 床 = tempat tidur: 起床 = bangun dari tempat tidur. Jangan tertukar dengan 睡觉 (tidur).')
    o, w = arti_q('下班', ['上班', '下课', '上学'], 1)
    add('Apa arti %s (xià bān)?' % gl('下班'), [VD[x][2] for x in o], 1, w, '上 = naik/masuk, 下 = turun/keluar: 上班 berangkat kerja, 下班 pulang kerja; 上课/下课 untuk kelas.')
    o, w = hz_q('电视', 'televisi', ['电脑', '火车', '时间'], 2)
    add('Kata untuk “televisi” adalah …', [gl(x) for x in o], 2, w, '电 (listrik) + 视 (melihat) = televisi; 电 + 脑 (otak) = komputer.')
    o, w = hz_q('中午', 'siang hari (sekitar jam 12)', ['早上', '下午', '晚上'], 3)
    add('Untuk “siang hari / tengah hari” dipakai …', [gl(x) for x in o], 3, w, 'Urutan waktu: 早上 (pagi) → 中午 (siang) → 下午 (sore) → 晚上 (malam). 午 = tengah hari: 午饭 (makan siang).')
    o, w = hz_q('分钟', 'menit', ['小时', '时间', '中午'], 0)
    add('Kata untuk “menit” adalah …', [gl(x) for x in o], 0, w, '分钟 = menit, 小时 = jam. 三十分钟 = 30 menit; 两个小时 = 2 jam.')
    o, w = hz_q('火车', 'kereta api', ['开车', '电脑', '电视'], 1)
    add('Untuk “kereta api” dipakai …', [gl(x) for x in o], 1, w, '火车 = kereta api; 坐火车 = naik kereta; 开车 = mengemudi sendiri.')
    why = ['Benar. {开车:开车 (kāi chē)} = mengemudi; 开车去上班 = mengemudi pergi bekerja. ' + s('爸爸 开车 去 上班 。', '{爸爸:Ayah} {开车:mengemudi} pergi bekerja.'),
           '{做饭:做饭 (zuò fàn)} = memasak, bukan mengemudi. ' + s('妈妈 在 家 做饭 。', '{妈妈:Ibu} di rumah {做饭:memasak}.'),
           '{读书:读书 (dú shū)} = belajar/membaca buku. ' + s('他 在 家 读书 。', '{他:Dia} di rumah {读书:belajar}.'),
           '{起床:起床 (qǐ chuáng)} = bangun tidur; tidak bisa diikuti 去上班 sebagai cara pergi. ' + s('我 早上 六 点 起床 。', '{我:Aku} {早上:pagi} jam enam {起床:bangun}.')]
    add('“Ayah mengemudi pergi bekerja.” = 爸爸___去上班。', ['开车', '做饭', '读书', '起床'], 0, [kw(x) for x in why], '开车去上班: dua kata kerja berurutan (cara + tujuan).')
    why = ['{上班:上班 (shàng bān)} = berangkat kerja; yang berangkat sekolah adalah anak, jadi bukan 上班. ' + s('爸爸 七 点 半 上班 。', '{爸爸:Ayah} pukul setengah delapan {上班:berangkat kerja}.'),
           'Benar. {上学:上学 (shàng xué)} = berangkat sekolah. ' + s('孩子 八 点 上学 。', '{孩子:Anak} pukul delapan {上学:berangkat sekolah}.'),
           '{下课:下课 (xià kè)} = kelas selesai (pulang), arahnya terbalik. ' + s('下午 四 点 下课 。', '{下午:Sore} pukul empat {下课:kelas selesai}.'),
           '{下班:下班 (xià bān)} = pulang kerja; bukan untuk anak sekolah. ' + s('妈妈 下午 六 点 下班 。', '{妈妈:Ibu} {下午:sore} pukul enam {下班:pulang kerja}.')]
    add('“Anak berangkat sekolah pukul delapan.” = 孩子八点___。', ['上班', '上学', '下课', '下班'], 1, [kw(x) for x in why], '上 = berangkat/masuk; 下 = pulang/selesai. 班 = kerja, 学 = sekolah, 课 = kelas.')
    why = ['分钟 (fēn zhōng) = menit; 分钟 tidak memakai 个, jadi 两个分钟 tidak lazim (dipakai 两分钟). ' + s('我 做饭 要 三 十 分钟 。', '{我:Aku} {做饭:memasak} perlu tiga puluh {分钟:menit}.'),
           '点 (diǎn) = pukul; ia menunjukkan titik waktu, bukan lama waktu. ' + s('现在 六 点 。', '{现在:Sekarang} pukul enam.'),
           'Benar. {小时:小时 (xiǎo shí)} + 个: 两个小时 = dua jam. ' + s('火车 要 两 个 小时 。', '{火车:Kereta} memerlukan dua {小时:jam}.'),
           '{时间:时间 (shí jiān)} = waktu (secara umum), tidak dihitung dengan 个: bukan “dua jam”. ' + s('现在 我 没有 时间 。', '{现在:Sekarang} {我:aku} tidak punya {时间:waktu}.')]
    add('“Kereta memerlukan dua jam.” = 火车要两个___。', ['分钟', '点', '小时', '时间'], 2, [kw(x) for x in why], 'Lama waktu: angka + 个 + 小时 (jam); angka + 分钟 (menit, tanpa 个). Pukul: angka + 点.')
    why = ['Benar. {可以:可以 (kě yǐ)} = boleh; 可以…吗？ meminta izin. ' + s('我 可以 看 电视 吗 ？', '{我:Aku} {可以:boleh} menonton {电视:televisi}?'),
           '{没事:没事 (méi shì)} = tidak apa-apa; dipakai menjawab maaf, bukan meminta izin. ' + s('对不起 ！ 没事 ！', '{对不起:Maaf}! {没事:Tidak apa-apa}!'),
           '{一下:一下 (yí xià)} = sebentar; ditaruh sesudah kata kerja, bukan pengganti 可以. ' + s('请 你 看 一下 。', '{请:Tolong} {你:kamu} lihat {一下:sebentar}.'),
           '{时间:时间 (shí jiān)} = waktu; kata benda, bukan kata kerja bantu. ' + s('现在 我 没有 时间 。', '{现在:Sekarang} {我:aku} tidak punya {时间:waktu}.')]
    add('“Bolehkah aku menonton televisi?” = 我___看电视吗？', ['可以', '没事', '一下', '时间'], 0, [kw(x) for x in why], '可以 + kata kerja + 吗？ = bolehkah …? Jawaban: 可以 (boleh) atau 不可以 (tidak boleh).')
    return dict(t='mcq', title='Pilihan ganda: kosakata rutinitas harian', instr='Pilih satu jawaban. Pembahasan muncul setelah menjawab.', qs=qs)


def fills():
    qs = []
    def add(q, ans, show, e, hint, tip):
        qs.append(dict(q=q, ans=ans, show=show, e=kw(e), hint=hint, tip=tip))
    add('我早上六点___。 (bangun tidur; pinyin tanpa nada atau hanzi)', ['qichuang', '起床'], 'qǐ chuáng (起床)', '“Bangun tidur” = {起床:起床}. ' + ex(S('我 早上 六 点 起床 。'), '{我:Aku} {早上:pagi} jam enam {起床:bangun}.'), 'tanpa nada, spasi boleh', '起床 = bangun dari tempat tidur; tidur = 睡觉.')
    add('爸爸___去上班。 (mengemudi; pinyin tanpa nada atau hanzi)', ['kaiche', '开车'], 'kāi chē (开车)', '“Mengemudi” = {开车:开车}. ' + ex(S('爸爸 开车 去 上班 。'), '{爸爸:Ayah} {开车:mengemudi} pergi bekerja.'), 'tanpa nada, spasi boleh', '开车去上班: cara + tujuan.')
    add('妈妈在家___。 (memasak; pinyin tanpa nada atau hanzi)', ['zuofan', '做饭'], 'zuò fàn (做饭)', '“Memasak” = {做饭:做饭}. ' + ex(S('妈妈 在 家 做饭 。'), '{妈妈:Ibu} di rumah {做饭:memasak}.'), 'tanpa nada, spasi boleh', '做 (membuat) + 饭 (nasi/makanan) = memasak.')
    add('我们坐___去学校。 (kereta api; pinyin tanpa nada atau hanzi)', ['huoche', '火车'], 'huǒ chē (火车)', '“Kereta api” = {火车:火车}. ' + ex(S('我 坐 火车 去 学校 。'), '{我:Aku} naik {火车:kereta} ke sekolah.'), 'tanpa nada, spasi boleh', '坐 + kendaraan = naik; 开车 = mengemudi.')
    add('我做饭要三十___。 (menit; pinyin tanpa nada atau hanzi)', ['fenzhong', '分钟'], 'fēn zhōng (分钟)', '“Menit” = {分钟:分钟}. ' + ex(S('我 做饭 要 三 十 分钟 。'), '{我:Aku} {做饭:memasak} perlu tiga puluh {分钟:menit}.'), 'tanpa nada, spasi boleh', '分钟 tidak memakai 个: 三十分钟.')
    add('下午四点___。 (kelas selesai / pulang sekolah; pinyin tanpa nada atau hanzi)', ['xiake', '下课'], 'xià kè (下课)', '“Kelas selesai” = {下课:下课}. ' + ex(S('下午 四 点 下课 。'), '{下午:Sore} pukul empat {下课:kelas selesai}.'), 'tanpa nada, spasi boleh', '下课 = kelas selesai; 下班 = pulang kerja.')
    return dict(t='fill', title='Isian', instr='Ketik jawaban lalu tekan Periksa. Pinyin tanpa nada diterima.', qs=qs)


def cellfor(e):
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
        rows += '<tr><td>%s</td><td>%s</td><td lang="id">%s<br><audio controls preload="metadata" src="audio/v18-zh-fitur%d.mp3" style="width:100%%;margin-top:6px"></audio></td></tr>' % (t, cells, note, n)
    return ('<h3 lang="id">Nada dan bunyi yang perlu dijaga</h3><p class="instr" lang="id">Tiap baris punya audio contoh cara ngomongnya: dengarkan, lalu tirukan saat jeda.</p>'
            '<div class="tw"><table><thead><tr><th>Fitur</th><th>Contoh hari ini</th><th>Catatan</th></tr></thead><tbody>%s</tbody></table></div>'
            '<p class="instr" lang="id">Pasangan yang paling sering tertukar hari ini: 下班 (xià bān) dan 下课 (xià kè), 时间 (shí jiān) dan 没事 (méi shì), 电视 (diàn shì) dan 电脑 (diàn nǎo), serta 做 dan 坐 (sama-sama zuò). Latihan ada di bawah.</p>') % rows


def pron_blocks():
    items = [dict(w='Semua kata berurutan', m='listen and repeat penuh', n='Satu file: tiap kata, kalimat contohnya, lalu jeda untuk menirukan.', a='audio/v18-zh-semua.mp3')]
    for i, (hz, py, ar, cls, s, tr, note) in enumerate(V, 1):
        items.append(dict(w=word(hz, py).glyph(), m=ar, rd=[[hz, disp(py), ar, col(hz)]], n=note, a='audio/v18-zh-w%02d.mp3' % i))
    b1 = dict(t='pron', title='Dengar lalu tirukan: 15 kata + 4 kata pendukung', instr='Setiap audio: kata, jeda, kalimat contoh, jeda untuk menirukan, lalu kata sekali lagi. Putar ulang sesukamu.', items=items)
    pit = []
    for n, ((t, its), nt) in enumerate(zip(PAIRS, PAIR_NOTES), 1):
        w = ''.join(word(it[0], it[1]).glyph() for it in its)
        rd = [[hz, disp(py), ar, col(hz)] for hz, py, ar, s in its]
        pit.append(dict(w=w, m=t, rd=rd, n=nt + ' Tiap kata diikuti kalimat pendek.', a='audio/v18-zh-pair%d.mp3' % n))
    chk = ['Saya membedakan 下班 xià bān (x-, bibir tersenyum) dan 上班 shàng bān (sh-, lidah menggulung).',
           'Saya membedakan zh- tanpa hembusan (中午 zhōng wǔ) dan ch- berhembus (开车 kāi chē, 起床 qǐ chuáng).',
           'Saya mengucap 可以 sebagai ké yǐ (dua nada 3 berurutan) dan 很好 sebagai hén hǎo.',
           'Saya mengucap 一下 sebagai yí xià dan 一个小时 sebagai yí ge xiǎo shí.',
           'Saya membedakan 做 zuò (membuat/memasak) dan 坐 zuò (naik/duduk) dari konteksnya: 做饭 vs 坐火车.',
           'Saya bisa mengucap 我早上六点起床, 爸爸开车去上班, dan 火车要两个小时 dengan lancar tanpa melihat teks.']
    b2 = dict(t='pron', title='Pasangan bunyi mirip', instr='Dengarkan perbedaannya, lalu tirukan.', items=pit, check=chk)
    return b1, b2


def pron_mcq():
    qs = []
    def add(q, opts, ans, why, tip): qs.append(dict(q=q, opts=opts, ans=ans, why=[kw(w) for w in why], tip=tip))
    add('Pinyin yang tepat untuk %s (berangkat kerja) adalah …' % gl('上班'), ['shàng bān', 'xiàng bān', 'shàng pān', 'sháng bān'], 0,
        ['Benar. 上班 = shàng bān: sh- lidah menggulung, kedua suku nada 4 dan nada 1. ' + ex(S('爸爸 七 点 半 上班 。'), '{爸爸:Ayah} pukul setengah delapan {上班:berangkat kerja}.'),
         'xiàng salah; 上 adalah shàng (sh-, lidah menggulung), bukan x-. ' + ex(S('妈妈 下午 六 点 下班 。'), '{妈妈:Ibu} {下午:sore} pukul enam {下班:pulang kerja}.'),
         'pān (p-, berhembus) salah; 班 adalah bān (b-, tanpa hembusan).',
         'sháng (nada 2) salah; 上 bernada 4.'], '上班 shàng bān (sh-) dan 下班 xià bān (x-): satu huruf beda, arti berlawanan.')
    add('Pinyin yang tepat untuk %s (waktu) adalah …' % gl('时间'), ['shí jiān', 'shì jiān', 'shǐ jiān', 'shī jiān'], 0,
        ['Benar. 时 = shí (nada 2, naik), 间 = jiān (nada 1). ' + ex(S('现在 我 没有 时间 。'), '{现在:Sekarang} {我:aku} tidak punya {时间:waktu}.'),
         'shì (nada 4) adalah bunyi 事 (urusan) dan 是; 时间 memakai nada 2. ' + ex(S('对不起 ！ 没事 ！'), '{对不起:Maaf}! {没事:Tidak apa-apa}!'),
         'shǐ (nada 3) salah; 时 bernada 2.',
         'shī (nada 1) salah; 时 bernada 2.'], 'Nada 2 naik seperti bertanya: shí. Bandingkan 没事 méi shì (nada 4).')
    add('可以 ditulis kě yǐ. Cara mengucapkannya yang wajar adalah …', ['kě yǐ, kedua nada 3 penuh', 'ké yǐ (suku pertama naik)', 'kē yǐ (suku pertama tinggi datar)', 'kè yǐ (suku pertama turun)'], 1,
        ['Dua nada 3 berurutan tidak dibaca penuh keduanya; suku pertama menjadi naik. ' + ex(S('我 可以 看 电视 吗 ？'), '{我:Aku} {可以:boleh} menonton {电视:televisi}?'),
         'Benar. Dua nada 3 berurutan: suku pertama dibaca naik (ké), tulisan pinyin tetap kě. ' + ex(S('我 可以 看 电视 吗 ？'), '{我:Aku} {可以:boleh} menonton {电视:televisi}?'),
         'kē (nada 1) salah; 可 berubah menjadi naik, bukan tinggi datar. ' + ex(S('请 你 看 一下 。'), '{请:Tolong} {你:kamu} lihat {一下:sebentar}.'),
         'kè (nada 4) salah; 可 berubah menjadi naik, bukan turun. ' + ex(S('我 可以 看 电视 吗 ？'), '{我:Aku} {可以:boleh} menonton {电视:televisi}?')], 'Aturan: 3 + 3 → 2 + 3. Contoh lain: 很好 dibaca hén hǎo.')
    add('一下 (sebentar) dibaca …', ['yī xià', 'yí xià', 'yì xià', 'yǐ xià'], 1,
        ['yī (nada 1) dipakai saat 一 berdiri sendiri atau dihitung (yī, èr, sān), bukan sebelum nada 4. ' + ex(S('请 你 看 一下 。'), '{请:Tolong} {你:kamu} lihat {一下:sebentar}.'),
         'Benar. 一 sebelum nada 4 (xià) dibaca yí. ' + ex(S('请 你 看 一下 。'), '{请:Tolong} {你:kamu} lihat {一下:sebentar}.'),
         'yì dipakai sebelum nada 1, 2, 3, bukan sebelum nada 4. ' + ex(S('我 有 一|yì 本 书 。'), 'Aku punya satu {本:buah} buku.'),
         'yǐ (nada 3) bukan bunyi 一 dalam kalimat.'], '一 + nada 4 → yí (一下, 一个); 一 + nada 1/2/3 → yì.')
    return dict(t='mcq', title='Pilihan ganda: pelafalan', instr='Pilih satu jawaban. Pembahasan muncul setelah menjawab.', qs=qs)


def build():
    b1, b2 = pron_blocks()
    data = {'tabs': [
        {'id': 'kartu', 'label': '1 · Kartu', 'blocks': [
            {'t': 'html', 'html': '<h3 lang="id">15 kata tema “Rutinitas harian” (+4 kata pendukung)</h3><p class="instr" lang="id">Tema sama dengan Listening 19 dan Grammar+Writing 18 hari ini. 15 kata inti: 起床, 上班, 下班, 上学, 下课, 中午, 做饭, 读书, 开车, 电视, 电脑, 时间, 小时, 分钟, dan 火车. Empat kartu terakhir (一下, 可以, 没事, 大学生) adalah kata pendukung. Semua kata ada di daftar HSK 1 silabus 2025. Pinyin memakai tanda nada; suku kata netral ditulis tanpa tanda (yī fu); 儿 ditulis menyatu: yǒu diǎnr. Warna tiap kata sama di hanzi, pinyin, arti, dan contoh.</p><div class="vcs">' + cards() + '</div>'},
            {'t': 'html', 'html': form_table()}]},
        {'id': 'pilihan', 'label': '2 · Pilihan ganda', 'blocks': [mcq_vocab()]},
        {'id': 'isian', 'label': '3 · Isian', 'blocks': [fills()]},
        {'id': 'lafal', 'label': '4 · Pelafalan', 'blocks': [{'t': 'html', 'html': fitur_table()}, b1, b2, pron_mcq()]},
    ]}
    shell = ROOT + '/vocab-8/2026-12/vocab-8_kamis_3_12_2026.html'
    sub = 'Fase 1, Kamis 10 Desember 2026. 15 kata tema rutinitas harian (sama dengan Listening 19 hari ini) plus 4 kata pendukung, pilihan ganda, isian, dan bagian Pelafalan dengan audio “dengar lalu tirukan”.'
    how = ['Mulai dari tab Kartu: baca kata, pinyin, dan contoh. Tombol Pinyin On/Off menyembunyikan pinyin supaya kamu menguji diri; tombol Terjemahan menyembunyikan arti Indonesia. Warna kata tetap.',
           'Kerjakan Pilihan ganda dan Isian. Setiap jawaban salah dibahas: kenapa salah, jawaban benar, contoh, dan tip.',
           'Buka tab Pelafalan: putar audio, tirukan keras-keras, lalu centang daftar periksa. Daftar itu penilaian mandiri, bukan penilaian suara otomatis.']
    footer = ('Sumber/acuan: kosakata HSK 1 silabus 2025 (acuan daftar krmanik/HSK-3.0, dicek otomatis: semua kata ada di HSK 1); pinyin dan arti ditulis sendiri dan dicek ulang dengan pengetahuan sendiri. '
              'Kata pembanding di tab Pelafalan (坐, 没事, 电脑, 下课) hanya untuk latihan bunyi dan juga ada di HSK 1. Audio: Kokoro TTS v1.1-zh (suara bawaan Mandarin); kualitas nada dari mesin TTS, jadi cocokkan juga dengan pinyin tertulis. Kelas dibuat dengan bantuan Claude.')
    shell_data_page(shell, OUT, 'Vocab 18 · Mandarin HSK 1 · Rutinitas Harian', 'Vocab 18: Mandarin HSK 1 · Rutinitas Harian', sub, how, footer, data)
    s = open(OUT, encoding='utf-8').read()
    old = """'<li><b>'+x[0]+'</b> <span class="rdr">'"""
    assert old in s
    s = s.replace(old, """'<li class="rw'+(x[3]?' w'+x[3]:'')+'"><b>'+x[0]+'</b> <span class="rdr">'""")
    open(OUT, 'w', encoding='utf-8').write(s)
    print('ok', OUT, len(s))


if __name__ == '__main__':
    os.makedirs(os.path.dirname(OUT), exist_ok=True); build()
