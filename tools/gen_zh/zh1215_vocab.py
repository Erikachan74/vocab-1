"""Halaman Vocab-24 Mandarin (Selasa 15 Des 2026): Di Rumah: Kamar dan Barang."""
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zhlib
from zhlib import *
from zh1215_v_s import *
from zh1215_v import *
ROOT = '/home/claude/vocab-1'
OUT = ROOT + '/vocab-24/2026-12/vocab-24_selasa_15_12_2026.html'
VD = {v[0]: v for v in V}
# kata pembanding / pengecoh yang bukan kata inti hari ini (semua HSK 1)
def _ex(hz, py, ar, s, tr):
    VD[hz] = (hz, py, ar, '', s, tr, '')
_ex('家', 'jiā', 'rumah; keluarga', S('我 在 家 。'), '{我:Aku} {在:di} {家:rumah}.')
_ex('学校', 'xué xiào', 'sekolah', S('我 在 学校 学习 。'), '{我:Aku} {在:di} {学校:sekolah} {学习:belajar}.')
_ex('商店', 'shāng diàn', 'toko', S('我 想 去 商店 。'), '{我:Aku} {想:ingin} {去:pergi} ke {商店:toko}.')
_ex('书', 'shū', 'buku', S('我 有 一 本 书 。'), '{我:Aku} {有:punya} {一:satu} {本:buah} {书:buku}.')
_ex('电视', 'diàn shì', 'televisi', S('他 在 看 电视 。'), '{他:Dia} {在:sedang} {看:menonton} {电视:televisi}.')
_ex('买', 'mǎi', 'membeli', S('我 想 买 一 个 杯子 。'), '{我:Aku} {想:ingin} {买:membeli} {一:satu} {个:buah} {杯子:gelas}.')
_ex('看', 'kàn', 'melihat; membaca', S('我 在 看 书 。'), '{我:Aku} {在:sedang} {看:membaca} {书:buku}.')
_ex('去', 'qù', 'pergi', S('我 想 去 学校 。'), '{我:Aku} {想:ingin} {去:pergi} ke {学校:sekolah}.')
_ex('有', 'yǒu', 'ada; punya', S('我 有 一 个 手机 。'), '{我:Aku} {有:punya} {一:satu} {个:buah} {手机:ponsel}.')
_ex('在', 'zài', 'ada di; berada di', S('我 在 家 。'), '{我:Aku} {在:ada di} {家:rumah}.')
_ex('是', 'shì', 'adalah', S('这 是 我 的 手机 。'), '{这:Ini} {是:adalah} {手机:ponselku}.')
_ex('这个', 'zhè ge', 'ini (satu benda)', S('这个 杯子 很 好看 。'), '{这个:Gelas ini} {杯子:} {很:sangat} {好看:bagus}.'.replace('{杯子:} ', ''))
_ex('那个', 'nà ge', 'itu (satu benda)', S('那个 杯子 是 我 的 。'), '{那个:Gelas itu} {杯子:} {是:adalah} milikku.'.replace('{杯子:} ', ''))
_ex('哪些', 'nǎ xiē', 'yang mana (jamak)', S('哪些 书 是 你 的 ？'), '{哪些:Buku yang mana} {书:} {是:adalah} milikmu?'.replace('{书:} ', ''))
_ex('这儿', 'zhè r', 'di sini (percakapan)', S('你 的 书 在 这儿 。'), '{书:Bukumu} {在:ada} {这儿:di sini}.')
_ex('哪儿', 'nǎ r', 'di mana (percakapan)', S('你 住 在 哪儿 ？'), '{你:Kamu} {住:tinggal} {在:di} {哪儿:mana}?')
_ex('外', 'wài', 'luar; di luar', S('手机 在 房间 外 。'), '{手机:Ponsel} {在:ada} {房间:kamar} {外:di luar}.')
_ex('下', 'xià', 'bawah; di bawah', S('书 在 桌子 下 。'), '{书:Buku} {在:ada} {桌子:meja} {下:di bawah}.')
_ex('前边', 'qián bian', 'depan; di depan', S('椅子 在 桌子 前边 。'), '{椅子:Kursi} {在:ada} {前边:di depan} {桌子:meja}.')
_ex('做', 'zuò', 'membuat; memasak', S('妈妈 在 做 饭 。'), '{妈妈:Ibu} {在:sedang} {做:memasak} {饭:nasi}.')
VD['东西'] = VD['东西']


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
     (S('请问 ， 您 住 在 哪里 ？'), '', 'Formal: bertanya tempat tinggal dengan sopan (请问 = permisi, 您 = Anda)', S('你 住 在 哪儿 ？'), '', 'Sehari-hari: 你 dan 哪儿, ringkas dan akrab, “tinggal di mana?”'),
     (S('请问 ， 这里 有 人 吗 ？'), '', 'Formal: menanyakan tempat duduk di tempat umum', S('这儿 有 人 吗 ？'), '', 'Sehari-hari: 这儿 menggantikan 这里, ucapan lisan yang lebih santai'),
     (S('我 在 找 我 的 手机 ， 您 看见 了 吗 ？'), '', 'Formal: bertanya kepada orang yang dihormati, memakai 您 dan 吗', S('我 的 手机 呢 ？'), '', 'Sehari-hari: 呢 sesudah benda = “mana ...?”, langsung dan singkat'),
    ]
    r = ''.join('<tr><td>%s<br><span class="ir">%s</span><br><span class="ir" lang="id">%s</span></td><td>%s<br><span class="ir">%s</span><br><span class="ir" lang="id">%s</span></td></tr>' % (a.glyph(), a.py, an, b.glyph(), b.py, bn) for a, ap, an, b, bp, bn in rows)
    return '<h3 lang="id">Formal dan sehari-hari</h3><p class="instr" lang="id">Pasangan ungkapan untuk menanyakan tempat dan mencari barang: bentuk sopan dan ucapan santai.</p><div class="tw"><table><thead><tr><th>Formal</th><th>Sehari-hari</th></tr></thead><tbody>%s</tbody></table></div>' % r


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
    o, w = arti_q('房间', ['家', '学校', '商店'], 0)
    add('Apa arti %s (fáng jiān)?' % gl('房间'), [VD[x][2] for x in o], 0, w, '房间 = kamar (ruangan di dalam rumah); 家 = rumah atau keluarga secara keseluruhan. 我在房间里 = aku di dalam kamar; 我在家 = aku di rumah.')
    o, w = arti_q('找', ['买', '看', '去'], 2)
    add('Apa arti %s (zhǎo)?' % gl('找'), [VD[x][2] for x in o], 2, w, '找 zhǎo = mencari (barang atau orang). Jangan tertukar dengan 做 zuò (membuat/memasak) yang bunyinya mirip.')
    o, w = hz_q('桌子', 'meja', ['椅子', '杯子', '书'], 1)
    add('Kata untuk “meja” adalah …', [gl(x) for x in o], 1, w, '桌子 zhuō zi = meja; 椅子 yǐ zi = kursi. Keduanya berakhiran 子 (netral), jadi ingat suku pertamanya.')
    o, w = hz_q('手机', 'ponsel', ['电脑', '电视', '杯子'], 3)
    add('Kata untuk “ponsel” adalah …', [gl(x) for x in o], 3, w, '手机 shǒu jī = ponsel (tangan + mesin). 电脑 = komputer, 电视 = televisi: ketiganya berawal 电 atau 手, perhatikan hanzinya.')
    o, w = hz_q('这里', 'di sini', ['那里', '哪里', '那边'], 0)
    add('Kata untuk “di sini” adalah …', [gl(x) for x in o], 0, w, '这 = ini, 那 = itu, 哪 = mana. 这里 (di sini), 那里 (di sana), 哪里 (di mana): hanya karakter pertama yang berubah.')
    why = ['Benar. {哪里:哪里 (nǎ lǐ)} = di mana, kata tanya tempat. ' + ex_for('哪里'),
           '{那里:那里 (nà lǐ)} = di sana; ini jawaban (menunjuk tempat), bukan pertanyaan “di mana”. ' + ex_for('那里'),
           '{这里:这里 (zhè lǐ)} = di sini; juga jawaban, bukan pertanyaan. ' + ex_for('这里'),
           '{哪些:哪些 (nǎ xiē)} = yang mana (jamak), dipakai di depan kata benda, bukan untuk menanyakan tempat. ' + ex_for('哪些')]
    add('“Ponselmu di mana?” = 你的手机在___？', ['哪里', '那里', '这里', '哪些'], 0, [kw(x) for x in why], 'Kata tanya tempat = 哪里 / 哪儿. 那里 / 这里 adalah jawabannya: 在那里, 在这里.')
    why = ['{这些:这些 (zhè xiē)} = ini (jamak), untuk benda yang dekat; soal meminta benda yang agak jauh (itu). ' + ex_for('这些'),
           '{那个:那个 (nà ge)} = itu (satu benda); “barang-barang itu” banyak, jadi perlu bentuk jamak 那些. ' + ex_for('那个'),
           'Benar. {那些:那些 (nà xiē)} = itu (jamak), untuk banyak benda yang agak jauh. ' + ex_for('那些'),
           '{哪些:哪些 (nǎ xiē)} = yang mana (jamak), kata tanya, bukan “itu”. ' + ex_for('哪些')]
    add('“Barang-barang itu” = ___东西', ['这些', '那个', '那些', '哪些'], 2, [kw(x) for x in why], '这些/那些 = ini/itu untuk BANYAK benda; 这个/那个 untuk SATU benda. 哪些 = yang mana (tanya).')
    why = ['{找:找 (zhǎo)} = mencari; “他找在这里” tidak benar secara pola, dan artinya bukan “tinggal”. ' + ex_for('找'),
           'Benar. {住:住 (zhù)} + 在 + tempat = tinggal di …. ' + ex(S('他 住 在 这里 。'), '{他:Dia} {住:tinggal} {在:di} {这里:sini}.'),
           '{有:有 (yǒu)} = ada/punya; 他有在这里 bukan pola yang dipakai untuk “tinggal”. ' + ex_for('有'),
           '{去:去 (qù)} = pergi; 他去在这里 salah pola, 去 langsung diikuti tempat: 他去学校 (dia pergi ke sekolah). ' + ex_for('去')]
    add('“Dia tinggal di sini.” = 他___在这里。', ['找', '住', '有', '去'], 1, [kw(x) for x in why], '住在 + tempat = tinggal di. 去 + tempat (tanpa 在) = pergi ke.')
    why = ['{在:在 (zài)} = ada di; pola “benda + 在 + tempat” (书在桌子上). Untuk “di atas meja ada buku” yang tempatnya di depan harus 有. ' + ex_for('在'),
           'Benar. {有:有 (yǒu)}: pola “tempat + 有 + benda” = di (tempat) ada (benda). ' + ex(S('桌子 上 有 一 本 书 。'), '{上:Di atas} {桌子:meja} {有:ada} {一:satu} {本:buah} {书:buku}.'),
           '{找:找 (zhǎo)} = mencari; “桌子上找一本书” berarti “mencari sebuah buku di meja”, bukan “ada”. ' + ex_for('找'),
           '{住:住 (zhù)} = tinggal; benda mati tidak “tinggal” di meja. ' + ex_for('住')]
    add('“Di atas meja ada sebuah buku.” = 桌子上___一本书。', ['在', '有', '找', '住'], 1, [kw(x) for x in why], '有 vs 在: tempat + 有 + benda (桌子上有书) ⇄ benda + 在 + tempat (书在桌子上).')
    why = ['{这些:这些 (zhè xiē)} = ini (jamak); tidak bisa berdiri sebagai “ada yang … ada yang …”. ' + ex_for('这些'),
           '{那边:那边 (nà biān)} = sebelah sana (tempat), bukan kata “sebagian”. ' + ex_for('那边'),
           '{哪里:哪里 (nǎ lǐ)} = di mana (tanya), bukan “sebagian”. ' + ex_for('哪里'),
           'Benar. {有的:有的 (yǒu de)} = ada yang; dipakai berpasangan 有的…，有的…. ' + ex_for('有的')]
    add('“Ada yang buku, ada yang gelas.” = ___是书，有的是杯子。', ['这些', '那边', '哪里', '有的'], 3, [kw(x) for x in why], '有的…，有的… = ada yang …, ada yang …. Selalu berpasangan untuk membagi sekelompok benda.')
    why = ['Benar. {里:里 (lǐ)} = di dalam; ditaruh SESUDAH tempat: 房间里. ' + ex_for('里'),
           '{上:上 (shàng)} = di atas permukaan; 房间上 tidak dipakai untuk “di dalam kamar”. ' + ex_for('上'),
           '{外:外 (wài)} = di luar; kebalikan dari “di dalam”. ' + ex_for('外'),
           '{下:下 (xià)} = di bawah; 房间下 bukan “di dalam kamar”. ' + ex_for('下')]
    add('“Ponselnya ada di dalam kamar.” = 手机在房间___。', ['里', '上', '外', '下'], 0, [kw(x) for x in why], 'Kata arah ditaruh sesudah tempat: 房间里 (di dalam kamar), 桌子上 (di atas meja), 房间外 (di luar kamar).')
    return dict(t='mcq', title='Pilihan ganda: kosakata kamar dan barang', instr='Pilih satu jawaban. Pembahasan muncul setelah menjawab.', qs=qs)


