"""Evaluasi Sabtu 12 Des 2026: Mandarin HSK 1 (review-7). Halaman data-shell + highlight per kata.
Materi: kelas Senin-Jumat 7-11 Des (Listening 13/15/17/19/21, Vocab 12/14/16/18/20, Grammar+Writing 12/14/16/18/20).
Jalankan: python3 zh1212_review.py  (hasil: review-7/2026-12/review-7_sabtu_12_12_2026.html + audio/ salinan dari kelas minggu ini)."""
import sys, os, random, shutil, json, re, copy
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'gen_review'))
import zhlib
from zhlib import *
import zh1211_s
from zh1211_s import S, disp
import shell_patch

ROOT = '/home/claude/vocab-1'
OUTD = ROOT + '/review-7/2026-12'
OUT = OUTD + '/review-7_sabtu_12_12_2026.html'
H1 = json.load(open('/tmp/hsk/New HSK (2025)/hsk_all_words.json'))['hsk1']
zhlib.LEX.update({'三十': 'sān shí', '下雪': 'xià xuě', '十二': 'shí èr', '十一': 'shí yī', '吃饭': 'chī fàn', '后边': 'hòu bian', '前边': 'qián bian', '里边': 'lǐ bian'})
random.seed(20261212)
_orig_tr = Sent.tr


def _tr(self, text):
    used = set()

    def rep(m):
        key, txt = m.group(1), m.group(2)
        if not txt: return ''
        for i, t in enumerate(self.toks):
            if t['hz'] == key and i not in used and t['col']:
                used.add(i); return '<span class="hw w%d">%s</span>' % (t['col'], txt)
        return txt
    return re.sub(r'\{([^:{}]+):([^{}]*)\}', rep, text)


Sent.tr = _tr


def shuf(opts, ans, why):
    perm = list(range(len(opts))); random.shuffle(perm)
    return [opts[i] for i in perm], perm.index(ans), [why[i] for i in perm]


def mq(q, opts, ans, why, tip, shuffle=True):
    if shuffle: opts, ans, why = shuf(opts, ans, why)
    return dict(q=q, opts=opts, ans=ans, why=[kw(w) for w in why], tip=tip)


def G(*sents): return [s.glyph() for s in sents]


COPY = []   # (sumber relatif root, tujuan di audio/)

# ---------- audio dipakai ulang dari kelas Listening minggu ini
LA = {
    'l13': ('Senin 7 Des · Listening 13, Cerita 3 (mengundang teman makan malam)', 'listening-13/2026-12/audio/l13-zh-s3.mp3', '../../listening-13/2026-12/listening-13_senin_7_12_2026.html'),
    'l15': ('Selasa 8 Des · Listening 15, Cerita 3 (janji nonton film)', 'listening-15/2026-12/audio/l15-zh-s3.mp3', '../../listening-15/2026-12/listening-15_selasa_8_12_2026.html'),
    'l17': ('Rabu 9 Des · Listening 17, Dialog 1 (pesan ibu di pagi hari)', 'listening-17/2026-12/audio/l17-zh-d1.mp3', '../../listening-17/2026-12/listening-17_rabu_9_12_2026.html'),
    'l19': ('Kamis 10 Des · Listening 19, Cerita 2 (naik kereta pulang kampung)', 'listening-19/2026-12/audio/l19-zh-s2.mp3', '../../listening-19/2026-12/listening-19_kamis_10_12_2026.html'),
    'l21': ('Jumat 11 Des · Listening 21, Dialog 5 (kucing tidak mau makan)', 'listening-21/2026-12/audio/l21-zh-d5.mp3', '../../listening-21/2026-12/listening-21_jumat_11_12_2026.html'),
}


def aud(k):
    lab, src, page = LA[k]
    dst = 'r7-%s' % os.path.basename(src).replace('-zh', '-zh', 1)
    COPY.append((src, dst))
    return ('<span style="display:block;margin:0 0 10px"><b lang="id">%s</b><audio controls preload="metadata" src="audio/%s" style="display:block;width:100%%;margin:6px 0 2px"></audio>'
            '<a class="dl" href="audio/%s" download>Unduh mp3</a> · <a href="%s">transkrip di kelas aslinya</a></span>') % (lab, dst, dst, page)


def idq(t): return '<span lang="id">%s</span>' % t


# =================== 1. LISTENING (5 soal, satu per hari; soal BARU, audio sama dengan kelas)
def listening():
    qs = []
    # Senin (tersurat)
    o = [S('水果 和 茶'), S('菜 、 鸡蛋 和 苹果'), S('面包 和 牛奶'), S('饺子 和 米饭')]
    qs.append(mq(aud('l13') + S('小王 说 他 买 什么 ？').glyph(), G(*o), 0,
        ['Benar (tersurat). 小王 berkata “我买水果和茶，去你家”. ' + ex(S('我 买 水果 和 茶 。'), '{我:Aku} {买:membeli} {水果:buah} {和:dan} {茶:teh}.'),
         'Itu belanjaan penutur di supermarket (sayur, telur, dua apel), bukan yang dibawa 小王. ' + ex(S('我 买 菜 和 鸡蛋 。'), '{我:Aku} {买:membeli} {菜:sayur} {和:dan} {鸡蛋:telur}.'),
         'Roti dan susu tidak disebut di cerita ini. ' + ex(S('我 早上 吃 面包 ， 喝 牛奶 。'), '{我:Aku} {早上:pagi} {吃:makan} {面包:roti}, {喝:minum} {牛奶:susu}.'),
         'Pangsit dan nasi tidak disebut di cerita ini. ' + ex(S('我们 吃 饺子 和 米饭 。'), '{我们:Kita} {吃:makan} {饺子:pangsit} {和:dan} {米饭:nasi}.')],
        'Ada dua orang yang belanja. Catat siapa yang bicara: “我” membeli sayur, telur, apel; 小王 membawa buah dan teh.'))
    # Selasa (tersirat)
    o = ['Tidak marah; ia masih menunggu dan mengajak temannya datang', 'Sangat marah dan mau pulang', 'Mau menonton film sendirian', 'Mau membatalkan film']
    qs.append(mq(aud('l15') + idq('Penutur berkata ') + S('没关系 ， 电影 两 点 半 ， 你 现在 来 吧 。').glyph() + idq(' Bagaimana sikap penutur kepada temannya?'), o, 0,
        ['Benar (tersirat). 没关系 = tidak apa-apa. Filmnya baru mulai pukul 2.30, jadi penutur masih menunggu dan menyuruh temannya datang sekarang. ' + ex(S('没关系 ， 你 现在 来 吧 。'), '{没关系:Tidak apa-apa}, {你:kamu} {现在:sekarang} {来:datang} {吧:ya}.'),
         'Penutur justru berkata 没关系. Orang yang marah tidak mengajak temannya datang. ' + ex(S('对不起 ！ 没关系 。'), '{对不起:Maaf}! {没关系:Tidak apa-apa}.'),
         'Tidak ada kalimat tentang menonton sendirian; penutur mengajak temannya. ' + ex(S('我们 去 电影院 看 电影 吧 。'), '{我们:Kita} {去:pergi ke} {电影院:bioskop} {看:menonton} {电影:film} {吧:yuk}.'),
         'Tidak ada pembatalan: film jam 2.30 dan temannya diminta datang sekarang. ' + ex(S('电影 两 点 半 。'), '{电影:Film} {两:jam dua} {点:} {半:setengah}.')],
        'Soal tersirat: perasaan tidak diucapkan langsung. Lihat kata 没关系 dan ajakan 你现在来吧.'))
    # Rabu (tersirat)
    o = ['Karena di luar dingin dan hujan', 'Karena baju Xiao Ming jelek', 'Karena hari ini sangat panas', 'Karena Xiao Ming mau pergi ke bioskop']
    qs.append(mq(aud('l17') + idq('Ibu berkata ') + S('你 多 穿 一|yí 件 衣服 吧 。').glyph() + idq(' Mengapa ibu berkata begitu?'), o, 0,
        ['Benar (tersirat). 小明 menjawab “有点儿冷，还下雨了”, lalu ibu menyuruhnya memakai satu baju lagi. ' + ex(S('外边 有点儿 冷 ， 你 多 穿 一|yí 件 衣服 吧 。'), '{外边:Di luar} {有点儿:agak} {冷:dingin}, {你:kamu} {多:lebih banyak} {穿:memakai} satu {件:helai} {衣服:baju} {吧:ya}.'),
         'Tidak ada yang membicarakan baju jelek. ' + ex(S('这 件 衣服 很 好看 。'), '{这:Ini} {件:helai} {衣服:baju} {很:sangat} {好看:bagus}.'),
         'Kebalikannya: 小明 berkata cuaca agak dingin (有点儿冷), bukan panas. ' + ex(S('今天 太 热 了 。'), '{今天:Hari ini} {太:terlalu} {热:panas}.'),
         'Bioskop tidak disebut di percakapan ini. ' + ex(S('我们 去 电影院 吧 。'), '{我们:Kita} {去:pergi ke} {电影院:bioskop} {吧:yuk}.')],
        'Ibu menyuruh “多穿一件”. Cari kabar cuaca yang diberikan 小明 sebelum itu.'))
    # Kamis (tersurat)
    o = [S('听 歌 ， 也 看 书'), S('看 电影 ， 也 睡觉'), S('做饭 ， 也 玩 电脑'), S('读书 ， 不 听 歌')]
    qs.append(mq(aud('l19') + S('在 火车 上 ， 小红 做 什么 ？').glyph(), G(*o), 0,
        ['Benar (tersurat). Teks: “在火车上，我听歌，也看书”. ' + ex(S('我 听 歌 ， 也 看 书 。'), '{我:Aku} {听:mendengarkan} {歌:lagu}, {也:juga} {看:membaca} {书:buku}.'),
         'Tidak disebut: film dan tidur bukan kegiatan di kereta ini. ' + ex(S('我 想 看 电影 。'), '{我:Aku} {想:ingin} {看:menonton} {电影:film}.'),
         'Memasak dilakukan ibu di rumah, bukan 小红 di kereta. ' + ex(S('妈妈 在 家 做饭 。'), '{妈妈:Ibu} {在:di} {家:rumah} {做饭:memasak}.'),
         '“不听歌” salah: ia mendengarkan lagu dan juga membaca. ' + ex(S('我 也 听 歌 。'), '{我:Aku} {也:juga} {听:mendengarkan} {歌:lagu}.')],
        'Kata 也 menandai dua kegiatan: 听歌 dan 看书. Ibu menelepon dari rumah, bukan di kereta.'))
    # Jumat (tersirat)
    o = ['Kucing mereka mungkin sakit, jadi mau dibawa berobat', 'Ayah mau membeli kucing baru', 'Putrinya sendiri yang sakit', 'Kucing mau bermain di rumah sakit']
    qs.append(mq(aud('l21') + idq('Ayah berkata ') + S('我们 去 医院 吧 。').glyph() + idq(' Apa yang tersirat dari percakapan ini?'), o, 0,
        ['Benar (tersirat). Kucing tidak mau makan (不吃饭), tidak mau bermain (不玩), dan tidak senang. Dari situ ayah menyimpulkan kucing sakit dan perlu dibawa berobat. ' + ex(S('我们 的 猫 不 吃饭 ， 去 医院 吧 。'), '{我们:Kita} {的:punya} {猫:kucing} {不:tidak} {吃饭:makan}, {去:pergi ke} {医院:rumah sakit} {吧:yuk}.'),
         'Tidak ada pembicaraan tentang membeli kucing baru. ' + ex(S('我 想 买 一|yì 只 猫 。'), '{我:Aku} {想:ingin} {买:membeli} satu {只:ekor} {猫:kucing}.'),
         'Yang bermasalah adalah kucing (tidak makan, tidak main), bukan putrinya. ' + ex(S('我 的 猫 不 吃饭 。'), '{我:Kucingku} {的:} {猫:} {不:tidak} {吃饭:makan}.'),
         'Rumah sakit bukan tempat bermain; justru kucing tidak mau bermain. ' + ex(S('它 今天 不 玩 。'), '{它:Dia} {今天:hari ini} {不:tidak} {玩:bermain}.')],
        'Soal tersirat: gabungkan tiga petunjuk (tidak makan, tidak main, tidak senang) menjadi satu kesimpulan.'))
    for q_ in qs: q_['q'] = '<span style="display:block">%s</span>' % q_['q']
    return dict(t='mcq', title='Listening: 5 soal baru dari audio kelas minggu ini (2 tersurat, 3 tersirat)',
                instr='Putar audio di tiap soal (audio dari kelas aslinya: cerita atau dialog diputar dua kali, lalu pertanyaan kelas aslinya dibacakan; kerjakan soal yang tertulis di sini). Pembahasan muncul setelah menjawab. Transkrip lengkap ada di kelas aslinya (tautan di bawah audio).', qs=qs)


