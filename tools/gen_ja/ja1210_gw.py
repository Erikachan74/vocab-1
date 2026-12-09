"""Grammar+Writing-19 Jepang JLPT N5 (Kamis 10 Des 2026): naik kereta dan bertanya arah.
Pola utama: 〜 で 行きます (alat transportasi) dan 〜 は どこ ですか / 〜 の 隣 に あります (letak); pendukung: 〜 から 〜 まで (+ 分) dan 角 を 右 に 曲がります (petunjuk jalan).
Bacaan: furigana di atas kanji (toggle), romaji SELALU di bawah tiap kata (jalib8). Tambahan: 5 soal Kalimat Vocab."""
import sys, os, re, json
sys.path.insert(0, os.path.dirname(__file__))
import jalib
from jalib import jdump, shell_data_page, HL_CSS, esc_attr  # noqa
from jalib8 import Sent8, JA8_CSS

ROOT = '/home/claude/vocab-1'
OUT = ROOT + '/grammar-writing-19/2026-12/grammar-writing-19_kamis_10_12_2026.html'
SHELL = ROOT + '/grammar-writing-9/2026-12/grammar-writing-9_kamis_3_12_2026.html'

jalib.PLAIN.update({'～': '', 'で': 'de', 'へ': 'e', 'から': 'kara', 'まで': 'made', '＿＿＿': ''})
jalib.LEX.update({
    '何': ('なに', 'nani'), '円': ('えん', 'en'), '今日': ('きょう', 'kyou'), '友だち': ('ともだち', 'tomodachi'),
    '電車': ('でんしゃ', 'densha'), '駅': ('えき', 'eki'), '切符': ('きっぷ', 'kippu'), '右': ('みぎ', 'migi'), '左': ('ひだり', 'hidari'), '道': ('みち', 'michi'), '近い': ('ちかい', 'chikai'), '遠い': ('とおい', 'tooi'),
    '隣': ('となり', 'tonari'), '角': ('かど', 'kado'), '交番': ('こうばん', 'kouban'), '乗ります': ('のります', 'norimasu'), '降ります': ('おります', 'orimasu'), '曲がります': ('まがります', 'magarimasu'),
    '郵便局': ('ゆうびんきょく', 'yuubinkyoku'), '銀行': ('ぎんこう', 'ginkou'), '行きます': ('いきます', 'ikimasu'), '歩いて': ('あるいて', 'aruite'), '前': ('まえ', 'mae'), '後ろ': ('うしろ', 'ushiro'),
    '車': ('くるま', 'kuruma'), '家': ('いえ', 'ie'), '五分': ('ごふん', 'gofun'), '十分': ('じゅっぷん', 'juppun'), '三十分': ('さんじゅっぷん', 'sanjuppun'), '二十分': ('にじゅっぷん', 'nijuppun'), '何分': ('なんぷん', 'nanpun'),
    '二つ目': ('ふたつめ', 'futatsume'), '一つ目': ('ひとつめ', 'hitotsume'), '私': ('わたし', 'watashi'), '聞きます': ('ききます', 'kikimasu'), '会社': ('かいしゃ', 'kaisha'), '四時': ('よじ', 'yoji'), '来ます': ('きます', 'kimasu'),
    '二まい': ('にまい', 'nimai'), '時間': ('じかん', 'jikan'), '分': ('ふん', 'fun'), '三十五分': ('さんじゅうごふん', 'sanjuugofun'), '二百六十円': ('にひゃくろくじゅうえん', 'nihyakurokujuuen'),
    '行く': ('いく', 'iku'), '乗る': ('のる', 'noru'), '降りる': ('おりる', 'oriru'), '曲がる': ('まがる', 'magaru'), '人': ('ひと', 'hito'), '待ちます': ('まちます', 'machimasu'), '歩き': ('あるき', 'aruki'), '東京': ('とうきょう', 'toukyou'), '病院': ('びょういん', 'byouin'), '大きい': ('おおきい', 'ookii'),
})
jalib.KANAONLY.update({
    'ください': 'kudasai', 'おねがいします': 'onegaishimasu', 'すみません': 'sumimasen', 'ありがとうございます': 'arigatou gozaimasu', 'どこ': 'doko', 'あそこ': 'asoko', 'ここ': 'koko', 'そこ': 'soko', 'これ': 'kore', 'この': 'kono', 'あの': 'ano',
    'まっすぐ': 'massugu', 'ホテル': 'hoteru', 'バス': 'basu', 'トイレ': 'toire', 'デパート': 'depaato', 'あります': 'arimasu', 'います': 'imasu', 'いくら': 'ikura', 'だれ': 'dare', 'わたし': 'watashi', 'です': 'desu', 'ます': 'masu', 'ません': 'masen',
    'ですか': 'desuka', 'ん': 'n', 'い': 'i', 'じゃ': 'ja', 'でも': 'demo', 'そして': 'soshite', 'わかりました': 'wakarimashita', 'ひとつ': 'hitotsu', 'ふたつ': 'futatsu', 'おいしい': 'oishii', 'ごはん': 'gohan', 'あさくさ': 'asakusa',
    'しぶや': 'shibuya', 'ゆっくり': 'yukkuri', 'とても': 'totemo', 'ちょっと': 'chotto', 'はやい': 'hayai', 'おそい': 'osoi', 'から': 'kara', 'ですが': 'desuga', 'ふん': 'fun', 'ぷん': 'pun',
})
FIX = {'電車': 1, 'バス': 2, '駅': 3, '切符': 4, '右': 5, '左': 6, 'まっすぐ': 7, '道': 1, '近い': 2, '遠い': 3, '隣': 4, '角': 5, '交番': 6, '乗ります': 7, '降ります': 1,
       '郵便局': 2, '曲がります': 3, '銀行': 4, '行きます': 5, 'どこ': 6, 'ください': 7, '歩いて': 3, '二つ目': 4, '前': 6, '後ろ': 7}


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
def kata_hari_ini():
    rows = [
        ('電車', 'kereta (listrik)', ''), ('駅', 'stasiun', ''), ('バス', 'bus', ''), ('切符', 'tiket', ''), ('右', 'kanan', ''), ('左', 'kiri', ''), ('まっすぐ', 'lurus', ''), ('道', 'jalan', ''),
        ('近い', 'dekat', ''), ('遠い', 'jauh', ''), ('隣', 'sebelah', ''), ('角', 'sudut; tikungan', ''), ('交番', 'pos polisi', ''), ('乗ります', 'naik', ''), ('降ります', 'turun', ''),
        ('郵便局', 'kantor pos', 'tambahan'), ('曲がります', 'belok', 'tambahan'), ('銀行', 'bank', 'tambahan'),
        ('行きます', 'pergi', 'tambahan baru'), ('どこ', 'di mana', 'tambahan baru'), ('歩いて', 'berjalan kaki', 'tambahan baru'),
    ]
    out = []
    for jp, ar, tag in rows:
        out.append('<div class="exl"><div class="zhq" lang="ja">%s</div><div class="gloss" lang="id">%s%s</div></div>' % (
            S(jp).glyph(), T('{%s:%s}' % (jp, ar)) if jp in FIX else ar, (' <span class="ir">(%s)</span>' % tag) if tag else ''))
    return '<div class="exs" style="display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:8px">%s</div>' % ''.join(out)


