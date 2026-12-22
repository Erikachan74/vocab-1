"""Halaman Vocab-36 Mandarin (Rabu 23 Des 2026): Ulang Tahun, Hadiah, dan Hari Raya."""
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zhlib
from zhlib import *
from zh1223_v_s import *
from zh1223_v import *
ROOT = '/home/claude/work-zh-b'
OUT = ROOT + '/vocab-36/2026-12/vocab-36_rabu_23_12_2026.html'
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
     (S('请问 ， 您 的 生日 是 几 月 几 号 ？'), '', 'Formal: menanyakan sopan tanggal ulang tahun seseorang yang dihormati, dengan 请问 dan 您', S('你 的 生日 是 几 月 几 号 ？'), '', 'Sehari-hari: 你的生日是几月几号？ langsung, tanpa 请问 dan 您'),
     (S('今天 是 十 二 月 二 十 三 日 。'), '', 'Formal: tanggal dalam tulisan, memakai 日', S('今天 二 十 三 号 。'), '', 'Sehari-hari: dalam lisan memakai 号 hào, kata “是” sering dihilangkan'),
     (S('谢谢 您 的 花 ， 我 非常 喜欢 。'), '', 'Formal: berterima kasih dengan 您 dan 非常', S('谢谢 ！ 我 很 喜欢 。'), '', 'Sehari-hari: 谢谢！我很喜欢。 singkat dan akrab'),
    ]
    r = ''.join('<tr><td>%s<br><span class="ir">%s</span><br><span class="ir" lang="id">%s</span></td><td>%s<br><span class="ir">%s</span><br><span class="ir" lang="id">%s</span></td></tr>' % (a.glyph(), a.py, an, b.glyph(), b.py, bn) for a, ap, an, b, bp, bn in rows)
    return '<h3 lang="id">Formal dan sehari-hari</h3><p class="instr" lang="id">Pasangan ungkapan seputar ulang tahun, tanggal, dan hadiah: bentuk sopan kepada orang yang dihormati dan ucapan santai antarteman.</p><div class="tw"><table><thead><tr><th>Formal</th><th>Sehari-hari</th></tr></thead><tbody>%s</tbody></table></div>' % r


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
    o, w = arti_q('生日', ['过', '送', '花'], 1)
    add('Apa arti %s (shēng rì)?' % gl('生日'), [VD[x][2] for x in o], 1, w, '生日 = ulang tahun. 过 = merayakan, 送 = memberi, 花 = bunga.')
    o, w = arti_q('送', ['说', '买', '再'], 2)
    add('Apa arti %s (sòng) dalam 爸爸送我一本书?' % gl('送'), [VD[x][2] for x in o], 2, w, '送 = memberi (hadiah) atau mengantar. 说 = berkata, 买 = membeli, 再 = lagi.')
    o, w = hz_q('过年', 'merayakan Tahun Baru Imlek', ['生日', '日', '过'], 3)
    add('Kata untuk “merayakan Tahun Baru Imlek” adalah …', [gl(x) for x in o], 3, w, '过年 guò nián = merayakan Tahun Baru Imlek; 过 = merayakan/melewati; 生日 = ulang tahun.')
    o, w = hz_q('男朋友', 'pacar laki-laki', ['女朋友', '面条儿', '生日'], 0)
    add('Kata untuk “pacar laki-laki” adalah …', [gl(x) for x in o], 0, w, '男 nán = laki-laki; 女 nǚ = perempuan. 男朋友 = pacar laki-laki, 女朋友 = pacar perempuan.')
    o, w = hz_q('快乐', 'bahagia', ['喜欢', '谢谢', '不客气'], 2)
    add('Kata untuk “bahagia; riang” adalah …', [gl(x) for x in o], 2, w, '快乐 kuài lè = bahagia; 生日快乐 = selamat ulang tahun.')
    o, w = cloze_q('送', ['买', '说', '过'], 1, 'kata kerja untuk memberi hadiah')
    add('“Ayah memberiku sebuah buku.” = 爸爸___我一本书。', [gl(x) for x in o], 1, w, '送 = memberi (hadiah). 买 = membeli, 说 = berkata, 过 = merayakan.')
    o, w = cloze_q('过', ['送', '花', '再'], 3, 'kata kerja untuk merayakan ulang tahun')
    add('“Kami merayakan ulang tahun di rumah.” = 我们在家___生日。', [gl(x) for x in o], 3, w, '过生日 = merayakan ulang tahun. 送生日 tidak dipakai.')
    o, w = cloze_q('不客气', ['谢谢', '再', '喜欢'], 0, 'jawaban sopan setelah diberi terima kasih')
    add('“— Terima kasih! — Sama-sama.” = 谢谢！___。', [gl(x) for x in o], 0, w, '不客气 = sama-sama (jangan sungkan). Bacaannya bú kè qi.')
    o, w = cloze_q('下', ['大', '再', '日'], 2, 'kata “berikutnya/depan” sebelum 个月')
    add('“Tanggal 5 bulan depan adalah ulang tahunku.” = ___个月五号是我的生日。', [gl(x) for x in o], 2, w, '下个月 = bulan depan; 下个星期 = minggu depan. Lawannya 上个月.')
    o, w = cloze_q('再', ['下', '大', '说'], 1, 'kata “lagi” sebelum kata kerja')
    add('“Tahun depan kita pergi lagi ke Tiongkok.” = 明年我们___去中国。', [gl(x) for x in o], 1, w, '再 + kata kerja = melakukan lagi (belum terjadi). 再 zài dan 在 zài bunyinya sama.')
    return dict(t='mcq', title='Pilihan ganda: kosakata ulang tahun, hadiah, dan hari raya', instr='Pilih satu jawaban. Pembahasan muncul setelah menjawab.', qs=qs)


