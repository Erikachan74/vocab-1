"""Review-11 (Sabtu 19 Des 2026): bagian 1 Listening dan 2 Reading. Soal BARU; audio disalin dari kelas Listening 23/25/27/29/31."""
from zh1219_lib import *

LA = {
    'l23': ('Senin 14 Des · Listening 23, Cerita 3 (David terlalu sibuk)', 'listening-23/2026-12/audio/l23-zh-s3.mp3', '../../listening-23/2026-12/listening-23_senin_14_12_2026.html'),
    'l25': ('Selasa 15 Des · Listening 25, Cerita 2 (mencari ponsel)', 'listening-25/2026-12/audio/l25-zh-s2.mp3', '../../listening-25/2026-12/listening-25_selasa_15_12_2026.html'),
    'l27': ('Rabu 16 Des · Listening 27, Dialog 2 (pulang kerja)', 'listening-27/2026-12/audio/l27-zh-d2.mp3', '../../listening-27/2026-12/listening-27_rabu_16_12_2026.html'),
    'l29': ('Kamis 17 Des · Listening 29, Dialog 5 (tanggal berapa)', 'listening-29/2026-12/audio/l29-zh-d5.mp3', '../../listening-29/2026-12/listening-29_kamis_17_12_2026.html'),
    'l31': ('Jumat 18 Des · Listening 31, Cerita 2 (di toko buku)', 'listening-31/2026-12/audio/l31-zh-s2.mp3', '../../listening-31/2026-12/listening-31_jumat_18_12_2026.html'),
}


def aud(k):
    lab, src, page = LA[k]
    dst = 'r11-' + os.path.basename(src)
    COPY.append((src, dst))
    return ('<span style="display:block;margin:0 0 10px"><b lang="id">%s</b><audio controls preload="metadata" src="audio/%s" style="display:block;width:100%%;margin:6px 0 2px"></audio>'
            '<a class="dl" href="audio/%s" download>Unduh mp3</a> · <a href="%s">transkrip di kelas aslinya</a></span>') % (lab, dst, dst, page)


