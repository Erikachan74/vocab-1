import sys, os, re, json, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zhlib
from zhlib import *
import zh1214_gw as OLD  # pakai ulang JS Kalimat Vocab dan helper
import zh1230_gw_s
from zh1230_gw_s import S, disp
ROOT = '/tmp/work-zh'
OUT = ROOT + '/grammar-writing-46/2026-12/grammar-writing-46_rabu_30_12_2026.html'
H1 = json.load(open('/tmp/hsk/New HSK (2025)/hsk_all_words.json'))['hsk1']
KALIMAT_JS = OLD.KALIMAT_JS


def head_glyphs(sents, sep=' / '):
    return sep.join(x if isinstance(x, str) else x.glyph() for x in sents)


def fs(s): return s.glyph() + ' (' + s.py + ')'


def art(heads, mean, exs, note):
    e = ''.join('<div class="exl"><div class="zhq">%s</div><div class="gloss" lang="id">%s</div></div>' % (s.glyph(), s.tr(t)) for s, t in exs)
    return '<article class="gp"><h4 class="gph">%s</h4><p class="mean" lang="id">%s</p><div class="exs">%s</div><p class="note" lang="id">%s</p></article>' % (head_glyphs(heads), mean, e, note)


# contoh berkunci: nama -> (kalimat, terjemahan berkunci)
EX = {
 'A1': ('这个 歌 很 好听 。', '{歌:Lagu} {这个:ini} {很:sangat} {好听:enak didengar}.'),
 'A2': ('这个 电影 真 好看 ！', '{电影:Film} {这个:ini} {真:sungguh} {好看:seru}!'),
 'A3': ('今天 的 电影 太 好看 了 ！', '{今天:Hari ini} {电影:filmnya} {太:benar-benar} {好看:bagus} sekali!'),
 'A4': ('这个 饭店 的 米饭 很 好吃 。', '{饭店:Restoran} {这个:ini}, {米饭:nasinya} {很:sangat} {好吃:enak}.'),
 'A5': ('我 和 朋友 去 玩 ， 真 好玩儿 。', '{我:Aku} {和:dan} {朋友:temanku} {去:pergi} bermain, {真:sungguh} {好玩儿:seru}.'),
 'B1': ('这 是 一 个 好看 的 电影 。', '{这:Ini} {是:adalah} satu {电影:film} {好看:bagus}.'),
 'B2': ('我 喜欢 好听 的 歌 。', '{我:Aku} {喜欢:suka} {歌:lagu} {好听:enak didengar}.'),
 'B3': ('这 是 我 喜欢 的 歌 。', '{这:Ini} {是:adalah} {歌:lagu} yang {我:aku} {喜欢:suka}.'),
 'B4': ('妈妈 做 的 晚饭 很 好吃 。', '{晚饭:Makan malam} yang {妈妈:ibu} {做:masak} {很:sangat} {好吃:enak}.'),
 'B5': ('你 听 的 是 什么 歌 ？', '{你:Kamu} {听:dengarkan} {是:adalah} {什么:apa} {歌:lagu}?'),
 'C1': ('我 喜欢 听 歌 ， 也 喜欢 唱歌 。', '{我:Aku} {喜欢:suka} {听:mendengarkan} {歌:lagu}, {也:juga} {喜欢:suka} {唱歌:menyanyi}.'),
 'C2': ('他 喜欢 看 电影 ， 还 喜欢 看书 。', '{他:Dia} {喜欢:suka} {看:menonton} {电影:film}, {还:juga} {喜欢:suka} {看书:membaca}.'),
 'C3': ('我 不 看 电视 ， 也 不 听 歌 。', '{我:Aku} {不:tidak} {看:menonton} {电视:TV}, {也:juga} {不:tidak} {听:mendengarkan} {歌:lagu}.'),
 'C4': ('妈妈 在 做 晚饭 ， 还 在 听 歌 。', '{妈妈:Ibu} {在:sedang} {做:memasak} {晚饭:makan malam}, {还:juga} {在:sedang} {听:mendengarkan} {歌:lagu}.'),
 'C5': ('电影 很 好看 ， 票 也 不 贵 。', '{电影:Filmnya} {很:sangat} {好看:bagus}, {票:tiketnya} {也:juga} {不:tidak} {贵:mahal}.'),
 'D1': ('爸爸 在 看 电视 呢 。', '{爸爸:Ayah} {在:sedang} {看:menonton} {电视:TV}.'),
 'D2': ('你 在 做 什么 呢 ？', '{你:Kamu} {在:sedang} {做:melakukan} {什么:apa}?'),
 'D3': ('我 在 听 歌 ， 你 呢 ？', '{我:Aku} {在:sedang} {听:mendengarkan} {歌:lagu}, {你:kamu}?'),
 'D4': ('他们 在 电影院 看 电影 呢 。', '{他们:Mereka} {在:di} {电影院:bioskop} {看:menonton} {电影:film}.'),
 'D5': ('我 没 在 看 电视 。', '{我:Aku} {没:tidak} {在:sedang} {看:menonton} {电视:TV}.'),
 'E1': ('我 听见 妈妈 说话 。', '{我:Aku} {听见:mendengar} {妈妈:ibu} {说话:berbicara}.'),
 'E2': ('请 你 听 一下 。', '{请:Tolong} {你:kamu} {听:dengarkan} {一下:sebentar}.'),
 'E3': ('对不起 ， 我 没 听见 。', '{对不起:Maaf}, {我:aku} {没:tidak} {听见:mendengar}.'),
 'E4': ('我 在 外边 看见 小红 了 。', '{我:Aku} {在:di} {外边:luar} {看见:melihat} {小红:Xiao Hong}.'),
 'E5': ('你 听见 了 吗 ？', '{你:Kamu} sudah {听见:mendengar}?'),
}