def fills():
    qs = []
    def add(q, ans, show, e, hint, tip):
        qs.append(dict(q=q, ans=ans, show=show, e=kw(e), hint=hint, tip=tip))
    add('我的___很大。 (kamar; pinyin tanpa nada atau hanzi)', ['fangjian', '房间'], 'fáng jiān (房间)', '“Kamar” = {房间:房间}. ' + ex(S('这个 房间 很 大 。'), '{房间:Kamar} {这个:ini} {很:sangat} {大:besar}.'), 'tanpa nada, spasi boleh', '房间 = kamar; 家 = rumah. Jangan tertukar.')
    add('手机在桌子___。 (di atas; pinyin tanpa nada atau hanzi)', ['shang', '上'], 'shàng (上)', '“Di atas” = {上:上}, ditaruh sesudah tempat. ' + ex(S('书 在 桌子 上 。'), '{书:Buku} {在:ada} {桌子:meja} {上:di atas}.'), 'tanpa nada, spasi boleh', '桌子上 = di atas meja. Kata arah SESUDAH tempat.')
    add('我在___我的手机。 (mencari; pinyin tanpa nada atau hanzi)', ['zhao', '找'], 'zhǎo (找)', '“Mencari” = {找:找}. ' + ex(S('我 在 找 我 的 手机 。'), '{我:Aku} {在:sedang} {找:mencari} {手机:ponselku}.'), 'tanpa nada, spasi boleh', '在 + 找 = sedang mencari. 找 zhǎo (nada 3) vs 住 zhù (nada 4).')
    add('你___在哪里？ (tinggal; pinyin tanpa nada atau hanzi)', ['zhu', '住'], 'zhù (住)', '“Tinggal” = {住:住}. ' + ex(S('我 住 在 这里 。'), '{我:Aku} {住:tinggal} {在:di} {这里:sini}.'), 'tanpa nada, spasi boleh', '住在 + tempat = tinggal di tempat itu.')
    add('___东西都是我的。 (barang-barang ini; tulis dua suku kata; pinyin tanpa nada atau hanzi)', ['zhexie', '这些'], 'zhè xiē (这些)', '“Barang-barang ini” = {这些:这些}. ' + ex(S('这些 东西 都 是 我 的 。'), '{这些:Barang-barang ini} {都:semuanya} {是:adalah} milikku.'), 'tanpa nada, spasi boleh', '这些 = ini (jamak); 这个 = ini (satu).')
    add('你的杯子在___？ (di mana; pinyin tanpa nada atau hanzi)', ['nali', '哪里', 'nar', '哪儿'], 'nǎ lǐ (哪里)', '“Di mana” = {哪里:哪里} (percakapan: 哪儿 nǎr). ' + ex(S('你 的 手机 在 哪里 ？'), '{手机:Ponselmu} {在:ada} {哪里:di mana}?'), 'tanpa nada, spasi boleh', '哪里 / 哪儿 = di mana; 那里 = di sana (bukan pertanyaan).')
    return dict(t='fill', title='Isian', instr='Ketik jawaban lalu tekan Periksa. Pinyin tanpa nada diterima.', qs=qs)