# =================== 2. READING (satu teks, 5 soal)
def reading():
    T = [
     (S('今天 星期六 ， 天气 很 好 ， 不 冷 也 不 热 。'), '{今天:Hari ini} {星期六:Sabtu}, {天气:cuaca} {很:sangat} {好:baik}, {不:tidak} {冷:dingin} {也:dan juga} {不:tidak} {热:panas}.'),
     (S('早上 七 点 ， 我 起床 ， 吃 面包 ， 喝 牛奶 。'), '{早上:Pagi} jam {七:tujuh}, aku {起床:bangun}, {吃:makan} {面包:roti}, {喝:minum} {牛奶:susu}.'),
     (S('九 点 ， 我 和 朋友 去 电影院 看 电影 。 电影院 在 商店 后边 。'), 'Jam {九:sembilan}, aku {和:dan} {朋友:temanku} {去:pergi ke} {电影院:bioskop} {看:menonton} {电影:film}. {电影院:Bioskop} {在:ada di} {商店:toko} {后边:belakang}.'),
     (S('电影 要 两 个 小时 ， 很 好看 ， 我们 都 很 高兴 。'), '{电影:Filmnya} {要:memakan} {两:dua} {个:} {小时:jam}, {很:sangat} {好看:bagus}, {我们:kami} {都:semua} {很:sangat} {高兴:senang}.'),
     (S('中午 ， 我们 在 饭店 吃 饺子 。 饺子 太 好吃 了 ， 我 还 想 吃 。'), '{中午:Siang}, {我们:kami} {在:di} {饭店:restoran} {吃:makan} {饺子:pangsit}. {饺子:Pangsitnya} {太:sangat} {好吃:enak} {了:}, aku {还:masih} {想:ingin} makan.'),
     (S('下午 ， 我 回 家 。 我 家 有 一|yì 只 猫 ， 它 在 书 上 睡觉 。'), '{下午:Sore}, aku {回:pulang} {家:}. {我:} {家:Rumahku} {有:ada} {一:seekor} {只:} {猫:kucing}, {它:ia} {在:di} {书:buku} {上:atas} {睡觉:tidur}.'),
     (S('晚上 ， 我 在 家 看 电视 ， 也 玩 电脑 。'), '{晚上:Malam}, aku {在:di} {家:rumah} {看:menonton} {电视:televisi}, {也:juga} {玩:bermain} {电脑:komputer}.'),
    ]
    html_t = '<h3 lang="id">Bacaan: Hari Sabtu Xiao Li</h3><p class="instr" lang="id">Baca teks pendek ini (kata dan pola dari kelas minggu ini: makanan, tempat, cuaca, rutinitas, hobi), lalu jawab 5 soal. Tombol Pinyin dan Terjemahan di atas menyembunyikan bantuan.</p>'
    for s, t in T:
        html_t += '<div class="exl"><div class="zhq">%s</div><div class="gloss" lang="id">%s</div></div>' % (s.glyph(), s.tr(t))
    qs = []
    o = [S('牛奶'), S('茶'), S('水'), S('鸡蛋')]
    qs.append(mq(S('早上 ， 小李 喝 什么 ？').glyph(), G(*o), 0,
        ['Benar (tersurat). Teks: “吃面包，喝牛奶”. ' + ex(S('我 喝 牛奶 。'), '{我:Aku} {喝:minum} {牛奶:susu}.'),
         '茶 tidak disebut di teks ini. ' + ex(S('爸爸 喜欢 喝 茶 。'), '{爸爸:Ayah} {喜欢:suka} {喝:minum} {茶:teh}.'),
         '水 tidak disebut di teks ini. ' + ex(S('杯子 里 有 水 。'), '{杯子:Gelas} {里:di dalam} {有:ada} {水:air}.'),
         '鸡蛋 tidak disebut; yang dimakan adalah 面包 (roti). ' + ex(S('我 要 两 个 鸡蛋 。'), '{我:Aku} {要:mau} {两:dua} {个:butir} {鸡蛋:telur}.')],
        'Cari kata 早上 (pagi); kata kerja 喝 = minum, 吃 = makan.'))
    o = [S('商店 后边'), S('商店 前边'), S('学校 后边'), S('医院 里')]
    qs.append(mq(S('电影院 在 哪儿 ？').glyph(), G(*o), 0,
        ['Benar (tersurat). Teks: “电影院在商店后边”. ' + ex(S('电影院 在 商店 后边 。'), '{电影院:Bioskop} {在:ada di} {商店:toko} {后边:belakang}.'),
         '前边 = depan; teks mengatakan 后边 (belakang). ' + ex(S('医院 在 学校 前边 。'), '{医院:Rumah sakit} {在:ada di} {学校:sekolah} {前边:depan}.'),
         'Teks tidak menyebut sekolah. ' + ex(S('书店 在 学校 后边 。'), '{书店:Toko buku} {在:ada di} {学校:sekolah} {后边:belakang}.'),
         'Teks tidak menyebut rumah sakit. ' + ex(S('我 妈妈 在 医院 。'), '{我:} {妈妈:Ibuku} {在:ada di} {医院:rumah sakit}.')],
        'Pola 在 + tempat + 前边/后边: tempat acuan ditulis dulu, baru arah.'))
    o = [S('十一 点'), S('十 点'), S('十二 点'), S('两 点')]
    qs.append(mq(idq('Film mulai jam sembilan dan memakan waktu dua jam. Film selesai jam berapa?'), G(*o), 0,
        ['Benar (dihitung, tersirat). 9 + 2 jam = jam sebelas (十一点). Jam selesai tidak ditulis di teks, kamu menghitungnya. ' + ex(S('现在 十一 点 。'), '{现在:Sekarang} jam {十一:sebelas} {点:}.'),
         '十点 baru satu jam sesudah mulai; filmnya dua jam. ' + ex(S('现在 十 点 。'), '{现在:Sekarang} jam {十:sepuluh} {点:}.'),
         '十二点 berarti tiga jam; teks menyebut 两个小时. ' + ex(S('现在 十二 点 。'), '{现在:Sekarang} jam {十二:dua belas} {点:}.'),
         '两点 tidak ada hubungannya dengan film itu. ' + ex(S('下午 两 点 ， 我 在 家 。'), '{下午:Sore} jam {两:dua}, aku {在:di} {家:rumah}.')],
        'Jam mulai + lama = jam selesai. 九点 + 两个小时 = 十一点.'))
    o = [S('饭店'), S('家'), S('学校'), S('商店')]
    qs.append(mq(S('中午 ， 他们 在 哪儿 吃饭 ？').glyph(), G(*o), 0,
        ['Benar (tersurat). Teks: “中午，我们在饭店吃饺子”. ' + ex(S('我们 在 饭店 吃饭 。'), '{我们:Kita} {在:di} {饭店:restoran} {吃饭:makan}.'),
         'Makan malam yang di rumah hanya menonton TV; siangnya mereka di restoran. ' + ex(S('我 在 家 看 电视 。'), '{我:Aku} {在:di} {家:rumah} {看:menonton} {电视:televisi}.'),
         'Teks tidak menyebut makan di sekolah. ' + ex(S('我 在 学校 读书 。'), '{我:Aku} {在:di} {学校:sekolah} {读书:belajar}.'),
         '商店 hanya dipakai sebagai patokan letak bioskop. ' + ex(S('我 去 商店 。'), '{我:Aku} {去:pergi ke} {商店:toko}.')],
        'Cari bagian waktu 中午 (siang), lalu lihat tempat sesudah 在.'))
    o = [S('睡觉'), S('看 电视'), S('玩 电脑'), S('唱 歌')]
    qs.append(mq(S('下午 ， 猫 做 什么 ？').glyph(), G(*o), 0,
        ['Benar (tersurat). Teks: “它在书上睡觉”. 它 = kucing. ' + ex(S('它 在 书 上 睡觉 。'), '{它:Dia} {在:di} {书:buku} {上:atas} {睡觉:tidur}.'),
         'Menonton TV dilakukan penulis di malam hari, bukan kucing. ' + ex(S('我 看 电视 。'), '{我:Aku} {看:menonton} {电视:televisi}.'),
         'Bermain komputer juga kegiatan penulis di malam hari. ' + ex(S('我 玩 电脑 。'), '{我:Aku} {玩:bermain} {电脑:komputer}.'),
         'Menyanyi tidak disebut di teks. ' + ex(S('她 喜欢 唱 歌 。'), '{她:Dia} {喜欢:suka} {唱:menyanyi} {歌:lagu}.')],
        'Perhatikan siapa pelakunya: 它 = kucing; 我 = penulis.'))
    return [dict(t='html', html=html_t), dict(t='mcq', title='Reading: 5 soal', instr='Baca teks di atas dulu. Jawaban ada di teks (atau dihitung dari angka di teks).', qs=qs)]


