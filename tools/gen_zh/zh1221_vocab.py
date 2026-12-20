"""Halaman Vocab-32 Mandarin (Senin 21 Des 2026): Pekerjaan dan Tempat Kerja."""
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zhlib
from zhlib import *
from zh1221_v_s import *
from zh1221_v import *
ROOT = '/home/claude/vocab-1'
OUT = ROOT + '/vocab-32/2026-12/vocab-32_senin_21_12_2026.html'
VD = {v[0]: v for v in V}
def _ex(hz, py, ar, s, tr):
    VD[hz] = (hz, py, ar, '', s, tr, '')
_ex('学校', 'xué xiào', 'sekolah', S('我 在 学校 学习 汉语 。'), '{我:Aku} {在:di} {学校:sekolah} {学习:belajar} {汉语:bahasa Mandarin}.')
_ex('饭店', 'fàn diàn', 'restoran', S('我们 在 饭店 吃 饭 。'), '{我们:Kami} {在:di} {饭店:restoran} {吃:makan} {饭:nasi}.')
_ex('医院', 'yī yuàn', 'rumah sakit', S('医生 在 医院 工作 。'), '{医生:Dokter} {在:di} {医院:rumah sakit} {工作:bekerja}.')
_ex('你们', 'nǐ men', 'kalian', S('你们 都 是 学生 吗 ？'), '{你们:Kalian} {都:semuanya} {是:adalah} {学生:pelajar} kah?')
_ex('她们', 'tā men', 'mereka (perempuan)', S('她们 是 我们 的 同学 。'), '{她们:Mereka} {是:adalah} {同学:teman sekelas} {我们:kami}.')
_ex('大家', 'dà jiā', 'semuanya', S('大家 好 ， 请 坐 。'), '{大家:Semuanya}, {好:halo}, {请:silakan} {坐:duduk}.')
_ex('坐', 'zuò', 'duduk; naik', S('请 坐 。'), '{请:Silakan} {坐:duduk}.')
_ex('是', 'shì', 'adalah', S('我 是 老师 。'), '{我:Aku} {是:adalah} {老师:guru}.')
_ex('老师', 'lǎo shī', 'guru', S('老师 在 学校 工作 。'), '{老师:Guru} {在:di} {学校:sekolah} {工作:bekerja}.')
_ex('学生', 'xué sheng', 'pelajar', S('我 是 学生 。'), '{我:Aku} {是:adalah} {学生:pelajar}.')
_ex('王先生', 'wáng xiān sheng', 'Tuan Wang', S('王先生 在 公司 工作 。'), '{王先生:Tuan Wang} {在:di} {公司:perusahaan} {工作:bekerja}.')
_ex('谢谢', 'xiè xie', 'terima kasih', S('谢谢 ， 老师 。'), '{谢谢:Terima kasih}, {老师:guru}.')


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
     (S('请问 ， 您 叫 什么 名字 ？'), '', 'Formal: menanyakan nama kepada orang yang belum dikenal dengan 请问 dan 您', S('你 叫 什么 ？'), '', 'Sehari-hari: 你叫什么？ langsung, tanpa 请问 dan 名字'),
     (S('认识 您 ， 我 很 高兴 。'), '', 'Formal: senang berkenalan dengan orang yang dihormati (您)', S('认识 你 ， 我 很 高兴 。'), '', 'Sehari-hari: 你 untuk teman sebaya'),
     (S('请问 ， 先生 ， 您 现在 忙 吗 ？'), '', 'Formal: menanyakan kesibukan kepada tuan dengan 请问 dan 您', S('你 现在 忙 吗 ？'), '', 'Sehari-hari: langsung 你现在忙吗？'),
    ]
    r = ''.join('<tr><td>%s<br><span class="ir">%s</span><br><span class="ir" lang="id">%s</span></td><td>%s<br><span class="ir">%s</span><br><span class="ir" lang="id">%s</span></td></tr>' % (a.glyph(), a.py, an, b.glyph(), b.py, bn) for a, ap, an, b, bp, bn in rows)
    return '<h3 lang="id">Formal dan sehari-hari</h3><p class="instr" lang="id">Pasangan ungkapan di tempat kerja: bentuk sopan kepada orang yang dihormati dan ucapan santai antarteman.</p><div class="tw"><table><thead><tr><th>Formal</th><th>Sehari-hari</th></tr></thead><tbody>%s</tbody></table></div>' % r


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
    o, w = arti_q('公司', ['医生', '休息', '先生'], 2)
    add('Apa arti %s (gōng sī)?' % gl('公司'), [VD[x][2] for x in o], 2, w, '公司 = perusahaan; kantor. 医生 = dokter, 休息 = istirahat, 先生 = tuan: bukan tempat kerja.')
    o, w = arti_q('忙', ['做', '还', '能'], 0)
    add('Apa arti %s (máng) dalam 今天我很忙?' % gl('忙'), [VD[x][2] for x in o], 0, w, '忙 = sibuk (kata sifat). 很忙 = sangat sibuk; 不忙 = tidak sibuk.')
    o, w = hz_q('下班', 'pulang kerja', ['上班', '休息', '工作'], 2)
    add('Kata untuk “pulang kerja” adalah …', [gl(x) for x in o], 2, w, '下班 xià bān = pulang kerja; 上班 shàng bān = masuk kerja. Bedakan sh- (上) dan x- (下).')
    o, w = hz_q('先生', 'tuan; sapaan pria', ['女士', '医生', '您'], 1)
    add('Kata sapaan sopan untuk “Tuan Wang” adalah 王___.', [gl(x) for x in o], 1, w, '先生 = tuan (pria); 女士 = nyonya (wanita); 医生 = dokter.')
    o, w = hz_q('您', 'Anda (sopan)', ['你们', '她们', '大家'], 3)
    add('Kata untuk “Anda” (sopan, satu orang) adalah …', [gl(x) for x in o], 3, w, '您 nín = Anda (sopan, tunggal). 你们 = kalian, 她们 = mereka perempuan, 大家 = semuanya.')
    o, w = hz_q('能', 'bisa; boleh (keadaan memungkinkan)', ['还', '做', '忙'], 0)
    add('Kata untuk “bisa / boleh (karena keadaan memungkinkan)” adalah …', [gl(x) for x in o], 0, w, '能 néng + kata kerja = bisa. 还 = juga, 做 = melakukan, 忙 = sibuk.')
    why = ['Benar. {请问:请问 (qǐng wèn)} = permisi, mau bertanya, dipakai sebelum bertanya. ' + ex(S('请问 ， 王先生 在 吗 ？'), '{请问:Permisi}, apakah {王先生:Tuan Wang} {在:ada}?'),
           '再见 (zài jiàn) = sampai jumpa, dipakai saat berpisah, bukan membuka pertanyaan. ' + ex(S('老师 ， 再见 ！'), '{老师:Guru}, {再见:sampai jumpa}!'),
           '高兴 (gāo xìng) = senang, kata sifat; tidak dipakai sebagai pembuka pertanyaan. ' + ex(S('认识 你 ， 我 很 高兴 。'), '{认识:Mengenal} {你:kamu}, {我:aku} {很:sangat} {高兴:senang}.'),
           '谢谢 (xiè xie) = terima kasih; dipakai setelah dibantu, bukan sebelum bertanya. ' + ex(S('谢谢 ， 老师 。'), '{谢谢:Terima kasih}, {老师:guru}.')]
    add('“Permisi, apakah Tuan Wang ada?” = ___，王先生在吗？', ['请问', '再见', '高兴', '谢谢'], 0, [kw(x) for x in why], '请问 = pembuka sopan sebelum bertanya kepada orang yang belum dikenal.')
    why = ['Benar. {还:还 (hái)} = juga / lagi, menambah hal lain: 吃面条儿，还吃饺子. ' + ex(S('我 吃 面条儿 ， 还 吃 饺子 。'), '{我:Aku} {吃:makan} {面条儿:mi}, {还:juga} {吃:makan} {饺子:pangsit}.'),
           '能 (néng) = bisa; “我吃面条儿，能吃饺子” berarti “aku bisa makan pangsit”, bukan “juga”. ' + ex(S('你 明天 能 来 吗 ？'), '{你:Kamu} {明天:besok} {能:bisa} {来:datang} kah?'),
           '做 (zuò) = melakukan; tidak cocok sebelum 吃 (makan). ' + ex(S('你 做 什么 工作 ？'), '{你:Kamu} {做:melakukan} {什么:apa} {工作:pekerjaan}?'),
           '忙 (máng) = sibuk, kata sifat; tidak dipakai menyambung dua kegiatan. ' + ex(S('今天 我 很 忙 。'), '{今天:Hari ini} {我:aku} {很:sangat} {忙:sibuk}.')]
    add('“Aku makan mi, juga makan pangsit.” = 我吃面条儿，___吃饺子。', ['还', '能', '做', '忙'], 0, [kw(x) for x in why], '……，还…… = …, juga …: menambahkan hal lain.')
    why = ['Benar. {做:做 (zuò)} = melakukan; 做什么工作 = bekerja sebagai apa. ' + ex(S('你 做 什么 工作 ？'), '{你:Kamu} {做:melakukan} {什么:apa} {工作:pekerjaan}?'),
           '是 (shì) = adalah; “你是什么工作” tidak lazim. Pakai 是 + profesi: 我是老师. ' + ex(S('我 是 老师 。'), '{我:Aku} {是:adalah} {老师:guru}.'),
           '在 (zài) = di; “你在什么工作” tidak tepat. Pakai 在 + tempat + 工作. ' + ex(S('我 在 公司 工作 。'), '{我:Aku} {在:di} {公司:perusahaan} {工作:bekerja}.'),
           '有 (yǒu) = ada; “你有什么工作” berarti “kamu punya pekerjaan apa”, bukan “bekerja sebagai apa”. ' + ex(S('你 有 什么 事 ？'), '{你:Kamu} {有:ada} {什么:apa} {事:urusan}?')]
    add('“Kamu bekerja sebagai apa?” = 你___什么工作？', ['做', '是', '在', '有'], 0, [kw(x) for x in why], '做什么工作 = pekerjaanmu apa; jawab 我是 + profesi.')
    why = ['Benar. {第:第 (dì)} + angka = urutan; 第一天 = hari pertama. ' + ex(S('今天 是 第 一 天 。'), '{今天:Hari ini} {是:adalah} hari {第:ke-}{一:1}.'),
           '的 (de) = penanda milik; “今天是的一天” tidak benar. ' + ex(S('这 是 我 的 公司 。'), '{这:Ini} {是:adalah} {我:aku} punya {公司:perusahaan}.'),
           '还 (hái) = juga; tidak dipakai menandai urutan. ' + ex(S('我 吃 面条儿 ， 还 吃 饺子 。'), '{我:Aku} {吃:makan} {面条儿:mi}, {还:juga} {吃:makan} {饺子:pangsit}.'),
           '能 (néng) = bisa; tidak dipakai menandai urutan. ' + ex(S('你 明天 能 来 吗 ？'), '{你:Kamu} {明天:besok} {能:bisa} {来:datang} kah?')]
    add('“Hari ini hari pertama.” = 今天是___一天。', ['第', '的', '还', '能'], 0, [kw(x) for x in why], '第 + angka = ke-: 第一, 第二. 第一天 = hari pertama.')
    why = ['Benar. {女士:女士 (nǚ shì)} = nyonya (sapaan wanita); 王女士 = Bu Wang. ' + ex(S('王女士 ， 请 坐 。'), '{王女士:Bu Wang}, {请:silakan} {坐:duduk}.'),
           '先生 (xiān sheng) = tuan, untuk pria; “王先生” = Tuan Wang, bukan Bu Wang. ' + ex(S('王先生 在 公司 工作 。'), '{王先生:Tuan Wang} {在:di} {公司:perusahaan} {工作:bekerja}.'),
           '医生 (yī shēng) = dokter, nama profesi, bukan sapaan umum. ' + ex(S('医生 在 医院 工作 。'), '{医生:Dokter} {在:di} {医院:rumah sakit} {工作:bekerja}.'),
           '老师 (lǎo shī) = guru, nama profesi. ' + ex(S('老师 在 学校 工作 。'), '{老师:Guru} {在:di} {学校:sekolah} {工作:bekerja}.')]
    add('“Bu Wang” (sapaan sopan untuk wanita) = 王___。', ['女士', '先生', '医生', '老师'], 0, [kw(x) for x in why], '女士 = nyonya; 先生 = tuan. Sapaan ditaruh sesudah nama keluarga.')
    o, w = arti_q('事', ['忙', '做', '还'], 3)
    add('Apa arti %s (shì) dalam 你有什么事?' % gl('事'), [VD[x][2] for x in o], 3, w, '事 = urusan; hal. 事 (shì) dan 是 (shì) berbunyi sama; 有事 = ada urusan.')
    return dict(t='mcq', title='Pilihan ganda: kosakata pekerjaan dan tempat kerja', instr='Pilih satu jawaban. Pembahasan muncul setelah menjawab.', qs=qs)


