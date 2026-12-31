"""Review-21 (Evaluasi Fase 1): bagian 3 Vocab (14 pilihan ganda + 6 isian). Soal baru, kata dari kelas Vocab 5/9 (minggu 1), 15, 19 (minggu 2), 25, 29 (minggu 3), 35, 39 (minggu 4), 45, 49 (minggu 5)."""
from ja0101_lib import *


def vocab():
    qs = []
    qs.append(mq('Apa arti ' + one('日本人') + '?', ['orang Jepang', 'orang Indonesia', 'guru', 'mahasiswa'], 0,
        ['Benar. 日本人 (にほんじん nihonjin) = orang Jepang; akhiran 人 (じん) berarti “orang dari negara itu”. ' + ex('私 は 日本人 です 。', '{私:Aku} {日本人:orang Jepang}.'),
         '“Orang Indonesia” adalah インドネシア人 (インドネシアじん); akhiran 人 sama, nama negaranya berbeda. ' + ex('私 は インドネシア人 です 。', '{私:Aku} {インドネシア人:orang Indonesia}.'),
         '“Guru” adalah 先生 (せんせい), bukan kata kebangsaan. ' + ex('先生 は 日本人 です 。', '{先生:Guru} {日本人:orang Jepang}.'),
         '“Mahasiswa/pelajar” adalah 学生 (がくせい). ' + ex('私 は 学生 です 。', '{私:Aku} {学生:pelajar}.')],
        'Negara + 人 (じん) = kebangsaan: 日本人, インドネシア人.'))
    qs.append(mq('Apa arti ' + one('午後') + '?', ['sesudah tengah hari (siang sampai malam)', 'sebelum tengah hari (pagi)', 'tengah malam', 'tadi malam'], 0,
        ['Benar. 午後 (ごご gogo) = sesudah tengah hari (PM). ' + ex('午後 三時 に 家 へ 帰ります 。', '{午後:Sesudah tengah hari} jam tiga pulang ke {家:rumah}.'),
         '“Sebelum tengah hari” adalah 午前 (ごぜん). ' + ex('午前 九時 に 学校 へ 行きます 。', '{午前:Sebelum tengah hari} jam sembilan pergi ke {学校:sekolah}.'),
         '“Tengah malam” bukan arti 午後; 午後 mencakup siang sampai malam.',
         '“Tadi malam” adalah 昨日 の 夜, bukan 午後. ' + ex('昨日 の 夜 、 雨 が 降ります 。', '{昨日:Kemarin} {夜:malam}, {雨:hujan} turun.')],
        '午前 gozen (AM) dan 午後 gogo (PM): 前 = depan, 後 = belakang.'))
    qs.append(mq('Kata kerja yang berarti “minum” adalah …', G('飲みます', '食べます', '見ます', '買います'), 0,
        ['Benar. 飲みます (のみます nomimasu) = minum. ' + ex('お茶 を 飲みます 。', 'Minum {お茶:teh}.'),
         '食べます = makan. ' + ex('カレー を 食べます 。', 'Makan {カレー:kari}.'),
         '見ます = melihat atau menonton. ' + ex('映画 を 見ます 。', 'Menonton {映画:film}.'),
         '買います = membeli. ' + ex('パン を 買います 。', 'Membeli {パン:roti}.')],
        'Obat juga “diminum”: 薬 を 飲みます (bukan 食べます).'))
    qs.append(mq('Apa arti ' + one('切符') + '?', ['tiket (kereta)', 'uang', 'peta', 'stasiun'], 0,
        ['Benar. 切符 (きっぷ kippu) = tiket. ' + ex('駅 で 切符 を 買います 。', 'Di {駅:stasiun} membeli {切符:tiket}.'),
         '“Uang” adalah お金 (おかね). ' + ex('お金 を 出します 。', 'Mengeluarkan {お金:uang}.'),
         '“Peta” tidak diajarkan di kelas Fase 1; jangan tertukar dengan 道 (みち, jalan).',
         '“Stasiun” adalah 駅 (えき). ' + ex('駅 は 銀行 の 隣 です 。', '{駅:Stasiun} ada di {隣:sebelah} {銀行:bank}.')],
        'っ kecil di きっぷ = jeda satu ketukan: ki-p-pu.'))
    qs.append(mq('Apa arti ' + one('右') + '?', ['kanan', 'kiri', 'lurus', 'sudut'], 0,
        ['Benar. 右 (みぎ migi) = kanan. ' + ex('角 を 右 に 曲がります 。', 'Belok ke {右:kanan} di {角:sudut}.'),
         '“Kiri” adalah 左 (ひだり). ' + ex('銀行 は 左 に あります 。', '{銀行:Bank} ada di {左:kiri}.'),
         '“Lurus” adalah まっすぐ. ' + ex('まっすぐ 行きます 。', 'Jalan {まっすぐ:lurus}.'),
         '“Sudut” adalah 角 (かど). ' + ex('角 に 銀行 が あります 。', 'Di {角:sudut} ada {銀行:bank}.')],
        '右 migi dan 左 hidari: hafalkan satu kalimat, mis. 交番 は 右、駅 は 左.'))
    qs.append(mq('Lawan kata ' + one('上手') + ' (pandai) adalah …', G('下手', '好き', '楽しい', '高い'), 0,
        ['Benar. 下手 (へた heta) = kurang pandai, lawan 上手 (じょうず jouzu). ' + ex('私 は 歌 が 下手 です 。', '{私:Aku} {歌:menyanyi} {下手:kurang pandai}.'),
         '好き = suka; menyatakan perasaan, bukan kemampuan. ' + ex('私 は 音楽 が 好き です 。', '{私:Aku} {好き:suka} {音楽:musik}.'),
         '楽しい = menyenangkan. ' + ex('今日 は とても 楽しい です 。', '{今日:Hari ini} sangat {楽しい:menyenangkan}.'),
         '高い = mahal atau tinggi. ' + ex('この ギター は 高い です 。', '{ギター:Gitar} ini {高い:mahal}.')],
        '上手 jouzu dan 下手 heta: bacaannya tidak teratur, hafalkan sebagai pasangan.'))
    qs.append(mq('Apa arti ' + one('財布') + '?', ['dompet', 'kantong belanja', 'sepatu', 'pakaian'], 0,
        ['Benar. 財布 (さいふ saifu) = dompet. ' + ex('財布 は 家 に あります 。', '{財布:Dompet} ada di {家:rumah}.'),
         '“Kantong belanja” adalah 袋 (ふくろ). ' + ex('袋 は いりません 。', '{袋:Kantong} tidak perlu.'),
         '“Sepatu” adalah 靴 (くつ). ' + ex('新しい 靴 が 欲しい です 。', 'Ingin {靴:sepatu} {新しい:baru}.'),
         '“Pakaian” adalah 服 (ふく). ' + ex('新しい 服 を 買います 。', 'Membeli {服:pakaian} {新しい:baru}.')],
        '財布 sai-fu (dompet) lawan 袋 fu-ku-ro (kantong): jumlah ketukan beda.'))
    qs.append(mq('Lawan kata ' + one('安い') + ' (murah) adalah …', G('高い', '新しい', '小さい', '暑い'), 0,
        ['Benar. 高い (たかい takai) = mahal (juga tinggi). ' + ex('この 靴 は 高い です 。', '{靴:Sepatu} ini {高い:mahal}.'),
         '新しい = baru; tidak berhubungan dengan harga. ' + ex('新しい 服 が 欲しい です 。', 'Ingin {服:pakaian} {新しい:baru}.'),
         '小さい = kecil (ukuran). ' + ex('小さい 傘 を 買います 。', 'Membeli {傘:payung} {小さい:kecil}.'),
         '暑い = panas (cuaca), bukan harga. ' + ex('夏 は 暑い です 。', '{夏:Musim panas} itu {暑い:panas}.')],
        '安い yasui ↔ 高い takai. Salah ucap berarti salah harga.'))
    qs.append(mq('Mana kata yang berarti “hangat”?', G('暖かい', '涼しい', '寒い', '暑い'), 0,
        ['Benar. 暖かい (あたたかい atatakai) = hangat. ' + ex('今日 は 暖かい です ね 。', '{今日:Hari ini} {暖かい:hangat}, ya.'),
         '涼しい (すずしい) = sejuk. ' + ex('秋 の 風 は 涼しい です 。', '{風:Angin} {秋:musim gugur} {涼しい:sejuk}.'),
         '寒い (さむい) = dingin. ' + ex('冬 は 寒い です 。', '{冬:Musim dingin} itu {寒い:dingin}.'),
         '暑い (あつい) = panas. ' + ex('夏 は 暑い です 。', '{夏:Musim panas} itu {暑い:panas}.')],
        'Dari paling panas ke paling dingin: 暑い, 暖かい, 涼しい, 寒い.'))
    qs.append(mq('Apa arti ' + one('冷蔵庫') + '?', ['kulkas', 'dapur', 'jendela', 'lampu'], 0,
        ['Benar. 冷蔵庫 (れいぞうこ reizouko) = kulkas. ' + ex('冷蔵庫 は 台所 に あります 。', '{冷蔵庫:Kulkas} ada di {台所:dapur}.'),
         '“Dapur” adalah 台所 (だいどころ). ' + ex('母 は 台所 に います 。', '{母:Ibu} ada di {台所:dapur}.'),
         '“Jendela” adalah 窓 (まど). ' + ex('窓 の 隣 に 机 が あります 。', 'Di {隣:sebelah} {窓:jendela} ada {机:meja}.'),
         '“Lampu; listrik” adalah 電気 (でんき). ' + ex('机 の 上 に 電気 が あります 。', 'Di {上:atas} {机:meja} ada {電気:lampu}.')],
        '冷蔵庫 re-i-zo-u-ko: 5 ketukan.'))
    qs.append(mq('Mana yang berarti “rumah sakit”?', G('病院', '薬', '熱', '体'), 0,
        ['Benar. 病院 (びょういん byouin) = rumah sakit atau klinik. ' + ex('私 は 病院 へ 行きます 。', '{私:Aku} pergi ke {病院:rumah sakit}.'),
         '薬 (くすり) = obat. ' + ex('朝 薬 を 飲みます 。', '{朝:Pagi hari} minum {薬:obat}.'),
         '熱 (ねつ) = demam. ' + ex('熱 が あります 。', 'Aku punya {熱:demam}.'),
         '体 (からだ) = badan. ' + ex('体 が 重い です 。', '{体:Badanku} terasa berat.')],
        '病院 (tempat) lawan 病気 (penyakit): akhiran いん dan き.'))
    qs.append(mq('Bagian tubuh “kepala” adalah …', G('頭', '手', '足', '目'), 0,
        ['Benar. 頭 (あたま atama) = kepala. ' + ex('頭 が 痛い です 。', '{頭:Kepalaku} {痛い:sakit}.'),
         '手 (て) = tangan. ' + ex('手 が 冷たい です 。', '{手:Tanganku} {冷たい:dingin}.'),
         '足 (あし) = kaki. ' + ex('足 が 痛い です 。', '{足:Kakiku} {痛い:sakit}.'),
         '目 (め) = mata. ' + ex('目 が 大きい です 。', '{目:Matanya} {大きい:besar}.')],
        '頭 a-ta-ma: 3 ketukan sama panjang.'))
    qs.append(mq('Apa arti ' + one('お正月') + '?', ['tahun baru (hari-hari awal Januari)', 'malam 31 Desember', 'tahun lalu', 'hari libur musim panas'], 0,
        ['Benar. お正月 (おしょうがつ oshougatsu) = tahun baru, hari-hari awal Januari. ' + ex('お正月 は 休み です 。', '{お正月:Tahun baru} itu {休み:libur}.'),
         '“Malam 31 Desember” adalah 大みそか (おおみそか). ' + ex('大みそか は 十二月 です 。', '{大みそか:Malam tahun baru} jatuh di bulan {十二月:Desember}.'),
         '“Tahun lalu” adalah 去年 (きょねん). ' + ex('去年 は 家 で 休みました 。', '{去年:Tahun lalu} aku istirahat di {家:rumah}.'),
         '“Libur musim panas” tidak diajarkan di Fase 1; お正月 jatuh pada musim dingin.'],
        'お正月 o-sho-o-ga-tsu: 5 ketukan; しょう dibaca “shoo”.'))
    qs.append(mq('Apa arti ' + one('去年') + '?', ['tahun lalu', 'tahun ini', 'tahun depan', 'tahun baru'], 0,
        ['Benar. 去年 (きょねん kyonen) = tahun lalu. ' + ex('去年 は 家 で 休みました 。', '{去年:Tahun lalu} aku istirahat di {家:rumah}.'),
         '“Tahun ini” adalah 今年 (ことし). ' + ex('今年 も よろしく おねがいします 。', '{今年:Tahun ini} pun mohon bantuannya.'),
         '“Tahun depan” adalah 来年 (らいねん). ' + ex('来年 は 日本 へ 行きます 。', '{来年:Tahun depan} aku pergi ke {日本:Jepang}.'),
         '“Tahun baru” adalah 新しい 年 atau お正月. ' + ex('新しい 年 が 来ます 。', '{新しい:Baru} {年:tahun} {来ます:datang}.')],
        'Urutan: 去年 (lalu) → 今年 (ini) → 来年 (depan).'))
    mcq = dict(t='mcq', title='Pilihan ganda: kosakata dari seluruh kelas Fase 1 (14 soal)', instr='Pilih satu jawaban. Pembahasan muncul setelah menjawab.', qs=qs)
    fills = []

    def fl(dsl, hint, ans, show, e, tip=None):
        d = dict(q=S(dsl).glyph(), ans=ans, show=show, e=e, hint=hint)
        if tip: d['tip'] = tip
        fills.append(d)
    fl('お茶 を ___|＿ 。', 'minum (bentuk ます); kana, romaji, atau kanji', ['のみます', 'nomimasu', '飲みます'], 'のみます nomimasu (飲みます)', '“Minum” = ' + hw('飲みます') + '. ' + ex('お茶 を 飲みます 。', 'Minum {お茶:teh}.'), 'Cairan dan obat memakai 飲みます; makanan padat memakai 食べます.')
    fl('___|＿ へ 手紙 を 出します 。', 'kantor pos; kana, romaji, atau kanji', ['ゆうびんきょく', 'yuubinkyoku', 'yuubinkyouku', '郵便局'], 'ゆうびんきょく yuubinkyoku (郵便局)', '“Kantor pos” = ' + hw('郵便局') + '. ' + ex('郵便局 は 銀行 の 隣 です 。', '{郵便局:Kantor pos} ada di {隣:sebelah} {銀行:bank}.'), 'ゆうびんきょく: yu-u-bi-n-kyo-ku, 6 ketukan.')
    fl('___|＿ に お金 が あります 。', 'dompet; kana, romaji, atau kanji', ['さいふ', 'saifu', '財布'], 'さいふ saifu (財布)', '“Dompet” = ' + hw('財布') + '. ' + ex('財布 は 家 に あります 。', '{財布:Dompet} ada di {家:rumah}.'), '財布 sai-fu, 3 ketukan.')
    fl('___|＿ は 寒い です 。', 'musim dingin; kana, romaji, atau kanji', ['ふゆ', 'fuyu', '冬'], 'ふゆ fuyu (冬)', '“Musim dingin” = ' + hw('冬') + '. ' + ex('冬 は 寒い です 。', '{冬:Musim dingin} itu {寒い:dingin}.'), 'ふ = fu: bibir hampir tertutup, bukan f Inggris.')
    fl('___|＿ が 痛い です 。', 'kepala; kana, romaji, atau kanji', ['あたま', 'atama', '頭'], 'あたま atama (頭)', '“Kepala” = ' + hw('頭') + '. ' + ex('頭 が 痛い です 。', '{頭:Kepalaku} {痛い:sakit}.'), 'Bagian tubuh + が 痛い です = bagian itu sakit.')
    fl('___|＿ 日本 へ 行きます 。', 'tahun depan; kana, romaji, atau kanji', ['らいねん', 'rainen', '来年'], 'らいねん rainen (来年)', '“Tahun depan” = ' + hw('来年') + '. ' + ex('来年 は 日本 へ 行きます 。', '{来年:Tahun depan} pergi ke {日本:Jepang}.'), '来年 tidak memakai に: 来年 日本 へ 行きます.')
    return [mcq, dict(t='fill', title='Isian: kosakata dari seluruh kelas Fase 1', instr='Ketik hiragana, kanji, atau romaji, lalu Periksa.', qs=fills)]
