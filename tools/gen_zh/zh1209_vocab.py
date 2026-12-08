import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zhlib
from zhlib import *
from zh1209_s import *
from zh1209_v import *
ROOT = '/home/claude/vocab-1'
OUT = ROOT + '/vocab-16/2026-12/vocab-16_rabu_9_12_2026.html'
VD = {v[0]: v for v in V}
# kata pembanding / pengecoh yang bukan kata inti hari ini (semua HSK 1)
VD['买'] = ('买', 'mǎi', 'membeli', '', S('我 买 衣服 。'), '{我:Aku} {买:membeli} {衣服:pakaian}.', '')
VD['贵'] = ('贵', 'guì', 'mahal', '', S('这 件 衣服 很 贵 。'), '{这:Ini} {件:buah} {衣服:pakaian} sangat {贵:mahal}.', '')
VD['什么'] = ('什么', 'shén me', 'apa', '', S('你 穿 什么 ？'), '{你:Kamu} {穿:memakai} {什么:apa}?', '')
VD['个'] = ('个', 'gè', 'buah (penggolong umum)', '', S('我 有 三 个 朋友 。'), 'Aku punya tiga {个:orang} teman.', '')
VD['本'] = ('本', 'běn', 'buah (penggolong buku)', '', S('我 有 一|yì 本 书 。'), 'Aku punya satu {本:buah} buku.', '')
VD['杯'] = ('杯', 'bēi', 'gelas (penggolong minuman)', '', S('我 喝 一 杯 水 。'), 'Aku minum satu {杯:gelas} air.', '')
VD['便宜'] = ('便宜', 'pián yi', 'murah', '', S('这 件 衣服 很 便宜 。'), '{这:Ini} {件:buah} {衣服:pakaian} sangat {便宜:murah}.', '')
zhlib.LEX.update({'三': 'sān', '个': 'gè', '本': 'běn', '杯': 'bēi'})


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
     (S('请问 ， 今天 的 天气 怎么样 ？'), 'Qǐng wèn, jīn tiān de tiān qì zěn me yàng?', 'Formal: bertanya cuaca dengan sopan (请问 = permisi)', S('今天 天气 怎么样 ？'), 'Jīn tiān tiān qì zěn me yàng?', 'Sehari-hari: langsung, kepada teman'),
     (S('今天 天气 非常 冷 。'), 'Jīn tiān tiān qì fēi cháng lěng.', 'Formal: 非常 (sangat) untuk pernyataan yang rapi', S('今天 太 冷 了 ！'), 'Jīn tiān tài lěng le!', 'Sehari-hari: 太…了 (terlalu/dingin sekali!) terdengar spontan'),
     (S('这 件 衣服 非常 漂亮 。'), 'Zhè jiàn yī fu fēi cháng piào liang.', 'Formal: memuji dengan 非常 + 漂亮', S('这 件 真 好看 ！'), 'Zhè jiàn zhēn hǎo kàn!', 'Sehari-hari: 真 + 好看 (bagus banget), tanpa menyebut 衣服'),
    ]
    r = ''.join('<tr><td>%s<br><span class="ir">%s</span><br><span class="ir" lang="id">%s</span></td><td>%s<br><span class="ir">%s</span><br><span class="ir" lang="id">%s</span></td></tr>' % (a.glyph(), ap, an, b.glyph(), bp, bn) for a, ap, an, b, bp, bn in rows)
    return '<h3 lang="id">Formal dan sehari-hari</h3><p class="instr" lang="id">Pasangan ungkapan untuk bicara soal cuaca dan pakaian: bentuk sopan dan ucapan santai.</p><div class="tw"><table><thead><tr><th>Formal</th><th>Sehari-hari</th></tr></thead><tbody>%s</tbody></table></div>' % r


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
    o, w = arti_q('天气', ['衣服', '雨', '雪'], 0)
    add('Apa arti %s (tiān qì)?' % gl('天气'), [VD[x][2] for x in o], 0, w, '天 = langit/hari, 气 = udara. 天气 = cuaca; tanyakan dengan 天气怎么样？')
    o, w = arti_q('穿', ['买', '热', '冷'], 1)
    add('Apa arti %s (chuān)?' % gl('穿'), [VD[x][2] for x in o], 1, w, '穿 dipakai untuk pakaian: 穿衣服. Jangan tertukar dengan 买 mǎi (membeli).')
    o, w = hz_q('冷', 'dingin', ['热', '新', '雨'], 2)
    add('Kata untuk “dingin” adalah …', [gl(x) for x in o], 2, w, '冷 lěng = dingin; 热 rè = panas. Pasangan lawan kata yang paling sering dipakai untuk cuaca.')
    o, w = hz_q('下雨', 'turun hujan', ['雨', '雪', '太'], 1)
    add('Untuk “turun hujan” (kata kerja) dipakai …', [gl(x) for x in o], 1, w, '雨 = hujan (kata benda); 下雨 = turun hujan. Salju: 下雪 (turun salju).')
    o, w = hz_q('新', 'baru', ['件', '好看', '真'], 3)
    add('Kata sifat untuk “baru” adalah …', [gl(x) for x in o], 3, w, '新 xīn = baru: 新衣服. Jangan keliru dengan 星 xīng (星期).')
    o, w = hz_q('件', 'buah (penggolong pakaian)', ['衣服', '穿', '新'], 0)
    add('Penggolong untuk pakaian (一___衣服) adalah …', [gl(x) for x in o], 0, w, '一件衣服 = satu buah baju. Buku: 本, gelas: 杯, umum: 个.')
    o, w = hz_q('怎么样', 'bagaimana', ['什么', '真', '有点儿'], 0)
    add('Kata tanya untuk “bagaimana?” adalah …', [gl(x) for x in o], 0, w, '天气怎么样？ / 这件怎么样？ Ditaruh di akhir kalimat tanya.')
    why = ['Benar. {太:太 (tài)} + sifat + 了 = “terlalu / … sekali”: 太热了. ' + s('今天 太 热 了 。', '{今天:Hari ini} {太:terlalu} {热:panas}.'),
           '{怎么样:怎么样 (zěn me yàng)} = bagaimana; kata tanya, bukan penguat. ' + s('今天 天气 怎么样 ？', '{今天:Hari ini} {天气:cuaca} {怎么样:bagaimana}?'),
           '{雨:雨 (yǔ)} = hujan; kata benda, tidak bisa menjadi penguat “terlalu”. ' + s('雨 很 大 。', '{雨:Hujan} sangat deras.'),
           '{穿:穿 (chuān)} = memakai; kata kerja pakaian, bukan penguat. ' + s('你 穿 什么 ？', '{你:Kamu} {穿:memakai} apa?')]
    add('“Hari ini panas sekali / terlalu panas!” = 今天___热了。', ['太', '怎么样', '雨', '穿'], 0, [kw(x) for x in why], 'Pola 太 + sifat + 了 hampir selalu dipakai bersama; tanpa 了 terdengar kurang tuntas.')
    why = ['Benar. 今天天气{怎么样:怎么样}？ Kata tanya ditaruh di akhir. ' + s('今天 天气 怎么样 ？', '{今天:Hari ini} {天气:cuaca} {怎么样:bagaimana}?'),
           '什么 (shén me) = apa; menanyakan benda, bukan keadaan cuaca. ' + s('你 穿 什么 ？', '{你:Kamu} {穿:memakai} apa?'),
           '谁 (shéi) = siapa; menanyakan orang. ' + s('他 是 谁 ？', 'Dia adalah siapa?'),
           '几 (jǐ) = berapa (jumlah kecil), bukan keadaan. ' + s('你 几 岁 ？', 'Kamu berapa tahun?')]
    add('“Cuaca hari ini bagaimana?” = 今天天气___？', ['怎么样', '什么', '谁', '几'], 0, [kw(x) for x in why], 'Keadaan/kualitas ditanyakan dengan 怎么样; benda dengan 什么.')
    why = ['个 (gè) = penggolong umum untuk orang dan banyak benda; untuk pakaian dipakai 件. ' + s('我 有 三 个 朋友 。', 'Aku punya tiga {个:orang} teman.'),
           'Benar. {件:件 (jiàn)} = penggolong pakaian: 一件衣服. ' + s('我 买 一|yí 件 衣服 。', '{我:Aku} membeli satu {件:buah} {衣服:pakaian}.'),
           '本 (běn) = penggolong buku. ' + s('我 有 一|yì 本 书 。', 'Aku punya satu {本:buah} buku.'),
           '杯 (bēi) = gelas (penggolong minuman). ' + s('我 喝 一 杯 水 。', 'Aku minum satu {杯:gelas} air.')]
    add('“Satu buah baju” = 一___衣服。', ['个', '件', '本', '杯'], 1, [kw(x) for x in why], 'Penggolong dipilih menurut bendanya: pakaian 件, buku 本, gelas 杯.')
    why = ['Benar. {有点儿:有点儿 (yǒu diǎnr)} + sifat = agak …, biasanya untuk hal yang kurang enak: 有点儿冷. ' + s('今天 有点儿 冷 。', '{今天:Hari ini} {有点儿:agak} {冷:dingin}.'),
           '{一点儿:一点儿 (yì diǎnr)} dipakai SESUDAH sifat: 冷一点儿; di depan sifat salah. ' + s('便宜 一点儿 吧 。', '{便宜:Murah} {一点儿:sedikit} dong.'),
           '{下雨:下雨 (xià yǔ)} = turun hujan; kata kerja, tidak bisa di depan 冷 sebagai penguat. ' + s('今天 下雨 了 。', '{今天:Hari ini} {下雨:turun hujan}.'),
           '{衣服:衣服 (yī fu)} = pakaian; kata benda, bukan penguat. ' + s('我 买 衣服 。', '{我:Aku} membeli {衣服:pakaian}.')]
    add('“Aku agak kedinginan.” = 我___冷。', ['有点儿', '一点儿', '下雨', '衣服'], 0, [kw(x) for x in why], '有点儿 + sifat (di depan) = agak …; sifat + 一点儿 (di belakang) = lebih … sedikit.')
    why = ['Benar. {穿:穿 (chuān)} = memakai pakaian: 穿新衣服. ' + s('你 穿 什么 ？', '{你:Kamu} {穿:memakai} apa?'),
           '买 (mǎi) = membeli, bukan memakai. ' + s('我 买 衣服 。', '{我:Aku} {买:membeli} {衣服:pakaian}.'),
           '下 (xià) = turun; dipakai pada 下雨 dan 下雪, bukan untuk pakaian. ' + s('今天 下雨 了 。', '{今天:Hari ini} {下雨:turun hujan}.'),
           '有点儿 (yǒu diǎnr) = agak; penguat, bukan kata kerja. ' + s('今天 有点儿 冷 。', '{今天:Hari ini} {有点儿:agak} {冷:dingin}.')]
    add('“Aku (sedang) memakai baju baru.” = 我___新衣服。', ['穿', '买', '下', '有点儿'], 0, [kw(x) for x in why], '穿 = memakai; 买 = membeli. Dua kata yang sering muncul bersama 衣服.')
    return dict(t='mcq', title='Pilihan ganda: kosakata cuaca dan pakaian', instr='Pilih satu jawaban. Pembahasan muncul setelah menjawab.', qs=qs)


