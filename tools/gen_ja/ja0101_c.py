"""Review-21 (Evaluasi Fase 1): bagian 4 Pelafalan dan 5 Grammar. Audio Pelafalan dipakai ulang dari kelas Vocab 15, 19, 25, 29, 35, 39, 45, 49 (VOICEVOX:春日部つむぎ)."""
from ja0101_lib import *
import ja1213_review as R13


def audio_html(f):
    return R13.audio_html(f)


def rd(sf, ro, arti): return [sf, ro, arti, FIX.get(sf, 0)]


def senttxt(mod, sf):
    s = mod.S(mod.VD[sf][5]); out = ''
    for t in s.toks: out += t['sf'] if t['punct'] else (t['kana'] or t['sf'])
    return out


def cp(src, dst):
    COPY.append((src, dst)); return dst


def vsrc(n, name): return 'vocab-%d/2026-12/audio/v%d-ja-%s.mp3' % (n, n, name)


def pron():
    rowsrc = [(V15, 15, 1), (V19, 19, 2), (V25, 25, 2), (V29, 29, 2), (V35, 35, 1), (V45, 45, 6)]
    h = ('<h3 lang="id">Bunyi dan tekanan yang perlu dijaga</h3><p class="instr" lang="id">Tiap baris punya audio contoh cara ngomongnya: narator menyebut fitur, tiap contoh diucapkan dua kali dengan jeda untuk menirukan, lalu kalimat pendek. Audio dipakai ulang dari enam kelas Vocab Fase 1 (Vocab 15, 19, 25, 29, 35, 45). (Pitch accent belum diuji di evaluasi ini.)</p>'
         '<style>@media(max-width:600px){.tw table.pt{min-width:0}.pt thead{display:none}.pt tr{display:block;padding:8px 0;border-top:1px solid var(--line)}.pt td{display:block;padding:3px 12px;min-width:0!important;white-space:normal!important}.pt td.w{font-size:1.05rem}}</style>'
         '<div class="tw"><table class="pt"><thead><tr><th>Fitur</th><th>Contoh</th><th>Catatan</th><th>Dengar</th></tr></thead><tbody>')
    for i, (mod, n, k) in enumerate(rowsrc, 1):
        ft, nar, exs, note = mod.FITUR[k - 1]
        dst = cp(vsrc(n, 'fitur%d' % k), 'r21-ja-fitur%d.mp3' % i)
        h += '<tr><td class="w">%s</td><td><span class="gph">%s</span></td><td class="mn">%s</td><td style="min-width:14rem">%s</td></tr>' % (ft, '<br>'.join(one(e) for e in exs), note, audio_html(dst))
    h += '</tbody></table></div>'
    tabel = dict(t='html', html=h)

    def item(w, m, rds, n, a):
        return dict(w=w, m=m, rd=rds, n=n, a=a)

    W = [(V15, 15, '食べます', 'tabemasu (たべます)', 'makan', 'ta-be-ma-su: 4 ketukan; su di akhir hampir tak terdengar (tabemas).'),
         (V19, 19, '切符', 'kippu (きっぷ)', 'tiket', 'っ = jeda satu ketukan sebelum p: ki-(jeda)-pu, 3 ketukan.'),
         (V19, 19, '郵便局', 'yuubinkyoku (ゆうびんきょく)', 'kantor pos', 'yu-u-bi-n-kyo-ku: 6 ketukan; ゆう = “yuu” panjang, きょ satu ketukan.'),
         (V25, 25, '料理', 'ryouri (りょうり)', 'masakan; memasak', 'りょう = “ryoo” (o panjang); r Jepang satu ketukan ringan lidah, bukan r Inggris.'),
         (V29, 29, '新しい', 'atarashii (あたらしい)', 'baru', 'a-ta-ra-shi-i: 5 ketukan; しい = shii (i panjang).'),
         (V35, 35, '涼しい', 'suzushii (すずしい)', 'sejuk', 'su-zu-shi-i: 4 ketukan; ず = “zu” bersuara, bukan “su”.'),
         (V39, 39, '時計', 'tokei (とけい)', 'jam', 'to-ke-i: 3 ketukan; けい dibaca “kee” (e panjang).'),
         (V45, 45, '病院', 'byouin (びょういん)', 'rumah sakit', 'びょう = “byoo” (o panjang); び+ょ satu ketukan, jadi byo-o-i-n = 4 ketukan.'),
         (V45, 45, '大丈夫', 'daijoubu (だいじょうぶ)', 'baik-baik saja', 'da-i-jo-u-bu: 5 ketukan; じょう = “joo”. Saat bertanya, か naik.'),
         (V49, 49, 'お正月', 'oshougatsu (おしょうがつ)', 'tahun baru', 'o-sho-o-ga-tsu: 5 ketukan; しょう = “shoo”, つ = tsu.')]
    items = [dict(w='Semua kata berurutan', m='listen and repeat penuh', n='Satu file: 10 kata dari seluruh Fase 1 (makan, tiket, kantor pos, masakan, baru, sejuk, jam, rumah sakit, baik-baik saja, tahun baru), tiap kata diikuti kalimat contoh dan jeda untuk menirukan.', a='audio/r21-ja-semua.mp3')]
    for i, (mod, n, sf, ro, ar, note) in enumerate(W, 1):
        idx = [v[0] for v in mod.V].index(sf) + 1
        dst = cp(vsrc(n, 'w%02d' % idx), 'r21-ja-w%02d.mp3' % i)
        items.append(item(one(sf), ar, [rd(sf, ro, ar)], note + ' Contoh: ' + senttxt(mod, sf), 'audio/' + dst))
    p1 = dict(t='pron', title='Dengar lalu tirukan: 10 kata dari seluruh Fase 1', instr='Setiap audio: kata, jeda, kalimat contoh, jeda untuk menirukan, lalu kata sekali lagi. Putar ulang sesukamu.', items=items)
    PR = [(V19, 19, 3, ['乗ります', '降ります'], 'Berakhiran sama (ります) tetapi awal no- dan o-: naik (no-ri-ma-su) dan turun (o-ri-ma-su). Salah ucap berarti salah arah.'),
          (V25, 25, 1, ['上手', '下手'], 'Dua kata berlawanan dengan bacaan tidak teratur: jou-zu (pandai) dan he-ta (kurang pandai). Hafalkan sebagai pasangan.'),
          (V39, 39, 4, ['電気', '天気'], 'Hanya satu konsonan beda: de-n-ki (lampu) dan te-n-ki (cuaca). d bersuara (getar), t tidak.'),
          (V49, 49, 1, ['来年', '去年'], 'ra-i-ne-n (tahun depan, 4 ketukan) dan kyo-ne-n (tahun lalu, 3 ketukan): dengarkan awalnya dan jumlah ketukannya.')]
    ar = {'乗ります': 'naik (kendaraan)', '降ります': 'turun (dari kendaraan)', '上手': 'pandai', '下手': 'kurang pandai', '電気': 'lampu; listrik', '天気': 'cuaca', '来年': 'tahun depan', '去年': 'tahun lalu'}
    rr = {'乗ります': 'norimasu (のります)', '降ります': 'orimasu (おります)', '上手': 'jouzu (じょうず)', '下手': 'heta (へた)', '電気': 'denki (でんき)', '天気': 'tenki (てんき)', '来年': 'rainen (らいねん)', '去年': 'kyonen (きょねん)'}
    pit = []
    for i, (mod, n, k, ab, note) in enumerate(PR, 1):
        dst = cp(vsrc(n, 'pair%d' % k), 'r21-ja-pair%d.mp3' % i)
        pit.append(item('<br>'.join(one(x) for x in ab), ' vs '.join(rr[a_].split(' ')[0] for a_ in ab), [rd(a_, rr[a_], ar[a_]) for a_ in ab], note, 'audio/' + dst))
    p2 = dict(t='pron', title='Pasangan bunyi mirip', instr='Dengarkan perbedaannya, lalu tirukan. Tiap kata diikuti kalimat pendek.', items=pit)
    chk = dict(t='pron', title='Daftar periksa pelafalan', instr='Penilaian mandiri, bukan penilaian suara otomatis.', items=[], check=[
        'Saya menahan vokal panjang dua ketukan penuh (コーヒー, 遠い, 料理, 病院, お正月).',
        'Saya memberi jeda satu ketukan pada っ kecil (切符 ki-(jeda)-pu, まっすぐ).',
        'Saya mengucap しゃ, しょ, きょ, りょ sebagai satu ketukan (写真, 料理, 去年).',
        'Saya mengubah bunyi ratusan dan ribuan dengan benar (三百 sanbyaku, 六百 roppyaku, 八百 happyaku, 三千 sanzen).',
        'Saya mengucap ず di 涼しい dengan getaran suara, dan つ di 夏 sebagai “tsu”.',
        'Saya menaikkan nada di akhir pertanyaan (大丈夫ですか↗) dan menurunkannya di jawaban (大丈夫です↘).'])
    qs = []
    qs.append(mq('Berapa ketukan (mora) pada ' + one('病院') + ' (びょういん)?', ['4 (byo-o-i-n)', '3', '5', '6'], 0,
        ['Benar. びょ・う・い・ん = 4 ketukan; びょ satu ketukan, う dan い dan ん masing-masing satu. ' + ex('私 は 病院 へ 行きます 。', '{私:Aku} pergi ke {病院:rumah sakit}.'),
         '3 ketukan adalah jumlah untuk 病気 (びょうき, byo-o-ki). ' + ex('母 は 病気 です 。', '{母:Ibuku} sedang sakit.'),
         '5 ketukan terlalu banyak; びょ dihitung satu, bukan dua.',
         '6 ketukan terlalu banyak; hanya ada empat bagian.'],
        'ゃ ゅ ょ kecil menyatu dengan kana sebelumnya menjadi satu ketukan.'))
    qs.append(mq('Berapa ketukan pada ' + one('切符') + ' (きっぷ)?', ['3 (ki-p-pu)', '2', '4', '5'], 0,
        ['Benar. き・っ・ぷ = 3 ketukan; っ adalah jeda satu ketukan sebelum p. ' + ex('駅 で 切符 を 買います 。', 'Di {駅:stasiun} membeli {切符:tiket}.'),
         '2 ketukan melewatkan jeda っ. Tanpa jeda, bunyinya berubah menjadi kata lain.',
         '4 ketukan terlalu banyak; ー tidak ada pada kata ini.',
         '5 ketukan terlalu banyak; hanya ada tiga kana.'],
        'っ kecil dihitung satu ketukan hening.'))
    qs.append(mq('Berapa ketukan pada ' + one('新しい') + ' (あたらしい)?', ['5 (a-ta-ra-shi-i)', '4', '6', '3'], 0,
        ['Benar. あ・た・ら・し・い = 5 ketukan; し dan い terpisah (shii). ' + ex('私 は 新しい 服 を 買います 。', '{私:Aku} membeli {服:pakaian} {新しい:baru}.'),
         '4 ketukan melewatkan い pada しい.',
         '6 ketukan terlalu banyak; hanya ada lima kana.',
         '3 ketukan terlalu sedikit.'],
        'Akhiran kata sifat しい selalu dua ketukan: shi-i.'))
    qs.append(mq('Berapa ketukan pada ' + one('郵便局') + ' (ゆうびんきょく)?', ['6 (yu-u-bi-n-kyo-ku)', '5', '7', '4'], 0,
        ['Benar. ゆ・う・び・ん・きょ・く = 6 ketukan; きょ satu ketukan. ' + ex('郵便局 は 銀行 の 隣 です 。', '{郵便局:Kantor pos} ada di {隣:sebelah} {銀行:bank}.'),
         '5 ketukan melewatkan salah satu bagian, biasanya う pada ゆう.',
         '7 ketukan terlalu banyak; きょ dihitung dua padahal satu.',
         '4 ketukan terlalu sedikit.'],
        'Hitung per kana, dan gabungkan きょ menjadi satu.'))
    qs.append(mq('Berapa ketukan pada ' + one('去年') + ' (きょねん)?', ['3 (kyo-ne-n)', '4', '2', '5'], 0,
        ['Benar. きょ・ね・ん = 3 ketukan. ' + ex('去年 は 家 で 休みました 。', '{去年:Tahun lalu} aku istirahat di {家:rumah}.'),
         '4 ketukan adalah jumlah untuk 来年 (ra-i-ne-n), kata yang berlawanan artinya. ' + ex('来年 は 日本 へ 行きます 。', '{来年:Tahun depan} pergi ke {日本:Jepang}.'),
         '2 ketukan melewatkan ん.',
         '5 ketukan terlalu banyak.'],
        '来年 4 ketukan, 去年 3 ketukan: dengarkan juga awalnya (ra lawan kyo).'))
    qs.append(mq('Bagaimana ' + one('六百') + ' dibaca?', ['ろっぴゃく (roppyaku)', 'ろくひゃく (rokuhyaku)', 'ろくびゃく (rokubyaku)', 'ろっひゃく (rokhyaku)'], 0,
        ['Benar. 六百 = ろっぴゃく (roppyaku): ろく berubah jadi ろっ dan ひゃく berubah jadi ぴゃく. ' + ex('パン は 六百円 です 。', '{パン:Roti} {六百円:600 yen}.'),
         'ろくひゃく (rokuhyaku) adalah bacaan “mentah” yang tidak dipakai; ratusan tertentu berubah bunyi.',
         'びゃく (byaku) dipakai di 三百 (さんびゃく), bukan di 六百.',
         'ろっひゃく tidak ada; sesudah っ bunyinya harus ぴゃく.'],
        'Tiga bunyi: 三百 sanbyaku, 六百 roppyaku, 八百 happyaku.'))
    mcq = dict(t='mcq', title='Soal pelafalan: ketukan dan bunyi', instr='Pilih satu jawaban.', qs=qs)
    return dict(tabel=tabel, p1=p1, p2=p2, chk=chk, mcq=mcq)


