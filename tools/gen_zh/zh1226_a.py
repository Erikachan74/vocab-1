"""Review-15 (Sabtu 26 Des 2026): bagian 1 Listening dan 2 Reading. Soal BARU; audio disalin dari kelas Listening 33/35/37/39/41."""
from zh1226_lib import *

LA = {
    'l33': ('Senin 21 Des · Listening 33, Dialog 4 (hujan sepulang kerja)', 'listening-33/2026-12/audio/l33-zh-d4.mp3', '../../listening-33/2026-12/listening-33_senin_21_12_2026.html'),
    'l35': ('Selasa 22 Des · Listening 35, Cerita 3 (seorang pelajar di toko buku)', 'listening-35/2026-12/audio/l35-zh-s3.mp3', '../../listening-35/2026-12/listening-35_selasa_22_12_2026.html'),
    'l37': ('Rabu 23 Des · Listening 37, Cerita 2 (hadiah untuk ibu)', 'listening-37/2026-12/audio/l37-zh-s2.mp3', '../../listening-37/2026-12/listening-37_rabu_23_12_2026.html'),
    'l39': ('Kamis 24 Des · Listening 39, Cerita 2 (mi sebelum naik kereta)', 'listening-39/2026-12/audio/l39-zh-s2.mp3', '../../listening-39/2026-12/listening-39_kamis_24_12_2026.html'),
    'l41': ('Jumat 25 Des · Listening 41, Cerita 2 (tiga hari di hotel)', 'listening-41/2026-12/audio/l41-zh-s2.mp3', '../../listening-41/2026-12/listening-41_jumat_25_12_2026.html'),
}


def aud(k):
    lab, src, page = LA[k]
    dst = 'r15-' + os.path.basename(src)
    COPY.append((src, dst))
    return ('<span style="display:block;margin:0 0 10px"><b lang="id">%s</b><audio controls preload="metadata" src="audio/%s" style="display:block;width:100%%;margin:6px 0 2px"></audio>'
            '<a class="dl" href="audio/%s" download>Unduh mp3</a> · <a href="%s">transkrip di kelas aslinya</a></span>') % (lab, dst, dst, page)


