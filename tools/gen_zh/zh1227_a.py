"""Review-17 (Minggu 27 Des 2026): bagian 1 Listening dan 2 Reading. Soal BARU; audio disalin dari kelas Listening 33/35/37/39/41 (cerita/dialog lain dari review-15)."""
from zh1227_lib import *

LA = {
    'l33': ('Senin 21 Des · Listening 33, Cerita 2 (bekerja di restoran)', 'listening-33/2026-12/audio/l33-zh-s2.mp3', '../../listening-33/2026-12/listening-33_senin_21_12_2026.html'),
    'l35': ('Selasa 22 Des · Listening 35, Cerita 2 (ayah belajar bahasa Mandarin)', 'listening-35/2026-12/audio/l35-zh-s2.mp3', '../../listening-35/2026-12/listening-35_selasa_22_12_2026.html'),
    'l37': ('Rabu 23 Des · Listening 37, Cerita 3 (pulang kampung saat tahun baru)', 'listening-37/2026-12/audio/l37-zh-s3.mp3', '../../listening-37/2026-12/listening-37_rabu_23_12_2026.html'),
    'l39': ('Kamis 24 Des · Listening 39, Cerita 3 (makan malam untuk David)', 'listening-39/2026-12/audio/l39-zh-s3.mp3', '../../listening-39/2026-12/listening-39_kamis_24_12_2026.html'),
    'l41': ('Jumat 25 Des · Listening 41, Dialog 4 (menawar apel)', 'listening-41/2026-12/audio/l41-zh-d4.mp3', '../../listening-41/2026-12/listening-41_jumat_25_12_2026.html'),
}


def aud(k):
    lab, src, page = LA[k]
    dst = 'r17-' + os.path.basename(src)
    COPY.append((src, dst))
    return ('<span style="display:block;margin:0 0 10px"><b lang="id">%s</b><audio controls preload="metadata" src="audio/%s" style="display:block;width:100%%;margin:6px 0 2px"></audio>'
            '<a class="dl" href="audio/%s" download>Unduh mp3</a> · <a href="%s">transkrip di kelas aslinya</a></span>') % (lab, dst, dst, page)


