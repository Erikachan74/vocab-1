"""Evaluasi Minggu 6 Des 2026: Jepang JLPT N5 (review-6). Halaman data-shell + highlight per kata.
Jalankan: python3 ja1206_review.py  -> review-6/2026-12/review-6_minggu_6_12_2026.html (+ salin mp3 Listening ke audio/)."""
import sys, os, random, shutil
sys.path.insert(0, os.path.dirname(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'gen_review')); sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'gen_zh'))
import jalib
from jalib import *
import shell_patch

ROOT = '/home/claude/vocab-1'
OUTD = ROOT + '/review-6/2026-12'
OUT = OUTD + '/review-6_minggu_6_12_2026.html'
random.seed(20261206)
S = Sent


def shuf(opts, ans, why):
    perm = list(range(len(opts))); random.shuffle(perm)
    return [opts[i] for i in perm], perm.index(ans), [why[i] for i in perm]


def mq(q, opts, ans, why, tip, shuffle=True):
    if shuffle: opts, ans, why = shuf(opts, ans, why)
    return dict(q=q, opts=opts, ans=ans, why=why, tip=tip)


def G(*sents): return [s.glyph() for s in sents]


def one(dsl):  # glyph satu kata saja
    return S(dsl).glyph()


# ---------- audio Listening dipakai ulang
LA = {
    'l6': ('Selasa 1 Des · Listening 6 (salam dan perkenalan diri)', 'listening-6/2026-12/audio/l6-ja.mp3', '../../listening-6/2026-12/listening-6_selasa_1_12_2026.html'),
    'l10': ('Kamis 3 Des · Listening 10 (angka dan jam)', 'listening-10/2026-12/audio/l10-ja.mp3', '../../listening-10/2026-12/listening-10_kamis_3_12_2026.html'),
}
COPY = []


def aud(k):
    lab, src, page = LA[k]
    dst = 'r6-%s-ja.mp3' % k
    COPY.append((src, dst))
    return ('<span style="display:block;margin:0 0 10px"><b lang="id">%s</b><audio controls preload="metadata" src="audio/%s" style="display:block;width:100%%;margin:6px 0 2px"></audio>'
            '<a class="dl" href="audio/%s" download>Unduh mp3</a> · <a href="%s">transkrip di kelas aslinya</a></span>') % (lab, dst, dst, page)


# =================== 1. LISTENING
def listening():
    qs = []
    qs.append(mq(aud('l6') + 'Siapa yang pelajar dan siapa yang guru di percakapan Selasa?',
        ['Sato pelajar, Tanaka guru', 'Sato guru, Tanaka pelajar', 'Keduanya pelajar', 'Keduanya guru'], 0,
        ['Benar. Sato berkata 私は 学生です (saya pelajar); Tanaka menjawab いいえ、学生では ありません。先生です (bukan pelajar, saya guru). ' + ex(S('さとう さん は 学生 です 。'), '{さとう:Sato} adalah {学生:pelajar}.'),
         'Terbalik. Yang berkata 先生です adalah Tanaka, bukan Sato. ' + ex(S('たなか さん は 先生 です 。'), '{たなか:Tanaka} adalah {先生:guru}.'),
         'Tanaka justru menyangkal: 学生では ありません. ' + ex(S('先生 は 学生 では ありません 。'), '{先生:Guru} bukan {学生:pelajar}.'),
         'Sato menyebut dirinya 学生, bukan 先生. ' + ex(S('私 は 学生 です 。'), '{私:Saya} {学生:pelajar}.')],
        'Soal tersurat: dengarkan siapa yang mengucap 学生 dan siapa yang mengucap 先生. Jawaban Tanaka dimulai dengan いいえ (tidak).'))
    qs.append(mq(aud('l6') + 'Dari percakapan itu, apa yang bisa disimpulkan tentang Sato dan Tanaka?',
        ['Mereka baru pertama kali bertemu', 'Mereka teman lama', 'Mereka satu keluarga', 'Mereka sama-sama guru'], 0,
        ['Benar (tersirat). Tidak ada yang berkata “kami baru kenal”, tetapi keduanya mengucap はじめまして dan memperkenalkan nama. Itu hanya dilakukan pada pertemuan pertama. ' + ex(S('はじめまして 。 私 は さくら です 。'), '{はじめまして:Salam kenal}. {私:Saya} Sakura.'),
         'Teman lama tidak perlu memperkenalkan nama atau mengucap はじめまして; mereka cukup menyapa. ' + ex(S('たなか さん 、 こんにちは 。'), '{たなか:Tanaka}, {こんにちは:selamat siang}.'),
         'Tidak ada kata keluarga di percakapan, dan anggota keluarga tidak saling memperkenalkan diri dengan はじめまして.',
         'Hanya Tanaka yang guru; Sato mengaku pelajar. ' + ex(S('私 は 学生 です 。'), '{私:Saya} {学生:pelajar}.')],
        'Soal tersirat: salam pembuka perkenalan (はじめまして dan 私は ～です) adalah petunjuk pertemuan pertama.'))
    qs.append(mq(aud('l10') + 'Berapa lama lagi sampai pelajaran dimulai?',
        ['30 menit', '15 menit', '1 jam', '90 menit'], 0,
        ['Benar (tersirat). Sekarang 午前 九時半 (9.30), pelajaran 午前 十時 (10.00); selisihnya 30 menit. ' + ex(S('授業 は 午前 十時 です 。'), '{授業:Pelajaran} {午前:pagi} {十時:jam 10}.'),
         '15 menit tidak cocok: 9.30 ke 10.00 adalah setengah jam. Menit seperti 9.45 belum diajarkan dan tidak muncul di percakapan.',
         'Satu jam adalah selisih bila pelajaran jam 10.30. ' + ex(S('授業 は 十時半 です 。'), '{授業:Pelajaran} jam {十時半:10.30}.'),
         '90 menit adalah selisih bila pelajaran jam 11. ' + ex(S('授業 は 十一時 です 。'), '{授業:Pelajaran} jam {十一時:11}.')],
        'Catat dua jam yang disebut (九時半 dan 十時), lalu hitung selisihnya.'))
    opts = [S('九時半|くじはん|kujihan'), S('九時半|きゅうじはん|kyuujihan'), S('九時|くじ|kuji'), S('七時半|しちじはん|shichijihan')]
    qs.append(mq(aud('l10') + 'Bagaimana Tanaka mengucapkan “jam 9.30”?', G(*opts), 0,
        ['Benar. 九時 dibaca くじ (jam khusus) dan 半 = はん, jadi くじはん. ' + ex(S('今 九時半 です 。'), '{今:Sekarang} jam {九時半:9.30}.'),
         'きゅう hanya dipakai saat menghitung angka 九; untuk jam sembilan dipakai くじ. ' + ex(S('九 、 十 。'), '{九:Sembilan}, {十:sepuluh}.'),
         'くじ saja = jam 9.00; tidak ada はん di akhir, padahal Tanaka menyebut setengah jam.',
         'しちじはん = 7.30 (七時半). Percakapan menyebut jam sembilan. ' + ex(S('七時半 です 。'), 'Jam {七時半:7.30}.')],
        'Tiga jam punya bacaan khusus: よじ (4), しちじ (7), くじ (9). Tambah はん di belakangnya untuk setengah jam.'))
    opts = [S('ありがとうございます'), S('すみません'), S('さようなら'), S('はじめまして')]
    qs.append(mq(aud('l10') + 'Apa yang diucapkan Sato setelah Tanaka menyebut jam sekarang?', G(*opts), 0,
        ['Benar. Setelah mendengar “九時半”, Sato berkata ありがとう ございます. ' + ex(S('先生 、 ありがとうございます 。'), '{先生:Guru}, {ありがとうございます:terima kasih}.'),
         'すみません = maaf atau permisi, dipakai untuk memanggil atau meminta maaf. ' + ex(S('すみません 、 今 何時 ですか 。'), '{すみません:Permisi}, {今:sekarang} {何時:jam berapa}?'),
         'さようなら = selamat tinggal; percakapan belum berakhir saat itu. ' + ex(S('先生 、 さようなら 。'), '{先生:Guru}, {さようなら:selamat tinggal}.'),
         'はじめまして dipakai saat perkenalan pertama; di percakapan jam tidak ada perkenalan. ' + ex(S('はじめまして 。'), '{はじめまして:Salam kenal}.')],
        'Dengarkan kalimat Sato tepat sesudah jawaban jam. Sapaan sopan “terima kasih” = ありがとう ございます.'))
    return dict(t='mcq', title='Listening: 5 soal dari audio kelas Jepang minggu ini (3 tersurat, 2 tersirat)',
                instr='Putar audio di tiap soal (percakapan diputar dua kali, lalu pertanyaan kelas aslinya dibacakan; kerjakan soal yang tertulis di sini). Pembahasan muncul setelah menjawab. Transkrip lengkap ada di kelas aslinya (tautan di bawah audio).', qs=qs)