def E(k):
    s, t = EX[k]
    return ex(S(s), t)


def EXL(*ks):
    return [(S(EX[k][0]), EX[k][1]) for k in ks]


def pola():
    a1 = art(['很 / 真 / 太…了 + 好看', '好 + 听 / 看 / 吃 / 玩儿', '(没有 是)'],
        'Pola utama 1 (butir HSK 1: 形容词谓语句 dan 感叹句). 好 (hǎo) + kata kerja membentuk kata sifat: 好听 (enak didengar), 好看 (bagus dilihat / seru ditonton), 好吃 (enak dimakan), 好玩儿 (seru dimainkan). Kata sifat langsung menjadi predikat TANPA 是, biasanya didahului 很 (hěn): 这个歌很好听. Untuk seruan dipakai 真 (zhēn) + kata sifat atau 太 (tài) + kata sifat + 了: 这个电影真好看！ 今天的电影太好看了！ Pilih kata sesuai indra: telinga = 好听, mata = 好看, lidah = 好吃, bermain = 好玩儿.',
        EXL('A1', 'A2', 'A3', 'A4', 'A5'),
        'Formal: ' + fs(S('请问 ， 这个 电影 好看 吗 ？')) + ' = Permisi, apakah film ini bagus? Sehari-hari: ' + fs(S('这个 电影 真 好看 ！')) + ' = Filmnya seru banget! Salah umum: 这个 歌 是 很 好听 (kata sifat tanpa 是: 这个歌很好听), 这个 歌 很 好看 (lagu = 好听, bukan 好看), 今天 的 电影 太 好看 (太 diakhiri 了: 太好看了).')
    a2 = art(['adj + 的 + 名词', '动词 + 的 + 名词', '我 喜欢 的 + 名词'],
        'Pola utama 2 (butir HSK 1: 定语, 结构助词 的1). 的 (de) menghubungkan penjelas dengan benda yang dijelaskan; penjelas ditaruh DI DEPAN benda. (1) Kata sifat + 的 + benda: 好看的电影 = film yang bagus, 好听的歌 = lagu yang enak didengar. (2) Kata kerja/klausa + 的 + benda: 妈妈做的晚饭 = makan malam yang ibu masak, 我喜欢的歌 = lagu yang aku suka, 你听的歌 = lagu yang kamu dengarkan. Urutannya selalu penjelas lebih dulu, benda di akhir: bahasa Indonesia terbalik (film yang bagus), bahasa Mandarin langsung (好看的电影).',
        EXL('B1', 'B2', 'B3', 'B4', 'B5'),
        'Formal: ' + fs(S('请问 ， 您 喜欢 的 歌 是 什么 ？')) + ' = Permisi, lagu apa yang Anda sukai? Sehari-hari: ' + fs(S('你 听 的 是 什么 歌 ？')) + ' = Kamu dengerin lagu apa? Salah umum: 这 是 一 个 电影 好看 的 (penjelas di depan benda: 好看的电影), 我 喜欢 歌 的 (我喜欢的歌), 这 是 我 喜欢 歌 (tambahkan 的: 我喜欢的歌).')
    a3 = art(['……，也 + ……', '……，还 + ……', '不……，也不……'],
        'Pola pendukung 1 (butir HSK 1: 并列复句 “……，也……” dan “……，还……”). 也 (yě) = juga, menyambung hal serupa dengan subjek yang bisa berbeda: 我喜欢听歌，也喜欢唱歌; 电影很好看，票也不贵. 还 (hái) = juga/selain itu, menambahkan hal lain oleh subjek yang sama: 他喜欢看电影，还喜欢看书. Dalam kalimat negatif: 不……，也不……= tidak …, juga tidak …: 我不看电视，也不听歌. Kedua kata ditaruh SEBELUM kata kerja atau kata sifat, bukan di akhir.',
        EXL('C1', 'C2', 'C3', 'C4', 'C5'),
        'Formal: ' + fs(S('我 喜欢 听 歌 ， 也 喜欢 看 电影 。')) + ' = Saya suka mendengarkan lagu dan juga suka menonton film. Sehari-hari: ' + fs(S('我 喜欢 听 歌 ， 也 喜欢 唱歌 。')) + ' = Aku suka dengerin lagu, juga suka nyanyi. Salah umum: 我 喜欢 听 歌 ， 喜欢 唱歌 也 (也 sebelum kata kerja: 也喜欢唱歌), 他 还 喜欢 看 电影 ， 看书 (ulangi kata kerja: 还喜欢看书).')
    a4 = art(['在 + V + 呢', '你 / 他 + 呢 ？', '没 + 在 + V'],
        'Pola pendukung 2 (butir HSK 1: 进行态 “在/正在 + kata kerja (+ 呢)” dan 语气助词 呢). 在 (zài) + kata kerja = sedang melakukan; 呢 (ne) di akhir memperkuat kesan “sedang berlangsung”: 爸爸在看电视呢. Pertanyaan: 你在做什么呢？ 呢 juga dipakai untuk mengembalikan pertanyaan: 我在听歌，你呢？ = aku sedang mendengarkan lagu, kamu? Penyangkalan sedang melakukan memakai 没 (bukan 不): 我没在看电视. Tempat ditaruh sesudah 在 pertama: 他们在电影院看电影呢.',
        EXL('D1', 'D2', 'D3', 'D4', 'D5'),
        'Formal: ' + fs(S('请问 ， 您 在 做 什么 呢 ？')) + ' = Permisi, Anda sedang melakukan apa? Sehari-hari: ' + fs(S('你 在 做 什么 呢 ？')) + ' = Lagi ngapain? Salah umum: 我 不 在 看 电视 (disangkal dengan 没: 我没在看电视), 我 在 听 歌 ， 你 吗 ？ (“kamu?” = 你呢？), 爸爸 看 在 电视 (在 sebelum kata kerja: 爸爸在看电视).')
    a5 = art(['听 / 听见', '看 / 看见', '没 + 听见'],
        'Pola pendukung 3 (butir HSK 1: kata kerja + 见 = hasil perbuatan). 听 (tīng) = mendengarkan dengan sengaja, 听见 (tīng jiàn) = mendengar (suara sampai ke telinga); 看 (kàn) = melihat/menonton dengan sengaja, 看见 (kàn jiàn) = melihat (tertangkap mata). Penyangkalan hasil dengan 没: 我没听见 = aku tidak mendengar. 请你听一下 = tolong dengarkan sebentar. Pasangan ini penting untuk Listening: 听 = berusaha mendengar, 听见 = berhasil mendengar.',
        EXL('E1', 'E2', 'E3', 'E4', 'E5'),
        'Formal: ' + fs(S('请 您 听 一下 。')) + ' = Silakan Anda dengarkan sebentar. Sehari-hari: ' + fs(S('你 听见 了 吗 ？')) + ' = Kamu denger nggak? Salah umum: 我 不 听见 (hasil disangkal dengan 没: 我没听见), 我 听 妈妈 说话 了 untuk “tidak sengaja mendengar” (pakai 听见), 我 看见 在 外边 小红 (tempat sebelum kata kerja: 我在外边看见小红).')
    return ('<h3 lang="id">Pola utama: kata sifat 好听/好看 dengan 很/真/太…了; kata penjelas + 的 + benda; pola pendukung: 也 / 还, 在 + V + 呢 dan 你呢, 听 / 听见</h3>'
            '<p class="instr" lang="id">Tema sama dengan Listening 47 dan Vocab 46 hari ini: film, musik, dan waktu luang. Butir resmi HSK 1 (silabus 2025, acuan krmanik/HSK-3.0 “HSK Grammar/HSK 1.txt”): 形容词谓语句; 感叹句; 定语; 结构助词 的1; 并列复句 (也, 还); 进行态 (在 + 动词 + 呢); 语气助词 呢; 动词 + 见. Kata baru HSK 2 yang ditandai: 票 dan 开始 (kata inti Vocab 46). Tiap pola punya bentuk Formal dan Sehari-hari serta contoh salah umum.</p>'
            '<div class="exs" style="gap:12px">' + a1 + a2 + a3 + a4 + a5 + '</div>')