# =================== 3. VOCAB
def vocab():
    qs = []
    qs.append(mq(S('米饭').glyph() + ' <span lang="id">artinya …</span>', ['nasi (nasi putih)', 'roti', 'pangsit', 'susu'], 0,
        ['Benar. 米 = beras, 饭 = nasi/makanan. ' + ex(S('我 吃 米饭 ， 不 吃 面包 。'), '{我:Aku} {吃:makan} {米饭:nasi}, {不:tidak} {吃:makan} {面包:roti}.'),
         '“Roti” adalah 面包. ' + ex(S('早上 我 吃 面包 。'), '{早上:Pagi} {我:aku} {吃:makan} {面包:roti}.'),
         '“Pangsit” adalah 饺子. ' + ex(S('我 想 吃 饺子 。'), '{我:Aku} {想:ingin} {吃:makan} {饺子:pangsit}.'),
         '“Susu” adalah 牛奶. ' + ex(S('孩子 喜欢 喝 牛奶 。'), '{孩子:Anak} {喜欢:suka} {喝:minum} {牛奶:susu}.')],
        '米饭 mǐ fàn = nasi putih; 饭 fàn sendiri = nasi atau hidangan utama.'))
    qs.append(mq('“Telur ayam” dalam bahasa Mandarin adalah …', G(S('鸡蛋'), S('牛奶'), S('杯子'), S('面包')), 0,
        ['Benar. ' + ex(S('我 要 两 个 鸡蛋 。'), '{我:Aku} {要:mau} {两:dua} {个:butir} {鸡蛋:telur}.'),
         '牛奶 = susu. ' + ex(S('我 喝 牛奶 。'), '{我:Aku} {喝:minum} {牛奶:susu}.'),
         '杯子 = gelas. ' + ex(S('我 有 两 个 杯子 。'), '{我:Aku} {有:punya} {两:dua} {个:buah} {杯子:gelas}.'),
         '面包 = roti. ' + ex(S('我们 吃 面包 。'), '{我们:Kita} {吃:makan} {面包:roti}.')],
        '鸡 jī = ayam, 蛋 dàn = telur.'))
    qs.append(mq('“Bioskop” dalam bahasa Mandarin adalah …', G(S('电影院'), S('书店'), S('医院'), S('超市')), 0,
        ['Benar. 电影 = film, 院 = gedung. ' + ex(S('我们 去 电影院 看 电影 。'), '{我们:Kita} {去:pergi ke} {电影院:bioskop} {看:menonton} {电影:film}.'),
         '书店 = toko buku. ' + ex(S('书店 在 学校 里 。'), '{书店:Toko buku} {在:ada di} {学校:sekolah} {里:dalam}.'),
         '医院 = rumah sakit. ' + ex(S('妈妈 在 医院 。'), '{妈妈:Ibu} {在:di} {医院:rumah sakit}.'),
         '超市 = supermarket. ' + ex(S('超市 在 商店 前边 。'), '{超市:Supermarket} {在:ada di} {商店:toko} {前边:depan}.')],
        '院 yuàn dipakai pada 医院 dan 电影院: bangunan umum.'))
    qs.append(mq(S('出租车').glyph() + ' <span lang="id">artinya …</span>', ['taksi', 'kereta api', 'mengemudi mobil', 'bioskop'], 0,
        ['Benar. 坐出租车 = naik taksi. ' + ex(S('我 坐 出租车 去 医院 。'), '{我:Aku} {坐:naik} {出租车:taksi} {去:pergi ke} {医院:rumah sakit}.'),
         '“Kereta api” adalah 火车. ' + ex(S('我 坐 火车 回 家 。'), '{我:Aku} {坐:naik} {火车:kereta} {回:pulang ke} {家:rumah}.'),
         '“Mengemudi mobil” dipakai 开车, bukan 出租车. ' + ex(S('爸爸 开车 去 上班 。'), '{爸爸:Ayah} {开车:mengemudi} {去:pergi} {上班:bekerja}.'),
         '“Bioskop” adalah 电影院. ' + ex(S('我们 去 电影院 看 电影 。'), '{我们:Kita} {去:pergi ke} {电影院:bioskop} {看:menonton} {电影:film}.')]
        , '出 (keluar) + 租 (sewa) + 车 (kendaraan) = kendaraan sewa = taksi.'))
    qs.append(mq('“Panas” dalam bahasa Mandarin adalah …', G(S('热'), S('冷'), S('雪'), S('雨')), 0,
        ['Benar. ' + ex(S('今天 太 热 了 。'), '{今天:Hari ini} {太:terlalu} {热:panas}.'),
         '冷 = dingin, lawan dari 热. ' + ex(S('今天 有点儿 冷 。'), '{今天:Hari ini} {有点儿:agak} {冷:dingin}.'),
         '雪 = salju. ' + ex(S('外边 下雪 了 。'), '{外边:Di luar} {下雪:turun salju} {了:}.'),
         '雨 = hujan. ' + ex(S('雨 很 大 。'), '{雨:Hujan} {很:sangat} {大:deras}.')],
        '热 rè (panas) ↔ 冷 lěng (dingin).'))
    qs.append(mq('Kata tanya untuk menanyakan keadaan, mis. “Cuacanya bagaimana?” ialah …', G(S('怎么样'), S('什么'), S('哪儿'), S('谁')), 0,
        ['Benar. 天气怎么样？ = cuacanya bagaimana? ' + ex(S('今天 天气 怎么样 ？'), '{今天:Hari ini} {天气:cuaca} {怎么样:bagaimana}?'),
         '什么 = apa (menanyakan benda). ' + ex(S('你 想 喝 什么 ？'), '{你:Kamu} {想:ingin} {喝:minum} {什么:apa}?'),
         '哪儿 = di mana. ' + ex(S('你 在 哪儿 ？'), '{你:Kamu} {在:di} {哪儿:mana}?'),
         '谁 = siapa. ' + ex(S('他 是 谁 ？'), '{他:Dia} {是:adalah} {谁:siapa}?')],
        '怎么样 = bagaimana (keadaan). 什么 = apa (benda). 哪儿 = di mana.'))
    qs.append(mq('“Pulang kerja” dalam bahasa Mandarin adalah …', G(S('下班'), S('上班'), S('下课'), S('起床')), 0,
        ['Benar. 下 = turun/selesai, 班 = jam kerja. ' + ex(S('妈妈 下午 六 点 下班 。'), '{妈妈:Ibu} {下午:sore} jam {六:enam} {下班:pulang kerja}.'),
         '上班 = berangkat kerja, kebalikannya. ' + ex(S('爸爸 七 点 半 上班 。'), '{爸爸:Ayah} {七:tujuh} {点:} {半:setengah} {上班:berangkat kerja}.'),
         '下课 = kelas selesai (di sekolah), bukan di tempat kerja. ' + ex(S('下午 四 点 下课 。'), '{下午:Sore} jam {四:empat} {下课:kelas selesai}.'),
         '起床 = bangun tidur. ' + ex(S('我 六 点 起床 。'), '{我:Aku} jam {六:enam} {起床:bangun}.')],
        '上 = mulai (上班, 上学), 下 = selesai (下班, 下课).'))
    qs.append(mq('“Kereta api” dalam bahasa Mandarin adalah …', G(S('火车'), S('出租车'), S('电视'), S('电脑')), 0,
        ['Benar. ' + ex(S('火车 要 三 个 小时 。'), '{火车:Kereta api} {要:memakan} {三:tiga} {个:} {小时:jam}.'),
         '出租车 = taksi. ' + ex(S('我们 坐 出租车 去 商店 。'), '{我们:Kita} {坐:naik} {出租车:taksi} {去:pergi ke} {商店:toko}.'),
         '电视 = televisi (bentuk tulisan mirip tetapi arti beda). ' + ex(S('我 喜欢 看 电视 。'), '{我:Aku} {喜欢:suka} {看:menonton} {电视:televisi}.'),
         '电脑 = komputer. ' + ex(S('他 在 家 玩 电脑 。'), '{他:Dia} {在:di} {家:rumah} {玩:bermain} {电脑:komputer}.')],
        '火 huǒ = api, 车 chē = kendaraan: “kendaraan api”.'))
    qs.append(mq('“Kucing” dalam bahasa Mandarin adalah …', G(S('猫'), S('狗'), S('它'), S('歌')), 0,
        ['Benar. ' + ex(S('我 家 有 一|yì 只 猫 。'), '{我:Rumahku} {家:} {有:ada} {一:seekor} {只:} {猫:kucing}.'),
         '狗 = anjing. ' + ex(S('我 爱 我 的 狗 。'), '{我:Aku} {爱:sayang} {我:} {的:} {狗:anjing}.'),
         '它 = ia (untuk hewan atau benda), bukan nama hewan. ' + ex(S('它 是 一|yì 只 猫 。'), '{它:Dia} {是:adalah} seekor {猫:kucing}.'.replace('{只:}', '')),
         '歌 = lagu. ' + ex(S('这 是 小红 的 歌 。'), 'Ini {歌:lagu} Xiaohong.')],
        '猫 māo (kucing) dan 狗 gǒu (anjing): ingat 狗 punya bunyi g (gǒu).'))
    qs.append(mq(S('好听').glyph() + ' <span lang="id">artinya …</span>', ['enak didengar', 'enak dilihat', 'seru', 'enak dimakan'], 0,
        ['Benar. 听 = mendengarkan, jadi 好听 = enak didengar. ' + ex(S('他 唱 的 歌 很 好听 。'), '{他:Dia} {唱:menyanyikan} {的:} {歌:lagu} {很:sangat} {好听:merdu}.'),
         '“Enak dilihat” adalah 好看. ' + ex(S('这 件 衣服 很 好看 。'), '{这:Ini} {件:helai} {衣服:baju} {很:sangat} {好看:bagus}.'),
         '“Seru” adalah 好玩儿. ' + ex(S('今天 很 好玩儿 。'), '{今天:Hari ini} {很:sangat} {好玩儿:seru}.'),
         '“Enak dimakan” adalah 好吃. ' + ex(S('饺子 很 好吃 。'), '{饺子:Pangsit} {很:sangat} {好吃:enak}.')],
        '好 + kata kerja: 好吃 (makan), 好看 (lihat), 好听 (dengar), 好玩儿 (main).'))
    qs.append(mq('“Berapa jam” (lama waktu) memakai satuan …', G(S('小时'), S('点'), S('分钟'), S('星期')), 0,
        ['Benar. 小时 = jam sebagai lama waktu: 两个小时 = dua jam. ' + ex(S('电影 要 两 个 小时 。'), '{电影:Film} {要:memakan} {两:dua} {个:} {小时:jam}.'),
         '点 = pukul (titik waktu): 两点 = jam dua. ' + ex(S('现在 两 点 。'), '{现在:Sekarang} jam {两:dua}.'),
         '分钟 = menit (lama waktu yang lebih kecil). ' + ex(S('我 做饭 要 三十 分钟 。'), '{我:Aku} {做饭:memasak} {要:memakan} {三十:tiga puluh} {分钟:menit}.'),
         '星期 = pekan; bukan satuan jam. ' + ex(S('一|yí 个 星期 有 七 天 。'), '{一:Satu} {个:} {星期:minggu} {有:ada} {七:tujuh} {天:hari}.')],
        '点 = pukul (titik waktu); 小时 = lama waktu (durasi).'))
    mcq = dict(t='mcq', title='Pilihan ganda: kosakata minggu ini (soal baru)', instr='Kata dari tema makanan dan minuman, tempat dan arah, cuaca dan pakaian, rutinitas harian, hobi dan hewan peliharaan. Opsi sudah diacak.', qs=qs)

    def add(q, ans, show, e, hint, tip): return dict(q=q, ans=ans, show=show, e=kw(e), hint=hint, tip=tip)
    fills = [
        add('我想喝___。 (teh)', ['cha', '茶'], 'chá (茶)', '茶 = teh. ' + ex(S('爸爸 喜欢 喝 茶 。'), '{爸爸:Ayah} {喜欢:suka} {喝:minum} {茶:teh}.'), 'teh; hanzi atau pinyin', '茶 chá (nada 2), beda dengan 菜 cài (sayur).'),
        add('书店在学校后___。 (belakang)', ['bian', '边'], 'bian (边)', '后边 = belakang; 边 = sisi. ' + ex(S('书店 在 医院 后边 。'), '{书店:Toko buku} {在:ada di} {医院:rumah sakit} {后边:belakang}.'), 'sisi; hanzi atau pinyin', '前边, 后边, 外边: akhiran 边.'),
        add('外边下___，我穿一件新衣服。 (hujan)', ['yu', '雨'], 'yǔ (雨)', '下雨 = turun hujan. ' + ex(S('今天 下雨 了 。'), '{今天:Hari ini} {下雨:hujan turun} {了:}.'), 'hujan; hanzi atau pinyin', '下雨 (hujan), 下雪 (salju).'),
        add('我爸爸七点半___班。 (berangkat kerja)', ['shang', '上'], 'shàng (上)', '上班 = berangkat kerja. ' + ex(S('爸爸 七 点 半 上班 。'), '{爸爸:Ayah} {七:tujuh} {点:} {半:setengah} {上班:berangkat kerja}.'), 'berangkat; hanzi atau pinyin', '上班 ↔ 下班.'),
        add('我家有一___猫。 (penggolong hewan)', ['zhi', '只'], 'zhī (只)', '只 = penggolong hewan kecil. ' + ex(S('我 家 有 一|yì 只 猫 。'), '{我:Rumahku} {家:} {有:ada} {一:seekor} {只:} {猫:kucing}.'), 'penggolong; hanzi atau pinyin', '一只猫, 两只狗.'),
    ]
    fill = dict(t='fill', title='Isian: kosakata minggu ini', instr='Ketik hanzi atau pinyin tanpa nada, lalu Periksa.', qs=fills)
    return [mcq, fill]


