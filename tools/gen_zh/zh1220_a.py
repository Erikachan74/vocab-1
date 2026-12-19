"""Review-13 (Minggu 20 Des 2026): bagian 1 Listening dan 2 Reading. Soal BARU; audio disalin dari kelas Listening 23/25/27/29/31 (klip berbeda dari Review 11)."""
from zh1220_lib import *

LA = {
    'l23': ('Senin 14 Des · Listening 23, Dialog 3 (baju tebal di cuaca panas)', 'listening-23/2026-12/audio/l23-zh-d3.mp3', '../../listening-23/2026-12/listening-23_senin_14_12_2026.html'),
    'l25': ('Selasa 15 Des · Listening 25, Cerita 3 (mencari kamar)', 'listening-25/2026-12/audio/l25-zh-s3.mp3', '../../listening-25/2026-12/listening-25_selasa_15_12_2026.html'),
    'l27': ('Rabu 16 Des · Listening 27, Cerita 2 (makan malam di restoran)', 'listening-27/2026-12/audio/l27-zh-s2.mp3', '../../listening-27/2026-12/listening-27_rabu_16_12_2026.html'),
    'l29': ('Kamis 17 Des · Listening 29, Cerita 3 (mengatur waktu belajar)', 'listening-29/2026-12/audio/l29-zh-s3.mp3', '../../listening-29/2026-12/listening-29_kamis_17_12_2026.html'),
    'l31': ('Jumat 18 Des · Listening 31, Dialog 4 (datang terlambat)', 'listening-31/2026-12/audio/l31-zh-d4.mp3', '../../listening-31/2026-12/listening-31_jumat_18_12_2026.html'),
}


def aud(k):
    lab, src, page = LA[k]
    dst = 'r13-' + os.path.basename(src)
    COPY.append((src, dst))
    return ('<span style="display:block;margin:0 0 10px"><b lang="id">%s</b><audio controls preload="metadata" src="audio/%s" style="display:block;width:100%%;margin:6px 0 2px"></audio>'
            '<a class="dl" href="audio/%s" download>Unduh mp3</a> · <a href="%s">transkrip di kelas aslinya</a></span>') % (lab, dst, dst, page)


