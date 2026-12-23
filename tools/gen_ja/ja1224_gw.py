"""Grammar+Writing-39 Jepang JLPT N5 (Kamis 24 Des 2026): rumah dan kamar.
Pola utama: ～ に ～ が あります / います, ～ の 上 / 下 / 中 に; pendukung: ～ は どこ に あります か / 何, ～ と ～.
Bacaan: furigana di atas kanji (toggle), romaji SELALU di bawah tiap kata (jalib8). Tambahan: 5 soal Kalimat Vocab."""
import sys, os, re, json
sys.path.insert(0, os.path.dirname(__file__))
import jalib
from jalib import jdump, shell_data_page, HL_CSS, esc_attr  # noqa
from jalib8 import Sent8, JA8_CSS

ROOT = '/home/claude/work-ja'
OUT = ROOT + '/grammar-writing-39/2026-12/grammar-writing-39_kamis_24_12_2026.html'
SHELL = ROOT + '/grammar-writing-9/2026-12/grammar-writing-9_kamis_3_12_2026.html'

jalib.PLAIN.update({'～': '', 'で': 'de', 'へ': 'e', 'から': 'kara', 'まで': 'made', '＿＿＿': '', 'この': 'kono', 'その': 'sono', 'あの': 'ano', 'どの': 'dono', 'ありません': 'arimasen', 'しか': 'shika'})
FIX = {'部屋': 1, '台所': 2, '窓': 3, '机': 4, 'いす': 5, 'ベッド': 6, 'テレビ': 7, '時計': 1, '庭': 2, '上': 3, '下': 7, '中': 6, '後ろ': 6, '広い': 7, '猫': 1, '犬': 5, '電気': 7, '冷蔵庫': 4,
       '私': 5, '小さい': 3, '母': 3, '外': 5, '本': 1, '隣': 6, '家': 4, '前': 2, 'お茶': 2, '公園': 4, '肉': 3, '卵': 4, '何': 2, 'どこ': 3}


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
jalib.PLAIN.update({'な': 'na', 'ます': 'masu', 'ない': 'nai', 'を': 'o', 'が': 'ga', 'に': 'ni', 'で': 'de', 'へ': 'e', 'と': 'to', 'の': 'no', 'から': 'kara', 'より': 'yori'})
jalib.LEX.update({
    '部屋': ('へや', 'heya'), '台所': ('だいどころ', 'daidokoro'), '窓': ('まど', 'mado'), '机': ('つくえ', 'tsukue'), '時計': ('とけい', 'tokei'), '庭': ('にわ', 'niwa'), '上': ('うえ', 'ue'), '下': ('した', 'shita'),
    '中': ('なか', 'naka'), '後ろ': ('うしろ', 'ushiro'), '広い': ('ひろい', 'hiroi'), '猫': ('ねこ', 'neko'), '犬': ('いぬ', 'inu'), '電気': ('でんき', 'denki'), '冷蔵庫': ('れいぞうこ', 'reizouko'), '隣': ('となり', 'tonari'),
    '前': ('まえ', 'mae'), '外': ('そと', 'soto'), '家': ('いえ', 'ie'), '私': ('わたし', 'watashi'), '本': ('ほん', 'hon'), '母': ('はは', 'haha'), '公園': ('こうえん', 'kouen'), '何': ('なに', 'nani'), 'お茶': ('おちゃ', 'ocha'),
    '小さい': ('ちいさい', 'chiisai'), '大きい': ('おおきい', 'ookii'), '好き': ('すき', 'suki'), '狭い': ('せまい', 'semai'), '木': ('き', 'ki'), '肉': ('にく', 'niku'), '卵': ('たまご', 'tamago'), '魚': ('さかな', 'sakana'),
    '今日': ('きょう', 'kyou'), '明日': ('あした', 'ashita'), '朝': ('あさ', 'asa'), '見ます': ('みます', 'mimasu'), '買います': ('かいます', 'kaimasu'), '食べます': ('たべます', 'tabemasu'), '行きます': ('いきます', 'ikimasu'),
    '来ます': ('きます', 'kimasu'), '入ります': ('はいります', 'hairimasu'), '走ります': ('はしります', 'hashirimasu'), '寝ます': ('ねます', 'nemasu'), '作ります': ('つくります', 'tsukurimasu'), '料理': ('りょうり', 'ryouri'),
    '毎日': ('まいにち', 'mainichi'), '友だち': ('ともだち', 'tomodachi'), '海': ('うみ', 'umi'), '人': ('ひと', 'hito'), '男': ('おとこ', 'otoko'), '女': ('おんな', 'onna'), '駅': ('えき', 'eki'), '店': ('みせ', 'mise'),
    '高い': ('たかい', 'takai'), '安い': ('やすい', 'yasui'), '近い': ('ちかい', 'chikai'), '遠い': ('とおい', 'tooi'), '新しい': ('あたらしい', 'atarashii'), '古い': ('ふるい', 'furui'), '空': ('そら', 'sora'), '雨': ('あめ', 'ame'),
    '降ります': ('ふります', 'furimasu'), '音楽': ('おんがく', 'ongaku'), '聞きます': ('ききます', 'kikimasu'), '休みます': ('やすみます', 'yasumimasu'), '一': ('いち', 'ichi'), '二': ('に', 'ni'), '三': ('さん', 'san'), '五千円': ('ごせんえん', 'gosen-en'), '三千円': ('さんぜんえん', 'sanzen-en'),
})
jalib.KANAONLY.update({'おいしい': 'oishii', 'あと': 'ato', 'もっと': 'motto', 'どう': 'dou', 'どうして': 'doushite', 'します': 'shimasu', 'ぼく': 'boku', 'みんな': 'minna', 'いっしょ': 'issho', 'だ': 'da', 'する': 'suru',
                       'あります': 'arimasu', 'います': 'imasu', 'いません': 'imasen', 'ある': 'aru', 'いる': 'iru', 'ない': 'nai', 'どこ': 'doko', 'ここ': 'koko', 'そこ': 'soko', 'あそこ': 'asoko', 'いす': 'isu', 'ベッド': 'beddo',
                       'テレビ': 'terebi', 'たくさん': 'takusan', 'カレー': 'karee', 'とても': 'totemo', 'でも': 'demo', 'じゃ': 'ja', 'ちょっと': 'chotto', 'いくら': 'ikura', 'ください': 'kudasai', 'はい': 'hai', 'いいえ': 'iie',
                       'コンビニ': 'konbini', 'ホテル': 'hoteru', 'ごはん': 'gohan', 'ありがとう': 'arigatou', 'うち': 'uchi', 'ひとつ': 'hitotsu', 'ふたつ': 'futatsu', 'みっつ': 'mittsu', 'まず': 'mazu', 'いえ': 'ie', 'うえ': 'ue', 'した': 'shita', 'なか': 'naka', 'まえ': 'mae', 'うしろ': 'ushiro', 'となり': 'tonari', 'そと': 'soto', 'ひろい': 'hiroi', 'せまい': 'semai', 'まど': 'mado', 'ねこ': 'neko', 'いぬ': 'inu', 'へや': 'heya', 'だいどころ': 'daidokoro', 'にわ': 'niwa', 'つくえ': 'tsukue', 'とけい': 'tokei', 'でんき': 'denki', 'れいぞうこ': 'reizouko', 'ないです': 'naidesu', 'い': 'i', 'ー': '-', 'ませ': 'mase', 'ん': 'n', 'だれ': 'dare', 'この': 'kono', 'その': 'sono', 'あの': 'ano', 'ない': 'nai', 'ね': 'ne', 'よ': 'yo', 'か': 'ka', 'ある': 'aru', 'きょう': 'kyou', 'あした': 'ashita', 'やすみます': 'yasumimasu'})


