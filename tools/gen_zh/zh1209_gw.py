import sys, os, re, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zhlib
from zhlib import *
import zh1209_s
from zh1209_s import S, disp
ROOT = '/home/claude/vocab-1'
OUT = ROOT + '/grammar-writing-16/2026-12/grammar-writing-16_rabu_9_12_2026.html'
zhlib.LEX.update({'哪': 'nǎ', '也': 'yě', '这儿': 'zhè r', '你好': 'nǐ hǎo', '三': 'sān', '睡觉': 'shuì jiào', '玩': 'wán'})
H1 = json.load(open('/tmp/hskz/r/New HSK (2025)/hsk_all_words.json'))['hsk1']


def fs(s): return s.glyph() + ' (' + s.py + ')'


def art(heads, mean, exs, note):
    e = ''.join('<div class="exl"><div class="zhq">%s</div><div class="gloss" lang="id">%s</div></div>' % (s.glyph(), s.tr(t)) for s, t in exs)
    return '<article class="gp"><h4 class="gph">%s</h4><p class="mean" lang="id">%s</p><div class="exs">%s</div><p class="note" lang="id">%s</p></article>' % (head_glyphs(heads), mean, e, note)


def pola():
    a1 = art([S('今天 太 冷 了'), S('我 有点儿 冷')],
        'Pola utama 1: penguat derajat + kata sifat. Susunan: Subjek + penguat + kata sifat. Kata sifat langsung menjadi predikat, tanpa 是 (今天是冷 salah). Penguat: 很 = sangat (netral); 非常 = sangat sekali (lebih formal); 太 + sifat + 了 = terlalu / … sekali (sering berupa keluhan atau seruan); 真 + sifat = sungguh (kesan spontan); 有点儿 + sifat = agak (biasanya hal yang kurang enak: 有点儿冷, 有点儿贵). Tanpa penguat, kata sifat terdengar seperti perbandingan, jadi biasanya diberi 很. Butir resmi HSK 1 (silabus 2025): 程度副词 非常、很、太、真、有(一)点儿. 一点儿 beda: dipakai SESUDAH sifat (便宜一点儿 = lebih murah sedikit).',
        [(S('今天 很 冷 。'), '{今天:Hari ini} sangat {冷:dingin}.'), (S('今天 太 热 了 。'), '{今天:Hari ini} {太:terlalu} {热:panas}.'),
         (S('这 件 衣服 真 好看 ！'), '{这:Baju} {件:buah} {衣服:ini} {真:sungguh} {好看:bagus}!'.replace('{这:Baju} {件:buah} {衣服:ini}', '{这:Ini} {件:buah} {衣服:baju}')),
         (S('我 有点儿 冷 。'), '{我:Aku} {有点儿:agak} {冷:dingin}.'), (S('便宜 一点儿 吧 。'), '{便宜:Murah} {一点儿:sedikit} dong.')],
        'Formal: ' + fs(S('今天 天气 非常 冷 。')) + ' = Cuaca hari ini sangat dingin. Sehari-hari: ' + fs(S('今天 太 冷 了 ！')) + ' = Dingin banget! Salah umum: 今天是很冷 (jangan pakai 是 sebelum sifat), 我一点儿冷 (yang benar 我有点儿冷), dan 太冷 tanpa 了 (biasanya 太冷了).')
    a2 = art([S('天气 怎么样 ？'), S('这 件 衣服 怎么样 ？')],
        'Pola utama 2: 怎么样 menanyakan keadaan. Susunan: topik + 怎么样？ Kata tanya ini ditaruh di akhir kalimat dan tidak memakai 吗. Jawabannya kata sifat dengan penguat: 天气怎么样？ → 很好 / 有点儿冷. Bedakan 什么 (apa, menanyakan benda: 你穿什么？) dengan 怎么样 (bagaimana, menanyakan keadaan atau penilaian: 这件衣服怎么样？). Butir resmi HSK 1: 疑问代词 怎么样.',
        [(S('今天 天气 怎么样 ？'), '{今天:Hari ini} {天气:cuaca} {怎么样:bagaimana}?'), (S('这 件 衣服 怎么样 ？'), '{这:Baju} {件:buah} {衣服:ini} {怎么样:bagaimana}?'.replace('{这:Baju} {件:buah} {衣服:ini}', '{这:Ini} {件:buah} {衣服:baju}')),
         (S('你 觉得 怎么样 ？'), '{你:Kamu} {觉得:pikir} {怎么样:bagaimana}?'), (S('很 好看 。'), 'Sangat {好看:bagus}.')],
        'Formal: ' + fs(S('请问 ， 今天 的 天气 怎么样 ？')) + ' = Permisi, bagaimana cuaca hari ini? Sehari-hari: ' + fs(S('今天 天气 怎么样 ？')) + ' Salah umum: 天气怎么样吗 (jangan tambah 吗) dan 今天怎么样天气 (怎么样 di akhir).')
    a3 = art([S('穿 一 件 衣服'), S('三 件 衣服')],
        'Pola pendukung: 穿 dan penggolong 件. 穿 + pakaian = memakai pakaian. Pakaian dihitung dengan penggolong 件 (butir HSK 1: 专用名量词 件), ditaruh sesudah angka dan sebelum bendanya: 一件衣服, 三件衣服. Jangan memakai 个 untuk pakaian. 一 sebelum 件 (nada 4) dibaca yí. Menanyakan “yang mana”: 哪 + 件 (哪件？).',
        [(S('我 买 一|yí 件 衣服 。'), '{我:Aku} membeli satu {件:buah} {衣服:baju}.'.replace('{我:Aku} membeli satu {件:buah} {衣服:baju}', '{我:Aku} membeli satu {件:buah} {衣服:baju}')), (S('我 穿 了 三 件 衣服 。'), '{我:Aku} {穿:memakai} tiga {件:buah} {衣服:baju}.'),
         (S('你 穿 哪 件 ？'), '{你:Kamu} {穿:memakai} yang mana?'.replace('{你:Kamu} {穿:memakai} yang mana?', '{你:Kamu} {穿:memakai} {件:yang} mana?'))],
        'Formal: ' + fs(S('请问 ， 您 想 穿 哪 件 ？')) + ' = Permisi, Anda ingin memakai yang mana? Sehari-hari: ' + fs(S('你 穿 哪 件 ？')) + ' Salah umum: 一个衣服 (pakai 件) dan 我穿一件在衣服 (urutan salah; yang benar 我穿一件衣服).')
    a4 = art([S('下雨 了'), S('不 冷 了')],
        'Pola pendukung: 了 di akhir kalimat = keadaan baru. 下雨了 = (sekarang) hujan turun; 太热了 = sudah terlalu panas; 不冷了 = tidak dingin lagi. Butir resmi HSK 1: 语气助词 了. Negatif keadaan baru: 不 + … + 了 (不下雨了 = tidak hujan lagi); 没 + kata kerja = tidak/belum (没下雨 = tidak turun hujan).',
        [(S('外边 下雨 了 。'), '{外边:Di luar} {下雨:turun hujan}.'), (S('我 穿 新 衣服 ， 不 冷 了 。'), '{我:Aku} {穿:memakai} {新:baru} {衣服:baju}, tidak {冷:kedinginan} lagi.'),
         (S('不 下雨 了 。'), 'Tidak {下雨:hujan} lagi.'), (S('昨天 没 下雨 。'), 'Kemarin tidak {下雨:turun hujan}.')],
        'Formal: ' + fs(S('外边 下雨 了 。')) + ' (pernyataan). Sehari-hari: ' + fs(S('下雨 了 ！')) + ' (seruan). Salah umum: 我不冷 (tidak dingin, biasa) vs 我不冷了 (sudah tidak dingin lagi): 了 mengubah makna menjadi “sudah berubah”.')
    return ('<h3 lang="id">Pola utama: penguat + sifat, 怎么样; pola pendukung: 件 dan 穿, 了</h3><p class="instr" lang="id">Tema sama dengan Listening 17 dan Vocab 16 hari ini: cuaca dan pakaian. Butir resmi HSK 1 (silabus 2025, acuan krmanik/HSK-3.0 “HSK Grammar/HSK 1.txt”): 程度副词 非常、很、太、真、有(一)点儿; 疑问代词 怎么样; 专用名量词 件; 语气助词 了. Beda dengan bahasa Indonesia: kata sifat langsung menjadi predikat (tanpa “adalah”), 怎么样 ditaruh di akhir tanpa 吗, dan pakaian dihitung dengan penggolong 件.</p>'
            '<div class="exs" style="gap:12px">' + a1 + a2 + a3 + a4 + '</div>')


