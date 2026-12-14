"""Grammar+Writing-25 Jepang JLPT N5 (Selasa 15 Des 2026): hobi dan waktu luang.
Pola utama: 〜 が 好き です / 上手 です / 下手 です dan 〜 を / で 〜 ます; pendukung: 〜 ませんか / 〜 ましょう dan waktu/frekuensi (に, 毎週, よく).
Bacaan: furigana di atas kanji (toggle), romaji SELALU di bawah tiap kata (jalib8). Tambahan: 5 soal Kalimat Vocab."""
import sys, os, re, json
sys.path.insert(0, os.path.dirname(__file__))
import jalib
from jalib import jdump, shell_data_page, HL_CSS, esc_attr  # noqa
from jalib8 import Sent8, JA8_CSS

ROOT = '/home/claude/vocab-1'
OUT = ROOT + '/grammar-writing-25/2026-12/grammar-writing-25_selasa_15_12_2026.html'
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
jalib.LEX.update({
    '写真': ('しゃしん', 'shashin'), '音楽': ('おんがく', 'ongaku'), '映画': ('えいが', 'eiga'), '料理': ('りょうり', 'ryouri'), '歌': ('うた', 'uta'), '好き': ('すき', 'suki'), '上手': ('じょうず', 'jouzu'), '下手': ('へた', 'heta'),
    '公園': ('こうえん', 'kouen'), '毎週': ('まいしゅう', 'maishuu'), '走ります': ('はしります', 'hashirimasu'), '泳ぎます': ('およぎます', 'oyogimasu'), '弾きます': ('ひきます', 'hikimasu'), '歌います': ('うたいます', 'utaimasu'),
    '読みます': ('よみます', 'yomimasu'), '撮ります': ('とります', 'torimasu'), '楽しい': ('たのしい', 'tanoshii'), '見ます': ('みます', 'mimasu'), '毎日': ('まいにち', 'mainichi'), '日曜日': ('にちようび', 'nichiyoubi'), '土曜日': ('どようび', 'doyoubi'),
    '母': ('はは', 'haha'), '本': ('ほん', 'hon'), '夜': ('よる', 'yoru'), '先週': ('せんしゅう', 'senshuu'), '飲みます': ('のみます', 'nomimasu'), '見ません': ('みません', 'mimasen'), '見ました': ('みました', 'mimashita'), '見': ('み', 'mi'),
    '行きましょう': ('いきましょう', 'ikimashou'), '会いましょう': ('あいましょう', 'aimashou'), '行きません': ('いきません', 'ikimasen'), '行き': ('いき', 'iki'), '二時': ('にじ', 'niji'), '映画館': ('えいがかん', 'eigakan'), '何': ('なに', 'nani'),
    '友だち': ('ともだち', 'tomodachi'), '上': ('じょう', 'jou'), '好': ('す', 'su'), '走る': ('はしる', 'hashiru'), '行きました': ('いきました', 'ikimashita'), '行く': ('いく', 'iku'), '来ます': ('きます', 'kimasu'), '先週': ('せんしゅう', 'senshuu'), '何': ('なに', 'nani'), '見る': ('みる', 'miru'),
})
jalib.KANAONLY.update({
    'ギター': 'gitaa', 'プール': 'puuru', 'カラオケ': 'karaoke', 'ピアノ': 'piano', 'よく': 'yoku', 'ときどき': 'tokidoki', 'とても': 'totemo', 'いっしょ': 'issho', 'ませんか': 'masenka', 'ましょう': 'mashou', 'ません': 'masen', 'いい': 'ii', 'でも': 'demo',
    'な': 'na', 'ゆか': 'yuka', 'けんた': 'kenta', 'さん': 'san', 'あの': 'ano', 'この': 'kono', 'ます': 'masu', 'ました': 'mashita', 'ませんか': 'masenka', 'はい': 'hai', 'いいえ': 'iie', 'ちょっと': 'chotto', 'そして': 'soshite',
})
FIX = {'写真': 1, '音楽': 2, '映画': 3, '料理': 4, '歌': 5, '好き': 6, '上手': 7, '下手': 1, '公園': 2, '毎週': 3, '走ります': 4, '泳ぎます': 5, '弾きます': 6, '歌います': 7, '読みます': 1, 'ギター': 2, '撮ります': 3, '楽しい': 4, '私': 5, '母': 6, '友だち': 7, '見ます': 4, 'よく': 5, 'ときどき': 6, '毎日': 7, 'ませんか': 1, 'ましょう': 2}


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
        ('写真', 'foto', ''), ('音楽', 'musik', ''), ('映画', 'film', ''), ('料理', 'masakan; memasak', ''), ('歌', 'lagu', ''), ('好き', 'suka', ''), ('上手', 'pandai', ''), ('下手', 'kurang pandai', ''),
        ('公園', 'taman', ''), ('毎週', 'setiap minggu', ''), ('走ります', 'berlari', ''), ('泳ぎます', 'berenang', ''), ('弾きます', 'memainkan (alat musik)', ''), ('歌います', 'bernyanyi', ''), ('読みます', 'membaca', ''),
        ('ギター', 'gitar', 'tambahan'), ('撮ります', 'memotret', 'tambahan'), ('楽しい', 'menyenangkan', 'tambahan'),
        ('見ます', 'menonton; melihat', 'tambahan baru'), ('毎日', 'setiap hari', 'tambahan baru'), ('よく', 'sering', 'tambahan baru'), ('ときどき', 'kadang-kadang', 'tambahan baru'),
    ]
    out = []
    for jp, ar, tag in rows:
        out.append('<div class="exl"><div class="zhq" lang="ja">%s</div><div class="gloss" lang="id">%s%s</div></div>' % (
            S(jp).glyph(), T('{%s:%s}' % (jp, ar)) if jp in FIX else ar, (' <span class="ir">(%s)</span>' % tag) if tag else ''))
    return '<div class="exs" style="display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:8px">%s</div>' % ''.join(out)


