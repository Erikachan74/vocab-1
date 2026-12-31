"""Lib Evaluasi Fase 1 (Jumat 1 Jan 2027): Jepang JLPT N5 (review-21). Memperluas LX/FIX dari ja1227_lib dengan kosakata SELURUH kelas Jepang
Fase 1 (Vocab 15, 19, 25, 29, 35, 39, 45, 49 diambil otomatis dari data V masing-masing; kelas minggu pertama dari jalib.LEX).
DSL kalimat sama: token dipisah spasi, dicari di LX (surface -> (kana atau '', romaji)); romaji selalu di bawah (jalib8.Sent8).
Warna: tiap kalimat memakai warna tetap per kata (FIX) bila tidak bentrok dalam kalimat itu; sisanya berurutan."""
import sys, os, random, re, importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ja1227_lib as _L
import ja1213_lib as B
from ja1213_lib import *   # noqa: F401,F403  (G, ex, one, hw, D, trs, LX, FIX, FALLBACK, jalib, Sent8, PUNCT ...)
from ja1227_lib import shuf, mq, COPY, ROOT   # noqa: F401

_MODS = {}
for _n, _m in [(15, 'ja1208_v_data'), (19, 'ja1210_v_data'), (25, 'ja1215_v_data'), (29, 'ja1217_v_data'), (35, 'ja1222_v_data'), (39, 'ja1224_v_data'), (45, 'ja1229_v_data'), (49, 'ja1231_v_data')]:
    _MODS[_n] = importlib.import_module(_m)
V15, V19, V25, V29, V35, V39, V45, V49 = [_MODS[k] for k in (15, 19, 25, 29, 35, 39, 45, 49)]

# kata dari data Vocab tiap kelas (kana bila berkanji; romaji sesuai kelas asal)
for _n, _M in _MODS.items():
    for _v in _M.V:
        _sf, _kana, _ro = _v[0], _v[1], _v[2]
        B.LX.setdefault(_sf, ('' if _kana == _sf else _kana, _ro))
    for _k, _c in _M.FIX.items():
        B.FIX.setdefault(_k, _c)

