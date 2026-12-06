import sys, os, re
sys.path.insert(0, os.path.dirname(__file__))
import zhlib
from zhlib import *
from zh1207_s import *
ROOT = '/home/claude/vocab-1'
OUT = ROOT + '/grammar-writing-12/2026-12/grammar-writing-12_senin_7_12_2026.html'
zhlib.LEX.update({'睡':'shuì','里':'lǐ','我想':'wǒ xiǎng','没':'méi'})


def art(heads, mean, exs, note):
    e = ''.join('<div class="exl"><div class="zhq">%s</div><div class="gloss" lang="id">%s</div></div>' % (s.glyph(), s.tr(t)) for s, t in exs)
    return '<article class="gp"><h4 class="gph">%s</h4><p class="mean" lang="id">%s</p><div class="exs">%s</div><p class="note" lang="id">%s</p></article>' % (head_glyphs(heads), mean, e, note)


def pola():
    a1 = art([S('我 想 吃 饺子'), S('我 要 喝 茶')],
        'Pola utama: kata kerja bantu 想 / 要 + kata kerja (+ benda), butir resmi HSK 1 能愿动词 想、要. Susunan: Subjek + 想/要 + Kata kerja + Benda. 想 = ingin (halus: keinginan atau rencana); 要 = mau (lebih tegas: keputusan, kebutuhan, memesan). Negatif: 不想 + kata kerja = tidak ingin (netral, sopan). 不要 + kata kerja = jangan / tidak usah (larangan atau penolakan tegas), jadi bukan padanan halus “tidak mau”. Kata kerja bantu tidak berubah menurut subjek dan tidak butuh kata “untuk”.',
        [(S('我 想 吃 饺子 。'), '{我:Aku} {想:ingin} {吃:makan} {饺子:pangsit}.'), (S('我 要 喝 茶 。'), '{我:Aku} {要:mau} {喝:minum} {茶:teh}.'), (S('我 不|bù 想 吃 面包 。'), '{我:Aku} {不:tidak} {想:ingin} {吃:makan} {面包:roti}.'), (S('不要 喝 ！'), '{不要:Jangan} {喝:minum}!')],
        'Formal: ' + S('您 想 喝 什么 ？').glyph() + ' (Nín xiǎng hē shén me?) Sehari-hari: ' + S('你 要 喝 什么 ？').glyph() + ' (Nǐ yào hē shén me?) 想 terdengar lebih halus; 要 lebih langsung. Hati-hati: 想 + benda (tanpa kata kerja) berarti “rindu”: ' + S('我 想 妈妈 。').glyph() + ' (Wǒ xiǎng mā ma.) = Aku rindu ibu.')
    a2 = art([S('你 想 吃 什么 ？')],
        'Pola pendukung 1: kata tanya 什么 (apa) ditaruh di tempat jawabannya, tidak dipindah ke depan kalimat (beda dengan “Apa yang ingin kamu makan?”). 什么 + benda = benda apa (什么菜 = lauk apa). Jawabannya mengganti 什么 dengan bendanya. Tidak perlu 吗 karena 什么 sudah kata tanya.',
        [(S('你 想 喝 什么 ？'), '{你:Kamu} {想:ingin} {喝:minum} {什么:apa}?'), (S('你 想 吃 什么 菜 ？'), '{你:Kamu} {想:ingin} {吃:makan} {什么:apa} {菜:lauk}?'), (S('我 想 喝 牛奶 。'), '{我:Aku} {想:ingin} {喝:minum} {牛奶:susu}.')],
        'Formal: ' + S('请问 ， 您 想 吃 什么 ？').glyph() + ' (Qǐng wèn, nín xiǎng chī shén me?) Sehari-hari: ' + S('吃 什么 ？').glyph() + ' (Chī shén me?). Salah umum: 什么你想吃 dan 你想吃什么吗 (吗 tidak dipakai bersama 什么).')
    a3 = art([S('我们 吃 饺子 吧'), S('我 也 想 喝 茶')],
        'Pola pendukung 2. 吧 di akhir kalimat = ajakan atau saran (“ayo …”, “bagaimana kalau …”), sering bersama 我们. Nada kalimat jadi lembut, bukan perintah keras. 也 = juga, ditaruh SEBELUM kata kerja bantu atau kata kerja (我也想喝茶), bukan di akhir kalimat dan bukan sesudah kata kerja.',
        [(S('我们 去 饭店 吧 。'), '{我们:Kita} {去:pergi} ke {饭店:restoran} yuk.'), (S('喝 茶 吧 。'), '{喝:Minum} {茶:teh} yuk.'), (S('我 也 想 喝 茶 。'), '{我:Aku} {也:juga} {想:ingin} {喝:minum} {茶:teh}.')],
        'Formal: ' + S('请 吃 饭 。').glyph() + ' (Qǐng chī fàn.) = Silakan makan. Sehari-hari: ' + S('吃 饭 吧 。').glyph() + ' (Chī fàn ba.) = Makan yuk. Salah umum: 我想也喝茶 (urutan salah, seharusnya 我也想喝茶).')
    return ('<h3 lang="id">Pola utama: 想 / 要 + kata kerja (makanan dan minuman)</h3><p class="instr" lang="id">Tema sama dengan Listening 13 dan Vocab 12 hari ini. Butir resmi HSK 1 (silabus 2025): 能愿动词 想、要; 疑问代词 什么; 语气助词 吧; 范围/关联副词 也 (acuan krmanik/HSK-3.0 “HSK Grammar/HSK 1.txt”). Beda dengan bahasa Indonesia: kata kerja bantu langsung di depan kata kerja utama, kata tanya tidak pindah tempat, dan 也 ada di depan kata kerja.</p>'
            '<div class="exs" style="gap:12px">' + a1 + a2 + a3 + '</div>')