# =================== 1. LISTENING (5 soal: 3 tersurat, 2 tersirat; satu per hari)
def listening():
    qs = []
    # Senin (tersurat): dokter berkata apa kepada David
    o = [S('要 多 休息'), S('要 多 喝 水'), S('不要 工作'), S('要 回 家 做饭')]
    qs.append(mq(aud('l23') + idq('Apa yang dikatakan DOKTER kepada 大卫?'), G(*o), 0,
        ['Benar (tersurat). Dokter berkata “你太忙了，要多休息”. 多 + kata kerja = lebih banyak melakukannya. ' + E('生病 了 ， 要 多 休息 。', '{生病:Sakit} {了:}, {要:harus} {多:lebih banyak} {休息:istirahat}.'),
         'Minum banyak air tidak disebut dokter dalam cerita ini. ' + E('天气 很 热 ， 多 喝 水 。', '{天气:Cuaca} {很:sangat} {热:panas}, {多:banyak} {喝:minum} {水:air}.'),
         'Yang berkata 不要上班 adalah temannya 小李, bukan dokter; dokter hanya menyuruh istirahat. ' + E('你 生病 了 ， 今天 不要 上班 。', '{你:Kamu} {生病:sakit} {了:}, {今天:hari ini} {不要:jangan} {上班:bekerja}.'),
         'Memasak di rumah tidak disebut dalam cerita ini. ' + E('妈妈 在 家 做饭 。', '{妈妈:Ibu} {在:di} {家:rumah} {做饭:memasak}.')],
        'Soal “dokter” itu jebakan: pisahkan siapa yang bicara. 小李 menyuruh berobat dan tidak masuk kerja; 医生 menyuruh 多休息.'))
    # Selasa (tersurat): letak ponsel
    o = [S('书 下边'), S('桌子 上'), S('椅子 上'), S('电脑 里')]
    qs.append(mq(aud('l25') + idq('Akhirnya, di mana 小王 menemukan ponselnya?'), G(*o), 0,
        ['Benar (tersurat). “我在书下边看见了我的手机”: kata arah sesudah benda, 书 + 下边. ' + E('手机 在 书 下边 。', '{手机:Ponsel} {在:ada di} {书:buku} {下边:bawah}.'),
         'Di meja tidak ada: 手机不在桌子上 (kalimat kedua cerita). ' + E('桌子 上 有 一|yì 本 书 。', '{桌子:Meja} {上:atas} {有:ada} {一:satu} {本:buah} {书:buku}.'),
         'Di kursi juga tidak ada: 也不在椅子上. ' + E('椅子 上 没有 手机 。', '{椅子:Kursi} {上:atas} {没有:tidak ada} {手机:ponsel}.'),
         'Komputer hanya salah satu barang di sebelah sana; tidak disebut sebagai tempat ponsel. ' + E('那边 有 一|yì 个 电脑 。', '{那边:Sebelah sana} {有:ada} {一:satu} {个:buah} {电脑:komputer}.')],
        'Dengarkan urutan tempat: 桌子上 (tidak), 椅子上 (tidak), baru 书下边 (ya).'))
    # Rabu (tersirat): jam tiba
    o = [S('六 点'), S('五 点 半'), S('五 点'), S('六 点 半')]
    qs.append(mq(aud('l27') + idq('Ayah pulang kerja pukul 五点半 dan mengemudi setengah jam. Kira-kira pukul berapa ia tiba di rumah?'), G(*o), 0,
        ['Benar (tersirat, dihitung). 5.30 + setengah jam (半个小时) = pukul 6. Jam tiba tidak diucapkan di dialog. ' + E('爸爸 六 点 到 家 。', '{爸爸:Ayah} pukul {六:enam} {到:tiba di} {家:rumah}.'),
         'Pukul 5.30 adalah jam ia pulang kerja (下班), belum tiba di rumah. ' + E('我 五 点 半 下班 。', '{我:Aku} pukul {五:lima} {半:setengah} {下班:pulang kerja}.'),
         'Pukul 5 lebih awal dari jam pulang kerja; tidak mungkin. ' + E('我 五 点 起床 。', '{我:Aku} pukul {五:lima} {起床:bangun}.'),
         'Pukul 6.30 berarti perjalanan satu jam; dialog menyebut 半个小时 (setengah jam). ' + E('开车 要 一|yí 个 小时 。', '{开车:Mengemudi} {要:memakan} {一:satu} {个:} {小时:jam}.')],
        'Soal tersirat: jam tiba = jam berangkat + lama perjalanan. 点 (pukul) dan 小时 (lama) jangan tertukar.'))
    # Kamis (tersirat): tanggal hari ini
    o = [S('十二 月 十七 号'), S('十二 月 十八 号'), S('十二 月 十九 号'), S('十一 月 十八 号')]
    qs.append(mq(aud('l29') + idq('Dalam dialog, 小红 bertanya “明天是几号？” Hari ini tanggal berapa?'), G(*o), 0,
        ['Benar (tersirat). Besok = 12 月 18 号, jadi hari ini 12 月 17 号 (hari Kamis). Tanggal hari ini tidak disebut langsung. ' + E('今天 是 十二 月 十七 号 。', '{今天:Hari ini} {是:adalah} {十二:dua belas} {月:bulan} {十七:tujuh belas} {号:tanggal}.'),
         '18 号 adalah tanggal BESOK (明天), bukan hari ini. ' + E('明天 是 十八 号 。', '{明天:Besok} {是:adalah} {十八:delapan belas} {号:tanggal}.'),
         '19 号 adalah lusa; ini hari berikutnya sesudah 18. ' + E('十九 号 是 星期六 。', '{十九:Sembilan belas} {号:tanggal} {是:adalah} {星期六:hari Sabtu}.'),
         'Bulannya salah: dialog menyebut 十二月 (Desember), bukan 十一月. ' + E('十二 月 很 冷 。', '{十二:Dua belas} {月:bulan} {很:sangat} {冷:dingin}.')],
        'Urutan tanggal Mandarin: bulan dulu, lalu tanggal (十二月十七号). “Hari ini” = “besok” dikurangi satu hari.'))
    # Jumat (tersurat): harga buku
    o = [S('三十 块'), S('十三 块'), S('三 百 块'), S('二十 块')]
    qs.append(mq(aud('l31') + idq('Berapa harga buku bahasa Mandarin yang dibeli 大卫?'), G(*o), 0,
        ['Benar (tersurat). Penjaga toko berkata “这本汉语书很好，三十块”. 块 = yuan. ' + E('这 本 书 三十 块 。', '{这:Ini} {本:buah} {书:buku} {三十:tiga puluh} {块:yuan}.'),
         '十三 (13) dan 三十 (30) tertukar: dengarkan urutan angkanya. 三十 = tiga + sepuluh. ' + E('我 有 十三 块 。', '{我:Aku} {有:punya} {十三:tiga belas} {块:yuan}.'),
         '三百 (300) terlalu besar; tidak disebut. ' + E('房间 三 百 块 。', '{房间:Kamar} {三:tiga} {百:ratus} {块:yuan}.'),
         '二十 (20) bukan harga buku ini. ' + E('这 个 杯子 二十 块 。', '{这:Ini} {个:buah} {杯子:gelas} {二十:dua puluh} {块:yuan}.')],
        'Angka: 三十 = 30, 十三 = 13. Hitung dari depan: “tiga puluh” vs “sepuluh tiga”.'))
    for q_ in qs: q_['q'] = '<span style="display:block">%s</span>' % q_['q']
    return dict(t='mcq', title='Listening: 5 soal baru dari audio kelas minggu ini (3 tersurat, 2 tersirat)',
                instr='Putar audio di tiap soal (cerita atau dialog dari kelas aslinya; pertanyaan kelas aslinya ikut dibacakan, tetapi kerjakan soal yang tertulis di sini). Pembahasan muncul setelah menjawab. Transkrip lengkap ada di kelas aslinya (tautan di bawah audio).', qs=qs)