B.LX.update({
 # --- minggu 1 (Salam, perkenalan, angka dan jam)
 '日本人': ('にほんじん', 'nihonjin'), 'インドネシア人': ('インドネシアじん', 'indoneshiajin'), '先生': ('せんせい', 'sensei'), '学生': ('がくせい', 'gakusei'),
 '午前': ('ごぜん', 'gozen'), '午後': ('ごご', 'gogo'), '何時': ('なんじ', 'nanji'), '半': ('はん', 'han'), '授業': ('じゅぎょう', 'jugyou'),
 '日本': ('にほん', 'nihon'), '学校': ('がっこう', 'gakkou'), '帰ります': ('かえります', 'kaerimasu'), '少し': ('すこし', 'sukoshi'), 'たくさん': ('', 'takusan'),
 '十二時': ('じゅうにじ', 'juuniji'), '十時': ('じゅうじ', 'juuji'), '七時': ('しちじ', 'shichiji'), '八時': ('はちじ', 'hachiji'), '五時': ('ごじ', 'goji'), '六時': ('ろくじ', 'rokuji'),
 '三時半': ('さんじはん', 'sanjihan'), '九時半': ('くじはん', 'kujihan'), '十二時半': ('じゅうにじはん', 'juunijihan'),
 # --- harga dan angka
 '二百六十円': ('にひゃくろくじゅうえん', 'nihyakurokujuuen'), '七百円': ('ななひゃくえん', 'nanahyakuen'), '二百円': ('にひゃくえん', 'nihyakuen'), '三百五十円': ('さんびゃくごじゅうえん', 'sanbyakugojuuen'),
 '百五十円': ('ひゃくごじゅうえん', 'hyakugojuuen'), '千円': ('せんえん', "sen'en"), '千五百円': ('せんごひゃくえん', 'sengohyakuen'), '三千円': ('さんぜんえん', "sanzen'en"),
 '五千円': ('ごせんえん', "gosen'en"), '二千円': ('にせんえん', "nisen'en"), '六百円': ('ろっぴゃくえん', 'roppyakuen'), '五百円': ('ごひゃくえん', 'gohyakuen'),
 '三百円': ('さんびゃくえん', 'sanbyakuen'), '八百円': ('はっぴゃくえん', 'happyakuen'), '四百円': ('よんひゃくえん', 'yonhyakuen'),
 '十分': ('じゅっぷん', 'juppun'), '三十分': ('さんじゅっぷん', 'sanjuppun'), '五分': ('ごふん', 'gofun'),
 # --- kata kerja dan umum yang dipakai di soal
 '座って': ('すわって', 'suwatte'), '待って': ('まって', 'matte'), '飲んで': ('のんで', 'nonde'), '休んで': ('やすんで', 'yasunde'), '行きたい': ('いきたい', 'ikitai'), '食べたい': ('たべたい', 'tabetai'),
 '行きます': ('いきます', 'ikimasu'), '行きません': ('いきません', 'ikimasen'), '行きました': ('いきました', 'ikimashita'), '行きましょう': ('いきましょう', 'ikimashou'),
 '買います': ('かいます', 'kaimasu'), '買いました': ('かいました', 'kaimashita'), '食べます': ('たべます', 'tabemasu'), '飲みます': ('のみます', 'nomimasu'), '見ます': ('みます', 'mimasu'),
 '見ませんか': ('みませんか', 'mimasenka'), '見ました': ('みました', 'mimashita'), '見ません': ('みません', 'mimasen'), '使います': ('つかいます', 'tsukaimasu'), '降ります': ('ふります', 'furimasu'),
 '乗ります': ('のります', 'norimasu'), '撮ります': ('とります', 'torimasu'), '弾きます': ('ひきます', 'hikimasu'), '走ります': ('はしります', 'hashirimasu'), '歩きます': ('あるきます', 'arukimasu'),
 '入ります': ('はいります', 'hairimasu'), '休みます': ('やすみます', 'yasumimasu'), '出します': ('だします', 'dashimasu'), '寝ます': ('ねます', 'nemasu'), '来ます': ('きます', 'kimasu'),
 '見ましょう': ('みましょう', 'mimashou'), '会います': ('あいます', 'aimasu'), '会いましょう': ('あいましょう', 'aimashou'), '聞きます': ('ききます', 'kikimasu'), '書きます': ('かきます', 'kakimasu'),
 'もらいます': ('', 'moraimasu'), 'あげます': ('', 'agemasu'), '作ります': ('つくります', 'tsukurimasu'), '読みます': ('よみます', 'yomimasu'), '泳ぎます': ('およぎます', 'oyogimasu'),
 'あります': ('', 'arimasu'), 'います': ('', 'imasu'), 'ありません': ('', 'arimasen'), 'いません': ('', 'imasen'), 'ください': ('', 'kudasai'), 'おねがいします': ('', 'onegaishimasu'),
 '今日': ('きょう', 'kyou'), '明日': ('あした', 'ashita'), '昨日': ('きのう', 'kinou'), '毎日': ('まいにち', 'mainichi'), '毎週': ('まいしゅう', 'maishuu'), '今週': ('こんしゅう', 'konshuu'),
 '日曜日': ('にちようび', 'nichiyoubi'), '土曜日': ('どようび', 'doyoubi'), '夕方': ('ゆうがた', 'yuugata'), '夜': ('よる', 'yoru'), '朝': ('あさ', 'asa'), '昼': ('ひる', 'hiru'),
 '私': ('わたし', 'watashi'), '友だち': ('ともだち', 'tomodachi'), '母': ('はは', 'haha'), '父': ('ちち', 'chichi'), '家族': ('かぞく', 'kazoku'), '人': ('ひと', 'hito'), '二人': ('ふたり', 'futari'),
 '何': ('なに', 'nani'), '手紙': ('てがみ', 'tegami'), '好き': ('すき', 'suki'), '大きい': ('おおきい', 'ookii'), '小さい': ('ちいさい', 'chiisai'), '新しい': ('あたらしい', 'atarashii'),
 'いい': ('', 'ii'), 'とても': ('', 'totemo'), 'ちょっと': ('', 'chotto'), 'また': ('', 'mata'), 'そして': ('', 'soshite'), 'でも': ('', 'demo'), 'まだ': ('', 'mada'), 'もう': ('', 'mou'),
 'これ': ('', 'kore'), 'それ': ('', 'sore'), 'あれ': ('', 'are'), 'どれ': ('', 'dore'), 'この': ('', 'kono'), 'その': ('', 'sono'), 'あの': ('', 'ano'), 'どこ': ('', 'doko'), 'いくら': ('', 'ikura'),
 'ここ': ('', 'koko'), 'あそこ': ('', 'asoko'), 'どう': ('', 'dou'), 'ください': ('', 'kudasai'), 'みんな': ('', 'minna'), 'よろしく': ('', 'yoroshiku'), 'ひとつ': ('', 'hitotsu'), 'ふたつ': ('', 'futatsu'),
 'ケーキ': ('', 'keeki'), 'ジュース': ('', 'juusu'), 'コーヒー': ('', 'koohii'), 'ラーメン': ('', 'raamen'), 'カレー': ('', 'karee'), 'ホテル': ('', 'hoteru'), 'レストラン': ('', 'resutoran'), 'カフェ': ('', 'kafe'),
 'ギター': ('', 'gitaa'), 'ピアノ': ('', 'piano'), 'テレビ': ('', 'terebi'), 'ベッド': ('', 'beddo'), 'シャツ': ('', 'shatsu'), 'コート': ('', 'kooto'), 'バス': ('', 'basu'), 'タクシー': ('', 'takushii'),
 '時': ('じ', 'ji'), '一': ('いち', 'ichi'), '二': ('に', 'ni'), '三': ('さん', 'san'), '四': ('よん', 'yon'), '五': ('ご', 'go'), '六': ('ろく', 'roku'), '七': ('なな', 'nana'), '八': ('はち', 'hachi'), '九': ('きゅう', 'kyuu'), '十': ('じゅう', 'juu'),
 '三時': ('さんじ', 'sanji'), '九時': ('くじ', 'kuji'), '二時': ('にじ', 'niji'), '四時': ('よじ', 'yoji'), '一月': ('いちがつ', 'ichigatsu'), '一日': ('ついたち', 'tsuitachi'),
 'おじいさん': ('', 'ojiisan'), 'おばあさん': ('', 'obaasan'), 'おせち': ('', 'osechi'), '年越しそば': ('としこしそば', 'toshikoshisoba'),
 '駅': ('えき', 'eki'), '前': ('まえ', 'mae'), '後ろ': ('うしろ', 'ushiro'), '隣': ('となり', 'tonari'), '上': ('うえ', 'ue'), '下': ('した', 'shita'), '中': ('なか', 'naka'), '外': ('そと', 'soto'),
 '近い': ('ちかい', 'chikai'), '遠い': ('とおい', 'tooi'), '安い': ('やすい', 'yasui'), '高い': ('たかい', 'takai'), '白い': ('しろい', 'shiroi'), '青い': ('あおい', 'aoi'), '赤い': ('あかい', 'akai'),
 '寒い': ('さむい', 'samui'), '暑い': ('あつい', 'atsui'), '痛い': ('いたい', 'itai'), '楽しい': ('たのしい', 'tanoshii'), '熱い': ('あつい', 'atsui'), '冷たい': ('つめたい', 'tsumetai'),
 'さん': ('', 'san'), 'ゆか': ('', 'yuka'), 'けんた': ('', 'kenta'), 'あさくさ': ('', 'asakusa'), 'もしもし': ('', 'moshimoshi'), 'はい': ('', 'hai'), 'いいえ': ('', 'iie'),
 '会社': ('かいしゃ', 'kaisha'), '公園': ('こうえん', 'kouen'), '映画': ('えいが', 'eiga'), '映画館': ('えいがかん', 'eigakan'), '音楽': ('おんがく', 'ongaku'), '写真': ('しゃしん', 'shashin'),
 '歌': ('うた', 'uta'), '歌います': ('うたいます', 'utaimasu'), '料理': ('りょうり', 'ryouri'), '電車': ('でんしゃ', 'densha'), '切符': ('きっぷ', 'kippu'), '郵便局': ('ゆうびんきょく', 'yuubinkyoku'), '銀行': ('ぎんこう', 'ginkou'),
 '雨': ('あめ', 'ame'), '雪': ('ゆき', 'yuki'), '傘': ('かさ', 'kasa'), '天気': ('てんき', 'tenki'), '部屋': ('へや', 'heya'), '台所': ('だいどころ', 'daidokoro'), '窓': ('まど', 'mado'), '机': ('つくえ', 'tsukue'),
 '猫': ('ねこ', 'neko'), '犬': ('いぬ', 'inu'), '庭': ('にわ', 'niwa'), '時計': ('とけい', 'tokei'), '冷蔵庫': ('れいぞうこ', 'reizouko'), '電気': ('でんき', 'denki'),
 '頭': ('あたま', 'atama'), '薬': ('くすり', 'kusuri'), '病院': ('びょういん', 'byouin'), '熱': ('ねつ', 'netsu'), '風邪': ('かぜ', 'kaze'), '元気': ('げんき', 'genki'), '大丈夫': ('だいじょうぶ', 'daijoubu'),
 '来年': ('らいねん', 'rainen'), '今年': ('ことし', 'kotoshi'), '去年': ('きょねん', 'kyonen'), '初詣': ('はつもうで', 'hatsumoude'), '神社': ('じんじゃ', 'jinja'), 'お正月': ('おしょうがつ', 'oshougatsu'),
 '財布': ('さいふ', 'saifu'), 'お金': ('おかね', 'okane'), '買い物': ('かいもの', 'kaimono'), '店': ('みせ', 'mise'), '服': ('ふく', 'fuku'), '靴': ('くつ', 'kutsu'), '袋': ('ふくろ', 'fukuro'),
 '上手': ('じょうず', 'jouzu'), '下手': ('へた', 'heta'), '欲しい': ('ほしい', 'hoshii'), '冬': ('ふゆ', 'fuyu'), '夏': ('なつ', 'natsu'), '春': ('はる', 'haru'), '秋': ('あき', 'aki'),
 '帽子': ('ぼうし', 'boushi'), '水': ('みず', 'mizu'), 'お茶': ('おちゃ', 'ocha'), 'ごはん': ('', 'gohan'), 'パン': ('', 'pan'), '卵': ('たまご', 'tamago'), '魚': ('さかな', 'sakana'), '肉': ('にく', 'niku'),
 '本': ('ほん', 'hon'), '家': ('いえ', 'ie'), '町': ('まち', 'machi'), '花': ('はな', 'hana'), '木': ('き', 'ki'), '空': ('そら', 'sora'), '風': ('かぜ', 'kaze'), '晴れ': ('はれ', 'hare'),
 '忙しい': ('いそがしい', 'isogashii'), '多い': ('おおい', 'ooi'), '広い': ('ひろい', 'hiroi'), '長い': ('ながい', 'nagai'), 'きれい': ('', 'kirei'), 'おいしい': ('', 'oishii'), 'やさしい': ('', 'yasashii'),
 'じゃ': ('', 'ja'), 'ね': ('', 'ne'), 'よ': ('', 'yo'), 'です': ('', 'desu'), 'ます': ('', 'masu'), 'ませんか': ('', 'masenka'), 'たい': ('', 'tai'),
 '言います': ('いいます', 'iimasu'), '待ちます': ('まちます', 'machimasu'), '座ります': ('すわります', 'suwarimasu'), '着きます': ('つきます', 'tsukimasu'), '曲がります': ('まがります', 'magarimasu'),
 '右': ('みぎ', 'migi'), '左': ('ひだり', 'hidari'), '角': ('かど', 'kado'), 'まっすぐ': ('', 'massugu'), '道': ('みち', 'michi'), '交番': ('こうばん', 'kouban'),
 '三': ('さん', 'san'), '二十': ('にじゅう', 'nijuu'), '百': ('ひゃく', 'hyaku'), '千': ('せん', 'sen'), '円': ('えん', 'en'), 'サッカー': ('', 'sakkaa'), 'スーパー': ('', 'suupaa'),
 '年': ('とし', 'toshi'), '待っ': ('まっ', 'mat'), '行って': ('いって', 'itte'), '飲む': ('のむ', 'nomu'), '飲んだ': ('のんだ', 'nonda'), 'さいふ': ('', 'saifu'), 'わすれました': ('', 'wasuremashita'), '休みました': ('やすみました', 'yasumimashita'), '見て': ('みて', 'mite'), '重い': ('おもい', 'omoi'),
 '三百': ('さんびゃく', 'sanbyaku'), '六百': ('ろっぴゃく', 'roppyaku'), '八百': ('はっぴゃく', 'happyaku'), '三千': ('さんぜん', 'sanzen'), '毎週': ('まいしゅう', 'maishuu'), '先週': ('せんしゅう', 'senshuu'), '十二月': ('じゅうにがつ', 'juunigatsu'), 'いりません': ('', 'irimasen'), 'プレゼント': ('', 'purezento'), 'おみやげ': ('', 'omiyage'), 'お年玉': ('おとしだま', 'otoshidama'), '年賀状': ('ねんがじょう', 'nengajou'), '休み': ('やすみ', 'yasumi'),
})
B.LX.pop('外へ', None)

# ---- warna: tidak boleh ada dua kata berbeda dengan warna sama dalam satu kalimat
_FIXALL = dict(B.FIX)
_FIXALL.update({'午後': 2, '日本人': 3, '切符': 4, '上手': 1, '財布': 5, '来年': 6, '病院': 1, '傘': 7, '欲しい': 3})
B.FIX.clear(); B.FIX.update(_FIXALL)

_PLAINSET = set(jalib.PLAIN)


def S(dsl):
    toks = D(dsl).split()
    used, local = set(), {}
    for t in toks:
        sf = t.split('|')[0]
        if sf in PUNCT or sf in _PLAINSET or sf.startswith('___'): continue
        c = B.FIX.get(sf)
        if c and c not in used and sf not in local:
            local[sf] = c; used.add(c)
    return Sent8(' '.join(toks), fix=local)


B.S = S          # ex(), G(), one() di ja1213_lib memakai S ini
_L.S = S
random.seed(20270101)
