"""Halaman Vocab-30 Mandarin (Jumat 18 Des 2026): Di Kelas: Belajar Bersama."""
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zhlib
from zhlib import *
from zh1218_v_s import *
from zh1218_v import *
ROOT = '/home/claude/vocab-1'
OUT = ROOT + '/vocab-30/2026-12/vocab-30_jumat_18_12_2026.html'
VD = {v[0]: v for v in V}
def _ex(hz, py, ar, s, tr):
    VD[hz] = (hz, py, ar, '', s, tr, '')
_ex('那个', 'nà ge', 'yang itu', S('那个 是 我 的 书 。'), '{那个:Yang itu} {是:adalah} {我:aku} punya {书:buku}.')
_ex('什么', 'shén me', 'apa', S('你 想 学 什么 ？'), '{你:Kamu} {想:ingin} {学:belajar} {什么:apa}?')
_ex('谁', 'shéi', 'siapa', S('谁 是 你 的 老师 ？'), '{谁:Siapa} {是:adalah} {你:kamu} punya {老师:guru}?')
_ex('我们', 'wǒ men', 'kami; kita', S('我们 都 是 学生 。'), '{我们:Kami} {都:semuanya} {是:adalah} {学生:pelajar}.')
_ex('他们', 'tā men', 'mereka (laki-laki atau campuran)', S('他们 是 我 的 朋友 。'), '{他们:Mereka} {是:adalah} {朋友:temanku}.')
_ex('一些', 'yì xiē', 'sedikit; beberapa', S('我 有 一些 问题 。'), '{我:Aku} {有:punya} {一些:beberapa} {问题:pertanyaan}.')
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
     (S('老师 ， 请问 ， 我 可以 问 一 个 问题 吗 ？'), '', 'Formal: meminta izin bertanya kepada guru dengan 请问 dan 可以…吗', S('老师 ， 我 有 个 问题 。'), '', 'Sehari-hari: langsung menyebut 有个问题, tanpa 请问'),
     (S('请问 ， 您 能 再 说 一下 吗 ？'), '', 'Formal: meminta guru mengulang dengan 您 (Anda), 能, dan 吗', S('你 再 说 一下 ， 好 吗 ？'), '', 'Sehari-hari: 你 dan 好吗, lebih akrab'),
     (S('老师 ， 对不起 ， 我 不 懂 。'), '', 'Formal: mengaku belum paham dengan 对不起 sebelum bicara', S('我 不 懂 。'), '', 'Sehari-hari: langsung 我不懂'),
    ]
    r = ''.join('<tr><td>%s<br><span class="ir">%s</span><br><span class="ir" lang="id">%s</span></td><td>%s<br><span class="ir">%s</span><br><span class="ir" lang="id">%s</span></td></tr>' % (a.glyph(), a.py, an, b.glyph(), b.py, bn) for a, ap, an, b, bp, bn in rows)
    return '<h3 lang="id">Formal dan sehari-hari</h3><p class="instr" lang="id">Pasangan ungkapan di kelas: bentuk sopan kepada guru dan ucapan santai antarteman.</p><div class="tw"><table><thead><tr><th>Formal</th><th>Sehari-hari</th></tr></thead><tbody>%s</tbody></table></div>' % r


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
    o, w = arti_q('教室', ['老师', '学生', '同学'], 2)
    add('Apa arti %s (jiào shì)?' % gl('教室'), [VD[x][2] for x in o], 2, w, '教室 = ruang kelas (tempat belajar). 老师 = guru, 学生 = pelajar, 同学 = teman sekelas: ketiganya orang, bukan ruangan.')
    o, w = arti_q('问题', ['学习', '汉字', '学生'], 0)
    add('Apa arti %s (wèn tí) dalam 老师，我有一个问题?' % gl('问题'), [VD[x][2] for x in o], 0, w, '问题 = pertanyaan atau masalah (kata benda). 问 saja = bertanya (kata kerja). 没问题 = tidak masalah.')
    o, w = hz_q('下课', 'kelas selesai', ['上课', '读', '写'], 1)
    add('Kata untuk “kelas selesai” adalah …', [gl(x) for x in o], 1, w, '下课 xià kè = kelas selesai; 上课 shàng kè = kelas mulai. Bedakan sh- (上, menggulung) dan x- (下, rata).')
    o, w = hz_q('你们', 'kalian', ['她们', '大家', '哪个'], 3)
    add('Kata untuk “kalian” (banyak orang yang diajak bicara) adalah …', [gl(x) for x in o], 3, w, '你们 nǐ men = kalian (你 + 们 jamak). 她们 = mereka (perempuan), 大家 = semuanya, 哪个 = yang mana.')
    o, w = hz_q('读', 'membaca dengan suara', ['写', '学', '懂'], 0)
    add('Kata untuk “membaca (dengan suara)” adalah …', [gl(x) for x in o], 0, w, '读 dú = membaca bersuara; 写 xiě = menulis; 学 xué = belajar; 懂 dǒng = mengerti.')
    why = ['Benar. {大家:大家 (dà jiā)} = semuanya; 大家好 = halo semuanya. ' + ex(S('大家 好 ， 我们 上课 吧 。'), '{大家:Semuanya}, {好:halo}, {我们:kita} mulai belajar, yuk.'),
           '你们 (nǐ men) = kalian; “你们好” juga benar untuk menyapa banyak orang, tetapi artinya “halo kalian”, bukan “halo semuanya (termasuk aku)”. ' + ex(S('你们 都 是 学生 吗 ？'), '{你们:Kalian} {都:semuanya} {是:adalah} {学生:pelajar} kah?'),
           '她们 (tā men) = mereka perempuan; tidak dipakai untuk menyapa. ' + ex(S('她们 是 我们 的 同学 。'), '{她们:Mereka} {是:adalah} {同学:teman sekelas} {我们:kami}.'),
           '有些 (yǒu xiē) = beberapa; tidak dipakai menyapa. ' + ex(S('有些 同学 不 在 教室 。'), '{有些:Beberapa} {同学:teman sekelas} {不:tidak} {在:ada} di {教室:kelas}.')]
    add('“Halo semuanya!” = ___好！', ['大家', '你们', '她们', '有些'], 0, [kw(x) for x in why], '大家好 = sapaan untuk semua orang dalam kelompok (guru ke kelas).')
    why = ['Benar. {哪个:哪个 (nǎ ge)} = yang mana, memilih satu dari beberapa. ' + ex(S('哪个 是 你 的 书 ？'), '{哪个:Yang mana} {是:adalah} {你:kamu} punya {书:buku}?'),
           '那个 (nà ge) = yang itu, menunjuk, bukan bertanya. ' + ex(S('那个 是 我 的 书 。'), '{那个:Yang itu} {是:adalah} {我:aku} punya {书:buku}.'),
           '什么 (shén me) = apa, menanyakan jenis/benda; “什么是你的书” tidak wajar untuk memilih satu buku. ' + ex(S('你 想 学 什么 ？'), '{你:Kamu} {想:ingin} {学:belajar} {什么:apa}?'),
           '谁 (shéi) = siapa, untuk orang; bukunya benda, bukan orang. ' + ex(S('谁 是 你 的 老师 ？'), '{谁:Siapa} {是:adalah} {你:kamu} punya {老师:guru}?')]
    add('“Yang mana bukumu?” = ___是你的书？', ['哪个', '那个', '什么', '谁'], 0, [kw(x) for x in why], '哪个 + benda = yang mana. 哪 nǎ (nada 3) bertanya; 那 nà (nada 4) menunjuk.')
    why = ['Benar. {懂:懂 (dǒng)} = mengerti; 我不懂 = aku tidak mengerti. ' + ex(S('老师 ， 我 不 懂 。'), '{老师:Guru}, {我:aku} {不:tidak} {懂:mengerti}.'),
           '写 (xiě) = menulis; “我不写” berarti “aku tidak mau menulis”, bukan tidak mengerti. ' + ex(S('我 会 写 这个 汉字 。'), '{我:Aku} {会:bisa} {写:menulis} {汉字:hanzi} {这个:ini}.'),
           '读 (dú) = membaca bersuara; “我不读” berarti “aku tidak membaca”. ' + ex(S('请 大家 读 一下 。'), '{请:Tolong} {大家:semuanya} {读:baca} {一下:sebentar}.'),
           '学 (xué) = belajar; “我不学” berarti “aku tidak belajar”. ' + ex(S('我 想 学 汉语 。'), '{我:Aku} {想:ingin} {学:belajar} {汉语:bahasa Mandarin}.')]
    add('“Aku tidak mengerti.” = 我不___。', ['懂', '写', '读', '学'], 0, [kw(x) for x in why], '不懂 = tidak mengerti (paham). Bandingkan 不知道 = tidak tahu.')
    why = ['Benar. {有些:有些 (yǒu xiē)} + kata benda = beberapa …; 有些同学 = sebagian teman sekelas. ' + ex(S('有些 同学 不 在 教室 。'), '{有些:Beberapa} {同学:teman sekelas} {不:tidak} {在:ada} di {教室:kelas}.'),
           '大家 (dà jiā) = semuanya; “大家同学不在” tidak tepat dan artinya berlawanan. ' + ex(S('大家 好 ， 我们 上课 吧 。'), '{大家:Semuanya}, {好:halo}, {我们:kita} mulai belajar, yuk.'),
           '你们 (nǐ men) = kalian, kata ganti, tidak dipakai sebelum kata benda 同学 seperti ini. ' + ex(S('你们 都 是 学生 吗 ？'), '{你们:Kalian} {都:semuanya} {是:adalah} {学生:pelajar} kah?'),
           '问题 (wèn tí) = pertanyaan, kata benda; bukan kata bilangan. ' + ex(S('老师 ， 我 有 一 个 问题 。'), '{老师:Guru}, {我:aku} {有:punya} satu {问题:pertanyaan}.')]
    add('“Sebagian teman sekelas tidak ada di kelas.” = ___同学不在教室。', ['有些', '大家', '你们', '问题'], 0, [kw(x) for x in why], '有些 + kata benda = sebagian/beberapa. 一些 = sedikit/beberapa tanpa membedakan.')
    o, w = hz_q('上课', 'masuk kelas', ['下课', '教室', '问题'], 2)
    add('Kata untuk “masuk kelas / mulai belajar di kelas” adalah …', [gl(x) for x in o], 2, w, '上课 shàng kè = kelas mulai; 下课 xià kè = kelas selesai; 教室 = ruangannya.')
    return dict(t='mcq', title='Pilihan ganda: kosakata di kelas', instr='Pilih satu jawaban. Pembahasan muncul setelah menjawab.', qs=qs)


