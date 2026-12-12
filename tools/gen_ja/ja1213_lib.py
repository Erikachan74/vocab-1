"""Lib Evaluasi Minggu 13 Des 2026 (Jepang JLPT N5, review-10). DSL kalimat: token dipisah spasi; token dicari di LX
(surface -> (kana atau '', romaji)); partikel di jalib.PLAIN. Furigana atas (kanji saja), romaji SELALU di bawah (jalib8.Sent8)."""
import sys, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..', 'gen_zh')); sys.path.insert(0, os.path.join(HERE, '..', 'gen_review'))
import jalib
from jalib import PUNCT
from jalib8 import Sent8

jalib.PLAIN.update({'で': 'de', 'へ': 'e', 'から': 'kara', 'まで': 'made', 'と': 'to'})

LX = {
 # --- Vocab 15 (makan dan minum)
 'レストラン': ('', 'resutoran'), 'コンビニ': ('', 'konbini'), 'メニュー': ('', 'menyuu'), 'ごはん': ('', 'gohan'), '水': ('みず', 'mizu'), 'お茶': ('おちゃ', 'ocha'),
 'コーヒー': ('', 'koohii'), 'パン': ('', 'pan'), '卵': ('たまご', 'tamago'), '魚': ('さかな', 'sakana'), '肉': ('にく', 'niku'), 'おいしい': ('', 'oishii'),
 '食べます': ('たべます', 'tabemasu'), '飲みます': ('のみます', 'nomimasu'), 'ください': ('', 'kudasai'), 'いくら': ('', 'ikura'), 'ひとつ': ('', 'hitotsu'), 'ふたつ': ('', 'futatsu'),
 'ラーメン': ('', 'raamen'), 'カレー': ('', 'karee'), 'おにぎり': ('', 'onigiri'), 'ジュース': ('', 'juusu'), 'ケーキ': ('', 'keeki'), 'ひるごはん': ('', 'hirugohan'),
 'あさごはん': ('', 'asagohan'), 'まずい': ('', 'mazui'), 'すみません': ('', 'sumimasen'), 'おねがいします': ('', 'onegaishimasu'),
 # --- Vocab 19 (kereta dan arah)
 '電車': ('でんしゃ', 'densha'), '駅': ('えき', 'eki'), 'バス': ('', 'basu'), '切符': ('きっぷ', 'kippu'), '右': ('みぎ', 'migi'), '左': ('ひだり', 'hidari'),
 'まっすぐ': ('', 'massugu'), '道': ('みち', 'michi'), '近い': ('ちかい', 'chikai'), '遠い': ('とおい', 'tooi'), '隣': ('となり', 'tonari'), '角': ('かど', 'kado'),
 '交番': ('こうばん', 'kouban'), '乗ります': ('のります', 'norimasu'), '降ります': ('おります', 'orimasu'), '郵便局': ('ゆうびんきょく', 'yuubinkyoku'),
 '曲がります': ('まがります', 'magarimasu'), '銀行': ('ぎんこう', 'ginkou'), '電話': ('でんわ', 'denwa'),
 'どこ': ('', 'doko'), 'あそこ': ('', 'asoko'), 'ここ': ('', 'koko'), 'あります': ('', 'arimasu'), 'います': ('', 'imasu'),
 '行きます': ('いきます', 'ikimasu'), '聞きます': ('ききます', 'kikimasu'), '歩いて': ('あるいて', 'aruite'), '前': ('まえ', 'mae'), '後ろ': ('うしろ', 'ushiro'),
 '次': ('つぎ', 'tsugi'), '公園': ('こうえん', 'kouen'), '中': ('なか', 'naka'), 'カフェ': ('', 'kafe'), 'ホテル': ('', 'hoteru'),
 # --- umum
 '私': ('わたし', 'watashi'), '友だち': ('ともだち', 'tomodachi'), '土曜日': ('どようび', 'doyoubi'), '日曜日': ('にちようび', 'nichiyoubi'), '朝': ('あさ', 'asa'),
 '今日': ('きょう', 'kyou'), '家': ('いえ', 'ie'), '二人': ('ふたり', 'futari'), '何': ('なに', 'nani'), '人': ('ひと', 'hito'), '店': ('みせ', 'mise'),
 'そして': ('', 'soshite'), 'でも': ('', 'demo'), 'ええ': ('', 'ee'), 'はい': ('', 'hai'), 'いいえ': ('', 'iie'), 'とても': ('', 'totemo'), 'ありがとうございます': ('', 'arigatou gozaimasu'),
 'はじめまして': ('', 'hajimemashite'), '安い': ('やすい', 'yasui'), '高い': ('たかい', 'takai'), '好き': ('すき', 'suki'), '忙しい': ('いそがしい', 'isogashii'),
 '時': ('じ', 'ji'), '一': ('いち', 'ichi'), '二': ('に', 'ni'), '三': ('さん', 'san'), '四': ('よん', 'yon'), '五': ('ご', 'go'), '六': ('ろく', 'roku'), '七': ('なな', 'nana'), '八': ('はち', 'hachi'),
 '九': ('きゅう', 'kyuu'), '十': ('じゅう', 'juu'), '円': ('えん', 'en'),
 'あさくさ': ('', 'asakusa'), 'つ': ('', 'tsu'), 'ふ': ('', 'fu'), 'だけ': ('', 'dake'), '出します': ('だします', 'dashimasu'), '手紙': ('てがみ', 'tegami'), '母': ('はは', 'haha'),
 # harga
 '百円': ('ひゃくえん', 'hyakuen'), '二百円': ('にひゃくえん', 'nihyakuen'), '三百円': ('さんびゃくえん', 'sanbyakuen'), '五百円': ('ごひゃくえん', 'gohyakuen'),
 '七百円': ('ななひゃくえん', 'nanahyakuen'), '八百円': ('はっぴゃくえん', 'happyakuen'), '九百円': ('きゅうひゃくえん', 'kyuuhyakuen'), '千円': ('せんえん', "sen'en"),
 '百五十円': ('ひゃくごじゅうえん', 'hyakugojuuen'), '百二十円': ('ひゃくにじゅうえん', 'hyakunijuuen'), '千五百円': ('せんごひゃくえん', 'sengohyakuen'),
 '千六百円': ('せんろっぴゃくえん', 'senroppyakuen'), '千三百円': ('せんさんびゃくえん', 'sensanbyakuen'), '五十円': ('ごじゅうえん', 'gojuuen'), '百円玉': ('ひゃくえんだま', 'hyakuendama'),
 '六百円': ('ろっぴゃくえん', 'roppyakuen'), '四百円': ('よんひゃくえん', 'yonhyakuen'),
 '五分': ('ごふん', 'gofun'), '十分': ('じゅっぷん', 'juppun'), '三十分': ('さんじゅっぷん', 'sanjuppun'), '二十五分': ('にじゅうごふん', 'nijuugofun'), '九時': ('くじ', 'kuji'), '九時半': ('くじはん', 'kujihan'),
 '三時': ('さんじ', 'sanji'), '二まい': ('にまい', 'nimai'), '一まい': ('いちまい', 'ichimai'),
}
FIX = {'食べます': 1, '飲みます': 2, 'ごはん': 3, 'お茶': 4, 'コーヒー': 5, 'ラーメン': 6, 'カレー': 7, 'レストラン': 6, 'パン': 1, '卵': 2, '魚': 3, '肉': 4, 'おいしい': 5, 'ください': 7,
       '電車': 1, 'バス': 2, '駅': 3, '切符': 4, '右': 5, '左': 6, 'まっすぐ': 7, '道': 1, '近い': 2, '遠い': 3, '隣': 4, '角': 5, '交番': 6, '乗ります': 7, '降ります': 1,
       '郵便局': 2, '曲がります': 3, '銀行': 4, 'どこ': 6, 'いくら': 2, '私': 6, '友だち': 5, 'メニュー': 3, 'ひとつ': 3, 'ふたつ': 4, 'コンビニ': 4, '公園': 2, 'カフェ': 7}


