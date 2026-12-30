"""Grammar+Writing-49 Jepang JLPT N5 (Kamis 31 Des 2026): akhir tahun dan tahun baru di Jepang.
Pola utama: ～ を もらいます / あげます, ～ に 行きます (tujuan); pendukung: kata waktu に vs 今年/来年/去年, ～ たい です.
Bacaan: furigana di atas kanji (toggle), romaji SELALU di bawah tiap kata (jalib8). Tambahan: 5 soal Kalimat Vocab."""
import sys, os, re, json
sys.path.insert(0, os.path.dirname(__file__))
import jalib
from jalib import jdump, shell_data_page, HL_CSS, esc_attr  # noqa
from jalib8 import Sent8, JA8_CSS

ROOT = '/tmp/vocab-ja'
OUT = ROOT + '/grammar-writing-49/2026-12/grammar-writing-49_kamis_31_12_2026.html'
SHELL = ROOT + '/grammar-writing-9/2026-12/grammar-writing-9_kamis_3_12_2026.html'

jalib.PLAIN.update({'～': '', 'で': 'de', 'へ': 'e', 'から': 'kara', 'まで': 'made', '＿＿＿': '', 'この': 'kono', 'その': 'sono', 'あの': 'ano', 'どの': 'dono', 'ありません': 'arimasen', 'しか': 'shika'})
FIX = {'病院': 1, '医者': 2, '薬': 3, '風邪': 4, '頭': 5, '体': 6, '歯': 7, '手': 1, '足': 2, '目': 3, '痛い': 4, '痛く': 4, '病気': 5, '元気': 6, '休みます': 7, '休んで': 7, '大丈夫': 1, '熱': 2, 'お腹': 3, '咳': 4,
       '私': 5, '母': 3, '今日': 3, '朝': 2, '昨日': 6, '会社': 6, '風': 4, '重い': 1, '行きます': 7, '飲みます': 6, '飲んで': 6, '歯医者': 2, '座って': 1, '待って': 5, '少し': 3, '早く': 2, '寝て': 5, '休みましょう': 7, '行きましょう': 7, '言います': 1}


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
    '降ります': ('ふります', 'furimasu'), '音楽': ('おんがく', 'ongaku'), '聞きます': ('ききます', 'kikimasu'), '休みます': ('やすみます', 'yasumimasu'), '一': ('いち', 'ichi'), '二': ('に', 'ni'), '三': ('さん', 'san'),
    # --- kesehatan (Selasa 29 Des 2026)
    '病院': ('びょういん', 'byouin'), '医者': ('いしゃ', 'isha'), '薬': ('くすり', 'kusuri'), '風邪': ('かぜ', 'kaze'), '頭': ('あたま', 'atama'), '体': ('からだ', 'karada'), '歯': ('は', 'ha'), '歯医者': ('はいしゃ', 'haisha'),
    '手': ('て', 'te'), '足': ('あし', 'ashi'), '目': ('め', 'me'), '痛い': ('いたい', 'itai'), '痛く': ('いたく', 'itaku'), '病気': ('びょうき', 'byouki'), '元気': ('げんき', 'genki'), '大丈夫': ('だいじょうぶ', 'daijoubu'),
    '熱': ('ねつ', 'netsu'), 'お腹': ('おなか', 'onaka'), '咳': ('せき', 'seki'), '休んで': ('やすんで', 'yasunde'), '飲みます': ('のみます', 'nomimasu'), '飲みません': ('のみません', 'nomimasen'), '飲んで': ('のんで', 'nonde'),
    '寝て': ('ねて', 'nete'), '座って': ('すわって', 'suwatte'), '待って': ('まって', 'matte'), '来て': ('きて', 'kite'), '行きました': ('いきました', 'ikimashita'), '行きましょう': ('いきましょう', 'ikimashou'), '行こう': ('いこう', 'ikou'), '休': ('やす', 'yasu'), '飲みて': ('のみて', 'nomite'), '飲って': ('のって', 'notte'), '飲いて': ('のいて', 'noite'), '座んで': ('すわんで', 'suwande'), '座て': ('すわて', 'suwate'), '座いて': ('すわいて', 'suwaite'), '飲む': ('のむ', 'nomu'), '飲ません': ('のません', 'nomasen'), '飲みない': ('のみない', 'nominai'), '飲まない': ('のまない', 'nomanai'), '休む': ('やすむ', 'yasumu'), '今朝': ('けさ', 'kesa'), '言います': ('いいます', 'iimasu'),
    '休みましょう': ('やすみましょう', 'yasumimashou'), '会社': ('かいしゃ', 'kaisha'), '昨日': ('きのう', 'kinou'), '夜': ('よる', 'yoru'), '水': ('みず', 'mizu'), '重い': ('おもい', 'omoi'), '白い': ('しろい', 'shiroi'),
    '冷たい': ('つめたい', 'tsumetai'), '出ます': ('でます', 'demasu'), '早く': ('はやく', 'hayaku'), '少し': ('すこし', 'sukoshi'), '三日': ('みっか', 'mikka'), '食べません': ('たべません', 'tabemasen'), '休みません': ('やすみません', 'yasumimasen'),
    '一緒': ('いっしょ', 'issho'), '先生': ('せんせい', 'sensei'), '帰ります': ('かえります', 'kaerimasu'), '電話': ('でんわ', 'denwa'), '呼びます': ('よびます', 'yobimasu'), '待ちます': ('まちます', 'machimasu'), '座ります': ('すわります', 'suwarimasu'),
    '行って': ('いって', 'itte'), '見て': ('みて', 'mite'), '持って': ('もって', 'motte'), '買って': ('かって', 'katte'), '風': ('かぜ', 'kaze'), '食べて': ('たべて', 'tabete'), '今': ('いま', 'ima'), '夕方': ('ゆうがた', 'yuugata'),
    '病院の前': ('びょういんのまえ', 'byouin no mae'), '土曜日': ('どようび', 'doyoubi'), '日曜日': ('にちようび', 'nichiyoubi'), '大': ('だい', 'dai'), '時': ('じ', 'ji'), '半': ('はん', 'han'),
})
jalib.KANAONLY.update({'おいしい': 'oishii', 'あと': 'ato', 'もっと': 'motto', 'どう': 'dou', 'どうして': 'doushite', 'します': 'shimasu', 'ぼく': 'boku', 'みんな': 'minna', 'いっしょ': 'issho', 'だ': 'da', 'する': 'suru',
                       'あります': 'arimasu', 'います': 'imasu', 'いません': 'imasen', 'ある': 'aru', 'いる': 'iru', 'ない': 'nai', 'どこ': 'doko', 'ここ': 'koko', 'そこ': 'soko', 'あそこ': 'asoko', 'いす': 'isu', 'ベッド': 'beddo',
                       'テレビ': 'terebi', 'たくさん': 'takusan', 'カレー': 'karee', 'とても': 'totemo', 'でも': 'demo', 'じゃ': 'ja', 'ちょっと': 'chotto', 'いくら': 'ikura', 'ください': 'kudasai', 'はい': 'hai', 'いいえ': 'iie',
                       'コンビニ': 'konbini', 'ホテル': 'hoteru', 'ごはん': 'gohan', 'ありがとう': 'arigatou', 'うち': 'uchi', 'ひとつ': 'hitotsu', 'ふたつ': 'futatsu', 'みっつ': 'mittsu', 'まず': 'mazu', 'いえ': 'ie', 'うえ': 'ue', 'した': 'shita',
                       'なか': 'naka', 'まえ': 'mae', 'うしろ': 'ushiro', 'となり': 'tonari', 'そと': 'soto', 'ひろい': 'hiroi', 'せまい': 'semai', 'まど': 'mado', 'ねこ': 'neko', 'いぬ': 'inu', 'へや': 'heya', 'だいどころ': 'daidokoro',
                       'にわ': 'niwa', 'つくえ': 'tsukue', 'とけい': 'tokei', 'でんき': 'denki', 'れいぞうこ': 'reizouko', 'ないです': 'naidesu', 'い': 'i', 'ー': '-', 'ませ': 'mase', 'ん': 'n', 'だれ': 'dare', 'この': 'kono', 'その': 'sono',
                       'あの': 'ano', 'ね': 'ne', 'よ': 'yo', 'か': 'ka', 'きょう': 'kyou', 'あした': 'ashita', 'やすみます': 'yasumimasu', 'やさしい': 'yasashii', 'おだいじに': 'odaiji ni', 'おねがいします': 'onegaishimasu', 'ましょう': 'mashou', 'なります': 'narimasu', 'ません': 'masen', 'だけ': 'dake', 'まで': 'made', 'より': 'yori', 'っ': 'tsu kecil', 'て': 'te', 'んで': 'nde', 'って': 'tte', 'いて': 'ite', 'む': 'mu', 'ぶ': 'bu', 'ぬ': 'nu', 'つ': 'tsu', 'る': 'ru', 'う': 'u', 'り': 'ri', 'く': 'ku', 'ま': 'ma', 'せ': 'se',
                       'ても': 'temo', 'ばかり': 'bakari', 'こわい': 'kowai', 'いたい': 'itai', 'しました': 'shimashita', 'です': 'desu', 'ませんでした': 'masendeshita', 'ました': 'mashita', 'ませんか': 'masenka', 'ほしい': 'hoshii'})