# =================== 2. READING
def reading():
    T = [
     (S('はじめまして 。 私 は アリ です 。'), '{はじめまして:Salam kenal}. {私:Saya} adalah {アリ:Ali}.'),
     (S('インドネシア人 です 。 学生 です 。'), '(Saya) {インドネシア人:orang Indonesia}. (Saya) {学生:pelajar}.'),
     (S('たなか さん は 先生 です 。 日本人 です 。'), '{たなか:Tanaka} adalah {先生:guru}. (Dia) {日本人:orang Jepang}.'),
     (S('さくら さん も 日本人 です 。 学生 です 。'), '{さくら:Sakura} juga {日本人:orang Jepang}. (Dia) {学生:pelajar}.'),
     (S('今 午前 八時半 です 。'), '{今:Sekarang} {午前:pagi} jam {八時半:8.30}.'),
     (S('授業 は 午前 九時 です 。'), '{授業:Pelajarannya} {午前:pagi} jam {九時:9}.'),
     (S('ありがとうございます 。 よろしくおねがいします 。'), '{ありがとうございます:Terima kasih}. {よろしくおねがいします:Mohon bantuannya}.'),
    ]
    h = ('<h3 lang="id">Bacaan: Pagi Hari Ali (JLPT N5)</h3><p class="instr" lang="id">Baca teks pendek ini (kata dan pola dari kelas minggu ini; インドネシア人 dan nama アリ adalah tambahan di luar kosakata N5), lalu jawab 5 soal. Tombol Kana, Romaji, dan Terjemahan di atas mengatur bantuan bacaan.</p>')
    for s, t in T:
        h += '<div class="exl"><div class="zhq">%s</div><div class="gloss tr" lang="id">%s</div></div>' % (s.glyph(), s.tr(t))
    qs = []
    opts = [S('たなか さん'), S('さとう さん'), S('さくら さん'), S('アリ さん')]
    qs.append(mq('Menurut teks, siapa yang guru?', G(*opts), 0,
        ['Benar (tersurat). Teks: たなかさんは 先生です。 ' + ex(S('たなか さん は 先生 です 。'), '{たなか:Tanaka} {先生:guru}.'),
         'さとうさん tidak muncul di teks ini (dia tokoh di kelas Listening). Orang yang disebut: アリ, たなか, さくら. ' + ex(S('さとう さん は 学生 です 。'), '{さとう:Sato} {学生:pelajar}.'),
         'さくらさん disebut 日本人 dan 学生, bukan 先生. ' + ex(S('さくら さん は 学生 です 。'), '{さくら:Sakura} {学生:pelajar}.'),
         'アリ memperkenalkan diri sebagai 学生, bukan 先生. ' + ex(S('私 は 学生 です 。'), '{私:Saya} {学生:pelajar}.')],
        'Cari kata 先生 lalu lihat nama sebelum は.'))
    opts = [S('午前 八時半'), S('午前 九時'), S('午後 八時半'), S('午前 八時')]
    qs.append(mq('Sekarang jam berapa menurut teks?', G(*opts), 0,
        ['Benar. Teks: 今 午前 八時半です (8.30 pagi). ' + ex(S('今 午前 八時半 です 。'), '{今:Sekarang} {午前:pagi} {八時半:8.30}.'),
         '午前九時 adalah jam pelajaran, bukan jam sekarang. ' + ex(S('授業 は 午前 九時 です 。'), '{授業:Pelajaran} {午前:pagi} {九時:jam 9}.'),
         '午後 = siang sampai malam, padahal teks menulis 午前 (pagi). ' + ex(S('午後 八時半 です 。'), '{午後:Malam} {八時半:8.30}.'),
         'Teks menyebut 八時半, bukan 八時: ada 半 (setengah). ' + ex(S('八時 です 。'), 'Jam {八時:8}.')],
        'Bedakan jam sekarang (今) dan jam pelajaran (授業). Perhatikan 午前 dan 半.'))
    qs.append(mq('Berapa menit lagi sampai pelajaran Ali dimulai?', ['30 menit', '15 menit', '1 jam', '1 jam 30 menit'], 0,
        ['Benar (tersirat). Sekarang 8.30, pelajaran 9.00; selisihnya 30 menit. Teks tidak menyebut angka itu; kamu menghitungnya. ' + ex(S('授業 は 九時 です 。'), '{授業:Pelajaran} jam {九時:9}.'),
         '15 menit tidak sesuai: 8.30 ke 9.00 adalah setengah jam.',
         'Satu jam berlaku bila pelajaran jam 9.30. ' + ex(S('九時半 です 。'), 'Jam {九時半:9.30}.'),
         '1,5 jam berlaku bila pelajaran jam 10. ' + ex(S('十時 です 。'), 'Jam {十時:10}.')],
        'Selisih jam: 9.00 − 8.30 = 30 menit. 半 = setengah jam.'))
    opts = [S('アリ'), S('たなか さん'), S('さくら さん')]
    qs.append(mq('Siapa yang BUKAN orang Jepang menurut teks?', G(*opts) + ['Ketiganya orang Jepang'], 0,
        ['Benar (tersirat). Teks menyebut アリ インドネシア人です; Tanaka dan Sakura disebut 日本人. Kata “bukan orang Jepang” tidak tertulis, harus disimpulkan. ' + ex(S('アリ さん は 日本人 では ありません 。'), '{アリ:Ali} bukan {日本人:orang Jepang}.'),
         'Tanaka disebut 日本人 dalam teks. ' + ex(S('たなか さん は 日本人 です 。'), '{たなか:Tanaka} {日本人:orang Jepang}.'),
         'Sakura disebut も 日本人 (juga orang Jepang). ' + ex(S('さくら さん も 日本人 です 。'), '{さくら:Sakura} juga {日本人:orang Jepang}.'),
         'Salah: Ali adalah インドネシア人, bukan 日本人. Jadi tidak benar bahwa ketiganya orang Jepang.'],
        'Cari kata kebangsaan tiap tokoh. も (juga) pada さくらさんも menyamakan Sakura dengan Tanaka.'))
    qs.append(mq('Siapa Sakura menurut teks?', ['Orang Jepang, pelajar', 'Orang Jepang, guru', 'Orang Indonesia, pelajar', 'Orang Indonesia, guru'], 0,
        ['Benar. Teks: さくらさんも 日本人です。学生です。 ' + ex(S('さくら さん も 日本人 です 。 学生 です 。'), '{さくら:Sakura} juga {日本人:orang Jepang}. {学生:Pelajar}.'),
         'Yang guru adalah Tanaka. Sakura berstatus 学生. ' + ex(S('たなか さん は 先生 です 。'), '{たなか:Tanaka} {先生:guru}.'),
         'Yang orang Indonesia adalah Ali. Sakura 日本人. ' + ex(S('私 は インドネシア人 です 。'), '{私:Saya} {インドネシア人:orang Indonesia}.'),
         'Bukan: Sakura bukan orang Indonesia dan bukan guru.'],
        'も pada さくらさんも berarti “juga”, merujuk ke 日本人 pada kalimat sebelumnya.'))
    return [dict(t='html', html=h), dict(t='mcq', title='Reading: 5 soal (3 tersurat, 2 tersirat)', instr='Jawab berdasarkan teks di atas.', qs=qs)]