_RNG = random.Random(1230)


def mcq_g():
    qs = []

    def add(q, items, why, tip):
        """items[0] = jawaban benar; urutan opsi diacak (seed tetap) dan pembahasan ikut diacak."""
        idx = list(range(len(items)))
        _RNG.shuffle(idx)
        opts = [items[i].glyph() for i in idx]
        ans = idx.index(0)
        qs.append(dict(q=q, opts=opts, ans=ans, why=[kw(why[i]) for i in idx], tip=tip))

    add('“Lagu ini enak sekali didengar.” dalam bahasa Mandarin adalah …',
        [S('这个 歌 真 好听 。'), S('这个 歌 真 好看 。'), S('这个 歌 是 真 好听 。'), S('这个 歌 好听 真 。')],
        ['Benar. Kata sifat {好听:好听} dengan 真, tanpa 是. ' + E('A1'),
         '好看 dipakai untuk yang dilihat; lagu didengar, jadi pakai 好听. ' + E('A2'),
         'Kata sifat tidak memakai 是: 这个歌真好听. ' + E('A1'),
         '真 ditaruh sebelum kata sifat, bukan di akhir. ' + E('A2')],
        '歌 → 好听; 电影 → 好看.')
    add('“Film ini bagus sekali!” dalam bahasa Mandarin adalah …',
        [S('这个 电影 真 好看 ！'), S('这个 电影 真 好听 ！'), S('这个 电影 好看 是 真 ！'), S('真 这个 电影 好看 ！')],
        ['Benar. 电影 + 真 + {好看:好看}. ' + E('A2'),
         '好听 untuk telinga; film ditonton, jadi 好看. ' + E('A1'),
         '真 sebelum kata sifat; 是 tidak dipakai. ' + E('A2'),
         'Subjek (这个电影) di depan, lalu 真 + kata sifat. ' + E('A2')],
        '电影 → 好看.')
    add('“Film hari ini bagus sekali!” (太…了) dalam bahasa Mandarin adalah …',
        [S('今天 的 电影 太 好看 了 ！'), S('今天 的 电影 太 好看 。'), S('今天 的 电影 太 了 好看 。'), S('今天 电影 的 太 好看 了 ！')],
        ['Benar. {太:太} + kata sifat + 了. ' + E('A3'),
         '太 selalu diakhiri 了 dalam seruan: 太好看了. ' + E('A3'),
         '了 sesudah kata sifat, bukan sebelumnya. ' + E('A3'),
         'Pemilik (今天的) sebelum benda (电影): 今天的电影. ' + E('A3')],
        '太 + kata sifat + 了.')
    add('“Ini film yang bagus.” dalam bahasa Mandarin adalah …',
        [S('这 是 一 个 好看 的 电影 。'), S('这 是 一 个 好看 电影 的 。'), S('这 是 好看 一 个 的 电影 。'), S('这 是 的 一 个 好看 电影 。')],
        ['Benar. Penjelas + {的:的} + benda: 好看的电影. ' + E('B1'),
         '的 tidak ditaruh di akhir; ia berada tepat sebelum benda yang dijelaskan. ' + E('B1'),
         'Penghitung (一个) sebelum penjelas, lalu 好看的电影. ' + E('B1'),
         '的 harus sesudah penjelas (好看), bukan sebelum 一个. ' + E('B1')],
        'adj + 的 + benda.')
    add('“Aku suka lagu yang enak didengar.” dalam bahasa Mandarin adalah …',
        [S('我 喜欢 好听 的 歌 。'), S('我 喜欢 的 好听 歌 。'), S('我 好听 的 喜欢 歌 。'), S('我 喜欢 歌 好听 的 。')],
        ['Benar. 喜欢 + 好听 {的:的} + 歌. ' + E('B2'),
         '的 harus sesudah 好听 (penjelas), bukan sesudah 喜欢. ' + E('B2'),
         'Kata kerja 喜欢 ditaruh sebelum seluruh frasa 好听的歌. ' + E('B2'),
         'Benda (歌) di akhir, penjelas di depan. ' + E('B2')],
        '好听的歌 = lagu yang enak didengar.')
    add('“Ini lagu yang kusukai.” dalam bahasa Mandarin adalah …',
        [S('这 是 我 喜欢 的 歌 。'), S('这 是 的 我 喜欢 歌 。'), S('这 我 喜欢 是 的 歌 。'), S('这 是 歌 我 喜欢 的 。')],
        ['Benar. 我喜欢 + {的:的} + 歌. ' + E('B3'),
         '的 sesudah 我喜欢 dan sebelum 歌. ' + E('B3'),
         '是 mengikuti 这; penjelas (我喜欢的) langsung di depan 歌. ' + E('B3'),
         'Benda (歌) di akhir kalimat. ' + E('B3')],
        '我喜欢的歌.')
    add('“Aku suka mendengarkan lagu, juga suka menyanyi.” dalam bahasa Mandarin adalah …',
        [S('我 喜欢 听 歌 ， 也 喜欢 唱歌 。'), S('我 喜欢 听 歌 ， 喜欢 也 唱歌 。'), S('我 也 喜欢 听 歌 ， 唱歌 。'), S('我 喜欢 听 歌 也 ， 喜欢 唱歌 。')],
        ['Benar. 也 + kata kerja kedua: {也:也}喜欢唱歌. ' + E('C1'),
         '也 ditaruh sebelum 喜欢, bukan sesudahnya. ' + E('C1'),
         'Kata kerja kedua perlu diulang (也喜欢唱歌), bukan hanya 唱歌. ' + E('C1'),
         '也 tidak boleh di akhir klausa pertama. ' + E('C1')],
        '也 + kata kerja.')
    add('“Dia suka menonton film, juga suka membaca buku.” dalam bahasa Mandarin adalah …',
        [S('他 喜欢 看 电影 ， 还 喜欢 看书 。'), S('他 喜欢 看 电影 ， 喜欢 还 看书 。'), S('他 还 喜欢 看 电影 ， 看书 。'), S('他 喜欢 看 电影 还 ， 喜欢 看书 。')],
        ['Benar. {还:还} + 喜欢 + 看书. ' + E('C2'),
         '还 ditaruh sebelum 喜欢. ' + E('C2'),
         '还 menandai tambahan di klausa kedua, dan kata kerja harus diulang. ' + E('C2'),
         '还 tidak boleh di akhir klausa pertama. ' + E('C2')],
        '还 + kata kerja.')
    add('“Aku tidak menonton TV, juga tidak mendengarkan lagu.” dalam bahasa Mandarin adalah …',
        [S('我 不 看 电视 ， 也 不 听 歌 。'), S('我 不 看 电视 ， 不 也 听 歌 。'), S('我 不 看 电视 ， 也 听 不 歌 。'), S('我 看 不 电视 ， 也 不 听 歌 。')],
        ['Benar. 不……，{也:也}不……. ' + E('C3'),
         'Urutannya 也不 (juga tidak), bukan 不也. ' + E('C3'),
         '不 ditaruh sebelum kata kerja (不听), bukan di antara kata kerja dan objek. ' + E('C3'),
         '不 sebelum kata kerja: 不看电视. ' + E('C3')],
        '不……，也不……')
    add('“Ayah sedang menonton TV.” dalam bahasa Mandarin adalah …',
        [S('爸爸 在 看 电视 呢 。'), S('爸爸 看 在 电视 呢 。'), S('爸爸 在 电视 看 呢 。'), S('在 爸爸 看 电视 呢 。')],
        ['Benar. {在:在} + kata kerja + 呢. ' + E('D1'),
         '在 sebelum kata kerja: 在看. ' + E('D1'),
         'Kata kerja 看 sebelum objek 电视. ' + E('D1'),
         'Subjek 爸爸 di depan, lalu 在. ' + E('D1')],
        '在 + V (+ 呢) = sedang.')
    add('“Aku sedang mendengarkan lagu, kamu?” dalam bahasa Mandarin adalah …',
        [S('我 在 听 歌 ， 你 呢 ？'), S('我 在 听 歌 ， 你 吗 ？'), S('我 在 听 歌 ， 呢 你 ？'), S('我 听 在 歌 ， 你 呢 ？')],
        ['Benar. 你{呢:呢}？ = kamu (bagaimana)? ' + E('D3'),
         '吗 membuat pertanyaan ya/tidak; untuk “kamu?” pakai 呢. ' + E('D3'),
         '呢 di akhir, bukan di depan. ' + E('D3'),
         '在 sebelum kata kerja (在听). ' + E('D3')],
        '你呢？ = kamu?')
    add('“Aku tidak sedang menonton TV.” dalam bahasa Mandarin adalah …',
        [S('我 没 在 看 电视 。'), S('我 不 在 看 电视 。'), S('我 在 没 看 电视 。'), S('我 没 看 在 电视 。')],
        ['Benar. {没:没} + 在 + kata kerja. ' + E('D5'),
         'Untuk perbuatan yang sedang berlangsung, penyangkalan memakai 没, bukan 不. ' + E('D5'),
         '没 ditaruh sebelum 在, bukan sesudahnya. ' + E('D5'),
         '在 sebelum kata kerja; 没 paling depan. ' + E('D5')],
        '没在 + V.')
    add('“Aku mendengar ibu berbicara.” dalam bahasa Mandarin adalah …',
        [S('我 听见 妈妈 说话 。'), S('我 听 妈妈 说话 见 。'), S('我 见 听 妈妈 说话 。'), S('我 听见 说话 妈妈 。')],
        ['Benar. {听见:听见} + orang + kata kerja. ' + E('E1'),
         '见 menempel pada 听 (听见), tidak dipindah ke akhir. ' + E('E1'),
         'Urutannya 听见, bukan 见听. ' + E('E1'),
         'Orang (妈妈) sebelum 说话. ' + E('E1')],
        '听见 = mendengar.')
    add('“Maaf, aku tidak mendengar.” dalam bahasa Mandarin adalah …',
        [S('对不起 ， 我 没 听见 。'), S('对不起 ， 我 不 听见 。'), S('对不起 ， 我 听见 没 。'), S('对不起 ， 我 没 见 听 。')],
        ['Benar. 没 + {听见:听见}. ' + E('E3'),
         'Hasil perbuatan disangkal dengan 没, bukan 不. ' + E('E3'),
         '没 sebelum kata kerja. ' + E('E3'),
         '听见 tidak boleh dipisah dan dibalik. ' + E('E3')],
        '没听见 = tidak mendengar.')
    add('“Aku melihat Xiao Hong di luar.” dalam bahasa Mandarin adalah …',
        [S('我 在 外边 看见 小红 了 。'), S('我 看见 在 外边 小红 了 。'), S('我 在 外边 看 小红 见 了 。'), S('我 小红 在 外边 看见 了 。')],
        ['Benar. 在 + tempat + {看见:看见} + orang. ' + E('E4'),
         'Tempat (在外边) sebelum kata kerja. ' + E('E4'),
         '看见 satu kata kerja, jangan dipisah. ' + E('E4'),
         'Orang (小红) sesudah kata kerja 看见. ' + E('E4')],
        '在 + tempat + 看见 + orang.')
    return dict(t='mcq', title='Pilihan ganda: 好听/好看, adj + 的 + benda, 也/还, 在 + V + 呢, 听见', instr='Pilih satu jawaban. Pembahasan muncul setelah menjawab.', qs=qs)