# ---------- Tambahan LEX dan warna (Kamis 31 Des 2026: akhir tahun dan tahun baru)
jalib.LEX.update({
    '行き': ('いき', 'iki'), '食べ': ('たべ', 'tabe'), '書き': ('かき', 'kaki'), '買い': ('かい', 'kai'), '飲み': ('のみ', 'nomi'), '会い': ('あい', 'ai'), '見': ('み', 'mi'), '出し': ('だし', 'dashi'), '行か': ('いか', 'ika'), '行って': ('いって', 'itte'), '食べて': ('たべて', 'tabete'), '飲んで': ('のんで', 'nonde'), '作り': ('つくり', 'tsukuri'), '来': ('き', 'ki'), '行く': ('いく', 'iku'), '行かない': ('いかない', 'ikanai'), '高く': ('たかく', 'takaku'), '年': ('とし', 'toshi'), '行きたい': ('いきたい', 'ikitai'),
    'お正月': ('おしょうがつ', 'oshougatsu'), '正月': ('しょうがつ', 'shougatsu'), '大みそか': ('おおみそか', 'oomisoka'), '今年': ('ことし', 'kotoshi'), '来年': ('らいねん', 'rainen'), '去年': ('きょねん', 'kyonen'),
    '新しい': ('あたらしい', 'atarashii'), '休み': ('やすみ', 'yasumi'), '家族': ('かぞく', 'kazoku'), '神社': ('じんじゃ', 'jinja'), '初詣': ('はつもうで', 'hatsumoude'), '年賀状': ('ねんがじょう', 'nengajou'),
    'お年玉': ('おとしだま', 'otoshidama'), '書きます': ('かきます', 'kakimasu'), '書いて': ('かいて', 'kaite'), '書きたい': ('かきたい', 'kakitai'), '書きました': ('かきました', 'kakimashita'), '出します': ('だします', 'dashimasu'),
    '出して': ('だして', 'dashite'), '出ます': ('でます', 'demasu'), '年越しそば': ('としこしそば', 'toshikoshisoba'), '一月': ('いちがつ', 'ichigatsu'), '十二月': ('じゅうにがつ', 'juunigatsu'), '三十一日': ('さんじゅういちにち', 'sanjuuichinichi'),
    '一日': ('ついたち', 'tsuitachi'), '二日': ('ふつか', 'futsuka'), '手紙': ('てがみ', 'tegami'), '切手': ('きって', 'kitte'), '行きたい': ('いきたい', 'ikitai'), '行きたく': ('いきたく', 'ikitaku'), '食べたい': ('たべたい', 'tabetai'),
    '買いたい': ('かいたい', 'kaitai'), '会いたい': ('あいたい', 'aitai'), '行きました': ('いきました', 'ikimashita'), '雪': ('ゆき', 'yuki'), '寒い': ('さむい', 'samui'), '妹': ('いもうと', 'imouto'), '旅行': ('りょこう', 'ryokou'),
    '十二時': ('じゅうにじ', 'juuniji'), '九時': ('くじ', 'kuji'), '友だち': ('ともだち', 'tomodachi'), '日本': ('にほん', 'nihon'), '本': ('ほん', 'hon'), '家': ('いえ', 'ie'), '母': ('はは', 'haha'), '父': ('ちち', 'chichi'),
    '電車': ('でんしゃ', 'densha'), '会います': ('あいます', 'aimasu'), '会いましょう': ('あいましょう', 'aimashou'), '食べます': ('たべます', 'tabemasu'), '飲みます': ('のみます', 'nomimasu'), '駅': ('えき', 'eki'), '前': ('まえ', 'mae'),
    '朝': ('あさ', 'asa'), '夜': ('よる', 'yoru'), '夕方': ('ゆうがた', 'yuugata'), '来て': ('きて', 'kite'), '買います': ('かいます', 'kaimasu'), '買い物': ('かいもの', 'kaimono'), '行きます': ('いきます', 'ikimasu'),
    '行きません': ('いきません', 'ikimasen'), '行きましょう': ('いきましょう', 'ikimashou'), '作ります': ('つくります', 'tsukurimasu'), '熱い': ('あつい', 'atsui'), 'お茶': ('おちゃ', 'ocha'), '今': ('いま', 'ima'),
    '見ます': ('みます', 'mimasu'), '見たい': ('みたい', 'mitai'), '店': ('みせ', 'mise'), '家で': ('いえで', 'ie de'), '長い': ('ながい', 'nagai'), '来ます': ('きます', 'kimasu'), '歌': ('うた', 'uta'), '聞きます': ('ききます', 'kikimasu'),
    '安い': ('やすい', 'yasui'), '大': ('だい', 'dai'), '時': ('じ', 'ji'), '休みました': ('やすみました', 'yasumimashita'), '会社': ('かいしゃ', 'kaisha'), '一緒': ('いっしょ', 'issho'),
    '私': ('わたし', 'watashi'), '人': ('ひと', 'hito'), '何': ('なに', 'nani'), '明日': ('あした', 'ashita'), '今日': ('きょう', 'kyou'), '好き': ('すき', 'suki'), '犬': ('いぬ', 'inu'), '子': ('こ', 'ko'), '小さい': ('ちいさい', 'chiisai'),
})
jalib.PLAIN.update({'たい': 'tai', 'たく': 'taku', 'ません': 'masen', 'ましょう': 'mashou'})
jalib.KANAONLY.update({'もらない': 'moranai', 'もらわない': 'morawanai', 'もらった': 'moratta', 'もらいます': 'moraimasu', 'もらいました': 'moraimashita', 'もらいません': 'moraimasen', 'もらって': 'moratte', 'もらった': 'moratta', 'あげます': 'agemasu', 'あげました': 'agemashita', 'あげません': 'agemasen', 'おじいさん': 'ojiisan', 'おばあさん': 'obaasan',
                       'おせち': 'osechi', 'おもち': 'omochi', 'あけまして': 'akemashite', 'おめでとう': 'omedetou', 'ございます': 'gozaimasu', 'よろしく': 'yoroshiku', 'ポスト': 'posuto', 'ええ': 'ee', 'まだ': 'mada', 'もう': 'mou',
                       'あした': 'ashita', 'きょう': 'kyou', 'きょねん': 'kyonen', 'そば': 'soba', 'うれしい': 'ureshii', 'いい': 'ii', 'みんな': 'minna', 'きれい': 'kirei', 'たくさん': 'takusan', 'あなた': 'anata'})