def kata_hari_ini():
    rows = [
        ('部屋', 'kamar', ''), ('台所', 'dapur', ''), ('窓', 'jendela', ''), ('机', 'meja', ''), ('いす', 'kursi', ''), ('ベッド', 'tempat tidur', ''), ('テレビ', 'televisi', ''), ('時計', 'jam', ''),
        ('庭', 'halaman', ''), ('上', 'atas', ''), ('下', 'bawah', ''), ('中', 'dalam', ''), ('後ろ', 'belakang', ''), ('広い', 'luas', ''), ('猫', 'kucing', ''),
        ('犬', 'anjing', 'tambahan'), ('電気', 'lampu; listrik', 'tambahan'), ('冷蔵庫', 'kulkas', 'tambahan'),
        ('前', 'depan', 'pernah diajarkan'), ('隣', 'sebelah', 'pernah diajarkan'), ('外', 'luar', 'pernah diajarkan'), ('どこ', 'di mana', 'pernah diajarkan'),
        ('何', 'apa', 'pernah diajarkan'), ('あります', 'ada (benda)', 'pernah diajarkan'), ('います', 'ada (hidup)', 'pola baru'), ('～ と ～', 'A dan B', 'pola baru'),
    ]
    out = []
    for jp, ar, tag in rows:
        if jp.startswith('～'): glyph = J('～ と ～')
        else: glyph = S(jp).glyph()
        out.append('<div class="exl"><div class="zhq" lang="ja">%s</div><div class="gloss" lang="id">%s%s</div></div>' % (
            glyph, T('{%s:%s}' % (jp, ar)) if jp in FIX else ar, (' <span class="ir">(%s)</span>' % tag) if tag else ''))
    return '<div class="exs" style="display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:8px">%s</div>' % ''.join(out)