def fills():
    qs = []
    def add(q, ans, show, e, hint, tip):
        qs.append(dict(q=q, ans=ans, show=show, e=kw(e), hint=hint, tip=tip))
    add('今天___雨了。 (turun; pinyin tanpa nada atau hanzi)', ['xia', '下'], 'xià (下)', '“Turun (hujan)” = {下雨:下} + 雨. ' + ex(S('今天 下雨 了 。'), '{今天:Hari ini} {下雨:turun hujan}.'), 'tanpa nada', '下雨 = turun hujan; 下雪 = turun salju.')
    add('你___什么？ (memakai; pinyin tanpa nada atau hanzi)', ['chuan', '穿'], 'chuān (穿)', '“Memakai” = {穿:穿}. ' + ex(S('你 穿 什么 ？'), '{你:Kamu} {穿:memakai} apa?'), 'tanpa nada', '穿 dipakai untuk pakaian: 穿衣服.')
    add('今天天气___？ (bagaimana; pinyin tanpa nada atau hanzi)', ['zenmeyang', '怎么样'], 'zěn me yàng (怎么样)', '“Bagaimana” = {怎么样:怎么样}. ' + ex(S('今天 天气 怎么样 ？'), '{今天:Hari ini} {天气:cuaca} {怎么样:bagaimana}?'), 'tanpa nada, spasi boleh', '怎么样 ditaruh di akhir kalimat tanya.')
    add('这件衣服很___。 (bagus dilihat; pinyin tanpa nada atau hanzi)', ['haokan', '好看'], 'hǎo kàn (好看)', '“Bagus dilihat” = {好看:好看}. ' + ex(S('这 件 衣服 很 好看 。'), '{这:Ini} {件:buah} {衣服:pakaian} sangat {好看:bagus}.'), 'tanpa nada, spasi boleh', '好看 = enak dipandang (pakaian, pemandangan, orang).')
    add('今天___热了。 (terlalu; pinyin tanpa nada atau hanzi)', ['tai', '太'], 'tài (太)', '“Terlalu” = {太:太} + sifat + 了. ' + ex(S('今天 太 热 了 。'), '{今天:Hari ini} {太:terlalu} {热:panas}.'), 'tanpa nada', '太…了 = terlalu / … sekali.')
    add('我买一___衣服。 (penggolong; pinyin tanpa nada atau hanzi)', ['jian', '件'], 'jiàn (件)', 'Penggolong pakaian = {件:件}. ' + ex(S('我 买 一|yí 件 衣服 。'), '{我:Aku} membeli satu {件:buah} {衣服:pakaian}.'), 'tanpa nada', '件 jiàn (pakaian) dan 见 jiàn (bertemu) bunyinya sama.')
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
        rows += '<tr><td>%s</td><td>%s</td><td lang="id">%s<br><audio controls preload="metadata" src="audio/v16-zh-fitur%d.mp3" style="width:100%%;margin-top:6px"></audio></td></tr>' % (t, cells, note, n)
    return ('<h3 lang="id">Nada dan bunyi yang perlu dijaga</h3><p class="instr" lang="id">Tiap baris punya audio contoh cara ngomongnya: dengarkan, lalu tirukan saat jeda.</p>'
            '<div class="tw"><table><thead><tr><th>Fitur</th><th>Contoh hari ini</th><th>Catatan</th></tr></thead><tbody>%s</tbody></table></div>'
            '<p class="instr" lang="id">Pasangan yang paling sering tertukar hari ini: 雪 (xuě) dan 学 (xué), 件 dan 见 (sama-sama jiàn), 新 (xīn) dan 星 (xīng), serta 冷 (lěng) dan 能 (néng). Latihan ada di bawah.</p>') % rows