def fill_g():
    qs = []

    def add(q, ans, show, e, hint, tip): qs.append(dict(q=q, ans=ans, show=show, e=kw(e), hint=hint, tip=tip))
    add('这个歌真___。 (enak didengar; dua huruf; hanzi atau pinyin)', ['haoting', '好听', 'hao ting'], 'hǎo tīng (好听)', '这个歌真{好听:好听}. ' + E('A1'), 'tanpa nada, spasi boleh', '歌 → 好听.')
    add('这个电影真___！ (seru; dua huruf; hanzi atau pinyin)', ['haokan', '好看', 'hao kan'], 'hǎo kàn (好看)', '这个电影真{好看:好看}！ ' + E('A2'), 'tanpa nada, spasi boleh', '电影 → 好看.')
    add('今天的电影___好看了！ (benar-benar; satu huruf; hanzi atau pinyin)', ['tai', '太'], 'tài (太)', '今天的电影{太:太}好看了！ ' + E('A3'), 'tanpa nada', '太 + kata sifat + 了.')
    add('我喜欢好听___歌。 (partikel penjelas; satu huruf; hanzi atau pinyin)', ['de', '的'], 'de (的)', '我喜欢好听{的:的}歌. ' + E('B2'), 'tanpa nada', 'penjelas + 的 + benda.')
    add('这是我喜欢___歌。 (partikel penjelas; satu huruf; hanzi atau pinyin)', ['de', '的'], 'de (的)', '这是我喜欢{的:的}歌. ' + E('B3'), 'tanpa nada', '我喜欢的歌.')
    add('我喜欢听歌，___喜欢唱歌。 (juga; satu huruf; hanzi atau pinyin)', ['ye', '也'], 'yě (也)', '我喜欢听歌，{也:也}喜欢唱歌. ' + E('C1'), 'tanpa nada', '也 + kata kerja.')
    add('他喜欢看电影，___喜欢看书。 (juga/selain itu; satu huruf; hanzi atau pinyin)', ['hai', '还'], 'hái (还)', '他喜欢看电影，{还:还}喜欢看书. ' + E('C2'), 'tanpa nada', '还 + kata kerja.')
    add('爸爸___看电视呢。 (sedang; satu huruf; hanzi atau pinyin)', ['zai', '在'], 'zài (在)', '爸爸{在:在}看电视呢. ' + E('D1'), 'tanpa nada', '在 + V (+ 呢) = sedang.')
    add('我在听歌，你___？ (bagaimana dengan kamu; satu huruf; hanzi atau pinyin)', ['ne', '呢'], 'ne (呢)', '我在听歌，你{呢:呢}？ ' + E('D3'), 'tanpa nada', '你呢？ = kamu?')
    add('我___妈妈说话。 (mendengar; dua huruf; hanzi atau pinyin)', ['tingjian', '听见', 'ting jian'], 'tīng jiàn (听见)', '我{听见:听见}妈妈说话. ' + E('E1'), 'tanpa nada, spasi boleh', '听见 = mendengar.')
    add('我在外边___小红了。 (melihat; dua huruf; hanzi atau pinyin)', ['kanjian', '看见', 'kan jian'], 'kàn jiàn (看见)', '我在外边{看见:看见}小红了. ' + E('E4'), 'tanpa nada, spasi boleh', '看见 = melihat.')
    add('我___在看电视。 (tidak sedang; satu huruf; hanzi atau pinyin)', ['mei', '没'], 'méi (没)', '我{没:没}在看电视. ' + E('D5'), 'tanpa nada', '没在 + V.')
    return dict(t='fill', title='Isian', instr='Ketik jawaban lalu tekan Periksa. Pinyin tanpa nada diterima, kecuali soal yang meminta hanzi.', qs=qs)


