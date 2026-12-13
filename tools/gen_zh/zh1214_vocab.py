"""Halaman Vocab-22 Mandarin (Senin 14 Des 2026): Kesehatan, ke dokter dan sakit."""
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zhlib
from zhlib import *
from zh1214_s import *
from zh1214_v import *
ROOT = '/home/claude/vocab-1'
OUT = ROOT + '/vocab-22/2026-12/vocab-22_senin_14_12_2026.html'
VD = {v[0]: v for v in V}
# kata pembanding / pengecoh yang bukan kata inti hari ini (semua HSK 1)
def _ex(hz, py, ar, s, tr):
    VD[hz] = (hz, py, ar, '', s, tr, '')
_ex('学校', 'xué xiào', 'sekolah', S('我 在 学校 学习 。'), '{我:Aku} {在:di} {学校:sekolah} {学习:belajar}.')
_ex('商店', 'shāng diàn', 'toko', S('我 想 去 商店 。'), '{我:Aku} {想:ingin} {去:pergi} ke {商店:toko}.')
_ex('老师', 'lǎo shī', 'guru', S('老师 在 学校 工作 。'), '{老师:Guru} {在:di} {学校:sekolah} {工作:bekerja}.')
_ex('先生', 'xiān sheng', 'tuan; suami', S('王|wáng 先生 在 医院 工作 。'), '{王:Wang} {先生:Tuan} {在:di} {医院:rumah sakit} {工作:bekerja}.')
_ex('学生', 'xué sheng', 'pelajar', S('他 是 学生 。'), '{他:Dia} adalah {学生:pelajar}.')
_ex('谢谢', 'xiè xie', 'terima kasih', S('谢谢 你 ！'), '{谢谢:Terima kasih} {你:kamu}!')
_ex('不客气', 'bú kè qi', 'sama-sama; jangan sungkan', S('谢谢 ！ 不客气 。'), '{谢谢:Terima kasih}! {不客气:Sama-sama}.')
_ex('再见', 'zài jiàn', 'sampai jumpa', S('明天 再见 。'), '{明天:Besok} {再见:sampai jumpa}.')
_ex('忙', 'máng', 'sibuk', S('我 今天 很 忙 。'), '{我:Aku} {今天:hari ini} {很:sangat} {忙:sibuk}.')
_ex('少', 'shǎo', 'sedikit', S('今天 人 很 少 。'), '{今天:Hari ini} {人:orang} {很:sangat} {少:sedikit}.')
_ex('很', 'hěn', 'sangat', S('今天 很 热 。'), '{今天:Hari ini} {很:sangat} {热:panas}.')
_ex('都', 'dōu', 'semua', S('我们 都 在 医院 。'), '{我们:Kami} {都:semuanya} {在:di} {医院:rumah sakit}.')
_ex('一点儿', 'yì diǎn r', 'sedikit (sesudah kata kerja/sifat)', S('请 多 喝 一点儿 水 。'), '{请:Silakan} {多:banyak} {喝:minum} {一点儿:sedikit} {水:air}.')
_ex('一些', 'yì xiē', 'beberapa; sejumlah', S('我 有 一些 朋友 。'), '{我:Aku} {有:punya} {一些:beberapa} {朋友:teman}.')
_ex('上班', 'shàng bān', 'berangkat kerja', S('我 明天 上班 。'), '{我:Aku} {明天:besok} {上班:berangkat kerja}.')
zhlib.LEX.update({'再见': 'zài jiàn', '一些': 'yì xiē'})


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
     (S('请问 ， 我 想 看病 ， 可以 吗 ？'), '', 'Formal: meminta berobat dengan sopan (请问 = permisi)', S('我 想 看 医生 。'), '', 'Sehari-hari: “aku mau ketemu dokter”, langsung dan ringkas'),
     (S('没关系 ， 请 坐 。'), '', 'Formal/sopan: menjawab permintaan maaf dengan netral', S('没事 ， 来 吧 。'), '', 'Sehari-hari: 没事 lebih santai, “gak apa-apa, ayo masuk”'),
     (S('您 要 多 休息 。'), '', 'Formal: 您 = Anda (hormat), nasihat dokter kepada pasien', S('你 多 休息 吧 。'), '', 'Sehari-hari: 吧 melembutkan saran, “istirahat yang banyak ya”'),
    ]
    r = ''.join('<tr><td>%s<br><span class="ir">%s</span><br><span class="ir" lang="id">%s</span></td><td>%s<br><span class="ir">%s</span><br><span class="ir" lang="id">%s</span></td></tr>' % (a.glyph(), a.py, an, b.glyph(), b.py, bn) for a, ap, an, b, bp, bn in rows)
    return '<h3 lang="id">Formal dan sehari-hari</h3><p class="instr" lang="id">Pasangan ungkapan untuk berobat dan menenangkan orang: bentuk sopan dan ucapan santai.</p><div class="tw"><table><thead><tr><th>Formal</th><th>Sehari-hari</th></tr></thead><tbody>%s</tbody></table></div>' % r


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
    o, w = arti_q('医院', ['医生', '学校', '商店'], 0)
    add('Apa arti %s (yī yuàn)?' % gl('医院'), [VD[x][2] for x in o], 0, w, '医院 = rumah sakit (tempat), 医生 = dokter (orang). Keduanya berawal yī: yī yuàn vs yī shēng.')
    o, w = arti_q('生病', ['看病', '休息', '睡觉'], 2)
    add('Apa arti %s (shēng bìng)?' % gl('生病'), [VD[x][2] for x in o], 2, w, '生病 = jatuh sakit (keadaan), 看病 = berobat (tindakan ke dokter). 我生病了, 我去医院看病.')
    o, w = hz_q('医生', 'dokter', ['老师', '先生', '学生'], 1)
    add('Kata untuk “dokter” adalah …', [gl(x) for x in o], 1, w, '医生 yī shēng = dokter; 先生 xiān sheng = tuan/suami; 老师 = guru; 学生 = pelajar.')
    o, w = hz_q('睡觉', 'tidur', ['休息', '生病', '看病'], 3)
    add('Kata untuk “tidur” adalah …', [gl(x) for x in o], 3, w, '睡觉 = tidur; 休息 = istirahat (boleh sambil duduk atau berbaring). Jangan tertukar dengan 水 shuǐ (air).')
    o, w = hz_q('对不起', 'maaf', ['没关系', '谢谢', '不客气'], 2)
    add('Kata untuk “maaf” (saat kamu salah) adalah …', [gl(x) for x in o], 2, w, '对不起 = maaf; 没关系 = tidak apa-apa (jawaban); 谢谢 = terima kasih; 不客气 = sama-sama.')
    why = ['Benar. {没关系:没关系} = tidak apa-apa, jawaban sopan atas permintaan maaf. ' + ex(S('没关系 ， 请 坐 。'), '{没关系:Tidak apa-apa}, {请:silakan} {坐:duduk}.'),
           '{谢谢:谢谢 (xiè xie)} = terima kasih, diucapkan saat dibantu, bukan saat orang minta maaf. ' + ex_for('谢谢'),
           '{不客气:不客气 (bú kè qi)} = sama-sama, jawaban untuk 谢谢, bukan untuk 对不起. ' + ex_for('不客气'),
           '{再见:再见 (zài jiàn)} = sampai jumpa, salam perpisahan. ' + ex_for('再见')]
    add('Temanmu berkata “对不起，我来晚了。” Jawaban sopan yang tepat adalah …', [gl(x) for x in ['没关系', '谢谢', '不客气', '再见']], 0, [kw(x) for x in why], 'Maaf → 没关系 (atau 没事). Terima kasih → 不客气. Dua pasangan ini jangan dibalik.')
    o, w = arti_q('冷', ['热', '忙', '少'], 1)
    add('Apa arti %s (lěng)?' % gl('冷'), [VD[x][2] for x in o], 1, w, '冷 lěng = dingin, 热 rè = panas. Nada dan bunyi awalnya berbeda: l- nada 3 vs r- nada 4.')
    why = ['Benar. {有点儿:有点儿} + kata sifat = agak …, sebelum kata sifat. ' + ex(S('我 有点儿 热 。'), '{我:Aku} {有点儿:agak} {热:kepanasan}.'),
           '{一点儿:一点儿 (yì diǎnr)} = sedikit, ditaruh SESUDAH kata kerja/sifat (喝一点儿水), bukan sebelum kata sifat dalam pola “agak”. ' + ex_for('一点儿'),
           '{一下:一下 (yí xià)} = sebentar; dipakai SESUDAH kata kerja (休息一下), bukan di depan kata sifat. ' + ex_for('一下'),
           '{一些:一些 (yì xiē)} = beberapa/sejumlah, dipakai di depan kata benda (一些朋友), bukan kata sifat. ' + ex_for('一些')]
    add('“Aku agak kepanasan.” = 我___热。', ['有点儿', '一点儿', '一下', '一些'], 0, [kw(x) for x in why], '有点儿 + kata sifat (di depan) = agak; kata sifat + 一点儿 / kata kerja + 一点儿 = sedikit.')
    why = ['Benar. {看病:看病 (kàn bìng)} = pergi berobat, tindakan di rumah sakit. ' + ex_for('看病'),
           '{生病:生病 (shēng bìng)} = jatuh sakit (keadaan); “去医院生病” berarti pergi ke rumah sakit untuk jatuh sakit, tidak masuk akal. ' + ex_for('生病'),
           '{睡觉:睡觉 (shuì jiào)} = tidur; bisa tidur di rumah sakit, tetapi bukan tujuan berobat. ' + ex_for('睡觉'),
           '{休息:休息 (xiū xi)} = istirahat; bukan “berobat”. ' + ex_for('休息')]
    add('“Hari ini aku pergi ke rumah sakit untuk berobat.” = 我今天去医院___。', [gl(x) for x in ['看病', '生病', '睡觉', '休息']], 0, [kw(x) for x in why], '去医院看病 (berobat) ≠ 生病 (sakit). Sebab dan tindakan: 我生病了, 所以去医院看病.')
    why = ['Benar. {多:多 (duō)} + kata kerja = lakukan lebih banyak. ' + ex(S('生病 了 ， 要 多 休息 。'), '{生病:Kalau sakit}, {要:harus} {多:banyak} {休息:istirahat}.'),
           '{少:少 (shǎo)} = sedikit; 少休息 berarti kurang istirahat, kebalikan dari nasihat dokter. ' + ex_for('少'),
           '{很:很 (hěn)} = sangat, dipakai di depan kata sifat, bukan kata kerja seperti 休息. ' + ex_for('很'),
           '{都:都 (dōu)} = semua; 都休息 berarti “semua beristirahat”, bukan “banyak istirahat”. ' + ex_for('都')]
    add('Nasihat dokter: “Harus banyak istirahat.” = 要___休息。', ['多', '少', '很', '都'], 0, [kw(x) for x in why], '多 + kata kerja = lebih banyak (多喝水, 多休息); 少 + kata kerja = lebih sedikit.')
    return dict(t='mcq', title='Pilihan ganda: kosakata kesehatan dan ke dokter', instr='Pilih satu jawaban. Pembahasan muncul setelah menjawab.', qs=qs)


