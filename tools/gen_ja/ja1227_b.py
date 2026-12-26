"""Review-18: bagian 3 Vocab (10 pilihan ganda + 5 isian). Soal baru, kata dari Vocab 35 (cuaca dan musim) dan Vocab 39 (rumah dan kamar)."""
from ja1227_lib import *


def vocab():
    qs = []
    qs.append(mq('Apa arti ' + one('涼しい') + '?', ['sejuk', 'dingin sekali', 'hangat', 'panas'], 0,
        ['Benar. 涼しい (すずしい suzushii) = sejuk, dingin yang menyenangkan. ' + ex('秋 の 風 は 涼しい です 。', '{風:Angin} {秋:musim gugur} {涼しい:sejuk}.'),
         '“Dingin sekali” adalah 寒い (さむい), dingin yang tidak nyaman. ' + ex('冬 の 朝 は 寒い です 。', '{朝:Pagi} {冬:musim dingin} {寒い:dingin}.'),
         '“Hangat” adalah 暖かい (あたたかい). ' + ex('今日 は 暖かい です ね 。', '{今日:Hari ini} {暖かい:hangat}, ya.'),
         '“Panas” (cuaca) adalah 暑い (あつい). ' + ex('夏 は 暑い です 。', '{夏:Musim panas} itu {暑い:panas}.')],
        '暑い (panas) > 暖かい (hangat) > 涼しい (sejuk) > 寒い (dingin): urutkan dari paling panas ke paling dingin.'))
    qs.append(mq('Lawan kata ' + one('暑い') + ' (panas, cuaca) adalah …', G('寒い', '広い', '白い', '青い'), 0,
        ['Benar. 寒い (さむい) = dingin, lawan dari 暑い. ' + ex('冬 は 寒い です 。', '{冬:Musim dingin} itu {寒い:dingin}.'),
         '広い (ひろい) = luas; kata sifat untuk ruang, bukan suhu. ' + ex('庭 は 広い です 。', '{庭:Halaman} {広い:luas}.'),
         '白い (しろい) = putih, kata sifat warna. ' + ex('猫 は 白い です 。', '{猫:Kucing} itu {白い:putih}.'),
         '青い (あおい) = biru, kata sifat warna. ' + ex('空 は 青い です 。', '{空:Langit} {青い:biru}.')],
        '暑い atsui ↔ 寒い samui. Untuk benda: 熱い (panas) ↔ 冷たい (dingin).'))
    qs.append(mq('Mana yang BUKAN nama musim?', G('傘', '春', '秋', '冬'), 0,
        ['Benar. 傘 (かさ) = payung, kata benda. ' + ex('雨 です から 、 傘 を 使います 。', 'Karena {雨:hujan}, memakai {傘:payung}.'),
         '春 (はる) = musim semi. ' + ex('春 に 公園 へ 行きます 。', 'Pada {春:musim semi} pergi ke {公園:taman}.'),
         '秋 (あき) = musim gugur. ' + ex('秋 は 涼しい です 。', '{秋:Musim gugur} itu {涼しい:sejuk}.'),
         '冬 (ふゆ) = musim dingin. ' + ex('冬 は 寒い です 。', '{冬:Musim dingin} itu {寒い:dingin}.')],
        'Empat musim: 春 (semi), 夏 (panas), 秋 (gugur), 冬 (dingin).'))
    qs.append(mq('Kata kerja yang cocok untuk hujan dan salju: ' + S('雨 が ___|＿ 。').glyph(), G('降ります', '飲みます', '見ます', '着ます'), 0,
        ['Benar. 降ります (ふります) = turun (hujan, salju); hujan ditandai が. ' + ex('冬 に 雪 が 降ります 。', 'Pada {冬:musim dingin}, {雪:salju} {降ります:turun}.'),
         '飲みます = minum; hujan tidak “diminum”. ' + ex('冷たい お茶 を 飲みます 。', 'Minum {お茶:teh} {冷たい:dingin}.'),
         '見ます = melihat/menonton. ' + ex('雨 を 見ます 。', 'Melihat {雨:hujan}.'),
         '着ます = mengenakan pakaian. ' + ex('コート を 着ます 。', 'Memakai {コート:mantel}.')],
        '雨 / 雪 + が + 降ります. Negatif: 降りません.'))
    qs.append(mq('Apa arti ' + one('台所') + '?', ['dapur', 'kamar tidur', 'halaman', 'jendela'], 0,
        ['Benar. 台所 (だいどころ daidokoro) = dapur. ' + ex('母 は 台所 に います 。', '{母:Ibu} ada di {台所:dapur}.'),
         '“Kamar” adalah 部屋 (へや). ' + ex('私 の 部屋 は 小さい です 。', '{部屋:Kamar} {私:ku} {小さい:kecil}.'),
         '“Halaman” adalah 庭 (にわ). ' + ex('庭 に 犬 が います 。', 'Di {庭:halaman} ada {犬:anjing}.'),
         '“Jendela” adalah 窓 (まど). ' + ex('窓 の 外 に 庭 が あります 。', 'Di {外:luar} {窓:jendela} ada {庭:halaman}.')],
        '台所 da-i-do-ko-ro (5 ketukan). Kata dapur lain yang akan kamu temui: キッチン.'))
    qs.append(mq('Lawan kata ' + one('上') + ' (atas) adalah …', G('下', '中', '後ろ', '隣'), 0,
        ['Benar. 下 (した) = bawah, lawan dari 上 (うえ). ' + ex('机 の 下 に 猫 が います 。', 'Di {下:bawah} {机:meja} ada {猫:kucing}.'),
         '中 (なか) = dalam; menyatakan di dalam sesuatu, bukan lawan atas-bawah. ' + ex('部屋 の 中 に いす が あります 。', 'Di {中:dalam} {部屋:kamar} ada {いす:kursi}.'),
         '後ろ (うしろ) = belakang; lawan dari 前 (まえ). ' + ex('家 の 後ろ に 庭 が あります 。', 'Di {後ろ:belakang} {家:rumah} ada {庭:halaman}.'),
         '隣 (となり) = sebelah. ' + ex('窓 の 隣 に 時計 が あります 。', 'Di {隣:sebelah} {窓:jendela} ada {時計:jam}.')],
        '上 ue ↔ 下 shita; 前 mae ↔ 後ろ ushiro. Pasangan antonim lebih mudah diingat.'))
    qs.append(mq('Apa arti ' + one('広い') + '?', ['luas', 'sempit', 'besar sekali', 'banyak'], 0,
        ['Benar. 広い (ひろい hiroi) = luas, untuk ruangan, halaman, atau jalan. ' + ex('庭 は とても 広い です 。', '{庭:Halaman} {とても:sangat} {広い:luas}.'),
         '“Sempit” adalah 狭い (せまい), lawan 広い; belum diajarkan minggu ini.',
         '“Besar” adalah 大きい (おおきい), untuk ukuran benda. ' + ex('窓 は 大きい です 。', '{窓:Jendela} {大きい:besar}.'),
         '“Banyak” memakai たくさん atau 多い; 広い tidak dipakai untuk jumlah.'],
        '広い = luas (ruang); 大きい = besar (ukuran).'))
    qs.append(mq('Hewan peliharaan yang berarti “kucing” adalah …', G('猫', '犬', '傘', '窓'), 0,
        ['Benar. 猫 (ねこ neko) = kucing. ' + ex('猫 は ベッド の 上 に います 。', '{猫:Kucing} ada di {上:atas} {ベッド:tempat tidur}.'),
         '犬 (いぬ inu) = anjing. ' + ex('犬 は 庭 に います 。', '{犬:Anjing} ada di {庭:halaman}.'),
         '傘 (かさ) = payung, kata benda mati. ' + ex('傘 は 家 に あります 。', '{傘:Payung} ada di {家:rumah}.'),
         '窓 (まど) = jendela. ' + ex('窓 の 隣 に 机 が あります 。', 'Di {隣:sebelah} {窓:jendela} ada {机:meja}.')],
        '猫 neko dan 犬 inu sama-sama hewan, jadi memakai います.'))
    qs.append(mq('Bacaan ' + one('窓') + ' yang benar:', ['まど (mado)', 'まと (mato)', 'まく (maku)', 'もど (modo)'], 0,
        ['Benar. 窓 dibaca まど (mado) = jendela. ' + ex('窓 の 外 に 庭 が あります 。', 'Di {外:luar} {窓:jendela} ada {庭:halaman}.'),
         'まと (mato) = sasaran; bunyi hampir sama tetapi d diganti t.',
         'まく (maku) = tirai panggung; bukan jendela.',
         'もど (modo) bukan kata Jepang yang dipakai di kelas ini.'],
        'Perhatikan d bersuara pada ma-do; bandingkan 電気 (denki, d) dan 天気 (tenki, t).'))
    qs.append(mq('Apa arti ' + one('時計') + '?', ['jam', 'cuaca', 'lampu', 'kulkas'], 0,
        ['Benar. 時計 (とけい tokei) = jam (dinding atau tangan). ' + ex('時計 は 窓 の 隣 に あります 。', '{時計:Jam} ada di {隣:sebelah} {窓:jendela}.'),
         '“Cuaca” adalah 天気 (てんき). ' + ex('今日 の 天気 は いい です 。', '{天気:Cuaca} {今日:hari ini} bagus.'),
         '“Lampu; listrik” adalah 電気 (でんき). ' + ex('机 の 上 に 電気 が あります 。', 'Di {上:atas} {机:meja} ada {電気:lampu}.'),
         '“Kulkas” adalah 冷蔵庫 (れいぞうこ). ' + ex('冷蔵庫 は 台所 に あります 。', '{冷蔵庫:Kulkas} ada di {台所:dapur}.')],
        '時 (jam, waktu) + 計 (mengukur) = 時計. Jangan tertukar dengan 天気 dan 電気 yang berbunyi mirip.'))
    mcq = dict(t='mcq', title='Pilihan ganda: kosakata cuaca, musim, rumah, dan kamar', instr='Pilih satu jawaban. Pembahasan muncul setelah menjawab.', qs=qs)
    fills = []

    def fl(dsl, hint, ans, show, e, tip=None):
        d = dict(q=S(dsl).glyph(), ans=ans, show=show, e=e, hint=hint)
        if tip: d['tip'] = tip
        fills.append(d)
    fl('夏 は ___|＿ です 。', 'panas (cuaca); kana, romaji, atau kanji', ['あつい', 'atsui', '暑い'], 'あつい atsui (暑い)', '“Panas” = ' + hw('暑い') + '. ' + ex('夏 は 暑い です 。', '{夏:Musim panas} itu {暑い:panas}.'), '暑い (cuaca) dan 熱い (benda panas) dibaca sama: あつい.')
    fl('冬 の 朝 は ___|＿ です 。', 'dingin (cuaca); kana, romaji, atau kanji', ['さむい', 'samui', '寒い'], 'さむい samui (寒い)', '“Dingin” = ' + hw('寒い') + '. ' + ex('冬 の 朝 は 寒い です 。', '{朝:Pagi} {冬:musim dingin} {寒い:dingin}.'), '寒い = dingin untuk cuaca atau badan; 冷たい untuk benda.')
    fl('雨 です から 、 ___|＿ を 使います 。', 'payung; kana, romaji, atau kanji', ['かさ', 'kasa', '傘'], 'かさ kasa (傘)', '“Payung” = ' + hw('傘') + '. ' + ex('雨 です から 、 傘 を 使います 。', 'Karena {雨:hujan}, memakai {傘:payung}.'), '傘 ka-sa; pola nada か↘さ.')
    fl('___|＿ の 外 に 庭 が あります 。', 'jendela; kana, romaji, atau kanji', ['まど', 'mado', '窓'], 'まど mado (窓)', '“Jendela” = ' + hw('窓') + '. ' + ex('窓 の 外 に 庭 が あります 。', 'Di {外:luar} {窓:jendela} ada {庭:halaman}.'), '窓 ma-do: d bersuara, bukan t.')
    fl('私 の ___|＿ は 白い です 。', 'kucing; kana, romaji, atau kanji', ['ねこ', 'neko', '猫'], 'ねこ neko (猫)', '“Kucing” = ' + hw('猫') + '. ' + ex('猫 は 白い です 。', '{猫:Kucing} itu {白い:putih}.'), '猫 ne-ko; hewan memakai います.')
    return [mcq, dict(t='fill', title='Isian: kosakata cuaca dan rumah', instr='Ketik hiragana, kanji, atau romaji, lalu Periksa.', qs=fills)]
