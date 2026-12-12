"""Evaluasi Minggu 13 Des 2026: Jepang JLPT N5 (review-10). Halaman data-shell + highlight per kata + romaji selalu di bawah.
Materi: kelas Jepang Selasa 8 Des (Listening 16, Vocab 15 makan dan minum, Grammar+Writing 15) dan Kamis 10 Des (Listening 20, Vocab 19 kereta dan arah, Grammar+Writing 19).
Jalankan: python3 ja1213_review.py -> review-10/2026-12/review-10_minggu_13_12_2026.html (+ salin mp3 Listening ke audio/; audio Pelafalan dari ja1213_audio.py)."""
import sys, os, random, shutil, re, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ja1213_lib import *
import zhlib
from zhlib import shell_data_page
from jalib8 import JA8_CSS
from jaann import ANN_JS, ANN_CSS
import shell_patch
import ja1210_gw as GW19   # KALIMAT_JS, EXTRA_CSS (sama dengan GW-19)

ROOT = '/home/claude/vocab-1'
OUTD = ROOT + '/review-10/2026-12'
OUT = OUTD + '/review-10_minggu_13_12_2026.html'
random.seed(20261213)
HIRA = set()


def shuf(opts, ans, why):
    perm = list(range(len(opts))); random.shuffle(perm)
    return [opts[i] for i in perm], perm.index(ans), [why[i] for i in perm]


def mq(q, opts, ans, why, tip, shuffle=True):
    if shuffle: opts, ans, why = shuf(opts, ans, why)
    return dict(q=q, opts=opts, ans=ans, why=why, tip=tip)


# ---------- audio Listening dipakai ulang (disalin)
LA = {
    'l16s2': ('Selasa 8 Des · Listening 16, Cerita 2 (konbini di malam hari)', 'listening-16/2026-12/audio/l16-ja-s2.mp3', '../../listening-16/2026-12/listening-16_selasa_8_12_2026.html'),
    'l16d5': ('Selasa 8 Des · Listening 16, Dialog 5 (mesin minuman di stasiun)', 'listening-16/2026-12/audio/l16-ja-d5.mp3', '../../listening-16/2026-12/listening-16_selasa_8_12_2026.html'),
    'l20s2': ('Kamis 10 Des · Listening 20, Cerita 2 (bertanya jalan di pos polisi)', 'listening-20/2026-12/audio/l20-ja-s2.mp3', '../../listening-20/2026-12/listening-20_kamis_10_12_2026.html'),
    'l20s3': ('Kamis 10 Des · Listening 20, Cerita 3 (naik bus ke rumah nenek)', 'listening-20/2026-12/audio/l20-ja-s3.mp3', '../../listening-20/2026-12/listening-20_kamis_10_12_2026.html'),
    'l20d1': ('Kamis 10 Des · Listening 20, Dialog 1 (loket tiket stasiun)', 'listening-20/2026-12/audio/l20-ja-d1.mp3', '../../listening-20/2026-12/listening-20_kamis_10_12_2026.html'),
}
COPY = []


def aud(k):
    lab, src, page = LA[k]
    dst = 'r10-%s' % os.path.basename(src)
    COPY.append((src, dst))
    return ('<span style="display:block;margin:0 0 10px"><b lang="id">%s</b><audio controls preload="metadata" src="audio/%s" style="display:block;width:100%%;margin:6px 0 2px"></audio>'
            '<a class="dl" href="audio/%s" download>Unduh mp3</a> · <a href="%s">transkrip di kelas aslinya</a></span>') % (lab, dst, dst, page)


# =================== 1. LISTENING (5 soal baru; 3 tersurat, 2 tersirat)
def listening():
    qs = []
    # 1 tersurat: harga satu onigiri (Cerita 2, Selasa)
    qs.append(mq(aud('l16s2') + 'Berapa harga satu onigiri di cerita ini?', G('百円', '百五十円', '二百円', '百二十円'), 1,
        ['Itu harga air (水), bukan onigiri. ' + ex('水 は 百円 です 。', '{水:Air} {百円:seratus yen}.'),
         'Benar (tersurat). Penutur berkata おにぎりは 一つ 百五十円です. ' + ex('おにぎり は 百五十円 です 。', '{おにぎり:Onigiri} {百五十円:150 yen}.'),
         'Dua ratus yen tidak disebut untuk onigiri; angka itu muncul di cerita lain (harga teh di restoran). ' + ex('お茶 は 二百円 です 。', '{お茶:Teh} {二百円:200 yen}.'),
         'Seratus dua puluh yen tidak disebut di cerita ini. ' + ex('パン は 百二十円 です 。', '{パン:Roti} {百二十円:120 yen}.')],
        'Dengarkan dua harga: onigiri dan air. Catat angkanya tiap kali disebut.'))
    # 2 tersirat: kekurangan uang (Dialog 5, Selasa)
    qs.append(mq(aud('l16d5') + 'Jus harganya 150 yen. Berapa yen yang kurang dari uang Ken, dan siapa yang menambahnya?',
        ['50 yen, ditambah Mariko', '50 yen, ditambah Ken sendiri besok', '100 yen, ditambah Mariko', 'Tidak kurang; Ken membayar sendiri'], 0,
        ['Benar (tersirat). Jus 150 yen, uang Ken hanya 100 yen, jadi kurang 50 yen. Mariko berkata 私が 五十円 出します (aku yang mengeluarkan 50 yen). ' + ex('私 が 五十円 出します 。', '{私:Aku} mengeluarkan {五十円:50 yen}.'),
         'Ken tidak berjanji membayar besok; Mariko yang menawarkan menambah. Kekurangannya juga ditutup saat itu juga. ' + ex('私 は 百円 だけ あります 。', '{私:Aku} hanya punya {百円:100 yen}.'),
         'Kekurangan hanya 50 yen (150 − 100), bukan 100 yen. ' + ex('百円 と 五十円 です 。', '{百円:100 yen} dan {五十円:50 yen}.'),
         'Ken berkata uangnya hanya 100 yen (百円だけ ある), jadi tidak cukup untuk jus 150 yen. ' + ex('ジュース は 百五十円 です 。', '{ジュース:Jus} {百五十円:150 yen}.')],
        'Hitung selisih: 150 − 100 = 50. Dengarkan siapa yang berkata “aku yang keluarkan”.'))
    # 3 tersurat: surat untuk siapa (Cerita 2, Kamis)
    qs.append(mq(aud('l20s2') + 'Tanaka mau mengirim surat kepada siapa?', ['Ibunya', 'Temannya', 'Neneknya', 'Atasannya'], 0,
        ['Benar (tersurat). Tanaka berkata “ibu” (母 haha) saat menyebut tujuan suratnya: 母に 手紙を 出します. Kata ini muncul di Listening 20, bukan di kartu Vocab minggu ini.',
         'Teman (友だち) tidak disebut di cerita ini; ia muncul di cerita kereta ke Asakusa. ' + ex('友だち と 電車 で 行きます 。', 'Aku pergi bersama {友だち:temanku} naik {電車:kereta}.'),
         'Nenek (おばあさん) ada di cerita lain, yaitu bus ke rumah nenek, bukan di pos polisi.',
         'Atasan tidak disebut; Tanaka hanya menyebut dirinya karyawan kantor (会社員 kaishain).'],
        'Dengarkan kalimat ketiga sampai keempat: tujuan surat disebut sebelum jam dan kantor pos.'))
    # 4 tersirat: lama menunggu bus (Cerita 3, Kamis)
    qs.append(mq(aud('l20s3') + 'Penutur tiba di stasiun jam 9.05 dan bus berikutnya jam 9.30. Berapa menit ia harus menunggu?',
        G('五分', '二十五分', '三十分', '九時半')[:3] + ['Tidak perlu menunggu'], 1,
        ['Lima menit adalah selisih jam 9.00 ke 9.05: itu bus yang terlewat, bukan lama menunggu. ' + ex('九時 五分 です 。', 'Jam {九時:9} lewat {五分:5 menit}.'),
         'Benar (tersirat). 9.30 − 9.05 = 25 menit (二十五分). Teks tidak menyebut angka 25; kamu menghitungnya. ' + ex('二十五分 です 。', '{二十五分:25 menit}.'),
         'Tiga puluh menit adalah menunggu dari jam 9.00; penutur tiba jam 9.05 sehingga kurang dari itu. ' + ex('三十分 です 。', '{三十分:30 menit}.'),
         'Bus jam 9.00 sudah tidak ada, jadi ia memang harus menunggu bus jam 9.30.'],
        'Kurangi: 9.30 − 9.05. Dengar dua jam yang disebut: 9.00 (sudah lewat) dan 9.30 (bus berikutnya).'))
    # 5 tersurat: tiket (Dialog 1, Kamis)
    qs.append(mq(aud('l20d1') + 'Penumpang membeli tiket sampai mana, dan berapa lembar?',
        ['Asakusa, 2 lembar', 'Asakusa, 1 lembar', 'Shibuya, 2 lembar', 'Ueno, 2 lembar'], 0,
        ['Benar (tersurat). Penumpang berkata あさくさまで 二まい ください (dua tiket sampai Asakusa). ' + ex('あさくさ まで 二まい ください 。', '{二まい:Dua lembar} tiket sampai Asakusa, {ください:tolong}.'),
         'Jumlahnya dua lembar (二まい), bukan satu. Satu lembar = 一まい. ' + ex('切符 を 一まい ください 。', '{切符:Tiket} {一まい:satu lembar}, {ください:tolong}.'),
         'Shibuya adalah stasiun tempat bertemu di cerita lain, bukan tujuan tiket ini. Tujuannya Asakusa.',
         'Ueno disebut di dialog 5 (berganti kereta), bukan di loket ini.'],
        'Dengarkan まで: kata di depannya adalah tujuan. Angka sebelum ください = jumlah lembar.'))
    # hapus penyimpangan kecil: opsi 3 di soal 3 pakai teks polos
    for q_ in qs: q_['q'] = '<span style="display:block">%s</span>' % q_['q'] if q_['q'].startswith('<span') else q_['q']
    return dict(t='mcq', title='Listening: 5 soal baru dari audio kelas minggu ini (3 tersurat, 2 tersirat)',
                instr='Putar audio di tiap soal (audio sama dengan kelas aslinya; kerjakan pertanyaan yang tertulis di sini). Pembahasan muncul setelah menjawab. Transkrip lengkap ada di kelas aslinya (tautan di bawah audio).', qs=qs)