def pron_mcq():
    qs = []
    def add(q, opts, ans, why, tip): qs.append(dict(q=q, opts=opts, ans=ans, why=[kw(w) for w in why], tip=tip))
    add('Pinyin yang tepat untuk %s (meja) adalah …' % gl('桌子'), ['zhuō zi', 'zhōu zi', 'zhuó zi', 'zuō zi'], 0,
        ['Benar. 桌子 = zhuō zi: zh- menggulung, nada 1, lalu zi netral. ' + ex(S('桌子 上 有 一 本 书 。'), '{上:Di atas} {桌子:meja} {有:ada} {一:satu} {本:buah} {书:buku}.'),
         'zhōu memakai akhiran -ou; 桌 memakai -uo (zhuō). Urutan huruf berbeda, bunyi berbeda.',
         'zhuó (nada 2) salah; 桌 bernada 1 (tinggi datar).',
         'zuō memakai z- (lidah rata); 桌 memakai zh- (lidah menggulung). ' + ex(S('妈妈 在 做 饭 。'), '{妈妈:Ibu} {在:sedang} {做:memasak} {饭:nasi}.')], 'zh- = lidah menggulung (桌 zhuō), z- = lidah rata (做 zuò).')
    add('哪里 (di mana) di ucapan sehari-hari dibaca …', ['nǎ lǐ (kedua nada 3 tetap)', 'ná lǐ', 'nà lǐ', 'nā lǐ'], 1,
        ['Ditulis nǎ lǐ, tetapi dua nada 3 berurutan tidak dibaca dua-duanya rendah; suku pertama naik (nada 2).',
         'Benar. Dua nada 3 berurutan: suku pertama menjadi nada 2, jadi ná lǐ. ' + ex(S('你 的 手机 在 哪里 ？'), '{手机:Ponselmu} {在:ada} {哪里:di mana}?'),
         'nà (nada 4) = 那 “itu”, bukan 哪 “mana”. ' + ex(S('那里 有 一 个 杯子 。'), '{那里:Di sana} {有:ada} {一:satu} {个:buah} {杯子:gelas}.'),
         'nā (nada 1) salah; 哪 hanya nǎ (ditulis) / ná (diucapkan).'], 'Dua nada 3 berurutan → yang pertama naik: 哪里 ná lǐ, 很小 hén xiǎo, 你好 ní hǎo.')
    add('Pinyin yang tepat untuk %s (kursi) adalah …' % gl('椅子'), ['yǐ zi', 'yì zi', 'yī zi', 'qǐ zi'], 0,
        ['Benar. 椅子 = yǐ zi: nada 3 (rendah), zi netral. ' + ex(S('椅子 在 桌子 前边 。'), '{椅子:Kursi} {在:ada} {前边:di depan} {桌子:meja}.'),
         'yì (nada 4) salah; 椅 bernada 3.',
         'yī (nada 1) adalah bunyi 一 atau 医, bukan 椅.',
         'qǐ memakai q- (berhembus); 椅 memakai y-.'], '椅 yǐ (nada 3) ≠ 一 yī (nada 1). Tulisan hanzi menentukan, jadi hafalkan 椅子 sebagai satu kata.')
    add('Pinyin yang tepat untuk %s (kamar) adalah …' % gl('房间'), ['fáng jiān', 'fāng jiān', 'fáng jiàn', 'hóng jiān'], 0,
        ['Benar. 房间 = fáng jiān: nada 2 lalu nada 1; -ng lalu -n. ' + ex(S('这个 房间 很 大 。'), '{房间:Kamar} {这个:ini} {很:sangat} {大:besar}.'),
         'fāng (nada 1) salah; 房 bernada 2 (naik).',
         'jiàn (nada 4) salah; 间 bernada 1. 见/件 jiàn adalah karakter lain.',
         'hóng memakai h- dan -ong; 房 memakai f- dan -ang.'], 'f- = gigi atas menyentuh bibir bawah. -ang/-ong diakhiri -ng; -ian diakhiri -n.')
    add('Pinyin yang tepat untuk %s (ponsel) adalah …' % gl('手机'), ['shǒu jī', 'shóu jī', 'shōu jī', 'sǒu jī'], 0,
        ['Benar. 手机 = shǒu jī: nada 3 lalu nada 1 (tinggi datar). ' + ex(S('我 的 手机 在 桌子 上 。'), '{手机:Ponselku} {在:ada} {上:di atas} {桌子:meja}.'),
         'shóu salah: nada 3 hanya berubah menjadi nada 2 bila diikuti nada 3, bukan nada 1.',
         'shōu (nada 1) salah; 手 “tangan” selalu bernada 3 (shǒu).',
         'sǒu memakai s- (lidah rata); 手 memakai sh- (lidah menggulung).'], 'Nada 3 + nada 1/2/4 → nada 3 “setengah” (hanya turun). Perubahan ke nada 2 hanya bila diikuti nada 3.')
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
        rows += '<tr><td>%s</td><td>%s</td><td lang="id">%s<br><audio controls preload="metadata" src="audio/v24-zh-fitur%d.mp3" style="width:100%%;margin-top:6px"></audio></td></tr>' % (t, cells, note, n)
    return ('<h3 lang="id">Nada dan bunyi yang perlu dijaga</h3><p class="instr" lang="id">Tiap baris punya audio contoh cara ngomongnya: dengarkan, lalu tirukan saat jeda.</p>'
            '<div class="tw"><table><thead><tr><th>Fitur</th><th>Contoh hari ini</th><th>Catatan</th></tr></thead><tbody>%s</tbody></table></div>'
            '<p class="instr" lang="id">Pasangan yang paling sering tertukar hari ini: 那里 (nà lǐ) dan 哪里 (nǎ lǐ), 住 (zhù) dan 找 (zhǎo), 桌子 (zhuō zi) dan 做 (zuò), serta 这边 (zhè biān) dan 这些 (zhè xiē). Latihan ada di bawah.</p>') % rows