FIX.clear()
FIX.update({'お正月': 1, '大みそか': 2, '今年': 3, '来年': 4, '去年': 5, '新しい': 6, '休み': 7, '家族': 1, '神社': 2, '初詣': 3, '年賀状': 4, 'お年玉': 5, '書きます': 6, '書いて': 6, '書きたい': 6, '書きました': 6, '出します': 7,
            '出して': 7, 'もらいます': 1, 'もらいません': 1, 'もらって': 1, 'もらった': 1, 'あげます': 2, 'あげました': 2, 'あげません': 2, 'おせち': 2, '年越しそば': 3, 'おもち': 4, '行きます': 7, '行きたい': 7, '行きたく': 7,
            '行きました': 7, '行きません': 7, '行きましょう': 7, '食べたい': 5, '買いたい': 5, '友だち': 6, '私': 5, '母': 3, '日本': 6, '旅行': 2, '切手': 2, '手紙': 4})


def kata_hari_ini():
    rows = [
        ('お正月', 'tahun baru', 'tambahan'), ('大みそか', 'malam tahun baru', 'tambahan'), ('今年', 'tahun ini', ''), ('来年', 'tahun depan', ''), ('去年', 'tahun lalu', ''), ('新しい', 'baru', ''), ('休み', 'libur', ''),
        ('家族', 'keluarga', ''), ('神社', 'kuil Shinto', 'tambahan'), ('初詣', 'hatsumoude', 'tambahan'), ('年賀状', 'kartu tahun baru', 'tambahan'), ('お年玉', 'otoshidama', 'tambahan'), ('書きます', 'menulis', ''),
        ('出します', 'mengirim; mengeluarkan', ''), ('もらいます', 'menerima', 'tambahan'), ('おせち', 'osechi', 'tambahan'), ('年越しそば', 'soba tahun baru', 'tambahan'), ('おもち', 'mochi', 'tambahan'),
        ('行きます', 'pergi', 'pernah diajarkan'), ('食べます', 'makan', 'pernah diajarkan'), ('旅行', 'perjalanan', 'pernah dipakai'),
        ('～ を もらいます', 'menerima ~', 'pola baru'), ('～ に 行きます', 'pergi untuk ~', 'pola baru'), ('～ たい です', 'ingin ~', 'pola baru'),
    ]
    out = []
    for jp, ar, tag in rows:
        if jp.startswith('～'): glyph = J(jp)
        else: glyph = S(jp).glyph()
        out.append('<div class="exl"><div class="zhq" lang="ja">%s</div><div class="gloss" lang="id">%s%s</div></div>' % (
            glyph, T('{%s:%s}' % (jp, ar)) if jp in FIX else ar, (' <span class="ir">(%s)</span>' % tag) if tag else ''))
    return '<div class="exs" style="display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:8px">%s</div>' % ''.join(out)