def fills():
    qs = []
    def add(q, ans, show, e, hint, tip):
        qs.append(dict(q=q, ans=ans, show=show, e=kw(e), hint=hint, tip=tip))
    add('我在公司___。 (bekerja; tulis dua suku kata; pinyin tanpa nada atau hanzi)', ['gongzuo', '工作', 'gong zuo'], 'gōng zuò (工作)', '“Bekerja” = {工作:工作}. ' + ex(S('我 在 公司 工作 。'), '{我:Aku} {在:di} {公司:perusahaan} {工作:bekerja}.'), 'tanpa nada, spasi boleh', '在 + tempat + 工作.')
    add('___，王先生在吗？ (permisi; tulis dua suku kata; pinyin tanpa nada atau hanzi)', ['qingwen', '请问', 'qing wen'], 'qǐng wèn (请问)', '“Permisi” = {请问:请问}. ' + ex(S('请问 ， 王先生 在 吗 ？'), '{请问:Permisi}, apakah {王先生:Tuan Wang} {在:ada}?'), 'tanpa nada, spasi boleh', '请问 dipakai sebelum bertanya.')
    add('今天我很___。 (sibuk; pinyin tanpa nada atau hanzi)', ['mang', '忙'], 'máng (忙)', '“Sibuk” = {忙:忙}. ' + ex(S('今天 我 很 忙 。'), '{今天:Hari ini} {我:aku} {很:sangat} {忙:sibuk}.'), 'tanpa nada', '很忙 = sangat sibuk.')
    add('你的___是什么？ (nama; tulis dua suku kata; pinyin tanpa nada atau hanzi)', ['mingzi', '名字', 'ming zi'], 'míng zi (名字)', '“Nama” = {名字:名字}. ' + ex(S('你 的 名字 是 什么 ？'), '{你:Kamu} punya {名字:nama} {是:adalah} {什么:apa}?'), 'tanpa nada, spasi boleh', '名字 = nama; 叫 = bernama.')
    add('老师，___好！ (Anda sopan; pinyin tanpa nada atau hanzi)', ['nin', '您'], 'nín (您)', '“Anda” = {您:您}. ' + ex(S('老师 ， 您 好 ！'), '{老师:Guru}, {您:Anda} {好:halo}!'), 'tanpa nada', '您 = bentuk sopan dari 你.')
    add('你有什么___？ (urusan; pinyin tanpa nada atau hanzi)', ['shi', '事'], 'shì (事)', '“Urusan” = {事:事}. ' + ex(S('你 有 什么 事 ？'), '{你:Kamu} {有:ada} {什么:apa} {事:urusan}?'), 'tanpa nada', '事 shì (urusan) lawan 是 shì (adalah).')
    return dict(t='fill', title='Isian', instr='Ketik jawaban lalu tekan Periksa. Pinyin tanpa nada diterima.', qs=qs)


