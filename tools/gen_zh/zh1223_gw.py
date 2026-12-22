import sys, os, re, json, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zhlib
from zhlib import *
import zh1214_gw as OLD  # pakai ulang JS Kalimat Vocab dan helper
import zh1223_gw_s
from zh1223_gw_s import S, disp
ROOT = '/home/claude/work-zh-b'
OUT = ROOT + '/grammar-writing-36/2026-12/grammar-writing-36_rabu_23_12_2026.html'
H1 = json.load(open('/tmp/hsk/New HSK (2025)/hsk_all_words.json'))['hsk1']
KALIMAT_JS = OLD.KALIMAT_JS


def head_glyphs(sents, sep=' / '):
    return sep.join(x if isinstance(x, str) else x.glyph() for x in sents)


def fs(s): return s.glyph() + ' (' + s.py + ')'


def art(heads, mean, exs, note):
    e = ''.join('<div class="exl"><div class="zhq">%s</div><div class="gloss" lang="id">%s</div></div>' % (s.glyph(), s.tr(t)) for s, t in exs)
    return '<article class="gp"><h4 class="gph">%s</h4><p class="mean" lang="id">%s</p><div class="exs">%s</div><p class="note" lang="id">%s</p></article>' % (head_glyphs(heads), mean, e, note)


# contoh yang dipakai ulang: nama -> (kalimat, terjemahan berkunci)
EX = {
 'A1': ('今天 二 十 三 号 。', '{今天:Hari ini} tanggal 23 ({号:hào}).'),
 'A2': ('今天 星期 三 ， 二 十 三 号 。', '{今天:Hari ini} hari Rabu ({星期:minggu} + {三:3}), tanggal 23.'),
 'A3': ('我 的 生日 是 一 月 五 号 。', '{我:Aku} punya {生日:ulang tahun} {是:adalah} tanggal 5 Januari.'),
 'A4': ('你 的 生日 是 几 月 几 号 ？', '{你:Kamu} punya {生日:ulang tahun} {是:adalah} bulan {几:berapa}, tanggal {几:berapa}?'),
 'A5': ('我 今年 二 十 岁 ， 他 今年 二 十 一 岁 。', '{我:Aku} {今年:tahun ini} umur 20, {他:dia} {今年:tahun ini} umur 21.'),
 'B1': ('爸爸 送 我 一 本 书 。', '{爸爸:Ayah} {送:memberi} {我:aku} {一:satu} {本:eksemplar} {书:buku}.'),
 'B2': ('妈妈 送 我 一 个 杯子 。', '{妈妈:Ibu} {送:memberi} {我:aku} {一:sebuah} {杯子:gelas}.'),
 'B3': ('我 给 妈妈 买 花 。', '{我:Aku} {给:untuk} {妈妈:Ibu} {买:membeli} {花:bunga}.'),
 'B4': ('我 想 给 朋友 买 一 本 书 。', '{我:Aku} {想:ingin} {给:untuk} {朋友:teman} {买:membeli} {一:sebuah} {书:buku}.'),
 'B5': ('我 送 朋友 一些 苹果 。', '{我:Aku} {送:memberi} {朋友:teman} {一些:beberapa} {苹果:apel}.'),
 'C1': ('明年 我们 再 去 中国 。', '{明年:Tahun depan} {我们:kita} {再:lagi} {去:pergi} {中国:Tiongkok}.'),
 'C2': ('我 想 再 吃 一 个 饺子 。', '{我:Aku} {想:ingin} {再:lagi} {吃:makan} satu {饺子:pangsit}.'),
 'C3': ('明天 再见 ！', '{明天:Besok} {再见:sampai jumpa lagi}!'),
 'C4': ('我 买 了 一 个 ， 还 想 再 买 一 个 。', '{我:Aku} sudah {买:membeli} satu, {还:masih} {想:ingin} {再:lagi} {买:membeli} satu.'),
 'C5': ('我 在 家 ， 你 在 哪儿 ？', '{我:Aku} {在:di} {家:rumah}, {你:kamu} {在:di} {哪儿:mana}?'),
 'D1': ('下 个 月 五 号 是 我 的 生日 。', '{下:Bulan depan}, tanggal 5, {是:adalah} {我:aku} punya {生日:ulang tahun}.'),
 'D2': ('上 个 月 他 在 中国 。', '{上:Bulan lalu} {他:dia} {在:di} {中国:Tiongkok}.'),
 'D3': ('下 个 星期 我们 一起 去 商店 。', '{下:Minggu depan} {我们:kita} {一起:bersama} {去:pergi} {商店:toko}.'),
 'D4': ('过 生日 的 时候 ， 我们 都 很 高兴 。', 'Saat {过:merayakan} {生日:ulang tahun}, {我们:kami} {都:semuanya} {很:sangat} {高兴:senang}.'),
 'D5': ('过年 的 时候 ， 大家 都 回 家 。', 'Saat {过年:Imlek}, {大家:semua orang} {都:semuanya} {回:pulang} {家:ke rumah}.'),
 'E1': ('我 去 商店 买 花 。', '{我:Aku} {去:pergi} {商店:toko} {买:membeli} {花:bunga}.'),
 'E2': ('我们 回 家 吃 饺子 。', '{我们:Kami} {回:pulang} {家:ke rumah} {吃:makan} {饺子:pangsit}.'),
 'E3': ('明天 我 去 朋友 家 过 生日 。', '{明天:Besok} {我:aku} {去:pergi} {朋友:teman} {家:rumah} {过:merayakan} {生日:ulang tahun}.'),
 'E4': ('请 不要 买 太 贵 的 花 。', '{请:Tolong} {不要:jangan} {买:membeli} {花:bunga} yang {太:terlalu} {贵:mahal}.'),
 'E5': ('不要 说话 ！', '{不要:Jangan} {说话:berbicara}!'),
}