def fills():
    qs = []
    def add(q, ans, show, e, hint, tip):
        qs.append(dict(q=q, ans=ans, show=show, e=kw(e), hint=hint, tip=tip))
    add('今天是我的___。 (ulang tahun; tulis dua suku kata; pinyin tanpa nada atau hanzi)', ['shengri', '生日', 'sheng ri'], 'shēng rì (生日)', '“Ulang tahun” = {生日:生日}. ' + ex(S('今天 是 我 的 生日 。'), '{今天:Hari ini} {是:adalah} {我:aku} punya {生日:hari ulang tahun}.'), 'tanpa nada, spasi boleh', '生日 = ulang tahun.')
    add('生日___！ (bahagia; tulis dua suku kata; pinyin tanpa nada atau hanzi)', ['kuaile', '快乐', 'kuai le'], 'kuài lè (快乐)', '“Bahagia” = {快乐:快乐}. ' + ex(S('生日 快乐 ！'), '{生日:Ulang tahun} {快乐:bahagia}!'), 'tanpa nada, spasi boleh', '生日快乐 = selamat ulang tahun.')
    add('爸爸___我一本书。 (memberi; satu huruf; pinyin tanpa nada atau hanzi)', ['song', '送'], 'sòng (送)', '“Memberi” = {送:送}. ' + ex(S('爸爸 送 我 一 本 书 。'), '{爸爸:Ayah} {送:memberi} {我:aku} {一:satu} {本:eksemplar} {书:buku}.'), 'tanpa nada', '送 = memberi (hadiah).')
    add('___的时候，我们吃饺子。 (merayakan Tahun Baru Imlek; tulis dua suku kata; pinyin tanpa nada atau hanzi)', ['guonian', '过年', 'guo nian'], 'guò nián (过年)', '“Merayakan Tahun Baru Imlek” = {过年:过年}. ' + ex(S('过年 的 时候 ， 我们 吃 饺子 。'), 'Saat {过年:merayakan Tahun Baru Imlek}, {我们:kami} {吃:makan} {饺子:pangsit}.'), 'tanpa nada, spasi boleh', '过年 = merayakan Tahun Baru Imlek.')
    add('她___：“谢谢！” (berkata; satu huruf; pinyin tanpa nada atau hanzi)', ['shuo', '说'], 'shuō (说)', '“Berkata” = {说:说}. ' + ex(S('她 说 ： “ 谢谢 ！ ”'), '{她:Dia} {说:berkata}: “{谢谢:Terima kasih}!”'), 'tanpa nada', '说 = berkata.')
    add('谢谢！——___。 (sama-sama; tulis tiga suku kata; pinyin tanpa nada atau hanzi)', ['bukeqi', '不客气', 'bu ke qi'], 'bú kè qi (不客气)', '“Sama-sama” = {不客气:不客气}. ' + ex(S('谢谢 ！ 不客气 。'), '{谢谢:Terima kasih}! {不客气:Sama-sama}.'), 'tanpa nada, spasi boleh', '不客气 = jangan sungkan.')
    return dict(t='fill', title='Isian', instr='Ketik jawaban lalu tekan Periksa. Pinyin tanpa nada diterima.', qs=qs)


