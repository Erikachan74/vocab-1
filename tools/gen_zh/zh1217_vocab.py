"""Halaman Vocab-26 Mandarin (Rabu 16 Des 2026): Telepon dan Janji Bertemu."""
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zhlib
from zhlib import *
from zh1217_v_s import *
from zh1217_v import *
ROOT = '/home/claude/vocab-1'
OUT = ROOT + '/vocab-28/2026-12/vocab-28_kamis_17_12_2026.html'
VD = {v[0]: v for v in V}
def _ex(hz, py, ar, s, tr):
    VD[hz] = (hz, py, ar, '', s, tr, '')
_ex('今天', 'jīn tiān', 'hari ini', S('今天 是 星期四 。'), '{今天:Hari ini} adalah hari {星期四:Kamis}.')
_ex('下午', 'xià wǔ', 'sore; siang', S('我 下午 有 时间 。'), '{我:Aku} {下午:sore} {有:punya} {时间:waktu luang}.')
_ex('晚上', 'wǎn shang', 'malam', S('我 晚上 在 家 。'), '{我:Aku} {晚上:malam} {在:di} {家:rumah}.')
_ex('中午', 'zhōng wǔ', 'siang', S('我 中午 回 家 吃饭 。'), '{我:Aku} {中午:siang} {回:pulang} {家:ke rumah} {吃饭:makan}.')
_ex('什么', 'shén me', 'apa', S('你 想 吃 什么 ？'), '{你:Kamu} {想:ingin} {吃:makan} {什么:apa}?')
_ex('有', 'yǒu', 'ada; punya', S('我 有 一 个 手机 。'), '{我:Aku} {有:punya} satu {手机:ponsel}.')
_ex('在', 'zài', 'di; sedang', S('我 在 家 。'), '{我:Aku} {在:di} {家:rumah}.')
_ex('会', 'huì', 'akan; bisa', S('我 会 说 汉语 。'), '{我:Aku} {会:bisa} {说:berbicara} {汉语:bahasa Mandarin}.')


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
     (S('喂 ， 请问 小明 在 吗 ？'), '', 'Formal: membuka telepon dengan 喂 lalu 请问 (permisi) untuk menanyakan orang yang dicari', S('喂 ， 小明 在 吗 ？'), '', 'Sehari-hari: 请问 dihilangkan, langsung menyebut nama'),
     (S('请问 ， 您 明天 有 时间 吗 ？'), '', 'Formal: bertanya ketersediaan dengan 请问 dan 您 (Anda)', S('你 明天 有 时间 吗 ？'), '', 'Sehari-hari: 你, tanpa 请问, langsung ke inti'),
     (S('请 等 一下 ， 好 吗 ？'), '', 'Formal: meminta menunggu dengan 请 dan menutup dengan 好吗', S('等 一下 吧 。'), '', 'Sehari-hari: 吧 di akhir membuat permintaan terdengar santai'),
    ]
    r = ''.join('<tr><td>%s<br><span class="ir">%s</span><br><span class="ir" lang="id">%s</span></td><td>%s<br><span class="ir">%s</span><br><span class="ir" lang="id">%s</span></td></tr>' % (a.glyph(), a.py, an, b.glyph(), b.py, bn) for a, ap, an, b, bp, bn in rows)
    return '<h3 lang="id">Formal dan sehari-hari</h3><p class="instr" lang="id">Pasangan ungkapan saat menelepon dan membuat janji: bentuk sopan dan ucapan santai.</p><div class="tw"><table><thead><tr><th>Formal</th><th>Sehari-hari</th></tr></thead><tbody>%s</tbody></table></div>' % r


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
    o, w = arti_q('喂', ['电话', '时间', '现在'], 1)
    add('Apa arti %s (wèi) saat dipakai di telepon?' % gl('喂'), [VD[x][2] for x in o], 1, w, '喂 = “halo”, seruan pembuka/pemanggil di telepon. 电话 = telepon (alatnya), 时间 = waktu, 现在 = sekarang.')
    o, w = arti_q('听见', ['说话', '问', '等'], 3)
    add('Apa arti %s (tīng jiàn)?' % gl('听见'), [VD[x][2] for x in o], 3, w, '听见 = terdengar: 我没听见 = aku tidak mendengar. 说话 = berbicara, 问 = bertanya, 等 = menunggu.')
    o, w = hz_q('时间', 'waktu luang', ['时候', '现在', '昨天'], 0)
    add('Kata untuk “waktu (luang)” dalam 你明天有___吗？ adalah …', [gl(x) for x in o], 0, w, '有时间 = punya waktu luang. 时候 dipakai dalam 什么时候 (kapan) dan …的时候 (pada saat …).')
    o, w = hz_q('昨天', 'kemarin', ['明天', '今天', '上午'], 2)
    add('Kata untuk “kemarin” adalah …', [gl(x) for x in o], 2, w, '昨天 zuó tiān = kemarin; 今天 jīn tiān = hari ini; 明天 míng tiān = besok. Perhatikan suku pertama: zuó, jīn, míng.')
    o, w = hz_q('号', 'nomor; tanggal', ['电话', '时间', '手机'], 1)
    add('Kata untuk “nomor” (手机___ = nomor ponsel) adalah …', [gl(x) for x in o], 1, w, '号 hào = nomor / tanggal. 电话 = telepon, 时间 = waktu, 手机 = ponsel (alat); nomor ponsel = 手机号.')
    why = ['Benar. {什么时候:什么时候 (shén me shí hou)} = kapan; ditaruh sebelum kata kerja: 你什么时候来？ ' + ex(S('你 什么 时候 来 ？'), '{你:Kamu} {什么:apa} {时候:waktu} {来:datang}?'),
           '怎么 (zěn me) menanyakan cara (怎么去 = pergi bagaimana), bukan waktu. ' + ex(S('你 怎么 去 学校 ？'), '{你:Kamu} {怎么:bagaimana} {去:pergi} ke {学校:sekolah}?'),
           '哪儿 (nǎ r) menanyakan tempat (di mana), bukan waktu. ' + ex(S('你 在 哪儿 ？'), '{你:Kamu} {在:di} {哪儿:mana}?'),
           '多少 (duō shao) menanyakan jumlah/harga, bukan waktu. ' + ex(S('这 个 多少 钱 ？'), '{这:Ini} berapa {钱:uang}?'.replace('{这:Ini}', 'Ini'))]
    add('“Kapan kamu punya waktu?” = 你___有时间？', ['什么 时候', '怎么', '哪儿', '多少'], 0, [kw(x) for x in why], '什么时候 = kapan (waktu). 怎么 = cara, 哪儿 = di mana, 多少 = berapa.')
    why = ['Benar. 请 + {等:等 (děng)} + 一下 = tolong tunggu sebentar. ' + ex(S('请 等 一下 。'), 'Tolong {等:tunggu} {一下:sebentar}.'),
           '认识 (rèn shi) = kenal; “请认识一下” tidak berarti menunggu. ' + ex(S('我 认识 他 ， 他 是 我 的 同学 。'), '{我:Aku} {认识:kenal} dia, dia adalah teman sekelasku.'),
           '对 (duì) = benar; “请对一下” tidak bermakna menunggu. ' + ex(S('对 ， 我 是 小明 。'), '{对:Benar}, {我:aku} {是:adalah} Xiao Ming.'),
           '昨天 (zuó tiān) = kemarin, kata keterangan waktu, bukan kata kerja “menunggu”. ' + ex(S('昨天 我 给 朋友 打电话 。'), '{昨天:Kemarin} {我:aku} menelepon {朋友:temanku}.')]
    add('“Tolong tunggu sebentar.” = 请___一下。', ['等', '认识', '对', '昨天'], 0, [kw(x) for x in why], '请 + kata kerja + 一下 = “tolong … sebentar”: 请等一下, 请看一下.')
    why = ['Benar. {一起:一起 (yì qǐ)} = bersama: 我们一起去吧 = yuk kita pergi bersama. ' + ex(S('我们 一起 去 吧 。'), '{我们:Kita} {一起:bersama} pergi, yuk.'),
           '对 (duì) = benar; “我们对去吧” tidak berarti “bersama”. ' + ex(S('对 ， 我 是 小明 。'), '{对:Benar}, {我:aku} {是:adalah} Xiao Ming.'),
           '号 (hào) = nomor/tanggal, kata benda; tidak bisa berdiri di depan 去. ' + ex(S('今天 是 十 二 月 十 七 号 。'), '{今天:Hari ini} tanggal 17 Desember (十二月十七{号:tanggal}).'),
           '喂 (wèi) = halo (seruan), dipakai membuka telepon, bukan di tengah kalimat. ' + ex(S('喂 ， 请问 小明 在 吗 ？'), '{喂:Halo}, permisi, apakah Xiao Ming ada?')]
    add('“Yuk kita pergi bersama.” = 我们___去吧。', ['一起', '对', '号', '喂'], 0, [kw(x) for x in why], '一起 + kata kerja = melakukan bersama; 和 + orang + 一起 + kata kerja.')
    o, w = hz_q('上午', 'pagi', ['下午', '晚上', '中午'], 1)
    add('Kata untuk “pagi” (sekitar pukul 8-12) adalah …', [gl(x) for x in o], 1, w, '上午 shàng wǔ = pagi; 中午 = siang; 下午 xià wǔ = sore/siang; 晚上 = malam.')
    why = ['Benar. {认识:认识 (rèn shi)} = kenal: 我认识他 = aku kenal dia. ' + ex(S('我 认识 他 ， 他 是 我 的 同学 。'), '{我:Aku} {认识:kenal} dia, dia adalah teman sekelasku.'),
           '号 (hào) = nomor/tanggal, kata benda; “我号他” tidak bermakna. ' + ex(S('今天 是 十 二 月 十 七 号 。'), '{今天:Hari ini} tanggal 17 Desember (十二月十七{号:tanggal}).'),
           '时候 (shí hou) = waktu/saat, kata benda; “我时候他” tidak bermakna. ' + ex(S('你 什么 时候 来 ？'), '{你:Kamu} {什么:apa} {时候:waktu} {来:datang}?'),
           '上午 (shàng wǔ) = pagi, kata keterangan waktu; “我上午他” tidak bermakna. ' + ex(S('我 上午 去 医院 。'), '{我:Aku} {上午:pagi} pergi ke {医院:rumah sakit}.')]
    add('“Aku kenal dia.” = 我___他。', ['认识', '号', '时候', '上午'], 0, [kw(x) for x in why], '认识 = kenal (orangnya). 知道 = tahu (fakta).')
    return dict(t='mcq', title='Pilihan ganda: kosakata telepon dan janji', instr='Pilih satu jawaban. Pembahasan muncul setelah menjawab.', qs=qs)