def E(k):
    s, t = EX[k]
    return ex(S(s), t)


def EXL(*ks):
    return [(S(EX[k][0]), EX[k][1]) for k in ks]


def pola():
    a1 = art(['几 月 几 号', '星期 + 三', '岁'],
        'Pola utama 1: kalimat predikat kata benda untuk tanggal, hari, dan umur (butir HSK 1: 名词谓语句; 年、月、日、星期表示法; 时量词 号, 岁; 疑问代词 几). Tanggal dan hari ditulis dari yang besar ke yang kecil: 十二月二十三号 (bulan dulu, baru tanggal), kebalikan urutan Indonesia. Dalam lisan, 今天二十三号 tidak memakai 是; 是 muncul pada kalimat yang menyebut jenisnya (我的生日是一月五号) dan wajib pada negatif: 今天不是二十三号. Menanyakan bulan dan tanggal: 几月几号？ Hari: 星期三 (星期 + angka; hari Minggu 星期天 atau 星期日). Umur: 我今年二十岁; bertanya: 你今年多大？',
        EXL('A1', 'A2', 'A3', 'A4', 'A5'),
        'Formal: ' + fs(S('今天 是 十 二 月 二 十 三 日 ， 星期 三 。')) + ' = Hari ini 23 Desember, hari Rabu (tulisan resmi memakai 日). Sehari-hari: ' + fs(S('今天 星期 三 ， 二 十 三 号 。')) + ' = Hari ini Rabu, tanggal 23. Salah umum: 二十三号十二月 (urutan Indonesia terbalik; benar 十二月二十三号) dan 今天不二十三号 (negatif memakai 不是: 今天不是二十三号).')
    a2 = art(['送 + orang + benda', '给 + orang + 买 + benda'],
        'Pola utama 2: kalimat dua objek dengan 送 dan 给 + orang + kata kerja (butir HSK 1: 双宾语句: 主语 + 动词 + 宾语1 + 宾语2; 量词 本, 个). 送 (sòng) = memberi sebagai hadiah dan langsung diikuti penerima lalu benda: 爸爸送我一本书. Bila ingin menyebut tindakan lain (membeli), pakai 给 + penerima SEBELUM kata kerja: 我给妈妈买花 = aku membelikan Ibu bunga. Benda yang dihitung memakai angka + penggolong: 一本书, 一个杯子; beberapa: 一些苹果.',
        EXL('B1', 'B2', 'B3', 'B4', 'B5'),
        'Formal: ' + fs(S('请问 ， 您 想 送 他 什么 ？')) + ' = Permisi, Anda ingin memberi dia apa? Sehari-hari: ' + fs(S('你 想 送 他 什么 ？')) + ' = Kamu mau kasih dia apa? Salah umum: 我送一本书他 (penerima sebelum benda: 我送他一本书) dan 我买给妈妈花 (我给妈妈买花).')
    a3 = art(['再 + kata kerja', '还 / 也', '再 bukan 在'],
        'Pola utama 3: 再 untuk mengulang tindakan (butir HSK 1: 频率副词 再1; 关联副词 还1, 也; 介词 在). 再 (zài) + kata kerja = melakukan LAGI (tindakan belum terjadi): 明年我们再去中国. 再见 = sampai jumpa lagi. 再 dan 在 dibaca sama persis (zài) tetapi hanzi dan fungsinya berbeda: 再 + kata kerja (lagi), 在 + tempat (di). Bandingkan 也 (juga, tambahan oleh orang lain) dan 还 (masih/juga, menambah): 他也去, 我还想再买一个. Semua kata keterangan ini ditaruh SEBELUM kata kerja.',
        EXL('C1', 'C2', 'C3', 'C4', 'C5'),
        'Formal: ' + fs(S('请 您 明天 再 来 。')) + ' = Silakan Anda datang lagi besok. Sehari-hari: ' + fs(S('明天 再 来 吧 。')) + ' = Datang lagi besok ya. Salah umum: 我想去再中国 (再 sebelum kata kerja: 我想再去中国) dan 我再家 (tempat memakai 在: 我在家).')
    a4 = art(['上 / 下 + 个 + 月 / 星期', '过 + 生日 / 年', '……的时候'],
        'Pola pendukung 1: 上/下 + 个 + 月/星期 dan 过 + acara (butir HSK 1: 方位名词 上、下; 数量短语; 动宾短语; 结构助词 的1 pada 的时候). 下个月 = bulan depan, 下个星期 = minggu depan, 上个月 = bulan lalu: kata waktu ini ditaruh di depan kalimat atau sebelum kata kerja. 过 + acara = merayakan: 过生日, 过年. “……的时候” = saat ……: 过生日的时候, 过年的时候; bagian waktu ditaruh di depan, lalu koma.',
        EXL('D1', 'D2', 'D3', 'D4', 'D5'),
        'Formal: ' + fs(S('下 个 星期 我 想 请 您 一起 吃 饭 。')) + ' = Minggu depan saya ingin mengundang Anda makan bersama. Sehari-hari: ' + fs(S('下 个 星期 一起 吃 饭 吧 。')) + ' = Minggu depan makan bareng yuk. Salah umum: 下月个我去 (urutan 下 + 个 + 月: 下个月我去) dan 我们家过生日 tanpa 在 (我们在家过生日).')
    a5 = art(['去 / 回 + tempat + kata kerja', '不要 + kata kerja'],
        'Pola pendukung 2: dua kata kerja berurutan dan larangan (butir HSK 1: 连动句: 前后动作先后发生，后一动作是前一动作的目的; 否定副词 不要; 祈使句). 去/回 + tempat + kata kerja kedua = pergi ke suatu tempat UNTUK melakukan sesuatu: 我去商店买花, 我们回家吃饺子. Urutan kata kerja sama dengan urutan kejadian. 不要 (bú yào) + kata kerja = jangan, dipakai untuk melarang atau menasihati: 不要说话! Dengan 请 lebih sopan: 请不要买太贵的花.',
        EXL('E1', 'E2', 'E3', 'E4', 'E5'),
        'Formal: ' + fs(S('请 您 不要 在 这里 说话 。')) + ' = Mohon Anda jangan berbicara di sini. Sehari-hari: ' + fs(S('不要 说话 ！')) + ' = Jangan ngomong! Salah umum: 我去买花商店 (tempat sebelum kata kerja kedua: 我去商店买花) dan 你不买太贵的花 untuk larangan (larangan memakai 不要: 请不要买太贵的花).')
    return ('<h3 lang="id">Pola utama: tanggal dan umur (名词谓语句), 送 / 给 + orang + benda, 再 + kata kerja; pola pendukung: 上/下 个月, 过 + acara, 去 + tempat + kata kerja, 不要</h3><p class="instr" lang="id">Tema sama dengan Listening 37 dan Vocab 36 hari ini: ulang tahun, hadiah, dan hari raya. Butir resmi HSK 1 (silabus 2025, acuan krmanik/HSK-3.0 “HSK Grammar/HSK 1.txt”): 名词谓语句; 年、月、日、星期表示法; 疑问代词 几; 双宾语句1; 频率副词 再1; 关联副词 还1, 也; 方位名词 上、下; 连动句1; 否定副词 不要; 祈使句. Kata yang dipakai ada di HSK 1; kata baru HSK 2 dari Vocab 36 (生日, 快乐, 过, 送, 花, 过年) ditandai di kelas Vocab.</p>'
            '<div class="exs" style="gap:12px">' + a1 + a2 + a3 + a4 + a5 + '</div>')