def fills():
    qs = []
    def add(q, ans, show, e, hint, tip):
        qs.append(dict(q=q, ans=ans, show=show, e=kw(e), hint=hint, tip=tip))
    add('我想去___。 (rumah sakit; pinyin tanpa nada atau hanzi)', ['yiyuan', '医院'], 'yī yuàn (医院)', '“Rumah sakit” = {医院:医院}. ' + ex(S('我 想 去 医院 。'), '{我:Aku} {想:ingin} {去:pergi} ke {医院:rumah sakit}.'), 'tanpa nada, spasi boleh', '医院 = rumah sakit; 医生 = dokter. Jangan tertukar.')
    add('我昨天___了。 (jatuh sakit; pinyin tanpa nada atau hanzi)', ['shengbing', '生病'], 'shēng bìng (生病)', '“Jatuh sakit” = {生病:生病}. ' + ex(S('我 昨天 生病 了 。'), '{我:Aku} {昨天:kemarin} {生病:jatuh sakit}.'), 'tanpa nada, spasi boleh', '生病了 = sudah jatuh sakit (了 = keadaan baru).')
    add('今天很热，请多喝___。 (air; pinyin tanpa nada atau hanzi)', ['shui', '水'], 'shuǐ (水)', '“Air” = {水:水}. ' + ex(S('请 多 喝 水 。'), '{请:Silakan} {多:banyak} {喝:minum} {水:air}.'), 'tanpa nada, spasi boleh', '水 shuǐ (nada 3) vs 睡 shuì (nada 4).')
    add('我想___问医生。 (menelepon; pinyin tanpa nada atau hanzi)', ['dadianhua', '打电话'], 'dǎ diàn huà (打电话)', '“Menelepon” = {打电话:打电话}. ' + ex(S('我 想 打电话 问 医生 。'), '{我:Aku} {想:ingin} {打电话:menelepon} {问:bertanya kepada} {医生:dokter}.'), 'tanpa nada, spasi boleh', '打电话 = menelepon; 打 di sini bukan “memukul”.')
    add('你___家休息吧。 (pulang; pinyin tanpa nada atau hanzi)', ['hui', '回'], 'huí (回)', '“Pulang” = {回:回}. ' + ex(S('你 回 家 休息 吧 。'), '{你:Kamu} {回:pulang} ke {家:rumah} dan {休息:istirahat} ya.'), 'tanpa nada, spasi boleh', '回家 = pulang ke rumah.')
    add('对不起！—没___。 (tulis dua suku kata sesudah 没; pinyin tanpa nada atau hanzi)', ['guanxi', '关系'], 'guān xi (关系)', '“Tidak apa-apa” = {没关系:没关系}; sesudah 没 ada 关系 (guān xi). ' + ex(S('没关系 ， 请 坐 。'), '{没关系:Tidak apa-apa}, {请:silakan} {坐:duduk}.'), 'tanpa nada, spasi boleh', '没关系 (formal/sopan) dan 没事 (santai) sama-sama menjawab permintaan maaf.')
    return dict(t='fill', title='Isian', instr='Ketik jawaban lalu tekan Periksa. Pinyin tanpa nada diterima.', qs=qs)


