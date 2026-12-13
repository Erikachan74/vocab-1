import sys, os, re, json, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zhlib
from zhlib import *
import zh1214_s
from zh1214_s import S, disp
ROOT = '/home/claude/vocab-1'
OUT = ROOT + '/grammar-writing-22/2026-12/grammar-writing-22_senin_14_12_2026.html'
H1 = json.load(open('/tmp/hsk/New HSK (2025)/hsk_all_words.json'))['hsk1']
zhlib.LEX.update({'一些': 'yì xiē', '便宜': 'pián yi', '床': 'chuáng'})


def head_glyphs(sents, sep=' / '):
    return sep.join(x if isinstance(x, str) else x.glyph() for x in sents)


def fs(s): return s.glyph() + ' (' + s.py + ')'


def art(heads, mean, exs, note):
    e = ''.join('<div class="exl"><div class="zhq">%s</div><div class="gloss" lang="id">%s</div></div>' % (s.glyph(), s.tr(t)) for s, t in exs)
    return '<article class="gp"><h4 class="gph">%s</h4><p class="mean" lang="id">%s</p><div class="exs">%s</div><p class="note" lang="id">%s</p></article>' % (head_glyphs(heads), mean, e, note)


def pola():
    a1 = art([S('去 医院 看病'), S('生病 了')],
        'Pola utama 1: kata kerja “terpisah” (butir HSK 1: 离合词 看病、睡觉、生病, juga 上班 dan 打电话). Kata ini terdiri dari kata kerja + objek yang menyatu (看 + 病, 睡 + 觉, 生 + 病), jadi SUDAH berisi objeknya dan TIDAK diikuti benda lagi. Susunan: Subjek + (waktu) + (tempat) + 看病/睡觉/生病. Berobat ke rumah sakit = 去 + tempat + 看病. Bertemu dokter = kata kerja biasa: 看医生 (benda boleh). 生病 + 了 = sudah jatuh sakit (了 menandai keadaan baru); sudah sembuh = 好了. Negatif: 没 untuk yang tidak terjadi (我没睡觉), 不 untuk tidak mau/biasanya.',
        [(S('我 昨天 生病 了 。'), '{我:Aku} {昨天:kemarin} {生病:jatuh sakit}.'), (S('我 今天 去 医院 看病 。'), '{我:Aku} {今天:hari ini} {去:pergi} ke {医院:rumah sakit} {看病:berobat}.'),
         (S('我 想 看 医生 。'), '{我:Aku} {想:ingin} {看:menemui} {医生:dokter}.'), (S('他 现在 在 睡觉 。'), '{他:Dia} {现在:sekarang} {在:sedang} {睡觉:tidur}.'),
         (S('她 的 病 好 了 。'), '{她:Dia} sudah {好:sembuh} dari {病:sakitnya}.')],
        'Formal: ' + fs(S('我 昨天 生病 了 ， 今天 去 医院 看病 。')) + ' = Kemarin saya jatuh sakit, hari ini saya pergi berobat ke rumah sakit. Sehari-hari: ' + fs(S('我 昨天 病 了 ， 今天 去 看 医生 。')) + ' = Kemarin aku sakit, hari ini ketemu dokter. Salah umum: 我看病医生 (看病 sudah berisi objek: 我看医生 atau 我去医院看病) dan 他生病昨天 (kata waktu SEBELUM kata kerja: 他昨天生病了).')
    a2 = art([S('有点儿 冷'), S('好 一点儿')],
        'Pola utama 2: 有点儿 dan 一点儿 (butir HSK 1: 程度副词 有(一)点儿). 有点儿 (yǒu diǎnr) + kata sifat = agak …, ditaruh DI DEPAN kata sifat dan biasanya untuk hal yang kurang enak: 有点儿冷, 有点儿贵. Kata sifat/kata kerja + 一点儿 (yì diǎnr) = sedikit (lebih) …, ditaruh SESUDAH kata sifat atau kata kerja, dipakai untuk permintaan atau perbandingan: 便宜一点儿, 好一点儿了, 多喝一点儿水. Jadi 有点儿 = keluhan/kesan, 一点儿 = jumlah sedikit atau perubahan kecil. Jangan pakai 有点儿 untuk hal yang bagus (bukan 有点儿好).',
        [(S('今天 有点儿 冷 。'), '{今天:Hari ini} {有点儿:agak} {冷:dingin}.'), (S('这 个 有点儿 贵 。'), '{这:Yang ini} {有点儿:agak} {贵:mahal}.'),
         (S('请 便宜 一点儿 。'), '{请:Tolong} {便宜:murah} {一点儿:sedikit} (lebih murah).'), (S('我 好 一点儿 了 。'), '{我:Aku} {好:baikan} {一点儿:sedikit} sekarang.'),
         (S('你 要 多 喝 一点儿 水 。'), '{你:Kamu} {要:harus} {多:lebih banyak} {喝:minum} {一点儿:sedikit} {水:air}.')],
        'Formal: ' + fs(S('今天 天气 有点儿 冷 。')) + ' = Hari ini cuacanya agak dingin. Sehari-hari: ' + fs(S('今天 有点儿 冷 ！')) + ' = Hari ini agak dingin nih! Salah umum: 今天冷有点儿 (有点儿 harus di depan kata sifat: 今天有点儿冷) dan 我有点儿好了 (untuk membaik pakai 好一点儿了).')
    a3 = art([S('休息 一下 吧'), S('去 医院 吧')],
        'Pola pendukung 1: partikel 吧 (butir HSK 1: 语气助词 吧). 吧 ditaruh di AKHIR kalimat. Fungsi (1) saran atau ajakan lembut: 你休息一下吧 = istirahat saja ya; 我们去医院吧 = ayo ke rumah sakit; (2) dugaan: 你是医生吧？ = kamu dokter, kan? Beda dari 吗: 吗 membuat pertanyaan ya/tidak yang netral (你是医生吗？), sedangkan 吧 menunjukkan kita sudah menduga atau sedang menyarankan. 吧 tidak bisa dipakai bersama 吗 dalam satu kalimat.',
        [(S('你 休息 一下 吧 。'), '{你:Kamu} {休息:istirahat} {一下:sebentar} ya.'), (S('我们 去 医院 吧 。'), '{我们:Kita} {去:pergi} ke {医院:rumah sakit} yuk.'),
         (S('你 是 医生 吧 ？'), '{你:Kamu} {是:adalah} {医生:dokter}, kan?'), (S('你 回 家 吧 。'), '{你:Kamu} {回:pulang} ke {家:rumah} saja.')],
        'Formal: ' + fs(S('请 您 回 家 休息 吧 。')) + ' = Silakan Anda pulang dan beristirahat. Sehari-hari: ' + fs(S('你 回 家 休息 吧 。')) + ' = Pulang aja terus istirahat ya. Salah umum: 你吧休息一下 (吧 harus di akhir) dan 你休息一下吗吧 (吗 dan 吧 tidak dipakai bersamaan).')
    a4 = art([S('不 去'), S('没 去')],
        'Pola pendukung 2: 不 dan 没(有) (butir HSK 1: 否定副词 不、没(有)). 不 menegasikan kebiasaan, keinginan, keadaan sekarang atau rencana: 我不想去医院 (aku tidak mau), 我不是医生. 没(有) menegasikan kejadian di masa lalu yang tidak terjadi atau “belum”, dan 有 (没有 = tidak punya/tidak ada): 我昨天没去医院, 我没有水. Kedua kata ditaruh DI DEPAN kata kerja yang ditiadakan. 没 tidak dipakai bersama 了 (我没去 bukan 我没去了), dan negatif 是 selalu 不是 (bukan 没是).',
        [(S('我 不 想 去 医院 。'), '{我:Aku} {不:tidak} {想:mau} {去:pergi} ke {医院:rumah sakit}.'), (S('我 昨天 没 去 医院 。'), '{我:Aku} {昨天:kemarin} {没:tidak} {去:pergi} ke {医院:rumah sakit}.'),
         (S('他 今天 没 上班 。'), '{他:Dia} {今天:hari ini} {没:tidak} {上班:berangkat kerja}.'), (S('我 没有 水 。'), '{我:Aku} {没有:tidak punya} {水:air}.'),
         (S('我 不 是 医生 。'), '{我:Aku} {不:bukan} {是:adalah} {医生:dokter}.')],
        'Formal: ' + fs(S('他 今天 没 上班 ， 在 家 休息 。')) + ' = Hari ini dia tidak masuk kerja dan beristirahat di rumah. Sehari-hari: ' + fs(S('他 今天 没 去 公司 。')) + ' = Hari ini dia gak ke kantor. Salah umum: 我昨天不去医院 (kejadian kemarin = 没去) dan 我没去医院了 (没 tidak dipakai bersama 了).')
    a5 = art([S('对不起'), S('没关系')],
        'Pola pendukung 3: ungkapan maaf dan respons, serta 多 + kata kerja (nasihat). 对不起 (maaf) diucapkan saat salah atau merepotkan; jawaban sopan 没关系, jawaban santai 没事. Di klinik, nasihat dokter memakai 多 + kata kerja: 多休息, 多喝水; kebalikannya 少 + kata kerja (少吃 = kurangi makan). Jangan menukar pasangan: 谢谢 dijawab 不客气, 对不起 dijawab 没关系.',
        [(S('对不起 ， 我 来 晚 了 。'), '{对不起:Maaf}, {我:aku} {来:datang} {晚:terlambat}.'), (S('没关系 ， 请 坐 。'), '{没关系:Tidak apa-apa}, {请:silakan} {坐:duduk}.'),
         (S('你 没事 吧 ？'), '{你:Kamu} {没事:baik-baik saja}, kan?'), (S('医生 说 要 多 休息 。'), '{医生:Dokter} {说:berkata} {要:harus} {多:banyak} {休息:istirahat}.')],
        'Formal: ' + fs(S('对不起 ， 我 来 晚 了 。')) + ' = Maaf, saya terlambat. Sehari-hari: ' + fs(S('你 没事 吧 ？')) + ' = Kamu gak apa-apa, kan? Salah umum: 对不起 dijawab 不客气 (itu jawaban untuk 谢谢; pakai 没关系) dan 喝多水 (多 di depan kata kerja: 多喝水).')
    return ('<h3 lang="id">Pola utama: kata kerja terpisah 看病/睡觉/生病 dan 有点儿 vs 一点儿; pola pendukung: 吧, 不 vs 没(有), 对不起/没关系 dan 多 + kata kerja</h3><p class="instr" lang="id">Tema sama dengan Listening 23 dan Vocab 22 hari ini: kesehatan, ke dokter dan sakit. Butir resmi HSK 1 (silabus 2025, acuan krmanik/HSK-3.0 “HSK Grammar/HSK 1.txt”): 离合词 看病、睡觉、说话、上课、下课、上班、下班、生病; 程度副词 有(一)点儿; 语气助词 吧; 否定副词 不、没(有). Tiap pola ada pasangan Formal dan Sehari-hari.</p>'
            '<div class="exs" style="gap:12px">' + a1 + a2 + a3 + a4 + a5 + '</div>')