def mcq_g():
    qs = []
    def add(q, opts, ans, why, tip): qs.append(dict(q=q, opts=opts, ans=ans, why=[kw(w) for w in why], tip=tip))
    o = [S('今天 太 冷 了 ！'), S('今天 是 冷 。'), S('今天 太 冷 。'), S('今天 冷 很 。')]
    add('“Hari ini dingin sekali!” dalam bahasa Mandarin adalah …', [x.glyph() for x in o], 0,
        ['Benar. {太:太} + sifat + 了 = terlalu / … sekali. ' + ex(S('今天 太 冷 了 ！'), '{今天:Hari ini} {太:terlalu} {冷:dingin}!'),
         'Jangan memakai 是 sebelum kata sifat. ' + ex(S('今天 很 冷 。'), '{今天:Hari ini} sangat {冷:dingin}.'),
         '太 + sifat biasanya diakhiri 了; tanpa 了 terdengar belum selesai. ' + ex(S('今天 太 热 了 。'), '{今天:Hari ini} {太:terlalu} {热:panas}.'),
         'Urutan salah: penguat ditaruh SEBELUM sifat. ' + ex(S('今天 很 冷 。'), '{今天:Hari ini} sangat {冷:dingin}.')],
        'Pola: 太 + sifat + 了. Contoh lain: 太贵了, 太好了.')
    o = [S('我 有点儿 冷 。'), S('我 一点儿 冷 。'), S('我 冷 有点儿 。'), S('我 是 有点儿 冷 。')]
    add('“Aku agak kedinginan.” dalam bahasa Mandarin adalah …', [x.glyph() for x in o], 0,
        ['Benar. {有点儿:有点儿} ditaruh di depan sifat. ' + ex(S('我 有点儿 冷 。'), '{我:Aku} {有点儿:agak} {冷:dingin}.'),
         '一点儿 dipakai SESUDAH sifat (冷一点儿 = lebih dingin sedikit), bukan di depannya. ' + ex(S('便宜 一点儿 吧 。'), '{便宜:Murah} {一点儿:sedikit} dong.'),
         '有点儿 harus di depan sifat, bukan di belakang. ' + ex(S('今天 有点儿 冷 。'), '{今天:Hari ini} {有点儿:agak} {冷:dingin}.'),
         '是 tidak dipakai sebelum sifat. ' + ex(S('我 有点儿 热 。'), '{我:Aku} {有点儿:agak} {热:kepanasan}.')],
        '有点儿 + sifat (di depan) = agak …; sifat + 一点儿 (di belakang) = lebih … sedikit.')
    o = [S('今天 天气 怎么样 ？'), S('今天 天气 怎么样 吗 ？'), S('今天 怎么样 天气 ？'), S('今天 天气 什么 ？')]
    add('“Cuaca hari ini bagaimana?” dalam bahasa Mandarin adalah …', [x.glyph() for x in o], 0,
        ['Benar. Topik + {怎么样:怎么样}？ di akhir kalimat. ' + ex(S('今天 天气 怎么样 ？'), '{今天:Hari ini} {天气:cuaca} {怎么样:bagaimana}?'),
         'Kata tanya 怎么样 sudah membuat kalimat bertanya; 吗 tidak ditambahkan. ' + ex(S('这 件 衣服 怎么样 ？'), '{这:Ini} {件:buah} {衣服:baju} {怎么样:bagaimana}?'),
         '怎么样 harus di akhir, sesudah topiknya. ' + ex(S('明天 天气 怎么样 ？'), '{明天:Besok} {天气:cuaca} {怎么样:bagaimana}?'),
         '什么 (apa) menanyakan benda, bukan keadaan. ' + ex(S('你 穿 什么 ？'), '{你:Kamu} {穿:memakai} {什么:apa}?')],
        'Keadaan / penilaian → 怎么样; benda → 什么.')
    o = [S('这 件 衣服 真 好看 ！'), S('这 件 衣服 是 好看 。'), S('这 衣服 件 真 好看 ！'), S('这 件 衣服 好看 真 ！')]
    add('“Baju ini bagus sekali!” dalam bahasa Mandarin adalah …', [x.glyph() for x in o], 0,
        ['Benar. Topik + {真:真} + sifat. ' + ex(S('这 件 衣服 真 好看 ！'), '{这:Ini} {件:buah} {衣服:baju} {真:sungguh} {好看:bagus}!'),
         '是 tidak dipakai sebelum sifat. ' + ex(S('这 件 衣服 很 好看 。'), '{这:Ini} {件:buah} {衣服:baju} sangat {好看:bagus}.'),
         'Urutan 这 + 件 + 衣服 (penunjuk, penggolong, benda) tidak boleh dibalik. ' + ex(S('我 买 这 件 衣服 。'), '{我:Aku} membeli {这:baju} {件:ini}.'.replace('{这:baju} {件:ini}', '{这:baju ini}')),
         'Penguat 真 ditaruh sebelum sifat. ' + ex(S('今天 天气 真 好 。'), '{今天:Hari ini} {天气:cuaca} {真:sungguh} baik.')],
        'Susunan: penunjuk + penggolong + benda: 这件衣服.')
    o = [S('我 穿 了 三 件 衣服 。'), S('我 穿 了 三 个 衣服 。'), S('我 三 件 穿 衣服 。'), S('我 穿 衣服 了 三 件 。')]
    add('“Aku memakai tiga baju.” dalam bahasa Mandarin adalah …', [x.glyph() for x in o], 0,
        ['Benar. 穿 + 了 + angka + {件:件} + 衣服. ' + ex(S('我 穿 了 三 件 衣服 。'), '{我:Aku} {穿:memakai} tiga {件:buah} {衣服:baju}.'),
         '个 adalah penggolong umum; untuk pakaian dipakai 件. ' + ex(S('我 买 一|yí 件 衣服 。'), '{我:Aku} membeli satu {件:buah} {衣服:baju}.'),
         'Kata kerja 穿 harus di depan angka dan bendanya. ' + ex(S('我 穿 新 衣服 。'), '{我:Aku} {穿:memakai} {新:baru} {衣服:baju}.'),
         'Angka + penggolong harus berdekatan dengan bendanya. ' + ex(S('我 买 一|yí 件 衣服 。'), '{我:Aku} membeli satu {件:buah} {衣服:baju}.')],
        'Rumus: 穿 + 了 + angka + 件 + 衣服.')
    o = [S('很 好看 。'), S('在 家 里 。'), S('三 件 。'), S('是 我 的 。')]
    add('Teman bertanya 这 件 衣服 怎么样？ (Baju ini bagaimana?). Jawaban yang paling tepat adalah …', [x.glyph() for x in o], 0,
        ['Benar. 怎么样 menanyakan penilaian, jadi dijawab dengan sifat: {好看:好看}. ' + ex(S('这 件 衣服 很 好看 。'), '{这:Ini} {件:buah} {衣服:baju} sangat {好看:bagus}.'),
         '在家里 (di rumah) menjawab pertanyaan tempat, bukan penilaian. ' + ex(S('妈妈 在 家 里 。'), 'Ibu ada di dalam rumah.'),
         '三件 (tiga buah) menjawab pertanyaan jumlah (几件？). ' + ex(S('我 穿 了 三 件 衣服 。'), '{我:Aku} {穿:memakai} tiga {件:buah} {衣服:baju}.'),
         '是我的 (itu milikku) menjawab pertanyaan kepemilikan. ' + ex(S('这 是 我 的 新 衣服 。'), 'Ini {衣服:baju} {新:baru} milikku.')],
        'Cocokkan jenis jawaban dengan kata tanya: 怎么样 → sifat; 几 → angka; 哪儿 → tempat.')
    o = [S('不 下雨 了 。'), S('没 下雨 。'), S('不 下雨 。'), S('下雨 了 。')]
    add('“Hujan sudah berhenti (sekarang tidak hujan lagi).” dalam bahasa Mandarin adalah …', [x.glyph() for x in o], 0,
        ['Benar. 不 + … + {了:了} = tidak … lagi (keadaan berubah). ' + ex(S('我 不 冷 了 。'), '{我:Aku} tidak {冷:kedinginan} lagi.'),
         '没下雨 = tidak (turun) hujan pada waktu tertentu di masa lalu; tidak mengandung makna “sudah berhenti”. ' + ex(S('昨天 没 下雨 。'), '{昨天:Kemarin} tidak {下雨:turun hujan}.'),
         '不下雨 = tidak hujan (kebiasaan atau pernyataan umum), tanpa makna perubahan. ' + ex(S('今天 不 下雨 。'), '{今天:Hari ini} tidak {下雨:hujan}.'),
         '下雨了 = (sekarang) hujan; artinya kebalikan. ' + ex(S('外边 下雨 了 。'), '{外边:Di luar} {下雨:turun hujan}.')],
        '不…了 = tidak lagi; 没 + kata kerja = tidak/belum melakukan.')
    o = [S('今天 很 热 。'), S('今天 热 。'), S('今天 是 热 。'), S('今天 有点儿 很 热 。')]
    add('“Hari ini panas sekali.” (pernyataan netral) paling wajar ditulis …', [x.glyph() for x in o], 0,
        ['Benar. {很:很} + sifat adalah bentuk dasar yang netral. ' + ex(S('今天 很 热 。'), '{今天:Hari ini} sangat {热:panas}.'),
         '热 tanpa penguat terdengar seperti perbandingan (“hari ini panas, kemarin tidak”). ' + ex(S('我 很 热 。'), '{我:Aku} sangat {热:kepanasan}.'),
         'Jangan memakai 是 sebelum sifat. ' + ex(S('今天 很 热 。'), '{今天:Hari ini} sangat {热:panas}.'),
         '有点儿 dan 很 tidak ditumpuk; pilih salah satu. ' + ex(S('今天 有点儿 热 。'), '{今天:Hari ini} {有点儿:agak} {热:panas}.')],
        'Sifat sebagai predikat biasanya diberi 很.')
    o = [S('便宜 一点儿 吧 。'), S('一点儿 便宜 吧 。'), S('便宜 有点儿 吧 。'), S('有点儿 便宜 吧 。')]
    add('“Murahkan sedikit, ya.” dalam bahasa Mandarin adalah …', [x.glyph() for x in o], 0,
        ['Benar. Sifat + {一点儿:一点儿} = lebih … sedikit. ' + ex(S('便宜 一点儿 吧 。'), '{便宜:Murah} {一点儿:sedikit} dong.'),
         '一点儿 tidak ditaruh di depan sifat. ' + ex(S('我 有点儿 冷 。'), '{我:Aku} {有点儿:agak} {冷:dingin}.'),
         '有点儿 tidak ditaruh sesudah sifat. ' + ex(S('我 有点儿 冷 。'), '{我:Aku} {有点儿:agak} {冷:dingin}.'),
         '有点儿 + 便宜 = “agak murah” (keluhan/penilaian), bukan permintaan. ' + ex(S('这 件 有点儿 贵 。'), 'Yang ini agak mahal.')],
        'Permintaan: sifat + 一点儿 + 吧. Penilaian: 有点儿 + sifat.')
    o = [S('外边 下 雪 了 。'), S('外边 雪 下 了 。'), S('外边 是 下 雪 。'), S('外边 下 了 雪 吗 。')]
    add('“Di luar turun salju.” dalam bahasa Mandarin adalah …', [x.glyph() for x in o], 0,
        ['Benar. Tempat + 下 + {雪:雪} + 了. ' + ex(S('外边 下 雪 了 。'), '{外边:Di luar} turun {雪:salju}.'),
         'Kata kerja 下 harus di depan bendanya (下雪), bukan sesudahnya. ' + ex(S('外边 下雨 了 。'), '{外边:Di luar} {下雨:turun hujan}.'),
         '是 tidak dipakai di sini. ' + ex(S('外边 下雨 了 。'), '{外边:Di luar} {下雨:turun hujan}.'),
         '下了雪吗 adalah pertanyaan (“apakah turun salju?”), dan tanda bacanya salah. ' + ex(S('外边 下雨 了 吗 ？'), '{外边:Di luar} {下雨:turun hujan} apa?'.replace('apa?', 'ya?'))],
        '下雨 / 下雪 = turun hujan / salju.')
    return dict(t='mcq', title='Pilihan ganda: penguat + sifat, 怎么样, 件 + 穿, 了', instr='Pilih satu jawaban. Pembahasan muncul setelah menjawab.', qs=qs)