# =================== 4. PELAFALAN
def _data(vn, date):
    s = open(ROOT + '/vocab-%d/2026-12/vocab-%d_%s_12_2026.html' % (vn, vn, date), encoding='utf-8').read()
    return json.loads(re.search(r'<script type="application/json" id="data">(.*?)</script>', s, re.S).group(1))


VPAGE = {12: 'senin_7', 14: 'selasa_8', 16: 'rabu_9', 18: 'kamis_10', 20: 'jumat_11'}
DAYN = {12: 'Senin', 14: 'Selasa', 16: 'Rabu', 18: 'Kamis', 20: 'Jumat'}
_VD = {}


def laf(vn):
    if vn not in _VD:
        D = _data(vn, VPAGE[vn])
        _VD[vn] = [t for t in D['tabs'] if t['id'] == 'lafal'][0]['blocks']
    return _VD[vn]


def take(vn, blk, idx):
    it = copy.deepcopy(laf(vn)[blk]['items'][idx])
    src = 'vocab-%d/2026-12/%s' % (vn, it['a'])
    dst = 'r7-' + os.path.basename(it['a'])
    COPY.append((src, dst)); it['a'] = 'audio/' + dst
    it['n'] = DAYN[vn] + '. ' + it.get('n', '') if it.get('n') else DAYN[vn] + '.'
    return it