def fills():
    qs = []
    def add(q, ans, show, e, hint, tip):
        qs.append(dict(q=q, ans=ans, show=show, e=kw(e), hint=hint, tip=tip))
    add('___，请问小明在吗？ (halo di telepon; pinyin tanpa nada atau hanzi)', ['wei', '喂'], 'wèi (喂)', '“Halo (telepon)” = {喂:喂}. ' + ex(S('喂 ， 请问 小明 在 吗 ？'), '{喂:Halo}, permisi, apakah Xiao Ming ada?'), 'tanpa nada', '喂 hanya dipakai di telepon; menyapa langsung pakai 你好.')
    add('我没___你说话。 (mendengar, terdengar; tulis dua suku kata; pinyin tanpa nada atau hanzi)', ['tingjian', '听见', 'ting jian'], 'tīng jiàn (听见)', '“Terdengar” = {听见:听见}. ' + ex(S('我 没 听见 你 说话 。'), '{我:Aku} {没:tidak} {听见:mendengar} {你:kamu} {说话:berbicara}.'), 'tanpa nada, spasi boleh', '没听见 = tidak terdengar.')
    add('你什么___来？ (waktu; tulis dua suku kata; pinyin tanpa nada atau hanzi)', ['shihou', '时候', 'shi hou'], 'shí hou (时候)', '“Waktu” dalam 什么时候 = {时候:时候}. ' + ex(S('你 什么 时候 来 ？'), '{你:Kamu} {什么:apa} {时候:waktu} {来:datang}?'), 'tanpa nada, spasi boleh', '什么时候 = kapan.')
    add('昨天我给朋友___。 (menelepon; tulis tiga suku kata; pinyin tanpa nada atau hanzi)', ['dadianhua', '打电话', 'da dian hua'], 'dǎ diàn huà (打电话)', '“Menelepon” = {打电话:打电话}. ' + ex(S('昨天 我 给 朋友 打电话 。'), '{昨天:Kemarin} {我:aku} {给:kepada} {朋友:temanku} {打电话:menelepon}.'), 'tanpa nada, spasi boleh', '给 + orang + 打电话.')
    add('今天是十二月十七___。 (tanggal; pinyin tanpa nada atau hanzi)', ['hao', '号'], 'hào (号)', '“Tanggal” = {号:号}. ' + ex(S('今天 是 十 二 月 十 七 号 。'), '{今天:Hari ini} tanggal 17 Desember (十二月十七{号:tanggal}).'), 'tanpa nada', '几月几号 = tanggal berapa.')
    add('你明天有___吗？ (waktu luang; tulis dua suku kata; pinyin tanpa nada atau hanzi)', ['shijian', '时间', 'shi jian'], 'shí jiān (时间)', '“Waktu luang” = {时间:时间}. ' + ex(S('你 明天 有 时间 吗 ？'), '{你:Kamu} {明天:besok} {有:punya} {时间:waktu luang} kah?'), 'tanpa nada, spasi boleh', '有时间 / 没有时间.')
    return dict(t='fill', title='Isian', instr='Ketik jawaban lalu tekan Periksa. Pinyin tanpa nada diterima.', qs=qs)


