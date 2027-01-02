"""Try-out 2 (JLPT N4), bagian 文字・語彙: 問題1 読み方 (6), 問題2 表記 (5), 問題3 文脈規定 (9), 問題4 言い換え (5), 問題5 用法 (5) = 30 soal. Soal orisinal."""
from jt4_lib import *

P1 = 'Pilih cara baca kata yang bergaris bawah (furigana dan romaji kata itu sengaja disembunyikan).<br>'
P2 = 'Pilih penulisan yang benar untuk kata hiragana bergaris bawah.<br>'


def und(dsl, target):
    """kalimat dengan kata target digarisbawahi dan tanpa bacaan"""
    return gs(dsl, target)


def yomi():
    qs = []
    qs.append(mq(P1 + und('私 は 毎朝 六時 に 起きます 。', '毎朝'), G('まいあさ', 'まいちょう', 'めいあさ', 'まいあし'), 0,
        ['Benar. 毎朝 dibaca まいあさ (mainichi no asa): 毎 = まい, 朝 = あさ. ' + ex('毎朝 六時 に 起きます 。', '{毎朝:Setiap pagi} bangun jam {六時:enam}.'),
         'まいちょう memakai bacaan on ちょう dari 朝 (seperti di 朝食 “sarapan”). Dalam 毎朝 yang dibaca adalah あさ.',
         '毎 dibaca まい, bukan めい. ' + ex('毎日 学校 へ 行きます 。', '{毎日:Setiap hari} pergi ke {学校:sekolah}.'),
         'あし adalah 足 (kaki); kata “pagi” adalah あさ.'],
        'Pola 毎 + waktu dibaca まい: 毎朝 まいあさ, 毎晩 まいばん, 毎週 まいしゅう.'))
    qs.append(mq(P1 + und('冷たい 飲み物 が 欲しい です 。', '飲み物'), G('のみもの', 'のみぶつ', 'いんみもの', 'のみもつ'), 0,
        ['Benar. 飲み物 = のみもの (飲む “minum” + 物 “benda”): kata benda dari kata kerja + もの. ' + ex('冷たい 飲み物 を ください 。', 'Tolong {飲み物:minuman} {冷たい:dingin}.'),
         '物 di sini dibaca もの (kun), bukan ぶつ. ぶつ ada di kata on-yomi seperti 荷物 (にもつ) atau 動物 (どうぶつ) lain, bukan pasangan 飲み.',
         'Bagian 飲 dibaca の (み) karena okurigana み; いん hanya untuk kata on-yomi seperti 飲料.',
         'もつ adalah bacaan on dari 物 di kata lain (荷物 にもつ); pada 飲み物 bacaannya もの.'],
        'Kata kerja bentuk masu tanpa ます + 物: 飲み物, 食べ物, 買い物, 乗り物 semuanya dibaca もの.'))
    qs.append(mq(P1 + und('来月 、 家族 と 旅行 に 行きます 。', '旅行'), G('りょこう', 'りょうこう', 'ろこう', 'りょこ'), 0,
        ['Benar. 旅行 = りょこう (りょ pendek + こう): perjalanan wisata. ' + ex('家族 と 旅行 に 行きます 。', 'Pergi {旅行:berwisata} bersama {家族:keluarga}.'),
         'りょうこう memanjangkan りょ; yang benar りょ pendek (りょこう).',
         'ろこう kehilangan bunyi ょ; りょ harus satu ketukan dengan ょ kecil.',
         'りょこ hilang う di akhir: 行 dibaca こう (dua ketukan).'],
        '旅行 ryokou: りょ (1 ketukan) + こう (2 ketukan) = りょ・こ・う.'))
    qs.append(mq(P1 + und('体 の ため に 、 毎日 運動 を して います 。', '運動'), G('うんどう', 'うんとう', 'ぶんどう', 'うんどお'), 0,
        ['Benar. 運動 = うんどう (un + dou): olahraga. ' + ex('毎日 運動 を して います 。', '{毎日:Setiap hari} aku {運動:berolahraga}.'),
         '動 dibaca どう (bersuara), bukan とう. ' + ex('動物 園 へ 行きます 。', 'Pergi ke kebun binatang.') if False else '動 dibaca どう (bersuara) di sini, bukan とう.',
         '運 dibaca うん, bukan ぶん.',
         'Akhiran panjang dibaca どう (dengan う), bukan どお.'],
        '運 un + 動 dou: 運転 うんてん, 運動 うんどう. Dua-duanya diawali うん.'))
    qs.append(mq(P1 + und('父 は 病気 で 会社 を 休みました 。', '病気'), G('びょうき', 'びょいき', 'ひょうき', 'びょうぎ'), 0,
        ['Benar. 病気 = びょうき (byou + ki): sakit. ' + ex('父 は 病気 です 。', '{父:Ayahku} {病気:sakit}.'),
         'びょいき kehilangan う: 病 dibaca びょう (dua ketukan di belakang びょ).',
         'ひょうき memakai ひ tak bersuara; 病 dibaca びょう (bersuara).',
         '気 dibaca き di sini, bukan ぎ.'],
        '病院 びょういん, 病気 びょうき: 病 selalu びょう.'))
    qs.append(mq(P1 + und('隣 の 人 は とても 親切 です 。', '親切'), G('しんせつ', 'しんぜつ', 'しんせい', 'しんせっ'), 0,
        ['Benar. 親切 = しんせつ (shinsetsu): ramah, baik hati. ' + ex('隣 の 人 は 親切 です 。', '{隣:Tetangga} {人:orang}nya {親切:ramah}.'),
         '切 dibaca せつ tanpa suara; ぜつ salah.',
         'せい adalah bunyi lain (mis. 先生); 切 dibaca せつ.',
         'せっ (dengan っ) ada di kata lain seperti 切手 (きって dibaca lain); 親切 tidak memakai っ.'],
        '親切 しんせつ: kata ini sering muncul dengan な: 親切な 人 (orang yang ramah).'))
    return dict(t='mcq', title='問題1 読み方: cara baca kanji (6 soal)', instr='Pilih cara baca yang benar. Pembahasan muncul setelah menjawab.', qs=qs)