def pron_mcq():
    qs = []
    def add(q, opts, ans, why, tip): qs.append(dict(q=q, opts=opts, ans=ans, why=[kw(w) for w in why], tip=tip))
    add('Pinyin yang tepat untuk %s (tidur) adalah …' % gl('睡觉'), ['shuì jiào', 'shuǐ jiào', 'shuì jiāo', 'suì jiào'], 0,
        ['Benar. 睡觉 = shuì jiào: sh- menggulung, kedua suku nada 4. ' + ex(S('他 现在 在 睡觉 。'), '{他:Dia} {现在:sekarang} {在:sedang} {睡觉:tidur}.'),
         'shuǐ (nada 3) adalah bunyi 水 (air), bukan 睡. ' + ex(S('请 多 喝 水 。'), '{请:Silakan} {多:banyak} {喝:minum} {水:air}.'),
         'jiāo (nada 1) salah; 觉 pada 睡觉 dibaca jiào (nada 4).',
         'suì memakai s- (lidah rata); 睡 memakai sh- (lidah menggulung).'], 'sh- (lidah menggulung) vs s- (lidah rata). 睡觉 shuì jiào vs 水 shuǐ.')
    add('Pinyin yang tepat untuk %s (dokter) adalah …' % gl('医生'), ['yī shēng', 'yī sēng', 'yí shēng', 'yī shěng'], 0,
        ['Benar. 医生 = yī shēng: dua nada 1 berurutan, sh- menggulung. ' + ex(S('医生 说 我 没事 。'), '{医生:Dokter} {说:berkata} {我:aku} {没事:baik-baik saja}.'),
         'sēng memakai s- (lidah rata); 医生 memakai sh- (lidah menggulung).',
         'yí (nada 2) salah; 医 bernada 1. Perubahan nada hanya untuk 一 dan 不, bukan 医.',
         'shěng (nada 3) salah; 生 bernada 1.'], '医 yī tidak berubah nada; yang berubah hanya 一 dan 不. Dua nada 1 = tinggi datar dua kali.')
    add('Pinyin yang tepat untuk %s (istirahat) adalah …' % gl('休息'), ['shū xi', 'xiū xi', 'xiū xí', 'qiū xi'], 1,
        ['shū memakai sh- (lidah menggulung); 休 memakai x- (lidah rata, bibir tersenyum).',
         'Benar. 休息 = xiū xi: x- + nada 1, lalu xi netral (ringan dan pendek). ' + ex(S('你 休息 一下 吧 。'), '{你:Kamu} {休息:istirahat} {一下:sebentar} ya.'),
         'xí (nada 2) salah; 息 pada 休息 dibaca netral (xi).',
         'qiū memakai q- (berhembus); 休 memakai x- (desis tipis).'], 'x- = lidah rata, bibir tersenyum, desis tipis. Pada 休息 suku kedua ringan.')
    add('休息一下 (istirahat sebentar): 一下 dibaca …', ['yī xià', 'yí xià', 'yì xià', 'yǐ xià'], 1,
        ['yī (nada 1) dipakai saat 一 berdiri sendiri atau dihitung (yī, èr, sān), bukan sebelum nada 4 seperti 下 xià. ' + ex(S('我 想 问 一下 医生 。'), '{我:Aku} {想:ingin} {问:bertanya} {一下:sedikit} kepada {医生:dokter}.'),
         'Benar. 一 sebelum nada 4 (下 xià) dibaca yí. ' + ex(S('我 想 问 一下 医生 。'), '{我:Aku} {想:ingin} {问:bertanya} {一下:sedikit} kepada {医生:dokter}.'),
         'yì dipakai sebelum nada 1, 2, 3 (一点儿 yì diǎnr), bukan sebelum nada 4. ' + ex(S('请 多 喝 一点儿 水 。'), '{请:Silakan} {多:banyak} {喝:minum} {一点儿:sedikit} {水:air}.'),
         'yǐ (nada 3) bukan bunyi 一 dalam kalimat.'], '一 + nada 4 → yí (一下 yí xià, 一个 yí ge); 一 + nada 1/2/3 → yì (一点儿 yì diǎnr).')
    add('不客气 (sama-sama) dibaca …', ['bù kè qi', 'bú kè qi', 'bū kè qi', 'bǔ kè qi'], 1,
        ['Dua nada 4 berurutan (不 bù + 客 kè): 不 berubah menjadi bú. Bentuk bù kè qi tidak dipakai dalam percakapan. ' + ex(S('谢谢 ！ 不客气 。'), '{谢谢:Terima kasih}! {不客气:Sama-sama}.'),
         'Benar. 不 sebelum nada 4 dibaca bú. ' + ex(S('谢谢 ！ 不客气 。'), '{谢谢:Terima kasih}! {不客气:Sama-sama}.'),
         'bū (nada 1) salah; 不 hanya bù atau bú.',
         'bǔ (nada 3) salah; 不 hanya bù atau bú.'], '不 + nada 4 → bú (不客气, 不要); 不 + nada 1/2/3 → bù. Pada 对不起 suku bu netral.')
    return dict(t='mcq', title='Pilihan ganda: pelafalan', instr='Pilih satu jawaban. Pembahasan muncul setelah menjawab.', qs=qs)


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
        rows += '<tr><td>%s</td><td>%s</td><td lang="id">%s<br><audio controls preload="metadata" src="audio/v22-zh-fitur%d.mp3" style="width:100%%;margin-top:6px"></audio></td></tr>' % (t, cells, note, n)
    return ('<h3 lang="id">Nada dan bunyi yang perlu dijaga</h3><p class="instr" lang="id">Tiap baris punya audio contoh cara ngomongnya: dengarkan, lalu tirukan saat jeda.</p>'
            '<div class="tw"><table><thead><tr><th>Fitur</th><th>Contoh hari ini</th><th>Catatan</th></tr></thead><tbody>%s</tbody></table></div>'
            '<p class="instr" lang="id">Pasangan yang paling sering tertukar hari ini: 睡觉 (shuì jiào) dan 水 (shuǐ), 医生 (yī shēng) dan 先生 (xiān sheng), 热 (rè) dan 这 (zhè), serta 休息 (xiū xi) dan 学习 (xué xí). Latihan ada di bawah.</p>') % rows