_RNG = random.Random(1223)


def mcq_g():
    qs = []

    def add(q, items, why, tip):
        """items[0] = jawaban benar; urutan opsi diacak (seed tetap) dan pembahasan ikut diacak."""
        idx = list(range(len(items)))
        _RNG.shuffle(idx)
        opts = [items[i].glyph() for i in idx]
        ans = idx.index(0)
        qs.append(dict(q=q, opts=opts, ans=ans, why=[kw(why[i]) for i in idx], tip=tip))

    add('“Ulang tahunku tanggal 5 Januari.” dalam bahasa Mandarin adalah …',
        [S('我 的 生日 是 一 月 五 号 。'), S('我 的 生日 是 五 号 一 月 。'), S('我 的 生日 一 月 是 五 号 。'), S('我 的 生日 是 一 号 五 月 。')],
        ['Benar. Bulan dulu, baru tanggal: {月:一月五号}. ' + E('A3'),
         'Urutan Indonesia (tanggal dulu) tidak dipakai; bulan harus sebelum tanggal. ' + E('A1'),
         '是 harus sebelum seluruh tanggal, bukan di tengahnya. ' + E('A3'),
         '月 dan 号 tertukar: bulan 5 menjadi 五月, tanggal 1 menjadi 一号. ' + E('A3')],
        'Tanggal: bulan + 月 + tanggal + 号 (dari besar ke kecil).')
    add('“Kamu ulang tahun tanggal berapa?” (bulan dan tanggal) dalam bahasa Mandarin adalah …',
        [S('你 的 生日 是 几 月 几 号 ？'), S('你 的 生日 是 几 号 几 月 ？'), S('你 的 生日 是 什么 月 号 ？'), S('你 的 生日 几 月 是 几 号 ？')],
        ['Benar. {几:几}月{几:几}号: bulan dulu, lalu tanggal. ' + E('A4'),
         'Urutan harus 几月 lalu 几号. ' + E('A4'),
         '什么 tidak dipakai untuk menanyakan angka bulan/tanggal; pakai 几. ' + E('A3'),
         '是 harus sebelum 几月几号. ' + E('A4')],
        'Tanya tanggal: 几月几号？')
    add('“Tahun ini dia berumur 21 tahun.” dalam bahasa Mandarin adalah …',
        [S('他 今年 二 十 一 岁 。'), S('他 岁 今年 二 十 一 。'), S('他 二 十 一 今年 岁 。'), S('他 今年 二 十 一 个 岁 。')],
        ['Benar. Kalimat predikat kata benda: {今年:今年} + angka + {岁:岁}. ' + E('A5'),
         '岁 harus sesudah angka. ' + E('A5'),
         'Kata waktu 今年 ditaruh sebelum angka umur. ' + E('A5'),
         '岁 sendiri sudah penggolong umur; tidak memakai 个. ' + E('A5')],
        'Umur: subjek + 今年 + angka + 岁.')
    add('“Hari ini bukan tanggal 23.” dalam bahasa Mandarin adalah …',
        [S('今天 不 是 二 十 三 号 。'), S('今天 不 二 十 三 号 。'), S('今天 没有 二 十 三 号 。'), S('今天 二 十 三 号 不 是 。')],
        ['Benar. Negatif kalimat tanggal wajib memakai 不是: {今天:今天}不是二十三号. ' + E('A1'),
         'Tanpa 是 hanya boleh pada kalimat positif; negatif memakai 不是. ' + E('A1'),
         '没有 berarti “tidak ada”; bukan untuk menyangkal tanggal. ' + E('A2'),
         '不是 harus di depan tanggal, sebelum 二十三号. ' + E('A1')],
        'Positif boleh tanpa 是; negatif wajib 不是.')
    add('“Ayah memberiku sebuah buku.” dalam bahasa Mandarin adalah …',
        [S('爸爸 送 我 一 本 书 。'), S('爸爸 送 一 本 书 我 。'), S('爸爸 我 送 一 本 书 。'), S('爸爸 送 书 一 本 我 。')],
        ['Benar. {送:送} + penerima (我) + benda (一本书). ' + E('B1'),
         'Penerima harus sebelum benda. ' + E('B2'),
         '送 harus langsung sesudah subjek. ' + E('B1'),
         'Angka dan penggolong (一本) harus sebelum kata benda (书). ' + E('B1')],
        '送 + penerima + benda.')
    add('“Aku membelikan Ibu bunga.” dalam bahasa Mandarin adalah …',
        [S('我 给 妈妈 买 花 。'), S('我 买 给 妈妈 花 。'), S('我 买 花 妈妈 给 。'), S('给 我 买 妈妈 花 。')],
        ['Benar. {给:给} + penerima sebelum kata kerja {买:买}. ' + E('B3'),
         '给 + penerima harus sebelum kata kerja 买. ' + E('B4'),
         'Penerima dan 给 tidak ditaruh di akhir. ' + E('B3'),
         'Subjek (我) harus di depan, lalu 给 + penerima. ' + E('B3')],
        '给 + penerima + kata kerja + benda.')
    add('“Tahun depan kita pergi lagi ke Tiongkok.” dalam bahasa Mandarin adalah …',
        [S('明年 我们 再 去 中国 。'), S('明年 我们 去 再 中国 。'), S('明年 再 我们 去 中国 。'), S('明年 我们 去 中国 再 。')],
        ['Benar. {再:再} sebelum kata kerja 去. ' + E('C1'),
         '再 harus sebelum kata kerja, bukan sesudahnya. ' + E('C1'),
         'Subjek (我们) harus sebelum 再. ' + E('C1'),
         '再 tidak ditaruh di akhir kalimat. ' + E('C2')],
        '再 + kata kerja = melakukan lagi.')
    add('“Aku ingin makan lagi.” dalam bahasa Mandarin adalah …',
        [S('我 想 再 吃 。'), S('我 想 在 吃 。'), S('我 再 想 吃 。'), S('我 想 吃 再 。')],
        ['Benar. {再:再} (lagi) + kata kerja; 想 sebelum keduanya. ' + E('C2'),
         '在 = di (tempat) atau sedang; “lagi” memakai 再. ' + E('C5'),
         '再 menempel di depan kata kerja yang diulang (吃), sesudah 想. ' + E('C2'),
         '再 tidak ditaruh di akhir. ' + E('C4')],
        '再 (lagi) lawan 在 (di): bunyi sama zài, hanzi berbeda.')
    add('“Bulan depan aku pergi ke Tiongkok.” dalam bahasa Mandarin adalah …',
        [S('下 个 月 我 去 中国 。'), S('下 月 个 我 去 中国 。'), S('个 下 月 我 去 中国 。'), S('我 去 中国 下 个 月 。')],
        ['Benar. {下:下}个月 di depan kalimat. ' + E('D1'),
         'Urutannya 下 + 个 + 月. ' + E('D1'),
         '下 harus di depan 个. ' + E('D3'),
         'Kata waktu 下个月 ditaruh di depan kalimat atau sebelum kata kerja, bukan di akhir. ' + E('D1')],
        '下个月 = bulan depan; 上个月 = bulan lalu.')
    add('“Aku pergi ke toko untuk membeli bunga.” dalam bahasa Mandarin adalah …',
        [S('我 去 商店 买 花 。'), S('我 买 花 去 商店 。'), S('我 去 买 商店 花 。'), S('我 商店 去 买 花 。')],
        ['Benar. Urutan kejadian: {去:去}商店, lalu {买:买}花. ' + E('E1'),
         'Urutan kata kerja menunjukkan urutan kejadian; kalau dibalik artinya berubah (beli bunga dulu, baru ke toko). ' + E('E2'),
         'Tempat (商店) harus langsung sesudah 去, sebelum kata kerja kedua. ' + E('E1'),
         'Tempat tidak ditaruh sebelum 去. ' + E('E3')],
        '去 + tempat + kata kerja kedua (tujuan).')
    add('“Tolong jangan berbicara.” dalam bahasa Mandarin adalah …',
        [S('请 不要 说话 。'), S('请 说话 不要 。'), S('请 没 说话 。'), S('请 不要 了 说话 。')],
        ['Benar. {不要:不要} + kata kerja untuk melarang. ' + E('E5'),
         '不要 harus sebelum kata kerja. ' + E('E4'),
         '没 menyangkal kejadian lampau, bukan untuk melarang. ' + E('E5'),
         'Tidak memakai 了 dalam larangan. ' + E('E5')],
        '不要 + kata kerja = jangan ….')
    return dict(t='mcq', title='Pilihan ganda: tanggal dan umur, 送/给, 再, 上/下个月, 去 + tempat + kata kerja, 不要', instr='Pilih satu jawaban. Pembahasan muncul setelah menjawab.', qs=qs)


