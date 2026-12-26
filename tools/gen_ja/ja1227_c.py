"""Review-18: bagian 4 Pelafalan dan 5 Grammar. Audio Pelafalan dipakai ulang dari Vocab 35 dan Vocab 39 (VOICEVOX:春日部つむぎ)."""
from ja1227_lib import *
import ja1222_v_data as V35
import ja1224_v_data as V39
import ja1213_review as R13

L35 = [v[0] for v in V35.V]
L39 = [v[0] for v in V39.V]


def audio_html(f):
    return R13.audio_html(f)


def rd(sf, ro, arti): return [sf, ro, arti, FIX.get(sf, 0)]


def senttxt(mod, sf):
    s = mod.S(mod.VD[sf][5]); out = ''
    for t in s.toks: out += t['sf'] if t['punct'] else (t['kana'] or t['sf'])
    return out


def cp(src, dst):
    COPY.append((src, dst)); return dst


def pron():
    rowsrc = [(V35, 1, 'vocab-35/2026-12/audio/v35-ja-fitur1.mp3'), (V35, 2, 'vocab-35/2026-12/audio/v35-ja-fitur2.mp3'), (V35, 3, 'vocab-35/2026-12/audio/v35-ja-fitur3.mp3'),
              (V39, 1, 'vocab-39/2026-12/audio/v39-ja-fitur1.mp3'), (V39, 2, 'vocab-39/2026-12/audio/v39-ja-fitur2.mp3'), (V39, 4, 'vocab-39/2026-12/audio/v39-ja-fitur4.mp3')]
    h = ('<h3 lang="id">Bunyi dan tekanan yang perlu dijaga</h3><p class="instr" lang="id">Tiap baris punya audio contoh cara ngomongnya: narator menyebut fitur, tiap contoh diucapkan dua kali dengan jeda untuk menirukan, lalu kalimat pendek. Audio dipakai ulang dari kelas Vocab 35 dan 39. (Pitch accent belum diuji di evaluasi ini.)</p>'
         '<style>@media(max-width:600px){.tw table.pt{min-width:0}.pt thead{display:none}.pt tr{display:block;padding:8px 0;border-top:1px solid var(--line)}.pt td{display:block;padding:3px 12px;min-width:0!important;white-space:normal!important}.pt td.w{font-size:1.05rem}}</style>'
         '<div class="tw"><table class="pt"><thead><tr><th>Fitur</th><th>Contoh</th><th>Catatan</th><th>Dengar</th></tr></thead><tbody>')
    for i, (mod, n, src) in enumerate(rowsrc, 1):
        ft, nar, exs, note = mod.FITUR[n - 1]
        dst = cp(src, 'r18-ja-fitur%d.mp3' % i)
        h += '<tr><td class="w">%s</td><td><span class="gph">%s</span></td><td class="mn">%s</td><td style="min-width:14rem">%s</td></tr>' % (ft, '<br>'.join(one(e) for e in exs), note, audio_html(dst))
    h += '</tbody></table></div>'
    tabel = dict(t='html', html=h)

    def item(w, m, rds, n, a):
        return dict(w=w, m=m, rd=rds, n=n, a=a)

    W = [(V35, '涼しい', 'suzushii (すずしい)', 'sejuk', 'su-zu-shi-i: 4 ketukan; しい = shi + i (dua ketukan).'),
         (V35, '降ります', 'furimasu (ふります)', 'turun (hujan, salju)', 'ふ = fu: bibir hampir tertutup, bukan f Inggris; r ringan satu ketukan lidah.'),
         (V35, '傘', 'kasa (かさ)', 'payung', 'ka-sa; pola nada か↘さ.'),
         (V35, '暖かい', 'atatakai (あたたかい)', 'hangat', 'a-ta-ta-ka-i: 5 ketukan; た dua kali berturut-turut.'),
         (V39, '台所', 'daidokoro (だいどころ)', 'dapur', 'da-i-do-ko-ro: 5 ketukan; だい dibaca “dai”.'),
         (V39, '時計', 'tokei (とけい)', 'jam', 'to-ke-i: 3 ketukan; けい dibaca “kee” (e panjang).'),
         (V39, '机', 'tsukue (つくえ)', 'meja', 'つ = tsu (bukan “tu”); u pada tsu-ku hampir tak terdengar.'),
         (V39, '冷蔵庫', 'reizouko (れいぞうこ)', 'kulkas', 're-i-zo-u-ko: 5 ketukan; れい = “ree”, ぞう = “zoo”.')]
    items = [dict(w='Semua kata berurutan', m='listen and repeat penuh', n='Satu file: 8 kata minggu ini, tiap kata diikuti kalimat contoh dan jeda untuk menirukan.', a='audio/r18-ja-semua.mp3')]
    for i, (mod, sf, ro, ar, n) in enumerate(W, 1):
        lst = L35 if mod is V35 else L39
        pre = 'v35' if mod is V35 else 'v39'
        sub = 'vocab-35/2026-12/audio/' if mod is V35 else 'vocab-39/2026-12/audio/'
        fn = '%s-ja-w%02d.mp3' % (pre, lst.index(sf) + 1)
        dst = cp(sub + fn, 'r18-ja-w%02d.mp3' % i)
        items.append(item(one(sf), ar, [rd(sf, ro, ar)], n + ' Contoh: ' + senttxt(mod, sf), 'audio/' + dst))
    p1 = dict(t='pron', title='Dengar lalu tirukan: 8 kata minggu ini', instr='Setiap audio: kata, jeda, kalimat contoh, jeda untuk menirukan, lalu kata sekali lagi. Putar ulang sesukamu.', items=items)
    PR = [(V35, 1, ['暑い', '寒い'], 'Dua kata berlawanan dengan akhiran sama (い): a-tsu-i dan sa-mu-i. Dengarkan awalnya: あつ- dan さむ-. Salah ucap berarti salah cuaca.'),
          (V35, 4, ['春', '晴れ'], 'Awal sama (は): ha-ru dan ha-re. Beda di vokal akhir: る (ru) lawan れ (re).'),
          (V39, 1, ['上', '下'], 'Posisi berlawanan: u-e dan shi-ta. Dengarkan awalnya: う- dan し-. Salah ucap berarti letak benda terbalik.'),
          (V39, 4, ['電気', '天気'], 'Hanya satu konsonan beda: de-n-ki (lampu) dan te-n-ki (cuaca). d bersuara (getar), t tidak.')]
    ar = {'暑い': 'panas', '寒い': 'dingin', '春': 'musim semi', '晴れ': 'cerah', '上': 'atas', '下': 'bawah', '電気': 'lampu; listrik', '天気': 'cuaca'}
    rr = {'暑い': 'atsui (あつい)', '寒い': 'samui (さむい)', '春': 'haru (はる)', '晴れ': 'hare (はれ)', '上': 'ue (うえ)', '下': 'shita (した)', '電気': 'denki (でんき)', '天気': 'tenki (てんき)'}
    pit = []
    for i, (mod, n, ab, note) in enumerate(PR, 1):
        pre = 'v35' if mod is V35 else 'v39'
        sub = 'vocab-35/2026-12/audio/' if mod is V35 else 'vocab-39/2026-12/audio/'
        dst = cp(sub + '%s-ja-pair%d.mp3' % (pre, n), 'r18-ja-pair%d.mp3' % i)
        pit.append(item('<br>'.join(one(x) for x in ab), ' vs '.join(rr[a_].split(' ')[0] for a_ in ab), [rd(a_, rr[a_], ar[a_]) for a_ in ab], note, 'audio/' + dst))
    p2 = dict(t='pron', title='Pasangan bunyi mirip', instr='Dengarkan perbedaannya, lalu tirukan. Tiap kata diikuti kalimat pendek.', items=pit)
    chk = dict(t='pron', title='Daftar periksa pelafalan', instr='Penilaian mandiri, bukan penilaian suara otomatis.', items=[], check=[
        'Saya mengucap い di 暑い, 寒い dan しい di 涼しい sebagai ketukan sendiri (a-tsu-i, su-zu-shi-i).',
        'Saya mengucap つ di 夏 sebagai “tsu”, bukan “tu”.',
        'Saya mengucap ふ di 冬 dan 降ります dengan bibir hampir tertutup, bukan f Inggris.',
        'Saya mengucap けい, れい, dan だい di 時計, 冷蔵庫, 台所 dengan vokal panjang yang benar.',
        'Saya menahan ッ sebentar sebelum d pada ベッド (be-(jeda)-do).',
        'Saya bisa menirukan: つくえの うえに ほんが あります。 dan ゆきが ふります。'])
    qs = []
    qs.append(mq('Berapa ketukan (mora) pada ' + one('台所') + ' (だいどころ)?', ['5 (da-i-do-ko-ro)', '4', '6', '3'], 0,
        ['Benar. だ・い・ど・こ・ろ = 5 ketukan; い dihitung sendiri meskipun terdengar menyatu dengan だ. ' + ex('母 は 台所 に います 。', '{母:Ibu} ada di {台所:dapur}.'),
         '4 ketukan melewatkan い pada だい.',
         '6 ketukan terlalu banyak; hanya ada lima kana.',
         '3 ketukan terlalu sedikit.'],
        'Hitung per kana: だ-い-ど-こ-ろ.'))
    qs.append(mq('Berapa ketukan pada ' + one('涼しい') + ' (すずしい)?', ['4 (su-zu-shi-i)', '3', '5', '2'], 0,
        ['Benar. す・ず・し・い = 4 ketukan; しい = dua ketukan. ' + ex('秋 の 風 は 涼しい です 。', '{風:Angin} {秋:musim gugur} {涼しい:sejuk}.'),
         '3 ketukan melewatkan い di akhir.',
         '5 ketukan terlalu banyak; hanya ada empat kana.',
         '2 ketukan terlalu sedikit.'],
        'しい = shi + i, jangan dipendekkan menjadi “shi”.'))
    qs.append(mq('Berapa ketukan pada ' + one('ベッド') + ' (ベッド)?', ['3 (be-ッ-do)', '2', '4', '5'], 0,
        ['Benar. ベ・ッ・ド = 3 ketukan; ッ adalah jeda satu ketukan sebelum d. ' + ex('部屋 に ベッド が あります 。', 'Di {部屋:kamar} ada {ベッド:tempat tidur}.'),
         '2 ketukan melewatkan jeda ッ.',
         '4 ketukan terlalu banyak; ー tidak ada pada kata ini.',
         '5 ketukan terlalu banyak untuk kata ini.'],
        'ッ (tsu kecil) dihitung satu ketukan jeda.'))
    qs.append(mq('Berapa ketukan pada ' + one('冷蔵庫') + ' (れいぞうこ)?', ['5 (re-i-zo-u-ko)', '3', '4', '6'], 0,
        ['Benar. れ・い・ぞ・う・こ = 5 ketukan; れい dibaca “ree” dan ぞう dibaca “zoo”, tetapi tiap kana tetap satu ketukan. ' + ex('冷蔵庫 は 台所 に あります 。', '{冷蔵庫:Kulkas} ada di {台所:dapur}.'),
         '3 ketukan menghitung hanya suku kata utama; Jepang menghitung per ketukan kana.',
         '4 ketukan melewatkan salah satu vokal panjang.',
         '6 ketukan terlalu banyak; ada lima kana.'],
        'Vokal panjang dihitung dua ketukan: re-e, zo-o.'))
    qs.append(mq('Bagaimana ' + one('夏') + ' dibaca?', ['なつ (natsu)', 'なと (nato)', 'なす (nasu)', 'なふ (nafu)'], 0,
        ['Benar. 夏 = なつ (natsu); つ dibaca “tsu”, lidah menyentuh gigi atas lalu mendesis. ' + ex('夏 は 暑い です 。', '{夏:Musim panas} itu {暑い:panas}.'),
         'と = “to” (nato) bukan bunyi つ.',
         'す = “su” (nasu) lebih lembut dari “tsu” dan bukan bacaan 夏.',
         'ふ = “fu” (nafu) adalah bunyi di 冬 (ふゆ), bukan 夏.'],
        'つ tsu (夏), ふ fu (冬), す su (涼しい): tiga bunyi yang sering tertukar.'))
    qs.append(mq('Apa beda bunyi ' + one('電気') + ' (denki) dan ' + one('天気') + ' (tenki)?', ['Konsonan pertama: d (bersuara) lawan t', 'Jumlah ketukannya berbeda', 'Vokal terakhir berbeda', 'Keduanya dibaca persis sama'], 0,
        ['Benar. で (de) bersuara dan て (te) tidak bersuara; selebihnya sama. ' + ex('机 の 上 に 電気 が あります 。', 'Di {上:atas} {机:meja} ada {電気:lampu}.'),
         'Keduanya 3 ketukan: de-n-ki dan te-n-ki.',
         'Vokal akhirnya sama (-nki); yang beda hanya konsonan awal.',
         'Tidak sama: artinya berbeda (lampu vs cuaca) karena d dan t. ' + ex('今日 の 天気 は いい です 。', '{天気:Cuaca} {今日:hari ini} bagus.')],
        'Satu konsonan bisa mengubah arti: 電気 (lampu) vs 天気 (cuaca).'))
    mcq = dict(t='mcq', title='Soal pelafalan: ketukan dan bunyi', instr='Pilih satu jawaban.', qs=qs)
    return dict(tabel=tabel, p1=p1, p2=p2, chk=chk, mcq=mcq)