# =================== 3. VOCAB
def vocab():
    qs = []
    qs.append(mq('Apa arti ' + one('午後') + '?', ['pagi (AM)', 'siang sampai malam (PM)', 'sekarang', 'setengah'], 1,
        ['午前 (ごぜん) yang berarti pagi. ' + ex(S('午前 九時 です 。'), '{午前:Pagi} jam {九時:9}.'),
         'Benar. 午後 = siang sampai malam, diletakkan sebelum jam. ' + ex(S('午後 三時 です 。'), '{午後:Siang} jam {三時:3}.'),
         '“Sekarang” adalah 今. ' + ex(S('今 何時 ですか 。'), '{今:Sekarang} {何時:jam berapa}?'),
         '“Setengah” adalah 半. ' + ex(S('九時半 です 。'), 'Jam {九時半:9.30}.')],
        '午前 = sebelum tengah hari, 午後 = sesudahnya. Keduanya ditaruh sebelum jam.'))
    qs.append(mq('Ucapan yang dipakai saat bertemu orang untuk pertama kali:', G(S('こんばんは'), S('はじめまして'), S('さようなら'), S('ありがとうございます')), 1,
        ['こんばんは = selamat malam, sapaan waktu, bukan perkenalan. ' + ex(S('さとう さん 、 こんばんは 。'), '{さとう:Sato}, {こんばんは:selamat malam}.'),
         'Benar. はじめまして = salam kenal, diucapkan saat pertama bertemu. ' + ex(S('はじめまして 。 私 は さとう です 。'), '{はじめまして:Salam kenal}. {私:Saya} Sato.'),
         'さようなら = selamat tinggal (saat berpisah). ' + ex(S('先生 、 さようなら 。'), '{先生:Guru}, {さようなら:selamat tinggal}.'),
         'ありがとうございます = terima kasih. ' + ex(S('先生 、 ありがとうございます 。'), '{先生:Guru}, {ありがとうございます:terima kasih}.')],
        'はじめまして biasanya diikuti 私は ～です dan ditutup よろしく おねがいします.'))
    qs.append(mq('Bacaan ' + one('八時') + ' (jam delapan):', ['はちじ (hachiji)', 'ばちじ (bachiji)', 'やじ (yaji)', 'はっじ (hajji)'], 0,
        ['Benar. 八 = はち, 時 = じ. Jam delapan tidak punya bacaan khusus. ' + ex(S('今 八時 です 。'), '{今:Sekarang} jam {八時:8}.'),
         'Bunyi awal 八 adalah h (は行), bukan b. Mengubah h menjadi b mengubah kata.',
         'や adalah bacaan lain; やじ tidak ada. Bacaan yang “bernama khusus” hanya よじ (4), しちじ (7), くじ (9). ' + ex(S('四時 です 。'), 'Jam {四時:4}.'),
         'はっじ salah: tidak ada bunyi kecil っ di 八時. Sebutan benar: ha-chi-ji (3 ketukan).'],
        'Hanya 4, 7, dan 9 yang istimewa. Jam lain: angka biasa + じ.'))
    qs.append(mq('Apa arti ' + one('授業') + '?', ['pelajaran, kelas', 'jam', 'guru', 'pelajar'], 0,
        ['Benar. 授業 (じゅぎょう) = pelajaran atau kelas. ' + ex(S('授業 は 九時 です 。'), '{授業:Pelajaran} jam {九時:9}.'),
         '“Jam” adalah 時. ' + ex(S('十二時 です 。'), 'Jam {十二時:12}.'),
         '“Guru” adalah 先生. ' + ex(S('たなか さん は 先生 です 。'), '{たなか:Tanaka} {先生:guru}.'),
         '“Pelajar” adalah 学生. ' + ex(S('私 は 学生 です 。'), '{私:Saya} {学生:pelajar}.')],
        '授業 adalah kata benda untuk kegiatan kelasnya; 先生 dan 学生 untuk orangnya.'))
    qs.append(mq('Kamu bertemu seseorang pada malam hari. Salam sopan yang tepat:', G(S('おはようございます'), S('こんにちは'), S('こんばんは'), S('さようなら')), 2,
        ['おはようございます = selamat pagi. ' + ex(S('先生 、 おはようございます 。'), '{先生:Guru}, {おはようございます:selamat pagi}.'),
         'こんにちは = selamat siang atau halo (waktu siang). ' + ex(S('さくら さん 、 こんにちは 。'), '{さくら:Sakura}, {こんにちは:selamat siang}.'),
         'Benar. こんばんは = selamat malam saat bertemu (は dibaca wa). ' + ex(S('さとう さん 、 こんばんは 。'), '{さとう:Sato}, {こんばんは:selamat malam}.'),
         'さようなら dipakai saat berpisah, bukan bertemu. ' + ex(S('先生 、 さようなら 。'), '{先生:Guru}, {さようなら:selamat tinggal}.')],
        'Tiga sapaan waktu: おはよう (pagi), こんにちは (siang), こんばんは (malam).'))
    qs.append(mq('Akhiran ' + one('さん') + ' dipakai:', ['di belakang nama orang lain (sopan)', 'di belakang namamu sendiri', 'di depan nama', 'di akhir kalimat tanya'], 0,
        ['Benar. さん menambah kesopanan pada nama orang lain. ' + ex(S('たなか さん は 先生 です 。'), '{たなか:Tanaka} {先生:guru}.'),
         'Salah: untuk diri sendiri tidak pakai さん. Betul: 私は さとうです, bukan 私は さとうさんです. ' + ex(S('私 は さとう です 。'), '{私:Saya} {さとう:Sato}.'),
         'さん selalu di belakang nama, tidak di depan.',
         'Akhir kalimat tanya memakai か, bukan さん. ' + ex(S('学生 ですか 。'), 'Apakah {学生:pelajar}?')],
        'さん = “Tuan/Nyonya/Saudara”; hanya untuk orang lain.'))
    qs.append(mq('“Orang Indonesia” dalam bahasa Jepang (kata tambahan di luar daftar N5):', G(S('インドネシア人'), S('日本人'), S('学生'), S('先生')), 0,
        ['Benar. インドネシア人 = インドネシア + 人 (orang). ' + ex(S('私 は インドネシア人 です 。'), '{私:Saya} {インドネシア人:orang Indonesia}.'),
         '日本人 = orang Jepang. ' + ex(S('たなか さん は 日本人 です 。'), '{たなか:Tanaka} {日本人:orang Jepang}.'),
         '学生 = pelajar (profesi), bukan kebangsaan. ' + ex(S('私 は 学生 です 。'), '{私:Saya} {学生:pelajar}.'),
         '先生 = guru (profesi), bukan kebangsaan. ' + ex(S('先生 は 日本人 です 。'), '{先生:Guru} {日本人:orang Jepang}.')],
        'Pola kebangsaan: nama negara + 人 (じん).'))
    qs.append(mq('Bacaan ' + one('十二時') + ' (jam dua belas):', ['じゅうにじ (juuniji)', 'じゅにじ (juniji)', 'じゅうじ (juuji)', 'にじゅうじ (nijuuji)'], 0,
        ['Benar. 十 = じゅう, 二 = に, 時 = じ: じゅうにじ. ' + ex(S('十二時 です 。'), 'Jam {十二時:12}.'),
         'じゅ + にじ: vokal panjang じゅう hilang (u kedua), padahal wajib dua ketukan.',
         'じゅうじ = jam 10 (十時), tanpa に. ' + ex(S('十時 です 。'), 'Jam {十時:10}.'),
         'にじゅうじ salah urutan: 十二 = “sepuluh dua”, bukan “dua sepuluh”.'],
        'Jam 11 dan 12: じゅう + angka + じ → じゅういちじ, じゅうにじ.'))
    qs.append(mq(one('すみません') + ' paling tepat dipakai saat:', ['meminta maaf atau permisi', 'berpamitan', 'berkenalan', 'menjawab “ya”'], 0,
        ['Benar. すみません = maaf, permisi (juga untuk memanggil orang). ' + ex(S('すみません 、 今 何時 ですか 。'), '{すみません:Permisi}, {今:sekarang} {何時:jam berapa}?'),
         'Berpamitan memakai さようなら. ' + ex(S('先生 、 さようなら 。'), '{先生:Guru}, {さようなら:selamat tinggal}.'),
         'Berkenalan memakai はじめまして. ' + ex(S('はじめまして 。'), '{はじめまして:Salam kenal}.'),
         '“Ya” adalah はい. ' + ex(S('はい 、 学生 です 。'), '{はい:Ya}, {学生:pelajar}.')],
        'すみません juga bisa dipakai sebagai “terima kasih” sopan, tetapi di kelas ini artinya maaf atau permisi.'))
    qs.append(mq('Cara menulis “jam 7.30”:', [S('七時半').glyph(), '半七時', '七半時', S('九時半').glyph()], 0,
        ['Benar. 七時 = しちじ (jam khusus) + 半 = しちじはん. ' + ex(S('今 七時半 です 。'), '{今:Sekarang} {七時半:7.30}.'),
         'Salah urutan: 半 ditaruh SESUDAH 時, bukan sebelum angka.',
         'Salah urutan: 半 tidak menyela di antara 七 dan 時. Susunan: angka + 時 + 半.',
         '九時半 = くじはん, jam 9.30, bukan 7.30. ' + ex(S('九時半 です 。'), 'Jam {九時半:9.30}.')],
        'Rumus: angka + 時 + 半. 4, 7, 9 punya bacaan khusus.'))
    mcq = dict(t='mcq', title='Pilihan ganda: kosakata minggu ini', instr='Pilih satu jawaban. Opsi sudah diacak.', qs=qs)
    fills = []

    def fl(q, ans, show, e, tip=None, hint=None):
        d = dict(q=q, ans=ans, show=show, e=e)
        if tip: d['tip'] = tip
        if hint: d['hint'] = hint
        fills.append(d)
    fl('Ketik romaji untuk ' + one('六時') + ' (jam enam).', ['rokuji', 'ろくじ', '六時'], 'rokuji (ろくじ)', '六 = ろく (roku), 時 = じ (ji): ' + ex(S('今 六時 です 。'), '{今:Sekarang} jam {六時:6}.'), 'Jam 6 tidak istimewa: angka + じ.')
    fl('Ketik romaji untuk ' + one('午後') + ' (siang sampai malam).', ['gogo', 'ごご', '午後'], 'gogo (ごご)', '午後 dibaca ごご (go-go), dua ketukan sama, g bersuara. ' + ex(S('午後 四時 です 。'), '{午後:Siang} jam {四時:4}.'), 'Jangan tertukar dengan 午前 (gozen).')
    fl('Ketik romaji untuk ' + one('授業') + ' (pelajaran).', ['jugyou', 'jugyo', 'じゅぎょう', '授業'], 'jugyou (じゅぎょう)', '授業 = じゅぎょう: じゅ, ぎょ (bunyi kecil ょ), う memanjangkan o. ' + ex(S('授業 は 九時 です 。'), '{授業:Pelajaran} jam {九時:9}.'), 'ju-gyo-u: tiga ketukan.')
    fl('Ketik romaji untuk ' + one('日本人') + ' (orang Jepang).', ['nihonjin', 'にほんじん', '日本人'], 'nihonjin (にほんじん)', '日本 = にほん (nihon), 人 = じん (jin). ' + ex(S('たなか さん は 日本人 です 。'), '{たなか:Tanaka} {日本人:orang Jepang}.'), 'Ada ん dua kali: ni-hon-jin.')
    fl('Ketik romaji untuk ' + one('九時半') + ' (jam 9.30).', ['kujihan', 'くじはん', '九時半'], 'kujihan (くじはん)', '九時 = くじ (jam khusus), 半 = はん. ' + ex(S('今 九時半 です 。'), '{今:Sekarang} jam {九時半:9.30}.'), 'Bukan きゅうじ.')
    return [mcq, dict(t='fill', title='Isian: kosakata', instr='Ketik romaji (atau kana), lalu Periksa.', qs=fills)]