def pron():
    # 12 kata dari lima kelas Vocab (items[w] = kata ke-w; items[0] = "semua kata")
    words = [take(12, 1, 7), take(12, 1, 14), take(12, 1, 18),
             take(14, 1, 2), take(14, 1, 8), take(14, 1, 19),
             take(16, 1, 14), take(16, 1, 17),
             take(18, 1, 1), take(18, 1, 9),
             take(20, 1, 1), take(20, 1, 10)]
    pairs = [take(12, 2, 3), take(14, 2, 1), take(16, 2, 0), take(18, 2, 0), take(18, 2, 3), take(20, 2, 3)]
    p1 = dict(t='pron', title='Dengar lalu tirukan: 12 kata dari kelas Senin sampai Jumat', instr='Putar, tirukan keras-keras, dan bandingkan dengan pinyin di bawah tiap kata. Audio sama dengan kelas aslinya (kata, jeda, kalimat contoh, jeda, kata lagi).', items=words)
    p2 = dict(t='pron', title='Pasangan bunyi mirip', instr='Dengarkan perbedaan tipis di tiap pasangan, lalu ulangi pelan-pelan.', items=pairs)
    # tabel bunyi dan nada beraudio: baris dipilih dari tabel kelas Vocab 12, 16, 18, 20
    base = laf(20)[0]['html']
    head = base[:base.index('<tbody>') + len('<tbody>')]
    tail = '</tbody></table></div><p class="instr" lang="id">Baris tabel diambil dari kelas Vocab Senin, Rabu, Kamis, dan Jumat. Pasangan yang mudah tertukar: 茶 (chá) dan 菜 (cài), 商店 dan 书店, 雪 (xuě) dan 学 (xué), 下班 dan 下课, 做 (zuò) dan 坐 (zuò), serta 玩 (wán) dan 晚上 (wǎn shang). Latihan ada di bawah.</p>'

    def row(vn, k):
        h = laf(vn)[0]['html']
        for r in re.findall(r'<tr>.*?</tr>', h, re.S):
            if 'fitur%d.mp3' % k in r:
                src = 'vocab-%d/2026-12/audio/v%d-zh-fitur%d.mp3' % (vn, vn, k)
                dst = 'r7-v%d-zh-fitur%d.mp3' % (vn, k)
                COPY.append((src, dst))
                return r.replace('audio/v%d-zh-fitur%d.mp3' % (vn, k), 'audio/' + dst)
        raise KeyError((vn, k))
    sel = [(12, 1), (12, 2), (12, 3), (12, 4), (12, 5), (16, 6), (16, 7), (18, 6), (18, 8), (20, 9), (16, 10), (20, 8)]
    tabel = head + ''.join(row(*x) for x in sel) + tail
    tabel = tabel.replace('Contoh hari ini', 'Contoh dari kelas minggu ini')
    assert tabel.count('<audio') == len(sel), tabel.count('<audio')
    chk = dict(t='pron', title='Daftar periksa pelafalan (dicentang sendiri)', instr='', items=[], check=[
        'Aku bisa membedakan nada 1, 2, 3, 4 pada 吃 chī, 茶 chá, 水 shuǐ, dan 饭 fàn.',
        'Aku mengucapkan 很好 hěn hǎo sebagai hén hǎo (dua nada 3 berurutan).',
        'Aku mengucapkan 一件 sebagai yí jiàn dan 一只 sebagai yì zhī.',
        'Aku membedakan 上班 shàng bān (sh-) dan 下班 xià bān (x-).',
        'Aku membaca 哪儿 nǎr dan 有点儿 yǒu diǎnr sebagai satu suku kata dengan akhiran -r.',
        'Aku menirukan satu kalimat contoh (mis. 今天天气怎么样？) dengan nada yang sama dengan audio.'])
    q = []
    q.append(mq('Kata mana yang bernada 4 (turun tegas)?', G(S('饭'), S('茶'), S('水'), S('吃')), 0,
        ['Benar. 饭 fàn nada 4 turun tegas. ' + ex(S('这 个 饭 很 好吃 。'), '{这:Ini} {个:} {饭:nasi} {很:sangat} {好吃:enak}.'),
         '茶 chá nada 2 (naik).', '水 shuǐ nada 3 (rendah).', '吃 chī nada 1 (tinggi datar).'],
        'Nada 4 seperti memerintah “Pergi!”: pendek dan turun. 饭 fàn, 菜 cài, 去 qù.'))
    q.append(mq('Dua nada 3 berurutan, mis. 很好 hěn hǎo, diucapkan …', ['hén hǎo (yang pertama naik)', 'hěn hǎo (keduanya nada 3 penuh)', 'hèn hǎo', 'hēn hǎo'], 0,
        ['Benar. Dua nada 3 berurutan: yang pertama dibaca nada 2, pinyin tetap ditulis hěn hǎo. ' + ex(S('我 很 好 。'), '{我:Aku} {很:sangat} {好:baik}.'),
         'Dua nada 3 penuh sulit dan tidak dipakai.', 'Nada 4 pada hěn salah.', 'Nada 1 salah: hěn aslinya nada 3.'],
        'Aturan: 3 + 3 → 2 + 3. Contoh lain: 你好, 可以, 有点儿.'))
    q.append(mq('“一件衣服” diucapkan …', ['yí jiàn yī fu', 'yì jiàn yī fu', 'yī jiàn yī fu', 'yǐ jiàn yī fu'], 0,
        ['Benar. 一 sebelum nada 4 (jiàn) dibaca yí. ' + ex(S('我 买 一|yí 件 衣服 。'), '{我:Aku} {买:membeli} satu {件:helai} {衣服:baju}.'),
         'yì dipakai sebelum nada 1, 2, 3 (一只 yì zhī, 一点儿 yì diǎnr), bukan sebelum nada 4.', 'yī dipakai saat menghitung atau di akhir kata.', 'Nada 3 tidak dipakai untuk 一.'],
        '一 + nada 4 → yí. 一 + nada 1/2/3 → yì. Sendirian atau hitungan: yī.'))
    q.append(mq('Beda bunyi awal 上班 shàng bān dan 下班 xià bān ialah …', ['sh- (lidah melengkung) vs x- (desis tipis, bibir tersenyum)', 'keduanya sama, hanya nadanya berbeda', 'sh- tanpa hembusan, x- berhembus', 'sh- dibaca “s”, x- dibaca “k”'], 0,
        ['Benar. Satu huruf berbeda, arti berlawanan: berangkat kerja vs pulang kerja. ' + ex(S('爸爸 上班 ， 妈妈 下班 。'), '{爸爸:Ayah} {上班:berangkat kerja}, {妈妈:ibu} {下班:pulang kerja}.'),
         'Nada keduanya sama (4); perbedaannya di bunyi awal.', 'Bukan soal hembusan; itu pasangan lain (zh- vs ch-).', 'sh dan x tidak dibaca “s” dan “k”.'],
        'sh-: ujung lidah naik. x-: lidah di belakang gigi bawah, bibir tersenyum.'))
    q.append(mq('“不会” dibaca …', ['bú huì', 'bù huì', 'bǔ huì', 'bū huì'], 0,
        ['Benar. 不 sebelum nada 4 (huì) berubah menjadi bú. ' + ex(S('我 不|bú 会 唱 歌 。'), '{我:Aku} {不:tidak} {会:bisa} {唱:menyanyi} {歌:lagu}.'),
         'bù dipakai sebelum nada 1, 2, 3 (不听 bù tīng).', 'Nada 3 tidak dipakai untuk 不.', 'Nada 1 tidak dipakai untuk 不.'],
        '不 + nada 4 → bú: 不是, 不会, 不去. Sebelum nada lain tetap bù.'))
    q.append(mq('Taruh selembar kertas di depan mulut. Kata mana yang menggerakkan kertas (berhembus)?', G(S('吃'), S('只'), S('是'), S('在')), 0,
        ['Benar. 吃 chī: ch- berhembus kuat, kertas bergerak. ' + ex(S('我 想 吃 饺子 。'), '{我:Aku} {想:ingin} {吃:makan} {饺子:pangsit}.'),
         '只 zhī: zh- tanpa hembusan.', '是 shì: sh- hanya desis, tidak berhembus.', '在 zài: z- tanpa hembusan.'],
        'Berhembus: p, t, k, q, c, ch. Tanpa hembusan: b, d, g, j, z, zh.'))
    q.append(mq('哪儿 nǎr terdiri dari berapa suku kata saat diucapkan?', ['Satu (儿 menyatu menjadi -r)', 'Dua (nǎ dan ér terpisah)', 'Tiga', 'Nol (儿 tidak dibaca)'], 0,
        ['Benar. 儿 tidak dibaca terpisah: ujung lidah melengkung di akhir sehingga menjadi nǎr. ' + ex(S('你 在 哪儿 ？'), '{你:Kamu} {在:di} {哪儿:mana}?'),
         'Dua suku kata salah: tidak ada jeda sebelum -r.', 'Tiga tidak mungkin; hanya ada dua hanzi.', '儿 dibaca, tetapi menyatu sebagai -r.'],
        'Dua hanzi, satu suku kata: 哪儿 nǎr, 这儿 zhèr, 有点儿 yǒu diǎnr.'))
    return dict(tabel=dict(t='html', html=tabel), p1=p1, p2=p2, chk=chk, mcq=dict(t='mcq', title='Pilihan ganda: pelafalan', instr='Pembahasan muncul setelah menjawab.', qs=q))