def pola():
    a1 = art(['部屋 に ベッド が あります', '庭 に 猫 が います'],
             'Pola utama 1: menyatakan keberadaan. Tempat + に + Benda + が + あります (benda mati, tumbuhan) atau います (orang, hewan). Negatif: ありません dan いません. Benda yang baru disebut ditandai が; benda yang sudah dikenal atau dijadikan topik ditandai は: お茶 は ありません (tehnya tidak ada).',
             [('部屋 に ベッド が あります 。', 'Di {部屋:kamar} ada {ベッド:tempat tidur}.'), ('庭 に 猫 が います 。', 'Di {庭:halaman} ada {猫:kucing}.'), ('台所 に 母 が います 。', 'Di {台所:dapur} ada {母:ibu}.'),
              ('冷蔵庫 の 中 に お茶 は ありません 。', 'Di dalam {冷蔵庫:kulkas} tidak ada {お茶:teh}.'), ('庭 に 犬 は いません 。', 'Di {庭:halaman} tidak ada {犬:anjing}.')],
             'Formal: [[机 の 上 に 本 が あります 。]] Sehari-hari: [[机 の 上 に 本 、 ある よ 。]] Salah umum: [[庭 に 猫 が あります]] (hewan dan orang memakai います, bukan あります) dan [[部屋 を ベッド が あります]] (tempat ada ditandai に, bukan を).')
    a2 = art(['机 の 上 に 本 が あります'],
             'Pola utama 2: menyebut letak. Benda A + の + kata posisi + に + Benda B + が あります / います. Kata posisi: 上 (うえ, atas), 下 (した, bawah), 中 (なか, dalam), 前 (まえ, depan), 後ろ (うしろ, belakang), 隣 (となり, sebelah). Kata posisi adalah kata benda, jadi dihubungkan dengan の.',
             [('机 の 上 に 本 が あります 。', 'Di {上:atas} {机:meja} ada {本:buku}.'), ('ベッド の 下 に 猫 が います 。', 'Di {下:bawah} {ベッド:tempat tidur} ada {猫:kucing}.'), ('部屋 の 中 に いす が あります 。', 'Di {中:dalam} {部屋:kamar} ada {いす:kursi}.'),
              ('家 の 後ろ に 庭 が あります 。', 'Di {後ろ:belakang} {家:rumah} ada {庭:halaman}.'), ('窓 の 隣 に 時計 が あります 。', 'Di {隣:sebelah} {窓:jendela} ada {時計:jam}.')],
             'Formal: [[猫 は ベッド の 下 に います 。]] Sehari-hari: [[猫 、 ベッド の 下 に いる よ 。]] Salah umum: [[机 上 に 本 が あります]] (kata posisi memerlukan の: 机 の 上) dan [[上 の 机 に 本 が あります]] (urutan terbalik: yang dipakai sebagai acuan harus di depan の).')
    a3 = art(['ベッド は どこ に あります か', '机 の 上 に 何 が あります か'],
             'Pola pendukung 1: bertanya letak dan isi. Letak: Benda + は + どこ + に + あります / います + か. Isi: Tempat + に + 何 + が + あります か (benda) atau だれ + が + います か (orang). Jawaban boleh singkat: 窓 の 隣 です, atau lengkap: 窓 の 隣 に あります.',
             [('ベッド は どこ に あります か 。', 'Di mana {ベッド:tempat tidur}?'), ('猫 は どこ に います か 。', 'Di mana {猫:kucing}?'), ('机 の 上 に 何 が あります か 。', 'Apa yang ada di {上:atas} {机:meja}?'),
              ('窓 の 隣 です 。', 'Di {隣:sebelah} {窓:jendela}.')],
             'Formal: [[テレビ は どこ に あります か 。]] Sehari-hari: [[テレビ 、 どこ ？]] Salah umum: [[テレビ は 何 に あります か]] (menanyakan tempat memakai どこ, bukan 何) dan [[机 の 上 に どこ が あります か]] (menanyakan benda memakai 何).')
    a4 = art(['ベッド と 机 が あります'],
             'Pola pendukung 2: menyebut beberapa benda dengan と (dan). A と B が あります = ada A dan B. と menghubungkan benda sejenis, bukan kalimat: ベッド と 机 (tempat tidur dan meja). Untuk kalimat, pakai kalimat terpisah atau 、.',
             [('部屋 に ベッド と 机 が あります 。', 'Di {部屋:kamar} ada {ベッド:tempat tidur} dan {机:meja}.'), ('机 の 上 に 時計 と 本 が あります 。', 'Di {上:atas} {机:meja} ada {時計:jam} dan {本:buku}.'),
              ('冷蔵庫 の 中 に 肉 と 卵 が あります 。', 'Di dalam {冷蔵庫:kulkas} ada {肉:daging} dan {卵:telur}.'), ('庭 に 犬 と 猫 が います 。', 'Di {庭:halaman} ada {犬:anjing} dan {猫:kucing}.')],
             'Formal: [[部屋 に テレビ と いす が あります 。]] Sehari-hari: [[部屋 に テレビ と いす ある よ 。]] Salah umum: [[部屋 に ベッド を 机 が あります]] (benda yang digabung memakai と, bukan を) dan [[ベッド と 机 と が あります]] (と tidak ditaruh setelah benda terakhir).')
    intro = ('<h3 lang="id">Pola utama: ' + J('部屋 に ベッド が あります') + ' dan ' + J('机 の 上 に') + ' (rumah dan kamar)</h3>'
             '<p class="instr" lang="id">Tema sama dengan Listening 40 dan Vocab 39 hari ini: rumah dan kamar. Butir dasar N5: keberadaan あります / います, kata posisi 上 下 中 前 後ろ 隣, bertanya letak dengan どこ dan isi dengan 何, serta menyambung benda dengan と.</p>')
    kata = ('<h3 lang="id">Kata hari ini</h3><p class="instr" lang="id">Semua kata di bawah sama dengan Vocab 39 (bertanda tambahan: di luar 15 kata inti). Bagian terakhir adalah kata yang sudah diajarkan dan pola baru yang dipakai di kelas ini.</p>' + kata_hari_ini())
    return intro + '<div class="exs" style="gap:12px">' + a1 + a2 + a3 + a4 + '</div>' + kata