# =================== 1. LISTENING (5 soal: 3 tersurat, 2 tersirat; satu per hari)
def listening():
    qs = []
    # Senin (tersirat): alasan ayah mengajak ke rumah sakit
    qs.append(mq(aud('l23') + idq('Cuaca hari itu panas, tetapi sang putri berkata ia merasa dingin dan mengantuk. Mengapa ayahnya mengajak ke rumah sakit?'),
        ['Ia mengira putrinya sedang sakit', 'Ia ingin membeli baju baru di rumah sakit', 'Putrinya harus bekerja di rumah sakit', 'Ia ingin menonton TV di rumah sakit'], 0,
        ['Benar (tersirat). Ayah tidak berkata “kamu sakit”, tetapi cuaca panas dan anaknya malah kedinginan dan mengantuk: tanda sakit, jadi “去医院吧”. ' + E('我 生病 了 ， 想 去 医院 。', '{我:Aku} {生病:sakit} {了:}, {想:ingin} {去:pergi ke} {医院:rumah sakit}.'),
         'Rumah sakit bukan tempat membeli baju; dialog hanya membahas baju yang dipakai. ' + E('我 想 去 书店 买 书 。', '{我:Aku} {想:ingin} {去:pergi ke} {书店:toko buku} {买:membeli} {书:buku}.'),
         'Tidak ada pembicaraan tentang bekerja; sang putri hanya merasa dingin dan ingin tidur. ' + E('爸爸 在 医院 工作 。', '{爸爸:Ayah} {在:di} {医院:rumah sakit} {工作:bekerja}.'),
         'TV tidak disebut sama sekali dalam dialog ini. ' + E('我 在 房间 里 看 电视 。', '{我:Aku} {在:di} {房间:kamar} {里:dalam} {看:menonton} {电视:TV}.')],
        'Soal tersirat: gabungkan dua petunjuk (cuaca 很热 + anak 很冷、想睡觉) lalu simpulkan alasan ayah.', shuffle=True))
    # Selasa (tersurat): letak rumah 小李
    o = [S('医院 后边'), S('医院 前边'), S('学校 后边'), S('学校 前边')]
    qs.append(mq(aud('l25') + idq('Di mana rumah 小李 yang punya kamar kosong?'), G(*o), 0,
        ['Benar (tersurat). “小李家在医院后边”: kata arah 后边 sesudah tempat. ' + E('我 家 在 医院 后边 。', '{我:Rumahku} {家:} {在:ada di} {医院:rumah sakit} {后边:belakang}.'),
         'Salah arah: yang di depan (前边) adalah kebalikan dari 后边. ' + E('书店 在 医院 前边 。', '{书店:Toko buku} {在:ada di} {医院:rumah sakit} {前边:depan}.'),
         'Tempat acuannya salah: 学校 (sekolah) tidak disebut dalam cerita ini. ' + E('我 住 在 学校 后边 。', '{我:Aku} {住:tinggal} {在:di} {学校:sekolah} {后边:belakang}.'),
         'Tempat acuan dan arah sama-sama salah. ' + E('电影院 在 学校 前边 。', '{电影院:Bioskop} {在:ada di} {学校:sekolah} {前边:depan}.')],
        'Dengarkan dua hal sekaligus: tempat acuan (医院) dan arahnya (后边). Bedakan 前边 (depan) dan 后边 (belakang).'))
    # Rabu (tersurat): biaya taksi
    o = [S('三十 五 块'), S('二十 五 块'), S('三十 块'), S('二十 块')]
    qs.append(mq(aud('l27') + idq('Berapa ongkos taksi ke restoran?'), G(*o), 0,
        ['Benar (tersurat). “出租车三十五块钱”: 三十 (30) + 五 (5) = 35. ' + E('出租车 三十 五 块 。', '{出租车:Taksi} {三十:tiga puluh} {五:lima} {块:yuan}.'),
         '二十五 (25) tidak disebut; 二十 yang terdengar di cerita adalah lama perjalanan (二十分钟), bukan harga. ' + E('我 二十 五 块 。', '{我:Aku} {二十:dua puluh} {五:lima} {块:yuan}.'),
         '三十 (30) tanpa 五 kurang lima yuan dari harga di cerita. ' + E('这 本 书 三十 块 。', '{这:Ini} {本:buah} {书:buku} {三十:tiga puluh} {块:yuan}.'),
         '二十 (20) adalah lama naik taksi dalam menit, bukan harga. ' + E('坐 车 要 二十 分钟 。', '{坐:Naik} {车:mobil} {要:memakan} {二十:dua puluh} {分钟:menit}.')],
        'Dengarkan angka dan satuannya: 二十分钟 (lama) vs 三十五块 (harga). 块 = yuan, 分钟 = menit.'))
    # Kamis (tersurat): jam janji belajar
    o = [S('下午 两 点'), S('上午 两 点'), S('中午 十二 点'), S('下午 三 点')]
    qs.append(mq(aud('l29') + idq('Pukul berapa 小李 dan 小王 akan belajar bersama?'), G(*o), 0,
        ['Benar (tersurat). “那下午两点，你来我家”, lalu 小王 menjawab “下午两点可以”. 两 dipakai untuk jam: 两点. ' + E('我们 下午 两 点 见 。', '{我们:Kita} {下午:sore} pukul {两:dua} {点:} {见:bertemu}.'),
         'Pagi (上午) 小王 ke rumah sakit, jadi bukan waktu belajar. ' + E('上午 我 去 医院 。', '{上午:Pagi} {我:aku} {去:pergi ke} {医院:rumah sakit}.'),
         'Tengah hari (中午) 小王 pulang makan di rumah. ' + E('中午 我 回 家 吃饭 。', '{中午:Siang} {我:aku} {回:pulang} {家:rumah} {吃饭:makan}.'),
         'Pukul tiga tidak disebut; yang disepakati pukul dua. ' + E('火车 下午 三 点 开 。', '{火车:Kereta api} {下午:sore} pukul {三:tiga} {点:} {开:berangkat}.')],
        'Jam “pukul dua” memakai 两点, bukan 二点. Lalu cek pasangan waktu + kegiatan: pagi ke rumah sakit, siang makan, sore belajar.'))
    # Jumat (tersirat): pelajaran sudah mulai
    qs.append(mq(aud('l31') + idq('Ketika 小明 masuk, guru berkata “我们正在读书”. Apa yang bisa disimpulkan?'),
        ['Pelajaran sudah dimulai ketika 小明 tiba', 'Pelajaran belum dimulai', 'Hari itu tidak ada pelajaran', 'Guru marah dan mengusir 小明'], 0,
        ['Benar (tersirat). 正在 = sedang; kelas sudah membaca, jadi pelajaran sudah berjalan. Itu sebabnya 小明 berkata “我来晚了” (aku datang terlambat). ' + E('我们 正在 上课 。', '{我们:Kami} {正在:sedang} {上课:masuk kelas}.'),
         'Kalau belum dimulai, 小明 tidak perlu minta maaf karena terlambat. ' + E('对不起 ， 我 来 晚 了 。', '{对不起:Maaf}, {我:aku} {来:datang} {晚:terlambat} {了:}.'),
         'Ada pelajaran: guru dan murid sedang membaca. ' + E('今天 上午 有 汉语 课 。', '{今天:Hari ini} {上午:pagi} {有:ada} {汉语:bahasa Mandarin} {课:pelajaran}.'),
         'Guru justru berkata “没关系, 请坐” (tidak apa-apa, silakan duduk). ' + E('没关系 ， 请 坐 。', '{没关系:Tidak apa-apa}, {请:silakan} {坐:duduk}.')],
        'Soal tersirat: kata 正在 (sedang) + permintaan maaf 来晚了 saling menguatkan kesimpulan.', shuffle=True))
    for q_ in qs: q_['q'] = '<span style="display:block">%s</span>' % q_['q']
    return dict(t='mcq', title='Listening: 5 soal baru dari audio kelas minggu ini (3 tersurat, 2 tersirat)',
                instr='Putar audio di tiap soal (cerita atau dialog dari kelas aslinya; pertanyaan kelas aslinya ikut dibacakan, tetapi kerjakan soal yang tertulis di sini). Pembahasan muncul setelah menjawab. Transkrip lengkap ada di kelas aslinya (tautan di bawah audio).', qs=qs)


