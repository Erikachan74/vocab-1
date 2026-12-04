"""Evaluasi Sabtu 5 Des 2026: Mandarin HSK 1 (review-3). Halaman data-shell + highlight per kata.
Jalankan: python3 zh1205_review.py  (hasil: review-3/2026-12/review-3_sabtu_5_12_2026.html + audio/ salinan dari kelas minggu ini)."""
import sys, os, random, shutil
sys.path.insert(0, os.path.dirname(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'gen_review'))
import zhlib
from zhlib import *
from zh1204_s import *
import shell_patch

ROOT = '/home/claude/vocab-1'
OUTD = ROOT + '/review-3/2026-12'
OUT = OUTD + '/review-3_sabtu_5_12_2026.html'
zhlib.LEX.update({
 '岁': 'suì', '口': 'kǒu', '姐姐': 'jiě jie', '妹妹': 'mèi mei', '弟弟': 'dì di', '家人': 'jiā rén', '名字': 'míng zi', '叫': 'jiào',
 '医生': 'yī shēng', '高兴': 'gāo xìng', '认识': 'rèn shi', '中国': 'zhōng guó', '中国人': 'zhōng guó rén', '电话': 'diàn huà', '今年': 'jīn nián',
 '多大': 'duō dà', '二十四': 'èr shí sì', '二十五': 'èr shí wǔ', '二十八': 'èr shí bā', '十二月': 'shí èr yuè', '月': 'yuè', '号': 'hào',
 '星期一': 'xīng qī yī', '星期二': 'xīng qī èr', '星期三': 'xīng qī sān', '星期四': 'xīng qī sì', '星期五': 'xīng qī wǔ', '星期六': 'xīng qī liù', '星期天': 'xīng qī tiān',
 '昨天': 'zuó tiān', '现在': 'xiàn zài', '饭': 'fàn', '吃饭': 'chī fàn', '谁': 'shéi', '国': 'guó', '大卫': 'dà wèi', '三十': 'sān shí', '没': 'méi',
 '见': 'jiàn', '朋友': 'péng you', '学': 'xué', '师': 'shī', '睡': 'shuì', '买': 'mǎi', '卖': 'mài', '哥哥': 'gē ge', '爸爸': 'bà ba', '妈妈': 'mā ma',
 '三号': 'sān hào', '七': 'qī', '九': 'jiǔ', '二十': 'èr shí', '喜欢': 'xǐ huan', '先生': 'xiān sheng', '电': 'diàn', '话': 'huà', '半': 'bàn',
 '他们': 'tā men', '多': 'duō', '哪里': 'nǎ li', '对': 'duì', '三十四': 'sān shí sì', '她们': 'tā men', '知道': 'zhī dào', '小明': 'xiǎo míng', '水果店': 'shuǐ guǒ diàn', '二十三': 'èr shí sān', '十': 'shí', '点': 'diǎn', '星期': 'xīng qī', '昨': 'zuó', '家人们': 'jiā rén men',
})
random.seed(20261205)
S = Sent
_orig_tr = Sent.tr


def _tr(self, text):
    import re as _re
    used = set()

    def rep(m):
        key, txt = m.group(1), m.group(2)
        if not txt: return ''
        for i, t in enumerate(self.toks):
            if t['hz'] == key and i not in used and t['col']:
                used.add(i); return '<span class="hw w%d">%s</span>' % (t['col'], txt)
        return txt
    return _re.sub(r'\{([^:{}]+):([^{}]*)\}', rep, text)


Sent.tr = _tr

# ---------- util
def shuf(opts, ans, why):
    perm = list(range(len(opts))); random.shuffle(perm)
    return [opts[i] for i in perm], perm.index(ans), [why[i] for i in perm]


def mq(q, opts, ans, why, tip, shuffle=True):
    if shuffle: opts, ans, why = shuf(opts, ans, why)
    return dict(q=q, opts=opts, ans=ans, why=[kw(w) for w in why], tip=tip)


def G(*sents): return [s.glyph() for s in sents]


# ---------- audio dipakai ulang dari kelas Listening minggu ini
LA = {
    'l3': ('Senin 30 Nov · Listening 3 (perkenalan diri)', 'listening-3/2026-11/audio/l3-zh.mp3', '../../listening-3/2026-11/listening-3_senin_30_11_2026.html'),
    'l5': ('Selasa 1 Des · Listening 5 (angka dan umur)', 'listening-5/2026-12/audio/l5-zh.mp3', '../../listening-5/2026-12/listening-5_selasa_1_12_2026.html'),
    'l7': ('Rabu 2 Des · Listening 7 (keluarga)', 'listening-7/2026-12/audio/l7-zh.mp3', '../../listening-7/2026-12/listening-7_rabu_2_12_2026.html'),
    'l9': ('Kamis 3 Des · Listening 9 (hari, tanggal, jam)', 'listening-9/2026-12/audio/l9-zh.mp3', '../../listening-9/2026-12/listening-9_kamis_3_12_2026.html'),
    'l11': ('Jumat 4 Des · Listening 11 (belanja dan harga)', 'listening-11/2026-12/audio/l11-zh.mp3', '../../listening-11/2026-12/listening-11_jumat_4_12_2026.html'),
}
COPY = []   # (sumber relatif root, tujuan di audio/)


def aud(k):
    lab, src, page = LA[k]
    dst = 'r3-%s-zh.mp3' % k
    COPY.append((src, dst))
    return ('<span style="display:block;margin:0 0 10px"><b lang="id">%s</b><audio controls preload="metadata" src="audio/%s" style="display:block;width:100%%;margin:6px 0 2px"></audio>'
            '<a class="dl" href="audio/%s" download>Unduh mp3</a> · <a href="%s">transkrip di kelas aslinya</a></span>') % (lab, dst, dst, page)


