"""Evaluasi Minggu 20 Des 2026: Jepang JLPT N5 (review-14). Halaman data-shell + highlight per kata + romaji selalu di bawah.
Materi: kelas Jepang Selasa 15 Des (Listening 26, Vocab 25 hobi dan waktu luang, Grammar+Writing 25) dan Kamis 17 Des (Listening 30, Vocab 29 belanja, Grammar+Writing 29).
Jalankan: python3 ja1220_review.py -> review-14/2026-12/review-14_minggu_20_12_2026.html (+ salin mp3 Listening ke audio/; audio Pelafalan dari ja1220_audio.py)."""
import sys, os, random, shutil, re, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ja1220_lib import *
import ja1213_review as R13
import zhlib
from zhlib import shell_data_page
from jalib8 import JA8_CSS
from jaann import ANN_JS, ANN_CSS
import shell_patch
import ja1210_gw as GW19

ROOT = '/home/claude/vocab-1'
OUTD = ROOT + '/review-14/2026-12'
OUT = OUTD + '/review-14_minggu_20_12_2026.html'
random.seed(20261220)


def shuf(opts, ans, why):
    perm = list(range(len(opts))); random.shuffle(perm)
    return [opts[i] for i in perm], perm.index(ans), [why[i] for i in perm]


def mq(q, opts, ans, why, tip, shuffle=True):
    if shuffle: opts, ans, why = shuf(opts, ans, why)
    return dict(q=q, opts=opts, ans=ans, why=why, tip=tip)


# ---------- audio Listening dipakai ulang (disalin)
P26 = '../../listening-26/2026-12/listening-26_selasa_15_12_2026.html'
P30 = '../../listening-30/2026-12/listening-30_kamis_17_12_2026.html'
LA = {
    'l26s1': ('Selasa 15 Des · Listening 26, Cerita 1 (hari Minggu di taman)', 'listening-26/2026-12/audio/l26-ja-s1.mp3', P26),
    'l26s2': ('Selasa 15 Des · Listening 26, Cerita 2 (gitar dan seorang teman)', 'listening-26/2026-12/audio/l26-ja-s2.mp3', P26),
    'l26d1': ('Selasa 15 Des · Listening 26, Dialog 1 (mengajak nonton film)', 'listening-26/2026-12/audio/l26-ja-d1.mp3', P26),
    'l30s1': ('Kamis 17 Des · Listening 30, Cerita 1 (makan siang di konbini)', 'listening-30/2026-12/audio/l30-ja-s1.mp3', P30),
    'l30s3': ('Kamis 17 Des · Listening 30, Cerita 3 (dompet tertinggal di supermarket)', 'listening-30/2026-12/audio/l30-ja-s3.mp3', P30),
}
COPY = R13.COPY = []


def aud(k):
    lab, src, page = LA[k]
    dst = 'r14-%s' % os.path.basename(src)
    COPY.append((src, dst))
    return ('<span style="display:block;margin:0 0 10px"><b lang="id">%s</b><audio controls preload="metadata" src="audio/%s" style="display:block;width:100%%;margin:6px 0 2px"></audio>'
            '<a class="dl" href="audio/%s" download>Unduh mp3</a> · <a href="%s">transkrip di kelas aslinya</a></span>') % (lab, dst, dst, page)


# =================== 1. LISTENING (5 soal baru; 3 tersurat, 2 tersirat)
def listening():
    qs = []
    # 1 tersurat: uang kembalian (Kamis, konbini)
    qs.append(mq(aud('l30s1') + 'Berapa uang kembalian (おつり) yang diterima penutur?', G('四百三十円', '五百七十円', '五百円', '四百七十円'), 1,
        ['430 yen adalah total belanja (全部 で 四百三十円), bukan kembalian. ' + ex('全部 で 四百三十円 です 。', '{全部:Semuanya} {四百三十円:430 yen}.'),
         'Benar (tersurat). Penutur menyerahkan 1.000 yen, lalu penjaga toko berkata おつり は 五百七十円 です (kembalian 570 yen). ' + ex('おつり は 五百七十円 です 。', '{おつり:Kembalian} {五百七十円:570 yen}.'),
         '500 yen adalah harga bento (弁当 は 五百円) yang tidak dibeli penutur. ' + ex('弁当 は 五百円 です 。', '{弁当:Bento} {五百円:500 yen}.'),
         '470 yen tidak disebut; itu salah hitung (1.000 − 530). Hitungan yang benar 1.000 − 430 = 570.'],
        'Dengarkan kata おつり lalu catat angkanya. Cek: uang yang diserahkan dikurangi total belanja.'))
    # 2 tersurat: perasaan (Selasa, gitar)
    qs.append(mq(aud('l26s2') + 'Penutur menyebut waktu bersama Kenta sebagai waktu yang seperti apa?',
        ['Sangat menyenangkan', 'Agak membosankan', 'Terlalu sibuk', 'Sangat mahal'], 0,
        ['Benar (tersurat). Penutur berkata とても 楽しい 時間 でした (itu waktu yang sangat menyenangkan). ' + ex('とても 楽しい 時間 でした 。', 'Itu {時間:waktu} yang sangat {楽しい:menyenangkan}.'),
         'Penutur tidak menyebut bosan; ia justru menyebut 楽しい (menyenangkan). ' + ex('音楽 は 楽しい です 。', '{音楽:Musik} itu {楽しい:menyenangkan}.'),
         'Cerita tidak membicarakan kesibukan penutur.',
         'Mahal (高い) tidak disebut dalam cerita ini; kata itu muncul di cerita belanja. ' + ex('この 服 は 高い です 。', '{服:Pakaian} ini {高い:mahal}.')],
        'Perhatikan kalimat terakhir sebelum rencana konser bulan depan.'))
    # 3 tersurat: jam bertemu (Dialog film)
    qs.append(mq(aud('l26d1') + 'Mereka berjanji bertemu jam berapa?', G('一時', '二時', '三時', '四時'), 1,
        ['Jam satu tidak disebut dalam dialog. ' + ex('一時 に 会いましょう 。', 'Ayo bertemu jam {一時:satu}.'),
         'Benar (tersurat). Teman berkata 二時 に 映画館 の 前 で 会いましょう (ayo bertemu jam dua di depan bioskop). ' + ex('二時 に 会いましょう 。', 'Ayo bertemu jam {二時:dua}.'),
         'Jam tiga tidak disebut dalam dialog. ' + ex('三時 に 会いましょう 。', 'Ayo bertemu jam {三時:tiga}.'),
         'Jam empat tidak disebut dalam dialog. ' + ex('四時 に 会いましょう 。', 'Ayo bertemu jam {四時:empat}.')],
        'Dengarkan angka sebelum 時 (じ): に-じ.'))
    # 4 tersirat: kembalian ibu (hitung)
    qs.append(mq(aud('l30s3') + 'Daging 800 yen dan sayuran 300 yen. Ibu membayar dengan 2.000 yen. Berapa kembalian yang diterima ibu?', G('八百円', '九百円', '千百円', '七百円'), 1,
        ['800 yen adalah harga daging saja; kembalian harus dihitung dari total. ' + ex('肉 は 八百円 です 。', '{肉:Daging} {八百円:800 yen}.'),
         'Benar (tersirat). Total 800 + 300 = 1.100 yen; kembalian 2.000 − 1.100 = 900 yen (九百円). Angka 900 tidak disebut di audio; kamu menghitungnya. ' + ex('九百円 です 。', '{九百円:900 yen}.'),
         '1.100 yen adalah total belanja, bukan kembalian. ' + ex('全部 で 千百円 です 。', '{全部:Semuanya} {千百円:1.100 yen}.'),
         '700 yen salah hitung: 2.000 − 1.100 = 900, bukan 700.'],
        'Dua langkah: jumlahkan harga dulu (800 + 300), lalu kurangkan dari 2.000.'))
    # 5 tersirat: selisih waktu (hitung)
    qs.append(mq(aud('l26s1') + 'Yuka datang jam 9 dan mereka minum kopi jam 11. Berapa jam selang antara kedatangan Yuka dan minum kopi?',
        ['1 jam', '2 jam', '3 jam', '30 menit'], 1,
        ['Satu jam salah: jam 9 sampai jam 11 adalah dua jam. ' + ex('九時 に 来ます 。', 'Datang jam {九時:9}.'),
         'Benar (tersirat). Yuka datang 九時 (jam 9) dan minum kopi 十一時 (jam 11): 11 − 9 = 2 jam. Lama “2 jam” tidak diucapkan; kamu menghitungnya. ' + ex('十一時 に コーヒー を 飲みます 。', 'Jam {十一時:11} minum {コーヒー:kopi}.'),
         'Tiga jam salah; selisihnya hanya 2 jam.',
         '30 menit tidak disebut; selang waktunya lebih lama.'],
        'Catat dua jam yang disebut (九時 dan 十一時), lalu kurangkan.'))
    return dict(t='mcq', title='Listening: 5 soal baru dari audio kelas minggu ini (3 tersurat, 2 tersirat)',
                instr='Putar audio di tiap soal (audio sama dengan kelas aslinya; kerjakan pertanyaan yang tertulis di sini). Pembahasan muncul setelah menjawab. Transkrip lengkap ada di kelas aslinya (tautan di bawah audio).', qs=qs)