def pron_blocks():
    items = [dict(w='Semua kata berurutan', m='listen and repeat penuh', n='Satu file: tiap kata, kalimat contohnya, lalu jeda untuk menirukan.', a='audio/v24-zh-semua.mp3')]
    for i, (hz, py, ar, cls, s, tr, note) in enumerate(V, 1):
        items.append(dict(w=word(hz, py).glyph(), m=ar, rd=[[hz, disp(py), ar, col(hz)]], n=note, a='audio/v24-zh-w%02d.mp3' % i))
    b1 = dict(t='pron', title='Dengar lalu tirukan: 15 kata + 4 kata pendukung', instr='Setiap audio: kata, jeda, kalimat contoh, jeda untuk menirukan, lalu kata sekali lagi. Putar ulang sesukamu.', items=items)
    pit = []
    for n, ((t, its), nt) in enumerate(zip(PAIRS, PAIR_NOTES), 1):
        w = ''.join(word(it[0], it[1]).glyph() for it in its)
        rd = [[hz, disp(py), ar, col(hz)] for hz, py, ar, s in its]
        pit.append(dict(w=w, m=t, rd=rd, n=nt + ' Tiap kata diikuti kalimat pendek.', a='audio/v24-zh-pair%d.mp3' % n))
    chk = ['Saya membedakan zh- (桌子 zhuō, 住 zhù, 找 zhǎo) dan z- (做 zuò).',
           'Saya membedakan akhiran -n (房间 jiān, 这边 biān) dan -ng (房 fáng, 东 dōng).',
           'Saya mengucap 哪里 sebagai ná lǐ (dua nada 3 berurutan) dan membedakannya dari 那里 nà lǐ.',
           'Saya mengucap 一个 sebagai yí ge dan 一本 sebagai yì běn; 不在 sebagai bú zài.',
           'Saya mengucap akhiran 子 pada 桌子, 椅子, 杯子 dengan ringan dan pendek (netral).',
           'Saya bisa mengucap 我的手机在桌子上, 我在找我的手机, dan 你住在哪里 dengan lancar tanpa melihat teks.']
    b2 = dict(t='pron', title='Pasangan bunyi mirip', instr='Dengarkan perbedaannya, lalu tirukan.', items=pit, check=chk)
    return b1, b2