def pola():
    a1 = art(['電車 で 行きます', '電車 に 乗ります'],
             'Pola utama 1: {で:で} menandai alat atau cara. Susunan: Kendaraan + で + Tujuan + へ + 行きます. Naik ke kendaraan: Kendaraan + に + 乗ります; turun: Kendaraan + を + 降ります. Berjalan kaki memakai 歩いて (tanpa で). Bentuk ます adalah bentuk sopan; kata kerja di akhir kalimat.',
             [('電車 で 行きます 。', '{電車:Pergi naik kereta}.'), ('バス で 駅 へ 行きます 。', '{バス:Pergi ke stasiun naik bus}.'), ('バス に 乗ります 。', '{乗ります:Naik} {バス:bus}.'),
              ('駅 で 電車 を 降ります 。', '{降ります:Turun} dari {電車:kereta} di {駅:stasiun}.'), ('歩いて 行きます 。', '{歩いて:Pergi berjalan kaki}.')],
             'Formal: [[電車 で 行きます 。]] Sehari-hari: [[電車 で 行く 。]] (bentuk kamus; tambahan, belum dibahas penuh). Salah umum: [[電車 を 行きます]] (を tidak menandai alat; pakai で) dan [[電車 で 乗ります]] (naik memakai に, bukan で).')
    a2 = art(['駅 は どこ ですか', '銀行 の 隣 です'],
             'Pola utama 2: menanyakan dan menyebut letak. どこ = di mana: Tempat + は + どこ + ですか. Jawab dengan posisi relatif: Tempat A + の + 前 (depan) / 隣 (sebelah) / 後ろ (belakang) + です, atau + に あります. 右 (kanan) dan 左 (kiri) dipakai sebagai petunjuk arah.',
             [('駅 は どこ ですか 。', '{駅:Stasiun} {どこ:di mana}?'), ('郵便局 は 銀行 の 隣 です 。', '{郵便局:Kantor pos} ada di {隣:sebelah} {銀行:bank}.'),
              ('交番 は 駅 の 前 に あります 。', '{交番:Pos polisi} ada di {前:depan} {駅:stasiun}.'), ('交番 は 右 です 。', '{交番:Pos polisi} ada di {右:kanan}.')],
             'Formal: [[すみません 、 駅 は どこ ですか 。]] Sehari-hari: [[駅 、 どこ ？]] (ke teman; naikkan nada). Salah umum: [[駅 は 何 ですか]] (artinya “Stasiun itu apa?”, bukan menanyakan letak) dan [[銀行 を 隣 です]] (を tidak dipakai; pakai の).')
    a3 = art(['駅 から 家 まで 十分 です'],
             'Pola pendukung 1: A から B まで = dari A sampai B. Lama waktu: angka + 分 (ふん/ぷん) + です. Contoh: 駅 から 家 まで 十分 です (dari stasiun sampai rumah sepuluh menit). Menanyakan lama waktu: 何分 ですか.',
             [('駅 から 家 まで 十分 です 。', 'Dari {駅:stasiun} sampai rumah sepuluh menit.'), ('ここ から 駅 まで 何分 ですか 。', 'Dari {ここ:sini} sampai {駅:stasiun} berapa menit?'), ('駅 から 歩いて 五分 です 。', 'Dari {駅:stasiun} {歩いて:berjalan kaki} lima menit.')],
             'Formal: [[ここ から 駅 まで 何分 ですか 。]] Sehari-hari: [[駅 まで 何分 ？]] Salah umum: [[駅 に 家 まで 十分 です]] (pakai から … まで, bukan に). Bunyi 分: 五分 gofun, 十分 juppun, 三十分 sanjuppun.')
    a4 = art(['まっすぐ 行きます', '角 を 右 に 曲がります'],
             'Pola pendukung 2: petunjuk jalan. まっすぐ 行きます = jalan lurus. Sudut yang dilewati memakai を: 角 を 右 / 左 に 曲がります (belok kanan / kiri di sudut). Urutan sudut: 一つ目 (pertama), 二つ目 (kedua). Arah memakai に.',
             [('まっすぐ 行きます 。', '{まっすぐ:Jalan lurus}.'), ('角 を 右 に 曲がります 。', '{曲がります:Belok} {右:kanan} di {角:sudut}.'), ('二つ目 の 角 を 左 に 曲がります 。', 'Belok {左:kiri} di {角:sudut} {二つ目:kedua}.')],
             'Formal: [[二つ目 の 角 を 右 に 曲がります 。]] Sehari-hari: [[二つ目 の 角 、 右 ！]] (singkat saat menunjuk jalan). Salah umum: [[角 で 右 を 曲がります]] (角 memakai を; arah memakai に).')
    intro = ('<h3 lang="id">Pola utama: ' + J('電車 で 行きます') + ' dan ' + J('駅 は どこ ですか') + ' (naik kendaraan dan bertanya letak)</h3>'
             '<p class="instr" lang="id">Tema sama dengan Listening 20 dan Vocab 19 hari ini: naik kereta, bus, dan bertanya arah. Butir dasar N5: partikel で (alat), に (naik) dan を (turun, sudut), どこ, posisi (前, 隣, 後ろ), から…まで, dan kata kerja bentuk ます. Pola Jepang menaruh kata kerja di akhir kalimat; kata tanya どこ tetap di tempat jawaban.</p>')
    kata = ('<h3 lang="id">Kata hari ini</h3><p class="instr" lang="id">Semua kata di bawah sama dengan Vocab 19 (bertanda tambahan: di luar 15 kata inti). Tiga kata di bagian akhir (行きます, どこ, 歩いて) adalah tambahan khusus kelas ini.</p>' + kata_hari_ini())
    return intro + '<div class="exs" style="gap:12px">' + a1 + a2 + a3 + a4 + '</div>' + kata