_RNG = random.Random(1214)


def mcq_g():
    qs = []

    def add(q, items, why, tip):
        """items[0] = jawaban benar; urutan opsi diacak (seed tetap) dan pembahasan ikut diacak."""
        idx = list(range(len(items)))
        _RNG.shuffle(idx)
        opts = [items[i].glyph() for i in idx]
        ans = idx.index(0)
        qs.append(dict(q=q, opts=opts, ans=ans, why=[kw(why[i]) for i in idx], tip=tip))

    add('“Kemarin aku jatuh sakit.” dalam bahasa Mandarin adalah …',
        [S('我 昨天 生病 了 。'), S('我 生病 昨天 了 。'), S('我 昨天 生病 医生 。'), S('我 昨天 病 生|shēng 了 。')],
        ['Benar. Kata waktu 昨天 SEBELUM kata kerja, lalu {生病:生病} + 了 (keadaan baru). ' + ex(S('我 昨天 生病 了 。'), '{我:Aku} {昨天:kemarin} {生病:jatuh sakit}.'),
         'Kata waktu harus di depan kata kerja, bukan sesudahnya. ' + ex(S('我 今天 去 医院 看病 。'), '{我:Aku} {今天:hari ini} {去:pergi} ke {医院:rumah sakit} {看病:berobat}.'),
         '生病 sudah berisi objek (病), jadi tidak diikuti benda lagi seperti 医生. ' + ex(S('我 想 看 医生 。'), '{我:Aku} {想:ingin} {看:menemui} {医生:dokter}.'),
         'Urutan 生 + 病 tidak boleh dibalik: yang benar 生病. ' + ex(S('她 的 病 好 了 。'), '{她:Dia} sudah {好:sembuh} dari {病:sakitnya}.')],
        'Kata waktu + 生病 + 了. 生病 adalah kata kerja terpisah: tidak diikuti benda.')
    add('“Hari ini aku pergi ke rumah sakit untuk berobat.” dalam bahasa Mandarin adalah …',
        [S('我 今天 去 医院 看病 。'), S('我 今天 看病 去 医院 。'), S('我 今天 去 看病 医院 。'), S('我 今天 去 医院 看病 医生 。')],
        ['Benar. 去 + tempat + {看病:看病}. ' + ex(S('我 今天 去 医院 看病 。'), '{我:Aku} {今天:hari ini} {去:pergi} ke {医院:rumah sakit} {看病:berobat}.'),
         'Urutan terbalik: 去 + tempat harus lebih dulu, lalu 看病 (tujuan). ' + ex(S('我 想 去 医院 。'), '{我:Aku} {想:ingin} {去:pergi} ke {医院:rumah sakit}.'),
         '看病 tidak diikuti tempat 医院; tempat ditaruh sesudah 去. ' + ex(S('我 想 去 医院 看病 。'), '{我:Aku} {想:ingin} {去:pergi} ke {医院:rumah sakit} {看病:berobat}.'),
         '看病 sudah berisi objek, jadi tidak ditambah 医生. Untuk “menemui dokter” pakai 看医生. ' + ex(S('我 想 看 医生 。'), '{我:Aku} {想:ingin} {看:menemui} {医生:dokter}.')],
        'Rumus: 去 + tempat + 看病. Menemui dokter: 看 + 医生 (kata kerja biasa).')
    add('“Aku mau menemui dokter.” dalam bahasa Mandarin adalah …',
        [S('我 想 看 医生 。'), S('我 想 看病 医生 。'), S('我 想 生病 医生 。'), S('我 想 睡觉 医生 。')],
        ['Benar. 看 + 医生 = menemui dokter; kata kerja biasa boleh diikuti benda. ' + ex(S('我 想 看 医生 。'), '{我:Aku} {想:ingin} {看:menemui} {医生:dokter}.'),
         '{看病:看病} sudah berisi objek 病, jadi tidak diikuti 医生. ' + ex(S('我 今天 去 医院 看病 。'), '{我:Aku} {今天:hari ini} {去:pergi} ke {医院:rumah sakit} {看病:berobat}.'),
         '{生病:生病} = jatuh sakit; “ingin jatuh sakit dokter” tidak bermakna. ' + ex(S('我 昨天 生病 了 。'), '{我:Aku} {昨天:kemarin} {生病:jatuh sakit}.'),
         '{睡觉:睡觉} = tidur, tidak diikuti benda. ' + ex(S('他 现在 在 睡觉 。'), '{他:Dia} {现在:sekarang} {在:sedang} {睡觉:tidur}.')],
        'Dua cara: 看医生 (kata kerja + benda) atau 去医院看病 (kata kerja terpisah).')
    add('“Hari ini agak dingin.” dalam bahasa Mandarin adalah …',
        [S('今天 有点儿 冷 。'), S('今天 冷 有点儿 。'), S('今天 一点儿 冷 。'), S('今天 冷 一点儿 。')],
        ['Benar. {有点儿:有点儿} di depan kata sifat = agak. ' + ex(S('今天 有点儿 冷 。'), '{今天:Hari ini} {有点儿:agak} {冷:dingin}.'),
         '有点儿 tidak boleh di belakang kata sifat. ' + ex(S('这 个 有点儿 贵 。'), '{这:Yang ini} {有点儿:agak} {贵:mahal}.'),
         '一点儿 tidak ditaruh di depan kata sifat untuk makna “agak”; 一点儿 ada di belakang. ' + ex(S('请 便宜 一点儿 。'), '{请:Tolong} {便宜:murah} {一点儿:sedikit} (lebih murah).'),
         '冷一点儿 berarti “lebih dingin sedikit” (perbandingan), bukan “agak dingin”. ' + ex(S('我 好 一点儿 了 。'), '{我:Aku} {好:baikan} {一点儿:sedikit} sekarang.')],
        '有点儿 + kata sifat = agak (kesan kurang enak); kata sifat + 一点儿 = sedikit lebih.')
    add('Menawar di toko: “Tolong murah sedikit.” dalam bahasa Mandarin adalah …',
        [S('请 便宜 一点儿 。'), S('请 有点儿 便宜 。'), S('请 一点儿 便宜 。'), S('请 便宜 有点儿 。')],
        ['Benar. Kata sifat + {一点儿:一点儿} = sedikit lebih …; cocok untuk permintaan. ' + ex(S('请 便宜 一点儿 。'), '{请:Tolong} {便宜:murah} {一点儿:sedikit} (lebih murah).'),
         '有点儿 + 便宜 = “agak murah” (kesan/keadaan), bukan permintaan menurunkan harga. ' + ex(S('这 个 有点儿 贵 。'), '{这:Yang ini} {有点儿:agak} {贵:mahal}.'),
         '一点儿 harus di belakang kata sifat, bukan di depannya. ' + ex(S('你 要 多 喝 一点儿 水 。'), '{你:Kamu} {要:harus} {多:lebih banyak} {喝:minum} {一点儿:sedikit} {水:air}.'),
         '有点儿 tidak ditaruh di belakang kata sifat. ' + ex(S('今天 有点儿 冷 。'), '{今天:Hari ini} {有点儿:agak} {冷:dingin}.')],
        'Meminta “lebih …”: kata sifat + 一点儿 (便宜一点儿, 少一点儿).')
    add('“Aku sudah baikan sedikit sekarang.” dalam bahasa Mandarin adalah …',
        [S('我 好 一点儿 了 。'), S('我 有点儿 好 了 。'), S('我 一点儿 好 了 。'), S('我 好 有点儿 了 。')],
        ['Benar. 好 + {一点儿:一点儿} + 了 = sudah membaik sedikit (perubahan). ' + ex(S('我 好 一点儿 了 。'), '{我:Aku} {好:baikan} {一点儿:sedikit} sekarang.'),
         '有点儿 dipakai untuk hal yang kurang enak; “agak baik” terdengar janggal untuk kondisi yang membaik. ' + ex(S('今天 有点儿 冷 。'), '{今天:Hari ini} {有点儿:agak} {冷:dingin}.'),
         '一点儿 tidak ditaruh di depan kata sifat. ' + ex(S('请 便宜 一点儿 。'), '{请:Tolong} {便宜:murah} {一点儿:sedikit} (lebih murah).'),
         '有点儿 harus di depan kata sifat, bukan di belakangnya. ' + ex(S('这 个 有点儿 贵 。'), '{这:Yang ini} {有点儿:agak} {贵:mahal}.')],
        'Perubahan kecil ke arah baik: 好一点儿了. 有点儿 cenderung untuk keluhan.')
    add('Menyarankan temanmu: “Istirahat saja ya.” dalam bahasa Mandarin adalah …',
        [S('你 休息 一下 吧 。'), S('你 休息 一下 吗 。'), S('你 吧 休息 一下 。'), S('你 休息 吧 一下 。')],
        ['Benar. 吧 di akhir kalimat = saran lembut. ' + ex(S('你 休息 一下 吧 。'), '{你:Kamu} {休息:istirahat} {一下:sebentar} ya.'),
         '吗 membuat pertanyaan ya/tidak, bukan saran; tanda baca “。” pun tidak cocok untuk pertanyaan. ' + ex(S('你 是 医生 吗 ？'), '{你:Kamu} {是:adalah} {医生:dokter}?'),
         '吧 tidak ditaruh di tengah sebelum kata kerja. ' + ex(S('我们 去 医院 吧 。'), '{我们:Kita} {去:pergi} ke {医院:rumah sakit} yuk.'),
         '吧 harus di akhir kalimat, sesudah 一下. ' + ex(S('你 回 家 吧 。'), '{你:Kamu} {回:pulang} ke {家:rumah} saja.')],
        '吧 = di akhir kalimat; saran, ajakan, atau dugaan. 吗 = pertanyaan ya/tidak.')
    add('Kamu menduga temanmu dokter: “Kamu dokter, kan?” dalam bahasa Mandarin adalah …',
        [S('你 是 医生 吧 ？'), S('你 吧 是 医生 ？'), S('吧 你 是 医生 ？'), S('你 是 吧 医生 ？')],
        ['Benar. 吧 di akhir = dugaan “…, kan?”. ' + ex(S('你 是 医生 吧 ？'), '{你:Kamu} {是:adalah} {医生:dokter}, kan?'),
         '吧 tidak ditaruh sebelum 是. ' + ex(S('你 回 家 吧 。'), '{你:Kamu} {回:pulang} ke {家:rumah} saja.'),
         '吧 tidak boleh di awal kalimat. ' + ex(S('我们 去 医院 吧 。'), '{我们:Kita} {去:pergi} ke {医院:rumah sakit} yuk.'),
         '吧 harus sesudah seluruh kalimat, bukan di antara 是 dan benda. ' + ex(S('你 休息 一下 吧 。'), '{你:Kamu} {休息:istirahat} {一下:sebentar} ya.')],
        'Dugaan: …吧？ (kita hampir yakin). Pertanyaan netral: …吗？')
    add('“Kemarin aku tidak pergi ke rumah sakit.” dalam bahasa Mandarin adalah …',
        [S('我 昨天 没 去 医院 。'), S('我 昨天 不 去 医院 。'), S('我 昨天 没 去 医院 了 。'), S('我 没 昨天 去 医院 。')],
        ['Benar. Kejadian kemarin yang tidak terjadi: {没:没} + kata kerja. ' + ex(S('我 昨天 没 去 医院 。'), '{我:Aku} {昨天:kemarin} {没:tidak} {去:pergi} ke {医院:rumah sakit}.'),
         '不 untuk kebiasaan atau niat (aku tidak mau/tidak akan pergi), bukan untuk peristiwa kemarin. ' + ex(S('我 不 想 去 医院 。'), '{我:Aku} {不:tidak} {想:mau} {去:pergi} ke {医院:rumah sakit}.'),
         '没 tidak dipakai bersama 了. ' + ex(S('他 今天 没 上班 。'), '{他:Dia} {今天:hari ini} {没:tidak} {上班:berangkat kerja}.'),
         'Kata waktu 昨天 harus di depan 没; urutan: subjek + waktu + 没 + kata kerja. ' + ex(S('我 昨天 生病 了 。'), '{我:Aku} {昨天:kemarin} {生病:jatuh sakit}.')],
        '没 + kata kerja = tidak/belum terjadi (lampau). Tanpa 了.')
    add('“Aku tidak mau pergi ke rumah sakit.” dalam bahasa Mandarin adalah …',
        [S('我 不 想 去 医院 。'), S('我 没 想 去 医院 。'), S('我 想 去 不 医院 。'), S('我 不 去 想 医院 。')],
        ['Benar. {不:不} + 想 = tidak mau (sikap/keinginan). ' + ex(S('我 不 想 去 医院 。'), '{我:Aku} {不:tidak} {想:mau} {去:pergi} ke {医院:rumah sakit}.'),
         '没 menegasikan kejadian lampau atau 有, bukan keinginan. ' + ex(S('我 昨天 没 去 医院 。'), '{我:Aku} {昨天:kemarin} {没:tidak} {去:pergi} ke {医院:rumah sakit}.'),
         '不 harus di depan kata kerja 想/去, bukan di depan benda 医院. ' + ex(S('我 不 是 医生 。'), '{我:Aku} {不:bukan} {是:adalah} {医生:dokter}.'),
         'Urutan 想 + 去 tidak boleh dibalik. ' + ex(S('我 想 去 医院 。'), '{我:Aku} {想:ingin} {去:pergi} ke {医院:rumah sakit}.')],
        '不 + kata kerja (想, 去, 是, 喜欢) = tidak mau/bukan. 没 untuk lampau dan 有.')
    add('“Aku tidak punya air.” dalam bahasa Mandarin adalah …',
        [S('我 没有 水 。'), S('我 不 有 水 。'), S('我 没 是 水 。'), S('我 有 不 水 。')],
        ['Benar. Negatif 有 = {没有:没有}. ' + ex(S('我 没有 水 。'), '{我:Aku} {没有:tidak punya} {水:air}.'),
         '有 tidak pernah dinegatifkan dengan 不. ' + ex(S('我 有 水 。'), '{我:Aku} {有:punya} {水:air}.'),
         '是 dinegatifkan dengan 不是, dan 是 pun tidak tepat untuk “punya”. ' + ex(S('我 不 是 医生 。'), '{我:Aku} {不:bukan} {是:adalah} {医生:dokter}.'),
         '不 tidak ditaruh di antara 有 dan benda. ' + ex(S('我 没有 手机 。'), '{我:Aku} {没有:tidak punya} {手机:ponsel}.')],
        'Tidak punya = 没有 (bukan 不有). Bukan = 不是 (bukan 没是).')
    add('Nasihat dokter: “Minumlah banyak air.” dalam bahasa Mandarin adalah …',
        [S('请 多 喝 水 。'), S('请 喝 多 水 。'), S('请 很 喝 水 。'), S('请 都 喝 水 。')],
        ['Benar. 多 + kata kerja = lakukan lebih banyak. ' + ex(S('请 多 喝 水 。'), '{请:Silakan} {多:banyak} {喝:minum} {水:air}.'),
         '多 harus di depan kata kerja 喝, bukan sesudahnya. ' + ex(S('生病 了 ， 要 多 休息 。'), '{生病:Kalau sakit}, {要:harus} {多:banyak} {休息:istirahat}.'),
         '很 dipakai di depan kata sifat, bukan kata kerja 喝. ' + ex(S('今天 很 热 。'), '{今天:Hari ini} {很:sangat} {热:panas}.'),
         '都 = semua; maknanya berubah menjadi “semuanya minum air”. ' + ex(S('我们 都 在 医院 。'), '{我们:Kami} {都:semuanya} {在:di} {医院:rumah sakit}.')],
        '多 + kata kerja = banyak (多休息, 多喝水); 少 + kata kerja = sedikit.')
    return dict(t='mcq', title='Pilihan ganda: 看病/生病, 有点儿 vs 一点儿, 吧, 不 vs 没(有), 多', instr='Pilih satu jawaban. Pembahasan muncul setelah menjawab.', qs=qs)