def pron_blocks():
    items = [dict(w='Semua kata berurutan', m='listen and repeat penuh', n='Satu file: tiap kata, kalimat contohnya, lalu jeda untuk menirukan.', a='audio/v16-zh-semua.mp3')]
    for i, (hz, py, ar, cls, s, tr, note) in enumerate(V, 1):
        items.append(dict(w=word(hz, py).glyph(), m=ar, rd=[[hz, disp(py), ar, col(hz)]], n=note, a='audio/v16-zh-w%02d.mp3' % i))
    b1 = dict(t='pron', title='Dengar lalu tirukan: 15 kata + 4 kata pendukung', instr='Setiap audio: kata, jeda, kalimat contoh, jeda untuk menirukan, lalu kata sekali lagi. Putar ulang sesukamu.', items=items)
    pit = []
    for n, ((t, its), nt) in enumerate(zip(PAIRS, PAIR_NOTES), 1):
        w = ''.join(word(it[0], it[1]).glyph() for it in its)
        rd = [[hz, disp(py), ar, col(hz)] for hz, py, ar, s in its]
        pit.append(dict(w=w, m=t, rd=rd, n=nt + ' Tiap kata diikuti kalimat pendek.', a='audio/v16-zh-pair%d.mp3' % n))
    chk = ['Saya membedakan 雪 xuě (nada 3, salju) dan 学 xué (nada 2, belajar).',
           'Saya mengucap ü dengan bibir bulat: yǔ (雨), xuě (雪), qù (去).',
           'Saya mengucap 有点儿 sebagai yóu diǎnr (dua nada 3 berurutan) dan 儿 menyatu menjadi -r.',
           'Saya membedakan -n dan -ng: 新 xīn (baru) dan 星 xīng (星期).',
           'Saya mengucap 一件 sebagai yí jiàn dan 一点儿 sebagai yì diǎnr.',
           'Saya bisa mengucap 今天天气怎么样, 今天太热了, dan 这件衣服很好看 dengan lancar tanpa melihat teks.']
    b2 = dict(t='pron', title='Pasangan bunyi mirip', instr='Dengarkan perbedaannya, lalu tirukan.', items=pit, check=chk)
    return b1, b2


