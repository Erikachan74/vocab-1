"""Lib Try-out JLPT N4 (tryout-2, Sabtu 2 Jan 2027). Mandiri: leksikon otomatis lewat pyopenjtalk (bacaan per token) + OV (koreksi manual).
DSL kalimat: token dipisah spasi; partikel (jalib.PLAIN) warna polos; 'surface|kana|romaji' untuk paksa bacaan. Romaji kana-literal (ou, uu, oo) seperti kelas lama.
Tiap token yang dipakai dicatat di REG (surface -> [kana-bila-berkanji, romaji]) untuk kamus anotator (D.ro)."""
import sys, os, re, random, csv, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..', 'gen_zh')); sys.path.insert(0, os.path.join(HERE, '..', 'gen_review'))
import jalib
from jalib import PUNCT
from jalib8 import Sent8
import pyopenjtalk

ROOT = '/home/claude/vocab-1'
jalib.PLAIN.update({'で': 'de', 'へ': 'e', 'から': 'kara', 'まで': 'made', 'や': 'ya', 'など': 'nado', 'だけ': 'dake', 'しか': 'shika', 'ので': 'node', 'のに': 'noni',
                    'でした': 'deshita', 'じゃ': 'ja', 'けど': 'kedo', 'でも': 'demo_', 'ですが': 'desuga', 'が': 'ga'})
jalib.PLAIN.pop('でも', None)

# ---------- romaji kana-literal
_R = {}
for _r, _k in [('a i u e o', 'あいうえお'), ('ka ki ku ke ko', 'かきくけこ'), ('sa shi su se so', 'さしすせそ'), ('ta chi tsu te to', 'たちつてと'), ('na ni nu ne no', 'なにぬねの'),
               ('ha hi fu he ho', 'はひふへほ'), ('ma mi mu me mo', 'まみむめも'), ('ra ri ru re ro', 'らりるれろ'), ('ga gi gu ge go', 'がぎぐげご'), ('za ji zu ze zo', 'ざじずぜぞ'),
               ('da ji zu de do', 'だぢづでど'), ('ba bi bu be bo', 'ばびぶべぼ'), ('pa pi pu pe po', 'ぱぴぷぺぽ')]:
    for a, b in zip(_r.split(), _k): _R[b] = a
_R.update({'や': 'ya', 'ゆ': 'yu', 'よ': 'yo', 'わ': 'wa', 'を': 'o', 'ん': 'n', 'ゔ': 'vu', 'ぁ': 'a', 'ぃ': 'i', 'ぅ': 'u', 'ぇ': 'e', 'ぉ': 'o'})
_SM = {'ゃ': 'ya', 'ゅ': 'yu', 'ょ': 'yo'}
_KC = {'ティ': 'ti', 'ディ': 'di', 'ファ': 'fa', 'フィ': 'fi', 'フェ': 'fe', 'フォ': 'fo', 'シェ': 'she', 'ジェ': 'je', 'チェ': 'che', 'ウィ': 'wi', 'ウェ': 'we', 'ウォ': 'wo', 'ヴァ': 'va'}


def kata2hira(s): return ''.join(chr(ord(c) - 0x60) if '゠' <= c <= 'ヿ' and c not in 'ー・' else c for c in s)


def romaji(s):
    for k, v in _KC.items(): s = s.replace(k, '\0' + v + '\0')
    parts = s.split('\0'); out = ''
    for i, p in enumerate(parts):
        if i % 2 == 1: out += p; continue
        p = kata2hira(p); j = 0; gem = False
        while j < len(p):
            c = p[j]
            if c == 'っ': gem = True; j += 1; continue
            if c == 'ー':
                out += out[-1] if out and out[-1] in 'aiueo' else ''; j += 1; continue
            if c == 'ん':
                nxt = p[j + 1] if j + 1 < len(p) else ''
                r = "n'" if (nxt and (nxt in 'あいうえおやゆよ')) else 'n'
                out += r; j += 1; continue
            if j + 1 < len(p) and p[j + 1] in _SM and c in _R:
                b = _R[c]
                if b in ('shi', 'chi', 'ji'): r = {'shi': 'sh', 'chi': 'ch', 'ji': 'j'}[b] + _SM[p[j + 1]][1:]
                else: r = b[:-1] + _SM[p[j + 1]]
                j += 2
            elif c in _R: r = _R[c]; j += 1
            else: r = c; j += 1
            if gem and r:
                r = ('t' + r) if r.startswith('ch') else (r[0] + r); gem = False
            out += r
    return out