def mcq_g():
    qs = []
    def add(q, opts, ans, why, tip): qs.append(dict(q=q, opts=opts, ans=ans, why=[kw(w) for w in why], tip=tip))
    o = [S('我 吃 想 饺子 。'), S('我 想 吃 饺子 。'), S('想 我 吃 饺子 。'), S('我 想 饺子 吃 。')]
    add('Kalimat yang benar untuk “Aku ingin makan pangsit.” adalah …', [x.glyph() for x in o], 1,
        ['Urutan salah: 想 harus di depan kata kerja utama 吃, bukan sesudahnya. ' + ex(S('我 想 吃 饺子 。'), '{我:Aku} {想:ingin} {吃:makan} {饺子:pangsit}.'),
         'Benar. Subjek + {想:想} + kata kerja {吃:吃} + benda. ' + ex(S('我 想 吃 饺子 。'), '{我:Aku} {想:ingin} {吃:makan} {饺子:pangsit}.'),
         'Subjek harus di depan: 我想…, bukan 想我…. ' + ex(S('我 想 喝 茶 。'), '{我:Aku} {想:ingin} {喝:minum} {茶:teh}.'),
         'Benda harus sesudah kata kerja (吃饺子), bukan sebelumnya. ' + ex(S('我 想 吃 面包 。'), '{我:Aku} {想:ingin} {吃:makan} {面包:roti}.')],
        'Susunan tetap: Subjek + 想/要 + Kata kerja + Benda.')
    o = [S('不|bù 想 吃 ！'), S('不|bù 吃 ！'), S('不要 吃 ！'), S('没 吃 ！')]
    add('Ibu melarang adik: “Jangan makan!” Mana yang tepat?', [x.glyph() for x in o], 2,
        ['不想吃 = tidak ingin makan (pernyataan keinginan), bukan larangan. ' + ex(S('我 不|bù 想 吃 。'), '{我:Aku} {不:tidak} {想:ingin} {吃:makan}.'),
         '不吃 = tidak makan (kebiasaan atau keputusan sendiri), bukan larangan kepada orang lain. ' + ex(S('我 不|bù 吃 面包 。'), '{我:Aku} {不:tidak} {吃:makan} {面包:roti}.'),
         'Benar. {不要:不要} + kata kerja = jangan (larangan). ' + ex(S('不要 喝 ！'), '{不要:Jangan} {喝:minum}!'),
         '没吃 = tidak/belum makan (peristiwa lampau), bukan larangan. ' + ex(S('我 没有 吃 饭 。'), '{我:Aku} {没有:belum} {吃:makan} {饭:(nasi)}.')],
        '不想 = tidak ingin; 不要 = jangan; 不 = tidak (kebiasaan); 没 = tidak/belum (lampau).')
    o = [S('我 想 不|bù 喝 茶 。'), S('我 没 想 喝 茶 。'), S('我 不|bù 喝 想 茶 。'), S('我 不|bù 想 喝 茶 。')]
    add('“Aku tidak ingin minum teh.” dalam bahasa Mandarin adalah …', [x.glyph() for x in o], 3,
        ['不 harus di depan 想, bukan di depan kata kerja utama. ' + ex(S('我 不|bù 想 吃 。'), '{我:Aku} {不:tidak} {想:ingin} {吃:makan}.'),
         '没 menegasikan peristiwa lampau atau 有, bukan keinginan. ' + ex(S('我 没有 茶 。'), '{我:Aku} {没有:tidak punya} {茶:teh}.'),
         'Urutan kata kerja salah: 想 harus di depan 喝. ' + ex(S('我 想 喝 茶 。'), '{我:Aku} {想:ingin} {喝:minum} {茶:teh}.'),
         'Benar. {不:不} + {想:想} + kata kerja = tidak ingin. ' + ex(S('我 不|bù 想 喝 牛奶 。'), '{我:Aku} {不:tidak} {想:ingin} {喝:minum} {牛奶:susu}.')],
        '不 selalu di depan kata kerja bantu: 不想, 不要.')
    o = [S('什么 你 想 喝 ？'), S('你 想 喝 什么 ？'), S('你 想 什么 喝 ？'), S('你 什么 想 喝 ？')]
    add('“Kamu ingin minum apa?” dalam bahasa Mandarin adalah …', [x.glyph() for x in o], 1,
        ['什么 tidak dipindah ke depan; ia ada di tempat jawabannya. ' + ex(S('你 想 吃 什么 ？'), '{你:Kamu} {想:ingin} {吃:makan} {什么:apa}?'),
         'Benar. {什么:什么} ada sesudah kata kerja, di tempat benda yang dijawab. ' + ex(S('你 想 喝 什么 ？'), '{你:Kamu} {想:ingin} {喝:minum} {什么:apa}?'),
         '什么 harus sesudah 喝, bukan sebelumnya. ' + ex(S('你 喝 什么 ？'), '{你:Kamu} {喝:minum} {什么:apa}?'),
         '什么 tidak boleh diletakkan di antara subjek dan 想. ' + ex(S('你 想 吃 什么 ？'), '{你:Kamu} {想:ingin} {吃:makan} {什么:apa}?')],
        'Tanya benda: kata kerja + 什么 (吃什么, 喝什么).')
    o = [S('我们 吃 饺子 吗 ？'), S('我们 吃 饺子 呢 ？'), S('我们 吃 饺子 吧 。'), S('我们 吃 吧 饺子 。')]
    add('“Ayo kita makan pangsit!” dalam bahasa Mandarin adalah …', [x.glyph() for x in o], 2,
        ['吗 membuat pertanyaan ya/tidak (“apakah kita makan pangsit?”), bukan ajakan. ' + ex(S('你 喝 茶 吗 ？'), '{你:Kamu} {喝:minum} {茶:teh}?'),
         '呢 dipakai untuk balik bertanya (“kalau kamu?”), bukan mengajak. ' + ex(S('我 喝 茶 ， 你 呢 ？'), '{我:Aku} {喝:minum} {茶:teh}, kamu bagaimana?'),
         'Benar. 吧 di akhir kalimat = ajakan. ' + ex(S('我们 吃 饺子 吧 。'), '{我们:Kita} {吃:makan} {饺子:pangsit} yuk.'),
         'Urutan salah: 吧 selalu di akhir kalimat. ' + ex(S('喝 茶 吧 。'), '{喝:Minum} {茶:teh} yuk.')],
        'Akhir kalimat: 吗 = tanya ya/tidak, 吧 = ajakan, 呢 = balik bertanya.')
    o = [S('我 想 也 喝 茶 。'), S('我 也 想 喝 茶 。'), S('也 我 想 喝 茶 。'), S('我 想 喝 也 茶 。')]
    add('“Aku juga ingin minum teh.” dalam bahasa Mandarin adalah …', [x.glyph() for x in o], 1,
        ['也 harus di depan 想, bukan sesudahnya. ' + ex(S('我 也 想 吃 。'), '{我:Aku} {也:juga} {想:ingin} {吃:makan}.'),
         'Benar. Subjek + {也:也} + 想 + kata kerja. ' + ex(S('我 也 想 喝 茶 。'), '{我:Aku} {也:juga} {想:ingin} {喝:minum} {茶:teh}.'),
         '也 tidak boleh di depan subjek. ' + ex(S('他 也 喝 茶 。'), '{他:Dia} {也:juga} {喝:minum} {茶:teh}.'),
         '也 tidak boleh di antara kata kerja dan bendanya. ' + ex(S('我 也 想 吃 饺子 。'), '{我:Aku} {也:juga} {想:ingin} {吃:makan} {饺子:pangsit}.')],
        '也 selalu sebelum kata kerja: 我也吃, 我也想吃.')
    o = [S('谢谢 ！'), S('很 好吃 。'), S('我 想 吃 面包 。'), S('我 吃 了 。')]
    add('Jawaban yang tepat untuk 你想吃什么？ adalah …', [x.glyph() for x in o], 2,
        ['谢谢 (terima kasih) tidak menjawab pertanyaan tentang makanan. ' + ex(S('谢谢 你 。'), '{谢谢:Terima kasih} {你:kamu}.'),
         '很好吃 = sangat enak; itu komentar, bukan jawaban “mau makan apa”. ' + ex(S('饺子 很 好吃 。'), '{饺子:Pangsit} {很:sangat} {好吃:enak}.'),
         'Benar. Ganti 什么 dengan bendanya: 我想吃面包. ' + ex(S('我 想 吃 面包 。'), '{我:Aku} {想:ingin} {吃:makan} {面包:roti}.'),
         '我吃了 = aku sudah makan; itu menjawab “sudah makan?”, bukan “ingin apa”. ' + ex(S('我 吃 饭 了 。'), 'Aku sudah makan.')],
        'Jawab pertanyaan 什么 dengan benda: 吃什么？ → 吃面包。')
    o = [S('我 想 两 个 饺子 。'), S('两 个 饺子 我 要 。'), S('我 要 两 个 饺子 。'), S('我 不要 两 个 饺子 吧 。')]
    add('Di restoran kamu memutuskan memesan dua pangsit. Kalimat yang paling tepat adalah …', [x.glyph() for x in o], 2,
        ['想 + benda (tanpa kata kerja) cenderung berarti “rindu/memikirkan”, bukan memesan. ' + ex(S('我 想 妈妈 。'), '{我:Aku} {想:rindu} {妈妈:ibu}.'),
         'Urutan salah: subjek + 要 + jumlah + benda. ' + ex(S('我 要 两 个 鸡蛋 。'), '{我:Aku} {要:mau} {两:dua} {个:butir} {鸡蛋:telur}.'),
         'Benar. {要:要} + jumlah + penggolong + benda dipakai untuk memesan. ' + ex(S('我 要 两 个 饺子 。'), '{我:Aku} {要:mau} {两:dua} {个:buah} {饺子:pangsit}.'),
         '不要 = jangan/tidak mau (menolak), berlawanan dengan memesan. ' + ex(S('不要 喝 ！'), '{不要:Jangan} {喝:minum}!')],
        '要 + jumlah + 个 + benda = memesan; 想 + kata kerja = ingin melakukan.')
    o = [S('您 想 喝 什么 ？'), S('你 喝 什么 。'), S('什么 喝 您 ？'), S('我 想 喝 什么 ？')]
    add('Kalimat yang sopan untuk menawari tamu minuman adalah …', [x.glyph() for x in o], 0,
        ['Benar. {您:您} (Anda, hormat) + 想 membuat tawaran sopan. ' + ex(S('您 想 喝 什么 ？'), '{您:Anda} {想:ingin} {喝:minum} {什么:apa}?'),
         '你喝什么 untuk teman, dan akhiran 。 salah untuk pertanyaan; seharusnya ？. ' + ex(S('你 喝 什么 ？'), '{你:Kamu} {喝:minum} {什么:apa}?'),
         'Urutan salah: 什么 tidak di depan. ' + ex(S('您 想 吃 什么 ？'), '{您:Anda} {想:ingin} {吃:makan} {什么:apa}?'),
         '我想喝什么？ = “apa yang kuingin minum?” (menanyakan diri sendiri), bukan menawari tamu. ' + ex(S('你 想 喝 什么 ？'), '{你:Kamu} {想:ingin} {喝:minum} {什么:apa}?')],
        'Menawari: 您想…？ untuk yang dihormati; 你想…？ untuk teman.')
    return dict(t='mcq', title='Pilihan ganda: 想 / 要, 什么, 吧, 也', instr='Pilih satu jawaban. Pembahasan muncul setelah menjawab.', qs=qs)