# =================== 4. PELAFALAN
def audio_html(f, label=''):
    return ('<audio controls preload="metadata" src="audio/%s" style="width:100%%;min-width:200px"></audio><br><a class="dl" href="audio/%s" download>Unduh mp3</a>') % (f, f)


def pron():
    rows = [
     ('Vokal panjang', [S('おはよう ありがとう').glyph(), S('おばさん おばあさん').glyph()],
      'Vokal panjang = dua ketukan penuh: ohayoo, arigatoo. Panjang atau pendek mengubah arti: おばさん (bibi) vs おばあさん (nenek).', 'r6-ja-fitur1.mp3'),
     ('Bunyi ん', [S('こんにちは').glyph(), S('三時 半').glyph()],
      'ん adalah ketukan sendiri, “n” penuh yang ditahan satu ketukan: ko-n-ni-chi-wa, sa-n-ji, ha-n. Jangan dilesapkan.', 'r6-ja-fitur2.mp3'),
     ('Jam dengan bacaan khusus', [S('四時 七時 九時').glyph()],
      'Hafalkan sebagai paket よじ・しちじ・くじ (bukan よんじ, ななじ, きゅうじ). Jam lain: angka biasa + じ.', 'r6-ja-fitur3.mp3'),
     ('Bersuara dan tak bersuara', [S('午後 ここ').glyph()],
      'g pada ご bersuara (tenggorokan bergetar), k pada こ tidak. Dua kata mirip: ごご (siang-malam) dan ここ (di sini).', 'r6-ja-fitur4.mp3'),
     ('Bunyi kecil っ', [S('きって きて').glyph()],
      'っ = jeda satu ketukan sebelum konsonan berikutnya: ki-t-te (perangko) lawan ki-te (datanglah).', 'r6-ja-fitur5.mp3'),
     ('は dibaca wa sebagai partikel', [S('私 は 学生 です 。').glyph(), S('はじめまして').glyph()],
      'Partikel は dibaca wa (watashi wa gakusei desu). は di dalam kata biasa tetap ha: はじめまして = ha-ji-me-ma-shi-te.', 'r6-ja-fitur6.mp3'),
    ]
    h = ('<h3 lang="id">Bunyi dan tekanan yang perlu dijaga</h3><p class="instr" lang="id">Tiap baris punya audio contoh cara ngomongnya: dengarkan, lalu tirukan saat jeda. (Pitch accent belum diajarkan di kelas minggu ini.)</p>'
         '<style>@media(max-width:600px){.tw table.pt{min-width:0}.pt thead{display:none}.pt tr{display:block;padding:8px 0;border-top:1px solid var(--line)}.pt td{display:block;padding:3px 12px;min-width:0!important;white-space:normal!important}.pt td.w{font-size:1.05rem}}</style>'
         '<div class="tw"><table class="pt"><thead><tr><th>Fitur</th><th>Contoh</th><th>Catatan</th><th>Dengar</th></tr></thead><tbody>')
    for ft, exs, note, f in rows:
        h += '<tr><td class="w">%s</td><td><span class="gph">%s</span></td><td class="mn">%s</td><td style="min-width:14rem">%s</td></tr>' % (ft, '<br>'.join(exs), note, audio_html(f))
    h += '</tbody></table></div>'
    tabel = dict(t='html', html=h)

    def item(dsl, m, rd, n, a):
        s = S(dsl)
        return dict(w=s.glyph(), m=m, rd=rd, n=n, a=a)
    p1 = dict(t='pron', title='Dengar lalu tirukan: 8 kata minggu ini', instr='Setiap audio: kata, jeda, kalimat contoh, jeda untuk menirukan, lalu kata sekali lagi. Putar ulang sesukamu.', items=[
        dict(w='Semua kata berurutan', m='listen and repeat penuh', n='Satu file: tiap kata dan kalimat contoh, lalu jeda untuk menirukan.', a='audio/r6-ja-semua.mp3'),
        item('はじめまして', 'salam kenal', [['はじめまして', 'hajimemashite', 'salam kenal']], 'Dibaca ha-ji-me-ma-shi-te; は di sini tetap “ha”, bukan wa. Contoh: 私は さとうです.', 'audio/r6-ja-w01.mp3'),
        item('ありがとうございます', 'terima kasih (sopan)', [['ありがとう ございます', 'arigatou gozaimasu', 'terima kasih (sopan)']], '“tou” = to panjang: a-ri-ga-too. Contoh: 先生、ありがとう ございます.', 'audio/r6-ja-w02.mp3'),
        item('日本人', 'orang Jepang', [['日本人', 'nihonjin', 'orang Jepang']], 'Dua ん: ni-hon-jin. Contoh: たなかさんは 日本人です.', 'audio/r6-ja-w03.mp3'),
        item('授業', 'pelajaran, kelas', [['授業', 'jugyou', 'pelajaran, kelas']], 'ju-gyo-u: ぎょ satu ketukan, う memanjangkan o. Contoh: 授業は 九時です.', 'audio/r6-ja-w04.mp3'),
        item('七時', 'jam tujuh', [['七時', 'shichiji', 'jam tujuh']], 'Jam khusus: しちじ (bukan ななじ). Contoh: 今 七時です.', 'audio/r6-ja-w05.mp3'),
        item('九時半', 'jam 9.30', [['九時半', 'kujihan', 'jam 9.30']], 'くじ (bukan きゅうじ) + はん. Contoh: 授業は 九時半です.', 'audio/r6-ja-w06.mp3'),
        item('十二時', 'jam dua belas', [['十二時', 'juuniji', 'jam dua belas']], 'じゅうにじ: vokal u di じゅう ditahan dua ketukan. Contoh: 今 十二時です.', 'audio/r6-ja-w07.mp3'),
        item('午後', 'siang sampai malam', [['午後', 'gogo', 'siang sampai malam']], 'go-go, g bersuara. Contoh: 午後 三時です.', 'audio/r6-ja-w08.mp3'),
    ])
    p2 = dict(t='pron', title='Pasangan bunyi mirip', instr='Dengarkan perbedaannya, lalu tirukan. Tiap kata diikuti kalimat pendek.', items=[
        item('九時 十時', 'kuji vs juuji', [['九時', 'kuji', 'jam sembilan'], ['十時', 'juuji', 'jam sepuluh']], 'く (ku) dan じゅう (juu) mirip di telinga; じゅうじ lebih panjang (3 ketukan).', 'audio/r6-ja-pair1.mp3'),
        item('学生 先生', 'gakusei vs sensei', [['学生', 'gakusei', 'pelajar'], ['先生', 'sensei', 'guru']], 'Dua-duanya berakhir -sei; がく (gaku, g bersuara) lawan せん (sen, ada ん).', 'audio/r6-ja-pair2.mp3'),
        item('こんにちは こんばんは', 'konnichiwa vs konbanwa', [['こんにちは', 'konnichiwa', 'selamat siang'], ['こんばんは', 'konbanwa', 'selamat malam']], 'Awal sama (kon); beda di に-ち (nichi) lawan ば-ん (ban). Akhirnya sama-sama wa.', 'audio/r6-ja-pair3.mp3'),
    ])
    chk = dict(t='pron', title='Daftar periksa pelafalan', instr='Penilaian mandiri, bukan penilaian suara otomatis.', items=[], check=[
        'Saya mengucap おはよう sebagai ohayoo dan ありがとう sebagai arigatoo (o panjang).',
        'Saya mengucap よじ, しちじ, くじ dengan benar (bukan よんじ, ななじ, きゅうじ).',
        'Saya mengucap ん di こんにちは dan はん sebagai satu ketukan penuh.',
        'Saya membedakan ごご (g bersuara) dari ここ.',
        'Saya mengucap は sebagai wa pada 私は 学生です, tetapi ha pada はじめまして.',
        'Saya mengucap じゅうじ dan じゅうにじ dengan vokal u ditahan dua ketukan.',
        'Saya bisa menirukan: はじめまして。私は ＿＿ です。授業は 九時半です。'])
    qs = []
    qs.append(mq('Berapa ketukan (mora) pada ' + one('七時半') + ' (しちじはん)?', ['5 (shi-chi-ji-ha-n)', '4', '6', '3'], 0,
        ['Benar. し・ち・じ・は・ん = 5 ketukan; ん dihitung satu ketukan sendiri.',
         '4 ketukan melewatkan ん atau salah satu suku kata. Hitung: shi / chi / ji / ha / n.',
         '6 ketukan terlalu banyak; tidak ada vokal panjang atau っ di kata ini.',
         '3 ketukan hanya untuk しちじ tanpa はん.'],
        'Hitung per kana, bukan per huruf romaji. ん = 1 ketukan.'))
    qs.append(mq('Bacaan ' + one('七時') + ' yang benar adalah…', ['しちじ (shichiji)', 'ななじ (nanaji)', 'しじ (shiji)', 'ひちじ (hichiji)'], 0,
        ['Benar. 七時 = しちじ, salah satu dari tiga jam khusus. ' + ex(S('今 七時 です 。'), '{今:Sekarang} jam {七時:7}.'),
         'なな dipakai untuk menghitung angka 7, bukan untuk jam. ' + ex(S('七 、 八 。'), '{七:Tujuh}, {八:delapan}.'),
         'しじ = bacaan keliru; し (shi) dipakai untuk 4 (四) saat menghitung, bukan 7.',
         'ひ (hi) tidak ada di kata ini; yang benar し (shi).'],
        'よじ・しちじ・くじ. Ucapkan seperti satu paket.'))
    qs.append(mq('Pada ' + one('はじめまして') + ', huruf は pertama dibaca…', ['ha', 'wa', 'ba', 'pa'], 0,
        ['Benar. は di dalam kata (bukan partikel) tetap dibaca ha: ha-ji-me-ma-shi-te.',
         'wa hanya untuk は sebagai partikel (mis. 私は). ' + ex(S('私 は 学生 です 。'), '{私:Saya} {学生:pelajar}.'),
         'ba tidak muncul; は hanya berubah menjadi ば dengan tanda dakuten.',
         'pa tidak muncul; は hanya berubah menjadi ぱ dengan tanda handakuten.'],
        'は = wa hanya sebagai partikel topik; di awal kata tetap ha.'))
    qs.append(mq('Kata mana yang diawali bunyi bersuara (tenggorokan bergetar)?', G(S('午後'), S('ここ'), S('きて'), S('半')), 0,
        ['Benar. ご (go) bersuara; ごご dua kali bersuara.',
         'こ (ko) tak bersuara, pasangan tak bersuara dari ご.',
         'き (ki) tak bersuara.',
         'は (ha) tak bersuara.'],
        'Taruh jari di leher: bila bergetar, bunyinya bersuara (g, d, b, z, j).'))
    qs.append(mq('Cara baca ' + one('ありがとう') + ' yang tepat:', ['arigatoo (o panjang)', 'arigato (o pendek)', 'arigatu', 'arigatow'], 0,
        ['Benar. う memanjangkan o: a-ri-ga-to-o (5 ketukan).',
         'o pendek mengurangi satu ketukan; terdengar kurang sopan dan tidak jelas.',
         'u tidak dibaca u di sini; う setelah o hanya memanjangkan bunyi o.',
         'Tidak ada bunyi “w”; う hanya memanjangkan o.'],
        'Dengarkan lagi audio “Vokal panjang” di tabel.'))
    qs.append(mq('Berapa ketukan pada ' + one('十二時') + ' (じゅうにじ)?', ['4 (ju-u-ni-ji)', '3', '5', '2'], 0,
        ['Benar. じゅ(1) う(2) に(3) じ(4): じゅ dihitung satu ketukan, う satu ketukan.',
         '3 ketukan adalah じゅうじ (jam 10), tanpa に.',
         '5 ketukan terlalu banyak; じゅ bukan dua ketukan.',
         '2 ketukan terlalu sedikit.'],
        'ゅ kecil menempel pada じ: じゅ = satu ketukan.'))
    mcqb = dict(t='mcq', title='Soal pelafalan: bunyi dan ketukan', instr='Pilih satu jawaban.', qs=qs)
    return dict(tabel=tabel, p1=p1, p2=p2, chk=chk, mcq=mcqb)


