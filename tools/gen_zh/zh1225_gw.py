import sys, os, re, json, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zhlib
from zhlib import *
import zh1214_gw as OLD  # pakai ulang JS Kalimat Vocab dan helper
import zh1225_gw_s
from zh1225_gw_s import S, disp
ROOT = '/home/claude/work-zh'
OUT = ROOT + '/grammar-writing-40/2026-12/grammar-writing-40_jumat_25_12_2026.html'
H1 = json.load(open('/tmp/hsk/New HSK (2025)/hsk_all_words.json'))['hsk1']
KALIMAT_JS = OLD.KALIMAT_JS


def head_glyphs(sents, sep=' / '):
    return sep.join(x if isinstance(x, str) else x.glyph() for x in sents)


def fs(s): return s.glyph() + ' (' + s.py + ')'


def art(heads, mean, exs, note):
    e = ''.join('<div class="exl"><div class="zhq">%s</div><div class="gloss" lang="id">%s</div></div>' % (s.glyph(), s.tr(t)) for s, t in exs)
    return '<article class="gp"><h4 class="gph">%s</h4><p class="mean" lang="id">%s</p><div class="exs">%s</div><p class="note" lang="id">%s</p></article>' % (head_glyphs(heads), mean, e, note)


# contoh yang dipakai ulang: nama -> (kalimat, terjemahan berkunci)
EX = {
 'A1': ('我 买 了 两 个 苹果 。', '{我:Aku} sudah {买:membeli} {两:dua} {个:buah} apel.'),
 'A2': ('昨天 我们 去 了 机场 。', '{昨天:Kemarin} {我们:kami} sudah {去:pergi ke} {机场:bandara}.'),
 'A3': ('他 吃 了 水果 ， 也 喝 了 牛奶 。', '{他:Dia} sudah {吃:makan} {水果:buah}, {也:juga} sudah {喝:minum} susu.'),
 'A4': ('我 没有 买 机票 。', '{我:Aku} {没有:belum} {买:membeli} {机票:tiket pesawat}.'),
 'A5': ('你 买 了 机票 没有 ？', '{你:Kamu} sudah {买:membeli} {机票:tiket pesawat} {没有:atau belum}?'),
 'B1': ('我 家 离 机场 很 远 。', '{我:Aku} {家:rumah} {离:dari} {机场:bandara} {很:sangat} {远:jauh}.'),
 'B2': ('酒店 离 地铁 不 远 。', '{酒店:Hotel} {离:dari} {地铁:MRT} tidak {远:jauh}.'),
 'B3': ('从 我 家 到 机场 ， 坐 地铁 一 个 小时 。', '{从:Dari} {我:rumahku} {到:sampai} {机场:bandara}, {坐:naik} {地铁:MRT} satu {小时:jam}.'),
 'B4': ('从 酒店 到 商店 ， 走路 十 分钟 。', '{从:Dari} {酒店:hotel} {到:sampai} {商店:toko}, {走路:jalan kaki} {十:sepuluh} {分钟:menit}.'),
 'B5': ('机场 离 这里 远 吗 ？', '{机场:Bandara} {离:dari} {这里:sini} {远:jauh}?'),
 'C1': ('机场 里 有 一 个 商店 。', '{机场:Di bandara} ada {一:satu} {个:buah} {商店:toko}.'),
 'C2': ('商店 里 有 很 多 水果 。', '{商店:Di toko} ada {很:sangat} {多:banyak} {水果:buah}.'),
 'C3': ('酒店 里 没有 商店 。', '{酒店:Di hotel} {没有:tidak ada} {商店:toko}.'),
 'C4': ('这里 有 地铁 吗 ？', '{这里:Di sini} {有:ada} {地铁:MRT}?'),
 'C5': ('这 个 酒店 里 有 两 个 商店 。', '{酒店:Di hotel} {这:ini} ada {两:dua} {个:buah} {商店:toko}.'),
 'D1': ('我 想 给 家人 买 水果 。', '{我:Aku} {想:ingin} {给:untuk} {家人:keluarga} {买:membeli} {水果:buah}.'),
 'D2': ('他 给 妈妈 买 了 一 个 手机 。', '{他:Dia} {给:untuk} {妈妈:ibu} {买:membeli} sudah {一:satu} {个:buah} {手机:ponsel}.'),
 'D3': ('爸爸 给 我 买 了 机票 。', '{爸爸:Ayah} {给:untuk} {我:aku} {买:membelikan} sudah {机票:tiket pesawat}.'),
 'D4': ('你 想 给 谁 买 东西 ？', '{你:Kamu} {想:ingin} {给:untuk} {谁:siapa} {买:membeli} {东西:barang}?'),
 'D5': ('这 个 商店 卖 水果 ， 也 卖 牛奶 。', '{商店:Toko} {这:ini} {卖:menjual} {水果:buah}, {也:juga} {卖:menjual} susu.'),
 'E1': ('这 个 太 贵 了 。', '{这:Yang ini} {太:terlalu} {贵:mahal}.'),
 'E2': ('便宜 一点儿 吧 。', '{便宜:Murahkan} {一点儿:sedikit} ya.'),
 'E3': ('机场 的 水果 很 贵 ， 商店 的 水果 很 便宜 。', '{机场:Buah di bandara} {很:sangat} {贵:mahal}, {商店:buah di toko} {便宜:murah}.'),
 'E4': ('这 个 苹果 多少 钱 ？', '{苹果:Apel} {这:ini} {多少:berapa} {钱:harganya}?'),
 'E5': ('好 ， 我 就 买 这 个 。', '{好:Baik}, {我:aku} {就:kalau begitu} {买:beli} {这:yang ini}.'),
}