# =================== 1. LISTENING (5 soal, satu per hari)
def listening():
    qs = []
    # Senin: detail gabungan
    o = [S('大卫'), S('小红'), S('大卫 和 小红'), S('他们 都 不|bú 是')]
    qs.append(mq(aud('l3') + S('谁 是 学生 ？').glyph(), G(*o), 0,
        ['Benar. 大卫 berkata “我是学生”, sedangkan 小红 menjawab “不，我是老师”. ' + ex(S('我 是 学生 。'), '{我:Aku} adalah {学生:pelajar}.'),
         '小红 mengatakan “我是老师” (guru), jadi dia bukan 学生. ' + ex(S('她 是 老师 。'), '{她:Dia} adalah {老师:guru}.'),
         'Hanya salah satu yang pelajar. 小红 adalah 老师. ' + ex(S('他 是 学生 ， 她 是 老师 。'), '{他:Dia} (pria) pelajar, {她:dia} (wanita) {老师:guru}.'),
         'Ada yang pelajar: 大卫 menyebut “我是学生”. ' + ex(S('他们 都 是 老师 。'), '{他们:Mereka} {都:semuanya} guru.')],
        'Tangkap kata 学生 dan 老师 beserta siapa yang mengucapkannya. Pertanyaan “谁” = siapa.'))
    # Selasa: angka telepon
    o = [S('八 六 五 ， 四 零 九 三'), S('八 六 五 ， 四 零 三 九'), S('八 五 六 ， 四 零 九 三'), S('六 八 五 ， 四 零 九 三')]
    qs.append(mq(aud('l5') + S('大卫 的 电话 是 多少 ？').glyph(), G(*o), 0,
        ['Benar. 大卫 berkata “我的电话是八六五，四零九三”: nomor telepon dibaca angka per angka. ' + ex(S('我 的 电话 是 八 六 五 。'), 'Nomor teleponku {八:delapan} {六:enam} {五:lima}.'),
         'Dua angka terakhir tertukar: 三九, padahal yang disebut 九三. Urutan angka nomor telepon tidak boleh dibalik. ' + ex(S('四 零 九 三'), '{四:Empat} {零:nol} {九:sembilan} {三:tiga}.'),
         'Angka depan tertukar: 五六, padahal yang disebut 六五. ' + ex(S('八 六 五'), '{八:Delapan} {六:enam} {五:lima}.'),
         'Angka pertama salah: nomor itu dimulai dari 八, bukan 六. ' + ex(S('六 八 五'), '{六:Enam} {八:delapan} {五:lima}.')],
        'Catat angkanya satu per satu saat audio diputar. 零 (líng) = nol.'))
    # Rabu: inferensi keluarga
    o = [S('大卫 家'), S('两 家 都 是 四 口 人'), S('小红 家'), S('两 家 都 是 五 口 人')]
    qs.append(mq(aud('l7') + S('谁 家 人 多 ？').glyph(), G(*o), 2,
        ['Keluarga 大卫 hanya empat orang (爸爸, 妈妈, 姐姐, 我), jadi bukan yang terbanyak. ' + ex(S('我 家 有 四 口 人 。'), '{我:Keluargaku} ada {四:empat} {口:orang}.'),
         'Jumlahnya tidak sama: 大卫 empat orang, 小红 lima orang. ' + ex(S('我 家 有 四 口 人 。'), '{我:Keluargaku} ada {四:empat} {口:orang}.'),
         'Benar. 小红 berkata “我家有五口人”, lebih banyak dari 大卫 (四口人). Soal ini perlu membandingkan dua angka. ' + ex(S('我 家 有 五 口 人 。'), '{我:Keluargaku} ada {五:lima} {口:orang}.'),
         'Keluarga 大卫 hanya empat orang, bukan lima. ' + ex(S('他 家 有 四 口 人 。'), '{他:Keluarganya} ada {四:empat} {口:orang}.')],
        'Soal tersirat: kedua angka disebut, tapi jawabannya harus kamu bandingkan sendiri. Tulis 4 dan 5 saat mendengar.'))
    # Kamis: inferensi hari kemarin
    o = [S('星期二'), S('星期三'), S('星期四'), S('星期五')]
    qs.append(mq(aud('l9') + S('昨天 星期 几 ？').glyph(), G(*o), 1,
        ['星期二 adalah dua hari sebelum hari ini. Hari ini 星期四, jadi kemarin bukan Selasa. ' + ex(S('今天 星期四 。'), '{今天:Hari ini} {星期四:Kamis}.'),
         'Benar. Hari ini 星期四 (Kamis, 3 Desember), jadi 昨天 = 星期三 (Rabu). Jawabannya tidak disebut, harus dihitung. ' + ex(S('昨天 星期三 。'), '{昨天:Kemarin} {星期三:Rabu}.'),
         '星期四 adalah hari ini, bukan kemarin. ' + ex(S('今天 星期四 。'), '{今天:Hari ini} {星期四:Kamis}.'),
         '星期五 adalah besok (明天), bukan kemarin. ' + ex(S('明天 星期五 。'), '{明天:Besok} {星期五:Jumat}.')],
        'Mundur satu hari dari hari ini: Kamis → Rabu. 昨天 = kemarin, 今天 = hari ini, 明天 = besok.'))
    # Jumat: inferensi hitung
    o = [S('两 块'), S('八 块'), S('十四 块'), S('四 块')]
    qs.append(mq(aud('l11') + S('小红 要 给 王先生 多少 钱 ？').glyph(), G(*o), 1,
        ['两块 adalah harga satu 那个 苹果, belum dikali jumlahnya. ' + ex(S('那个 两 块 一|yí 个 。'), '{那个:Yang itu} {两:dua} {块:kuai} {一:satu} {个:buah}.'),
         'Benar. 小红 membeli 四个 苹果 dengan harga 两块 per buah: 4 × 2 = 八块. Totalnya tidak disebut, jadi harus dihitung. ' + ex(S('四 个 两 块 ， 八 块 。'), '{四:Empat} {个:buah} {两:dua} {块:kuai}, {八:delapan} {块:kuai}.'),
         '十四块 tidak cocok: itu hasil 4 + 10 atau salah hitung. Harga dikali jumlah buah. ' + ex(S('十四 块 。'), '{十四:Empat belas} {块:kuai}.'),
         '四块 adalah jumlah buahnya (四个) ditulis sebagai uang, bukan total harga. ' + ex(S('四 个 苹果 。'), '{四:Empat} {个:buah} {苹果:apel}.')],
        'Harga satuan × jumlah = total. Catat dua angka: 两块 dan 四个.'))
    return dict(t='mcq', title='Listening: 5 soal dari audio kelas minggu ini (2 tersurat, 3 tersirat)',
                instr='Putar audio di tiap soal (dialog diputar dua kali, lalu pertanyaan kelas aslinya dibacakan; kerjakan soal yang tertulis di sini). Pembahasan muncul setelah menjawab. Transkrip lengkap ada di kelas aslinya (tautan di bawah audio).', qs=qs)


# =================== 2. READING (satu teks, 5 soal)
def reading():
    T = [
     (S('今天 十二月 四 号 ， 星期五 。'), '{今天:Hari ini} tanggal {十二月:12} {四:4}, hari {星期五:Jumat}.'),
     (S('我 叫 大卫 ， 今年 二十四 岁 。'), '{我:Namaku} {叫:bernama} {大卫:David}, {今年:tahun ini} {二十四:24} {岁:tahun}.'),
     (S('我 家 有 四 口 人 ： 爸爸 、 妈妈 、 姐姐 和 我 。'), '{我:Keluargaku} {家:}ada {四:empat} {口:orang}: {爸爸:ayah}, {妈妈:ibu}, {姐姐:kakak perempuan} {和:dan} aku.'),
     (S('我 没有 哥哥 ， 也 没有 弟弟 。'), '{我:Aku} {没有:tidak punya} {哥哥:kakak laki-laki}, {也:juga} tidak punya {弟弟:adik laki-laki}.'),
     (S('下午 ， 我 和 姐姐 去 水果店 。'), '{下午:Sore}, aku dan {姐姐:kakak perempuanku} {去:pergi ke} {水果店:toko buah}.'),
     (S('苹果 三 块 五 一|yí 个 ， 我 买 两 个 。'), '{苹果:Apel} {三:tiga} {块:kuai} {五:lima} {一:satu} {个:buah}, {我:aku} {买:membeli} {两:dua} {个:buah}.'),
     (S('晚上 七 点 半 ， 我们 在 家 吃饭 。'), '{晚上:Malam} jam {七:tujuh} {半:setengah} (19.30), {我们:kami} {在:di} {家:rumah} {吃饭:makan}.'),
    ]
    # kata dengan tanda "{家:}" kosong tidak valid -> bersihkan
    html_t = '<h3 lang="id">Bacaan: Hari Jumat David</h3><p class="instr" lang="id">Baca teks pendek ini (kata dan pola dari kelas minggu ini), lalu jawab 5 soal. Tombol Pinyin dan Terjemahan di atas menyembunyikan bantuan.</p>'
    for s, t in T:
        t = t.replace('{家:}', '')
        html_t += '<div class="exl"><div class="zhq">%s</div><div class="gloss" lang="id">%s</div></div>' % (s.glyph(), s.tr(t))
    qs = []
    o = [S('二十 岁'), S('二十四 岁'), S('二十五 岁'), S('三十四 岁')]
    qs.append(mq(S('大卫 今年 多大 ？').glyph(), G(*o), 1,
        ['二十岁 tidak ada di teks. Usia 大卫 disebut jelas: 二十四. ' + ex(S('我 今年 二十 岁 。'), '{我:Aku} {今年:tahun ini} {二十:20} {岁:tahun}.'),
         'Benar. Teks: “我叫大卫，今年二十四岁”. ' + ex(S('我 今年 二十四 岁 。'), '{我:Aku} {今年:tahun ini} {二十四:24} {岁:tahun}.'),
         '二十五 adalah umur 小红 di kelas Selasa, bukan umur 大卫 di teks ini. ' + ex(S('我 今年 二十五 岁 。'), '{我:Aku} {今年:tahun ini} {二十五:25} {岁:tahun}.'),
         '三十四 = 34; teks menyebut 二十四 (24). ' + ex(S('我 今年 三十 岁 。'), '{我:Aku} {今年:tahun ini} {三十:30} {岁:tahun}.')],
        'Umur = 今年 + angka + 岁. 二十四 = 二 + 十 + 四.'))
    o = [S('三 口 人'), S('四 口 人'), S('五 口 人'), S('六 口 人')]
    qs.append(mq(S('大卫 家 有 几 口 人 ？').glyph(), G(*o), 1,
        ['Hitung lagi: 爸爸, 妈妈, 姐姐, 我 = empat, bukan tiga. ' + ex(S('我 家 有 三 口 人 。'), '{我:Keluargaku} ada {三:tiga} {口:orang}.'),
         'Benar. Teks menyebut “我家有四口人” lalu empat anggotanya. ' + ex(S('我 家 有 四 口 人 。'), '{我:Keluargaku} ada {四:empat} {口:orang}.'),
         'Lima orang adalah keluarga 小红 di kelas Rabu, bukan keluarga 大卫. ' + ex(S('我 家 有 五 口 人 。'), '{我:Keluargaku} ada {五:lima} {口:orang}.'),
         'Teks tidak menyebut enam. Hitung nama yang ada: 爸爸, 妈妈, 姐姐, 我. ' + ex(S('我 家 有 六 口 人 。'), '{我:Keluargaku} ada {六:enam} {口:orang}.')],
        '口 = kata satuan anggota keluarga. Hitung orang yang disebut, jangan menebak.'))
    o = [S('有'), S('没有'), S('有 一 个'), S('不|bù 知道')]
    o = [S('有 弟弟'), S('没有 弟弟'), S('有 一 个 弟弟'), S('有 两 个 弟弟')]
    qs.append(mq(S('大卫 有 弟弟 吗 ？').glyph(), G(*o), 1,
        ['Teks menyatakan sebaliknya: “我没有弟弟”. ' + ex(S('我 有 弟弟 。'), '{我:Aku} punya {弟弟:adik laki-laki}.'),
         'Benar (tersirat): teks berkata “我没有哥哥，也没有弟弟”, jadi dia tidak punya adik laki-laki. ' + ex(S('我 没有 弟弟 。'), '{我:Aku} {没有:tidak punya} {弟弟:adik laki-laki}.'),
         'Tidak ada seorang adik laki-laki pun. ' + ex(S('我 有 一 个 弟弟 。'), '{我:Aku} punya {一:satu} {个:orang} {弟弟:adik laki-laki}.'),
         'Dua juga tidak ada: dia tidak punya adik laki-laki sama sekali. ' + ex(S('我 有 两 个 弟弟 。'), '{我:Aku} punya {两:dua} {个:orang} {弟弟:adik laki-laki}.')],
        '没有 + benda = tidak punya. Kata 也 (juga) di “也没有” menambah satu hal lagi yang tidak dipunyai.'))
    o = [S('三 块 五'), S('七 块'), S('五 块'), S('两 块')]
    qs.append(mq(S('大卫 买 两 个 苹果 ， 要 给 多少 钱 ？').glyph(), G(*o), 1,
        ['三块五 adalah harga satu buah, belum dikali dua. ' + ex(S('三 块 五 一|yí 个 。'), '{三:Tiga} {块:kuai} {五:lima} {一:satu} {个:buah}.'),
         'Benar (tersirat). 苹果 三块五 一个, beli 两个: 2 × 3,5 = 七块. Jumlah total tidak tertulis, harus dihitung. ' + ex(S('两 个 七 块 。'), '{两:Dua} {个:buah} {七:tujuh} {块:kuai}.'),
         '五块 = 5 yuan; itu bukan hasil 2 × 3,5. ' + ex(S('五 块 。'), '{五:Lima} {块:kuai}.'),
         '两块 adalah jumlah buah, bukan total harga. ' + ex(S('两 个 苹果 。'), '{两:Dua} {个:buah} {苹果:apel}.')],
        'Harga satuan × jumlah. Hitung 3,5 + 3,5 = 7.'))
    o = [S('在 家'), S('在 学校'), S('在 水果店'), S('在 朋友 家')]
    qs.append(mq(S('晚上 七 点 半 ， 大卫 在 哪里 ？').glyph(), G(*o), 0,
        ['Benar. Teks: “晚上七点半，我们在家吃饭”. 在 + tempat = berada di. ' + ex(S('我们 在 家 吃饭 。'), '{我们:Kami} {在:di} {家:rumah} {吃饭:makan}.'),
         'Teks tidak menyebut 学校 pada hari Jumat itu. ' + ex(S('我 去 学校 。'), '{我:Aku} {去:pergi ke} {学校:sekolah}.'),
         '水果店 dikunjungi 下午 (sore), bukan malam jam 7.30. ' + ex(S('下午 我 去 水果店 。'), '{下午:Sore} {我:aku} {去:pergi ke} {水果店:toko buah}.'),
         'Teks tidak menyebut rumah teman. Yang disebut: 在家 (di rumah sendiri). ' + ex(S('他 在 朋友 家 。'), '{他:Dia} {在:di} {朋友:teman} {家:rumah}.')],
        'Cocokkan keterangan waktu dengan tempatnya: 下午 → 水果店; 晚上七点半 → 在家.'))
    return [dict(t='html', html=html_t), dict(t='mcq', title='Reading: 5 soal', instr='Baca teks di atas dulu. Jawaban selalu ada di teks (atau dihitung dari angka di teks).', qs=qs)]