# ------------------------------------------------------------------ tab 2: latihan
def mcq_g():
    qs = []
    def add(q, opts, ans, why, tip):
        assert len(opts) == 4 and len(why) == 4
        k = len(qs) % 4  # putar urutan opsi supaya jawaban benar tidak selalu A
        opts = opts[k:] + opts[:k]; why = why[k:] + why[:k]; ans = (ans - k) % 4
        qs.append(dict(q=T(q), opts=[J(o) for o in opts], ans=ans, why=[T(w) for w in why], tip=T(tip)))

    add('Kamu ingin menanyakan di mana tempat tidur berada. Kalimat yang tepat adalah …',
        ['ベッド は どこ に あります か 。', 'ベッド は どこ を あります か 。', 'ベッド は 何 に あります か 。', 'どこ は ベッド に あります か 。'], 0,
        ['Benar. Letak ditanyakan dengan {どこ:どこ} + に + あります か. ' + ex('ベッド は どこ に あります か 。', 'Di mana {ベッド:tempat tidur}?'),
         'を menandai benda yang dikenai kata kerja; あります tidak memakai を untuk tempat. ' + ex('部屋 に ベッド が あります 。', 'Di {部屋:kamar} ada {ベッド:tempat tidur}.'),
         '何 berarti “apa”, bukan “di mana”; menanyakan tempat memakai どこ. ' + ex('机 の 上 に 何 が あります か 。', 'Apa yang ada di {上:atas} {机:meja}?'),
         'Urutan terbalik: topik (benda) di depan, どこ di depan に. ' + ex('猫 は どこ に います か 。', 'Di mana {猫:kucing}?')],
        'Benda + は + どこ + に + あります か.')
    add('Partikel yang tepat: ' + J('机 の 上 ＿＿＿ 本 が あります 。') + ' (di atas meja ada buku)',
        ['に', 'を', 'で', 'へ'], 0,
        ['Benar. Tempat benda berada ditandai {に:に}. ' + ex('机 の 上 に 本 が あります 。', 'Di {上:atas} {机:meja} ada {本:buku}.'),
         'を menandai benda yang dikenai kata kerja; あります bukan tindakan. ' + ex('部屋 に ベッド が あります 。', 'Di {部屋:kamar} ada {ベッド:tempat tidur}.'),
         'で menandai tempat kegiatan, bukan tempat benda berada. ' + ex('公園 で 休みます 。', 'Aku istirahat di {公園:taman}.'),
         'へ menandai arah gerak (pergi ke). ' + ex('庭 へ 行きます 。', 'Aku pergi ke {庭:halaman}.')],
        'Tempat ada = に.')
    add('Kata kerja yang tepat: ' + J('庭 に 犬 が ＿＿＿ 。') + ' (di halaman ada anjing)',
        ['います', 'あります', 'ありません', 'です'], 0,
        ['Benar. Hewan dan orang memakai {います:います}. ' + ex('庭 に 犬 が います 。', 'Di {庭:halaman} ada {犬:anjing}.'),
         'あります dipakai untuk benda mati dan tumbuhan, bukan hewan. ' + ex('机 の 上 に 本 が あります 。', 'Di {上:atas} {机:meja} ada {本:buku}.'),
         'ありません berarti “tidak ada (benda)”; kalimat ini menyatakan ada. ' + ex('冷蔵庫 の 中 に お茶 は ありません 。', 'Di dalam {冷蔵庫:kulkas} tidak ada {お茶:teh}.'),
         'です tidak dipakai untuk menyatakan keberadaan dengan pola に が. ' + ex('窓 の 隣 です 。', 'Di {隣:sebelah} {窓:jendela}.')],
        'Hewan dan orang: います.')
    add('Partikel yang tepat: ' + J('机 の 上 に 時計 ＿＿＿ あります 。') + ' (benda yang ada)',
        ['が', 'を', 'で', 'へ'], 0,
        ['Benar. Benda yang ada ditandai {が:が}. ' + ex('机 の 上 に 時計 が あります 。', 'Di {上:atas} {机:meja} ada {時計:jam}.'),
         'を dipakai dengan kata kerja tindakan seperti 見ます, bukan あります. ' + ex('テレビ を 見ます 。', 'Aku melihat {テレビ:TV}.'),
         'で menandai tempat kegiatan. ' + ex('公園 で 休みます 。', 'Aku istirahat di {公園:taman}.'),
         'へ menandai arah gerak. ' + ex('庭 へ 行きます 。', 'Aku pergi ke {庭:halaman}.')],
        'Benda yang ada = が.')
    add('Di bawah tempat tidur ada buku. Kalimat yang tepat adalah …',
        ['ベッド の 下 に 本 が あります 。', 'ベッド 下 に 本 が あります 。', 'ベッド の 下 を 本 が あります 。', '下 の ベッド に 本 が あります 。'], 0,
        ['Benar. Benda acuan + の + {下:下} + に + benda + が あります. ' + ex('ベッド の 下 に 本 が あります 。', 'Di {下:bawah} {ベッド:tempat tidur} ada {本:buku}.'),
         'Kata posisi perlu の: ベッド の 下. ' + ex('机 の 上 に 本 が あります 。', 'Di {上:atas} {机:meja} ada {本:buku}.'),
         'Tempat ada ditandai に, bukan を. ' + ex('部屋 の 中 に いす が あります 。', 'Di {中:dalam} {部屋:kamar} ada {いす:kursi}.'),
         'Urutan terbalik; yang menjadi acuan (ベッド) harus sebelum の. ' + ex('家 の 後ろ に 庭 が あります 。', 'Di {後ろ:belakang} {家:rumah} ada {庭:halaman}.')],
        'A の 下 に B が あります.')
    add('Kata tanya yang tepat: ' + J('机 の 上 に ＿＿＿ が あります か 。') + ' (apa yang ada di atas meja?)',
        ['何', 'どこ', 'いくら', 'だれ'], 0,
        ['Benar. Menanyakan benda: {何:何} (nani). ' + ex('机 の 上 に 何 が あります か 。', 'Apa yang ada di {上:atas} {机:meja}?'),
         'どこ menanyakan tempat, sedangkan tempat sudah disebut (机 の 上). ' + ex('ベッド は どこ に あります か 。', 'Di mana {ベッド:tempat tidur}?'),
         'いくら menanyakan harga. ' + ex('この 机 は いくら です か 。', 'Berapa harga {机:meja} ini?'),
         'だれ menanyakan orang dan dipakai dengan います. ' + ex('部屋 に だれ が います か 。', 'Siapa yang ada di {部屋:kamar}?')],
        'Benda: 何; orang: だれ; tempat: どこ.')
    add('Di halaman tidak ada kucing. Kalimat yang tepat adalah …',
        ['庭 に 猫 は いません 。', '庭 に 猫 は ありません 。', '庭 を 猫 は いません 。', '庭 に 猫 は います ない 。'], 0,
        ['Benar. Negatif dari います adalah {いません:いません}. ' + ex('庭 に 猫 は いません 。', 'Di {庭:halaman} tidak ada {猫:kucing}.'),
         'ありません adalah negatif あります (benda mati), bukan hewan. ' + ex('冷蔵庫 の 中 に お茶 は ありません 。', 'Di dalam {冷蔵庫:kulkas} tidak ada {お茶:teh}.'),
         'Tempat ada ditandai に, bukan を. ' + ex('庭 に 犬 が います 。', 'Di {庭:halaman} ada {犬:anjing}.'),
         'Negatif sopan memakai いません, bukan menambah ない di belakang います. ' + ex('部屋 に 猫 が いません 。', 'Di {部屋:kamar} tidak ada {猫:kucing}.')],
        'います → いません; あります → ありません.')
    add('Di kamar ada tempat tidur dan meja. Kalimat yang tepat adalah …',
        ['部屋 に ベッド と 机 が あります 。', '部屋 に ベッド を 机 が あります 。', '部屋 に ベッド は 机 が あります 。', '部屋 に ベッド と 机 を あります 。'], 0,
        ['Benar. Benda digabung dengan {と:と}: ベッド と 机. ' + ex('部屋 に ベッド と 机 が あります 。', 'Di {部屋:kamar} ada {ベッド:tempat tidur} dan {机:meja}.'),
         'を tidak dipakai untuk menggabungkan benda. ' + ex('机 の 上 に 時計 と 本 が あります 。', 'Di {上:atas} {机:meja} ada {時計:jam} dan {本:buku}.'),
         'は menjadikan topik; ia tidak berarti “dan”. ' + ex('庭 に 犬 と 猫 が います 。', 'Di {庭:halaman} ada {犬:anjing} dan {猫:kucing}.'),
         'Benda yang ada tetap ditandai が, bukan を. ' + ex('冷蔵庫 の 中 に 肉 と 卵 が あります 。', 'Di dalam {冷蔵庫:kulkas} ada {肉:daging} dan {卵:telur}.')],
        'A と B が あります.')
    add('Temanmu bertanya ' + J('時計 は どこ です か 。') + ' Jawaban yang tepat adalah …',
        ['机 の 上 に あります 。', '机 の 上 を あります 。', '机 の 上 が です 。', '何 に あります 。'], 0,
        ['Benar. Letak dijawab dengan tempat + に あります. ' + ex('時計 は 机 の 上 に あります 。', '{時計:Jam} ada di {上:atas} {机:meja}.'),
         'を tidak menandai tempat. ' + ex('時計 は 窓 の 隣 に あります 。', '{時計:Jam} ada di {隣:sebelah} {窓:jendela}.'),
         'が です tidak membentuk jawaban letak yang wajar. ' + ex('窓 の 隣 です 。', 'Di {隣:sebelah} {窓:jendela}.'),
         '何 adalah kata tanya, bukan jawaban. ' + ex('机 の 上 に 何 が あります か 。', 'Apa yang ada di {上:atas} {机:meja}?')],
        'どこ → tempat + に あります.')
    add('Halaman itu luas. Kalimat yang tepat adalah …',
        ['庭 は 広い です 。', '庭 は 広い な です 。', '庭 は 広い ます 。', '庭 を 広い です 。'], 0,
        ['Benar. Kata sifat い + です: {広い:広い} です. ' + ex('庭 は 広い です 。', '{庭:Halaman} {広い:luas}.'),
         'Kata sifat い tidak memakai な. ' + ex('私 の 部屋 は 小さい です 。', '{部屋:Kamar} {私:ku} {小さい:kecil}.'),
         'ます hanya untuk kata kerja. ' + ex('庭 に 犬 が います 。', 'Di {庭:halaman} ada {犬:anjing}.'),
         'を tidak menandai topik; topik ditandai は. ' + ex('部屋 は 広い です 。', '{部屋:Kamar} {広い:luas}.')],
        '広い です.')
    return dict(t='mcq', title=T('Pilihan ganda: に が あります / います, 上 下 中 後ろ, どこ と 何, と'), instr='Pilih satu jawaban. Pembahasan semua opsi muncul setelah menjawab.', qs=qs)


