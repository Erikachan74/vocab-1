"""Try-out 1 (JLPT N5): bagian 1 文字・語彙 dan bagian 2 文法. Semua soal orisinal. Baris pertama tiap soal = jawaban benar (opsi diacak oleh mq)."""
from jt5_lib import *


def moji_goi():
    A = []  # --- Arti kata
    A.append(MQ('Apa arti ' + one('毎日') + '?', [
        ('setiap hari', 'Benar. 毎日 (まいにち mainichi) = setiap hari. 毎 = tiap.', '毎日 本 を 読みます 。', '{毎日:Setiap hari} membaca {本:buku}.'),
        ('setiap minggu', '“Setiap minggu” adalah 毎週 (まいしゅう).', '毎週 日曜日 に 公園 へ 行きます 。', '{毎週:Tiap minggu} pada {日曜日:hari Minggu} pergi ke {公園:taman}.'),
        ('kemarin', '“Kemarin” adalah 昨日 (きのう).', '昨日 雨 が 降りました 。'.replace('降りました', '降ります'), '{昨日:Kemarin} {雨:hujan} {降ります:turun}.'),
        ('hari ini', '“Hari ini” adalah 今日 (きょう).', '今日 は 寒い です 。', '{今日:Hari ini} {寒い:dingin}.')],
        '毎 + kata waktu = “tiap”: 毎日 (tiap hari), 毎週 (tiap minggu), 毎朝 (tiap pagi).'))
    A.append(MQ('Apa arti ' + one('駅') + '?', [
        ('stasiun', 'Benar. 駅 (えき eki) = stasiun. ', '駅 で 切符 を 買います 。', 'Di {駅:stasiun} membeli {切符:tiket}.'),
        ('toko', '“Toko” adalah 店 (みせ).', '店 で 傘 を 買います 。', 'Di {店:toko} membeli {傘:payung}.'),
        ('bank', '“Bank” adalah 銀行 (ぎんこう).', '銀行 は 駅 の 隣 です 。', '{銀行:Bank} ada di {隣:sebelah} {駅:stasiun}.'),
        ('taman', '“Taman” adalah 公園 (こうえん).', '公園 で 写真 を 撮ります 。', 'Di {公園:taman} memotret {写真:foto}.')],
        '駅 eki hanya dua ketukan: e-ki.'))
    A.append(MQ('Apa arti ' + one('忙しい') + '?', [
        ('sibuk', 'Benar. 忙しい (いそがしい isogashii) = sibuk. ', '今日 は 忙しい です 。', '{今日:Hari ini} {忙しい:sibuk}.'),
        ('menyenangkan', '“Menyenangkan” adalah 楽しい (たのしい).', '今日 は とても 楽しい です 。', '{今日:Hari ini} sangat {楽しい:menyenangkan}.'),
        ('luas', '“Luas” adalah 広い (ひろい).', 'この 部屋 は 広い です 。', '{部屋:Kamar} ini {広い:luas}.'),
        ('banyak', '“Banyak” adalah 多い (おおい).', '人 が 多い です 。', '{人:Orangnya} {多い:banyak}.')],
        '忙しい i-so-ga-shi-i: 5 ketukan. Jangan tertukar dengan 楽しい (ta-no-shi-i).'))
    A.append(MQ('Apa arti ' + one('風邪') + '?', [
        ('flu / masuk angin', 'Benar. 風邪 (かぜ kaze) = flu atau masuk angin. ', '風邪 です から 、 薬 を 飲みます 。', 'Karena {風邪:flu}, minum {薬:obat}.'),
        ('demam', '“Demam” adalah 熱 (ねつ).', '熱 が あります 。', 'Ada {熱:demam}.'),
        ('kepala', '“Kepala” adalah 頭 (あたま).', '頭 が 痛い です 。', '{頭:Kepalaku} {痛い:sakit}.'),
        ('obat', '“Obat” adalah 薬 (くすり).', '薬 を 飲みます 。', 'Minum {薬:obat}.')],
        '風邪 (かぜ kaze) dan 風 (かぜ kaze, angin) dibaca sama; konteks yang membedakan.'))
    A.append(MQ('Apa arti ' + one('買い物') + '?', [
        ('belanja', 'Benar. 買い物 (かいもの kaimono) = belanja. ', '日曜日 に 買い物 を します 。', 'Pada {日曜日:hari Minggu} {買い物:berbelanja}.'),
        ('film', '“Film” adalah 映画 (えいが).', '映画 を 見ます 。', 'Menonton {映画:film}.'),
        ('foto', '“Foto” adalah 写真 (しゃしん).', '写真 を 撮ります 。', 'Memotret {写真:foto}.'),
        ('masakan', '“Masakan; memasak” adalah 料理 (りょうり).', '母 は 料理 が 上手 です 。', '{母:Ibu} pandai {料理:memasak}.')],
        '買い物 = 買い (membeli) + 物 (barang): bentuk kata kerja + benda.'))
    A.append(MQ('Apa arti ' + one('朝') + '?', [
        ('pagi', 'Benar. 朝 (あさ asa) = pagi. ', '朝 、 パン を 食べます 。', '{朝:Pagi} makan {パン:roti}.'),
        ('malam', '“Malam” adalah 夜 (よる).', '夜 、 家 で 休みます 。', '{夜:Malam} istirahat di {家:rumah}.'),
        ('siang', '“Siang” adalah 昼 (ひる).', '昼 、 カフェ で お茶 を 飲みます 。', '{昼:Siang} minum {お茶:teh} di {カフェ:kafe}.'),
        ('sore', '“Sore” adalah 夕方 (ゆうがた).', '夕方 、 家 へ 帰ります 。', '{夕方:Sore} pulang ke {家:rumah}.')],
        'Urutan hari: 朝 → 昼 → 夕方 → 夜.'))
    A.append(MQ('Apa arti ' + one('重い') + '?', [
        ('berat', 'Benar. 重い (おもい omoi) = berat. ', 'この かばん は 重い です 。', '{かばん:Tas} ini {重い:berat}.'),
        ('ringan', '“Ringan” adalah 軽い (かるい).', 'この かばん は 軽い です 。', '{かばん:Tas} ini {軽い:ringan}.'),
        ('panjang', '“Panjang” adalah 長い (ながい).', 'この 道 は 長い です 。', '{道:Jalan} ini {長い:panjang}.'),
        ('murah', '“Murah” adalah 安い (やすい).', 'この 傘 は 安い です 。', '{傘:Payung} ini {安い:murah}.')],
        '重い omoi ↔ 軽い karui: pasangan berlawanan.'))
    A.append(MQ('Apa arti ' + one('近い') + '?', [
        ('dekat', 'Benar. 近い (ちかい chikai) = dekat. ', '駅 は 近い です 。', '{駅:Stasiun} {近い:dekat}.'),
        ('jauh', '“Jauh” adalah 遠い (とおい).', '駅 は 遠い です 。', '{駅:Stasiun} {遠い:jauh}.'),
        ('luas', '“Luas” adalah 広い (ひろい).', '庭 は 広い です 。', '{庭:Halaman} {広い:luas}.'),
        ('tinggi', '“Tinggi; mahal” adalah 高い (たかい).', 'この 店 は 高い です 。', '{店:Toko} ini {高い:mahal}.')],
        '近い chikai ↔ 遠い tooi (te-o-i, vokal o dipanjangkan).'))
    # --- Kata yang tepat dalam kalimat
    B = []
    B.append(MQ('Pilih kata yang tepat: ' + S('私 は 毎朝 ___|＿ を 飲みます 。').glyph(), [
        ('~コーヒー', 'Benar. 飲みます (minum) cocok dengan minuman: コーヒー. ', '毎朝 コーヒー を 飲みます 。', '{毎朝:Tiap pagi} minum {コーヒー:kopi}.'),
        ('~靴', '靴 (sepatu) tidak bisa diminum; sepatu dipakai atau dibeli. ', '新しい 靴 を 買います 。', 'Membeli {靴:sepatu} {新しい:baru}.'),
        ('~傘', '傘 (payung) tidak diminum; payung dipakai: 傘 を 使います. ', '雨 です から 、 傘 を 使います 。', 'Karena {雨:hujan}, memakai {傘:payung}.'),
        ('~机', '机 (meja) adalah benda, bukan minuman. ', '机 の 上 に 本 が あります 。', 'Di {上:atas} {机:meja} ada {本:buku}.')],
        'Kata kerja menentukan benda: 飲みます → minuman atau obat; 食べます → makanan.'))
    B.append(MQ('Pilih kata yang tepat: ' + S('___|＿ で 切符 を 買います 。').glyph(), [
        ('~駅', 'Benar. Tiket kereta dibeli di 駅 (stasiun). ', '駅 で 切符 を 買います 。', 'Di {駅:stasiun} membeli {切符:tiket}.'),
        ('~台所', '台所 (dapur) adalah tempat memasak, bukan membeli tiket. ', '母 は 台所 で 料理 を 作ります 。', '{母:Ibu} memasak di {台所:dapur}.'),
        ('~窓', '窓 (jendela) bukan tempat. ', '窓 の 隣 に 机 が あります 。', 'Di {隣:sebelah} {窓:jendela} ada {机:meja}.'),
        ('~庭', '庭 (halaman) tidak menjual tiket. ', '庭 に 犬 が います 。', 'Di {庭:halaman} ada {犬:anjing}.')],
        'Kata tempat + で + kegiatan: 駅 で 切符 を 買います.'))
    B.append(MQ('Pilih kata yang tepat: ' + S('雨 です から 、 ___|＿ を 使います 。').glyph(), [
        ('~傘', 'Benar. Karena hujan, orang memakai 傘 (payung). ', '雨 です から 、 傘 を 使います 。', 'Karena {雨:hujan}, memakai {傘:payung}.'),
        ('~ギター', 'ギター (gitar) dimainkan: ギター を 弾きます. ', 'ギター を 弾きます 。', 'Memainkan {ギター:gitar}.'),
        ('~ピアノ', 'ピアノ (piano) dimainkan, bukan dipakai untuk hujan. ', 'ピアノ を 弾きます 。', 'Memainkan {ピアノ:piano}.'),
        ('~ベッド', 'ベッド (tempat tidur) dipakai untuk tidur. ', 'ベッド で 寝ます 。', 'Tidur di {ベッド:tempat tidur}.')],
        '雨 (ame) → 傘 (kasa); 雪 (yuki) → コート (kooto).'))
    B.append(MQ('Pilih kata yang tepat: ' + S('頭 が 痛い です から 、 ___|＿ を 飲みます 。').glyph(), [
        ('~薬', 'Benar. Sakit kepala → minum 薬 (obat). ', '薬 を 飲みます 。', 'Minum {薬:obat}.'),
        ('~切符', '切符 (tiket) tidak diminum. ', '切符 を 買います 。', 'Membeli {切符:tiket}.'),
        ('~本', '本 (buku) dibaca: 本 を 読みます. ', '毎日 本 を 読みます 。', '{毎日:Tiap hari} membaca {本:buku}.'),
        ('~傘', '傘 (payung) dipakai saat hujan. ', '雨 です から 、 傘 を 使います 。', 'Karena {雨:hujan}, memakai {傘:payung}.')],
        '薬 を 飲みます: obat “diminum”, walau berbentuk tablet.'))
    B.append(MQ('Pilih kata yang tepat: ' + S('この カレー は とても ___|＿ です 。').glyph(), [
        ('~おいしい', 'Benar. Makanan dinilai dengan おいしい (enak). ', 'この ラーメン は おいしい です 。', '{ラーメン:Ramen} ini {おいしい:enak}.'),
        ('~広い', '広い (luas) menilai ruangan, bukan rasa. ', 'この 部屋 は 広い です 。', '{部屋:Kamar} ini {広い:luas}.'),
        ('~長い', '長い (panjang) menilai bentuk atau waktu. ', 'この 道 は 長い です 。', '{道:Jalan} ini {長い:panjang}.'),
        ('~近い', '近い (dekat) menilai jarak. ', '駅 は 近い です 。', '{駅:Stasiun} {近い:dekat}.')],
        'Menilai rasa: おいしい (enak), 辛い (pedas), 甘い (manis).'))
    B.append(MQ('Pilih kata yang tepat: ' + S('夏 は ___|＿ です 。').glyph(), [
        ('~暑い', 'Benar. Musim panas (夏) = 暑い (panas). ', '夏 は 暑い です 。', '{夏:Musim panas} {暑い:panas}.'),
        ('~寒い', '寒い (dingin) cocok untuk 冬 (musim dingin). ', '冬 は 寒い です 。', '{冬:Musim dingin} {寒い:dingin}.'),
        ('~白い', '白い (putih) menyatakan warna. ', '雪 は 白い です 。', '{雪:Salju} {白い:putih}.'),
        ('~遠い', '遠い (jauh) menyatakan jarak. ', '駅 は 遠い です 。', '{駅:Stasiun} {遠い:jauh}.')],
        'Suhu: 暑い (panas), 暖かい (hangat), 涼しい (sejuk), 寒い (dingin).'))
    B.append(MQ('Pilih kata yang tepat: ' + S('___|＿ へ 行って 、 薬 を もらいます 。').glyph(), [
        ('~病院', 'Benar. Orang sakit ke 病院 (rumah sakit) untuk mendapat obat. ', '熱 が あります から 、 病院 へ 行きます 。', 'Karena ada {熱:demam}, pergi ke {病院:rumah sakit}.'),
        ('~公園', '公園 (taman) adalah tempat bermain atau jalan-jalan. ', '日曜日 に 公園 へ 行きます 。', 'Pada {日曜日:hari Minggu} pergi ke {公園:taman}.'),
        ('~映画館', '映画館 (bioskop) adalah tempat menonton film. ', '映画館 で 映画 を 見ます 。', 'Menonton {映画:film} di {映画館:bioskop}.'),
        ('~銀行', '銀行 (bank) adalah tempat uang. ', '銀行 で お金 を 出します 。', 'Mengeluarkan {お金:uang} di {銀行:bank}.')],
        'Tempat + へ 行きます: 病院 (obat), 銀行 (uang), 駅 (tiket), 店 (belanja).'))
    B.append(MQ('Pilih kata yang tepat: ' + S('今日 は ___|＿ が いい です から 、 公園 へ 行きます 。').glyph(), [
        ('~天気', 'Benar. 天気 が いい = cuaca bagus. ', '今日 は 天気 が いい です 。', '{今日:Hari ini} {天気:cuacanya} {いい:bagus}.'),
        ('~部屋', '部屋 が いい = kamar bagus; tidak menjelaskan alasan pergi ke taman. ', 'この 部屋 は いい です 。', '{部屋:Kamar} ini {いい:bagus}.'),
        ('~財布', '財布 (dompet) tidak berhubungan dengan pergi ke taman. ', '財布 は 家 に あります 。', '{財布:Dompet} ada di {家:rumah}.'),
        ('~右', '右 (kanan) adalah arah. ', '角 を 右 に 曲がります 。', 'Belok ke {右:kanan} di {角:sudut}.')],
        '天気 (てんき tenki) = cuaca; 天気 が いい / 悪い.'.replace('悪い', 'わるい')))
    B.append(MQ('Pilih kata yang tepat: ' + S('毎日 ___|＿ を 読みます 。').glyph(), [
        ('~本', 'Benar. 読みます (membaca) → 本 (buku). ', '毎日 本 を 読みます 。', '{毎日:Tiap hari} membaca {本:buku}.'),
        ('~窓', '窓 (jendela) tidak dibaca. ', '窓 を 見ます 。', 'Melihat {窓:jendela}.'),
        ('~犬', '犬 (anjing) tidak dibaca. ', '庭 に 犬 が います 。', 'Di {庭:halaman} ada {犬:anjing}.'),
        ('~靴', '靴 (sepatu) tidak dibaca. ', '靴 を 買います 。', 'Membeli {靴:sepatu}.')],
        'Kata kerja + benda yang cocok: 本 を 読みます, 手紙 を 書きます, 音楽 を 聞きます.'))
    B.append(MQ('Pilih kata yang tepat: ' + S('母 は ___|＿ が 上手 です 。').glyph(), [
        ('~料理', 'Benar. 料理 が 上手 = pandai memasak. ', '母 は 料理 が 上手 です 。', '{母:Ibu} pandai {料理:memasak}.'),
        ('~冷蔵庫', '冷蔵庫 (kulkas) adalah benda; benda tidak “dipandaikan”. ', '台所 に 冷蔵庫 が あります 。', 'Di {台所:dapur} ada {冷蔵庫:kulkas}.'),
        ('~熱', '熱 (demam) bukan keterampilan. ', '熱 が あります 。', 'Ada {熱:demam}.'),
        ('~右', '右 (kanan) adalah arah. ', '右 に 銀行 が あります 。', 'Di {右:kanan} ada {銀行:bank}.')],
        '上手 / 下手 dipakai dengan keterampilan: 料理, 歌, ギター, 日本語.'))
    # --- Kalimat berarti sama
    C = []
    C.append(MQ('Pilih kalimat yang artinya hampir sama dengan ' + S('いい 天気 です 。').glyph(), [
        ('~晴れ です 。', 'Benar. 晴れ = cerah; “cuaca bagus” hampir sama dengan “cerah”. ', '今日 は 晴れ です 。', '{今日:Hari ini} {晴れ:cerah}.'),
        ('~雨 です 。', '雨 = hujan; berlawanan dengan cuaca bagus. ', '雨 です から 、 傘 を 使います 。', 'Karena {雨:hujan}, memakai {傘:payung}.'),
        ('~雪 です 。', '雪 = salju; bukan “cuaca bagus”. ', '冬 に 雪 が 降ります 。', 'Pada {冬:musim dingin} {雪:salju} {降ります:turun}.'),
        ('~曇り です 。', '曇り = berawan. ', '今日 は 曇り です 。', '{今日:Hari ini} {曇り:berawan}.')],
        '天気: 晴れ (cerah), 曇り (berawan), 雨 (hujan), 雪 (salju).'))
    C.append(MQ('Pilih kalimat yang artinya hampir sama dengan ' + S('この 部屋 は 広い です 。').glyph(), [
        ('~この 部屋 は 大きい です 。', 'Benar. 広い (luas) dan 大きい (besar) sama-sama menyatakan ukuran ruang yang besar. ', '私 の 部屋 は 大きい です 。', '{部屋:Kamarku} {大きい:besar}.'),
        ('~この 部屋 は 小さい です 。', '小さい (kecil) berlawanan dengan 広い. ', '小さい 部屋 です 。', 'Kamar yang {小さい:kecil}.'),
        ('~この 部屋 は 新しい です 。', '新しい (baru) bukan soal ukuran. ', '新しい 服 を 買います 。', 'Membeli {服:pakaian} {新しい:baru}.'),
        ('~この 部屋 は 白い です 。', '白い (putih) menyatakan warna. ', '雪 は 白い です 。', '{雪:Salju} {白い:putih}.')],
        '広い (luas), 大きい (besar) ↔ 狭い (sempit), 小さい (kecil).'.replace('狭い', 'せまい')))
    C.append(MQ('Pilih kalimat yang artinya hampir sama dengan ' + S('この 傘 は 高い です 。').glyph(), [
        ('~この 傘 は 安く ありません 。', 'Benar. “Mahal” sama dengan “tidak murah”: 安く ありません. ', 'この 店 は 安く ありません 。', '{店:Toko} ini {安く:murah} tidak.'),
        ('~この 傘 は 安い です 。', '安い = murah; berlawanan dengan 高い. ', 'この 傘 は 安い です 。', '{傘:Payung} ini {安い:murah}.'),
        ('~この 傘 は 大きく ありません 。', '“Tidak besar” bicara ukuran, bukan harga. ', 'この 傘 は 小さい です 。', '{傘:Payung} ini {小さい:kecil}.'),
        ('~この 傘 は 白く ありません 。', '“Tidak putih” bicara warna, bukan harga. ', 'この 傘 は 青い です 。', '{傘:Payung} ini {青い:biru}.')],
        'Kata sifat い negatif: buang い, tambah く + ありません (安い → 安く ありません).'))
    C.append(MQ('Pilih kata yang artinya sama dengan “nenek” ' + S('母 の 母').glyph() + ' (ibu dari ibu).', [
        ('~おばあさん', 'Benar. おばあさん = nenek. ', 'おばあさん は 家 に います 。', '{おばあさん:Nenek} ada di {家:rumah}.'),
        ('~おじいさん', 'おじいさん = kakek. ', 'おじいさん は 公園 に います 。', '{おじいさん:Kakek} ada di {公園:taman}.'),
        ('~父', '父 (ちち) = ayah (milikku). ', '父 は 会社 へ 行きます 。', '{父:Ayah} pergi ke {会社:kantor}.'),
        ('~友だち', '友だち = teman. ', '友だち と 映画 を 見ます 。', 'Menonton {映画:film} bersama {友だち:teman}.')],
        'おじいさん (kakek) dan おばあさん (nenek): perhatikan panjang vokal ii dan aa.'))
    C.append(MQ('Pilih kalimat yang artinya hampir sama dengan ' + S('明日 は 日曜日 です 。').glyph(), [
        ('~今日 は 土曜日 です 。', 'Benar. Kalau besok Minggu, hari ini Sabtu. ', '今日 は 土曜日 です 。', '{今日:Hari ini} {土曜日:hari Sabtu}.'),
        ('~今日 は 日曜日 です 。', 'Bukan: hari ini Minggu berarti besok Senin.', '今日 は 日曜日 です 。', '{今日:Hari ini} {日曜日:hari Minggu}.'),
        ('~今日 は 月曜日 です 。', 'Bukan: kalau hari ini Senin, besok Selasa.', '今日 は 月曜日 です 。', '{今日:Hari ini} {月曜日:hari Senin}.'),
        ('~今日 は 金曜日 です 。', 'Bukan: kalau hari ini Jumat, besok Sabtu.', '今日 は 金曜日 です 。', '{今日:Hari ini} {金曜日:hari Jumat}.')],
        'Urutan: 月 火 水 木 金 土 日; hari sebelum 日曜日 adalah 土曜日.'))
    mcq1 = dict(t='mcq', title='Arti kata (8 soal)', instr='Pilih arti atau kata yang benar. Pembahasan muncul setelah menjawab. (Bacaan kanji selalu tampil di bawah teks, jadi soal “cara baca kanji” diganti dengan soal arti kata.)', qs=A)
    mcq2 = dict(t='mcq', title='Kata yang tepat dalam kalimat (10 soal)', instr='Pilih kata yang paling cocok untuk mengisi kalimat.', qs=B)
    mcq3 = dict(t='mcq', title='Kalimat berarti sama (5 soal)', instr='Pilih kalimat atau kata yang artinya hampir sama.', qs=C)
    fills = []

    def fl(dsl, hint, ans, show, e, tip=None):
        d = dict(q=S(dsl).glyph(), ans=ans, show=show, e=e, hint=hint)
        if tip: d['tip'] = tip
        fills.append(d)
    fl('駅 で ___|＿ を 買います 。', 'tiket; kana, romaji, atau kanji', ['きっぷ', 'kippu', '切符'], 'きっぷ kippu (切符)', '“Tiket” = ' + hw('切符') + '. ' + ex('駅 で 切符 を 買います 。', 'Di {駅:stasiun} membeli {切符:tiket}.'), 'きっぷ: っ kecil = jeda satu ketukan (ki-p-pu).')
    fl('毎日 ___|＿ を 読みます 。', 'buku; kana, romaji, atau kanji', ['ほん', 'hon', '本'], 'ほん hon (本)', '“Buku” = ' + hw('本') + '. ' + ex('毎日 本 を 読みます 。', '{毎日:Setiap hari} membaca {本:buku}.'), '本 (ほん hon) juga berarti “pangkal”; di sini artinya buku.')
    fl('夏 は ___|＿ です 。', 'panas (cuaca); kana, romaji, atau kanji', ['あつい', 'atsui', '暑い'], 'あつい atsui (暑い)', '“Panas (cuaca)” = ' + hw('暑い') + '. ' + ex('夏 は 暑い です 。', '{夏:Musim panas} {暑い:panas}.'), 'つ dibaca “tsu”, bukan “tu”.')
    fl('___|＿ が 降ります 。', 'hujan; kana, romaji, atau kanji', ['あめ', 'ame', '雨'], 'あめ ame (雨)', '“Hujan” = ' + hw('雨') + '. ' + ex('雨 が 降ります 。', '{雨:Hujan} {降ります:turun}.'), '雨 (あめ) dan 飴 (あめ, permen) dibaca sama; aksen nada yang membedakan.')
    fill = dict(t='fill', title='Isian: kosakata (4 soal)', instr='Ketik hiragana, kanji, atau romaji, lalu Periksa.', qs=fills)
    return [mcq1, mcq2, mcq3, fill]