# =================== 5. GRAMMAR
def grammar():
    q = []
    q.append(mq('“Aku tidak ingin makan pangsit” (menolak dengan sopan):', G(S('我 不 想 吃 饺子'), S('我 想 不 吃 饺子'), S('我 不|bú 要 吃 饺子'), S('我 没 想 吃 饺子')), 0,
        ['Benar. 不想 + kata kerja = tidak ingin (netral, sopan). ' + ex(S('我 不 想 吃 饺子 。'), '{我:Aku} {不:tidak} {想:ingin} {吃:makan} {饺子:pangsit}.'),
         '想不 bukan pola penolakan; 不 diletakkan sebelum 想. ' + ex(S('我 不 想 去 。'), '{我:Aku} {不:tidak} {想:ingin} {去:pergi}.'),
         '不要 + kata kerja = jangan / tidak usah (tegas), bukan “tidak ingin” yang halus. ' + ex(S('不|bú 要 去 ！'), '{不:Jangan} {要:} {去:pergi}!'),
         '没 dipakai untuk 有 atau kejadian lampau, bukan untuk 想. ' + ex(S('我 没有 钱 。'), '{我:Aku} {没有:tidak punya} {钱:uang}.')],
        '不想 = tidak ingin; 不要 = jangan/tidak usah.'))
    q.append(mq('“Kamu mau minum apa?”', G(S('你 想 喝 什么 ？'), S('什么 你 想 喝 ？'), S('你 想 喝 什么 吗 ？'), S('你 什么 想 喝 ？')), 0,
        ['Benar. 什么 ditaruh di tempat jawabannya (sesudah 喝). ' + ex(S('你 想 喝 什么 ？'), '{你:Kamu} {想:ingin} {喝:minum} {什么:apa}?'),
         'Kata tanya tidak dipindah ke depan seperti “apa yang …” dalam bahasa Indonesia. ' + ex(S('你 想 吃 什么 ？'), '{你:Kamu} {想:ingin} {吃:makan} {什么:apa}?'),
         'Jangan menambah 吗 pada kalimat yang sudah punya kata tanya 什么. ' + ex(S('你 喝 茶 吗 ？'), '{你:Kamu} {喝:minum} {茶:teh} {吗:}?'),
         '什么 tidak ditaruh di depan 想. ' + ex(S('你 喝 什么 ？'), '{你:Kamu} {喝:minum} {什么:apa}?')],
        'Kata tanya tetap di posisi jawaban. Jawabannya tinggal mengganti 什么.'))
    q.append(mq('“Ibu ada di rumah.”', G(S('妈妈 在 家'), S('妈妈 家'), S('妈妈 是 家'), S('妈妈 有 家')), 0,
        ['Benar. 在 = berada di, wajib ada: Subjek + 在 + tempat. ' + ex(S('妈妈 在 家 。'), '{妈妈:Ibu} {在:ada di} {家:rumah}.'),
         'Tanpa 在, kalimat berarti “rumah ibu”. ' + ex(S('我 家 很 大 。'), '{我:Rumahku} {家:} {很:sangat} {大:besar}.'.replace('{家:}', '')),
         '是 menyamakan dua hal (ibu = rumah?), tidak menyatakan lokasi. ' + ex(S('他 是 老师 。'), '{他:Dia} {是:adalah} {老师:guru}.'),
         '有 = punya/ada; “ibu punya rumah”, bukan “ibu ada di rumah”. ' + ex(S('我 有 一|yì 只 猫 。'), '{我:Aku} {有:punya} seekor {猫:kucing}.')],
        'Lokasi: 在 + tempat. Tanyakan dengan 哪儿: 你在哪儿？'))
    q.append(mq('“Rumah sakit ada di depan sekolah.”', G(S('医院 在 学校 前边'), S('医院 在 前边 学校'), S('医院 前边 在 学校'), S('学校 在 医院 前边')), 0,
        ['Benar. A + 在 + B + 前边 = A di depan B. ' + ex(S('医院 在 学校 前边 。'), '{医院:Rumah sakit} {在:ada di} {学校:sekolah} {前边:depan}.'),
         'Tempat acuan ditulis dulu, baru kata arah (学校前边, bukan 前边学校). ' + ex(S('书店 在 商店 后边 。'), '{书店:Toko buku} {在:ada di} {商店:toko} {后边:belakang}.'),
         '在 harus sebelum tempat. ' + ex(S('我 在 学校 里 。'), '{我:Aku} {在:di} {学校:sekolah} {里:dalam}.'),
         'Ini artinya kebalikannya: sekolah ada di depan rumah sakit. ' + ex(S('学校 在 医院 前边 。'), '{学校:Sekolah} {在:ada di} {医院:rumah sakit} {前边:depan}.')],
        'Cek siapa yang di depan: subjek A (sebelum 在) berada di depan B.'))
    q.append(mq('“Cuaca besok bagaimana?”', G(S('明天 天气 怎么样 ？'), S('明天 天气 怎么样 吗 ？'), S('明天 天气 什么 ？'), S('明天 怎么样 天气 ？')), 0,
        ['Benar. 怎么样 di akhir kalimat tanpa 吗. ' + ex(S('明天 天气 怎么样 ？'), '{明天:Besok} {天气:cuaca} {怎么样:bagaimana}?'),
         '怎么样 sudah kata tanya, jadi tidak perlu 吗. ' + ex(S('这 件 衣服 怎么样 ？'), '{这:Ini} {件:helai} {衣服:baju} {怎么样:bagaimana}?'),
         '什么 menanyakan benda, bukan keadaan. ' + ex(S('你 穿 什么 ？'), '{你:Kamu} {穿:memakai} {什么:apa}?'),
         '怎么样 tidak ditaruh sebelum bendanya.']
        , 'Topik + 怎么样？ Jawabannya sifat dengan penguat: 很好, 有点儿冷.'))
    q.append(mq('“Aku membeli dua helai baju.”', G(S('我 买 两 件 衣服'), S('我 买 二 件 衣服'), S('我 买 两 个 衣服'), S('我 买 衣服 两 件')), 0,
        ['Benar. Angka + 件 + 衣服; “dua” = 两. ' + ex(S('我 买 两 件 衣服 。'), '{我:Aku} {买:membeli} {两:dua} {件:helai} {衣服:baju}.'),
         '“Dua” sebelum penggolong = 两, bukan 二. ' + ex(S('我 有 两 只 猫 。'), '{我:Aku} {有:punya} {两:dua} {只:ekor} {猫:kucing}.'),
         'Pakaian memakai penggolong 件, bukan 个. ' + ex(S('我 有 一|yí 个 朋友 。'), '{我:Aku} {有:punya} satu {个:orang} {朋友:teman}.'),
         'Angka + penggolong ditaruh sebelum benda, bukan sesudahnya.'],
        'Pola: angka + penggolong + benda. 件 untuk baju, 只 untuk hewan, 本 untuk buku.'))
    q.append(mq('“Aku bangun jam setengah tujuh.”', G(S('我 六 点 半 起床'), S('我 起床 六 点 半'), S('我 起床 在 六 点 半'), S('我 在 起床 六 点 半')), 0,
        ['Benar. Jam ditaruh SEBELUM kata kerja. ' + ex(S('我 六 点 半 起床 。'), '{我:Aku} {六:enam} {点:} {半:setengah} {起床:bangun}.'),
         'Jam tidak ditaruh sesudah kata kerja (itu tempat lama waktu, mis. 工作 三个小时).', 'Tidak perlu 在 di depan jam.', '在 + kata kerja berarti “sedang”, bukan penunjuk waktu.'],
        'Pukul sebelum kata kerja; lama waktu sesudah kata kerja.'))
    q.append(mq('“Naik kereta pulang ke rumah.”', G(S('坐 火车 回 家'), S('回 家 坐 火车'), S('坐 火车 在 家'), S('火车 坐 回 家')), 0,
        ['Benar. Urutan cara dulu, tujuan kemudian: 坐火车 + 回家. ' + ex(S('我 坐 火车 回 家 。'), '{我:Aku} {坐:naik} {火车:kereta} {回:pulang ke} {家:rumah}.'),
         '回家坐火车 berarti pulang dulu, baru naik kereta (urutan terbalik). ' + ex(S('我 回 家 吃饭 。'), '{我:Aku} {回:pulang} {家:} {吃饭:makan}.'),
         '在家 = berada di rumah, bukan “pulang”.', 'Kata benda 火车 tidak ditaruh di depan kata kerja 坐.'],
        'Dua kata kerja berurutan mengikuti urutan kejadian atau cara dulu baru tujuan.'))
    q.append(mq('“Aku suka bernyanyi.”', G(S('我 喜欢 唱 歌'), S('我 喜欢 是 唱 歌'), S('我 没 喜欢 唱 歌'), S('我 唱 歌 喜欢')), 0,
        ['Benar. 喜欢 + kata kerja. ' + ex(S('我 喜欢 唱 歌 。'), '{我:Aku} {喜欢:suka} {唱:menyanyi} {歌:lagu}.'),
         '喜欢 tidak memakai 是. ' + ex(S('我 喜欢 猫 。'), '{我:Aku} {喜欢:suka} {猫:kucing}.'),
         'Negatif 喜欢 memakai 不, bukan 没. ' + ex(S('我 不 喜欢 狗 。'), '{我:Aku} {不:tidak} {喜欢:suka} {狗:anjing}.'),
         '喜欢 harus sebelum hal yang disukai.'],
        '喜欢 + kata kerja/benda. “Sangat suka” = 很/非常 di depan 喜欢.'))
    q.append(mq('“Aku dan temanku semuanya suka kucing.”', G(S('我 和 朋友 都 喜欢 猫'), S('我 和 朋友 喜欢 猫 都'), S('都 我 和 朋友 喜欢 猫'), S('我 和 朋友 喜欢 都 猫')), 0,
        ['Benar. 都 sesudah subjek, sebelum kata kerja. ' + ex(S('我们 都 喜欢 猫 。'), '{我们:Kami} {都:semua} {喜欢:suka} {猫:kucing}.'),
         '都 tidak ditaruh di akhir kalimat. ' + ex(S('他们 都 是 学生 。'), '{他们:Mereka} {都:semua} {是:adalah} {学生:pelajar}.'),
         '都 tidak ditaruh di depan subjek.', '都 tidak boleh menyelip sesudah kata kerja.'],
        'Subjek + 也/都 + kata kerja. 也 lebih dulu bila bersama 都.'))
    mcq = dict(t='mcq', title='Pilihan ganda: pola grammar minggu ini (soal baru)', instr='Pola dari Senin sampai Jumat: 想/要, 在, 去/回, arah tempat, penguat dan 怎么样, 件, jam dan urutan kata kerja, 喜欢, 也/都.', qs=q)

    def add(q, ans, show, e, hint, tip): return dict(q=q, ans=ans, show=show, e=kw(e), hint=hint, tip=tip)
    fills = [
        add('妈妈___做饭呢。 (sedang)', ['zai', '在'], 'zài (在)', '在 + kata kerja = sedang. ' + ex(S('妈妈 在 做饭 呢 。'), '{妈妈:Ibu} {在:sedang} {做饭:memasak} {呢:}.'), 'sedang; hanzi atau pinyin', '在 + tempat = berada di; 在 + kata kerja = sedang.'),
        add('我和朋友___喜欢猫。 (semuanya)', ['dou', '都'], 'dōu (都)', '都 sesudah subjek jamak. ' + ex(S('我们 都 喜欢 猫 。'), '{我们:Kami} {都:semua} {喜欢:suka} {猫:kucing}.'), 'semua; hanzi atau pinyin', '都 merangkum subjek jamak.'),
        add('今天太冷___！', ['le', '了'], 'le (了)', 'Pola 太…了. ' + ex(S('太 贵 了 ！'), '{太:Terlalu} {贵:mahal}!'), 'hanzi atau pinyin', '太好了, 太冷了.'),
        add('我六点半___床。 (bangun)', ['qi', '起'], 'qǐ (起)', '起床 = bangun tidur. ' + ex(S('我 六 点 半 起床 。'), '{我:Aku} {六:enam} {点:} {半:setengah} {起床:bangun}.'), 'bangun; hanzi atau pinyin', '起床 qǐ chuáng.'),
        add('医院在学校___边。 (depan)', ['qian', '前'], 'qián (前)', '前边 = depan. ' + ex(S('医院 在 学校 前边 。'), '{医院:Rumah sakit} {在:ada di} {学校:sekolah} {前边:depan}.'), 'depan; hanzi atau pinyin', '前边 (depan) ↔ 后边 (belakang).'),
    ]
    fill = dict(t='fill', title='Isian: grammar', instr='Ketik hanzi atau pinyin tanpa nada, lalu Periksa.', qs=fills)
    return [mcq, fill]


