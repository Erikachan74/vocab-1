"""Review-21 (Evaluasi Fase 1, Jumat 1 Jan 2027), bagian 1 Listening dan 2 Reading. Soal BARU; audio disalin dari 8 kelas Listening Jepang Fase 1
(Listening 16, 20, 26, 30, 36, 40, 46, 50: 8 Des sampai 31 Des; semua suara Kokoro jf_alpha / jm_kumo)."""
from ja0101_lib import *

PG = {16: 'listening-16_selasa_8_12_2026', 20: 'listening-20_kamis_10_12_2026', 26: 'listening-26_selasa_15_12_2026', 30: 'listening-30_kamis_17_12_2026',
      36: 'listening-36_selasa_22_12_2026', 40: 'listening-40_kamis_24_12_2026', 46: 'listening-46_selasa_29_12_2026', 50: 'listening-50_kamis_31_12_2026'}
LA = {
    'l16s1': (16, 's1', 'Selasa 8 Des · Listening 16, Cerita 1 (makan siang di restoran)'),
    'l20s2': (20, 's2', 'Kamis 10 Des · Listening 20, Cerita 2 (bertanya jalan di pos polisi)'),
    'l26d2': (26, 'd2', 'Selasa 15 Des · Listening 26, Dialog 2 (di toko gitar)'),
    'l30s3': (30, 's3', 'Kamis 17 Des · Listening 30, Cerita 3 (dompet tertinggal di supermarket)'),
    'l36d3': (36, 'd3', 'Selasa 22 Des · Listening 36, Dialog 3 (di jalan musim dingin)'),
    'l40d2': (40, 'd2', 'Kamis 24 Des · Listening 40, Dialog 2 (mencari jam di rumah)'),
    'l46d3': (46, 'd3', 'Selasa 29 Des · Listening 46, Dialog 3 (di kereta)'),
    'l50s1': (50, 's1', 'Kamis 31 Des · Listening 50, Cerita 1 (malam tahun baru di rumah)'),
}


def aud(k):
    n, part, lab = LA[k]
    src = 'listening-%d/2026-12/audio/l%d-ja-%s.mp3' % (n, n, part)
    dst = 'r21-l%d-ja-%s.mp3' % (n, part)
    COPY.append((src, dst))
    page = '../../listening-%d/2026-12/%s.html' % (n, PG[n])
    return ('<span style="display:block;margin:0 0 10px"><b lang="id">%s</b><audio controls preload="metadata" src="audio/%s" style="display:block;width:100%%;margin:6px 0 2px"></audio>'
            '<a class="dl" href="audio/%s" download>Unduh mp3</a> · <a href="%s">transkrip di kelas aslinya</a></span>') % (lab, dst, dst, page)