KANJI = re.compile(r'[一-鿿々]')
KANA_ONLY = re.compile(r'^[぀-ヿー]+$')

# ---------- koreksi bacaan manual (surface -> (kana, romaji kana-literal atau None))
OV = {
    '日本人': 'にほんじん', '日本': 'にほん', '日本語': 'にほんご', '何': 'なに', '何時': 'なんじ', '一人': 'ひとり', '二人': 'ふたり', '三人': 'さんにん', '今日': 'きょう', '昨日': 'きのう',
    '明日': 'あした', '大人': 'おとな', '今朝': 'けさ', '今年': 'ことし', '去年': 'きょねん', '来年': 'らいねん', '毎朝': 'まいあさ', '毎晩': 'まいばん', '毎日': 'まいにち', '上手': 'じょうず', '下手': 'へた',
    '外国': 'がいこく', '外国人': 'がいこくじん', '方': 'かた', '所': 'ところ', '間': 'あいだ', '私': 'わたし', '僕': 'ぼく', '家': 'いえ', '手紙': 'てがみ', '部屋': 'へや', '風邪': 'かぜ',
    '一日': 'ついたち', '二日': 'ふつか', '三日': 'みっか', '四日': 'よっか', '五日': 'いつか', '八日': 'ようか', '十日': 'とおか', '二十日': 'はつか', '七日': 'なのか', '六日': 'むいか', '九日': 'ここのか',
    '一つ': 'ひとつ', '二つ': 'ふたつ', '三つ': 'みっつ', '四つ': 'よっつ', '五つ': 'いつつ', '大丈夫': 'だいじょうぶ', '今': 'いま', '男': 'おとこ', '女': 'おんな', '明るい': 'あかるい',
    '歩いて': 'あるいて', '帰り': 'かえり', '降りる': 'おりる', '下りる': 'おりる', '生まれ': 'うまれ', '上': 'うえ', '下': 'した', '中': 'なか', '外': 'そと', '前': 'まえ', '後': 'あと', '後ろ': 'うしろ',
    '土産': 'みやげ', 'お土産': 'おみやげ', '父': 'ちち', '母': 'はは', '兄': 'あに', '姉': 'あね', '弟': 'おとうと', '妹': 'いもうと', '夕方': 'ゆうがた', '夕飯': 'ゆうはん', '朝ご飯': 'あさごはん',
    '昼ご飯': 'ひるごはん', '晩ご飯': 'ばんごはん', '牛乳': 'ぎゅうにゅう', '一番': 'いちばん', '二番': 'にばん', '三番': 'さんばん', '四番': 'よんばん', '本当': 'ほんとう', '本当に': 'ほんとうに',
    '風': 'かぜ', '雨': 'あめ', '言う': 'いう', '行く': 'いく', '行って': 'いって', '行った': 'いった', '行き': 'いき', '行きます': 'いきます', '来': 'き', '来る': 'くる', '来て': 'きて', '生': 'なま',
    '朝': 'あさ', '昼': 'ひる', '夜': 'よる', '晩': 'ばん', '食べ物': 'たべもの', '飲み物': 'のみもの', '買い物': 'かいもの', '乗り物': 'のりもの', '夏休み': 'なつやすみ', '冬休み': 'ふゆやすみ',
    '病気': 'びょうき', '病院': 'びょういん', '薬': 'くすり', '熱': 'ねつ', '頭': 'あたま', '体': 'からだ', '歯': 'は', '目': 'め', '耳': 'みみ', '口': 'くち', '足': 'あし', '手': 'て', '声': 'こえ',
    '大きい': 'おおきい', '小さい': 'ちいさい', '新しい': 'あたらしい', '古い': 'ふるい', '多い': 'おおい', '少ない': 'すくない', '少し': 'すこし', '安い': 'やすい', '高い': 'たかい',
    '寒い': 'さむい', '暑い': 'あつい', '熱い': 'あつい', '暖かい': 'あたたかい', '涼しい': 'すずしい', '遠い': 'とおい', '近い': 'ちかい', '重い': 'おもい', '軽い': 'かるい', '強い': 'つよい', '弱い': 'よわい',
    '忙しい': 'いそがしい', '楽しい': 'たのしい', '悲しい': 'かなしい', '嬉しい': 'うれしい', '眠い': 'ねむい', '若い': 'わかい', '早い': 'はやい', '速い': 'はやい', '遅い': 'おそい', '易しい': 'やさしい', '難しい': 'むずかしい',
    '食堂': 'しょくどう', '台所': 'だいどころ', '図書館': 'としょかん', '映画館': 'えいがかん', '美術館': 'びじゅつかん', '動物園': 'どうぶつえん', '空港': 'くうこう', '飛行機': 'ひこうき', '自転車': 'じてんしゃ',
    '自動車': 'じどうしゃ', '地下鉄': 'ちかてつ', '郵便局': 'ゆうびんきょく', '交番': 'こうばん', '牛肉': 'ぎゅうにく', '野菜': 'やさい', '果物': 'くだもの', '卵': 'たまご', '肉': 'にく', '魚': 'さかな',
    '会議': 'かいぎ', '会社': 'かいしゃ', '会う': 'あう', '仕事': 'しごと', '宿題': 'しゅくだい', '試験': 'しけん', '質問': 'しつもん', '旅行': 'りょこう', '運動': 'うんどう', '散歩': 'さんぽ', '料理': 'りょうり',
    '掃除': 'そうじ', '洗濯': 'せんたく', '予約': 'よやく', '予定': 'よてい', '準備': 'じゅんび', '連絡': 'れんらく', '相談': 'そうだん', '説明': 'せつめい', '紹介': 'しょうかい', '案内': 'あんない', '心配': 'しんぱい',
    '安心': 'あんしん', '注意': 'ちゅうい', '禁煙': 'きんえん', '駐車': 'ちゅうしゃ', '無料': 'むりょう', '割引': 'わりびき', '特別': 'とくべつ', '有名': 'ゆうめい', '便利': 'べんり', '不便': 'ふべん', '親切': 'しんせつ',
    '大切': 'たいせつ', '必要': 'ひつよう', '簡単': 'かんたん', '丈夫': 'じょうぶ', '残念': 'ざんねん', '危ない': 'あぶない', '独り': 'ひとり', '帰る': 'かえる', '帰って': 'かえって', '休み': 'やすみ',
    '場所': 'ばしょ', '近く': 'ちかく', '隣': 'となり', '横': 'よこ', '自分': 'じぶん', '皆': 'みんな', '皆さん': 'みなさん', '生徒': 'せいと', '学生': 'がくせい', '先生': 'せんせい', '医者': 'いしゃ',
    '店員': 'てんいん', '客': 'きゃく', '社長': 'しゃちょう', '課長': 'かちょう', '女の人': 'おんなのひと', '男の人': 'おとこのひと', '男の子': 'おとこのこ', '女の子': 'おんなのこ', '部長': 'ぶちょう',
    '何人': 'なんにん', '何回': 'なんかい', '何日': 'なんにち', '何枚': 'なんまい', '何分': 'なんぷん', '半': 'はん', '時半': 'じはん', '円': 'えん', '千円': 'せんえん', '万円': 'まんえん',
    '二百円': 'にひゃくえん', '三百円': 'さんびゃくえん', '六百円': 'ろっぴゃくえん', '八百円': 'はっぴゃくえん', '千五百円': 'せんごひゃくえん', '二千円': 'にせんえん', '三千円': 'さんぜんえん', '八千円': 'はっせんえん',
    '一万円': 'いちまんえん', '二万円': 'にまんえん', '三十分': 'さんじゅっぷん', '十分': 'じゅっぷん', '五分': 'ごふん', '一時間': 'いちじかん', '二時間': 'にじかん', '三時間': 'さんじかん',
    '一年': 'いちねん', '三年': 'さんねん', '一月': 'いちがつ', '三月': 'さんがつ', '四月': 'しがつ', '七月': 'しちがつ', '九月': 'くがつ', '十二月': 'じゅうにがつ', '一階': 'いっかい', '三階': 'さんがい',
    '二階': 'にかい', '一回': 'いっかい', '二回': 'にかい', '三回': 'さんかい', '一冊': 'いっさつ', '二冊': 'にさつ', '三冊': 'さんさつ', '一枚': 'いちまい', '二枚': 'にまい', '三枚': 'さんまい',
    '一本': 'いっぽん', '二本': 'にほん', '三本': 'さんぼん', '一杯': 'いっぱい', '二杯': 'にはい', '三杯': 'さんばい', '一個': 'いっこ', '二個': 'にこ', '三個': 'さんこ', '一台': 'いちだい', '二台': 'にだい',
    '一週間': 'いっしゅうかん', '二週間': 'にしゅうかん', '週末': 'しゅうまつ', '毎週': 'まいしゅう', '来週': 'らいしゅう', '先週': 'せんしゅう', '今週': 'こんしゅう', '来月': 'らいげつ', '先月': 'せんげつ', '今月': 'こんげつ',
    '今晩': 'こんばん', '今夜': 'こんや', '昨夜': 'ゆうべ', '午前': 'ごぜん', '午後': 'ごご', '日曜日': 'にちようび', '土曜日': 'どようび', '月曜日': 'げつようび', '火曜日': 'かようび', '水曜日': 'すいようび',
    '木曜日': 'もくようび', '金曜日': 'きんようび', '駅': 'えき', '切符': 'きっぷ', '財布': 'さいふ', '傘': 'かさ', '机': 'つくえ', '窓': 'まど', '冷蔵庫': 'れいぞうこ', '電気': 'でんき', '電話': 'でんわ',
    '電車': 'でんしゃ', '写真': 'しゃしん', '映画': 'えいが', '音楽': 'おんがく', '歌': 'うた', '公園': 'こうえん', '銀行': 'ぎんこう', '図書': 'としょ', '辞書': 'じしょ', '新聞': 'しんぶん', '雑誌': 'ざっし',
    '荷物': 'にもつ', '鞄': 'かばん', '眼鏡': 'めがね', '靴': 'くつ', '服': 'ふく', '帽子': 'ぼうし', '紙': 'かみ', '鍵': 'かぎ', '花': 'はな', '海': 'うみ', '山': 'やま', '川': 'かわ', '空': 'そら',
    '天気': 'てんき', '天気予報': 'てんきよほう', '台風': 'たいふう', '地震': 'じしん', '雪': 'ゆき', '春': 'はる', '夏': 'なつ', '秋': 'あき', '冬': 'ふゆ', '太陽': 'たいよう', '星': 'ほし', '町': 'まち',
    '国': 'くに', '道': 'みち', '橋': 'はし', '角': 'かど', '信号': 'しんごう', '工事': 'こうじ', '事故': 'じこ', '火事': 'かじ', '問題': 'もんだい', '答え': 'こたえ', '意味': 'いみ', '言葉': 'ことば',
    '会話': 'かいわ', '文': 'ぶん', '字': 'じ', '漢字': 'かんじ', '英語': 'えいご', '国語': 'こくご', '留学': 'りゅうがく', '留学生': 'りゅうがくせい', '大学': 'だいがく', '大学生': 'だいがくせい', '学校': 'がっこう',
    '教室': 'きょうしつ', '授業': 'じゅぎょう', '教える': 'おしえる', '習う': 'ならう', '勉強': 'べんきょう', '練習': 'れんしゅう', '覚える': 'おぼえる', '忘れる': 'わすれる', '考える': 'かんがえる',
    '思う': 'おもう', '知る': 'しる', '知って': 'しって', '使う': 'つかう', '使って': 'つかって', '作る': 'つくる', '作って': 'つくって', '持つ': 'もつ', '持って': 'もって', '持ち': 'もち', '待つ': 'まつ',
    '待って': 'まって', '取る': 'とる', '撮る': 'とる', '止まる': 'とまる', '止める': 'とめる', '開ける': 'あける', '閉める': 'しめる', '開く': 'あく', '閉まる': 'しまる', '付ける': 'つける', '消す': 'けす',
    '出す': 'だす', '出る': 'でる', '出かける': 'でかける', '入る': 'はいる', '入れる': 'いれる', '走る': 'はしる', '泳ぐ': 'およぐ', '歩く': 'あるく', '乗る': 'のる', '降りる': 'おりる', '着く': 'つく',
    '着る': 'きる', '脱ぐ': 'ぬぐ', '洗う': 'あらう', '見る': 'みる', '見て': 'みて', '見せる': 'みせる', '聞く': 'きく', '聞こえる': 'きこえる', '話す': 'はなす', '読む': 'よむ', '書く': 'かく',
    '買う': 'かう', '売る': 'うる', '貸す': 'かす', '借りる': 'かりる', '返す': 'かえす', '送る': 'おくる', '届く': 'とどく', '払う': 'はらう', '払って': 'はらって', '頼む': 'たのむ', '呼ぶ': 'よぶ',
    '遊ぶ': 'あそぶ', '働く': 'はたらく', '住む': 'すむ', '生まれる': 'うまれる', '死ぬ': 'しぬ', '立つ': 'たつ', '座る': 'すわる', '寝る': 'ねる', '起きる': 'おきる', '起こす': 'おこす', '忘れ物': 'わすれもの',
    '急ぐ': 'いそぐ', '急いで': 'いそいで', '運ぶ': 'はこぶ', '運転': 'うんてん', '壊れる': 'こわれる', '直す': 'なおす', '治る': 'なおる', '変わる': 'かわる', '増える': 'ふえる', '減る': 'へる',
    '遅れる': 'おくれる', '間に合う': 'まにあう', '集まる': 'あつまる', '決める': 'きめる', '決まる': 'きまる', '続ける': 'つづける', '始める': 'はじめる', '始まる': 'はじまる', '終わる': 'おわる',
    '鳴る': 'なる', '降る': 'ふる', '吹く': 'ふく', '咲く': 'さく', '育てる': 'そだてる', '食べる': 'たべる', '飲む': 'のむ', '食事': 'しょくじ', '病院へ': 'びょういんへ',
    '一時': 'いちじ', '二時': 'にじ', '三時': 'さんじ', '四時': 'よじ', '五時': 'ごじ', '六時': 'ろくじ', '七時': 'しちじ', '八時': 'はちじ', '九時': 'くじ', '十時': 'じゅうじ', '十一時': 'じゅういちじ', '十二時': 'じゅうにじ',
    '開きます': 'あきます', '開く': 'あく', '開けます': 'あけます', '開いて': 'あいて', '開けて': 'あけて', '開け': 'あけ', '閉まります': 'しまります', '閉めます': 'しめます', '二十': 'にじゅう', '三十': 'さんじゅう', '二十人': 'にじゅうにん',
}
# bacaan per-kana + romaji khusus yang tidak bisa diturunkan dari kana (surface -> romaji)
ROOV = {'こんにちは': 'konnichiwa', 'こんばんは': 'konbanwa', 'では': 'dewa', 'ありがとうございます': 'arigatou gozaimasu', 'おはようございます': 'ohayou gozaimasu', 'もしもし': 'moshimoshi'}