def pola():
    a1 = art(['写真 が 好き です', '歌 が 上手 です'],
             'Pola utama 1: hal yang disukai atau dikuasai ditandai が. Susunan: Hal + が + 好き です (suka) / 上手 です (pandai) / 下手 です (kurang pandai). Menanyakan: 何 が 好き ですか (apa yang kamu suka?). 好き, 上手, dan 下手 adalah kata sifat な; di depan です tidak berubah. Kata keterangan とても (sangat) boleh ditaruh sebelumnya.',
             [('私 は 写真 が 好き です 。', '{私:Aku} {好き:suka} {写真:foto}.'), ('ゆか さん は 歌 が 上手 です 。', '{ゆか:Yuka} {上手:pandai} {歌:menyanyi}.'), ('私 は 料理 が 下手 です 。', '{私:Aku} {下手:kurang pandai} {料理:memasak}.'),
              ('何 が 好き です か 。', 'Apa yang kamu {好き:suka}?'), ('母 は 料理 が とても 上手 です 。', '{母:Ibuku} sangat {上手:pandai} {料理:memasak}.')],
             'Formal: [[音楽 が 好き です 。]] Sehari-hari: [[音楽 、 好き ！]] (が dan です dihilangkan). Salah umum: [[写真 を 好き です]] (hal yang disukai memakai が, bukan を) dan [[上手 の 歌]] (pandai menyanyi = 歌 が 上手).')
    a2 = art(['ギター を 弾きます', '公園 で 走ります'],
             'Pola utama 2: kegiatan. Benda yang dikenai kegiatan ditandai を: 本 を 読みます (membaca buku), ギター を 弾きます (memainkan gitar), 写真 を 撮ります (memotret). Tempat kegiatan ditandai で: 公園 で 走ります (berlari di taman), プール で 泳ぎます (berenang di kolam). Kata kerja bentuk ます ada di akhir kalimat.',
             [('本 を 読みます 。', 'Aku {読みます:membaca} buku.'), ('ギター を 弾きます 。', 'Aku {弾きます:memainkan} {ギター:gitar}.'), ('公園 で 走ります 。', 'Aku {走ります:berlari} di {公園:taman}.'),
              ('プール で 泳ぎます 。', 'Aku {泳ぎます:berenang} di kolam renang.'), ('カラオケ で 歌います 。', 'Aku {歌います:bernyanyi} di karaoke.')],
             'Formal: [[公園 で 走ります 。]] Sehari-hari: [[公園 で 走る 。]] (bentuk kamus; perkenalan). Salah umum: [[公園 を 走ります]] (tempat kegiatan memakai で) dan [[ギター で 弾きます]] (benda memakai を, bukan で).')
    a3 = art(['映画 を 見ません か', '会いましょう'],
             'Pola pendukung 1: mengajak. ～ ませんか = “mau ~?” (ajakan sopan). Jawaban setuju atau ajakan balik: ～ ましょう = “ayo ~”. Bentuk: kata kerja ます, buang ます, tambahkan ませんか / ましょう. Contoh: 見ます → 見ませんか / 見ましょう. Setuju: いい です ね.',
             [('日曜日 に 映画 を 見ません か 。', 'Hari Minggu mau menonton {映画:film}?'), ('いい です ね 。', 'Boleh, ya.'), ('いっしょ に 行きましょう 。', 'Ayo pergi bersama.'), ('二時 に 会いましょう 。', 'Ayo bertemu jam dua.')],
             'Formal: [[いっしょ に カラオケ へ 行きません か 。]] Sehari-hari: [[いっしょ に カラオケ 行く ？]] Salah umum: [[映画 を 見ます か]] (itu hanya pertanyaan “menonton film?”, bukan ajakan; pakai 見ませんか).')
    a4 = art(['毎週 日曜日 に', 'よく 走ります'],
             'Pola pendukung 2: waktu dan frekuensi. Waktu tertentu memakai に: 日曜日 に (pada hari Minggu), 夜 に (pada malam hari). 毎日 (setiap hari) dan 毎週 (setiap minggu) tidak memakai に. Frekuensi: よく = sering, ときどき = kadang-kadang; diletakkan sebelum kata kerja.',
             [('毎週 日曜日 に 走ります 。', 'Setiap hari Minggu aku {走ります:berlari}.'), ('毎日 ギター を 弾きます 。', 'Setiap hari aku {弾きます:memainkan} {ギター:gitar}.'), ('よく 公園 へ 行きます 。', 'Aku sering pergi ke {公園:taman}.'),
              ('ときどき 映画 を 見ます 。', 'Kadang-kadang aku menonton {映画:film}.')],
             'Formal: [[毎週 日曜日 に 公園 へ 行きます 。]] Sehari-hari: [[毎週 日曜日 、 公園 に 行く 。]] Salah umum: [[毎週 に 走ります]] (毎週 tanpa に) dan [[日曜日 を 走ります]] (waktu memakai に).')
    intro = ('<h3 lang="id">Pola utama: ' + J('写真 が 好き です') + ' dan ' + J('公園 で 走ります') + ' (hobi dan kegiatan)</h3>'
             '<p class="instr" lang="id">Tema sama dengan Listening 26 dan Vocab 25 hari ini: hobi dan waktu luang. Butir dasar N5: partikel が (suka dan kemampuan), を (benda), で (tempat kegiatan), に (waktu), ～ ませんか / ～ ましょう (ajakan), serta kata keterangan frekuensi (毎週, 毎日, よく, ときどき). Kata kerja bentuk ます ada di akhir kalimat.</p>')
    kata = ('<h3 lang="id">Kata hari ini</h3><p class="instr" lang="id">Semua kata di bawah sama dengan Vocab 25 (bertanda tambahan: di luar 15 kata inti). Empat kata di bagian akhir (見ます, 毎日, よく, ときどき) adalah tambahan khusus kelas ini.</p>' + kata_hari_ini())
    return intro + '<div class="exs" style="gap:12px">' + a1 + a2 + a3 + a4 + '</div>' + kata