def pola():
    a1 = art(['おじいさん から お年玉 を もらいます', '友だち に 本 を あげます'],
             'Pola utama 1: menerima dan memberi. Menerima: pemberi + から + benda + を + もらいます (menerima benda dari ~). Memberi: penerima + に + benda + を + あげます (memberi benda kepada ~). Bentuk lampau: もらいました, あげました; negatif: もらいません, あげません. Pemberi ditandai から (atau に) dan benda ditandai を.',
             [('おじいさん から お年玉 を もらいます 。', 'Aku menerima {お年玉:otoshidama} dari kakek.'), ('友だち から 年賀状 を もらいます 。', 'Aku menerima {年賀状:kartu tahun baru} dari {友だち:teman}.'),
              ('友だち に 本 を あげます 。', 'Aku memberi buku kepada {友だち:teman}.'), ('妹 に お年玉 を あげます 。', 'Aku memberi {お年玉:otoshidama} kepada adikku.'), ('お年玉 を もらいません 。', 'Aku tidak menerima {お年玉:otoshidama}.')],
             'Formal: [[おばあさん から おもち を もらいます 。]] Sehari-hari: [[おばあさん に おもち もらった 。]] Salah umum: [[おじいさん を お年玉 を もらいます]] (pemberi ditandai から, bukan を) dan [[友だち を 本 を あげます]] (penerima ditandai に, bukan を).')
    a2 = art(['初詣 に 行きます', '旅行 に 行きます'],
             'Pola utama 2: tujuan kegiatan. Kata benda kegiatan + に + 行きます (pergi untuk ~): 初詣 に 行きます, 買い物 に 行きます, 旅行 に 行きます. Tempat tujuan ditandai へ (atau に): 神社 へ 行きます. Mengajak dengan sopan: ～ に 行きません か (maukah pergi untuk ~?), dijawab はい 、 行きましょう.',
             [('初詣 に 行きます 。', 'Aku pergi {初詣:hatsumoude}.'), ('買い物 に 行きます 。', 'Aku pergi berbelanja.'), ('旅行 に 行きます 。', 'Aku pergi berwisata.'), ('神社 へ 行きます 。', 'Aku pergi ke {神社:kuil}.'),
              ('初詣 に 行きません か 。', 'Maukah kita pergi {初詣:hatsumoude}?')],
             'Formal: [[あした 、 初詣 に 行きます 。]] Sehari-hari: [[あした 、 初詣 、 行く 。]] Salah umum: [[初詣 を 行きます]] (tujuan kegiatan ditandai に, bukan を) dan [[神社 を 行きます]] (tempat tujuan ditandai へ atau に).')
    a3 = art(['一月 一日 に 神社 へ 行きます'],
             'Pola pendukung 1: kata waktu. Titik waktu (tanggal, jam, hari tertentu) + に: 一月 一日 に, 十二時 に, 九時 に. Kata 今年 (tahun ini), 来年 (tahun depan), 去年 (tahun lalu), 今日, 明日 TIDAK memakai に; boleh は atau も: 来年 は ～, 今年 も ～.',
             [('一月 一日|ついたち に 神社 へ 行きます 。', 'Pada 1 Januari aku pergi ke {神社:kuil}.'), ('十二時 に 新しい 年 です 。', 'Pada jam dua belas sudah tahun yang baru.'), ('来年 は 日本 へ 行きます 。', '{来年:Tahun depan} aku pergi ke Jepang.'),
              ('去年 は 家 で 休みました 。', '{去年:Tahun lalu} aku istirahat di rumah.'), ('今年 も よろしく おねがいします 。', '{今年:Tahun ini} pun mohon bantuannya.')],
             'Formal: [[九時 に 駅 の 前 で 会いましょう 。]] Sehari-hari: [[九時 に 駅 の 前 ね 。]] Salah umum: [[来年 に 日本 へ 行きます]] (来年 tidak memakai に) dan [[九時 は 会いましょう]] (jam yang menunjuk titik waktu memakai に).')
    a4 = art(['神社 へ 行きたい です', 'おもち を 食べたい です'],
             'Pola pendukung 2: keinginan. Kata kerja ます → buang ます + たい: 行きます → 行きたい, 食べます → 食べたい, 書きます → 書きたい, 買います → 買いたい; sopan: ～ たい です. Negatif: ～ たく ありません. Benda sering ditandai を (atau が): おもち を 食べたい です.',
             [('神社 へ 行きたい です 。', 'Aku ingin pergi ke {神社:kuil}.'), ('おもち を 食べたい です 。', 'Aku ingin makan {おもち:mochi}.'), ('年賀状 を 書きたい です 。', 'Aku ingin {書きたい:menulis} {年賀状:kartu tahun baru}.'),
              ('初詣 に 行きたく ありません 。', 'Aku tidak ingin pergi {初詣:hatsumoude}.')],
             'Formal: [[来年 は 日本 へ 行きたい です 。]] Sehari-hari: [[来年 は 日本 へ 行きたい 。]] Salah umum: [[行きます たい です]] (buang ます dulu: 行き + たい) dan [[行きたい ありません]] (negatif: 行きたく ありません).')
    intro = ('<h3 lang="id">Pola utama: ' + J('お年玉 を もらいます') + ' dan ' + J('初詣 に 行きます') + ' (akhir tahun dan tahun baru)</h3>'
             '<p class="instr" lang="id">Tema sama dengan Listening 50 dan Vocab 49 hari ini: akhir tahun dan tahun baru di Jepang. Butir dasar N5: menerima dan memberi (もらいます / あげます), tujuan kegiatan dengan に 行きます, kata waktu dengan atau tanpa に, dan keinginan dengan たい です.</p>')
    kata = ('<h3 lang="id">Kata hari ini</h3><p class="instr" lang="id">Semua kata di bawah sama dengan Vocab 49 (bertanda tambahan: di luar daftar Tanos N5). Bagian terakhir adalah kata yang sudah diajarkan dan pola baru yang dipakai di kelas ini.</p>' + kata_hari_ini())
    return intro + '<div class="exs" style="gap:12px">' + a1 + a2 + a3 + a4 + '</div>' + kata