REG = {}     # surface -> [kana_furigana, romaji]
AUTO = {}    # surface -> kana (bacaan otomatis, untuk diaudit)
_fe_cache = {}


def _read(tok):
    if tok in OV: return OV[tok]
    if tok in _fe_cache: return _fe_cache[tok]
    fr = pyopenjtalk.run_frontend(tok)
    k = ''.join(x['read'] for x in fr)
    r = kata2hira(k)
    _fe_cache[tok] = r; AUTO[tok] = r
    return r


def resolve(t):
    """token polos -> (kana_furigana ('' bila tanpa kanji), romaji)."""
    if t in REG: return REG[t]
    if t in ROOV: v = ['', ROOV[t]]
    elif KANA_ONLY.match(t): v = ['', romaji(t)]
    elif KANJI.search(t):
        kana = _read(t)
        v = [kana, romaji(kana)]
    else: v = ['', t]
    REG[t] = v
    return v


def D(dsl):
    out = []
    for t in dsl.split():
        if '|' in t or t in PUNCT or t in jalib.PLAIN or t.startswith('___'):
            out.append(t)
            if '|' in t:
                p = t.split('|'); REG[p[0]] = [p[1] if len(p) == 3 else '', p[-1].replace('_', ' ')]
            continue
        kana, ro = resolve(t)
        out.append('%s|%s|%s' % (t, kana, ro) if kana else '%s|%s' % (t, ro))
    return ' '.join(out)