def pron_mcq():
    qs = []
    def add(q, opts, ans, why, tip): qs.append(dict(q=q, opts=opts, ans=ans, why=[kw(w) for w in why], tip=tip))
    add('Pinyin yang tepat untuk %s (waktu) adalah …' % gl('时间'), ['shī jiān', 'shí jiān', 'shì jiān', 'shǐ jiān'], 1,
        ['shī (nada 1) salah; 时 bernada 2 (naik).',
         'Benar. 时间 = shí jiān: nada 2 lalu nada 1 (naik, lalu datar). ' + ex(S('你 明天 有 时间 吗 ？'), '{你:Kamu} {明天:besok} {有:punya} {时间:waktu luang} kah?'),
         'shì (nada 4) salah; 时 bernada 2. (十 shí dan 时 shí sama-sama nada 2.)',
         'shǐ (nada 3) salah; 时 bernada 2.'], 'shí jiān: sh- lidah menggulung, j- lidah rata. 时 dan 十 sama-sama shí.')
    add('Pinyin yang tepat untuk %s (pagi) adalah …' % gl('上午'), ['xiàng wǔ', 'shàng wǔ', 'chàng wǔ', 'sàng wǔ'], 1,
        ['xiàng memakai x- (lidah rata, bibir tersenyum) dan akhiran -iang; 上 memakai sh- dan -ang.',
         'Benar. 上午 = shàng wǔ: sh- (lidah menggulung), -ang berakhir -ng, nada 4 lalu nada 3. ' + ex(S('我 上午 去 医院 。'), '{我:Aku} {上午:pagi} pergi ke {医院:rumah sakit}.'),
         'chàng memakai ch- (menggulung, dengan hembusan); 上 memakai sh- tanpa hembusan.',
         'sàng memakai s- (lidah rata); 上 memakai sh- (lidah menggulung).'], 'sh- menggulung (上 shàng); x- rata (下 xià). Dua kata berbeda: 上午 pagi, 下午 sore.')
    add('Pinyin yang tepat untuk %s (mendengar) adalah …' % gl('听见'), ['tīng jiàn', 'tīn jiàn', 'tíng jiàn', 'tīng jiān'], 0,
        ['Benar. 听见 = tīng jiàn: tīng berakhir -ng (nada 1), jiàn berakhir -n (nada 4). ' + ex(S('我 没 听见 你 说话 。'), '{我:Aku} {没:tidak} {听见:mendengar} {你:kamu} {说话:berbicara}.'),
         'tīn berakhir -n; 听 berakhir -ng (pangkal lidah ke belakang).',
         'tíng (nada 2) salah; 听 bernada 1 (tinggi datar).',
         'jiān (nada 1) salah; 见 bernada 4 (turun).'], '听 tīng (-ng, nada 1) + 见 jiàn (-n, nada 4).')
    add('Kalimat 你好 ditulis nǐ hǎo, tetapi diucapkan …', ['ní hǎo', 'nǐ hào', 'nì hǎo', 'nī hǎo'], 0,
        ['Benar. Dua nada 3 berurutan: suku pertama berubah menjadi nada 2 (ní), suku kedua tetap nada 3 (hǎo). ' + ex(S('你好 ， 请 等 一下 。'), '{你好:Halo}, tolong {等:tunggu} {一下:sebentar}.'),
         'Suku kedua tidak berubah (hǎo tetap nada 3); yang berubah suku pertama.',
         'Tidak ada perubahan ke nada 4; nada 3 + nada 3 menjadi nada 2 + nada 3.',
         'Nada 1 tidak terjadi; aturannya: nada 3 + nada 3 → nada 2 + nada 3.'], 'Nada 3 + nada 3: yang pertama naik (nada 2). Sama pada 等你 déng nǐ.')
    add('不对 (tidak benar) diucapkan …', ['bù duì', 'bú duì', 'bǔ duì', 'bū duì'], 1,
        ['bù (nada 4) tertulis, tetapi di depan nada 4 (对 duì) 不 berubah menjadi bú.',
         'Benar. 不 (bù) di depan nada 4 berubah menjadi bú (nada 2): 不对 bú duì. ' + ex(S('这 个 号 不|bú 对 。'), '{这:Ini} {号:nomor} tidak {对:benar}.'),
         'bǔ (nada 3) tidak ada; 不 hanya bù atau bú.',
         'bū (nada 1) tidak ada; 不 hanya bù atau bú.'], '不 + nada 4 → bú: 不对 bú duì, 不是 bú shì.')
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
        rows += '<tr><td>%s</td><td>%s</td><td lang="id">%s<br><audio controls preload="metadata" src="audio/v28-zh-fitur%d.mp3" style="width:100%%;margin-top:6px"></audio></td></tr>' % (t, cells, note, n)
    return ('<h3 lang="id">Nada dan bunyi yang perlu dijaga</h3><p class="instr" lang="id">Tiap baris punya audio contoh cara ngomongnya: dengarkan, lalu tirukan saat jeda.</p>'
            '<div class="tw"><table><thead><tr><th>Fitur</th><th>Contoh hari ini</th><th>Catatan</th></tr></thead><tbody>%s</tbody></table></div>'
            '<p class="instr" lang="id">Pasangan yang paling sering tertukar hari ini: 时 (shí) dan 十 (shí, bunyinya sama persis), 昨天 (zuó tiān) dan 今天 (jīn tiān), 上午 (shàng wǔ) dan 下午 (xià wǔ), serta 对 (duì) dan 都 (dōu). Latihan ada di bawah.</p>') % rows