# ------------------------------------------------------------------ tab 2: latihan
def mcq_g():
    qs = []
    def add(q, opts, ans, why, tip):
        assert len(opts) == 4 and len(why) == 4
        k = len(qs) % 4  # putar urutan opsi supaya jawaban benar tidak selalu A
        opts = opts[k:] + opts[:k]; why = why[k:] + why[:k]; ans = (ans - k) % 4
        qs.append(dict(q=T(q), opts=[J(o) for o in opts], ans=ans, why=[T(w) for w in why], tip=T(tip)))

    add('Partikel yang tepat: ' + J('おじいさん ＿＿＿ お年玉 を もらいます 。') + ' (dari kakek)',
        ['から', 'を', 'で', 'へ'], 0,
        ['Benar. Pemberi pada {もらいます:もらいます} ditandai {から:から} (dari). ' + ex('おじいさん から お年玉 を もらいます 。', 'Aku menerima {お年玉:otoshidama} dari kakek.'),
         'を menandai benda yang dikenai kata kerja (お年玉), bukan pemberinya. ' + ex('お年玉 を もらいます 。', 'Aku menerima {お年玉:otoshidama}.'),
         'で menandai tempat kegiatan atau alat, bukan pemberi. ' + ex('家 で 休みます 。', 'Aku istirahat di rumah.'),
         'へ menandai arah tujuan gerak, bukan pemberi. ' + ex('神社 へ 行きます 。', 'Aku pergi ke {神社:kuil}.')],
        'Pemberi + から + benda + を + もらいます.')
    add('Aku memberi buku kepada temanku. Kalimat yang tepat adalah …',
        ['友だち に 本 を あげます 。', '友だち を 本 を あげます 。', '友だち から 本 を あげます 。', '友だち に 本 を もらいます 。'], 0,
        ['Benar. Penerima ditandai {に:に}, benda ditandai を, lalu {あげます:あげます} (memberi). ' + ex('友だち に 本 を あげます 。', 'Aku memberi buku kepada {友だち:teman}.'),
         'Penerima tidak ditandai を; satu kalimat tidak memakai を dua kali untuk dua hal yang berbeda. ' + ex('妹 に お年玉 を あげます 。', 'Aku memberi {お年玉:otoshidama} kepada adikku.'),
         'から menandai pemberi pada もらいます; pada あげます penerima ditandai に. ' + ex('友だち から 年賀状 を もらいます 。', 'Aku menerima {年賀状:kartu tahun baru} dari {友だち:teman}.'),
         'もらいます berarti menerima; kalimat ini menjadi “aku menerima buku dari teman”. ' + ex('友だち から 本 を もらいます 。', 'Aku menerima buku dari {友だち:teman}.')],
        'あげます: penerima + に; もらいます: pemberi + から.')
    add('Aku pergi hatsumoude. Kalimat yang tepat adalah …',
        ['初詣 に 行きます 。', '初詣 を 行きます 。', '初詣 で 行きます 。', '初詣 が 行きます 。'], 0,
        ['Benar. Kata benda kegiatan + {に:に} + 行きます = pergi untuk ~. ' + ex('初詣 に 行きます 。', 'Aku pergi {初詣:hatsumoude}.'),
         'を menandai benda yang dikenai kata kerja tindakan; tujuan kegiatan memakai に. ' + ex('買い物 に 行きます 。', 'Aku pergi berbelanja.'),
         'で menandai tempat kegiatan atau alat, bukan tujuan. ' + ex('家 で 休みます 。', 'Aku istirahat di rumah.'),
         'が menandai subjek; di sini tidak ada subjek baru, dan tujuan kegiatan memakai に. ' + ex('旅行 に 行きます 。', 'Aku pergi berwisata.')],
        '～ に 行きます = pergi untuk ~.')
    add('Partikel yang tepat: ' + J('一月 一日 ＿＿＿ 神社 へ 行きます 。') + ' (pada 1 Januari)',
        ['に', 'を', 'が', 'で'], 0,
        ['Benar. Tanggal tertentu + {に:に} = pada ~. ' + ex('一月 一日|ついたち に 神社 へ 行きます 。', 'Pada 1 Januari aku pergi ke {神社:kuil}.'),
         'を menandai benda yang dikenai kata kerja, bukan waktu. ' + ex('年賀状 を 書きます 。', 'Aku menulis {年賀状:kartu tahun baru}.'),
         'が menandai subjek, bukan waktu. ' + ex('母 が おせち を 作ります 。', 'Ibu membuat {おせち:osechi}.'),
         'で menandai tempat kegiatan, bukan waktu. ' + ex('神社 で お茶 を 飲みます 。', 'Aku minum teh di {神社:kuil}.')],
        'Tanggal, jam, hari tertentu + に.')
    add('Partikel yang tepat: ' + J('来年 ＿＿＿ 日本 へ 行きます 。') + ' (tahun depan)',
        ['は', 'に', 'を', 'で'], 0,
        ['Benar. {来年:来年} tidak memakai に; ia boleh diikuti は (topik) atau も. ' + ex('来年 は 日本 へ 行きます 。', '{来年:Tahun depan} aku pergi ke Jepang.'),
         '来年 (tahun depan), 今年, 去年 tidak memakai に. ' + ex('去年 は 家 で 休みました 。', '{去年:Tahun lalu} aku istirahat di rumah.'),
         'を menandai benda yang dikenai kata kerja, bukan waktu. ' + ex('お年玉 を もらいます 。', 'Aku menerima {お年玉:otoshidama}.'),
         'で menandai tempat kegiatan, bukan waktu. ' + ex('家 で 休みます 。', 'Aku istirahat di rumah.')],
        '今年 / 来年 / 去年 + は (tanpa に).')
    add('Aku ingin pergi ke kuil. Kalimat yang tepat adalah …',
        ['神社 へ 行きたい です 。', '神社 へ 行きます たい 。', '神社 へ 行く たい です 。', '神社 へ 行きたい ます 。'], 0,
        ['Benar. Buang ます lalu tambah {たい:たい}: 行きます → {行きたい:行きたい} + です. ' + ex('神社 へ 行きたい です 。', 'Aku ingin pergi ke {神社:kuil}.'),
         'たい menempel pada stem tanpa ます. ' + ex('おもち を 食べたい です 。', 'Aku ingin makan {おもち:mochi}.'),
         'Bentuk kamus (行く) tidak dipakai di depan たい; pakai stem 行き. ' + ex('年賀状 を 書きたい です 。', 'Aku ingin {書きたい:menulis} {年賀状:kartu tahun baru}.'),
         '行きたい sudah berfungsi seperti kata sifat い; ます tidak dipakai lagi, sopannya です. ' + ex('旅行 に 行きたい です 。', 'Aku ingin pergi berwisata.')],
        'Stem + たい + です.')
    add('Aku tidak ingin pergi hatsumoude. Kalimat yang tepat adalah …',
        ['初詣 に 行きたく ありません 。', '初詣 に 行きたい ありません 。', '初詣 に 行きません たい 。', '初詣 に 行かない たい です 。'], 0,
        ['Benar. Negatif ～ たい: い → {たく:く} + ありません. ' + ex('初詣 に 行きたく ありません 。', 'Aku tidak ingin pergi {初詣:hatsumoude}.'),
         'い harus berubah menjadi く sebelum ありません (seperti kata sifat い). ' + ex('お年玉 は 高く ありません 。', 'Otoshidama tidak mahal.'),
         'Urutannya terbalik; たい harus langsung menempel pada stem 行き. ' + ex('初詣 に 行きたい です 。', 'Aku ingin pergi {初詣:hatsumoude}.'),
         'Bentuk negatif 行かない tidak dipakai di depan たい. ' + ex('神社 へ 行きたい です 。', 'Aku ingin pergi ke {神社:kuil}.')],
        'たい → たく ありません.')
    add('Temanmu berkata ' + J('初詣 に 行きません か 。') + ' Kamu setuju. Jawaban yang tepat adalah …',
        ['はい 、 行きましょう 。', 'はい 、 行きません 。', 'いいえ 、 行きましょう 。', 'はい 、 行きました 。'], 0,
        ['Benar. ～ ませんか adalah ajakan; setuju: はい + {行きましょう:行きましょう} (ayo pergi). ' + ex('はい 、 行きましょう 。', 'Ya, ayo pergi.'),
         '行きません berarti “tidak pergi”; itu bertentangan dengan はい. ' + ex('今日 は 行きません 。', '{今日:Hari ini} aku tidak pergi.'),
         'いいえ (tidak) tetapi lalu mengajak pergi: bertentangan. ' + ex('いいえ 、 行きません 。', 'Tidak, aku tidak pergi.'),
         '行きました (sudah pergi) adalah bentuk lampau, bukan jawaban atas ajakan. ' + ex('去年 は 神社 へ 行きました 。', '{去年:Tahun lalu} aku pergi ke {神社:kuil}.')],
        '～ ませんか → はい 、 ～ ましょう.')
    add('Aku tidak menerima otoshidama. Kalimat yang tepat adalah …',
        ['お年玉 を もらいません 。', 'お年玉 を もらない 。', 'お年玉 を もらいます ない 。', 'お年玉 を もらって ません 。'], 0,
        ['Benar. Negatif sopan: {もらいます:ます} → {もらいません:ません}. ' + ex('お年玉 を もらいません 。', 'Aku tidak menerima {お年玉:otoshidama}.'),
         'Bentuk ない dipakai pada bentuk biasa (もらわない), bukan pada stem ます. ' + ex('お年玉 を もらいます 。', 'Aku menerima {お年玉:otoshidama}.'),
         'Bentuk ます harus utuh: もらいます → もらいません. ' + ex('年賀状 を もらいません 。', 'Aku tidak menerima {年賀状:kartu tahun baru}.'),
         'Bentuk te (もらって) tidak digabung dengan ません. ' + ex('友だち から 年賀状 を もらいます 。', 'Aku menerima {年賀状:kartu tahun baru} dari {友だち:teman}.')],
        'ます → ません.')
    add('Tahun lalu aku pergi hatsumoude bersama keluarga. Kalimat yang tepat adalah …',
        ['去年 は 家族 と 初詣 に 行きました 。', '去年 に 家族 と 初詣 に 行きました 。', '去年 は 家族 を 初詣 に 行きました 。', '去年 は 家族 と 初詣 を 行きました 。'], 0,
        ['Benar. {去年:去年} tanpa に (dengan は); teman perjalanan ditandai と; tujuan kegiatan に; lampau 行きました. ' + ex('去年 は 家族 と 初詣 に 行きました 。', '{去年:Tahun lalu} aku pergi {初詣:hatsumoude} bersama {家族:keluarga}.'),
         '去年 tidak memakai に. ' + ex('来年 は 日本 へ 行きます 。', '{来年:Tahun depan} aku pergi ke Jepang.'),
         'Teman perjalanan ditandai と (bersama), bukan を. ' + ex('友だち と 神社 へ 行きます 。', 'Aku pergi ke {神社:kuil} bersama {友だち:teman}.'),
         'Tujuan kegiatan ditandai に, bukan を. ' + ex('初詣 に 行きます 。', 'Aku pergi {初詣:hatsumoude}.')],
        '去年 は ～ と ～ に 行きました.')
    return dict(t='mcq', title=T('Pilihan ganda: もらいます, に 行きます, waktu, たい'), instr='Pilih satu jawaban. Pembahasan semua opsi muncul setelah menjawab.', qs=qs)