# =================== 2. READING
def reading():
    T = [
        ('日曜日 、 ゆか さん は 友だち と 買い物 を します 。', '{日曜日:Hari Minggu}, Yuka {買い物:berbelanja} bersama {友だち:temannya}.'),
        ('ゆか さん は 新しい 靴 が 欲しい です 。', 'Yuka {欲しい:ingin} {靴:sepatu} {新しい:baru}.'),
        ('店 で 、 この 靴 は 三千円 です 。 あの 靴 は 二千円 です 。', 'Di {店:toko}, sepatu {この:ini} {三千円:3.000 yen}. Sepatu {あの:itu} {二千円:2.000 yen}.'),
        ('あの 靴 は 安い です が 、 ちょっと 小さい です 。', 'Sepatu {あの:itu} {安い:murah}, tetapi {ちょっと:agak} {小さい:kecil}.'),
        ('ゆか さん は この 靴 を 買います 。', 'Yuka {買います:membeli} sepatu {この:ini}.'),
        ('そして 、 二人 は 公園 へ 行きます 。', '{そして:Lalu}, {二人:mereka berdua} pergi ke {公園:taman}.'),
        ('友だち は ギター を 弾きます 。 ゆか さん は 歌 を 歌います 。', '{友だち:Temannya} {弾きます:memainkan} {ギター:gitar}. Yuka {歌います:bernyanyi}.'),
    ]
    h = ('<h3 lang="id">Bacaan: Hari Minggu Yuka (JLPT N5)</h3><p class="instr" lang="id">Baca teks pendek ini (kata dan pola dari kelas Jepang minggu ini; 公園 dan ギター dari kelas hobi, 靴 dan 欲しい dari kelas belanja), lalu jawab 5 soal. Tombol Furigana dan Terjemahan di atas mengatur bantuan bacaan; romaji selalu tampil di bawah teks Jepang.</p>')
    for dsl, tr in T:
        s = S(dsl)
        h += '<div class="exl"><div class="zhq" lang="ja">%s</div><div class="gloss tr" lang="id">%s</div></div>' % (s.glyph(), trs(s, tr))
    qs = []
    qs.append(mq('Yuka ingin apa?', G('新しい 靴', '新しい 服', '新しい 財布', '新しい シャツ'), 0,
        ['Benar (tersurat). Teks: 新しい 靴 が 欲しい です (ingin sepatu baru). ' + ex('新しい 靴 が 欲しい です 。', 'Ingin {靴:sepatu} {新しい:baru}.'),
         '服 (pakaian) tidak disebut dalam teks ini. ' + ex('新しい 服 を 買います 。', 'Membeli {服:pakaian} {新しい:baru}.'),
         '財布 (dompet) tidak disebut dalam teks ini. ' + ex('財布 は 家 に あります 。', '{財布:Dompet} ada di rumah.'),
         'シャツ (kemeja) tidak disebut dalam teks ini. ' + ex('この シャツ は 小さい です 。', '{シャツ:Kemeja} ini {小さい:kecil}.')],
        'Cari benda sebelum が 欲しい です pada kalimat kedua.'))
    qs.append(mq('Apa yang dilakukan teman Yuka di taman?', ['Memainkan gitar', 'Berenang', 'Berlari', 'Membaca buku'], 0,
        ['Benar (tersurat). Teks terakhir: 友だち は ギター を 弾きます (temannya memainkan gitar). ' + ex('友だち は ギター を 弾きます 。', '{友だち:Temannya} {弾きます:memainkan} {ギター:gitar}.'),
         'Berenang (泳ぎます) tidak disebut dalam teks ini. ' + ex('プール で 泳ぎます 。', 'Berenang di kolam renang.'),
         'Berlari (走ります) tidak disebut dalam teks ini. ' + ex('公園 で 走ります 。', '{走ります:Berlari} di {公園:taman}.'),
         'Membaca buku (読みます) tidak disebut dalam teks ini. ' + ex('本 を 読みます 。', '{読みます:Membaca} {本:buku}.')],
        'Cari kalimat terakhir; perhatikan siapa sebelum は (友だち atau ゆか).'))
    qs.append(mq('Bagaimana sepatu yang harganya 2.000 yen?', ['Murah, tetapi agak kecil', 'Mahal, tetapi bagus', 'Murah dan besar', 'Mahal dan kecil'], 0,
        ['Benar (tersurat). Teks: あの 靴 は 安い です が 、 ちょっと 小さい です. ' + ex('この 靴 は 安い です が 、 小さい です 。', '{靴:Sepatu} ini {安い:murah} tetapi {小さい:kecil}.'),
         'Sepatu 2.000 yen disebut 安い (murah), bukan mahal.',
         'Sepatu itu agak kecil (小さい), bukan besar. ' + ex('この 靴 は 大きい です 。', '{靴:Sepatu} ini {大きい:besar}.'),
         'Salah dua sifat: sepatu 2.000 yen murah, bukan mahal.'],
        'Perhatikan です が: dua sifat yang berlawanan di kalimat yang sama.'))
    qs.append(mq('Mengapa Yuka membeli sepatu yang lebih mahal?', ['Karena sepatu yang murah agak kecil', 'Karena temannya menyuruh', 'Karena ia tidak punya uang', 'Karena sepatu mahal berwarna merah'], 0,
        ['Benar (tersirat). Teks tidak menulis alasannya; kamu menyimpulkan: sepatu murah ちょっと 小さい, lalu Yuka membeli この 靴 (3.000 yen). ' + ex('ゆか さん は この 靴 を 買います 。', 'Yuka {買います:membeli} sepatu {この:ini}.'),
         'Teks tidak menyebut temannya menyuruh apa pun.',
         'Teks tidak berkata Yuka tidak punya uang; ia justru membeli sepatu yang lebih mahal.',
         'Warna sepatu tidak disebut dalam teks ini. ' + ex('どんな 色 が 好き です か 。', 'Kamu suka {色:warna} apa?')],
        'Soal tersirat: hubungkan kalimat tentang sepatu murah (小さい) dengan keputusan membeli.'))
    qs.append(mq('Berapa selisih harga kedua sepatu itu?', G('千円', '二千円', '五百円', '三千円'), 0,
        ['Benar (tersirat). 3.000 − 2.000 = 1.000 yen (千円). Selisih tidak ditulis di teks; kamu menghitungnya. ' + ex('三千円 と 二千円 です 。', '{三千円:3.000 yen} dan {二千円:2.000 yen}.'),
         '2.000 yen adalah harga salah satu sepatu, bukan selisih. ' + ex('二千円 です 。', '{二千円:2.000 yen}.'),
         '500 yen tidak ada dasarnya; selisih 3.000 dan 2.000 adalah 1.000.',
         '3.000 yen adalah harga sepatu yang dibeli, bukan selisihnya. ' + ex('三千円 です 。', '{三千円:3.000 yen}.')],
        'Kurangi dua harga yang disebut: 三千円 − 二千円.'))
    return [dict(t='html', html=h), dict(t='mcq', title='Reading: 5 soal (3 tersurat, 2 tersirat)', instr='Jawab berdasarkan teks di atas.', qs=qs)]


