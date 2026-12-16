"""Grammar+Writing-29 Jepang JLPT N5 (Kamis 17 Des 2026): belanja di toko dan konbini.
Pola utama: いくら です か / ～円 です (+ これ・それ・あれ, この・その・あの) dan ～ を ください / ～ を 買います + hitungan ひとつ, ふたつ; pendukung: ～ が 欲しい です dan kata sifat い (安い, 高い, 大きい, 小さい) + ～ です が 、 ～ です.
Bacaan: furigana di atas kanji (toggle), romaji SELALU di bawah tiap kata (jalib8). Tambahan: 5 soal Kalimat Vocab."""
import sys, os, re, json
sys.path.insert(0, os.path.dirname(__file__))
import jalib
from jalib import jdump, shell_data_page, HL_CSS, esc_attr  # noqa
from jalib8 import Sent8, JA8_CSS

ROOT = '/home/claude/vocab-1'
OUT = ROOT + '/grammar-writing-29/2026-12/grammar-writing-29_kamis_17_12_2026.html'
SHELL = ROOT + '/grammar-writing-9/2026-12/grammar-writing-9_kamis_3_12_2026.html'

jalib.PLAIN.update({'～': '', 'で': 'de', 'へ': 'e', 'から': 'kara', 'まで': 'made', '＿＿＿': '', 'この': 'kono', 'その': 'sono', 'あの': 'ano', 'どの': 'dono', 'ありません': 'arimasen', 'しか': 'shika'})
jalib.LEX.update({
    '何': ('なに', 'nani'), '円': ('えん', 'en'), '今日': ('きょう', 'kyou'), '友だち': ('ともだち', 'tomodachi'), '人': ('ひと', 'hito'), '家': ('いえ', 'ie'), '私': ('わたし', 'watashi'), '母': ('はは', 'haha'), '駅': ('えき', 'eki'), '前': ('まえ', 'mae'),
    '行きます': ('いきます', 'ikimasu'), '行く': ('いく', 'iku'), '来ます': ('きます', 'kimasu'), '見ます': ('みます', 'mimasu'), '見ません': ('みません', 'mimasen'), '食べます': ('たべます', 'tabemasu'), '飲みます': ('のみます', 'nomimasu'),
    '本': ('ほん', 'hon'), '好き': ('すき', 'suki'), '日曜日': ('にちようび', 'nichiyoubi'), '土曜日': ('どようび', 'doyoubi'), '映画': ('えいが', 'eiga'), '歌': ('うた', 'uta'), '音楽': ('おんがく', 'ongaku'), '公園': ('こうえん', 'kouen'),
    '買います': ('かいます', 'kaimasu'), '買いません': ('かいません', 'kaimasen'), '買い物': ('かいもの', 'kaimono'), '店': ('みせ', 'mise'), '安い': ('やすい', 'yasui'), '高い': ('たかい', 'takai'), 'お金': ('おかね', 'okane'), '財布': ('さいふ', 'saifu'),
    '千': ('せん', 'sen'), '全部': ('ぜんぶ', 'zenbu'), '新しい': ('あたらしい', 'atarashii'), '古い': ('ふるい', 'furui'), '服': ('ふく', 'fuku'), '靴': ('くつ', 'kutsu'), '色': ('いろ', 'iro'), '袋': ('ふくろ', 'fukuro'), '欲しい': ('ほしい', 'hoshii'),
    '大きい': ('おおきい', 'ookii'), '小さい': ('ちいさい', 'chiisai'), '二百': ('にひゃく', 'nihyaku'), '三百': ('さんびゃく', 'sanbyaku'), '五百': ('ごひゃく', 'gohyaku'), '八百': ('はっぴゃく', 'happyaku'), '百': ('ひゃく', 'hyaku'),
    '三千': ('さんぜん', 'sanzen'), '二千': ('にせん', 'nisen'), '三つ': ('みっつ', 'mittsu'), '二つ': ('ふたつ', 'futatsu'), '一つ': ('ひとつ', 'hitotsu'), '四つ': ('よっつ', 'yottsu'), '十': ('じゅう', 'juu'), '七百': ('ななひゃく', 'nanahyaku'),
    '三百五十': ('さんびゃくごじゅう', 'sanbyakugojuu'), '四百': ('よんひゃく', 'yonhyaku'), '二': ('に', 'ni'), '一': ('いち', 'ichi'), '三': ('さん', 'san'), '五': ('ご', 'go'), '四': ('よん', 'yon'),
    '売ります': ('うります', 'urimasu'), '言います': ('いいます', 'iimasu'), '作ります': ('つくります', 'tsukurimasu'), '時': ('じ', 'ji'),
})
jalib.KANAONLY.update({
    'ください': 'kudasai', 'おねがいします': 'onegaishimasu', 'すみません': 'sumimasen', 'ありがとうございます': 'arigatou gozaimasu', 'どこ': 'doko', 'ここ': 'koko', 'そこ': 'soko', 'あそこ': 'asoko', 'これ': 'kore', 'それ': 'sore', 'あれ': 'are', 'どれ': 'dore',
    'あります': 'arimasu', 'います': 'imasu', 'いくら': 'ikura', 'だれ': 'dare', 'わたし': 'watashi', 'です': 'desu', 'ます': 'masu', 'ません': 'masen', 'ですか': 'desuka', 'ん': 'n', 'い': 'i', 'じゃ': 'ja', 'でも': 'demo', 'そして': 'soshite',
    'ひとつ': 'hitotsu', 'ふたつ': 'futatsu', 'みっつ': 'mittsu', 'よっつ': 'yottsu', 'とても': 'totemo', 'ちょっと': 'chotto', 'もっと': 'motto', 'トイレ': 'toire', 'パン': 'pan', 'おにぎり': 'onigiri', 'コンビニ': 'konbini', 'レジ': 'reji', 'シャツ': 'shatsu',
    'りんご': 'ringo', 'カレー': 'karee', 'ジュース': 'juusu', 'お茶': 'ocha', 'ペン': 'pen', 'ノート': 'nooto', 'どんな': 'donna', 'いい': 'ii', 'はい': 'hai', 'いいえ': 'iie', 'ませんか': 'masenka', 'ましょう': 'mashou', 'ですが': 'desuga', 'ね': 'ne',
    'ゆか': 'yuka', 'けんた': 'kenta', 'さん': 'san', 'ください': 'kudasai', 'ください。': 'kudasai', 'いつも': 'itsumo', 'よく': 'yoku', 'ときどき': 'tokidoki', 'ぜんぶ': 'zenbu', 'おつり': 'otsuri', 'くつ': 'kutsu', 'さいふ': 'saifu', 'ふく': 'fuku', 'ほしい': 'hoshii',
    'やすい': 'yasui', 'たかい': 'takai', 'の': 'no', 'ほしいです': 'hoshiidesu', 'こんど': 'kondo', 'ちがう': 'chigau',
})
FIX = {'買います': 1, '店': 2, '買い物': 3, 'お金': 4, '財布': 5, '円': 6, '千': 7, '安い': 1, '高い': 2, '欲しい': 3, '全部': 4, '新しい': 5, '服': 6, '靴': 7, '色': 1, 'シャツ': 2, 'レジ': 3, '袋': 4, '私': 5, '母': 3,
       'いくら': 6, 'ください': 7, 'おにぎり': 1, 'パン': 2, 'りんご': 4, 'ひとつ': 5, 'ふたつ': 6, 'みっつ': 7, '小さい': 5, '大きい': 6, 'もっと': 2, 'ちょっと': 3, '二百': 7, '三百': 1, '八百': 3, '三千': 4}