# =================== 2. READING
def reading():
    T = [
        ('土曜日 、 けん|ken さん は バス で 駅 へ 行きます 。', '{土曜日:Hari Sabtu}, Ken pergi ke {駅:stasiun} naik {バス:bus}.'),
        ('駅 の 前 に レストラン が あります 。', 'Di depan {駅:stasiun} ada {レストラン:restoran}.'),
        ('けん|ken さん は 友だち と ひるごはん を 食べます 。', 'Ken makan {ひるごはん:makan siang} bersama {友だち:temannya}.'),
        ('けん|ken さん は カレー を 食べます 。 友だち は ラーメン を 食べます 。', 'Ken makan {カレー:kari}. Temannya makan {ラーメン:ramen}.'),
        ('カレー は 八百円 です 。 ラーメン は 七百円 です 。', '{カレー:Kari} {八百円:800 yen}. {ラーメン:Ramen} {七百円:700 yen}.'),
        ('二人 は 水 を 飲みます 。', '{二人:Mereka berdua} {飲みます:minum} {水:air}.'),
        ('そして 、 電車 で 次 の 駅 の 公園 へ 行きます 。', 'Lalu, mereka pergi ke {公園:taman} di {駅:stasiun} {次:berikutnya} naik {電車:kereta}.'),
        ('公園 の 中 に カフェ が あります 。', 'Di {中:dalam} {公園:taman} ada {カフェ:kafe}.'),
    ]
    h = ('<h3 lang="id">Bacaan: Hari Sabtu Ken (JLPT N5)</h3><p class="instr" lang="id">Baca teks pendek ini (kata dan pola dari kelas Jepang minggu ini; 公園 dan カフェ adalah tambahan di luar daftar inti, ひるごはん tambahan kecil dari Listening 16), lalu jawab 5 soal. Tombol Furigana dan Terjemahan di atas mengatur bantuan bacaan; romaji selalu tampil di bawah teks Jepang.</p>')
    for dsl, tr in T:
        s = S(dsl)
        h += '<div class="exl"><div class="zhq" lang="ja">%s</div><div class="gloss tr" lang="id">%s</div></div>' % (s.glyph(), trs(s, tr))
    qs = []
    qs.append(mq('Ken pergi ke stasiun naik apa?', G('バス', '電車', 'ごはん', '切符')[:2] + ['Naik mobil', 'Berjalan kaki'], 0,
        ['Benar (tersurat). Teks: バスで 駅へ 行きます (pergi ke stasiun naik bus). ' + ex('バス で 駅 へ 行きます 。', 'Pergi ke {駅:stasiun} naik {バス:bus}.'),
         'Kereta (電車) dipakai nanti, dari stasiun ke taman, bukan menuju stasiun. ' + ex('電車 で 公園 へ 行きます 。', 'Pergi ke {公園:taman} naik {電車:kereta}.'),
         'Mobil tidak disebut di teks mana pun.',
         'Berjalan kaki (歩いて) tidak disebut di teks ini.'],
        'Cari kata で (alat) pada kalimat pertama.'))
    qs.append(mq('Siapa yang makan ramen?', ['Ken', 'Teman Ken', 'Ken dan temannya', 'Tidak ada'], 1,
        ['Ken makan kari (カレー), bukan ramen: けんさんは カレーを 食べます. ' + ex('けん|ken さん は カレー を 食べます 。', '{カレー:Kari} dimakan Ken.') ,
         'Benar (tersurat). Teks: 友だちは ラーメンを 食べます (temannya makan ramen). ' + ex('友だち は ラーメン を 食べます 。', '{友だち:Temannya} {食べます:makan} {ラーメン:ramen}.'),
         'Mereka makan makanan berbeda: Ken kari, temannya ramen. Hanya air yang diminum berdua.',
         'Ramen disebut sebagai makanan teman Ken, jadi “tidak ada” salah.'],
        'Perhatikan siapa sebelum は: けんさん atau 友だち.'))
    qs.append(mq('Ada apa di dalam taman?', G('カフェ', 'レストラン', '銀行', '郵便局'), 0,
        ['Benar (tersurat). Teks terakhir: 公園の 中に カフェが あります. ' + ex('公園 の 中 に カフェ が あります 。', 'Di {中:dalam} {公園:taman} ada {カフェ:kafe}.'),
         'Restoran ada di depan stasiun, bukan di dalam taman. ' + ex('駅 の 前 に レストラン が あります 。', 'Di depan {駅:stasiun} ada {レストラン:restoran}.'),
         'Bank tidak disebut dalam teks ini; ia muncul di kelas arah (Kamis). ' + ex('銀行 は あそこ です 。', '{銀行:Bank} ada di sana.'),
         'Kantor pos tidak disebut dalam teks ini. ' + ex('郵便局 は 銀行 の 隣 です 。', '{郵便局:Kantor pos} di {隣:sebelah} {銀行:bank}.')],
        'Cari pola 〜の 中に 〜が あります pada kalimat terakhir.'))
    qs.append(mq('Berapa total harga makanan Ken dan temannya (kari + ramen)?', G('千五百円', '千円', '千六百円', '千三百円'), 0,
        ['Benar (tersirat). Kari 800 yen + ramen 700 yen = 1500 yen (千五百円). Teks tidak menyebut jumlahnya; kamu menghitung. ' + ex('千五百円 です 。', '{千五百円:1500 yen}.'),
         'Seribu yen kurang: 800 + 700 = 1500, bukan 1000. ' + ex('千円 です 。', '{千円:1000 yen}.'),
         'Seribu enam ratus yen salah hitung (lebih 100 yen). ' + ex('千六百円 です 。', '{千六百円:1600 yen}.'),
         'Seribu tiga ratus yen salah hitung (kurang 200 yen). ' + ex('千三百円 です 。', '{千三百円:1300 yen}.')],
        'Jumlahkan dua harga yang disebut: 八百円 + 七百円.'))
    qs.append(mq('Siapa yang makanannya lebih mahal?', ['Ken', 'Teman Ken', 'Harganya sama', 'Tidak bisa diketahui'], 0,
        ['Benar (tersirat). Kari Ken 800 yen, ramen teman 700 yen. “Lebih mahal” tidak ditulis; kamu membandingkan angkanya. ' + ex('カレー は 八百円 です 。', '{カレー:Kari} {八百円:800 yen}.'),
         'Ramen teman lebih murah (700 yen) daripada kari Ken (800 yen). ' + ex('ラーメン は 七百円 です 。', '{ラーメン:Ramen} {七百円:700 yen}.'),
         'Harganya berbeda: 800 dan 700 yen.',
         'Bisa diketahui: kedua harga disebut jelas di teks.'],
        'Bandingkan dua harga. Angka besar = lebih mahal.'))
    return [dict(t='html', html=h), dict(t='mcq', title='Reading: 5 soal (3 tersurat, 2 tersirat)', instr='Jawab berdasarkan teks di atas.', qs=qs)]