def build():
    b1, b2 = pron_blocks()
    data = {'tabs': [
        {'id': 'kartu', 'label': '1 · Kartu', 'blocks': [
            {'t': 'html', 'html': '<h3 lang="id">15 kata tema “Di Rumah: Kamar dan Barang” (+4 kata pendukung)</h3><p class="instr" lang="id">Tema sama dengan Listening 25 dan Grammar+Writing 24 hari ini. 15 kata inti: 房间, 桌子, 椅子, 手机, 东西, 住, 找, 这里, 那里, 哪里, 这边, 那边, 这些, 那些, dan 有的. Empat kartu terakhir (电脑, 杯子, 上, 里) adalah kata pendukung yang sudah pernah diajarkan. Semua kata ada di daftar HSK 1 silabus 2025. Pinyin memakai tanda nada; suku kata netral ditulis tanpa tanda (zhuō zi). Warna tiap kata sama di hanzi, pinyin, arti, dan contoh.</p><div class="vcs">' + cards() + '</div>'},
            {'t': 'html', 'html': form_table()}]},
        {'id': 'pilihan', 'label': '2 · Pilihan ganda', 'blocks': [mcq_vocab()]},
        {'id': 'isian', 'label': '3 · Isian', 'blocks': [fills()]},
        {'id': 'lafal', 'label': '4 · Pelafalan', 'blocks': [{'t': 'html', 'html': fitur_table()}, b1, b2, pron_mcq()]},
    ]}
    shell = ROOT + '/vocab-8/2026-12/vocab-8_kamis_3_12_2026.html'
    sub = 'Fase 1, Selasa 15 Desember 2026. 15 kata tema di rumah: kamar dan barang (sama dengan Listening 25 hari ini) plus 4 kata pendukung, pilihan ganda, isian, dan bagian Pelafalan dengan audio “dengar lalu tirukan”.'
    how = ['Mulai dari tab Kartu: baca kata, pinyin, dan contoh. Tombol Pinyin On/Off menyembunyikan pinyin supaya kamu menguji diri; tombol Terjemahan menyembunyikan arti Indonesia. Warna kata tetap.',
           'Kerjakan Pilihan ganda dan Isian. Setiap jawaban salah dibahas: kenapa salah, jawaban benar, contoh, dan tip.',
           'Buka tab Pelafalan: putar audio, tirukan keras-keras, lalu centang daftar periksa. Daftar itu penilaian mandiri, bukan penilaian suara otomatis.']
    footer = ('Sumber/acuan: kosakata HSK 1 silabus 2025 (acuan daftar krmanik/HSK-3.0, dicek otomatis: semua kata ada di HSK 1); pinyin dan arti ditulis sendiri dan dicek ulang dengan pengetahuan sendiri. '
              'Kata pembanding di tab Pelafalan (做) hanya untuk latihan bunyi dan juga ada di HSK 1. Audio: Kokoro TTS v1.1-zh (suara bawaan Mandarin); kualitas nada dari mesin TTS, jadi cocokkan juga dengan pinyin tertulis. Kelas dibuat dengan bantuan Claude.')
    shell_data_page(shell, OUT, 'Vocab 24 · Mandarin HSK 1 · Di Rumah: Kamar dan Barang', 'Vocab 24: Mandarin HSK 1 · Di Rumah: Kamar dan Barang', sub, how, footer, data)
    s = open(OUT, encoding='utf-8').read()
    old = """'<li><b>'+x[0]+'</b> <span class="rdr">'"""
    assert old in s
    s = s.replace(old, """'<li class="rw'+(x[3]?' w'+x[3]:'')+'"><b>'+x[0]+'</b> <span class="rdr">'""")
    open(OUT, 'w', encoding='utf-8').write(s)
    print('ok', OUT, len(s))


if __name__ == '__main__':
    os.makedirs(os.path.dirname(OUT), exist_ok=True); build()