def writing():
    m = S('我 喜欢 听 歌 ， 也 喜欢 看 电影 。 星期天 我 经常 和 朋友 去 电影院 。 电影 真 好看 ！ 看 了 电影 ， 我们 去 饭店 吃 晚饭 。 晚上 我 在 家 听 歌 ， 很 高兴 。')
    tr = ('{我:Aku} {喜欢:suka} {听:mendengarkan} {歌:lagu}, {也:juga} {喜欢:suka} {看:menonton} {电影:film}. {星期天:Hari Minggu} {我:aku} {经常:sering} {和:bersama} {朋友:teman} {去:pergi ke} {电影院:bioskop}. '
          '{电影:Filmnya} {真:sungguh} {好看:seru}! {看:Menonton} {了:} film, {我们:kami} {去:pergi ke} {饭店:restoran} {吃:makan} {晚饭:makan malam}. {晚上:Malam hari} {我:aku} {在:di} {家:rumah} {听:mendengarkan} {歌:lagu}, {很:sangat} {高兴:senang}.')
    tr = tr.replace('{看:Menonton} {了:} film', '{看:Setelah menonton} film')
    prompt = ('Ceritakan kegiatan waktu luangmu: film, musik, atau TV. Tulis 3 sampai 6 kalimat sederhana: (1) apa yang kamu suka (我喜欢听歌 / 我喜欢看电影), (2) kapan dan dengan siapa kamu melakukannya (星期天我和朋友去电影院), (3) penilaianmu dengan 好听 / 好看 / 好玩儿 (这个电影真好看！), (4) satu kegiatan tambahan dengan 也 atau 还 (我也喜欢唱歌), dan bila bisa (5) perasaanmu (很高兴). '
              'Pakai kata hari ini bila bisa (电影院, 电影, 电视, 歌, 唱, 听, 好听, 好看, 好玩儿, 休息, 听见, 晚饭, 女朋友, 票, 开始) dan kata lama (喜欢, 朋友, 星期天, 经常, 饭店).')
    copy = ('Tingkat: HSK 1 (Mandarin, Fase 1)\nKelas: Grammar+Writing 46, Rabu 30 Desember 2026\nSoal: ' + prompt + '\n\nJawaban saya:\n{{ANSWER}}\n\n'
            'Tolong koreksi jawaban saya: tunjukkan setiap kesalahan beserta alasannya, tuliskan versi perbaikannya (hanzi plus pinyin), beri skor per kriteria (isi, pola, kosakata, hanzi dan tanda baca), dan beri 3 catatan prioritas untuk latihan berikutnya.')
    return dict(t='writing', title='Writing: film, musik, dan waktu luang', level='HSK 1: 3 sampai 6 kalimat sederhana', prompt=prompt, placeholder='Contoh awal: 我喜欢听歌。',
        checks=[dict(label='3 sampai 6 kalimat', kind='sent', min=3, max=6),
                dict(label='Menyebut film, musik, atau TV (电影, 电视, 歌, 听, 唱歌, atau 电影院)', kind='re', re='电影|电视|歌|听|唱|电影院'),
                dict(label='Menyatakan suka atau ingin (喜欢 atau 想)', kind='re', re='喜欢|想'),
                dict(label='Memakai 也 atau 还 untuk menambah satu kegiatan', kind='re', re='也|还'),
                dict(label='Memberi penilaian (好看, 好听, 好玩儿, atau 好吃)', kind='re', re='好看|好听|好玩儿|好吃'),
                dict(label='Menyebut waktu atau teman (星期天, 晚上, 今天, 经常, atau 朋友)', kind='re', re='星期天|晚上|今天|经常|朋友'),
                dict(label='Berakhir dengan tanda baca (。！？)', kind='end')],
        model=m.glyph() + '<br><span class="ir" lang="id">' + m.tr(tr) + '</span><br><span class="ir">' + m.py + '</span>',
        rubric=['Isi (2 poin): kegiatan yang disukai, kapan atau dengan siapa, penilaian film/lagu, dan satu kegiatan tambahan.',
                'Pola (2 poin): kata sifat 好听/好看 dengan 很/真/太…了; penjelas + 的 + benda; 也 atau 还 di antara dua kegiatan; 在 + V (+ 呢); 听 atau 听见 dengan tepat.',
                'Kosakata (1 poin): memakai kata dari kelas hari ini (电影院, 电影, 电视, 歌, 唱, 听, 好听, 好看, 好玩儿, 休息, 听见, 晚饭, 女朋友, 票, 开始).'],
        copy=copy)