# =================== 3. VOCAB
def vocab():
    qs = []
    qs.append(mq('Apa arti ' + one('肉') + '?', ['daging', 'ikan', 'telur', 'roti'], 0,
        ['Benar. 肉 (にく niku) = daging. ' + ex('私 は 肉 を 食べます 。', '{私:Aku} {食べます:makan} {肉:daging}.'),
         '“Ikan” adalah 魚 (さかな sakana). ' + ex('魚 は おいしい です 。', '{魚:Ikan} {おいしい:enak}.'),
         '“Telur” adalah 卵 (たまご tamago). ' + ex('卵 を ふたつ ください 。', '{卵:Telur} {ふたつ:dua butir}, {ください:tolong}.'),
         '“Roti” adalah パン (pan). ' + ex('パン を 食べます 。', '{パン:Roti} {食べます:dimakan}.')],
        '肉 niku = daging; 魚 sakana = ikan. Keduanya kanji di luar 79 kanji N5, jadi diberi furigana.'))
    qs.append(mq('Kata Jepang untuk “telur” adalah …', G('卵', '魚', '水', 'お茶'), 0,
        ['Benar. 卵 (たまご tamago) = telur. ' + ex('卵 を ひとつ ください 。', '{卵:Telur} {ひとつ:satu}, {ください:tolong}.'),
         '魚 (さかな) = ikan, bukan telur. ' + ex('魚 を 食べます 。', '{魚:Ikan} {食べます:dimakan}.'),
         '水 (みず) = air putih. ' + ex('水 を ください 。', '{水:Air}, {ください:tolong}.'),
         'お茶 (おちゃ) = teh. ' + ex('お茶 を 飲みます 。', '{お茶:Teh} {飲みます:diminum}.')],
        '卵 tamago. Sering juga ditulis kana: たまご.'))
    qs.append(mq('Mana kalimat yang SALAH (kata kerja tidak cocok dengan bendanya)?', G('パン を 食べます 。', '水 を 飲みます 。', 'コーヒー を 食べます 。', 'ごはん を 食べます 。'), 2,
        ['Benar dan wajar: roti dimakan (食べます). ' + ex('パン を 食べます 。', '{パン:Roti} {食べます:dimakan}.'),
         'Benar dan wajar: air diminum (飲みます). ' + ex('水 を 飲みます 。', '{水:Air} {飲みます:diminum}.'),
         'Salah (jawaban). Kopi diminum, bukan dimakan. Yang benar: コーヒー を 飲みます. ' + ex('コーヒー を 飲みます 。', '{コーヒー:Kopi} {飲みます:diminum}.'),
         'Benar dan wajar: nasi dimakan. ' + ex('ごはん を 食べます 。', '{ごはん:Nasi} {食べます:dimakan}.')],
        '食べます = makan (padat); 飲みます = minum (cair).'))
    qs.append(mq('Mana yang BUKAN makanan atau minuman?', G('パン', '卵', '駅', 'お茶'), 2,
        ['パン (roti) adalah makanan. ' + ex('パン を 食べます 。', '{パン:Roti} {食べます:dimakan}.'),
         '卵 (telur) adalah makanan. ' + ex('卵 を 食べます 。', '{卵:Telur} {食べます:dimakan}.'),
         'Benar. 駅 (えき) = stasiun, sebuah tempat. ' + ex('駅 は どこ です か 。', '{駅:Stasiun} {どこ:di mana}?'),
         'お茶 (teh) adalah minuman. ' + ex('お茶 を 飲みます 。', '{お茶:Teh} {飲みます:diminum}.')],
        'Kelompokkan: makanan, minuman, tempat.'))
    qs.append(mq('Kamu ingin minta dua kopi. Kalimat yang tepat:', G('コーヒー を ふたつ ください 。', 'コーヒー を ひとつ ください 。', 'コーヒー は ふたつ ください 。', 'コーヒー を ふたつ です 。'), 0,
        ['Benar. Benda + を + jumlah + ください. ' + ex('コーヒー を ふたつ ください 。', '{コーヒー:Kopi} {ふたつ:dua}, {ください:tolong}.'),
         'ひとつ = satu, bukan dua. ' + ex('コーヒー を ひとつ ください 。', '{コーヒー:Kopi} {ひとつ:satu}, {ください:tolong}.'),
         'Meminta sesuatu memakai を, bukan は. ' + ex('パン を ください 。', '{パン:Roti}, {ください:tolong}.'),
         'です tidak dipakai untuk meminta; pakai ください.'],
        'ひとつ = 1, ふたつ = 2. Pesan: を + angka + ください.'))
    qs.append(mq('Lawan kata ' + one('近い') + ' (dekat) adalah …', G('遠い', '隣', '右', '角'), 0,
        ['Benar. 遠い (とおい) = jauh. ' + ex('家 は 駅 から 遠い です 。', '{家:Rumah} {遠い:jauh} dari {駅:stasiun}.'),
         '隣 (となり) = sebelah, kata benda posisi. ' + ex('銀行 の 隣 です 。', '{隣:Sebelah} {銀行:bank}.'),
         '右 (みぎ) = kanan, bukan lawan dari dekat. ' + ex('交番 は 右 です 。', '{交番:Pos polisi} di {右:kanan}.'),
         '角 (かど) = sudut jalan. ' + ex('角 を 曲がります 。', 'Belok di {角:sudut}.')],
        '近い chikai (dekat) lawan 遠い tooi (jauh).'))
    qs.append(mq('Lawan kata ' + one('右') + ' (kanan) adalah …', G('左', '前', '近い', 'まっすぐ'), 0,
        ['Benar. 左 (ひだり) = kiri. ' + ex('郵便局 は 左 です 。', '{郵便局:Kantor pos} di {左:kiri}.'),
         '前 (まえ) = depan, bukan lawan kanan. ' + ex('駅 の 前 です 。', 'Di {前:depan} {駅:stasiun}.'),
         '近い = dekat, kata sifat. ' + ex('駅 は 近い です 。', '{駅:Stasiun} {近い:dekat}.'),
         'まっすぐ = lurus, bukan arah kiri atau kanan. ' + ex('まっすぐ 行きます 。', '{まっすぐ:Jalan lurus}.')],
        '右 migi dan 左 hidari. Ingat 右 punya kotak 口.'))
    qs.append(mq('Lengkapi: 次 の 駅 で バス を ＿＿ 。 (turun)', G('降ります', '乗ります', '曲がります', '食べます'), 0,
        ['Benar. 降ります (おります) = turun dari kendaraan: バスを 降ります. ' + ex('駅 で 電車 を 降ります 。', 'Turun dari {電車:kereta} di {駅:stasiun}.'),
         '乗ります = naik; kendaraan yang dinaiki memakai に. ' + ex('バス に 乗ります 。', '{乗ります:Naik} {バス:bus}.'),
         '曲がります = belok, dipakai pada sudut jalan. ' + ex('角 を 右 に 曲がります 。', '{曲がります:Belok} {右:kanan} di {角:sudut}.'),
         '食べます = makan, tidak cocok dengan bus. ' + ex('パン を 食べます 。', '{食べます:Makan} {パン:roti}.')],
        'Kendaraan + に + 乗ります (naik); kendaraan + を + 降ります (turun).'))
    qs.append(mq('Kata Jepang untuk “kantor pos” adalah …', G('郵便局', '銀行', '交番', '駅'), 0,
        ['Benar. 郵便局 (ゆうびんきょく) = kantor pos. ' + ex('郵便局 は 銀行 の 隣 です 。', '{郵便局:Kantor pos} di {隣:sebelah} {銀行:bank}.'),
         '銀行 (ぎんこう) = bank. ' + ex('銀行 は あそこ です 。', '{銀行:Bank} ada di sana.'),
         '交番 (こうばん) = pos polisi. ' + ex('交番 で 道 を 聞きます 。', 'Bertanya {道:jalan} di {交番:pos polisi}.'),
         '駅 (えき) = stasiun. ' + ex('駅 は どこ です か 。', '{駅:Stasiun} {どこ:di mana}?')],
        '郵便局 yuubinkyoku (6 ketukan). Tambahan di luar 15 kata inti kelas Kamis.'))
    qs.append(mq('Bacaan ' + one('角') + ' yang benar:', ['かど (kado)', 'すみ (sumi)', 'つの (tsuno)', 'かく (kaku)'], 0,
        ['Benar. 角 dibaca かど bila berarti sudut jalan atau tikungan. ' + ex('角 を 右 に 曲がります 。', 'Belok {右:kanan} di {角:sudut}.'),
         'すみ dipakai untuk “pojok ruangan” (隅), bukan 角 di sini.',
         'つの (tsuno) = tanduk (角 juga bisa dibaca begitu), tetapi bukan arti “sudut jalan”.',
         'かく (kaku) adalah bacaan on-yomi dalam kata lain (mis. 三角), bukan bacaan 角 untuk tikungan jalan.'],
        'Kanji sama bisa punya beberapa bacaan. Untuk tikungan jalan: かど.'))
    mcq = dict(t='mcq', title='Pilihan ganda: kosakata makan-minum dan naik kereta-arah', instr='Pilih satu jawaban. Pembahasan muncul setelah menjawab.', qs=qs)
    fills = []

    def fl(dsl, hint, ans, show, e, tip=None):
        d = dict(q=S(dsl).glyph(), ans=ans, show=show, e=e, hint=hint)
        if tip: d['tip'] = tip
        fills.append(d)
    fl('私 は ___|＿ を 飲みます 。', 'teh; kana, romaji, atau kanji', ['おちゃ', 'ocha', 'お茶'], 'おちゃ ocha (お茶)', '“Teh” = ' + hw('お茶') + '. ' + ex('お茶 を ください 。', '{お茶:Teh}, {ください:tolong}.'), 'お茶 = teh (awalan お sopan).')
    fl('コーヒー は ___|＿ です か 。', 'berapa (harga); kana atau romaji', ['いくら', 'ikura'], 'いくら ikura', 'Kata tanya harga = ' + hw('いくら') + '. ' + ex('コーヒー は いくら です か 。', '{コーヒー:Kopi} {いくら:berapa} harganya?'), 'いくら = berapa harganya.')
    fl('パン を ___|＿ ください 。', 'dua buah; kana atau romaji', ['ふたつ', 'futatsu'], 'ふたつ futatsu', '“Dua buah” = ' + hw('ふたつ') + '. ' + ex('パン を ふたつ ください 。', '{パン:Roti} {ふたつ:dua}, {ください:tolong}.'), 'ひとつ 1, ふたつ 2. つ dibaca tsu.')
    fl('ごはん は ___|＿ です 。', 'enak; kana atau romaji', ['おいしい', 'oishii'], 'おいしい oishii', '“Enak” = ' + hw('おいしい') + '. ' + ex('ごはん は おいしい です 。', '{ごはん:Nasinya} {おいしい:enak}.'), 'おいしい: oi-shi-i, dua i di akhir.')
    fl('交番 は ___|＿ です 。', 'kanan (lawan 左); kana, romaji, atau kanji', ['みぎ', 'migi', '右'], 'みぎ migi (右)', '“Kanan” = ' + hw('右') + '. ' + ex('交番 は 右 です 。', '{交番:Pos polisi} di {右:kanan}.'), '右 migi lawan 左 hidari.')
    return [mcq, dict(t='fill', title='Isian: kosakata', instr='Ketik kana, romaji, atau kanji, lalu Periksa.', qs=fills)]