def fills():
    qs = []
    def add(q, ans, show, e, hint, tip):
        qs.append(dict(q=q, ans=ans, show=show, e=kw(e), hint=hint, tip=tip))
    add('老师，我有一个___。 (pertanyaan; tulis dua suku kata; pinyin tanpa nada atau hanzi)', ['wenti', '问题', 'wen ti'], 'wèn tí (问题)', '“Pertanyaan” = {问题:问题}. ' + ex(S('老师 ， 我 有 一 个 问题 。'), '{老师:Guru}, {我:aku} {有:punya} satu {问题:pertanyaan}.'), 'tanpa nada, spasi boleh', '有问题 = punya pertanyaan; 没问题 = tidak masalah.')
    add('我们上午八点___。 (mulai belajar di kelas; tulis dua suku kata; pinyin tanpa nada atau hanzi)', ['shangke', '上课', 'shang ke'], 'shàng kè (上课)', '“Masuk kelas” = {上课:上课}. ' + ex(S('我们 上午 八 点 上课 。'), '{我们:Kami} {上午:pagi} {八:delapan} {点:pukul} {上课:mulai belajar di kelas}.'), 'tanpa nada, spasi boleh', '上课 lawan 下课.')
    add('___好，我们上课吧。 (semuanya; tulis dua suku kata; pinyin tanpa nada atau hanzi)', ['dajia', '大家', 'da jia'], 'dà jiā (大家)', '“Semuanya” = {大家:大家}. ' + ex(S('大家 好 ， 我们 上课 吧 。'), '{大家:Semuanya}, {好:halo}, {我们:kita} mulai belajar, yuk.'), 'tanpa nada, spasi boleh', '大家好 = halo semuanya.')
    add('我想___汉语。 (belajar; pinyin tanpa nada atau hanzi)', ['xue', '学'], 'xué (学)', '“Belajar” = {学:学}. ' + ex(S('我 想 学 汉语 。'), '{我:Aku} {想:ingin} {学:belajar} {汉语:bahasa Mandarin}.'), 'tanpa nada', '学 + bahasa = mempelajari bahasa itu.')
    add('请大家___一下。 (membaca dengan suara; pinyin tanpa nada atau hanzi)', ['du', '读'], 'dú (读)', '“Membaca” = {读:读}. ' + ex(S('请 大家 读 一下 。'), '{请:Tolong} {大家:semuanya} {读:baca} {一下:sebentar}.'), 'tanpa nada', '请 + kata kerja + 一下.')
    add('老师，我不___。 (mengerti; kata tambahan HSK 2; pinyin tanpa nada atau hanzi)', ['dong', '懂'], 'dǒng (懂)', '“Mengerti” = {懂:懂}. ' + ex(S('老师 ， 我 不 懂 。'), '{老师:Guru}, {我:aku} {不:tidak} {懂:mengerti}.'), 'tanpa nada', '不懂 = tidak mengerti.')
    return dict(t='fill', title='Isian', instr='Ketik jawaban lalu tekan Periksa. Pinyin tanpa nada diterima.', qs=qs)