# ---------- 5 soal: buat kalimat dari vocab hari ini ----------
KAL = [
 dict(hz='好听', py='hǎo tīng', ar='enak didengar', cls='kata sifat (HSK 1)', ctx='Katakan kamu merasa sebuah lagu enak didengar.', re='好听', minc=6,
      model=S('这个 歌 真 好听 ， 我 很 喜欢 。'), tr='{歌:Lagu} {这个:ini} {真:sungguh} {好听:enak didengar}, {我:aku} {很:sangat} {喜欢:suka}.',
      note='好听 dipakai untuk lagu dan suara, dengan 很 / 真 / 太…了 dan tanpa 是: 这个歌很好听. Penjelas: 好听的歌 = lagu yang enak didengar.', err='这个 歌 是 好听 (kata sifat tanpa 是: 这个歌很好听).'),
 dict(hz='休息', py='xiū xi', ar='beristirahat', cls='kata kerja (HSK 1)', ctx='Katakan kepada temanmu yang lelah untuk beristirahat.', re='休息', minc=6,
      model=S('你 累 了 ， 休息 一下 吧 。'), tr='{你:Kamu} {累:lelah}, {休息:istirahat} {一下:sebentar} ya.',
      note='休息 + 一下 = istirahat sebentar; 吧 di akhir membuat kalimat menjadi ajakan lembut. Lama waktu: 休息十分钟.', err='你 休息 吧 一下 (一下 sesudah kata kerja: 休息一下吧).'),
 dict(hz='电影院', py='diàn yǐng yuàn', ar='bioskop', cls='kata benda (HSK 1)', ctx='Katakan kamu dan temanmu pergi ke bioskop hari Minggu.', re='电影院', minc=6,
      model=S('星期天 我 和 朋友 去 电影院 看 电影 。'), tr='{星期天:Hari Minggu} {我:aku} {和:bersama} {朋友:teman} {去:pergi ke} {电影院:bioskop} {看:menonton} {电影:film}.',
      note='去 + tempat + kata kerja (连动句): 去电影院看电影. 和 + orang sebelum kata kerja: 我和朋友去…', err='我 看 电影 去 电影院 (urutan kejadian: 去电影院看电影).'),
 dict(hz='听见', py='tīng jiàn', ar='mendengar', cls='kata kerja (HSK 1)', ctx='Katakan kamu tidak mendengar apa yang temanmu bilang.', re='听见', minc=6,
      model=S('对不起 ， 我 没 听见 你 说话 。'), tr='{对不起:Maaf}, {我:aku} {没:tidak} {听见:mendengar} {你:kamu} {说话:berbicara}.',
      note='听见 = mendengar (hasil); disangkal dengan 没: 没听见. 听 sendirian = mendengarkan dengan sengaja.', err='我 不 听见 你 (hasil disangkal dengan 没: 我没听见你).'),
 dict(hz='开始', py='kāi shǐ', ar='mulai', cls='kata kerja (HSK 2, baru)', ctx='Katakan filmnya mulai pukul tujuh malam.', re='开始', minc=6,
      model=S('电影 晚上 七 点 开始 。'), tr='{电影:Film} {晚上:malam} pukul tujuh {开始:mulai}.',
      note='Waktu ditaruh sebelum kata kerja: 晚上七点开始. 开始 + kata kerja = mulai melakukan: 开始唱歌.', err='电影 开始 晚上 七 点 (waktu sebelum kata kerja: 晚上七点开始).'),
]


