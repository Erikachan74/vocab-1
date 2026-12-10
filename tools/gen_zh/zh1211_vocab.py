import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zhlib
from zhlib import *
from zh1211_s import *
from zh1211_v import *
ROOT = '/home/claude/vocab-1'
OUT = ROOT + '/vocab-20/2026-12/vocab-20_jumat_11_12_2026.html'
VD = {v[0]: v for v in V}
# kata pembanding / pengecoh yang bukan kata inti hari ini (semua HSK 1)
def _ex(hz, py, ar, s, tr):
    VD[hz] = (hz, py, ar, '', s, tr, '')
_ex('个', 'gè', 'buah (penggolong umum)', S('我 有 一|yí 个 朋友 。'), '{我:Aku} punya satu {个:orang} teman.')
_ex('件', 'jiàn', 'buah (penggolong pakaian)', S('我 有 一|yí 件 新 衣服 。'), '{我:Aku} punya satu {件:helai} baju baru.')
_ex('好看', 'hǎo kàn', 'enak dilihat; bagus; cantik', S('这 个 电影 很 好看 。'), '{电影:Film} {这:ini} {很:sangat} {好看:bagus}.')
_ex('好吃', 'hǎo chī', 'enak (dimakan)', S('这 个 苹果 很 好吃 。'), '{苹果:Apel} {这:ini} {很:sangat} {好吃:enak}.')
_ex('星期', 'xīng qī', 'pekan; minggu (tujuh hari)', S('一|yí 个 星期 有 七 天 。'), 'Satu {星期:minggu} ada tujuh {天:hari}.')
_ex('今天', 'jīn tiān', 'hari ini', S('今天 我 在 家 。'), '{今天:Hari ini} {我:aku} di rumah.')
_ex('明天', 'míng tiān', 'besok', S('明天 我 去 学校 。'), '{明天:Besok} {我:aku} pergi ke sekolah.')
_ex('电视', 'diàn shì', 'televisi', S('我 喜欢 看 电视 。'), '{我:Aku} suka menonton {电视:televisi}.')
_ex('忙', 'máng', 'sibuk', S('我 今天 很 忙 。'), '{我:Aku} {今天:hari ini} {很:sangat} {忙:sibuk}.')
zhlib.LEX.update({'个': 'gè', '件': 'jiàn'})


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
     (S('请问 ， 你 喜欢 听 什么 歌 ？'), 'Qǐng wèn, nǐ xǐ huan tīng shén me gē?', 'Formal: bertanya selera dengan sopan (请问 = permisi)', S('你 爱 听 什么 歌 ？'), 'Nǐ ài tīng shén me gē?', 'Sehari-hari: 爱 lebih lisan, “doyan dengerin lagu apa?”'),
     (S('这 个 电影 非常 好看 。'), 'Zhè ge diàn yǐng fēi cháng hǎo kàn.', 'Formal: 非常 = sangat, rapi dan netral', S('这 个 电影 真 好看 ！'), 'Zhè ge diàn yǐng zhēn hǎo kàn!', 'Sehari-hari: 真 + seruan, “filmnya bagus banget!”'),
     (S('星期天 你 有 时间 吗 ？'), 'Xīng qī tiān nǐ yǒu shí jiān ma?', 'Formal: menanyakan waktu luang dengan sopan', S('星期天 去 玩 吧 ！'), 'Xīng qī tiān qù wán ba!', 'Sehari-hari: 吧 mengajak, “Minggu main yuk!”'),
    ]
    r = ''.join('<tr><td>%s<br><span class="ir">%s</span><br><span class="ir" lang="id">%s</span></td><td>%s<br><span class="ir">%s</span><br><span class="ir" lang="id">%s</span></td></tr>' % (a.glyph(), ap, an, b.glyph(), bp, bn) for a, ap, an, b, bp, bn in rows)
    return '<h3 lang="id">Formal dan sehari-hari</h3><p class="instr" lang="id">Pasangan ungkapan untuk bicara soal hobi dan film: bentuk sopan dan ucapan santai.</p><div class="tw"><table><thead><tr><th>Formal</th><th>Sehari-hari</th></tr></thead><tbody>%s</tbody></table></div>' % r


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
    o, w = arti_q('喜欢', ['爱', '玩', '听'], 0)
    add('Apa arti %s (xǐ huan)?' % gl('喜欢'), [VD[x][2] for x in o], 0, w, '喜欢 = suka (ringan, sehari-hari); 爱 = cinta/sayang (lebih kuat). 喜欢 + kata kerja: 喜欢听歌.')
    o, w = arti_q('猫', ['狗', '它', '只'], 2)
    add('Apa arti %s (māo)?' % gl('猫'), [VD[x][2] for x in o], 2, w, '猫 māo = kucing, 狗 gǒu = anjing. 只 bukan nama hewan, melainkan penggolongnya.')
    o, w = hz_q('电影', 'film', ['歌', '电视', '写'], 1)
    add('Kata untuk “film” adalah …', [gl(x) for x in o], 1, w, '看电影 = menonton film; 听歌 = mendengarkan lagu; 看电视 = menonton televisi.')
    o, w = hz_q('好听', 'enak didengar', ['好看', '好玩儿', '好吃'], 0)
    add('Untuk “lagunya enak didengar” dipakai …', [gl(x) for x in o], 0, w, '好 + kata kerja: 好听 (enak didengar), 好看 (enak dilihat), 好吃 (enak dimakan), 好玩儿 (asyik dimainkan).')
    o, w = hz_q('星期天', 'hari Minggu', ['星期', '今天', '明天'], 2)
    add('Untuk “hari Minggu” dipakai …', [gl(x) for x in o], 2, w, '星期 = pekan; 星期天 = hari Minggu (juga 星期日). 今天 = hari ini, 明天 = besok.')
    o, w = hz_q('唱', 'menyanyi', ['听', '写', '玩'], 3)
    add('Kata kerja untuk “menyanyi” adalah …', [gl(x) for x in o], 3, w, '唱歌 = bernyanyi; 听歌 = mendengarkan lagu. 唱 chàng (nada 4) dan 听 tīng (nada 1) mudah tertukar.')
    why = ['{个:个 (gè)} adalah penggolong umum (orang, benda) dan tidak lazim untuk menghitung hewan kecil dalam bahasa baku. ' + s('我 有 一|yí 个 朋友 。', '{我:Aku} punya satu {个:orang} teman.'),
           'Benar. {只:只 (zhī)} = penggolong hewan kecil: 两只猫, 一只狗. ' + s('我 家 有 一|yì 只 猫 。', 'Di {家:rumah}ku ada satu {只:ekor} {猫:kucing}.'),
           '{本:本 (běn)} = penggolong buku dan majalah, bukan hewan. ' + s('我 有 两 本 书 。', '{我:Aku} punya {两:dua} {本:buah} {书:buku}.'),
           '{件:件 (jiàn)} = penggolong pakaian, bukan hewan. ' + s('我 有 一|yí 件 新 衣服 。', '{我:Aku} punya satu {件:helai} baju baru.')]
    add('“Aku punya dua ekor kucing.” = 我有两___猫。', ['个', '只', '本', '件'], 1, [kw(x) for x in why], 'Angka + penggolong + benda: 两只猫, 一本书, 一件衣服. Hewan kecil memakai 只.')
    why = ['Benar. {会:会 (huì)} = bisa (karena dipelajari); 会唱歌 = bisa menyanyi. ' + s('我 会 唱 歌 。', '{我:Aku} {会:bisa} {唱:menyanyikan} {歌:lagu}.'),
           '{玩:玩 (wán)} = bermain; 她玩唱歌 tidak membentuk kalimat yang wajar. ' + s('星期天 我 想 去 玩 。', '{星期天:Hari Minggu} {我:aku} {想:mau} pergi {玩:bermain}.'),
           '{好听:好听 (hǎo tīng)} = enak didengar, kata sifat; bukan kata kerja bantu untuk “bisa”. ' + s('他 唱 的 歌 很 好听 。', '{歌:Lagu} yang {他:dia} {唱:nyanyikan} {很:sangat} {好听:enak didengar}.'),
           '{朋友:朋友 (péng you)} = teman, kata benda; 她朋友唱歌 mengubah arti kalimat. ' + s('我 朋友 喜欢 猫 。', '{朋友:Temanku} {喜欢:suka} {猫:kucing}.')]
    add('“Dia bisa menyanyi.” = 她___唱歌。', ['会', '玩', '好听', '朋友'], 0, [kw(x) for x in why], '会 + kata kerja = bisa melakukan sesuatu karena dipelajari. Bentuk tidak bisa: 不会 (bú huì).')
    why = ['{好看:好看 (hǎo kàn)} = enak dilihat; tidak cocok untuk lagu. ' + s('这 个 电影 很 好看 。', '{电影:Film} {这:ini} {很:sangat} {好看:bagus}.'),
           '{好玩儿:好玩儿 (hǎo wánr)} = seru, asyik dimainkan; tidak untuk lagu. ' + s('今天 很 好玩儿 ！', '{今天:Hari ini} {很:sangat} {好玩儿:seru}!'),
           'Benar. {好听:好听 (hǎo tīng)} = enak didengar. ' + s('他 唱 的 歌 很 好听 。', '{歌:Lagu} yang {他:dia} {唱:nyanyikan} {很:sangat} {好听:enak didengar}.'),
           '{好吃:好吃 (hǎo chī)} = enak dimakan; tidak untuk lagu. ' + s('这 个 苹果 很 好吃 。', '{苹果:Apel} {这:ini} {很:sangat} {好吃:enak}.')]
    add('“Lagu yang dia nyanyikan enak didengar.” = 她唱的歌很___。', ['好看', '好玩儿', '好听', '好吃'], 2, [kw(x) for x in why], '好 + kata kerja indra: 听 (dengar), 看 (lihat), 吃 (makan), 玩 (main).')
    why = ['Benar. {爱:爱 (ài)} = sayang; 我爱我的狗 = aku menyayangi anjingku. ' + s('我 爱 我 的 狗 。', '{我:Aku} {爱:sayang} pada {狗:anjing}ku.'),
           '{写:写 (xiě)} = menulis; anjing tidak bisa ditulis seperti itu. ' + s('他 在 写 汉字 。', '{他:Dia} sedang {写:menulis} {汉字:aksara Han}.'),
           '{听:听 (tīng)} = mendengarkan; 我听我的狗 tidak sesuai arti “menyayangi”. ' + s('你 喜欢 听 什么 歌 ？', '{你:Kamu} {喜欢:suka} {听:mendengarkan} {歌:lagu} {什么:apa}?'),
           '{玩:玩 (wán)} = bermain; 我玩我的狗 terdengar janggal (hewan bukan mainan). ' + s('星期天 我 想 去 玩 。', '{星期天:Hari Minggu} {我:aku} {想:mau} pergi {玩:bermain}.')]
    add('“Aku sayang pada anjingku.” = 我___我的狗。', ['爱', '写', '听', '玩'], 0, [kw(x) for x in why], '爱 + orang/hewan = sayang. 喜欢 juga bisa, tetapi lebih ringan.')
    return dict(t='mcq', title='Pilihan ganda: kosakata hobi dan hewan peliharaan', instr='Pilih satu jawaban. Pembahasan muncul setelah menjawab.', qs=qs)