def fill_g():
    qs = []
    def add(q, ans, show, e, hint, tip): qs.append(dict(q=q, ans=ans, show=show, e=kw(e), hint=hint, tip=tip))
    add('今天___热了。 (terlalu; hanzi atau pinyin)', ['tai', '太'], 'tài (太)', '{太:太} + sifat + 了. ' + ex(S('今天 太 热 了 。'), '{今天:Hari ini} {太:terlalu} {热:panas}.'), 'tanpa nada', '太…了 = terlalu / … sekali.')
    add('这件衣服___好看！ (sungguh; hanzi atau pinyin)', ['zhen', '真'], 'zhēn (真)', '{真:真} + sifat = sungguh. ' + ex(S('这 件 衣服 真 好看 ！'), '{这:Ini} {件:buah} {衣服:baju} {真:sungguh} {好看:bagus}!'), 'tanpa nada', '真 menunjukkan perasaan spontan.')
    add('我___冷。 (agak; hanzi atau pinyin)', ['youdianr', 'youdian', 'you dian r', 'you dianr', '有点儿', '有点'], 'yǒu diǎnr (有点儿)', '{有点儿:有点儿} + sifat = agak. ' + ex(S('我 有点儿 冷 。'), '{我:Aku} {有点儿:agak} {冷:dingin}.'), 'tanpa nada, spasi boleh', '有点儿 di depan sifat, 一点儿 di belakang.')
    add('今天天气___？ (bagaimana; hanzi atau pinyin)', ['zenmeyang', '怎么样'], 'zěn me yàng (怎么样)', '{怎么样:怎么样} di akhir kalimat tanya. ' + ex(S('今天 天气 怎么样 ？'), '{今天:Hari ini} {天气:cuaca} {怎么样:bagaimana}?'), 'tanpa nada, spasi boleh', '怎么样 tidak memakai 吗.')
    add('我买一___衣服。 (penggolong; hanzi atau pinyin)', ['jian', '件'], 'jiàn (件)', 'Penggolong pakaian = {件:件}. ' + ex(S('我 买 一|yí 件 衣服 。'), '{我:Aku} membeli satu {件:buah} {衣服:baju}.'), 'tanpa nada', '一 sebelum 件 dibaca yí.')
    add('外边___雪了。 (turun; hanzi atau pinyin)', ['xia', '下'], 'xià (下)', '下 + {雪:雪} = turun salju. ' + ex(S('外边 下 雪 了 。'), '{外边:Di luar} turun {雪:salju}.'), 'tanpa nada', '下雨 = turun hujan; 下雪 = turun salju.')
    return dict(t='fill', title='Isian', instr='Ketik jawaban lalu tekan Periksa. Pinyin tanpa nada diterima.', qs=qs)