# =================== 4. PELAFALAN
def audio_html(f):
    return ('<audio controls preload="metadata" src="audio/%s" style="width:100%%;min-width:200px"></audio><br><a class="dl" href="audio/%s" download>Unduh mp3</a>') % (f, f)


def rd(sf, ro, arti): return [sf, ro, arti, FIX.get(sf, 0)]


def pron():
    rows = [
        ('Vokal panjang (こう, とお, ー, いい)', ['コーヒー', '交番', '遠い', 'おいしい'],
         'Vokal panjang = dua ketukan penuh: ko-o-hi-i, ko-o-ban, to-o-i, o-i-shi-i. Dipendekkan = kata berbeda atau tidak jelas.', 'r10-ja-fitur1.mp3'),
        ('っ kecil (jeda sebelum konsonan)', ['切符', 'まっすぐ'],
         'っ = satu ketukan hening sebelum konsonan: kip-pu, mas-sugu. Bandingkan きっぷ (kippu, tiket) dengan きふ (kifu, sumbangan) tanpa jeda.', 'r10-ja-fitur2.mp3'),
        ('Bunyi ん', ['電車', '銀行', 'パン'],
         'ん ketukan sendiri. Sebelum b/p/m terdengar “m”, sebelum k/g terdengar “ng” (gin-kou), di akhir kata tahan satu ketukan (pan).', 'r10-ja-fitur3.mp3'),
        ('ゃ ゅ ょ kecil (しゃ, ゆ, きょ)', ['電車', '郵便局'],
         'Kana kecil menyatu dengan huruf di depannya: しゃ = sha (satu ketukan), きょ = kyo (satu ketukan). Jangan dipecah: den-sha, bukan den-shi-ya.', 'r10-ja-fitur4.mp3'),
        ('つ dan ふ', ['ひとつ', 'ふたつ'],
         'つ = ts (bukan “tu”); ふ = bunyi antara h dan f, bibir hanya sedikit dirapatkan.', 'r10-ja-fitur5.mp3'),
    ]
    h = ('<h3 lang="id">Bunyi dan tekanan yang perlu dijaga</h3><p class="instr" lang="id">Tiap baris punya audio contoh cara ngomongnya: dengarkan, lalu tirukan saat jeda. (Pitch accent belum diuji di evaluasi ini.)</p>'
         '<style>@media(max-width:600px){.tw table.pt{min-width:0}.pt thead{display:none}.pt tr{display:block;padding:8px 0;border-top:1px solid var(--line)}.pt td{display:block;padding:3px 12px;min-width:0!important;white-space:normal!important}.pt td.w{font-size:1.05rem}}</style>'
         '<div class="tw"><table class="pt"><thead><tr><th>Fitur</th><th>Contoh</th><th>Catatan</th><th>Dengar</th></tr></thead><tbody>')
    for ft, exs, note, f in rows:
        h += '<tr><td class="w">%s</td><td><span class="gph">%s</span></td><td class="mn">%s</td><td style="min-width:14rem">%s</td></tr>' % (ft, '<br>'.join(one(e) for e in exs), note, audio_html(f))
    s6 = ['私 は コーヒー を 飲みます 。', '駅 へ 行きます 。', '駅 は どこ です か 。']
    h += '<tr><td class="w">Partikel は, へ, を dibaca wa, e, o</td><td><span class="gph">%s</span></td><td class="mn">は, へ, を sebagai partikel dibaca wa, e, o (watashi wa, eki e, koohii o). Di dalam kata, は tetap ha dan へ tetap he.</td><td style="min-width:14rem">%s</td></tr>' % ('<br>'.join(S(x).glyph() for x in s6), audio_html('r10-ja-fitur6.mp3'))
    h += '</tbody></table></div>'
    tabel = dict(t='html', html=h)

    def item(w, m, rds, n, a):
        return dict(w=w, m=m, rd=rds, n=n, a=a)
    p1 = dict(t='pron', title='Dengar lalu tirukan: 8 kata minggu ini', instr='Setiap audio: kata, jeda, kalimat contoh, jeda untuk menirukan, lalu kata sekali lagi. Putar ulang sesukamu.', items=[
        dict(w='Semua kata berurutan', m='listen and repeat penuh', n='Satu file: tiap kata dan kalimat contoh, lalu jeda untuk menirukan.', a='audio/r10-ja-semua.mp3'),
        item(one('コーヒー'), 'kopi', [rd('コーヒー', 'koohii', 'kopi')], 'Dibaca ko-o-hi-i (4 ketukan). Contoh: コーヒーを ください.', 'audio/r10-ja-w01.mp3'),
        item(one('おいしい'), 'enak', [rd('おいしい', 'oishii', 'enak')], 'o-i-shi-i: dua i di akhir ditahan. Contoh: ごはんは おいしいです.', 'audio/r10-ja-w02.mp3'),
        item(one('切符'), 'tiket', [rd('切符', 'kippu (きっぷ)', 'tiket')], 'Jeda satu ketukan sebelum p: kip-pu. Contoh: きっぷを ください.', 'audio/r10-ja-w03.mp3'),
        item(one('まっすぐ'), 'lurus', [rd('まっすぐ', 'massugu', 'lurus')], 'Jeda sebelum s: mas-sugu. Contoh: まっすぐ いきます.', 'audio/r10-ja-w04.mp3'),
        item(one('電車'), 'kereta', [rd('電車', 'densha (でんしゃ)', 'kereta')], 'しゃ satu ketukan: den-sha. Contoh: でんしゃに のります.', 'audio/r10-ja-w05.mp3'),
        item(one('交番'), 'pos polisi', [rd('交番', 'kouban (こうばん)', 'pos polisi')], 'こう dibaca ko-o: koo-ban. Contoh: こうばんで みちを ききます.', 'audio/r10-ja-w06.mp3'),
        item(one('郵便局'), 'kantor pos', [rd('郵便局', 'yuubinkyoku (ゆうびんきょく)', 'kantor pos')], '6 ketukan: yu-u-bi-n-kyo-ku. Contoh: ゆうびんきょくは ぎんこうの となりです.', 'audio/r10-ja-w07.mp3'),
        item(one('レストラン'), 'restoran', [rd('レストラン', 'resutoran', 'restoran')], 'su hampir tanpa vokal (res’toran); ん di akhir tahan satu ketukan. Contoh: ここは レストランです.', 'audio/r10-ja-w08.mp3'),
    ])
    p2 = dict(t='pron', title='Pasangan bunyi mirip', instr='Dengarkan perbedaannya, lalu tirukan. Tiap kata diikuti kalimat pendek.', items=[
        item('<br>'.join(one(x) for x in ['ひとつ', 'ふたつ']), 'hitotsu vs futatsu', [rd('ひとつ', 'hitotsu', 'satu buah'), rd('ふたつ', 'futatsu', 'dua buah')], 'Beda di awal: hi- dan fu-; keduanya berakhiran つ (tsu).', 'audio/r10-ja-pair1.mp3'),
        item('<br>'.join(one(x) for x in ['食べます', '飲みます']), 'tabemasu vs nomimasu', [rd('食べます', 'tabemasu (たべます)', 'makan'), rd('飲みます', 'nomimasu (のみます)', 'minum')], 'Sama-sama berakhiran ます (su hampir tak terdengar), sering tertukar maknanya.', 'audio/r10-ja-pair2.mp3'),
        item('<br>'.join(one(x) for x in ['乗ります', '降ります']), 'norimasu vs orimasu', [rd('乗ります', 'norimasu (のります)', 'naik'), rd('降ります', 'orimasu (おります)', 'turun')], 'Hanya beda no- dan o-: dengarkan huruf pertama.', 'audio/r10-ja-pair3.mp3'),
    ])
    chk = dict(t='pron', title='Daftar periksa pelafalan', instr='Penilaian mandiri, bukan penilaian suara otomatis.', items=[], check=[
        'Saya mengucap コーヒー dan 交番 dengan vokal panjang (dua ketukan penuh).',
        'Saya mengucap っ di 切符 dan まっすぐ sebagai jeda satu ketukan sebelum konsonan.',
        'Saya mengucap しゃ di 電車 dan きょ di 郵便局 sebagai satu ketukan, tidak dipecah.',
        'Saya mengucap は, へ, を sebagai wa, e, o saat menjadi partikel (駅へ 行きます).',
        'Saya membedakan ひとつ (hitotsu) dari ふたつ (futatsu), serta 食べます dari 飲みます.',
        'Saya bisa menirukan: すみません、切符を ください。 dan 駅は どこですか。'])
    qs = []
    qs.append(mq('Berapa ketukan (mora) pada ' + one('レストラン') + ' (れすとらん)?', ['5 (re-su-to-ra-n)', '4', '6', '3'], 0,
        ['Benar. れ・す・と・ら・ん = 5 ketukan; ん dihitung satu ketukan sendiri. ' + ex('ここ は レストラン です 。', '{ここ:Di sini} {レストラン:restoran}.'),
         '4 ketukan melewatkan ん atau salah satu suku kata.',
         '6 ketukan terlalu banyak; tidak ada vokal panjang atau っ di kata ini.',
         '3 ketukan terlalu sedikit: ada lima kana.'],
        'Hitung per kana; ん = 1 ketukan.'))
    qs.append(mq('Bagaimana ' + one('交番') + ' dibaca?', ['koo-ban (ko ditahan dua ketukan)', 'ko-ban (o pendek)', 'ko-u-ban dengan u jelas', 'kon-ban'], 0,
        ['Benar. こう dibaca ko-o. 4 ketukan: ko-o-ba-n. ' + ex('交番 で 道 を 聞きます 。', 'Bertanya {道:jalan} di {交番:pos polisi}.'),
         'o pendek mengubah ketukan; こう bukan こ.',
         'う setelah お tidak dibaca u yang jelas; ia hanya memanjangkan o.',
         'Tidak ada ん setelah こ.'],
        'おう dan おお sama-sama dibaca o panjang.'))
    qs.append(mq('Pada ' + S('駅 へ 行きます 。').glyph() + ', huruf へ dibaca …', ['e', 'he', 'fe', 'ge'], 0,
        ['Benar. へ sebagai partikel arah dibaca e (eki e ikimasu). ' + ex('駅 へ 行きます 。', 'Pergi ke {駅:stasiun}.'),
         'he adalah bacaan へ di dalam kata (mis. へや heya = kamar), bukan sebagai partikel.',
         'fe tidak ada pada へ.',
         'ge tidak ada; へ tidak bersuara.'],
        'は → wa, へ → e, を → o hanya sebagai partikel.'))
    qs.append(mq('Berapa ketukan pada ' + one('遠い') + ' (とおい)?', ['3 (to-o-i)', '2', '4', '1'], 0,
        ['Benar. と・お・い = 3 ketukan; おお = vokal panjang (dua ketukan). ' + ex('家 は 遠い です 。', '{家:Rumah} {遠い:jauh}.'),
         '2 ketukan memendekkan o panjang.',
         '4 ketukan terlalu banyak.',
         '1 ketukan tidak mungkin; ada tiga kana.'],
        'おお dan おう = dua ketukan.'))
    qs.append(mq('Berapa ketukan pada ' + one('郵便局') + ' (ゆうびんきょく)?', ['6 (yu-u-bi-n-kyo-ku)', '5', '7', '4'], 0,
        ['Benar. ゆ・う・び・ん・きょ・く = 6 ketukan; きょ satu ketukan, ん satu ketukan. ' + ex('郵便局 は 銀行 の 隣 です 。', '{郵便局:Kantor pos} di {隣:sebelah} {銀行:bank}.'),
         '5 ketukan melewatkan う atau ん.',
         '7 ketukan memecah きょ menjadi dua.',
         '4 ketukan terlalu sedikit.'],
        'ゃゅょ kecil tidak menambah ketukan; ん dan う menambah.'))
    qs.append(mq('Bunyi ' + one('ふ') + ' pada ' + one('ふたつ') + ' paling mendekati …', ['antara h dan f, bibir hanya sedikit dirapatkan', 'f Inggris, gigi atas menggigit bibir bawah', 'p dengan bibir menutup rapat', 'b yang bersuara'], 0,
        ['Benar. ふ (fu) adalah bunyi antara h dan f yang lembut, tanpa gigi menggigit bibir. ' + ex('コーヒー を ふたつ ください 。', '{コーヒー:Kopi} {ふたつ:dua}, {ください:tolong}.'),
         'Itu f bahasa Inggris; ふ lebih lembut, tidak memakai gigi.',
         'p memakai bibir menutup rapat dan meledak; ふ tidak.',
         'b bersuara; ふ tidak bersuara.'],
        'ふ = bunyi di antara h dan f. つ = ts.'))
    mcq = dict(t='mcq', title='Soal pelafalan: ketukan dan bunyi', instr='Pilih satu jawaban.', qs=qs)
    return dict(tabel=tabel, p1=p1, p2=p2, chk=chk, mcq=mcq)