def fills():
    qs = []
    def add(q, ans, show, e, hint, tip):
        qs.append(dict(q=q, ans=ans, show=show, e=kw(e), hint=hint, tip=tip))
    add('我喜欢___歌。 (mendengarkan; pinyin tanpa nada atau hanzi)', ['ting', '听'], 'tīng (听)', '“Mendengarkan” = {听:听}. ' + ex(S('我 喜欢 听 歌 。'), '{我:Aku} {喜欢:suka} {听:mendengarkan} {歌:lagu}.'), 'tanpa nada, spasi boleh', '听歌 = mendengarkan lagu; 唱歌 = menyanyi.')
    add('我家有一只___。 (anjing; pinyin tanpa nada atau hanzi)', ['gou', '狗'], 'gǒu (狗)', '“Anjing” = {狗:狗}. ' + ex(S('我 家 有 一|yì 只 狗 。'), 'Di {家:rumah}ku ada satu {只:ekor} {狗:anjing}.'), 'tanpa nada, spasi boleh', '一只狗: 一 dibaca yì sebelum 只 (nada 1).')
    add('她会___歌。 (menyanyi; pinyin tanpa nada atau hanzi)', ['chang', '唱'], 'chàng (唱)', '“Menyanyi” = {唱:唱}. ' + ex(S('我 会 唱 歌 。'), '{我:Aku} {会:bisa} {唱:menyanyikan} {歌:lagu}.'), 'tanpa nada, spasi boleh', '会 + kata kerja = bisa melakukan sesuatu.')
    add('我们去看___吧。 (film; pinyin tanpa nada atau hanzi)', ['dianying', '电影'], 'diàn yǐng (电影)', '“Film” = {电影:电影}. ' + ex(S('我们 去 看 电影 吧 。'), '{我们:Kita} {去:pergi} {看:menonton} {电影:film} yuk.'), 'tanpa nada, spasi boleh', '看电影 = menonton film; …吧 mengajak.')
    add('他在___汉字。 (menulis; pinyin tanpa nada atau hanzi)', ['xie', '写'], 'xiě (写)', '“Menulis” = {写:写}. ' + ex(S('他 在 写 汉字 。'), '{他:Dia} sedang {写:menulis} {汉字:aksara Han}.'), 'tanpa nada, spasi boleh', '写汉字 = menulis aksara Han.')
    add('___我在家看电影。 (hari Minggu; pinyin tanpa nada atau hanzi)', ['xingqitian', '星期天', 'xingqiri', '星期日'], 'xīng qī tiān (星期天)', '“Hari Minggu” = {星期天:星期天}. ' + ex(S('星期天 我 在 家 看 电影 。'), '{星期天:Hari Minggu} {我:aku} di rumah {看:menonton} {电影:film}.'), 'tanpa nada, spasi boleh', '星期天 = 星期日; waktu ditaruh di awal kalimat.')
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
        rows += '<tr><td>%s</td><td>%s</td><td lang="id">%s<br><audio controls preload="metadata" src="audio/v20-zh-fitur%d.mp3" style="width:100%%;margin-top:6px"></audio></td></tr>' % (t, cells, note, n)
    return ('<h3 lang="id">Nada dan bunyi yang perlu dijaga</h3><p class="instr" lang="id">Tiap baris punya audio contoh cara ngomongnya: dengarkan, lalu tirukan saat jeda.</p>'
            '<div class="tw"><table><thead><tr><th>Fitur</th><th>Contoh hari ini</th><th>Catatan</th></tr></thead><tbody>%s</tbody></table></div>'
            '<p class="instr" lang="id">Pasangan yang paling sering tertukar hari ini: 写 (xiě) dan 谢谢 (xiè xie), 只 (zhī) dan 知道 (zhī dào), 歌 (gē) dan 哥哥 (gē ge), serta 玩 (wán) dan 晚上 (wǎn shang). Latihan ada di bawah.</p>') % rows