def fill_g():
    qs = []

    def add(q, ans, show, e, hint, tip): qs.append(dict(q=q, ans=ans, show=show, e=kw(e), hint=hint, tip=tip))
    add('我今天去医院___。 (berobat; hanzi atau pinyin)', ['kanbing', '看病', 'kan bing'], 'kàn bìng (看病)', '{看病:看病} = berobat; kata kerja terpisah, tidak diikuti benda. ' + ex(S('我 今天 去 医院 看病 。'), '{我:Aku} {今天:hari ini} {去:pergi} ke {医院:rumah sakit} {看病:berobat}.'), 'tanpa nada, spasi boleh', '去 + tempat + 看病.')
    add('我昨天生病___。 (partikel keadaan baru; hanzi atau pinyin)', ['le', '了'], 'le (了)', '了 menandai keadaan baru: sudah jatuh sakit. ' + ex(S('我 昨天 生病 了 。'), '{我:Aku} {昨天:kemarin} {生病:jatuh sakit}.'), 'tanpa nada', '生病了 = sudah sakit; 好了 = sudah sembuh.')
    add('今天___冷。 (agak; hanzi atau pinyin)', ['youdianr', '有点儿', 'youdian', '有点', 'you dian r', 'you dianr', 'you dian'], 'yǒu diǎnr (有点儿)', '{有点儿:有点儿} di depan kata sifat = agak. ' + ex(S('今天 有点儿 冷 。'), '{今天:Hari ini} {有点儿:agak} {冷:dingin}.'), 'tanpa nada, spasi boleh', '有点儿 + kata sifat = agak (kurang enak).')
    add('请便宜___。 (sedikit; hanzi atau pinyin)', ['yidianr', '一点儿', 'yidian', '一点', 'yi dian r', 'yi dianr', 'yi dian'], 'yì diǎnr (一点儿)', '{一点儿:一点儿} di belakang kata sifat = sedikit lebih. ' + ex(S('请 便宜 一点儿 。'), '{请:Tolong} {便宜:murah} {一点儿:sedikit} (lebih murah).'), 'tanpa nada, spasi boleh', '便宜一点儿, 好一点儿, 多喝一点儿水.')
    add('你休息一下___。 (saran lembut; hanzi atau pinyin)', ['ba', '吧'], 'ba (吧)', '吧 di akhir kalimat = saran. ' + ex(S('你 休息 一下 吧 。'), '{你:Kamu} {休息:istirahat} {一下:sebentar} ya.'), 'tanpa nada', '吧 = saran/dugaan; 吗 = pertanyaan.')
    add('我昨天___去医院。 (tidak; kejadian lampau; hanzi atau pinyin)', ['mei', '没'], 'méi (没)', '{没:没} untuk peristiwa lampau yang tidak terjadi. ' + ex(S('我 昨天 没 去 医院 。'), '{我:Aku} {昨天:kemarin} {没:tidak} {去:pergi} ke {医院:rumah sakit}.'), 'tanpa nada', '没 + kata kerja, tanpa 了.')
    add('我___想去医院。 (tidak mau; hanzi atau pinyin)', ['bu', '不'], 'bù (不)', '{不:不} + 想 = tidak mau. ' + ex(S('我 不 想 去 医院 。'), '{我:Aku} {不:tidak} {想:mau} {去:pergi} ke {医院:rumah sakit}.'), 'tanpa nada', '不 untuk keinginan; 没 untuk lampau.')
    add('请___喝水，多休息。 (banyak; hanzi atau pinyin)', ['duo', '多'], 'duō (多)', '{多:多} di depan kata kerja = lebih banyak. ' + ex(S('请 多 喝 水 。'), '{请:Silakan} {多:banyak} {喝:minum} {水:air}.'), 'tanpa nada', '多 + kata kerja; lawannya 少.')
    return dict(t='fill', title='Isian', instr='Ketik jawaban lalu tekan Periksa. Pinyin tanpa nada diterima.', qs=qs)