def pron_blocks():
    items = [dict(w='Semua kata berurutan', m='listen and repeat penuh', n='Satu file: tiap kata, kalimat contohnya, lalu jeda untuk menirukan.', a='audio/v22-zh-semua.mp3')]
    for i, (hz, py, ar, cls, s, tr, note) in enumerate(V, 1):
        items.append(dict(w=word(hz, py).glyph(), m=ar, rd=[[hz, disp(py), ar, col(hz)]], n=note, a='audio/v22-zh-w%02d.mp3' % i))
    b1 = dict(t='pron', title='Dengar lalu tirukan: 15 kata + 4 kata pendukung', instr='Setiap audio: kata, jeda, kalimat contoh, jeda untuk menirukan, lalu kata sekali lagi. Putar ulang sesukamu.', items=items)
    pit = []
    for n, ((t, its), nt) in enumerate(zip(PAIRS, PAIR_NOTES), 1):
        w = ''.join(word(it[0], it[1]).glyph() for it in its)
        rd = [[hz, disp(py), ar, col(hz)] for hz, py, ar, s in its]
        pit.append(dict(w=w, m=t, rd=rd, n=nt + ' Tiap kata diikuti kalimat pendek.', a='audio/v22-zh-pair%d.mp3' % n))
    chk = ['Saya membedakan sh- (医生 shēng, 睡 shuì), x- (休息 xiū) dan r- (热 rè).',
           'Saya membedakan akhiran -n (医院 yuàn, 关 guān) dan -ng (病 bìng, 生 shēng, 冷 lěng).',
           'Saya mengucap 有点儿 sebagai yóu diǎnr dan 很冷 sebagai hén lěng (dua nada 3 berurutan).',
           'Saya mengucap 一下 sebagai yí xià dan 一点儿 sebagai yì diǎnr; 不客气 sebagai bú kè qi.',
           'Saya membedakan 睡觉 shuì jiào (nada 4) dan 水 shuǐ (nada 3), serta 医生 yī shēng dan 先生 xiān sheng.',
           'Saya bisa mengucap 我昨天生病了, 我想去医院看病, dan 请多喝水, 多休息 dengan lancar tanpa melihat teks.']
    b2 = dict(t='pron', title='Pasangan bunyi mirip', instr='Dengarkan perbedaannya, lalu tirukan.', items=pit, check=chk)
    return b1, b2