def pron_mcq():
    qs = []
    def add(q, opts, ans, why, tip): qs.append(dict(q=q, opts=opts, ans=ans, why=[kw(w) for w in why], tip=tip))
    add('Pinyin yang tepat untuk %s (bekerja) adalah …' % gl('工作'), ['gōng zuò', 'gōng zuó', 'gǒng zuò', 'kōng zuò'], 0,
        ['Benar. 工作 = gōng zuò: gōng nada 1 (tinggi datar) lalu zuò nada 4 (turun). ' + ex(S('我 在 公司 工作 。'), '{我:Aku} {在:di} {公司:perusahaan} {工作:bekerja}.'),
         'zuó (nada 2) salah; 作 bernada 4 (turun tegas).',
         'gǒng (nada 3) salah; 工 bernada 1 (tinggi datar).',
         'kōng memakai k- (berhembus); 工 memakai g- (tanpa hembusan).'], 'gōng zuò: tinggi datar lalu turun. g- tanpa hembusan.')
    add('Pinyin yang tepat untuk %s (permisi) adalah …' % gl('请问'), ['qǐng wèn', 'qíng wèn', 'qìng wèn', 'chǐng wèn'], 0,
        ['Benar. 请问 = qǐng wèn: qǐng nada 3 (rendah) lalu wèn nada 4 (turun). ' + ex(S('请问 ， 王先生 在 吗 ？'), '{请问:Permisi}, apakah {王先生:Tuan Wang} {在:ada}?'),
         'qíng (nada 2) salah; 请 bernada 3 (rendah).',
         'qìng (nada 4) salah; 请 bernada 3.',
         'chǐng memakai ch- (menggulung); 请 memakai q- (lidah rata, bibir tersenyum).'], 'qǐng wèn: rendah lalu turun. q- = lidah rata, bibir tersenyum.')
    add('Pinyin yang tepat untuk %s (tuan) adalah …' % gl('先生'), ['xiān sheng', 'xián sheng', 'xuān sheng', 'shān sheng'], 0,
        ['Benar. 先生 = xiān sheng: xiān nada 1, sheng netral. ' + ex(S('王先生 在 公司 工作 。'), '{王先生:Tuan Wang} {在:di} {公司:perusahaan} {工作:bekerja}.'),
         'xián (nada 2) salah; 先 bernada 1 (tinggi datar).',
         'xuān memakai -uan; 先 memakai -ian (“yen”).',
         'shān memakai sh- (menggulung); 先 memakai x- (lidah rata, bibir tersenyum).'], '先 xiān (x-, nada 1) lawan 学 xué (-üe, nada 2).')
    add('Pinyin yang tepat untuk %s (Anda, sopan) adalah …' % gl('您'), ['nín', 'níng', 'nǐn', 'nìn'], 0,
        ['Benar. 您 = nín: nada 2 (naik), berakhir -n (ujung lidah di gusi atas). ' + ex(S('老师 ， 您 好 ！'), '{老师:Guru}, {您:Anda} {好:halo}!'),
         'níng berakhir -ng; 您 berakhir -n.',
         'nǐn (nada 3) salah; 您 bernada 2 (naik).',
         'nìn (nada 4) salah; 您 bernada 2.'], '您 nín berakhir -n; 能 néng berakhir -ng.')
    add('你好 (nǐ hǎo) diucapkan …', ['ní hǎo', 'nǐ háo', 'nì hǎo', 'nī hǎo'], 0,
        ['Benar. Dua nada 3 berurutan: suku pertama berubah menjadi nada 2 (ní), suku kedua tetap nada 3 (hǎo). ' + ex(S('老师 ， 你 好 。'), '{老师:Guru}, {你:kamu} {好:baik}.'),
         'Suku kedua tidak berubah nada; yang berubah suku pertama.',
         'Tidak ada perubahan ke nada 4; nada 3 + nada 3 menjadi nada 2 + nada 3.',
         'Nada 1 tidak terjadi; aturannya: nada 3 + nada 3 → nada 2 + nada 3.'], 'Nada 3 + nada 3: yang pertama naik. Sama pada 请你 qíng nǐ.')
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
        rows += '<tr><td>%s</td><td>%s</td><td lang="id">%s<br><audio controls preload="metadata" src="audio/v32-zh-fitur%d.mp3" style="width:100%%;margin-top:6px"></audio></td></tr>' % (t, cells, note, n)
    return ('<h3 lang="id">Nada dan bunyi yang perlu dijaga</h3><p class="instr" lang="id">Tiap baris punya audio contoh cara ngomongnya: dengarkan, lalu tirukan saat jeda.</p>'
            '<div class="tw"><table><thead><tr><th>Fitur</th><th>Contoh hari ini</th><th>Catatan</th></tr></thead><tbody>%s</tbody></table></div>'
            '<p class="instr" lang="id">Pasangan yang paling sering tertukar hari ini: 做 (zuò) dan 坐 (zuò, bunyinya sama persis), 事 (shì) dan 是 (shì, sama persis), 能 (néng) dan 您 (nín), serta 先生 (xiān sheng) dan 学生 (xué sheng). Latihan ada di bawah.</p>') % rows


