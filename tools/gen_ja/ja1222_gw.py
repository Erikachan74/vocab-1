"""Grammar+Writing-35 Jepang JLPT N5 (Selasa 22 Des 2026): cuaca dan musim.
Pola utama: 今日 は ～ です / 雨 が 降ります, ～ です から (alasan), 季節 に / が 好き です; pendukung: ～ より (perbandingan).
Bacaan: furigana di atas kanji (toggle), romaji SELALU di bawah tiap kata (jalib8). Tambahan: 5 soal Kalimat Vocab."""
import sys, os, re, json
sys.path.insert(0, os.path.dirname(__file__))
import jalib
from jalib import jdump, shell_data_page, HL_CSS, esc_attr  # noqa
from jalib8 import Sent8, JA8_CSS

ROOT = '/home/claude/work-ja'
OUT = ROOT + '/grammar-writing-35/2026-12/grammar-writing-35_selasa_22_12_2026.html'
SHELL = ROOT + '/grammar-writing-9/2026-12/grammar-writing-9_kamis_3_12_2026.html'

jalib.PLAIN.update({'～': '', 'で': 'de', 'へ': 'e', 'から': 'kara', 'まで': 'made', '＿＿＿': '', 'この': 'kono', 'その': 'sono', 'あの': 'ano', 'どの': 'dono', 'ありません': 'arimasen', 'しか': 'shika'})
jalib.LEX.update({
    '涼しくない': ('すずしくない', 'suzushikunai'),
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
    'だけ': 'dake',
    'ください': 'kudasai', 'おねがいします': 'onegaishimasu', 'すみません': 'sumimasen', 'ありがとうございます': 'arigatou gozaimasu', 'どこ': 'doko', 'ここ': 'koko', 'そこ': 'soko', 'あそこ': 'asoko', 'これ': 'kore', 'それ': 'sore', 'あれ': 'are', 'どれ': 'dore',
    'あります': 'arimasu', 'います': 'imasu', 'いくら': 'ikura', 'だれ': 'dare', 'わたし': 'watashi', 'です': 'desu', 'ます': 'masu', 'ません': 'masen', 'ですか': 'desuka', 'ん': 'n', 'い': 'i', 'じゃ': 'ja', 'でも': 'demo', 'そして': 'soshite',
    'ひとつ': 'hitotsu', 'ふたつ': 'futatsu', 'みっつ': 'mittsu', 'よっつ': 'yottsu', 'とても': 'totemo', 'ちょっと': 'chotto', 'もっと': 'motto', 'トイレ': 'toire', 'パン': 'pan', 'おにぎり': 'onigiri', 'コンビニ': 'konbini', 'レジ': 'reji', 'シャツ': 'shatsu',
    'りんご': 'ringo', 'カレー': 'karee', 'ジュース': 'juusu', 'お茶': 'ocha', 'ペン': 'pen', 'ノート': 'nooto', 'どんな': 'donna', 'いい': 'ii', 'はい': 'hai', 'いいえ': 'iie', 'ませんか': 'masenka', 'ましょう': 'mashou', 'ですが': 'desuga', 'ね': 'ne',
    'ゆか': 'yuka', 'けんた': 'kenta', 'さん': 'san', 'ください': 'kudasai', 'ください。': 'kudasai', 'いつも': 'itsumo', 'よく': 'yoku', 'ときどき': 'tokidoki', 'ぜんぶ': 'zenbu', 'おつり': 'otsuri', 'くつ': 'kutsu', 'さいふ': 'saifu', 'ふく': 'fuku', 'ほしい': 'hoshii',
    'やすい': 'yasui', 'たかい': 'takai', 'の': 'no', 'ほしいです': 'hoshiidesu', 'こんど': 'kondo', 'ちがう': 'chigau',
})
FIX = {'天気': 1, '雨': 2, '雪': 3, '風': 4, '春': 5, '夏': 6, '秋': 7, '冬': 1, '暑い': 2, '寒い': 3, '涼しい': 5, '暖かい': 6, '晴れ': 7, '傘': 7, '降ります': 4, '降りません': 4, '曇り': 3, '帽子': 3, 'コート': 4,
       '今日': 5, '明日': 6, '朝': 7, '公園': 3, '行きます': 4, '家': 5, '青い': 6, '私': 5, '好き': 1, '海': 2, '使います': 1, '着ます': 2, '洗濯': 3, '季節': 4, '早く': 2, '帰ります': 7, '昨日': 7, 'どう': 3, 'どうして': 3}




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
jalib.LEX.update({
    '天気': ('てんき', 'tenki'), '雨': ('あめ', 'ame'), '雪': ('ゆき', 'yuki'), '風': ('かぜ', 'kaze'), '春': ('はる', 'haru'), '夏': ('なつ', 'natsu'), '秋': ('あき', 'aki'), '冬': ('ふゆ', 'fuyu'),
    '暑い': ('あつい', 'atsui'), '寒い': ('さむい', 'samui'), '涼しい': ('すずしい', 'suzushii'), '暖かい': ('あたたかい', 'atatakai'), '晴れ': ('はれ', 'hare'), '曇り': ('くもり', 'kumori'), '傘': ('かさ', 'kasa'),
    '降ります': ('ふります', 'furimasu'), '降りません': ('ふりません', 'furimasen'), '帽子': ('ぼうし', 'boushi'), '明日': ('あした', 'ashita'), '昨日': ('きのう', 'kinou'), '朝': ('あさ', 'asa'), '夕方': ('ゆうがた', 'yuugata'),
    '季節': ('きせつ', 'kisetsu'), '海': ('うみ', 'umi'), '着ます': ('きます', 'kimasu'), '使います': ('つかいます', 'tsukaimasu'), '洗濯': ('せんたく', 'sentaku'), '早く': ('はやく', 'hayaku'), '帰ります': ('かえります', 'kaerimasu'),
    '冷たい': ('つめたい', 'tsumetai'), '熱い': ('あつい', 'atsui'), '着る': ('きる', 'kiru'), '使う': ('つかう', 'tsukau'), '山': ('やま', 'yama'), '空': ('そら', 'sora'), '北': ('きた', 'kita'), '町': ('まち', 'machi'),
    '行きました': ('いきました', 'ikimashita'), '映画': ('えいが', 'eiga'), '見ます': ('みます', 'mimasu'), '昨日': ('きのう', 'kinou'), '弁当': ('べんとう', 'bentou'), '食べます': ('たべます', 'tabemasu'),
    '飲みます': ('のみます', 'nomimasu'), '二人': ('ふたり', 'futari'), '友だち': ('ともだち', 'tomodachi'), '歩きます': ('あるきます', 'arukimasu'), '休みます': ('やすみます', 'yasumimasu'),
})
jalib.KANAONLY.update({'おいしい': 'oishii', 'あと': 'ato', 'もっと': 'motto', 'どう': 'dou', 'どうして': 'doushite', 'コート': 'kooto', 'します': 'shimasu', 'あたたかい': 'atatakai', 'すずしい': 'suzushii',
                       'ぼく': 'boku', 'みんな': 'minna', 'いっしょ': 'issho', 'うみ': 'umi', 'かさ': 'kasa', 'あめ': 'ame', 'ゆき': 'yuki', 'はれ': 'hare', 'ふります': 'furimasu', 'さむい': 'samui', 'あつい': 'atsui',
                       'てんき': 'tenki', 'ふゆ': 'fuyu', 'なつ': 'natsu', 'はる': 'haru', 'あき': 'aki', 'だ': 'da', 'する': 'suru', 'ジュース': 'juusu', 'やま': 'yama', 'こうえん': 'kouen'})