def pron_blocks():
    items = [dict(w='Semua kata berurutan', m='listen and repeat penuh', n='Satu file: tiap kata, kalimat contohnya, lalu jeda untuk menirukan.', a='audio/v28-zh-semua.mp3')]
    for i, (hz, py, ar, cls, s, tr, note) in enumerate(V, 1):
        items.append(dict(w=word(hz, py).glyph(), m=ar, rd=[[hz, disp(py), ar, col(hz)]], n=note, a='audio/v28-zh-w%02d.mp3' % i))
    b1 = dict(t='pron', title='Dengar lalu tirukan: 15 kata + 4 kata pendukung', instr='Setiap audio: kata, jeda, kalimat contoh, jeda untuk menirukan, lalu kata sekali lagi. Putar ulang sesukamu.', items=items)
    pit = []
    for n, ((t, its), nt) in enumerate(zip(PAIRS, PAIR_NOTES), 1):
        w = ''.join(word(it[0], it[1]).glyph() for it in its)
        rd = [[hz, disp(py), ar, col(hz)] for hz, py, ar, s in its]
        pit.append(dict(w=w, m=t, rd=rd, n=nt + ' Tiap kata diikuti kalimat pendek.', a='audio/v28-zh-pair%d.mp3' % n))
    chk = ['Saya membedakan sh- (上午 shàng wǔ) dan x- (下午 xià wǔ), serta z- (昨 zuó) dan j- (今 jīn).',
           'Saya membedakan akhiran -n (见 jiàn, 现 xiàn, 电 diàn, 问 wèn) dan -ng (听 tīng, 等 děng).',
           'Saya mengucap 你好 sebagai ní hǎo dan 等你 sebagai déng nǐ (dua nada 3 berurutan).',
           'Saya mengucap 一起 sebagai yì qǐ dan 一下 sebagai yí xià; 不对 sebagai bú duì.',
           'Saya mengucap suku netral pada 时候 shí hou, 朋友 péng you, dan 认识 rèn shi dengan ringan dan pendek.',
           'Saya bisa mengucap 喂, 请问小明在吗, 你什么时候有时间, dan 请等一下 dengan lancar tanpa melihat teks.']
    b2 = dict(t='pron', title='Pasangan bunyi mirip', instr='Dengarkan perbedaannya, lalu tirukan.', items=pit, check=chk)
    return b1, b2