def writing():
    m = S('你好 ！ 今天 天气 怎么样 ？ 我 这儿 下雨 了 ， 太 冷 了 。 我 穿 了 一|yí 件 新 衣服 ， 很 好看 。 你 也 多 穿 衣服 吧 ！')
    tr = '{你好:Halo}! {今天:Hari ini} {天气:cuaca} {怎么样:bagaimana}? {我:Aku} {这儿:di sini} {下雨:turun hujan}, {太:terlalu} {冷:dingin}. {我:Aku} {穿:memakai} sebuah {新:baru} {衣服:baju}, sangat {好看:bagus}. {你:Kamu} {也:juga} {多:lebih banyak} memakai pakaian ya!'
    prompt = ('Kamu mengirim pesan pagi kepada temanmu. Tulis 3 sampai 6 kalimat sederhana: (1) sapa temanmu dan tanya cuaca dengan 今天天气怎么样？, (2) ceritakan cuaca di tempatmu memakai satu penguat dengan kata sifat (太…了, 真, 有点儿, atau 很), (3) sebut baju yang kamu pakai atau beli dengan 件 (mis. 我穿了一件新衣服), (4) pakai 了 di akhir salah satu kalimat (mis. 下雨了), dan (5) tutup dengan ajakan atau saran memakai 吧. Akhiri dengan tanda baca (。！？). Pakai hanzi, bukan huruf latin.')
    copy = ('Tingkat: HSK 1 (Mandarin, Fase 1)\nKelas: Grammar+Writing 16, Rabu 9 Desember 2026\nSoal: ' + prompt + '\n\nJawaban saya:\n{{ANSWER}}\n\n'
            'Tolong koreksi jawaban saya: tunjukkan setiap kesalahan beserta alasannya, tuliskan versi perbaikannya (hanzi plus pinyin), beri skor per kriteria (isi, pola, kosakata, hanzi dan tanda baca), dan beri 3 catatan prioritas untuk latihan berikutnya.')
    return dict(t='writing', title='Writing: pesan pagi kepada teman', level='HSK 1: 3 sampai 6 kalimat sederhana', prompt=prompt, placeholder='Contoh awal: 你好！今天天气怎么样？我这儿……',
        checks=[dict(label='3 sampai 6 kalimat', kind='sent', min=3, max=6),
                dict(label='Bertanya cuaca dengan 天气怎么样', kind='re', re='天气.*怎么样|怎么样'),
                dict(label='Memakai penguat + sifat (太, 真, 有点儿, 很, atau 非常)', kind='re', re='太|真|有点儿|很|非常'),
                dict(label='Memakai penggolong 件', kind='re', re='[一二三两四五]件|件衣服'),
                dict(label='Memakai 了', kind='re', re='了'),
                dict(label='Menutup dengan 吧 (ajakan atau saran)', kind='re', re='吧'),
                dict(label='Berakhir dengan tanda baca (。！？)', kind='end')],
        model=m.glyph() + '<br><span class="ir" lang="id">' + m.tr(tr) + '</span><br><span class="ir">' + m.py + '</span>',
        rubric=['Isi (2 poin): menyapa, bertanya cuaca, menceritakan cuaca sendiri, menyebut baju, dan menutup dengan ajakan atau saran.',
                'Pola (2 poin): penguat sebelum sifat tanpa 是; 怎么样 di akhir tanpa 吗; angka + 件 + 衣服; 了 di tempat yang tepat; 吧 di akhir saran.',
                'Kosakata (1 poin): memakai kata dari kelas hari ini (天气, 冷, 热, 下雨, 衣服, 穿, 件, 新, 好看, 太, 真, 有点儿, 怎么样).'],
        copy=copy)