def E(k):
    s, t = EX[k]
    return ex(S(s), t)


def EXL(*ks):
    return [(S(EX[k][0]), EX[k][1]) for k in ks]




def pola():
    a1 = art(['V + 了 + (jumlah) + benda', '没有 + V (tanpa 了)', 'V + 了 + benda + 没有 ？'],
        'Pola utama 1: 了 sebagai penanda tindakan yang sudah selesai (butir HSK 1: 动态助词“了1”, 完成态). Taruh 了 langsung sesudah kata kerja: 买了, 去了, 吃了. Kalau ada jumlah, urutannya V + 了 + angka + penggolong + benda: 我买了两个苹果 = aku sudah membeli dua apel. Kata waktu lampau (昨天, 去年) membantu, tetapi 了 tidak sama dengan “lampau” dalam bahasa Indonesia: 了 menandai tindakan yang SELESAI, jadi kebiasaan atau rutinitas tidak memakai 了 (我每天坐地铁 = tiap hari aku naik MRT). Negatif memakai 没有 (atau 没) sebelum kata kerja dan 了 DIHILANGKAN: 我没有买机票 = aku belum membeli tiket. 不 tidak dipakai untuk menyangkal tindakan yang sudah lewat. Pertanyaan “sudah … atau belum?”: V + 了 + benda + 没有？ atau pakai 吗: 你买了机票吗？',
        EXL('A1', 'A2', 'A3', 'A4', 'A5'),
        'Formal: ' + fs(S('请问 ， 您 买 了 机票 没有 ？')) + ' = Permisi, apakah Anda sudah membeli tiket pesawat? Sehari-hari: ' + fs(S('你 买 了 机票 没有 ？')) + ' = Sudah beli tiket belum? Salah umum: 我没有买了机票 (setelah 没有 jangan pakai 了: 我没有买机票), 我买两个了苹果 (了 menempel di kata kerja: 我买了两个苹果), dan 我不买机票 untuk “belum membeli” (不 = tidak mau/tidak akan; untuk tindakan yang belum terjadi pakai 没有).')
    a2 = art(['A + 离 + B + 远 / 不远', '从 + A + 到 + B + (cara/lama)'],
        'Pola utama 2 (pola tambahan HSK 2: 离 dan 从 ditandai kata baru di Vocab 40; 到 sudah diajarkan): jarak dan rute. “A 离 B 远” = A jauh dari B; 离 menyatakan jarak antara dua tempat, jadi A dan B berdiri sejajar: 我家离机场很远. Kata sifat 远 dipakai dengan 很 (positif) atau 不 (negatif), tanpa 是: 不远, 很远. Sebaliknya “从 A 到 B” = dari A sampai ke B, menunjuk titik awal dan tujuan sebuah perjalanan, lalu disusul cara atau lamanya: 从酒店到商店，走路十分钟 (jalan kaki sepuluh menit); 从我家到机场，坐地铁一个小时. Ingat: 离 = jarak antara dua titik; 从…到… = rute dari titik awal ke tujuan. Pertanyaan: 机场离这里远吗？',
        EXL('B1', 'B2', 'B3', 'B4', 'B5'),
        'Formal: ' + fs(S('请问 ， 机场 离 这里 远 吗 ？')) + ' = Permisi, apakah bandara jauh dari sini? Sehari-hari: ' + fs(S('机场 离 这里 远 吗 ？')) + ' = Bandara jauh dari sini? Salah umum: 我家从机场很远 (jarak pakai 离, bukan 从: 我家离机场很远), 离酒店到商店 (rute pakai 从: 从酒店到商店), dan 我家离机场是远 (tanpa 是: 我家离机场很远).')
    a3 = art(['tempat + 里 + 有 + angka + penggolong + benda', '没有', '有 … 吗 ？'],
        'Pola pendukung 1: kalimat keberadaan “di tempat X ada Y” (butir HSK 1: 存现句1, 处所 + 有 + 数量短语 + 名词; 方位名词 里; 有字句1). Tempat di awal, lalu 有, lalu benda yang ada: 机场里有一个商店 = di bandara ada sebuah toko. Negatif 没有 (bukan 不有): 酒店里没有商店. Bertanya: 这里有地铁吗？ Bedakan dengan 在: 在 = “berada di” dengan benda sebagai subjek (商店在机场里), sedangkan 有 memperkenalkan sesuatu yang ada di sebuah tempat (机场里有商店). Pada 15 Desember sudah dibahas 有 vs 在 untuk rumah dan kamar; hari ini penerapannya untuk bandara, hotel, dan toko.',
        EXL('C1', 'C2', 'C3', 'C4', 'C5'),
        'Formal: ' + fs(S('请问 ， 这里 有 地铁 吗 ？')) + ' = Permisi, apakah di sini ada MRT? Sehari-hari: ' + fs(S('这里 有 地铁 吗 ？')) + ' = Di sini ada MRT? Salah umum: 机场里是一个商店 (untuk “ada” pakai 有), 酒店里不有商店 (negatif: 没有), dan 有机场里一个商店 (tempat di depan: 机场里有一个商店).')
    a4 = art(['给 + penerima + 买 + benda', '买 vs 卖', '卖 + benda'],
        'Pola pendukung 2: 给 sebagai kata depan “untuk” yang memperkenalkan penerima manfaat (butir HSK 1: 介词 引出对象; 连动 / 双宾语句 yang sudah dipelajari dengan 给 dan 送). Urutan: 给 + orang + kata kerja + benda: 我想给家人买水果 = aku ingin membelikan buah untuk keluarga. Bisa digabung dengan 了: 爸爸给我买了机票 = ayah (sudah) membelikanku tiket. Pasangan yang wajib dibedakan: 买 (mǎi, nada 3) = membeli, 卖 (mài, nada 4) = menjual. Penjual: 商店卖水果; pembeli: 我去买水果. Pertanyaan “untuk siapa”: 给谁买东西？',
        EXL('D1', 'D2', 'D3', 'D4', 'D5'),
        'Formal: ' + fs(S('我 想 给 家人 买 一些 水果 。')) + ' = Saya ingin membelikan sedikit buah untuk keluarga. Sehari-hari: ' + fs(S('我 给 家人 买 水果 。')) + ' = Aku beliin buah buat keluarga. Salah umum: 我想买给家人水果 (给 + penerima sebelum kata kerja 买: 我想给家人买水果), 他买给妈妈了手机 (了 sesudah 买: 他给妈妈买了手机), dan mencampur 买 dan 卖 (商店买水果 salah: 商店卖水果).')
    a5 = art(['太 + kata sifat + 了', '便宜 + 一点儿 + 吧', '好 + 就 + 买'],
        'Pola pendukung 3: tawar-menawar singkat di toko oleh-oleh (butir HSK 1: 太, 一点儿, 吧, 多少钱; 就 pola tambahan HSK 2). 太 + kata sifat + 了 = terlalu / sangat (太贵了); 便宜一点儿吧 = murahkan sedikit ya (kata sifat + 一点儿 untuk minta lebih …, 吧 menghaluskan permintaan); 我就买这个 = kalau begitu aku beli yang ini (就 menandai keputusan). Bertanya harga: 这个苹果多少钱？ Perbandingan sederhana tanpa 比: pasang dua kalimat berdampingan (机场的水果很贵，商店的水果很便宜).',
        EXL('E1', 'E2', 'E3', 'E4', 'E5'),
        'Formal: ' + fs(S('请问 ， 可以 便宜 一点儿 吗 ？')) + ' = Permisi, bolehkah lebih murah sedikit? Sehari-hari: ' + fs(S('便宜 一点儿 吧 。')) + ' = Murahin dikit dong. Salah umum: 太贵 (tanpa 了 terasa menggantung: 太贵了), 一点儿便宜 (kata sifat dulu: 便宜一点儿), dan 我买就这个 (就 sebelum kata kerja: 我就买这个).')
    return ('<h3 lang="id">Pola utama: V + 了 (tindakan selesai) dan 没有, 离 … 远 dan 从 … 到 …; pola pendukung: 有 (tempat + 里 + 有 + benda), 给 + penerima + 买 dan 买 vs 卖, 太 … 了 / 便宜一点儿吧</h3><p class="instr" lang="id">Tema sama dengan Listening 41 dan Vocab 40 hari ini: jalan-jalan, tiket, hotel, dan oleh-oleh. Butir resmi HSK 1 (silabus 2025, acuan krmanik/HSK-3.0 “HSK Grammar/HSK 1.txt”): 动态助词“了1” (完成态); 否定副词 没(有); 正反问句 / 是非问句; 存现句1 (处所 + 有 + 数量短语 + 名词); 方位名词 里; 介词 (引出对象) 给; 双宾语句1; 程度副词 太; 语气助词 吧; 疑问代词 多少、谁. 离, 从, 就 adalah pola tambahan HSK 2 (ditandai). Kata yang dipakai ada di HSK 1; kata baru HSK 2 dari Vocab 40 (旅游, 机场, 机票, 酒店, 地铁, 走路, 离, 远, 从) ditandai di kelas Vocab.</p>'
            '<div class="exs" style="gap:12px">' + a1 + a2 + a3 + a4 + a5 + '</div>')