def fill_g():
    qs = []
    def add(q, ans, show, e, tip, hint='hiragana atau romaji'):
        qs.append(dict(q=T(q), ans=ans, show=T(show), e=T(e), hint=hint, tip=T(tip)))
    add(J('おじいさん ＿＿＿ お年玉 を もらいます 。') + ' (dari; pemberi)', ['kara', 'から'], '[[から]] (kara)', 'Pemberi pada もらいます ditandai {から:から}. ' + ex('おじいさん から お年玉 を もらいます 。', 'Aku menerima {お年玉:otoshidama} dari kakek.'), 'Pemberi + から + もらいます.')
    add(J('友だち ＿＿＿ 本 を あげます 。') + ' (kepada; penerima)', ['ni', 'に'], '[[に]] (ni)', 'Penerima pada あげます ditandai {に:に}. ' + ex('友だち に 本 を あげます 。', 'Aku memberi buku kepada {友だち:teman}.'), 'Penerima + に + あげます.')
    add(J('初詣 ＿＿＿ 行きます 。') + ' (untuk; tujuan kegiatan)', ['ni', 'に'], '[[に]] (ni)', 'Tujuan kegiatan + {に:に} + 行きます. ' + ex('初詣 に 行きます 。', 'Aku pergi {初詣:hatsumoude}.'), 'Kegiatan + に + 行きます.')
    add(J('一月 一日 ＿＿＿ 神社 へ 行きます 。') + ' (pada; tanggal)', ['ni', 'に'], '[[に]] (ni)', 'Tanggal tertentu + {に:に}. ' + ex('一月 一日|ついたち に 神社 へ 行きます 。', 'Pada 1 Januari aku pergi ke {神社:kuil}.'), 'Tanggal dan jam + に.')
    add(J('神社 へ ＿＿＿ です 。') + ' (ingin pergi; bentuk たい)', ['ikitai', 'いきたい', '行きたい'], '[[行きたい]] (ikitai)', 'Stem + {たい:たい}: {行きたい:行きたい}. ' + ex('神社 へ 行きたい です 。', 'Aku ingin pergi ke {神社:kuil}.'), '行きます → 行きたい.', 'hiragana, romaji, atau kanji')
    add(J('お年玉 を ＿＿＿ 。') + ' (aku menerima; bentuk ます)', ['moraimasu', 'もらいます'], '[[もらいます]] (moraimasu)', 'Menerima = {もらいます:もらいます}. ' + ex('お年玉 を もらいます 。', 'Aku menerima {お年玉:otoshidama}.'), 'もらいます = menerima.')
    return dict(t='fill', title='Isian', instr='Ketik jawaban lalu tekan Periksa. Hiragana, kanji, atau romaji diterima.', qs=qs)