def S(dsl): return Sent8(dsl, fix=FIX)


def J(dsl):
    return '<span lang="ja">%s</span>' % S(dsl).glyph()


JPRUN = re.compile(r'[぀-ヿ一-鿿～ー]+')


def _lex():
    return set(jalib.LEX) | set(jalib.KANAONLY) | set(jalib.PLAIN)


def seg(run):
    """Pecah rangkaian karakter Jepang menjadi token leksikon (greedy terpanjang)."""
    L, out, i = _lex(), [], 0
    while i < len(run):
        for j in range(len(run), i, -1):
            if run[i:j] in L: out.append(run[i:j]); i = j; break
        else: raise KeyError('tidak ada di leksikon: %r dalam %r' % (run[i:], run))
    return out


def autojp(h):
    """Bungkus teks Jepang polos (di luar glyph lang=ja) menjadi glyph berbacaan."""
    out, depth, stack = [], 0, []
    for part in re.split(r'(<[^>]+>)', h):
        if part.startswith('<'):
            if part.startswith('</'):
                if stack and stack.pop(): depth -= 1
            elif not part.endswith('/>') and not re.match(r'<(br|img|input)\b', part):
                isja = 'lang="ja"' in part
                stack.append(isja); depth += isja
            out.append(part); continue
        if depth: out.append(part); continue
        out.append(JPRUN.sub(lambda m: J(' '.join(seg(m.group(0)))), part))
    return ''.join(out)


def kw(text):
    def rep(m):
        k, t = m.group(1), m.group(2)
        if JPRUN.search(t): return J(k)
        c = FIX.get(k)
        return '<span class="hw w%d">%s</span>' % (c, t) if c else t
    return re.sub(r'\{([^:{}]+):([^{}]+)\}', rep, text)


def T(text):
    """[[dsl]] -> glyph Jepang (dengan bacaan); {kunci:teks} -> teks Indonesia berwarna kata kuncinya; sisa teks Jepang polos otomatis diberi bacaan."""
    return autojp(kw(re.sub(r'\[\[(.+?)\]\]', lambda m: J(m.group(1)), text)))


def ex(dsl, trans):
    s = S(dsl)
    return 'Contoh: %s = %s' % (J(dsl), s.tr(trans))


def art(head_dsls, mean, exs, note):
    e = ''.join('<div class="exl"><div class="zhq" lang="ja">%s</div><div class="gloss tr" lang="id">%s</div></div>' % (S(d).glyph(), S(d).tr(t)) for d, t in exs)
    heads = ' / '.join(J(d) for d in head_dsls)
    return '<article class="gp"><h4 class="gph">%s</h4><p class="mean" lang="id">%s</p><div class="exs">%s</div><p class="note" lang="id">%s</p></article>' % (heads, T(mean), e, T(note))


# ------------------------------------------------------------------ tab 1: pola
jalib.PLAIN.update({'な': 'na'})
jalib.LEX.update({'六百': ('ろっぴゃく', 'roppyaku'), '八千': ('はっせん', 'hassen'), '赤い': ('あかい', 'akai'), '青い': ('あおい', 'aoi'), '安くない': ('やすくない', 'yasukunai')})
jalib.KANAONLY.update({'おいしい': 'oishii', 'あと': 'ato', 'もっと': 'motto'})


# ------------------------------------------------------------------ tab 1: pola
def kata_hari_ini():
    rows = [
        ('買います', 'membeli', ''), ('店', 'toko', ''), ('買い物', 'belanja; barang belanjaan', ''), ('お金', 'uang', ''), ('財布', 'dompet', ''), ('円', 'yen', ''), ('千', 'seribu', ''), ('安い', 'murah', ''),
        ('高い', 'mahal; tinggi', ''), ('欲しい', 'ingin (punya benda)', ''), ('全部', 'semuanya', ''), ('新しい', 'baru', ''), ('服', 'baju; pakaian', ''), ('靴', 'sepatu', ''), ('色', 'warna', ''),
        ('シャツ', 'kemeja', 'tambahan'), ('レジ', 'kasir (mesin kasir)', 'tambahan'), ('袋', 'kantong', 'tambahan'),
        ('いくら', 'berapa (harga)', 'pernah diajarkan'), ('ください', 'tolong beri', 'pernah diajarkan'),
        ('大きい', 'besar', 'tambahan baru'), ('小さい', 'kecil', 'tambahan baru'), ('もっと', 'lebih (banyak/ ~)', 'tambahan baru'),
    ]
    out = []
    for jp, ar, tag in rows:
        out.append('<div class="exl"><div class="zhq" lang="ja">%s</div><div class="gloss" lang="id">%s%s</div></div>' % (
            S(jp).glyph(), T('{%s:%s}' % (jp, ar)) if jp in FIX else ar, (' <span class="ir">(%s)</span>' % tag) if tag else ''))
    return '<div class="exs" style="display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:8px">%s</div>' % ''.join(out)