_RNG = random.Random(1225)


def mcq_g():
    qs = []

    def add(q, items, why, tip):
        """items[0] = jawaban benar; urutan opsi diacak (seed tetap) dan pembahasan ikut diacak."""
        idx = list(range(len(items)))
        _RNG.shuffle(idx)
        opts = [items[i].glyph() for i in idx]
        ans = idx.index(0)
        qs.append(dict(q=q, opts=opts, ans=ans, why=[kw(why[i]) for i in idx], tip=tip))

    add('“Aku sudah membeli dua apel.” dalam bahasa Mandarin adalah …',
        [S('我 买 了 两 个 苹果 。'), S('我 买 两 了 个 苹果 。'), S('我 了 买 两 个 苹果 。'), S('我 买 苹果 两 个 了 。')],
        ['Benar. 了 menempel langsung sesudah kata kerja {买:买}, lalu jumlah dan benda. ' + E('A1'),
         '了 tidak boleh diselipkan di antara angka dan penggolong (两了个). ' + E('A1'),
         '了 harus sesudah kata kerja, bukan sebelumnya. ' + E('A3'),
         'Angka + penggolong + benda ditaruh sesudah kata kerja, bukan sesudah bendanya. ' + E('A1')],
        'V + 了 + angka + penggolong + benda.')
    add('“Kemarin kami sudah pergi ke bandara.” dalam bahasa Mandarin adalah …',
        [S('昨天 我们 去 了 机场 。'), S('昨天 我们 了 去 机场 。'), S('我们 去 了 昨天 机场 。'), S('昨天 去 了 我们 机场 。')],
        ['Benar. Kata waktu di awal, lalu subjek, lalu 去 + 了 + tempat. ' + E('A2'),
         '了 sesudah kata kerja 去, bukan sebelumnya. ' + E('A2'),
         'Kata waktu (昨天) ditaruh sebelum kata kerja, bukan di antara 了 dan tempat. ' + E('A2'),
         'Subjek (我们) harus sebelum kata kerja. ' + E('A2')],
        'Kata waktu + subjek + V + 了 + tempat.')
    add('“Aku belum membeli tiket pesawat.” dalam bahasa Mandarin adalah …',
        [S('我 没有 买 机票 。'), S('我 没有 买 了 机票 。'), S('我 不 买 了 机票 。'), S('我 买 没有 机票 。')],
        ['Benar. Negatif tindakan selesai = {没有:没有} + kata kerja, tanpa 了. ' + E('A4'),
         'Setelah 没有 jangan memakai 了. ' + E('A4'),
         '不 menyangkal kemauan atau kebiasaan, bukan tindakan yang belum terjadi; dan jangan ditambah 了. ' + E('A4'),
         '没有 harus sebelum kata kerja 买. ' + E('A4')],
        '没有 + V (tanpa 了) = belum/tidak pernah melakukan.')
    add('“Apakah kamu sudah membeli tiket pesawat atau belum?” dalam bahasa Mandarin adalah …',
        [S('你 买 了 机票 没有 ？'), S('你 买 了 机票 没有 吗 ？'), S('你 买 没有 了 机票 ？'), S('你 没有 买 了 机票 ？')],
        ['Benar. V + 了 + benda + {没有:没有}？ meminta jawaban sudah atau belum. ' + E('A5'),
         'Pertanyaan dengan 没有 di akhir tidak memakai 吗 lagi. ' + E('A5'),
         '没有 ditaruh di akhir kalimat, bukan sebelum 了. ' + E('A5'),
         '没有 sebelum kata kerja membuat kalimat negatif, bukan pertanyaan; lalu 了 tidak dipakai. ' + E('A4')],
        'V + 了 + benda + 没有？ atau V + 了 + benda + 吗？')
    add('“Rumahku jauh dari bandara.” dalam bahasa Mandarin adalah …',
        [S('我 家 离 机场 很 远 。'), S('我 家 从 机场 很 远 。'), S('我 家 机场 离 很 远 。'), S('我 离 家 机场 很 远 。')],
        ['Benar. A {离:离} B 远: jarak antara dua tempat. ' + E('B1'),
         '从 menunjukkan titik awal gerakan; jarak antara dua tempat memakai 离. ' + E('B3'),
         '离 harus berada di antara dua tempat (A 离 B). ' + E('B1'),
         'Dua tempat (我家, 机场) harus mengapit 离. ' + E('B1')],
        'A 离 B + 很远 / 不远.')
    add('“Dari hotel ke toko, jalan kaki sepuluh menit.” dalam bahasa Mandarin adalah …',
        [S('从 酒店 到 商店 ， 走路 十 分钟 。'), S('离 酒店 到 商店 ， 走路 十 分钟 。'), S('从 酒店 商店 到 ， 走路 十 分钟 。'), S('从 到 酒店 商店 ， 走路 十 分钟 。')],
        ['Benar. {从:从} A 到 B menunjuk rute, lalu cara dan lamanya. ' + E('B4'),
         '离 dipakai untuk jarak (A 离 B 远), bukan untuk rute dengan 到. ' + E('B1'),
         '到 harus sebelum tujuan (商店), bukan sesudahnya. ' + E('B4'),
         '从 sebelum titik awal dan 到 sebelum tujuan, bukan berdampingan. ' + E('B3')],
        '从 A 到 B = dari A ke B; 离 = jarak.')
    add('“Di dalam bandara ada sebuah toko.” dalam bahasa Mandarin adalah …',
        [S('机场 里 有 一 个 商店 。'), S('机场 里 在 一 个 商店 。'), S('有 机场 里 一 个 商店 。'), S('机场 里 一 个 有 商店 。')],
        ['Benar. Tempat + 里 + {有:有} + angka + penggolong + benda. ' + E('C1'),
         '在 dipakai dengan benda sebagai subjek (商店在机场里), bukan untuk memperkenalkan benda dengan jumlah. ' + E('C1'),
         'Tempat harus di awal kalimat. ' + E('C1'),
         '有 harus sebelum angka dan penggolong. ' + E('C5')],
        'tempat + 里 + 有 + angka + penggolong + benda.')
    add('“Aku ingin membelikan buah untuk keluarga.” dalam bahasa Mandarin adalah …',
        [S('我 想 给 家人 买 水果 。'), S('我 想 买 给 家人 水果 。'), S('我 给 想 家人 买 水果 。'), S('我 想 买 水果 家人 给 。')],
        ['Benar. {给:给} + penerima sebelum kata kerja 买. ' + E('D1'),
         '给 + penerima harus sebelum 买, bukan sesudahnya. ' + E('D1'),
         '想 sebelum kata kerja; 给 家人 menjadi bagian sebelum 买. ' + E('D1'),
         'Penerima dan benda tidak boleh dibalik; urutan: 给 家人 买 水果. ' + E('D1')],
        '给 + penerima + V + benda.')
    add('“Ayah sudah membelikan aku tiket pesawat.” dalam bahasa Mandarin adalah …',
        [S('爸爸 给 我 买 了 机票 。'), S('爸爸 买 给 我 了 机票 。'), S('爸爸 给 买 我 了 机票 。'), S('我 爸爸 给 买 了 机票 。')],
        ['Benar. 给 + 我 + 买 + {了:了} + benda. ' + E('D3'),
         '给 + penerima harus sebelum kata kerja 买. ' + E('D2'),
         'Penerima (我) langsung sesudah 给. ' + E('D3'),
         'Subjek (爸爸) harus di depan. ' + E('D3')],
        '给 + penerima + V + 了 + benda.')
    add('“Murahkan sedikit ya.” dalam bahasa Mandarin adalah …',
        [S('便宜 一点儿 吧 。'), S('一点儿 便宜 吧 。'), S('便宜 吧 一点儿 。'), S('吧 便宜 一点儿 。')],
        ['Benar. kata sifat + {一点儿:一点儿} + 吧 (menghaluskan permintaan). ' + E('E2'),
         'Kata sifat (便宜) dulu, baru 一点儿. ' + E('E2'),
         '吧 ditaruh di akhir kalimat. ' + E('E2'),
         '吧 tidak dipakai di awal kalimat. ' + E('E2')],
        'kata sifat + 一点儿 + 吧.')
    return dict(t='mcq', title='Pilihan ganda: 了 + 没有, 离/从…到, 有, 给 + 买, 太…了', instr='Pilih satu jawaban. Pembahasan muncul setelah menjawab.', qs=qs)