# =================== 3. VOCAB
def vocab():
    qs = []
    # 1 学生 (Senin)
    qs.append(mq(S('学生').glyph() + ' <span lang="id">artinya …</span>', ['pelajar, mahasiswa', 'guru', 'dokter', 'ayah'], 0,
        ['Benar. ' + ex(S('我 是 学生 。'), '{我:Aku} adalah {学生:pelajar}.'),
         '“Guru” adalah 老师, bukan 学生. ' + ex(S('她 是 老师 。'), '{她:Dia} adalah {老师:guru}.'),
         '“Dokter” adalah 医生. ' + ex(S('他 是 医生 。'), '{他:Dia} adalah {医生:dokter}.'),
         '“Ayah” adalah 爸爸. ' + ex(S('我 爸爸 是 老师 。'), '{我:Ayahku} {爸爸:}adalah guru.'.replace('{爸爸:}', ''))],
        'Pelajar = 学生; yang mengajar = 老师.'))
    # 2 名字
    qs.append(mq(S('你 叫 什么 ？').glyph() + ' <span lang="id">— kata yang cocok untuk “nama” (kata benda) adalah …</span>', G(S('名字'), S('什么'), S('老师'), S('朋友')), 0,
        ['Benar. 名字 = nama. ' + ex(S('你 叫 什么 名字 ？'), '{你:Kamu} {叫:bernama} {什么:apa} {名字:nama}? (Siapa namamu?)'),
         '什么 = apa; kata tanya, bukan “nama”. ' + ex(S('这个 是 什么 ？'), '{这个:Ini} {是:adalah} {什么:apa}?'),
         '老师 = guru. ' + ex(S('她 是 老师 。'), '{她:Dia} adalah {老师:guru}.'),
         '朋友 = teman. ' + ex(S('他 是 我 朋友 。'), '{他:Dia} adalah {朋友:temanku}.')],
        '名字 = nama; 叫 = bernama; 什么 = apa. “你叫什么名字？” = Siapa namamu?'))
    # 3 岁
    qs.append(mq(S('我 今年 二十四').glyph() + '<span class="blank"></span>' + S('。').glyph() + ' <span lang="id">Isi titik: “… tahun”.</span>', G(S('岁'), S('个'), S('口'), S('块')), 0,
        ['Benar. 岁 = tahun usia. ' + ex(S('我 今年 二十五 岁 。'), '{我:Aku} {今年:tahun ini} {二十五:25} {岁:tahun}.'),
         '个 untuk benda atau orang secara umum (三个苹果), bukan umur. ' + ex(S('我 买 三 个 苹果 。'), '{我:Aku} {买:membeli} {三:tiga} {个:buah} {苹果:apel}.'),
         '口 untuk anggota keluarga (四口人), bukan umur. ' + ex(S('我 家 有 四 口 人 。'), '{我:Keluargaku} ada {四:empat} {口:orang}.'),
         '块 untuk uang (三块五). ' + ex(S('三 块 五 。'), '{三:Tiga} {块:kuai} {五:lima}.')],
        'Umur: angka + 岁. Tanya umur: 你今年多大？'))
    # 4 口
    qs.append(mq('Kata satuan yang khas untuk menghitung jumlah <b>anggota keluarga</b> adalah …', G(S('口'), S('块'), S('岁'), S('点')), 0,
        ['Benar. 四口人 = keluarga empat orang. ' + ex(S('我 家 有 五 口 人 。'), '{我:Keluargaku} ada {五:lima} {口:orang}.'),
         '块 = satuan uang. ' + ex(S('两 块 五 。'), '{两:Dua} {块:kuai} {五:lima}.'),
         '岁 = umur. ' + ex(S('他 二十八 岁 。'), '{他:Dia} {二十八:28} {岁:tahun}.'),
         '点 = jam. ' + ex(S('现在 四 点 。'), '{现在:Sekarang} jam {四:empat}{点:}.'.replace('{点:}', ''))],
        '“Keluarga + jumlah” = 家 + 有 + angka + 口人.'))
    # 5 姐姐
    qs.append(mq('“Kakak perempuan” dalam bahasa Mandarin adalah …', G(S('姐姐'), S('妹妹'), S('哥哥'), S('弟弟')), 0,
        ['Benar. ' + ex(S('我 有 一 个 姐姐 。'), '{我:Aku} punya {一:satu} {个:orang} {姐姐:kakak perempuan}.'),
         '妹妹 = adik perempuan (lebih muda). ' + ex(S('我 有 一 个 妹妹 。'), '{我:Aku} punya {一:satu} {个:orang} {妹妹:adik perempuan}.'),
         '哥哥 = kakak laki-laki. ' + ex(S('我 有 一 个 哥哥 。'), '{我:Aku} punya {一:satu} {个:orang} {哥哥:kakak laki-laki}.'),
         '弟弟 = adik laki-laki. ' + ex(S('我 没有 弟弟 。'), '{我:Aku} {没有:tidak punya} {弟弟:adik laki-laki}.')],
        'Lebih tua: 哥哥 (pria), 姐姐 (wanita). Lebih muda: 弟弟 (pria), 妹妹 (wanita).'))
    # 6 昨天
    qs.append(mq('“Kemarin” dalam bahasa Mandarin adalah …', G(S('昨天'), S('今天'), S('明天'), S('现在')), 0,
        ['Benar. ' + ex(S('昨天 星期三 。'), '{昨天:Kemarin} {星期三:Rabu}.'),
         '今天 = hari ini. ' + ex(S('今天 星期四 。'), '{今天:Hari ini} {星期四:Kamis}.'),
         '明天 = besok. ' + ex(S('明天 星期五 。'), '{明天:Besok} {星期五:Jumat}.'),
         '现在 = sekarang (jam saat ini). ' + ex(S('现在 四 点 。'), '{现在:Sekarang} jam {四:empat}.')],
        '昨天 (zuó tiān) – 今天 (jīn tiān) – 明天 (míng tiān): kemarin – hari ini – besok.'))
    # 7 半
    qs.append(mq('Jam 07.30 diucapkan 七点 …', G(S('半'), S('号'), S('岁'), S('钱')), 0,
        ['Benar. 半 = setengah. ' + ex(S('晚上 七 点 半 。'), '{晚上:Malam} jam {七:tujuh} {点:}{半:setengah}.'.replace('{点:}', '')),
         '号 = tanggal (三号). ' + ex(S('今天 三 号 。'), '{今天:Hari ini} tanggal {三:tiga} {号:}.'.replace('{号:}', '')),
         '岁 = umur. ' + ex(S('他 二十八 岁 。'), '{他:Dia} {二十八:28} {岁:tahun}.'),
         '钱 = uang. ' + ex(S('我 没有 钱 。'), '{我:Aku} {没有:tidak punya} {钱:uang}.')],
        'Jam: angka + 点 (+ 半 untuk setengah). 三点半 = 03.30.'))
    # 8 便宜
    qs.append(mq(S('便宜').glyph() + ' <span lang="id">artinya …</span>', ['murah', 'mahal', 'terlalu', 'menjual'], 0,
        ['Benar. ' + ex(S('这个 苹果 很 便宜 。'), '{这个:Apel} {苹果:ini} {很:sangat} {便宜:murah}.'),
         '“Mahal” adalah 贵. ' + ex(S('这个 太 贵 了 。'), '{这个:Ini} {太:terlalu} {贵:mahal}.'),
         '“Terlalu” adalah 太. ' + ex(S('太 好 了 ！'), '{好:Bagus} {太:sekali}!'),
         '“Menjual” adalah 卖. ' + ex(S('他 卖 水果 。'), '{他:Dia} {卖:menjual} {水果:buah}.')],
        '便宜 (pián yi) murah; 贵 (guì) mahal.'))
    # 9 个 untuk apel
    qs.append(mq('我要两___苹果。 (Aku mau dua buah apel.)', G(S('个'), S('口'), S('岁'), S('点')), 0,
        ['Benar. 两个苹果. ' + ex(S('我 买 两 个 苹果 。'), '{我:Aku} {买:membeli} {两:dua} {个:buah} {苹果:apel}.'),
         '口 hanya untuk anggota keluarga. ' + ex(S('我 家 有 四 口 人 。'), '{我:Keluargaku} ada {四:empat} {口:orang}.'),
         '岁 hanya untuk umur. ' + ex(S('我 今年 二十 岁 。'), '{我:Aku} {今年:tahun ini} {二十:20} {岁:tahun}.'),
         '点 untuk jam. ' + ex(S('现在 三 点 。'), '{现在:Sekarang} jam {三:tiga}.')],
        'Benda umum → 个. Orang dalam keluarga → 口. Umur → 岁. Uang → 块.'))
    # 10 电话
    qs.append(mq('“Nomor telepon” memakai kata …', G(S('电话'), S('名字'), S('学校'), S('朋友')), 0,
        ['Benar. ' + ex(S('你 的 电话 是 多少 ？'), 'Nomor {电话:telepon}mu {多少:berapa}?'),
         '名字 = nama. ' + ex(S('你 叫 什么 名字 ？'), '{你:Kamu} {叫:bernama} {什么:apa} {名字:nama}?'),
         '学校 = sekolah. ' + ex(S('我 去 学校 。'), '{我:Aku} {去:pergi ke} {学校:sekolah}.'),
         '朋友 = teman. ' + ex(S('他 是 我 朋友 。'), '{他:Dia} adalah {朋友:temanku}.')],
        'Tanya nomor telepon: 你的电话是多少？ Jawab dengan angka satu per satu.'))
    mcq = dict(t='mcq', title='Pilihan ganda: kosakata minggu ini', instr='Satu kata dari tiap tema: perkenalan, angka dan umur, keluarga, waktu, belanja. Opsi sudah diacak.', qs=qs)

    def add(q, ans, show, e, hint, tip): return dict(q=q, ans=ans, show=show, e=kw(e), hint=hint, tip=tip)
    fills = [
        add('你叫什么___？', ['mingzi', '名字'], 'míng zi (名字)', '“Siapa namamu?” memakai 名字. ' + ex(S('你 叫 什么 名字 ？'), '{你:Kamu} {叫:bernama} {什么:apa} {名字:nama}?'), 'nama; hanzi atau pinyin', '叫 + nama. 你叫什么名字？'),
        add('今天十二月三___。', ['hao', '号'], 'hào (号)', 'Tanggal memakai 号 (lisan). ' + ex(S('今天 十二月 三 号 。'), '{今天:Hari ini} {十二月:Desember} {三:tiga} {号:tanggal}.'), 'tanggal; hanzi atau pinyin', 'Bulan + 月, tanggal + 号.'),
        add('这个苹果多少___？', ['qian', '钱'], 'qián (钱)', 'Tanya harga: 多少钱. ' + ex(S('这个 苹果 多少 钱 ？'), '{这个:Apel} {苹果:ini} {多少:berapa} {钱:harganya}?'), 'uang; hanzi atau pinyin', '多少钱？ = berapa harganya?'),
        add('我家有___口人。 (empat)', ['si', '四'], 'sì (四)', 'Jumlah + 口人. ' + ex(S('我 家 有 四 口 人 。'), '{我:Keluargaku} ada {四:empat} {口:orang}.'), 'empat; hanzi atau pinyin', 'Hitung anggota: 爸爸, 妈妈, 姐姐, 我.'),
        add('我没有哥哥，___没有弟弟。', ['ye', '也'], 'yě (也)', '也 = juga, di depan kata kerja. ' + ex(S('我 没有 哥哥 ， 也 没有 弟弟 。'), '{我:Aku} {没有:tidak punya} {哥哥:kakak laki-laki}, {也:juga} tidak punya {弟弟:adik laki-laki}.'), 'juga; hanzi atau pinyin', '也 selalu sebelum kata kerja: 也没有, 也是.'),
    ]
    fill = dict(t='fill', title='Isian: kosakata minggu ini', instr='Ketik hanzi atau pinyin tanpa nada, lalu Periksa.', qs=fills)
    return [mcq, fill]