# =================== 3. VOCAB
def vocab():
    qs = []
    qs.append(mq('Apa arti ' + one('財布') + '?', ['dompet', 'uang', 'kantong', 'sepatu'], 0,
        ['Benar. 財布 (さいふ saifu) = dompet. ' + ex('財布 は 家 に あります 。', '{財布:Dompet} ada di rumah.'),
         '“Uang” adalah お金 (おかね okane). ' + ex('お金 が ありません 。', '{お金:Uang} tidak ada.'),
         '“Kantong” adalah 袋 (ふくろ fukuro). ' + ex('袋 を ください 。', '{袋:Kantong}, {ください:tolong}.'),
         '“Sepatu” adalah 靴 (くつ kutsu). ' + ex('この 靴 は 安い です 。', '{靴:Sepatu} ini {安い:murah}.')],
        '財布 saifu = dompet; お金 okane = uang. Keduanya sering dipakai berdekatan.'))
    qs.append(mq('Apa arti ' + one('毎週') + '?', ['setiap minggu', 'setiap hari', 'minggu lalu', 'minggu depan'], 0,
        ['Benar. 毎週 (まいしゅう maishuu) = setiap minggu. ' + ex('毎週 公園 で 走ります 。', '{毎週:Setiap minggu} aku {走ります:berlari} di {公園:taman}.'),
         '“Setiap hari” adalah 毎日 (まいにち). ' + ex('毎日 本 を 読みます 。', '{毎日:Setiap hari} aku {読みます:membaca} {本:buku}.'),
         '“Minggu lalu” adalah 先週 (せんしゅう). ' + ex('先週 映画 を 見ました 。', '{先週:Minggu lalu} aku menonton {映画:film}.'),
         '“Minggu depan” adalah 来週 (らいしゅう). ' + ex('来週 映画 を 見ます 。', '{来週:Minggu depan} aku menonton {映画:film}.')],
        '毎 = setiap; 週 = minggu. 毎日 setiap hari, 毎週 setiap minggu.'))
    qs.append(mq('Lawan kata ' + one('安い') + ' (murah) adalah …', G('高い', '新しい', '小さい', '好き'), 0,
        ['Benar. 高い (たかい) = mahal. ' + ex('この 服 は 高い です 。', '{服:Pakaian} ini {高い:mahal}.'),
         '新しい (あたらしい) = baru, bukan lawan murah. ' + ex('新しい 服 を 買います 。', 'Membeli {服:pakaian} {新しい:baru}.'),
         '小さい (ちいさい) = kecil. ' + ex('この シャツ は 小さい です 。', '{シャツ:Kemeja} ini {小さい:kecil}.'),
         '好き (すき) = suka, kata sifat な. ' + ex('私 は 歌 が 好き です 。', '{私:Aku} {好き:suka} {歌:lagu}.')],
        '安い yasui (murah) lawan 高い takai (mahal). 高い juga berarti “tinggi”.'))
    qs.append(mq('Lawan kata ' + one('上手') + ' (pandai) adalah …', G('下手', '好き', '安い', '楽しい'), 0,
        ['Benar. 下手 (へた) = kurang pandai. ' + ex('私 は 料理 が 下手 です 。', '{私:Aku} {下手:kurang pandai} {料理:memasak}.'),
         '好き = suka, bukan lawan pandai. ' + ex('私 は 映画 が 好き です 。', '{私:Aku} {好き:suka} {映画:film}.'),
         '安い = murah, kata sifat い. ' + ex('この 靴 は 安い です 。', '{靴:Sepatu} ini {安い:murah}.'),
         '楽しい = menyenangkan. ' + ex('音楽 は 楽しい です 。', '{音楽:Musik} itu {楽しい:menyenangkan}.')],
        '上手 jouzu dan 下手 heta: bacaannya tidak teratur, hafalkan sebagai pasangan.'))
    qs.append(mq('Mana yang BUKAN kata kerja kegiatan hobi?', G('走ります', '泳ぎます', '弾きます', '靴'), 3,
        ['走ります (berlari) adalah kata kerja hobi. ' + ex('公園 で 走ります 。', '{走ります:Berlari} di {公園:taman}.'),
         '泳ぎます (berenang) adalah kata kerja hobi. ' + ex('プール で 泳ぎます 。', 'Berenang di kolam renang.'),
         '弾きます (memainkan) adalah kata kerja hobi. ' + ex('ギター を 弾きます 。', '{弾きます:Memainkan} {ギター:gitar}.'),
         'Benar. 靴 (くつ) = sepatu, kata benda. ' + ex('この 靴 は 高い です 。', '{靴:Sepatu} ini {高い:mahal}.')],
        'Kata kerja bentuk ます berakhir ます; 靴 kata benda.'))
    qs.append(mq('Mana kalimat yang SALAH (kata kerja tidak cocok dengan bendanya)?', G('ギター を 弾きます 。', '本 を 読みます 。', '歌 を 歌います 。', '映画 を 読みます 。'), 3,
        ['Benar dan wajar: gitar dimainkan (弾きます). ' + ex('ギター を 弾きます 。', '{ギター:Gitar} {弾きます:dimainkan}.'),
         'Benar dan wajar: buku dibaca. ' + ex('本 を 読みます 。', '{本:Buku} {読みます:dibaca}.'),
         'Benar dan wajar: lagu dinyanyikan. ' + ex('歌 を 歌います 。', '{歌:Lagu} {歌います:dinyanyikan}.'),
         'Salah (jawaban). Film ditonton, bukan dibaca. Yang benar: 映画 を 見ます. ' + ex('映画 を 見ます 。', '{映画:Film} {見ます:ditonton}.')],
        '読みます = membaca (teks); 見ます = melihat/menonton.'))
    qs.append(mq('Bacaan ' + one('靴') + ' yang benar:', ['くつ (kutsu)', 'くち (kuchi)', 'くるま (kuruma)', 'くさ (kusa)'], 0,
        ['Benar. 靴 dibaca くつ (kutsu) = sepatu. ' + ex('この 靴 は 安い です 。', '{靴:Sepatu} ini {安い:murah}.'),
         'くち (kuchi) = mulut (口), bukan sepatu.',
         'くるま (kuruma) = mobil (車), bukan sepatu.',
         'くさ (kusa) = rumput (草), bukan sepatu.'],
        'つ dibaca tsu: ku-tsu. Awalan ku- sama dengan beberapa kata lain, jadi hafalkan keseluruhannya.'))
    qs.append(mq('Apa arti ' + one('欲しい') + '?', ['ingin (punya benda)', 'suka', 'membeli', 'mahal'], 0,
        ['Benar. 欲しい (ほしい) = ingin punya benda; benda ditandai が. ' + ex('新しい 靴 が 欲しい です 。', 'Ingin {靴:sepatu} {新しい:baru}.'),
         '“Suka” adalah 好き (すき). ' + ex('私 は 映画 が 好き です 。', '{私:Aku} {好き:suka} {映画:film}.'),
         '“Membeli” adalah 買います (かいます). ' + ex('おにぎり を 買います 。', '{買います:Membeli} {おにぎり:onigiri}.'),
         '“Mahal” adalah 高い (たかい). ' + ex('この 服 は 高い です 。', '{服:Pakaian} ini {高い:mahal}.')],
        '欲しい = ingin punya (benda). Jangan tertukar dengan 買います (membeli).'))
    qs.append(mq('Mana kalimat yang tepat untuk “Hari Minggu aku berbelanja”?', G('日曜日 に 買い物 を します 。', '日曜日 に 買い物 を 買います 。', '日曜日 に 買い物 を 飲みます 。', '日曜日 に 買い物 を 見ます 。'), 0,
        ['Benar. 買い物 (belanja, kata benda) + を + します = berbelanja. ' + ex('日曜日 に 買い物 を します 。', '{日曜日:Hari Minggu} aku {買い物:berbelanja}.'),
         '買います sudah berarti “membeli”; kegiatan 買い物 memakai します. ' + ex('パン を 買います 。', '{パン:Roti} {買います:dibeli}.'),
         '飲みます = minum, tidak cocok dengan belanja. ' + ex('コーヒー を 飲みます 。', '{コーヒー:Kopi} {飲みます:diminum}.'),
         '見ます = melihat/menonton, tidak cocok dengan 買い物. ' + ex('映画 を 見ます 。', '{映画:Film} {見ます:ditonton}.')],
        '買い物 を します (berbelanja) vs 〜を 買います (membeli sesuatu).'))
    qs.append(mq('Apa arti ' + one('全部') + '?', ['semuanya', 'sedikit', 'sebuah', 'sebelah'], 0,
        ['Benar. 全部 (ぜんぶ) = semuanya. 全部 で = total keseluruhan. ' + ex('全部 で 三百円 です 。', '{全部:Semuanya} 300 yen.'),
         '“Sedikit” adalah ちょっと atau すこし. ' + ex('ちょっと 高い です 。', '{ちょっと:Sedikit} {高い:mahal}.'),
         '“Sebuah” adalah ひとつ (satu buah). ' + ex('パン を ひとつ ください 。', '{パン:Roti} {ひとつ:satu}, {ください:tolong}.'),
         '“Sebelah” adalah 隣 (となり), kata benda posisi.'],
        '全部で = total. Sering didengar di kasir: 全部で 〜円 です.'))
    mcq = dict(t='mcq', title='Pilihan ganda: kosakata hobi dan belanja', instr='Pilih satu jawaban. Pembahasan muncul setelah menjawab.', qs=qs)
    fills = []

    def fl(dsl, hint, ans, show, e, tip=None):
        d = dict(q=S(dsl).glyph(), ans=ans, show=show, e=e, hint=hint)
        if tip: d['tip'] = tip
        fills.append(d)
    fl('私 は ___|＿ が 好き です 。', 'musik; kana, romaji, atau kanji', ['おんがく', 'ongaku', '音楽'], 'おんがく ongaku (音楽)', '“Musik” = ' + hw('音楽') + '. ' + ex('音楽 が 好き です 。', '{音楽:Musik} {好き:suka}.'), '音楽 = musik; ん sebelum g terdengar seperti “ng”.')
    fl('この 靴 は ___|＿ です 。', 'murah; kana, romaji, atau kanji', ['やすい', 'yasui', '安い'], 'やすい yasui (安い)', '“Murah” = ' + hw('安い') + '. ' + ex('この 靴 は 安い です 。', '{靴:Sepatu} ini {安い:murah}.'), '安い murah; 高い mahal.')
    fl('コンビニ で おにぎり を ___|＿ 。', 'membeli; kana, romaji, atau kanji', ['かいます', 'kaimasu', '買います'], 'かいます kaimasu (買います)', '“Membeli” = ' + hw('買います') + '. ' + ex('コンビニ で おにぎり を 買います 。', '{買います:Membeli} {おにぎり:onigiri} di konbini.'), '買います: ka-i-ma-su.')
    fl('毎週 公園 で ___|＿ 。', 'berlari; kana, romaji, atau kanji', ['はしります', 'hashirimasu', '走ります'], 'はしります hashirimasu (走ります)', '“Berlari” = ' + hw('走ります') + '. ' + ex('毎週 公園 で 走ります 。', '{毎週:Setiap minggu} {走ります:berlari} di {公園:taman}.'), 'Tempat kegiatan + で.')
    fl('___|＿ を ください 。', 'kantong; kana, romaji, atau kanji', ['ふくろ', 'fukuro', '袋'], 'ふくろ fukuro (袋)', '“Kantong” = ' + hw('袋') + '. ' + ex('袋 を ください 。', '{袋:Kantong}, {ください:tolong}.'), '袋 (tambahan, di luar daftar N5 inti).')
    return [mcq, dict(t='fill', title='Isian: kosakata', instr='Ketik kana, romaji, atau kanji, lalu Periksa.', qs=fills)]