# =================== 5. GRAMMAR
def grammar():
    qs = []
    qs.append(mq('Kepemilikan: ' + S('私 ___|＿ 友だち は 先生 です 。').glyph(), G('の', 'を', 'で', 'へ'), 0,
        ['Benar. A の B = B milik A: 私 の 友だち = temanku. ' + ex('これ は 私 の 本 です 。', '{これ:Ini} {本:buku} {私:milikku}.'),
         'を menandai objek kata kerja, bukan kepemilikan. ' + ex('本 を 読みます 。', 'Membaca {本:buku}.'),
         'で menandai tempat kegiatan atau alat. ' + ex('電車 で 行きます 。', 'Pergi naik {電車:kereta}.'),
         'へ menandai arah tujuan. ' + ex('駅 へ 行きます 。', 'Pergi ke {駅:stasiun}.')],
        'の menyambung dua kata benda: pemilik の benda.'))
    qs.append(mq('Waktu: ' + S('九時 ___|＿ 駅 へ 行きます 。').glyph(), G('に', 'を', 'が', 'と'), 0,
        ['Benar. Jam tertentu memakai に: 九時 に. ' + ex('九時 に 家 へ 帰ります 。', 'Pada jam {九時:sembilan} pulang ke {家:rumah}.'),
         'を menandai objek kata kerja. ' + ex('お茶 を 飲みます 。', 'Minum {お茶:teh}.'),
         'が menandai subjek atau hal yang disukai. ' + ex('音楽 が 好き です 。', '{音楽:Musik} {好き:disukai}.'),
         'と berarti “dan/bersama”, bukan penanda waktu. ' + ex('友だち と 行きます 。', 'Pergi bersama {友だち:teman}.')],
        'Jam, hari tertentu + に. Tetapi 今日, 明日, 毎日 tidak memakai に.'))
    qs.append(mq('Memesan: ' + S('コーヒー ___|＿ ください 。').glyph(), G('を', 'が', 'の', 'も'), 0,
        ['Benar. Benda + を + ください = tolong beri aku benda itu. ' + ex('パン を ふたつ ください 。', 'Tolong {パン:roti} dua.'),
         'が dipakai untuk 欲しい (ingin), bukan ください. ' + ex('新しい 靴 が 欲しい です 。', 'Ingin {靴:sepatu} {新しい:baru}.'),
         'の menyambung kata benda, bukan penanda objek. ' + ex('私 の コーヒー です 。', '{私:Milikku} {コーヒー:kopi}.'),
         'も berarti “juga”; tidak cocok untuk memesan. ' + ex('私 も コーヒー です 。', '{私:Aku} {コーヒー:kopi} juga.')],
        'を ください (tolong beri) lawan が 欲しい です (aku ingin).'))
    qs.append(mq('Alat angkut: ' + S('電車 ___|＿ 公園 へ 行きます 。').glyph(), G('で', 'に', 'を', 'が'), 0,
        ['Benar. Alat atau cara memakai で: 電車 で 行きます (pergi naik kereta). ' + ex('バス で 駅 へ 行きます 。', 'Pergi ke {駅:stasiun} naik {バス:bus}.'),
         'に dipakai untuk “naik ke” kendaraan: 電車 に 乗ります. ' + ex('電車 に 乗ります 。', 'Naik {電車:kereta}.'),
         'を dipakai untuk “turun dari”: 電車 を 降ります. ' + ex('電車 を 降ります 。', 'Turun dari {電車:kereta}.'),
         'が menandai subjek, bukan alat. ' + ex('電車 が 来ます 。', '{電車:Kereta} datang.')],
        'で = dengan (alat), に 乗ります = naik, を 降ります = turun.'))
    qs.append(mq('Hal yang disukai: ' + S('私 は 音楽 ___|＿ 好き です 。').glyph(), G('が', 'を', 'に', 'で'), 0,
        ['Benar. Hal yang disukai atau dikuasai memakai が: 音楽 が 好き です. ' + ex('写真 が 好き です 。', 'Suka {写真:fotografi}.'),
         'を menandai objek kata kerja kegiatan, bukan 好き. ' + ex('音楽 を 聞きます 。', 'Mendengarkan {音楽:musik}.'),
         'に menandai waktu atau tujuan. ' + ex('日曜日 に 公園 へ 行きます 。', 'Pada {日曜日:hari Minggu} pergi ke {公園:taman}.'),
         'で menandai tempat kegiatan. ' + ex('公園 で 走ります 。', 'Berlari di {公園:taman}.')],
        '〜 が 好き / 上手 / 下手 です.'))
    qs.append(mq('Mengajak teman menonton film dengan sopan:', G('映画 を 見ませんか 。', '映画 を 見ます 。', '映画 を 見ません 。', '映画 を 見ました 。'), 0,
        ['Benar. ませんか = “mau ~?” (ajakan sopan). ' + ex('いっしょ に 映画 を 見ませんか 。', 'Mau menonton {映画:film} bersama?'),
         '見ます hanya pernyataan “aku menonton”, bukan ajakan. ' + ex('私 は 映画 を 見ます 。', '{私:Aku} menonton {映画:film}.'),
         '見ません = tidak menonton (negatif). ' + ex('テレビ を 見ません 。', 'Tidak menonton {テレビ:TV}.'),
         '見ました = sudah menonton (lampau). ' + ex('昨日 映画 を 見ました 。', '{昨日:Kemarin} menonton {映画:film}.')],
        'Ajakan: ませんか (mau?), jawaban setuju: ましょう (ayo).'))
    qs.append(mq('Benda yang jauh dari pembicara dan lawan bicara disebut …', G('あれ', 'これ', 'それ', 'どれ'), 0,
        ['Benar. あれ = itu (jauh dari kedua pihak). ' + ex('あれ は 駅 です 。', '{あれ:Itu di sana} adalah {駅:stasiun}.'),
         'これ = ini (dekat pembicara). ' + ex('これ は いくら です か 。', '{これ:Ini} berapa harganya?'),
         'それ = itu (dekat lawan bicara). ' + ex('それ を ください 。', 'Tolong {それ:yang itu}.'),
         'どれ = yang mana. ' + ex('どれ が 欲しい です か 。', '{どれ:Yang mana} yang kamu inginkan?')],
        'ko (dekat aku), so (dekat kamu), a (jauh keduanya), do (yang mana).'))
    qs.append(mq('Keinginan memiliki benda: ' + S('新しい 靴 ___|＿ 欲しい です 。').glyph(), G('が', 'を', 'に', 'へ'), 0,
        ['Benar. 欲しい adalah kata sifat い, jadi benda yang diinginkan ditandai が. ' + ex('新しい 服 が 欲しい です 。', 'Ingin {服:pakaian} {新しい:baru}.'),
         'を dipakai untuk kata kerja seperti 買います (membeli). ' + ex('靴 を 買います 。', 'Membeli {靴:sepatu}.'),
         'に menandai waktu atau tujuan, bukan benda yang diinginkan.',
         'へ menandai arah gerak.'],
        '欲しい: benda + が. 買います: benda + を.'))
    qs.append(mq('Membandingkan: ' + S('夏 は 冬 ___|＿ 暑い です 。').glyph(), ['より', 'から', 'まで', 'でも'], 0,
        ['Benar. B より = “daripada B”: 夏 は 冬 より 暑い (musim panas lebih panas daripada musim dingin). ' + ex('夏 は 春 より 暑い です 。', '{夏:Musim panas} lebih {暑い:panas} daripada {春:musim semi}.'),
         'から = “karena” atau “dari”; tidak membandingkan. ' + ex('寒い です から 、 家 に います 。', 'Karena {寒い:dingin}, ada di {家:rumah}.'),
         'まで = “sampai”. ' + ex('駅 まで 歩きます 。', 'Berjalan sampai {駅:stasiun}.'),
         'でも = “tetapi” di awal kalimat. ' + ex('でも 、 窓 は 大きい です 。', 'Tetapi, {窓:jendela} {大きい:besar}.')],
        'A は B より + kata sifat = A lebih ~ daripada B.'))
    qs.append(mq('Hewan atau benda? ' + S('庭 に 犬 が ___|＿ 。').glyph(), ['います', 'あります', 'です', 'ます'], 0,
        ['Benar. Makhluk hidup (orang, hewan) memakai います. ' + ex('猫 は ベッド の 上 に います 。', '{猫:Kucing} ada di {上:atas} {ベッド:tempat tidur}.'),
         'あります dipakai untuk benda mati. ' + ex('窓 の 隣 に 時計 が あります 。', 'Di {隣:sebelah} {窓:jendela} ada {時計:jam}.'),
         'です tidak menyatakan keberadaan di suatu tempat. ' + ex('猫 は 白い です 。', '{猫:Kucing} itu {白い:putih}.'),
         'ます bukan kata kerja lengkap; harus ada akar kata kerja di depannya.'],
        '犬 / 猫 / 人 → います; 机 / 本 / 時計 → あります.'))
    qs.append(mq('Meminta dengan sopan: “Tolong minum obat.”', G('薬 を 飲んで ください 。', '薬 を 飲みます ください 。', '薬 を 飲む ください 。', '薬 を 飲んだ ください 。'), 0,
        ['Benar. Bentuk te + ください = “tolong ~”: 飲みます → 飲んで. ' + ex('少し 待って ください 。', 'Tolong {待って:tunggu} {少し:sebentar}.'),
         '飲みます ください salah: ください harus langsung sesudah bentuk te, bukan bentuk ます.',
         '飲む adalah bentuk kamus; belum dipakai di kelas dan tidak dipasangkan dengan ください.',
         '飲んだ adalah bentuk lampau biasa; bukan bentuk te.'],
        '飲みます → 飲んで, 待ちます → 待って, 休みます → 休んで, 座ります → 座って.'))
    qs.append(mq('Bagian tubuh yang sakit: ' + S('頭 ___|＿ 痛い です 。').glyph(), G('が', 'を', 'に', 'の'), 0,
        ['Benar. Bagian tubuh + が + 痛い です. ' + ex('足 が 痛い です 。', '{足:Kakiku} {痛い:sakit}.'),
         'を menandai objek kata kerja; 痛い adalah kata sifat. ' + ex('薬 を 飲みます 。', 'Minum {薬:obat}.'),
         'に menandai waktu atau tujuan. ' + ex('朝 薬 を 飲みます 。', '{朝:Pagi} minum obat.'),
         'の menyambung dua kata benda. ' + ex('私 の 頭 です 。', 'Ini {頭:kepala} {私:ku}.')],
        'Pola: bagian tubuh が 痛い です. Menanyakan: どこ が 痛い です か.'))
    qs.append(mq('“Aku ingin pergi ke Jepang tahun depan.”', G('来年 日本 へ 行きたい です 。', '来年 に 日本 を 行きたい です 。', '来年 日本 へ 行きます たい 。', '来年 日本 へ 行って です 。'), 0,
        ['Benar. Kata kerja ます → buang ます + たい: 行きます → 行きたい; sopan: 行きたい です. 来年 tidak memakai に. ' + ex('日本 へ 行きたい です 。', 'Ingin pergi ke {日本:Jepang}.'),
         '来年 に salah (kata 来年 tidak memakai に), dan tujuan gerak memakai へ, bukan を.',
         'たい langsung menempel pada akar kata kerja: 行きたい, bukan 行きます たい.',
         '行って です bukan bentuk keinginan; keinginan memakai たい.'],
        '〜たい: 行きたい (ingin pergi), 食べたい (ingin makan), 買いたい (ingin membeli).'))
    qs.append(mq('“Kemarin aku pergi ke taman.”', G('昨日 、 公園 へ 行きました 。', '昨日 、 公園 へ 行きます 。', '昨日 、 公園 へ 行きません 。', '昨日 、 公園 へ 行きましょう 。'), 0,
        ['Benar. Lampau sopan: ます → ました (行きます → 行きました). ' + ex('昨日 映画 を 見ました 。', '{昨日:Kemarin} menonton {映画:film}.'),
         '行きます = pergi (kini atau akan datang), tidak cocok dengan 昨日. ' + ex('明日 公園 へ 行きます 。', '{明日:Besok} pergi ke {公園:taman}.'),
         '行きません = tidak pergi (negatif).',
         '行きましょう = ayo pergi (ajakan).'],
        'Lampau sopan: 〜ました; lampau negatif: 〜ませんでした.'))
    mcq = dict(t='mcq', title='Pilihan ganda: pola dari seluruh kelas Grammar+Writing Fase 1 (14 soal)', instr='Pilih satu jawaban. Pembahasan muncul setelah menjawab.', qs=qs)
    fills = []

    def fl(dsl, hint, ans, show, e, tip=None):
        d = dict(q=S(dsl).glyph(), ans=ans, show=show, e=e, hint=hint)
        if tip: d['tip'] = tip
        fills.append(d)
    fl('この 傘 は いくら です ___|＿ 。', 'partikel tanya; hiragana atau romaji', ['か', 'ka'], 'か (ka)', 'か di akhir kalimat membuat pertanyaan. ' + ex('これ は いくら です か 。', '{これ:Ini} berapa harganya?'))
    fl('日曜日 ___|＿ 公園 へ 行きます 。', 'partikel waktu; hiragana atau romaji', ['に', 'ni'], 'に (ni)', 'Hari tertentu + に. ' + ex('日曜日 に 公園 へ 行きます 。', 'Pada {日曜日:hari Minggu} pergi ke {公園:taman}.'))
    fl('少し 待っ ___|＿ ください 。', 'bentuk te; hiragana atau romaji', ['て', 'te'], 'て (te)', '待ちます → 待って; bentuk te + ください = tolong ~. ' + ex('少し 待って ください 。', 'Tolong {待って:tunggu} {少し:sebentar}.'))
    fl('熱 が ___|＿ から 、 会社 を 休みます 。', 'ada (benda mati, bentuk ます); hiragana atau romaji', ['あります', 'arimasu'], 'あります arimasu', 'Demam (熱) dianggap benda, jadi あります. ' + ex('熱 が あります から 、 休みます 。', 'Karena ada {熱:demam}, {休みます:istirahat}.'))
    fl('今年 ___|＿ よろしく おねがいします 。', 'partikel “juga”; hiragana atau romaji', ['も', 'mo'], 'も (mo)', '今年 も = tahun ini pun. ' + ex('今年 も 日本 へ 行きます 。', '{今年:Tahun ini} pun pergi ke {日本:Jepang}.'))
    fl('ベッド の ___|＿ に 猫 が います 。', 'bawah; kana, romaji, atau kanji', ['した', 'shita', '下'], 'した shita (下)', 'ベッド の 下 = di bawah tempat tidur. ' + ex('ベッド の 下 に 猫 が います 。', 'Di {下:bawah} {ベッド:tempat tidur} ada {猫:kucing}.'))
    return [mcq, dict(t='fill', title='Isian: partikel dan pola Fase 1', instr='Ketik hiragana atau romaji, lalu Periksa.', qs=fills)]
