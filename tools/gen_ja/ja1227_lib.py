"""Lib Evaluasi Minggu 27 Des 2026 (Jepang JLPT N5, review-18): memperluas LX/FIX dari ja1220_lib dengan kosakata
Selasa 22 Des (Vocab 35, cuaca dan musim) dan Kamis 24 Des (Vocab 39, rumah dan kamar).
DSL kalimat sama: token dipisah spasi, dicari di LX (surface -> (kana atau '', romaji)); romaji selalu di bawah (jalib8.Sent8)."""
import sys, os, random, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ja1220_lib as _L20
import ja1213_lib as B
from ja1213_lib import *   # noqa: F401,F403  (S, G, ex, one, hw, D, trs, LX, FIX, FALLBACK, jalib, Sent8, PUNCT ...)

B.LX.update({
 # --- Vocab 35 (cuaca dan musim)
 '天気': ('てんき', 'tenki'), '雨': ('あめ', 'ame'), '雪': ('ゆき', 'yuki'), '風': ('かぜ', 'kaze'), '春': ('はる', 'haru'), '夏': ('なつ', 'natsu'), '秋': ('あき', 'aki'), '冬': ('ふゆ', 'fuyu'),
 '暑い': ('あつい', 'atsui'), '寒い': ('さむい', 'samui'), '涼しい': ('すずしい', 'suzushii'), '暖かい': ('あたたかい', 'atatakai'), '晴れ': ('はれ', 'hare'), '傘': ('かさ', 'kasa'),
 '降ります': ('ふります', 'furimasu'), '降りません': ('ふりません', 'furimasen'), '曇り': ('くもり', 'kumori'), '帽子': ('ぼうし', 'boushi'), 'コート': ('', 'kooto'), '着ます': ('きます', 'kimasu'),
 '飴': ('あめ', 'ame'), '風邪': ('かぜ', 'kaze'), '熱い': ('あつい', 'atsui'), '冷たい': ('つめたい', 'tsumetai'), '青い': ('あおい', 'aoi'), '空': ('そら', 'sora'), '季節': ('きせつ', 'kisetsu'),
 '明日': ('あした', 'ashita'), '昨日': ('きのう', 'kinou'), '朝': ('あさ', 'asa'), '夕方': ('ゆうがた', 'yuugata'), '白い': ('しろい', 'shiroi'), '使います': ('つかいます', 'tsukaimasu'),
 'どう': ('', 'dou'), 'より': ('', 'yori'), 'から': ('', 'kara'),
 # --- Vocab 39 (rumah dan kamar)
 '部屋': ('へや', 'heya'), '台所': ('だいどころ', 'daidokoro'), '窓': ('まど', 'mado'), '机': ('つくえ', 'tsukue'), 'いす': ('', 'isu'), 'ベッド': ('', 'beddo'), 'テレビ': ('', 'terebi'),
 '時計': ('とけい', 'tokei'), '庭': ('にわ', 'niwa'), '上': ('うえ', 'ue'), '下': ('した', 'shita'), '中': ('なか', 'naka'), '後ろ': ('うしろ', 'ushiro'), '広い': ('ひろい', 'hiroi'),
 '猫': ('ねこ', 'neko'), '犬': ('いぬ', 'inu'), '電気': ('でんき', 'denki'), '冷蔵庫': ('れいぞうこ', 'reizouko'), '外': ('そと', 'soto'), '隣': ('となり', 'tonari'), '前': ('まえ', 'mae'),
 '寝ます': ('ねます', 'nemasu'), '外へ': ('', 'x'),
 # --- umum tambahan
 '今日': ('きょう', 'kyou'), '飲みます': ('のみます', 'nomimasu'), 'お茶': ('おちゃ', 'ocha'), '本': ('ほん', 'hon'), '家': ('いえ', 'ie'), '公園': ('こうえん', 'kouen'), '映画': ('えいが', 'eiga'),
 '見ません': ('みません', 'mimasen'), '見ます': ('みます', 'mimasu'), '行きません': ('いきません', 'ikimasen'), '行きます': ('いきます', 'ikimasu'), '買います': ('かいます', 'kaimasu'),
 '好き': ('すき', 'suki'), '小さい': ('ちいさい', 'chiisai'), '大きい': ('おおきい', 'ookii'), '私': ('わたし', 'watashi'), '母': ('はは', 'haha'), '友だち': ('ともだち', 'tomodachi'),
 '日曜日': ('にちようび', 'nichiyoubi'), '土曜日': ('どようび', 'doyoubi'), '毎日': ('まいにち', 'mainichi'), '音楽': ('おんがく', 'ongaku'), '料理': ('りょうり', 'ryouri'), '作ります': ('つくります', 'tsukurimasu'),
 'お金': ('おかね', 'okane'), '五千円': ('ごせんえん', 'gosen\'en'), '三千円': ('さんぜんえん', 'sanzen\'en'), '二千円': ('にせんえん', 'nisen\'en'), '千円': ('せんえん', 'sen\'en'),
 '手': ('て', 'te'), '人': ('ひと', 'hito'), '二人': ('ふたり', 'futari'), '店': ('みせ', 'mise'), '駅': ('えき', 'eki'), '歌': ('うた', 'uta'), '走ります': ('はしります', 'hashirimasu'),
 'お母さん': ('おかあさん', 'okaasan'), '人形': ('にんぎょう', 'ningyou'), '八千円': ('はっせんえん', "hassen'en"), '忘れました': ('わすれました', 'wasuremashita'), '木': ('き', 'ki'), '歩きます': ('あるきます', 'arukimasu'), '見ましょう': ('みましょう', 'mimashou'),
 'ある': ('', 'aru'), 'あります': ('', 'arimasu'), 'います': ('', 'imasu'), 'ありません': ('', 'arimasen'), 'いません': ('', 'imasen'), 'ください': ('', 'kudasai'),
 'ね': ('', 'ne'), 'よ': ('', 'yo'), 'そして': ('', 'soshite'), 'でも': ('', 'demo'), 'とても': ('', 'totemo'), 'ちょっと': ('', 'chotto'), 'いっしょ': ('', 'issho'), 'いい': ('', 'ii'),
 'けんた': ('', 'kenta'), 'ゆか': ('', 'yuka'), 'どこ': ('', 'doko'), 'なに': ('', 'nani'), '何': ('なに', 'nani'), 'いくら': ('', 'ikura'), 'です': ('', 'desu'), 'ます': ('', 'masu'),
 'サッカー': ('', 'sakkaa'), 'ケーキ': ('', 'keeki'), 'ジュース': ('', 'juusu'), 'コーヒー': ('', 'koohii'), 'パン': ('', 'pan'), 'ごはん': ('', 'gohan'), 'ホテル': ('', 'hoteru'),
 '夜': ('よる', 'yoru'), '今': ('いま', 'ima'), '時': ('じ', 'ji'), '一': ('いち', 'ichi'), '二': ('に', 'ni'), '三': ('さん', 'san'), '五': ('ご', 'go'), '六': ('ろく', 'roku'),
 '二時': ('にじ', 'niji'), '三時': ('さんじ', 'sanji'), '四時': ('よじ', 'yoji'), '一時': ('いちじ', 'ichiji'), '九時': ('くじ', 'kuji'), '十一時': ('じゅういちじ', 'juuichiji'),
 '三つ': ('みっつ', 'mittsu'), 'ひとつ': ('', 'hitotsu'), 'ふたつ': ('', 'futatsu'), 'みっつ': ('', 'mittsu'),
})
B.LX.pop('外へ', None)
B.FIX.clear()
B.FIX.update({'天気': 1, '雨': 2, '雪': 3, '風': 4, '春': 5, '夏': 6, '秋': 7, '冬': 1, '暑い': 2, '寒い': 3, '涼しい': 5, '暖かい': 6, '晴れ': 7, '傘': 7, '降ります': 4, '降りません': 4,
              '曇り': 3, '帽子': 3, 'コート': 4, '部屋': 1, '台所': 2, '窓': 3, '机': 4, 'いす': 5, 'ベッド': 6, 'テレビ': 7, '時計': 1, '庭': 2, '上': 3, '下': 7, '中': 6, '後ろ': 6,
              '広い': 7, '猫': 1, '犬': 5, '電気': 7, '冷蔵庫': 4, '公園': 3, '家': 5, '白い': 2, '空': 1, '外': 5, '隣': 6, 'お茶': 3, '本': 1, '私': 5, '友だち': 5, '青い': 6})

random.seed(20261227)
ROOT = '/home/claude/vocab-1'


def shuf(opts, ans, why):
    perm = list(range(len(opts))); random.shuffle(perm)
    return [opts[i] for i in perm], perm.index(ans), [why[i] for i in perm]


def mq(q, opts, ans, why, tip, shuffle=True):
    if shuffle: opts, ans, why = shuf(opts, ans, why)
    return dict(q=q, opts=opts, ans=ans, why=why, tip=tip)


COPY = []   # (sumber relatif root, tujuan di audio/)