def kata_hari_ini():
    rows = [
        ('天気', 'cuaca', ''), ('雨', 'hujan', ''), ('雪', 'salju', ''), ('風', 'angin', ''), ('春', 'musim semi', ''), ('夏', 'musim panas', ''), ('秋', 'musim gugur', ''), ('冬', 'musim dingin', ''),
        ('暑い', 'panas (cuaca)', ''), ('寒い', 'dingin (cuaca)', ''), ('涼しい', 'sejuk', ''), ('暖かい', 'hangat', ''), ('晴れ', 'cerah', ''), ('傘', 'payung', ''), ('降ります', 'turun (hujan, salju)', ''),
        ('曇り', 'berawan', 'tambahan'), ('帽子', 'topi', 'tambahan'), ('コート', 'mantel', 'tambahan'),
        ('今日', 'hari ini', 'pernah diajarkan'), ('明日', 'besok', 'pernah diajarkan'), ('どう', 'bagaimana', 'pernah diajarkan'),
        ('季節', 'musim', 'tambahan baru'), ('どうして', 'mengapa', 'tambahan baru'), ('～ から', 'karena ~', 'pola baru'),
    ]
    out = []
    for jp, ar, tag in rows:
        if jp.startswith('～'): glyph = J('～ から')
        else: glyph = S(jp).glyph()
        out.append('<div class="exl"><div class="zhq" lang="ja">%s</div><div class="gloss" lang="id">%s%s</div></div>' % (
            glyph, T('{%s:%s}' % (jp, ar)) if jp in FIX else ar, (' <span class="ir">(%s)</span>' % tag) if tag else ''))
    return '<div class="exs" style="display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:8px">%s</div>' % ''.join(out)