def pola():
    a1 = art(['これ は いくら です か', '三百 円 です'],
             'Pola utama 1: menanyakan dan menyebut harga. Menanyakan: Benda + は + いくら です か (berapa harganya?). Menjawab: Angka + 円 です. これ = benda dekat pembicara, それ = dekat lawan bicara, あれ = jauh dari keduanya. Sebelum benda dipakai この / その / あの + benda (この パン = roti ini). Ratusan dan ribuan berubah bunyi: 三百 sanbyaku, 六百 roppyaku, 八百 happyaku, 三千 sanzen, 八千 hassen.',
             [('これ は いくら です か 。', 'Ini {いくら:berapa harganya}?'), ('それ は 三百 円 です 。', 'Itu {三百:300} {円:yen}.'), ('この パン は いくら です か 。', '{パン:Roti} ini {いくら:berapa}?'),
              ('あの 店 の シャツ は 二千 円 です 。', '{シャツ:Kemeja} di {店:toko} itu {二千:2000} {円:yen}.'), ('全部 で 千 円 です 。', '{全部:Semuanya} {千:seribu} {円:yen}.')],
             'Formal: [[これ は いくら です か 。]] Sehari-hari: [[これ 、 いくら ？]] (は dan です か dihilangkan). Salah umum: [[円 三百 です]] (angka dulu, baru 円: 三百 円) dan [[これ は 何 です か]] untuk menanyakan harga (何 = apa; harga = いくら).')
    a2 = art(['パン を ください', 'りんご を みっつ 買います'],
             'Pola utama 2: meminta dan membeli. Benda + を + ください = “tolong beri aku ~” (meminta di toko). Benda + を + 買います = membeli. Jumlah benda diletakkan setelah を dan sebelum kata kerja: パン を ふたつ ください (minta dua roti). Hitungan benda kecil: ひとつ 1, ふたつ 2, みっつ 3, よっつ 4. Menunjuk benda: これ を ください (minta yang ini).',
             [('これ を ください 。', '{ください:Tolong beri} aku yang ini.'), ('パン を ふたつ ください 。', '{ください:Tolong beri} aku {パン:roti} {ふたつ:dua}.'), ('りんご を みっつ 買います 。', 'Aku {買います:membeli} {りんご:apel} {みっつ:tiga}.'),
              ('新しい 靴 を 買います 。', 'Aku {買います:membeli} {靴:sepatu} {新しい:baru}.'), ('袋 を ください 。', '{ください:Tolong beri} aku {袋:kantong}.')],
             'Formal: [[パン を ふたつ ください 。]] Sehari-hari: [[これ 、 ください 。]] (を dihilangkan). Salah umum: [[パン が ください]] (benda yang diminta memakai を) dan [[パン を ください ふたつ]] (hitungan sebelum kata kerja, bukan sesudahnya).')
    a3 = art(['新しい 靴 が 欲しい です'],
             'Pola pendukung 1: ingin memiliki benda. Benda + が + 欲しい です = “ingin ~”. 欲しい adalah kata sifat い, sehingga benda yang diinginkan memakai が (bukan を). Menanyakan: 何 が 欲しい です か (kamu ingin apa?). Kata ini hanya untuk benda; untuk kegiatan ada pola lain yang dipelajari kemudian.',
             [('新しい 靴 が 欲しい です 。', 'Aku {欲しい:ingin} {靴:sepatu} {新しい:baru}.'), ('何 が 欲しい です か 。', 'Kamu {欲しい:ingin} apa?'), ('私 は 財布 が 欲しい です 。', '{私:Aku} {欲しい:ingin} {財布:dompet}.'),
              ('私 は シャツ が 欲しい です 。', '{私:Aku} {欲しい:ingin} {シャツ:kemeja}.')],
             'Formal: [[新しい 靴 が 欲しい です 。]] Sehari-hari: [[新しい 靴 、 欲しい ！]] Salah umum: [[靴 を 欲しい です]] (benda yang diinginkan memakai が) dan [[靴 が 欲しい ます]] (欲しい kata sifat い, tidak memakai ます).')
    a4 = art(['安い です が 、 小さい です', 'もっと 大きい の を ください'],
             'Pola pendukung 2: menilai barang. Kata sifat い + です: 安い (murah), 高い (mahal), 大きい (besar), 小さい (kecil), 新しい (baru). Dua penilaian yang berlawanan dihubungkan dengan が (tetapi): 安い です が 、 小さい です. Lebih ~ memakai もっと, dan の berarti “yang”: もっと 大きい の を ください (tolong beri yang lebih besar).',
             [('この シャツ は 安い です 。', '{シャツ:Kemeja} ini {安い:murah}.'), ('この 靴 は 高い です が 、 いい です 。', 'Sepatu ini {高い:mahal}, tetapi bagus.'), ('安い です が 、 小さい です 。', '{安い:Murah}, tetapi {小さい:kecil}.'),
              ('もっと 大きい の を ください 。', '{ください:Tolong beri} aku yang {もっと:lebih} {大きい:besar}.')],
             'Formal: [[この 服 は 高い です 。]] Sehari-hari: [[この 服 、 高い ！]] Salah umum: [[この 服 は 安い な です]] (kata sifat い tidak memakai な) dan [[もっと 安い を ください]] (tanpa の; yang benar もっと 安い の を ください).')
    intro = ('<h3 lang="id">Pola utama: ' + J('これ は いくら です か') + ' dan ' + J('パン を ください') + ' (belanja di toko dan konbini)</h3>'
             '<p class="instr" lang="id">Tema sama dengan Listening 30 dan Vocab 29 hari ini: belanja di toko dan konbini. Butir dasar N5: bertanya harga (いくら), menyebut harga (～ 円), meminta dan membeli (を ください / を 買います) dengan hitungan ひとつ, ふたつ, menyatakan keinginan (が 欲しい です), dan menilai barang dengan kata sifat い serta が (tetapi).</p>')
    kata = ('<h3 lang="id">Kata hari ini</h3><p class="instr" lang="id">Semua kata di bawah sama dengan Vocab 29 (bertanda tambahan: di luar 15 kata inti). Tiga kata di bagian akhir (大きい, 小さい, もっと) adalah tambahan khusus kelas ini.</p>' + kata_hari_ini())
    return intro + '<div class="exs" style="gap:12px">' + a1 + a2 + a3 + a4 + '</div>' + kata