def pron_blocks():
    items = [dict(w='Semua kata berurutan', m='listen and repeat penuh', n='Satu file: tiap kata, kalimat contohnya, lalu jeda untuk menirukan.', a='audio/v32-zh-semua.mp3')]
    for i, (hz, py, ar, cls, s, tr, note) in enumerate(V, 1):
        items.append(dict(w=word(hz, py).glyph(), m=ar, rd=[[hz, disp(py), ar, col(hz)]], n=note, a='audio/v32-zh-w%02d.mp3' % i))
    b1 = dict(t='pron', title='Dengar lalu tirukan: 15 kata + 4 kata pendukung', instr='Setiap audio: kata, jeda, kalimat contoh, jeda untuk menirukan, lalu kata sekali lagi. Putar ulang sesukamu.', items=items)
    pit = []
    for n, ((t, its), nt) in enumerate(zip(PAIRS, PAIR_NOTES), 1):
        w = ''.join(word(it[0], it[1]).glyph() for it in its)
        rd = [[hz, disp(py), ar, col(hz)] for hz, py, ar, s in its]
        pit.append(dict(w=w, m=t, rd=rd, n=nt + ' Tiap kata diikuti kalimat pendek.', a='audio/v32-zh-pair%d.mp3' % n))
    chk = ['Saya membedakan z- (做 zuò, 再 zài) dan sh- (事 shì), serta x- (先 xiān, 休 xiū) dan sh- (生 shēng).',
           'Saya membedakan g- tanpa hembusan (工 gōng, 公 gōng) dan k- yang berhembus (可 kě).',
           'Saya membedakan akhiran -n (您 nín) dan -ng (忙 máng, 能 néng).',
           'Saya mengucap 你好 sebagai ní hǎo dan 请你 sebagai qíng nǐ (dua nada 3 berurutan).',
           'Saya mengucap suku netral pada 先生 xiān sheng, 名字 míng zi, dan 休息 xiū xi dengan ringan dan pendek.',
           'Saya bisa mengucap 我在公司工作, 请问，王先生在吗, 今天我很忙, dan 老师，您好 dengan lancar tanpa melihat teks.']
    b2 = dict(t='pron', title='Pasangan bunyi mirip', instr='Dengarkan perbedaannya, lalu tirukan.', items=pit, check=chk)
    return b1, b2