def writing():
    m = S('我 昨天 生病 了 ， 今天 去 医院 看病 。 我 有点儿 冷 ， 也 有点儿 热 。 医生 说 我 要 多 休息 ， 多 喝 水 。 我 今天 没 上班 ， 现在 好 一点儿 了 。 你 也 休息 一下 吧 。')
    tr = '{我:Aku} {昨天:kemarin} {生病:jatuh sakit}, {今天:hari ini} pergi ke rumah sakit {看病:berobat}. {我:Aku} {有点儿:agak} {冷:kedinginan}, {也:juga} agak {热:kepanasan}. {医生:Dokter} {说:berkata} aku harus {多:banyak} {休息:istirahat} dan banyak minum {水:air}. {我:Aku} {今天:hari ini} {没:tidak} {上班:berangkat kerja}, {现在:sekarang} {好:baikan} {一点儿:sedikit}. {你:Kamu} {也:juga} {休息:istirahat} sebentar ya.'
    prompt = ('Kamu jatuh sakit dan bercerita kepada temanmu lewat pesan. Tulis 3 sampai 6 kalimat sederhana: (1) kapan kamu sakit dan bahwa kamu pergi berobat (我昨天生病了, 我去医院看病), (2) bagaimana rasanya dengan 有点儿 + kata sifat (有点儿冷, 有点儿热), (3) apa kata dokter dengan 多 + kata kerja (多休息, 多喝水), (4) keadaanmu sekarang dengan 好一点儿了 atau kamu tidak masuk kerja/sekolah dengan 没 (我今天没上班), dan (5) tutup dengan saran untuk temanmu dengan 吧 (你也休息一下吧). Pakai kata hari ini bila bisa (医院, 医生, 病, 生病, 看病, 休息, 睡觉, 没事, 没关系, 对不起, 热, 冷, 打电话, 有点儿, 水).')
    copy = ('Tingkat: HSK 1 (Mandarin, Fase 1)\nKelas: Grammar+Writing 22, Senin 14 Desember 2026\nSoal: ' + prompt + '\n\nJawaban saya:\n{{ANSWER}}\n\n'
            'Tolong koreksi jawaban saya: tunjukkan setiap kesalahan beserta alasannya, tuliskan versi perbaikannya (hanzi plus pinyin), beri skor per kriteria (isi, pola, kosakata, hanzi dan tanda baca), dan beri 3 catatan prioritas untuk latihan berikutnya.')
    return dict(t='writing', title='Writing: ceritakan sakitmu kepada teman', level='HSK 1: 3 sampai 6 kalimat sederhana', prompt=prompt, placeholder='Contoh awal: 我昨天生病了，……',
        checks=[dict(label='3 sampai 6 kalimat', kind='sent', min=3, max=6),
                dict(label='Memakai 生病 atau 看病', kind='re', re='生病|看病'),
                dict(label='Memakai 有点儿 + kata sifat', kind='re', re='有点儿'),
                dict(label='Memakai 多 + kata kerja atau 一点儿', kind='re', re='多[喝休吃睡]|一点儿'),
                dict(label='Memakai 吧 (saran) ', kind='re', re='吧'),
                dict(label='Memakai 不 atau 没(有)', kind='re', re='不|没'),
                dict(label='Berakhir dengan tanda baca (。！？)', kind='end')],
        model=m.glyph() + '<br><span class="ir" lang="id">' + m.tr(tr) + '</span><br><span class="ir">' + m.py + '</span>',
        rubric=['Isi (2 poin): kapan sakit dan berobat, perasaan (agak dingin/panas), nasihat dokter, keadaan sekarang, dan saran untuk teman.',
                'Pola (2 poin): kata waktu sebelum 生病; 去 + tempat + 看病 tanpa benda sesudahnya; 有点儿 di depan kata sifat; 好一点儿了; 多 di depan kata kerja; 吧 di akhir kalimat; 不 untuk niat dan 没 untuk peristiwa lampau.',
                'Kosakata (1 poin): memakai kata dari kelas hari ini (医院, 医生, 病, 生病, 看病, 休息, 睡觉, 没事, 没关系, 对不起, 热, 冷, 打电话, 有点儿, 水).'],
        copy=copy)