def fill_g():
    qs = []
    def add(q, ans, show, e, tip, hint='hiragana atau romaji'):
        qs.append(dict(q=T(q), ans=ans, show=T(show), e=T(e), hint=hint, tip=T(tip)))
    add(J('机 の 上 ＿＿＿ 本 が あります 。') + ' (partikel tempat ada)', ['ni', 'に'], '[[に]] (ni)', 'Tempat benda berada memakai に. ' + ex('机 の 上 に 本 が あります 。', 'Di {上:atas} {机:meja} ada {本:buku}.'), 'Tempat + に + あります.')
    add(J('庭 に 犬 は ＿＿＿ 。') + ' (ada, untuk hewan; kata kerja ます)', ['imasu', 'います'], '[[います]] (imasu)', 'Hewan dan orang memakai {います:います}. ' + ex('庭 に 犬 が います 。', 'Di {庭:halaman} ada {犬:anjing}.'), 'Hewan: います.')
    add(J('ベッド の ＿＿＿ に 猫 が います 。') + ' (bawah; hiragana, romaji, atau kanji)', ['shita', 'した', '下'], '[[下]] (shita)', 'Bawah = {下:下}. ' + ex('ベッド の 下 に 猫 が います 。', 'Di {下:bawah} {ベッド:tempat tidur} ada {猫:kucing}.'), '下 bawah; 上 atas.')
    add(J('部屋 に ベッド ＿＿＿ 机 が あります 。') + ' (dan)', ['to', 'と'], '[[と]] (to)', 'Benda digabung dengan {と:と}. ' + ex('部屋 に ベッド と 机 が あります 。', 'Di {部屋:kamar} ada {ベッド:tempat tidur} dan {机:meja}.'), 'A と B.')
    add(J('ベッド は ＿＿＿ に あります か 。') + ' (di mana)', ['doko', 'どこ'], '[[どこ]] (doko)', 'Menanyakan tempat memakai どこ. ' + ex('ベッド は どこ に あります か 。', 'Di mana {ベッド:tempat tidur}?'), 'どこ = di mana.')
    add(J('冷蔵庫 の 中 に お茶 は ＿＿＿ 。') + ' (tidak ada; benda mati, ます negatif)', ['arimasen', 'ありません'], '[[ありません]] (arimasen)', 'Negatif あります adalah ありません. ' + ex('冷蔵庫 の 中 に お茶 は ありません 。', 'Di dalam {冷蔵庫:kulkas} tidak ada {お茶:teh}.'), 'あります → ありません.')
    return dict(t='fill', title='Isian', instr='Ketik jawaban lalu tekan Periksa. Hiragana, kanji, atau romaji diterima.', qs=qs)