def pron_mcq():
    qs = []
    def add(q, opts, ans, why, tip): qs.append(dict(q=q, opts=opts, ans=ans, why=[kw(w) for w in why], tip=tip))
    add('Pinyin yang tepat untuk %s (pertanyaan) adalah …' % gl('问题'), ['wèn tí', 'wén tí', 'wèn tì', 'wēn tí'], 0,
        ['Benar. 问题 = wèn tí: wèn nada 4 (turun) lalu tí nada 2 (naik). ' + ex(S('老师 ， 我 有 一 个 问题 。'), '{老师:Guru}, {我:aku} {有:punya} satu {问题:pertanyaan}.'),
         'wén (nada 2) salah; 问 bernada 4 (turun tegas).',
         'tì (nada 4) salah; 题 bernada 2 (naik).',
         'wēn (nada 1) salah; 问 bernada 4.'], 'wèn tí: turun lalu naik. 问 = bertanya, 题 = soal.')
    add('Pinyin yang tepat untuk %s (masuk kelas) adalah …' % gl('上课'), ['xià kè', 'shàng kè', 'shàng gè', 'sàng kè'], 1,
        ['xià kè = 下课 (kelas selesai); 上课 memakai sh- dan -ang, bukan x- dan -ia.',
         'Benar. 上课 = shàng kè: sh- (menggulung), -ang berakhir -ng, k- dengan hembusan, keduanya nada 4. ' + ex(S('我们 上午 八 点 上课 。'), '{我们:Kami} {上午:pagi} {八:delapan} {点:pukul} {上课:mulai belajar di kelas}.'),
         'gè (g-, tanpa hembusan) salah; 课 memakai k- dengan hembusan napas.',
         'sàng memakai s- (lidah rata); 上 memakai sh- (lidah menggulung).'], 'sh- menggulung, k- berhembus: shàng kè. Lawan: xià kè.')
    add('Pinyin yang tepat untuk %s (menulis) adalah …' % gl('写'), ['xué', 'xiě', 'xiè', 'shě'], 1,
        ['xué (nada 2, -üe) = 学 (belajar), bukan 写.',
         'Benar. 写 = xiě: x- lidah rata, -ie = “ye”, nada 3 (rendah). ' + ex(S('我 会 写 这个 汉字 。'), '{我:Aku} {会:bisa} {写:menulis} {汉字:hanzi} {这个:ini}.'),
         'xiè (nada 4) salah; 写 bernada 3 (rendah).',
         'shě memakai sh- (menggulung); 写 memakai x- (rata, bibir tersenyum).'], '写 xiě (-ie, nada 3) lawan 学 xué (-üe, nada 2).')
    add('她们 (mereka, perempuan) diucapkan sama persis dengan …', ['他们', '你们', '我们', '哪个'], 0,
        ['Benar. 她们 dan 他们 sama-sama tā men; hanya hanzi dan konteks yang membedakan. ' + ex(S('他们 是 我 的 朋友 。'), '{他们:Mereka} {是:adalah} {朋友:temanku}.'),
         '你们 nǐ men (nǐ nada 3): bunyi berbeda; 她们 tā men (tā nada 1).',
         '我们 wǒ men (wǒ nada 3): berbeda dari tā men.',
         '哪个 nǎ ge bunyinya jauh berbeda: n- dan nada 3.'], '她 / 他 / 它 semua dibaca tā; yang membedakan hanzi (女, 亻, 宀).')
    add('我懂 (wǒ dǒng) diucapkan …', ['wó dǒng', 'wǒ dòng', 'wò dǒng', 'wō dǒng'], 0,
        ['Benar. Dua nada 3 berurutan: suku pertama berubah menjadi nada 2 (wó), suku kedua tetap nada 3 (dǒng). ' + ex(S('老师 ， 我 懂 了 。'), '{老师:Guru}, {我:aku} {懂:mengerti} sudah.'),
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
        rows += '<tr><td>%s</td><td>%s</td><td lang="id">%s<br><audio controls preload="metadata" src="audio/v30-zh-fitur%d.mp3" style="width:100%%;margin-top:6px"></audio></td></tr>' % (t, cells, note, n)
    return ('<h3 lang="id">Nada dan bunyi yang perlu dijaga</h3><p class="instr" lang="id">Tiap baris punya audio contoh cara ngomongnya: dengarkan, lalu tirukan saat jeda.</p>'
            '<div class="tw"><table><thead><tr><th>Fitur</th><th>Contoh hari ini</th><th>Catatan</th></tr></thead><tbody>%s</tbody></table></div>'
            '<p class="instr" lang="id">Pasangan yang paling sering tertukar hari ini: 时 (shí) dan 十 (shí, bunyinya sama persis), 昨天 (zuó tiān) dan 今天 (jīn tiān), 上午 (shàng wǔ) dan 下午 (xià wǔ), serta 对 (duì) dan 都 (dōu). Latihan ada di bawah.</p>') % rows


def pron_blocks():
    items = [dict(w='Semua kata berurutan', m='listen and repeat penuh', n='Satu file: tiap kata, kalimat contohnya, lalu jeda untuk menirukan.', a='audio/v30-zh-semua.mp3')]
    for i, (hz, py, ar, cls, s, tr, note) in enumerate(V, 1):
        items.append(dict(w=word(hz, py).glyph(), m=ar, rd=[[hz, disp(py), ar, col(hz)]], n=note, a='audio/v30-zh-w%02d.mp3' % i))
    b1 = dict(t='pron', title='Dengar lalu tirukan: 15 kata + 4 kata pendukung', instr='Setiap audio: kata, jeda, kalimat contoh, jeda untuk menirukan, lalu kata sekali lagi. Putar ulang sesukamu.', items=items)
    pit = []
    for n, ((t, its), nt) in enumerate(zip(PAIRS, PAIR_NOTES), 1):
        w = ''.join(word(it[0], it[1]).glyph() for it in its)
        rd = [[hz, disp(py), ar, col(hz)] for hz, py, ar, s in its]
        pit.append(dict(w=w, m=t, rd=rd, n=nt + ' Tiap kata diikuti kalimat pendek.', a='audio/v30-zh-pair%d.mp3' % n))
    chk = ['Saya membedakan sh- (上课 shàng kè) dan x- (下课 xià kè), serta xué (学, -üe, nada 2) dan xiě (写, -ie, nada 3).',
           'Saya membedakan k- yang berhembus (课 kè) dan g- tanpa hembusan (个 ge).',
           'Saya membedakan akhiran -n (问 wèn, 汉 hàn) dan -ng (懂 dǒng).',
           'Saya mengucap 我懂 sebagai wó dǒng dan 写好 sebagai xié hǎo (dua nada 3 berurutan).',
           'Saya mengucap suku netral pada 你们 nǐ men, 她们 tā men, 哪个 nǎ ge, dan 小朋友 xiǎo péng you dengan ringan dan pendek.',
           'Saya bisa mengucap 老师，我有一个问题, 大家好，我们上课吧, 请大家读一下, dan 老师，我不懂 dengan lancar tanpa melihat teks.']
    b2 = dict(t='pron', title='Pasangan bunyi mirip', instr='Dengarkan perbedaannya, lalu tirukan.', items=pit, check=chk)
    return b1, b2


def build():
    b1, b2 = pron_blocks()
    data = {'tabs': [
        {'id': 'kartu', 'label': '1 · Kartu', 'blocks': [
            {'t': 'html', 'html': '<h3 lang="id">15 kata tema “Di Kelas: Belajar Bersama” (+4 kata pendukung)</h3><p class="instr" lang="id">Tema sama dengan Listening 31 dan Grammar+Writing 30 hari ini. 15 kata inti: 教室, 上课, 下课, 问题, 大家, 你们, 她们, 哪个, 有些, 小朋友, 读, 写, 汉字, 懂, dan 学. Empat kartu terakhir (老师, 学生, 同学, 学习) adalah kata pendukung yang sudah pernah diajarkan. Tujuh kata HSK 1 yang belum pernah jadi kartu sendiri ikut hari ini (问题, 大家, 你们, 她们, 哪个, 有些, 小朋友), bersama kata kelas lain seperti 上课, 下课, 读, 写, 汉字, dan 学; 教室 dan 懂 adalah kata tambahan dari HSK 2 (ditandai di kartu) karena sangat berguna di kelas. Pinyin memakai tanda nada; suku kata netral ditulis tanpa tanda (nǐ men). Warna tiap kata sama di hanzi, pinyin, arti, dan contoh.</p><div class="vcs">' + cards() + '</div>'},
            {'t': 'html', 'html': form_table()}]},
        {'id': 'pilihan', 'label': '2 · Pilihan ganda', 'blocks': [mcq_vocab()]},
        {'id': 'isian', 'label': '3 · Isian', 'blocks': [fills()]},
        {'id': 'lafal', 'label': '4 · Pelafalan', 'blocks': [{'t': 'html', 'html': fitur_table()}, b1, b2, pron_mcq()]},
    ]}
    shell = ROOT + '/vocab-8/2026-12/vocab-8_kamis_3_12_2026.html'
    sub = 'Fase 1, Jumat 18 Desember 2026. 15 kata tema di kelas dan belajar bersama (sama dengan Listening 31 hari ini) plus 4 kata pendukung, pilihan ganda, isian, dan bagian Pelafalan dengan audio “dengar lalu tirukan”.'
    how = ['Mulai dari tab Kartu: baca kata, pinyin, dan contoh. Tombol Pinyin On/Off menyembunyikan pinyin supaya kamu menguji diri; tombol Terjemahan menyembunyikan arti Indonesia. Warna kata tetap.',
           'Kerjakan Pilihan ganda dan Isian. Setiap jawaban salah dibahas: kenapa salah, jawaban benar, contoh, dan tip.',
           'Buka tab Pelafalan: putar audio, tirukan keras-keras, lalu centang daftar periksa. Daftar itu penilaian mandiri, bukan penilaian suara otomatis.']
    footer = ('Sumber/acuan: kosakata HSK 1 silabus 2025 (acuan daftar krmanik/HSK-3.0, dicek otomatis: semua kata inti ada di HSK 1 kecuali 教室 dan 懂 = tambahan HSK 2 yang ditandai); pinyin dan arti ditulis sendiri dan dicek ulang dengan pengetahuan sendiri. '
              'Kata pembanding di tab Pelafalan (那个, 他们) hanya untuk latihan bunyi dan juga ada di HSK 1. Audio: Kokoro TTS v1.1-zh (suara bawaan Mandarin); kualitas nada dari mesin TTS, jadi cocokkan juga dengan pinyin tertulis. Kelas dibuat dengan bantuan Claude.')
    shell_data_page(shell, OUT, 'Vocab 30 · Mandarin HSK 1 · Di Kelas: Belajar Bersama', 'Vocab 30: Mandarin HSK 1 · Di Kelas: Belajar Bersama', sub, how, footer, data)
    s = open(OUT, encoding='utf-8').read()
    old = """'<li><b>'+x[0]+'</b> <span class="rdr">'"""
    assert old in s
    s = s.replace(old, """'<li class="rw'+(x[3]?' w'+x[3]:'')+'"><b>'+x[0]+'</b> <span class="rdr">'""")
    open(OUT, 'w', encoding='utf-8').write(s)
    print('ok', OUT, len(s))


if __name__ == '__main__':
    os.makedirs(os.path.dirname(OUT), exist_ok=True); build()
