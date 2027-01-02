"""Try-out 2 (JLPT N4), bagian 文法: 問題1 pilih pola (15), 問題2 susun kalimat ★ (5), 問題3 tata bahasa teks (5) = 25 soal. Soal orisinal."""
from jt4_lib import *

Q1 = 'Pilih jawaban yang paling tepat untuk mengisi ＿ .<br>'


def bunpou1():
    qs = []
    def q(dsl): return Q1 + S(dsl).glyph()
    qs.append(mq(q('私 は 日本語 で 手紙 が ___|＿ 。'), G('書けます', '書きます', '書かれます', '書かせます'), 0,
        ['Benar. 書ける = bentuk potensial (bisa menulis); objek yang bisa dilakukan ditandai が. ' + ex('日本語 で 手紙 が 書けます 。', 'Bisa menulis {手紙:surat} dalam {日本語:bahasa Jepang}.'),
         '書きます = menulis (biasa), tidak menyatakan “bisa”. ' + ex('手紙 を 書きます 。', 'Menulis {手紙:surat}.'),
         '書かれます = pasif (ditulis) atau hormat; bukan “bisa”. ' + ex('この 手紙 は 母 に 書かれました 。', '{手紙:Surat} ini ditulis oleh ibu.'),
         '書かせます = kausatif (menyuruh menulis). ' + ex('先生 は 学生 に 作文 を 書かせます 。', '{先生:Guru} menyuruh {学生:murid} menulis {作文:karangan}.')],
        'Kata kerja grup 1: ~u → ~eru: 書く → 書ける, 読む → 読める, 飲む → 飲める.'))
    qs.append(mq(q('私 は 弟 に ケーキ を ___|＿ しまいました 。'), G('食べられて', '食べさせて', '食べて', '食べたくて'), 0,
        ['Benar. 食べられて しまいました = kuenya dimakan (oleh adik) dan aku kesal: pasif “gangguan” + しまう. ' + ex('弟 に ケーキ を 食べられました 。', '{ケーキ:Kuenya} dimakan {弟:adikku}.'),
         '食べさせて = menyuruh/membiarkan adik makan; pelaku kalimat jadi aku. ' + ex('弟 に ケーキ を 食べさせました 。', 'Aku membiarkan {弟:adik} makan {ケーキ:kue}.'),
         '食べて しまいました = aku sendiri yang makan sampai habis; bukan adik yang makan.',
         '食べたくて = ingin makan; tidak bergabung dengan しまいました.'],
        'Pasif dengan に: 人 に 〜 られる (dirugikan oleh tindakan orang lain).'))
    qs.append(mq(q('先生 は 学生 に 毎日 日記 を ___|＿ 。'), G('書かせます', '書かれます', '書けます', '書きます'), 0,
        ['Benar. 書かせる = kausatif: guru menyuruh murid menulis. ' + ex('先生 は 学生 に 日記 を 書かせます 。', '{先生:Guru} menyuruh {学生:murid} menulis {日記:buku harian}.'),
         '書かれる = pasif/hormat; bukan menyuruh. ' + ex('日記 が 書かれました 。', '{日記:Buku harian} ditulis.'),
         '書ける = bisa menulis; tidak ada makna menyuruh. ' + ex('日本語 が 書けます 。', 'Bisa menulis {日本語:bahasa Jepang}.'),
         '書きます = menulis (pelakunya guru sendiri). ' + ex('日記 を 書きます 。', 'Menulis {日記:buku harian}.')],
        'Kausatif: ~ない + せる (書かせる, 食べさせる). Pelaku yang disuruh ditandai に.'))
    qs.append(mq(q('もっと ___|＿ 、 この 靴 を 買います 。'), G('安ければ', '安いと', '安いので', '安くて'), 0,
        ['Benar. 安ければ = bentuk ば (jika lebih murah); hasilnya rencana pembeli. ' + ex('安ければ 買います 。', 'Kalau {安ければ:murah}, aku beli.'),
         '安いと (dengan と) menyatakan hasil otomatis, bukan keinginan membeli. ' + ex('春 に なる と 暖かく なります 。', 'Kalau sudah musim semi, jadi hangat.'),
         '安いので = karena murah; kalimat asli masih berandai (もっと).',
         '安くて = murah dan …; tidak membentuk syarat.'],
        'Syarat ば: kata sifat い → ければ (安ければ, 高ければ).'))
    qs.append(mq(q('駅 に ___|＿ 、 電話 して ください 。'), G('着いたら', '着くと', '着くので', '着いて'), 0,
        ['Benar. 着いたら = setelah tiba; たら cocok untuk permintaan (〜て ください) sesudahnya. ' + ex('駅 に 着いたら 、 電話 して ください 。', 'Kalau sudah {着いたら:tiba} di {駅:stasiun}, tolong telepon.'),
         '着くと (dengan と) tidak boleh diikuti permintaan atau perintah. ' + ex('駅 に 着く と 、 雨 が 降って いました 。', 'Begitu tiba di stasiun, ternyata hujan.'),
         '着くので = karena akan tiba; tidak masuk akal sebelum permintaan.',
         '着いて tanpa たら tidak menyatakan syarat waktu yang jelas.'],
        'と tidak boleh diikuti permintaan/ajakan/perintah; pakai たら atau ば.'))
    qs.append(mq(q('春 に なる ___|＿ 、 花 が 咲きます 。'), G('と', 'ので', 'ために', 'のに'), 0,
        ['Benar. 〜 と = kalau/setiap kali … pasti; hukum alam atau hasil otomatis. ' + ex('春 に なる と 花 が 咲きます 。', 'Kalau sudah {春:musim semi}, {花:bunga} mekar.'),
         'ので = karena; menyebut alasan, bukan hukum alam. ' + ex('雨 です ので 、 行きません 。', 'Karena {雨:hujan}, aku tidak pergi.'),
         'ために = demi/untuk; tujuan, bukan hasil otomatis.', 'のに = padahal; maknanya berlawanan.'],
        '〜と + hasil otomatis: 春 に なる と, ボタン を 押す と.'))
    qs.append(mq(q('京都 へ 行く ___|＿ 、 秋 が いい です よ 。'), G('なら', 'と', 'ので', 'ながら'), 0,
        ['Benar. 〜 なら = kalau memang (sebuah topik yang sudah diangkat lawan bicara); dasar untuk menyarankan. ' + ex('京都 へ 行く なら 、 秋 が いい です 。', 'Kalau mau ke {京都:Kyoto}, {秋:musim gugur} bagus.'),
         'と dipakai untuk hasil otomatis, bukan saran. ' + ex('ボタン を 押す と 開きます 。', 'Kalau tombol ditekan, terbuka.'),
         'ので = karena; tidak cocok sebelum saran.', 'ながら = sambil; beda makna.'],
        '〜なら untuk saran: “kalau X, sebaiknya Y”.'))
    qs.append(mq(q('毎日 野菜 を 食べる ___|＿ して います 。'), G('ように', 'ところに', 'ばかりに', 'ために'), 0,
        ['Benar. 〜 ように して います = berusaha menjadikan kebiasaan. ' + ex('毎日 野菜 を 食べる ように して います 。', 'Aku berusaha makan {野菜:sayur} {毎日:setiap hari}.'),
         'ところに bukan pola kebiasaan; maknanya “tepat pada saat”.', 'ばかりに = hanya gara-gara; maknanya negatif.', 'ために = demi; tidak memakai して います.'],
        '〜ように する = berusaha; ことに する = memutuskan.'))
    qs.append(mq(q('毎日 練習 した ので 、 漢字 が 読める ___|＿ なりました 。'), G('ように', 'ために', 'ことに', 'そうに'), 0,
        ['Benar. 〜 ように なる = jadi bisa (perubahan kemampuan). ' + ex('日本語 が 話せる ように なりました 。', 'Jadi bisa bicara {日本語:bahasa Jepang}.'),
         'ために = demi; tidak cocok dengan なりました.', 'ことに なる = diputuskan/jadinya; bukan perubahan kemampuan.', 'そうに なる bukan pola baku.'],
        'Bentuk potensial + ように なる: 読める ように なる.'))
    qs.append(mq(q('空 が 暗くて 、 雨 が 降り ___|＿ です 。'), G('そう', 'そうだ', 'らしい', 'ようだ'), 0,
        ['Benar. 降り + そう (です) = tampaknya akan turun; pola そう menempel pada akar kata kerja. ' + ex('雨 が 降り そう です 。', '{雨:Hujan} sepertinya akan turun.'),
         'そうだ sesudah です tidak wajar (そうだ です salah).', 'らしい tidak menempel pada akar kata kerja (降り らしい).', 'ようだ tidak menempel pada akar kata kerja.'],
        'そう (penampilan) = akar kata kerja / akar kata sifat + そう; sifat tanpa い/な.'))
    qs.append(mq(q('天気 予報 に よる と 、 明日 は 雨 が ___|＿ 。'), G('降る そうです', '降り そうです', '降った そうです', '降らせて います'), 0,
        ['Benar. 降る そうです = katanya akan turun (kabar dari siaran prakiraan). ' + ex('明日 は 雨 が 降る そうです 。', 'Katanya {明日:besok} {雨:hujan} akan turun.'),
         '降り そうです = tampaknya akan turun (penilaian langsung dari langit), bukan kabar dari siaran 天気 予報 に よる と.',
         '降った そうです = katanya sudah turun; bertentangan dengan 明日.', '降らせて います = kausatif (menurunkan hujan); tidak dipakai untuk cuaca.'],
        'Kabar: bentuk biasa + そうです. Penampilan: akar kata + そう.'))
    qs.append(mq(q('大事 な 本 を 電車 に ___|＿ しまいました 。'), G('忘れて', '忘れる', '忘れた', '忘れない'), 0,
        ['Benar. 忘れて しまいました = terlanjur lupa/tertinggal (penyesalan). ' + ex('かさ を 忘れて しまいました 。', 'Payungku terlanjur {忘れて:tertinggal}.'),
         '忘れる (bentuk kamus) tidak bisa sebelum しまいました.', '忘れた tidak boleh menyambung ke しまいました.', '忘れない tidak menyambung.'],
        '〜て しまう = terlanjur/sudah selesai (sering menyesal).'))
    qs.append(mq(q('来週 の 旅行 の ため に 、 ホテル を よやく して ___|＿ 。'), G('おきました', 'ありました', 'いました', 'みました'), 0,
        ['Benar. 〜て おく = melakukan lebih dulu sebagai persiapan. ' + ex('ホテル を よやく して おきました 。', 'Aku sudah {よやく:memesan} {ホテル:hotel} lebih dulu.'),
         'ありました tidak menyambung dengan kata kerja tindakan.', 'いました = sedang berada; bukan persiapan.', 'みました = mencoba; bukan persiapan.'],
        '〜て おく = menyiapkan lebih dulu.'))
    qs.append(mq(q('先生 は 毎朝 新聞 を ___|＿ 。'), G('お読みに なります', 'お読みします', '読まされます', 'ご読みに なります'), 0,
        ['Benar. お〜に なる = bentuk hormat (sonkeigo) untuk perbuatan guru. ' + ex('先生 は お読みに なります 。', '{先生:Guru} membaca (hormat).'),
         'お〜します = merendahkan diri (kenjougo) untuk perbuatan sendiri, bukan guru.',
         '読まされます = kausatif-pasif (dipaksa membaca).', 'ご〜 dipakai untuk kata benda Tionghoa (ご説明), bukan kata kerja kun-yomi.'],
        'Hormat: お + akar kata + に なる. Merendah: お + akar kata + する.'))
    qs.append(mq(q('友だち が 私 に 日本語 を 教えて ___|＿ 。'), G('くれました', 'あげました', 'もらいました', 'やりました'), 0,
        ['Benar. 〜て くれる = seseorang melakukan sesuatu untukku. ' + ex('友だち が 教えて くれました 。', '{友だち:Temanku} mengajariku.'),
         'あげる = aku melakukan untuk orang lain. ' + ex('友だち に 教えて あげました 。', 'Aku mengajar {友だち:temanku}.'),
         'もらう butuh pelaku に: 友だち に 教えて もらいました (aku menerima).', 'やる = memberi kepada bawahan/hewan.'],
        'Ada yang memberi untukku: が くれる. Aku menerima: に もらう.'))
    return dict(t='mcq', title='問題1 文の文法: pola kalimat (15 soal)', instr='Pilih jawaban terbaik.', qs=qs)