# ------------------------------------------------------------------ tab 2: latihan
def mcq_g():
    qs = []
    def add(q, opts, ans, why, tip):
        assert len(opts) == 4 and len(why) == 4
        qs.append(dict(q=T(q), opts=[J(o) for o in opts], ans=ans, why=[T(w) for w in why], tip=T(tip)))

    add('Kamu ingin menanyakan harga benda yang kamu pegang. Kalimat yang tepat adalah …',
        ['これ は いくら です か 。', 'これ は 何 です か 。', 'これ は 円 です か 。', 'これ の いくら です か 。'], 0,
        ['Benar. Menanyakan harga: Benda + は + {いくら:いくら} です か. ' + ex('これ は いくら です か 。', 'Ini {いくら:berapa harganya}?'),
         '何 berarti “apa”, jadi kalimat ini menanyakan nama benda, bukan harga. ' + ex('これ は パン です 。', 'Ini {パン:roti}.'),
         '円 adalah satuan uang, bukan kata tanya. ' + ex('これ は 三百 円 です 。', 'Ini {三百:300} {円:yen}.'),
         'の tidak dipakai di sini; topik ditandai は. ' + ex('この パン は いくら です か 。', '{パン:Roti} ini {いくら:berapa}?')],
        'Harga = いくら.')
    add('Penjual berkata ' + J('三百 円 です 。') + ' Kalimat yang berarti “300 yen” memakai urutan …',
        ['三百 円 です 。', '円 三百 です 。', '三百 を 円 です 。', '三百 が 円 。'], 0,
        ['Benar. Angka lebih dulu, lalu satuan {円:円}. ' + ex('それ は 三百 円 です 。', 'Itu {三百:300} {円:yen}.'),
         'Satuan 円 selalu sesudah angka. ' + ex('全部 で 千 円 です 。', '{全部:Semuanya} {千:seribu} {円:yen}.'),
         'を tidak dipakai untuk menyebut harga. ' + ex('パン を ください 。', '{パン:Roti}, {ください:tolong}.'),
         'が tidak dipakai di sini. ' + ex('この シャツ は 二千 円 です 。', '{シャツ:Kemeja} ini {二千:2000} {円:yen}.')],
        'Angka + 円 + です.')
    add('Partikel yang tepat: ' + J('パン ＿＿＿ ください 。') + ' (minta roti)',
        ['を', 'が', 'で', 'は'], 0,
        ['Benar. Benda yang diminta ditandai {を:を}: パン を ください. ' + ex('パン を ください 。', '{ください:Tolong beri} aku {パン:roti}.'),
         'が dipakai pada 欲しい, bukan pada ください. ' + ex('新しい 靴 が 欲しい です 。', 'Aku {欲しい:ingin} {靴:sepatu} {新しい:baru}.'),
         'で menandai tempat kegiatan. ' + ex('パン を 買います 。', 'Aku {買います:membeli} {パン:roti}.'),
         'は menandai topik; untuk meminta benda dipakai を. ' + ex('これ を ください 。', '{ください:Tolong beri} aku yang ini.')],
        'Benda + を + ください.')
    add('Kamu minta dua roti. Kalimat yang tepat adalah …',
        ['パン を ふたつ ください 。', 'パン を ください ふたつ 。', 'パン が ふたつ ください 。', 'パン を ふたつ に ください 。'], 0,
        ['Benar. Hitungan diletakkan setelah を dan sebelum kata kerja. ' + ex('パン を ふたつ ください 。', '{ください:Tolong beri} aku {パン:roti} {ふたつ:dua}.'),
         'Hitungan tidak ditaruh sesudah ください. ' + ex('りんご を みっつ 買います 。', 'Aku {買います:membeli} {りんご:apel} {みっつ:tiga}.'),
         'が tidak dipakai untuk benda yang diminta; pakai を. ' + ex('これ を ください 。', '{ください:Tolong beri} aku yang ini.'),
         'に tidak dipakai di antara hitungan dan kata kerja. ' + ex('パン を ふたつ 買います 。', 'Aku {買います:membeli} {パン:roti} {ふたつ:dua}.')],
        'Benda + を + jumlah + kata kerja.')
    add('Kamu membeli tiga apel. Kalimat yang tepat adalah …',
        ['りんご を みっつ 買います 。', 'りんご を 買います みっつ 。', 'りんご で みっつ 買います 。', 'りんご に みっつ 買います 。'], 0,
        ['Benar. Benda + を + hitungan + {買います:買います}. ' + ex('りんご を みっつ 買います 。', 'Aku {買います:membeli} {りんご:apel} {みっつ:tiga}.'),
         'Kata kerja harus berada di akhir kalimat. ' + ex('パン を ふたつ 買います 。', 'Aku {買います:membeli} {パン:roti} {ふたつ:dua}.'),
         'で menandai tempat, bukan benda yang dibeli. ' + ex('パン を 買います 。', 'Aku {買います:membeli} {パン:roti}.'),
         'に tidak menandai benda yang dibeli. ' + ex('新しい 靴 を 買います 。', 'Aku {買います:membeli} {靴:sepatu} {新しい:baru}.')],
        '買います di akhir kalimat.')
    add('Kamu ingin sepatu baru. Kalimat yang tepat adalah …',
        ['新しい 靴 が 欲しい です 。', '新しい 靴 を 欲しい です 。', '新しい 靴 が 欲しい ます 。', '新しい 靴 に 欲しい です 。'], 0,
        ['Benar. Benda yang diinginkan + {が:が} + {欲しい:欲しい} です. ' + ex('新しい 靴 が 欲しい です 。', 'Aku {欲しい:ingin} {靴:sepatu} {新しい:baru}.'),
         'を dipakai dengan kata kerja ます; benda yang diinginkan memakai が. ' + ex('新しい 靴 を 買います 。', 'Aku {買います:membeli} {靴:sepatu} {新しい:baru}.'),
         '欲しい adalah kata sifat い, jadi tidak memakai ます. ' + ex('この 靴 は 安い です 。', 'Sepatu ini {安い:murah}.'),
         'に tidak menandai benda yang diinginkan. ' + ex('私 は 財布 が 欲しい です 。', '{私:Aku} {欲しい:ingin} {財布:dompet}.')],
        'Ingin benda = が 欲しい です.')
    add('Temanmu bertanya ' + J('何 が 欲しい です か 。') + ' Kamu ingin dompet baru. Jawaban yang tepat adalah …',
        ['新しい 財布 が 欲しい です 。', '新しい 財布 を ください 。', '新しい 財布 が 高い です 。', '新しい 財布 を いくら です 。'], 0,
        ['Benar. Menjawab keinginan: benda + が + 欲しい です. ' + ex('私 は 財布 が 欲しい です 。', '{私:Aku} {欲しい:ingin} {財布:dompet}.'),
         'Itu permintaan kepada penjual (“tolong beri dompet baru”), bukan jawaban tentang keinginan. ' + ex('これ を ください 。', '{ください:Tolong beri} aku yang ini.'),
         '高い berarti mahal; maknanya tidak menjawab pertanyaan. ' + ex('この 靴 は 高い です 。', 'Sepatu ini {高い:mahal}.'),
         'いくら adalah kata tanya harga, bukan jawaban. ' + ex('これ は いくら です か 。', 'Ini {いくら:berapa harganya}?')],
        'Tanya 何 が 欲しい ですか → jawab ～ が 欲しい です.')
    add('Kemeja ini murah, tetapi kecil. Kalimat yang tepat adalah …',
        ['この シャツ は 安い です が 、 小さい です 。', 'この シャツ は 安い です が 、 大きい です 。', 'この シャツ は 安い な です 。', 'この シャツ は 安い です と 小さい です 。'], 0,
        ['Benar. Dua penilaian berlawanan dihubungkan dengan が: 安い です が 、 小さい です. ' + ex('安い です が 、 小さい です 。', '{安い:Murah}, tetapi {小さい:kecil}.'),
         'Kalimat ini benar secara tata bahasa tetapi artinya “murah tetapi besar”, bukan kecil. ' + ex('この 靴 は 高い です が 、 いい です 。', 'Sepatu ini {高い:mahal}, tetapi bagus.'),
         'Kata sifat い tidak memakai な. ' + ex('この シャツ は 安い です 。', '{シャツ:Kemeja} ini {安い:murah}.'),
         'と berarti “dan/bersama”, bukan “tetapi”. ' + ex('もっと 大きい の を ください 。', '{ください:Tolong beri} aku yang {もっと:lebih} {大きい:besar}.')],
        '～ です が = ～ , tetapi.')
    add('Kamu menunjuk benda yang dekat denganmu. Kata yang tepat: ' + J('＿＿＿ は いくら です か 。'),
        ['これ', 'それ', 'あれ', 'どれ'], 0,
        ['Benar. これ = benda dekat pembicara. ' + ex('これ は いくら です か 。', 'Ini {いくら:berapa harganya}?'),
         'それ = benda dekat lawan bicara. ' + ex('それ は 三百 円 です 。', 'Itu {三百:300} {円:yen}.'),
         'あれ = benda jauh dari keduanya. ' + ex('あれ は 店 です 。', 'Itu (jauh) {店:toko}.'),
         'どれ = “yang mana”, kata tanya pilihan. ' + ex('どれ が 欲しい です か 。', 'Yang mana yang kamu {欲しい:ingini}?')],
        'ko = dekat aku; so = dekat kamu; a = jauh.')
    add('Kamu ingin barang yang lebih murah. Kalimat yang tepat adalah …',
        ['もっと 安い の を ください 。', 'もっと 安い を ください 。', 'もっと 安い の が ください 。', 'もっと 安い の で ください 。'], 0,
        ['Benar. もっと + kata sifat + {の:の} (yang) + を + ください. ' + ex('もっと 大きい の を ください 。', '{ください:Tolong beri} aku yang {もっと:lebih} {大きい:besar}.'),
         'Kata sifat tidak bisa langsung diikuti を; perlu の (“yang”) untuk menggantikan benda. ' + ex('この シャツ は 安い です 。', '{シャツ:Kemeja} ini {安い:murah}.'),
         'Benda yang diminta memakai を, bukan が. ' + ex('パン を ください 。', '{ください:Tolong beri} aku {パン:roti}.'),
         'で menandai tempat atau alat, bukan benda yang diminta. ' + ex('パン を ふたつ 買います 。', 'Aku {買います:membeli} {パン:roti} {ふたつ:dua}.')],
        'もっと + kata sifat + の + を + ください.')
    return dict(t='mcq', title=T('Pilihan ganda: いくら, を ください, が 欲しい, 安い です が'), instr='Pilih satu jawaban. Pembahasan semua opsi muncul setelah menjawab.', qs=qs)