# =================== 4. PELAFALAN
def pron():
    rows = [
        ('Vokal panjang (りょう, こう, えい)', ['料理', '公園', '映画'],
         'Vokal panjang = dua ketukan penuh: ryo-o-ri, ko-o-e-n, e-e-ga (えい dibaca “ee”). Dipendekkan = kata berbeda atau terdengar salah.', 'r14-ja-fitur1.mp3'),
        ('Bunyi kecil ゃ ゅ ょ (しゃ, りょ, じょ)', ['写真', '料理', '上手'],
         'しゃ, りょ, じょ = satu ketukan tiap bunyi. Jangan dipecah: sha-shin, bukan shi-ya-shin; jo-o-zu, bukan ji-yo-zu.', 'r14-ja-fitur2.mp3'),
        ('Bunyi ん (ぜんぶ, おんがく, せん)', ['全部', '音楽', '千'],
         'ん ketukan sendiri. Sebelum b/p/m terdengar “m” (zem-bu), sebelum k/g terdengar “ng” (on-gaku), di akhir kata seperti “n” (sen).', 'r14-ja-fitur3.mp3'),
        ('Ratusan berubah bunyi (さんびゃく, ろっぴゃく, はっぴゃく)', ['三百', '六百', '八百'],
         '三百 = sanbyaku (b), 六百 = roppyaku (っぴゃ), 八百 = happyaku. Bunyi 百 berubah mengikuti angka di depannya; hafalkan sebagai satu unit.', 'r14-ja-fitur4.mp3'),
        ('Akhiran しい (あたらしい, ほしい, たのしい)', ['新しい', '欲しい', '楽しい'],
         'しい = shi + i (dua ketukan), jangan dipendekkan menjadi “shi”: a-ta-ra-shi-i, ho-shi-i, ta-no-shi-i.', 'r14-ja-fitur5.mp3'),
    ]
    h = ('<h3 lang="id">Bunyi dan tekanan yang perlu dijaga</h3><p class="instr" lang="id">Tiap baris punya audio contoh cara ngomongnya: dengarkan, lalu tirukan saat jeda. (Pitch accent belum diuji di evaluasi ini.)</p>'
         '<style>@media(max-width:600px){.tw table.pt{min-width:0}.pt thead{display:none}.pt tr{display:block;padding:8px 0;border-top:1px solid var(--line)}.pt td{display:block;padding:3px 12px;min-width:0!important;white-space:normal!important}.pt td.w{font-size:1.05rem}}</style>'
         '<div class="tw"><table class="pt"><thead><tr><th>Fitur</th><th>Contoh</th><th>Catatan</th><th>Dengar</th></tr></thead><tbody>')
    for ft, exs, note, f in rows:
        h += '<tr><td class="w">%s</td><td><span class="gph">%s</span></td><td class="mn">%s</td><td style="min-width:14rem">%s</td></tr>' % (ft, '<br>'.join(one(e) for e in exs), note, R13.audio_html(f))
    s6 = ['私 は 映画 を 見ます 。', '店 へ 行きます 。', 'この 靴 は いくら です か 。']
    h += '<tr><td class="w">Partikel は, へ, を dibaca wa, e, o</td><td><span class="gph">%s</span></td><td class="mn">は, へ, を sebagai partikel dibaca wa, e, o (watashi wa eiga o mimasu, mise e ikimasu). Di dalam kata, は tetap ha dan へ tetap he.</td><td style="min-width:14rem">%s</td></tr>' % ('<br>'.join(S(x).glyph() for x in s6), R13.audio_html('r14-ja-fitur6.mp3'))
    h += '</tbody></table></div>'
    tabel = dict(t='html', html=h)

    def item(w, m, rds, n, a):
        return dict(w=w, m=m, rd=rds, n=n, a=a)
    rd = R13.rd
    p1 = dict(t='pron', title='Dengar lalu tirukan: 8 kata minggu ini', instr='Setiap audio: kata, jeda, kalimat contoh, jeda untuk menirukan, lalu kata sekali lagi. Putar ulang sesukamu.', items=[
        dict(w='Semua kata berurutan', m='listen and repeat penuh', n='Satu file: tiap kata dan kalimat contoh, lalu jeda untuk menirukan.', a='audio/r14-ja-semua.mp3'),
        item(one('写真'), 'foto', [rd('写真', 'shashin (しゃしん)', 'foto')], 'しゃ satu ketukan: sha-shin. Contoh: しゃしんが すきです.', 'audio/r14-ja-w01.mp3'),
        item(one('料理'), 'masakan; memasak', [rd('料理', 'ryouri (りょうり)', 'masakan; memasak')], 'りょう = ryo-o: 3 ketukan ryo-o-ri. Contoh: りょうりが じょうずです.', 'audio/r14-ja-w02.mp3'),
        item(one('映画'), 'film', [rd('映画', 'eiga (えいが)', 'film')], 'えい dibaca “ee”: e-e-ga. Contoh: えいがを みます.', 'audio/r14-ja-w03.mp3'),
        item(one('全部'), 'semuanya', [rd('全部', 'zenbu (ぜんぶ)', 'semuanya')], 'ん sebelum b terdengar “m”: zem-bu. Contoh: ぜんぶで さんびゃくえんです.', 'audio/r14-ja-w04.mp3'),
        item(one('新しい'), 'baru', [rd('新しい', 'atarashii (あたらしい)', 'baru')], '5 ketukan; しい tetap dua ketukan. Contoh: あたらしい くつが ほしいです.', 'audio/r14-ja-w05.mp3'),
        item(one('靴'), 'sepatu', [rd('靴', 'kutsu (くつ)', 'sepatu')], 'つ = tsu; u pada ku hampir tak terdengar. Contoh: この くつは やすいです.', 'audio/r14-ja-w06.mp3'),
        item(one('財布'), 'dompet', [rd('財布', 'saifu (さいふ)', 'dompet')], 'さ-い-ふ (3 ketukan); ふ ringan antara h dan f. Contoh: さいふは いえに あります.', 'audio/r14-ja-w07.mp3'),
        item(one('公園'), 'taman', [rd('公園', 'kouen (こうえん)', 'taman')], 'こう = ko-o: ko-o-e-n (4 ketukan). Contoh: こうえんで はしります.', 'audio/r14-ja-w08.mp3'),
    ])
    p2 = dict(t='pron', title='Pasangan bunyi mirip', instr='Dengarkan perbedaannya, lalu tirukan. Tiap kata diikuti kalimat pendek.', items=[
        item('<br>'.join(one(x) for x in ['上手', '下手']), 'jouzu vs heta', [rd('上手', 'jouzu (じょうず)', 'pandai'), rd('下手', 'heta (へた)', 'kurang pandai')], 'Dua kata berlawanan dengan bacaan tidak teratur; hafalkan sebagai pasangan.', 'audio/r14-ja-pair1.mp3'),
        item('<br>'.join(one(x) for x in ['安い', '高い']), 'yasui vs takai', [rd('安い', 'yasui (やすい)', 'murah'), rd('高い', 'takai (たかい)', 'mahal')], 'Akhiran sama い; bedakan huruf pertama ya- dan ta-. Salah ucap = salah harga.', 'audio/r14-ja-pair2.mp3'),
        item('<br>'.join(one(x) for x in ['読みます', '飲みます']), 'yomimasu vs nomimasu', [rd('読みます', 'yomimasu (よみます)', 'membaca'), rd('飲みます', 'nomimasu (のみます)', 'minum')], 'Berakhiran sama みます; beda di yo- dan no-.', 'audio/r14-ja-pair3.mp3'),
    ])
    chk = dict(t='pron', title='Daftar periksa pelafalan', instr='Penilaian mandiri, bukan penilaian suara otomatis.', items=[], check=[
        'Saya mengucap 料理, 公園, dan 映画 dengan vokal panjang (dua ketukan penuh).',
        'Saya mengucap しゃ di 写真 dan じょ di 上手 sebagai satu ketukan, tidak dipecah.',
        'Saya mengucap ん di 全部 (zem-bu) dan 音楽 (on-gaku) sebagai ketukan tersendiri.',
        'Saya membedakan sanbyaku, roppyaku, dan happyaku saat menyebut harga.',
        'Saya mengucap しい di 新しい dan 欲しい dengan dua ketukan (shi-i).',
        'Saya bisa menirukan: これは いくらですか。 dan この くつを ください。'])
    qs = []
    qs.append(mq('Berapa ketukan (mora) pada ' + one('料理') + ' (りょうり)?', ['3 (ryo-o-ri)', '2', '4', '5'], 0,
        ['Benar. りょ (1) + う (1) + り (1) = 3 ketukan; りょ satu ketukan, う memanjangkan o. ' + ex('母 は 料理 が 上手 です 。', '{母:Ibuku} pandai {料理:memasak}.'),
         '2 ketukan melewatkan う yang memanjangkan vokal.',
         '4 ketukan memecah りょ menjadi ri-yo.',
         '5 ketukan terlalu banyak untuk kata ini.'],
        'ゃゅょ kecil menyatu; う memanjangkan.'))
    qs.append(mq('Berapa ketukan pada ' + one('新しい') + ' (あたらしい)?', ['5 (a-ta-ra-shi-i)', '4', '6', '3'], 0,
        ['Benar. あ・た・ら・し・い = 5 ketukan; しい = dua ketukan. ' + ex('新しい 服 を 買います 。', 'Membeli {服:pakaian} {新しい:baru}.'),
         '4 ketukan melewatkan い di akhir.',
         '6 ketukan terlalu banyak; ada lima kana.',
         '3 ketukan terlalu sedikit.'],
        'Hitung per kana: あ-た-ら-し-い.'))
    qs.append(mq('Berapa ketukan pada ' + one('全部') + ' (ぜんぶ)?', ['3 (ze-n-bu)', '2', '4', '1'], 0,
        ['Benar. ぜ・ん・ぶ = 3 ketukan; ん dihitung satu ketukan sendiri. ' + ex('全部 で 三百円 です 。', '{全部:Semuanya} 300 yen.'),
         '2 ketukan melewatkan ん.',
         '4 ketukan terlalu banyak; hanya ada tiga kana.',
         '1 ketukan tidak mungkin.'],
        'ん = 1 ketukan penuh.'))
    qs.append(mq('Bagaimana ' + one('三百') + ' dibaca?', ['さんびゃく (sanbyaku)', 'さんひゃく (sanhyaku)', 'さんぴゃく (sanpyaku)', 'ざんびゃく (zanbyaku)'], 0,
        ['Benar. 三百 dibaca さんびゃく (sanbyaku); 六百 = ろっぴゃく, 八百 = はっぴゃく. ' + ex('この パン は 三百 円 です 。', '{パン:Roti} ini {三百:300} yen.'),
         'さんひゃく tidak dipakai; setelah 三 bunyi 百 berubah menjadi びゃく.',
         'ぴゃく dipakai pada 六百 (roppyaku) dan 八百 (happyaku), bukan 三百.',
         'ざ tidak ada; 三 selalu さん.'],
        '三百 sanbyaku, 六百 roppyaku, 八百 happyaku. Tiga pola harus dihafal.'))
    qs.append(mq('Pada ' + S('私 は 映画 を 見ます 。').glyph() + ', huruf は dan を dibaca …', ['wa dan o', 'ha dan wo', 'wa dan wo', 'ha dan o'], 0,
        ['Benar. は sebagai partikel topik dibaca wa; を sebagai partikel objek dibaca o. ' + ex('私 は 映画 を 見ます 。', '{私:Aku} {見ます:menonton} {映画:film}.'),
         'は tetap “ha” hanya di dalam kata (mis. はな hana); を bukan “wo” dalam ucapan standar.',
         'は = wa benar, tetapi を dibaca o, bukan wo.',
         'を dibaca o, tetapi は sebagai partikel dibaca wa, bukan ha.'],
        'Partikel: は → wa, へ → e, を → o.'))
    qs.append(mq('Kata mana yang berarti “mahal” dari bunyinya?', ['たかい (ta-ka-i)', 'やすい (ya-su-i)', 'ほしい (ho-shi-i)', 'あたらしい (a-ta-ra-shi-i)'], 0,
        ['Benar. たかい (高い) = mahal. ' + ex('この 服 は 高い です 。', '{服:Pakaian} ini {高い:mahal}.'),
         'やすい (安い) = murah, lawan dari mahal. ' + ex('この 靴 は 安い です 。', '{靴:Sepatu} ini {安い:murah}.'),
         'ほしい (欲しい) = ingin punya benda. ' + ex('靴 が 欲しい です 。', 'Ingin {靴:sepatu}.'),
         'あたらしい (新しい) = baru. ' + ex('新しい 靴 を 買います 。', 'Membeli {靴:sepatu} {新しい:baru}.')],
        'たかい (mahal) dan やすい (murah): beda huruf pertama; keduanya berakhiran い.'))
    mcq = dict(t='mcq', title='Soal pelafalan: ketukan dan bunyi', instr='Pilih satu jawaban.', qs=qs)
    return dict(tabel=tabel, p1=p1, p2=p2, chk=chk, mcq=mcq)