# =================== 5. GRAMMAR
def grammar():
    qs = []
    qs.append(mq('Partikel objek (benda yang dimakan): ' + S('パン ___|＿ 食べます 。').glyph(), G('を', 'は', 'に', 'で'), 0,
        ['Benar. を menandai objek langsung kata kerja: パンを 食べます. ' + ex('パン を 食べます 。', '{パン:Roti} {食べます:dimakan}.'),
         'は menandai topik, bukan objek langsung yang sedang dikenai kata kerja. ' + ex('私 は パン を 食べます 。', '{私:Aku} {パン:roti} {食べます:makan}.'),
         'に dipakai untuk tujuan atau tempat adanya benda, bukan objek kata kerja makan. ' + ex('駅 に 行きます 。', 'Pergi ke {駅:stasiun}.'),
         'で menandai alat atau tempat kegiatan, bukan benda yang dimakan. ' + ex('レストラン で 食べます 。', 'Makan di {レストラン:restoran}.')],
        'Benda yang di-makan/diminum + を.'))
    qs.append(mq('Alat transportasi: ' + S('電車 ___|＿ 行きます 。').glyph(), G('で', 'を', 'が', 'の'), 0,
        ['Benar. で menandai alat: 電車で 行きます (pergi naik kereta). ' + ex('バス で 行きます 。', 'Pergi naik {バス:bus}.'),
         'を menandai objek, bukan alat. ' + ex('パン を 食べます 。', '{パン:Roti} {食べます:dimakan}.'),
         'が menandai subjek; tidak dipakai untuk alat.',
         'の menyambung dua kata benda (milik). ' + ex('銀行 の 隣 です 。', '{隣:Sebelah} {銀行:bank}.')],
        'Alat/cara: 〜で. Contoh: バスで, 電車で, 歩いて.'))
    qs.append(mq('Letak benda: ' + S('駅 の 前 ___|＿ 銀行 が あります 。').glyph(), G('に', 'で', 'を', 'は'), 0,
        ['Benar. に menandai tempat benda berada, dipasangkan dengan あります. ' + ex('駅 の 前 に 銀行 が あります 。', 'Di depan {駅:stasiun} ada {銀行:bank}.'),
         'で menandai tempat KEGIATAN (makan, bertanya), bukan tempat benda berada. ' + ex('交番 で 道 を 聞きます 。', 'Bertanya {道:jalan} di {交番:pos polisi}.'),
         'を menandai objek langsung; tidak cocok dengan あります.',
         'は menandai topik; letak benda memakai に.'],
        'Tempat + に + benda + が + あります.'))
    qs.append(mq('“Kantor pos di sebelah bank”: ' + S('郵便局 は 銀行 ___|＿ 隣 です 。').glyph(), G('の', 'を', 'に', 'で'), 0,
        ['Benar. A の 隣 = di sebelah A; の menyambung dua kata benda. ' + ex('郵便局 は 銀行 の 隣 です 。', '{郵便局:Kantor pos} di {隣:sebelah} {銀行:bank}.'),
         'を tidak dipakai untuk menyambung kata benda posisi.',
         'に tidak menyambung dua kata benda; に menandai tempat/tujuan.',
         'で menandai tempat kegiatan atau alat.'],
        'A の 隣 / A の 前 / A の 後ろ.'))
    qs.append(mq('Titik awal dan akhir perjalanan: ' + S('家 ___|＿ 駅 まで 歩いて 十分 です 。').glyph(), G('から', 'まで', 'を', 'で'), 0,
        ['Benar. から = dari (titik awal); まで = sampai (titik akhir). ' + ex('家 から 駅 まで 歩いて 十分 です 。', 'Dari {家:rumah} sampai {駅:stasiun} {歩いて:jalan kaki} {十分:10 menit}.'),
         'まで sudah dipakai untuk titik akhir (駅 まで); titik awal memakai から.',
         'を menandai objek, bukan titik awal.',
         'で menandai alat atau tempat kegiatan.'],
        'Awal から, akhir まで.'))
    qs.append(mq('Susunan yang benar: “Belok kanan di sudut jalan.”', G('角 を 右 に 曲がります 。', '右 を 角 に 曲がります 。', '角 に 右 を 曲がります 。', '曲がります 角 を 右 に 。'), 0,
        ['Benar. Pola: 角 を 右 に 曲がります (sudut + を, arah + に, kata kerja di akhir). ' + ex('角 を 左 に 曲がります 。', '{曲がります:Belok} {左:kiri} di {角:sudut}.'),
         'Partikel tertukar: 右 を 角 に tidak bermakna di sini.',
         'を dan に tertukar: sudut jalan memakai を, arah memakai に.',
         'Kata kerja harus di akhir kalimat bahasa Jepang.'],
        'Kata kerja selalu di akhir. 角 を (melewati sudut) + 右 に (ke kanan).'))
    qs.append(mq('Meminta menu dengan sopan:', G('すみません 、 メニュー を ください 。', 'すみません 、 メニュー は ください 。', 'すみません 、 メニュー を です 。', 'すみません 、 メニュー に ください 。'), 0,
        ['Benar. すみません (permisi) + benda + を + ください. ' + ex('すみません 、 切符 を ください 。', 'Permisi, {切符:tiket}, {ください:tolong}.'),
         'は tidak dipakai untuk meminta benda; pakai を.',
         'です tidak dipakai untuk meminta; pakai ください.',
         'に tidak menandai benda yang diminta.'],
        'Benda + を + ください. すみません membuatnya sopan.'))
    qs.append(mq('Bertanya letak stasiun: ' + S('駅 は ___|＿ です か 。').glyph(), G('どこ', 'いくら', '何', 'ひとつ'), 0,
        ['Benar. どこ = di mana. ' + ex('駅 は どこ です か 。', '{駅:Stasiun} {どこ:di mana}?'),
         'いくら = berapa (harga). ' + ex('コーヒー は いくら です か 。', '{コーヒー:Kopi} {いくら:berapa} harganya?'),
         '何 (なに) = apa. Tidak dipakai untuk menanyakan tempat.',
         'ひとつ = satu buah, bukan kata tanya.'],
        'どこ = tempat; いくら = harga.'))
    mcq = dict(t='mcq', title='Pilihan ganda: partikel, urutan kata, dan pola', instr='Pilih satu jawaban.', qs=qs)
    fills = []

    def fl(dsl, hint, ans, show, e, tip=None):
        d = dict(q=S(dsl).glyph(), ans=ans, show=show, e=e, hint=hint)
        if tip: d['tip'] = tip
        fills.append(d)
    fl('コーヒー ___|＿ 飲みます 。', 'partikel objek; hiragana atau romaji', ['を', 'o', 'wo'], 'を (dibaca o)', 'を menandai objek langsung. ' + ex('コーヒー を 飲みます 。', '{コーヒー:Kopi} {飲みます:diminum}.'))
    fl('バス ___|＿ 乗ります 。', 'partikel kendaraan; hiragana atau romaji', ['に', 'ni'], 'に (ni)', 'Kendaraan yang dinaiki memakai に. ' + ex('バス に 乗ります 。', '{乗ります:Naik} {バス:bus}.'), 'に + 乗ります; を + 降ります.')
    fl('駅 は ___|＿ です か 。', 'di mana; hiragana atau romaji', ['どこ', 'doko'], 'どこ (doko)', 'どこ = di mana. ' + ex('駅 は どこ です か 。', '{駅:Stasiun} {どこ:di mana}?'))
    fl('駅 ___|＿ 銀行 まで 十分 です 。', 'dari; hiragana atau romaji', ['から', 'kara'], 'から (kara)', 'から = dari, まで = sampai. ' + ex('駅 から 銀行 まで 十分 です 。', 'Dari {駅:stasiun} sampai {銀行:bank} {十分:10 menit}.'))
    fl('角 を 右 ___|＿ 曲がります 。', 'partikel arah; hiragana atau romaji', ['に', 'ni'], 'に (ni)', 'Arah belok memakai に. ' + ex('角 を 右 に 曲がります 。', '{曲がります:Belok} {右:kanan} di {角:sudut}.'))
    return [mcq, dict(t='fill', title='Isian: partikel dan kata tanya', instr='Ketik hiragana atau romaji, lalu Periksa.', qs=fills)]