def pron_mcq():
    qs = []
    def add(q, opts, ans, why, tip): qs.append(dict(q=q, opts=opts, ans=ans, why=[kw(w) for w in why], tip=tip))
    add('Pinyin yang tepat untuk %s (ulang tahun) adalah …' % gl('生日'), ['shēng rì', 'shēn rì', 'shéng rì', 'sēng rì'], 0,
        ['Benar. 生日 = shēng rì: shēng nada 1 (tinggi datar), rì nada 4 (turun). ' + ex(S('今天 是 我 的 生日 。'), '{今天:Hari ini} {是:adalah} {我:aku} punya {生日:hari ulang tahun}.'),
         'shēn berakhir -n; 生 berakhir -ng (shēng).',
         'shéng (nada 2) salah; 生 bernada 1 (tinggi datar).',
         'sēng memakai s- (rata); 生 memakai sh- (menggulung).'], 'shēng rì: tinggi datar lalu turun. sh- menggulung, -ng di akhir shēng.')
    add('Pinyin yang tepat untuk %s (memberi) adalah …' % gl('送'), ['sòng', 'shòng', 'sóng', 'sōng'], 0,
        ['Benar. 送 = sòng: s- lidah rata, nada 4 (turun). ' + ex(S('爸爸 送 我 一 本 书 。'), '{爸爸:Ayah} {送:memberi} {我:aku} {一:satu} {本:eksemplar} {书:buku}.'),
         'shòng memakai sh- (menggulung); 送 memakai s- (rata).',
         'sóng (nada 2) salah; 送 bernada 4 (turun).',
         'sōng (nada 1) salah; 送 bernada 4 (turun).'], '送 sòng (s-, nada 4) lawan 说 shuō (sh-, nada 1).')
    add('Pinyin yang tepat untuk %s (merayakan) adalah …' % gl('过'), ['guò', 'guó', 'kuò', 'guō'], 0,
        ['Benar. 过 = guò: g- tanpa hembusan, nada 4 (turun). ' + ex(S('我们 在 家 过 生日 。'), '{我们:Kami} {在:di} {家:rumah} {过:merayakan} {生日:ulang tahun}.'),
         'guó (nada 2) adalah bunyi 国 (negara); 过 bernada 4 (turun).',
         'kuò memakai k- (berhembus); 过 memakai g- (tanpa hembusan).',
         'guō (nada 1) salah; 过 bernada 4 (turun).'], '过 guò (turun) lawan 国 guó (naik).')
    add('Pinyin yang tepat untuk %s (bahagia) adalah …' % gl('快乐'), ['kuài lè', 'kuài yuè', 'guài lè', 'kuǎi lè'], 0,
        ['Benar. 快乐 = kuài lè: dua nada 4 (turun, turun). ' + ex(S('生日 快乐 ！'), '{生日:Ulang tahun} {快乐:bahagia}!'),
         'yuè adalah bacaan 乐 pada 音乐 (musik); pada 快乐 dibaca lè.',
         'guài memakai g-; 快 memakai k- (berhembus kuat).',
         'kuǎi (nada 3) salah; 快 bernada 4 (turun).'], 'kuài lè: k- berhembus, dua nada turun. 乐 = lè pada 快乐.')
    add('不客气 (bù kè qi) diucapkan …', ['bú kè qi', 'bù kè qi', 'bú kě qi', 'bú kè qì'], 0,
        ['Benar. 不 (bù) berubah menjadi bú sebelum nada 4, karena 客 kè bernada 4; qi netral. ' + ex(S('谢谢 ！ 不客气 。'), '{谢谢:Terima kasih}! {不客气:Sama-sama}.'),
         'Dua nada 4 berurutan: 不 harus berubah menjadi bú (nada 2).',
         'kě (nada 3) salah; 客 bernada 4: kè.',
         'Dalam 不客气 suku terakhir netral (qi), ringan dan pendek, bukan nada 4.'], '不 + nada 4 → bú. Suku terakhir 不客气 netral: qi.')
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
        rows += '<tr><td>%s</td><td>%s</td><td lang="id">%s<br><audio controls preload="metadata" src="audio/v36-zh-fitur%d.mp3" style="width:100%%;margin-top:6px"></audio></td></tr>' % (t, cells, note, n)
    return ('<h3 lang="id">Nada dan bunyi yang perlu dijaga</h3><p class="instr" lang="id">Tiap baris punya audio contoh cara ngomongnya: dengarkan, lalu tirukan saat jeda.</p>'
            '<div class="tw"><table><thead><tr><th>Fitur</th><th>Contoh hari ini</th><th>Catatan</th></tr></thead><tbody>%s</tbody></table></div>'
            '<p class="instr" lang="id">Pasangan yang paling sering tertukar hari ini: 再 (zài, lagi) dan 在 (zài, di; bunyinya sama persis), 送 (sòng) dan 说 (shuō), 过 (guò) dan 国 (guó), serta 大 (dà) dan 太 (tài). Latihan ada di bawah.</p>') % rows