def fill_g():
    qs = []
    def add(q, ans, show, e, tip): qs.append(dict(q=q, ans=ans, show=show, e=kw(e), hint='tanpa nada', tip=tip))
    add('我___喝茶。 (ingin; hanzi atau pinyin)', ['xiang', '想'], 'xiǎng (想)', 'Kata kerja bantu {想:想} + kata kerja. ' + ex(S('我 想 喝 茶 。'), '{我:Aku} {想:ingin} {喝:minum} {茶:teh}.'), '想 + kata kerja = ingin.')
    add('你想吃___？ (apa; hanzi atau pinyin tanpa spasi)', ['shenme', '什么'], 'shén me (什么)', 'Kata tanya {什么:什么} ada di tempat jawabannya. ' + ex(S('你 想 吃 什么 ？'), '{你:Kamu} {想:ingin} {吃:makan} {什么:apa}?'), '什么 tidak dipindah ke depan.')
    add('我们吃饺子___！ (partikel ajakan; hanzi atau pinyin)', ['ba', '吧'], 'ba (吧)', '吧 di akhir kalimat = ajakan. ' + ex(S('我们 吃 饺子 吧 。'), '{我们:Kita} {吃:makan} {饺子:pangsit} yuk.'), '吗 = tanya, 吧 = ajak, 呢 = balik bertanya.')
    add('妈妈说：“___喝！” (jangan; hanzi atau pinyin tanpa spasi)', ['buyao', '不要'], 'bú yào (不要)', '{不要:不要} + kata kerja = jangan. ' + ex(S('不要 吃 ！'), '{不要:Jangan} {吃:makan}!'), '不想 = tidak ingin; 不要 = jangan.')
    add('我___想喝牛奶。 (juga; hanzi atau pinyin)', ['ye', '也'], 'yě (也)', '{也:也} di depan 想: 我也想…. ' + ex(S('我 也 想 喝 牛奶 。'), '{我:Aku} {也:juga} {想:ingin} {喝:minum} {牛奶:susu}.'), '也 selalu sebelum kata kerja.')
    return dict(t='fill', title='Isian', instr='Ketik jawaban lalu tekan Periksa. Pinyin tanpa nada diterima.', qs=qs)