# =================== 5. GRAMMAR
def grammar():
    qs = []
    qs.append(mq('Hal yang disukai: ' + S('私 は 音楽 ___|＿ 好き です 。').glyph(), G('が', 'を', 'に', 'で'), 0,
        ['Benar. Pola: hal yang disukai + が + 好き です. ' + ex('私 は 映画 が 好き です 。', '{私:Aku} {好き:suka} {映画:film}.'),
         'を menandai objek kata kerja (映画 を 見ます), bukan hal yang disukai pada 好き (kata sifat な). ' + ex('映画 を 見ます 。', '{映画:Film} {見ます:ditonton}.'),
         'に menandai waktu, tujuan, atau tempat benda berada. ' + ex('日曜日 に 公園 へ 行きます 。', '{日曜日:Hari Minggu} pergi ke {公園:taman}.'),
         'で menandai tempat kegiatan atau alat. ' + ex('公園 で 走ります 。', '{走ります:Berlari} di {公園:taman}.')],
        '〜が 好き / 上手 / 下手 / 欲しい: hal yang dinilai ditandai が.'))
    qs.append(mq('Tempat kegiatan: ' + S('プール ___|＿ 泳ぎます 。').glyph(), G('で', 'を', 'が', 'の'), 0,
        ['Benar. で menandai tempat kegiatan: プール で 泳ぎます. ' + ex('プール で 泳ぎます 。', 'Berenang di kolam renang.'),
         'を menandai objek langsung, bukan tempat kegiatan. ' + ex('本 を 読みます 。', '{本:Buku} {読みます:dibaca}.'),
         'が menandai subjek atau hal yang dinilai (好き, 上手). ' + ex('歌 が 上手 です 。', '{歌:Menyanyi} {上手:pandai}.'),
         'の menyambung dua kata benda. ' + ex('私 の 財布 です 。', '{財布:Dompet}{私:ku}.')],
        'Tempat kegiatan + で + kata kerja.'))
    qs.append(mq('Mengajak dengan sopan “Mau menonton film bersama?”', G('いっしょ に 映画 を 見ません か 。', 'いっしょ に 映画 を 見ます 。', 'いっしょ に 映画 を 見ました 。', 'いっしょ に 映画 を 見ません 。'), 0,
        ['Benar. 〜ませんか = ajakan sopan (“maukah …?”). ' + ex('いっしょ に 公園 へ 行きません か 。', 'Maukah pergi ke {公園:taman} {いっしょ:bersama}?'),
         '見ます = “menonton” (pernyataan), bukan ajakan. ' + ex('映画 を 見ます 。', '{映画:Film} {見ます:ditonton}.'),
         '見ました = lampau, “sudah menonton”. ' + ex('映画 を 見ました 。', 'Sudah menonton {映画:film}.'),
         '見ません = “tidak menonton”; cocok untuk menolak, bukan mengajak. ' + ex('映画 を 見ません 。', 'Tidak menonton {映画:film}.')],
        '〜ませんか = ajakan; 〜ましょう = setuju atau “ayo”.'))
    qs.append(mq('Mengajak langsung: “Ayo pergi ke taman bersama.”', G('いっしょ に 公園 へ 行きましょう 。', 'いっしょ に 公園 へ 行きません 。', 'いっしょ に 公園 へ 行きます か 。', 'いっしょ に 公園 へ 行きました 。'), 0,
        ['Benar. 〜ましょう = “ayo ~”. ' + ex('二時 に 会いましょう 。', 'Ayo bertemu jam {二時:dua}.'),
         '行きません = “tidak pergi”, kebalikan dari ajakan. ' + ex('公園 へ 行きません 。', 'Tidak pergi ke {公園:taman}.'),
         '行きますか bertanya “apakah pergi?”, bukan mengajak. ' + ex('公園 へ 行きます か 。', 'Apakah pergi ke {公園:taman}?'),
         '行きました = lampau, “sudah pergi”. ' + ex('公園 へ 行きました 。', 'Sudah pergi ke {公園:taman}.')],
        'ましょう = ayo (ajakan + persetujuan).'))
    qs.append(mq('Benda dekat penutur: ' + S('___|＿ は 私 の 財布 です 。').glyph(), G('これ', 'それ', 'あれ', 'どれ'), 0,
        ['Benar. これ = ini (dekat penutur). ' + ex('これ は 私 の 財布 です 。', '{これ:Ini} {財布:dompet}{私:ku}.'),
         'それ = itu (dekat lawan bicara), bukan dekat penutur. ' + ex('それ は いくら です か 。', '{それ:Itu} berapa harganya?'),
         'あれ = itu di sana (jauh dari keduanya). ' + ex('あれ は 駅 です 。', '{あれ:Itu} di sana {駅:stasiun}.'),
         'どれ = yang mana (kata tanya). ' + ex('どれ が 私 の 財布 です か 。', '{どれ:Yang mana} dompetku?')],
        'これ dekat saya, それ dekat kamu, あれ jauh dari kita, どれ yang mana.'))
    qs.append(mq('Susunan yang benar: “Aku ingin dompet baru.”', G('新しい 財布 が 欲しい です 。', '財布 が 新しい 欲しい です 。', '欲しい 新しい 財布 が です 。', '新しい が 財布 欲しい です 。'), 0,
        ['Benar. Kata sifat 新しい di depan benda; が setelah benda; 欲しい です di akhir. ' + ex('新しい 靴 が 欲しい です 。', 'Ingin {靴:sepatu} {新しい:baru}.'),
         'Kata sifat 新しい harus menerangkan 財布 dari depan, bukan di antara が dan 欲しい.',
         'Kata sifat dan kata benda terpisah dari pola; kalimat Jepang berakhir dengan 欲しい です.',
         'Partikel が harus tepat setelah benda 財布, bukan setelah 新しい.'],
        'Kata sifat + benda + が + 欲しい です.'))
    qs.append(mq('Murah tapi kecil: ' + S('この 靴 は 安い です ___|＿ 、 ちょっと 小さい です 。').glyph(), G('が', 'か', 'ね', 'よ'), 0,
        ['Benar. ですが = “tetapi”, menghubungkan dua sifat yang berlawanan. ' + ex('この 靴 は 安い です が 、 小さい です 。', '{靴:Sepatu} ini {安い:murah}, tetapi {小さい:kecil}.'),
         'か membentuk pertanyaan; di tengah kalimat tidak cocok. ' + ex('この 靴 は 安い です か 。', '{靴:Sepatu} ini {安い:murah}?'),
         'ね meminta persetujuan (“bukan?”); tidak menghubungkan dua kalimat. ' + ex('高い です ね 。', '{高い:Mahal}, ya.'),
         'よ menegaskan; tidak berarti “tetapi”. ' + ex('安い です よ 。', '{安い:Murah} lho.')],
        'AはX ですが、Yです = A itu X, tetapi Y.'))
    qs.append(mq('Meminta dua kantong: ' + S('袋 を ___|＿ ください 。').glyph(), G('ふたつ', 'ひとつ', 'みっつ', 'よっつ'), 0,
        ['Benar. ふたつ = dua buah. ' + ex('袋 を ふたつ ください 。', '{袋:Kantong} {ふたつ:dua}, {ください:tolong}.'),
         'ひとつ = satu buah. ' + ex('パン を ひとつ ください 。', '{パン:Roti} {ひとつ:satu}, {ください:tolong}.'),
         'みっつ = tiga buah (mittsu). ' + ex('おにぎり を みっつ ください 。', '{おにぎり:Onigiri} {みっつ:tiga}, {ください:tolong}.'),
         'よっつ = empat buah (yottsu).'],
        'ひとつ 1, ふたつ 2, みっつ 3, よっつ 4.'))
    mcq = dict(t='mcq', title='Pilihan ganda: partikel, ajakan, dan pola belanja', instr='Pilih satu jawaban.', qs=qs)
    fills = []

    def fl(dsl, hint, ans, show, e, tip=None):
        d = dict(q=S(dsl).glyph(), ans=ans, show=show, e=e, hint=hint)
        if tip: d['tip'] = tip
        fills.append(d)
    fl('母 は 歌 ___|＿ 上手 です 。', 'partikel hal yang dikuasai; hiragana atau romaji', ['が', 'ga'], 'が (ga)', 'が menandai hal yang dikuasai. ' + ex('母 は 歌 が 上手 です 。', '{母:Ibuku} {上手:pandai} {歌:menyanyi}.'))
    fl('日曜日 に 公園 ___|＿ 走ります 。', 'partikel tempat kegiatan; hiragana atau romaji', ['で', 'de'], 'で (de)', 'で menandai tempat kegiatan. ' + ex('公園 で 走ります 。', '{走ります:Berlari} di {公園:taman}.'))
    fl('いっしょ に 公園 へ ___|＿ 。', 'ayo pergi; hiragana atau romaji', ['いきましょう', 'ikimashou', '行きましょう'], 'いきましょう ikimashou (行きましょう)', '〜ましょう = ajakan “ayo”. ' + ex('いっしょ に 公園 へ 行きましょう 。', 'Ayo pergi ke {公園:taman} {いっしょ:bersama}.'))
    fl('この 靴 は ___|＿ です か 。', 'berapa (harga); hiragana atau romaji', ['いくら', 'ikura'], 'いくら ikura', 'いくら = berapa harganya. ' + ex('この 靴 は いくら です か 。', '{靴:Sepatu} ini {いくら:berapa} harganya?'))
    fl('おにぎり を ___|＿ ください 。', 'tiga buah; hiragana atau romaji', ['みっつ', 'mittsu'], 'みっつ mittsu', 'みっつ = tiga buah. ' + ex('おにぎり を みっつ ください 。', '{おにぎり:Onigiri} {みっつ:tiga}, {ください:tolong}.'), 'ひとつ, ふたつ, みっつ, よっつ.')
    return [mcq, dict(t='fill', title='Isian: partikel, ajakan, dan hitungan', instr='Ketik hiragana atau romaji, lalu Periksa.', qs=fills)]