# =================== 6. WRITING
def writing():
    m = S('土曜日 、 私 は バス で 駅 へ 行きます 。 レストラン は 駅 の 隣 に あります 。 私 は カレー を ひとつ ください 。 カレー は おいしい です 。')
    tr = '{土曜日:Hari Sabtu}, {私:aku} pergi ke {駅:stasiun} naik {バス:bus}. {レストラン:Restorannya} ada di {隣:sebelah} {駅:stasiun}. {私:Aku} minta satu {カレー:kari}, {ください:tolong}. Karinya {おいしい:enak}.'
    tr = m.tr(tr) if True else tr
    prompt = ('Ceritakan satu kali makan di restoran dekat stasiun dalam 3 sampai 6 kalimat sederhana: (1) pergi naik apa (〜で 行きます), (2) letak restoran (〜の 隣 / 前 に あります), (3) kamu minta apa (〜を ください), (4) satu kalimat pendapat (おいしい です).')
    copy = ('Tingkat: JLPT N5 (Jepang, Fase 1)\nKelas: Evaluasi Minggu 13 Desember 2026 (Review 10), bagian Writing\nSoal: ' + prompt + '\n\nJawaban saya:\n{{ANSWER}}\n\n'
            'Tolong koreksi jawaban saya: tunjukkan setiap kesalahan beserta alasannya, tuliskan versi perbaikannya (kana plus romaji), beri skor per kriteria (isi, pola, kosakata, tulisan dan tanda baca), dan beri 3 catatan prioritas untuk latihan berikutnya.')
    return dict(t='writing', title='Writing: makan di restoran dekat stasiun', level='JLPT N5: 3 sampai 6 kalimat sederhana', prompt=prompt,
        placeholder='Contoh awal: 土曜日、私は バスで 駅へ 行きます。',
        checks=[dict(label='3 sampai 6 kalimat', kind='sent', min=3, max=6),
                dict(label='Menyebut kendaraan: 〜で 行きます / いきます', kind='re', re='で.*(行きます|いきます|行く|いきます)'),
                dict(label='Menyebut letak: 隣 / 前 + に + あります', kind='re', re='(隣|となり|前|まえ).*(あります)'),
                dict(label='Meminta sesuatu dengan ください', kind='re', re='ください'),
                dict(label='Memakai を (benda + を)', kind='re', re='を'),
                dict(label='Ada pendapat: おいしい', kind='re', re='おいしい'),
                dict(label='Diakhiri tanda baca 。 ！ ？', kind='end')],
        model=m.glyph() + '<br><span class="ir tr" lang="id">' + tr + '</span><br><span class="ir">' + m.ro + '</span>',
        modelplain=m.jp,
        rubric=['Isi (2 poin): kendaraan, letak restoran, permintaan makanan/minuman, dan satu pendapat.',
                'Pola (2 poin): 〜で 行きます (alat), 〜の 隣 に あります (letak), 〜を ください (meminta), kata kerja di akhir kalimat.',
                'Kosakata (1 poin): kata dari kelas minggu ini (レストラン, 駅, バス, 電車, 隣, ごはん, カレー, おいしい, ください).',
                'Tulisan dan tanda baca (1 poin): kana atau kanji tepat; tiap kalimat diakhiri 。 atau ？.'],
        copy=copy)