def pron_blocks():
    items = [dict(w='Semua kata berurutan', m='listen and repeat penuh', n='Satu file: tiap kata, kalimat contohnya, lalu jeda untuk menirukan.', a='audio/v36-zh-semua.mp3')]
    for i, (hz, py, ar, cls, s, tr, note) in enumerate(V, 1):
        items.append(dict(w=word(hz, py).glyph(), m=ar, rd=[[hz, disp(py), ar, col(hz)]], n=note, a='audio/v36-zh-w%02d.mp3' % i))
    b1 = dict(t='pron', title='Dengar lalu tirukan: 15 kata + 4 kata pendukung', instr='Setiap audio: kata, jeda, kalimat contoh, jeda untuk menirukan, lalu kata sekali lagi. Putar ulang sesukamu.', items=items)
    pit = []
    for n, ((t, its), nt) in enumerate(zip(PAIRS, PAIR_NOTES), 1):
        w = ''.join(word(it[0], it[1]).glyph() for it in its)
        rd = [[hz, disp(py), ar, col(hz)] for hz, py, ar, s in its]
        pit.append(dict(w=w, m=t, rd=rd, n=nt + ' Tiap kata diikuti kalimat pendek.', a='audio/v36-zh-pair%d.mp3' % n))
    chk = ['Saya membedakan s- (送 sòng) dan sh- (说 shuō, 生 shēng), serta r- pada 日 rì.',
           'Saya membedakan g- (过 guò), k- (快 kuài), dan h- (花 huā) pada awal suku kata.',
           'Saya mengucap 不 sebagai bú sebelum nada 4 (不客气 bú kè qi, 不是 bú shì) dan tetap bù sebelum nada 3 (不好 bù hǎo).',
           'Saya mengucap 你好 sebagai ní hǎo dan 很好 sebagai hén hǎo (dua nada 3 berurutan).',
           'Saya mengucap suku netral pada 谢谢 xiè xie, 喜欢 xǐ huan, 朋友 péng you, dan 不客气 bú kè qi dengan ringan dan pendek.',
           'Saya bisa mengucap 今天是我的生日, 我们在家过生日, 爸爸送我一本书, dan 谢谢！不客气 dengan lancar tanpa melihat teks.']
    b2 = dict(t='pron', title='Pasangan bunyi mirip', instr='Dengarkan perbedaannya, lalu tirukan.', items=pit, check=chk)
    return b1, b2