# ---------- 5 soal: buat kalimat dari vocab hari ini ----------
KAL = [
 dict(hz='穿', py='chuān', ar='memakai (pakaian)', cls='kata kerja', ctx='Ceritakan baju yang kamu pakai hari ini (boleh baju baru).', re='穿', minc=5,
      model=S('我 今天 穿 一|yí 件 新 衣服 。'), tr='{我:Aku} {今天:hari ini} {穿:memakai} sebuah {新:baju} {衣服:baru}.'.replace('{新:baju} {衣服:baru}', '{新:baru} {衣服:baju}'),
      note='穿 + pakaian; angka + 件 sebelum bendanya. Kata kerja ditaruh sebelum objek.', err='我 衣服 穿 新 (urutan salah; kata kerja harus di depan objek: 我穿新衣服).'),
 dict(hz='雪', py='xuě', ar='salju', cls='kata benda', ctx='Kamu melihat salju di luar jendela (atau di video). Ungkapkan perasaanmu.', re='雪', minc=5,
      model=S('我 喜欢 雪 ， 外边 下 雪 了 ！'), tr='{我:Aku} suka {雪:salju}, di luar turun {雪:salju}!'.replace('{雪:salju}, di luar turun {雪:salju}', '{雪:salju}, di luar turun salju'),
      note='雪 = salju; “turun salju” = 下雪 (下 di depan). Perasaan: 喜欢 + 雪.', err='雪 下 了 (urutan terbalik; yang benar 下雪了).'),
 dict(hz='白天', py='bái tiān', ar='siang hari', cls='kata benda waktu', ctx='Bandingkan suhu siang dan malam di tempatmu.', re='白天', minc=6,
      model=S('白天 很 热 ， 晚上 有点儿 冷 。'), tr='{白天:Siang hari} sangat {热:panas}, malam agak {冷:dingin}.'.replace('malam agak {冷:dingin}', 'malam {有点儿:agak} {冷:dingin}'),
      note='Kata waktu (白天, 晚上) ditaruh di depan kalimat atau sebelum predikat; lawan katanya 晚上.', err='我 很 热 白天 (kata waktu di belakang; yang benar 白天我很热).'),
 dict(hz='漂亮', py='piào liang', ar='cantik; indah', cls='kata sifat', ctx='Pujilah baju baru temanmu.', re='漂亮', minc=5,
      model=S('你 的 新 衣服 很 漂亮 ！'), tr='{你:Kamu} punya {新:baru} {衣服:baju} sangat {漂亮:cantik}!'.replace('{你:Kamu} punya {新:baru} {衣服:baju} sangat', '{你:Kamu}nya {新:baru} {衣服:baju} sangat').replace('{你:Kamu}nya', '{你:Kamu} punya'),
      note='漂亮 = kata sifat; dipakai dengan 很/非常/真, tanpa 是.', err='你的衣服是漂亮 (jangan pakai 是 sebelum sifat; yang benar 你的衣服很漂亮).'),
 dict(hz='非常', py='fēi cháng', ar='sangat; amat', cls='kata keterangan', ctx='Katakan bahwa kamu sangat menyukai cuaca hari ini.', re='非常', minc=6,
      model=S('我 非常 喜欢 今天 的 天气 。'), tr='{我:Aku} {非常:sangat} suka {今天:hari ini} {天气:cuaca}.'.replace('{今天:hari ini} {天气:cuaca}', '{天气:cuaca} {今天:hari ini}').replace('{天气:cuaca} {今天:hari ini}', '{今天:cuaca hari ini}'),
      note='非常 ditaruh sebelum kata sifat atau kata kerja perasaan (非常喜欢, 非常冷). Lebih formal daripada 很.', err='我 喜欢 非常 天气 (非常 harus di depan kata kerja; yang benar 我非常喜欢天气).'),
]