# =================== 1. LISTENING (8 soal baru; 4 tersurat, 4 tersirat)
def listening():
    qs = []
    # 1 tersurat: harga ramen (Minggu 2, restoran)
    qs.append(mq(aud('l16s1') + 'Berapa harga ramen yang dimakan penutur?', G('七百円', '二百円', '百五十円', '三百五十円'), 0,
        ['Benar (tersurat). ラーメン は 七百円 です: ramen tujuh ratus yen. ' + ex('ラーメン は 七百円 です 。', '{ラーメン:Ramen} {七百円:700 yen}.'),
         '200 yen adalah harga teh, bukan ramen. ' + ex('お茶 は 二百円 です 。', '{お茶:Teh} {二百円:200 yen}.'),
         '150 yen adalah harga satu onigiri di cerita konbini (kelas yang sama), bukan harga ramen. ' + ex('おにぎり は 百五十円 です 。', '{おにぎり:Onigiri} {百五十円:150 yen}.'),
         '350 yen adalah harga kopi di cerita kafe, bukan di cerita restoran ini. ' + ex('コーヒー は 三百五十円 です 。', '{コーヒー:Kopi} {三百五十円:350 yen}.')],
        'Dengarkan nama makanan, lalu angka tepat sesudahnya (七百円 = nana-hyaku-en).'))
    # 2 tersurat: letak kantor pos (Minggu 2, bertanya jalan)
    qs.append(mq(aud('l20s2') + 'Di mana letak kantor pos menurut polisi?', G('銀行 の 隣', '駅 の 前', '交番 の 隣', '公園 の 前'), 0,
        ['Benar (tersurat). Polisi berkata 郵便局 は 銀行 の 隣 です: kantor pos ada di sebelah bank. ' + ex('郵便局 は 銀行 の 隣 です 。', '{郵便局:Kantor pos} ada di {隣:sebelah} {銀行:bank}.'),
         '駅 の 前 adalah letak pos polisi (交番), tempat penutur bertanya, bukan kantor pos. ' + ex('駅 の 前 に 交番 が あります 。', 'Di {前:depan} {駅:stasiun} ada {交番:pos polisi}.'),
         'Pos polisi ada di depan stasiun, bukan kantor pos; pos polisi tidak disebut sebagai penanda letak kantor pos. ' + ex('交番 は 駅 の 前 です 。', '{交番:Pos polisi} ada di {前:depan} {駅:stasiun}.'),
         'Taman tidak disebut dalam cerita ini. ' + ex('公園 の 前 に 店 が あります 。', 'Di {前:depan} {公園:taman} ada {店:toko}.')],
        'Dengarkan kata posisi sesudah の: 隣 (sebelah), 前 (depan), 後ろ (belakang).'))
    # 3 tersirat: tidak beli gitar (Minggu 3, toko gitar)
    qs.append(mq(aud('l26d2') + 'Apa yang kemungkinan terjadi setelah percakapan ini?', ['Pelanggan tidak membeli gitar hari ini', 'Pelanggan membeli gitar itu sekarang', 'Penjual memberi gitar gratis', 'Pelanggan membeli piano'], 0,
        ['Benar (tersirat). Pelanggan berkata ちょっと 高い です ね dan また 来ます (“agak mahal, aku datang lagi”): ia belum membeli dan pergi dulu. Ia tidak mengatakan “aku tidak beli”; kamu menyimpulkannya. ' + ex('ちょっと 高い です ね 。 また 来ます 。', 'Agak {高い:mahal}, ya. {また:Nanti} {来ます:datang lagi}.'),
         'Kalau ia membeli, ia akan berkata ギター を ください. Yang ia katakan justru また 来ます (nanti aku datang lagi). ' + ex('この ギター を ください 。', 'Tolong {ギター:gitar} ini.'),
         'Penjual tidak menawarkan gratis; ia hanya menyebut harga dan bilang gitarnya bagus.',
         'Piano tidak disebut sama sekali dalam dialog ini; dialog ada di toko gitar. ' + ex('ギター を 買います 。', 'Membeli {ギター:gitar}.')],
        'Soal tersirat: gabungkan penilaian harga (高い) dan kalimat perpisahan (また 来ます).'))
    # 4 tersirat: kenapa ibu bayar (Minggu 3, supermarket)
    qs.append(mq(aud('l30s3') + 'Mengapa di akhir cerita penutur berkata 「こんどは わすれません」 (lain kali tidak akan lupa)?', ['Karena dompetnya tertinggal di rumah sehingga ibu yang membayar', 'Karena ia kehilangan tasnya di jalan', 'Karena kasir salah menghitung uang', 'Karena ia ingin belanja sendirian'], 0,
        ['Benar (tersirat). Di kasir ia berkata さいふ が ありません, lalu さいふ は 家 に わすれました, dan ibu yang 払います. Rasa menyesalnya tidak diucapkan; kamu menyimpulkannya dari kejadian itu. ' + ex('さいふ は 家 に わすれました 。', '{さいふ:Dompet} {家:rumah} {わすれました:tertinggal}.'),
         'Yang tertinggal adalah dompet, bukan tas, dan tertinggal di rumah, bukan di jalan. ' + ex('さいふ が ありません 。', '{さいふ:Dompet} tidak ada.'),
         'Kasir tidak salah; masalahnya penutur tidak membawa dompet. Ibu mengeluarkan 二千円 untuk membayar.',
         'Penutur belanja bersama ibu; tidak ada kalimat tentang belanja sendirian.'],
        'Soal tersirat: hubungkan kalimat tentang dompet dengan kata terakhir penutur.'))
    # 5 tersirat: kenapa cepat pulang (Minggu 4, cuaca)
    qs.append(mq(aud('l36d3') + 'Mengapa pria itu berkata akan cepat pulang?', ['Karena sore nanti akan turun salju', 'Karena hari ini sangat panas', 'Karena ia sedang sakit', 'Karena keretanya sudah berangkat'], 0,
        ['Benar (tersirat). Perempuan berkata 夕方 から 雪 が 降ります, lalu pria berkata 早く 家 へ 帰ります. Kata “karena” tidak diucapkan; kamu menyimpulkannya. ' + ex('夕方 から 雪 が 降ります 。', 'Mulai {夕方:sore} {雪:salju} {降ります:turun}.'),
         'Cuaca yang disebut dingin (寒い), bukan panas. ' + ex('今日 は 寒い です 。', '{今日:Hari ini} {寒い:dingin}.'),
         'Tidak ada kalimat tentang sakit dalam dialog ini. Bandingkan dengan 頭 が 痛い です (kepalaku sakit) di kelas kesehatan. ' + ex('頭 が 痛い です 。', '{頭:Kepalaku} {痛い:sakit}.'),
         'Kereta tidak disebut dalam dialog ini; mereka sedang berjalan di jalan.'],
        'Soal tersirat: pria tidak berkata “karena salju”; cari informasi cuaca dari perempuan.'))
    # 6 tersurat: cari jam di bawah tempat tidur (Minggu 4, rumah)
    qs.append(mq(aud('l40d2') + 'Setelah meja dan TV, perempuan menyuruh mencari jam di mana?', G('ベッド の 下', '机 の 上', 'テレビ の 上', '台所'), 0,
        ['Benar (tersurat). Perempuan berkata ベッド の 下 を 見て ください (lihatlah di bawah tempat tidur). ' + ex('ベッド の 下 を 見て ください 。', 'Tolong lihat di {下:bawah} {ベッド:tempat tidur}.'),
         'Di atas meja sudah dicek: pria berkata ありません (tidak ada). ' + ex('机 の 上 に ありません 。', 'Di {上:atas} {机:meja} tidak ada.'),
         'Di atas TV juga sudah dicek dan tidak ada. ' + ex('テレビ の 上 に ありません 。', 'Di {上:atas} {テレビ:TV} tidak ada.'),
         'Dapur tidak disebut dalam dialog ini. ' + ex('台所 に 冷蔵庫 が あります 。', 'Di {台所:dapur} ada {冷蔵庫:kulkas}.')],
        'Perhatikan urutan: meja dicek, TV dicek, lalu perempuan menyarankan tempat ketiga.'))
    # 7 tersirat: kenapa disuruh duduk (Minggu 5, kereta)
    qs.append(mq(aud('l46d3') + 'Mengapa perempuan menyuruh pria itu duduk?', ['Karena pria itu tampak tidak sehat dan kepalanya sakit', 'Karena pria itu sudah lelah bekerja', 'Karena kereta akan berhenti', 'Karena pria itu ingin turun'], 0,
        ['Benar (tersirat). Perempuan bertanya 大丈夫 です か (baik-baik saja?) dan berkata あまり 元気 じゃ ありません ね; pria menjawab 頭 が 痛い です. Alasan menyuruh duduk tidak diucapkan; kamu menyimpulkannya. ' + ex('頭 が 痛い です 。', '{頭:Kepalaku} {痛い:sakit}.'),
         'Pekerjaan tidak disebut dalam dialog; yang disebut adalah sakit kepala.',
         'Tidak ada pengumuman kereta berhenti dalam dialog.',
         'Pria tidak menyebut ingin turun; ia justru berterima kasih atas tempat duduknya. ' + ex('ここ に 座って ください 。', 'Tolong duduk di {ここ:sini}.')],
        'Soal tersirat: gabungkan 元気 じゃ ありません (tampak tidak sehat) dan 頭 が 痛い です.'))
    # 8 tersurat: makan soba tahun baru (Minggu 5, akhir tahun)
    qs.append(mq(aud('l50s1') + 'Apa yang dimakan keluarga bersama-sama pada malam hari tanggal 31 Desember?', G('年越しそば', 'おせち', 'おもち', 'ラーメン'), 0,
        ['Benar (tersurat). 夜 、 家族 みんな で 年越しそば を 食べます: pada malam hari seluruh keluarga makan soba tahun baru. ' + ex('年越しそば を 食べます 。', 'Makan {年越しそば:soba tahun baru}.'),
         'おせち disebut hanya sebagai masakan yang dibuat ibu di dapur; yang dimakan bersama pada malam harinya adalah soba. ' + ex('母 は 台所 で おせち を 作ります 。', '{母:Ibu} membuat {おせち:osechi} di {台所:dapur}.'),
         'おもち muncul di cerita lain (di rumah nenek pada 2 Januari), bukan di cerita ini. ' + ex('おばあさん は おもち を 出します 。', '{おばあさん:Nenek} menghidangkan {おもち:mochi}.'),
         'ラーメン dimakan di cerita restoran (kelas Memesan Makanan), bukan di cerita ini. ' + ex('ラーメン を 食べます 。', 'Makan {ラーメン:ramen}.')],
        'Dengarkan sesudah 夜 : makanan yang dimakan ramai-ramai oleh 家族 みんな.'))
    return dict(t='mcq', title='Listening: 8 soal baru dari 8 kelas Listening Fase 1 (4 tersurat, 4 tersirat)',
                instr='Putar audio di tiap soal (audio sama dengan kelas aslinya, dari pekan 8 Des sampai 31 Des; kerjakan pertanyaan yang tertulis di sini). Pembahasan muncul setelah menjawab. Transkrip lengkap ada di kelas aslinya (tautan di bawah audio).', qs=qs)