def pron_mcq():
    qs = []
    def add(q, opts, ans, why, tip): qs.append(dict(q=q, opts=opts, ans=ans, why=[kw(w) for w in why], tip=tip))
    add('Pinyin yang tepat untuk %s (salju) adalah …' % gl('雪'), ['xuě', 'xué', 'xuè', 'xuē'], 0,
        ['Benar. 雪 = xuě: nada 3 (rendah), “salju”. ' + ex(S('外边 下 雪 了 。'), '{外边:Di luar} turun {雪:salju}.'),
         'xué (nada 2) = 学 “belajar”, bukan 雪. ' + ex(S('我 在 学校 学 汉语 。'), 'Aku belajar bahasa Mandarin di sekolah.'),
         'xuè (nada 4) salah; 雪 bernada 3.',
         'xuē (nada 1) salah; 雪 bernada 3.'], 'Salju (雪, nada 3) dan belajar (学, nada 2) sama-sama “xüe”; bedanya hanya nada.')
    add('件 (jiàn, penggolong pakaian) dan 见 (jiàn, bertemu) dibedakan oleh …', ['tidak ada bedanya dalam bunyi; hanzi dan arti yang berbeda', 'nada: 件 nada 2, 见 nada 4', 'huruf awal: j- vs q-', 'jumlah suku kata'], 0,
        ['Benar. Keduanya jiàn (nada 4) dan bunyinya persis sama; konteks dan hanzinya yang membedakan. ' + ex(S('明天 见 。'), 'Sampai besok (sampai jumpa besok).'),
         'Salah: keduanya nada 4. ' + ex(S('我 买 一|yí 件 衣服 。'), '{我:Aku} membeli satu {件:buah} {衣服:pakaian}.'),
         'Salah: keduanya berawalan j-. ' + ex(S('明天 见 。'), 'Sampai besok.'),
         'Salah: keduanya satu suku kata. ' + ex(S('我 买 一|yí 件 衣服 。'), '{我:Aku} membeli satu {件:buah} {衣服:pakaian}.')], 'Dalam kalimat, 一件衣服 vs 明天见: posisinya sudah jelas dari konteks.')
    add('有点儿 ditulis yǒu diǎnr. Cara mengucapkannya yang wajar adalah …', ['yǒu diǎnr, kedua nada 3 penuh', 'yóu diǎnr (suku pertama naik)', 'yōu diǎnr (suku pertama tinggi datar)', 'yòu diǎnr (suku pertama turun)'], 1,
        ['Dua nada 3 berurutan tidak dibaca penuh keduanya; suku pertama menjadi naik. ' + ex(S('今天 有点儿 冷 。'), '{今天:Hari ini} {有点儿:agak} {冷:dingin}.'),
         'Benar. Dua nada 3 berurutan: suku pertama dibaca naik (yóu), tulisan pinyin tetap yǒu. ' + ex(S('今天 有点儿 冷 。'), '{今天:Hari ini} {有点儿:agak} {冷:dingin}.'),
         'yōu (nada 1) salah; 有 bukan tinggi datar. ' + ex(S('今天 有点儿 冷 。'), '{今天:Hari ini} {有点儿:agak} {冷:dingin}.'),
         'yòu (nada 4) salah; 有 berubah menjadi naik, bukan turun. ' + ex(S('今天 有点儿 冷 。'), '{今天:Hari ini} {有点儿:agak} {冷:dingin}.')], 'Aturan: 3 + 3 → 2 + 3. Contoh lain: 很冷 dibaca hén lěng.')
    add('一件衣服 (satu buah baju) dibaca …', ['yī jiàn', 'yí jiàn', 'yì jiàn', 'yǐ jiàn'], 1,
        ['yī (nada 1) dipakai saat 一 berdiri sendiri atau dihitung (yī, èr, sān), bukan sebelum nada 4. ' + ex(S('我 买 一|yí 件 衣服 。'), '{我:Aku} membeli satu {件:buah} {衣服:pakaian}.'),
         'Benar. 一 sebelum nada 4 (jiàn) dibaca yí. ' + ex(S('我 买 一|yí 件 衣服 。'), '{我:Aku} membeli satu {件:buah} {衣服:pakaian}.'),
         'yì dipakai sebelum nada 1, 2, 3 (一点儿 yì diǎnr), bukan sebelum nada 4. ' + ex(S('便宜 一点儿 吧 。'), '{便宜:Murah} {一点儿:sedikit} dong.'),
         'yǐ (nada 3) bukan bunyi 一 dalam kalimat.'], '一 + nada 4 → yí; 一 + nada 1/2/3 → yì.')
    return dict(t='mcq', title='Pilihan ganda: pelafalan', instr='Pilih satu jawaban. Pembahasan muncul setelah menjawab.', qs=qs)