def kalimat():
    items = []
    plain = ''
    for i, k in enumerate(KAL, 1):
        wh = word(k['hz'], k['py']).glyph()
        try:
            trh = k['model'].tr(k['tr'])
        except KeyError:
            trh = re.sub(r'\{([^:{}]+):([^{}]+)\}', r'\2', k['tr'])
        items.append(dict(hz=k['hz'], wh=wh + ' <span class="hw w%d"><b>%s</b></span> · <span lang="id">%s</span> <span class="ir" lang="id">(%s)</span>' % (word(k['hz']).toks[0]['col'], disp(k['py']), k['ar'], k['cls']),
                          ctx=k['ctx'], re=k['re'], minc=k['minc'],
                          model=k['model'].glyph() + '<br><span class="ir">%s</span><br><span class="ir" lang="id">%s</span>' % (k['model'].py, trh),
                          note=k['note'], err=k['err'], plain='%s (%s, %s)' % (k['hz'], disp(k['py']), k['ar'])))
    allowed = ''.join(sorted(set(''.join(H1))))
    head = ('Tingkat: HSK 1 (Mandarin, Fase 1)\nKelas: Grammar+Writing 16, Rabu 9 Desember 2026 (tema Cuaca dan Pakaian)\n'
            'Latihan: buat SATU kalimat HSK 1 dalam bahasa Mandarin untuk tiap kata vocab hari ini (boleh memakai pola grammar hari ini).\n')
    tail = ('\nTolong koreksi tiap kalimat saya: tunjukkan kesalahan beserta alasannya, tuliskan versi perbaikannya (hanzi plus pinyin), beri skor per kriteria (kata target dipakai dengan tepat, pola/urutan kata, kosakata HSK 1, hanzi dan tanda baca), '
            'lalu beri 3 catatan prioritas untuk latihan berikutnya.')
    return dict(t='kalimat', title='Buat kalimat dari vocab hari ini', level='HSK 1: 5 kalimat, satu kata per soal',
                intro='Tulis SATU kalimat bahasa Mandarin yang memakai kata target di tiap soal. Boleh juga memakai pola grammar hari ini (penguat + sifat, 怎么样, 件, 了). Cek mandiri hanya berupa centang per kriteria karena kalimat bebas tidak bisa dinilai benar/salah mutlak; hasil lengkapnya dikoreksi Claude lewat tombol salin di bawah.',
                items=items, allowed=allowed, copy_head=head, copy_tail=tail)