def fill_g():
    qs = []

    def add(q, ans, show, e, hint, tip): qs.append(dict(q=q, ans=ans, show=show, e=kw(e), hint=hint, tip=tip))
    add('今天二十三___。 (nomor tanggal dalam lisan; satu huruf; hanzi atau pinyin)', ['hao', '号'], 'hào (号)', '二十三{号:号} = tanggal 23. ' + E('A1'), 'tanpa nada', '号 = tanggal (lisan); 日 dipakai dalam tulisan formal.')
    add('你的生日是___月几号？ (berapa; satu huruf; hanzi atau pinyin)', ['ji', '几'], 'jǐ (几)', '“Berapa” untuk bulan = {几:几}. ' + E('A4'), 'tanpa nada', '几月几号？ = bulan berapa, tanggal berapa?')
    add('今天不___二十三号。 (adalah; satu huruf; hanzi atau pinyin)', ['shi', '是'], 'shì (是)', 'Negatif kalimat tanggal memakai 不{是:是}. ' + E('A1'), 'tanpa nada', '今天二十三号 (positif, tanpa 是); 今天不是二十三号 (negatif).')
    add('爸爸___我一本书。 (memberi; satu huruf; hanzi atau pinyin)', ['song', '送'], 'sòng (送)', '{送:送} + penerima + benda. ' + E('B1'), 'tanpa nada', '送 + penerima + benda.')
    add('我___妈妈买花。 (untuk; satu huruf; hanzi atau pinyin)', ['gei', '给'], 'gěi (给)', '{给:给} + penerima sebelum kata kerja. ' + E('B3'), 'tanpa nada', '给 妈妈 买 花 = membelikan Ibu bunga.')
    add('明年我们___去中国。 (lagi; satu huruf; tulis hanzi 再, bukan 在)', ['再'], 'zài (再)', '{再:再} = lagi, sebelum kata kerja. ' + E('C1'), 'hanzi saja: 再 dan 在 berbunyi sama', '再 (lagi) lawan 在 (di).')
    add('___个月五号是我的生日。 (bulan depan, “下”; satu huruf; hanzi atau pinyin)', ['xia', '下'], 'xià (下)', '{下:下}个月 = bulan depan. ' + E('D1'), 'tanpa nada', '下个月 = bulan depan; 上个月 = bulan lalu.')
    add('我去商店___花。 (membeli; satu huruf; hanzi atau pinyin)', ['mai', '买'], 'mǎi (买)', '去商店{买:买}花. ' + E('E1'), 'tanpa nada', '买 = membeli (tujuan di akhir).')
    add('请___说话。 (jangan; tulis dua suku kata; hanzi atau pinyin)', ['buyao', '不要', 'bu yao'], 'bú yào (不要)', '{不要:不要} + kata kerja = jangan. ' + E('E4'), 'tanpa nada, spasi boleh', '不要 + kata kerja.')
    return dict(t='fill', title='Isian', instr='Ketik jawaban lalu tekan Periksa. Pinyin tanpa nada diterima.', qs=qs)