def pola():
    a1 = art(['今日 は 晴れ です', '雨 が 降ります'],
             'Pola utama 1: menyebut dan menanyakan cuaca. Menyebut: 今日 は + 晴れ / 曇り / 雨 / 雪 + です, atau dengan kata sifat い: 暑い (panas), 寒い (dingin), 涼しい (sejuk), 暖かい (hangat). Menanyakan: 今日 の 天気 は どう です か (bagaimana cuaca hari ini?). Hujan dan salju memakai kata kerja 降ります dan partikel が: 雨 が 降ります; negatif 降りません. Kata waktu (今日, 明日, 朝, 夕方) ditaruh di depan.',
             [('今日 は 晴れ です 。', '{今日:Hari ini} {晴れ:cerah}.'), ('明日 の 天気 は どう です か 。', 'Bagaimana {天気:cuaca} {明日:besok}?'), ('夕方 から 雨 が 降ります 。', 'Mulai sore, {雨:hujan} {降ります:turun}.'),
              ('今日 は 雨 が 降りません 。', '{今日:Hari ini} {雨:hujan} tidak {降りません:turun}.'), ('冬 に 雪 が 降ります 。', 'Pada {冬:musim dingin}, {雪:salju} {降ります:turun}.')],
             'Formal: [[今日 は 寒い です 。]] Sehari-hari: [[今日 、 寒い ね 。]] Salah umum: [[雨 を 降ります]] (hujan dan salju ditandai が, bukan を) dan [[今日 は 暑い な です]] (kata sifat い tidak memakai な).')
    a2 = art(['寒い です から 、 コート を 着ます'],
             'Pola utama 2: alasan dengan から. Rumus: alasan (bentuk sopan です / ます) + から + 、 + akibat = “karena A, maka B”. から ditaruh langsung setelah です / ます pada klausa alasan. Menanyakan alasan: どうして ～ です か (mengapa ~?), dijawab ～ です から.',
             [('寒い です から 、 コート を 着ます 。', 'Karena {寒い:dingin}, aku {着ます:memakai} {コート:mantel}.'), ('雨 です から 、 傘 を 使います 。', 'Karena {雨:hujan}, aku {使います:memakai} {傘:payung}.'),
              ('今日 は 晴れ です から 、 洗濯 を します 。', 'Karena {今日:hari ini} {晴れ:cerah}, aku {洗濯:mencuci}.'), ('明日 は 雪 です から 、 早く 帰ります 。', 'Karena {明日:besok} {雪:salju}, aku {早く:cepat} {帰ります:pulang}.')],
             'Formal: [[雨 です から 、 傘 を 使います 。]] Sehari-hari: [[雨 だ から 、 傘 使う 。]] Salah umum: [[傘 を 使います から 、 雨 です]] (alasan harus sebelum から) dan [[雨 から 、 傘 を 使います]] (sebelum から perlu です atau ます: 雨 です から).')
    a3 = art(['夏 に 海 へ 行きます', 'どの 季節 が 好き です か'],
             'Pola pendukung 1: musim dan kegiatan. Musim + に + tempat + へ 行きます: 夏 に 海 へ 行きます (pada musim panas aku pergi ke laut). Musim sebagai topik memakai は: 夏 は 暑い です. Menanyakan musim favorit: どの 季節 が 好き です か. Menjawab: 私 は 春 が 好き です. Yang disukai ditandai が.',
             [('春 に 公園 へ 行きます 。', 'Pada {春:musim semi} aku pergi ke {公園:taman}.'), ('夏 に 海 へ 行きます 。', 'Pada {夏:musim panas} aku pergi ke {海:laut}.'), ('どの 季節 が 好き です か 。', '{季節:Musim} apa yang kamu {好き:suka}?'),
              ('私 は 秋 が 好き です 。', '{私:Aku} {好き:suka} {秋:musim gugur}.')],
             'Formal: [[私 は 春 が 好き です 。]] Sehari-hari: [[春 、 好き ！]] Salah umum: [[夏 を 海 へ 行きます]] (musim sebagai waktu memakai に, bukan を) dan [[春 を 好き です]] (yang disukai memakai が, bukan を).')
    a4 = art(['夏 は 冬 より 暑い です'],
             'Pola pendukung 2: membandingkan dengan より. A は B より + kata sifat + です = “A lebih ~ daripada B”. より ditaruh langsung setelah pembanding B; kata sifat tidak berubah bentuk.',
             [('夏 は 冬 より 暑い です 。', '{夏:Musim panas} lebih {暑い:panas} daripada {冬:musim dingin}.'), ('今日 は 昨日 より 寒い です 。', '{今日:Hari ini} lebih {寒い:dingin} daripada {昨日:kemarin}.'),
              ('秋 は 夏 より 涼しい です 。', '{秋:Musim gugur} lebih {涼しい:sejuk} daripada {夏:musim panas}.'), ('春 は 冬 より 暖かい です 。', '{春:Musim semi} lebih {暖かい:hangat} daripada {冬:musim dingin}.')],
             'Formal: [[春 は 冬 より 暖かい です 。]] Sehari-hari: [[春 、 冬 より あたたかい ！]] Salah umum: [[夏 は より 冬 暑い です]] (より harus langsung setelah pembanding) dan [[夏 は 冬 が 暑い です]] (perbandingan memakai より, bukan が).')
    intro = ('<h3 lang="id">Pola utama: ' + J('今日 は 晴れ です') + ' dan ' + J('寒い です から') + ' (cuaca dan musim)</h3>'
             '<p class="instr" lang="id">Tema sama dengan Listening 36 dan Vocab 35 hari ini: cuaca dan musim. Butir dasar N5: menyebut dan menanyakan cuaca (今日 は ～ です, 天気 は どう です か, 雨 が 降ります), alasan dengan から, musim + に dan が 好き です, serta perbandingan dengan より.</p>')
    kata = ('<h3 lang="id">Kata hari ini</h3><p class="instr" lang="id">Semua kata di bawah sama dengan Vocab 35 (bertanda tambahan: di luar 15 kata inti). Dua kata di bagian akhir (季節, どうして) adalah tambahan khusus kelas ini.</p>' + kata_hari_ini())
    return intro + '<div class="exs" style="gap:12px">' + a1 + a2 + a3 + a4 + '</div>' + kata