# =================== 2. READING
def reading():
    T = [
        ('土曜日 、 ゆか は 友だち と 電車 で あさくさ へ 行きます 。', '{土曜日:Hari Sabtu}, {ゆか:Yuka} bersama {友だち:temannya} pergi ke {あさくさ:Asakusa} naik {電車:kereta}.'),
        ('駅 で 切符 を 買います 。 切符 は 二百六十円 です 。', 'Di {駅:stasiun} mereka membeli {切符:tiket}. {切符:Tiketnya} {二百六十円:260 yen}.'),
        ('ゆか は 写真 が 好き です から 、 写真 を 撮ります 。', 'Karena {ゆか:Yuka} {好き:suka} {写真:fotografi}, ia {撮ります:memotret}.'),
        ('十二時 に レストラン で カレー を 食べます 。 カレー は 七百円 です 。', 'Jam {十二時:dua belas} mereka makan {カレー:kari} di {レストラン:restoran}. {カレー:Kari} {七百円:700 yen}.'),
        ('午後 、 雨 が 降ります 。 ゆか は 傘 が ありません 。', '{午後:Siang hari} {雨:hujan} {降ります:turun}. {ゆか:Yuka} tidak punya {傘:payung}.'),
        ('店 で 小さい 傘 を 買います 。 傘 は 千円 です 。', 'Di {店:toko} ia membeli {傘:payung} {小さい:kecil}. {傘:Payungnya} {千円:1.000 yen}.'),
        ('少し 寒い です から 、 熱い お茶 を 飲みます 。', 'Karena {寒い:dingin} {少し:sedikit}, ia minum {お茶:teh} {熱い:panas}.'),
        ('夕方 、 電車 で 家 へ 帰ります 。 今日 は とても 楽しい です 。', '{夕方:Sore hari} ia pulang ke {家:rumah} naik {電車:kereta}. {今日:Hari ini} {楽しい:menyenangkan} sekali.'),
    ]
    h = ('<h3 lang="id">Bacaan: Hari Sabtu Yuka (JLPT N5)</h3><p class="instr" lang="id">Baca teks pendek ini (kata dan pola dari berbagai kelas Fase 1: kereta dan tiket, hobi, restoran, belanja, cuaca), lalu jawab 5 soal. Tombol Furigana dan Terjemahan di atas mengatur bantuan bacaan; romaji selalu tampil di bawah teks Jepang.</p>')
    for dsl, tr in T:
        s = S(dsl)
        h += '<div class="exl"><div class="zhq" lang="ja">%s</div><div class="gloss tr" lang="id">%s</div></div>' % (s.glyph(), trs(s, tr))
    qs = []
    qs.append(mq('Yuka dan temannya pergi ke Asakusa naik apa?', ['Kereta', 'Bus', 'Taksi', 'Jalan kaki'], 0,
        ['Benar (tersurat). Kalimat pertama: 友だち と 電車 で あさくさ へ 行きます. で menandai alat angkut. ' + ex('電車 で あさくさ へ 行きます 。', 'Pergi ke {あさくさ:Asakusa} naik {電車:kereta}.'),
         'Bus (バス) tidak disebut dalam teks. ' + ex('バス で 駅 へ 行きます 。', 'Pergi ke {駅:stasiun} naik {バス:bus}.'),
         'Taksi tidak disebut; mereka membeli 切符 (tiket kereta), bukan memanggil taksi. ' + ex('駅 で 切符 を 買います 。', 'Di {駅:stasiun} membeli {切符:tiket}.'),
         'Berjalan kaki memakai 歩いて; teks tidak memakainya. ' + ex('歩いて 駅 へ 行きます 。', 'Berjalan kaki ke {駅:stasiun}.')],
        'Cari partikel で sesudah kata benda: itu alat atau cara.'))
    qs.append(mq('Berapa harga kari di restoran?', G('七百円', '二百六十円', '千円', '三百円'), 0,
        ['Benar (tersurat). カレー は 七百円 です. ' + ex('カレー は 七百円 です 。', '{カレー:Kari} {七百円:700 yen}.'),
         '260 yen adalah harga tiket kereta, bukan kari. ' + ex('切符 は 二百六十円 です 。', '{切符:Tiket} {二百六十円:260 yen}.'),
         '1.000 yen adalah harga payung kecil. ' + ex('傘 は 千円 です 。', '{傘:Payung} {千円:1.000 yen}.'),
         '300 yen tidak disebut dalam teks. ' + ex('パン は 三百円 です 。', '{パン:Roti} {三百円:300 yen}.')],
        'Setiap harga ditulis tepat sesudah nama barangnya (は … 円 です).'))
    qs.append(mq('Apa yang dibeli Yuka di toko?', ['Payung kecil', 'Payung besar', 'Topi', 'Kue'], 0,
        ['Benar (tersurat). 店 で 小さい 傘 を 買います. ' + ex('小さい 傘 を 買います 。', 'Membeli {傘:payung} {小さい:kecil}.'),
         'Teks berkata 小さい (kecil), bukan 大きい (besar). ' + ex('大きい 傘 を 出します 。', 'Mengeluarkan {傘:payung} {大きい:besar}.'),
         'Topi tidak disebut dalam teks. ' + ex('帽子 を 買います 。', 'Membeli {帽子:topi}.'),
         'Kue tidak disebut; yang dimakan adalah kari dan yang diminum teh. ' + ex('ケーキ を ください 。', 'Tolong {ケーキ:kue}.')],
        'Perhatikan kata sifat sebelum 傘: 小さい (kecil).'))
    qs.append(mq('Mengapa Yuka membeli payung?', ['Karena siang hari hujan turun dan ia tidak punya payung', 'Karena cuaca sangat panas', 'Karena payung itu murah', 'Karena temannya meminta'], 0,
        ['Benar (tersirat). Teks berkata 午後 、 雨 が 降ります dan 傘 が ありません, lalu ia 傘 を 買います. Penulis tidak menulis “karena”; kamu menyimpulkannya dari urutannya. ' + ex('雨 です から 、 傘 を 買います 。', 'Karena {雨:hujan}, membeli {傘:payung}.'),
         'Cuaca tidak panas; teks menyebut hujan dan dingin. ' + ex('夏 は 暑い です 。', '{夏:Musim panas} itu {暑い:panas}.'),
         'Teks menyebut harga 千円 tetapi tidak berkata payung itu murah. ' + ex('この 傘 は 安い です 。', '{傘:Payung} ini {安い:murah}.'),
         'Teman tidak meminta apa pun dalam teks.'],
        'Soal tersirat: hubungkan kalimat cuaca dengan kalimat sesudahnya (apa yang Yuka tidak punya).'))
    qs.append(mq('Mengapa Yuka minum teh panas?', ['Karena badannya agak kedinginan', 'Karena ia haus sekali', 'Karena teh itu gratis', 'Karena ia sakit kepala'], 0,
        ['Benar (tersirat). Teks berkata 少し 寒い です から 、 熱い お茶 を 飲みます: karena agak dingin, ia minum teh panas. Kata から menyebutkan alasannya, sedangkan tubuhnya yang kedinginan harus kamu simpulkan. ' + ex('寒い です から 、 熱い お茶 を 飲みます 。', 'Karena {寒い:dingin}, minum {お茶:teh} {熱い:panas}.'),
         'Rasa haus tidak disebut dalam teks. ' + ex('水 を 飲みます 。', 'Minum {水:air}.'),
         'Harga teh tidak disebut dalam teks. ' + ex('お茶 は 二百円 です 。', '{お茶:Teh} {二百円:200 yen}.'),
         'Sakit kepala tidak disebut dalam teks. ' + ex('頭 が 痛い です 。', '{頭:Kepalaku} {痛い:sakit}.')],
        'Cari から: kalimat sebelum から adalah alasannya.'))
    return [dict(t='html', html=h), dict(t='mcq', title='Reading: 5 soal (3 tersurat, 2 tersirat)', instr='Jawab berdasarkan teks di atas.', qs=qs)]