def writing():
    m = S('我 叫 小明 。 我 的 生日 是 十 二 月 二 十 三 号 。 今年 我 在 家 过 生日 ， 妈妈 给 我 买 了 面条儿 。 朋友 送 我 一 本 书 ， 我 说 ： “ 谢谢 ！ ” 明年 我 想 再 和 朋友 一起 过 生日 。')
    tr = '{我:Aku} {叫:bernama} {小明:Xiao Ming}. {我:Aku} punya {生日:ulang tahun} {是:adalah} tanggal 23 Desember. {今年:Tahun ini} {我:aku} {在:di} {家:rumah} {过:merayakan} {生日:ulang tahun}, {妈妈:Ibu} {给:untuk} {我:aku} {买:membeli} sudah {面条儿:mi}. {朋友:Teman} {送:memberi} {我:aku} {一:satu} {本:eksemplar} {书:buku}, {我:aku} {说:berkata}: “{谢谢:Terima kasih}!” {明年:Tahun depan} {我:aku} {想:ingin} {再:lagi} {和:dengan} {朋友:teman} {一起:bersama} {过:merayakan} {生日:ulang tahun}.'
    tr = tr.replace(' {本:eksemplar}', '')
    prompt = ('Ceritakan ulang tahunmu (atau satu hari raya yang kamu rayakan). Tulis 3 sampai 6 kalimat sederhana: (1) tanggal ulang tahunmu (我的生日是……月……号), (2) di mana dan bagaimana kamu merayakannya (我在……过生日, 吃……), (3) hadiah atau ucapan yang kamu dapat atau beri (……送我……, 我给……买……, 谢谢, 生日快乐), dan bila bisa (4) rencana tahun depan (明年我想再……). '
              'Pakai kata hari ini bila bisa (生日, 快乐, 过, 送, 花, 过年, 日, 说, 女朋友, 男朋友, 面条儿, 不客气, 下, 大, 再) dan kata lama (给, 买, 谢谢, 喜欢, 朋友, 想, 很, 明年).')
    copy = ('Tingkat: HSK 1 (Mandarin, Fase 1)\nKelas: Grammar+Writing 36, Rabu 23 Desember 2026\nSoal: ' + prompt + '\n\nJawaban saya:\n{{ANSWER}}\n\n'
            'Tolong koreksi jawaban saya: tunjukkan setiap kesalahan beserta alasannya, tuliskan versi perbaikannya (hanzi plus pinyin), beri skor per kriteria (isi, pola, kosakata, hanzi dan tanda baca), dan beri 3 catatan prioritas untuk latihan berikutnya.')
    return dict(t='writing', title='Writing: ulang tahunku', level='HSK 1: 3 sampai 6 kalimat sederhana', prompt=prompt, placeholder='Contoh awal: 我的生日是……月……号。',
        checks=[dict(label='3 sampai 6 kalimat', kind='sent', min=3, max=6),
                dict(label='Menyebut tanggal (月 dan 号 atau 日)', kind='re', re='月.*[号日]'),
                dict(label='Menyebut 生日 atau 过年', kind='re', re='生日|过年'),
                dict(label='Memakai 过, 吃, atau 去 untuk perayaan', kind='re', re='过|吃|去'),
                dict(label='Menyebut hadiah atau ucapan (送, 给, 买, 谢谢, atau 快乐)', kind='re', re='送|给|买|谢谢|快乐'),
                dict(label='Memakai 再, 想, 也, atau 还', kind='re', re='再|想|也|还'),
                dict(label='Berakhir dengan tanda baca (。！？)', kind='end')],
        model=m.glyph() + '<br><span class="ir" lang="id">' + m.tr(tr) + '</span><br><span class="ir">' + m.py + '</span>',
        rubric=['Isi (2 poin): tanggal ulang tahun, tempat atau cara merayakan, satu hadiah atau ucapan, dan (bila bisa) rencana tahun depan.',
                'Pola (2 poin): tanggal dari bulan ke tanggal (十二月二十三号); 送 + penerima + benda atau 给 + penerima + kata kerja; 再 sebelum kata kerja; 在 + tempat sebelum kata kerja; negatif 不是 bila perlu.',
                'Kosakata (1 poin): memakai kata dari kelas hari ini (生日, 快乐, 过, 送, 花, 过年, 日, 说, 女朋友, 男朋友, 面条儿, 不客气, 下, 大, 再).'],
        copy=copy)