KALIMAT_JS = r"""
function kalimat(card,b){
  card.innerHTML='';
  card.appendChild(el('h3',null,b.title));
  card.appendChild(el('div','blk','<p class="pill">Tingkat</p><p>'+b.level+'</p>'));
  card.appendChild(el('p','sub',b.intro));
  var tas=[];
  b.items.forEach(function(it,i){
    var box=el('div','blk','');box.style.marginTop='14px';
    box.appendChild(el('p','pill','Soal '+(i+1)+' dari '+b.items.length));
    box.appendChild(el('div',null,'<div class="zhq">'+it.wh+'</div><p class="sub" lang="id">Konteks: '+it.ctx+'</p>'));
    var ta=el('textarea','wr');ta.setAttribute('aria-label','Kalimatmu '+(i+1));ta.placeholder='Tulis satu kalimat dengan '+it.hz+'...';ta.rows=2;box.appendChild(ta);tas.push(ta);
    var cnt=el('p','sub','');box.appendChild(cnt);
    var labels=['Memakai kata target '+it.hz,'Kalimat lengkap (minimal '+it.minc+' karakter hanzi)','Diakhiri tanda baca (。！？)','Tanpa huruf latin atau spasi kosong (tulis dengan hanzi)','Hanya memakai hanzi yang sudah diajarkan (peringatan lembut)'];
    var ul=el('ul','ck');labels.forEach(function(l){ul.appendChild(el('li',null,l))});box.appendChild(ul);
    function run(){
      var t=ta.value;var hz=t.match(/[一-鿿]/g)||[];cnt.textContent=hz.length+' karakter hanzi';
      var unk=hz.filter(function(c,j){return b.allowed.indexOf(c)<0&&hz.indexOf(c)===j});
      var res=[new RegExp(it.re).test(t),hz.length>=it.minc,/[。！？]\s*$/.test(t.trim()),!/[A-Za-z]/.test(t)&&!/^\s*$/.test(t),unk.length===0];
      res.forEach(function(ok,k){var li=ul.children[k];li.className=t.trim()?(ok?'ok':'no'):'';});
      ul.children[4].textContent=labels[4]+(unk.length&&t.trim()?': di luar daftar HSK 1 → '+unk.join(' '):'');
    }
    ta.addEventListener('input',run);run();
    var det=el('details','det','<summary>Contoh kalimat model, catatan, dan kesalahan umum</summary><div class="mdl" style="margin-top:8px">'+it.model+'</div><div class="blk" style="margin-top:8px"><p class="pill">Catatan pemakaian</p><p>'+it.note+'</p></div><div class="blk" style="margin-top:8px"><p class="pill">Kesalahan umum</p><p>'+it.err+'</p></div>');
    box.appendChild(det);card.appendChild(box);
  });
  card.appendChild(el('div','summary','<b>Koreksi oleh Claude.</b> Halaman ini tidak bisa mengoreksi kalimat bebas, dan skor kelas tidak dihitung dari soal ini. Tekan tombol di bawah, lalu tempel hasilnya di Project khusus (mis. “Koreksi Writing”) di aplikasi Claude.'));
  var cb=el('button','btn','Salin untuk dikoreksi Claude');cb.type='button';
  var msg=el('p','sub','');msg.setAttribute('aria-live','polite');
  cb.addEventListener('click',function(){
    var txt=b.copy_head+'\n';
    b.items.forEach(function(it,i){txt+=(i+1)+'. Kata target: '+it.plain+'\n   Konteks: '+it.ctx+'\n   Kalimat saya: '+(tas[i].value.trim()||'(belum ditulis)')+'\n'});
    txt+=b.copy_tail;
    function ok(){msg.textContent='Tersalin. Tempel di Project koreksi Writing.'}
    function fb(){var t=el('textarea');t.value=txt;t.style.position='fixed';t.style.opacity='0';document.body.appendChild(t);t.select();try{document.execCommand('copy');ok()}catch(e){msg.textContent='Gagal menyalin. Blok teksnya manual.'}document.body.removeChild(t)}
    if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(txt).then(ok,fb)}else{fb()}
  });
  card.appendChild(cb);card.appendChild(msg);
}
"""