def kalimat():
    items = []
    for i, k in enumerate(KAL, 1):
        wh = word(k['hz'], k['py']).glyph()
        try:
            trh = k['model'].tr(k['tr'])
        except KeyError:
            trh = re.sub(r'\{([^:{}]+):([^{}]*)\}', r'\2', k['tr'])
        items.append(dict(hz=k['hz'], wh=wh + ' <span class="hw w%d"><b>%s</b></span> · <span lang="id">%s</span> <span class="ir" lang="id">(%s)</span>' % (word(k['hz']).toks[0]['col'], disp(k['py']), k['ar'], k['cls']),
                          ctx=k['ctx'], re=k['re'], minc=k['minc'],
                          model=k['model'].glyph() + '<br><span class="ir">%s</span><br><span class="ir" lang="id">%s</span>' % (k['model'].py, trh),
                          note=k['note'], err=k['err'], plain='%s (%s, %s)' % (k['hz'], disp(k['py']), k['ar'])))
    allowed = ''.join(sorted(set(''.join(H1) + '票开始经常一起等累生日可能为什么上网打开帮忙告诉忘记得手表完会儿有意思准备')))
    head = ('Tingkat: HSK 1 (Mandarin, Fase 1)\nKelas: Grammar+Writing 46, Rabu 30 Desember 2026 (tema Film, Musik, dan Waktu Luang)\n'
            'Latihan: buat SATU kalimat HSK 1 dalam bahasa Mandarin untuk tiap kata vocab hari ini (boleh memakai pola grammar hari ini).\n')
    tail = ('\nTolong koreksi tiap kalimat saya: tunjukkan kesalahan beserta alasannya, tuliskan versi perbaikannya (hanzi plus pinyin), beri skor per kriteria (kata target dipakai dengan tepat, pola/urutan kata, kosakata HSK 1, hanzi dan tanda baca), '
            'lalu beri 3 catatan prioritas untuk latihan berikutnya.')
    return dict(t='kalimat', title='Buat kalimat dari vocab hari ini', level='HSK 1: 5 kalimat, satu kata per soal',
                intro='Tulis SATU kalimat bahasa Mandarin yang memakai kata target di tiap soal. Boleh juga memakai pola grammar hari ini (好听/好看 dengan 很/真/太…了, penjelas + 的 + benda, 也 / 还, 在 + V + 呢, 听 / 听见). Cek mandiri hanya berupa centang per kriteria karena kalimat bebas tidak bisa dinilai benar/salah mutlak; hasil lengkapnya dikoreksi Claude lewat tombol salin di bawah.',
                items=items, allowed=allowed, copy_head=head, copy_tail=tail)