# =================== 6. WRITING
def writing():
    m = S('私 は 映画 が 好き です 。 日曜日 に 友だち と 店 で 新しい 服 を 買います 。 この 服 は 三千円 です 。 ちょっと 高い です が 、 とても いい です 。')
    tr = ('{私:Aku} {好き:suka} {映画:film}. {日曜日:Hari Minggu} aku {買います:membeli} {服:pakaian} {新しい:baru} di {店:toko} bersama {友だち:temanku}. '
          '{服:Pakaian} ini {三千円:3.000 yen}. {ちょっと:Agak} {高い:mahal}, tetapi {いい:bagus} sekali.')
    tr = trs(m, tr)
    prompt = ('Ceritakan hobi dan belanjamu dalam 3 sampai 6 kalimat sederhana: (1) satu hobi (〜が 好き / 上手 です), (2) apa yang kamu beli di toko pada hari Minggu (〜を 買います), (3) harganya (〜円 です), (4) satu pendapat (高い / 安い / いい です).')
    copy = ('Tingkat: JLPT N5 (Jepang, Fase 1)\nKelas: Evaluasi Minggu 20 Desember 2026 (Review 14), bagian Writing\nSoal: ' + prompt + '\n\nJawaban saya:\n{{ANSWER}}\n\n'
            'Tolong koreksi jawaban saya: tunjukkan setiap kesalahan beserta alasannya, tuliskan versi perbaikannya (kana plus romaji), beri skor per kriteria (isi, pola, kosakata, tulisan dan tanda baca), dan beri 3 catatan prioritas untuk latihan berikutnya.')
    return dict(t='writing', title='Writing: hobi dan belanja hari Minggu', level='JLPT N5: 3 sampai 6 kalimat sederhana', prompt=prompt,
        placeholder='Contoh awal: 私は 音楽が 好きです。',
        checks=[dict(label='3 sampai 6 kalimat', kind='sent', min=3, max=6),
                dict(label='Menyebut hobi: 〜が 好き / 上手 / 下手', kind='re', re='が.*(好き|すき|上手|じょうず|下手|へた)'),
                dict(label='Menyebut belanja: 〜を 買います', kind='re', re='(買います|かいます)'),
                dict(label='Menyebut harga: 〜円', kind='re', re='(円|えん)'),
                dict(label='Ada pendapat: 高い / 安い / いい / 楽しい / 欲しい', kind='re', re='(高い|安い|いい|楽しい|欲しい|たかい|やすい|たのしい|ほしい)'),
                dict(label='Diakhiri tanda baca 。 ！ ？', kind='end')],
        model=m.glyph() + '<br><span class="ir tr" lang="id">' + tr + '</span><br><span class="ir">' + m.ro + '</span>',
        modelplain=m.jp,
        rubric=['Isi (2 poin): hobi, barang yang dibeli, harga, dan satu pendapat.',
                'Pola (2 poin): 〜が 好き です (hobi), 〜を 買います (membeli), 〜円 です (harga), 〜です が (tetapi); kata kerja atau です di akhir kalimat.',
                'Kosakata (1 poin): kata dari kelas minggu ini (映画, 音楽, 買い物, 店, 服, 靴, 安い, 高い, 欲しい, 全部).',
                'Tulisan dan tanda baca (1 poin): kana atau kanji tepat; tiap kalimat diakhiri 。 atau ？.'],
        copy=copy)


