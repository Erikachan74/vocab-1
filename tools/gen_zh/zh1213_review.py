"""Evaluasi Minggu 13 Des 2026: Mandarin HSK 1 (review-9). Halaman data-shell + highlight per kata.
Materi: kelas Senin-Jumat 7-11 Des (Listening 13/15/17/19/21, Vocab 12/14/16/18/20, Grammar+Writing 12/14/16/18/20).
Jalankan: python3 zh1213_review.py  (hasil: review-9/2026-12/review-9_minggu_13_12_2026.html + audio/ salinan dari kelas minggu ini)."""
import sys, os, random, shutil, json, re, copy
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'gen_review'))
import zhlib
from zhlib import *
import zh1211_s
from zh1211_s import S, disp
import shell_patch

ROOT = '/home/claude/vocab-1'
OUTD = ROOT + '/review-9/2026-12'
OUT = OUTD + '/review-9_minggu_13_12_2026.html'
H1 = json.load(open('/tmp/hsk/New HSK (2025)/hsk_all_words.json'))['hsk1']
zhlib.LEX.update({'三十': 'sān shí', '下雪': 'xià xuě', '十二': 'shí èr', '十一': 'shí yī', '吃饭': 'chī fàn', '后边': 'hòu bian', '前边': 'qián bian', '里边': 'lǐ bian'})
random.seed(20261213)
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

# ---------- audio dipakai ulang dari kelas Listening minggu ini (BEDA dari Review 7: cerita/dialog lain)
LA = {
    'l13': ('Senin 7 Des · Listening 13, Cerita 1 (sarapan Xiao Ming)', 'listening-13/2026-12/audio/l13-zh-s1.mp3', '../../listening-13/2026-12/listening-13_senin_7_12_2026.html'),
    'l15': ('Selasa 8 Des · Listening 15, Dialog 2 (bertanya arah ke supermarket)', 'listening-15/2026-12/audio/l15-zh-d2.mp3', '../../listening-15/2026-12/listening-15_selasa_8_12_2026.html'),
    'l17': ('Rabu 9 Des · Listening 17, Dialog 3 (minuman dingin)', 'listening-17/2026-12/audio/l17-zh-d3.mp3', '../../listening-17/2026-12/listening-17_rabu_9_12_2026.html'),
    'l19': ('Kamis 10 Des · Listening 19, Dialog 3 (sudah jam berapa)', 'listening-19/2026-12/audio/l19-zh-d3.mp3', '../../listening-19/2026-12/listening-19_kamis_10_12_2026.html'),
    'l21': ('Jumat 11 Des · Listening 21, Dialog 2 (ajakan main ke rumah)', 'listening-21/2026-12/audio/l21-zh-d2.mp3', '../../listening-21/2026-12/listening-21_jumat_11_12_2026.html'),
}


def aud(k):
    lab, src, page = LA[k]
    dst = 'r9-%s' % os.path.basename(src)
    COPY.append((src, dst))
    return ('<span style="display:block;margin:0 0 10px"><b lang="id">%s</b><audio controls preload="metadata" src="audio/%s" style="display:block;width:100%%;margin:6px 0 2px"></audio>'
            '<a class="dl" href="audio/%s" download>Unduh mp3</a> · <a href="%s">transkrip di kelas aslinya</a></span>') % (lab, dst, dst, page)


def idq(t): return '<span lang="id">%s</span>' % t


# =================== 1. LISTENING (5 soal, satu per hari; soal BARU dan audio BERBEDA dari Review 7)
def listening():
    qs = []
    # Senin (tersurat): Cerita 1
    o = [S('茶'), S('牛奶'), S('面包'), S('鸡蛋')]
    qs.append(mq(aud('l13') + idq('Xiao Ming tidak minum apa?'), G(*o), 0,
        ['Benar (tersurat). Teks: “我不喝茶，妈妈喜欢喝茶”. ' + ex(S('我 不 喝 茶 。'), '{我:Aku} {不:tidak} {喝:minum} {茶:teh}.'),
         'Salah: 牛奶 justru minuman yang ia suka (“也喜欢喝牛奶”). ' + ex(S('我 喜欢 喝 牛奶 。'), '{我:Aku} {喜欢:suka} {喝:minum} {牛奶:susu}.'),
         '面包 bukan minuman; itu makanan yang ia suka makan. ' + ex(S('早上 我 吃 面包 。'), '{早上:Pagi} {我:aku} {吃:makan} {面包:roti}.'),
         '鸡蛋 bukan minuman; itu makanan yang ia suka makan. ' + ex(S('我 想 吃 鸡蛋 。'), '{我:Aku} {想:ingin} {吃:makan} {鸡蛋:telur}.')],
        'Soalnya “tidak minum”. Cari kata 不喝 dan bedakan 喝 (minum) dari 吃 (makan).'))
    # Selasa (tersirat): Dialog 2
    o = ['Ia tidak tahu letak supermarket (ia orang yang sedang mencari jalan)', 'Ia bekerja di supermarket', 'Ia sudah berada di dalam supermarket', 'Ia mau membeli taksi']
    qs.append(mq(aud('l15') + idq('王先生 bertanya ') + S('请问 ， 超市 在 哪儿 ？').glyph() + idq(' Apa yang tersirat tentang 王先生?'), o, 0,
        ['Benar (tersirat). Orang yang bertanya “请问……在哪儿？” belum tahu tempatnya; 小红 lalu menunjukkan: “在那个商店后边”. ' + ex(S('请问 ， 医院 在 哪儿 ？'), '{请问:Permisi}, {医院:rumah sakit} {在:ada di} {哪儿:mana}?'),
         'Tidak ada petunjuk ia bekerja di sana; ia justru bertanya letaknya. ' + ex(S('我 在 超市 工作 。'), '{我:Aku} {在:di} {超市:supermarket} {工作:bekerja}.'),
         'Kalau sudah di dalam, ia tidak perlu bertanya letaknya. ' + ex(S('我 在 超市 里 。'), '{我:Aku} {在:di} {超市:supermarket} {里:dalam}.'),
         'Tidak ada pembicaraan tentang taksi atau membeli apa pun di dialog ini. ' + ex(S('我 想 坐 出租车 。'), '{我:Aku} {想:ingin} {坐:naik} {出租车:taksi}.')],
        'Soal tersirat: perhatikan kata 请问 (permisi, bolehkah bertanya). Orang bertanya karena belum tahu.'))
    # Rabu (tersurat): Dialog 3
    o = [S('冷 水'), S('热 水'), S('牛奶'), S('茶')]
    qs.append(mq(aud('l17') + S('小明 想 喝 什么 ？').glyph(), G(*o), 0,
        ['Benar (tersurat). 小明 berkata “我想喝一杯冷水”. ' + ex(S('我 想 喝 冷 水 。'), '{我:Aku} {想:ingin} {喝:minum} {冷:dingin} {水:air}.'),
         'Kebalikannya: 小明 mau air dingin (冷水), bukan air panas. ' + ex(S('我 喝 热 水 。'), '{我:Aku} {喝:minum} {热:panas} {水:air}.'),
         '牛奶 tidak disebut di dialog ini. ' + ex(S('孩子 喜欢 喝 牛奶 。'), '{孩子:Anak} {喜欢:suka} {喝:minum} {牛奶:susu}.'),
         '茶 tidak disebut di dialog ini. ' + ex(S('爸爸 喜欢 喝 茶 。'), '{爸爸:Ayah} {喜欢:suka} {喝:minum} {茶:teh}.')],
        'Jawaban ada di ucapan 小明 sesudah 不想: 我想喝……'))
    # Kamis (tersurat): Dialog 3
    o = [S('饭店'), S('学校'), S('电影院'), S('医院')]
    qs.append(mq(aud('l19') + S('他们 想 去 哪儿 吃饭 ？').glyph(), G(*o), 0,
        ['Benar (tersurat). 大卫 berkata “我们去饭店吧”. ' + ex(S('我们 去 饭店 吃饭 吧 。'), '{我们:Kita} {去:pergi ke} {饭店:restoran} {吃饭:makan} {吧:yuk}.'),
         'Sekolah tidak disebut; mereka mau makan siang, bukan belajar. ' + ex(S('我 在 学校 读书 。'), '{我:Aku} {在:di} {学校:sekolah} {读书:belajar}.'),
         'Bioskop tidak disebut di dialog ini. ' + ex(S('我们 去 电影院 吧 。'), '{我们:Kita} {去:pergi ke} {电影院:bioskop} {吧:yuk}.'),
         'Rumah sakit tidak disebut; tidak ada yang sakit. ' + ex(S('妈妈 在 医院 。'), '{妈妈:Ibu} {在:di} {医院:rumah sakit}.')],
        'Dengarkan jam yang disebut (十二点, siang) lalu tempat sesudah 去.'))
    # Jumat (tersirat): Dialog 2
    o = ['Tidak; ia harus pergi ke sekolah', 'Ya; ia akan datang jam dua', 'Ya; ia mau mengajak kucingnya', 'Tidak; ia marah kepada 小王']
    qs.append(mq(aud('l21') + idq('Apakah 小红 akan datang ke rumah 小王 pada hari Minggu?'), o, 0,
        ['Benar (tersirat). 小红 berkata “对不起，星期天我要去学校” (maaf, hari Minggu aku harus ke sekolah), jadi ia tidak datang. 小王 membalas “没事”. ' + ex(S('对不起 ， 星期天 我 要 去 学校 。'), '{对不起:Maaf}, {星期天:hari Minggu} {我:aku} {要:harus} {去:pergi ke} {学校:sekolah}.'),
         'Tidak ada jam atau janji untuk datang; ia menolak. ' + ex(S('两 点 我 在 家 。'), '{两:Dua} {点:} aku {我:} {在:di} {家:rumah}.'),
         'Tidak ada kucing di dialog ini; yang ada hanya ajakan bermain. ' + ex(S('我 有 一|yì 只 猫 。'), '{我:Aku} {有:punya} {一:seekor} {只:} {猫:kucing}.'),
         '小红 meminta maaf (对不起), bukan marah. ' + ex(S('对不起 ！ 没事 。'), '{对不起:Maaf}! {没事:Tidak apa-apa}.')],
        'Penolakan sopan di Mandarin sering diawali 对不起, lalu alasan. Kesimpulan “tidak datang” tidak diucapkan langsung.'))
    for q_ in qs: q_['q'] = '<span style="display:block">%s</span>' % q_['q']
    return dict(t='mcq', title='Listening: 5 soal baru dari audio kelas minggu ini (3 tersurat, 2 tersirat)',
                instr='Putar audio di tiap soal (cerita atau dialog dari kelas aslinya; pertanyaan kelas aslinya ikut dibacakan, tetapi kerjakan soal yang tertulis di sini). Pembahasan muncul setelah menjawab. Transkrip lengkap ada di kelas aslinya (tautan di bawah audio).', qs=qs)