MISSING = set()


def D(dsl):
    """DSL tinggi (kata dicari di LX) -> DSL jalib (surface|kana|romaji)."""
    out = []
    for t in dsl.split():
        if '|' in t or t in PUNCT or t in jalib.PLAIN or t.startswith('___'):
            out.append(t); continue
        if t in LX:
            kana, ro = LX[t]
            out.append('%s|%s|%s' % (t, kana, ro) if kana else '%s|%s' % (t, ro)); continue
        if os.environ.get('LXSCAN'):
            MISSING.add(t); out.append('%s|x' % t); continue
        raise KeyError('LX tidak punya: %r dalam %r' % (t, dsl))
    return ' '.join(out)


def S(dsl): return Sent8(D(dsl), fix=FIX)


FALLBACK = []


def trs(s, tr):
    try: return s.tr(tr)
    except KeyError as e:
        FALLBACK.append((s.dsl, str(e))); return re.sub(r'\{([^:{}]+):([^{}]+)\}', r'\2', tr)


def ex(dsl, tr):
    s = S(dsl)
    return 'Contoh: %s = %s' % (s.glyph(), trs(s, tr))


def G(*dsls): return [S(d).glyph() for d in dsls]


def one(w): return S(w).glyph()


def hw(sf, txt=None):
    c = FIX.get(sf)
    return '<span class="hw w%d">%s</span>' % (c, txt or sf) if c else (txt or sf)