def writing():
    m = S('你好 ！ 我 想 吃 饺子 ， 你 想 吃 什么 ？ 我们 去 饭店 吧 。 我 也 想 喝 茶 。 饭店 的 饺子 很 好吃 ！')
    tr = '{你好:Halo}! {我:Aku} {想:ingin} {吃:makan} {饺子:pangsit}, {你:kamu} {想:ingin} {吃:makan} {什么:apa}? {我们:Kita} {去:pergi} ke {饭店:restoran} yuk. {我:Aku} {也:juga} {想:ingin} {喝:minum} {茶:teh}. Pangsit {饭店:restoran} {很:sangat} {好吃:enak}!'
    prompt = ('Kamu mengajak temanmu makan di restoran. Tulis 3 sampai 6 kalimat sederhana: (1) sapa temanmu, (2) bilang apa yang ingin kamu makan atau minum dengan 我想 / 我要 + kata kerja, (3) tanya temanmu dengan 你想吃什么？, (4) ajak dia dengan 吧 (mis. 我们去饭店吧), dan (5) akhiri dengan tanda baca (。！？). Boleh memakai 也 dan 好吃. Pakai hanzi, bukan huruf latin.')
    copy = ('Tingkat: HSK 1 (Mandarin, Fase 1)\nKelas: Grammar+Writing 12, Senin 7 Desember 2026\nSoal: ' + prompt + '\n\nJawaban saya:\n{{ANSWER}}\n\n'
            'Tolong koreksi jawaban saya: tunjukkan setiap kesalahan beserta alasannya, tuliskan versi perbaikannya (hanzi plus pinyin), beri skor per kriteria (isi, pola, kosakata, hanzi dan tanda baca), dan beri 3 catatan prioritas untuk latihan berikutnya.')
    return dict(t='writing', title='Writing: mengajak teman makan', level='HSK 1: 3 sampai 6 kalimat sederhana', prompt=prompt, placeholder='Contoh awal: 你好！我想吃……',
        checks=[dict(label='3 sampai 6 kalimat', kind='sent', min=3, max=6),
                dict(label='Memakai 想 atau 要 + 吃/喝', kind='re', re='(想|要)(吃|喝)'),
                dict(label='Bertanya dengan 什么', kind='re', re='什么'),
                dict(label='Mengajak dengan 吧', kind='re', re='吧'),
                dict(label='Ada 也 atau 好吃', kind='re', re='也|好吃'),
                dict(label='Berakhir dengan tanda baca (。！？)', kind='end')],
        model=m.glyph() + '<br><span class="ir" lang="id">' + m.tr(tr) + '</span><br><span class="ir">' + m.py + '</span>',
        rubric=['Isi (2 poin): menyapa, menyebut yang ingin dimakan atau diminum, bertanya pada teman, dan mengajak.',
                'Pola (2 poin): 想/要 + kata kerja (urutan benar); 什么 di tempat jawaban; 吧 di akhir kalimat ajakan; 也 sebelum kata kerja bantu; 不想 (bukan 想不) untuk menolak.',
                'Kosakata (1 poin): memakai kata dari kelas hari ini (吃, 喝, 饭店, 饺子, 面包, 茶, 牛奶, 好吃, 想, 要).'],
        copy=copy)