def pron_blocks():
    items = [dict(w='Semua kata berurutan', m='listen and repeat penuh', n='Satu file: tiap kata, kalimat contohnya, lalu jeda untuk menirukan.', a='audio/v20-zh-semua.mp3')]
    for i, (hz, py, ar, cls, s, tr, note) in enumerate(V, 1):
        items.append(dict(w=word(hz, py).glyph(), m=ar, rd=[[hz, disp(py), ar, col(hz)]], n=note, a='audio/v20-zh-w%02d.mp3' % i))
    b1 = dict(t='pron', title='Dengar lalu tirukan: 15 kata + 4 kata pendukung', instr='Setiap audio: kata, jeda, kalimat contoh, jeda untuk menirukan, lalu kata sekali lagi. Putar ulang sesukamu.', items=items)
    pit = []
    for n, ((t, its), nt) in enumerate(zip(PAIRS, PAIR_NOTES), 1):
        w = ''.join(word(it[0], it[1]).glyph() for it in its)
        rd = [[hz, disp(py), ar, col(hz)] for hz, py, ar, s in its]
        pit.append(dict(w=w, m=t, rd=rd, n=nt + ' Tiap kata diikuti kalimat pendek.', a='audio/v20-zh-pair%d.mp3' % n))
    chk = ['Saya membedakan zh- tanpa hembusan (只 zhī) dan ch- berhembus (唱 chàng).',
           'Saya membedakan akhiran -n (玩 wán) dan -ng (唱 chàng, 听 tīng, 电影 diàn yǐng).',
           'Saya mengucap 小狗 sebagai xiáo gǒu (dua nada 3 berurutan) dan 很好 sebagai hén hǎo.',
           'Saya mengucap 一只 sebagai yì zhī dan 一个 sebagai yí ge; 不会 sebagai bú huì.',
           'Saya membedakan 写 xiě (nada 3) dan 谢谢 xiè xie (nada 4), serta 玩 wán (nada 2) dan 晚上 wǎn shang (nada 3).',
           'Saya bisa mengucap 我家有一只狗, 星期天我们去看电影, dan 我会唱歌 dengan lancar tanpa melihat teks.']
    b2 = dict(t='pron', title='Pasangan bunyi mirip', instr='Dengarkan perbedaannya, lalu tirukan.', items=pit, check=chk)
    return b1, b2