def fill_g():
    qs = []
    def add(q, ans, show, e, tip, hint='hiragana atau romaji'):
        qs.append(dict(q=T(q), ans=ans, show=T(show), e=T(e), hint=hint, tip=T(tip)))
    add(J('これ は ＿＿＿ です か 。') + ' (kata tanya harga)', ['ikura', 'いくら'], '[[いくら]] (ikura)', 'Menanyakan harga memakai {いくら:いくら}. ' + ex('これ は いくら です か 。', 'Ini {いくら:berapa harganya}?'), 'Harga = いくら.')
    add(J('この パン は 百 ＿＿＿ です 。') + ' (satuan uang)', ['en', 'えん', '円'], '[[円]] (en)', 'Satuan uang Jepang {円:円} (en). ' + ex('それ は 三百 円 です 。', 'Itu {三百:300} {円:yen}.'), 'Angka + 円.')
    add(J('パン ＿＿＿ ください 。') + ' (partikel benda yang diminta)', ['o', 'wo', 'を'], '[[を]] (o)', 'Benda yang diminta memakai を. ' + ex('パン を ください 。', '{ください:Tolong beri} aku {パン:roti}.'), 'を dibaca “o”.')
    add(J('りんご を ＿＿＿ 買います 。') + ' (tiga buah)', ['mittsu', 'みっつ', '三つ'], '[[みっつ]] (mittsu)', 'Tiga buah = {みっつ:みっつ}. ' + ex('りんご を みっつ 買います 。', 'Aku {買います:membeli} {りんご:apel} {みっつ:tiga}.'), 'ひとつ, ふたつ, みっつ, よっつ.')
    add(J('新しい 靴 ＿＿＿ 欲しい です 。') + ' (partikel benda yang diinginkan)', ['ga', 'が'], '[[が]] (ga)', 'Benda yang diinginkan memakai が. ' + ex('新しい 靴 が 欲しい です 。', 'Aku {欲しい:ingin} {靴:sepatu} {新しい:baru}.'), '欲しい → が.')
    add(J('この 服 は ＿＿＿ です 。') + ' (mahal)', ['takai', 'たかい', '高い'], '[[高い]] (takai)', 'Mahal = {高い:高い}. ' + ex('この 靴 は 高い です が 、 いい です 。', 'Sepatu ini {高い:mahal}, tetapi bagus.'), '高い (takai) lawan 安い (yasui).')
    return dict(t='fill', title='Isian', instr='Ketik jawaban lalu tekan Periksa. Hiragana, kanji, atau romaji diterima.', qs=qs)