# =================== 7. KALIMAT VOCAB
KAL = [
    dict(sf='魚', ar='ikan', cls='kata benda', ctx='Kamu di restoran dan ingin bilang bahwa kamu makan ikan.', re='魚|さかな|sakana', minc=6,
         model='私 は 魚 を 食べます 。', tr='{私:Aku} {食べます:makan} {魚:ikan}.', note='Makanan + を + 食べます. 魚 (さかな) tidak diminum, jadi bukan 飲みます.', err='魚 を 飲みます (ikan dimakan: 食べます; 飲みます hanya untuk minuman).'),
    dict(sf='飲みます', ar='minum', cls='kata kerja', ctx='Ceritakan apa yang kamu minum di pagi hari.', re='飲みます|のみます|nomimasu|飲み|のみ', minc=7,
         model='朝 、 私 は コーヒー を 飲みます 。', tr='{朝:Pagi} {私:aku} {飲みます:minum} {コーヒー:kopi}.', note='Minuman + を + 飲みます. Kata kerja ditaruh di akhir kalimat.', err='コーヒー に 飲みます (benda yang diminum memakai を, bukan に).'),
    dict(sf='遠い', ar='jauh', cls='kata sifat い', ctx='Ceritakan bahwa rumahmu jauh dari stasiun.', re='遠い|とおい|tooi', minc=6,
         model='私 の 家 は 駅 から 遠い です 。', tr='{家:Rumah}{私:ku} {遠い:jauh} dari {駅:stasiun}.', note='A は B から 遠い です = A jauh dari B. Lawannya 近い (dekat).', err='家 は 遠い ます (kata sifat い memakai です, bukan ます).'),
    dict(sf='角', ar='sudut jalan, tikungan', cls='kata benda', ctx='Seorang turis bertanya jalan. Katakan bahwa ia harus belok kiri di sudut.', re='角|かど|kado', minc=7,
         model='角 を 左 に 曲がります 。', tr='{角:Sudut} {左:kiri} {曲がります:belok}.', note='角 を 〜 に 曲がります: sudut + を, arah + に. Kata kerja di akhir.', err='角 に 左 を 曲がります (sudut memakai を, arah memakai に).'),
    dict(sf='降ります', ar='turun (dari kendaraan)', cls='kata kerja', ctx='Ceritakan bahwa kamu turun dari kereta di stasiun berikutnya.', re='降ります|おります|orimasu|降り|おり', minc=7,
         model='次 の 駅 で 電車 を 降ります 。', tr='{次:Berikutnya} {駅:stasiun} {電車:kereta} {降ります:turun}.', note='Turun dari kendaraan: kendaraan + を + 降ります. Tempat kegiatan memakai で.', err='電車 に 降ります (turun dari kendaraan memakai を; に dipakai untuk 乗ります).'),
]
ALLOWED = ('日一国人年大十二本中長出三時行見月後前生五間上東四今金九入学高円子外八六下来気小七山話女北午百書先名川千水半男西電校語土木聞食車何南万毎白天母火右読友左休父雨'
           '駅切符道近遠隣角交番乗降曲郵便局銀歩私分次公園魚肉卵朝飲手紙家')


def kalimat():
    items = []
    for k in KAL:
        v = S(k['sf'])
        ms = S(k['model'])
        tr = k['tr']
        trh = trs(ms, tr)
        wh = v.glyph() + ' <span lang="id">· %s <span class="ir">(%s)</span></span>' % (k['ar'], k['cls'])
        items.append(dict(sf=k['sf'], lab=v.glyph(), wh=wh, ctx=k['ctx'], re=k['re'], minc=k['minc'],
                          model='<span lang="ja">%s</span><br><span class="ir" lang="id">%s</span>' % (ms.glyph(), trh),
                          note=k['note'], err=k['err'], plain='%s (%s, %s)' % (k['sf'], k['ar'], k['cls'])))
    head = ('Tingkat: JLPT N5 (Jepang, Fase 1)\nKelas: Evaluasi Minggu 13 Desember 2026 (Review 10), bagian Kalimat Vocab (tema makan-minum dan naik kereta-arah)\n'
            'Latihan: buat SATU kalimat sederhana (N5) dalam bahasa Jepang untuk tiap kata vocab minggu ini (boleh memakai pola grammar minggu ini).\n')
    tail = ('\nTolong koreksi tiap kalimat saya: tunjukkan kesalahan beserta alasannya, tuliskan versi perbaikannya (kana plus romaji), beri skor per kriteria (kata target dipakai dengan tepat, pola dan urutan kata, kosakata N5, tulisan dan tanda baca), '
            'lalu beri 3 catatan prioritas untuk latihan berikutnya.')
    return dict(t='kalimat', title='Buat kalimat dari vocab minggu ini', level='JLPT N5: 5 kalimat, satu kata per soal',
                intro='Tulis SATU kalimat bahasa Jepang yang memakai kata target di tiap soal. Boleh juga memakai pola grammar minggu ini (を ください, を 食べます, で 行きます, の 隣 に あります, から…まで, を 曲がります). Cek mandiri hanya berupa centang per kriteria karena kalimat bebas tidak bisa dinilai benar/salah mutlak; hasil lengkapnya dikoreksi Claude lewat tombol salin di bawah.',
                items=items, allowed=ALLOWED, copy_head=head, copy_tail=tail)