# =================== 4. PELAFALAN
def W(hz, py): return word(hz, py)


def pron():
    def item(hz, py, arti, src, dst, n=None, extra=None):
        COPY.append((src, dst))
        rd = [[hz, py, arti]] + (extra or [])
        w = W(hz, py).glyph()
        return dict(w=w, m=arti, a='audio/' + dst, rd=rd, n=n) if n else dict(w=w, m=arti, a='audio/' + dst, rd=rd)
    words = [
        item('名字', 'míng zi', 'nama', 'vocab-2/2026-11/audio/v2-zh-w07.mp3', 'r3-v2-zh-w07.mp3', 'Senin. míng nada 2, zi netral.'),
        item('老师', 'lǎo shī', 'guru', 'vocab-2/2026-11/audio/v2-zh-w13.mp3', 'r3-v2-zh-w13.mp3', 'Senin. lǎo nada 3 (rendah) + shī nada 1 (tinggi datar).'),
        item('岁', 'suì', 'tahun (umur)', 'vocab-4/2026-12/audio/v4-zh-w15.mp3', 'r3-v4-zh-w15.mp3', 'Selasa. s- (lidah di belakang gigi) + nada 4.'),
        item('电话', 'diàn huà', 'telepon, nomor telepon', 'vocab-4/2026-12/audio/v4-zh-w19.mp3', 'r3-v4-zh-w19.mp3', 'Selasa. Dua nada 4 berurutan: turun tegas dua kali.'),
        item('哥哥', 'gē ge', 'kakak laki-laki', 'vocab-6/2026-12/audio/v6-zh-w05.mp3', 'r3-v6-zh-w05.mp3', 'Rabu. gē nada 1 tinggi datar; ge netral pendek.'),
        item('没有', 'méi yǒu', 'tidak punya, tidak ada', 'vocab-6/2026-12/audio/v6-zh-w13.mp3', 'r3-v6-zh-w13.mp3', 'Rabu. méi nada 2 naik; yǒu nada 3 rendah.'),
        item('今天', 'jīn tiān', 'hari ini', 'vocab-8/2026-12/audio/v8-zh-w01.mp3', 'r3-v8-zh-w01.mp3', 'Kamis. Dua nada 1: tinggi dan datar.'),
        item('星期', 'xīng qī', 'minggu, hari dalam seminggu', 'vocab-8/2026-12/audio/v8-zh-w06.mp3', 'r3-v8-zh-w06.mp3', 'Kamis. x- seperti “sy” ringan; q- berhembus.'),
        item('买', 'mǎi', 'membeli', 'vocab-10/2026-12/audio/v10-zh-w01.mp3', 'r3-v10-zh-w01.mp3', 'Jumat. Nada 3 rendah.'),
        item('贵', 'guì', 'mahal', 'vocab-10/2026-12/audio/v10-zh-w07.mp3', 'r3-v10-zh-w07.mp3', 'Jumat. g tanpa hembusan; -ui dibaca “uei”.'),
        item('便宜', 'pián yi', 'murah', 'vocab-10/2026-12/audio/v10-zh-w08.mp3', 'r3-v10-zh-w08.mp3', 'Jumat. yi netral, jangan dibaca “nyi”.'),
    ]
    pairs = []

    def pair(label, parts, src, dst, arti, n=None):
        COPY.append((src, dst))
        w = ' / '.join(W(h, p).glyph() for h, p, _ in parts)
        rd = [[h, p, a] for h, p, a in parts]
        d = dict(w=w, m=arti, a='audio/' + dst, rd=rd)
        if n: d['n'] = n
        return d
    pairs = [
        pair('', [('师', 'shī', 'guru (dalam 老师)'), ('是', 'shì', 'adalah')], 'vocab-2/2026-11/audio/v2-zh-pair1.mp3', 'r3-v2-zh-pair1.mp3', 'shī nada 1 vs shì nada 4', 'Senin. Dengar nada datar tinggi vs turun tegas.'),
        pair('', [('岁', 'suì', 'tahun (umur)'), ('睡', 'shuì', 'tidur')], 'vocab-4/2026-12/audio/v4-zh-pair2.mp3', 'r3-v4-zh-pair2.mp3', 'suì (s) vs shuì (sh)', 'Selasa. s ujung lidah di gigi; sh lidah ke belakang.'),
        pair('', [('没有', 'méi yǒu', 'tidak punya'), ('妹妹', 'mèi mei', 'adik perempuan')], 'vocab-6/2026-12/audio/v6-zh-pair1.mp3', 'r3-v6-zh-pair1.mp3', 'méi (nada 2) vs mèi (nada 4)', 'Rabu. Beda nada saja: naik vs turun.'),
        pair('', [('几点', 'jǐ diǎn', 'jam berapa'), ('七点', 'qī diǎn', 'jam tujuh')], 'vocab-8/2026-12/audio/v8-zh-pair2.mp3', 'r3-v8-zh-pair2.mp3', 'jǐ (tanpa hembusan) vs qī (berhembus)', 'Kamis. q berhembus, j tidak.'),
        pair('', [('买', 'mǎi', 'membeli'), ('卖', 'mài', 'menjual')], 'vocab-10/2026-12/audio/v10-zh-pair1.mp3', 'r3-v10-zh-pair1.mp3', '买 mǎi vs 卖 mài', 'Jumat. Nada 3 rendah vs nada 4 turun.'),
        pair('', [('贵', 'guì', 'mahal'), ('块', 'kuài', 'kuai (uang)')], 'vocab-10/2026-12/audio/v10-zh-pair2.mp3', 'r3-v10-zh-pair2.mp3', '贵 guì vs 块 kuài', 'Jumat. g tanpa hembusan, k berhembus.'),
    ]
    COPY.append(('vocab-6/2026-12/audio/v6-zh-nada.mp3', 'r3-v6-zh-nada.mp3'))
    nada = dict(w='妈妈 / 麻烦 / 马上 / 骂人', m='empat nada pada bunyi ma', a='audio/r3-v6-zh-nada.mp3', n='Latihan nada dengan kata nyata (bukan suku kata “ma” saja).',
                rd=[['妈妈', 'māma', 'ibu (nada 1)'], ['麻烦', 'máfan', 'merepotkan (nada 2; kata pembanding, di luar HSK 1)'],
                    ['马上', 'mǎshàng', 'segera (nada 3; kata pembanding, di luar HSK 1)'], ['骂人', 'mà rén', 'memarahi orang (nada 4; kata pembanding, di luar HSK 1)']])
    p1 = dict(t='pron', title='Dengar lalu tirukan: 11 kata dari kelas Senin sampai Jumat', instr='Putar, tirukan keras-keras, dan bandingkan dengan pinyin di bawah tiap kata. Audio sama dengan kelas aslinya (kata, jeda, kalimat contoh, jeda, kata lagi).', items=words)
    p2 = dict(t='pron', title='Nada dan pasangan bunyi yang mirip', instr='Dengarkan perbedaan tipis di tiap pasangan, lalu ulangi pelan-pelan.', items=[nada] + pairs)
    # tabel bunyi dan nada beraudio (dari Vocab 10)
    rows = ''
    for i, (jd, nar, ctoh, cat) in enumerate(FITUR, 1):
        dst = 'r3-v10-zh-fitur%d.mp3' % i
        COPY.append(('vocab-10/2026-12/audio/v10-zh-fitur%d.mp3' % i, dst))
        cs = ', '.join(hw(c, '%s %s' % (c, zhlib.LEX[c])) if c in zhlib.LEX else c for c in ctoh)
        rows += ('<tr><td lang="id">%s</td><td>%s</td><td lang="id">%s<br><audio controls preload="metadata" src="audio/%s" style="width:100%%;margin-top:6px"></audio><a class="dl" href="audio/%s" download>Unduh mp3</a></td></tr>'
                 % (jd, cs, cat, dst, dst))
    tabel = ('<h3 lang="id">Nada dan bunyi yang perlu dijaga (dengan audio)</h3><p class="instr" lang="id">Tiap baris punya audio contoh cara ngomongnya: narator menyebut fiturnya, contoh kata diucapkan dua kali dengan jeda untuk menirukan, lalu pembanding bila ada.</p>'
             '<div class="tw"><table><thead><tr><th>Fitur</th><th>Contoh</th><th>Catatan dan audio</th></tr></thead><tbody>%s</tbody></table></div>' % rows)
    chk = dict(t='pron', title='Daftar periksa pelafalan (dicentang sendiri)', instr='', items=[], check=[
        'Aku bisa membedakan nada 1, 2, 3, dan 4 pada pasangan 买 mǎi dan 卖 mài.',
        'Aku mengucapkan 你好 sebagai ní hǎo (nada 3 + nada 3, yang pertama naik).',
        'Aku mengubah 不 menjadi bú sebelum nada 4 (不是 bú shì, 不贵 bú guì).',
        'Aku membedakan s (岁 suì) dan sh (睡 shuì), dan j (几 jǐ) dengan q (七 qī).',
        'Aku membaca 一个 sebagai yí gè dan 两 sebagai liǎng.',
        'Aku menirukan satu kalimat contoh (mis. 这个多少钱？) dengan nada yang sama dengan audio.'])
    q = []
    q.append(mq('Kata mana yang bernada 4 (turun tegas)?', G(S('卖'), S('买'), S('钱'), S('元')), 0,
        ['Benar. 卖 mài nada 4. ' + ex(S('他 卖 水果 。'), '{他:Dia} {卖:menjual} {水果:buah}.'),
         '买 mǎi nada 3 (rendah). ' + ex(S('我 买 苹果 。'), '{我:Aku} {买:membeli} {苹果:apel}.'),
         '钱 qián nada 2 (naik). ' + ex(S('我 没有 钱 。'), '{我:Aku} {没有:tidak punya} {钱:uang}.'),
         '元 yuán nada 2 (naik). ' + ex(S('这个 苹果 五 元 。'), '{这个:Apel} {苹果:ini} {五:lima} {元:yuan}.')],
        '买 (membeli) nada 3, 卖 (menjual) nada 4. Bedanya hanya pada nada.'))
    q.append(mq('“你好” diucapkan …', ['ní hǎo', 'nǐ hǎo (keduanya nada 3 penuh)', 'nì hǎo', 'nī hǎo'], 0,
        ['Benar. Dua nada 3 berurutan: yang pertama dibaca nada 2. Pinyin tetap ditulis nǐ hǎo. ' + ex(S('你好 ！ 我 叫 大卫 。'), '{你好:Halo}! {我:Namaku} {叫:bernama} {大卫:David}.'),
         'Dua nada 3 penuh berurutan sulit dan tidak dipakai; yang pertama menjadi nada 2.',
         'Nada 4 pada nǐ salah: nǐ bukan nada turun.', 'Nada 1 (datar tinggi) salah: nǐ aslinya nada 3.'],
        'Aturan: 3 + 3 → 2 + 3. Contoh lain: 水果 (shuí guǒ), 老板.'))
    q.append(mq('“一个” diucapkan …', ['yí gè', 'yī gè', 'yǐ gè', 'yì gè'], 0,
        ['Benar. 一 sebelum nada 4 (gè) berubah menjadi nada 2: yí gè. ' + ex(S('我 买 一|yí 个 苹果 。'), '{我:Aku} {买:membeli} {一:satu} {个:buah} {苹果:apel}.'),
         'yī (nada 1) dipakai saat menghitung atau di akhir kata, bukan sebelum 个.', 'Nada 3 tidak dipakai untuk 一.', 'yì (nada 4) dipakai sebelum nada 1, 2, 3, bukan sebelum nada 4.'],
        '一 + nada 4 → yí. 一 + nada 1/2/3 → yì. Sendirian atau hitungan: yī.'))
    q.append(mq('“不是” diucapkan …', ['bú shì', 'bù shì', 'bǔ shì', 'bū shì'], 0,
        ['Benar. 不 sebelum nada 4 berubah menjadi bú. ' + ex(S('我 不|bú 是 老师 。'), '{我:Aku} {不:bukan} {是:}{老师:guru}.'.replace('{是:}', '')),
         'bù adalah nada asli 不, tetapi sebelum nada 4 menjadi bú.', 'Nada 3 tidak dipakai untuk 不.', 'Nada 1 tidak dipakai untuk 不.'],
        '不 + nada 4 → bú. Contoh: 不是, 不要, 不贵.'))
    q.append(mq('Beda 贵 (guì) dan 块 (kuài) pada bunyi awal ialah …', ['g tanpa hembusan, k berhembus', 'g berhembus, k tanpa hembusan', 'Keduanya sama, hanya nada berbeda', 'g dibaca “j”, k dibaca “q”'], 0,
        ['Benar. Taruh telapak tangan di depan mulut: k (块) terasa hembusan, g (贵) tidak.', 'Terbalik: yang berhembus adalah k, bukan g.', 'Bukan hanya nada: bunyi awalnya berbeda (g vs k).', 'g dan k tidak berubah jadi j dan q; itu pasangan lain (j vs q).'],
        'Berhembus: p, t, k, q, c, ch. Tanpa hembusan: b, d, g, j, z, zh.'))
    q.append(mq('Pasangan yang dibedakan terutama oleh <b>s vs sh</b> adalah …', ['岁 suì – 睡 shuì', '几 jǐ – 七 qī', '买 mǎi – 卖 mài', '没有 méi yǒu – 妹妹 mèi mei'], 0,
        ['Benar. s- (suì) ujung lidah di belakang gigi; sh- (shuì) lidah agak ke belakang.', '几 jǐ dan 七 qī berbeda pada j (tanpa hembusan) dan q (berhembus).', '买 dan 卖 hanya berbeda nada (3 vs 4).', 'méi dan mèi hanya berbeda nada (2 vs 4).'],
        'Tiga kelompok yang sering tertukar: s/sh, j/q, g/k.'))
    return dict(tabel=dict(t='html', html=tabel), p1=p1, p2=p2, chk=chk, mcq=dict(t='mcq', title='Pilihan ganda: pelafalan', instr='Pembahasan muncul setelah menjawab.', qs=q))