# ------------------------------------------------------------------ tab 3: writing
def writing():
    model_dsl = ['私 の 部屋 に ベッド と 机 が あります 。', '机 の 上 に 本 と 時計 が あります 。', 'ベッド の 下 に 猫 が います 。', '部屋 に テレビ は ありません 。', '私 の 部屋 は 小さい です が 、 好き です 。']
    tr = ['Di kamarku ada tempat tidur dan meja.', 'Di atas meja ada buku dan jam.', 'Di bawah tempat tidur ada kucing.', 'Di kamar tidak ada TV.', 'Kamarku kecil, tetapi aku suka.']
    model = '<br>'.join('<span lang="ja">%s</span><br><span class="ir" lang="id">%s</span>' % (S(d).glyph(), t) for d, t in zip(model_dsl, tr))
    prompt = ('Kamu bercerita kepada temanmu tentang kamarmu atau rumahmu. Tulis 3 sampai 6 kalimat sederhana: (1) sebut benda di kamar dengan ' + J('～ に ～ が あります') + ', (2) sebut letak benda dengan ' + J('～ の 上 に ～') + ' (atau ' + J('下') + ', ' + J('中') + ', ' + J('前') + ', ' + J('後ろ') + ', ' + J('隣') + ')' + ', '
              '(3) bila ada hewan atau orang, pakai ' + J('～ が います') + ' (atau ' + J('いません') + '), dan (4) bila mau, gambarkan kamar dengan ' + J('～ は 広い です') + ' atau ' + J('～ は 小さい です') + '. Boleh hiragana saja; kanji seperti 部屋, 机, 上, 下 boleh dipakai bila kamu sudah bisa.')
    copy = ('Tingkat: JLPT N5 (Jepang, Fase 1)\nKelas: Grammar+Writing 39, Kamis 24 Desember 2026\nSoal: Kamu bercerita kepada temanmu tentang kamarmu atau rumahmu. Tulis 3 sampai 6 kalimat sederhana: (1) sebut benda di kamar dengan ～に ～が あります, (2) sebut letak benda dengan ～の 上に ～ (atau 下, 中, 前, 後ろ, 隣), '
            '(3) bila ada hewan atau orang, pakai ～が います (atau いません), (4) bila mau, gambarkan kamar dengan ～は 広いです atau ～は 小さいです.\n\nJawaban saya:\n{{ANSWER}}\n\n'
            'Tolong koreksi jawaban saya: tunjukkan setiap kesalahan beserta alasannya, tuliskan versi perbaikannya (kana plus romaji), beri skor per kriteria (isi, pola, kosakata, tulisan dan tanda baca), dan beri 3 catatan prioritas untuk latihan berikutnya.')
    return dict(t='writing', title='Writing: rumah dan kamar', level='JLPT N5: 3 sampai 6 kalimat sederhana', prompt=autojp(prompt), placeholder='Tulis jawabanmu di sini (hiragana atau kanji).',
                checks=[dict(label='3 sampai 6 kalimat', kind='sent', min=3, max=6),
                        dict(label='Ada ' + J('～ に ～ が あります'), kind='re', re='に.*が.*(あります|arimasu)|(あります|arimasu)'),
                        dict(label='Menyebut letak (' + J('上') + ', ' + J('下') + ', ' + J('中') + ', ' + J('前') + ', ' + J('後ろ') + ', ' + J('隣') + ')', kind='re', re='上|下|中|前|後ろ|隣|うえ|した|なか|まえ|うしろ|となり|ue|shita|naka|mae|ushiro|tonari'),
                        dict(label='Ada ' + J('います') + ' atau ' + J('いません') + ' (hewan atau orang)', kind='re', re='います|いません|imasu|imasen'),
                        dict(label='Ada ' + J('です'), kind='re', re='です|desu'),
                        dict(label='Diakhiri tanda baca 。 ！ ？', kind='end')],
                model=model,
                rubric=[autojp(r) for r in ['Isi (2 poin): menyebut benda di kamar, letak benda, dan satu hewan atau orang (atau gambaran kamar).',
                        'Pola (2 poin): ～ に ～ が あります / います; ～ の 上 / 下 / 中 に ～; ～ と ～; ～ は 広い / 小さい です (bukan 庭 に 猫 が あります).',
                        'Kosakata (1 poin): memakai kata dari kelas hari ini (部屋, 台所, 窓, 机, いす, ベッド, テレビ, 時計, 庭, 上, 下, 中, 後ろ, 広い, 猫).',
                        'Tulisan dan tanda baca (1 poin): hiragana/kanji tepat, setiap kalimat diakhiri 。 atau ？.']],
                copy=copy)