def bunpo():
    P = []  # --- Partikel
    P.append(MQ('Isi partikel: ' + S('私 は 毎朝 パン ___|＿ 食べます 。').glyph(), [
        ('~を', 'Benar. を menandai benda yang dikenai kata kerja (食べます). ', '毎朝 コーヒー を 飲みます 。', '{毎朝:Tiap pagi} minum {コーヒー:kopi}.'),
        ('~が', 'が menandai subjek atau kata sifat keadaan; benda makanan yang dimakan memakai を. ', '雨 が 降ります 。', '{雨:Hujan} {降ります:turun}.'),
        ('~に', 'に menandai waktu, tujuan, atau tempat keberadaan. ', '七時 に 起きます 。'.replace('起きます', '帰ります'), 'Pada jam {七時:tujuh} {帰ります:pulang}.'),
        ('~で', 'で menandai tempat kegiatan atau alat. ', '駅 で 切符 を 買います 。', 'Di {駅:stasiun} membeli {切符:tiket}.')],
        'Benda langsung kata kerja (makan, minum, beli, lihat) → を.'))
    P.append(MQ('Isi partikel: ' + S('日曜日 ___|＿ 友だち と 会います 。').glyph(), [
        ('~に', 'Benar. Hari dan jam tertentu memakai に. ', '日曜日 に 公園 へ 行きます 。', 'Pada {日曜日:hari Minggu} pergi ke {公園:taman}.'),
        ('~を', 'を untuk benda langsung kata kerja; 日曜日 bukan benda yang dikenai kata kerja. ', '本 を 読みます 。', 'Membaca {本:buku}.'),
        ('~で', 'で menandai tempat kegiatan atau alat, bukan waktu. ', '公園 で 写真 を 撮ります 。', 'Di {公園:taman} memotret {写真:foto}.'),
        ('~の', 'の menyambung dua kata benda (milik). ', '私 の 友だち です 。', 'Ini {友だち:temanku}.')],
        'Waktu tertentu + に: 日曜日 に, 九時 に. Kata seperti 今日, 毎日 tidak memakai に.'))
    P.append(MQ('Isi partikel: ' + S('公園 ___|＿ 写真 を 撮ります 。').glyph(), [
        ('~で', 'Benar. Tempat berlangsungnya kegiatan (memotret) ditandai で. ', '駅 で 友だち に 会います 。'.replace('に 会います', 'を 待ちます').replace('友だち', '友だち'), 'Di {駅:stasiun} menunggu {友だち:teman}.'),
        ('~を', 'を menandai benda; 写真 sudah memakai を. ', '写真 を 撮ります 。', 'Memotret {写真:foto}.'),
        ('~が', 'が menandai subjek, bukan tempat kegiatan. ', '庭 に 犬 が います 。', 'Di {庭:halaman} ada {犬:anjing}.'),
        ('~と', 'と berarti “dan; bersama”. ', '友だち と 公園 へ 行きます 。', 'Pergi ke {公園:taman} bersama {友だち:teman}.')],
        'Tempat kegiatan → で; tempat keberadaan (あります/います) → に.'))
    P.append(MQ('Isi partikel: ' + S('明日 、 日本 ___|＿ 行きます 。').glyph(), [
        ('~へ', 'Benar. へ (dibaca “e”) menandai arah tujuan gerak. ', '毎週 駅 へ 行きます 。', '{毎週:Tiap minggu} pergi ke {駅:stasiun}.'),
        ('~を', 'を bukan penanda tujuan. ', '切符 を 買います 。', 'Membeli {切符:tiket}.'),
        ('~で', 'で menandai tempat kegiatan atau alat. ', '電車 で 行きます 。', 'Pergi naik {電車:kereta}.'),
        ('~が', 'が menandai subjek. ', '雨 が 降ります 。', '{雨:Hujan} {降ります:turun}.')],
        'Tujuan: へ atau に (行きます, 来ます, 帰ります). へ dibaca “e”.'))
    P.append(MQ('Isi partikel: ' + S('友だち ___|＿ 映画 を 見ます 。').glyph(), [
        ('~と', 'Benar. と = “bersama”: 友だち と = bersama teman. ', '母 と 料理 を 作ります 。', 'Memasak bersama {母:ibu}.'),
        ('~を', 'を menandai benda langsung; 映画 sudah memakai を. ', '映画 を 見ます 。', 'Menonton {映画:film}.'),
        ('~が', 'が menandai subjek. ', '友だち が 来ます 。', '{友だち:Teman} {来ます:datang}.'),
        ('~で', 'で menandai tempat atau alat. ', '映画館 で 映画 を 見ます 。', 'Menonton {映画:film} di {映画館:bioskop}.')],
        '“Bersama siapa” → と: 友だち と, 母 と, 先生 と.'))
    P.append(MQ('Isi partikel: ' + S('これ は 私 ___|＿ 傘 です 。').glyph(), [
        ('~の', 'Benar. A の B = B milik A: 私 の 傘 = payungku. ', '母 の 財布 です 。', 'Ini {財布:dompet} {母:ibu}.'),
        ('~を', 'を menandai benda kata kerja; 傘 です adalah kalimat deskriptif. ', '傘 を 使います 。', 'Memakai {傘:payung}.'),
        ('~に', 'に tidak menghubungkan dua benda. ', '駅 に 行きます 。', 'Pergi ke {駅:stasiun}.'),
        ('~で', 'で tidak menyatakan milik. ', '駅 で 待ちます 。', 'Menunggu di {駅:stasiun}.')],
        'A の B: pemilik + の + benda.'))
    P.append(MQ('Isi partikel: ' + S('母 は 料理 ___|＿ 上手 です 。').glyph(), [
        ('~が', 'Benar. Keterampilan atau kesukaan: benda + が + 上手 / 好き. ', '私 は 音楽 が 好き です 。', '{私:Aku} {好き:suka} {音楽:musik}.'),
        ('~を', 'を dipakai kata kerja, bukan kata sifat seperti 上手. ', '料理 を 作ります 。', 'Membuat {料理:masakan}.'),
        ('~に', 'に tidak menandai bidang keterampilan. ', '七時 に 帰ります 。', 'Pulang pada jam {七時:tujuh}.'),
        ('~で', 'で tidak menandai bidang keterampilan. ', '台所 で 料理 を 作ります 。', 'Memasak di {台所:dapur}.')],
        '〜 が 上手 / 下手 / 好き / 欲しい: benda + が.'))
    P.append(MQ('Isi partikel: ' + S('庭 に 猫 ___|＿ います 。').glyph(), [
        ('~が', 'Benar. Pola keberadaan: tempat に + benda/orang が + あります/います. ', '机 の 上 に 本 が あります 。', 'Di {上:atas} {机:meja} ada {本:buku}.'),
        ('~を', 'を bukan penanda subjek keberadaan. ', '猫 を 見ます 。', 'Melihat {猫:kucing}.'),
        ('~へ', 'へ menandai arah gerak. ', '庭 へ 行きます 。', 'Pergi ke {庭:halaman}.'),
        ('~で', 'で menandai tempat kegiatan. ', '庭 で 遊びます 。', 'Bermain di {庭:halaman}.')],
        'Tempat に + が + います (makhluk hidup) / あります (benda mati).'))
    P.append(MQ('Isi partikel: ' + S('寒い です ___|＿ 、 コート を 着ます 。').glyph(), [
        ('~から', 'Benar. 〜 から = “karena ~”: 寒い です から = karena dingin. ', '雨 です から 、 傘 を 使います 。', 'Karena {雨:hujan}, memakai {傘:payung}.'),
        ('~まで', 'まで = “sampai”. ', '駅 まで 歩きます 。', 'Berjalan sampai {駅:stasiun}.'),
        ('~より', 'より = “daripada” (perbandingan). ', '夏 は 冬 より 暑い です 。', '{夏:Musim panas} lebih {暑い:panas} daripada {冬:musim dingin}.'),
        ('~でも', 'でも = “tetapi/bahkan”; tidak diletakkan sesudah です untuk menyatakan alasan. ', 'でも 、 私 は 行きます 。', 'Tetapi, {私:aku} pergi.')],
        'Alasan: kalimat + から, lalu 、 dan kalimat hasil.'))
    P.append(MQ('Isi partikel: ' + S('この 店 は 九時 から 五時 ___|＿ です 。').glyph(), [
        ('~まで', 'Benar. 九時 から 五時 まで = dari jam sembilan sampai jam lima. ', '月曜日 から 金曜日 まで 働きます 。', 'Bekerja dari {月曜日:Senin} sampai {金曜日:Jumat}.'),
        ('~より', 'より = “daripada”. ', '冬 は 夏 より 寒い です 。', '{冬:Musim dingin} lebih {寒い:dingin} daripada {夏:musim panas}.'),
        ('~を', 'を menandai benda langsung. ', '本 を 読みます 。', 'Membaca {本:buku}.'),
        ('~と', 'と = “dan; bersama”. ', '友だち と 行きます 。', 'Pergi bersama {友だち:teman}.')],
        'から … まで = dari … sampai …, untuk waktu maupun tempat.'))
    # --- Bentuk kata
    F = []
    F.append(MQ('Pilih bentuk yang benar: ' + S('少し ここ で ___|＿ ください 。').glyph() + ' (tunggu)', [
        ('~待って', 'Benar. 待ちます → 待って; bentuk te + ください = tolong ~. ', '少し 休んで ください 。', 'Tolong {休んで:istirahat} {少し:sebentar}.'),
        ('~待ちます', 'Bentuk ます tidak langsung dipasangkan dengan ください. ', '駅 で 待ちます 。', 'Menunggu di {駅:stasiun}.'),
        ('~待つ', '待つ adalah bentuk kamus; permintaan sopan memakai bentuk te. ', '少し 待って ください 。', 'Tolong {待って:tunggu} {少し:sebentar}.'),
        ('~待った', '待った adalah bentuk lampau biasa, bukan bentuk te. ', '少し 待って ください 。', 'Tolong {待って:tunggu} {少し:sebentar}.')],
        'Tolong ~: bentuk te + ください. 待ちます → 待って, 飲みます → 飲んで, 見ます → 見て.'))
    F.append(MQ('Pilih bentuk yang benar: ' + S('昨日 は 雨 ___|＿ 。').glyph(), [
        ('~でした', 'Benar. Lampau sopan kata benda: です → でした. ', '昨日 は 日曜日 でした 。', '{昨日:Kemarin} {日曜日:hari Minggu}.'),
        ('~です', 'です = kini; tidak cocok dengan 昨日. ', '今日 は 雨 です 。', '{今日:Hari ini} {雨:hujan}.'),
        ('~でしょう', 'でしょう = “kira-kira; mungkin”, bukan lampau. ', '明日 は 雨 でしょう 。', '{明日:Besok} mungkin {雨:hujan}.'),
        ('~ましょう', 'ましょう = ajakan “ayo”, dipasang pada kata kerja. ', '駅 へ 行きましょう 。', 'Ayo pergi ke {駅:stasiun}.')],
        'Lampau sopan: 雨 でした. Negatif lampau: 雨 じゃ ありません でした.'))
    F.append(MQ('Pilih bentuk yang benar: ' + S('日本 へ ___|＿ たい です 。').glyph() + ' (ingin pergi)', [
        ('~行き', 'Benar. Keinginan: akar kata kerja (buang ます) + たい: 行きます → 行きたい. ', '日本 へ 行きたい です 。', 'Ingin pergi ke {日本:Jepang}.'),
        ('~行って', '行って adalah bentuk te; たい menempel pada akar ます. ', '駅 へ 行って ください 。', 'Tolong pergi ke {駅:stasiun}.'),
        ('~行きます', '行きます + たい tidak dipakai; ます harus dibuang dulu. ', '日本 へ 行きます 。', 'Pergi ke {日本:Jepang}.'),
        ('~行く', '行く (bentuk kamus) tidak menerima たい. ', '日本 へ 行きます 。', 'Pergi ke {日本:Jepang}.')],
        '〜たい: 行きます → 行き + たい; 食べます → 食べ + たい; 買います → 買い + たい.'))
    F.append(MQ('Pilih bentuk yang benar: ' + S('昨日 は ___|＿ です 。').glyph() + ' (panas)', [
        ('~暑かった', 'Benar. Kata sifat い lampau: buang い, tambah かった (暑い → 暑かった), lalu です. ', '昨日 は 寒かった です 。', '{昨日:Kemarin} {寒かった:dingin}.'),
        ('~暑い でした', 'Salah: 暑い でした tidak dipakai; kata sifat い berubah sendiri menjadi かった. ', '今日 は 暑い です 。', '{今日:Hari ini} {暑い:panas}.'),
        ('~暑く でした', 'Salah: 暑く dipakai untuk negatif (暑く ありません). ', '今日 は 暑く ありません 。', '{今日:Hari ini} tidak {暑く:panas}.'),
        ('~暑い だ', 'Salah: 暑い だ bukan bentuk sopan dan tidak lampau. ', '今日 は 暑い です 。', '{今日:Hari ini} {暑い:panas}.')],
        'い-adj lampau: 高い → 高かった; negatif: 高い → 高く ありません.'))
    F.append(MQ('Pilih bentuk yang benar: ' + S('この 町 は ___|＿ ありません 。').glyph() + ' (tidak bersih/indah)', [
        ('~きれい じゃ', 'Benar. Kata sifat な negatif: kata sifat + じゃ ありません. ', 'この 町 は 静か じゃ ありません 。', '{町:Kota} ini tidak {静か:tenang}.'),
        ('~きれく', 'Salah: きれい adalah kata sifat な (walau berakhiran い), jadi tidak berubah menjadi く. ', 'この 部屋 は きれい です 。', '{部屋:Kamar} ini {きれい:bersih}.'),
        ('~きれい く', 'Salah: kata sifat な tidak diberi く. ', 'この 部屋 は きれい です 。', '{部屋:Kamar} ini {きれい:bersih}.'),
        ('~きれい ない', 'Salah: ない tidak dipasang langsung pada kata sifat な di level ini. ', 'この 町 は 有名 です 。', '{町:Kota} ini {有名:terkenal}.')],
        'きれい、有名、静か、元気 = kata sifat な (walau ada yang berakhiran い).'))
    F.append(MQ('Pilih bentuk yang benar: ' + S('明日 、 いっしょ に 映画 を ___|＿ か 。').glyph() + ' (ajakan: “mau menonton?”)', [
        ('~見ません', 'Benar. 〜ませんか = “mau ~?” (ajakan sopan): 見ます → 見ません + か = 見ませんか. ', 'いっしょ に 行きませんか 。', 'Mau pergi {いっしょ:bersama}?'),
        ('~見ました', '見ました = sudah menonton (lampau); bukan ajakan. ', '昨日 映画 を 見ました 。', '{昨日:Kemarin} menonton {映画:film}.'),
        ('~見ます', '見ます + か = “apakah akan menonton?”, pertanyaan biasa bukan ajakan. ', '映画 を 見ます 。', 'Menonton {映画:film}.'),
        ('~見て', '見て = bentuk te; tidak berdiri sendiri sebelum か. ', '見て ください 。', 'Tolong {見て:lihat}.')],
        'Ajakan: 〜ませんか (mau ~?), jawaban setuju: 〜ましょう (ayo ~).'))
    # --- Susun kalimat
    R = []
    R.append(MQ('Susun kepingan menjadi kalimat yang benar: 【買います】【駅 で】【切符 を】', [
        ('~駅 で 切符 を 買います 。', 'Benar. Urutan: tempat + で, benda + を, lalu kata kerja di akhir. ', '公園 で 写真 を 撮ります 。', 'Di {公園:taman} memotret {写真:foto}.'),
        ('~切符 で 駅 を 買います 。', 'Salah: で dan を tertukar; 切符 adalah benda (を), 駅 adalah tempat (で). ', '切符 を 買います 。', 'Membeli {切符:tiket}.'),
        ('~買います 駅 で 切符 を 。', 'Salah: kata kerja harus di akhir kalimat. ', '駅 で 買います 。', 'Membeli di {駅:stasiun}.'),
        ('~駅 を 切符 で 買います 。', 'Salah: partikelnya tertukar lagi (駅 を, 切符 で). ', '駅 へ 行きます 。', 'Pergi ke {駅:stasiun}.')],
        'Urutan Jepang: tempat で → benda を → kata kerja (di akhir).'))
    R.append(MQ('Susun kepingan menjadi kalimat yang benar: 【公園 へ】【日曜日 に】【行きます】【友だち と】', [
        ('~日曜日 に 友だち と 公園 へ 行きます 。', 'Benar. Waktu, teman, tujuan, lalu kata kerja di akhir. ', '毎朝 母 と 公園 へ 行きます 。', '{毎朝:Tiap pagi} pergi ke {公園:taman} bersama {母:ibu}.'),
        ('~日曜日 に 公園 と 友だち へ 行きます 。', 'Salah: と dan へ tertukar; と harus tepat sesudah teman (友だち と), へ sesudah tujuan (公園 へ). ', '友だち と 公園 へ 行きます 。', 'Pergi ke {公園:taman} bersama {友だち:teman}.'),
        ('~行きます 日曜日 に 友だち と 公園 へ 。', 'Salah: kata kerja harus di akhir. ', '公園 へ 行きます 。', 'Pergi ke {公園:taman}.'),
        ('~公園 へ 友だち と 行きます 日曜日 に 。', 'Salah: kalimat tidak boleh berakhir dengan に; kata kerja harus di akhir. ', '友だち と 行きます 。', 'Pergi bersama {友だち:teman}.')],
        'Waktu biasanya di depan, kata kerja selalu di akhir.'))
    R.append(MQ('Susun kepingan menjadi kalimat yang benar: 【猫 が】【庭 に】【います】【白い】', [
        ('~庭 に 白い 猫 が います 。', 'Benar. Tempat に, kata sifat 白い menerangkan 猫, lalu が dan います. ', '庭 に 小さい 犬 が います 。', 'Di {庭:halaman} ada {犬:anjing} {小さい:kecil}.'),
        ('~白い 庭 に 猫 が います 。', 'Salah arti: “di halaman putih ada kucing”. 白い harus menerangkan 猫. ', '白い 猫 です 。', 'Ini {猫:kucing} {白い:putih}.'),
        ('~猫 が 庭 に 白い います 。', 'Salah: 白い terpisah dari 猫 dan います dipotong. ', '白い 猫 が います 。', 'Ada {猫:kucing} {白い:putih}.'),
        ('~います 庭 に 白い 猫 が 。', 'Salah: kata kerja harus di akhir. ', '猫 が います 。', 'Ada {猫:kucing}.')],
        'Kata sifat い selalu di depan benda yang diterangkan: 白い 猫, 小さい 傘.'))
    R.append(MQ('Susun kepingan menjadi kalimat yang benar: 【ラーメン は】【おいしい です】【あの 店 の】', [
        ('~あの 店 の ラーメン は おいしい です 。', 'Benar. あの 店 の menerangkan ラーメン; は menandai topik; kata sifat + です di akhir. ', 'この 店 の パン は 高い です 。', '{パン:Roti} {店:toko} ini {高い:mahal}.'),
        ('~ラーメン は あの 店 の おいしい です 。', 'Salah: の menggantung di depan おいしい; の harus menyambung 店 dan ラーメン. ', 'あの 店 の ラーメン です 。', 'Ini {ラーメン:ramen} {店:toko} itu.'),
        ('~おいしい です あの 店 の ラーメン は 。', 'Salah: です harus di akhir kalimat. ', 'おいしい です 。', '{おいしい:Enak}.'),
        ('~あの ラーメン は 店 の おいしい です 。', 'Salah: あの harus tepat di depan 店, bukan ラーメン. ', 'あの 店 は 高い です 。', 'Toko itu {高い:mahal}.')],
        'A の B は 〜 です: B milik/asal A, bentuk kalimat deskriptif.'))
    # --- Kalimat benar
    K = []
    K.append(MQ('Pilih kalimat yang benar:', [
        ('~私 は 昨日 映画 を 見ました 。', 'Benar. Lampau sopan kata kerja: 見ます → 見ました, cocok dengan 昨日. ', '昨日 友だち に 会いました 。'.replace('友だち に 会いました', '公園 へ 行きました'), '{昨日:Kemarin} pergi ke {公園:taman}.'),
        ('~私 は 昨日 映画 を 見ます 。', 'Salah: 見ます = kini/akan datang, tidak cocok dengan 昨日. ', '明日 映画 を 見ます 。', '{明日:Besok} menonton {映画:film}.'),
        ('~私 は 昨日 映画 が 見ました 。', 'Salah: benda langsung kata kerja memakai を, bukan が. ', '映画 を 見ました 。', 'Menonton {映画:film}.'),
        ('~私 は 昨日 映画 に 見ました 。', 'Salah: に bukan penanda benda langsung. ', '七時 に 帰ります 。', 'Pulang pada jam {七時:tujuh}.')],
        '見ます (kini) → 見ました (lampau); benda: を.'))
    K.append(MQ('Pilih kalimat yang benar:', [
        ('~机 の 上 に 本 が あります 。', 'Benar. Benda mati → あります; tempat + に. ', '庭 に 猫 が います 。', 'Di {庭:halaman} ada {猫:kucing}.'),
        ('~机 の 上 に 本 が います 。', 'Salah: います hanya untuk orang atau hewan. ', '庭 に 猫 が います 。', 'Di {庭:halaman} ada {猫:kucing}.'),
        ('~机 の 上 で 本 が あります 。', 'Salah: keberadaan memakai に, bukan で. ', '机 の 上 で 本 を 読みます 。', 'Membaca {本:buku} di atas {机:meja}.'),
        ('~机 の 上 を 本 が あります 。', 'Salah: を tidak dipakai untuk tempat keberadaan. ', '机 の 上 に 本 が あります 。', 'Di {上:atas} {机:meja} ada {本:buku}.')],
        'あります (benda) / います (orang, hewan); tempat に.'))
    K.append(MQ('Pilih kalimat untuk mengajak teman pergi:', [
        ('~いっしょ に 駅 へ 行きましょう 。', 'Benar. 〜ましょう = “ayo ~”. ', 'いっしょ に 映画 を 見ましょう 。', 'Ayo menonton {映画:film} {いっしょ:bersama}.'),
        ('~いっしょ に 駅 へ 行きました 。', 'Salah: 行きました = lampau (sudah pergi). ', '昨日 駅 へ 行きました 。', '{昨日:Kemarin} pergi ke {駅:stasiun}.'),
        ('~いっしょ に 駅 へ 行きません 。', 'Salah: 行きません = tidak pergi. ', '私 は 駅 へ 行きません 。', '{私:Aku} tidak pergi ke {駅:stasiun}.'),
        ('~いっしょ に 駅 へ 行って 。', 'Salah: bentuk te berdiri sendiri tidak dipakai di level ini untuk mengajak.', '少し 待って ください 。', 'Tolong {待って:tunggu} {少し:sebentar}.')],
        'Ajakan: 〜ましょう (ayo) atau 〜ませんか (mau?).'))
    K.append(MQ('Pilih kalimat yang benar untuk memesan dua kopi:', [
        ('~コーヒー を ふたつ ください 。', 'Benar. Jumlah benda (umum) memakai ひとつ, ふたつ, みっつ; pola: benda + を + jumlah + ください. ', 'ケーキ を ひとつ ください 。', 'Tolong {ケーキ:kue} {ひとつ:satu}.'),
        ('~コーヒー を ふたり ください 。', 'Salah: ふたり = “dua orang”, bukan untuk benda. ', '友だち が ふたり います 。', 'Ada {ふたり:dua orang} {友だち:teman}.'),
        ('~コーヒー の ふたつ ください 。', 'Salah: の menyambung benda dengan benda, bukan penanda benda pesanan; pakai を. ', '私 の コーヒー です 。', 'Ini {コーヒー:kopi} {私:ku}.'),
        ('~コーヒー に ふたつ ください 。', 'Salah: に bukan penanda benda yang diminta; pakai を. ', '七時 に 帰ります 。', 'Pulang pada jam {七時:tujuh}.')],
        'Memesan: benda を jumlah ください. Jumlah: ひとつ, ふたつ, みっつ.'))
    mc1 = dict(t='mcq', title='Partikel (10 soal)', instr='Pilih partikel yang tepat untuk mengisi kosong.', qs=P)
    mc2 = dict(t='mcq', title='Bentuk kata (6 soal)', instr='Pilih bentuk kata yang benar.', qs=F)
    mc3 = dict(t='mcq', title='Susun kalimat (4 soal)', instr='Pilih urutan kepingan yang membentuk kalimat benar.', qs=R)
    mc4 = dict(t='mcq', title='Pilih kalimat yang benar (4 soal)', instr='Pilih kalimat yang benar secara tata bahasa.', qs=K)
    fills = []

    def fl(dsl, hint, ans, show, e, tip=None):
        d = dict(q=S(dsl).glyph(), ans=ans, show=show, e=e, hint=hint)
        if tip: d['tip'] = tip
        fills.append(d)
    fl('私 は 朝 ご飯 ___|＿ 食べます 。', 'partikel benda langsung; hiragana atau romaji', ['を', 'o', 'wo'], 'を (o)', 'Benda yang dimakan ditandai を. ' + ex('パン を 食べます 。', 'Makan {パン:roti}.'), 'を dibaca “o”.')
    fl('明日 ___|＿ 天気 は いい です 。', 'partikel milik; hiragana atau romaji', ['の', 'no'], 'の (no)', '明日 の 天気 = cuaca besok (の menyambung dua kata benda). ' + ex('私 の 傘 です 。', 'Ini {傘:payung} {私:ku}.'))
    fl('昨日 は 雨 ___|＿ 。', 'bentuk lampau sopan; hiragana atau romaji', ['でした', 'deshita'], 'でした (deshita)', 'Lampau sopan kata benda: です → でした. ' + ex('昨日 は 日曜日 でした 。', '{昨日:Kemarin} {日曜日:hari Minggu}.'))
    fl('少し 休ん ___|＿ ください 。', 'bentuk te (sambungan); hiragana atau romaji', ['で', 'de'], 'で (de)', '休みます → 休んで; bentuk te + ください. ' + ex('少し 休んで ください 。', 'Tolong {休んで:istirahat} {少し:sebentar}.'))
    fill = dict(t='fill', title='Isian: tata bahasa (4 soal)', instr='Ketik hiragana atau romaji, lalu Periksa.', qs=fills)
    return [mc1, mc2, mc3, mc4, fill]