# =================== 1. LISTENING (5 soal: 3 tersurat, 2 tersirat; satu per hari)
def listening():
    qs = []
    # Senin (tersirat): maksud 我没有车，怎么回家？
    qs.append(mq(aud('l33') + idq('Di luar hujan. 小王 berkata: “我没有车，怎么回家？” (Aku tidak punya kendaraan, bagaimana pulangnya?) Apa maksud tersirat ucapannya?'),
        ['Ia bingung bagaimana pulang dan berharap dibantu', 'Ia ingin tinggal di perusahaan sampai besok', 'Ia sedang marah pada 小红', 'Ia ingin membeli kendaraan hari itu juga'], 0,
        ['Benar (tersirat). 小王 tidak meminta tumpangan secara langsung, tetapi mengeluh tidak punya kendaraan; 小红 menangkap maksudnya dan menawarkan “你和我一起回家吧”. ' + E('我 没有 车 ， 怎么 回家 ？', '{我:Aku} {没有:tidak punya} {车:kendaraan}, {怎么:bagaimana} {回家:pulang}?'),
         'Tidak ada petunjuk ia ingin menginap; ia justru menanyakan cara pulang. ' + E('我 想 回家 休息 。', '{我:Aku} {想:ingin} {回家:pulang} {休息:istirahat}.'),
         'Nada bicaranya bukan marah; ia hanya mengeluh lalu menerima ajakan. ' + E('小红 很 高兴 ， 他 也 很 高兴 。', '{小红:Xiao Hong} {很:sangat} {高兴:senang}, {他:dia} {也:juga} {很:sangat} {高兴:senang}.'),
         'Membeli kendaraan tidak disebut; yang ia tanyakan hanya cara pulang. ' + E('我 想 买 一 个 手机 。', '{我:Aku} {想:ingin} {买:membeli} {一:satu} {个:buah} {手机:ponsel}.')],
        'Soal tersirat: pertanyaan retoris 怎么回家？ biasanya berarti “tolong, aku butuh cara”. Lihat juga jawaban 小红 sesudahnya.'))
    # Selasa (tersurat): kapan pelajar mulai belajar
    qs.append(mq(aud('l35') + idq('Kapan pelajar itu mulai belajar bahasa Mandarin?'), G(S('今年'), S('去年'), S('明年'), S('昨天')), 0,
        ['Benar (tersurat). Ia berkata “我今年学习”: baru tahun ini. ' + E('我 今年 学习 汉语 。', '{我:Aku} {今年:tahun ini} {学习:belajar} {汉语:bahasa Mandarin}.'),
         '去年 = tahun lalu; pelajar itu justru menjawab 没有 (belum) ketika ditanya apakah sudah satu tahun. ' + E('去年 我 认识 了 小红 。', '{去年:Tahun lalu} {我:aku} {认识:berkenalan dengan} {了:} {小红:Xiao Hong}.'),
         '明年 = tahun depan; ini belum terjadi, bukan saat ia mulai belajar. ' + E('明年 我 想 去 中国 。', '{明年:Tahun depan} {我:aku} {想:ingin} {去:pergi ke} {中国:Tiongkok}.'),
         '昨天 = kemarin; kemarin ia hanya datang ke toko untuk membeli buku. ' + E('昨天 我 去 书店 了 。', '{昨天:Kemarin} {我:aku} {去:pergi ke} {书店:toko buku} {了:}.')],
        'Tiga kata waktu satu pola: 去年 (lalu), 今年 (ini), 明年 (depan). 年 selalu di belakang.'))
    # Rabu (tersurat): harga teh
    qs.append(mq(aud('l37') + idq('Berapa harga teh yang dibeli Tuan Wang untuk ibunya?'), G(S('六十 块'), S('二十 块'), S('三百 块'), S('八十 块')), 0,
        ['Benar (tersurat). “茶六十块”: 六十 = 60. ' + E('这 个 茶 六十 块 。', '{这:Teh ini} {个:} {茶:} {六十:enam puluh} {块:yuan}.'),
         '二十块 (20 yuan) adalah harga apel, bukan teh. ' + E('苹果 二十 块 。', '{苹果:Apel} {二十:dua puluh} {块:yuan}.'),
         '三百块 (300 yuan) adalah harga baju yang tidak jadi dibeli karena uangnya tidak cukup. ' + E('这 件 衣服 三百 块 。', '{这:Baju ini} {件:} {衣服:} {三百:tiga ratus} {块:yuan}.'),
         '八十块 adalah jumlah teh dan apel (60 + 20), bukan harga teh saja. ' + E('我 买 茶 和 苹果 ， 八十 块 。', '{我:Aku} {买:membeli} {茶:teh} {和:dan} {苹果:apel}, {八十:delapan puluh} {块:yuan}.')],
        'Dengar angka beserta bendanya: 茶 → 六十, 苹果 → 二十, 衣服 → 三百. Angka puluhan: 六十 = 6 × 10.'))
    # Kamis (tersirat): mengapa minta cepat
    qs.append(mq(aud('l39') + idq('Tuan Wang berkata “请早一点儿做” (tolong dibuat lebih cepat). Mengapa ia minta begitu?'),
        ['Kereta akan berangkat setengah jam lagi, jadi ia harus cepat', 'Ia sudah makan siang dan tidak lapar', 'Restoran itu sedang sepi dan tidak ada pelanggan', 'Ia ingin memesan mi yang lebih mahal'], 0,
        ['Benar (tersirat). Kereta berangkat pukul 12.30, sekarang pukul 12.00; ia belum makan dan harus naik kereta, maka minta cepat. ' + E('火车 十二 点 半 开 ， 现在 十二 点 。', '{火车:Kereta api} pukul {十二:dua belas} {点:} {半:setengah} {开:berangkat}, {现在:sekarang} pukul {十二:dua belas} {点:}.'),
         'Salah: ia berkata “我还没有吃午饭” (belum makan siang). ' + E('我 还 没有 吃 午饭 。', '{我:Aku} {还:masih} {没有:belum} {吃:makan} {午饭:makan siang}.'),
         'Cerita tidak menyebut restoran sepi; justru ia terburu-buru. ' + E('饭馆 里 人 很 多 。', '{饭馆:Restoran} {里:dalam} {人:orang} {很:sangat} {多:banyak}.'),
         'Harga mi hanya lima belas yuan dan tidak ada permintaan mi yang lebih mahal. ' + E('面 十五 块 。', '{面:Mi} {十五:lima belas} {块:yuan}.')],
        'Soal tersirat: hitung selisih waktu (12.00 ke 12.30) lalu hubungkan dengan permintaan 早一点儿 (lebih cepat).'))
    # Jumat (tersurat): jalan kaki ke MRT
    qs.append(mq(aud('l41') + idq('Berapa lama berjalan kaki dari hotel ke stasiun MRT?'), G(S('十 分钟'), S('五 分钟'), S('一 个 半 小时'), S('三 十 分钟')), 0,
        ['Benar (tersurat). “酒店离地铁不远，走路十分钟”. ' + E('酒店 离 地铁 不 远 ， 走路 十 分钟 。', '{酒店:Hotel} {离:dari} {地铁:MRT} {不:tidak} {远:jauh}, {走路:jalan kaki} {十:sepuluh} {分钟:menit}.'),
         'Lima menit adalah lama jalan kaki ke MRT dalam dialog lain (Listening 41, Dialog 3), bukan cerita ini. ' + E('从 这里 走路 ， 五 分钟 就 到 。', '{从:Dari} {这里:sini} {走路:jalan kaki}, {五:lima} {分钟:menit} {就:langsung} {到:tiba}.'),
         'Satu setengah jam adalah lama naik MRT ke bandara di cerita lain. ' + E('坐 地铁 要 一 个 半 小时 。', '{坐:Naik} {地铁:MRT} {要:memakan} {一:satu} {个:} {半:setengah} {小时:jam}.'),
         'Tiga puluh menit tidak disebut; “不远” (tidak jauh) justru menandakan jarak dekat. ' + E('学校 离 我 家 不 远 。', '{学校:Sekolah} {离:dari} {我:rumahku} {家:} {不:tidak} {远:jauh}.')],
        'Dengar dua hal: lama (十分钟) dan cara (走路). Hati-hati dengan angka serupa dari cerita atau dialog lain.'))
    for q_ in qs: q_['q'] = '<span style="display:block">%s</span>' % q_['q']
    return dict(t='mcq', title='Listening: 5 soal baru dari audio kelas minggu ini (3 tersurat, 2 tersirat)',
                instr='Putar audio di tiap soal (cerita atau dialog dari kelas aslinya; pertanyaan kelas aslinya ikut dibacakan, tetapi kerjakan soal yang tertulis di sini). Pembahasan muncul setelah menjawab. Transkrip lengkap ada di kelas aslinya (tautan di bawah audio).', qs=qs)