# ------------------------------------------------------------------ tab 2: latihan
def mcq_g():
    qs = []
    def add(q, opts, ans, why, tip):
        assert len(opts) == 4 and len(why) == 4
        qs.append(dict(q=T(q), opts=[J(o) for o in opts], ans=ans, why=[T(w) for w in why], tip=T(tip)))

    add('Kamu pergi ke Asakusa naik kereta. Kalimat yang tepat adalah …',
        ['電車 を あさくさ へ 行きます 。', '電車 で あさくさ へ 行きます 。', '電車 に あさくさ へ 行きます 。', '電車 は あさくさ へ 行きます 。'], 1,
        ['を menandai benda yang dikenai kata kerja, bukan alat. ' + ex('バス で 行きます 。', '{バス:Pergi naik bus}.'),
         'Benar. Kendaraan + {で:で} + Tujuan + へ + 行きます. ' + ex('電車 で 行きます 。', '{電車:Pergi naik kereta}.'),
         'に dipakai untuk naik (乗ります), bukan untuk alat bersama 行きます. ' + ex('電車 に 乗ります 。', '{乗ります:Naik} {電車:kereta}.'),
         'は menandai topik, bukan alat. ' + ex('電車 は 駅 の 前 です 。', '{電車:Kereta} ada di {前:depan} {駅:stasiun}.')],
        'Alat atau cara = で.')
    add('Partikel yang tepat: ' + J('バス ＿＿＿ 乗ります 。') + ' (aku naik bus)',
        ['を', 'に', 'で', 'が'], 1,
        ['を dipakai pada 降ります (turun), bukan pada 乗ります. ' + ex('電車 を 降ります 。', '{降ります:Turun} dari {電車:kereta}.'),
         'Benar. Naik ke kendaraan memakai {に:に}: バス に 乗ります. ' + ex('バス に 乗ります 。', '{乗ります:Naik} {バス:bus}.'),
         'で menandai alat dengan 行きます, bukan tempat naik. ' + ex('バス で 行きます 。', '{バス:Pergi naik bus}.'),
         'が menandai subjek, bukan arah naik. ' + ex('バス が 来ます 。', '{バス:Bus} {来ます:datang}.')],
        '乗ります → に; 降ります → を.')
    add('Partikel yang tepat: ' + J('電車 ＿＿＿ 降ります 。') + ' (aku turun dari kereta)',
        ['に', 'を', 'で', 'と'], 1,
        ['に dipakai untuk naik (乗ります), bukan turun. ' + ex('電車 に 乗ります 。', '{乗ります:Naik} {電車:kereta}.'),
         'Benar. Kendaraan yang ditinggalkan memakai {を:を}: 電車 を 降ります. ' + ex('電車 を 降ります 。', '{降ります:Turun} dari {電車:kereta}.'),
         'で menandai alat, bukan benda yang ditinggalkan. ' + ex('電車 で 行きます 。', '{電車:Pergi naik kereta}.'),
         'と berarti “dan/bersama”. ' + ex('友だち と 行きます 。', '{友だち:Pergi bersama teman}.')],
        '降ります memakai を.')
    add('Kamu bertanya letak stasiun kepada orang asing dengan sopan. Kalimat yang tepat adalah …',
        ['駅 は どこ ですか 。', '駅 は いくら ですか 。', '駅 は 何 ですか 。', '駅 は だれ ですか 。'], 0,
        ['Benar. {どこ:どこ} = di mana. ' + ex('駅 は どこ ですか 。', '{駅:Stasiun} {どこ:di mana}?'),
         'いくら = berapa harganya, bukan letak. ' + ex('切符 は いくら ですか 。', '{切符:Tiket} berapa harganya?'),
         '何 = apa, artinya “Stasiun itu apa?”. ' + ex('これ は 何 ですか 。', '{これ:Ini} apa?'),
         'だれ = siapa, dipakai untuk orang. ' + ex('あの 人 は だれ ですか 。', 'Orang itu siapa?')],
        'Letak = どこ; harga = いくら; benda = 何; orang = だれ.')
    add('Hotel ada di sebelah bank. Kalimat yang tepat adalah …',
        ['ホテル は 銀行 の 隣 です 。', 'ホテル は 隣 の 銀行 です 。', 'ホテル は 銀行 を 隣 です 。', 'ホテル の 銀行 は 隣 です 。'], 0,
        ['Benar. A は B の {隣:隣} です = A ada di sebelah B. ' + ex('ホテル は 銀行 の 隣 です 。', '{ホテル:Hotel} ada di {隣:sebelah} {銀行:bank}.'),
         'Urutan terbalik: itu berarti “hotel adalah bank di sebelah”. ' + ex('駅 は 銀行 の 前 です 。', '{駅:Stasiun} ada di {前:depan} {銀行:bank}.'),
         'を tidak dipakai di antara dua benda; gunakan の. ' + ex('郵便局 は 銀行 の 隣 です 。', '{郵便局:Kantor pos} ada di {隣:sebelah} {銀行:bank}.'),
         'Arti kalimat ini kacau: “bank milik hotel ada di sebelah”. ' + ex('交番 は 駅 の 前 です 。', '{交番:Pos polisi} ada di {前:depan} {駅:stasiun}.')],
        'Letak relatif: Tempat A は Tempat B の 隣 / 前 / 後ろ です.')
    add('Dari stasiun sampai rumah 10 menit. Kalimat yang tepat adalah …',
        ['駅 まで 家 から 十分 です 。', '駅 から 家 まで 十分 です 。', '駅 へ 家 に 十分 です 。', '駅 で 家 を 十分 です 。'], 1,
        ['から dan まで tertukar: itu artinya dari rumah sampai stasiun. ' + ex('家 から 駅 まで 十分 です 。', 'Dari rumah sampai {駅:stasiun} sepuluh menit.'),
         'Benar. {駅:駅} から (awal) {家:家} まで (akhir). ' + ex('駅 から 家 まで 十分 です 。', 'Dari {駅:stasiun} sampai {家:rumah} sepuluh menit.'),
         'へ dan に menunjukkan arah dan tempat, bukan rentang dari-sampai. ' + ex('駅 へ 行きます 。', 'Pergi ke {駅:stasiun}.'),
         'で dan を tidak membentuk pola dari-sampai. ' + ex('駅 で 電車 を 降ります 。', '{降ります:Turun} dari {電車:kereta} di {駅:stasiun}.')],
        'A から B まで = dari A sampai B.')
    add('Partikel yang tepat: ' + J('角 ＿＿＿ 右 に 曲がります 。') + ' (belok kanan di sudut)',
        ['で', 'を', 'が', 'へ'], 1,
        ['で menandai tempat kegiatan, bukan sudut yang dilewati ketika berbelok. ' + ex('駅 で 待ちます 。', 'Menunggu di {駅:stasiun}.'),
         'Benar. Sudut atau jalan yang dilewati memakai {を:を}: 角 を 曲がります. ' + ex('角 を 右 に 曲がります 。', '{曲がります:Belok} {右:kanan} di {角:sudut}.'),
         'が menandai subjek, bukan sudut yang dilewati. ' + ex('バス が 来ます 。', '{バス:Bus} {来ます:datang}.'),
         'へ menandai arah tujuan; arah belok memakai に. ' + ex('駅 へ 行きます 。', 'Pergi ke {駅:stasiun}.')],
        '角 を 右 / 左 に 曲がります.')
    add('Petunjuk jalan: jalan lurus, lalu belok kiri di sudut kedua. Kalimat yang tepat adalah …',
        ['まっすぐ 行きます 。 二つ目 の 角 を 左 に 曲がります 。', 'まっすぐ を 行きます 。 二つ目 の 角 で 左 を 曲がります 。', '左 を まっすぐ 行きます 。 角 に 曲がります 。', '二つ目 の 角 に 左 へ まっすぐ 曲がります 。'], 0,
        ['Benar. まっすぐ 行きます (lurus) lalu 二つ目 の 角 を 左 に 曲がります. ' + ex('二つ目 の 角 を 左 に 曲がります 。', 'Belok {左:kiri} di {角:sudut} {二つ目:kedua}.'),
         'まっすぐ tidak memakai を, dan 角 で / 左 を salah partikel. ' + ex('まっすぐ 行きます 。', '{まっすぐ:Jalan lurus}.'),
         'Urutannya kacau: arah dan sudut tertukar partikelnya. ' + ex('角 を 右 に 曲がります 。', '{曲がります:Belok} {右:kanan} di {角:sudut}.'),
         'まっすぐ 曲がります tidak bermakna (lurus lalu belok bersamaan). ' + ex('まっすぐ 行きます 。', '{まっすぐ:Jalan lurus}.')],
        '行きます untuk lurus; 曲がります untuk belok.')
    add('Kamu pergi ke stasiun dengan berjalan kaki. Kalimat yang tepat adalah …',
        ['歩いて 駅 へ 行きます 。', '歩いて で 駅 へ 行きます 。', '歩き を 駅 へ 行きます 。', '歩いて に 駅 へ 行きます 。'], 0,
        ['Benar. {歩いて:歩いて} sudah berarti “dengan berjalan kaki”, tanpa で. ' + ex('歩いて 駅 へ 行きます 。', '{歩いて:Berjalan kaki} pergi ke {駅:stasiun}.'),
         'で tidak ditambahkan setelah 歩いて. ' + ex('バス で 駅 へ 行きます 。', '{バス:Pergi ke stasiun naik bus}.'),
         'を tidak dipakai untuk cara berjalan. ' + ex('駅 を 降ります 。', '{降ります:Turun} di {駅:stasiun}.'),
         'に tidak dipakai di sini. ' + ex('駅 の 前 に 交番 が あります 。', 'Di {前:depan} {駅:stasiun} ada {交番:pos polisi}.')],
        '歩いて = berjalan kaki, langsung sebelum 行きます.')
    add('Temanmu bertanya ' + J('ここ から 駅 まで 何分 ですか 。') + ' Jawaban yang tepat (10 menit) adalah …',
        ['十分 です 。', '十分 ください 。', '十分 を 行きます 。', '十分 に 乗ります 。'], 0,
        ['Benar. Waktu = angka + {十分:分} + です. ' + ex('十分 です 。', '{十分:Sepuluh menit}.'),
         'ください dipakai untuk meminta benda. ' + ex('切符 を ください 。', '{ください:Tolong beri saya} {切符:tiket}.'),
         'を 行きます tidak menjawab lama waktu. ' + ex('まっすぐ 行きます 。', '{まっすぐ:Jalan lurus}.'),
         'に 乗ります artinya “naik”, bukan lama waktu. ' + ex('バス に 乗ります 。', '{乗ります:Naik} {バス:bus}.')],
        '何分 → 〇分 です.')
    return dict(t='mcq', title=T('Pilihan ganda: で 行きます, どこ, の 隣, から…まで, を 曲がります'), instr='Pilih satu jawaban. Pembahasan semua opsi muncul setelah menjawab.', qs=qs)