def hyouki():
    qs = []
    qs.append(mq(P2 + und('きのう 、 友だち と えいが を 見ました 。', 'えいが'), [raw('映画'), raw('英画'), raw('映書'), raw('英書')], 0,
        ['Benar. 映画 = えいが (film): 映 “memantulkan gambar” + 画 “gambar”. ' + ex('映画 を 見ました 。', 'Menonton {映画:film}.'),
         '英 berarti “Inggris”/unggul; kata film memakai 映, bukan 英. ' + ex('英語 を 勉強 します 。', 'Belajar {英語:bahasa Inggris}.'),
         '書 = menulis; pasangan 映 + 書 bukan kata.',
         '英書 bukan kata “film”; 英 dan 書 dipakai di 英語 dan 辞書.'],
        '映画館 (えいがかん) = bioskop; ingat 映 (pantulan) + 画 (gambar).'))
    qs.append(mq(P2 + und('わたし の しごと は 朝 九時 に はじまります 。', 'しごと'), [raw('仕事'), raw('仕書'), raw('士事'), raw('仕車')], 0,
        ['Benar. 仕事 = しごと (pekerjaan). ' + ex('仕事 は 九時 に はじまります 。', '{仕事:Pekerjaan} mulai jam {九時:sembilan}.'),
         '仕書 bukan kata; 書 = menulis.', '士事 salah karena 士 (samurai, ahli) bukan 仕 (melayani).', '車 = mobil; 仕車 bukan kata.'],
        '仕事 = 仕 (melayani) + 事 (urusan). 事 juga ada di 用事 dan 食事.'))
    qs.append(mq(P2 + und('この きょうしつ に は 学生 が 二十人 います 。', 'きょうしつ'), [raw('教室'), raw('教宝'), raw('孝室'), raw('教堂')], 0,
        ['Benar. 教室 = きょうしつ (ruang kelas): 教 (mengajar) + 室 (ruangan). ' + ex('教室 に 学生 が います 。', 'Di {教室:kelas} ada {学生:mahasiswa}.'),
         '宝 = harta; 教宝 bukan kata.', '孝 mirip 教 tetapi bukan; gunakan 教 (ada 攵).',
         '堂 dipakai di 食堂 (しょくどう, kantin); 教堂 bukan kata ruang kelas.'],
        '室 = ruangan: 教室 (kelas), 部屋 lain; ingat 教 = mengajar.'))
    qs.append(mq(P2 + und('あした は おんがく の テスト が あります 。', 'おんがく'), [raw('音楽'), raw('音薬'), raw('意楽'), raw('音学')], 0,
        ['Benar. 音楽 = おんがく (musik): 音 (bunyi) + 楽 (menyenangkan). ' + ex('音楽 を 聞きます 。', 'Mendengarkan {音楽:musik}.'),
         '薬 (くすり, obat) mirip 楽 tetapi memiliki 艹 di atas.', '意 (makna) bukan 音 (bunyi).',
         '学 = belajar; 音学 bukan kata, dan 学 bukan 楽.'],
        '楽 (raku/gaku) dan 薬 (kusuri) mirip: 薬 punya 艹 di atasnya.'))
    qs.append(mq(P2 + und('わたし は えいご の せんせい に なりたい です 。', 'えいご'), [raw('英語'), raw('英話'), raw('央語'), raw('英吾')], 0,
        ['Benar. 英語 = えいご (bahasa Inggris). ' + ex('英語 を 話します 。', 'Berbicara {英語:bahasa Inggris}.'),
         '話 = berbicara; 英話 bukan nama bahasa. 語 (bahasa) yang dipakai.', '央 (tengah) bukan 英.', '吾 ada di 英吾 tetapi 語 yang benar.'],
        '言葉 “bahasa”: 日本語, 英語, 中国語 semuanya berakhir 語.'))
    return dict(t='mcq', title='問題2 表記: penulisan kanji (5 soal)', instr='Pilih penulisan kanji yang benar.', qs=qs)