def build():
    data = {'tabs': [{'id': 'pola', 'label': '1 · Pola', 'blocks': [{'t': 'html', 'html': pola()}]},
                     {'id': 'latihan', 'label': '2 · Latihan', 'blocks': [mcq_g(), fill_g()]},
                     {'id': 'writing', 'label': '3 · Writing', 'blocks': [writing()]},
                     {'id': 'kalimat', 'label': '4 · Kalimat Vocab', 'blocks': [kalimat()]}]}
    shell = ROOT + '/grammar-writing-8/2026-12/grammar-writing-8_kamis_3_12_2026.html'
    sub = 'Fase 1, Rabu 30 Desember 2026. Pola utama kata sifat 好听 / 好看 dengan 很 / 真 / 太…了 dan penjelas + 的 + benda; pola pendukung 也 / 还, 在 + V + 呢 dengan 你呢, serta 听 / 听见. Tema Film, Musik, dan Waktu Luang, sama dengan Listening 47 dan Vocab 46. Latihan, tugas Writing, lalu 5 soal membuat kalimat dari vocab hari ini.'
    how = ['Baca tab Pola dulu. Ada bentuk Formal dan Sehari-hari.', 'Kerjakan Latihan (pilihan ganda dan isian). Jawaban salah dibahas lengkap.', 'Tulis di tab Writing dan tab Kalimat Vocab, cek mandiri, lalu salin untuk dikoreksi Claude di Project khusus.']
    footer = ('Sumber/acuan: silabus HSK 3.0 (2025), butir grammar HSK 1 (repo krmanik/HSK-3.0, “HSK Grammar/HSK 1.txt”): 形容词谓语句; 感叹句; 定语; 结构助词 的1; 并列复句 (也, 还); 进行态; 语气助词 呢; 动词 + 见. '
              'Ide topik perbandingan dari halaman indeks grammar Mandarin Bean (的, 吗/呢/吧, 也 vs 还); penjelasan dan contoh ditulis sendiri. Kata yang dipakai dari kosakata HSK 1, Vocab 46 (kata baru HSK 2: 票, 开始), dan kelas sebelumnya. Kelas dibuat dengan bantuan Claude.')
    T = 'Film dan Musik: 好听/好看, adj + 的 + benda, 也/还, 在 + V + 呢, 听见'
    shell_data_page(shell, OUT, 'Grammar+Writing 46 · Mandarin HSK 1 · ' + T, 'Grammar+Writing 46: Mandarin HSK 1 · ' + T, sub, how, footer, data)
    s = open(OUT, encoding='utf-8').read()
    a = "var tabs=D.tabs;"
    assert a in s
    s = s.replace(a, KALIMAT_JS + a, 1)
    b = "else if(b.t==='writing')writing(card,b);"
    assert b in s
    s = s.replace(b, b + "else if(b.t==='kalimat')kalimat(card,b);", 1)
    open(OUT, 'w', encoding='utf-8').write(s)
    print('ok', OUT, len(s))


if __name__ == '__main__':
    os.makedirs(os.path.dirname(OUT), exist_ok=True); build()