# =================== 2. READING
def reading():
    T = [
     (S('今天 是 星期六 ， 是 我 朋友 大卫 的 生日 。'), '{今天:Hari ini} {是:adalah} {星期六:Sabtu}, {是:} {我:} {朋友:temanku} {大卫:David} {的:} {生日:ulang tahun}.'),
     (S('他 今年 学习 汉语 ， 觉得 汉字 非常 好玩儿 。'), '{他:Dia} {今年:tahun ini} {学习:belajar} {汉语:bahasa Mandarin}, {觉得:merasa} {汉字:hanzi} {非常:sangat} {好玩儿:menyenangkan}.'),
     (S('上午 我 去 商店 ， 想 给 他 买 一 件 衣服 ， 衣服 太 贵 了 ， 我 没有 买 。'), '{上午:Pagi} {我:aku} {去:pergi ke} {商店:toko}, {想:ingin} {给:untuk} {他:dia} {买:membeli} {一:satu} {件:potong} {衣服:baju}, {衣服:bajunya} {太:terlalu} {贵:mahal} {了:}, {我:aku} {没有:tidak} {买:membeli}.'),
     (S('我 给 他 买 了 一 本 汉字 书 ， 二十 块 ， 很 便宜 。'), '{我:Aku} {给:untuk} {他:dia} {买:membeli} {了:} {一:satu} {本:buah} {汉字:hanzi} {书:buku}, {二十:dua puluh} {块:yuan}, {很:sangat} {便宜:murah}.'),
     (S('晚上 六 点 ， 我们 去 饭馆 吃饭 。 我 要 了 一 个 面 ， 十 八 块 ； 他 要 了 鱼 ， 二十 五 块 。'.replace('；', '，')), 'Malam pukul {六:enam}, {我们:kami} {去:pergi ke} {饭馆:restoran} {吃饭:makan}. {我:Aku} {要:memesan} {了:} {一:satu} {个:porsi} {面:mi}, {十:delapan belas} {八:} {块:yuan}, {他:dia} {要:memesan} {了:} {鱼:ikan}, {二十:dua puluh} {五:lima} {块:yuan}.'),
     (S('大卫 说 ： “ 谢谢 你 ！ 这 是 我 最 好 的 生日 。 ”'), '{大卫:David} {说:berkata}: “{谢谢:Terima kasih} {你:kamu}! {这:Ini} {是:adalah} {我:} {最:paling} {好:baik} {的:} {生日:ulang tahun}.”'),
     (S('吃 了 饭 ， 我们 一起 坐 地铁 回家 。'), '{吃:Makan} {了:} {饭:} {我们:kami} {一起:bersama} {坐:naik} {地铁:MRT} {回家:pulang}.'),
     (S('明年 他 想 去 中国 旅游 ， 我 也 想 去 。'), '{明年:Tahun depan} {他:dia} {想:ingin} {去:pergi ke} {中国:Tiongkok} {旅游:berwisata}, {我:aku} {也:juga} {想:ingin} {去:pergi}.'),
    ]
    html_t = '<h3 lang="id">Teks: Ulang tahun David</h3><p class="instr" lang="id">Baca dulu, lalu jawab 5 soal. Terjemahan bisa dimatikan lewat tombol di atas.</p>'
    for s, t in T:
        html_t += '<div class="exl"><div class="zhq">%s</div><div class="gloss" lang="id">%s</div></div>' % (s.glyph(), s.tr(t))
    qs = []
    o = [S('大卫'), S('我'), S('我 妈妈'), S('我 的 老师')]
    qs.append(mq(idq('Hari ini adalah hari ulang tahun siapa?'), G(*o), 0,
        ['Benar (tersurat). Kalimat pertama: “是我朋友大卫的生日”. ' + E('今天 是 大卫 的 生日 。', '{今天:Hari ini} {是:adalah} {大卫:David} {的:} {生日:ulang tahun}.'),
         'Penulis adalah sahabat yang memberi hadiah, bukan yang berulang tahun. ' + E('我 给 朋友 买 了 一 本 书 。', '{我:Aku} {给:untuk} {朋友:teman} {买:membeli} {了:} {一:satu} {本:buah} {书:buku}.'),
         'Ibu penulis tidak disebut dalam teks. ' + E('我 妈妈 在 家 。', '{我:Ibuku} {妈妈:} {在:ada di} {家:rumah}.'),
         'Guru tidak disebut dalam teks. ' + E('老师 在 学校 。', '{老师:Guru} {在:ada di} {学校:sekolah}.')],
        'Kata kunci: 生日 (ulang tahun) + 的 menunjukkan pemiliknya, yaitu orang sebelum 的.'))
    qs.append(mq(idq('Mengapa penulis tidak jadi membeli baju untuk David?'), ['Bajunya terlalu mahal', 'Tokonya sudah tutup', 'David tidak suka baju', 'Penulis tidak punya waktu'], 0,
        ['Benar (tersurat). “衣服太贵了，我没有买”. 太…了 = terlalu…. ' + E('这 件 衣服 太 贵 了 。', '{这:Baju ini} {件:} {衣服:} {太:terlalu} {贵:mahal} {了:}.'),
         'Teks tidak berkata toko tutup; penulis sempat melihat baju di toko. ' + E('商店 里 人 很 多 。', '{商店:Toko} {里:dalam} {人:orang} {很:sangat} {多:banyak}.'),
         'Teks tidak menyebut selera David soal baju; alasannya harga. ' + E('我 不 喜欢 这 件 衣服 。', '{我:Aku} {不:tidak} {喜欢:suka} {这:baju ini} {件:} {衣服:}.'),
         'Penulis punya waktu: ia ke toko pagi dan ke restoran malam. ' + E('我 没有 时间 吃饭 。', '{我:Aku} {没有:tidak punya} {时间:waktu} {吃饭:makan}.')],
        'Cari kata 太…了 dan 没有买 dalam kalimat ketiga: alasan dan akibat ada di satu kalimat.'))
    o = [S('一 本 汉字 书'), S('一 件 衣服'), S('一 杯 茶'), S('一 个 手机')]
    qs.append(mq(idq('Hadiah apa yang akhirnya diberikan penulis kepada David?'), G(*o), 0,
        ['Benar (tersurat). “我给他买了一本汉字书”. ' + E('我 给 他 买 了 一 本 汉字 书 。', '{我:Aku} {给:untuk} {他:dia} {买:membeli} {了:} {一:satu} {本:buah} {汉字:hanzi} {书:buku}.'),
         'Baju tidak jadi dibeli karena terlalu mahal. ' + E('我 没有 买 那 件 衣服 。', '{我:Aku} {没有:tidak} {买:membeli} {那:baju itu} {件:} {衣服:}.'),
         'Teh tidak disebut dalam teks ini. ' + E('我 想 喝 一 杯 茶 。', '{我:Aku} {想:ingin} {喝:minum} {一:satu} {杯:gelas} {茶:teh}.'),
         'Ponsel tidak disebut; harga hadiah hanya dua puluh yuan. ' + E('我 的 手机 在 家 。', '{我:Ponselku} {的:} {手机:} {在:ada di} {家:rumah}.')],
        'Penggolong: 本 untuk buku, 件 untuk baju, 杯 untuk gelas, 个 umum. Penggolong membantu menebak bendanya.'))
    qs.append(mq(idq('Mengapa penulis memilih hadiah buku huruf Mandarin?'), ['Karena David sedang belajar bahasa Mandarin', 'Karena buku itu paling mahal', 'Karena David tidak suka makan', 'Karena penulis bekerja di toko buku'], 0,
        ['Benar (tersirat). Teks tidak menulis “karena”, tetapi menyebut David belajar汉语 tahun ini dan menganggap汉字 menyenangkan; maka buku 汉字 cocok. ' + E('他 今年 学习 汉语 。', '{他:Dia} {今年:tahun ini} {学习:belajar} {汉语:bahasa Mandarin}.'),
         'Buku itu justru murah (二十块), bukan yang paling mahal. ' + E('这 本 书 很 便宜 。', '{这:Buku ini} {本:buah} {书:buku} {很:sangat} {便宜:murah}.'),
         'David makan malam di restoran (ia memesan ikan), jadi tidak ada hubungannya dengan makan. ' + E('他 喜欢 吃 鱼 。', '{他:Dia} {喜欢:suka} {吃:makan} {鱼:ikan}.'),
         'Penulis tidak bekerja di toko buku; ia hanya pembeli. ' + E('我 在 公司 工作 。', '{我:Aku} {在:di} {公司:perusahaan} {工作:bekerja}.')],
        'Soal tersirat: gabungkan dua informasi di kalimat kedua dan keempat (David belajar Mandarin + buku 汉字).'))
    qs.append(mq(idq('Berapa yuan total makan malam mereka (mi dan ikan)?'), G(S('四 十 三 块'), S('三 十 八 块'), S('四 十 五 块'), S('五 十 三 块')), 0,
        ['Benar (tersirat, dihitung). Mi 十八 (18) + ikan 二十五 (25) = 四十三 (43). Jumlah tidak disebut di teks. ' + E('面 十 八 块 ， 鱼 二十 五 块 ， 两 个 菜 四 十 三 块 。', '{面:Mi} {十:delapan belas} {八:} {块:yuan}, {鱼:ikan} {二十:dua puluh} {五:lima} {块:yuan}, {两:dua} {个:} {菜:hidangan} {四:empat} {十:puluh} {三:tiga} {块:yuan}.'),
         'Tiga puluh delapan salah hitung: 18 + 20 = 38 (lupa lima). ' + E('我 有 三 十 八 块 。', '{我:Aku} {有:punya} {三:tiga} {十:puluh} {八:delapan} {块:yuan}.'),
         'Empat puluh lima salah hitung: 20 + 25 = 45 (memakai 20 untuk mi). ' + E('一 个 面 二十 块 。', '{一:Satu} {个:porsi} {面:mi} {二十:dua puluh} {块:yuan}.'),
         'Lima puluh tiga salah hitung: 28 + 25 = 53. ' + E('他 买 了 五 十 三 个 。', '{他:Dia} {买:membeli} {了:} {五:lima} {十:puluh} {三:tiga} {个:buah}.')],
        'Tambahkan harga yang disebut: 十八 + 二十五. Tulis 18 dan 25 dulu, baru jumlahkan.'))
    return [dict(t='html', html=html_t), dict(t='mcq', title='Reading: 5 soal (3 tersurat, 2 tersirat)', instr='Baca teks di atas dulu. Jawaban ada di teks (atau disimpulkan dari isinya).', qs=qs)]