# =================== 5. GRAMMAR
def grammar():
    qs = []
    qs.append(mq('Terjemahan Jepang untuk “Saya juga guru.”', G(S('私 も 先生 です 。'), S('私 は 先生 も です 。'), S('私 も は 先生 です 。'), S('私 は 先生 ですか 。')), 0,
        ['Benar. も menggantikan は: 私も ～です = “saya juga ～”. ' + ex(S('たなか さん も 日本人 です 。'), '{たなか:Tanaka} juga {日本人:orang Jepang}.'),
         'も tidak diletakkan di belakang kata benda predikat; ia mengganti は pada topik. Susunan benar: 私も 先生です.',
         'も dan は tidak dipakai berdampingan; pilih salah satu. Benar: 私も.',
         'ですか membuat kalimat tanya (“Apakah saya guru?”), bukan pernyataan “juga”. ' + ex(S('先生 ですか 。'), 'Apakah {先生:guru}?')],
        'も = “juga”, menggantikan は. Pola: A も B です.'))
    qs.append(mq('Susunan yang benar untuk “Jam 3.30 siang”:', G(S('午後 三時半 です 。'), S('三時半 午後 です 。'), S('午後 半 三時 です 。'), S('午前 三時半 です 。')), 0,
        ['Benar. 午後 sebelum jam, 半 sesudah 時. ' + ex(S('午後 二時半 です 。'), '{午後:Siang} {二時半:2.30}.'),
         'Salah urutan: 午前/午後 harus SEBELUM jam.',
         'Salah urutan: 半 harus sesudah 時, bukan sebelum angka.',
         '午前 = pagi; kalimat ini berarti 3.30 pagi. ' + ex(S('午前 三時半 です 。'), '{午前:Pagi} {三時半:3.30}.')],
        'Urutan: 午前/午後 + angka + 時 + 半 + です.'))
    qs.append(mq('Fungsi ' + one('か') + ' di akhir kalimat:', ['menandai pertanyaan', 'menyatakan penyangkalan', 'menandai topik', 'berarti “juga”'], 0,
        ['Benar. か membuat kalimat menjadi pertanyaan tanpa mengubah susunan. ' + ex(S('学生 ですか 。'), 'Apakah {学生:pelajar}?'),
         'Penyangkalan memakai ではありません. ' + ex(S('学生 では ありません 。'), 'Bukan {学生:pelajar}.'),
         'Topik ditandai は. ' + ex(S('私 は 学生 です 。'), '{私:Saya} {学生:pelajar}.'),
         '“Juga” adalah も. ' + ex(S('私 も 学生 です 。'), '{私:Saya} juga {学生:pelajar}.')],
        'か = tanda tanya. Tanda ？ boleh ditulis, tetapi か sudah cukup.'))
    qs.append(mq('“Tanaka bukan orang Jepang.”', G(S('たなか さん は 日本人 では ありません 。'), S('たなか さん は 日本人 ありません 。'), S('たなか さん は 日本人 では です 。'), S('たなか さん も 日本人 ですか 。')), 0,
        ['Benar. Negatif sopan: kata benda + では ありません. ' + ex(S('私 は 先生 では ありません 。'), '{私:Saya} bukan {先生:guru}.'),
         'では hilang; ありません harus didahului では (atau じゃ).',
         'では harus diikuti ありません, bukan です.',
         'Ini pertanyaan “Apakah Tanaka juga orang Jepang?”, bukan penyangkalan.'],
        'Negatif sopan: ～では ありません (sehari-hari: ～じゃ ありません).'))
    qs.append(mq('Mana kalimat perkenalan diri (namamu Sato) yang SALAH?', G(S('私 は さとう です 。'), S('はじめまして 。 さとう です 。'), S('私 は さとう さん です 。'), S('私 は 学生 です 。')), 2,
        ['Benar dan wajar: 私は ～です untuk menyebut nama sendiri.',
         'Benar dan wajar: perkenalan singkat, 私 boleh dilesapkan.',
         'Salah (jawaban). さん tidak dipakai untuk diri sendiri. Benar: 私は さとうです. ' + ex(S('たなか さん は 先生 です 。'), '{たなか:Tanaka} {先生:guru} (さん untuk orang lain).'),
         'Benar dan wajar, hanya menyebut profesi, bukan nama.'],
        'さん = untuk orang lain, tidak untuk dirimu.'))
    qs.append(mq('Jawaban yang tepat untuk ' + S('今 何時 ですか 。').glyph() + ':', G(S('八時半 です 。'), S('八時半 ですか 。'), S('何時 です 。'), S('いいえ 、 八時半 です 。')), 0,
        ['Benar. Jawaban memakai です tanpa か. ' + ex(S('今 三時 です 。'), '{今:Sekarang} jam {三時:3}.'),
         'か membuat jawaban jadi pertanyaan; jawaban tidak memakai か.',
         '何時 adalah kata tanya; jawaban harus menyebut jam nyata.',
         'いいえ dipakai menjawab pertanyaan ya/tidak, bukan pertanyaan 何時.'],
        'Pertanyaan: ～ですか. Jawaban: ～です.'))
    qs.append(mq('Lengkapi: 授業 ＿＿ 午後 二時です。 (partikel topik)', ['は wa', 'を o', 'の no', 'へ e'], 0,
        ['Benar. は menandai topik: 授業は ～です. ' + ex(S('授業 は 十時 です 。'), '{授業:Pelajaran} jam {十時:10}.'),
         'を menandai objek langsung kata kerja; tidak dipakai dengan です.',
         'の menyambung dua kata benda (milik), belum dipelajari di kelas ini.',
         'へ menandai arah dengan kata kerja gerak.'],
        'A は B です: topik + は.'))
    qs.append(mq('“Jam 7 malam” yang benar:', G(S('午後 七時 です 。'), S('午前 七時 です 。'), S('七時 午後 です 。'), S('午後 七時半 です 。')), 0,
        ['Benar. Malam termasuk 午後. 七時 = しちじ. ' + ex(S('午後 九時 です 。'), '{午後:Malam} jam {九時:9}.'),
         '午前 = pagi, bukan malam.',
         'Urutan terbalik: 午後 sebelum jam.',
         '七時半 = 7.30, bukan 7.00.'],
        'Malam = 午後. Ingat jam khusus: しちじ.'))
    mcq = dict(t='mcq', title='Pilihan ganda: grammar minggu ini', instr='Pilih satu jawaban.', qs=qs)
    fills = []

    def fl(q, ans, show, e, tip=None):
        d = dict(q=q, ans=ans, show=show, e=e)
        if tip: d['tip'] = tip
        fills.append(d)
    fl('私 ＿＿ 日本人です。 (partikel topik; hiragana atau romaji)', ['は', 'wa', 'ha'], 'は (dibaca wa)', 'は menandai topik dan dibaca wa. ' + ex(S('私 は 学生 です 。'), '{私:Saya} {学生:pelajar}.'))
    fl('たなかさん ＿＿ 学生ですか。 (“juga”; hiragana atau romaji)', ['も', 'mo'], 'も (mo)', 'も menggantikan は dan berarti “juga”. ' + ex(S('さくら さん も 学生 です 。'), '{さくら:Sakura} juga {学生:pelajar}.'))
    fl('今 午後 ＿＿ です。 (jam tujuh; hiragana atau romaji)', ['しちじ', 'shichiji', '七時'], 'しちじ (shichiji)', '七時 dibaca しちじ (jam khusus). ' + ex(S('今 午後 七時 です 。'), '{今:Sekarang} {午後:malam} jam {七時:7}.'))
    fl('Ketik romaji untuk 今 午前 八時半 です。', ['imagozenhachijihandesu', 'いまごぜんはちじはんです', '今午前八時半です'], 'ima gozen hachijihan desu', 'Susunan: 今 + 午前 + jam + 半 + です. ' + ex(S('今 午前 八時半 です 。'), '{今:Sekarang} {午前:pagi} {八時半:8.30}.'))
    fl('学生ですか。 ＿＿ 、学生では ありません。 (jawab “tidak”; hiragana atau romaji)', ['いいえ', 'iie'], 'いいえ (iie)', 'いいえ = tidak; diikuti ～では ありません. ' + ex(S('いいえ 、 学生 では ありません 。'), '{いいえ:Bukan}, bukan {学生:pelajar}.'))
    return [mcq, dict(t='fill', title='Isian: grammar', instr='Ketik kana atau romaji, lalu Periksa.', qs=fills)]