# =================== 1. LISTENING (5 soal: 3 tersurat, 2 tersirat)
def listening():
    qs = []
    # Senin (tersurat): jam masuk kerja
    qs.append(mq(aud('l33') + idq('Pukul berapa David masuk kerja di restoran?'), G(S('中午 十一 点'), S('晚上 九 点'), S('早上 八 点 半'), S('早上 七 点')), 0,
        ['Benar (tersurat). “我中午十一点上班”: masuk kerja pukul sebelas siang. ' + E('我 中午 十一 点 上班 。', '{我:Aku} {中午:siang} pukul {十一:sebelas} {点:} {上班:masuk kerja}.'),
         'Pukul sembilan malam adalah jam David PULANG kerja (下班), bukan masuk. ' + E('我 晚上 九 点 下班 。', '{我:Aku} {晚上:malam} pukul {九:sembilan} {点:} {下班:pulang kerja}.'),
         'Pukul setengah sembilan pagi adalah jam Xiao Hong tiba di perusahaan baru (cerita lain, Listening 33 Cerita 1). ' + E('我 八 点 半 到 公司 。', '{我:Aku} pukul {八:delapan} {点:} {半:setengah} {到:tiba di} {公司:perusahaan}.'),
         'Pukul tujuh pagi adalah jam Xiao Hong bangun (cerita lain). ' + E('我 早上 七 点 起床 。', '{我:Aku} {早上:pagi} pukul {七:tujuh} {点:} {起床:bangun}.')],
        '上班 = masuk kerja, 下班 = pulang kerja. Dengar kata kerjanya dulu, baru jamnya.'))
    # Selasa (tersirat): sikap Xiao Li
    qs.append(mq(aud('l35') + idq('Bagaimana sikap Xiao Li terhadap ayahnya yang belajar bahasa Mandarin?'),
        ['Ia mendukung dan senang melihat ayahnya belajar', 'Ia malu karena tulisan ayahnya jelek', 'Ia marah karena ayahnya membeli banyak buku', 'Ia tidak peduli dengan kegiatan ayahnya'], 0,
        ['Benar (tersirat). Xiao Li tidak berkata “aku mendukung”, tetapi ia menganggap tulisan ayah “很好玩儿” (lucu) dan “非常高兴” ketika ayah ingin ke Tiongkok. ' + E('爸爸 学习 汉语 ， 我 很 高兴 。', '{爸爸:Ayah} {学习:belajar} {汉语:bahasa Mandarin}, {我:aku} {很:sangat} {高兴:senang}.'),
         'Tulisan ayah memang “不太好看”, tetapi Xiao Li menganggapnya lucu, bukan memalukan. ' + E('这 个 汉字 不 太 好看 。', '{这:Huruf ini} {个:} {汉字:} {不:tidak} {太:terlalu} {好看:bagus}.'),
         'Cerita hanya berkata ayah membeli “一些书” (beberapa buku); tidak ada kata marah atau soal harga. ' + E('爸爸 买 了 一些 书 。', '{爸爸:Ayah} {买:membeli} {了:} {一些:beberapa} {书:buku}.'),
         'Xiao Li justru memperhatikan tulisan ayah dan menceritakannya dengan gembira; itu bukan sikap tidak peduli. ' + E('我 觉得 汉语 非常 好玩儿 。', '{我:Aku} {觉得:merasa} {汉语:bahasa Mandarin} {非常:sangat} {好玩儿:menarik}.')],
        'Soal tersirat: perhatikan kata perasaan (好玩儿, 高兴) yang dipakai penutur; sikapnya dibaca dari kata-kata itu.'))
    # Rabu (tersurat): kenapa kakak tidak pulang
    qs.append(mq(aud('l37') + idq('Mengapa kakak laki-laki Xiao Li tidak bisa pulang saat tahun baru?'),
        ['Ia harus bekerja di rumah sakit', 'Ia sakit dan harus tidur di rumah', 'Ia tidak punya uang untuk membeli tiket kereta', 'Ia sedang belajar di luar negeri'], 0,
        ['Benar (tersurat). “我哥哥是医生，过年他要在医院工作，不能回家”. ' + E('哥哥 是 医生 ， 他 要 在 医院 工作 。', '{哥哥:Kakak} {是:adalah} {医生:dokter}, {他:dia} {要:harus} {在:di} {医院:rumah sakit} {工作:bekerja}.'),
         'Tidak ada yang sakit di cerita ini; di dialog lain, 小明 yang sakit dan tidur di rumah. ' + E('我 生病 了 ， 在 家 睡觉 。', '{我:Aku} {生病:sakit} {了:}, {在:di} {家:rumah} {睡觉:tidur}.'),
         'Uang atau tiket tidak disebut sebagai alasan kakak. ' + E('我 的 钱 不 多 。', '{我:Uangku} {的:} {钱:} {不:tidak} {多:banyak}.'),
         'Kakak tidak disebut belajar di luar negeri; ia bekerja sebagai dokter. ' + E('我 朋友 在 中国 学习 汉语 。', '{我:Temanku} {朋友:} {在:di} {中国:Tiongkok} {学习:belajar} {汉语:bahasa Mandarin}.')],
        'Cari kata 不能 (tidak bisa): alasan biasanya ada sebelum atau sesudahnya, di sini “要在医院工作”.'))
    # Kamis (tersurat): minuman
    qs.append(mq(aud('l39') + idq('Minuman apa yang akhirnya diminum Xiao Li dan David?'), G(S('绿茶'), S('咖啡'), S('奶茶'), S('水')), 0,
        ['Benar (tersurat). “这里没有咖啡，我们就喝了绿茶”. ' + E('这里 没有 咖啡 ， 我们 就 喝 了 绿茶 。', '{这里:Di sini} {没有:tidak ada} {咖啡:kopi}, {我们:kami} {就:jadi} {喝:minum} {了:} {绿茶:teh hijau}.'),
         'David memang ingin kopi, tetapi restoran tidak punya. ' + E('他 想 喝 咖啡 。', '{他:Dia} {想:ingin} {喝:minum} {咖啡:kopi}.'),
         'Teh susu dipesan di dialog lain (Listening 39 Dialog 3), bukan di cerita ini. ' + E('请 给 我们 两 杯 奶茶 。', '{请:Tolong} {给:beri} {我们:kami} {两:dua} {杯:gelas} {奶茶:teh susu}.'),
         'Air tidak disebut dalam cerita ini. ' + E('我 想 喝 一 杯 水 。', '{我:Aku} {想:ingin} {喝:minum} {一:satu} {杯:gelas} {水:air}.')],
        'Perhatikan urutan: keinginan (想喝咖啡), kendala (没有咖啡), hasil (就喝了绿茶). Jawaban soal “akhirnya” ada di bagian hasil.'))
    # Jumat (tersirat): ibu Wang akan ke toko lain
    qs.append(mq(aud('l41') + idq('Setelah percakapan ini, apa yang kemungkinan besar dilakukan Nyonya Wang?'),
        ['Membeli apel di toko lain yang lebih murah', 'Membeli semua apel di toko 小明', 'Menunggu sampai harga apel turun', 'Pulang naik kereta bawah tanah tanpa membeli apa pun'], 0,
        ['Benar (tersirat). Apel di sini lima yuan dua buah, di toko lain tiga yuan dua buah, dan toko 小明 “不能再便宜了”. Nyonya Wang berkata “好，谢谢，再见” tanpa membeli, jadi ia akan ke toko lain. ' + E('那边 的 商店 卖 三 块 两 个 。', '{那边:Di sana} {的:} {商店:toko} {卖:menjual} {三:tiga} {块:yuan} {两:dua} {个:buah}.'),
         'Ia tidak membeli di sini karena harganya lebih mahal; ia mengucapkan “再见”. ' + E('我 在 这里 买 了 苹果 。', '{我:Aku} {在:di} {这里:sini} {买:membeli} {了:} {苹果:apel}.'),
         'Tidak ada petunjuk ia menunggu; ia berpamitan. ' + E('我们 明天 再 来 。', '{我们:Kami} {明天:besok} {再:lagi} {来:datang}.'),
         'Pulang naik kereta bawah tanah tidak disebut sama sekali. ' + E('我们 坐 地铁 去 机场 。', '{我们:Kami} {坐:naik} {地铁:MRT} {去:pergi ke} {机场:bandara}.')],
        'Soal tersirat: bandingkan dua harga (五块两个 lawan 三块两个) lalu lihat kalimat penutup (谢谢，再见 = tidak jadi beli).'))
    for q_ in qs: q_['q'] = '<span style="display:block">%s</span>' % q_['q']
    return dict(t='mcq', title='Listening: 5 soal baru dari audio kelas minggu ini (3 tersurat, 2 tersirat)',
                instr='Putar audio di tiap soal (cerita atau dialog dari kelas aslinya; pertanyaan kelas aslinya ikut dibacakan, tetapi kerjakan soal yang tertulis di sini). Pembahasan muncul setelah menjawab. Transkrip lengkap ada di kelas aslinya (tautan di bawah audio).', qs=qs)