# =================== 5. GRAMMAR
def grammar():
    q = []
    q.append(mq('Kalimat tanya ya/tidak yang benar: 你是学生___？', ['吗', '呢', '吧', '了'], 0,
        ['Benar. 吗 di akhir kalimat berita mengubahnya jadi pertanyaan ya/tidak. ' + ex(S('你 是 学生 吗 ？'), '{你:Kamu} {是:adalah} {学生:pelajar}?'),
         '呢 dipakai untuk “dan kamu?” atau “di mana?”, bukan pertanyaan ya/tidak. ' + ex(S('我 是 学生 ， 你 呢 ？'), '{我:Aku} {是:adalah} {学生:pelajar}, {你:kamu} bagaimana?'),
         '吧 menyarankan atau menebak. ' + ex(S('我们 去 吧 。'), '{我们:Kita} {去:pergi} saja.'),
         '了 menandai perubahan atau selesai, bukan tanya.' + ' ' + ex(S('太 贵 了 。'), '{太:Terlalu} {贵:mahal}.')],
        'Berita + 吗 = tanya ya/tidak. 你呢？ = dan kamu?  (Formal: 您是老师吗？ Sehari-hari: 你是老师吧？)'))
    q.append(mq('我是学生，他___是学生。 (dia juga pelajar)', ['也', '都', '不|bù', '和'], 0,
        ['Benar. 也 = juga; letaknya sebelum kata kerja. ' + ex(S('我 是 学生 ， 他 也 是 学生 。'), '{我:Aku} {是:adalah} {学生:pelajar}, {他:dia} {也:juga} pelajar.'),
         '都 = semuanya (dengan subjek jamak: 他们都是学生). ' + ex(S('他们 都 是 学生 。'), '{他们:Mereka} {都:semuanya} {是:adalah} {学生:pelajar}.'),
         '不 = bukan; artinya berlawanan. ' + ex(S('他 不|bú 是 学生 。'), '{他:Dia} {不:bukan} {是:}pelajar.'.replace('{是:}', '')),
         '和 = dan, menghubungkan benda atau orang, bukan menambahkan kata kerja. ' + ex(S('爸爸 和 妈妈 。'), '{爸爸:Ayah} {和:dan} {妈妈:ibu}.')],
        'Subjek tunggal + 也 + kata kerja. Subjek jamak + 都 + kata kerja.'))
    q.append(mq('Cara bertanya umur teman sebaya adalah …', ['你 今年 多大 ？', '你 今年 多少 钱 ？', '你 今年 几 口 人 ？', '你 今年 几 点 ？'], 0,
        ['Benar. 多大 = berapa umurnya. ' + ex(S('你 今年 多大 ？'), '{你:Kamu} {今年:tahun ini} {多大:berapa umurnya}?'),
         '多少钱 = berapa harganya, bukan umur. ' + ex(S('这个 多少 钱 ？'), '{这个:Ini} {多少:berapa} {钱:harganya}?'),
         '几口人 = berapa orang (anggota keluarga). ' + ex(S('你 家 有 几 口 人 ？'), '{你:Keluargamu} {家:}ada {几:berapa} {口:orang}?'.replace('{家:}', '')),
         '几点 = jam berapa. ' + ex(S('现在 几 点 ？'), '{现在:Sekarang} {几:}jam berapa?'.replace('{几:}', ''))],
        'Tanya umur: 多大 (sebaya), 几岁 (anak kecil). Jawab: 我今年 + angka + 岁.'))
    q.append(mq('“Aku tidak punya adik laki-laki.” → 我___有弟弟。', ['没', '不|bù', '也', '很'], 0,
        ['Benar. 有 dinegasikan dengan 没: 没有. ' + ex(S('我 没有 弟弟 。'), '{我:Aku} {没有:tidak punya} {弟弟:adik laki-laki}.'),
         '不 tidak dipakai untuk menegasikan 有: bukan 不有. ' + ex(S('我 不|bú 是 老师 。'), '{我:Aku} {不:bukan} {老师:guru}.'),
         '也 = juga; tidak menegasikan. ' + ex(S('我 也 有 哥哥 。'), '{我:Aku} {也:juga} punya {哥哥:kakak laki-laki}.'),
         '很 = sangat, bukan negasi. ' + ex(S('这个 很 贵 。'), '{这个:Ini} {很:sangat} {贵:mahal}.')],
        '有 → 没有. Kata kerja/sifat lain → 不.'))
    q.append(mq('我家有爸爸、妈妈___我。 (… dan aku)', ['和', '也', '都', '吗'], 0,
        ['Benar. 和 menghubungkan benda atau orang: A 和 B. ' + ex(S('爸爸 和 妈妈 。'), '{爸爸:Ayah} {和:dan} {妈妈:ibu}.'),
         '也 = juga, bukan penghubung antar benda. ' + ex(S('我 也 是 学生 。'), '{我:Aku} {也:juga} {是:}pelajar.'.replace('{是:}', '')),
         '都 = semuanya. ' + ex(S('我们 都 是 学生 。'), '{我们:Kami} {都:semuanya} {是:}pelajar.'.replace('{是:}', '')),
         '吗 = penanda tanya, bukan “dan”. ' + ex(S('你 好 吗 ？'), '{你:Kamu} {好:baik} apa kabar?')],
        'Daftar orang: A、B 和 C. 和 hanya sebelum item terakhir.'))
    o = [S('我们 明天 晚上 七 点 半 吃饭 。'), S('我们 吃饭 明天 晚上 七 点 半 。'), S('我们 七 点 半 晚上 明天 吃饭 。'), S('我们 晚上 明天 七 点 半 吃饭 。')]
    q.append(mq('Urutan yang benar untuk “Kita makan besok malam jam 7.30”:', G(*o), 0,
        ['Benar. Keterangan waktu besar → kecil (明天 → 晚上 → 七点半) dan sebelum kata kerja. ' + ex(S('我们 明天 晚上 七 点 半 吃饭 。'), '{我们:Kami} {明天:besok} {晚上:malam} {七:jam tujuh} {半:setengah} {吃饭:makan}.'),
         'Keterangan waktu tidak ditaruh sesudah kata kerja dalam pola dasar HSK 1. ' + ex(S('我们 明天 去 学校 。'), '{我们:Kami} {明天:besok} {去:pergi ke} {学校:sekolah}.'),
         'Urutan terbalik (kecil → besar). Mandarin menyebut yang besar dulu: hari → bagian hari → jam. ' + ex(S('今天 下午 四 点 。'), '{今天:Hari ini} {下午:sore} jam {四:empat}.'),
         '晚上 harus sesudah 明天 (hari dulu, baru bagian hari). ' + ex(S('明天 晚上 。'), '{明天:Besok} {晚上:malam}.')],
        'Waktu di depan kata kerja, urut dari besar ke kecil.'))
    q.append(mq('这个苹果___贵了！ (terlalu mahal)', ['太', '不|bù', '没', '吗'], 0,
        ['Benar. 太 + sifat + 了 = terlalu …! ' + ex(S('这个 太 贵 了 ！'), '{这个:Ini} {太:terlalu} {贵:mahal}!'),
         '不 menegasikan, artinya jadi “tidak mahal”: 不贵. ' + ex(S('这个 不|bú 贵 。'), '{这个:Ini} {不:tidak} {贵:mahal}.'),
         '没 untuk 有 atau peristiwa lampau, bukan untuk sifat. ' + ex(S('我 没有 钱 。'), '{我:Aku} {没有:tidak punya} {钱:uang}.'),
         '吗 membuat pertanyaan, bukan “terlalu”. ' + ex(S('你 好 吗 ？'), '{你:Kamu} {好:baik} apa kabar?')],
        '太 … 了 adalah satu pola: 太好了, 太贵了, 太便宜了.'))
    q.append(mq('我要___个苹果。 (dua buah)', ['两', '二', '二十', '半'], 0,
        ['Benar. Di depan 个 “dua” = 两. ' + ex(S('我 买 两 个 苹果 。'), '{我:Aku} {买:membeli} {两:dua} {个:buah} {苹果:apel}.'),
         '二 dipakai dalam deretan angka (二十, 十二) atau nomor, bukan di depan 个. ' + ex(S('二十 个 苹果 。'), '{二十:Dua puluh} {个:buah} {苹果:apel}.'),
         '二十 = 20; terlalu banyak untuk “dua”. ' + ex(S('我 今年 二十 岁 。'), '{我:Aku} {今年:tahun ini} {二十:20} {岁:tahun}.'),
         '半 = setengah, bukan angka dua. ' + ex(S('三 点 半 。'), '{三:Tiga} {点:}{半:setengah}.'.replace('{点:}', ''))],
        'Dua di depan penggolong: 两个, 两块. Dua dalam deret/nomor: 二十, 十二, 二.'))
    mcq = dict(t='mcq', title='Pilihan ganda: pola grammar minggu ini', instr='Pola dari Senin sampai Jumat: 吗/呢, 也/都, 多大, 没有, 和, urutan waktu, 太…了, 两 vs 二.', qs=q)

    def add(q, ans, show, e, hint, tip): return dict(q=q, ans=ans, show=show, e=kw(e), hint=hint, tip=tip)
    fills = [
        add('你家有___口人？ (berapa)', ['ji', '几'], 'jǐ (几)', 'Tanya jumlah kecil: 几. ' + ex(S('你 家 有 几 口 人 ？'), '{你:Keluargamu} {家:}ada {几:berapa} {口:orang}?'.replace('{家:}', '')), 'hanzi atau pinyin', '几 + 口人 = berapa orang (keluarga).'),
        add('我___有哥哥。 (tidak punya)', ['mei', '没'], 'méi (没)', '有 → 没有. ' + ex(S('我 没有 哥哥 。'), '{我:Aku} {没有:tidak punya} {哥哥:kakak laki-laki}.'), 'hanzi atau pinyin', '有 dinegasikan dengan 没.'),
        add('现在三点___。 (setengah, 03.30)', ['ban', '半'], 'bàn (半)', '半 = setengah. ' + ex(S('现在 三 点 半 。'), '{现在:Sekarang} {三:tiga} {点:jam} {半:setengah}.'), 'hanzi atau pinyin', '三点半 = 03.30.'),
        add('这个苹果___块五。 (dua kuai lima)', ['liang', '两'], 'liǎng (两)', 'Di depan 块 “dua” = 两. ' + ex(S('两 块 五 。'), '{两:Dua} {块:kuai} {五:lima}.'), 'hanzi atau pinyin', '两块, 两个; 二十, 十二.'),
        add('这个太贵___！', ['le', '了'], 'le (了)', 'Pola 太…了. ' + ex(S('太 贵 了 ！'), '{太:Terlalu} {贵:mahal}!'), 'hanzi atau pinyin', '太好了, 太贵了.'),
    ]
    fill = dict(t='fill', title='Isian: grammar', instr='Ketik hanzi atau pinyin tanpa nada, lalu Periksa.', qs=fills)
    return [mcq, fill]


