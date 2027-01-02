"""Lib Try-out 1 (Jepang JLPT N5, Sabtu 2 Jan 2027). Memperluas LX dari ja0101_lib (kosakata seluruh kelas Fase 1) dengan kata
yang hanya muncul di soal try-out. DSL kalimat sama: token dipisah spasi, dicari di LX (surface -> (kana atau '', romaji)); romaji selalu di bawah.
Opsi jawaban berbentuk kalimat/kata Jepang ditulis dengan awalan '~' (DSL) dan dirender glyph(); opsi berbentuk arti (Indonesia) ditulis polos."""
import sys, os, random, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ja1213_lib as B
from ja0101_lib import *      # noqa: F401,F403  (S, G, ex, one, hw, trs, mq, LX, FIX, COPY, ROOT, jalib, Sent8, PUNCT ...)

B.LX.update({
 # --- kata tambahan untuk soal try-out
 'きれく': ('', 'kireku'), 'く': ('', 'ku'), 'ない': ('', 'nai'), '休ん': ('やすん', 'yasun'), '大きく': ('おおきく', 'ookiku'), '待った': ('まった', 'matta'), '待つ': ('まつ', 'matsu'),
 '暑く': ('あつく', 'atsuku'), '白く': ('しろく', 'shiroku'), '行きませんか': ('いきませんか', 'ikimasenka'), '行く': ('いく', 'iku'), '狭い': ('せまい', 'semai'),
 '毎朝': ('まいあさ', 'maiasa'), '牛乳': ('ぎゅうにゅう', 'gyuunyuu'), '晩ご飯': ('ばんごはん', 'bangohan'), '京都': ('きょうと', 'kyouto'), '東京': ('とうきょう', 'toukyou'),
 '誕生日': ('たんじょうび', 'tanjoubi'), '行き': ('いき', 'iki'), '行って': ('いって', 'itte'), '曲がって': ('まがって', 'magatte'), '買って': ('かって', 'katte'), '使って': ('つかって', 'tsukatte'),
 '休んで': ('やすんで', 'yasunde'), '飲んで': ('のんで', 'nonde'), '待って': ('まって', 'matte'), '見て': ('みて', 'mite'), '食べて': ('たべて', 'tabete'), '書いて': ('かいて', 'kaite'), '座って': ('すわって', 'suwatte'),
 '暑かった': ('あつかった', 'atsukatta'), '寒かった': ('さむかった', 'samukatta'), '安く': ('やすく', 'yasuku'), '広くて': ('ひろくて', 'hirokute'), '広かった': ('ひろかった', 'hirokatta'),
 'おいしかった': ('', 'oishikatta'), '楽しかった': ('たのしかった', 'tanoshikatta'), '高かった': ('たかかった', 'takakatta'), '高く': ('たかく', 'takaku'),
 '行きました': ('いきました', 'ikimashita'), '食べました': ('たべました', 'tabemashita'), '飲みました': ('のみました', 'nomimashita'), '見ました': ('みました', 'mimashita'),
 '買いました': ('かいました', 'kaimashita'), 'しました': ('', 'shimashita'), 'します': ('', 'shimasu'), '帰ります': ('かえります', 'kaerimasu'), '払います': ('はらいます', 'haraimasu'),
 'でした': ('', 'deshita'), 'じゃ': ('', 'ja'), 'だ': ('', 'da'), 'ません': ('', 'masen'), 'でしょう': ('', 'deshou'), 'ましょう': ('', 'mashou'),
 '晴れ': ('はれ', 'hare'), '曇り': ('くもり', 'kumori'), '雪': ('ゆき', 'yuki'), '母の母': ('ははのはは', 'hahanohaha'),
 'いただきます': ('', 'itadakimasu'), 'ごちそうさまでした': ('', 'gochisousama_deshita'), 'いらっしゃいませ': ('', 'irasshaimase'), 'おじゃまします': ('', 'ojamashimasu'),
 'いってきます': ('', 'ittekimasu'), 'ただいま': ('', 'tadaima'), 'おやすみなさい': ('', 'oyasuminasai'), 'おはよう': ('', 'ohayou'), 'おはようございます': ('', 'ohayou_gozaimasu'),
 'ありがとうございます': ('', 'arigatou_gozaimasu'), 'おめでとうございます': ('', 'omedetou_gozaimasu'), 'すみません': ('', 'sumimasen'), 'どうぞ': ('', 'douzo'), 'いいえ': ('', 'iie'),
 '水': ('みず', 'mizu'), 'メニュー': ('', 'menyuu'), 'おにぎり': ('', 'onigiri'), 'りんご': ('', 'ringo'), 'エアコン': ('', 'eakon'), '月曜日': ('げつようび', 'getsuyoubi'), '金曜日': ('きんようび', 'kinyoubi'),
 '本当': ('ほんとう', 'hontou'), '思います': ('おもいます', 'omoimasu'), '先': ('さき', 'saki'), '先に': ('さきに', 'saki_ni'), 'から': ('', 'kara'), 'まで': ('', 'made'), 'へ': ('', 'e'), 'で': ('', 'de'),
 '神社': ('じんじゃ', 'jinja'), '昼': ('ひる', 'hiru'), '晩': ('ばん', 'ban'), '持って': ('もって', 'motte'), '六百五十円': ('ろっぴゃくごじゅうえん', 'roppyakugojuuen'), '六百円': ('ろっぴゃくえん', 'roppyakuen'),
 '四百円': ('よんひゃくえん', 'yonhyakuen'), '二千円': ('にせんえん', "nisen'en"), '三千円': ('さんぜんえん', "sanzen'en"), '二百円': ('にひゃくえん', 'nihyakuen'), '三百円': ('さんびゃくえん', 'sanbyakuen'),
 '三百五十円': ('さんびゃくごじゅうえん', 'sanbyakugojuuen'), '二時': ('にじ', 'niji'), '二時半': ('にじはん', 'nijihan'), '一時半': ('いちじはん', 'ichijihan'), '三時': ('さんじ', 'sanji'), '三時半': ('さんじはん', 'sanjihan'),
 '四時': ('よじ', 'yoji'), '六時': ('ろくじ', 'rokuji'), '七時': ('しちじ', 'shichiji'), '九時': ('くじ', 'kuji'), '十時': ('じゅうじ', 'juuji'), '三時十分': ('さんじじゅっぷん', 'sanji_juppun'),
 '七時半': ('しちじはん', 'shichijihan'), '九時半': ('くじはん', 'kujihan'), '今': ('いま', 'ima'), '何時': ('なんじ', 'nanji'), '映画': ('えいが', 'eiga'), '晴': ('はれ', 'hare'),
 '軽い': ('かるい', 'karui'), '重い': ('おもい', 'omoi'), '働きます': ('はたらきます', 'hatarakimasu'), '歩いて': ('あるいて', 'aruite'), '走って': ('はしって', 'hashitte'), '乗って': ('のって', 'notte'),
 '外': ('そと', 'soto'), '中': ('なか', 'naka'), '近く': ('ちかく', 'chikaku'), '部屋': ('へや', 'heya'), '一枚': ('いちまい', 'ichimai'), '二枚': ('にまい', 'nimai'), 'ふたり': ('', 'futari'),
 'しつれいします': ('', 'shitsureishimasu'), 'まだ': ('', 'mada'), 'もう': ('', 'mou'), 'たくさん': ('', 'takusan'), 'あまり': ('', 'amari'), 'よく': ('', 'yoku'), '毎日': ('まいにち', 'mainichi'),
 'それ': ('', 'sore'), 'どれ': ('', 'dore'), 'どの': ('', 'dono'), 'どんな': ('', 'donna'), 'なぜ': ('', 'naze'), 'いつ': ('', 'itsu'), 'だれ': ('', 'dare'), '何': ('なに', 'nani'),
 '一緒': ('いっしょ', 'issho'), 'いっしょ': ('', 'issho'), '聞きます': ('ききます', 'kikimasu'), '読んで': ('よんで', 'yonde'), '話します': ('はなします', 'hanashimasu'), '勉強': ('べんきょう', 'benkyou'),
 '日本語': ('にほんご', 'nihongo'), '英語': ('えいご', 'eigo'), '週末': ('しゅうまつ', 'shuumatsu'), '春': ('はる', 'haru'), '涼しい': ('すずしい', 'suzushii'), '暖かい': ('あたたかい', 'atatakai'),
 '夕ご飯': ('ゆうごはん', 'yuugohan'), '朝ご飯': ('あさごはん', 'asagohan'), '昼ご飯': ('ひるごはん', 'hirugohan'), 'ご飯': ('ごはん', 'gohan'), 'かばん': ('', 'kaban'), 'くつ': ('', 'kutsu'),
 'めがね': ('', 'megane'), '電話': ('でんわ', 'denwa'), '番号': ('ばんごう', 'bangou'), '名前': ('なまえ', 'namae'), '住所': ('じゅうしょ', 'juusho'), '字': ('じ', 'ji'),
 '空港': ('くうこう', 'kuukou'), '飛行機': ('ひこうき', 'hikouki'), '地図': ('ちず', 'chizu'), '山': ('やま', 'yama'), '川': ('かわ', 'kawa'), '海': ('うみ', 'umi'),
 '貸して': ('かして', 'kashite'), '開けて': ('あけて', 'akete'), '閉めて': ('しめて', 'shimete'), '教えて': ('おしえて', 'oshiete'), '来て': ('きて', 'kite'), '言って': ('いって', 'itte'),
 '持ちます': ('もちます', 'mochimasu'), '開けます': ('あけます', 'akemasu'), '閉めます': ('しめます', 'shimemasu'), '教えます': ('おしえます', 'oshiemasu'), '貸します': ('かします', 'kashimasu'),
 '遊びます': ('あそびます', 'asobimasu'), '泳ぎます': ('およぎます', 'oyogimasu'), '洗います': ('あらいます', 'araimasu'), '着ます': ('きます', 'kimasu'), '脱ぎます': ('ぬぎます', 'nugimasu'),
 '切ります': ('きります', 'kirimasu'), '開きます': ('あきます', 'akimasu'), '閉まります': ('しまります', 'shimarimasu'), '咲きます': ('さきます', 'sakimasu'), '散歩': ('さんぽ', 'sanpo'),
 '冷たい': ('つめたい', 'tsumetai'), '熱い': ('あつい', 'atsui'), '甘い': ('あまい', 'amai'), '辛い': ('からい', 'karai'), '強い': ('つよい', 'tsuyoi'), '弱い': ('よわい', 'yowai'),
 '早い': ('はやい', 'hayai'), '遅い': ('おそい', 'osoi'), '古い': ('ふるい', 'furui'), '若い': ('わかい', 'wakai'), '細い': ('ほそい', 'hosoi'), '太い': ('ふとい', 'futoi'),
 '静か': ('しずか', 'shizuka'), '賑やか': ('にぎやか', 'nigiyaka'), '便利': ('べんり', 'benri'), '有名': ('ゆうめい', 'yuumei'), '親切': ('しんせつ', 'shinsetsu'), '暇': ('ひま', 'hima'),
 '買い物': ('かいもの', 'kaimono'), '食事': ('しょくじ', 'shokuji'), '旅行': ('りょこう', 'ryokou'), '仕事': ('しごと', 'shigoto'), '会議': ('かいぎ', 'kaigi'),
})

random.seed(20270102)


def E(reason, dsl=None, tr=None):
    """Penjelasan satu opsi: alasan + (opsional) contoh kalimat berwarna."""
    return reason + ((' ' + ex(dsl, tr)) if dsl else '')


def O(o):
    """Opsi: '~dsl' -> glyph Jepang (romaji di bawah); selain itu teks Indonesia polos."""
    return S(o[1:]).glyph() if o.startswith('~') else o


def MQ(q, rows, tip, shuffle=True):
    """rows: [(opsi, alasan, contoh_dsl, contoh_terjemahan), ...]; baris pertama = jawaban benar."""
    opts = [O(r[0]) for r in rows]
    why = [E(r[1], r[2] if len(r) > 2 else None, r[3] if len(r) > 3 else None) for r in rows]
    return mq(q, opts, 0, why, tip, shuffle=shuffle)


def kana_of(dsl):
    """DSL kalimat -> teks kana untuk TTS (kanji diganti bacaan LX)."""
    sn = S(dsl)
    return ''.join((t['kana'] if t.get('kana') else t['sf']) for t in sn.toks if t['sf'] != '＿').replace('___', '')