# ---------- 5 soal: buat kalimat dari vocab hari ini ----------
KAL = [
 dict(hz='送', py='sòng', ar='memberi (hadiah)', cls='kata kerja (HSK 2, baru)', ctx='Katakan siapa memberimu sesuatu (mis. teman memberimu buku) atau kamu memberi seseorang sesuatu.', re='送', minc=6,
      model=S('朋友 送 我 一 本 书 。'), tr='{朋友:Teman} {送:memberi} {我:aku} {一:sebuah} {本:eksemplar} {书:buku}.',
      note='送 + penerima + benda: 送我一本书. Kata kerja langsung diikuti penerima.', err='朋友 送 一 本 书 我 (penerima sebelum benda: 朋友送我一本书).'),
 dict(hz='生日', py='shēng rì', ar='ulang tahun', cls='kata benda (HSK 2, baru)', ctx='Katakan tanggal ulang tahunmu (bulan dan tanggal).', re='生日', minc=7,
      model=S('我 的 生日 是 五 月 十 号 。'), tr='{我:Aku} punya {生日:ulang tahun} {是:adalah} tanggal 10 Mei.',
      note='我的生日是 + bulan + 月 + tanggal + 号: bulan dulu, baru tanggal.', err='我 的 生日 是 十 号 五 月 (bulan sebelum tanggal: 五月十号).'),
 dict(hz='再', py='zài', ar='lagi', cls='kata keterangan', ctx='Katakan bahwa kamu ingin pergi ke suatu tempat lagi tahun depan (atau makan sesuatu lagi).', re='再', minc=7,
      model=S('明年 我 想 再 去 中国 。'), tr='{明年:Tahun depan} {我:aku} {想:ingin} {再:lagi} {去:pergi} {中国:Tiongkok}.',
      note='再 ditaruh sebelum kata kerja yang diulang, sesudah 想. Hanzi 再 (lagi) berbeda dari 在 (di).', err='明年 我 想 去 再 中国 (再 sebelum kata kerja: 明年我想再去中国).'),
 dict(hz='下', py='xià', ar='berikutnya; depan', cls='kata bantu waktu', ctx='Katakan sesuatu yang akan kamu lakukan bulan depan atau minggu depan (mis. pergi ke toko).', re='下', minc=7,
      model=S('下 个 星期 我 去 商店 买 花 。'), tr='{下:Minggu depan} {我:aku} {去:pergi} {商店:toko} {买:membeli} {花:bunga}.',
      note='下 + 个 + 月/星期 = bulan/minggu depan; ditaruh di depan kalimat. Dua kata kerja berurutan: 去商店买花.', err='我 去 商店 买 花 下 个 星期 (kata waktu di depan: 下个星期我去商店买花).'),
 dict(hz='快乐', py='kuài lè', ar='bahagia', cls='kata sifat (HSK 2, baru)', ctx='Katakan bahwa kamu bahagia (atau ucapkan selamat ulang tahun kepada temanmu).', re='快乐', minc=6,
      model=S('朋友 ， 生日 快乐 ！'), tr='{朋友:Teman}, {生日:ulang tahun} {快乐:bahagia}! (Selamat ulang tahun, teman!)',
      note='生日快乐！ = selamat ulang tahun. Sebagai kata sifat, 快乐 dipakai dengan 很: 我很快乐.', err='生日 快 乐 (快乐 satu kata; tulis tanpa dipisah: 生日快乐).'),
]
KAL[1]['model'] = S('我 的 生日 是 五 月 十 号 。')