def fill_g():
    qs = []

    def add(q, ans, show, e, hint, tip): qs.append(dict(q=q, ans=ans, show=show, e=kw(e), hint=hint, tip=tip))
    add('我买___两个苹果。 (penanda tindakan selesai; satu huruf; hanzi atau pinyin)', ['le', '了'], 'le (了)', '买{了:了}两个苹果 = sudah membeli dua apel. ' + E('A1'), 'tanpa nada', '了 sesudah kata kerja.')
    add('我___买机票。 (belum; dua huruf; hanzi atau pinyin)', ['meiyou', '没有', 'mei you', 'mei', '没'], 'méi yǒu (没有)', '{没有:没有} + kata kerja = belum. ' + E('A4'), 'tanpa nada, spasi boleh', '没有 + V (tanpa 了).')
    add('我家___机场很远。 (berjarak dari; satu huruf; tulis hanzi)', ['离'], 'lí (离)', '我家{离:离}机场很远. ' + E('B1'), 'hanzi', '离 untuk jarak; 里 (lǐ) = di dalam.')
    add('___我家到机场，坐地铁一个小时。 (dari; satu huruf; hanzi atau pinyin)', ['cong', '从'], 'cóng (从)', '{从:从}我家到机场. ' + E('B3'), 'tanpa nada', '从 A 到 B = dari A ke B.')
    add('机场里___一个商店。 (ada; satu huruf; hanzi atau pinyin)', ['you', '有'], 'yǒu (有)', '机场里{有:有}一个商店. ' + E('C1'), 'tanpa nada', '有 memperkenalkan benda yang ada di suatu tempat.')
    add('我想___家人买水果。 (untuk; satu huruf; hanzi atau pinyin)', ['gei', '给'], 'gěi (给)', '想{给:给}家人买水果. ' + E('D1'), 'tanpa nada', '给 + penerima sebelum kata kerja.')
    add('便宜一点儿___。 (partikel yang menghaluskan permintaan; satu huruf; hanzi atau pinyin)', ['ba', '吧'], 'ba (吧)', '便宜一点儿{吧:吧}. ' + E('E2'), 'tanpa nada', '吧 menghaluskan permintaan.')
    add('这个太___了。 (mahal; satu huruf; tulis hanzi atau pinyin)', ['gui', '贵'], 'guì (贵)', '太{贵:贵}了 = terlalu mahal. ' + E('E1'), 'tanpa nada', '太 + kata sifat + 了.')
    add('你买了机票___？ (sudah atau belum; dua huruf; hanzi atau pinyin)', ['meiyou', '没有', 'mei you'], 'méi yǒu (没有)', '买了机票{没有:没有}？ = sudah beli tiket atau belum? ' + E('A5'), 'tanpa nada, spasi boleh', 'V + 了 + benda + 没有？')
    return dict(t='fill', title='Isian', instr='Ketik jawaban lalu tekan Periksa. Pinyin tanpa nada diterima, kecuali soal yang meminta hanzi.', qs=qs)