# ------------------------------------------------------------------ tab 2: latihan
def mcq_g():
    qs = []
    def add(q, opts, ans, why, tip):
        assert len(opts) == 4 and len(why) == 4
        qs.append(dict(q=T(q), opts=[J(o) for o in opts], ans=ans, why=[T(w) for w in why], tip=T(tip)))

    add('Kamu ingin menanyakan cuaca hari ini kepada temanmu. Kalimat yang tepat adalah …',
        ['今日 の 天気 は どう です か 。', '今日 の 天気 は 何 です か 。', '今日 は どう 天気 です か 。', '今日 の どう は 天気 です か 。'], 0,
        ['Benar. Menanyakan cuaca: 今日 の {天気:天気} は {どう:どう} です か. ' + ex('明日 の 天気 は どう です か 。', 'Bagaimana {天気:cuaca} {明日:besok}?'),
         '何 berarti “apa”, jadi kalimat ini menanyakan nama benda, bukan keadaan cuaca. ' + ex('今日 は 晴れ です 。', '{今日:Hari ini} {晴れ:cerah}.'),
         'Urutan kata salah: どう tidak boleh sebelum 天気. ' + ex('今日 の 天気 は どう です か 。', 'Bagaimana {天気:cuaca} {今日:hari ini}?'),
         'どう harus berada setelah は, di depan です か. ' + ex('明日 の 天気 は どう です か 。', 'Bagaimana {天気:cuaca} {明日:besok}?')],
        'Keadaan = どう.')
    add('Partikel yang tepat: ' + J('雨 ＿＿＿ 降ります 。') + ' (hujan turun)',
        ['が', 'を', 'に', 'で'], 0,
        ['Benar. Hujan dan salju ditandai {が:が}: 雨 が 降ります. ' + ex('雨 が 降ります 。', '{雨:Hujan} {降ります:turun}.'),
         'を menandai benda yang dikenai kata kerja; hujan turun sendiri, jadi bukan を. ' + ex('冬 に 雪 が 降ります 。', 'Pada {冬:musim dingin}, {雪:salju} {降ります:turun}.'),
         'に menandai waktu atau tujuan, bukan penyebab turunnya hujan. ' + ex('夏 に 海 へ 行きます 。', 'Pada {夏:musim panas} aku pergi ke {海:laut}.'),
         'で menandai tempat kegiatan; hujan bukan kegiatan di suatu tempat. ' + ex('公園 で 休みます 。', 'Aku {休みます:istirahat} di {公園:taman}.')],
        '雨 / 雪 + が + 降ります.')
    add('Besok salju turun. Kalimat yang tepat adalah …',
        ['明日 は 雪 が 降ります 。', '明日 は 雪 を 降ります 。', '明日 は 雪 が 降ります な 。', '明日 は 雪 に 降ります 。'], 0,
        ['Benar. Waktu + は + {雪:雪} + が + {降ります:降ります}. ' + ex('明日 は 雪 が 降ります 。', '{明日:Besok} {雪:salju} {降ります:turun}.'),
         'Salju turun sendiri; を tidak dipakai. ' + ex('雨 が 降ります 。', '{雨:Hujan} {降ります:turun}.'),
         'な tidak dipakai setelah kata kerja ます. ' + ex('今日 は 雨 が 降りません 。', '{今日:Hari ini} {雨:hujan} tidak {降りません:turun}.'),
         'に tidak menandai benda yang turun. ' + ex('冬 に 雪 が 降ります 。', 'Pada {冬:musim dingin}, {雪:salju} {降ります:turun}.')],
        'Cuaca turun = が.')
    add('Karena dingin, kamu memakai mantel. Kalimat yang tepat adalah …',
        ['寒い です から 、 コート を 着ます 。', '寒い から です 、 コート を 着ます 。', 'から 寒い です 、 コート を 着ます 。', '寒い です 、 から コート を 着ます 。'], 0,
        ['Benar. Alasan + です + {から:から} + 、 + akibat. ' + ex('寒い です から 、 コート を 着ます 。', 'Karena {寒い:dingin}, aku {着ます:memakai} {コート:mantel}.'),
         'から harus langsung setelah です; です tidak boleh sesudahnya. ' + ex('雨 です から 、 傘 を 使います 。', 'Karena {雨:hujan}, aku {使います:memakai} {傘:payung}.'),
         'から tidak boleh berada di awal kalimat. ' + ex('今日 は 晴れ です から 、 洗濯 を します 。', 'Karena {今日:hari ini} {晴れ:cerah}, aku {洗濯:mencuci}.'),
         'から harus menempel pada klausa alasan, bukan pada akibat. ' + ex('明日 は 雪 です から 、 早く 帰ります 。', 'Karena {明日:besok} {雪:salju}, aku {早く:cepat} {帰ります:pulang}.')],
        'Alasan + です から + 、 + akibat.')
    add('Kata yang tepat: ' + J('＿＿＿ 、 傘 を 使います 。') + ' (karena hujan)',
        ['雨 です から', '雨 から', '雨 だけ から', 'から 雨 です'], 0,
        ['Benar. {雨:雨} です から = karena hujan. ' + ex('雨 です から 、 傘 を 使います 。', 'Karena {雨:hujan}, aku {使います:memakai} {傘:payung}.'),
         'Sebelum から perlu です atau ます; “雨 から” tidak lengkap. ' + ex('寒い です から 、 コート を 着ます 。', 'Karena {寒い:dingin}, aku {着ます:memakai} {コート:mantel}.'),
         'だけ (“hanya”) mengubah arti dan tidak dipakai di sini. ' + ex('今日 は 晴れ です 。', '{今日:Hari ini} {晴れ:cerah}.'),
         'から tidak boleh di depan alasan. ' + ex('雨 です から 、 傘 を 使います 。', 'Karena {雨:hujan}, aku {使います:memakai} {傘:payung}.')],
        '～ です から。')
    add('Pada musim panas kamu pergi ke laut. Kalimat yang tepat adalah …',
        ['夏 に 海 へ 行きます 。', '夏 を 海 へ 行きます 。', '夏 が 海 へ 行きます 。', '夏 で 海 へ 行きます 。'], 0,
        ['Benar. Musim sebagai waktu + {に:に}: 夏 に. ' + ex('夏 に 海 へ 行きます 。', 'Pada {夏:musim panas} aku pergi ke {海:laut}.'),
         'を menandai benda yang dikenai kata kerja, bukan waktu. ' + ex('春 に 公園 へ 行きます 。', 'Pada {春:musim semi} aku pergi ke {公園:taman}.'),
         'が menandai subjek; di sini musim bukan yang pergi. ' + ex('私 は 夏 が 好き です 。', '{私:Aku} {好き:suka} {夏:musim panas}.'),
         'で menandai tempat kegiatan, bukan waktu. ' + ex('公園 で 休みます 。', 'Aku {休みます:istirahat} di {公園:taman}.')],
        'Waktu (musim) = に.')
    add('Kamu suka musim gugur. Kalimat yang tepat adalah …',
        ['私 は 秋 が 好き です 。', '私 は 秋 を 好き です 。', '私 は 秋 に 好き です 。', '私 は 秋 は 好き ます 。'], 0,
        ['Benar. Yang disukai ditandai {が:が}: 秋 が 好き です. ' + ex('私 は 秋 が 好き です 。', '{私:Aku} {好き:suka} {秋:musim gugur}.'),
         '好き adalah kata sifat な; yang disukai memakai が, bukan を. ' + ex('どの 季節 が 好き です か 。', '{季節:Musim} apa yang kamu {好き:suka}?'),
         'に tidak menandai benda yang disukai. ' + ex('春 に 公園 へ 行きます 。', 'Pada {春:musim semi} aku pergi ke {公園:taman}.'),
         '好き tidak memakai ます. ' + ex('私 は 春 が 好き です 。', '{私:Aku} {好き:suka} {春:musim semi}.')],
        '好き → が.')
    add('Musim panas lebih panas daripada musim dingin. Kalimat yang tepat adalah …',
        ['夏 は 冬 より 暑い です 。', '夏 は 冬 が 暑い です 。', '夏 は より 冬 暑い です 。', '夏 より 冬 は 暑い です 。'], 0,
        ['Benar. A は B {より:より} + kata sifat. ' + ex('夏 は 冬 より 暑い です 。', '{夏:Musim panas} lebih {暑い:panas} daripada {冬:musim dingin}.'),
         'が bukan partikel perbandingan; yang dipakai より. ' + ex('春 は 冬 より 暖かい です 。', '{春:Musim semi} lebih {暖かい:hangat} daripada {冬:musim dingin}.'),
         'より harus langsung setelah pembanding (冬). ' + ex('今日 は 昨日 より 寒い です 。', '{今日:Hari ini} lebih {寒い:dingin} daripada {昨日:kemarin}.'),
         'Urutan itu mengubah arti menjadi “lebih dingin daripada musim panas”. ' + ex('秋 は 夏 より 涼しい です 。', '{秋:Musim gugur} lebih {涼しい:sejuk} daripada {夏:musim panas}.')],
        'A は B より + kata sifat.')
    add('Hari ini sejuk. Kalimat yang tepat adalah …',
        ['今日 は 涼しい です 。', '今日 は 涼しい な です 。', '今日 は 涼しい ます 。', '今日 は 涼しい を です 。'], 0,
        ['Benar. Kata sifat い + です: 涼しい です. ' + ex('今日 は 涼しい です 。', '{今日:Hari ini} {涼しい:sejuk}.'),
         'Kata sifat い tidak memakai な. ' + ex('今日 は 暑い です 。', '{今日:Hari ini} {暑い:panas}.'),
         'ます hanya untuk kata kerja. ' + ex('雨 が 降ります 。', '{雨:Hujan} {降ります:turun}.'),
         'を tidak dipakai di sini. ' + ex('今日 は 寒い です 。', '{今日:Hari ini} {寒い:dingin}.')],
        '涼しい です.')
    add('Temanmu bertanya ' + J('どうして 傘 を 使います か 。') + ' Jawaban yang tepat adalah …',
        ['雨 です から 。', '雨 を 降ります 。', '傘 が 好き です か 。', '雨 で 傘 です 。'], 0,
        ['Benar. Menjawab alasan dengan ～ です から. ' + ex('雨 です から 、 傘 を 使います 。', 'Karena {雨:hujan}, aku {使います:memakai} {傘:payung}.'),
         'Hujan turun dengan が, bukan を, dan kalimat ini tidak menjawab “mengapa”. ' + ex('雨 が 降ります 。', '{雨:Hujan} {降ります:turun}.'),
         'Itu pertanyaan, bukan jawaban. ' + ex('どの 季節 が 好き です か 。', '{季節:Musim} apa yang kamu {好き:suka}?'),
         'Kalimat ini tidak membentuk alasan; pola alasan memakai から. ' + ex('寒い です から 、 コート を 着ます 。', 'Karena {寒い:dingin}, aku {着ます:memakai} {コート:mantel}.')],
        'どうして → ～ です から.')
    return dict(t='mcq', title=T('Pilihan ganda: 天気 は どう, 雨 が 降ります, です から, より'), instr='Pilih satu jawaban. Pembahasan semua opsi muncul setelah menjawab.', qs=qs)