def fill_g():
    qs = []
    def add(q, ans, show, e, tip, hint='hiragana atau romaji'):
        qs.append(dict(q=T(q), ans=ans, show=T(show), e=T(e), hint=hint, tip=T(tip)))
    add(J('電車 ＿＿＿ 行きます 。') + ' (partikel alat)', ['de', 'で'], '[[で]] (de)', 'Alat atau cara memakai {電車:で}. ' + ex('電車 で 行きます 。', '{電車:Pergi naik kereta}.'), 'Kendaraan + で + 行きます.', 'hiragana atau romaji')
    add(J('バス に ＿＿＿ 。') + ' (naik; bentuk ます)', ['norimasu', 'のります', '乗ります'], '[[乗ります]] (norimasu)', 'Naik kendaraan memakai {乗ります:乗ります}. ' + ex('バス に 乗ります 。', '{乗ります:Naik} {バス:bus}.'), 'に 乗ります = naik.')
    add(J('駅 は ＿＿＿ ですか 。') + ' (di mana)', ['doko', 'どこ'], '[[どこ]] (doko)', '{どこ:どこ} = di mana. ' + ex('駅 は どこ ですか 。', '{駅:Stasiun} {どこ:di mana}?'), 'Letak = どこ.')
    add(J('銀行 の ＿＿＿ です 。') + ' (sebelah)', ['tonari', 'となり', '隣'], '[[隣]] (tonari)', 'Sebelah = {隣:隣}. ' + ex('郵便局 は 銀行 の 隣 です 。', '{郵便局:Kantor pos} ada di {隣:sebelah} {銀行:bank}.'), 'Pola: A の 隣.')
    add(J('＿＿＿ 行きます 。') + ' (lurus)', ['massugu', 'まっすぐ'], '[[まっすぐ]] (massugu)', 'Lurus = {まっすぐ:まっすぐ}. ' + ex('まっすぐ 行きます 。', '{まっすぐ:Jalan lurus}.'), 'まっすぐ ada huruf kecil (tsu kecil): mas-sugu.')
    add(J('角 を 右 に ＿＿＿ 。') + ' (belok; bentuk ます)', ['magarimasu', 'まがります', '曲がります'], '[[曲がります]] (magarimasu)', 'Belok = {曲がります:曲がります}. ' + ex('角 を 右 に 曲がります 。', '{曲がります:Belok} {右:kanan} di {角:sudut}.'), '角 を 右 に 曲がります.')
    return dict(t='fill', title='Isian', instr='Ketik jawaban lalu tekan Periksa. Hiragana, kanji, atau romaji diterima.', qs=qs)