# =================== 2. READING (satu teks, 5 soal)
def reading():
    T = [
     (S('今天 星期天 ， 外边 下雨 ， 有点儿 冷 。'), '{今天:Hari ini} {星期天:Minggu}, {外边:di luar} {下雨:hujan turun}, {有点儿:agak} {冷:dingin}.'),
     (S('我 八 点 起床 ， 穿 一|yí 件 新 衣服 。'), 'Jam {八:delapan} aku {起床:bangun}, {穿:memakai} satu {件:helai} {新:baru} {衣服:baju}.'),
     (S('妈妈 在 家 做饭 ， 爸爸 在 看 电视 。'), '{妈妈:Ibu} {在:di} {家:rumah} {做饭:memasak}, {爸爸:ayah} {在:sedang} {看:menonton} {电视:televisi}.'),
     (S('中午 我们 吃 米饭 和 菜 ， 菜 很 好吃 。'), '{中午:Siang}, {我们:kami} {吃:makan} {米饭:nasi} {和:dan} {菜:sayur}, {菜:lauknya} {很:sangat} {好吃:enak}.'),
     (S('下午 一 点 ， 我 的 朋友 小王 来 我 家 。'), '{下午:Sore} jam {一:satu}, {我:} {的:} {朋友:temanku} {小王:Xiao Wang} {来:datang ke} {我:} {家:rumahku}.'),
     (S('我们 一起 听 歌 ， 也 玩 电脑 。'), '{我们:Kami} {一起:bersama-sama} {听:mendengarkan} {歌:lagu}, {也:juga} {玩:bermain} {电脑:komputer}.'),
     (S('我 家 有 一|yì 只 狗 ， 小王 说 ： “ 它 真 漂亮 ！ ”'), '{我:} {家:Di rumahku} {有:ada} {一:seekor} {只:} {狗:anjing}, {小王:Xiao Wang} {说:berkata}: “{它:Dia} {真:sungguh} {漂亮:cantik}!”'),
     (S('晚上 六 点 ， 小王 回 家 。'), '{晚上:Malam} jam {六:enam}, {小王:Xiao Wang} {回:pulang ke} {家:rumah}.'),
    ]
    html_t = '<h3 lang="id">Teks: Hari Minggu di rumah</h3><p class="instr" lang="id">Baca dulu, lalu jawab 5 soal. Terjemahan bisa dimatikan lewat tombol di atas.</p>'
    for s, t in T:
        html_t += '<div class="exl"><div class="zhq">%s</div><div class="gloss" lang="id">%s</div></div>' % (s.glyph(), s.tr(t))
    qs = []
    o = [S('下雨 ， 有点儿 冷'), S('下雪 ， 很 冷'), S('很 热'), S('天气 很 好')]
    qs.append(mq(S('今天 天气 怎么样 ？').glyph(), G(*o), 0,
        ['Benar (tersurat). Teks: “外边下雨，有点儿冷”. ' + ex(S('今天 下雨 ， 有点儿 冷 。'), '{今天:Hari ini} {下雨:hujan turun}, {有点儿:agak} {冷:dingin}.'),
         'Teks tidak menyebut salju. ' + ex(S('外边 下雪 了 。'), '{外边:Di luar} {下雪:turun salju} {了:}.'),
         'Kebalikannya: cuaca dingin, bukan panas. ' + ex(S('今天 很 热 。'), '{今天:Hari ini} {很:sangat} {热:panas}.'),
         'Cuacanya hujan, jadi bukan cuaca baik. ' + ex(S('今天 天气 很 好 。'), '{今天:Hari ini} {天气:cuaca} {很:sangat} {好:baik}.')],
        'Cari kalimat pertama: 下雨 (hujan) dan 有点儿冷 (agak dingin).'))
    o = [S('看 电视'), S('做饭'), S('睡觉'), S('开车')]
    qs.append(mq(S('爸爸 在 做 什么 ？').glyph(), G(*o), 0,
        ['Benar (tersurat). Teks: “爸爸在看电视”. 在 + kata kerja = sedang. ' + ex(S('爸爸 在 看 电视 。'), '{爸爸:Ayah} {在:sedang} {看:menonton} {电视:televisi}.'),
         '做饭 dilakukan ibu, bukan ayah. ' + ex(S('妈妈 在 做饭 。'), '{妈妈:Ibu} {在:sedang} {做饭:memasak}.'),
         'Tidur tidak disebut di teks. ' + ex(S('它 在 睡觉 。'), '{它:Dia} {在:sedang} {睡觉:tidur}.'),
         'Mengemudi tidak disebut di teks. ' + ex(S('爸爸 开车 去 上班 。'), '{爸爸:Ayah} {开车:mengemudi} {去:pergi} {上班:bekerja}.')],
        'Perhatikan siapa pelakunya: 妈妈 (ibu) memasak, 爸爸 (ayah) menonton TV.'))
    o = [S('五 个 小时'), S('三 个 小时'), S('四 个 小时'), S('六 个 小时')]
    qs.append(mq(idq('小王 datang jam satu siang (下午一点) dan pulang jam enam malam. Berapa lama ia berada di rumah penulis?'), G(*o), 0,
        ['Benar (dihitung). 下午一点 sampai 晚上六点 = 5 jam. Lamanya tidak ditulis di teks; kamu menghitungnya. ' + ex(S('我 在 家 五 个 小时 。'), '{我:Aku} {在:di} {家:rumah} {五:lima} {个:} {小时:jam}.'),
         'Tiga jam berarti ia pulang jam empat. ' + ex(S('火车 要 三 个 小时 。'), '{火车:Kereta} {要:memakan} {三:tiga} {个:} {小时:jam}.'),
         'Empat jam berarti ia pulang jam lima. ' + ex(S('我 学习 四 个 小时 。'), '{我:Aku} {学习:belajar} {四:empat} {个:} {小时:jam}.'),
         'Enam jam berarti ia datang jam dua belas. ' + ex(S('我 工作 六 个 小时 。'), '{我:Aku} {工作:bekerja} {六:enam} {个:} {小时:jam}.')],
        'Jam selesai dikurangi jam mulai: 6 − 1 = 5 jam. Jam malam 六点 = jam 18.'))
    o = [S('小王'), S('爸爸'), S('妈妈'), S('我')]
    qs.append(mq(idq('Siapa yang berkata ') + S('它 真 漂亮 ！').glyph() + idq(' (tentang anjing)?'), G(*o), 0,
        ['Benar (tersurat). Teks: “小王说：‘它真漂亮！’”. 它 = anjing. ' + ex(S('它 真 漂亮 。'), '{它:Dia} {真:sungguh} {漂亮:cantik}.'),
         'Ayah hanya menonton TV; ia tidak berbicara di teks. ' + ex(S('爸爸 在 看 电视 。'), '{爸爸:Ayah} {在:sedang} {看:menonton} {电视:televisi}.'),
         'Ibu sedang memasak; tidak ada ucapan ibu di teks. ' + ex(S('妈妈 做 的 菜 很 好吃 。'), '{妈妈:Ibu} {做:masak} {的:} {菜:masakan} {很:sangat} {好吃:enak}.'),
         'Penulis pemilik anjing, bukan yang memuji. ' + ex(S('我 家 有 一|yì 只 狗 。'), '{我:Rumahku} {家:} {有:ada} {一:seekor} {只:} {狗:anjing}.')],
        'Cari tanda kutip “ ” dan kata 说 (berkata): siapa yang disebut sebelum 说?'))
    o = ['Karena hujan dan agak dingin di luar', 'Karena semua orang sakit', 'Karena hari itu hari libur nasional', 'Karena penulis tidak punya baju']
    qs.append(mq(idq('Mengapa penulis dan keluarganya tinggal di rumah seharian?'), o, 0,
        ['Benar (tersirat). Teks hanya menulis 外边下雨，有点儿冷; alasan tinggal di rumah disimpulkan dari cuaca. ' + ex(S('外边 下雨 ， 我 在 家 。'), '{外边:Di luar} {下雨:hujan turun}, {我:aku} {在:di} {家:rumah}.'),
         'Tidak ada yang sakit di teks. ' + ex(S('妈妈 在 医院 。'), '{妈妈:Ibu} {在:di} {医院:rumah sakit}.'),
         'Teks tidak menyebut hari libur nasional; hanya 星期天. ' + ex(S('今天 星期天 。'), '{今天:Hari ini} {星期天:Minggu}.'),
         'Ia justru memakai baju baru (新衣服). ' + ex(S('我 有 新 衣服 。'), '{我:Aku} {有:punya} {新:baru} {衣服:baju}.')],
        'Soal tersirat: alasan tidak ditulis langsung. Hubungkan kalimat pertama (cuaca) dengan kegiatan di rumah.'))
    return [dict(t='html', html=html_t), dict(t='mcq', title='Reading: 5 soal', instr='Baca teks di atas dulu. Jawaban ada di teks (atau dihitung dari angka di teks).', qs=qs)]