def narabe():
    qs = []
    Q = 'Susun kalimat dari empat bagian, lalu pilih bagian yang masuk di posisi ★.<br>'

    def item(frame, frags, star, full, tr, tip):
        """frags: urutan benar 4 bagian (DSL). star = indeks 2 (bagian ke-3)."""
        gl = [S(f).glyph() for f in frags]
        why = []
        for i, f in enumerate(frags):
            pos = ['pertama', 'kedua', 'ketiga (★)', 'keempat'][i]
            if i == 2: why.append('Benar. Bagian ini menempati posisi ★ (ketiga). Susunan benar: ' + S(full).glyph() + ' = ' + trs(S(full), tr))
            else: why.append('Bagian ini masuk di posisi %s, bukan ★. Susunan benar ada pada pilihan yang benar.' % pos)
        return mq(Q + S(frame).glyph(), gl, 2, why, tip)
    qs.append(item('あした は 友だち と ___|＿ ___|＿ ___|★ ___|＿ 予定 です 。', ['駅 の 前 で', '映画 を', '見に', '行く'], 2,
                   'あした は 友だち と 駅 の 前 で 映画 を 見に 行く 予定 です 。', '{あした:Besok} aku berencana pergi menonton {映画:film} di depan {駅:stasiun} bersama {友だち:temanku}.',
                   'Urutan: tempat で → objek を → tujuan に → kata kerja di akhir.'))
    qs.append(item('この 町 で は ___|＿ ___|＿ ___|★ ___|＿ なりました 。', ['駅 の 近く は', '前 より', 'ずっと', '便利 に'], 2,
                   'この 町 で は 駅 の 近く は 前 より ずっと 便利 に なりました 。', 'Di kota ini, {駅:sekitar stasiun} jadi {ずっと:jauh} lebih {便利:praktis} dari dulu.',
                   'Perbandingan: A は B より ずっと + kata sifat に なる.'))
    qs.append(item('先生 に ___|＿ ___|＿ ___|★ ___|＿ もらいました 。', ['私 の', '日本語 の', '作文 を', '直して'], 2,
                   '先生 に 私 の 日本語 の 作文 を 直して もらいました 。', 'Aku meminta {先生:guru} memperbaiki {作文:karangan} {日本語:bahasa Jepang}ku.',
                   'の + の + を + て-form: kata benda menumpuk dari yang kecil ke kata kerja.'))
    qs.append(item('すみません が 、 ___|＿ ___|＿ ___|★ ___|＿ ください 。', ['もう', '少し', 'ゆっくり', '話して'], 2,
                   'すみません が 、 もう 少し ゆっくり 話して ください 。', 'Maaf, tolong bicara {ゆっくり:lebih pelan} lagi sedikit.',
                   'もう 少し + kata keterangan + て-form + ください.'))
    qs.append(item('この 店 は ___|＿ ___|＿ ___|★ ___|＿ 有名 です 。', ['安くて', 'おいしい', '料理 が', '食べられる ので'], 2,
                   'この 店 は 安くて おいしい 料理 が 食べられる ので 有名 です 。', '{店:Toko} ini terkenal karena bisa makan {料理:masakan} yang murah dan enak.',
                   '安くて + おいしい (dua sifat) + 料理 が + 食べられる + ので (alasan).'))
    return dict(t='mcq', title='問題2 文の組み立て: susun kalimat ★ (5 soal)', instr='Pilih bagian yang masuk di ★.', qs=qs)