# ------------------------------------------------------------------ tab 2: latihan
def mcq_g():
    qs = []
    def add(q, opts, ans, why, tip):
        assert len(opts) == 4 and len(why) == 4
        qs.append(dict(q=T(q), opts=[J(o) for o in opts], ans=ans, why=[T(w) for w in why], tip=T(tip)))

    add('Kamu suka foto. Kalimat yang tepat adalah …',
        ['写真 を 好き です 。', '写真 が 好き です 。', '写真 に 好き です 。', '写真 で 好き です 。'], 1,
        ['を menandai benda yang dikenai kegiatan, tetapi hal yang disukai memakai が. ' + ex('本 を 読みます 。', 'Aku {読みます:membaca} buku.'),
         'Benar. Hal yang disukai + {が:が} + {好き:好き} です. ' + ex('写真 が 好き です 。', '{好き:Suka} {写真:foto}.'),
         'に menandai waktu atau tujuan, bukan hal yang disukai. ' + ex('日曜日 に 走ります 。', 'Pada hari Minggu aku {走ります:berlari}.'),
         'で menandai tempat kegiatan, bukan hal yang disukai. ' + ex('公園 で 走ります 。', 'Aku {走ります:berlari} di {公園:taman}.')],
        'Suka dan pandai = が.')
    add('Partikel yang tepat: ' + J('歌 ＿＿＿ 上手 です 。') + ' (pandai menyanyi)',
        ['を', 'が', 'で', 'に'], 1,
        ['を dipakai untuk benda dengan kata kerja, bukan pada 上手. ' + ex('本 を 読みます 。', 'Aku {読みます:membaca} buku.'),
         'Benar. Hal yang dikuasai ditandai {が:が}: 歌 が 上手 です. ' + ex('歌 が 上手 です 。', '{上手:Pandai} {歌:menyanyi}.'),
         'で menandai tempat kegiatan. ' + ex('カラオケ で 歌います 。', 'Aku {歌います:bernyanyi} di karaoke.'),
         'に menandai waktu atau tujuan. ' + ex('日曜日 に 映画 を 見ます 。', 'Pada hari Minggu aku {映画:menonton film}.')],
        '上手 / 下手 / 好き → が.')
    add('Partikel yang tepat: ' + J('ギター ＿＿＿ 弾きます 。') + ' (memainkan gitar)',
        ['が', 'を', 'で', 'へ'], 1,
        ['が dipakai pada 好き / 上手, bukan pada kata kerja 弾きます. ' + ex('ギター が 好き です 。', '{好き:Suka} {ギター:gitar}.'),
         'Benar. Benda yang dikenai kegiatan memakai {を:を}: ギター を 弾きます. ' + ex('ギター を 弾きます 。', 'Aku {弾きます:memainkan} {ギター:gitar}.'),
         'で menandai tempat, bukan benda. ' + ex('プール で 泳ぎます 。', 'Aku {泳ぎます:berenang} di kolam renang.'),
         'へ menandai arah tujuan. ' + ex('公園 へ 行きます 。', 'Aku pergi ke {公園:taman}.')],
        'Benda + を + kata kerja.')
    add('Partikel yang tepat: ' + J('公園 ＿＿＿ 走ります 。') + ' (berlari di taman)',
        ['を', 'が', 'で', 'と'], 2,
        ['を menandai benda, bukan tempat kegiatan. ' + ex('本 を 読みます 。', 'Aku {読みます:membaca} buku.'),
         'が menandai subjek atau hal yang disukai, bukan tempat. ' + ex('写真 が 好き です 。', '{好き:Suka} {写真:foto}.'),
         'Benar. Tempat kegiatan ditandai {で:で}: 公園 で 走ります. ' + ex('公園 で 走ります 。', 'Aku {走ります:berlari} di {公園:taman}.'),
         'と berarti “dan/bersama”. ' + ex('友だち と 走ります 。', 'Aku {走ります:berlari} bersama teman.')],
        'Tempat kegiatan = で.')
    add('Kamu mengajak temanmu menonton film dengan sopan. Kalimat yang tepat adalah …',
        ['映画 を 見ません か 。', '映画 を 見ます か 。', '映画 を 見ました 。', '映画 が 見ます 。'], 0,
        ['Benar. Ajakan sopan: kata kerja ます → ～ ませんか. ' + ex('映画 を 見ません か 。', 'Mau {映画:menonton film}?'),
         'Itu pertanyaan netral “menonton film?”, bukan ajakan. ' + ex('映画 を 見ます 。', 'Aku {映画:menonton film}.'),
         '見ました = sudah menonton (lampau), bukan ajakan. ' + ex('先週 映画 を 見ました 。', 'Minggu lalu aku {映画:menonton film}.'),
         'が tidak dipakai di sini; benda dari 見ます memakai を. ' + ex('映画 を 見ます 。', 'Aku {映画:menonton film}.')],
        'Ajakan: ～ ませんか; ajakan balik: ～ ましょう.')
    add('Temanmu berkata ' + J('いっしょ に 行きません か 。') + ' Kamu setuju dan ingin pergi. Jawaban yang tepat adalah …',
        ['はい 、 行きましょう 。', 'いいえ 、 行きます 。', 'はい 、 行きません 。', 'いいえ 、 行きました 。'], 0,
        ['Benar. Setuju dengan ajakan: はい + ～ ましょう. ' + ex('はい 、 行きましょう 。', 'Ya, ayo pergi.'),
         'いいえ berarti menolak, tetapi 行きます berarti pergi; maknanya bertentangan. ' + ex('いいえ 、 行きません 。', 'Tidak, aku tidak pergi.'),
         'はい lalu 行きません juga bertentangan: ya tetapi tidak pergi. ' + ex('はい 、 行きます 。', 'Ya, aku pergi.'),
         'いいえ lalu 行きました (sudah pergi) tidak menjawab ajakan. ' + ex('はい 、 いい です ね 。', 'Ya, boleh, ya.')],
        'はい + ましょう = setuju; いいえ + ちょっと… = menolak halus.')
    add('Setiap hari Minggu kamu berlari. Kalimat yang tepat adalah …',
        ['毎週 日曜日 に 走ります 。', '毎週 に 日曜日 走ります 。', '毎週 日曜日 を 走ります 。', '日曜日 毎週 で 走ります 。'], 0,
        ['Benar. 毎週 tanpa に, hari tertentu memakai に. ' + ex('毎週 日曜日 に 走ります 。', '{毎週:Setiap minggu} pada hari Minggu aku {走ります:berlari}.'),
         '毎週 tidak memakai に. ' + ex('毎週 公園 で 走ります 。', '{毎週:Setiap minggu} aku {走ります:berlari} di {公園:taman}.'),
         'を tidak menandai waktu; hari memakai に. ' + ex('日曜日 に 映画 を 見ます 。', 'Pada hari Minggu aku {映画:menonton film}.'),
         'で menandai tempat, bukan waktu. ' + ex('公園 で 走ります 。', 'Aku {走ります:berlari} di {公園:taman}.')],
        'Hari tertentu + に; 毎日 / 毎週 tanpa に.')
    add('Kamu sering berenang di kolam renang. Kalimat yang tepat adalah …',
        ['よく プール で 泳ぎます 。', 'プール で よく を 泳ぎます 。', '泳ぎます よく プール で 。', 'プール を よく 泳ぎます 。'], 0,
        ['Benar. Kata keterangan frekuensi よく sebelum kata kerja; tempat + で. ' + ex('よく プール で 泳ぎます 。', '{よく:Sering} {泳ぎます:berenang} di kolam renang.'),
         'を tidak dipakai setelah よく. ' + ex('よく 公園 へ 行きます 。', '{よく:Sering} pergi ke {公園:taman}.'),
         'Kata kerja harus ada di akhir kalimat. ' + ex('公園 で 走ります 。', 'Aku {走ります:berlari} di {公園:taman}.'),
         'Tempat kegiatan memakai で, bukan を. ' + ex('プール で 泳ぎます 。', 'Aku {泳ぎます:berenang} di kolam renang.')],
        'Urutan: waktu/frekuensi + tempat で + benda を + kata kerja.')
    add('Kamu kurang pandai memasak. Kalimat yang tepat adalah …',
        ['私 は 料理 が 下手 です 。', '私 は 料理 を 下手 です 。', '私 は 料理 が 上手 です 。', '私 は 料理 で 下手 です 。'], 0,
        ['Benar. Hal yang dikuasai + が + 下手 です. ' + ex('私 は 料理 が 下手 です 。', '{私:Aku} {下手:kurang pandai} {料理:memasak}.'),
         'を tidak dipakai pada 下手. ' + ex('本 を 読みます 。', 'Aku {読みます:membaca} buku.'),
         '上手 berarti pandai, kebalikan dari yang ingin dikatakan. ' + ex('母 は 料理 が 上手 です 。', '{母:Ibuku} {上手:pandai} {料理:memasak}.'),
         'で menandai tempat kegiatan. ' + ex('公園 で 走ります 。', 'Aku {走ります:berlari} di {公園:taman}.')],
        '下手 = kurang pandai (lawan 上手).')
    add('Temanmu bertanya ' + J('何 が 好き です か 。') + ' Jawaban yang tepat (aku suka musik) adalah …',
        ['音楽 が 好き です 。', '音楽 を 好き です 。', '音楽 に 好き です 。', '音楽 で 好き です 。'], 0,
        ['Benar. Hal yang disukai + が + 好き です. ' + ex('音楽 が 好き です 。', '{好き:Suka} {音楽:musik}.'),
         'を tidak dipakai pada 好き. ' + ex('ギター を 弾きます 。', 'Aku {弾きます:memainkan} {ギター:gitar}.'),
         'に tidak menandai hal yang disukai. ' + ex('日曜日 に 走ります 。', 'Pada hari Minggu aku {走ります:berlari}.'),
         'で menandai tempat kegiatan. ' + ex('プール で 泳ぎます 。', 'Aku {泳ぎます:berenang} di kolam renang.')],
        '何 が 好き ですか → ～ が 好き です.')
    return dict(t='mcq', title=T('Pilihan ganda: が 好き, を, で, ませんか, に'), instr='Pilih satu jawaban. Pembahasan semua opsi muncul setelah menjawab.', qs=qs)


