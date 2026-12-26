"""Review-18 (Minggu 27 Des 2026), bagian 1 Listening dan 2 Reading. Soal BARU; audio disalin dari Listening 36 (Selasa 22 Des) dan Listening 40 (Kamis 24 Des)."""
from ja1227_lib import *

P36 = '../../listening-36/2026-12/listening-36_selasa_22_12_2026.html'
P40 = '../../listening-40/2026-12/listening-40_kamis_24_12_2026.html'
LA = {
    'l36s2': ('Selasa 22 Des · Listening 36, Cerita 2 (musim dingin di kota utara)', 'listening-36/2026-12/audio/l36-ja-s2.mp3', P36),
    'l36s3': ('Selasa 22 Des · Listening 36, Cerita 3 (pantai di musim panas)', 'listening-36/2026-12/audio/l36-ja-s3.mp3', P36),
    'l36d2': ('Selasa 22 Des · Listening 36, Dialog 2 (telepon tentang cuaca besok)', 'listening-36/2026-12/audio/l36-ja-d2.mp3', P36),
    'l40s2': ('Kamis 24 Des · Listening 40, Cerita 2 (kucing yang hilang)', 'listening-40/2026-12/audio/l40-ja-s2.mp3', P40),
    'l40d3': ('Kamis 24 Des · Listening 40, Dialog 3 (di toko perabot)', 'listening-40/2026-12/audio/l40-ja-d3.mp3', P40),
}


def aud(k):
    lab, src, page = LA[k]
    dst = 'r18-%s' % os.path.basename(src)
    COPY.append((src, dst))
    return ('<span style="display:block;margin:0 0 10px"><b lang="id">%s</b><audio controls preload="metadata" src="audio/%s" style="display:block;width:100%%;margin:6px 0 2px"></audio>'
            '<a class="dl" href="audio/%s" download>Unduh mp3</a> · <a href="%s">transkrip di kelas aslinya</a></span>') % (lab, dst, dst, page)