# =================== 2. READING
def reading():
    T = [
     (S('今天 是 星期六 ， 小红 想 去 书店 买 书 。'), '{今天:Hari ini} {是:adalah} {星期六:Sabtu}, {小红:Xiao Hong} {想:ingin} {去:pergi ke} {书店:toko buku} {买:membeli} {书:buku}.'),
     (S('她 的 家 在 学校 前边 ， 书店 在 医院 后边 。'), '{她:Dia} {的:} {家:rumah} {在:ada di} {学校:sekolah} {前边:depan}, {书店:toko buku} {在:ada di} {医院:rumah sakit} {后边:belakang}.'),
     (S('早上 九 点 ， 她 给 朋友 小王 打电话 ： “ 喂 ， 小王 ， 你 想 和 我 一起 去 书店 吗 ？ ”'), '{早上:Pagi} pukul {九:sembilan}, {她:dia} {给:kepada} {朋友:temannya} {小王:Xiao Wang} {打电话:menelepon}: “{喂:Halo}, {小王:Xiao Wang}, {你:kamu} {想:mau} {和:dengan} {我:aku} {一起:bersama} {去:pergi ke} {书店:toko buku} {吗:}?”'),
     (S('小王 说 ： “ 好 ， 我们 怎么 去 ？ ” 小红 说 ： “ 坐 出租车 去 吧 ， 要 十 分钟 。 ”'), '{小王:Xiao Wang} {说:berkata}: “{好:Baik}, {我们:kita} {怎么:bagaimana} {去:pergi}?” {小红:Xiao Hong} {说:berkata}: “{坐:Naik} {出租车:taksi} {去:pergi} {吧:ya}, {要:memakan} {十:sepuluh} {分钟:menit}.”'),
     (S('十 点 ， 他们 到 了 书店 。 书店 里 有 很 多 汉语 书 ， 有的 三十 块 ， 有的 二十 块 。'), 'Pukul {十:sepuluh}, {他们:mereka} {到:tiba di} {书店:toko buku}. {书店:Toko buku} {里:dalam} {有:ada} {很:sangat} {多:banyak} {汉语:bahasa Mandarin} {书:buku}, {有的:ada yang} {三十:tiga puluh} {块:yuan}, {有的:ada yang} {二十:dua puluh} {块:yuan}.'),
     (S('小红 买 了 两 本 ， 小王 买 了 一|yì 本 。'), '{小红:Xiao Hong} {买:membeli} {了:} {两:dua} {本:buah}, {小王:Xiao Wang} {买:membeli} {了:} {一:satu} {本:buah}.'),
     (S('中午 ， 他们 在 饭店 吃饭 。'), '{中午:Siang}, {他们:mereka} {在:di} {饭店:restoran} {吃饭:makan}.'),
     (S('下午 ， 小红 回 家 ， 在 房间 里 看 书 ， 很 高兴 。'), '{下午:Sore}, {小红:Xiao Hong} {回:pulang} {家:rumah}, {在:di} {房间:kamar} {里:dalam} {看:membaca} {书:buku}, {很:sangat} {高兴:senang}.'),
    ]
    html_t = '<h3 lang="id">Teks: Xiao Hong dan Xiao Wang ke toko buku</h3><p class="instr" lang="id">Baca dulu, lalu jawab 5 soal. Terjemahan bisa dimatikan lewat tombol di atas.</p>'
    for s, t in T:
        html_t += '<div class="exl"><div class="zhq">%s</div><div class="gloss" lang="id">%s</div></div>' % (s.glyph(), s.tr(t))
    qs = []
    o = [S('医院 后边'), S('学校 前边'), S('学校 后边'), S('医院 前边')]
    qs.append(mq(S('书店 在 哪里 ？').glyph(), G(*o), 0,
        ['Benar (tersurat). Teks: “书店在医院后边”. ' + E('书店 在 医院 后边 。', '{书店:Toko buku} {在:ada di} {医院:rumah sakit} {后边:belakang}.'),
         'Yang di depan sekolah (学校前边) adalah rumah 小红, bukan toko buku. ' + E('我 家 在 学校 前边 。', '{我:Rumahku} {家:} {在:ada di} {学校:sekolah} {前边:depan}.'),
         'Teks tidak menyebut toko buku di belakang sekolah. ' + E('我 住 在 学校 后边 。', '{我:Aku} {住:tinggal} {在:di} {学校:sekolah} {后边:belakang}.'),
         'Arah tertukar: 前边 (depan) bukan 后边 (belakang). ' + E('医院 前边 有 一|yí 个 饭店 。', '{医院:Rumah sakit} {前边:depan} {有:ada} {一:satu} {个:buah} {饭店:restoran}.')],
        'Dua tempat di kalimat kedua: 家 → 学校前边; 书店 → 医院后边. Jangan tertukar.'))
    o = [S('坐 出租车'), S('坐 火车'), S('开车'), S('坐 飞机')]
    qs.append(mq(idq('Mereka pergi ke toko buku dengan apa?'), G(*o), 0,
        ['Benar (tersurat). 小红 berkata “坐出租车去吧，要十分钟”. ' + E('我们 坐 出租车 去 。', '{我们:Kami} {坐:naik} {出租车:taksi} {去:pergi}.'),
         'Kereta api tidak disebut; perjalanan hanya sepuluh menit. ' + E('我 坐 火车 回 家 。', '{我:Aku} {坐:naik} {火车:kereta api} {回:pulang} {家:rumah}.'),
         '开车 = mengemudi sendiri; tidak ada yang mengemudi di teks. ' + E('爸爸 开车 去 上班 。', '{爸爸:Ayah} {开车:mengemudi} {去:pergi} {上班:bekerja}.'),
         'Pesawat tidak masuk akal untuk jarak sepuluh menit. ' + E('飞机 十 点 开 。', '{飞机:Pesawat} pukul {十:sepuluh} {开:berangkat}.')],
        'Pola 坐 + kendaraan + 去. Cari kata 坐 di teks.'))
    o = [S('十 点'), S('九 点'), S('十 点 半'), S('十 二 点')]
    qs.append(mq(idq('Pukul berapa mereka tiba di toko buku?'), G(*o), 0,
        ['Benar (tersurat). Teks: “十点，他们到了书店”. ' + E('我 十 点 到 学校 。', '{我:Aku} pukul {十:sepuluh} {到:tiba di} {学校:sekolah}.'),
         'Pukul 9 adalah jam 小红 menelepon 小王, bukan jam tiba. ' + E('我 九 点 给 他 打电话 。', '{我:Aku} pukul {九:sembilan} {给:kepada} {他:dia} {打电话:menelepon}.'),
         'Tidak ada 半 (setengah) di teks. ' + E('现在 十 点 半 。', '{现在:Sekarang} pukul {十:sepuluh} {半:setengah}.'),
         'Pukul 12 adalah waktu makan siang (中午). ' + E('中午 十二 点 吃饭 。', '{中午:Siang} pukul {十二:dua belas} {吃饭:makan}.')],
        'Pisahkan jam menelepon (九点) dan jam tiba (十点).'))
    qs.append(mq(idq('Berapa buku yang dibeli 小红 dan 小王 SEMUANYA?'), ['tiga buku', 'dua buku', 'satu buku', 'empat buku'], 0,
        ['Benar (tersirat, dihitung). 小红 membeli 两本 dan 小王 membeli 一本: 2 + 1 = 3. Jumlah total tidak disebut di teks. ' + E('我 买 了 三 本 书 。', '{我:Aku} {买:membeli} {了:} {三:tiga} {本:buah} {书:buku}.'),
         'Dua buku hanya milik 小红. ' + E('我 有 两 本 书 。', '{我:Aku} {有:punya} {两:dua} {本:buah} {书:buku}.'),
         'Satu buku hanya milik 小王. ' + E('他 买 了 一|yì 本 书 。', '{他:Dia} {买:membeli} {了:} {一:satu} {本:buah} {书:buku}.'),
         'Empat tidak sesuai: 两 + 一 tidak sama dengan 四. ' + E('我们 有 四 本 书 。', '{我们:Kami} {有:punya} {四:empat} {本:buah} {书:buku}.')],
        'Soal tersirat: jumlahkan bilangan dari dua orang. 两 dipakai sebelum penggolong 本.'))
    qs.append(mq(idq('Kalimat 有的三十块，有的二十块 menunjukkan bahwa …'), ['harga buku di toko itu tidak sama semua', 'semua buku harganya tiga puluh yuan', 'semua buku harganya dua puluh yuan', 'toko itu tidak menjual buku'], 0,
        ['Benar (tersirat). 有的……，有的…… = ada yang…, ada yang…; jadi harganya bervariasi, ada yang 30 dan ada yang 20 yuan. ' + E('有的 人 高兴 ， 有的 人 不 高兴 。', '{有的:Ada yang} {人:orang} {高兴:senang}, {有的:ada yang} {人:orang} {不:tidak} {高兴:senang}.'),
         'Kalau semuanya 30 yuan, kalimat tidak memakai dua kali 有的. ' + E('这 本 书 三十 块 。', '{这:Ini} {本:buah} {书:buku} {三十:tiga puluh} {块:yuan}.'),
         'Kalau semuanya 20 yuan, tidak ada yang 30. ' + E('那 本 书 二十 块 。', '{那:Itu} {本:buah} {书:buku} {二十:dua puluh} {块:yuan}.'),
         'Teks justru berkata 书店里有很多汉语书 (banyak buku). ' + E('书店 里 有 很 多 书 。', '{书店:Toko buku} {里:dalam} {有:ada} {很:sangat} {多:banyak} {书:buku}.')],
        'Pola 有的……，有的…… (ada yang…, ada yang…) membagi satu kelompok menjadi dua kasus.'))
    return [dict(t='html', html=html_t), dict(t='mcq', title='Reading: 5 soal (3 tersurat, 2 tersirat)', instr='Baca teks di atas dulu. Jawaban ada di teks (atau disimpulkan dari isinya).', qs=qs)]