# ------------------------------------------------------------------ tab 3: writing
def writing():
    model_dsl = ['すみません 。', '郵便局 は どこ ですか 。', '郵便局 は 銀行 の 隣 です 。', 'まっすぐ 行きます 。 二つ目 の 角 を 右 に 曲がります 。', '駅 から 歩いて 五分 です 。', 'ありがとうございます 。']
    tr = ['Permisi.', 'Kantor pos di mana?', 'Kantor pos ada di sebelah bank.', 'Jalan lurus. Belok kanan di sudut kedua.', 'Dari stasiun berjalan kaki lima menit.', 'Terima kasih.']
    model = '<br>'.join('<span lang="ja">%s</span><br><span class="ir" lang="id">%s</span>' % (S(d).glyph(), t) for d, t in zip(model_dsl, tr))
    prompt = ('Kamu bertanya arah kepada orang di jalan, lalu menuliskan petunjuk jalannya. Tulis 3 sampai 6 kalimat sederhana: (1) sapa dengan ' + J('すみません') + ', (2) tanya letak tempat dengan ' + J('～ は どこ ですか') + ', (3) sebut letaknya dengan ' + J('～ の 隣 です') + ' (atau ' + J('前') + ' / ' + J('後ろ') + '), '
              '(4) beri petunjuk dengan ' + J('まっすぐ 行きます') + ' atau ' + J('角 を 右 に 曲がります') + ', (5) sebut alat atau cara dengan ' + J('～ で 行きます') + ' atau ' + J('歩いて') + ', dan (6) akhiri dengan ' + J('ありがとうございます') + '. Boleh hiragana saja; kanji seperti 駅, 電車, 右, 左 boleh dipakai. Setiap kalimat diakhiri 。 atau ？.')
    copy = ('Tingkat: JLPT N5 (Jepang, Fase 1)\nKelas: Grammar+Writing 19, Kamis 10 Desember 2026\nSoal: Kamu bertanya arah kepada orang di jalan, lalu menuliskan petunjuk jalannya. Tulis 3 sampai 6 kalimat sederhana: (1) sapa dengan すみません, (2) tanya letak tempat dengan ～は どこですか, '
            '(3) sebut letaknya dengan ～の 隣です, (4) beri petunjuk dengan まっすぐ 行きます atau 角を 右に 曲がります, (5) sebut alat atau cara dengan ～で 行きます atau 歩いて, (6) akhiri dengan ありがとうございます.\n\nJawaban saya:\n{{ANSWER}}\n\n'
            'Tolong koreksi jawaban saya: tunjukkan setiap kesalahan beserta alasannya, tuliskan versi perbaikannya (kana plus romaji), beri skor per kriteria (isi, pola, kosakata, tulisan dan tanda baca), dan beri 3 catatan prioritas untuk latihan berikutnya.')
    return dict(t='writing', title='Writing: bertanya dan menunjukkan arah', level='JLPT N5: 3 sampai 6 kalimat sederhana', prompt=autojp(prompt), placeholder='Tulis jawabanmu di sini (hiragana atau kanji).',
                checks=[dict(label='3 sampai 6 kalimat', kind='sent', min=3, max=6),
                        dict(label='Ada ' + J('すみません'), kind='re', re='すみません|sumimasen'),
                        dict(label='Ada pertanyaan ' + J('どこ ですか'), kind='re', re='(どこ|doko).*(ですか|か|[？?]|desu ?ka)'),
                        dict(label='Menyebut letak dengan ' + J('隣') + ', ' + J('前') + ', atau ' + J('後ろ'), kind='re', re='隣|となり|前|まえ|後ろ|うしろ|tonari|mae|ushiro'),
                        dict(label='Ada petunjuk ' + J('まっすぐ') + ' atau ' + J('曲がります'), kind='re', re='まっすぐ|曲がり|まがり|massugu|magari'),
                        dict(label='Ada alat atau cara: ' + J('で 行きます') + ' atau ' + J('歩いて'), kind='re', re='で(\\s)*(行き|いき|iki)|歩いて|あるいて|de ?ikimasu|aruite'),
                        dict(label='Diakhiri tanda baca 。 ！ ？', kind='end')],
                model=model,
                rubric=[autojp(r) for r in ['Isi (2 poin): menyapa, menanyakan letak, menyebut letak, memberi petunjuk jalan, menyebut alat atau cara, dan menutup dengan terima kasih.',
                        'Pola (2 poin): ～ は どこ ですか; A の 隣 / 前 / 後ろ です; まっすぐ 行きます; 角 を 右 に 曲がります; ～ で 行きます (bukan を, bukan に).',
                        'Kosakata (1 poin): memakai kata dari kelas hari ini (電車, 駅, バス, 右, 左, 道, 近い, 遠い, 隣, 角, 交番, 乗ります, 降ります).',
                        'Tulisan dan tanda baca (1 poin): hiragana/kanji tepat, setiap kalimat diakhiri 。 atau ？.']],
                copy=copy)