# ------------------------------------------------------------------ tab 4: kalimat vocab (5 soal)
KAL = [
 dict(sf='台所', ar='dapur', cls='kata benda', ctx='Ceritakan bahwa ibumu sekarang ada di dapur.', re='台所|だいどころ|daidokoro', minc=7,
      model='母 は 台所 に います 。', tr='{母:Ibu} ada di {台所:dapur}.', note='Orang memakai います: Orang + は + Tempat + に + います.', err='母 は 台所 に あります (orang dan hewan memakai います, bukan あります).'),
 dict(sf='窓', ar='jendela', cls='kata benda', ctx='Ceritakan bahwa di luar jendela kamarmu ada taman.', re='窓|まど|mado', minc=8,
      model='窓 の 外 に 公園 が あります 。', tr='Di luar {窓:jendela} ada {公園:taman}.', note='Tempat A + の + 外 + に + benda + が あります.', err='窓 の 外 を 公園 が あります (tempat benda berada memakai に, bukan を).'),
 dict(sf='猫', ar='kucing', cls='kata benda (hewan)', ctx='Ceritakan bahwa ada kucing di bawah tempat tidur.', re='猫|ねこ|neko', minc=8,
      model='ベッド の 下 に 猫 が います 。', tr='Di {下:bawah} {ベッド:tempat tidur} ada {猫:kucing}.', note='Hewan memakai います: Benda acuan + の + 下 + に + 猫 が います.', err='ベッド の 下 に 猫 が あります (hewan memakai います).'),
 dict(sf='広い', ar='luas', cls='kata sifat い', ctx='Ceritakan bahwa halaman rumahmu luas.', re='広い|ひろい|hiroi|広|ひろ', minc=7,
      model='私 の 家 の 庭 は 広い です 。', tr='{庭:Halaman} {家:rumah} {私:ku} {広い:luas}.', note='Kata sifat い + です. Lawan: 狭い (せまい, sempit).', err='庭 は 広い な です (kata sifat い tidak memakai な).'),
 dict(sf='時計', ar='jam', cls='kata benda', ctx='Tanyakan kepada temanmu di mana jam berada.', re='時計|とけい|tokei', minc=8,
      model='時計 は どこ に あります か 。', tr='Di mana {時計:jam}?', note='Benda + は + どこ + に あります か.', err='時計 は 何 に あります か (menanyakan tempat memakai どこ, bukan 何).'),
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
    allowed = '日一国人年大十二本中長出三時行見月後前生五間上東四今金九入学高円子外八六下来気小七山話女北午百書先名川千水半男西電校語土木聞食車何南万毎白天母火右読友左休父雨' + '駅切符道近遠隣角交番乗降曲郵便局銀歩私分雪風春夏秋冬暑寒涼暖晴傘降曇帽季節昨' + '買店物財布円安高欲全部新服靴色袋家' + '明好海使着洗濯早帰朝夕' + '部屋台所窓机計庭広猫犬冷蔵庫電気公園料理音楽古肉卵魚'
    head = ('Tingkat: JLPT N5 (Jepang, Fase 1)\nKelas: Grammar+Writing 39, Kamis 24 Desember 2026 (tema Rumah dan Kamar)\n'
            'Latihan: buat SATU kalimat sederhana (N5) dalam bahasa Jepang untuk tiap kata vocab hari ini (boleh memakai pola grammar hari ini).\n')
    tail = ('\nTolong koreksi tiap kalimat saya: tunjukkan kesalahan beserta alasannya, tuliskan versi perbaikannya (kana plus romaji), beri skor per kriteria (kata target dipakai dengan tepat, pola dan urutan kata, kosakata N5, tulisan dan tanda baca), '
            'lalu beri 3 catatan prioritas untuk latihan berikutnya.')
    return dict(t='kalimat', title='Buat kalimat dari vocab hari ini', level='JLPT N5: 5 kalimat, satu kata per soal',
                intro=autojp('Tulis SATU kalimat bahasa Jepang yang memakai kata target di tiap soal. Boleh juga memakai pola grammar hari ini (～ に ～ が あります / います, ～ の 上 に, ～ は どこ に あります か, ～ と ～). Cek mandiri hanya berupa centang per kriteria karena kalimat bebas tidak bisa dinilai benar/salah mutlak; hasil lengkapnya dikoreksi Claude lewat tombol salin di bawah.'),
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
    sub = ('Fase 1, Kamis 24 Desember 2026. Pola utama menyatakan keberadaan dengan “... ni ... ga arimasu / imasu” dan menyebut letak dengan “... no ue / shita / naka ni”; pola pendukung bertanya “... wa doko ni arimasu ka” dan “nani ga arimasu ka”, serta menyambung benda dengan “to”. '
           'Tema sama dengan Listening 40 dan Vocab 39 hari ini (rumah dan kamar). Latihan, tugas Writing, lalu 5 soal membuat kalimat dari vocab hari ini.')
    how = ['Baca tab Pola: rumus, contoh, pasangan Formal dan Sehari-hari. Romaji selalu tampil di bawah teks Jepang; tombol Furigana mengatur kana kecil di atas kanji.',
           'Kerjakan Latihan (pilihan ganda dan isian). Setiap jawaban salah dibahas: kenapa salah, jawaban benar, contoh, dan tip.',
           'Tulis jawaban di tab Writing dan tab Kalimat Vocab, lihat cek mandiri, lalu salin dan tempel ke Project koreksi Writing di aplikasi Claude.']
    footer = ('Sumber/acuan: pola dasar JLPT N5 (～ に ～ が あります / います, ～ の 上 / 下 / 中 / 前 / 後ろ / 隣 に, どこ と 何, と; jenis soal mengacu pada pola latihan umum seperti isi partikel dan pilih bentuk; soal dan contoh ditulis sendiri). '
              'Kosakata dan bacaan dicek ke JMdict (EDRDG) dan daftar N5 Tanos; kanji di luar 79 kanji N5 diberi furigana. Kata bertanda tambahan berada di luar daftar inti. Kelas dibuat dengan bantuan Claude.')
    footer = autojp(footer)
    jalib.shell_data_page(SHELL, OUT, 'Grammar+Writing 39 · Jepang JLPT N5 · Rumah dan Kamar', 'Grammar+Writing 39: Jepang JLPT N5 · Rumah dan Kamar', sub, how, footer, data)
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