# =================== 6. WRITING + 7. KALIMAT VOCAB
def writing():
    m = S('星期六 天气 很 好 ， 不 冷 也 不 热 。 早上 七 点 我 起床 ， 喝 牛奶 ， 吃 面包 。 九 点 我 想 和 朋友 去 电影院 看 电影 。 我 很 喜欢 看 电影 。 中午 我们 在 饭店 吃 饺子 。')
    tr = '{星期六:Hari Sabtu} {天气:cuaca} {很:sangat} {好:baik}, {不:tidak} {冷:dingin} {也:juga} {不:tidak} {热:panas}. {早上:Pagi} jam {七:tujuh} aku {起床:bangun}, {喝:minum} {牛奶:susu}, {吃:makan} {面包:roti}. Jam {九:sembilan} aku {想:ingin} {和:dengan} {朋友:teman} {去:pergi ke} {电影院:bioskop} {看:menonton} {电影:film}. Aku {很:sangat} {喜欢:suka} {看:menonton} {电影:film}. {中午:Siang} {我们:kami} {在:di} {饭店:restoran} {吃:makan} {饺子:pangsit}.'
    prompt = ('Ceritakan rencana hari Sabtumu kepada temanmu (3 sampai 6 kalimat sederhana): (1) cuaca hari itu (天气很好 / 有点儿冷, dengan 很/太/有点儿), (2) jam kamu bangun atau kegiatan pagi (我六点半起床, 喝牛奶, 吃面包: jam sebelum kata kerja), '
              '(3) satu tempat yang ingin kamu datangi (我想去电影院 / 商店 / 饭店: 想 + 去 + tempat, atau 在 + tempat), (4) satu hal yang kamu suka (我喜欢…, dengan 好看/好听/好玩儿/好吃 bila bisa), dan (5) 也 atau 都 bila bisa. Akhiri tiap kalimat dengan 。！？')
    copy = ('Tingkat: HSK 1 (Mandarin, Fase 1)\nKelas: Evaluasi Sabtu 12 Desember 2026 (Review 7), bagian Writing\nSoal: ' + prompt + '\n\nJawaban saya:\n{{ANSWER}}\n\n'
            'Tolong koreksi jawaban saya: tunjukkan setiap kesalahan beserta alasannya, tuliskan versi perbaikannya (hanzi plus pinyin), beri skor per kriteria (isi, pola, kosakata, hanzi dan tanda baca), dan beri 3 catatan prioritas untuk latihan berikutnya.')
    return dict(t='writing', title='Writing: rencana hari Sabtu', level='HSK 1: 3 sampai 6 kalimat sederhana', prompt=prompt, placeholder='Contoh awal: 星期六天气很好……',
        checks=[dict(label='3 sampai 6 kalimat', kind='sent', min=3, max=6),
                dict(label='Menyebut cuaca atau keadaan (天气 / 冷 / 热 / 好)', kind='re', re='天气|冷|热'),
                dict(label='Ada jam atau waktu (点 / 早上 / 中午 / 下午 / 晚上)', kind='re', re='点|早上|中午|下午|晚上'),
                dict(label='Memakai 想 atau 去 atau 在 + tempat', kind='re', re='想|去|在'),
                dict(label='Memakai 喜欢 atau 爱', kind='re', re='喜欢|爱'),
                dict(label='Berakhir dengan tanda baca (。！？)', kind='end')],
        model=m.glyph() + '<br><span class="ir" lang="id">' + m.tr(tr) + '</span><br><span class="ir">' + m.py + '</span>',
        rubric=['Isi (2 poin): cuaca, kegiatan pagi dengan jam, satu tempat tujuan, dan satu hal yang disukai.',
                'Pola (2 poin): jam sebelum kata kerja; 想 + 去 + tempat; 在 + tempat; 很/太/有点儿 + sifat tanpa 是; 喜欢 + kata kerja; 也 atau 都 sesudah subjek.',
                'Kosakata dan hanzi (1 poin): kata dari kelas minggu ini, tanda baca 。！？ di akhir kalimat.'],
        copy=copy)


KAL = [
 dict(hz='好吃', py='hǎo chī', ar='enak (dimakan)', cls='kata sifat', ctx='Pujilah makanan yang kamu makan di restoran.', re='好吃', minc=5,
      model=S('这 个 菜 真 好吃 ！'), tr='{这:Ini} {个:} {菜:masakan} {真:sungguh} {好吃:enak}!',
      note='Kata sifat tanpa 是, dengan penguat di depannya (很, 真, 非常, atau 太…了).', err='这 个 菜 是 好吃 (sifat tidak memakai 是: 这个菜很好吃).'),
 dict(hz='商店', py='shāng diàn', ar='toko', cls='kata benda', ctx='Katakan bahwa kamu pergi ke toko untuk membeli air.', re='商店', minc=5,
      model=S('我 去 商店 买 水 。'), tr='{我:Aku} {去:pergi ke} {商店:toko} {买:membeli} {水:air}.',
      note='去 + tempat tanpa kata “ke”; tujuan (买水) ditaruh sesudah tempat.', err='我 去 在 商店 (jangan campur 去 dan 在: 我去商店).'),
 dict(hz='下雨', py='xià yǔ', ar='turun hujan', cls='kata kerja', ctx='Katakan kepada temanmu bahwa hari ini hujan dan kamu di rumah.', re='下雨', minc=6,
      model=S('今天 下雨 ， 我 在 家 。'), tr='{今天:Hari ini} {下雨:hujan turun}, {我:aku} {在:di} {家:rumah}.',
      note='下雨 = kata kerja + objek; boleh ditambah 了 di akhir untuk keadaan baru (下雨了).', err='今天 有 下雨 (tidak perlu 有: 今天下雨).'),
 dict(hz='起床', py='qǐ chuáng', ar='bangun tidur', cls='kata kerja', ctx='Katakan jam berapa kamu bangun setiap hari.', re='起床', minc=5,
      model=S('我 早上 六 点 半 起床 。'), tr='{我:Aku} {早上:pagi} jam {六:enam} {点:} {半:setengah} {起床:bangun}.',
      note='Jam ditaruh SEBELUM kata kerja: 六点半起床, bukan 起床六点半.', err='我 起床 六 点 半 (jam harus sebelum kata kerja: 我六点半起床).'),
 dict(hz='猫', py='māo', ar='kucing', cls='kata benda', ctx='Katakan kepada temanmu bahwa kamu punya seekor kucing.', re='猫', minc=5,
      model=S('我 有 一|yì 只 猫 。'), tr='{我:Aku} {有:punya} {一:seekor} {只:} {猫:kucing}.',
      note='Angka + 只 + 猫. 一 dibaca yì sebelum 只 (nada 1).', err='我 有 一 猫 (penggolong hilang: 我有一只猫).'),
]