# ------------------------------------------------------------------ tab 3: writing
def writing():
    model_dsl = ['すみません 、 この パン は いくら です か 。', 'ちょっと 高い です が 、 おいしい です 。', 'パン を ふたつ ください 。', 'あと 、 袋 を ください 。', '全部 で 三百 円 です か 。']
    tr = ['Permisi, berapa harga roti ini?', 'Agak mahal, tetapi enak.', 'Tolong beri aku dua roti.', 'Lalu, tolong beri aku kantong.', 'Totalnya 300 yen, ya?']
    model = '<br>'.join('<span lang="ja">%s</span><br><span class="ir" lang="id">%s</span>' % (S(d).glyph(), t) for d, t in zip(model_dsl, tr))
    prompt = ('Kamu sedang membeli sesuatu di konbini atau toko. Tulis 3 sampai 6 kalimat sederhana sebagai pembeli: (1) tanyakan harga dengan ' + J('～ は いくら です か') + ', (2) minta barang dengan ' + J('～ を ください') + ' atau beli dengan ' + J('～ を 買います') + ' dan sebut jumlahnya (' + J('ひとつ') + ', ' + J('ふたつ') + ', ' + J('みっつ') + '), '
              '(3) nilai barang dengan kata sifat ' + J('安い') + ' / ' + J('高い') + ' / ' + J('大きい') + ' / ' + J('小さい') + ' (boleh ' + J('～ です が 、 ～ です') + '), dan (4) bila mau, nyatakan keinginan dengan ' + J('～ が 欲しい です') + '. Boleh hiragana saja; kanji seperti 円, 店, 買います, 高い boleh dipakai. Setiap kalimat diakhiri 。 atau ？.')
    copy = ('Tingkat: JLPT N5 (Jepang, Fase 1)\nKelas: Grammar+Writing 29, Kamis 17 Desember 2026\nSoal: Kamu sedang membeli sesuatu di konbini atau toko. Tulis 3 sampai 6 kalimat sederhana sebagai pembeli: (1) tanyakan harga dengan ～は いくら ですか, (2) minta barang dengan ～を ください atau beli dengan ～を 買います dan sebut jumlahnya (ひとつ, ふたつ, みっつ), '
            '(3) nilai barang dengan kata sifat 安い / 高い / 大きい / 小さい (boleh ～ですが、～です), (4) bila mau, nyatakan keinginan dengan ～が 欲しいです.\n\nJawaban saya:\n{{ANSWER}}\n\n'
            'Tolong koreksi jawaban saya: tunjukkan setiap kesalahan beserta alasannya, tuliskan versi perbaikannya (kana plus romaji), beri skor per kriteria (isi, pola, kosakata, tulisan dan tanda baca), dan beri 3 catatan prioritas untuk latihan berikutnya.')
    return dict(t='writing', title='Writing: belanja di konbini', level='JLPT N5: 3 sampai 6 kalimat sederhana', prompt=autojp(prompt), placeholder='Tulis jawabanmu di sini (hiragana atau kanji).',
                checks=[dict(label='3 sampai 6 kalimat', kind='sent', min=3, max=6),
                        dict(label='Menanyakan harga dengan ' + J('いくら'), kind='re', re='いくら|ikura'),
                        dict(label='Ada ' + J('を') + ' + ' + J('ください') + ' atau ' + J('買います'), kind='re', re='(を|wo|o ).*(ください|kudasai|買います|かいます|kaimasu)'),
                        dict(label='Menyebut jumlah (' + J('ひとつ') + ', ' + J('ふたつ') + ', ' + J('みっつ') + ')', kind='re', re='ひとつ|ふたつ|みっつ|よっつ|一つ|二つ|三つ|四つ|hitotsu|futatsu|mittsu|yottsu'),
                        dict(label='Ada kata sifat ' + J('安い') + ' / ' + J('高い') + ' / ' + J('大きい') + ' / ' + J('小さい'), kind='re', re='安い|高い|大きい|小さい|やすい|たかい|おおきい|ちいさい|yasui|takai|ookii|chiisai'),
                        dict(label='Diakhiri tanda baca 。 ！ ？', kind='end')],
                model=model,
                rubric=[autojp(r) for r in ['Isi (2 poin): menanyakan harga, meminta atau membeli barang dengan jumlah, dan menilai barang.',
                        'Pola (2 poin): ～ は いくら です か; ～ を ください / 買います; hitungan setelah を; ～ が 欲しい です; ～ です が 、 ～ です (bukan ～ が ください).',
                        'Kosakata (1 poin): memakai kata dari kelas hari ini (買います, 店, お金, 財布, 円, 安い, 高い, 欲しい, 全部, 新しい, 服, 靴, 色).',
                        'Tulisan dan tanda baca (1 poin): hiragana/kanji tepat, setiap kalimat diakhiri 。 atau ？.']],
                copy=copy)