def fill_g():
    qs = []
    def add(q, ans, show, e, tip, hint='hiragana atau romaji'):
        qs.append(dict(q=T(q), ans=ans, show=T(show), e=T(e), hint=hint, tip=T(tip)))
    add(J('写真 ＿＿＿ 好き です 。') + ' (partikel hal yang disukai)', ['ga', 'が'], '[[が]] (ga)', 'Hal yang disukai memakai {好き:が}. ' + ex('写真 が 好き です 。', '{好き:Suka} {写真:foto}.'), 'Suka dan pandai: が.')
    add(J('公園 ＿＿＿ 走ります 。') + ' (partikel tempat kegiatan)', ['de', 'で'], '[[で]] (de)', 'Tempat kegiatan memakai で. ' + ex('公園 で 走ります 。', 'Aku {走ります:berlari} di {公園:taman}.'), 'Tempat kegiatan = で.')
    add(J('ギター ＿＿＿ 弾きます 。') + ' (partikel benda)', ['o', 'wo', 'を'], '[[を]] (o)', 'Benda yang dikenai kegiatan memakai を. ' + ex('ギター を 弾きます 。', 'Aku {弾きます:memainkan} {ギター:gitar}.'), 'を dibaca “o”.')
    add(J('映画 を 見 ＿＿＿ 。') + ' (ajakan sopan: “mau menonton film?”)', ['masenka', 'ませんか', 'ません か', 'masen ka'], '[[見 ませんか]] (mi masen ka)', 'Ajakan sopan: kata kerja ます → {映画:ませんか}. ' + ex('映画 を 見ません か 。', 'Mau {映画:menonton film}?'), 'ます → ませんか.', 'hiragana atau romaji')
    add(J('いっしょ に 行き ＿＿＿ 。') + ' (ajakan: “ayo pergi”)', ['mashou', 'ましょう'], '[[ましょう]] (mashou)', 'Ajakan “ayo” memakai ましょう. ' + ex('いっしょ に 行きましょう 。', 'Ayo pergi bersama.'), 'ます → ましょう.')
    add(J('私 は 料理 が ＿＿＿ です 。') + ' (kurang pandai)', ['heta', 'へた', '下手'], '[[下手]] (heta)', 'Kurang pandai = {下手:下手}. ' + ex('私 は 料理 が 下手 です 。', '{私:Aku} {下手:kurang pandai} {料理:memasak}.'), '下手 (heta) lawan 上手 (jouzu).')
    return dict(t='fill', title='Isian', instr='Ketik jawaban lalu tekan Periksa. Hiragana, kanji, atau romaji diterima.', qs=qs)