# ------------------------------------------------------------------ tab 4: kalimat vocab (5 soal)
KAL = [
 dict(sf='切符', ar='tiket', cls='kata benda', ctx='Kamu di loket stasiun dan ingin membeli tiket.', re='切符|きっぷ|kippu', minc=7,
      model='すみません 、 切符 を ください 。', tr='Permisi, tolong {切符:tiket}.', note='Meminta benda: Benda + を + ください. すみません di depan membuat permintaan lebih sopan.', err='切符 は ください (pakai を, bukan は; yang benar 切符を ください).'),
 dict(sf='乗ります', ar='naik (kendaraan)', cls='kata kerja', ctx='Ceritakan kendaraan yang kamu naiki untuk pergi hari ini.', re='乗ります|のります|norimasu|乗り|のり', minc=6,
      model='私 は バス に 乗ります 。', tr='{私:Aku} {乗ります:naik} {バス:bus}.', note='Kendaraan + に + 乗ります. Kata kerja ditaruh di akhir.', err='私 は バス を 乗ります (naik memakai に, bukan を; yang benar バスに 乗ります).'),
 dict(sf='近い', ar='dekat', cls='kata sifat い', ctx='Ceritakan bahwa stasiun dekat dari rumahmu.', re='近い|ちかい|chikai', minc=6,
      model='私 の 家 の 駅 は 近い です 。', tr='{駅:Stasiun} dekat rumahku.', note='Kata sifat い + です untuk bentuk sopan: 近いです. Lawannya 遠い.', err='駅 は 近い ます (kata sifat い memakai です, bukan ます).'),
 dict(sf='まっすぐ', ar='lurus', cls='kata keterangan', ctx='Seorang turis bertanya jalan. Katakan bahwa ia harus jalan lurus.', re='まっすぐ|massugu', minc=8,
      model='まっすぐ 行きます 。 駅 は 右 です 。', tr='{まっすぐ:Jalan lurus}. Stasiun ada di sebelah kanan.', note='まっすぐ ditaruh sebelum kata kerja gerak (行きます, 歩きます). Tidak memakai partikel.', err='まっすぐ を 行きます (まっすぐ tidak memakai を; yang benar まっすぐ 行きます).'),
 dict(sf='交番', ar='pos polisi', cls='kata benda', ctx='Kamu tersesat dan perlu bertanya jalan di pos polisi.', re='交番|こうばん|kouban', minc=7,
      model='交番 で 道 を 聞きます 。', tr='Bertanya jalan di {交番:pos polisi}.', note='Tempat kegiatan memakai で: 交番 で 道 を 聞きます. 交番 = pos polisi kecil di dekat stasiun.', err='交番 に 道 を 聞きます (tempat kegiatan memakai で; に dipakai untuk orang yang ditanya: 交番の 人に).'),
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
    allowed = '日一国人年大十二本中長出三時行見月後前生五間上東四今金九入学高円子外八六下来気小七山話女北午百書先名川千水半男西電校語土木聞食車何南万毎白天母火右読友左休父雨' + '駅切符道近遠隣角交番乗降曲郵便局銀歩私分'
    head = ('Tingkat: JLPT N5 (Jepang, Fase 1)\nKelas: Grammar+Writing 19, Kamis 10 Desember 2026 (tema Naik Kereta dan Bertanya Arah)\n'
            'Latihan: buat SATU kalimat sederhana (N5) dalam bahasa Jepang untuk tiap kata vocab hari ini (boleh memakai pola grammar hari ini).\n')
    tail = ('\nTolong koreksi tiap kalimat saya: tunjukkan kesalahan beserta alasannya, tuliskan versi perbaikannya (kana plus romaji), beri skor per kriteria (kata target dipakai dengan tepat, pola dan urutan kata, kosakata N5, tulisan dan tanda baca), '
            'lalu beri 3 catatan prioritas untuk latihan berikutnya.')
    return dict(t='kalimat', title='Buat kalimat dari vocab hari ini', level='JLPT N5: 5 kalimat, satu kata per soal',
                intro=autojp('Tulis SATU kalimat bahasa Jepang yang memakai kata target di tiap soal. Boleh juga memakai pola grammar hari ini (で 行きます, どこ ですか, の 隣, から…まで, を 曲がります). Cek mandiri hanya berupa centang per kriteria karena kalimat bebas tidak bisa dinilai benar/salah mutlak; hasil lengkapnya dikoreksi Claude lewat tombol salin di bawah.'),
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
    sub = ('Fase 1, Kamis 10 Desember 2026. Pola utama naik kendaraan dengan “de ikimasu” dan bertanya letak dengan “doko desu ka” dan “no tonari”; pola pendukung “kara … made” (waktu tempuh) dan petunjuk jalan “massugu ikimasu”, “kado o migi ni magarimasu”. '
           'Tema sama dengan Listening 20 dan Vocab 19 hari ini. Latihan, tugas Writing, lalu 5 soal membuat kalimat dari vocab hari ini.')
    how = ['Baca tab Pola: rumus, contoh, pasangan Formal dan Sehari-hari. Romaji selalu tampil di bawah teks Jepang; tombol Furigana mengatur kana kecil di atas kanji.',
           'Kerjakan Latihan (pilihan ganda dan isian). Setiap jawaban salah dibahas: kenapa salah, jawaban benar, contoh, dan tip.',
           'Tulis jawaban di tab Writing dan tab Kalimat Vocab, lihat cek mandiri, lalu salin dan tempel ke Project koreksi Writing di aplikasi Claude.']
    footer = ('Sumber/acuan: pola dasar JLPT N5 (partikel で, に, を, から…まで, どこ, posisi 前/隣/後ろ, kata kerja bentuk ます; jenis soal mengacu pada pola latihan umum seperti isi partikel dan pilih bentuk; soal dan contoh ditulis sendiri). '
              'Kosakata dan bacaan dicek ke JMdict (EDRDG) dan daftar N5 Tanos; kanji di luar 79 kanji N5 diberi furigana. Kata bertanda tambahan berada di luar daftar inti. Kelas dibuat dengan bantuan Claude.')
    footer = autojp(footer)
    jalib.shell_data_page(SHELL, OUT, 'Grammar+Writing 19 · Jepang JLPT N5 · Naik Kereta dan Bertanya Arah', 'Grammar+Writing 19: Jepang JLPT N5 · Naik Kereta dan Bertanya Arah', sub, how, footer, data)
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