# =================== 6. WRITING
def writing():
    m = S('你好 ！ 我 叫 小明 ， 我 是 中国人 。 我 今年 二十 岁 。 我 家 有 四 口 人 ： 爸爸 、 妈妈 、 姐姐 和 我 。 明天 我 去 水果店 ， 苹果 很 便宜 。')
    tr = '{你好:Halo}! {我:Namaku} {叫:bernama} {小明:}Xiaoming, {我:aku} {是:adalah} orang {中国人:Tiongkok}. {我:Tahun ini} {今年:}umurku {二十:20} {岁:tahun}. {我:Keluargaku} ada {四:empat} {口:orang}: {爸爸:ayah}, {妈妈:ibu}, {姐姐:kakak perempuan} {和:dan} aku. {明天:Besok} aku {去:pergi ke} {水果店:toko buah}, {苹果:apel} {很:sangat} {便宜:murah}.'
    tr = tr.replace('{小明:}', '').replace('{我:Tahun ini} {今年:}umurku', '{今年:Tahun ini} umurku').replace('{我:Keluargaku} ada', 'Keluargaku ada').replace('{我:aku} {是:adalah}', 'aku {是:adalah}').replace('{我:Namaku} {叫:bernama}', '{我:Namaku} {叫:}').replace('{叫:}', '')
    prompt = ('Perkenalkan dirimu kepada teman baru dalam 3 sampai 6 kalimat sederhana: (1) 我叫 + namamu dan 我是 + asalmu (mis. 我是中国人), (2) umur: 我今年 + angka + 岁, (3) keluarga: 我家有 + angka + 口人, (4) satu kalimat tentang besok atau belanja (mis. 明天我去水果店 atau 苹果很便宜). Pakai angka hanzi (一二三…), dan akhiri tiap kalimat dengan tanda baca (。！？).')
    copy = ('Tingkat: HSK 1 (Mandarin, Fase 1)\nKelas: Evaluasi Sabtu 5 Desember 2026 (Review 3), bagian Writing\nSoal: ' + prompt + '\n\nJawaban saya:\n{{ANSWER}}\n\n'
            'Tolong koreksi jawaban saya: tunjukkan setiap kesalahan beserta alasannya, tuliskan versi perbaikannya (hanzi plus pinyin), beri skor per kriteria (isi, pola, kosakata, hanzi dan tanda baca), dan beri 3 catatan prioritas untuk latihan berikutnya.')
    try:
        trh = m.tr(tr)
    except KeyError:
        trh = m.tr_plain(tr)
    return dict(t='writing', title='Writing: perkenalan diri dan keluarga', level='HSK 1: 3 sampai 6 kalimat sederhana', prompt=prompt, placeholder='Contoh awal: 你好！我叫……',
        checks=[dict(label='3 sampai 6 kalimat', kind='sent', min=3, max=6),
                dict(label='Menyebut nama (我叫)', kind='re', re='我叫'),
                dict(label='Menyebut umur (今年 … 岁)', kind='re', re='今年.*岁'),
                dict(label='Menyebut keluarga (我家有 … 口人)', kind='re', re='家有.*口人'),
                dict(label='Ada kalimat tentang besok atau belanja (明天, 去, 买, 苹果, 贵, 便宜)', kind='re', re='明天|去|买|苹果|贵|便宜'),
                dict(label='Berakhir dengan tanda baca (。！？)', kind='end')],
        model=m.glyph() + '<br><span class="ir" lang="id">' + trh + '</span><br><span class="ir">' + m.py + '</span>',
        rubric=['Isi (2 poin): memperkenalkan nama dan asal, umur, keluarga, dan satu kalimat tentang besok atau belanja.',
                'Pola (2 poin): 我叫…; 我是…人; 今年 + angka + 岁; 我家有 + angka + 口人; 没有 untuk “tidak punya”; 两 (bukan 二) di depan 个.',
                'Kosakata dan hanzi (1 poin): kata dari kelas minggu ini, angka hanzi, tanda baca 。！？ di akhir kalimat.'],
        copy=copy)