# ---------- warna tetap per kata (stabil di seluruh halaman)
def _col(sf): return 1 + (sum(ord(c) * (i + 3) for i, c in enumerate(sf)) % 7)


PLAINSET = set(jalib.PLAIN)


def S(dsl):
    toks = D(dsl).split()
    used, local = set(), {}
    for t in toks:
        sf = t.split('|')[0]
        if sf in PUNCT or sf in PLAINSET or sf.startswith('___'): continue
        c = _col(sf)
        if c not in used and sf not in local:
            local[sf] = c; used.add(c)
    return Sent8(' '.join(toks), fix=local)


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


def hw(sf, txt=None): return '<span class="hw w%d">%s</span>' % (_col(sf), txt or sf)


def kanaof(dsl):
    """DSL -> teks kana utuh (untuk TTS dan cek)."""
    s = S(dsl)
    return ''.join(t['sf'] if t['punct'] else (t['kana'] or t['sf']) for t in s.toks)


def raw(sf):
    """sel glyph tanpa furigana/romaji (opsi soal penulisan kanji: bacaan sengaja tidak ditampilkan)."""
    return '<span class="g"><span class="c"><span class="fg">&nbsp;</span><span class="h">%s</span><span class="p"><span class="pr">&nbsp;</span></span></span></span>' % sf