def build():
    data = {'tabs': [{'id': 'pola', 'label': '1 · Pola', 'blocks': [{'t': 'html', 'html': pola()}]},
                     {'id': 'latihan', 'label': '2 · Latihan', 'blocks': [mcq_g(), fill_g()]},
                     {'id': 'writing', 'label': '3 · Writing', 'blocks': [writing()]},
                     {'id': 'kalimat', 'label': '4 · Kalimat Vocab', 'blocks': [kalimat()]}]}
    shell = ROOT + '/grammar-writing-8/2026-12/grammar-writing-8_kamis_3_12_2026.html'
    sub = 'Fase 1, Rabu 9 Desember 2026. Pola utama penguat + kata sifat (太, 真, 有点儿, 很, 非常) dan 怎么样; pola pendukung 件 + 穿 dan 了 (keadaan baru). Tema cuaca dan pakaian sama dengan Listening 17 dan Vocab 16. Latihan, tugas Writing, lalu 5 soal membuat kalimat dari vocab hari ini.'
    how = ['Baca tab Pola dulu. Ada bentuk Formal dan Sehari-hari.', 'Kerjakan Latihan (pilihan ganda dan isian). Jawaban salah dibahas lengkap.', 'Tulis di tab Writing dan tab Kalimat Vocab, cek mandiri, lalu salin untuk dikoreksi Claude di Project khusus.']
    footer = ('Sumber/acuan: silabus HSK 3.0 (2025), butir grammar HSK 1 (repo krmanik/HSK-3.0, “HSK Grammar/HSK 1.txt”): 程度副词 非常、很、太、真、有(一)点儿; 疑问代词 怎么样; 专用名量词 件; 语气助词 了. '
              'Penjelasan dan contoh ditulis sendiri. Kata yang dipakai hanya dari kosakata HSK 1, Vocab 16, dan kelas sebelumnya. Kelas dibuat dengan bantuan Claude.')
    shell_data_page(shell, OUT, 'Grammar+Writing 16 · Mandarin HSK 1 · Penguat + Sifat, 怎么样, 件 dan 了', 'Grammar+Writing 16: Mandarin HSK 1 · Penguat + Sifat, 怎么样, 件 dan 了', sub, how, footer, data)
    s = open(OUT, encoding='utf-8').read()
    a = "var tabs=D.tabs;"
    assert a in s
    s = s.replace(a, KALIMAT_JS + a, 1)
    b = "else if(b.t==='writing')writing(card,b);"
    assert b in s
    s = s.replace(b, b + "else if(b.t==='kalimat')kalimat(card,b);", 1)
    open(OUT, 'w', encoding='utf-8').write(s)
    print('ok', OUT, len(s))


if __name__ == '__main__':
    os.makedirs(os.path.dirname(OUT), exist_ok=True); build()