# ------------------------------------------------------------------ tab 4: kalimat vocab (5 soal)
KAL = [
 dict(sf='買います', ar='membeli', cls='kata kerja', ctx='Ceritakan bahwa kamu membeli onigiri di konbini.', re='買います|かいます|kaimasu|買い|かい', minc=8,
      model='コンビニ で おにぎり を 買います 。', tr='Aku {買います:membeli} onigiri di konbini.', note='Benda + を + 買います; tempat belanja ditandai で.', err='コンビニ を 買います (tempat membeli memakai で; yang benar コンビニで 買います).'),
 dict(sf='財布', ar='dompet', cls='kata benda', ctx='Ceritakan bahwa dompetmu ada di rumah.', re='財布|さいふ|saifu', minc=7,
      model='私 の 財布 は 家 に あります 。', tr='{財布:Dompet}ku ada di rumah.', note='Pemilik + の + benda. Benda mati yang ada memakai あります (bukan います).', err='財布 は 家 に います (benda mati memakai あります, bukan います).'),
 dict(sf='安い', ar='murah', cls='kata sifat い', ctx='Ceritakan bahwa roti di konbini itu murah.', re='安い|やすい|yasui|安|やす', minc=7,
      model='コンビニ の パン は 安い です 。', tr='Roti di konbini {安い:murah}.', note='Kata sifat い + です. Bentuk negatif: 安くない です (tidak murah).', err='この パン は 安い な です (kata sifat い tidak memakai な).'),
 dict(sf='欲しい', ar='ingin (punya benda)', cls='kata sifat い', ctx='Ceritakan bahwa kamu ingin baju (atau sepatu) baru.', re='欲しい|ほしい|hoshii', minc=7,
      model='新しい 服 が 欲しい です 。', tr='Aku {欲しい:ingin} {服:baju} {新しい:baru}.', note='Benda + が + 欲しい です. 欲しい kata sifat い, jadi tidak ada ます.', err='服 を 欲しい です (benda yang diinginkan memakai が, bukan を).'),
 dict(sf='全部', ar='semuanya', cls='kata keterangan', ctx='Tanyakan kepada penjual berapa total semua belanjaanmu.', re='全部|ぜんぶ|zenbu', minc=6,
      model='全部 で いくら です か 。', tr='{全部:Semuanya} {いくら:berapa} harganya?', note='全部 で = jumlah seluruhnya; で di sini berarti “jumlahnya”.', err='全部 いくら 円 です か (いくら sudah berarti “berapa yen”; jangan menambah 円).'),
]
for k in KAL:
    k['sent'] = k['model']