# =================== 1. LISTENING (5 soal baru; 3 tersurat, 2 tersirat)
def listening():
    qs = []
    # 1 tersurat: kegiatan di luar (Cerita musim dingin)
    qs.append(mq(aud('l36s2') + 'Apa yang dibuat penutur di luar rumah nenek?', G('雪 の 人形 を 作ります', '傘 を 作ります', '弁当 を 作ります', '帽子 を 作ります'), 0,
        ['Benar (tersurat). Penutur memakai mantel lalu 外 で 雪 の 人形 を 作ります (membuat boneka salju di luar). ' + ex('雪 の 人形 を 作ります 。', 'Membuat {雪:salju} boneka.'),
         'Payung tidak dibuat; dalam cerita musim dingin ini tidak ada hujan, yang turun adalah salju. ' + ex('雨 が 降ります 。 傘 を 使います 。', '{雨:Hujan} {降ります:turun}. Memakai {傘:payung}.'),
         'Bento muncul di cerita taman musim semi, bukan di cerita ini. ' + ex('木 の 下 で 弁当 を 食べます 。', 'Makan bento di bawah pohon.'),
         'Topi disebut di cerita pantai (terlupa di rumah), bukan di cerita musim dingin. ' + ex('帽子 を 家 に 忘れました 。', '{帽子:Topi} tertinggal di {家:rumah}.')],
        'Dengarkan kata kerja 作ります (membuat) dan benda sebelum を.'))
    # 2 tersirat: alasan batal ke taman (Dialog telepon)
    qs.append(mq(aud('l36d2') + 'Mengapa mereka tidak jadi pergi ke taman?', ['Karena besok hujan', 'Karena besok sangat panas', 'Karena taman sedang tutup', 'Karena Kenta sakit'], 0,
        ['Benar (tersirat). Kenta berkata 雨 です よ (besok hujan), lalu Yuka menyimpulkan 公園 へ は 行きません ね. Kata “karena” tidak diucapkan; kamu menyimpulkannya. ' + ex('雨 です から 、 公園 へ は 行きません 。', 'Karena {雨:hujan}, tidak pergi ke {公園:taman}.'),
         'Panas tidak disebut; kata cuaca yang muncul hanya 雨. ' + ex('今日 は とても 暑い です 。', '{今日:Hari ini} {とても:sangat} {暑い:panas}.'),
         'Taman tutup tidak disebut dalam dialog. ' + ex('公園 は 広い です 。', '{公園:Taman} {広い:luas}.'),
         'Kenta sakit tidak disebut; ia justru mengajak 家 で 映画 を 見ましょう. ' + ex('家 で 映画 を 見ましょう 。', 'Ayo menonton {映画:film} di {家:rumah}.')],
        'Soal tersirat: cari informasi cuaca (雨 です) lalu hubungkan dengan keputusan batal pergi.'))
    # 3 tersurat: payung besar (Cerita pantai)
    qs.append(mq(aud('l36s3') + 'Apa yang dikeluarkan ibu di pantai?', G('大きい 傘', '小さい 傘', '冷たい ジュース', '新しい 帽子'), 0,
        ['Benar (tersurat). 母 は 大きい 傘 を 出します (ibu mengeluarkan payung besar), lalu mereka masuk ke bawah payung itu. ' + ex('母 は 大きい 傘 を 出します 。', '{母:Ibu} mengeluarkan {大きい:besar} {傘:payung}.'),
         'Payung kecil dikeluarkan oleh teman di cerita taman musim semi, bukan oleh ibu di pantai. ' + ex('小さい 傘 を 出します 。', 'Mengeluarkan {傘:payung} {小さい:kecil}.'),
         'Jus dingin diminum penutur, bukan dikeluarkan ibu. ' + ex('冷たい ジュース を 飲みます 。', 'Minum {冷たい:dingin} {ジュース:jus}.'),
         'Penutur justru lupa membawa topi; topi baru tidak ada dalam cerita. ' + ex('帽子 を 家 に 忘れました 。', '{帽子:Topi} tertinggal di {家:rumah}.')],
        'Dengarkan siapa pelakunya (母) dan benda sebelum を 出します.'))
    # 4 tersirat: perasaan lega (Cerita kucing)
    qs.append(mq(aud('l40s2') + 'Di akhir cerita anak itu berkata 「よかった」 (syukurlah). Mengapa ia lega?', ['Karena ia menemukan kucingnya di bawah tempat tidur', 'Karena ibu sudah selesai memasak', 'Karena hujan sudah berhenti', 'Karena ia membeli kucing baru'], 0,
        ['Benar (tersirat). Setelah mencari ke kamar, halaman, dapur, dan belakang kulkas, ia melihat ベッド の 下 dan そこ に 猫 が います. Alasan lega tidak diucapkan langsung. ' + ex('ベッド の 下 に 猫 が います 。', 'Di {下:bawah} {ベッド:tempat tidur} ada {猫:kucing}.'),
         'Ibu memang memasak di dapur, tetapi itu tidak ada hubungannya dengan rasa lega anak itu. ' + ex('お母さん は 台所 で 料理 を 作ります 。', 'Ibu membuat {料理:masakan} di {台所:dapur}.'),
         'Cuaca tidak disebut sama sekali dalam cerita ini. ' + ex('今日 は 雨 です 。', '{今日:Hari ini} {雨:hujan}.'),
         'Kucingnya bukan kucing baru; itu kucing keluarga yang tadi tidak terlihat. ' + ex('私 の 猫 が います 。', '{猫:Kucing} {私:ku} ada.')],
        'Soal tersirat: lihat apa yang terjadi tepat sebelum 「よかった」.'))
    # 5 tersurat: harga meja kecil (Dialog toko)
    qs.append(mq(aud('l40d3') + 'Berapa yen harga meja kecil yang ditanyakan pelanggan?', G('三千円', '五千円', '二千円', '八千円'), 0,
        ['Benar (tersurat). Pelanggan bertanya あの 小さい 机 は いくら です か, lalu penjual menjawab 三千円 (3.000 yen). ' + ex('小さい 机 は 三千円 です 。', '{小さい:Kecil} {机:meja} {三千円:3.000 yen}.'),
         '5.000 yen adalah harga meja pertama yang dianggap agak mahal (ちょっと 高い). ' + ex('この 机 は 五千円 です 。', '{机:Meja} ini {五千円:5.000 yen}.'),
         '2.000 yen tidak disebut; itu selisih harga kedua meja, bukan harga meja kecil. ' + ex('二千円 です 。', '{二千円:2.000 yen}.'),
         '8.000 yen adalah jumlah kedua harga (5.000 + 3.000), bukan harga satu meja.'],
        'Dua harga disebut berurutan: meja pertama dulu (五千円), lalu meja kecil (三千円).'))
    return dict(t='mcq', title='Listening: 5 soal baru dari audio kelas minggu ini (3 tersurat, 2 tersirat)',
                instr='Putar audio di tiap soal (audio sama dengan kelas aslinya; kerjakan pertanyaan yang tertulis di sini). Pembahasan muncul setelah menjawab. Transkrip lengkap ada di kelas aslinya (tautan di bawah audio).', qs=qs)