# ---------- 5 soal: buat kalimat dari vocab hari ini ----------
KAL = [
 dict(hz='看病', py='kàn bìng', ar='berobat', cls='kata kerja', ctx='Katakan bahwa besok kamu mau pergi berobat ke rumah sakit.', re='看病', minc=6,
      model=S('明天 我 想 去 医院 看病 。'), tr='{明天:Besok} {我:aku} {想:ingin} {去:pergi} ke {医院:rumah sakit} {看病:berobat}.',
      note='去 + tempat + 看病. 看病 adalah kata kerja terpisah dan tidak diikuti benda; “menemui dokter” = 看医生.', err='我 想 看病 医生 (看病 sudah berisi objek: 我想看医生 atau 我想去医院看病).'),
 dict(hz='休息', py='xiū xi', ar='istirahat', cls='kata kerja', ctx='Sarankan temanmu yang sakit agar istirahat.', re='休息', minc=5,
      model=S('你 生病 了 ， 休息 一下 吧 。'), tr='{你:Kamu} {生病:sakit}, {休息:istirahatlah} {一下:sebentar} ya.',
      note='休息 + 一下 + 吧 = saran lembut. 吧 selalu di akhir kalimat; nasihat tegas: 要多休息.', err='你 休息 吧 一下 (吧 harus di akhir: 你休息一下吧).'),
 dict(hz='热', py='rè', ar='panas; kepanasan', cls='kata sifat', ctx='Katakan bahwa kamu agak kepanasan.', re='热', minc=4,
      model=S('我 有点儿 热 。'), tr='{我:Aku} {有点儿:agak} {热:kepanasan}.',
      note='有点儿 + kata sifat = agak …, di depan kata sifat. Kata sifat tidak memakai 是.', err='我 热 有点儿 (有点儿 harus di depan kata sifat: 我有点儿热).'),
 dict(hz='打电话', py='dǎ diàn huà', ar='menelepon', cls='kata kerja', ctx='Katakan bahwa kamu mau menelepon dokter untuk bertanya.', re='打电话', minc=6,
      model=S('我 想 打电话 问 医生 。'), tr='{我:Aku} {想:ingin} {打电话:menelepon} {问:bertanya kepada} {医生:dokter}.',
      note='打电话 juga kata kerja terpisah: tidak langsung diikuti benda. Tambahkan kata kerja kedua (问 医生) untuk tujuan.', err='我 想 打电话 医生 (打电话 tidak diikuti benda langsung: 我想打电话问医生).'),
 dict(hz='水', py='shuǐ', ar='air', cls='kata benda', ctx='Nasihati temanmu agar minum banyak air.', re='水', minc=5,
      model=S('你 要 多 喝 水 。'), tr='{你:Kamu} {要:harus} {多:banyak} {喝:minum} {水:air}.',
      note='多 di depan kata kerja = lebih banyak (多喝水, 多休息). 要 menambah kesan nasihat.', err='你 要 喝 多 水 (多 harus di depan kata kerja: 你要多喝水).'),
]