# =================== RAKIT
def ro_dict():
    d = {}
    for sf, (kana, ro) in LX.items():
        d[sf] = [kana if re.search(r'[一-鿿]', sf) else '', ro]
        if kana: d.setdefault(kana, ['', ro])
    for k, v in jalib.PLAIN.items(): d.setdefault(k, ['', v])
    d.update({'っ': ['', 'tsu kecil'], 'ゃ': ['', 'ya'], 'ゅ': ['', 'yu'], 'ょ': ['', 'yo'], 'ー': ['', 'chōonpu'], 'ん': ['', 'n'], 'つ': ['', 'tsu'], 'ふ': ['', 'fu'],
              'しゃ': ['', 'sha'], 'きょ': ['', 'kyo'], 'ゆ': ['', 'yu'], '〜': ['', '〜'], '～': ['', '〜'], 'ぜ': ['', 'ze'], 'ご': ['', 'go'], 'はい': ['', 'hai'],
              'きふ': ['', 'kifu'], 'へや': ['', 'heya'], 'へ': ['', 'e'], 'を': ['', 'o'], 'は': ['', 'wa'], 'に': ['', 'ni'], 'で': ['', 'de'], 'の': ['', 'no'], 'が': ['', 'ga'],
              '行く': ['いく', 'iku'], '三角': ['さんかく', 'sankaku'], '隅': ['すみ', 'sumi'], 'すみ': ['', 'sumi'], 'つの': ['', 'tsuno'], 'かく': ['', 'kaku'], 'かど': ['', 'kado'],
              '出します': ['だします', 'dashimasu'], '行き': ['いき', 'iki'], '降り': ['おり', 'ori'], '乗り': ['のり', 'nori'], '飲み': ['のみ', 'nomi'], 'ます': ['', 'masu'], 'ください': ['', 'kudasai']})
    import ja1208_lib as L8
    for c in 'あいうえおかきくけこさしすせそたちつてとなにぬねのはひふへほまみむめもやゆよらりるれろわをんがぎぐげござじずぜぞだぢづでどばびぶべぼぱぴぷぺぽ':
        d.setdefault(c, ['', L8.romaji(c)])
    for c in 'アイウエオカキクケコサシスセソタチツテトナニヌネノハヒフヘホマミムメモヤユヨラリルレロワンガギグゲゴザジズゼゾダデドバビブベボパピプペポ':
        d.setdefault(c, ['', L8.romaji(c)])
    d.update({'・': ['', '·'], 'ある': ['', 'aru'], 'いい': ['', 'ii'], 'おう': ['', 'ou'], 'おお': ['', 'oo'], 'こう': ['', 'kou'], 'ちゅ': ['', 'chu'], 'おばあさん': ['', 'obaasan'], 'おばさん': ['', 'obasan'],
              'けん': ['', 'ken'], 'けんさん': ['', 'ken san'], '会社員': ['かいしゃいん', 'kaishain'], '口': ['くち', 'kuchi'], '四国めたん': ['', 'Shikoku Metan'], 'めたん': ['', 'metan'], 'ゆう': ['', 'yuu'], 'ばあ': ['', 'baa']})
    return d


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
    rows = [dict(label='Listening', key='listening-0', tip='putar ulang audio Listening 16 (Selasa) dan Listening 20 (Kamis); catat harga, jam, dan jumlah yang disebut.'),
            dict(label='Reading', key='reading-1', tip='baca ulang teks pelan-pelan; jumlahkan dan bandingkan harga, lalu catat siapa makan apa.'),
            dict(label='Vocab (pilihan ganda)', key='vocab-0', tip='buka lagi kartu Vocab 15 (makan dan minum) dan Vocab 19 (kereta dan arah).'),
            dict(label='Vocab (isian)', key='vocab-1', tip='ulangi kata お茶, いくら, ふたつ, おいしい, 右 beserta bacaannya.'),
            dict(label='Pelafalan', key='lafal-4', tip='dengarkan lagi tabel bunyi dan pasangan bunyi mirip di tab Pelafalan; hitung ketukan kata satu per satu.'),
            dict(label='Grammar (pilihan ganda)', key='grammar-0', tip='baca ulang pola di Grammar+Writing 15 (を ください, を 食べます) dan 19 (で 行きます, の 隣 に あります, から まで).'),
            dict(label='Grammar (isian)', key='grammar-1', tip='ulangi partikel を, に, で, から dan kata tanya どこ.')]
    ring_html = ('<h3 lang="id">Evaluasi Minggu: Jepang JLPT N5, minggu kedua</h3>'
                 '<p class="instr" lang="id">Pengulangan materi kelas Jepang pekan ini (Selasa 8 Desember dan Kamis 10 Desember 2026): makan dan minum (memesan di restoran, harga, を ください, を 食べます), serta naik kereta dan bertanya arah (で 行きます, の 隣 に あります, から … まで, を 曲がります). Soal semuanya baru, bukan soal kelas aslinya.</p>'
                 '<ul lang="id"><li>Listening: 5 soal baru dari audio Listening 16 dan 20.</li><li>Reading: satu teks pendek, 5 soal.</li><li>Vocab: 10 pilihan ganda dan 5 isian.</li><li>Pelafalan: tabel bunyi beraudio, audio kata, pasangan bunyi, daftar periksa, 6 soal.</li><li>Grammar: 8 pilihan ganda dan 5 isian.</li><li>Writing: 3 sampai 6 kalimat.</li><li>Kalimat Vocab: 5 kalimat dari vocab minggu ini (dikoreksi lewat Project Claude).</li></ul>')
    tabs[0]['blocks'] = [dict(t='html', html=ring_html), dict(t='sumry', title='Skor per bagian', instr='Writing, Kalimat Vocab, dan daftar periksa pelafalan tidak punya skor otomatis.', rows=rows)]
    sub = ('Evaluasi pengulangan, Minggu 13 Desember 2026. Jepang JLPT N5: materi Selasa 8 dan Kamis 10 Desember (makan dan minum; naik kereta dan bertanya arah). '
           'Semua tipe soal: Listening, Reading, Vocab, Pelafalan, Grammar, Writing, dan Kalimat Vocab.')
    how = ['Kerjakan tiap tab berurutan. Audio Listening dipakai ulang dari kelas Jepang pekan ini; audio Pelafalan dibuat baru. Romaji selalu tampil di bawah teks Jepang; tombol Furigana dan Terjemahan bisa dimatikan untuk menguji diri.',
           'Jawaban salah dibahas lengkap: kenapa pilihanmu salah, jawaban benar, contoh dengan warna per kata, dan tip.',
           'Lihat tab Ringkasan untuk skor per bagian dan bagian yang masih lemah (di bawah 70%). Writing dan Kalimat Vocab dikoreksi lewat Project Claude (tombol salin).']
    footer = ('Sumber/acuan: materi kelas Jepang pekan ini di repo ini (Listening 16 dan 20; Vocab 15 dan 19; Grammar+Writing 15 dan 19); batas kosakata dan kanji N5 mengikuti daftar Tanos (Jonathan Waller, tanos.co.uk, CC BY, lewat Bluskyo/JLPT_Vocabulary); '
              'kata di luar daftar (公園 kouen, カフェ kafe, 母 haha) ditandai tambahan. Daftar JLPT: Jonathan Waller, tanos.co.uk (CC BY). Audio baru (tabel bunyi, kata, pasangan bunyi): VOICEVOX:四国めたん. '
              'Audio Listening dipakai ulang dari kelas asalnya: Kokoro TTS, suara bawaan jf_alpha / jm_kumo (lewat misaki), dicek dengan ASR SenseVoice. Halaman dibuat dengan bantuan Claude.')
    data = {'tabs': tabs, 'ro': ro_dict()}
    shell = ROOT + '/vocab-9/2026-12/vocab-9_kamis_3_12_2026.html'
    os.makedirs(OUTD + '/audio', exist_ok=True)
    shell_data_page(shell, OUT, 'Review 10 · Jepang JLPT N5 · Evaluasi Minggu 13 Des 2026', 'Review 10: Jepang JLPT N5 · Evaluasi Minggu 13 Desember 2026', sub, how, footer, data)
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
