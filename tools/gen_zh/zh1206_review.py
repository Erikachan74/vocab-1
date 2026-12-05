"""Evaluasi Minggu 6 Des 2026: Mandarin HSK 1 (review-5). Halaman data-shell + highlight per kata.
Jalankan: python3 zh1206_review.py  (hasil: review-5/2026-12/review-5_minggu_6_12_2026.html + audio/ salinan dari kelas minggu ini)."""
import sys, os, random, shutil, json, re
sys.path.insert(0, os.path.dirname(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'gen_review'))
import zhlib
from zhlib import *
from zh1204_s import *
import shell_patch

ROOT = '/home/claude/vocab-1'
OUTD = ROOT + '/review-5/2026-12'
OUT = OUTD + '/review-5_minggu_6_12_2026.html'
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
zhlib.LEX.update({'对不起': 'duì bu qǐ', '再见': 'zài jiàn', '少': 'shǎo', '睡': 'shuì', '女儿': 'nǚ ér', '十九': 'shí jiǔ', '十二': 'shí èr', '星期日': 'xīng qī rì', '这个': 'zhè ge', '那个': 'nà ge', '学校': 'xué xiào', '英国人': 'yīng guó rén', '美国人': 'měi guó rén', '二十八': 'èr shí bā', '二十五': 'èr shí wǔ', '十块': 'shí kuài', '一样': 'yí yàng', '一百': 'yì bǎi', '三十五': 'sān shí wǔ', '时候': 'shí hou'})
random.seed(20261206)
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
    dst = 'r5-%s-zh.mp3' % k
    COPY.append((src, dst))
    return ('<span style="display:block;margin:0 0 10px"><b lang="id">%s</b><audio controls preload="metadata" src="audio/%s" style="display:block;width:100%%;margin:6px 0 2px"></audio>'
            '<a class="dl" href="audio/%s" download>Unduh mp3</a> · <a href="%s">transkrip di kelas aslinya</a></span>') % (lab, dst, dst, page)


# =================== 1. LISTENING (5 soal, satu per hari; soal BARU, audio sama dengan kelas)
def listening():
    qs = []
    # Senin (tersirat)
    o = [S('他们 都 是 学生'), S('大卫 是 学生 ， 小红 是 老师'), S('他们 都 是 老师'), S('大卫 是 老师 ， 小红 是 学生')]
    qs.append(mq(aud('l3') + S('他们 都 是 学生 吗 ？').glyph(), G(*o), 1,
        ['Tidak. 小红 menjawab “不，我是老师”, jadi hanya 大卫 yang pelajar. ' + ex(S('他们 都 是 学生 。'), '{他们:Mereka} {都:semuanya} {是:adalah} {学生:pelajar}.'),
         'Benar (tersirat). 大卫 berkata “我是学生”, lalu 小红 berkata “不，我是老师”. Kesimpulannya tidak diucapkan utuh, harus kamu gabungkan. ' + ex(S('我 是 学生 ， 她 是 老师 。'), '{我:Aku} {是:adalah} {学生:pelajar}, {她:dia} {是:adalah} {老师:guru}.'),
         'Tidak ada yang bilang keduanya guru: 大卫 mengaku 学生. ' + ex(S('我 是 学生 。'), '{我:Aku} {是:adalah} {学生:pelajar}.'),
         'Peran tertukar. Yang pelajar 大卫, yang guru 小红. ' + ex(S('她 是 老师 。'), '{她:Dia} {是:adalah} {老师:guru}.')],
        'Catat dua jawaban terpisah (学生 dan 老师), lalu gabungkan. Jawaban “不” menolak pertanyaan.'))
    # Selasa (tersurat)
    o = [S('二十 岁'), S('二十四 岁'), S('二十五 岁'), S('三十五 岁')]
    qs.append(mq(aud('l5') + S('小红 今年 多大 ？').glyph(), G(*o), 2,
        ['二十岁 tidak disebut di percakapan. ' + ex(S('我 今年 二十 岁 。'), '{我:Aku} {今年:tahun ini} {二十:20} {岁:tahun}.'),
         '二十四 adalah umur 大卫, bukan 小红. ' + ex(S('我 今年 二十四 岁 。'), '{我:Aku} {今年:tahun ini} {二十四:24} {岁:tahun}.'),
         'Benar (tersurat). 小红 berkata “我二十五岁”. ' + ex(S('我 二十五 岁 。'), '{我:Aku} {二十五:25} {岁:tahun}.'),
         'Bukan 三十五: yang disebut 二十五. Dengar bagian pertama angkanya (二十 vs 三十). ' + ex(S('我 三十 岁 。'), '{我:Aku} {三十:30} {岁:tahun}.')],
        'Dua orang menyebut umur: 大卫 dulu (24), lalu 小红 (25). Perhatikan siapa yang bicara.'))
    # Rabu (tersirat)
    o = [S('有'), S('没有'), S('有 两 个'), S('不|bù 知道')]
    qs.append(mq(aud('l7') + S('小红 有 弟弟 吗 ？').glyph(), G(*o), 1,
        ['小红 hanya menyebut 哥哥 dan 妹妹, tidak ada 弟弟. ' + ex(S('我 有 弟弟 。'), '{我:Aku} {有:punya} {弟弟:adik laki-laki}.'),
         'Benar (tersirat). 小红 menyebut anggota keluarganya: 哥哥 dan 妹妹 (bersama ayah, ibu, dia = 5 orang), tidak ada 弟弟. Jawaban “tidak ada” disimpulkan dari daftar. ' + ex(S('我 没有 弟弟 。'), '{我:Aku} {没有:tidak punya} {弟弟:adik laki-laki}.'),
         'Tidak ada seorang pun 弟弟 di daftarnya. ' + ex(S('我 有 两 个 弟弟 。'), '{我:Aku} punya {两:dua} {个:orang} {弟弟:adik laki-laki}.'),
         'Bisa disimpulkan dari daftar anggota keluarga yang disebut utuh (jumlahnya sudah pas lima orang). ' + ex(S('我 家 有 五 口 人 。'), '{我:Keluargaku} ada {五:lima} {口:orang}.')],
        'Hitung: 爸爸 + 妈妈 + 哥哥 + 妹妹 + 小红 = 5 = 五口人. Karena jumlah sudah pas, tidak ada 弟弟.'))
    # Kamis (tersurat)
    o = [S('四 点 半'), S('明天 晚上 七 点 半'), S('今天 晚上 七 点'), S('明天 下午 四 点')]
    qs.append(mq(aud('l9') + S('他们 什么 时候 去 吃饭 ？').glyph(), G(*o), 1,
        ['四点半 tidak disebut. Yang berjam empat adalah waktu sekarang (下午四点). ' + ex(S('现在 下午 四 点 。'), '{现在:Sekarang} {下午:sore} jam {四:empat}.'),
         'Benar (tersurat). 小红 berkata “明天晚上七点半，我们去吃饭”. ' + ex(S('明天 晚上 七 点 半 去 吃饭 。'), '{明天:Besok} {晚上:malam} {七:jam tujuh} {半:setengah} {去:pergi} {吃饭:makan}.'),
         'Bukan malam ini: tanggal 3 itu hari ini, makan malamnya besok (星期五). ' + ex(S('今天 星期四 。'), '{今天:Hari ini} {星期四:Kamis}.'),
         'Jam 4 sore adalah waktu sekarang, bukan waktu makan. ' + ex(S('现在 下午 四 点 。'), '{现在:Sekarang} {下午:sore} jam {四:empat}.')],
        '时候 = waktu. Cocokkan tiga unsur: hari (明天), bagian hari (晚上), jam (七点半).'))
    # Jumat (tersirat)
    o = [S('三 块 五 一|yí 个 的'), S('两 块 一|yí 个 的'), S('五 块 一|yí 个 的'), S('两 块 五 一|yí 个 的')]
    qs.append(mq(aud('l11') + S('小红 买 的 苹果 多少 钱 一 个 ？').glyph(), G(*o), 1,
        ['三块五 adalah harga apel pertama, yang dia tolak karena “太贵了”. ' + ex(S('太 贵 了 ！'), '{太:Terlalu} {贵:mahal}!'),
         'Benar (tersirat). 小红 menolak yang 三块五, bertanya “那个苹果呢？”, dijawab “那个两块一个”, lalu dia berkata “我要四个”. Jadi yang dibeli adalah yang 两块. ' + ex(S('那个 两 块 一|yí 个 。'), '{那个:Yang itu} {两:dua} {块:kuai} {一:satu} {个:buah}.'),
         'Tidak ada harga 五块 di percakapan. ' + ex(S('五 块 。'), '{五:Lima} {块:kuai}.'),
         'Tidak ada harga 两块五; yang disebut 两块 (dua kuai) saja. ' + ex(S('两 块 五 。'), '{两:Dua} {块:kuai} {五:lima}.')],
        'Soal tersirat: dia tidak menyebut harga yang dibeli, tapi pilihannya kelihatan dari urutan percakapan.'))
    return dict(t='mcq', title='Listening: 5 soal baru dari audio kelas minggu ini (2 tersurat, 3 tersirat)',
                instr='Putar audio di tiap soal (dialog diputar dua kali, lalu pertanyaan kelas aslinya dibacakan; kerjakan soal yang tertulis di sini). Pembahasan muncul setelah menjawab. Transkrip lengkap ada di kelas aslinya (tautan di bawah audio).', qs=qs)