# =================== 2. READING
def reading():
    T = [
     (S('今天 是 星期六 ， 小李 不 上课 。'), '{今天:Hari ini} {是:adalah} {星期六:Sabtu}, {小李:Xiao Li} {不:tidak} {上课:masuk kelas}.'),
     (S('他 住 在 学校 后边 的 房间 里 。'), '{他:Dia} {住:tinggal} {在:di} {学校:sekolah} {后边:belakang} {的:} {房间:kamar} {里:dalam}.'),
     (S('早上 他 有点儿 热 ， 不 想 吃饭 ， 想 睡觉 。'), '{早上:Pagi}, {他:dia} {有点儿:agak} {热:panas}, {不:tidak} {想:ingin} {吃饭:makan}, {想:ingin} {睡觉:tidur}.'),
     (S('他 给 朋友 小王 打电话 ： “ 喂 ， 我 生病 了 ， 你 想 和 我 一起 去 医院 吗 ？ ”'), '{他:Dia} {给:kepada} {朋友:temannya} {小王:Xiao Wang} {打电话:menelepon}: “{喂:Halo}, {我:aku} {生病:sakit} {了:}, {你:kamu} {想:mau} {和:dengan} {我:aku} {一起:bersama} {去:pergi ke} {医院:rumah sakit} {吗:}?”'),
     (S('小王 说 ： “ 好 ， 我 开车 来 找 你 。 ”'), '{小王:Xiao Wang} {说:berkata}: “{好:Baik}, {我:aku} {开车:mengemudi} {来:datang} {找:menemui} {你:kamu}.”'),
     (S('十 点 半 ， 小王 到 了 。 他们 坐 车 去 医院 ， 要 二十 分钟 。'), 'Pukul {十:sepuluh} {半:setengah}, {小王:Xiao Wang} {到:tiba}. {他们:Mereka} {坐:naik} {车:mobil} {去:pergi ke} {医院:rumah sakit}, {要:memakan} {二十:dua puluh} {分钟:menit}.'),
     (S('医生 说 ： “ 没事 ， 多 喝 水 ， 多 休息 。 ”'), '{医生:Dokter} {说:berkata}: “{没事:Tidak apa-apa}, {多:banyak} {喝:minum} {水:air}, {多:banyak} {休息:istirahat}.”'),
     (S('下午 ， 小李 回 家 ， 在 房间 里 睡觉 。'), '{下午:Sore}, {小李:Xiao Li} {回:pulang} {家:rumah}, {在:di} {房间:kamar} {里:dalam} {睡觉:tidur}.'),
     (S('晚上 ， 小王 给 他 打电话 ： “ 你 好 一点儿 了 吗 ？ ”'), '{晚上:Malam}, {小王:Xiao Wang} {给:kepada} {他:dia} {打电话:menelepon}: “{你:Kamu} {好:baik} {一点儿:sedikit} {了:} {吗:}?”'),
    ]
    html_t = '<h3 lang="id">Teks: Hari Sabtu Xiao Li yang sakit</h3><p class="instr" lang="id">Baca dulu, lalu jawab 5 soal. Terjemahan bisa dimatikan lewat tombol di atas.</p>'
    for s, t in T:
        html_t += '<div class="exl"><div class="zhq">%s</div><div class="gloss" lang="id">%s</div></div>' % (s.glyph(), s.tr(t))
    qs = []
    o = [S('有点儿 热 ， 不 想 吃饭'), S('很 冷 ， 想 吃饭'), S('很 高兴 ， 想 玩'), S('没事 ， 想 上课')]
    qs.append(mq(S('早上 ， 小李 怎么样 ？').glyph(), G(*o), 0,
        ['Benar (tersurat). Teks: “早上他有点儿热，不想吃饭，想睡觉”. ' + E('我 有点儿 热 ， 不 想 吃饭 。', '{我:Aku} {有点儿:agak} {热:panas}, {不:tidak} {想:ingin} {吃饭:makan}.'),
         'Kebalikannya: ia kepanasan (热), bukan kedinginan (冷), dan tidak mau makan. ' + E('外边 很 冷 ， 我 想 回 家 。', '{外边:Di luar} {很:sangat} {冷:dingin}, {我:aku} {想:ingin} {回:pulang} {家:rumah}.'),
         'Ia sedang sakit, bukan senang atau ingin bermain. ' + E('我 很 高兴 ， 想 去 玩 。', '{我:Aku} {很:sangat} {高兴:senang}, {想:ingin} {去:pergi} {玩:bermain}.'),
         '没事 diucapkan dokter nanti, bukan perasaan 小李 di pagi hari; dan hari itu tidak ada kelas (不上课). ' + E('今天 没事 ， 你 回 家 吧 。', '{今天:Hari ini} {没事:tidak apa-apa}, {你:kamu} {回:pulang} {家:rumah} {吧:ya}.')],
        'Cari kalimat 早上… (pagi): 有点儿热 (agak panas) dan 不想吃饭 (tidak mau makan).'))
    o = [S('十 点 半'), S('十 点'), S('十 一|yī 点'), S('下午')]
    qs.append(mq(S('小王 几 点 到 ？').glyph(), G(*o), 0,
        ['Benar (tersurat). Teks: “十点半，小王到了”. ' + E('我 十 点 半 到 学校 。', '{我:Aku} pukul {十:sepuluh} {半:setengah} {到:tiba di} {学校:sekolah}.'),
         'Pukul 10 tepat tidak disebut; ada 半 (setengah) sesudah 十点. ' + E('现在 十 点 。', '{现在:Sekarang} pukul {十:sepuluh}.'),
         'Pukul 11 tidak disebut di teks. ' + E('我们 十 一|yī 点 吃饭 。', '{我们:Kita} pukul {十一:sebelas} {吃饭:makan}.'),
         '下午 (sore) adalah waktu 小李 pulang dan tidur, bukan jam kedatangan 小王; selain itu pertanyaan meminta jam. ' + E('下午 我 在 家 。', '{下午:Sore} {我:aku} {在:di} {家:rumah}.')],
        'Jam ditulis angka + 点 (+ 半 bila setengah). Jangan tertukar dengan 分钟 (lama) pada kalimat yang sama.'))
    o = [S('二十 分钟'), S('十 分钟'), S('两 个 小时'), S('半 个 小时')]
    qs.append(mq(idq('Berapa lama mereka naik mobil ke rumah sakit?'), G(*o), 0,
        ['Benar (tersurat). Teks: “坐车去医院，要二十分钟”. ' + E('坐 出租车 要 二十 分钟 。', '{坐:Naik} {出租车:taksi} {要:memakan} {二十:dua puluh} {分钟:menit}.'),
         '十分钟 (10 menit) tidak sesuai dengan teks. ' + E('我 做饭 要 十 分钟 。', '{我:Aku} {做饭:memasak} {要:memakan} {十:sepuluh} {分钟:menit}.'),
         '两个小时 terlalu lama untuk perjalanan ke rumah sakit di kota yang sama; teks menyebut menit, bukan jam. ' + E('坐 火车 要 两 个 小时 。', '{坐:Naik} {火车:kereta api} {要:memakan} {两:dua} {个:} {小时:jam}.'),
         '半个小时 = 30 menit, bukan 20. ' + E('开车 要 半 个 小时 。', '{开车:Mengemudi} {要:memakan} {半:setengah} {个:} {小时:jam}.')],
        '分钟 = menit; 小时 = jam. 二十 = 20 (dua + sepuluh).'))
    qs.append(mq(idq('Kata dokter ') + S('没事').glyph() + idq(' memberi kesan bahwa …'), ['sakitnya tidak parah', 'sakitnya parah sekali', 'ia harus tinggal di rumah sakit', 'ia tidak boleh minum air'], 0,
        ['Benar (tersirat). 没事 = tidak apa-apa; dokter lalu hanya menyuruh minum air dan istirahat, jadi sakitnya ringan. ' + E('医生 说 我 没事 。', '{医生:Dokter} {说:berkata} {我:aku} {没事:tidak apa-apa}.'),
         'Kalau parah, dokter tidak akan berkata 没事. Teks tidak menyebut penyakit berat. ' + E('他 病 了 ， 要 去 医院 。', '{他:Dia} {病:sakit} {了:}, {要:harus} {去:pergi ke} {医院:rumah sakit}.'),
         'Tidak ada rawat inap; sore hari 小李 sudah pulang (回家). ' + E('下午 我 回 家 。', '{下午:Sore} {我:aku} {回:pulang} {家:rumah}.'),
         'Kebalikannya: dokter justru menyuruh 多喝水. ' + E('你 多 喝 水 吧 。', '{你:Kamu} {多:banyak} {喝:minum} {水:air} {吧:ya}.')],
        'Soal tersirat: arti kalimat dokter dibaca dari nada keseluruhan (没事 + saran ringan).'))
    qs.append(mq(idq('Mengapa 小王 menelepon 小李 pada malam hari?'), ['Ia peduli dan ingin tahu apakah 小李 sudah membaik', 'Ia mau meminjam ponsel', 'Ia mau mengajak 小李 ke bioskop', 'Ia lupa membawa buku'], 0,
        ['Benar (tersirat). Ia bertanya “你好一点儿了吗？” (apakah kamu sudah sedikit lebih baik?), jadi tujuannya menanyakan keadaan 小李. ' + E('你 好 一点儿 了 吗 ？', '{你:Kamu} {好:baik} {一点儿:sedikit} {了:} {吗:}?'),
         'Tidak ada pembicaraan tentang ponsel di teks. ' + E('我 的 手机 在 桌子 上 。', '{我:Ponselku} {的:} {手机:} {在:ada di} {桌子:meja} {上:atas}.'),
         'Tidak ada ajakan ke bioskop; 小李 sedang sakit. ' + E('我们 去 电影院 吧 。', '{我们:Kita} {去:pergi ke} {电影院:bioskop} {吧:yuk}.'),
         'Buku tidak disebut sama sekali di teks. ' + E('我 有 一|yì 本 书 。', '{我:Aku} {有:punya} {一:satu} {本:buah} {书:buku}.')],
        'Soal tersirat: alasan menelepon tidak ditulis; simpulkan dari isi pertanyaannya.'))
    return [dict(t='html', html=html_t), dict(t='mcq', title='Reading: 5 soal (3 tersurat, 2 tersirat)', instr='Baca teks di atas dulu. Jawaban ada di teks (atau disimpulkan dari isinya).', qs=qs)]