def kalimat():
    items = []
    for i, k in enumerate(KAL, 1):
        wh = word(k['hz'], k['py']).glyph()
        try:
            trh = k['model'].tr(k['tr'])
        except KeyError:
            trh = re.sub(r'\{([^:{}]+):([^{}]*)\}', r'\2', k['tr'])
        items.append(dict(hz=k['hz'], wh=wh + ' <span class="hw w%d"><b>%s</b></span> · <span lang="id">%s</span> <span class="ir" lang="id">(%s)</span>' % (word(k['hz']).toks[0]['col'], disp(k['py']), k['ar'], k['cls']),
                          ctx=k['ctx'], re=k['re'], minc=k['minc'],
                          model=k['model'].glyph() + '<br><span class="ir">%s</span><br><span class="ir" lang="id">%s</span>' % (k['model'].py, trh),
                          note=k['note'], err=k['err'], plain='%s (%s, %s)' % (k['hz'], disp(k['py']), k['ar'])))
    allowed = ''.join(sorted(set(''.join(H1) + '生日快乐过送花年一起')))
    head = ('Tingkat: HSK 1 (Mandarin, Fase 1)\nKelas: Grammar+Writing 36, Rabu 23 Desember 2026 (tema Ulang Tahun, Hadiah, dan Hari Raya)\n'
            'Latihan: buat SATU kalimat HSK 1 dalam bahasa Mandarin untuk tiap kata vocab hari ini (boleh memakai pola grammar hari ini).\n')
    tail = ('\nTolong koreksi tiap kalimat saya: tunjukkan kesalahan beserta alasannya, tuliskan versi perbaikannya (hanzi plus pinyin), beri skor per kriteria (kata target dipakai dengan tepat, pola/urutan kata, kosakata HSK 1, hanzi dan tanda baca), '
            'lalu beri 3 catatan prioritas untuk latihan berikutnya.')
    return dict(t='kalimat', title='Buat kalimat dari vocab hari ini', level='HSK 1: 5 kalimat, satu kata per soal',
                intro='Tulis SATU kalimat bahasa Mandarin yang memakai kata target di tiap soal. Boleh juga memakai pola grammar hari ini (tanggal 几月几号, 送/给 + penerima, 再 + kata kerja, 下个月, 去 + tempat + kata kerja, 不要). Cek mandiri hanya berupa centang per kriteria karena kalimat bebas tidak bisa dinilai benar/salah mutlak; hasil lengkapnya dikoreksi Claude lewat tombol salin di bawah.',
                items=items, allowed=allowed, copy_head=head, copy_tail=tail)