def kalimat():
    items = []
    plain = ''
    for i, k in enumerate(KAL, 1):
        v = S(k['sf'])
        col = next((t['col'] for t in v.toks if t['col']), 1)
        wh = v.glyph() + ' <span lang="id">· %s <span class="ir">(%s)</span></span>' % (k['ar'], autojp(k['cls']))
        ms = S(k['model'])
        try:
            trh = ms.tr(k['tr'])
        except KeyError:
            trh = re.sub(r'\{([^:{}]+):([^{}]+)\}', r'\2', k['tr'])
        items.append(dict(sf=k['sf'], lab=v.glyph(), wh=wh, ctx=k['ctx'], re=k['re'], minc=k['minc'],
                          model='<span lang="ja">%s</span><br><span class="ir" lang="id">%s</span>' % (ms.glyph(), trh),
                          note=autojp(k['note']), err=autojp(k['err']), plain='%s (%s, %s)' % (k['sf'], k['ar'], k['cls'])))
    allowed = '日一国人年大十二本中長出三時行見月後前生五間上東四今金九入学高円子外八六下来気小七山話女北午百書先名川千水半男西電校語土木聞食車何南万毎白天母火右読友左休父雨' + '駅切符道近遠隣角交番乗降曲郵便局銀歩私分' + '買店物財布円安高欲全部新服靴色袋家'
    head = ('Tingkat: JLPT N5 (Jepang, Fase 1)\nKelas: Grammar+Writing 29, Kamis 17 Desember 2026 (tema Belanja di Toko dan Konbini)\n'
            'Latihan: buat SATU kalimat sederhana (N5) dalam bahasa Jepang untuk tiap kata vocab hari ini (boleh memakai pola grammar hari ini).\n')
    tail = ('\nTolong koreksi tiap kalimat saya: tunjukkan kesalahan beserta alasannya, tuliskan versi perbaikannya (kana plus romaji), beri skor per kriteria (kata target dipakai dengan tepat, pola dan urutan kata, kosakata N5, tulisan dan tanda baca), '
            'lalu beri 3 catatan prioritas untuk latihan berikutnya.')
    return dict(t='kalimat', title='Buat kalimat dari vocab hari ini', level='JLPT N5: 5 kalimat, satu kata per soal',
                intro=autojp('Tulis SATU kalimat bahasa Jepang yang memakai kata target di tiap soal. Boleh juga memakai pola grammar hari ini (いくら です か, を ください, を 買います, が 欲しい です, kata sifat い). Cek mandiri hanya berupa centang per kriteria karena kalimat bebas tidak bisa dinilai benar/salah mutlak; hasil lengkapnya dikoreksi Claude lewat tombol salin di bawah.'),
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
    var ta=el('textarea','wr');ta.setAttribute('aria-label','Kalimatmu '+(i+1));ta.placeholder='Tulis satu kalimat dengan kata target di atas...';ta.rows=2;box.appendChild(ta);tas.push(ta);
    var cnt=el('p','sub','');box.appendChild(cnt);
    var labels=['Memakai kata target '+it.lab,'Kalimat lengkap (minimal '+it.minc+' karakter kana atau kanji)','Diakhiri tanda baca (。！？)','Ditulis dengan kana atau kanji, tidak ada kata romaji kosong','Kanji hanya yang sudah diajarkan (peringatan lembut)'];
    var ul=el('ul','ck');labels.forEach(function(l){ul.appendChild(el('li',null,l))});box.appendChild(ul);
    function run(){
      var t=ta.value;var jc=t.match(/[぀-ヿ一-鿿]/g)||[];cnt.textContent=jc.length+' karakter kana/kanji';
      var kj=(t.match(/[一-鿿]/g)||[]);
      var unk=kj.filter(function(c,j){return b.allowed.indexOf(c)<0&&kj.indexOf(c)===j});
      var res=[new RegExp(it.re).test(t),jc.length>=it.minc,/[。！？!?]\s*$/.test(t.trim()),jc.length>0&&!/[A-Za-z]{2,}/.test(t),unk.length===0];
      res.forEach(function(ok,k){var li=ul.children[k];li.className=t.trim()?(ok?'ok':'no'):'';});
      ul.children[4].textContent=labels[4]+(unk.length&&t.trim()?': di luar daftar kelas → '+unk.join(' '):'');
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


# ------------------------------------------------------------------ build
EXTRA_CSS = """
/* Jepang aturan 7 Des 2026: romaji selalu terlihat di bawah teks (juga di PDF), furigana di atas kanji */
body.nofg .fg{visibility:hidden}
.mean .g .h,.note .g .h,.instr .g .h,.qa p .g .h,.qa li .g .h,.summary .g .h,.blk p .g .h{font-size:1.02em}
.mean .g,.note .g,.instr .g,.qa p .g,.qa li .g,.blk p .g{margin-block:0}
.mean .g .fg,.note .g .fg,.instr .g .fg,.qa p .g .fg,.qa li .g .fg,.blk p .g .fg{font-size:.5em}
@media print{body .c .p .pr{display:block!important}body.nofg .fg{visibility:visible}}
"""


def build():
    data = {'tabs': [{'id': 'pola', 'label': '1 · Pola', 'blocks': [{'t': 'html', 'html': autojp(pola())}]},
                     {'id': 'latihan', 'label': '2 · Latihan', 'blocks': [mcq_g(), fill_g()]},
                     {'id': 'writing', 'label': '3 · Writing', 'blocks': [writing()]},
                     {'id': 'kalimat', 'label': '4 · Kalimat Vocab', 'blocks': [kalimat()]}]}
    sub = ('Fase 1, Kamis 17 Desember 2026. Pola utama menanyakan harga dengan “wa ikura desu ka” dan “... en desu”, meminta dan membeli dengan “o kudasai” / “o kaimasu” plus hitungan “hitotsu, futatsu, mittsu”; pola pendukung “ga hoshii desu” dan kata sifat い dengan “desu ga”. '
           'Tema sama dengan Listening 30 dan Vocab 29 hari ini (belanja di toko dan konbini). Latihan, tugas Writing, lalu 5 soal membuat kalimat dari vocab hari ini.')
    how = ['Baca tab Pola: rumus, contoh, pasangan Formal dan Sehari-hari. Romaji selalu tampil di bawah teks Jepang; tombol Furigana mengatur kana kecil di atas kanji.',
           'Kerjakan Latihan (pilihan ganda dan isian). Setiap jawaban salah dibahas: kenapa salah, jawaban benar, contoh, dan tip.',
           'Tulis jawaban di tab Writing dan tab Kalimat Vocab, lihat cek mandiri, lalu salin dan tempel ke Project koreksi Writing di aplikasi Claude.']
    footer = ('Sumber/acuan: pola dasar JLPT N5 (いくら dan ～ 円, ～ を ください / 買います, hitungan ひとつ, ふたつ, ～ が 欲しい です, kata sifat い dan ～ です が; jenis soal mengacu pada pola latihan umum seperti isi partikel dan pilih bentuk; soal dan contoh ditulis sendiri). '
              'Kosakata dan bacaan dicek ke JMdict (EDRDG) dan daftar N5 Tanos; kanji di luar 79 kanji N5 diberi furigana. Kata bertanda tambahan berada di luar daftar inti. Kelas dibuat dengan bantuan Claude.')
    footer = autojp(footer)
    jalib.shell_data_page(SHELL, OUT, 'Grammar+Writing 29 · Jepang JLPT N5 · Belanja di Toko dan Konbini', 'Grammar+Writing 29: Jepang JLPT N5 · Belanja di Toko dan Konbini', sub, how, footer, data)
    s = open(OUT, encoding='utf-8').read()
    tools = ('<div class="tools"><span class="score" id="sumscore">Skor total 0 dari 0</span>'
             '<button type="button" class="btn" data-tog="nofg" data-l="Furigana" aria-pressed="true">Furigana: On</button>'
             '<button type="button" class="btn" data-tog="notr" data-l="Terjemahan" aria-pressed="true">Terjemahan: On</button></div>')
    s = re.sub(r'<div class="tools">.*?</div>', lambda _: tools, s, count=1, flags=re.S)
    s = s.replace('<body class="noromaji">', '<body>')
    s = s.replace('</style>', JA8_CSS + EXTRA_CSS + '</style>', 1)
    a = "var tabs=D.tabs;"
    assert a in s
    s = s.replace(a, KALIMAT_JS + a, 1)
    b = "else if(b.t==='writing')writing(card,b);"
    assert b in s
    s = s.replace(b, b + "else if(b.t==='kalimat')kalimat(card,b);", 1)
    open(OUT, 'w', encoding='utf-8').write(s)
    print('ok', OUT, len(s))


if __name__ == '__main__':
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    build()
