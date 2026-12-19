"""Lib Evaluasi Minggu 20 Des 2026 (Jepang JLPT N5, review-14): memperluas LX/FIX dari ja1213_lib dengan kosakata kelas Selasa 15 Des (hobi, Vocab 25) dan Kamis 17 Des (belanja, Vocab 29).
DSL kalimat sama: token dipisah spasi, dicari di LX (surface -> (kana atau '', romaji)); romaji selalu di bawah (jalib8.Sent8)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ja1213_lib as B
from ja1213_lib import *   # noqa: F401,F403  (S, G, ex, one, hw, D, trs, LX, FIX, FALLBACK, jalib, Sent8, PUNCT ...)

B.LX.update({
 # --- Vocab 25 (hobi dan waktu luang)
 '写真': ('しゃしん', 'shashin'), '音楽': ('おんがく', 'ongaku'), '映画': ('えいが', 'eiga'), '料理': ('りょうり', 'ryouri'), '歌': ('うた', 'uta'), '好き': ('すき', 'suki'),
 '上手': ('じょうず', 'jouzu'), '下手': ('へた', 'heta'), '毎週': ('まいしゅう', 'maishuu'), '走ります': ('はしります', 'hashirimasu'), '泳ぎます': ('およぎます', 'oyogimasu'),
 '弾きます': ('ひきます', 'hikimasu'), '歌います': ('うたいます', 'utaimasu'), '読みます': ('よみます', 'yomimasu'), 'ギター': ('', 'gitaa'), '撮ります': ('とります', 'torimasu'),
 '楽しい': ('たのしい', 'tanoshii'), '見ます': ('みます', 'mimasu'), '見ません': ('みません', 'mimasen'), '見ました': ('みました', 'mimashita'), '毎日': ('まいにち', 'mainichi'),
 '先週': ('せんしゅう', 'senshuu'), '来週': ('らいしゅう', 'raishuu'), '本': ('ほん', 'hon'), '夜': ('よる', 'yoru'), 'プール': ('', 'puuru'), 'ピアノ': ('', 'piano'), 'カラオケ': ('', 'karaoke'),
 '行きましょう': ('いきましょう', 'ikimashou'), '行きません': ('いきません', 'ikimasen'), '行きました': ('いきました', 'ikimashita'), '会いましょう': ('あいましょう', 'aimashou'),
 'いっしょ': ('', 'issho'), 'よく': ('', 'yoku'), 'いい': ('', 'ii'), 'ゆか': ('', 'yuka'), 'けんた': ('', 'kenta'), 'でした': ('', 'deshita'), 'します': ('', 'shimasu'), 'しません': ('', 'shimasen'),
 '時間': ('じかん', 'jikan'), '一時': ('いちじ', 'ichiji'), '二時': ('にじ', 'niji'), '三時': ('さんじ', 'sanji'), '四時': ('よじ', 'yoji'), '十一時': ('じゅういちじ', 'juuichiji'),
 '来ます': ('きます', 'kimasu'), '来ました': ('きました', 'kimashita'), '映画館': ('えいがかん', 'eigakan'), '出ます': ('でます', 'demasu'),
 # --- Vocab 29 (belanja)
 '買います': ('かいます', 'kaimasu'), '買い物': ('かいもの', 'kaimono'), 'お金': ('おかね', 'okane'), '財布': ('さいふ', 'saifu'), '全部': ('ぜんぶ', 'zenbu'), '新しい': ('あたらしい', 'atarashii'),
 '服': ('ふく', 'fuku'), '靴': ('くつ', 'kutsu'), '色': ('いろ', 'iro'), '欲しい': ('ほしい', 'hoshii'), 'シャツ': ('', 'shatsu'), 'レジ': ('', 'reji'), '袋': ('ふくろ', 'fukuro'),
 '小さい': ('ちいさい', 'chiisai'), '大きい': ('おおきい', 'ookii'), 'ちょっと': ('', 'chotto'), 'もっと': ('', 'motto'), 'おつり': ('', 'otsuri'), '弁当': ('べんとう', 'bentou'),
 'みっつ': ('', 'mittsu'), 'よっつ': ('', 'yottsu'), 'これ': ('', 'kore'), 'それ': ('', 'sore'), 'あれ': ('', 'are'), 'どれ': ('', 'dore'), 'この': ('', 'kono'), 'あの': ('', 'ano'), 'その': ('', 'sono'),
 '三百': ('さんびゃく', 'sanbyaku'), '六百': ('ろっぴゃく', 'roppyaku'), '八百': ('はっぴゃく', 'happyaku'), '三千': ('さんぜん', 'sanzen'), '二千': ('にせん', 'nisen'), '千': ('せん', 'sen'),
 '三千円': ('さんぜんえん', "sanzen'en"), '二千円': ('にせんえん', "nisen'en"), '四百三十円': ('よんひゃくさんじゅうえん', 'yonhyakusanjuuen'), '五百七十円': ('ごひゃくななじゅうえん', 'gohyakunanajuuen'),
 '四百七十円': ('よんひゃくななじゅうえん', 'yonhyakunanajuuen'), '千百円': ('せんひゃくえん', 'senhyakuen'), '五百円': ('ごひゃくえん', 'gohyakuen'), '二十円': ('にじゅうえん', 'nijuuen'),
 'どんな': ('', 'donna'), 'プレゼント': ('', 'purezento'), 'きれい': ('', 'kirei'), 'コーヒー': ('', 'koohii'), 'おにぎり': ('', 'onigiri'), 'パン': ('', 'pan'), 'ごはん': ('', 'gohan'),
 'ありません': ('', 'arimasen'), 'ください': ('', 'kudasai'), 'いくら': ('', 'ikura'), 'ひとつ': ('', 'hitotsu'), 'ふたつ': ('', 'futatsu'), 'です': ('', 'desu'),
})
B.LX['どこ'] = ('', 'doko')
B.FIX.clear()
B.FIX.update({'写真': 1, '音楽': 2, '映画': 3, '料理': 4, '歌': 5, '好き': 6, '上手': 7, '下手': 1, '毎週': 3, '走ります': 4, '泳ぎます': 5, '弾きます': 6, '歌います': 7, '読みます': 1, 'ギター': 2,
              '楽しい': 4, '公園': 2, '私': 5, '友だち': 5, '買います': 1, '店': 2, '買い物': 3, 'お金': 4, '財布': 5, '円': 6, '千': 7, '安い': 1, '高い': 2, '欲しい': 3, '全部': 4, '新しい': 5,
              '服': 6, '靴': 7, '色': 1, 'シャツ': 2, 'レジ': 3, '袋': 4, 'いくら': 6, 'ください': 7, 'ひとつ': 5, 'ふたつ': 6, 'みっつ': 7, '大きい': 5, '小さい': 6, 'コーヒー': 3, 'おにぎり': 1,
              '三百': 1, '六百': 2, '八百': 3, '三千': 4, '食べます': 1, '飲みます': 2, '見ます': 3, '母': 3})