def build():
    b1, b2 = pron_blocks()
    data = {'tabs': [
        {'id': 'kartu', 'label': '1 · Kartu', 'blocks': [
            {'t': 'html', 'html': '<h3 lang="id">15 kata tema “Ulang Tahun, Hadiah, dan Hari Raya” (+4 kata pendukung)</h3><p class="instr" lang="id">Tema sama dengan Listening 37 dan Grammar+Writing 36 hari ini. 15 kata inti: 生日, 快乐, 过, 送, 花, 过年, 日, 说, 女朋友, 男朋友, 面条儿, 不客气, 下, 大, dan 再. Empat kartu terakhir (买, 给, 谢谢, 喜欢) adalah kata pendukung yang sudah pernah diajarkan. Kata baru dari level HSK 2 ditandai di kartu: 生日, 快乐, 过, 送, 花, dan 过年 (semua kata lain ada di HSK 1). Catatan: 春节 (Chūn Jié, nama resmi Tahun Baru Imlek) dan 礼物 (lǐ wù, hadiah) baru muncul di level yang lebih tinggi, jadi hari ini kita memakai 过年 untuk perayaan dan 送 + benda (花, 书) untuk hadiah. Pinyin memakai tanda nada; suku kata netral ditulis tanpa tanda (xiè xie). Warna tiap kata sama di hanzi, pinyin, arti, dan contoh.</p><div class="vcs">' + cards() + '</div>'},
            {'t': 'html', 'html': form_table()}]},
        {'id': 'pilihan', 'label': '2 · Pilihan ganda', 'blocks': [mcq_vocab()]},
        {'id': 'isian', 'label': '3 · Isian', 'blocks': [fills()]},
        {'id': 'lafal', 'label': '4 · Pelafalan', 'blocks': [{'t': 'html', 'html': fitur_table()}, b1, b2, pron_mcq()]},
    ]}
    shell = ROOT + '/vocab-8/2026-12/vocab-8_kamis_3_12_2026.html'
    sub = 'Fase 1, Rabu 23 Desember 2026. 15 kata tema ulang tahun, hadiah, dan hari raya (sama dengan Listening 37 hari ini) plus 4 kata pendukung, pilihan ganda, isian, dan bagian Pelafalan dengan audio “dengar lalu tirukan”.'
    how = ['Mulai dari tab Kartu: baca kata, pinyin, dan contoh. Tombol Pinyin On/Off menyembunyikan pinyin supaya kamu menguji diri; tombol Terjemahan menyembunyikan arti Indonesia. Warna kata tetap.',
           'Kerjakan Pilihan ganda dan Isian. Setiap jawaban salah dibahas: kenapa salah, jawaban benar, contoh, dan tip.',
           'Buka tab Pelafalan: putar audio, tirukan keras-keras, lalu centang daftar periksa. Daftar itu penilaian mandiri, bukan penilaian suara otomatis.']
    footer = ('Sumber/acuan: kosakata HSK 1 silabus 2025 (acuan daftar krmanik/HSK-3.0, dicek otomatis: 9 kata inti ada di HSK 1; 生日, 快乐, 过, 送, 花, dan 过年 adalah kata baru HSK 2 dan ditandai); pinyin dan arti ditulis sendiri dan dicek ulang dengan pengetahuan sendiri. '
              'Kata pembanding di tab Pelafalan (国, 太, 在) hanya untuk latihan bunyi dan juga ada di HSK 1. Audio: Kokoro TTS v1.1-zh (suara bawaan Mandarin); kualitas nada dari mesin TTS, jadi cocokkan juga dengan pinyin tertulis. Kelas dibuat dengan bantuan Claude.')
    shell_data_page(shell, OUT, 'Vocab 36 · Mandarin HSK 1 · Ulang Tahun, Hadiah, dan Hari Raya', 'Vocab 36: Mandarin HSK 1 · Ulang Tahun, Hadiah, dan Hari Raya', sub, how, footer, data)
    s = open(OUT, encoding='utf-8').read()
    old = """'<li><b>'+x[0]+'</b> <span class="rdr">'"""
    assert old in s
    s = s.replace(old, """'<li class="rw'+(x[3]?' w'+x[3]:'')+'"><b>'+x[0]+'</b> <span class="rdr">'""")
    open(OUT, 'w', encoding='utf-8').write(s)
    print('ok', OUT, len(s))


if __name__ == '__main__':
    os.makedirs(os.path.dirname(OUT), exist_ok=True); build()