def bunmyaku():
    qs = []
    Q = 'Pilih kata yang paling tepat untuk mengisi ＿ .<br>'
    def q(dsl): return Q + S(dsl).glyph()
    qs.append(mq(q('今日 は 風 が ___|＿ 、 寒い です 。'), G('強くて', '多くて', '重くて', '古くて'), 0,
        ['Benar. 強くて (つよくて): angin kencang. Kata sifat い + くて menyambung dua keadaan. ' + ex('風 が 強くて 、 寒い です 。', '{風:Angin} {強くて:kencang} dan {寒い:dingin}.'),
         '多い dipakai untuk jumlah (banyak), bukan kekuatan angin. ' + ex('今日 は 人 が 多い です 。', '{今日:Hari ini} {人:orang} {多い:banyak}.'),
         '重い = berat (benda). ' + ex('荷物 が 重い です 。', '{荷物:Barang} {重い:berat}.'),
         '古い = tua/lama (benda, bukan angin). ' + ex('古い 本 を 読みます 。', 'Membaca {本:buku} {古い:tua}.')],
        'Kekuatan angin/hujan memakai 強い (kuat) atau ひどい.'))
    qs.append(mq(q('友だち が 来る まで 、 駅 で ___|＿ います 。'), G('待って', '送って', '集めて', '急いで'), 0,
        ['Benar. 待って います = sedang menunggu. ' + ex('駅 で 友だち を 待って います 。', 'Menunggu {友だち:teman} di {駅:stasiun}.'),
         '送る = mengantar/mengirim; temannya belum datang, jadi bukan “mengantar”. ' + ex('友だち を 駅 まで 送ります 。', 'Mengantar {友だち:teman} sampai {駅:stasiun}.'),
         '集める = mengumpulkan (benda/orang banyak). ' + ex('友だち を 集めます 。', 'Mengumpulkan {友だち:teman-teman}.'),
         '急ぐ = terburu-buru; tidak cocok dengan まで (sampai) menunggu.'],
        'まで + 来る/終わる: menunggu (待つ) adalah kata kerja yang berpasangan dengan “sampai”.'))
    qs.append(mq(q('あの レストラン は とても ___|＿ で 、 いつも 人 が たくさん います 。'), G('有名', '便利', '丈夫', '大切'), 0,
        ['Benar. 有名 (ゆうめい) = terkenal. ' + ex('この 店 は 有名 です 。', '{店:Toko} ini {有名:terkenal}.'),
         '便利 = praktis. ' + ex('駅 の 近く は 便利 です 。', '{駅:Stasiun} {近く:dekat} itu {便利:praktis}.'),
         '丈夫 = kuat/awet (benda). ' + ex('この 靴 は 丈夫 です 。', '{靴:Sepatu} ini {丈夫:awet}.'),
         '大切 = penting/berharga. ' + ex('家族 は 大切 です 。', '{家族:Keluarga} itu {大切:penting}.')],
        'Tempat yang ramai dikunjungi: 有名 (terkenal) atau 人気 (populer).'))
    qs.append(mq(q('友だち が 来る ので 、 ごはん の ___|＿ を して います 。'), G('用意', '意見', '用事', '運動'), 0,
        ['Benar. 用意 (ようい) = persiapan. ごはん の 用意 = menyiapkan makanan. ' + ex('ごはん の 用意 を します 。', 'Menyiapkan {ごはん:makanan}.'),
         '意見 = pendapat. ' + ex('先生 に 意見 を 聞きます 。', 'Menanyakan {意見:pendapat} ke {先生:guru}.'),
         '用事 (ようじ) = urusan; kata ini mirip 用意 tetapi maknanya “ada keperluan”. ' + ex('明日 は 用事 が あります 。', '{明日:Besok} ada {用事:urusan}.'),
         '運動 = olahraga; tidak berpasangan dengan ごはん.'],
        '用意 (persiapan) vs 用事 (urusan): mirip bunyinya, lain artinya.'))
    qs.append(mq(q('重い 荷物 を 二階 まで ___|＿ 。'), G('運びました', '習いました', '着きました', '起きました'), 0,
        ['Benar. 運びます = membawa/mengangkut benda. ' + ex('荷物 を 運びます 。', 'Mengangkut {荷物:barang}.'),
         '習う = belajar (keterampilan). ' + ex('ピアノ を 習います 。', 'Belajar {ピアノ:piano}.'),
         '着く = tiba; kata kerja tak berobjek を. ' + ex('駅 に 着きました 。', 'Tiba di {駅:stasiun}.'),
         '起きる = bangun. ' + ex('六時 に 起きます 。', 'Bangun jam {六時:enam}.')],
        'Benda berpindah tempat karena dibawa orang: 運ぶ (transitif) dengan を.'))
    qs.append(mq(q('明日 は 朝 早い ので 、 今晩 は 早く ___|＿ 。'), G('寝ます', '起きます', '出ます', '貸します'), 0,
        ['Benar. 寝ます = tidur. ' + ex('今晩 は 早く 寝ます 。', '{今晩:Malam ini} tidur {早く:awal}.'),
         '起きる = bangun; urutannya bangun di pagi hari, bukan sekarang. ' + ex('朝 六時 に 起きます 。', 'Bangun jam {六時:enam} pagi.'),
         '出る = keluar. ' + ex('七時 に 家 を 出ます 。', 'Keluar {家:rumah} jam tujuh.'),
         '貸す = meminjamkan. ' + ex('友だち に 本 を 貸します 。', 'Meminjamkan {本:buku} ke {友だち:teman}.')],
        '明日 早い → 今晩 早く 寝る: hubungan sebab-akibat yang wajar.'))
    qs.append(mq(q('テニス が ___|＿ で 、 いつも 負けます 。'), G('下手', '親切', '特別', '大事'), 0,
        ['Benar. 下手 (へた) = kurang pandai. ' + ex('私 は 歌 が 下手 です 。', '{私:Aku} {歌:menyanyi} {下手:kurang pandai}.'),
         '親切 = ramah; bukan kemampuan. ' + ex('店員 は 親切 です 。', '{店員:Pelayan} {親切:ramah}.'),
         '特別 = istimewa. ' + ex('今日 は 特別 な 日 です 。', '{今日:Hari ini} hari {特別:istimewa}.'),
         '大事 = penting. ' + ex('健康 は 大事 です 。', '{健康:Kesehatan} {大事:penting}.')],
        '下手 へた ↔ 上手 じょうず. Kalah terus biasanya karena 下手.'))
    qs.append(mq(q('この ボタン を おす と 、 ドア が ___|＿ 。'), G('開きます', '止まります', '終わります', '送ります'), 0,
        ['Benar. 開く (あく) = terbuka (tak berobjek). ' + ex('ドア が 開きます 。', '{ドア:Pintu} terbuka.'),
         '止まる = berhenti. ' + ex('電車 が 止まります 。', '{電車:Kereta} berhenti.'),
         '終わる = selesai. ' + ex('授業 が 終わります 。', '{授業:Pelajaran} selesai.'),
         '送る = mengirim/mengantar. ' + ex('手紙 を 送ります 。', 'Mengirim {手紙:surat}.')],
        'ドア が 開く (pintu terbuka sendiri) ↔ ドア を 開ける (membuka pintu).'))
    qs.append(mq(q('雨 が ___|＿ から 、 出かけました 。'), G('止んで', '始まって', '遅れて', '増えて'), 0,
        ['Benar. 止む (やむ) = berhenti (hujan/angin). 止んで から = setelah hujan berhenti. ' + ex('雨 が 止んで から 出かけます 。', 'Keluar setelah {雨:hujan} {止んで:berhenti}.'),
         '始まる = mulai; hujan mulai justru membuat orang tidak keluar. ' + ex('授業 が 始まります 。', '{授業:Pelajaran} dimulai.'),
         '遅れる = terlambat. ' + ex('電車 が 遅れます 。', '{電車:Kereta} terlambat.'),
         '増える = bertambah. ' + ex('人 が 増えます 。', '{人:Orang} bertambah.')],
        '雨 が 止む (hujan reda) ≠ 雨 が 止まる? Untuk hujan, kata umum adalah 止む.'))
    return dict(t='mcq', title='問題3 文脈規定: kata yang sesuai konteks (9 soal)', instr='Pilih kata terbaik untuk mengisi ＿ .', qs=qs)