# =================== 2. READING
def reading():
    T = [
     (S('星期六 ， 我 和 家人 去 上海 旅游 。'), '{星期六:Hari Sabtu}, {我:aku} {和:bersama} {家人:keluargaku} {去:pergi ke} {上海:Shanghai} {旅游:berwisata}.'),
     (S('我们 坐 火车 去 ， 要 五 个 小时 。'), '{我们:Kami} {坐:naik} {火车:kereta api} {去:pergi}, {要:memakan} {五:lima} {个:} {小时:jam}.'),
     (S('我们 在 一 个 酒店 住 了 两 天 ， 一 天 四 百 块 。'), '{我们:Kami} {在:di} {一:sebuah} {个:} {酒店:hotel} {住:menginap} {了:} {两:dua} {天:hari}, {一:sehari} {天:} {四:empat} {百:ratus} {块:yuan}.'),
     (S('中午 我们 去 饭馆 吃饭 。 爸爸 要 了 鱼 ， 妈妈 要 了 一 个 面 ， 我 要 了 两 个 包子 。'), '{中午:Siang hari} {我们:kami} {去:pergi ke} {饭馆:restoran} {吃饭:makan}. {爸爸:Ayah} {要:memesan} {了:} {鱼:ikan}, {妈妈:ibu} {要:memesan} {了:} {一:satu} {个:porsi} {面:mi}, {我:aku} {要:memesan} {了:} {两:dua} {个:buah} {包子:bakpao}.'),
     (S('妈妈 说 ： “ 这 个 饭馆 的 面 非常 好吃 ！ ”'), '{妈妈:Ibu} {说:berkata}: “{这:Mi} {个:} {饭馆:restoran} {的:ini} {面:} {非常:sangat} {好吃:enak}!”'),
     (S('下午 我 去 商店 ， 给 哥哥 买 了 一 件 衣服 。'), '{下午:Sore hari} {我:aku} {去:pergi ke} {商店:toko}, {给:untuk} {哥哥:kakak} {买:membeli} {了:} {一:sebuah} {件:potong} {衣服:baju}.'),
     (S('酒店 离 商店 不 远 ， 我 走路 回 酒店 。'), '{酒店:Hotel} {离:dari} {商店:toko} {不:tidak} {远:jauh}, {我:aku} {走路:berjalan kaki} {回:kembali ke} {酒店:hotel}.'),
     (S('明天 我们 坐 飞机 回家 ， 我 觉得 上海 好玩儿 ， 还 想 再 来 。'), '{明天:Besok} {我们:kami} {坐:naik} {飞机:pesawat} {回家:pulang}, {我:aku} {觉得:merasa} {上海:Shanghai} {好玩儿:menyenangkan}, {还:masih} {想:ingin} {再:lagi} {来:datang}.'),
    ]
    html_t = '<h3 lang="id">Teks: Akhir pekan di Shanghai</h3><p class="instr" lang="id">Baca dulu, lalu jawab 5 soal. Terjemahan bisa dimatikan lewat tombol di atas.</p>'
    for s, t in T:
        html_t += '<div class="exl"><div class="zhq">%s</div><div class="gloss" lang="id">%s</div></div>' % (s.glyph(), s.tr(t))
    qs = []
    qs.append(mq(idq('Berapa lama perjalanan naik kereta dari rumah penulis ke Shanghai?'), G(S('五 个 小时'), S('三 个 小时'), S('一 个 半 小时'), S('两 天')), 0,
        ['Benar (tersurat). “坐火车去，要五个小时”. ' + E('坐 火车 去 北京 要 五 个 小时 。', '{坐:Naik} {火车:kereta api} {去:pergi ke} {北京:Beijing} {要:memakan} {五:lima} {个:} {小时:jam}.'),
         'Tiga jam tidak disebut dalam teks. ' + E('我们 坐 飞机 去 ， 要 三 个 小时 。', '{我们:Kami} {坐:naik} {飞机:pesawat} {去:pergi}, {要:memakan} {三:tiga} {个:} {小时:jam}.'),
         'Satu setengah jam adalah lama naik kereta bawah tanah ke bandara di kelas lain. ' + E('坐 地铁 去 机场 要 一 个 半 小时 。', '{坐:Naik} {地铁:MRT} {去:pergi ke} {机场:bandara} {要:memakan} {一:satu} {个:} {半:setengah} {小时:jam}.'),
         'Dua hari adalah lama menginap di hotel, bukan lama perjalanan. ' + E('我们 在 酒店 住 了 两 天 。', '{我们:Kami} {在:di} {酒店:hotel} {住:menginap} {了:} {两:dua} {天:hari}.')],
        'Cari pola 要 + lama waktu + 小时 (memakan ... jam). 要 di sini bukan “mau”.'))
    qs.append(mq(idq('Apa yang dipesan ibu penulis di restoran?'), G(S('一 个 面'), S('鱼'), S('两 个 包子'), S('一 杯 绿茶')), 0,
        ['Benar (tersurat). “妈妈要了一个面”. ' + E('我 要 一 个 面 。', '{我:Aku} {要:memesan} {一:satu} {个:porsi} {面:mi}.'),
         'Ikan dipesan ayah. ' + E('爸爸 要 了 鱼 。', '{爸爸:Ayah} {要:memesan} {了:} {鱼:ikan}.'),
         'Dua bakpao dipesan penulis sendiri. ' + E('我 要 了 两 个 包子 。', '{我:Aku} {要:memesan} {了:} {两:dua} {个:buah} {包子:bakpao}.'),
         'Teh hijau tidak disebut dalam teks ini. ' + E('我 喝 绿茶 。', '{我:Aku} {喝:minum} {绿茶:teh hijau}.')],
        'Cocokkan nama orang dengan pesanannya: 爸爸 → 鱼, 妈妈 → 面, 我 → 包子. Jangan tertukar.'))
    qs.append(mq(idq('Untuk siapa penulis membeli baju di toko?'), ['Kakak laki-lakinya', 'Ayahnya', 'Ibunya', 'Temannya'], 0,
        ['Benar (tersurat). “给哥哥买了一件衣服”. 给 + penerima + 买. ' + E('我 给 哥哥 买 了 一 本 书 。', '{我:Aku} {给:untuk} {哥哥:kakak} {买:membeli} {了:} {一:satu} {本:buah} {书:buku}.'),
         'Ayah hanya disebut saat memesan ikan di restoran. ' + E('爸爸 在 公司 工作 。', '{爸爸:Ayah} {在:di} {公司:perusahaan} {工作:bekerja}.'),
         'Ibu disebut saat memesan mi dan memuji restoran, bukan menerima baju. ' + E('我 给 妈妈 买 了 茶 。', '{我:Aku} {给:untuk} {妈妈:ibu} {买:membeli} {了:} {茶:teh}.'),
         'Teman tidak ikut dalam perjalanan; penulis pergi bersama keluarga. ' + E('我 和 朋友 去 商店 。', '{我:Aku} {和:bersama} {朋友:teman} {去:pergi ke} {商店:toko}.')],
        'Kata 给 menunjukkan penerima: 给哥哥买 = membelikan untuk kakak.'))
    qs.append(mq(idq('Mengapa penulis pulang ke hotel dengan berjalan kaki?'), ['Karena hotel tidak jauh dari toko', 'Karena kereta bawah tanah tutup', 'Karena ia ingin membeli buah di jalan', 'Karena hotelnya jauh dari stasiun'], 0,
        ['Benar (tersirat). Teks tidak menulis “karena”, tetapi menyebut “酒店离商店不远，我走路回酒店”: dekat, jadi cukup jalan kaki. ' + E('学校 离 我 家 不 远 ， 我 走路 去 。', '{学校:Sekolah} {离:dari} {我:rumahku} {家:} {不:tidak} {远:jauh}, {我:aku} {走路:berjalan kaki} {去:pergi}.'),
         'Teks tidak berkata kereta bawah tanah tutup; kereta bawah tanah tidak disebut sama sekali. ' + E('我们 坐 地铁 回 酒店 。', '{我们:Kami} {坐:naik} {地铁:MRT} {回:kembali ke} {酒店:hotel}.'),
         'Penulis tidak membeli buah dalam teks ini. ' + E('商店 里 卖 水果 。', '{商店:Toko} {里:dalam} {卖:menjual} {水果:buah}.'),
         'Kalimatnya justru berkata 不远 (tidak jauh), kebalikan dari “jauh”. ' + E('机场 离 我 家 很 远 。', '{机场:Bandara} {离:dari} {我:rumahku} {家:} {很:sangat} {远:jauh}.')],
        'Soal tersirat: hubungkan dua klausa tanpa kata “karena”: jarak dekat (不远) → cukup jalan kaki (走路).'))
    qs.append(mq(idq('Berapa yuan total biaya kamar hotel selama mereka menginap?'), G(S('八 百 块'), S('四 百 块'), S('六 百 块'), S('三 百 块')), 0,
        ['Benar (tersirat, dihitung). Dua hari × 400 yuan = 800 yuan (八百). Total tidak disebut di teks. ' + E('酒店 一 天 四 百 块 ， 住 两 天 八 百 块 。', '{酒店:Hotel} {一:sehari} {天:} {四:empat} {百:ratus} {块:yuan}, {住:menginap} {两:dua} {天:hari} {八:delapan} {百:ratus} {块:yuan}.'),
         'Empat ratus adalah harga untuk SATU hari saja. ' + E('一 天 四 百 块 。', '{一:Sehari} {天:} {四:empat} {百:ratus} {块:yuan}.'),
         'Enam ratus salah hitung (seperti tiga hari × 200). ' + E('我 有 六 百 块 。', '{我:Aku} {有:punya} {六:enam} {百:ratus} {块:yuan}.'),
         'Tiga ratus adalah harga kamar hotel di cerita lain (Listening 41), bukan di teks ini. ' + E('一 天 三 百 块 。', '{一:Sehari} {天:} {三:tiga} {百:ratus} {块:yuan}.')],
        'Harga per hari × jumlah hari: 四百 × 两 = 八百. Tulis dulu angka 400 dan 2, lalu kalikan.'))
    return [dict(t='html', html=html_t), dict(t='mcq', title='Reading: 5 soal (3 tersurat, 2 tersirat)', instr='Baca teks di atas dulu. Jawaban ada di teks (atau disimpulkan dari isinya).', qs=qs)]