# =================== 7. KALIMAT VOCAB
KAL = [
    dict(sf='映画', ar='film', cls='kata benda', ctx='Ceritakan bahwa pada hari Minggu kamu menonton film bersama temanmu.', re='映画|えいが|eiga', minc=8,
         model='日曜日 に 友だち と 映画 を 見ます 。', tr='{日曜日:Hari Minggu} aku menonton {映画:film} bersama {友だち:temanku}.', note='Film ditonton: 映画 を 見ます. Teman yang menemani ditandai と.', err='映画 を 読みます (film tidak dibaca; pakai 見ます).'),
    dict(sf='泳ぎます', ar='berenang', cls='kata kerja', ctx='Ceritakan bahwa setiap hari Sabtu kamu berenang di kolam renang.', re='泳ぎます|およぎます|oyogimasu|泳ぎ|およぎ', minc=8,
         model='毎週 土曜日 に プール で 泳ぎます 。', tr='{毎週:Setiap minggu} hari Sabtu aku {泳ぎます:berenang} di kolam renang.', note='Tempat kegiatan memakai で; waktu tertentu memakai に; 毎週 tidak memakai に.', err='プール に 泳ぎます (tempat kegiatan berenang memakai で, bukan に).'),
    dict(sf='財布', ar='dompet', cls='kata benda', ctx='Ceritakan bahwa dompetmu ada di rumah.', re='財布|さいふ|saifu', minc=6,
         model='私 の 財布 は 家 に あります 。', tr='{財布:Dompet}{私:ku} ada di {家:rumah}.', note='Letak benda: tempat + に + あります. Benda yang dibicarakan ditandai は atau が.', err='財布 は 家 で あります (letak benda memakai に; で dipakai untuk tempat kegiatan).'),
    dict(sf='欲しい', ar='ingin (punya benda)', cls='kata sifat い', ctx='Kamu di toko pakaian dan ingin sebuah baju baru.', re='欲しい|ほしい|hoshii', minc=6,
         model='新しい 服 が 欲しい です 。', tr='Aku {欲しい:ingin} {服:pakaian} {新しい:baru}.', note='Benda yang diinginkan + が + 欲しい です. Kata sifat い tidak dihubungkan dengan ます.', err='服 が 欲しい ます (kata sifat い memakai です, bukan ます).'),
    dict(sf='全部', ar='semuanya; total', cls='kata keterangan', ctx='Kamu di kasir: total belanjaanmu 500 yen.', re='全部|ぜんぶ|zenbu', minc=6,
         model='全部 で 五百円 です 。', tr='{全部:Semuanya} 500 yen.', note='全部 で + jumlah + です = total keseluruhan. Sering terdengar di kasir.', err='全部 を 五百円 です (total memakai で: 全部 で 〜円 です).'),
]
ALLOWED = ('日一国人年大十二本中長出三時行見月後前生五間上東四今金九入学高円子外八六下来気小七山話女北午百書先名川千水半男西電校語土木聞食車何南万毎白天母火右読友左休父雨'
           '駅切符道近遠隣角交番乗降曲郵便局銀歩私分次公園魚肉卵朝飲手紙家'
           '写真映画料理歌好上手毎週走泳弾読撮楽買店物財布全部新服靴色袋欲安夜')