def fill_g():
    qs = []
    def add(q, ans, show, e, tip, hint='hiragana atau romaji'):
        qs.append(dict(q=T(q), ans=ans, show=T(show), e=T(e), hint=hint, tip=T(tip)))
    add(J('雨 ＿＿＿ 降ります 。') + ' (partikel hujan)', ['ga', 'が'], '[[が]] (ga)', 'Hujan dan salju memakai が. ' + ex('雨 が 降ります 。', '{雨:Hujan} {降ります:turun}.'), '雨 / 雪 + が.')
    add(J('今日 の ＿＿＿ は どう です か 。') + ' (cuaca)', ['tenki', 'てんき', '天気'], '[[天気]] (tenki)', 'Cuaca = {天気:天気}. ' + ex('明日 の 天気 は どう です か 。', 'Bagaimana {天気:cuaca} {明日:besok}?'), '天気 cuaca.')
    add(J('寒い です ＿＿＿ 、 コート を 着ます 。') + ' (karena)', ['kara', 'から'], '[[から]] (kara)', 'Alasan memakai {から:から}. ' + ex('寒い です から 、 コート を 着ます 。', 'Karena {寒い:dingin}, aku {着ます:memakai} {コート:mantel}.'), '～ です から 、 ～.')
    add(J('夏 ＿＿＿ 海 へ 行きます 。') + ' (partikel waktu)', ['ni', 'に'], '[[に]] (ni)', 'Musim sebagai waktu memakai に. ' + ex('夏 に 海 へ 行きます 。', 'Pada {夏:musim panas} aku pergi ke {海:laut}.'), 'Musim + に.')
    add(J('私 は 春 ＿＿＿ 好き です 。') + ' (partikel benda yang disukai)', ['ga', 'が'], '[[が]] (ga)', 'Yang disukai memakai が. ' + ex('私 は 秋 が 好き です 。', '{私:Aku} {好き:suka} {秋:musim gugur}.'), '好き → が.')
    add(J('夏 は 冬 ＿＿＿ 暑い です 。') + ' (daripada)', ['yori', 'より'], '[[より]] (yori)', 'Pembanding diikuti {より:より}. ' + ex('夏 は 冬 より 暑い です 。', '{夏:Musim panas} lebih {暑い:panas} daripada {冬:musim dingin}.'), 'A は B より ～.')
    return dict(t='fill', title='Isian', instr='Ketik jawaban lalu tekan Periksa. Hiragana, kanji, atau romaji diterima.', qs=qs)