# =================== 2. READING (satu teks, 5 soal)
def reading():
    T = [
     (S('今天 星期六 ， 十二月 五 号 。'), '{今天:Hari ini} {星期六:Sabtu}, tanggal {十二月:12} {五:5}.'),
     (S('我 叫 小红 ， 今年 二十五 岁 ， 我 是 老师 。'), '{我:Namaku} {叫:bernama} {小红:Xiaohong}, {今年:tahun ini} {二十五:25} {岁:tahun}, aku {是:adalah} {老师:guru}.'),
     (S('我 家 有 五 口 人 ： 爸爸 、 妈妈 、 哥哥 、 妹妹 和 我 。'), 'Keluargaku ada {五:lima} {口:orang}: {爸爸:ayah}, {妈妈:ibu}, {哥哥:kakak laki-laki}, {妹妹:adik perempuan} {和:dan} aku.'),
     (S('哥哥 今年 二十八 岁 ， 妹妹 十九 岁 。'), '{哥哥:Kakak laki-lakiku} {今年:tahun ini} {二十八:28} {岁:tahun}, {妹妹:adik perempuanku} {十九:19} {岁:tahun}.'),
     (S('上午 ， 我 和 妹妹 去 水果店 。'), '{上午:Pagi}, aku {和:dan} {妹妹:adikku} {去:pergi ke} {水果店:toko buah}.'),
     (S('苹果 两 块 五 一|yí 个 ， 太 便宜 了 ！ 我 买 四 个 ， 要 十 块 。'), '{苹果:Apel} {两:dua} {块:kuai} {五:lima} {一:satu} {个:buah}, {太:sangat} {便宜:murah}! Aku {买:membeli} {四:empat} {个:buah}, {要:harus bayar} {十:sepuluh} {块:kuai}.'),
     (S('晚上 七 点 ， 我 和 哥哥 在 家 吃饭 。'), '{晚上:Malam} jam {七:tujuh}, aku {和:dan} {哥哥:kakak laki-lakiku} {在:di} {家:rumah} {吃饭:makan}.'),
    ]
    html_t = '<h3 lang="id">Bacaan: Hari Sabtu Xiaohong</h3><p class="instr" lang="id">Baca teks pendek ini (kata dan pola dari kelas minggu ini), lalu jawab 5 soal. Tombol Pinyin dan Terjemahan di atas menyembunyikan bantuan.</p>'
    for s, t in T:
        html_t += '<div class="exl"><div class="zhq">%s</div><div class="gloss" lang="id">%s</div></div>' % (s.glyph(), s.tr(t))
    qs = []
    o = [S('二十五 岁'), S('二十八 岁'), S('十九 岁'), S('三十 岁')]
    qs.append(mq(S('小红 今年 多大 ？').glyph(), G(*o), 0,
        ['Benar (tersurat). Teks: “今年二十五岁”. ' + ex(S('我 今年 二十五 岁 。'), '{我:Aku} {今年:tahun ini} {二十五:25} {岁:tahun}.'),
         '二十八 adalah umur 哥哥, bukan 小红. ' + ex(S('哥哥 二十八 岁 。'), '{哥哥:Kakak laki-laki} {二十八:28} {岁:tahun}.'),
         '十九 adalah umur 妹妹. ' + ex(S('妹妹 十九 岁 。'), '{妹妹:Adik perempuan} {十九:19} {岁:tahun}.'),
         'Teks tidak menyebut 三十. ' + ex(S('我 三十 岁 。'), '{我:Aku} {三十:30} {岁:tahun}.')],
        'Cari kata 今年 di kalimat perkenalan; angka sesudahnya adalah umur.'))
    o = [S('四 口 人'), S('五 口 人'), S('六 口 人'), S('三 口 人')]
    qs.append(mq(S('小红 家 有 几 口 人 ？').glyph(), G(*o), 1,
        ['Hitung lagi: 爸爸, 妈妈, 哥哥, 妹妹, 我 = lima. ' + ex(S('我 家 有 四 口 人 。'), 'Keluargaku ada {四:empat} {口:orang}.'),
         'Benar. Teks menyebut “我家有五口人” lalu lima anggotanya. ' + ex(S('我 家 有 五 口 人 。'), 'Keluargaku ada {五:lima} {口:orang}.'),
         'Teks tidak menyebut enam. ' + ex(S('我 家 有 六 口 人 。'), 'Keluargaku ada {六:enam} {口:orang}.'),
         'Tiga terlalu sedikit; daftarnya ada lima nama. ' + ex(S('我 家 有 三 口 人 。'), 'Keluargaku ada {三:tiga} {口:orang}.')],
        'Hitung nama yang disebut, jangan menebak. 口 = satuan anggota keluarga.'))
    o = [S('哥哥'), S('妹妹'), S('一样 大'), S('小红')]
    qs.append(mq(S('哥哥 和 妹妹 ， 谁 大 ？').glyph(), G(*o), 0,
        ['Benar (tersirat). 哥哥 28 tahun, 妹妹 19 tahun; 28 lebih besar dari 19, jadi 哥哥 lebih tua. Kata “lebih tua” tidak ada di teks, kamu membandingkan dua angka. ' + ex(S('哥哥 二十八 岁 。'), '{哥哥:Kakak laki-laki} {二十八:28} {岁:tahun}.'),
         '妹妹 baru 19 tahun, lebih muda daripada 哥哥. ' + ex(S('妹妹 十九 岁 。'), '{妹妹:Adik perempuan} {十九:19} {岁:tahun}.'),
         'Umurnya berbeda (28 dan 19), jadi tidak sama. ' + ex(S('他们 都 二十 岁 。'), '{他们:Mereka} {都:sama-sama} {二十:20} {岁:tahun}.'),
         'Yang ditanya hanya 哥哥 dan 妹妹; 小红 (25) tidak ikut dibandingkan. ' + ex(S('我 二十五 岁 。'), '{我:Aku} {二十五:25} {岁:tahun}.')],
        '谁大？ = siapa yang lebih tua? Bandingkan angka 岁 kedua orang itu.'))
    o = [S('八 块'), S('十 块'), S('十二 块'), S('两 块 五')]
    qs.append(mq(S('小红 买 四 个 苹果 ， 要 多少 钱 ？').glyph(), G(*o), 1,
        ['八块 itu 4 × 2, padahal harga satu buah 两块五. ' + ex(S('四 个 八 块 。'), '{四:Empat} {个:buah} {八:delapan} {块:kuai}.'),
         'Benar. Teks menyebut “我买四个，要十块” (4 × 2,5 = 10). ' + ex(S('四 个 十 块 。'), '{四:Empat} {个:buah} {十:sepuluh} {块:kuai}.'),
         'Tidak ada 十二块 di teks; hitung ulang 2,5 + 2,5 + 2,5 + 2,5. ' + ex(S('十二 块 。'), '{十二:Dua belas} {块:kuai}.'),
         '两块五 adalah harga satu buah, belum dikali empat. ' + ex(S('两 块 五 一|yí 个 。'), '{两:Dua} {块:kuai} {五:lima} {一:satu} {个:buah}.')],
        'Total = harga satuan × jumlah. Kalau ragu, cek dengan kalimat terakhir di bagian belanja.'))
    o = [S('哥哥'), S('妹妹'), S('爸爸'), S('朋友')]
    qs.append(mq(S('晚上 七 点 ， 小红 和 谁 在 家 吃饭 ？').glyph(), G(*o), 0,
        ['Benar (tersurat). Teks: “晚上七点，我和哥哥在家吃饭”. ' + ex(S('我 和 哥哥 在 家 吃饭 。'), '{我:Aku} {和:dan} {哥哥:kakak laki-laki} {在:di} {家:rumah} {吃饭:makan}.'),
         '妹妹 pergi ke toko buah di pagi hari bersama 小红, bukan makan malam. ' + ex(S('我 和 妹妹 去 水果店 。'), '{我:Aku} {和:dan} {妹妹:adik} {去:pergi ke} {水果店:toko buah}.'),
         '爸爸 hanya disebut di daftar keluarga, tidak ikut makan malam di teks. ' + ex(S('我 爸爸 是 老师 。'), 'Ayahku adalah guru.'),
         'Tidak ada teman di teks. ' + ex(S('他 是 我 朋友 。'), '{他:Dia} {是:adalah} {朋友:temanku}.')],
        'Cocokkan keterangan waktu dengan orangnya: 上午 → 妹妹; 晚上七点 → 哥哥.'))
    return [dict(t='html', html=html_t), dict(t='mcq', title='Reading: 5 soal', instr='Baca teks di atas dulu. Jawaban ada di teks (atau dihitung/dibandingkan dari angka di teks).', qs=qs)]