def kalimat():
    items = []
    for i, k in enumerate(KAL, 1):
        wh = word(k['hz'], k['py']).glyph()
        trh = k['model'].tr(k['tr'])
        items.append(dict(hz=k['hz'], wh=wh + ' <span class="hw w%d"><b>%s</b></span> · <span lang="id">%s</span> <span class="ir" lang="id">(%s)</span>' % (word(k['hz']).toks[0]['col'], disp(k['py']), k['ar'], k['cls']),
                          ctx=k['ctx'], re=k['re'], minc=k['minc'],
                          model=k['model'].glyph() + '<br><span class="ir">%s</span><br><span class="ir" lang="id">%s</span>' % (k['model'].py, trh),
                          note=k['note'], err=k['err'], plain='%s (%s, %s)' % (k['hz'], disp(k['py']), k['ar'])))
    allowed = ''.join(sorted(set(''.join(H1))))
    head = ('Tingkat: HSK 1 (Mandarin, Fase 1)\nKelas: Evaluasi Sabtu 12 Desember 2026 (Review 7), tema minggu ini (makanan, tempat, cuaca, rutinitas, hobi)\n'
            'Latihan: buat SATU kalimat HSK 1 dalam bahasa Mandarin untuk tiap kata vocab minggu ini.\n')
    tail = ('\nTolong koreksi tiap kalimat saya: tunjukkan kesalahan beserta alasannya, tuliskan versi perbaikannya (hanzi plus pinyin), beri skor per kriteria (kata target dipakai dengan tepat, pola/urutan kata, kosakata HSK 1, hanzi dan tanda baca), '
            'lalu beri 3 catatan prioritas untuk latihan berikutnya.')
    return dict(t='kalimat', title='Buat kalimat dari vocab minggu ini', level='HSK 1: 5 kalimat, satu kata per soal',
                intro='Tulis SATU kalimat bahasa Mandarin yang memakai kata target di tiap soal. Boleh juga memakai pola grammar minggu ini. Cek mandiri hanya berupa centang per kriteria karena kalimat bebas tidak bisa dinilai benar/salah mutlak; hasil lengkapnya dikoreksi Claude lewat tombol salin di bawah. Skor evaluasi tidak dihitung dari soal ini.',
                items=items, allowed=allowed, copy_head=head, copy_tail=tail)


def _kal_js():
    import zh1211_gw  # hanya untuk mengambil KALIMAT_JS yang sudah teruji
    return zh1211_gw.KALIMAT_JS


# =================== RAKIT
def build():
    L = listening(); R = reading(); V = vocab(); P = pron(); Gm = grammar(); W_ = writing(); K = kalimat()
    tabs = []
    tabs.append(dict(id='ringkasan', label='Ringkasan', blocks=[None, None]))
    tabs.append(dict(id='listening', label='1 · Listening', blocks=[L]))
    tabs.append(dict(id='reading', label='2 · Reading', blocks=R))
    tabs.append(dict(id='vocab', label='3 · Vocab', blocks=V))
    tabs.append(dict(id='lafal', label='4 · Pelafalan', blocks=[P['tabel'], P['p1'], P['p2'], P['chk'], P['mcq']]))
    tabs.append(dict(id='grammar', label='5 · Grammar', blocks=Gm))
    tabs.append(dict(id='writing', label='6 · Writing', blocks=[W_]))
    tabs.append(dict(id='kalimat', label='7 · Kalimat Vocab', blocks=[K]))
    rows = [dict(label='Listening', key='listening-0', tip='putar ulang audio kelas Listening 13, 15, 17, 19, 21; catat siapa yang bicara dan angka/jam yang disebut.'),
            dict(label='Reading', key='reading-1', tip='baca ulang teks pelan-pelan; hitung jam mulai + lama film.'),
            dict(label='Vocab (pilihan ganda)', key='vocab-0', tip='buka lagi kartu kelas Vocab 12, 14, 16, 18, 20.'),
            dict(label='Vocab (isian)', key='vocab-1', tip='ulangi kata satuan (只, 件) dan kata arah (前边, 后边).'),
            dict(label='Pelafalan', key='lafal-4', tip='dengarkan lagi tabel bunyi dan nada di tab Pelafalan (一, 不, 3+3, -r).'),
            dict(label='Grammar (pilihan ganda)', key='grammar-0', tip='baca ulang pola di Grammar+Writing 12, 14, 16, 18, 20.'),
            dict(label='Grammar (isian)', key='grammar-1', tip='ulangi pola 在 + kata kerja, 都, 太…了, 前边/后边.')]
    ring_html = ('<h3 lang="id">Evaluasi Sabtu: Mandarin HSK 1, pekan 7 sampai 11 Desember</h3>'
                 '<p class="instr" lang="id">Pengulangan materi Senin sampai Jumat: makanan dan minuman, tempat dan arah, cuaca dan pakaian, rutinitas harian, hobi dan hewan peliharaan. Tidak ada materi baru; semua kata dan pola sudah diajarkan. Tujuh bagian: Listening, Reading, Vocab, Pelafalan, Grammar, Writing, dan Kalimat Vocab. Skor total ada di atas, skor per bagian ada di bawah.</p>'
                 '<ul lang="id"><li>Listening: 5 soal baru dari audio kelas minggu ini.</li><li>Reading: satu teks pendek, 5 soal.</li><li>Vocab: 11 pilihan ganda dan 5 isian.</li><li>Pelafalan: audio kata, pasangan bunyi, tabel bunyi dan nada beraudio, daftar periksa, 7 soal.</li><li>Grammar: 10 pilihan ganda dan 5 isian.</li><li>Writing: 3 sampai 6 kalimat, cek mandiri, salin untuk dikoreksi Claude.</li><li>Kalimat Vocab: 5 kalimat dari kata vocab minggu ini (tanpa skor otomatis).</li></ul>')
    tabs[0]['blocks'] = [dict(t='html', html=ring_html), dict(t='sumry', title='Skor per bagian', instr='Writing, Kalimat Vocab, dan daftar periksa pelafalan tidak punya skor otomatis.', rows=rows)]
    sub = ('Evaluasi pengulangan, Sabtu 12 Desember 2026. Mandarin HSK 1: materi 7 sampai 11 Desember (makanan dan minuman, tempat dan arah, cuaca dan pakaian, rutinitas harian, hobi dan hewan peliharaan). '
           'Semua tipe soal: Listening, Reading, Vocab, Pelafalan, Grammar, Writing, dan Kalimat Vocab.')
    how = ['Kerjakan tiap tab berurutan. Audio Listening dan Pelafalan dipakai ulang dari kelas minggu ini.',
           'Jawaban salah dibahas lengkap: kenapa pilihanmu salah, jawaban benar, contoh dengan warna per kata, dan tip. Tombol Pinyin dan Terjemahan bisa dimatikan untuk menguji diri.',
           'Lihat tab Ringkasan untuk skor per bagian dan bagian yang masih lemah (di bawah 70%). Writing dan Kalimat Vocab dikoreksi lewat Project Claude (tombol salin).']
    footer = ('Sumber/acuan: materi kelas Mandarin HSK 1 minggu ini di repo ini (Listening 13, 15, 17, 19, 21; Vocab 12, 14, 16, 18, 20; Grammar+Writing 12, 14, 16, 18, 20); level kata mengikuti silabus HSK 3.0 (2025), acuan daftar krmanik/HSK-3.0. '
              'Audio: Kokoro TTS v1.1-zh (suara bawaan Mandarin), dipakai ulang dari kelas asalnya. Halaman dibuat dengan bantuan Claude.')
    data = {'tabs': tabs}
    shell = ROOT + '/vocab-10/2026-12/vocab-10_jumat_4_12_2026.html'
    os.makedirs(OUTD + '/audio', exist_ok=True)
    shell_data_page(shell, OUT, 'Review 7 · Mandarin HSK 1 · Evaluasi Sabtu 12 Des 2026', 'Review 7: Mandarin HSK 1 · Evaluasi Sabtu 12 Desember 2026', sub, how, footer, data)
    s = open(OUT, encoding='utf-8').read()
    s = shell_patch.patch(s)
    a = "var tabs=D.tabs;"
    assert a in s
    s = s.replace(a, _kal_js() + a, 1)
    b = "else if(b.t==='writing')writing(card,b);"
    assert b in s
    s = s.replace(b, b + "else if(b.t==='kalimat')kalimat(card,b);", 1)
    open(OUT, 'w', encoding='utf-8').write(s)
    for src, dst in dict.fromkeys(COPY):
        shutil.copyfile(ROOT + '/' + src, OUTD + '/audio/' + dst)
    print('ok', OUT, len(dict.fromkeys(COPY)), 'audio')


if __name__ == '__main__':
    build()