# ------------------------------------------------------------------ tab 3: writing
def writing():
    model_dsl = ['今日 は 晴れ です が 、 ちょっと 寒い です 。', '寒い です から 、 コート を 着ます 。', '私 は 春 が 好き です 。', '春 は 冬 より 暖かい です 。', '春 に 公園 へ 行きます 。']
    tr = ['Hari ini cerah, tetapi agak dingin.', 'Karena dingin, aku memakai mantel.', 'Aku suka musim semi.', 'Musim semi lebih hangat daripada musim dingin.', 'Pada musim semi aku pergi ke taman.']
    model = '<br>'.join('<span lang="ja">%s</span><br><span class="ir" lang="id">%s</span>' % (S(d).glyph(), t) for d, t in zip(model_dsl, tr))
    prompt = ('Kamu bercerita kepada temanmu tentang cuaca dan musim. Tulis 3 sampai 6 kalimat sederhana: (1) sebut cuaca hari ini dengan ' + J('今日 は ～ です') + ', (2) beri alasan atau akibat dengan ' + J('～ です から 、 ～') + ', '
              '(3) sebut musim favoritmu dengan ' + J('～ が 好き です') + ', dan (4) bila mau, bandingkan dua musim dengan ' + J('～ は ～ より ～ です') + ' atau sebut kegiatanmu dengan ' + J('～ に ～ へ 行きます') + '. Boleh hiragana saja; kanji seperti 雨, 春, 夏 boleh dipakai bila kamu sudah bisa.')
    copy = ('Tingkat: JLPT N5 (Jepang, Fase 1)\nKelas: Grammar+Writing 35, Selasa 22 Desember 2026\nSoal: Kamu bercerita kepada temanmu tentang cuaca dan musim. Tulis 3 sampai 6 kalimat sederhana: (1) sebut cuaca hari ini dengan 今日は ～です, (2) beri alasan atau akibat dengan ～ですから、～, '
            '(3) sebut musim favoritmu dengan ～が 好きです, (4) bila mau, bandingkan dua musim dengan ～は ～より ～です atau sebut kegiatanmu dengan ～に ～へ 行きます.\n\nJawaban saya:\n{{ANSWER}}\n\n'
            'Tolong koreksi jawaban saya: tunjukkan setiap kesalahan beserta alasannya, tuliskan versi perbaikannya (kana plus romaji), beri skor per kriteria (isi, pola, kosakata, tulisan dan tanda baca), dan beri 3 catatan prioritas untuk latihan berikutnya.')
    return dict(t='writing', title='Writing: cuaca dan musim', level='JLPT N5: 3 sampai 6 kalimat sederhana', prompt=autojp(prompt), placeholder='Tulis jawabanmu di sini (hiragana atau kanji).',
                checks=[dict(label='3 sampai 6 kalimat', kind='sent', min=3, max=6),
                        dict(label='Menyebut cuaca (' + J('晴れ') + ', ' + J('雨') + ', ' + J('暑い') + ', ' + J('寒い') + ', ...)', kind='re', re='晴れ|曇り|雨|雪|暑い|寒い|涼しい|暖かい|はれ|くもり|あめ|ゆき|あつい|さむい|すずしい|あたたかい|hare|kumori|ame|yuki|atsui|samui|suzushii|atatakai'),
                        dict(label='Ada alasan dengan ' + J('から'), kind='re', re='から|kara'),
                        dict(label='Menyebut musim favorit (' + J('春') + ', ' + J('夏') + ', ' + J('秋') + ', ' + J('冬') + ') dengan ' + J('好き'), kind='re', re='(春|夏|秋|冬|はる|なつ|あき|ふゆ|haru|natsu|aki|fuyu).*(好き|すき|suki)'),
                        dict(label='Ada ' + J('です'), kind='re', re='です|desu'),
                        dict(label='Diakhiri tanda baca 。 ！ ？', kind='end')],
                model=model,
                rubric=[autojp(r) for r in ['Isi (2 poin): menyebut cuaca, memberi alasan atau akibat, dan menyebut musim favorit.',
                        'Pola (2 poin): 今日 は ～ です; ～ です から 、 ～; ～ が 好き です; ～ は ～ より ～ です; ～ に ～ へ 行きます (bukan 雨 を 降ります).',
                        'Kosakata (1 poin): memakai kata dari kelas hari ini (天気, 雨, 雪, 風, 春, 夏, 秋, 冬, 暑い, 寒い, 涼しい, 暖かい, 晴れ, 傘, 降ります).',
                        'Tulisan dan tanda baca (1 poin): hiragana/kanji tepat, setiap kalimat diakhiri 。 atau ？.']],
                copy=copy)