# ------------------------------------------------------------------ tab 3: writing
def writing():
    model_dsl = ['私 は 音楽 が 好き です 。', '毎日 ギター を 弾きます 。', 'でも 、 ギター が 下手 です 。', '日曜日 に 公園 で 歌 を 歌います 。', 'いっしょ に 公園 へ 行きません か 。']
    tr = ['Aku suka musik.', 'Setiap hari aku memainkan gitar.', 'Tetapi aku kurang pandai gitar.', 'Pada hari Minggu aku bernyanyi di taman.', 'Mau pergi ke taman bersama?']
    model = '<br>'.join('<span lang="ja">%s</span><br><span class="ir" lang="id">%s</span>' % (S(d).glyph(), t) for d, t in zip(model_dsl, tr))
    prompt = ('Perkenalkan hobimu kepada temanmu. Tulis 3 sampai 6 kalimat sederhana: (1) sebut hobimu dengan ' + J('～ が 好き です') + ', (2) sebut kegiatannya dengan ' + J('ギター を 弾きます') + ' atau ' + J('公園 で 走ります') + ' (boleh pakai ' + J('毎日') + ' atau ' + J('毎週') + '), '
              '(3) sebut hal yang kamu ' + J('上手') + ' atau ' + J('下手') + ' dengan ' + J('歌 が 上手 です') + ', dan (4) ajak temanmu dengan ' + J('～ ませんか') + ' atau ' + J('～ ましょう') + '. Boleh hiragana saja; kanji seperti 音楽, 映画, 公園 boleh dipakai. Setiap kalimat diakhiri 。 atau ？.')
    copy = ('Tingkat: JLPT N5 (Jepang, Fase 1)\nKelas: Grammar+Writing 25, Selasa 15 Desember 2026\nSoal: Perkenalkan hobimu kepada temanmu. Tulis 3 sampai 6 kalimat sederhana: (1) sebut hobimu dengan ～が 好きです, (2) sebut kegiatannya dengan ～を ～ます atau ～で ～ます (boleh pakai 毎日 atau 毎週), '
            '(3) sebut hal yang kamu 上手 atau 下手 dengan ～が 上手/下手です, (4) ajak temanmu dengan ～ませんか atau ～ましょう.\n\nJawaban saya:\n{{ANSWER}}\n\n'
            'Tolong koreksi jawaban saya: tunjukkan setiap kesalahan beserta alasannya, tuliskan versi perbaikannya (kana plus romaji), beri skor per kriteria (isi, pola, kosakata, tulisan dan tanda baca), dan beri 3 catatan prioritas untuk latihan berikutnya.')
    return dict(t='writing', title='Writing: memperkenalkan hobi', level='JLPT N5: 3 sampai 6 kalimat sederhana', prompt=autojp(prompt), placeholder='Tulis jawabanmu di sini (hiragana atau kanji).',
                checks=[dict(label='3 sampai 6 kalimat', kind='sent', min=3, max=6),
                        dict(label='Ada ' + J('が 好き です'), kind='re', re='(が|ga).*(好き|すき|suki)'),
                        dict(label='Ada kegiatan dengan ' + J('を') + ' atau ' + J('で') + ' + kata kerja ' + J('ます'), kind='re', re='(を|で|wo|o |de ).*(ます|masu)'),
                        dict(label='Menyebut ' + J('上手') + ' atau ' + J('下手'), kind='re', re='上手|下手|じょうず|へた|jouzu|heta'),
                        dict(label='Ada ajakan ' + J('ませんか') + ' atau ' + J('ましょう'), kind='re', re='ませんか|ません か|ましょう|masenka|masen ka|mashou'),
                        dict(label='Diakhiri tanda baca 。 ！ ？', kind='end')],
                model=model,
                rubric=[autojp(r) for r in ['Isi (2 poin): menyebut hobi, kegiatannya, hal yang pandai/kurang pandai, dan mengajak teman.',
                        'Pola (2 poin): ～ が 好き です; ～ を ます; ～ で ます; ～ が 上手 / 下手 です; ～ ませんか / ～ ましょう (bukan ～ を 好き です).',
                        'Kosakata (1 poin): memakai kata dari kelas hari ini (写真, 音楽, 映画, 料理, 歌, 公園, 走ります, 泳ぎます, 弾きます, 歌います, 読みます).',
                        'Tulisan dan tanda baca (1 poin): hiragana/kanji tepat, setiap kalimat diakhiri 。 atau ？.']],
                copy=copy)