def kalimat():
    items = []
    for i, k in enumerate(KAL, 1):
        wh = word(k['hz'], k['py']).glyph()
        try:
            trh = k['model'].tr(k['tr'])
        except KeyError:
            trh = re.sub(r'\{([^:{}]+):([^{}]+)\}', r'\2', k['tr'])
        items.append(dict(hz=k['hz'], wh=wh + ' <span class="hw w%d"><b>%s</b></span> · <span lang="id">%s</span> <span class="ir" lang="id">(%s)</span>' % (word(k['hz']).toks[0]['col'], disp(k['py']), k['ar'], k['cls']),
                          ctx=k['ctx'], re=k['re'], minc=k['minc'],
                          model=k['model'].glyph() + '<br><span class="ir">%s</span><br><span class="ir" lang="id">%s</span>' % (k['model'].py, trh),
                          note=k['note'], err=k['err'], plain='%s (%s, %s)' % (k['hz'], disp(k['py']), k['ar'])))
    allowed = ''.join(sorted(set(''.join(H1))))
    head = ('Tingkat: HSK 1 (Mandarin, Fase 1)\nKelas: Grammar+Writing 22, Senin 14 Desember 2026 (tema Kesehatan: ke dokter dan sakit)\n'
            'Latihan: buat SATU kalimat HSK 1 dalam bahasa Mandarin untuk tiap kata vocab hari ini (boleh memakai pola grammar hari ini).\n')
    tail = ('\nTolong koreksi tiap kalimat saya: tunjukkan kesalahan beserta alasannya, tuliskan versi perbaikannya (hanzi plus pinyin), beri skor per kriteria (kata target dipakai dengan tepat, pola/urutan kata, kosakata HSK 1, hanzi dan tanda baca), '
            'lalu beri 3 catatan prioritas untuk latihan berikutnya.')
    return dict(t='kalimat', title='Buat kalimat dari vocab hari ini', level='HSK 1: 5 kalimat, satu kata per soal',
                intro='Tulis SATU kalimat bahasa Mandarin yang memakai kata target di tiap soal. Boleh juga memakai pola grammar hari ini (看病/生病, 有点儿, 一点儿, 吧, 不/没, 多 + kata kerja). Cek mandiri hanya berupa centang per kriteria karena kalimat bebas tidak bisa dinilai benar/salah mutlak; hasil lengkapnya dikoreksi Claude lewat tombol salin di bawah.',
                items=items, allowed=allowed, copy_head=head, copy_tail=tail)