# =================== 2. READING
def reading():
    T = [
        ('日曜日 、 外 は 雨 です 。', '{日曜日:Hari Minggu}, di {外:luar} {雨:hujan}.'),
        ('けんた は 部屋 に います 。 窓 の 隣 に 机 が あります 。', '{けんた:Kenta} ada di {部屋:kamar}. Di {隣:sebelah} {窓:jendela} ada {机:meja}.'),
        ('机 の 上 に 本 と 時計 が あります 。', 'Di {上:atas} {机:meja} ada {本:buku} dan {時計:jam}.'),
        ('机 の 下 に 猫 が います 。 猫 は 白い です 。', 'Di {下:bawah} {机:meja} ada {猫:kucing}. {猫:Kucing} itu {白い:putih}.'),
        ('寒い です から 、 けんた は 外 へ 行きません 。', 'Karena {寒い:dingin}, {けんた:Kenta} tidak pergi ke {外:luar}.'),
        ('台所 で 熱い お茶 を 飲みます 。', 'Di {台所:dapur} ia minum {お茶:teh} {熱い:panas}.'),
        ('夕方 、 空 は 晴れ です 。', '{夕方:Sore hari}, {空:langit} {晴れ:cerah}.'),
        ('けんた と 猫 は 庭 へ 行きます 。', '{けんた:Kenta} dan {猫:kucing} pergi ke {庭:halaman}.'),
    ]
    h = ('<h3 lang="id">Bacaan: Hari hujan di rumah Kenta (JLPT N5)</h3><p class="instr" lang="id">Baca teks pendek ini (kata dan pola dari kelas Jepang minggu ini: cuaca dan musim, serta rumah dan kamar), lalu jawab 5 soal. Tombol Furigana dan Terjemahan di atas mengatur bantuan bacaan; romaji selalu tampil di bawah teks Jepang.</p>')
    for dsl, tr in T:
        s = S(dsl)
        h += '<div class="exl"><div class="zhq" lang="ja">%s</div><div class="gloss tr" lang="id">%s</div></div>' % (s.glyph(), trs(s, tr))
    qs = []
    qs.append(mq('Bagaimana cuaca pada hari Minggu itu (pagi sampai siang)?', ['Hujan', 'Bersalju', 'Cerah', 'Berawan'], 0,
        ['Benar (tersurat). Kalimat pertama: 日曜日 、 外 は 雨 です (hari Minggu, di luar hujan). ' + ex('今日 は 雨 です 。', '{今日:Hari ini} {雨:hujan}.'),
         'Salju (雪) tidak disebut dalam teks. ' + ex('冬 に 雪 が 降ります 。', 'Pada {冬:musim dingin}, {雪:salju} {降ります:turun}.'),
         'Cerah (晴れ) baru muncul pada sore hari, bukan sejak pagi. ' + ex('今日 は 晴れ です 。', '{今日:Hari ini} {晴れ:cerah}.'),
         'Berawan (曇り) tidak disebut dalam teks. ' + ex('明日 は 曇り です 。', '{明日:Besok} {曇り:berawan}.')],
        'Cari kata cuaca di kalimat pertama, lalu cek kalimat terakhir yang menyebut waktu lain (夕方).'))
    qs.append(mq('Di mana kucing berada?', G('机 の 下', '机 の 上', 'ベッド の 下', '庭 の 中'), 0,
        ['Benar (tersurat). 机 の 下 に 猫 が います: di bawah meja. ' + ex('机 の 下 に 猫 が います 。', 'Di {下:bawah} {机:meja} ada {猫:kucing}.'),
         'Di atas meja ada buku dan jam, bukan kucing. ' + ex('机 の 上 に 本 が あります 。', 'Di {上:atas} {机:meja} ada {本:buku}.'),
         'Tempat tidur tidak disebut dalam teks ini. ' + ex('ベッド の 下 に 本 が あります 。', 'Di bawah tempat tidur ada buku.'),
         'Halaman baru dikunjungi pada sore hari; pagi itu kucing berada di bawah meja. ' + ex('庭 に 犬 が います 。', 'Di {庭:halaman} ada {犬:anjing}.')],
        '上 = atas, 下 = bawah. Perhatikan kata benda sebelum の dan posisinya.'))
    qs.append(mq('Apa yang ada di atas meja?', G('本 と 時計', '猫 と 本', '時計 と テレビ', '電気 と いす'), 0,
        ['Benar (tersurat). 机 の 上 に 本 と 時計 が あります. と menghubungkan dua benda. ' + ex('机 の 上 に 本 と 時計 が あります 。', 'Di {上:atas} {机:meja} ada {本:buku} dan {時計:jam}.'),
         'Kucing ada di bawah meja, bukan di atas. ' + ex('猫 は 机 の 下 に います 。', '{猫:Kucing} ada di bawah {机:meja}.'),
         'Teks tidak menyebut televisi. ' + ex('テレビ は 部屋 に あります 。', '{テレビ:Televisi} ada di {部屋:kamar}.'),
         'Lampu dan kursi tidak disebut dalam teks. ' + ex('机 の 下 に いす が あります 。', 'Di bawah meja ada kursi.')],
        'Kata と memisahkan dua benda yang ada di tempat yang sama.'))
    qs.append(mq('Mengapa Kenta minum teh panas?', ['Karena cuaca dingin', 'Karena cuaca sangat panas', 'Karena ia baru bangun tidur', 'Karena kucing menyuruhnya'], 0,
        ['Benar (tersirat). Teks berkata 寒い です から 外 へ 行きません; Kenta di dalam rumah dan minum 熱い お茶. Penulis tidak menulis “karena dingin, ia minum teh”; kamu menyimpulkannya. ' + ex('寒い です から 、 熱い お茶 を 飲みます 。', 'Karena {寒い:dingin}, minum {お茶:teh} {熱い:panas}.'),
         'Cuaca tidak panas; teks berkata 寒い (dingin). ' + ex('夏 は 暑い です 。', '{夏:Musim panas} itu {暑い:panas}.'),
         'Bangun tidur tidak disebut dalam teks.',
         'Kucing tidak berbicara; teks tidak menyebut hal itu.'],
        'Soal tersirat: hubungkan kalimat tentang 寒い dengan kegiatan Kenta di dalam rumah.'))
    qs.append(mq('Mengapa Kenta dan kucing pergi ke halaman pada sore hari?', ['Karena langit sudah cerah', 'Karena halaman sempit', 'Karena hujan makin deras', 'Karena kucing sedang sakit'], 0,
        ['Benar (tersirat). Kalimat berurutan: 夕方 、 空 は 晴れ です, lalu けんた と 猫 は 庭 へ 行きます. Hubungan sebab-akibat tidak ditulis; kamu menyimpulkannya dari urutannya. ' + ex('晴れ です から 、 庭 へ 行きます 。', 'Karena {晴れ:cerah}, pergi ke {庭:halaman}.'),
         'Teks tidak berkata halaman sempit; kata sifat yang diajarkan untuk halaman adalah 広い (luas). ' + ex('庭 は とても 広い です 。', '{庭:Halaman} {とても:sangat} {広い:luas}.'),
         'Justru sebaliknya: pada sore hari hujan sudah berhenti dan cerah. ' + ex('雨 が 降ります 。', '{雨:Hujan} {降ります:turun}.'),
         'Teks tidak menyebut kucing sakit; ia hanya ikut pergi.'],
        'Soal tersirat: lihat kalimat tepat sebelum kalimat terakhir.'))
    return [dict(t='html', html=h), dict(t='mcq', title='Reading: 5 soal (3 tersurat, 2 tersirat)', instr='Jawab berdasarkan teks di atas.', qs=qs)]