def hide(sf):
    """Sel glyph tanpa furigana/romaji (untuk soal membaca kanji): kata yang ditanya digarisbawahi."""
    return '<span class="g"><span class="c"><span class="fg">&nbsp;</span><span class="h"><u>%s</u></span><span class="p"><span class="pr">&nbsp;</span></span></span></span>' % sf


def gs(dsl, target=None):
    """Glyph kalimat; bila target diberikan, token target dirender tersembunyi-bacaannya (<u>)."""
    s = S(dsl); h = []
    for t in s.toks:
        if t['punct']:
            cell = '<span class="c"><span class="fg">&nbsp;</span><span class="h">%s</span><span class="p"><span class="pr">&nbsp;</span></span></span>' % t['sf']
            if h: h[-1] = h[-1][:-len('</span>')] + cell + '</span>'
            else: h.append('<span class="g">' + cell + '</span>')
            continue
        if target and t['sf'] == target: h.append(hide(t['sf'])); continue
        cls = 'g' + (' w%d' % t['col'] if t['col'] else '')
        fg = t['kana'] if (t['kana'] and KANJI.search(t['sf'])) else '&nbsp;'
        h.append('<span class="%s"><span class="c"><span class="fg">%s</span><span class="h">%s</span><span class="p"><span class="pr">%s</span></span></span></span>' % (cls, fg, t['sf'], t['ro']))
    return ''.join(h)


def shuf(opts, ans, why):
    perm = list(range(len(opts))); random.shuffle(perm)
    return [opts[i] for i in perm], perm.index(ans), [why[i] for i in perm]


def mq(q, opts, ans, why, tip, shuffle=True):
    if shuffle: opts, ans, why = shuf(opts, ans, why)
    return dict(q=q, opts=opts, ans=ans, why=why, tip=tip)


random.seed(20270102)
COPY = []


# ---------- batas kosakata/kanji (Tanos)
def _col1(path):
    return [r[0] for r in list(csv.reader(open(path, encoding='utf-8')))[1:] if r]


KJ = set(''.join(_col1('/tmp/tanos/data/kanji/parsedData/n5_kanji.csv') + _col1('/tmp/tanos/data/kanji/parsedData/n4_kanji.csv')))
TV = set(_col1('/tmp/tanos/data/vocab/parsedData/n4_vocab_cleaned.csv') + _col1('/tmp/tanos/data/vocab/parsedData/n5_vocab_cleaned.csv'))