def writing():
    m = S('去年 我 和 家人 去 上海 旅游 。 我们 坐 飞机 去 ， 机票 很 贵 。 酒店 离 地铁 不 远 ， 我们 走路 去 商店 。 我 给 朋友 买 了 水果 。')
    tr = '{去年:Tahun lalu} {我:aku} {和:bersama} {家人:keluarga} {去:pergi} ke Shanghai {旅游:berwisata}. {我们:Kami} {坐:naik} {飞机:pesawat} {去:ke sana}, {机票:tiket pesawat} {很:sangat} {贵:mahal}. {酒店:Hotel} {离:dari} {地铁:MRT} tidak {远:jauh}, {我们:kami} {走路:berjalan kaki} {去:ke} {商店:toko}. {我:Aku} {给:untuk} {朋友:teman} {买:membeli} sudah {水果:buah}.'
    prompt = ('Ceritakan perjalananmu atau rencana jalan-jalanmu. Tulis 3 sampai 6 kalimat sederhana: (1) kapan dan dengan siapa kamu pergi ke mana (去年/明年, 我和家人去……旅游), (2) naik apa atau jalan kaki (坐飞机, 坐地铁, 走路), (3) jarak atau harga (酒店离……远/不远, 机票很贵, 水果很便宜), dan bila bisa (4) apa yang kamu beli untuk siapa (我给……买了……, 我没有买……). '
              'Pakai kata hari ini bila bisa (旅游, 机场, 机票, 酒店, 地铁, 走路, 离, 远, 从, 商店, 卖, 便宜, 贵, 水果, 家人) dan kata lama (想, 去, 坐, 给, 买, 东西, 和).')
    copy = ('Tingkat: HSK 1 (Mandarin, Fase 1)\nKelas: Grammar+Writing 40, Jumat 25 Desember 2026\nSoal: ' + prompt + '\n\nJawaban saya:\n{{ANSWER}}\n\n'
            'Tolong koreksi jawaban saya: tunjukkan setiap kesalahan beserta alasannya, tuliskan versi perbaikannya (hanzi plus pinyin), beri skor per kriteria (isi, pola, kosakata, hanzi dan tanda baca), dan beri 3 catatan prioritas untuk latihan berikutnya.')
    return dict(t='writing', title='Writing: jalan-jalan dan oleh-oleh', level='HSK 1: 3 sampai 6 kalimat sederhana', prompt=prompt, placeholder='Contoh awal: 去年，我和家人去上海旅游。',
        checks=[dict(label='3 sampai 6 kalimat', kind='sent', min=3, max=6),
                dict(label='Menyebut perjalanan (旅游, 去, atau 坐)', kind='re', re='旅游|去|坐'),
                dict(label='Menyebut kendaraan atau cara (飞机, 地铁, 走路, atau 坐)', kind='re', re='飞机|地铁|走路|坐'),
                dict(label='Menyebut jarak, harga, atau tempat (离, 远, 贵, 便宜, 酒店, 机场, atau 商店)', kind='re', re='离|远|贵|便宜|酒店|机场|商店'),
                dict(label='Memakai 了, 没有, atau 给 untuk bercerita tentang yang dibeli', kind='re', re='了|没有|给'),
                dict(label='Menyebut seseorang atau benda yang dibeli (家人, 朋友, 水果, atau 东西)', kind='re', re='家人|朋友|水果|东西'),
                dict(label='Berakhir dengan tanda baca (。！？)', kind='end')],
        model=m.glyph() + '<br><span class="ir" lang="id">' + m.tr(tr) + '</span><br><span class="ir">' + m.py + '</span>',
        rubric=['Isi (2 poin): kapan dan dengan siapa, naik apa atau jalan kaki, jarak atau harga, dan (bila bisa) apa yang dibeli untuk siapa.',
                'Pola (2 poin): V + 了 + benda untuk tindakan selesai; 没有 + V (tanpa 了) untuk “belum”; A 离 B 很远/不远; 从 A 到 B; tempat + 里 + 有 + benda; 给 + penerima + 买; 太……了 atau 便宜一点儿吧.',
                'Kosakata (1 poin): memakai kata dari kelas hari ini (旅游, 机场, 机票, 酒店, 地铁, 走路, 离, 远, 从, 商店, 卖, 便宜, 贵, 水果, 家人).'],
        copy=copy)