def bunshou():
    T = ['田中 さん へ', 'こんにちは 。 先週 、 新しい アパート に (1) 。', '駅 から 少し 遠い です (2) 、 自転車 で 十分 です 。', '部屋 が 広い (3) 、 友だち を 呼ぶ こと が できます 。',
         '日曜日 に 友だち が 荷物 を 運ぶ の を 手伝って (4) 。', '今度 、 ぜひ (5) ください 。', 'ゆか より']
    h = '<h3 lang="id">Teks: pesan kepada teman (lengkapi (1) sampai (5))</h3><p class="instr" lang="id">Baca pesan ini, lalu jawab lima soal tentang bagian bernomor.</p>'
    for t in T:
        s = S(t.replace('(1)', '___|(1)').replace('(2)', '___|(2)').replace('(3)', '___|(3)').replace('(4)', '___|(4)').replace('(5)', '___|(5)'))
        h += '<div class="exl"><div class="zhq" lang="ja">%s</div></div>' % s.glyph()
    Q = 'Pilih jawaban untuk bagian bernomor.<br>'
    qs = []
    qs.append(mq(Q + '(1)', G('ひっこしました', 'ひっこします', 'ひっこして います', 'ひっこせます'), 0,
        ['Benar. 引っ越しました = pindah rumah (sudah terjadi): 先週 menandai masa lalu. ' + ex('先週 ひっこしました 。', '{先週:Minggu lalu} pindah rumah.'),
         'ひっこします (nonlampau) = akan pindah; bertentangan dengan 先週.', 'ひっこして います = sedang dalam keadaan pindah; tidak cocok dengan 先週.', 'ひっこせます bukan bentuk yang wajar.'],
        '先週 (minggu lalu) + kata kerja lampau.'))
    qs.append(mq(Q + '(2)', G('が', 'ので', 'ために', 'ながら'), 0,
        ['Benar. ですが = tetapi: jauh dari stasiun, tetapi naik sepeda cukup sepuluh menit. ' + ex('遠い です が 、 便利 です 。', '{遠い:Jauh}, tetapi {便利:praktis}.'),
         'ので = karena; arah kalimat berlawanan.', 'ために = demi; tidak cocok.', 'ながら = sambil; tidak cocok.'],
        '〜です が = tetapi (lunak) untuk menyambung dua hal yang berlawanan.'))
    qs.append(mq(Q + '(3)', G('ので', 'のに', 'でも', 'ながら'), 0,
        ['Benar. 広い ので = karena luas; alasan untuk bisa mengundang teman. ' + ex('広い ので 、 友だち を 呼びます 。', 'Karena {広い:luas}, aku mengundang {友だち:teman}.'),
         'のに = padahal; maknanya terbalik.', 'でも = tetapi (awal kalimat); tidak sesudah kata sifat.', 'ながら = sambil; tidak cocok.'],
        'Alasan: kata sifat / kata kerja bentuk biasa + ので.'))
    qs.append(mq(Q + '(4)', G('くれました', 'あげました', 'もらいました', 'さしあげました'), 0,
        ['Benar. 手伝って くれました = teman membantuku. ' + ex('友だち が 手伝って くれました 。', '{友だち:Temanku} membantu aku.'),
         'あげました = aku yang membantu orang lain; pelakunya teman.', 'もらいました butuh に: 友だち に 手伝って もらいました.', 'さしあげました = hormat tingkat tinggi dari aku ke atasan.'],
        'が くれる (untukku) ↔ に もらう (aku menerima).'))
    qs.append(mq(Q + '(5)', G('遊びに 来て', '遊びに 来る', '遊びに 来た', '遊びに 来ない で'), 0,
        ['Benar. ぜひ 遊びに 来て ください = silakan main ke sini. ' + ex('遊びに 来て ください 。', 'Silakan {遊びに:main} datang.'),
         'Bentuk kamus tidak disambung dengan ください.', 'Bentuk lampau tidak disambung dengan ください.', '来ない で ください = jangan datang; kebalikan isi pesan.'],
        'Ajakan sopan: 〜 て ください.'))
    return [dict(t='html', html=h), dict(t='mcq', title='問題3 文章の文法: tata bahasa dalam teks (5 soal)', instr='Jawab berdasarkan teks di atas.', qs=qs)]


def blocks():
    return [bunpou1(), narabe()] + bunshou()