def build():
    b1, b2 = pron_blocks()
    data = {'tabs': [
        {'id': 'kartu', 'label': '1 · Kartu', 'blocks': [
            {'t': 'html', 'html': '<h3 lang="id">15 kata tema “Telepon dan Janji Bertemu” (+4 kata pendukung)</h3><p class="instr" lang="id">Tema sama dengan Listening 29 dan Grammar+Writing 28 hari ini. 15 kata inti: 喂, 电话, 号, 问, 说话, 听见, 时候, 现在, 上午, 昨天, 时间, 对, 认识, 等, dan 一起. Empat kartu terakhir (打电话, 手机, 明天, 朋友) adalah kata pendukung yang sudah pernah diajarkan. 13 kata inti ada di daftar HSK 1 silabus 2025; 等 dan 一起 adalah kata tambahan dari HSK 2 (ditandai di kartu) karena sangat berguna untuk janji. Pinyin memakai tanda nada; suku kata netral ditulis tanpa tanda (zěn me). Warna tiap kata sama di hanzi, pinyin, arti, dan contoh.</p><div class="vcs">' + cards() + '</div>'},
            {'t': 'html', 'html': form_table()}]},
        {'id': 'pilihan', 'label': '2 · Pilihan ganda', 'blocks': [mcq_vocab()]},
        {'id': 'isian', 'label': '3 · Isian', 'blocks': [fills()]},
        {'id': 'lafal', 'label': '4 · Pelafalan', 'blocks': [{'t': 'html', 'html': fitur_table()}, b1, b2, pron_mcq()]},
    ]}
    shell = ROOT + '/vocab-8/2026-12/vocab-8_kamis_3_12_2026.html'
    sub = 'Fase 1, Kamis 17 Desember 2026. 15 kata tema telepon dan janji bertemu (sama dengan Listening 29 hari ini) plus 4 kata pendukung, pilihan ganda, isian, dan bagian Pelafalan dengan audio “dengar lalu tirukan”.'
    how = ['Mulai dari tab Kartu: baca kata, pinyin, dan contoh. Tombol Pinyin On/Off menyembunyikan pinyin supaya kamu menguji diri; tombol Terjemahan menyembunyikan arti Indonesia. Warna kata tetap.',
           'Kerjakan Pilihan ganda dan Isian. Setiap jawaban salah dibahas: kenapa salah, jawaban benar, contoh, dan tip.',
           'Buka tab Pelafalan: putar audio, tirukan keras-keras, lalu centang daftar periksa. Daftar itu penilaian mandiri, bukan penilaian suara otomatis.']
    footer = ('Sumber/acuan: kosakata HSK 1 silabus 2025 (acuan daftar krmanik/HSK-3.0, dicek otomatis: semua kata inti ada di HSK 1 kecuali 等 dan 一起 = tambahan HSK 2 yang ditandai); pinyin dan arti ditulis sendiri dan dicek ulang dengan pengetahuan sendiri. '
              'Kata pembanding di tab Pelafalan (十, 今天, 下午, 都) hanya untuk latihan bunyi dan juga ada di HSK 1. Audio: Kokoro TTS v1.1-zh (suara bawaan Mandarin); kualitas nada dari mesin TTS, jadi cocokkan juga dengan pinyin tertulis. Kelas dibuat dengan bantuan Claude.')
    shell_data_page(shell, OUT, 'Vocab 28 · Mandarin HSK 1 · Telepon dan Janji Bertemu', 'Vocab 28: Mandarin HSK 1 · Telepon dan Janji Bertemu', sub, how, footer, data)
    s = open(OUT, encoding='utf-8').read()
    old = """'<li><b>'+x[0]+'</b> <span class="rdr">'"""
    assert old in s
    s = s.replace(old, """'<li class="rw'+(x[3]?' w'+x[3]:'')+'"><b>'+x[0]+'</b> <span class="rdr">'""")
    open(OUT, 'w', encoding='utf-8').write(s)
    print('ok', OUT, len(s))


if __name__ == '__main__':
    os.makedirs(os.path.dirname(OUT), exist_ok=True); build()