KALIMAT_JS = r"""
function kalimat(card,b){
  card.innerHTML='';
  card.appendChild(el('h3',null,b.title));
  card.appendChild(el('div','blk','<p class="pill">Tingkat</p><p>'+b.level+'</p>'));
  card.appendChild(el('p','sub',b.intro));
  var tas=[];
  b.items.forEach(function(it,i){
    var box=el('div','blk','');box.style.marginTop='14px';
    box.appendChild(el('p','pill','Soal '+(i+1)+' dari '+b.items.length));
    box.appendChild(el('div',null,'<div class="zhq">'+it.wh+'</div><p class="sub" lang="id">Konteks: '+it.ctx+'</p>'));
    var ta=el('textarea','wr');ta.setAttribute('aria-label','Kalimatmu '+(i+1));ta.placeholder='Tulis satu kalimat dengan '+it.hz+'...';ta.rows=2;box.appendChild(ta);tas.push(ta);
    var cnt=el('p','sub','');box.appendChild(cnt);
    var labels=['Memakai kata target '+it.hz,'Kalimat lengkap (minimal '+it.minc+' karakter hanzi)','Diakhiri tanda baca (。！？)','Tanpa huruf latin atau spasi kosong (tulis dengan hanzi)','Hanya memakai hanzi yang sudah diajarkan (peringatan lembut)'];
    var ul=el('ul','ck');labels.forEach(function(l){ul.appendChild(el('li',null,l))});box.appendChild(ul);
    function run(){
      var t=ta.value;var hz=t.match(/[一-鿿]/g)||[];cnt.textContent=hz.length+' karakter hanzi';
      var unk=hz.filter(function(c,j){return b.allowed.indexOf(c)<0&&hz.indexOf(c)===j});
      var res=[new RegExp(it.re).test(t),hz.length>=it.minc,/[。！？]\s*$/.test(t.trim()),!/[A-Za-z]/.test(t)&&!/^\s*$/.test(t),unk.length===0];
      res.forEach(function(ok,k){var li=ul.children[k];li.className=t.trim()?(ok?'ok':'no'):'';});
      ul.children[4].textContent=labels[4]+(unk.length&&t.trim()?': di luar daftar HSK 1 → '+unk.join(' '):'');
    }
    ta.addEventListener('input',run);run();
    var det=el('details','det','<summary>Contoh kalimat model, catatan, dan kesalahan umum</summary><div class="mdl" style="margin-top:8px">'+it.model+'</div><div class="blk" style="margin-top:8px"><p class="pill">Catatan pemakaian</p><p>'+it.note+'</p></div><div class="blk" style="margin-top:8px"><p class="pill">Kesalahan umum</p><p>'+it.err+'</p></div>');
    box.appendChild(det);card.appendChild(box);
  });
  card.appendChild(el('div','summary','<b>Koreksi oleh Claude.</b> Halaman ini tidak bisa mengoreksi kalimat bebas, dan skor kelas tidak dihitung dari soal ini. Tekan tombol di bawah, lalu tempel hasilnya di Project khusus (mis. “Koreksi Writing”) di aplikasi Claude.'));
  var cb=el('button','btn','Salin untuk dikoreksi Claude');cb.type='button';
  var msg=el('p','sub','');msg.setAttribute('aria-live','polite');
  cb.addEventListener('click',function(){
    var txt=b.copy_head+'\n';
    b.items.forEach(function(it,i){txt+=(i+1)+'. Kata target: '+it.plain+'\n   Konteks: '+it.ctx+'\n   Kalimat saya: '+(tas[i].value.trim()||'(belum ditulis)')+'\n'});
    txt+=b.copy_tail;
    function ok(){msg.textContent='Tersalin. Tempel di Project koreksi Writing.'}
    function fb(){var t=el('textarea');t.value=txt;t.style.position='fixed';t.style.opacity='0';document.body.appendChild(t);t.select();try{document.execCommand('copy');ok()}catch(e){msg.textContent='Gagal menyalin. Blok teksnya manual.'}document.body.removeChild(t)}
    if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(txt).then(ok,fb)}else{fb()}
  });
  card.appendChild(cb);card.appendChild(msg);
}
"""