def build():
    b1, b2 = pron_blocks()
    data = {'tabs': [
        {'id': 'kartu', 'label': '1 · Kartu', 'blocks': [
            {'t': 'html', 'html': '<h3 lang="id">15 kata tema “Pekerjaan dan Tempat Kerja” (+4 kata pendukung)</h3><p class="instr" lang="id">Tema sama dengan Listening 33 dan Grammar+Writing 32 hari ini. 15 kata inti: 工作, 公司, 忙, 事, 先生, 女士, 您, 请问, 名字, 高兴, 再见, 做, 还, 能, dan 第. Empat kartu terakhir (上班, 下班, 医生, 休息) adalah kata pendukung yang sudah pernah diajarkan. Semua kata inti ada di daftar HSK 1 silabus 2025 dan belum pernah jadi kartu sendiri di kelas Mandarin sebelumnya. Pinyin memakai tanda nada; suku kata netral ditulis tanpa tanda (xiān sheng). Warna tiap kata sama di hanzi, pinyin, arti, dan contoh.</p><div class="vcs">' + cards() + '</div>'},
            {'t': 'html', 'html': form_table()}]},
        {'id': 'pilihan', 'label': '2 · Pilihan ganda', 'blocks': [mcq_vocab()]},
        {'id': 'isian', 'label': '3 · Isian', 'blocks': [fills()]},
        {'id': 'lafal', 'label': '4 · Pelafalan', 'blocks': [{'t': 'html', 'html': fitur_table()}, b1, b2, pron_mcq()]},
    ]}
    shell = ROOT + '/vocab-8/2026-12/vocab-8_kamis_3_12_2026.html'
    sub = 'Fase 1, Senin 21 Desember 2026. 15 kata tema pekerjaan dan tempat kerja (sama dengan Listening 33 hari ini) plus 4 kata pendukung, pilihan ganda, isian, dan bagian Pelafalan dengan audio “dengar lalu tirukan”.'
    how = ['Mulai dari tab Kartu: baca kata, pinyin, dan contoh. Tombol Pinyin On/Off menyembunyikan pinyin supaya kamu menguji diri; tombol Terjemahan menyembunyikan arti Indonesia. Warna kata tetap.',
           'Kerjakan Pilihan ganda dan Isian. Setiap jawaban salah dibahas: kenapa salah, jawaban benar, contoh, dan tip.',
           'Buka tab Pelafalan: putar audio, tirukan keras-keras, lalu centang daftar periksa. Daftar itu penilaian mandiri, bukan penilaian suara otomatis.']
    footer = ('Sumber/acuan: kosakata HSK 1 silabus 2025 (acuan daftar krmanik/HSK-3.0, dicek otomatis: semua kata inti ada di HSK 1); pinyin dan arti ditulis sendiri dan dicek ulang dengan pengetahuan sendiri. '
              'Kata pembanding di tab Pelafalan (坐, 是, 学生) hanya untuk latihan bunyi dan juga ada di HSK 1. Audio: Kokoro TTS v1.1-zh (suara bawaan Mandarin); kualitas nada dari mesin TTS, jadi cocokkan juga dengan pinyin tertulis. Kelas dibuat dengan bantuan Claude.')
    shell_data_page(shell, OUT, 'Vocab 32 · Mandarin HSK 1 · Pekerjaan dan Tempat Kerja', 'Vocab 32: Mandarin HSK 1 · Pekerjaan dan Tempat Kerja', sub, how, footer, data)
    s = open(OUT, encoding='utf-8').read()
    old = """'<li><b>'+x[0]+'</b> <span class="rdr">'"""
    assert old in s
    s = s.replace(old, """'<li class="rw'+(x[3]?' w'+x[3]:'')+'"><b>'+x[0]+'</b> <span class="rdr">'""")
    open(OUT, 'w', encoding='utf-8').write(s)
    print('ok', OUT, len(s))


if __name__ == '__main__':
    os.makedirs(os.path.dirname(OUT), exist_ok=True); build()