# ------------------------------------------------------------------ tab 4: kalimat vocab (5 soal)
KAL = [
 dict(sf='写真', ar='foto', cls='kata benda', ctx='Ceritakan bahwa kamu suka memotret foto bunga atau pemandangan.', re='写真|しゃしん|shashin', minc=7,
      model='私 は 写真 が 好き です 。', tr='{私:Aku} suka {写真:foto}.', note='Benda + が + 好き です. 写真を 撮ります = memotret (benda memakai を).', err='写真 を 好き です (hal yang disukai memakai が; yang benar 写真が 好きです).'),
 dict(sf='映画', ar='film', cls='kata benda', ctx='Ajak temanmu menonton film hari Minggu.', re='映画|えいが|eiga', minc=8,
      model='日曜日 に 映画 を 見ません か 。', tr='Hari Minggu mau menonton {映画:film}?', note='Waktu tertentu memakai に; benda dari 見ます memakai を; ajakan sopan ～ ませんか.', err='日曜日 を 映画 を 見ます (hari tertentu memakai に; yang benar 日曜日に).'),
 dict(sf='上手', ar='pandai', cls='kata sifat な', ctx='Ceritakan bahwa ibumu (atau temanmu) pandai memasak atau menyanyi.', re='上手|じょうず|jouzu', minc=7,
      model='母 は 料理 が 上手 です 。', tr='{母:Ibuku} {上手:pandai} memasak.', note='Hal yang dikuasai + が + 上手 です. Kata sifat な tidak berubah di depan です. Kata とても (sangat) boleh ditambahkan sebelumnya.', err='母 は 料理 を 上手 です (hal yang dikuasai memakai が, bukan を).'),
 dict(sf='泳ぎます', ar='berenang', cls='kata kerja', ctx='Ceritakan bahwa kamu berenang di kolam renang setiap hari Sabtu.', re='泳ぎます|およぎます|oyogimasu|泳ぎ|およぎ', minc=9,
      model='毎週 土曜日 に プール で 泳ぎます 。', tr='{毎週:Setiap minggu} pada hari Sabtu aku {泳ぎます:berenang} di kolam renang.', note='毎週 tanpa に; hari tertentu memakai に; tempat kegiatan memakai で.', err='プール を 泳ぎます (tempat kegiatan memakai で; yang benar プールで 泳ぎます).'),
 dict(sf='毎週', ar='setiap minggu', cls='kata keterangan', ctx='Ceritakan kegiatan rutinmu setiap minggu (berlari, bermain gitar, atau lainnya).', re='毎週|まいしゅう|maishuu', minc=7,
      model='毎週 公園 で 走ります 。', tr='{毎週:Setiap minggu} aku {走ります:berlari} di taman.', note='毎週 tanpa partikel, diletakkan di awal kalimat sebelum tempat dan kata kerja.', err='毎週 に 公園 で 走ります (毎週 tidak memakai に).'),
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
    allowed = '日一国人年大十二本中長出三時行見月後前生五間上東四今金九入学高円子外八六下来気小七山話女北午百書先名川千水半男西電校語土木聞食車何南万毎白天母火右読友左休父雨' + '駅切符道近遠隣角交番乗降曲郵便局銀歩私分' + '写真音楽映画料理歌好手公園週走泳弾撮楽飲曜'
    head = ('Tingkat: JLPT N5 (Jepang, Fase 1)\nKelas: Grammar+Writing 25, Selasa 15 Desember 2026 (tema Hobi dan Waktu Luang)\n'
            'Latihan: buat SATU kalimat sederhana (N5) dalam bahasa Jepang untuk tiap kata vocab hari ini (boleh memakai pola grammar hari ini).\n')
    tail = ('\nTolong koreksi tiap kalimat saya: tunjukkan kesalahan beserta alasannya, tuliskan versi perbaikannya (kana plus romaji), beri skor per kriteria (kata target dipakai dengan tepat, pola dan urutan kata, kosakata N5, tulisan dan tanda baca), '
            'lalu beri 3 catatan prioritas untuk latihan berikutnya.')
    return dict(t='kalimat', title='Buat kalimat dari vocab hari ini', level='JLPT N5: 5 kalimat, satu kata per soal',
                intro=autojp('Tulis SATU kalimat bahasa Jepang yang memakai kata target di tiap soal. Boleh juga memakai pola grammar hari ini (が 好き です, を / で + kata kerja, ませんか, に + waktu). Cek mandiri hanya berupa centang per kriteria karena kalimat bebas tidak bisa dinilai benar/salah mutlak; hasil lengkapnya dikoreksi Claude lewat tombol salin di bawah.'),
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
    sub = ('Fase 1, Selasa 15 Desember 2026. Pola utama suka dan kemampuan dengan “ga suki desu”, “ga jouzu desu” dan kegiatan dengan “o ... masu”, “de ... masu”; pola pendukung ajakan “masen ka” / “mashou” serta waktu dan frekuensi (“ni”, “maishuu”, “yoku”). '
           'Tema sama dengan Listening 26 dan Vocab 25 hari ini. Latihan, tugas Writing, lalu 5 soal membuat kalimat dari vocab hari ini.')
    how = ['Baca tab Pola: rumus, contoh, pasangan Formal dan Sehari-hari. Romaji selalu tampil di bawah teks Jepang; tombol Furigana mengatur kana kecil di atas kanji.',
           'Kerjakan Latihan (pilihan ganda dan isian). Setiap jawaban salah dibahas: kenapa salah, jawaban benar, contoh, dan tip.',
           'Tulis jawaban di tab Writing dan tab Kalimat Vocab, lihat cek mandiri, lalu salin dan tempel ke Project koreksi Writing di aplikasi Claude.']
    footer = ('Sumber/acuan: pola dasar JLPT N5 (partikel が, を, で, に, ～ ませんか / ～ ましょう, kata keterangan frekuensi, kata kerja bentuk ます; jenis soal mengacu pada pola latihan umum seperti isi partikel dan pilih bentuk; soal dan contoh ditulis sendiri). '
              'Kosakata dan bacaan dicek ke JMdict (EDRDG) dan daftar N5 Tanos; kanji di luar 79 kanji N5 diberi furigana. Kata bertanda tambahan berada di luar daftar inti. Kelas dibuat dengan bantuan Claude.')
    footer = autojp(footer)
    jalib.shell_data_page(SHELL, OUT, 'Grammar+Writing 25 · Jepang JLPT N5 · Hobi dan Waktu Luang', 'Grammar+Writing 25: Jepang JLPT N5 · Hobi dan Waktu Luang', sub, how, footer, data)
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