def iikae():
    qs = []
    Q = 'Pilih kalimat yang artinya paling dekat dengan kalimat di atas.<br>'
    def q(dsl): return Q + S(dsl).glyph()
    qs.append(mq(q('これ は 大事 な 本 です 。'), G('これ は 大切 な 本 です 。', 'これ は 古い 本 です 。', 'これ は 安い 本 です 。', 'これ は 新しい 本 です 。'), 0,
        ['Benar. 大事 dan 大切 sama-sama “penting/berharga”. ' + ex('家族 は 大切 です 。', '{家族:Keluarga} {大切:penting}.'),
         '古い = tua/lama; tidak sama dengan penting. ' + ex('古い 本 を 読みます 。', 'Membaca {本:buku} {古い:lama}.'),
         '安い = murah; bisa saja buku penting itu mahal. ' + ex('この 本 は 安い です 。', '{本:Buku} ini {安い:murah}.'),
         '新しい = baru; tidak berkaitan dengan nilai penting.'],
        '大事 = 大切 (penting/berharga). Pasangan sinonim sering keluar di N4.'))
    qs.append(mq(q('もうすぐ 電車 が 出発 します 。'), G('もうすぐ 電車 が 出ます 。', 'もうすぐ 電車 が 着きます 。', 'もうすぐ 電車 が 止まります 。', 'もう 電車 は 出ました 。'), 0,
        ['Benar. 出発 する = berangkat; 電車 が 出ます sama maknanya. ' + ex('電車 が 出ます 。', '{電車:Kereta} berangkat.'),
         '着く = tiba; berlawanan dengan berangkat. ' + ex('電車 が 駅 に 着きます 。', '{電車:Kereta} tiba di {駅:stasiun}.'),
         '止まる = berhenti; berbeda dari berangkat.',
         'もう …ました = sudah; kalimat asli berkata “sebentar lagi”, bukan sudah.'],
        '出発 = berangkat (lawan 到着 tiba).'))
    qs.append(mq(q('田中 さん は 急いで 帰りました 。'), G('田中 さん は 早く 帰りました 。', '田中 さん は ゆっくり 帰りました 。', '田中 さん は 帰りません でした 。', '田中 さん は 一人 で 帰りました 。'), 0,
        ['Benar. 急いで = dengan terburu-buru, mirip 早く (cepat). ' + ex('急いで 帰ります 。', 'Pulang {急いで:terburu-buru}.'),
         'ゆっくり = perlahan; kebalikannya. ' + ex('ゆっくり 歩きます 。', 'Berjalan {ゆっくり:pelan-pelan}.'),
         '帰りません でした = tidak pulang; kalimat asli bilang ia pulang.',
         '一人 で = sendirian; tidak disebut dalam kalimat asli.'],
        '急ぐ (bergegas) ↔ ゆっくり (pelan).'))
    qs.append(mq(q('駅 の 近く に 食堂 が あります 。'), G('駅 の 近く に レストラン が あります 。', '駅 の 近く に 銀行 が あります 。', '駅 の 近く に 学校 が あります 。', '駅 の 近く に 公園 が あります 。'), 0,
        ['Benar. 食堂 (しょくどう) = kedai/kantin tempat makan, dekat artinya dengan レストラン. ' + ex('レストラン で 食事 を します 。', 'Makan di {レストラン:restoran}.'),
         '銀行 = bank, bukan tempat makan. ' + ex('銀行 で お金 を 出します 。', 'Mengambil {お金:uang} di {銀行:bank}.'),
         '学校 = sekolah. ' + ex('学校 へ 行きます 。', 'Pergi ke {学校:sekolah}.'),
         '公園 = taman. ' + ex('公園 で 休みます 。', 'Beristirahat di {公園:taman}.')],
        '食堂 = tempat makan sederhana; kadang ada di kampus atau perusahaan.'))
    qs.append(mq(q('この 問題 は 簡単 です 。'), G('この 問題 は やさしい です 。', 'この 問題 は 難しい です 。', 'この 問題 は 長い です 。', 'この 問題 は 多い です 。'), 0,
        ['Benar. 簡単 = mudah/sederhana; やさしい (易しい) = mudah. ' + ex('この 問題 は やさしい です 。', '{問題:Soal} ini {やさしい:mudah}.'),
         '難しい (むずかしい) = sulit, kebalikannya. ' + ex('日本語 は 難しい です 。', '{日本語:Bahasa Jepang} {難しい:sulit}.'),
         '長い = panjang; soal mudah tidak harus panjang.',
         '多い = banyak; bukan kemudahan.'],
        '簡単 = やさしい (mudah); lawan: 難しい.'))
    return dict(t='mcq', title='問題4 言い換え: kalimat yang berarti sama (5 soal)', instr='Pilih kalimat dengan arti paling dekat.', qs=qs)