# ------------------------------------------------------------------ tab 4: kalimat vocab (5 soal)
KAL = [
 dict(sf='天気', ar='cuaca', cls='kata benda', ctx='Tanyakan kepada temanmu bagaimana cuaca besok.', re='天気|てんき|tenki', minc=6,
      model='明日 の 天気 は どう です か 。', tr='Bagaimana {天気:cuaca} {明日:besok}?', note='Waktu + の + 天気 + は + どう です か = bagaimana cuaca pada waktu itu?', err='天気 は 何 です か (何 = apa; untuk menanyakan keadaan pakai どう).'),
 dict(sf='降ります', ar='turun (hujan, salju)', cls='kata kerja', ctx='Ceritakan bahwa besok hujan turun.', re='降ります|ふります|furimasu|降り|ふり', minc=6,
      model='明日 は 雨 が 降ります 。', tr='{明日:Besok} {雨:hujan} {降ります:turun}.', note='Hujan atau salju + が + 降ります; negatif 降りません.', err='雨 を 降ります (hujan dan salju ditandai が, bukan を).'),
 dict(sf='涼しい', ar='sejuk', cls='kata sifat い', ctx='Ceritakan bahwa musim gugur itu sejuk.', re='涼しい|すずしい|suzushii|涼|すず', minc=6,
      model='秋 は 涼しい です 。', tr='{秋:Musim gugur} {涼しい:sejuk}.', note='Kata sifat い + です. Bentuk negatif: 涼しくない です (tidak sejuk).', err='秋 は 涼しい な です (kata sifat い tidak memakai な).'),
 dict(sf='傘', ar='payung', cls='kata benda', ctx='Ceritakan bahwa karena hujan, kamu memakai payung.', re='傘|かさ|kasa', minc=8,
      model='雨 です から 、 傘 を 使います 。', tr='Karena {雨:hujan}, aku {使います:memakai} {傘:payung}.', note='Alasan + です から + 、 + akibat; benda yang dipakai + を + 使います.', err='雨 から 、 傘 を 使います (sebelum から perlu です atau ます).'),
 dict(sf='夏', ar='musim panas', cls='kata benda (waktu)', ctx='Ceritakan bahwa pada musim panas kamu pergi ke laut.', re='夏|なつ|natsu', minc=7,
      model='夏 に 海 へ 行きます 。', tr='Pada {夏:musim panas} aku pergi ke {海:laut}.', note='Musim + に untuk waktu; tujuan + へ + 行きます.', err='夏 を 海 へ 行きます (musim sebagai waktu memakai に, bukan を).'),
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
    allowed = '日一国人年大十二本中長出三時行見月後前生五間上東四今金九入学高円子外八六下来気小七山話女北午百書先名川千水半男西電校語土木聞食車何南万毎白天母火右読友左休父雨' + '駅切符道近遠隣角交番乗降曲郵便局銀歩私分雪風春夏秋冬暑寒涼暖晴傘降曇帽季節昨' + '買店物財布円安高欲全部新服靴色袋家' + '明好海使着洗濯早帰朝夕'
    head = ('Tingkat: JLPT N5 (Jepang, Fase 1)\nKelas: Grammar+Writing 35, Selasa 22 Desember 2026 (tema Cuaca dan Musim)\n'
            'Latihan: buat SATU kalimat sederhana (N5) dalam bahasa Jepang untuk tiap kata vocab hari ini (boleh memakai pola grammar hari ini).\n')
    tail = ('\nTolong koreksi tiap kalimat saya: tunjukkan kesalahan beserta alasannya, tuliskan versi perbaikannya (kana plus romaji), beri skor per kriteria (kata target dipakai dengan tepat, pola dan urutan kata, kosakata N5, tulisan dan tanda baca), '
            'lalu beri 3 catatan prioritas untuk latihan berikutnya.')
    return dict(t='kalimat', title='Buat kalimat dari vocab hari ini', level='JLPT N5: 5 kalimat, satu kata per soal',
                intro=autojp('Tulis SATU kalimat bahasa Jepang yang memakai kata target di tiap soal. Boleh juga memakai pola grammar hari ini (今日 は ～ です, 雨 が 降ります, ～ です から, 季節 + に, が 好き です, より). Cek mandiri hanya berupa centang per kriteria karena kalimat bebas tidak bisa dinilai benar/salah mutlak; hasil lengkapnya dikoreksi Claude lewat tombol salin di bawah.'),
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
    sub = ('Fase 1, Selasa 22 Desember 2026. Pola utama menceritakan cuaca dengan “kyō wa ... desu” dan “ame ga furimasu”, memberi alasan dengan “... desu kara”, serta menyatakan musim favorit dengan “... ga suki desu”; pola pendukung perbandingan “... yori”. '
           'Tema sama dengan Listening 36 dan Vocab 35 hari ini (cuaca dan musim). Latihan, tugas Writing, lalu 5 soal membuat kalimat dari vocab hari ini.')
    how = ['Baca tab Pola: rumus, contoh, pasangan Formal dan Sehari-hari. Romaji selalu tampil di bawah teks Jepang; tombol Furigana mengatur kana kecil di atas kanji.',
           'Kerjakan Latihan (pilihan ganda dan isian). Setiap jawaban salah dibahas: kenapa salah, jawaban benar, contoh, dan tip.',
           'Tulis jawaban di tab Writing dan tab Kalimat Vocab, lihat cek mandiri, lalu salin dan tempel ke Project koreksi Writing di aplikasi Claude.']
    footer = ('Sumber/acuan: pola dasar JLPT N5 (今日 は ～ です, 雨 が 降ります, ～ です から, 季節 が 好き です, ～ より; jenis soal mengacu pada pola latihan umum seperti isi partikel dan pilih bentuk; soal dan contoh ditulis sendiri). '
              'Kosakata dan bacaan dicek ke JMdict (EDRDG) dan daftar N5 Tanos; kanji di luar 79 kanji N5 diberi furigana. Kata bertanda tambahan berada di luar daftar inti. Kelas dibuat dengan bantuan Claude.')
    footer = autojp(footer)
    jalib.shell_data_page(SHELL, OUT, 'Grammar+Writing 35 · Jepang JLPT N5 · Cuaca dan Musim', 'Grammar+Writing 35: Jepang JLPT N5 · Cuaca dan Musim', sub, how, footer, data)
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