# ---------- 5 soal: buat kalimat dari vocab hari ini ----------
KAL = [
 dict(hz='旅游', py='lǚ yóu', ar='bepergian wisata', cls='kata kerja (HSK 2, baru)', ctx='Katakan kamu ingin berwisata ke suatu kota bersama keluarga atau teman.', re='旅游', minc=7,
      model=S('明年 我 想 和 朋友 去 北京 旅游 。'), tr='{明年:Tahun depan} {我:aku} {想:ingin} {和:bersama} {朋友:teman} {去:pergi} ke Beijing {旅游:berwisata}.',
      note='去 + tempat + 旅游: pergi berwisata ke suatu tempat. 和 + orang + 去 memperkenalkan teman perjalanan.', err='我 想 旅游 去 北京 (tempat sebelum 旅游: 我想去北京旅游).'),
 dict(hz='地铁', py='dì tiě', ar='kereta bawah tanah; MRT', cls='kata benda (HSK 2, baru)', ctx='Katakan kamu naik MRT dari hotel ke toko atau ke bandara.', re='地铁', minc=7,
      model=S('我们 坐 地铁 去 机场 。'), tr='{我们:Kami} {坐:naik} {地铁:MRT} {去:pergi ke} {机场:bandara}.',
      note='坐 + kendaraan + 去 + tempat: cara sebelum tujuan (kalimat berurutan).', err='我们 去 机场 坐 地铁 (cara dulu: 我们坐地铁去机场).'),
 dict(hz='离', py='lí', ar='berjarak dari', cls='kata depan (HSK 2, baru)', ctx='Jelaskan bahwa hotel tidak jauh dari bandara atau dari MRT.', re='离', minc=6,
      model=S('酒店 离 地铁 不 远 。'), tr='{酒店:Hotel} {离:dari} {地铁:MRT} tidak {远:jauh}.',
      note='A 离 B + 很远 / 不远: A dan B di kiri-kanan 离; jarak dengan 远, bukan 从.', err='酒店 从 地铁 不 远 (jarak pakai 离: 酒店离地铁不远).'),
 dict(hz='便宜', py='pián yi', ar='murah', cls='kata sifat', ctx='Katakan buah di sebuah toko murah (atau mahal) dibanding tempat lain.', re='便宜', minc=7,
      model=S('商店 的 水果 很 便宜 。'), tr='{商店:Buah di toko} {很:sangat} {便宜:murah}.',
      note='很 + kata sifat tanpa 是: 很便宜, 不便宜. Lawannya 贵.', err='商店 的 水果 是 便宜 (tanpa 是: 商店的水果很便宜).'),
 dict(hz='卖', py='mài', ar='menjual', cls='kata kerja', ctx='Katakan toko di dekat hotel menjual buah atau susu.', re='卖', minc=7,
      model=S('这 个 商店 卖 水果 和 牛奶 。'), tr='{这:Toko} {个:ini} {卖:menjual} {水果:buah} {和:dan} susu.',
      note='卖 + benda: menjual. Jangan tertukar dengan 买 (membeli): 商店卖, 我买.', err='这 个 商店 买 水果 (penjual = 卖: 这个商店卖水果).'),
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
    allowed = ''.join(sorted(set(''.join(H1) + '旅游机场票酒店地铁走路离远从商卖便宜贵水果家人饭馆午包子位咖啡奶茶绿鱼肉面最就慢意思洗手间杯')))
    head = ('Tingkat: HSK 1 (Mandarin, Fase 1)\nKelas: Grammar+Writing 40, Jumat 25 Desember 2026 (tema Jalan-jalan: Tiket, Hotel, dan Oleh-oleh)\n'
            'Latihan: buat SATU kalimat HSK 1 dalam bahasa Mandarin untuk tiap kata vocab hari ini (boleh memakai pola grammar hari ini).\n')
    tail = ('\nTolong koreksi tiap kalimat saya: tunjukkan kesalahan beserta alasannya, tuliskan versi perbaikannya (hanzi plus pinyin), beri skor per kriteria (kata target dipakai dengan tepat, pola/urutan kata, kosakata HSK 1, hanzi dan tanda baca), '
            'lalu beri 3 catatan prioritas untuk latihan berikutnya.')
    return dict(t='kalimat', title='Buat kalimat dari vocab hari ini', level='HSK 1: 5 kalimat, satu kata per soal',
                intro='Tulis SATU kalimat bahasa Mandarin yang memakai kata target di tiap soal. Boleh juga memakai pola grammar hari ini (V + 了 dan 没有, 离/从…到, tempat + 里 + 有, 给 + penerima + 买, 太…了 dan 便宜一点儿吧). Cek mandiri hanya berupa centang per kriteria karena kalimat bebas tidak bisa dinilai benar/salah mutlak; hasil lengkapnya dikoreksi Claude lewat tombol salin di bawah.',
                items=items, allowed=allowed, copy_head=head, copy_tail=tail)


def build():
    data = {'tabs': [{'id': 'pola', 'label': '1 · Pola', 'blocks': [{'t': 'html', 'html': pola()}]},
                     {'id': 'latihan', 'label': '2 · Latihan', 'blocks': [mcq_g(), fill_g()]},
                     {'id': 'writing', 'label': '3 · Writing', 'blocks': [writing()]},
                     {'id': 'kalimat', 'label': '4 · Kalimat Vocab', 'blocks': [kalimat()]}]}
    shell = ROOT + '/grammar-writing-8/2026-12/grammar-writing-8_kamis_3_12_2026.html'
    sub = 'Fase 1, Jumat 25 Desember 2026. Pola utama V + 了 (tindakan selesai) dengan 没有, serta 离 … 远 dan 从 … 到 …; pola pendukung tempat + 里 + 有 + benda, 给 + penerima + 买 (dan 买 vs 卖), 太 … 了 dan 便宜一点儿吧. Tema Jalan-jalan: Tiket, Hotel, dan Oleh-oleh, sama dengan Listening 41 dan Vocab 40. Latihan, tugas Writing, lalu 5 soal membuat kalimat dari vocab hari ini.'
    how = ['Baca tab Pola dulu. Ada bentuk Formal dan Sehari-hari.', 'Kerjakan Latihan (pilihan ganda dan isian). Jawaban salah dibahas lengkap.', 'Tulis di tab Writing dan tab Kalimat Vocab, cek mandiri, lalu salin untuk dikoreksi Claude di Project khusus.']
    footer = ('Sumber/acuan: silabus HSK 3.0 (2025), butir grammar HSK 1 (repo krmanik/HSK-3.0, “HSK Grammar/HSK 1.txt”): 动态助词“了1” (完成态); 否定副词 没(有); 存现句1 (处所 + 有 + 数量短语 + 名词); 方位名词 里; 介词 给 (引出对象); 程度副词 太; 语气助词 吧; 疑问代词 多少、谁; 是非问句. '
              'Pola 离 … 远, 从 … 到 …, dan 就 adalah pola tambahan HSK 2 (ditandai). Ide topik perbandingan dari halaman indeks grammar Mandarin Bean (了 untuk tindakan selesai, 不 vs 没, 买 vs 卖); penjelasan dan contoh ditulis sendiri. Kata yang dipakai dari kosakata HSK 1, Vocab 40 (kata baru HSK 2: 旅游, 机场, 机票, 酒店, 地铁, 走路, 离, 远, 从), dan kelas sebelumnya. Kelas dibuat dengan bantuan Claude.')
    T = 'Jalan-jalan: V + 了, 没有, 离/从…到, 有, 给 + 买'
    shell_data_page(shell, OUT, 'Grammar+Writing 40 · Mandarin HSK 1 · ' + T, 'Grammar+Writing 40: Mandarin HSK 1 · ' + T, sub, how, footer, data)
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