def pron_mcq():
    qs = []
    def add(q, opts, ans, why, tip): qs.append(dict(q=q, opts=opts, ans=ans, why=[kw(w) for w in why], tip=tip))
    add('Pinyin yang tepat untuk %s (anjing) adalah …' % gl('狗'), ['gǒu', 'kǒu', 'gōu', 'góu'], 0,
        ['Benar. 狗 = gǒu: g- tanpa hembusan, nada 3 (rendah). ' + ex(S('我 家 有 一|yì 只 狗 。'), 'Di {家:rumah}ku ada satu {只:ekor} {狗:anjing}.'),
         'kǒu memakai k- (berhembus); 狗 memakai g- tanpa hembusan.',
         'gōu (nada 1) salah; 狗 bernada 3.',
         'góu (nada 2) salah; 狗 bernada 3.'], 'g- tanpa hembusan (seperti g pada “gula” yang ringan); k- berhembus kuat.')
    add('Pinyin yang tepat untuk %s (menyanyi) adalah …' % gl('唱'), ['chàng', 'zhàng', 'cháng', 'qiàng'], 0,
        ['Benar. 唱 = chàng: ch- lidah menggulung dan berhembus, nada 4. ' + ex(S('她 在 唱 歌 。'), '{她:Dia} sedang {唱:menyanyikan} {歌:lagu}.'),
         'zhàng memakai zh- (tanpa hembusan); 唱 memakai ch- (berhembus).',
         'cháng (nada 2) salah; 唱 bernada 4.',
         'qiàng salah; q- berbeda dengan ch-: lidah rata, bibir tersenyum.'], 'ch- berhembus (唱 chàng) vs zh- tanpa hembusan (只 zhī): uji dengan selembar kertas.')
    add('Pinyin yang tepat untuk %s (mendengarkan) adalah …' % gl('听'), ['tīng', 'tiān', 'tǐng', 'dīng'], 0,
        ['Benar. 听 = tīng: t- berhembus, -ing diakhiri -ng, nada 1. ' + ex(S('我 喜欢 听 歌 。'), '{我:Aku} {喜欢:suka} {听:mendengarkan} {歌:lagu}.'),
         'tiān adalah bunyi 天 (hari; langit) dengan akhiran -n. ' + ex(S('星期天 我 在 家 看 电影 。'), '{星期天:Hari Minggu} {我:aku} di rumah {看:menonton} {电影:film}.'),
         'tǐng (nada 3) salah; 听 bernada 1.',
         'dīng memakai d- (tanpa hembusan); 听 memakai t- berhembus.'], '-ing (听 tīng) berakhir -ng; -ian (天 tiān) berakhir -n.')
    add('一只猫 (satu ekor kucing) dibaca …', ['yī zhī māo', 'yí zhī māo', 'yì zhī māo', 'yǐ zhī māo'], 2,
        ['yī (nada 1) dipakai saat 一 berdiri sendiri atau dihitung (yī, èr, sān), bukan sebelum nada 1 pada 只. ' + ex(S('我 家 有 一|yì 只 狗 。'), 'Di {家:rumah}ku ada satu {只:ekor} {狗:anjing}.'),
         'yí dipakai sebelum nada 4 (一个 yí ge), bukan sebelum 只 zhī yang bernada 1.',
         'Benar. 一 sebelum nada 1, 2, 3 dibaca yì; 只 zhī bernada 1, jadi yì zhī. ' + ex(S('我 家 有 一|yì 只 狗 。'), 'Di {家:rumah}ku ada satu {只:ekor} {狗:anjing}.'),
         'yǐ (nada 3) bukan bunyi 一 dalam kalimat.'], '一 + nada 1/2/3 → yì; 一 + nada 4 → yí (一个 yí ge).')
    add('不会 (tidak bisa) dibaca …', ['bù huì', 'bú huì', 'bū huì', 'bǔ huì'], 1,
        ['Dua nada 4 berurutan: 不 berubah menjadi bú. Bentuk bù huì tidak dipakai dalam percakapan. ' + ex(S('我 不 会 唱 歌 。'), '{我:Aku} tidak {会:bisa} {唱:menyanyikan} {歌:lagu}.'),
         'Benar. 不 sebelum nada 4 (会 huì) dibaca bú. ' + ex(S('我 不 会 唱 歌 。'), '{我:Aku} tidak {会:bisa} {唱:menyanyikan} {歌:lagu}.'),
         'bū (nada 1) salah; 不 hanya bù atau bú.',
         'bǔ (nada 3) salah; 不 hanya bù atau bú.'], '不 + nada 4 → bú (不会 bú huì, 不要 bú yào); 不 + nada 1/2/3 → bù (不听 bù tīng).')
    return dict(t='mcq', title='Pilihan ganda: pelafalan', instr='Pilih satu jawaban. Pembahasan muncul setelah menjawab.', qs=qs)