# =================== 3. VOCAB
def vocab():
    qs = []
    qs.append(mq(S('饭店').glyph() + ' <span lang="id">artinya …</span>', ['restoran; hotel', 'rumah sakit', 'toko buku', 'sekolah'], 0,
        ['Benar. 饭 = nasi/makanan, 店 = toko/tempat. ' + ex(S('我们 去 饭店 吃饭 。'), '{我们:Kita} {去:pergi ke} {饭店:restoran} {吃饭:makan}.'),
         '“Rumah sakit” adalah 医院. ' + ex(S('妈妈 在 医院 。'), '{妈妈:Ibu} {在:di} {医院:rumah sakit}.'),
         '“Toko buku” adalah 书店. ' + ex(S('书店 在 学校 里 。'), '{书店:Toko buku} {在:ada di} {学校:sekolah} {里:dalam}.'),
         '“Sekolah” adalah 学校. ' + ex(S('我 去 学校 。'), '{我:Aku} {去:pergi ke} {学校:sekolah}.')],
        '店 diàn dipakai pada 饭店, 商店, 书店: tempat usaha.'))
    qs.append(mq('“Gelas” dalam bahasa Mandarin adalah …', G(S('杯子'), S('面包'), S('米饭'), S('牛奶')), 0,
        ['Benar. ' + ex(S('杯子 里 有 水 。'), '{杯子:Gelas} {里:di dalam} {有:ada} {水:air}.'),
         '面包 = roti. ' + ex(S('我 吃 面包 。'), '{我:Aku} {吃:makan} {面包:roti}.'),
         '米饭 = nasi. ' + ex(S('我们 吃 米饭 。'), '{我们:Kita} {吃:makan} {米饭:nasi}.'),
         '牛奶 = susu. ' + ex(S('孩子 喝 牛奶 。'), '{孩子:Anak} {喝:minum} {牛奶:susu}.')],
        '杯子 bēi zi: 子 netral; hitungannya 一杯 / 一个杯子.'))
    qs.append(mq(S('穿').glyph() + ' <span lang="id">artinya …</span>', ['memakai (pakaian)', 'membeli', 'menjual', 'melihat'], 0,
        ['Benar. 穿 dipakai untuk pakaian, sepatu, celana. ' + ex(S('我 穿 新 衣服 。'), '{我:Aku} {穿:memakai} {新:baru} {衣服:baju}.'),
         '“Membeli” adalah 买. ' + ex(S('我 买 衣服 。'), '{我:Aku} {买:membeli} {衣服:baju}.'),
         '“Menjual” adalah 卖. ' + ex(S('商店 卖 衣服 。'), '{商店:Toko} {卖:menjual} {衣服:baju}.'),
         '“Melihat/menonton” adalah 看. ' + ex(S('我 看 电视 。'), '{我:Aku} {看:menonton} {电视:televisi}.')],
        '穿 chuān + pakaian. Bunyi ch- berhembus, lidah menggulung.'))
    qs.append(mq('“Kereta api” dalam bahasa Mandarin adalah …', G(S('火车'), S('出租车'), S('电视'), S('电脑')), 0,
        ['Benar. 火 = api, 车 = kendaraan. ' + ex(S('火车 要 三 个 小时 。'), '{火车:Kereta api} {要:memakan} {三:tiga} {个:} {小时:jam}.'),
         '出租车 = taksi. ' + ex(S('我 坐 出租车 回 家 。'), '{我:Aku} {坐:naik} {出租车:taksi} {回:pulang ke} {家:rumah}.'),
         '电视 = televisi. ' + ex(S('我 看 电视 。'), '{我:Aku} {看:menonton} {电视:televisi}.'),
         '电脑 = komputer. ' + ex(S('他 玩 电脑 。'), '{他:Dia} {玩:bermain} {电脑:komputer}.')],
        '车 chē = kendaraan: 火车, 出租车, 开车.'))
    qs.append(mq('“Menit” dalam bahasa Mandarin adalah …', G(S('分钟'), S('小时'), S('时间'), S('点')), 0,
        ['Benar. 分钟 = satuan menit. ' + ex(S('我 做饭 要 三十 分钟 。'), '{我:Aku} {做饭:memasak} {要:memakan} {三十:tiga puluh} {分钟:menit}.'),
         '小时 = jam sebagai lama waktu, lebih besar dari menit. ' + ex(S('火车 要 两 个 小时 。'), '{火车:Kereta} {要:memakan} {两:dua} {个:} {小时:jam}.'),
         '时间 = waktu secara umum. ' + ex(S('我 没有 时间 。'), '{我:Aku} {没有:tidak punya} {时间:waktu}.'),
         '点 = pukul (titik waktu), bukan lama waktu. ' + ex(S('现在 十二 点 。'), '{现在:Sekarang} {十二:dua belas} {点:}.')],
        '点 = jam di jam dinding; 小时 = durasi jam; 分钟 = durasi menit.'))
    qs.append(mq('“Menyanyi” dalam bahasa Mandarin adalah …', G(S('唱'), S('听'), S('写'), S('玩')), 0,
        ['Benar. 唱歌 = menyanyi. ' + ex(S('她 喜欢 唱 歌 。'), '{她:Dia} {喜欢:suka} {唱:menyanyi} {歌:lagu}.'),
         '听 = mendengarkan. ' + ex(S('我 喜欢 听 歌 。'), '{我:Aku} {喜欢:suka} {听:mendengarkan} {歌:lagu}.'),
         '写 = menulis. ' + ex(S('我 在 写 汉字 。'), '{我:Aku} {在:sedang} {写:menulis} {汉字:aksara Han}.'),
         '玩 = bermain. ' + ex(S('我们 去 玩 吧 。'), '{我们:Kita} {去:pergi} {玩:bermain} {吧:yuk}.')],
        '唱 chàng (nada 4), 听 tīng (nada 1): menyanyi vs mendengarkan.'))
    qs.append(mq(S('狗').glyph() + ' <span lang="id">artinya …</span>', ['anjing', 'kucing', 'ayam', 'burung'], 0,
        ['Benar. ' + ex(S('我 家 有 一|yì 只 狗 。'), '{我:Rumahku} {家:} {有:ada} {一:seekor} {只:} {狗:anjing}.'),
         '“Kucing” adalah 猫. ' + ex(S('我 的 猫 很 漂亮 。'), '{我:Kucingku} {的:} {猫:} {很:sangat} {漂亮:cantik}.'),
         'Ayam (鸡) hanya muncul pada 鸡蛋 (telur ayam). ' + ex(S('我 要 两 个 鸡蛋 。'), '{我:Aku} {要:mau} {两:dua} {个:butir} {鸡蛋:telur}.'),
         'Burung tidak diajarkan minggu ini.']
        , '狗 gǒu (nada 3) dan 猫 māo (nada 1) sering tertukar.'))
    qs.append(mq('Penggolong yang tepat: 一___衣服 (satu helai baju).', G(S('件'), S('只'), S('本'), S('杯')), 0,
        ['Benar. 件 dipakai untuk pakaian. ' + ex(S('我 买 一|yí 件 新 衣服 。'), '{我:Aku} {买:membeli} satu {件:helai} {新:baru} {衣服:baju}.'),
         '只 untuk hewan kecil. ' + ex(S('一|yì 只 猫 在 睡觉 。'), '{一:Seekor} {只:} {猫:kucing} {在:sedang} {睡觉:tidur}.'),
         '本 untuk buku. ' + ex(S('我 有 一|yì 本 书 。'), '{我:Aku} {有:punya} {一:satu} {本:buah} {书:buku}.'),
         '杯 untuk minuman dalam gelas. ' + ex(S('我 想 喝 一|yì 杯 水 。'), '{我:Aku} {想:ingin} {喝:minum} {一:segelas} {杯:} {水:air}.')],
        '衣服 → 件; 猫/狗 → 只; 书 → 本; 水/茶 → 杯.'))
    qs.append(mq('Lawan kata (antonim) dari 热 rè (panas) adalah …', G(S('冷'), S('新'), S('贵'), S('大')), 0,
        ['Benar. 热 ↔ 冷. ' + ex(S('今天 不 冷 ， 也 不 热 。'), '{今天:Hari ini} {不:tidak} {冷:dingin} {也:juga} {不:tidak} {热:panas}.'),
         '新 = baru; lawannya belum diajarkan minggu ini. ' + ex(S('我 有 新 衣服 。'), '{我:Aku} {有:punya} {新:baru} {衣服:baju}.'),
         '贵 = mahal; lawannya 便宜. ' + ex(S('这 件 衣服 太 贵 了 。'), '{这:Ini} {件:helai} {衣服:baju} {太:terlalu} {贵:mahal}.'),
         '大 = besar; lawannya 小. ' + ex(S('这 个 杯子 很 大 。'), '{这:Ini} {个:} {杯子:gelas} {很:sangat} {大:besar}.')],
        '冷 lěng (nada 3) dan 热 rè (nada 4): satu pasangan nada berbeda juga.'))
    qs.append(mq('“Pulang kerja” dalam bahasa Mandarin adalah …', G(S('下班'), S('上班'), S('下课'), S('起床')), 0,
        ['Benar. 下 = turun/selesai, 班 = shift kerja. ' + ex(S('妈妈 下午 六 点 下班 。'), '{妈妈:Ibu} {下午:sore} {六:enam} {点:} {下班:pulang kerja}.'),
         '上班 = berangkat kerja (kebalikan). ' + ex(S('爸爸 七 点 半 上班 。'), '{爸爸:Ayah} {七:tujuh} {点:} {半:setengah} {上班:berangkat kerja}.'),
         '下课 = pulang sekolah / kelas selesai. ' + ex(S('下午 四 点 下课 。'), '{下午:Sore} {四:empat} {点:} {下课:kelas selesai}.'),
         '起床 = bangun tidur. ' + ex(S('我 六 点 起床 。'), '{我:Aku} {六:enam} {点:} {起床:bangun}.')],
        '上 = mulai (上班, 上学); 下 = selesai (下班, 下课).'))
    mcq = dict(t='mcq', title='Pilihan ganda: kosakata minggu ini (soal baru)', instr='Kata dari tema makanan dan minuman, tempat dan arah, cuaca dan pakaian, rutinitas harian, hobi dan hewan peliharaan. Opsi sudah diacak.', qs=qs)

    def add(q, ans, show, e, hint, tip): return dict(q=q, ans=ans, show=show, e=kw(e), hint=hint, tip=tip)
    fills = [
        add('我喜欢___歌。 (menyanyi)', ['chang', '唱'], 'chàng (唱)', '唱歌 = menyanyi. ' + ex(S('她 在 唱 歌 。'), '{她:Dia} {在:sedang} {唱:menyanyi} {歌:lagu}.'), 'menyanyi; hanzi atau pinyin', '唱 chàng (nada 4), beda dengan 听 tīng.'),
        add('这___衣服很漂亮。 (penggolong baju)', ['jian', '件'], 'jiàn (件)', '件 = penggolong pakaian. ' + ex(S('这 件 衣服 很 漂亮 。'), '{这:Ini} {件:helai} {衣服:baju} {很:sangat} {漂亮:cantik}.'), 'penggolong; hanzi atau pinyin', '一件衣服, 两件衣服.'),
        add('孩子八点上___。 (berangkat sekolah)', ['xue', '学'], 'xué (学)', '上学 = berangkat sekolah. ' + ex(S('孩子 八 点 上学 。'), '{孩子:Anak} {八:delapan} {点:} {上学:berangkat sekolah}.'), 'belajar/sekolah; hanzi atau pinyin', '上学 shàng xué; 学 dibaca xué (nada 2).'),
        add('爸爸___车去上班。 (mengemudi)', ['kai', '开'], 'kāi (开)', '开车 = mengemudi. ' + ex(S('爸爸 开车 去 上班 。'), '{爸爸:Ayah} {开车:mengemudi} {去:pergi} {上班:bekerja}.'), 'mengemudi; hanzi atau pinyin', '开车 kāi chē: dua nada 1.'),
        add('我们去电影___看电影。 (gedung)', ['yuan', '院'], 'yuàn (院)', '电影院 = bioskop. ' + ex(S('我们 去 电影院 吧 。'), '{我们:Kita} {去:pergi ke} {电影院:bioskop} {吧:yuk}.'), 'gedung; hanzi atau pinyin', '院 yuàn: 医院, 电影院.'),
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
    dst = 'r9-' + os.path.basename(it['a'])
    COPY.append((src, dst)); it['a'] = 'audio/' + dst
    it['n'] = DAYN[vn] + '. ' + it.get('n', '') if it.get('n') else DAYN[vn] + '.'
    return it


def pron():
    # 12 kata dari lima kelas Vocab (items[w] = kata ke-w; items[0] = "semua kata")
    words = [take(12, 1, 4), take(12, 1, 13), take(14, 1, 3), take(14, 1, 8), take(16, 1, 6), take(16, 1, 8),
             take(18, 1, 1), take(18, 1, 9), take(18, 1, 14), take(20, 1, 3), take(20, 1, 10), take(20, 1, 14)]
    pairs = [take(12, 2, 0), take(12, 2, 2), take(14, 2, 0), take(14, 2, 2), take(16, 2, 3), take(20, 2, 1)]
    p1 = dict(t='pron', title='Dengar lalu tirukan: 12 kata dari kelas Senin sampai Jumat', instr='Putar, tirukan keras-keras, dan bandingkan dengan pinyin di bawah tiap kata. Audio sama dengan kelas aslinya (kata, jeda, kalimat contoh, jeda, kata lagi).', items=words)
    p2 = dict(t='pron', title='Pasangan bunyi mirip', instr='Dengarkan perbedaan tipis di tiap pasangan, lalu ulangi pelan-pelan.', items=pairs)
    # tabel bunyi dan nada beraudio: baris dipilih dari tabel kelas Vocab 12, 16, 18, 20
    base = laf(20)[0]['html']
    head = base[:base.index('<tbody>') + len('<tbody>')]
    tail = '</tbody></table></div><p class="instr" lang="id">Baris tabel diambil dari kelas Vocab Senin sampai Jumat (baris berbeda dari Evaluasi Sabtu). Pasangan yang mudah tertukar: 水 (shuǐ) dan 睡 (shuì), 哪儿 (nǎr) dan 那儿 (nàr), 回 (huí) dan 会 (huì), 冷 (lěng) dan 能 (néng), 写 (xiě) dan 谢 (xiè). Latihan ada di bawah.</p>'

    def row(vn, k):
        h = laf(vn)[0]['html']
        for r in re.findall(r'<tr>.*?</tr>', h, re.S):
            if 'fitur%d.mp3' % k in r:
                src = 'vocab-%d/2026-12/audio/v%d-zh-fitur%d.mp3' % (vn, vn, k)
                dst = 'r9-v%d-zh-fitur%d.mp3' % (vn, k)
                COPY.append((src, dst))
                return r.replace('audio/v%d-zh-fitur%d.mp3' % (vn, k), 'audio/' + dst)
        raise KeyError((vn, k))
    sel = [(12, 1), (12, 6), (12, 7), (14, 2), (14, 6), (14, 8), (16, 7), (16, 8), (18, 6), (18, 10), (20, 8), (20, 9)]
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
    q.append(mq('Kata mana yang bernada 2 (naik)?', G(S('玩'), S('冷'), S('热'), S('猫')), 0,
        ['Benar. 玩 wán nada 2, naik seperti bertanya “hah?”. ' + ex(S('我们 去 玩 吧 。'), '{我们:Kita} {去:pergi} {玩:bermain} {吧:yuk}.'),
         '冷 lěng nada 3 (rendah).', '热 rè nada 4 (turun tegas).', '猫 māo nada 1 (tinggi datar).'],
        'Nada 2 naik seperti bertanya. Contoh lain: 茶 chá, 时 shí, 前 qián.'))
    q.append(mq('小狗 xiǎo gǒu (dua nada 3 berurutan) diucapkan …', ['xiáo gǒu (yang pertama naik)', 'xiǎo gǒu (keduanya nada 3 penuh)', 'xiào gǒu', 'xiāo gǒu'], 0,
        ['Benar. Dua nada 3 berurutan: yang pertama dibaca nada 2, pinyin tetap ditulis xiǎo gǒu. ' + ex(S('我 有 一|yì 只 小 狗 。'), '{我:Aku} {有:punya} {一:seekor} {只:} {小:kecil} {狗:anjing}.'),
         'Dua nada 3 penuh sulit dan tidak dipakai.', 'Nada 4 pada xiǎo salah.', 'Nada 1 pada xiǎo salah.'],
        'Aturan: 3 + 3 → 2 + 3. Contoh: 你好, 很好, 可以, 小狗.'))
    q.append(mq('“一只猫” diucapkan …', ['yì zhī māo', 'yí zhī māo', 'yī zhī māo', 'yǐ zhī māo'], 0,
        ['Benar. 一 sebelum nada 1 (zhī) dibaca yì. ' + ex(S('我 家 有 一|yì 只 猫 。'), '{我:Rumahku} {家:} {有:ada} {一:seekor} {只:} {猫:kucing}.'),
         'yí dipakai sebelum nada 4 (一件 yí jiàn), bukan sebelum nada 1.', 'yī dipakai saat menghitung atau di akhir kata.', 'Nada 3 tidak dipakai untuk 一.'],
        '一 + nada 1/2/3 → yì. 一 + nada 4 → yí. Sendirian atau hitungan: yī.'))
    q.append(mq('“不去” (tidak pergi) diucapkan …', ['bú qù', 'bù qù', 'bǔ qù', 'bū qù'], 0,
        ['Benar. 不 sebelum nada 4 (qù) berubah menjadi bú. ' + ex(S('我 不|bú 去 学校 。'), '{我:Aku} {不:tidak} {去:pergi ke} {学校:sekolah}.'),
         'bù dipakai sebelum nada 1, 2, 3 (不听 bù tīng).', 'Nada 3 tidak dipakai untuk 不.', 'Nada 1 tidak dipakai untuk 不.'],
        '不 + nada 4 → bú: 不去, 不是, 不会. Sebelum nada lain tetap bù.'))
    q.append(mq('Beda 雪 xuě dan 学 xué terletak pada …', ['nada (3 untuk 雪, 2 untuk 学)', 'bunyi awalnya', 'bunyi akhirnya', 'tidak ada beda'], 0,
        ['Benar. Bunyinya sama (xue), nadanya berbeda: 雪 nada 3 (salju), 学 nada 2 (belajar). ' + ex(S('外边 下雪 了 。'), '{外边:Di luar} {下雪:turun salju} {了:}.'),
         'Bunyi awal sama: x-.', 'Bunyi akhir sama: -ue (dibaca “üe”).', 'Ada beda: nada dan arti.'],
        'Satu suku kata bisa berarti lain bila nadanya lain. Dengarkan nada, bukan hanya konsonan.'))
    q.append(mq('Taruh selembar kertas di depan mulut. Kata mana yang TIDAK menggerakkan kertas (tanpa hembusan)?', G(S('只'), S('唱'), S('穿'), S('吃')), 0,
        ['Benar. 只 zhī: zh- tanpa hembusan. ' + ex(S('一|yì 只 猫 在 睡觉 。'), '{一:Seekor} {只:} {猫:kucing} {在:sedang} {睡觉:tidur}.'),
         '唱 chàng: ch- berhembus kuat.', '穿 chuān: ch- berhembus kuat.', '吃 chī: ch- berhembus kuat.'],
        'Berhembus: p, t, k, q, c, ch. Tanpa hembusan: b, d, g, j, z, zh.'))
    q.append(mq('有点儿 yǒu diǎnr terdiri dari berapa suku kata saat diucapkan?', ['Dua (yǒu + diǎnr)', 'Tiga (yǒu + diǎn + ér)', 'Satu', 'Empat'], 0,
        ['Benar. 儿 menyatu dengan diǎn menjadi diǎnr, jadi total dua suku kata. ' + ex(S('今天 有点儿 冷 。'), '{今天:Hari ini} {有点儿:agak} {冷:dingin}.'),
         'Tiga suku kata salah: 儿 tidak dibaca terpisah.', 'Satu terlalu sedikit: ada yǒu dan diǎnr.', 'Empat tidak mungkin; hanya ada tiga hanzi.'],
        'Hitung hanzi lalu kurangi 儿: 有点儿 = 3 hanzi, 2 suku kata.'))
    return dict(tabel=dict(t='html', html=tabel), p1=p1, p2=p2, chk=chk, mcq=dict(t='mcq', title='Pilihan ganda: pelafalan', instr='Pembahasan muncul setelah menjawab.', qs=q))




# =================== 5. GRAMMAR
def grammar():
    q = []
    q.append(mq('“Dia ingin pergi ke bioskop.”', G(S('他 想 去 电影院'), S('他 去 想 电影院'), S('他 想 在 电影院'), S('他 想 电影院 去')), 0,
        ['Benar. Pola: Subjek + 想 + kata kerja + tempat. ' + ex(S('他 想 去 电影院 。'), '{他:Dia} {想:ingin} {去:pergi ke} {电影院:bioskop}.'),
         '想 harus sebelum kata kerja 去. ' + ex(S('我 想 去 商店 。'), '{我:Aku} {想:ingin} {去:pergi ke} {商店:toko}.'),
         '在 berarti “berada di”, bukan “pergi ke”; maknanya jadi “ingin berada di bioskop”. ' + ex(S('他 在 电影院 。'), '{他:Dia} {在:ada di} {电影院:bioskop}.'),
         'Kata kerja 去 tidak boleh ditaruh sesudah tempatnya. ' + ex(S('他 去 电影院 。'), '{他:Dia} {去:pergi ke} {电影院:bioskop}.')],
        'Subjek + 想 + 去 + tempat. 去 langsung diikuti tempat, tanpa kata “ke”.'))
    q.append(mq('“Rumah sakit ada di belakang toko buku.”', G(S('医院 在 书店 后边'), S('医院 书店 在 后边'), S('在 医院 书店 后边'), S('医院 在 后边 书店')), 0,
        ['Benar. Pola: benda + 在 + tempat acuan + arah. ' + ex(S('医院 在 书店 后边 。'), '{医院:Rumah sakit} {在:ada di} {书店:toko buku} {后边:belakang}.'),
         'Kata 在 harus langsung sesudah benda yang dicari. ' + ex(S('我 家 在 学校 前边 。'), '{我:Rumahku} {家:} {在:ada di} {学校:sekolah} {前边:depan}.'),
         '在 tidak diletakkan di awal kalimat. ' + ex(S('我 在 医院 。'), '{我:Aku} {在:di} {医院:rumah sakit}.'),
         'Urutan terbalik: tempat acuan (书店) ditulis sebelum arah (后边). ' + ex(S('书店 在 医院 后边 。'), '{书店:Toko buku} {在:ada di} {医院:rumah sakit} {后边:belakang}.')],
        'Benda + 在 + acuan + 前边/后边/里/外边.'))
    q.append(mq('“Cuaca hari ini bagaimana?”', G(S('今天 天气 怎么样 ？'), S('今天 怎么样 天气 ？'), S('今天 天气 怎么样 吗 ？'), S('怎么样 今天 天气 ？')), 0,
        ['Benar. 怎么样 di akhir kalimat. ' + ex(S('今天 天气 怎么样 ？'), '{今天:Hari ini} {天气:cuaca} {怎么样:bagaimana}?'),
         '怎么样 tidak dipindah ke tengah. ' + ex(S('这 件 衣服 怎么样 ？'), '{这:Ini} {件:helai} {衣服:baju} {怎么样:bagaimana}?'),
         'Jangan menambah 吗 pada kalimat dengan kata tanya. ' + ex(S('你 好 吗 ？'), '{你:Kamu} {好:baik} {吗:}?'),
         'Kata tanya tidak ditaruh di awal kalimat seperti dalam bahasa Inggris.'],
        'Kata tanya Mandarin tetap di posisi jawaban: 天气怎么样？ → 天气很好.'))
    q.append(mq('“Hari ini agak panas.”', G(S('今天 有点儿 热'), S('今天 热 有点儿'), S('今天 很 有点儿 热'), S('今天 是 有点儿 热')), 0,
        ['Benar. 有点儿 + kata sifat = agak (kurang enak). ' + ex(S('今天 有点儿 热 。'), '{今天:Hari ini} {有点儿:agak} {热:panas}.'),
         '有点儿 harus sebelum kata sifat. ' + ex(S('我 有点儿 冷 。'), '{我:Aku} {有点儿:agak} {冷:dingin}.'),
         '很 dan 有点儿 tidak dipakai bersama. ' + ex(S('今天 很 热 。'), '{今天:Hari ini} {很:sangat} {热:panas}.'),
         'Kata sifat tidak memakai 是 sebagai penghubung. ' + ex(S('我 很 高兴 。'), '{我:Aku} {很:sangat} {高兴:senang}.')],
        '有点儿 + sifat, biasanya untuk hal yang kurang menyenangkan; 一点儿 sesudah sifat berarti “lebih”.'))
    q.append(mq('“Aku membeli dua helai baju baru.”', G(S('我 买 两 件 新 衣服'), S('我 买 两 个 新 衣服'), S('我 买 新 两 件 衣服'), S('我 买 衣服 两 件')), 0,
        ['Benar. Angka + penggolong + sifat + benda: 两件新衣服. ' + ex(S('我 买 两 件 新 衣服 。'), '{我:Aku} {买:membeli} {两:dua} {件:helai} {新:baru} {衣服:baju}.'),
         '个 adalah penggolong umum, tetapi pakaian memakai 件. ' + ex(S('我 买 两 个 杯子 。'), '{我:Aku} {买:membeli} {两:dua} {个:buah} {杯子:gelas}.'),
         '新 (sifat) ditaruh sesudah angka dan penggolong. ' + ex(S('我 有 一|yì 件 新 衣服 。'), '{我:Aku} {有:punya} {一:satu} {件:helai} {新:baru} {衣服:baju}.'),
         'Jumlah dan penggolong harus sebelum bendanya. ' + ex(S('我 有 两 本 书 。'), '{我:Aku} {有:punya} {两:dua} {本:buah} {书:buku}.')],
        'Angka + penggolong + (sifat) + benda. 2 dibaca 两 sebelum penggolong.'))
    q.append(mq('“Ayah bangun jam setengah tujuh.”', G(S('爸爸 六 点 半 起床'), S('爸爸 起床 六 点 半'), S('爸爸 起床 在 六 点 半'), S('爸爸 半 六 点 起床')), 0,
        ['Benar. Kata waktu sebelum kata kerja. ' + ex(S('爸爸 六 点 半 起床 。'), '{爸爸:Ayah} {六:enam} {点:} {半:setengah} {起床:bangun}.'),
         'Kata waktu tidak ditaruh sesudah kata kerja. ' + ex(S('我 七 点 上班 。'), '{我:Aku} {七:tujuh} {点:} {上班:berangkat kerja}.'),
         'Tidak memakai 在 untuk jam. ' + ex(S('我 在 家 。'), '{我:Aku} {在:di} {家:rumah}.'),
         'Urutan jam salah: ditulis 六点半 (angka + 点 + 半), bukan 半六点. ' + ex(S('现在 七 点 半 。'), '{现在:Sekarang} {七:tujuh} {点:} {半:setengah}.')],
        'Subjek + waktu + kata kerja: 我六点半起床.'))
    q.append(mq('“Aku suka kucing, dia juga suka kucing.”', G(S('我 喜欢 猫 ， 他 也 喜欢 猫'), S('我 喜欢 猫 ， 他 喜欢 也 猫'), S('我 喜欢 猫 ， 也 他 喜欢 猫'), S('我 喜欢 猫 ， 他 喜欢 猫 也')), 0,
        ['Benar. 也 sesudah subjek, sebelum kata kerja. ' + ex(S('他 也 喜欢 猫 。'), '{他:Dia} {也:juga} {喜欢:suka} {猫:kucing}.'),
         '也 tidak ditaruh sesudah kata kerja. ' + ex(S('我 也 去 。'), '{我:Aku} {也:juga} {去:pergi}.'),
         '也 tidak ditaruh sebelum subjek. ' + ex(S('我 也 喜欢 听 歌 。'), '{我:Aku} {也:juga} {喜欢:suka} {听:mendengarkan} {歌:lagu}.'),
         '也 tidak ditaruh di akhir kalimat seperti “juga” dalam bahasa Indonesia. ' + ex(S('妈妈 也 在 家 。'), '{妈妈:Ibu} {也:juga} {在:di} {家:rumah}.')],
        'Subjek + 也 + kata kerja. Bandingkan 都: Subjek + 都 + kata kerja.'))
    q.append(mq('“Lagu yang dia nyanyikan enak didengar.”', G(S('他 唱 的 歌 很 好听'), S('他 唱 的 歌 很 听 好'), S('他 的 唱 歌 很 好听'), S('很 好听 他 唱 的 歌')), 0,
        ['Benar. 唱的歌 = lagu yang dinyanyikan; 很好听 = sangat enak didengar. ' + ex(S('他 唱 的 歌 很 好听 。'), '{他:Dia} {唱:menyanyi} {的:} {歌:lagu} {很:sangat} {好听:enak didengar}.'),
         '好听 adalah satu kata (好 + 听), urutannya tidak dibalik. ' + ex(S('这 个 歌 好听 吗 ？'), '{这:Ini} {个:} {歌:lagu} {好听:enak didengar} {吗:}?'),
         '的 harus langsung sesudah kata kerja yang menerangkan 歌. ' + ex(S('我 买 的 书 很 好看 。'), '{我:Aku} {买:beli} {的:} {书:buku} {很:sangat} {好看:bagus}.'),
         'Sifat 很好听 ditaruh sesudah subjek, bukan di awal kalimat. ' + ex(S('歌 很 好听 。'), '{歌:Lagunya} {很:sangat} {好听:enak didengar}.')],
        '好 + kata kerja = “enak/mudah …”: 好听, 好看, 好吃, 好玩儿.'))
    mcq = dict(t='mcq', title='Pilihan ganda: pola grammar minggu ini (soal baru)', instr='Pola dari Senin sampai Jumat: 想 + kata kerja, 在 dan arah tempat, 怎么样 dan 有点儿, penggolong 件, urutan waktu dan kata kerja, 也, serta 好 + kata kerja. Opsi sudah diacak.', qs=q)

    def add(q, ans, show, e, hint, tip): return dict(q=q, ans=ans, show=show, e=kw(e), hint=hint, tip=tip)
    fills = [
        add('今天___热了！ (terlalu)', ['tai', '太'], 'tài (太)', 'Pola 太…了. ' + ex(S('今天 太 热 了 。'), '{今天:Hari ini} {太:terlalu} {热:panas}.'), 'terlalu; hanzi atau pinyin', '太 + sifat + 了: 太热了, 太贵了.'),
        add('我___想吃面包，我想吃饺子。 (tidak)', ['bu', '不'], 'bù (不)', '不想 = tidak ingin. ' + ex(S('我 不 想 吃 面包 。'), '{我:Aku} {不:tidak} {想:ingin} {吃:makan} {面包:roti}.'), 'tidak; hanzi atau pinyin', '不 + 想 + kata kerja.'),
        add('你想去___儿？ (mana)', ['na', '哪'], 'nǎ (哪)', '哪儿 = di/ke mana. ' + ex(S('你 想 去 哪儿 ？'), '{你:Kamu} {想:ingin} {去:pergi ke} {哪儿:mana}?'), 'mana; hanzi atau pinyin', '哪儿 nǎr (nada 3), bedakan dari 那儿 nàr (nada 4).'),
        add('现在___点了？ (berapa)', ['ji', '几'], 'jǐ (几)', '几点 = jam berapa. ' + ex(S('现在 几 点 了 ？'), '{现在:Sekarang} {几:berapa} {点:} {了:}?'), 'berapa; hanzi atau pinyin', '几点? untuk jam; 多少 untuk jumlah besar atau harga.'),
        add('弟弟喜欢听歌，姐姐___喜欢听歌。 (juga)', ['ye', '也'], 'yě (也)', '也 sesudah subjek. ' + ex(S('姐姐 也 喜欢 听 歌 。'), '{姐姐:Kakak perempuan} {也:juga} {喜欢:suka} {听:mendengarkan} {歌:lagu}.'), 'juga; hanzi atau pinyin', '也 yě (nada 3).'),
    ]
    fill = dict(t='fill', title='Isian: grammar', instr='Ketik hanzi atau pinyin tanpa nada, lalu Periksa.', qs=fills)
    return [mcq, fill]


# =================== 6. WRITING + 7. KALIMAT VOCAB
def writing():
    m = S('星期天 下雨 ， 有点儿 冷 。 我 八 点 起床 ， 吃 米饭 和 菜 。 下午 我 在 家 看 电影 ， 也 听 歌 。 我 喜欢 我 的 猫 。')
    tr = '{星期天:Hari Minggu} {下雨:hujan turun}, {有点儿:agak} {冷:dingin}. {我:Aku} jam {八:delapan} {点:} {起床:bangun}, {吃:makan} {米饭:nasi} {和:dan} {菜:sayur}. {下午:Sore} {我:aku} {在:di} {家:rumah} {看:menonton} {电影:film}, {也:juga} {听:mendengarkan} {歌:lagu}. {我:Aku} {喜欢:suka} {我:} {的:} {猫:kucingku}.'
    prompt = ('Ceritakan satu hari liburmu di rumah kepada temanmu (3 sampai 6 kalimat sederhana): (1) cuaca hari itu (今天下雨, 有点儿冷, 天气很好), (2) jam kamu bangun atau makan (我八点起床, jam sebelum kata kerja), '
              '(3) apa yang kamu makan atau minum (吃米饭和菜, 喝茶 / 牛奶), (4) kegiatan kesukaanmu di rumah (看电影 / 听歌 / 玩电脑 / 和猫玩, dengan 喜欢) dan (5) 也 atau 都 bila bisa. Akhiri tiap kalimat dengan 。！？')
    copy = ('Tingkat: HSK 1 (Mandarin, Fase 1)\nKelas: Evaluasi Minggu 13 Desember 2026 (Review 9), bagian Writing\nSoal: ' + prompt + '\n\nJawaban saya:\n{{ANSWER}}\n\n'
            'Tolong koreksi jawaban saya: tunjukkan setiap kesalahan beserta alasannya, tuliskan versi perbaikannya (hanzi plus pinyin), beri skor per kriteria (isi, pola, kosakata, hanzi dan tanda baca), dan beri 3 catatan prioritas untuk latihan berikutnya.')
    return dict(t='writing', title='Writing: satu hari libur di rumah', level='HSK 1: 3 sampai 6 kalimat sederhana', prompt=prompt, placeholder='Contoh awal: 星期天天气很好……',
        checks=[dict(label='3 sampai 6 kalimat', kind='sent', min=3, max=6),
                dict(label='Menyebut cuaca atau keadaan (天气 / 冷 / 热 / 下雨)', kind='re', re='天气|冷|热|雨'),
                dict(label='Ada jam atau waktu (点 / 早上 / 中午 / 下午 / 晚上)', kind='re', re='点|早上|中午|下午|晚上'),
                dict(label='Menyebut makanan atau minuman (吃 / 喝)', kind='re', re='吃|喝'),
                dict(label='Memakai 喜欢 atau 爱', kind='re', re='喜欢|爱'),
                dict(label='Berakhir dengan tanda baca (。！？)', kind='end')],
        model=m.glyph() + '<br><span class="ir" lang="id">' + m.tr(tr) + '</span><br><span class="ir">' + m.py + '</span>',
        rubric=['Isi (2 poin): cuaca, kegiatan pagi dengan jam, makanan atau minuman, dan satu kegiatan yang disukai.',
                'Pola (2 poin): jam sebelum kata kerja; 在 + tempat; 很/太/有点儿 + sifat tanpa 是; 喜欢 + kata kerja; 也 atau 都 sesudah subjek.',
                'Kosakata dan hanzi (1 poin): kata dari kelas minggu ini, tanda baca 。！？ di akhir kalimat.'],
        copy=copy)


KAL = [
 dict(hz='饭店', py='fàn diàn', ar='restoran', cls='kata benda', ctx='Ajak temanmu makan siang di restoran.', re='饭店', minc=5,
      model=S('我们 去 饭店 吃饭 吧 。'), tr='{我们:Kita} {去:pergi ke} {饭店:restoran} {吃饭:makan} {吧:yuk}.',
      note='去 + tempat + kegiatan; 吧 di akhir kalimat membuat ajakan.', err='我们 在 去 饭店 (去 sudah berarti pergi ke; tidak perlu 在).'),
 dict(hz='穿', py='chuān', ar='memakai (pakaian)', cls='kata kerja', ctx='Katakan bahwa cuaca dingin dan kamu memakai baju yang banyak.', re='穿', minc=6,
      model=S('今天 很 冷 ， 我 穿 三 件 衣服 。'), tr='{今天:Hari ini} {很:sangat} {冷:dingin}, {我:aku} {穿:memakai} {三:tiga} {件:helai} {衣服:baju}.',
      note='穿 + (jumlah + 件) + 衣服. Untuk pakaian, di level ini cukup 穿.', err='我 穿 三 衣服 (penggolong hilang: 三件衣服).'),
 dict(hz='开车', py='kāi chē', ar='mengemudi', cls='kata kerja', ctx='Ceritakan ayahmu pergi bekerja dengan mobil.', re='开车', minc=5,
      model=S('爸爸 开车 去 上班 。'), tr='{爸爸:Ayah} {开车:mengemudi} {去:pergi} {上班:bekerja}.',
      note='Kata kerja berurutan: 开车 dulu, lalu 去 + tujuan.', err='爸爸 去 上班 开车 (urutan kegiatan terbalik: 开车去上班).'),
 dict(hz='好听', py='hǎo tīng', ar='enak didengar', cls='kata sifat', ctx='Puji lagu yang dinyanyikan temanmu.', re='好听', minc=5,
      model=S('你 唱 的 歌 真 好听 ！'), tr='{你:Kamu} {唱:menyanyi} {的:} {歌:lagu} {真:sungguh} {好听:enak didengar}!',
      note='Kata sifat tanpa 是; boleh diberi 很/真/太 di depannya.', err='你 唱 的 歌 是 好听 (sifat tidak memakai 是: 你唱的歌很好听).'),
 dict(hz='医院', py='yī yuàn', ar='rumah sakit', cls='kata benda', ctx='Katakan bahwa ibumu hari ini ada di rumah sakit.', re='医院', minc=5,
      model=S('妈妈 今天 在 医院 。'), tr='{妈妈:Ibu} {今天:hari ini} {在:ada di} {医院:rumah sakit}.',
      note='在 + tempat = berada di; kata waktu (今天) sebelum 在.', err='妈妈 在 医院 里面 (里面 belum diajarkan; cukup 在医院).'),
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
    head = ('Tingkat: HSK 1 (Mandarin, Fase 1)\nKelas: Evaluasi Minggu 13 Desember 2026 (Review 9), tema minggu ini (makanan, tempat, cuaca, rutinitas, hobi)\n'
            'Latihan: buat SATU kalimat HSK 1 dalam bahasa Mandarin untuk tiap kata vocab minggu ini.\n')
    tail = ('\nTolong koreksi tiap kalimat saya: tunjukkan kesalahan beserta alasannya, tuliskan versi perbaikannya (hanzi plus pinyin), beri skor per kriteria (kata target dipakai dengan tepat, pola/urutan kata, kosakata HSK 1, hanzi dan tanda baca), '
            'lalu beri 3 catatan prioritas untuk latihan berikutnya.')
    return dict(t='kalimat', title='Buat kalimat dari vocab minggu ini', level='HSK 1: 5 kalimat, satu kata per soal',
                intro='Tulis SATU kalimat bahasa Mandarin yang memakai kata target di tiap soal. Boleh juga memakai pola grammar minggu ini. Cek mandiri hanya berupa centang per kriteria karena kalimat bebas tidak bisa dinilai benar/salah mutlak; hasil lengkapnya dikoreksi Claude lewat tombol salin di bawah. Skor evaluasi tidak dihitung dari bagian ini.',
                items=items, allowed=allowed, copy_head=head, copy_tail=tail)


def _kal_js():
    import zh1211_gw  # hanya untuk mengambil KALIMAT_JS yang sudah teruji
    return zh1211_gw.KALIMAT_JS


# =================== RAKIT
def build():
    L = listening(); R = reading(); V = vocab(); P = pron(); Gm = grammar(); W_ = writing(); K = kalimat()
    nv, nf = len(V[0]['qs']), len(V[1]['qs']); ng, ngf = len(Gm[0]['qs']), len(Gm[1]['qs']); npq = len(P['mcq']['qs'])
    tabs = []
    tabs.append(dict(id='ringkasan', label='Ringkasan', blocks=[None, None]))
    tabs.append(dict(id='listening', label='1 · Listening', blocks=[L]))
    tabs.append(dict(id='reading', label='2 · Reading', blocks=R))
    tabs.append(dict(id='vocab', label='3 · Vocab', blocks=V))
    tabs.append(dict(id='lafal', label='4 · Pelafalan', blocks=[P['tabel'], P['p1'], P['p2'], P['chk'], P['mcq']]))
    tabs.append(dict(id='grammar', label='5 · Grammar', blocks=Gm))
    tabs.append(dict(id='writing', label='6 · Writing', blocks=[W_]))
    tabs.append(dict(id='kalimat', label='7 · Kalimat Vocab', blocks=[K]))
    rows = [dict(label='Listening', key='listening-0', tip='putar ulang audio kelas Listening 13, 15, 17, 19, 21; catat siapa yang bicara dan apa yang ditolak atau dipilih.'),
            dict(label='Reading', key='reading-1', tip='baca ulang teks pelan-pelan; hitung jam datang dan jam pulang, dan cari siapa yang berkata.'),
            dict(label='Vocab (pilihan ganda)', key='vocab-0', tip='buka lagi kartu kelas Vocab 12, 14, 16, 18, 20.'),
            dict(label='Vocab (isian)', key='vocab-1', tip='ulangi kata kerja rutinitas (开车, 上学) dan gedung (院, 店).'),
            dict(label='Pelafalan', key='lafal-4', tip='dengarkan lagi tabel bunyi dan nada di tab Pelafalan (一, 不, 3+3, -r, zh/ch).'),
            dict(label='Grammar (pilihan ganda)', key='grammar-0', tip='baca ulang pola di Grammar+Writing 12, 14, 16, 18, 20.'),
            dict(label='Grammar (isian)', key='grammar-1', tip='ulangi pola 太…了, 不想, 哪儿, 几点, 也.')]
    ring_html = ('<h3 lang="id">Evaluasi Minggu: Mandarin HSK 1, pekan 7 sampai 11 Desember</h3>'
                 '<p class="instr" lang="id">Pengulangan materi Senin sampai Jumat: makanan dan minuman, tempat dan arah, cuaca dan pakaian, rutinitas harian, hobi dan hewan peliharaan. Tidak ada materi baru; semua kata dan pola sudah diajarkan. Soal di sini baru dan berbeda dari Evaluasi Sabtu (Review 7 dan 8). Tujuh bagian: Listening, Reading, Vocab, Pelafalan, Grammar, Writing, dan Kalimat Vocab.</p>'
                 '<ul lang="id"><li>Listening: 5 soal baru dari cerita dan dialog kelas minggu ini.</li><li>Reading: satu teks pendek, 5 soal.</li><li>Vocab: %d pilihan ganda dan %d isian.</li><li>Pelafalan: audio kata, pasangan bunyi, tabel bunyi dan nada beraudio, daftar periksa, %d soal.</li><li>Grammar: %d pilihan ganda dan %d isian.</li><li>Writing: 3 sampai 6 kalimat, dan 5 soal Kalimat Vocab (tanpa skor otomatis; dikoreksi Claude lewat tombol salin).</li></ul>' % (nv, nf, npq, ng, ngf))
    tabs[0]['blocks'] = [dict(t='html', html=ring_html), dict(t='sumry', title='Skor per bagian', instr='Writing, Kalimat Vocab, dan daftar periksa pelafalan tidak punya skor otomatis.', rows=rows)]
    sub = ('Evaluasi pengulangan, Minggu 13 Desember 2026. Mandarin HSK 1: materi 7 sampai 11 Desember (makanan dan minuman, tempat dan arah, cuaca dan pakaian, rutinitas harian, hobi dan hewan peliharaan). '
           'Semua tipe soal: Listening, Reading, Vocab, Pelafalan, Grammar, Writing, dan Kalimat Vocab.')
    how = ['Kerjakan tiap tab berurutan. Audio Listening dan Pelafalan dipakai ulang dari kelas minggu ini.',
           'Jawaban salah dibahas lengkap: kenapa pilihanmu salah, jawaban benar, contoh dengan warna per kata, dan tip. Tombol Pinyin dan Terjemahan bisa dimatikan untuk menguji diri.',
           'Lihat tab Ringkasan untuk skor per bagian dan bagian yang masih lemah (di bawah 70%). Writing dan Kalimat Vocab dikoreksi lewat Project Claude (tombol salin).']
    footer = ('Sumber/acuan: materi kelas Mandarin HSK 1 minggu ini di repo ini (Listening 13, 15, 17, 19, 21; Vocab 12, 14, 16, 18, 20; Grammar+Writing 12, 14, 16, 18, 20); level kata mengikuti silabus HSK 3.0 (2025), acuan daftar krmanik/HSK-3.0. '
              'Audio: Kokoro TTS v1.1-zh (suara bawaan Mandarin), dipakai ulang dari kelas asalnya. Halaman dibuat dengan bantuan Claude.')
    data = {'tabs': tabs}
    shell = ROOT + '/vocab-10/2026-12/vocab-10_jumat_4_12_2026.html'
    os.makedirs(OUTD + '/audio', exist_ok=True)
    shell_data_page(shell, OUT, 'Review 9 · Mandarin HSK 1 · Evaluasi Minggu 13 Des 2026', 'Review 9: Mandarin HSK 1 · Evaluasi Minggu 13 Desember 2026', sub, how, footer, data)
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