def kalimat():
    items = []
    for k in KAL:
        v = S(k['sf'])
        ms = S(k['model'])
        trh = trs(ms, k['tr'])
        wh = v.glyph() + ' <span lang="id">· %s <span class="ir">(%s)</span></span>' % (k['ar'], k['cls'])
        items.append(dict(sf=k['sf'], lab=v.glyph(), wh=wh, ctx=k['ctx'], re=k['re'], minc=k['minc'],
                          model='<span lang="ja">%s</span><br><span class="ir" lang="id">%s</span>' % (ms.glyph(), trh),
                          note=k['note'], err=k['err'], plain='%s (%s, %s)' % (k['sf'], k['ar'], k['cls'])))
    head = ('Tingkat: JLPT N5 (Jepang, Fase 1)\nKelas: Evaluasi Minggu 20 Desember 2026 (Review 14), bagian Kalimat Vocab (tema hobi dan belanja)\n'
            'Latihan: buat SATU kalimat sederhana (N5) dalam bahasa Jepang untuk tiap kata vocab minggu ini (boleh memakai pola grammar minggu ini).\n')
    tail = ('\nTolong koreksi tiap kalimat saya: tunjukkan kesalahan beserta alasannya, tuliskan versi perbaikannya (kana plus romaji), beri skor per kriteria (kata target dipakai dengan tepat, pola dan urutan kata, kosakata N5, tulisan dan tanda baca), '
            'lalu beri 3 catatan prioritas untuk latihan berikutnya.')
    return dict(t='kalimat', title='Buat kalimat dari vocab minggu ini', level='JLPT N5: 5 kalimat, satu kata per soal',
                intro='Tulis SATU kalimat bahasa Jepang yang memakai kata target di tiap soal. Boleh juga memakai pola grammar minggu ini (が 好き, を 見ます, で 泳ぎます, いくら です か, を 買います, が 欲しい, 〜です が). Cek mandiri hanya berupa centang per kriteria karena kalimat bebas tidak bisa dinilai benar/salah mutlak; hasil lengkapnya dikoreksi Claude lewat tombol salin di bawah.',
                items=items, allowed=ALLOWED, copy_head=head, copy_tail=tail)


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
    rows = [dict(label='Listening', key='listening-0', tip='putar ulang audio Listening 26 (Selasa) dan Listening 30 (Kamis); catat jam, harga, dan jumlah yang disebut, lalu hitung kembaliannya.'),
            dict(label='Reading', key='reading-1', tip='baca ulang teks pelan-pelan; bandingkan harga dua sepatu dan cari alasan Yuka membeli yang lebih mahal.'),
            dict(label='Vocab (pilihan ganda)', key='vocab-0', tip='buka lagi kartu Vocab 25 (hobi dan waktu luang) dan Vocab 29 (belanja di toko dan konbini).'),
            dict(label='Vocab (isian)', key='vocab-1', tip='ulangi kata 音楽, 安い, 買います, 走ります, 袋 beserta bacaannya.'),
            dict(label='Pelafalan', key='lafal-4', tip='dengarkan lagi tabel bunyi dan pasangan bunyi mirip di tab Pelafalan; hitung ketukan kata satu per satu dan hafalkan さんびゃく, ろっぴゃく, はっぴゃく.'),
            dict(label='Grammar (pilihan ganda)', key='grammar-0', tip='baca ulang pola di Grammar+Writing 25 (が 好き, で, ませんか, ましょう) dan 29 (これ/それ/あれ, が 欲しい, ですが, ひとつ ふたつ).'),
            dict(label='Grammar (isian)', key='grammar-1', tip='ulangi partikel が, で, pola 行きましょう, kata tanya いくら, dan hitungan みっつ.')]
    ring_html = ('<h3 lang="id">Evaluasi Minggu: Jepang JLPT N5, minggu ketiga</h3>'
                 '<p class="instr" lang="id">Pengulangan materi kelas Jepang pekan ini (Selasa 15 Desember dan Kamis 17 Desember 2026): hobi dan waktu luang (が 好き / 上手 / 下手, を 〜ます, で, 〜ませんか, 〜ましょう), serta belanja di toko dan konbini (いくら です か, 〜円, を 買います, が 欲しい, 安い / 高い + ですが, これ / それ / あれ). Soal semuanya baru, bukan soal kelas aslinya.</p>'
                 '<ul lang="id"><li>Listening: 5 soal baru dari audio Listening 26 dan 30.</li><li>Reading: satu teks pendek, 5 soal.</li><li>Vocab: 10 pilihan ganda dan 5 isian.</li><li>Pelafalan: tabel bunyi beraudio, audio kata, pasangan bunyi, daftar periksa, 6 soal.</li><li>Grammar: 8 pilihan ganda dan 5 isian.</li><li>Writing: 3 sampai 6 kalimat.</li><li>Kalimat Vocab: 5 kalimat dari vocab minggu ini (dikoreksi lewat Project Claude).</li></ul>')
    tabs[0]['blocks'] = [dict(t='html', html=ring_html), dict(t='sumry', title='Skor per bagian', instr='Writing, Kalimat Vocab, dan daftar periksa pelafalan tidak punya skor otomatis.', rows=rows)]
    sub = ('Evaluasi pengulangan, Minggu 20 Desember 2026. Jepang JLPT N5: materi Selasa 15 dan Kamis 17 Desember (hobi dan waktu luang; belanja di toko dan konbini). '
           'Semua tipe soal: Listening, Reading, Vocab, Pelafalan, Grammar, Writing, dan Kalimat Vocab.')
    how = ['Kerjakan tiap tab berurutan. Audio Listening dipakai ulang dari kelas Jepang pekan ini; audio Pelafalan dibuat baru. Romaji selalu tampil di bawah teks Jepang; tombol Furigana dan Terjemahan bisa dimatikan untuk menguji diri.',
           'Jawaban salah dibahas lengkap: kenapa pilihanmu salah, jawaban benar, contoh dengan warna per kata, dan tip.',
           'Lihat tab Ringkasan untuk skor per bagian dan bagian yang masih lemah (di bawah 70%). Writing dan Kalimat Vocab dikoreksi lewat Project Claude (tombol salin).']
    footer = ('Sumber/acuan: materi kelas Jepang pekan ini di repo ini (Listening 26 dan 30; Vocab 25 dan 29; Grammar+Writing 25 dan 29); batas kosakata dan kanji N5 mengikuti daftar Tanos (Jonathan Waller, tanos.co.uk, CC BY, lewat Bluskyo/JLPT_Vocabulary); '
              'kata di luar daftar (ギター gitaa, 袋 fukuro, 撮ります torimasu) ditandai tambahan. Daftar JLPT: Jonathan Waller, tanos.co.uk (CC BY). Audio baru (tabel bunyi, kata, pasangan bunyi): VOICEVOX:四国めたん. '
              'Audio Listening dipakai ulang dari kelas asalnya: Kokoro TTS, suara bawaan jf_alpha / jm_kumo (lewat misaki), dicek dengan ASR SenseVoice. Halaman dibuat dengan bantuan Claude.')
    data = {'tabs': tabs, 'ro': R13.ro_dict()}
    shell = ROOT + '/vocab-9/2026-12/vocab-9_kamis_3_12_2026.html'
    os.makedirs(OUTD + '/audio', exist_ok=True)
    shell_data_page(shell, OUT, 'Review 14 · Jepang JLPT N5 · Evaluasi Minggu 20 Des 2026', 'Review 14: Jepang JLPT N5 · Evaluasi Minggu 20 Desember 2026', sub, how, footer, data)
    s = open(OUT, encoding='utf-8').read()
    tools = ('<div class="tools"><span class="score" id="sumscore">Skor total 0 dari 0</span>'
             '<button type="button" class="btn" data-tog="nofg" data-l="Furigana" aria-pressed="true">Furigana: On</button>'
             '<button type="button" class="btn" data-tog="notr" data-l="Terjemahan" aria-pressed="true">Terjemahan: On</button></div>')
    s = re.sub(r'<div class="tools">.*?</div>', lambda _: tools, s, count=1, flags=re.S)
    s = s.replace('<body class="noromaji">', '<body>')
    s = s.replace('</style>', JA8_CSS + GW19.EXTRA_CSS + ANN_CSS + '</style>', 1)
    s = s.replace('</body>', ANN_JS + '</body>', 1)
    old = """'<li><b>'+x[0]+'</b> <span class="rdr">'+x[1]+'</span>'+(x[2]?' = <span class="rda">'+x[2]+'</span>':'')+'</li>'"""
    assert old in s
    s = s.replace(old, """'<li class="rw'+(x[3]?' w'+x[3]:'')+'"><span class="rdc"><b>'+x[0]+'</b><span class="rdr">'+x[1]+'</span></span>'+(x[2]?' = <span class="rda">'+x[2]+'</span>':'')+'</li>'""")
    a = "var tabs=D.tabs;"
    assert a in s
    s = s.replace(a, GW19.KALIMAT_JS + a, 1)
    b = "else if(b.t==='writing')writing(card,b);"
    assert b in s
    s = s.replace(b, b + "else if(b.t==='kalimat')kalimat(card,b);", 1)
    s = shell_patch.patch(s)
    open(OUT, 'w', encoding='utf-8').write(s)
    for src, dst in dict.fromkeys(COPY):
        shutil.copyfile(ROOT + '/' + src, OUTD + '/audio/' + dst)
    print('ok', OUT, len(s), len(dict.fromkeys(COPY)), 'audio disalin; fallback tr:', len(FALLBACK))
    for f in FALLBACK: print('  FB', f)


if __name__ == '__main__':
    build()