# =================== 6. WRITING
def writing():
    m = S('はじめまして 。 私 は アリ です 。 インドネシア人 です 。 授業 は 午前 九時半 です 。 さくら さん も 学生 ですか 。 よろしくおねがいします 。')
    tr = '{はじめまして:Salam kenal}. {私:Saya} {アリ:Ali}. (Saya) {インドネシア人:orang Indonesia}. {授業:Pelajaran} {午前:pagi} jam {九時半:9.30}. {さくら:Sakura} juga pelajar, kah? {よろしくおねがいします:Mohon bantuannya}.'
    tr = '{はじめまして:Salam kenal}. {私:Saya} {アリ:Ali}. (Saya) {インドネシア人:orang Indonesia}. {授業:Pelajaran} {午前:pagi} jam {九時半:9.30}. Apakah {さくら:Sakura} juga pelajar? {よろしくおねがいします:Mohon bantuannya}.'
    prompt = ('Perkenalkan dirimu dalam 3 sampai 6 kalimat sederhana: (1) はじめまして lalu 私は ＿＿ です (namamu, boleh hiragana atau katakana), (2) 私は 学生 / 先生 / ＿＿人 です, (3) satu kalimat jadwal: 授業は 午前 atau 午後 + jam (boleh 半) + です, (4) satu pertanyaan memakai ですか (mis. さくらさんも 学生ですか), dan (5) tutup dengan よろしく おねがいします atau ありがとう ございます. Boleh hiragana saja; kanji 私, 学生, 先生, 授業, 午前, 午後, 時, 半 boleh dipakai.')
    copy = ('Tingkat: JLPT N5 (Jepang, Fase 1)\nKelas: Evaluasi Minggu 6 Desember 2026 (Review 6), bagian Writing\nSoal: ' + prompt + '\n\nJawaban saya:\n{{ANSWER}}\n\n'
            'Tolong koreksi jawaban saya: tunjukkan setiap kesalahan beserta alasannya, tuliskan versi perbaikannya (kana plus romaji), beri skor per kriteria (isi, pola, kosakata, tulisan dan tanda baca), dan beri 3 catatan prioritas untuk latihan berikutnya.')
    return dict(t='writing', title='Writing: perkenalan diri dan jadwal pelajaran', level='JLPT N5: 3 sampai 6 kalimat sederhana', prompt=prompt, placeholder='Contoh awal: はじめまして。私は ＿＿ です。',
        checks=[dict(label='3 sampai 6 kalimat', kind='sent', min=3, max=6),
                dict(label='Memakai はじめまして', kind='re', re='はじめまして'),
                dict(label='Memakai 私は / わたしは + です', kind='re', re='(私|わたし)\\s*は.*です'),
                dict(label='Menyebut jadwal: 授業 + jam (時 / じ)', kind='re', re='(授業|じゅぎょう).*(時|じ)'),
                dict(label='Memakai 午前 / 午後 (ごぜん / ごご)', kind='re', re='午前|午後|ごぜん|ごご'),
                dict(label='Ada pertanyaan: ですか atau ？', kind='re', re='ですか|[？?]'),
                dict(label='Menutup dengan よろしく atau ありがとう', kind='re', re='よろしく|ありがとう'),
                dict(label='Diakhiri tanda baca 。 ！ ？', kind='end')],
        model=m.glyph() + '<br><span class="ir tr" lang="id">' + m.tr(tr) + '</span><br><span class="ir">' + m.ro + '</span>',
        modelplain=m.jp,
        rubric=['Isi (2 poin): salam kenal, nama, profesi atau kebangsaan, jadwal pelajaran, satu pertanyaan, dan penutup.',
                'Pola (2 poin): は…です, ですか untuk tanya; 午前/午後 sebelum jam, 半 sesudah 時; jam khusus よじ・しちじ・くじ benar bila dipakai; さん hanya untuk orang lain.',
                'Kosakata (1 poin): kata dari kelas minggu ini (授業, 午前, 午後, 学生, 先生, ～人, はじめまして).',
                'Tulisan dan tanda baca (1 poin): hiragana, katakana, atau kanji tepat; tiap kalimat diakhiri 。 atau ？.'],
        copy=copy)