def build():
    data = {'tabs': [{'id': 'pola', 'label': '1 · Pola', 'blocks': [{'t': 'html', 'html': pola()}]},
                     {'id': 'latihan', 'label': '2 · Latihan', 'blocks': [mcq_g(), fill_g()]},
                     {'id': 'writing', 'label': '3 · Writing', 'blocks': [writing()]}]}
    shell = ROOT + '/grammar-writing-8/2026-12/grammar-writing-8_kamis_3_12_2026.html'
    sub = 'Fase 1, Senin 7 Desember 2026. Pola utama 想 / 要 + kata kerja; pola pendukung 什么 (kata tanya), 吧 (ajakan), dan 也 (juga); tema makanan dan minuman sama dengan Listening 13. Latihan lalu tugas Writing.'
    how = ['Baca tab Pola dulu. Ada bentuk Formal dan Sehari-hari.', 'Kerjakan Latihan (pilihan ganda dan isian). Jawaban salah dibahas lengkap.', 'Tulis di tab Writing, cek mandiri, lalu salin untuk dikoreksi Claude di Project khusus.']
    footer = ('Sumber/acuan: silabus HSK 3.0 (2025), butir grammar HSK 1 (repo krmanik/HSK-3.0, “HSK Grammar/HSK 1.txt”): 能愿动词 想、要; 疑问代词 什么; 语气助词 吧; 副词 也, 不要; '
              'ide pembahasan dari daftar topik Mandarin Bean (想 vs 要, 吗/呢/吧, 不 vs 没). Kata yang dipakai hanya dari kosakata HSK 1, Vocab 12, dan kelas sebelumnya. Kelas dibuat dengan bantuan Claude.')
    shell_data_page(shell, OUT, 'Grammar+Writing 12 · Mandarin HSK 1 · 想 / 要 + Kata Kerja', 'Grammar+Writing 12: Mandarin HSK 1 · 想 / 要 + Kata Kerja', sub, how, footer, data)
    print('ok', OUT)


if __name__ == '__main__':
    os.makedirs(os.path.dirname(OUT), exist_ok=True); build()