# =================== RAKIT
def build():
    L = listening(); R = reading(); V = vocab(); P = pron(); Gm = grammar(); W_ = writing()
    tabs = []
    # indeks blok per tab
    tabs.append(dict(id='ringkasan', label='Ringkasan', blocks=[None, None]))   # diisi sesudah
    tabs.append(dict(id='listening', label='1 · Listening', blocks=[L]))
    tabs.append(dict(id='reading', label='2 · Reading', blocks=R))
    tabs.append(dict(id='vocab', label='3 · Vocab', blocks=V))
    tabs.append(dict(id='lafal', label='4 · Pelafalan', blocks=[P['tabel'], P['p1'], P['p2'], P['chk'], P['mcq']]))
    tabs.append(dict(id='grammar', label='5 · Grammar', blocks=Gm))
    tabs.append(dict(id='writing', label='6 · Writing', blocks=[W_]))
    rows = [dict(label='Listening', key='listening-0', tip='putar ulang audio kelas Listening Senin sampai Jumat, catat angka dan hari saat mendengar.'),
            dict(label='Reading', key='reading-1', tip='baca ulang teks pelan-pelan dan hitung angka (harga, jumlah orang).'),
            dict(label='Vocab (pilihan ganda)', key='vocab-0', tip='buka lagi kartu kelas Vocab 2, 4, 6, 8, 10.'),
            dict(label='Vocab (isian)', key='vocab-1', tip='ulangi kata satuan (个, 口, 岁, 块) dan kata tanya.'),
            dict(label='Pelafalan', key='lafal-4', tip='dengarkan lagi pasangan bunyi dan nada di tab Pelafalan.'),
            dict(label='Grammar (pilihan ganda)', key='grammar-0', tip='baca ulang pola di Grammar+Writing 2, 4, 6, 8, 10.'),
            dict(label='Grammar (isian)', key='grammar-1', tip='ulangi pola 没有, 两 vs 二, 太…了.')]
    ring_html = ('<h3 lang="id">Evaluasi Sabtu: Mandarin HSK 1, minggu pertama</h3>'
                 '<p class="instr" lang="id">Pengulangan materi 30 November sampai 4 Desember 2026: perkenalan diri, angka dan umur, keluarga, hari dan jam, belanja dan harga. Tidak ada materi baru; semua kata dan pola sudah diajarkan di kelas Senin sampai Jumat. Enam bagian: Listening, Reading, Vocab, Pelafalan, Grammar, Writing. Skor total ada di atas, skor per bagian ada di bawah.</p>'
                 '<ul lang="id"><li>Listening: 5 soal dari audio kelas minggu ini.</li><li>Reading: satu teks pendek, 5 soal.</li><li>Vocab: 10 pilihan ganda dan 5 isian.</li><li>Pelafalan: audio kata, pasangan bunyi, tabel nada beraudio, daftar periksa, 6 soal.</li><li>Grammar: 8 pilihan ganda dan 5 isian.</li><li>Writing: 3 sampai 6 kalimat, cek mandiri, salin untuk dikoreksi Claude.</li></ul>')
    tabs[0]['blocks'] = [dict(t='html', html=ring_html), dict(t='sumry', title='Skor per bagian', instr='Writing dan daftar periksa pelafalan tidak punya skor otomatis.', rows=rows)]
    # kunci skor di JS: id tab + '-' + indeks blok
    # lafal: [tabel0, p1 1, p2 2, chk 3, mcq 4]; reading: [html 0, mcq 1]; vocab: [mcq 0, fill 1]
    sub = ('Evaluasi pengulangan, Sabtu 5 Desember 2026. Mandarin HSK 1: materi 30 November sampai 4 Desember (perkenalan, angka dan umur, keluarga, hari dan jam, belanja dan harga). '
           'Semua tipe soal: Listening, Reading, Vocab, Pelafalan, Grammar, dan Writing.')
    how = ['Kerjakan tiap tab berurutan. Audio Listening dan Pelafalan dipakai ulang dari kelas minggu ini.',
           'Jawaban salah dibahas lengkap: kenapa pilihanmu salah, jawaban benar, contoh dengan warna per kata, dan tip. Tombol Pinyin dan Terjemahan bisa dimatikan untuk menguji diri.',
           'Lihat tab Ringkasan untuk skor per bagian dan bagian yang masih lemah (di bawah 70%). Writing dikoreksi lewat Project Claude (tombol salin).']
    footer = ('Sumber/acuan: materi kelas Mandarin HSK 1 minggu ini di repo ini (Listening 3, 5, 7, 9, 11; Vocab 2, 4, 6, 8, 10; Grammar+Writing 2, 4, 6, 8, 10); level kata mengikuti silabus HSK 3.0 (2025), acuan daftar krmanik/HSK-3.0. '
              'Kata pembanding di tab Pelafalan (麻烦, 马上, 骂人) hanya untuk latihan nada dan ditandai di luar HSK 1. Audio: Kokoro TTS v1.1-zh (suara bawaan Mandarin), dipakai ulang dari kelas asalnya. Halaman dibuat dengan bantuan Claude.')
    data = {'tabs': tabs}
    shell = ROOT + '/vocab-10/2026-12/vocab-10_jumat_4_12_2026.html'
    os.makedirs(OUTD + '/audio', exist_ok=True)
    shell_data_page(shell, OUT, 'Review 3 · Mandarin HSK 1 · Evaluasi Sabtu 5 Des 2026', 'Review 3: Mandarin HSK 1 · Evaluasi Sabtu 5 Desember 2026', sub, how, footer, data)
    s = open(OUT, encoding='utf-8').read()
    open(OUT, 'w', encoding='utf-8').write(shell_patch.patch(s))
    for src, dst in dict.fromkeys(COPY):
        shutil.copyfile(ROOT + '/' + src, OUTD + '/audio/' + dst)
    print('ok', OUT, len(dict.fromkeys(COPY)), 'audio')


if __name__ == '__main__':
    build()