def youhou():
    qs = []
    Q = 'Pilih kalimat yang memakai kata di atas dengan benar.<br>'
    qs.append(mq(Q + '<b>' + one('急に') + '</b> (tiba-tiba)', G('さっき まで 晴れて いた のに 、 急に 雨 が ふりだしました 。', 'この 道 を 急に 行く と 駅 です 。', '明日 は 急に 朝 六時 に 起きる 予定 です 。', '私 は 急に 毎日 運動 を して います 。'), 0,
        ['Benar. 急に = tiba-tiba, untuk perubahan yang tidak diduga. ' + ex('急に 雨 が ふりだしました 。', '{雨:Hujan} {急に:tiba-tiba} mulai turun.'),
         'Untuk “lurus” dipakai まっすぐ, bukan 急に.', '急に untuk kejadian mendadak; “rencana besok” tidak cocok dengan 予定.',
         '急に dengan 毎日 (kebiasaan) janggal: kebiasaan tidak terjadi tiba-tiba.'],
        '急に + perubahan mendadak: 急に 寒く なりました (tiba-tiba jadi dingin).'))
    qs.append(mq(Q + '<b>' + one('特に') + '</b> (terutama)', G('私 は 果物 が 好き です 。 特に りんご が 好き です 。', '特に 駅 へ 行って 切符 を 買いました 。', '昨日 は 特に 学校 へ 行きました 。', '特に ありがとう ございました 。 さようなら 。'), 0,
        ['Benar. 特に = terutama; menyorot satu hal dari kelompok (buah → apel). ' + ex('特に りんご が 好き です 。', '{特に:Terutama} aku suka {りんご:apel}.'),
         '特に bukan sekadar “lalu”; kalimat ini berupa urutan tindakan biasa, tidak menyorot satu hal.',
         'Kalimat tentang pergi ke sekolah tidak menyorot yang khusus dari kelompok.', 'Ucapan terima kasih tidak memakai 特に.'],
        '特に = terutama/khususnya; sering sesudah kalimat umum.'))
    qs.append(mq(Q + '<b>' + one('運転') + '</b> (mengemudi)', G('父 は 毎日 車 を 運転 して 会社 へ 行きます 。', '私 は 毎日 朝ごはん を 運転 します 。', '運転 を して 本 を 読みます 。', '雨 が 運転 して います 。'), 0,
        ['Benar. 運転 する = mengemudi (kendaraan). ' + ex('車 を 運転 します 。', 'Mengemudi {車:mobil}.'),
         '運転 hanya untuk kendaraan, bukan makan pagi.', '“Mengemudi sambil membaca” tidak wajar dan berbahaya.', '運転 untuk hujan tidak berlaku.'],
        '運転 = kendarai; 運転手 = pengemudi.'))
    qs.append(mq(Q + '<b>' + one('親切') + '</b> (ramah)', G('隣 の 人 は 親切 で 、 荷物 を 持って くれました 。', '私 の 部屋 は 親切 です 。', 'この 問題 は 親切 です 。', '今日 の 天気 は 親切 です 。'), 0,
        ['Benar. 親切 dipakai untuk orang yang ramah/baik hati. ' + ex('隣 の 人 は 親切 です 。', '{隣:Tetangga} {人:orang}nya {親切:ramah}.'),
         '親切 untuk orang, bukan ruangan.', '親切 bukan sifat soal.', '親切 tidak dipakai untuk cuaca.'],
        '親切 = perilaku ramah seseorang.'))
    qs.append(mq(Q + '<b>' + one('見つかる') + '</b> (ditemukan)', G('なくした 財布 が 見つかりました 。', '財布 を 見つかりました 。', '友だち を 見つかって 行きます 。', '家 を 見つかって 休みます 。'), 0,
        ['Benar. 見つかる = ditemukan (intransitif): 財布 が 見つかりました. ' + ex('かぎ が 見つかりました 。', '{かぎ:Kuncinya} ditemukan.'),
         '見つかる tidak memakai を; bentuk transitifnya 見つける (財布 を 見つけました).', '見つかる tidak berobjek を 友だち; yang benar 友だち を 見つける.', '見つかる tidak berobjek を 家.'],
        '見つかる (ditemukan, が) vs 見つける (menemukan, を).'))
    return dict(t='mcq', title='問題5 用法: pemakaian kata (5 soal)', instr='Pilih kalimat yang memakai kata target dengan benar.', qs=qs)


def blocks():
    return [yomi(), hyouki(), bunmyaku(), iikae(), youhou()]