def build():
    b1, b2 = pron_blocks()
    data = {'tabs': [
        {'id': 'kartu', 'label': '1 · Kartu', 'blocks': [
            {'t': 'html', 'html': '<h3 lang="id">15 kata tema “Cuaca dan pakaian” (+4 kata pendukung)</h3><p class="instr" lang="id">Tema sama dengan Listening 17 dan Grammar+Writing 16 hari ini. 15 kata inti: 天气, 冷, 热, 雨, 下雨, 雪, 衣服, 穿, 件, 新, 好看, 太, 真, 有点儿, dan 怎么样. Empat kartu terakhir (漂亮, 非常, 一点儿, 白天) adalah kata pendukung. Semua kata ada di daftar HSK 1 silabus 2025. Pinyin memakai tanda nada; suku kata netral ditulis tanpa tanda (yī fu); 儿 ditulis menyatu: yǒu diǎnr. Warna tiap kata sama di hanzi, pinyin, arti, dan contoh.</p><div class="vcs">' + cards() + '</div>'},
            {'t': 'html', 'html': form_table()}]},
        {'id': 'pilihan', 'label': '2 · Pilihan ganda', 'blocks': [mcq_vocab()]},
        {'id': 'isian', 'label': '3 · Isian', 'blocks': [fills()]},
        {'id': 'lafal', 'label': '4 · Pelafalan', 'blocks': [{'t': 'html', 'html': fitur_table()}, b1, b2, pron_mcq()]},
    ]}
    shell = ROOT + '/vocab-8/2026-12/vocab-8_kamis_3_12_2026.html'
    sub = 'Fase 1, Rabu 9 Desember 2026. 15 kata tema cuaca dan pakaian (sama dengan Listening 17 hari ini) plus 4 kata pendukung, pilihan ganda, isian, dan bagian Pelafalan dengan audio “dengar lalu tirukan”.'
    how = ['Mulai dari tab Kartu: baca kata, pinyin, dan contoh. Tombol Pinyin On/Off menyembunyikan pinyin supaya kamu menguji diri; tombol Terjemahan menyembunyikan arti Indonesia. Warna kata tetap.',
           'Kerjakan Pilihan ganda dan Isian. Setiap jawaban salah dibahas: kenapa salah, jawaban benar, contoh, dan tip.',
           'Buka tab Pelafalan: putar audio, tirukan keras-keras, lalu centang daftar periksa. Daftar itu penilaian mandiri, bukan penilaian suara otomatis.']
    footer = ('Sumber/acuan: kosakata HSK 1 silabus 2025 (acuan daftar krmanik/HSK-3.0, dicek otomatis: semua kata ada di HSK 1); pinyin dan arti ditulis sendiri dan dicek ulang dengan pengetahuan sendiri. '
              'Kata pembanding di tab Pelafalan (学, 见, 星期六, 能) hanya untuk latihan bunyi dan juga ada di HSK 1. Audio: Kokoro TTS v1.1-zh (suara bawaan Mandarin); kualitas nada dari mesin TTS, jadi cocokkan juga dengan pinyin tertulis. Kelas dibuat dengan bantuan Claude.')
    shell_data_page(shell, OUT, 'Vocab 16 · Mandarin HSK 1 · Cuaca dan Pakaian', 'Vocab 16: Mandarin HSK 1 · Cuaca dan Pakaian', sub, how, footer, data)
    s = open(OUT, encoding='utf-8').read()
    old = """'<li><b>'+x[0]+'</b> <span class="rdr">'"""
    assert old in s
    s = s.replace(old, """'<li class="rw'+(x[3]?' w'+x[3]:'')+'"><b>'+x[0]+'</b> <span class="rdr">'""")
    open(OUT, 'w', encoding='utf-8').write(s)
    print('ok', OUT, len(s))


if __name__ == '__main__':
    os.makedirs(os.path.dirname(OUT), exist_ok=True); build()