# ------------------------------------------------------------------ tab 3: writing
def writing():
    model_dsl = ['一月 一日 に 家族 と 初詣 に 行きます 。', '神社 は 寒い です から 、 熱い お茶 を 飲みます 。', '家 で おせち を 食べます 。', '私 は おじいさん から お年玉 を もらいます 。', '来年 は 友だち と 旅行 に 行きたい です 。']
    tr = ['Pada 1 Januari aku pergi hatsumoude bersama keluargaku.', 'Karena kuil dingin, aku minum teh panas.', 'Di rumah aku makan osechi.', 'Aku menerima otoshidama dari kakek.', 'Tahun depan aku ingin pergi berwisata bersama temanku.']
    model = '<br>'.join('<span lang="ja">%s</span><br><span class="ir" lang="id">%s</span>' % (S(d).glyph(), t) for d, t in zip(model_dsl, tr))
    prompt = ('Ceritakan rencana tahun barumu. Tulis 3 sampai 6 kalimat sederhana: (1) sebut kegiatan tahun baru dengan ' + J('～ に 行きます') + ' (mis. ' + J('初詣 に 行きます') + '), (2) sebut sesuatu yang kamu terima atau berikan dengan ' + J('～ を もらいます') + ' / ' + J('あげます') + ' (mis. ' + J('お年玉 を もらいます') + '), '
              '(3) sebut keinginanmu untuk tahun depan dengan ' + J('～ たい です') + ' (mis. ' + J('旅行 に 行きたい です') + '), dan (4) bila mau, sebut ' + J('お正月') + ', ' + J('おせち') + ', atau ' + J('年賀状') + '. Boleh hiragana saja; kanji seperti 今年, 来年, 家族 boleh dipakai bila kamu sudah bisa.')
    copy = ('Tingkat: JLPT N5 (Jepang, Fase 1)\nKelas: Grammar+Writing 49, Kamis 31 Desember 2026\nSoal: Ceritakan rencana tahun barumu. Tulis 3 sampai 6 kalimat sederhana: (1) sebut kegiatan tahun baru dengan ～に 行きます (mis. 初詣に 行きます), (2) sebut sesuatu yang kamu terima atau berikan dengan ～を もらいます / あげます (mis. お年玉を もらいます), '
            '(3) sebut keinginanmu untuk tahun depan dengan ～たいです (mis. 旅行に 行きたいです), (4) bila mau, sebut お正月, おせち, atau 年賀状.\n\nJawaban saya:\n{{ANSWER}}\n\n'
            'Tolong koreksi jawaban saya: tunjukkan setiap kesalahan beserta alasannya, tuliskan versi perbaikannya (kana plus romaji), beri skor per kriteria (isi, pola, kosakata, tulisan dan tanda baca), dan beri 3 catatan prioritas untuk latihan berikutnya.')
    return dict(t='writing', title='Writing: rencana tahun baruku', level='JLPT N5: 3 sampai 6 kalimat sederhana', prompt=autojp(prompt), placeholder='Tulis jawabanmu di sini (hiragana atau kanji).',
                checks=[dict(label='3 sampai 6 kalimat', kind='sent', min=3, max=6),
                        dict(label='Ada ' + J('～ に 行きます'), kind='re', re='に\\s*行き|にいき|ni\\s*ikimasu|行きます|いきます'),
                        dict(label='Ada ' + J('もらいます') + ' atau ' + J('あげます'), kind='re', re='もらい|あげ|morai|age|貰'),
                        dict(label='Ada ' + J('～ たい です') + ' (keinginan)', kind='re', re='たい|tai'),
                        dict(label='Ada ' + J('です') + ' atau ' + J('ます'), kind='re', re='です|ます|desu|masu'),
                        dict(label='Diakhiri tanda baca 。 ！ ？', kind='end')],
                model=model,
                rubric=[autojp(r) for r in ['Isi (2 poin): menyebut kegiatan tahun baru, sesuatu yang diterima atau diberikan, dan satu keinginan.',
                        'Pola (2 poin): ～ に 行きます; ～ を もらいます / あげます (から / に); ～ たい です; kata waktu dengan atau tanpa に (bukan 来年 に).',
                        'Kosakata (1 poin): memakai kata dari kelas hari ini (お正月, 大みそか, 今年, 来年, 去年, 新しい, 休み, 家族, 神社, 初詣, 年賀状, お年玉, 書きます, 出します, もらいます).',
                        'Tulisan dan tanda baca (1 poin): hiragana/kanji tepat, setiap kalimat diakhiri 。 atau ？.']],
                copy=copy)