# =================== 3. VOCAB
def vocab():
    qs = []
    qs.append(mq(S('认识').glyph() + ' <span lang="id">artinya …</span>', ['mengenal, berkenalan', 'membeli', 'tidur', 'menjual'], 0,
        ['Benar. ' + ex(S('认识 你 很 高兴 。'), '{认识:Berkenalan} {你:denganmu} {很:sangat} {高兴:senang}.'),
         '“Membeli” adalah 买. ' + ex(S('我 买 苹果 。'), '{我:Aku} {买:membeli} {苹果:apel}.'),
         '“Tidur” adalah 睡. ' + ex(S('他 睡 了 。'), '{他:Dia} {睡:tidur} {了:}.'.replace('{了:}', '')),
         '“Menjual” adalah 卖. ' + ex(S('他 卖 水果 。'), '{他:Dia} {卖:menjual} {水果:buah}.')],
        '认识你很高兴 = senang berkenalan denganmu. 认识 (rèn shi) berkenalan.'))
    qs.append(mq(S('高兴').glyph() + ' <span lang="id">artinya …</span>', ['senang', 'mahal', 'besar', 'sama-sama'], 0,
        ['Benar. ' + ex(S('我 很 高兴 。'), '{我:Aku} {很:sangat} {高兴:senang}.'),
         '“Mahal” adalah 贵. ' + ex(S('太 贵 了 ！'), '{太:Terlalu} {贵:mahal}!'),
         '“Besar” adalah 大. ' + ex(S('这个 很 大 。'), '{这个:Ini} {很:sangat} {大:besar}.'),
         '“Sama-sama” (membalas terima kasih) adalah 不客气. ' + ex(S('不客气|bú_kè_qi 。'), '{不客气:Sama-sama}.')],
        '高兴 (gāo xìng) senang. Pasangan: 认识你很高兴.'))
    qs.append(mq('“Tahun ini” dalam bahasa Mandarin adalah …', G(S('今年'), S('今天'), S('明天'), S('昨天')), 0,
        ['Benar. ' + ex(S('我 今年 二十四 岁 。'), '{我:Aku} {今年:tahun ini} {二十四:24} {岁:tahun}.'),
         '今天 = hari ini. ' + ex(S('今天 星期六 。'), '{今天:Hari ini} {星期六:Sabtu}.'),
         '明天 = besok. ' + ex(S('明天 星期天 。'), '{明天:Besok} {星期天:Minggu}.'),
         '昨天 = kemarin. ' + ex(S('昨天 星期五 。'), '{昨天:Kemarin} {星期五:Jumat}.')],
        '年 = tahun: 今年 (tahun ini). 天 = hari: 今天, 明天, 昨天.'))
    qs.append(mq('“Adik perempuan” dalam bahasa Mandarin adalah …', G(S('妹妹'), S('姐姐'), S('弟弟'), S('女儿')), 0,
        ['Benar. ' + ex(S('我 有 一 个 妹妹 。'), '{我:Aku} punya {一:satu} {个:orang} {妹妹:adik perempuan}.'),
         '姐姐 = kakak perempuan (lebih tua). ' + ex(S('我 有 一 个 姐姐 。'), '{我:Aku} punya {一:satu} {个:orang} {姐姐:kakak perempuan}.'),
         '弟弟 = adik laki-laki. ' + ex(S('我 没有 弟弟 。'), '{我:Aku} {没有:tidak punya} {弟弟:adik laki-laki}.'),
         '女儿 = anak perempuan (dari orang tuanya). ' + ex(S('她 有 一 个 女儿 。'), '{她:Dia} punya {一:satu} {个:orang} {女儿:anak perempuan}.')],
        'Lebih muda: 弟弟 (pria), 妹妹 (wanita). Lebih tua: 哥哥, 姐姐.'))
    qs.append(mq(S('现在 几 点 ？').glyph() + ' <span lang="id">— 现在 artinya …</span>', ['sekarang', 'hari ini', 'nanti', 'kemarin'], 0,
        ['Benar. ' + ex(S('现在 四 点 。'), '{现在:Sekarang} jam {四:empat}.'),
         '“Hari ini” adalah 今天. ' + ex(S('今天 星期六 。'), '{今天:Hari ini} {星期六:Sabtu}.'),
         '“Nanti” bukan 现在; 现在 justru waktu saat ini. ' + ex(S('我 现在 去 。'), '{我:Aku} {现在:sekarang} {去:pergi}.'),
         '“Kemarin” adalah 昨天. ' + ex(S('昨天 星期五 。'), '{昨天:Kemarin} {星期五:Jumat}.')],
        '现在几点？ = jam berapa sekarang? 现在 = saat ini.'))
    qs.append(mq('“Hari Minggu” dalam bahasa Mandarin adalah …', G(S('星期天'), S('星期六'), S('星期一'), S('星期五')), 0,
        ['Benar. 星期天 = Minggu (juga 星期日). ' + ex(S('星期天 我 在 家 。'), '{星期天:Hari Minggu} {我:aku} {在:di} {家:rumah}.'),
         '星期六 = Sabtu. ' + ex(S('星期六 我 去 水果店 。'), '{星期六:Hari Sabtu} {我:aku} {去:pergi ke} {水果店:toko buah}.'),
         '星期一 = Senin. ' + ex(S('星期一 我 去 学校 。'), '{星期一:Hari Senin} {我:aku} {去:pergi ke} {学校:sekolah}.'),
         '星期五 = Jumat. ' + ex(S('明天 星期五 。'), '{明天:Besok} {星期五:Jumat}.')],
        '星期 + 一 … 六 = Senin … Sabtu. Minggu khusus: 星期天.'))
    qs.append(mq(S('这个 苹果 太').glyph() + '<span class="blank"></span>' + S('了 ！').glyph() + ' <span lang="id">Isi titik: “mahal”.</span>', G(S('贵'), S('便宜'), S('少'), S('小')), 0,
        ['Benar. ' + ex(S('这个 太 贵 了 ！'), '{这个:Ini} {太:terlalu} {贵:mahal}!'),
         '便宜 = murah, lawan dari 贵. ' + ex(S('苹果 很 便宜 。'), '{苹果:Apel} {很:sangat} {便宜:murah}.'),
         '少 = sedikit. ' + ex(S('钱 很 少 。'), '{钱:Uang} {很:sangat} {少:sedikit}.'),
         '小 = kecil. ' + ex(S('这个 很 小 。'), '{这个:Ini} {很:sangat} {小:kecil}.')],
        '贵 (guì) mahal ↔ 便宜 (pián yi) murah.'))
    qs.append(mq('“Menjual” dalam bahasa Mandarin adalah …', G(S('卖'), S('买'), S('要'), S('给')), 0,
        ['Benar. ' + ex(S('他 卖 水果 。'), '{他:Dia} {卖:menjual} {水果:buah}.'),
         '买 = membeli (nada 3). 买 dan 卖 hampir sama, hanya nada dan bentuk huruf yang berbeda. ' + ex(S('我 买 苹果 。'), '{我:Aku} {买:membeli} {苹果:apel}.'),
         '要 = mau, ingin. ' + ex(S('我 要 两 个 。'), '{我:Aku} {要:mau} {两:dua} {个:buah}.'),
         '给 = memberi. ' + ex(S('给 您 。'), '{给:Ini} {您:untuk Anda}.')],
        '买 mǎi (membeli) vs 卖 mài (menjual): ingat 卖 punya 十 di atas, “jual lebih banyak”.'))
    qs.append(mq('Kata tanya untuk harga atau jumlah yang bisa besar: 这个___钱？', G(S('多少'), S('几'), S('什么'), S('谁')), 0,
        ['Benar. 多少钱 = berapa harganya. ' + ex(S('这个 多少 钱 ？'), '{这个:Ini} {多少:berapa} {钱:harganya}?'),
         '几 untuk jumlah kecil (几口人, 几点), bukan harga. ' + ex(S('你 家 有 几 口 人 ？'), 'Keluargamu ada {几:berapa} {口:orang}?'),
         '什么 = apa; “apa uang?” tidak masuk akal. ' + ex(S('你 叫 什么 名字 ？'), '{你:Kamu} {叫:bernama} {什么:apa} {名字:nama}?'),
         '谁 = siapa. ' + ex(S('他 是 谁 ？'), '{他:Dia} {是:adalah} {谁:siapa}?')],
        '多少 untuk jumlah/harga bebas; 几 untuk jumlah kecil (kira-kira di bawah 10).'))
    qs.append(mq('Membalas “谢谢！” dengan sopan: …', ['不客气', '对不起', '再见', '没关系'.replace('没关系', '你好')], 0,
        ['Benar. 不客气 = sama-sama, tidak usah sungkan. ' + ex(S('不客气|bú_kè_qi ， 给 您 。'), '{不客气:Sama-sama}, {给:ini} {您:untuk Anda}.'),
         '对不起 = maaf, bukan balasan terima kasih. ' + ex(S('对不起 ， 我 没有 钱 。'), 'Maaf, aku {没有:tidak punya} {钱:uang}.'.replace('{没有:tidak punya}', 'tidak punya')),
         '再见 = sampai jumpa. ' + ex(S('再见 ！'), '{再见:Sampai jumpa}!'),
         '你好 = halo, sapaan awal, bukan balasan terima kasih. ' + ex(S('你好 ！ 我 叫 大卫 。'), '{你好:Halo}! {我:Namaku} {叫:bernama} {大卫:David}.')],
        '谢谢 → 不客气. Sehari-hari boleh juga 没事 atau 不用谢 (di luar kelas ini).'))
    zhlib.LEX.update({'对不起': 'duì bu qǐ', '再见': 'zài jiàn', '少': 'shǎo', '睡': 'shuì', '女儿': 'nǚ ér', '十九': 'shí jiǔ', '十二': 'shí èr', '星期日': 'xīng qī rì'})
    mcq = dict(t='mcq', title='Pilihan ganda: kosakata minggu ini (soal baru)', instr='Kata-kata dari tema perkenalan, angka dan umur, keluarga, waktu, belanja. Opsi sudah diacak.', qs=qs)

    def add(q, ans, show, e, hint, tip): return dict(q=q, ans=ans, show=show, e=kw(e), hint=hint, tip=tip)
    fills = [
        add('我是美国___。 (orang Amerika)', ['ren', '人'], 'rén (人)', 'Kebangsaan = negara + 人. ' + ex(S('我 是 中国人 。'), '{我:Aku} {是:adalah} orang {中国人:Tiongkok}.'), 'orang; hanzi atau pinyin', '美国人, 中国人: negara + 人.'),
        add('现在下午四___。 (jam empat)', ['dian', '点'], 'diǎn (点)', 'Jam = angka + 点. ' + ex(S('现在 下午 四 点 。'), '{现在:Sekarang} {下午:sore} jam {四:empat}.'), 'jam; hanzi atau pinyin', '七点半 = 07.30.'),
        add('我家有爸爸、妈妈、哥哥___我。', ['he', '和'], 'hé (和)', 'A 和 B = A dan B. ' + ex(S('爸爸 和 妈妈 。'), '{爸爸:Ayah} {和:dan} {妈妈:ibu}.'), 'dan; hanzi atau pinyin', '和 hanya sebelum item terakhir.'),
        add('今天星期三，明___星期四。', ['tian', '天'], 'tiān (天)', '明天 = besok. ' + ex(S('明天 星期五 。'), '{明天:Besok} {星期五:Jumat}.'), 'hari; hanzi atau pinyin', '今天 – 明天 – 昨天.'),
        add('这个苹果两___一个。 (dua kuai)', ['kuai', '块'], 'kuài (块)', '块 = satuan uang lisan. ' + ex(S('两 块 五 一|yí 个 。'), '{两:Dua} {块:kuai} {五:lima} {一:satu} {个:buah}.'), 'kuai; hanzi atau pinyin', '三块五 = 3,5 yuan. Tulisan: 元.'),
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
        d = dict(w=w, m=arti, a='audio/' + dst, rd=rd)
        if n: d['n'] = n
        return d
    words = [
        item('学生', 'xué shēng', 'pelajar, mahasiswa', 'vocab-2/2026-11/audio/v2-zh-w12.mp3', 'r5-v2-zh-w12.mp3', 'Senin. x- desis tipis; sh- lidah agak melengkung; xué nada 2 naik.'),
        item('高兴', 'gāo xìng', 'senang', 'vocab-2/2026-11/audio/v2-zh-w15.mp3', 'r5-v2-zh-w15.mp3', 'Senin. gāo nada 1 tinggi datar; xìng nada 4 turun tegas.'),
        item('七', 'qī', 'tujuh', 'vocab-4/2026-12/audio/v4-zh-w07.mp3', 'r5-v4-zh-w07.mp3', 'Selasa. q- berhembus; nada 1 tinggi datar.'),
        item('零', 'líng', 'nol', 'vocab-4/2026-12/audio/v4-zh-w11.mp3', 'r5-v4-zh-w11.mp3', 'Selasa. líng nada 2 naik, akhiran -ng.'),
        item('妹妹', 'mèi mei', 'adik perempuan', 'vocab-6/2026-12/audio/v6-zh-w08.mp3', 'r5-v6-zh-w08.mp3', 'Rabu. mèi nada 4 turun; mei kedua netral pendek.'),
        item('谁', 'shéi', 'siapa', 'vocab-6/2026-12/audio/v6-zh-w16.mp3', 'r5-v6-zh-w16.mp3', 'Rabu. sh- lidah melengkung; nada 2 naik (juga dibaca shuí).'),
        item('昨天', 'zuó tiān', 'kemarin', 'vocab-8/2026-12/audio/v8-zh-w03.mp3', 'r5-v8-zh-w03.mp3', 'Kamis. zuó nada 2 naik; tiān nada 1 datar.'),
        item('晚上', 'wǎn shang', 'malam', 'vocab-8/2026-12/audio/v8-zh-w14.mp3', 'r5-v8-zh-w14.mp3', 'Kamis. wǎn nada 3 rendah; shang netral pendek.'),
        item('钱', 'qián', 'uang', 'vocab-10/2026-12/audio/v10-zh-w03.mp3', 'r5-v10-zh-w03.mp3', 'Jumat. q- berhembus; nada 2 naik.'),
        item('苹果', 'píng guǒ', 'apel', 'vocab-10/2026-12/audio/v10-zh-w10.mp3', 'r5-v10-zh-w10.mp3', 'Jumat. píng nada 2 naik; guǒ nada 3 rendah.'),
        item('谢谢', 'xiè xie', 'terima kasih', 'vocab-10/2026-12/audio/v10-zh-w19.mp3', 'r5-v10-zh-w19.mp3', 'Jumat. xiè nada 4 turun; xie kedua netral dan ringan.'),
    ]

    def pair(parts, src, dst, arti, n=None):
        COPY.append((src, dst))
        w = ' / '.join(W(h, p).glyph() for h, p, _ in parts)
        rd = [[h, p, a] for h, p, a in parts]
        d = dict(w=w, m=arti, a='audio/' + dst, rd=rd)
        if n: d['n'] = n
        return d
    pairs = [
        pair([('四', 'sì', 'empat'), ('十', 'shí', 'sepuluh'), ('是', 'shì', 'adalah')], 'vocab-4/2026-12/audio/v4-zh-pair1.mp3', 'r5-v4-zh-pair1.mp3', 'sì (s, nada 4) vs shí (sh, nada 2) vs shì (sh, nada 4)', 'Selasa. Tiga bunyi yang paling sering tertukar: s/sh dan nada 2 vs 4.'),
        pair([('口', 'kǒu', 'kata satuan keluarga; mulut'), ('狗', 'gǒu', 'anjing (kata pembanding, HSK 1)')], 'vocab-6/2026-12/audio/v6-zh-pair2.mp3', 'r5-v6-zh-pair2.mp3', 'kǒu (k, berhembus) vs gǒu (g, tanpa hembusan)', 'Rabu. Bunyi akhir sama, bunyi awal berbeda.'),
        pair([('四点', 'sì diǎn', 'jam empat'), ('十点', 'shí diǎn', 'jam sepuluh')], 'vocab-8/2026-12/audio/v8-zh-pair1.mp3', 'r5-v8-zh-pair1.mp3', 'sì diǎn vs shí diǎn', 'Kamis. s dengan nada 4 vs sh dengan nada 2.'),
        pair([('太', 'tài', 'terlalu'), ('大', 'dà', 'besar')], 'vocab-10/2026-12/audio/v10-zh-pair3.mp3', 'r5-v10-zh-pair3.mp3', 'tài (t berhembus) vs dà (d tanpa hembusan)', 'Jumat. Nada sama (4), bunyi awal berbeda.'),
        pair([('两块', 'liǎng kuài', 'dua kuai'), ('二十块', 'èr shí kuài', 'dua puluh kuai')], 'vocab-10/2026-12/audio/v10-zh-pair4.mp3', 'r5-v10-zh-pair4.mp3', '两块 vs 二十块', 'Jumat. 两 untuk “dua” di depan satuan; 二 dalam angka majemuk.'),
    ]
    COPY.append(('vocab-2/2026-11/audio/v2-zh-sandhi.mp3', 'r5-v2-zh-sandhi.mp3'))
    sandhi = dict(w='你好 / 不是', m='dua nada 3 berurutan dan 不 sebelum nada 4', a='audio/r5-v2-zh-sandhi.mp3', n='Sandhi nada dari Senin: nǐ hǎo dibaca ní hǎo; bù shì dibaca bú shì.',
                  rd=[['你好', 'nǐ hǎo (dibaca ní hǎo)', 'halo'], ['不是', 'bú shì', 'bukan, tidak adalah']])
    COPY.append(('vocab-4/2026-12/audio/v4-zh-sandhi.mp3', 'r5-v4-zh-sandhi.mp3'))
    sandhi2 = dict(w='一个 / 一百 / 一岁', m='perubahan nada 一', a='audio/r5-v4-zh-sandhi.mp3', n='Selasa. 一 + nada 4 → yí; 一 + nada 3 → yì.',
                   rd=[['一个', 'yí ge', 'satu buah / seorang'], ['一百', 'yì bǎi', 'seratus'], ['一岁', 'yí suì', 'satu tahun (umur)']])
    p1 = dict(t='pron', title='Dengar lalu tirukan: 11 kata lain dari kelas Senin sampai Jumat', instr='Putar, tirukan keras-keras, dan bandingkan dengan pinyin di bawah tiap kata. Audio sama dengan kelas aslinya (kata, jeda, kalimat contoh, jeda, kata lagi).', items=words)
    p2 = dict(t='pron', title='Pasangan bunyi mirip dan perubahan nada', instr='Dengarkan perbedaan tipis di tiap pasangan, lalu ulangi pelan-pelan.', items=[sandhi, sandhi2] + pairs)
    # tabel nada beraudio: dari kelas Vocab 8 (Kamis), audio fitur1-8 disalin
    sv8 = open(ROOT + '/vocab-8/2026-12/vocab-8_kamis_3_12_2026.html', encoding='utf-8').read()
    d8 = json.loads(re.search(r'<script type="application/json" id="data">(.*?)</script>', sv8, re.S).group(1))
    tab_html = [t for t in d8['tabs'] if t['id'] == 'lafal'][0]['blocks'][0]['html']
    for i in range(1, 9):
        COPY.append(('vocab-8/2026-12/audio/v8-zh-fitur%d.mp3' % i, 'r5-v8-zh-fitur%d.mp3' % i))
    tab_html = tab_html.replace('audio/v8-zh-fitur', 'audio/r5-v8-zh-fitur')
    assert 'r5-v8-zh-fitur8.mp3' in tab_html and tab_html.count('<audio') == 8, tab_html.count('<audio')
    tabel = tab_html.replace('Contoh hari ini', 'Contoh (kelas Kamis)').replace('hari ini', 'minggu ini')
    chk = dict(t='pron', title='Daftar periksa pelafalan (dicentang sendiri)', instr='', items=[], check=[
        'Aku bisa membedakan 四 sì, 十 shí, dan 是 shì (s vs sh, nada 2 vs 4).',
        'Aku mengucapkan 你好 sebagai ní hǎo dan 不是 sebagai bú shì.',
        'Aku membedakan j (几 jǐ) tanpa hembusan dan q (七 qī) dengan hembusan.',
        'Aku mengucapkan 一个 sebagai yí ge dan 一百 sebagai yì bǎi.',
        'Aku membaca 两块 liǎng kuài dan 二十块 èr shí kuài dengan benar.',
        'Aku menirukan satu kalimat contoh (mis. 现在几点？) dengan nada yang sama dengan audio.'])
    q = []
    q.append(mq('Pasangan mana yang dibedakan terutama oleh <b>k (berhembus) vs g (tanpa hembusan)</b>?', ['口 kǒu – 狗 gǒu', '四 sì – 十 shí', '买 mǎi – 卖 mài', '几 jǐ – 七 qī'], 0,
        ['Benar. k- berhembus, g- tidak (taruh telapak tangan di depan mulut). ' + ex(S('我 家 有 四 口 人 。'), 'Keluargaku ada {四:empat} {口:orang}.'),
         '四 dan 十 berbeda pada s vs sh, juga nada.', '买 dan 卖 hanya berbeda nada (3 vs 4).', '几 dan 七 berbeda pada j (tanpa hembusan) vs q (berhembus).'],
        'Tiga kelompok yang sering tertukar: s/sh, j/q, g/k. Berhembus: p, t, k, q, c, ch.'))
    q.append(mq('Dua nada 3 berurutan, misalnya 你好 nǐ hǎo, diucapkan …', ['ní hǎo (yang pertama naik)', 'nǐ hǎo (keduanya nada 3 penuh)', 'nì hǎo', 'nī hǎo'], 0,
        ['Benar. Dua nada 3 berurutan: yang pertama dibaca nada 2, pinyin tetap ditulis nǐ hǎo. ' + ex(S('你好 ！ 我 叫 小红 。'), '{你好:Halo}! {我:Namaku} {叫:bernama} {小红:Xiaohong}.'),
         'Dua nada 3 penuh sulit dan tidak dipakai.', 'Nada 4 pada nǐ salah.', 'Nada 1 salah: nǐ aslinya nada 3.'],
        'Aturan: 3 + 3 → 2 + 3. Contoh lain: 几点 → jí diǎn.'))
    q.append(mq('“一百” diucapkan …', ['yì bǎi', 'yí bǎi', 'yī bǎi', 'yǐ bǎi'], 0,
        ['Benar. 一 sebelum nada 3 (bǎi) dibaca yì (nada 4). ' + ex(S('一百 块 。'), '{一百:Seratus} {块:kuai}.'),
         'yí dipakai sebelum nada 4 (一个 yí ge, 一岁 yí suì), bukan sebelum nada 3.', 'yī dipakai saat menghitung atau di akhir kata.', 'Nada 3 tidak dipakai untuk 一.'],
        '一 + nada 4 → yí. 一 + nada 1/2/3 → yì. Sendirian atau hitungan: yī.'))
    q.append(mq('Beda 太 (tài) dan 大 (dà) pada bunyi awal ialah …', ['t berhembus, d tanpa hembusan', 't tanpa hembusan, d berhembus', 'Keduanya sama, hanya nada berbeda', 't dibaca “ch”, d dibaca “zh”'], 0,
        ['Benar. Taruh telapak tangan di depan mulut: t- terasa hembusan, d- tidak. ' + ex(S('这个 太 大 了 。'), '{这个:Ini} {太:terlalu} {大:besar}.'),
         'Terbalik: yang berhembus adalah t-, bukan d-.', 'Nada keduanya sama (4); bedanya di bunyi awal.', 't dan d tidak berubah jadi ch dan zh; itu pasangan lain.'],
        'Pasangan berhembus/tidak: t–d, k–g, p–b, q–j.'))
    q.append(mq('“Dua kuai” diucapkan dan ditulis …', G(S('两 块'), S('二 块'), S('两 块 二'), S('二十 块')), 0,
        ['Benar. Di depan kata satuan, “dua” = 两: 两块. ' + ex(S('两 块 五 。'), '{两:Dua} {块:kuai} {五:lima}.'),
         '二 tidak dipakai langsung di depan 块 (kecuali dalam 二十, 十二).', '两块二 tidak lazim; 两块 sudah “dua kuai”.', '二十块 = dua puluh kuai (angka majemuk), bukan “dua kuai”.'],
        '两 + satuan (两个, 两块); 二 untuk hitungan dan angka majemuk (二十, 十二).'))
    q.append(mq('Kata mana yang bernada 2 (naik) di awalnya?', G(S('钱'), S('买'), S('大'), S('号')), 0,
        ['Benar. 钱 qián nada 2 naik. ' + ex(S('我 没有 钱 。'), '{我:Aku} {没有:tidak punya} {钱:uang}.'),
         '买 mǎi nada 3 (rendah).', '大 dà nada 4 (turun tegas).', '号 hào nada 4 (turun tegas).'],
        'Nada 2 naik seperti bertanya “hah?”. 钱 qián, 名字 míngzi, 昨天 zuótiān.'))
    return dict(tabel=dict(t='html', html=tabel), p1=p1, p2=p2, chk=chk, mcq=dict(t='mcq', title='Pilihan ganda: pelafalan', instr='Pembahasan muncul setelah menjawab.', qs=q))


# =================== 5. GRAMMAR
def grammar():
    q = []
    q.append(mq('Jawaban yang tepat untuk 你是学生吗？ (dia bukan pelajar) adalah …', ['不是，我是老师。', '没，我是老师。', '不有，我是老师。', '没是，我是老师。'], 0,
        ['Benar. 是 dinegasikan dengan 不: 不是 (bú shì). ' + ex(S('我 不|bú 是 学生 ， 我 是 老师 。'), '{我:Aku} {不:bukan} {学生:pelajar}, {我:aku} {是:adalah} {老师:guru}.'),
         '没 dipakai untuk 有, bukan untuk 是. ' + ex(S('我 没有 钱 。'), '{我:Aku} {没有:tidak punya} {钱:uang}.'),
         '“不有” tidak ada; negasi 有 selalu 没有. ' + ex(S('我 没有 弟弟 。'), '{我:Aku} {没有:tidak punya} {弟弟:adik laki-laki}.'),
         '“没是” tidak dipakai; negasi 是 adalah 不是. ' + ex(S('他 不|bú 是 老师 。'), '{他:Dia} {不:bukan} {老师:guru}.')],
        '是 → 不是. 有 → 没有. Lain-lain (sifat, kata kerja biasa) → 不.'))
    q.append(mq('你今年多大？ — 我今年二十五___。', ['岁', '口', '个', '块'], 0,
        ['Benar. 岁 = tahun usia. ' + ex(S('我 今年 二十五 岁 。'), '{我:Aku} {今年:tahun ini} {二十五:25} {岁:tahun}.'),
         '口 untuk anggota keluarga. ' + ex(S('我 家 有 五 口 人 。'), 'Keluargaku ada {五:lima} {口:orang}.'),
         '个 untuk benda atau orang secara umum, bukan umur. ' + ex(S('我 买 两 个 苹果 。'), '{我:Aku} {买:membeli} {两:dua} {个:buah} {苹果:apel}.'),
         '块 untuk uang. ' + ex(S('三 块 五 。'), '{三:Tiga} {块:kuai} {五:lima}.')],
        'Umur: angka + 岁. Formal: 请问，您今年多大？ Sehari-hari: 你多大？'))
    q.append(mq('Kalimat yang benar untuk “Kakakku juga guru”:', G(S('我 哥哥 也 是 老师'), S('我 哥哥 是 也 老师'), S('也 我 哥哥 是 老师'), S('我 哥哥 是 老师 也')), 0,
        ['Benar. 也 diletakkan sebelum kata kerja: 也 + 是. ' + ex(S('我 哥哥 也 是 老师 。'), '{哥哥:Kakakku} {也:juga} {是:adalah} {老师:guru}.'),
         '也 tidak boleh sesudah 是. ' + ex(S('他 也 是 学生 。'), '{他:Dia} {也:juga} {是:adalah} {学生:pelajar}.'),
         '也 tidak boleh di depan subjek. ' + ex(S('我 也 去 。'), '{我:Aku} {也:juga} {去:pergi}.'),
         '也 tidak ditaruh di akhir kalimat seperti “juga” dalam bahasa Indonesia. ' + ex(S('我 也 有 哥哥 。'), '{我:Aku} {也:juga} punya {哥哥:kakak laki-laki}.')],
        'Subjek + 也 + kata kerja/sifat. Berbeda dengan Indonesia, 也 tidak di akhir.'))
    q.append(mq('Cara bertanya tanggal hari ini: …', ['今天 几 月 几 号 ？', '今天 多少 月 多少 号 ？', '今天 什么 月 什么 号 ？', '今天 星期 几 号 ？'], 0,
        ['Benar. 几月几号 = bulan berapa, tanggal berapa (bulan dulu, baru tanggal). ' + ex(S('今天 十二月 六 号 。'), '{今天:Hari ini} {十二月:Desember} tanggal {六:6}.'),
         '多少 tidak dipakai untuk bulan dan tanggal (jumlah kecil/terbatas pakai 几).', '什么 月 tidak lazim untuk tanggal.', '星期几 untuk hari dalam seminggu, bukan tanggal.' + ' ' + ex(S('今天 星期 几 ？'), '{今天:Hari ini} hari {星期:}apa?'.replace('{星期:}', ''))],
        'Tanggal: 几月几号？ Hari: 星期几？ Jam: 几点？ Semua memakai 几.'))
    o = [S('明天 我 去 学校 。'), S('我 去 学校 明天 。'), S('我 去 明天 学校 。'), S('去 学校 我 明天 。')]
    q.append(mq('Urutan yang benar untuk “Besok aku pergi ke sekolah”:', G(*o), 0,
        ['Benar. Keterangan waktu ada sebelum kata kerja (boleh di depan atau sesudah subjek). ' + ex(S('我 明天 去 学校 。'), '{我:Aku} {明天:besok} {去:pergi ke} {学校:sekolah}.'),
         'Waktu tidak ditaruh di akhir kalimat dalam pola dasar. ' + ex(S('明天 我们 去 吃饭 。'), '{明天:Besok} {我们:kita} {去:pergi} {吃饭:makan}.'),
         'Waktu tidak boleh menyelip di antara kata kerja dan tempat tujuan.', 'Kata kerja tidak boleh di depan subjek dalam kalimat berita.'],
        'Pola: (Subjek) + waktu + kata kerja + tempat. 明天 selalu sebelum 去.'))
    q.append(mq('我家有五口人，哥哥___妹妹都是学生。 (… dan …)', ['和', '也', '吗', '呢'], 0,
        ['Benar. 和 menghubungkan dua kata benda: 哥哥和妹妹. ' + ex(S('哥哥 和 妹妹 都 是 学生 。'), '{哥哥:Kakak laki-laki} {和:dan} {妹妹:adik perempuan} {都:sama-sama} {是:adalah} {学生:pelajar}.'),
         '也 = juga, tidak menghubungkan dua kata benda.', '吗 = penanda tanya.', '呢 = “bagaimana dengan…?”.'],
        'A 和 B + 都 + kata kerja = A dan B sama-sama …'))
    q.append(mq('这个苹果两块五，我买四个，要___钱？', ['多少', '几', '什么', '谁'], 0,
        ['Benar. 要多少钱 = harus bayar berapa. ' + ex(S('要 多少 钱 ？'), '{要:Perlu} {多少:berapa} {钱:uang}?'),
         '几 untuk jumlah kecil dan terbatas; harga lazim memakai 多少. ' + ex(S('你 家 有 几 口 人 ？'), 'Keluargamu ada {几:berapa} {口:orang}?'),
         '什么 = apa, bukan “berapa”.', '谁 = siapa.'],
        '多少钱？ = berapa harganya? Untuk jumlah kecil dan terbatas pakai 几 (几口人, 几点).'))
    q.append(mq('现在两点。 Kata “dua” yang benar untuk jam adalah …', ['两', '二', '两十', '半'], 0,
        ['Benar. Di depan 点, “dua” = 两: 两点. ' + ex(S('现在 两 点 。'), '{现在:Sekarang} jam {两:dua}.'),
         '二点 tidak dipakai untuk jam dua; 二 dipakai dalam deret angka dan nomor. ' + ex(S('二十 个 学生 。'), '{二十:Dua puluh} {个:orang} {学生:pelajar}.'),
         '“两十” bukan angka yang benar; dua puluh = 二十.', '半 = setengah, bukan angka dua.'],
        'Jam 2 = 两点. Tanggal 2 = 二号. Dua puluh = 二十.'))
    mcq = dict(t='mcq', title='Pilihan ganda: pola grammar minggu ini (soal baru)', instr='Pola dari Senin sampai Jumat: negasi 不/没, 也, 几月几号, urutan waktu, 和, 多少, 两 vs 二.', qs=q)

    def add(q, ans, show, e, hint, tip): return dict(q=q, ans=ans, show=show, e=kw(e), hint=hint, tip=tip)
    fills = [
        add('我是学生，你___是学生吗？ (kamu juga?)', ['ye', '也'], 'yě (也)', '也 sebelum kata kerja. ' + ex(S('你 也 是 学生 吗 ？'), '{你:Kamu} {也:juga} {是:adalah} {学生:pelajar}?'), 'juga; hanzi atau pinyin', '也 selalu sebelum 是/有/kata kerja.'),
        add('我___是老师，我是学生。 (bukan)', ['bu', '不'], 'bú/bù (不)', '是 → 不是. ' + ex(S('我 不|bú 是 老师 。'), '{我:Aku} {不:bukan} {老师:guru}.'), 'bukan; hanzi atau pinyin', '不是 dibaca bú shì.'),
        add('今天几月几___？ (tanggal)', ['hao', '号'], 'hào (号)', 'Tanggal = 号. ' + ex(S('今天 十二月 六 号 。'), '{今天:Hari ini} {十二月:Desember} {六:6} {号:tanggal}.'), 'tanggal; hanzi atau pinyin', '几月几号？'),
        add('你家有___口人？ (berapa)', ['ji', '几'], 'jǐ (几)', 'Jumlah kecil: 几. ' + ex(S('你 家 有 几 口 人 ？'), 'Keluargamu ada {几:berapa} {口:orang}?'), 'berapa; hanzi atau pinyin', '几 + 口人.'),
        add('这个太贵___！', ['le', '了'], 'le (了)', 'Pola 太…了. ' + ex(S('太 贵 了 ！'), '{太:Terlalu} {贵:mahal}!'), 'hanzi atau pinyin', '太好了, 太便宜了.'),
    ]
    fill = dict(t='fill', title='Isian: grammar', instr='Ketik hanzi atau pinyin tanpa nada, lalu Periksa.', qs=fills)
    return [mcq, fill]


# =================== 6. WRITING
def writing():
    m = S('你好 ！ 我 叫 小红 ， 我 是 老师 。 我 今年 二十五 岁 。 我 家 有 五 口 人 ： 爸爸 、 妈妈 、 哥哥 、 妹妹 和 我 。 现在 下午 四 点 ， 我 去 水果店 ， 苹果 很 便宜 。')
    tr = '{你好:Halo}! {我:Namaku} {叫:bernama} {小红:Xiaohong}, aku {是:adalah} {老师:guru}. {今年:Tahun ini} umurku {二十五:25} {岁:tahun}. Keluargaku ada {五:lima} {口:orang}: {爸爸:ayah}, {妈妈:ibu}, {哥哥:kakak laki-laki}, {妹妹:adik perempuan} {和:dan} aku. {现在:Sekarang} {下午:sore} jam {四:empat}, aku {去:pergi ke} {水果店:toko buah}, {苹果:apel} {很:sangat} {便宜:murah}.'
    prompt = ('Tulis pesan perkenalan singkat untuk teman sekelas (3 sampai 6 kalimat sederhana): (1) 我叫 + namamu dan pekerjaan atau kegiatanmu (我是学生 / 我是老师), (2) umur: 我今年 + angka + 岁, (3) keluarga: 我家有 + angka + 口人, atau 我没有哥哥/弟弟, (4) satu kalimat tentang waktu atau belanja (mis. 现在下午四点，我去水果店 atau 苹果两块五一个). Pakai angka hanzi, 也 atau 和 sekali bila bisa, dan akhiri tiap kalimat dengan 。！？')
    copy = ('Tingkat: HSK 1 (Mandarin, Fase 1)\nKelas: Evaluasi Minggu 6 Desember 2026 (Review 5), bagian Writing\nSoal: ' + prompt + '\n\nJawaban saya:\n{{ANSWER}}\n\n'
            'Tolong koreksi jawaban saya: tunjukkan setiap kesalahan beserta alasannya, tuliskan versi perbaikannya (hanzi plus pinyin), beri skor per kriteria (isi, pola, kosakata, hanzi dan tanda baca), dan beri 3 catatan prioritas untuk latihan berikutnya.')
    try:
        trh = m.tr(tr)
    except KeyError:
        trh = m.tr_plain(tr)
    return dict(t='writing', title='Writing: pesan perkenalan, keluarga, dan waktu', level='HSK 1: 3 sampai 6 kalimat sederhana', prompt=prompt, placeholder='Contoh awal: 你好！我叫……',
        checks=[dict(label='3 sampai 6 kalimat', kind='sent', min=3, max=6),
                dict(label='Menyebut nama (我叫)', kind='re', re='我叫'),
                dict(label='Menyebut umur (今年 … 岁)', kind='re', re='今年.*岁'),
                dict(label='Menyebut keluarga (我家有 … 口人 atau 没有)', kind='re', re='家有.*口人|没有'),
                dict(label='Ada kalimat tentang waktu atau belanja (现在, 点, 明天, 去, 买, 苹果, 贵, 便宜)', kind='re', re='现在|点|明天|去|买|苹果|贵|便宜'),
                dict(label='Berakhir dengan tanda baca (。！？)', kind='end')],
        model=m.glyph() + '<br><span class="ir" lang="id">' + trh + '</span><br><span class="ir">' + m.py + '</span>',
        rubric=['Isi (2 poin): nama dan pekerjaan, umur, keluarga, dan satu kalimat tentang waktu atau belanja.',
                'Pola (2 poin): 我叫…; 我是…; 今年 + angka + 岁; 我家有 + angka + 口人; 没有 untuk “tidak punya”; 也 sebelum kata kerja; 和 untuk “dan”.',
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
    ring_html = ('<h3 lang="id">Evaluasi Minggu: Mandarin HSK 1, minggu pertama</h3>'
                 '<p class="instr" lang="id">Pengulangan materi 30 November sampai 4 Desember 2026: perkenalan diri, angka dan umur, keluarga, hari dan jam, belanja dan harga. Tidak ada materi baru; semua kata dan pola sudah diajarkan di kelas Senin sampai Jumat. Enam bagian: Listening, Reading, Vocab, Pelafalan, Grammar, Writing. Skor total ada di atas, skor per bagian ada di bawah.</p>'
                 '<ul lang="id"><li>Listening: 5 soal dari audio kelas minggu ini.</li><li>Reading: satu teks pendek, 5 soal.</li><li>Vocab: 10 pilihan ganda dan 5 isian.</li><li>Pelafalan: audio kata, pasangan bunyi, tabel nada beraudio, daftar periksa, 6 soal.</li><li>Grammar: 8 pilihan ganda dan 5 isian.</li><li>Writing: 3 sampai 6 kalimat, cek mandiri, salin untuk dikoreksi Claude.</li></ul>')
    tabs[0]['blocks'] = [dict(t='html', html=ring_html), dict(t='sumry', title='Skor per bagian', instr='Writing dan daftar periksa pelafalan tidak punya skor otomatis.', rows=rows)]
    # kunci skor di JS: id tab + '-' + indeks blok
    # lafal: [tabel0, p1 1, p2 2, chk 3, mcq 4]; reading: [html 0, mcq 1]; vocab: [mcq 0, fill 1]
    sub = ('Evaluasi pengulangan, Minggu 6 Desember 2026. Mandarin HSK 1: materi 30 November sampai 4 Desember (perkenalan, angka dan umur, keluarga, hari dan jam, belanja dan harga). '
           'Semua tipe soal: Listening, Reading, Vocab, Pelafalan, Grammar, dan Writing.')
    how = ['Kerjakan tiap tab berurutan. Audio Listening dan Pelafalan dipakai ulang dari kelas minggu ini.',
           'Jawaban salah dibahas lengkap: kenapa pilihanmu salah, jawaban benar, contoh dengan warna per kata, dan tip. Tombol Pinyin dan Terjemahan bisa dimatikan untuk menguji diri.',
           'Lihat tab Ringkasan untuk skor per bagian dan bagian yang masih lemah (di bawah 70%). Writing dikoreksi lewat Project Claude (tombol salin).']
    footer = ('Sumber/acuan: materi kelas Mandarin HSK 1 minggu ini di repo ini (Listening 3, 5, 7, 9, 11; Vocab 2, 4, 6, 8, 10; Grammar+Writing 2, 4, 6, 8, 10); level kata mengikuti silabus HSK 3.0 (2025), acuan daftar krmanik/HSK-3.0. '
              'Kata pembanding di tab Pelafalan (麻烦, 马上, 骂人) hanya untuk latihan nada dan ditandai di luar HSK 1. Audio: Kokoro TTS v1.1-zh (suara bawaan Mandarin), dipakai ulang dari kelas asalnya. Halaman dibuat dengan bantuan Claude.')
    data = {'tabs': tabs}
    shell = ROOT + '/vocab-10/2026-12/vocab-10_jumat_4_12_2026.html'
    os.makedirs(OUTD + '/audio', exist_ok=True)
    shell_data_page(shell, OUT, 'Review 5 · Mandarin HSK 1 · Evaluasi Minggu 5 Des 2026', 'Review 5: Mandarin HSK 1 · Evaluasi Minggu 5 Desember 2026', sub, how, footer, data)
    s = open(OUT, encoding='utf-8').read()
    open(OUT, 'w', encoding='utf-8').write(shell_patch.patch(s))
    for src, dst in dict.fromkeys(COPY):
        shutil.copyfile(ROOT + '/' + src, OUTD + '/audio/' + dst)
    print('ok', OUT, len(dict.fromkeys(COPY)), 'audio')


if __name__ == '__main__':
    build()