# =================== 5. GRAMMAR
def grammar():
    qs = []
    qs.append(mq('Menanyakan cuaca: 今日 の 天気 は ___|＿ です か 。', ['どう', 'いくら', 'どこ', 'なに'], 0,
        ['Benar. 天気 は どう です か = “bagaimana cuacanya?”; どう menanyakan keadaan. ' + ex('今日 の 天気 は どう です か 。', 'Bagaimana {天気:cuaca} {今日:hari ini}?'),
         'いくら menanyakan harga. ' + ex('この 傘 は いくら です か 。', '{傘:Payung} ini berapa harganya?'),
         'どこ menanyakan tempat. ' + ex('傘 は どこ に あります か 。', '{傘:Payung} ada di mana?'),
         'なに menanyakan benda. ' + ex('机 の 上 に 何 が あります か 。', 'Di {上:atas} {机:meja} ada {何:apa}?')],
        'どう = bagaimana (keadaan); いくら = berapa; どこ = di mana; 何 = apa.'))
    qs.append(mq('Hujan dan salju: ' + S('雨 ___|＿ 降ります 。').glyph(), G('が', 'を', 'に', 'で'), 0,
        ['Benar. Peristiwa cuaca sebagai subjek ditandai が: 雨 が 降ります, 雪 が 降ります. ' + ex('冬 に 雪 が 降ります 。', 'Pada {冬:musim dingin}, {雪:salju} {降ります:turun}.'),
         'を menandai objek kata kerja transitif; 降ります tidak punya objek. ' + ex('傘 を 使います 。', 'Memakai {傘:payung}.'),
         'に menandai waktu atau tempat; bukan subjek. ' + ex('冬 に 公園 へ 行きます 。', 'Pada {冬:musim dingin} pergi ke {公園:taman}.'),
         'で menandai tempat kegiatan atau alat. ' + ex('家 で お茶 を 飲みます 。', 'Minum {お茶:teh} di {家:rumah}.')],
        '雨 / 雪 + が + 降ります (subjek cuaca memakai が).'))
    qs.append(mq('Menyebut alasan: ' + S('寒い です ___|＿ 、 コート を 着ます 。').glyph(), G('から', 'が', 'より', 'まで'), 0,
        ['Benar. ですから = “karena …”; alasan di depan, tindakan di belakang. ' + ex('雨 です から 、 傘 を 使います 。', 'Karena {雨:hujan}, memakai {傘:payung}.'),
         'が di sini berarti “tetapi”; tidak cocok karena hubungannya sebab-akibat. ' + ex('寒い です が 、 いい 天気 です 。', '{寒い:Dingin}, tetapi {天気:cuacanya} bagus.'),
         'より dipakai untuk membandingkan (“daripada”). ' + ex('夏 は 春 より 暑い です 。', '{夏:Musim panas} lebih {暑い:panas} daripada {春:musim semi}.'),
         'まで = “sampai”, menyatakan batas waktu atau tempat. ' + ex('駅 まで 歩きます 。', 'Berjalan sampai {駅:stasiun}.')],
        'AですからB = karena A, maka B. Bandingkan AですがB = A, tetapi B.'))
    qs.append(mq('Membandingkan: 夏 は 春 ___|＿ 暑い です 。', ['より', 'から', 'まで', 'でも'], 0,
        ['Benar. B より = “daripada B”; 夏 は 春 より 暑い = musim panas lebih panas daripada musim semi. ' + ex('冬 は 秋 より 寒い です 。', '{冬:Musim dingin} lebih {寒い:dingin} daripada {秋:musim gugur}.'),
         'から = “karena” atau “dari”; tidak membandingkan. ' + ex('寒い です から 、 家 に います 。', 'Karena {寒い:dingin}, ada di {家:rumah}.'),
         'まで = “sampai”. ' + ex('九時 まで 家 に います 。', 'Ada di {家:rumah} sampai jam 9.'),
         'でも = “tetapi/namun” di awal kalimat. ' + ex('でも 、 窓 は 大きい です 。', 'Tetapi, {窓:jendela} {大きい:besar}.')],
        'A は B より + kata sifat = A lebih ~ daripada B.'))
    qs.append(mq('Letak benda: ' + S('机 の 上 ___|＿ 本 が あります 。').glyph(), G('に', 'で', 'を', 'へ'), 0,
        ['Benar. Tempat benda berada + に + あります. ' + ex('机 の 上 に 本 が あります 。', 'Di {上:atas} {机:meja} ada {本:buku}.'),
         'で menandai tempat kegiatan, bukan tempat keberadaan benda. ' + ex('台所 で 料理 を 作ります 。', 'Membuat {料理:masakan} di {台所:dapur}.'),
         'を menandai objek kata kerja. ' + ex('本 を 読みます 。', 'Membaca {本:buku}.'),
         'へ menandai arah tujuan gerakan. ' + ex('庭 へ 行きます 。', 'Pergi ke {庭:halaman}.')],
        'Tempat + に + benda + が + あります / います.'))
    qs.append(mq('Hewan atau benda? ' + S('庭 に 犬 が ___|＿ 。').glyph(), ['います', 'あります', 'です', 'ます'], 0,
        ['Benar. Makhluk hidup (orang, hewan) memakai います. ' + ex('猫 は ベッド の 上 に います 。', '{猫:Kucing} ada di {上:atas} {ベッド:tempat tidur}.'),
         'あります dipakai untuk benda mati dan tumbuhan. ' + ex('窓 の 隣 に 時計 が あります 。', 'Di {隣:sebelah} {窓:jendela} ada {時計:jam}.'),
         'です tidak menyatakan keberadaan di tempat. ' + ex('猫 は 白い です 。', '{猫:Kucing} itu {白い:putih}.'),
         'ます bukan kata kerja lengkap; harus ada akar kata kerja di depannya.'],
        '犬 / 猫 / 人 → います; 机 / 本 / 時計 → あります.'))
    qs.append(mq('Benda mati: ' + S('窓 の 隣 に 時計 が ___|＿ 。').glyph(), ['あります', 'います', 'ありません', 'いません'], 0,
        ['Benar. 時計 benda mati, jadi あります; kalimat menyatakan jam ada di sebelah jendela. ' + ex('窓 の 隣 に 時計 が あります 。', 'Di {隣:sebelah} {窓:jendela} ada {時計:jam}.'),
         'います hanya untuk makhluk hidup. ' + ex('庭 に 犬 が います 。', 'Di {庭:halaman} ada {犬:anjing}.'),
         'ありません berarti tidak ada; arti kalimat berubah. ' + ex('部屋 に テレビ が ありません 。', 'Di {部屋:kamar} tidak ada {テレビ:televisi}.'),
         'いません berarti (makhluk hidup) tidak ada; untuk benda mati salah. ' + ex('台所 に 母 が いません 。', 'Di {台所:dapur} {母:ibu} tidak ada.')],
        'Dua pertanyaan: ada atau tidak ada, lalu benda hidup atau mati.'))
    qs.append(mq('Menanyakan letak: “Di mana jamku?”', G('時計 は どこ に あります か 。', '時計 は 何 に あります か 。', '時計 は いくら に あります か 。', 'どこ は 時計 が あります か 。'), 0,
        ['Benar. Benda + は + どこ + に あります か. ' + ex('傘 は どこ に あります か 。', '{傘:Payung} ada di mana?'),
         '何 menanyakan “apa”; bukan tempat. ' + ex('机 の 上 に 何 が あります か 。', 'Di {上:atas} {机:meja} ada {何:apa}?'),
         'いくら menanyakan harga, bukan letak.',
         'Urutan terbalik: どこ harus berdiri sebelum に.'],
        'どこ = di mana; 何 = apa. Pertanyaan letak: A は どこ に あります か.'))
    qs.append(mq('Susunan yang benar: “Di bawah tempat tidur ada buku.”', G('ベッド の 下 に 本 が あります 。', '本 が ベッド の 下 に あります 。', 'ベッド に 下 の 本 が あります 。', '下 ベッド の に あります 本 が 。'), 0,
        ['Benar. Tempat (ベッド の 下) + に + benda + が + あります. ' + ex('机 の 上 に 本 が あります 。', 'Di {上:atas} {机:meja} ada {本:buku}.'),
         'Susunan ini tidak dipakai di kelas; pola dasarnya menyebut tempat lebih dulu, baru bendanya.',
         'の menyambung ベッド dan 下 sehingga urutannya harus ベッド の 下, bukan 下 の.',
         'Kata kerja あります harus di akhir kalimat dan が mengikuti benda 本.'],
        'Pola: benda A の posisi に benda B が あります.'))
    mcq = dict(t='mcq', title='Pilihan ganda: cuaca (どう, が 降ります, ですから, より) dan letak (に あります / います)', instr='Pilih satu jawaban.', qs=qs)
    fills = []

    def fl(dsl, hint, ans, show, e, tip=None):
        d = dict(q=S(dsl).glyph(), ans=ans, show=show, e=e, hint=hint)
        if tip: d['tip'] = tip
        fills.append(d)
    fl('寒い です ___|＿ 、 コート を 着ます 。', 'karena; hiragana atau romaji', ['から', 'kara'], 'から (kara)', 'ですから = karena. ' + ex('雨 です から 、 傘 を 使います 。', 'Karena {雨:hujan}, memakai {傘:payung}.'))
    fl('今日 は 雨 ___|＿ 降ります 。', 'partikel subjek cuaca; hiragana atau romaji', ['が', 'ga'], 'が (ga)', 'Cuaca sebagai subjek: が. ' + ex('雪 が 降ります 。', '{雪:Salju} {降ります:turun}.'))
    fl('部屋 の ___|＿ に ベッド が あります 。', 'dalam; kana, romaji, atau kanji', ['なか', 'naka', '中'], 'なか naka (中)', '部屋 の 中 = di dalam kamar. ' + ex('部屋 の 中 に いす が あります 。', 'Di {中:dalam} {部屋:kamar} ada {いす:kursi}.'))
    fl('庭 に 猫 が ___|＿ 。', 'ada (hewan); hiragana atau romaji', ['います', 'imasu'], 'います imasu', 'Hewan memakai います. ' + ex('庭 に 犬 が います 。', 'Di {庭:halaman} ada {犬:anjing}.'))
    fl('机 の 上 に 本 ___|＿ 時計 が あります 。', 'dan (menghubungkan benda); hiragana atau romaji', ['と', 'to'], 'と (to)', 'と menghubungkan dua benda: 本 と 時計. ' + ex('机 の 上 に 本 と 時計 が あります 。', 'Di {上:atas} {机:meja} ada {本:buku} dan {時計:jam}.'))
    return [mcq, dict(t='fill', title='Isian: partikel dan pola minggu ini', instr='Ketik hiragana atau romaji, lalu Periksa.', qs=fills)]