# =================== RAKIT
def build():
    L = listening(); R = reading(); V = vocab(); P = pron(); Gm = grammar(); W_ = writing()
    tabs = []
    tabs.append(dict(id='ringkasan', label='Ringkasan', blocks=[None, None]))
    tabs.append(dict(id='listening', label='1 · Listening', blocks=[L]))
    tabs.append(dict(id='reading', label='2 · Reading', blocks=R))
    tabs.append(dict(id='vocab', label='3 · Vocab', blocks=V))
    tabs.append(dict(id='lafal', label='4 · Pelafalan', blocks=[P['tabel'], P['p1'], P['p2'], P['chk'], P['mcq']]))
    tabs.append(dict(id='grammar', label='5 · Grammar', blocks=Gm))
    tabs.append(dict(id='writing', label='6 · Writing', blocks=[W_]))
    rows = [dict(label='Listening', key='listening-0', tip='putar ulang audio Listening 6 (Selasa) dan Listening 10 (Kamis); catat siapa mengucap apa dan jam yang disebut.'),
            dict(label='Reading', key='reading-1', tip='baca ulang teks pelan-pelan; hitung selisih jam dan catat kebangsaan tiap tokoh.'),
            dict(label='Vocab (pilihan ganda)', key='vocab-0', tip='buka lagi kartu Vocab 5 dan Vocab 9 (salam, angka, jam).'),
            dict(label='Vocab (isian)', key='vocab-1', tip='ulangi bacaan jam: よじ・しちじ・くじ dan kata 午後, 授業, 日本人.'),
            dict(label='Pelafalan', key='lafal-4', tip='dengarkan lagi tabel bunyi dan pasangan bunyi mirip di tab Pelafalan.'),
            dict(label='Grammar (pilihan ganda)', key='grammar-0', tip='baca ulang pola di Grammar+Writing 5 (は…です, か, も) dan 9 (jam).'),
            dict(label='Grammar (isian)', key='grammar-1', tip='ulangi partikel は dan も, ですか, dan jawaban いいえ.')]
    ring_html = ('<h3 lang="id">Evaluasi Minggu: Jepang JLPT N5, minggu pertama</h3>'
                 '<p class="instr" lang="id">Pengulangan materi kelas Jepang pekan ini (Selasa 1 Desember dan Kamis 3 Desember 2026): salam dan perkenalan diri, kalimat は…です, ですか, も, さん, angka 1 sampai 10, dan jam (時, 半, 午前, 午後). Tidak ada materi baru; semua kata dan pola sudah diajarkan di kelas. Enam bagian: Listening, Reading, Vocab, Pelafalan, Grammar, Writing. Skor total ada di atas, skor per bagian ada di bawah.</p>'
                 '<ul lang="id"><li>Listening: 5 soal dari audio Listening 6 dan 10.</li><li>Reading: satu teks pendek, 5 soal.</li><li>Vocab: 10 pilihan ganda dan 5 isian.</li><li>Pelafalan: audio kata, pasangan bunyi, tabel bunyi beraudio, daftar periksa, 6 soal.</li><li>Grammar: 8 pilihan ganda dan 5 isian.</li><li>Writing: 3 sampai 6 kalimat, cek mandiri, salin untuk dikoreksi Claude.</li></ul>')
    tabs[0]['blocks'] = [dict(t='html', html=ring_html), dict(t='sumry', title='Skor per bagian', instr='Writing dan daftar periksa pelafalan tidak punya skor otomatis.', rows=rows)]
    sub = ('Evaluasi pengulangan, Minggu 6 Desember 2026. Jepang JLPT N5: materi Selasa 1 dan Kamis 3 Desember (salam dan perkenalan diri, は…です, angka dan jam). '
           'Semua tipe soal: Listening, Reading, Vocab, Pelafalan, Grammar, dan Writing.')
    how = ['Kerjakan tiap tab berurutan. Audio Listening dipakai ulang dari kelas Jepang pekan ini; audio Pelafalan dibuat baru.',
           'Jawaban salah dibahas lengkap: kenapa pilihanmu salah, jawaban benar, contoh dengan warna per kata, dan tip. Tombol Kana, Romaji, dan Terjemahan bisa dimatikan untuk menguji diri.',
           'Lihat tab Ringkasan untuk skor per bagian dan bagian yang masih lemah (di bawah 70%). Writing dikoreksi lewat Project Claude (tombol salin).']
    footer = ('Sumber/acuan: materi kelas Jepang pekan ini di repo ini (Listening 6 dan 10; Vocab 5 dan 9; Grammar+Writing 5 dan 9); batas kosakata dan kanji N5 mengikuti daftar Tanos (Jonathan Waller, tanos.co.uk, CC BY, lewat Bluskyo/JLPT_Vocabulary); '
              'kata di luar daftar (インドネシア人, nama アリ) ditandai tambahan. Daftar JLPT: Jonathan Waller, tanos.co.uk (CC BY). Audio baru (tabel bunyi, kata, pasangan bunyi): VOICEVOX:四国めたん. '
              'Audio Listening dipakai ulang dari kelas asalnya: VOICEVOX:四国めたん, VOICEVOX:ずんだもん. Halaman dibuat dengan bantuan Claude.')
    data = {'tabs': tabs}
    shell = ROOT + '/vocab-9/2026-12/vocab-9_kamis_3_12_2026.html'
    os.makedirs(OUTD + '/audio', exist_ok=True)
    shell_data_page(shell, OUT, 'Review 6 · Jepang JLPT N5 · Evaluasi Minggu 6 Des 2026', 'Review 6: Jepang JLPT N5 · Evaluasi Minggu 6 Desember 2026', sub, how, footer, data)
    s = open(OUT, encoding='utf-8').read()
    open(OUT, 'w', encoding='utf-8').write(shell_patch.patch(s))
    for src, dst in dict.fromkeys(COPY):
        shutil.copyfile(ROOT + '/' + src, OUTD + '/audio/' + dst)
    print('ok', OUT, len(dict.fromkeys(COPY)), 'audio')


if __name__ == '__main__':
    build()