def build():
    b1, b2 = pron_blocks()
    data = {'tabs': [
        {'id': 'kartu', 'label': '1 · Kartu', 'blocks': [
            {'t': 'html', 'html': '<h3 lang="id">15 kata tema “Hobi dan hewan peliharaan” (+4 kata pendukung)</h3><p class="instr" lang="id">Tema sama dengan Listening 21 dan Grammar+Writing 20 hari ini. 15 kata inti: 喜欢, 爱, 唱, 歌, 玩, 好玩儿, 电影, 听, 好听, 狗, 猫, 只, 它, 写, dan 星期天. Empat kartu terakhir (会, 朋友, 本, 都) adalah kata pendukung. Semua kata ada di daftar HSK 1 silabus 2025. Pinyin memakai tanda nada; suku kata netral ditulis tanpa tanda (xǐ huan); 儿 ditulis menyatu: hǎo wánr. Warna tiap kata sama di hanzi, pinyin, arti, dan contoh.</p><div class="vcs">' + cards() + '</div>'},
            {'t': 'html', 'html': form_table()}]},
        {'id': 'pilihan', 'label': '2 · Pilihan ganda', 'blocks': [mcq_vocab()]},
        {'id': 'isian', 'label': '3 · Isian', 'blocks': [fills()]},
        {'id': 'lafal', 'label': '4 · Pelafalan', 'blocks': [{'t': 'html', 'html': fitur_table()}, b1, b2, pron_mcq()]},
    ]}
    shell = ROOT + '/vocab-8/2026-12/vocab-8_kamis_3_12_2026.html'
    sub = 'Fase 1, Jumat 11 Desember 2026. 15 kata tema hobi dan hewan peliharaan (sama dengan Listening 21 hari ini) plus 4 kata pendukung, pilihan ganda, isian, dan bagian Pelafalan dengan audio “dengar lalu tirukan”.'
    how = ['Mulai dari tab Kartu: baca kata, pinyin, dan contoh. Tombol Pinyin On/Off menyembunyikan pinyin supaya kamu menguji diri; tombol Terjemahan menyembunyikan arti Indonesia. Warna kata tetap.',
           'Kerjakan Pilihan ganda dan Isian. Setiap jawaban salah dibahas: kenapa salah, jawaban benar, contoh, dan tip.',
           'Buka tab Pelafalan: putar audio, tirukan keras-keras, lalu centang daftar periksa. Daftar itu penilaian mandiri, bukan penilaian suara otomatis.']
    footer = ('Sumber/acuan: kosakata HSK 1 silabus 2025 (acuan daftar krmanik/HSK-3.0, dicek otomatis: semua kata ada di HSK 1); pinyin dan arti ditulis sendiri dan dicek ulang dengan pengetahuan sendiri. '
              'Kata pembanding di tab Pelafalan (谢谢, 知道, 哥哥, 晚上) hanya untuk latihan bunyi dan juga ada di HSK 1. Audio: Kokoro TTS v1.1-zh (suara bawaan Mandarin); kualitas nada dari mesin TTS, jadi cocokkan juga dengan pinyin tertulis. Kelas dibuat dengan bantuan Claude.')
    shell_data_page(shell, OUT, 'Vocab 20 · Mandarin HSK 1 · Hobi dan Hewan Peliharaan', 'Vocab 20: Mandarin HSK 1 · Hobi dan Hewan Peliharaan', sub, how, footer, data)
    s = open(OUT, encoding='utf-8').read()
    old = """'<li><b>'+x[0]+'</b> <span class="rdr">'"""
    assert old in s
    s = s.replace(old, """'<li class="rw'+(x[3]?' w'+x[3]:'')+'"><b>'+x[0]+'</b> <span class="rdr">'""")
    open(OUT, 'w', encoding='utf-8').write(s)
    print('ok', OUT, len(s))


if __name__ == '__main__':
    os.makedirs(os.path.dirname(OUT), exist_ok=True); build()