def build():
    data = {'tabs': [{'id': 'pola', 'label': '1 · Pola', 'blocks': [{'t': 'html', 'html': pola()}]},
                     {'id': 'latihan', 'label': '2 · Latihan', 'blocks': [mcq_g(), fill_g()]},
                     {'id': 'writing', 'label': '3 · Writing', 'blocks': [writing()]},
                     {'id': 'kalimat', 'label': '4 · Kalimat Vocab', 'blocks': [kalimat()]}]}
    shell = ROOT + '/grammar-writing-8/2026-12/grammar-writing-8_kamis_3_12_2026.html'
    sub = 'Fase 1, Rabu 23 Desember 2026. Pola utama tanggal dan umur (名词谓语句 dengan 几月几号, 岁), 送 / 给 + penerima + benda, dan 再 + kata kerja; pola pendukung 上/下 个 月, 过 + acara, 去 + tempat + kata kerja, dan 不要. Tema Ulang Tahun, Hadiah, dan Hari Raya, sama dengan Listening 37 dan Vocab 36. Latihan, tugas Writing, lalu 5 soal membuat kalimat dari vocab hari ini.'
    how = ['Baca tab Pola dulu. Ada bentuk Formal dan Sehari-hari.', 'Kerjakan Latihan (pilihan ganda dan isian). Jawaban salah dibahas lengkap.', 'Tulis di tab Writing dan tab Kalimat Vocab, cek mandiri, lalu salin untuk dikoreksi Claude di Project khusus.']
    footer = ('Sumber/acuan: silabus HSK 3.0 (2025), butir grammar HSK 1 (repo krmanik/HSK-3.0, “HSK Grammar/HSK 1.txt”): 名词谓语句; 年、月、日、星期表示法; 疑问代词 几; 双宾语句1; 频率副词 再1; 关联副词 还1, 也; 方位名词 上、下; 连动句1; 否定副词 不要; 祈使句. '
              'Ide topik perbandingan dari halaman indeks grammar Mandarin Bean (tanggal dan waktu, 又/还/再, 不 vs 没); penjelasan dan contoh ditulis sendiri. Kata yang dipakai dari kosakata HSK 1, Vocab 36 (kata baru HSK 2: 生日, 快乐, 过, 送, 花, 过年), dan kelas sebelumnya. Kelas dibuat dengan bantuan Claude.')
    T = 'tanggal dan umur, 送/给, 再, 上/下个月, 去 + tempat + kata kerja'
    shell_data_page(shell, OUT, 'Grammar+Writing 36 · Mandarin HSK 1 · ' + T, 'Grammar+Writing 36: Mandarin HSK 1 · ' + T, sub, how, footer, data)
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