# ------------------------------------------------------------------ tab 4: kalimat vocab (5 soal)
KAL = [
 dict(sf='書きます', ar='menulis', cls='kata kerja ます', ctx='Ceritakan bahwa kamu menulis kartu tahun baru untuk temanmu.', re='書きます|かきます|kakimasu|書き|かき', minc=8,
      model='友だち に 年賀状 を 書きます 。', tr='Aku menulis {年賀状:kartu tahun baru} untuk {友だち:teman}.', note='Penerima ditandai に, benda yang ditulis ditandai を: 友だち に 年賀状 を 書きます.', err='年賀状 に 書きます (benda yang ditulis ditandai を, bukan に).'),
 dict(sf='神社', ar='kuil Shinto', cls='kata benda', ctx='Ajak temanmu pergi ke kuil besok.', re='神社|じんじゃ|jinja', minc=8,
      model='あした 、 神社 へ 行きません か 。', tr='Besok maukah kita pergi ke {神社:kuil}?', note='Ajakan sopan: ～ ませんか; tempat tujuan ditandai へ.', err='神社 を 行きません か (tempat tujuan ditandai へ atau に, bukan を).'),
 dict(sf='お年玉', ar='otoshidama', cls='kata benda', ctx='Ceritakan bahwa kamu menerima otoshidama dari kakek.', re='お年玉|おとしだま|otoshidama', minc=9,
      model='おじいさん から お年玉 を もらいます 。', tr='Aku menerima {お年玉:otoshidama} dari kakek.', note='Pemberi + から + benda + を + もらいます.', err='おじいさん を お年玉 を もらいます (pemberi ditandai から, bukan を).'),
 dict(sf='新しい', ar='baru', cls='kata sifat い', ctx='Ceritakan bahwa kamu ingin membeli buku baru dengan otoshidama.', re='新しい|あたらしい|atarashii', minc=12,
      model='お年玉 で 新しい 本 を 買いたい です 。', tr='Dengan {お年玉:otoshidama} aku ingin membeli buku {新しい:baru}.', note='Kata sifat い langsung di depan kata benda: 新しい 本. Alat atau bahan pembayaran ditandai で.', err='新しい な 本 (kata sifat い tidak memakai な).'),
 dict(sf='来年', ar='tahun depan', cls='kata benda (waktu)', ctx='Ceritakan bahwa tahun depan kamu ingin pergi ke Jepang.', re='来年|らいねん|rainen', minc=9,
      model='来年 は 日本 へ 行きたい です 。', tr='{来年:Tahun depan} aku ingin pergi ke Jepang.', note='来年 tidak memakai に; biasanya dengan は. Keinginan: ～ たい です.', err='来年 に 日本 へ 行きたい です (来年 tidak memakai に).'),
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
    allowed = '日一国人年大十二本中長出三時行見月後前生五間上東四今金九入学高円子外八六下来気小七山話女北午百書先名川千水半男西電校語土木聞食車何南万毎白天母火右読友左休父雨' + '駅切符道近遠隣角交番乗降曲郵便局銀歩私分雪風春夏秋冬暑寒涼暖晴傘降曇帽季節昨' + '買店物財布円安高欲全部新服靴色袋家' + '明好海使着洗濯早帰朝夕' + '部屋台所窓机計庭広猫犬冷蔵庫電気公園料理音楽古肉卵魚' + '病院医者薬邪頭体歯手足目痛元丈夫熱腹咳重会社飲' + '正月今年去休家族神社初詣賀状玉越'
    head = ('Tingkat: JLPT N5 (Jepang, Fase 1)\nKelas: Grammar+Writing 49, Kamis 31 Desember 2026 (tema Akhir Tahun dan Tahun Baru di Jepang)\n'
            'Latihan: buat SATU kalimat sederhana (N5) dalam bahasa Jepang untuk tiap kata vocab hari ini (boleh memakai pola grammar hari ini).\n')
    tail = ('\nTolong koreksi tiap kalimat saya: tunjukkan kesalahan beserta alasannya, tuliskan versi perbaikannya (kana plus romaji), beri skor per kriteria (kata target dipakai dengan tepat, pola dan urutan kata, kosakata N5, tulisan dan tanda baca), '
            'lalu beri 3 catatan prioritas untuk latihan berikutnya.')
    return dict(t='kalimat', title='Buat kalimat dari vocab hari ini', level='JLPT N5: 5 kalimat, satu kata per soal',
                intro=autojp('Tulis SATU kalimat bahasa Jepang yang memakai kata target di tiap soal. Boleh juga memakai pola grammar hari ini (～ を もらいます, ～ に 行きます, ～ たい です). Cek mandiri hanya berupa centang per kriteria karena kalimat bebas tidak bisa dinilai benar/salah mutlak; hasil lengkapnya dikoreksi Claude lewat tombol salin di bawah.'),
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
    sub = ('Fase 1, Kamis 31 Desember 2026. Pola utama menerima dan memberi dengan “... kara ... o moraimasu / ... ni ... o agemasu” dan tujuan kegiatan dengan “... ni ikimasu” (mis. hatsumoude ni ikimasu); pola pendukung kata waktu dengan atau tanpa “ni” (ichigatsu tsuitachi ni; rainen wa) dan keinginan “... tai desu”. '
           'Tema sama dengan Listening 50 dan Vocab 49 hari ini (akhir tahun dan tahun baru di Jepang). Latihan, tugas Writing, lalu 5 soal membuat kalimat dari vocab hari ini.')
    how = ['Baca tab Pola: rumus, contoh, pasangan Formal dan Sehari-hari. Romaji selalu tampil di bawah teks Jepang; tombol Furigana mengatur kana kecil di atas kanji.',
           'Kerjakan Latihan (pilihan ganda dan isian). Setiap jawaban salah dibahas: kenapa salah, jawaban benar, contoh, dan tip.',
           'Tulis jawaban di tab Writing dan tab Kalimat Vocab, lihat cek mandiri, lalu salin dan tempel ke Project koreksi Writing di aplikasi Claude.']
    footer = ('Sumber/acuan: pola dasar JLPT N5 (～ を もらいます / あげます, ～ に 行きます, kata waktu に, ～ たい です; jenis soal mengacu pada pola latihan umum seperti isi partikel dan pilih bentuk; soal dan contoh ditulis sendiri). '
              'Kosakata dan bacaan dicek ke daftar N5 Tanos; kanji di luar 79 kanji N5 diberi furigana. Kata bertanda tambahan berada di luar daftar inti. Kelas dibuat dengan bantuan Claude.')
    footer = autojp(footer)
    jalib.shell_data_page(SHELL, OUT, 'Grammar+Writing 49 · Jepang JLPT N5 · Akhir Tahun dan Tahun Baru di Jepang', 'Grammar+Writing 49: Jepang JLPT N5 · Akhir Tahun dan Tahun Baru di Jepang', sub, how, footer, data)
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