def build():
    b1, b2 = pron_blocks()
    data = {'tabs': [
        {'id': 'kartu', 'label': '1 · Kartu', 'blocks': [
            {'t': 'html', 'html': '<h3 lang="id">15 kata tema “Kesehatan: ke dokter dan sakit” (+4 kata pendukung)</h3><p class="instr" lang="id">Tema sama dengan Listening 23 dan Grammar+Writing 22 hari ini. 15 kata inti: 医院, 医生, 病, 生病, 看病, 休息, 睡觉, 没事, 没关系, 对不起, 热, 冷, 打电话, 有点儿, dan 水. Empat kartu terakhir (多, 一下, 请, 回) adalah kata pendukung. Semua kata ada di daftar HSK 1 silabus 2025. Pinyin memakai tanda nada; suku kata netral ditulis tanpa tanda (xiū xi); 儿 ditulis menyatu: yǒu diǎnr. Warna tiap kata sama di hanzi, pinyin, arti, dan contoh.</p><div class="vcs">' + cards() + '</div>'},
            {'t': 'html', 'html': form_table()}]},
        {'id': 'pilihan', 'label': '2 · Pilihan ganda', 'blocks': [mcq_vocab()]},
        {'id': 'isian', 'label': '3 · Isian', 'blocks': [fills()]},
        {'id': 'lafal', 'label': '4 · Pelafalan', 'blocks': [{'t': 'html', 'html': fitur_table()}, b1, b2, pron_mcq()]},
    ]}
    shell = ROOT + '/vocab-8/2026-12/vocab-8_kamis_3_12_2026.html'
    sub = 'Fase 1, Senin 14 Desember 2026. 15 kata tema kesehatan: ke dokter dan sakit (sama dengan Listening 23 hari ini) plus 4 kata pendukung, pilihan ganda, isian, dan bagian Pelafalan dengan audio “dengar lalu tirukan”.'
    how = ['Mulai dari tab Kartu: baca kata, pinyin, dan contoh. Tombol Pinyin On/Off menyembunyikan pinyin supaya kamu menguji diri; tombol Terjemahan menyembunyikan arti Indonesia. Warna kata tetap.',
           'Kerjakan Pilihan ganda dan Isian. Setiap jawaban salah dibahas: kenapa salah, jawaban benar, contoh, dan tip.',
           'Buka tab Pelafalan: putar audio, tirukan keras-keras, lalu centang daftar periksa. Daftar itu penilaian mandiri, bukan penilaian suara otomatis.']
    footer = ('Sumber/acuan: kosakata HSK 1 silabus 2025 (acuan daftar krmanik/HSK-3.0, dicek otomatis: semua kata ada di HSK 1); pinyin dan arti ditulis sendiri dan dicek ulang dengan pengetahuan sendiri. '
              'Kata pembanding di tab Pelafalan (先生, 学习, 这) hanya untuk latihan bunyi dan juga ada di HSK 1. Audio: Kokoro TTS v1.1-zh (suara bawaan Mandarin); kualitas nada dari mesin TTS, jadi cocokkan juga dengan pinyin tertulis. Kelas dibuat dengan bantuan Claude.')
    shell_data_page(shell, OUT, 'Vocab 22 · Mandarin HSK 1 · Kesehatan: ke Dokter dan Sakit', 'Vocab 22: Mandarin HSK 1 · Kesehatan: ke Dokter dan Sakit', sub, how, footer, data)
    s = open(OUT, encoding='utf-8').read()
    old = """'<li><b>'+x[0]+'</b> <span class="rdr">'"""
    assert old in s
    s = s.replace(old, """'<li class="rw'+(x[3]?' w'+x[3]:'')+'"><b>'+x[0]+'</b> <span class="rdr">'""")
    open(OUT, 'w', encoding='utf-8').write(s)
    print('ok', OUT, len(s))


if __name__ == '__main__':
    os.makedirs(os.path.dirname(OUT), exist_ok=True); build()