def build():
    data = {'tabs': [{'id': 'pola', 'label': '1 · Pola', 'blocks': [{'t': 'html', 'html': pola()}]},
                     {'id': 'latihan', 'label': '2 · Latihan', 'blocks': [mcq_g(), fill_g()]},
                     {'id': 'writing', 'label': '3 · Writing', 'blocks': [writing()]},
                     {'id': 'kalimat', 'label': '4 · Kalimat Vocab', 'blocks': [kalimat()]}]}
    shell = ROOT + '/grammar-writing-8/2026-12/grammar-writing-8_kamis_3_12_2026.html'
    sub = 'Fase 1, Senin 14 Desember 2026. Pola utama kata kerja terpisah 看病/睡觉/生病 dan 有点儿 vs 一点儿; pola pendukung 吧, 不 vs 没(有), serta 对不起/没关系 dan 多 + kata kerja. Tema kesehatan sama dengan Listening 23 dan Vocab 22. Latihan, tugas Writing, lalu 5 soal membuat kalimat dari vocab hari ini.'
    how = ['Baca tab Pola dulu. Ada bentuk Formal dan Sehari-hari.', 'Kerjakan Latihan (pilihan ganda dan isian). Jawaban salah dibahas lengkap.', 'Tulis di tab Writing dan tab Kalimat Vocab, cek mandiri, lalu salin untuk dikoreksi Claude di Project khusus.']
    footer = ('Sumber/acuan: silabus HSK 3.0 (2025), butir grammar HSK 1 (repo krmanik/HSK-3.0, “HSK Grammar/HSK 1.txt”): 离合词 看病、睡觉、生病 (juga 上班); 程度副词 有(一)点儿; 语气助词 吧; 否定副词 不、没(有). '
              'Ide topik perbandingan 不 vs 没 dan 有点儿 vs 一点儿 dari halaman indeks grammar Mandarin Bean; penjelasan dan contoh ditulis sendiri. Kata yang dipakai hanya dari kosakata HSK 1, Vocab 22, dan kelas sebelumnya. Kelas dibuat dengan bantuan Claude.')
    T = '看病/生病, 有点儿 vs 一点儿, 吧, 不 vs 没(有), 多 + kata kerja'
    shell_data_page(shell, OUT, 'Grammar+Writing 22 · Mandarin HSK 1 · ' + T, 'Grammar+Writing 22: Mandarin HSK 1 · ' + T, sub, how, footer, data)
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
