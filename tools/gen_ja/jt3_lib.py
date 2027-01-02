"""Pustaka Try-out JLPT N3 (tryout-3, Sabtu 2 Jan 2027). Kalimat ditulis sebagai teks Jepang biasa; pemotongan kata, furigana (kana), dan romaji dibuat
otomatis dengan pyopenjtalk (OpenJTalk) lalu digabung per satuan makna (kata kerja + akhiran, awalan + kata). Partikel tetap warna teks biasa.
Warna per kata: jalib8.Sent8 (berurutan per kalimat). Romaji selalu di bawah teks (aturan 7 Des 2026). Semua bacaan diperiksa lewat laporan READINGS."""
import sys, os, re, random, html, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..', 'gen_zh')); sys.path.insert(0, os.path.join(HERE, '..', 'gen_review'))
import jalib
from jalib import PUNCT
from jalib8 import Sent8
import pyopenjtalk

ROOT = '/home/claude/vocab-1'
random.seed(20270102)
jalib.PLAIN.update({'で': 'de', 'へ': 'e', 'から': 'kara', 'まで': 'made', 'と': 'to', 'や': 'ya', 'だ': 'da', 'でした': 'deshita', 'でしょう': 'deshou', 'だった': 'datta',
                    'じゃ': 'ja', 'か': 'ka', 'ね': 'ne', 'よ': 'yo', 'を': 'o', 'へ': 'e', 'は': 'wa', 'が': 'ga', 'に': 'ni', 'の': 'no', 'も': 'mo', 'です': 'desu',
                    'では': 'dewa', 'ではありません': 'dewa arimasen', 'じゃない': 'janai', 'ではない': 'dewanai', 'だろう': 'darou', 'である': 'dearu', 'とか': 'toka', 'なら': 'nara', 'ながら': 'nagara'})
PUNCT.update({'…': '...', '・': '/', '〜': '~'})
EXTRA_PUNCT = set('。、？！「」…・〜')

# ---- kana -> romaji (Hepburn, gaya kelas: ou/uu tetap ditulis, apostrof sebelum vokal/y sesudah n)
_T = {}
for _k, _r in [('ア', 'a'), ('イ', 'i'), ('ウ', 'u'), ('エ', 'e'), ('オ', 'o'), ('カ', 'ka'), ('キ', 'ki'), ('ク', 'ku'), ('ケ', 'ke'), ('コ', 'ko'), ('サ', 'sa'), ('シ', 'shi'), ('ス', 'su'), ('セ', 'se'), ('ソ', 'so'),
               ('タ', 'ta'), ('チ', 'chi'), ('ツ', 'tsu'), ('テ', 'te'), ('ト', 'to'), ('ナ', 'na'), ('ニ', 'ni'), ('ヌ', 'nu'), ('ネ', 'ne'), ('ノ', 'no'), ('ハ', 'ha'), ('ヒ', 'hi'), ('フ', 'fu'), ('ヘ', 'he'), ('ホ', 'ho'),
               ('マ', 'ma'), ('ミ', 'mi'), ('ム', 'mu'), ('メ', 'me'), ('モ', 'mo'), ('ヤ', 'ya'), ('ユ', 'yu'), ('ヨ', 'yo'), ('ラ', 'ra'), ('リ', 'ri'), ('ル', 'ru'), ('レ', 're'), ('ロ', 'ro'), ('ワ', 'wa'), ('ヲ', 'o'),
               ('ガ', 'ga'), ('ギ', 'gi'), ('グ', 'gu'), ('ゲ', 'ge'), ('ゴ', 'go'), ('ザ', 'za'), ('ジ', 'ji'), ('ズ', 'zu'), ('ゼ', 'ze'), ('ゾ', 'zo'), ('ダ', 'da'), ('ヂ', 'ji'), ('ヅ', 'zu'), ('デ', 'de'), ('ド', 'do'),
               ('バ', 'ba'), ('ビ', 'bi'), ('ブ', 'bu'), ('ベ', 'be'), ('ボ', 'bo'), ('パ', 'pa'), ('ピ', 'pi'), ('プ', 'pu'), ('ペ', 'pe'), ('ポ', 'po'), ('ヴ', 'vu')]:
    _T[_k] = _r
_Y = {'キ': 'ky', 'シ': 'sh', 'チ': 'ch', 'ニ': 'ny', 'ヒ': 'hy', 'ミ': 'my', 'リ': 'ry', 'ギ': 'gy', 'ジ': 'j', 'ヂ': 'j', 'ビ': 'by', 'ピ': 'py'}
_SM = {'ァ': 'a', 'ィ': 'i', 'ゥ': 'u', 'ェ': 'e', 'ォ': 'o'}


def hira2kata(s): return ''.join(chr(ord(c) + 0x60) if 'ぁ' <= c <= 'ゖ' else c for c in s)
def kata2hira(s): return ''.join(chr(ord(c) - 0x60) if 'ァ' <= c <= 'ヶ' else c for c in s)


def romaji(kana):
    k = hira2kata(kana)
    out = []
    i = 0
    geminate = False
    while i < len(k):
        c = k[i]
        if c == 'ッ': geminate = True; i += 1; continue
        if c == 'ー':
            if out: out.append(out[-1][-1] if out[-1][-1] in 'aiueo' else '')
            i += 1; continue
        if c == 'ン':
            nxt = k[i + 1] if i + 1 < len(k) else ''
            out.append("n'" if nxt and (nxt in 'アイウエオヤユヨ') else 'n'); i += 1; continue
        nxt = k[i + 1] if i + 1 < len(k) else ''
        if c in _Y and nxt and nxt in 'ャュョ':
            r = _Y[c] + {'ャ': 'a', 'ュ': 'u', 'ョ': 'o'}[nxt]; i += 2
        elif c in 'テデフウ' and nxt and nxt in _SM and not (c == 'ウ' and nxt == 'ゥ'):
            base = {'テ': 't', 'デ': 'd', 'フ': 'f', 'ウ': 'w'}[c]
            r = base + _SM[nxt]; i += 2
            if c == 'テ' and nxt == 'ィ': r = 'ti'
            if c == 'デ' and nxt == 'ィ': r = 'di'
        elif c in 'シジチ' and nxt and nxt in _SM:
            r = {'シ': 'sh', 'ジ': 'j', 'チ': 'ch'}[c] + _SM[nxt]; i += 2
        elif c in _T:
            r = _T[c]; i += 1
        else:
            r = c; i += 1
        if geminate:
            r = (r[0] if r[0] != 'c' else 't') + r if not r.startswith('ch') else 't' + r
            geminate = False
        out.append(r)
    return ''.join(out)


KANJI = re.compile(r'[一-鿿々]')
JPRUN = re.compile(r'[぀-ヿ一-鿿ー々]+')
READINGS = {}      # surface -> set((kana, romaji))
OVERRIDE = {}      # surface -> (kana hiragana, romaji) bila bacaan OpenJTalk perlu diperbaiki
# Perbaikan bacaan OpenJTalk (penghitung, angka, kata langka); romaji dihitung dari kana oleh romaji()
_FIXES = {'一冊': 'いっさつ', '一個分': 'いっこぶん', '一回六百円': 'いっかいろっぴゃくえん', '一回千五百円': 'いっかいせんごひゃくえん', '一回千円': 'いっかいせんえん',
          '六千三百円': 'ろくせんさんびゃくえん', '七時': 'しちじ', '四人': 'よにん', '四十分': 'よんじゅっぷん', '三分': 'さんぶん', '日本': 'にほん', '日本人': 'にほんじん',
          '晴れる': 'はれる', '預けたい': 'あずけたい', '預ける': 'あずける', '預けて': 'あずけて'}
# kanji tunggal di prosa penjelasan: bacaan On (furigana di atas kanji)
_SINGLE = {'勤': 'きん', '絡': 'らく', '延': 'えん', '期': 'き', '予': 'よ', '約': 'やく', '背': 'せ', '育': 'いく', '肯': 'こう', '沿': 'えん', '廷': 'てい', '斯': 'し',
           '経': 'けい', '験': 'けん', '径': 'けい', '景': 'けい', '検': 'けん', '業': 'ぎょう', '産': 'さん', '残': 'ざん', '満': 'まん', '費': 'ひ', 
           '選': 'せん', '起': 'き', '習': 'しゅう', '連': 'れん', '転': 'てん',
           '課': 'か', '室': 'しつ', '機': 'き', '証': 'しょう', '越': 'こ', '形': 'けい'}


def _base(n):
    return n['string'], n['read'], n['pos'], n['pos_group1'], n['ctype']


for _k, _v in {**_FIXES, **_SINGLE}.items(): OVERRIDE[_k] = (_v, romaji(_v))


def analyze(text):
    """teks Jepang (tanpa tanda baca luar kelompok) -> daftar token dict(sf, kana, ro, plain, punct)."""
    raw = pyopenjtalk.run_frontend(text)
    toks = []
    for n in raw:
        s, rd, pos, g1, ct = _base(n)
        toks.append(dict(sf=s, rd=rd, pos=pos, g1=g1, ct=ct))
    out = []
    pend_prefix = None
    for i, t in enumerate(toks):
        s, pos, g1, ct = t['sf'], t['pos'], t['g1'], t['ct']
        if s in EXTRA_PUNCT:
            out.append(dict(sf=s, punct=True)); continue
        if pos == '記号':
            raise ValueError('kata tidak dikenal OpenJTalk (pakai JK): %r dalam %r' % (s, text))
        if pos == '接頭詞':
            pend_prefix = t; continue
        if pend_prefix is not None:
            t = dict(t); t['sf'] = pend_prefix['sf'] + s; t['rd'] = pend_prefix['rd'] + t['rd']; pend_prefix = None
            s = t['sf']
        prev = out[-1] if out else None
        merge = False
        if prev and not prev.get('punct') and not prev.get('plainfix') and prev['pos'] != '助詞':
            if pos == '助動詞' and ct not in ('特殊・ダ', '特殊・デス'): merge = True
            elif pos == '動詞' and g1 == '接尾' and prev['pos'] in ('動詞', '形容詞', '助動詞'): merge = True
            elif pos == '動詞' and g1 == '非自立' and prev['pos'] in ('動詞', '形容詞', '助動詞') and not prev['sf'].endswith(('て', 'で')): merge = True
            elif pos == '助詞' and g1 == '接続助詞' and s in ('て', 'で', 'ば', 'たり', 'ちゃ') and prev['pos'] in ('動詞', '形容詞', '助動詞'): merge = True
            elif pos == '助詞' and g1 == '副助詞' and s in ('ながら',) and prev['pos'] == '動詞': merge = True
            elif pos == '形容詞' and g1 == '接尾' and prev['pos'] == '名詞': merge = True
            elif pos == '名詞' and g1 == '接尾' and s in ('さん', 'ちゃん', 'くん', '的', '性', '化', '人', '中', '者', '円', '時', '分', '間', '回', '以上', '以下', '月', '日', '年', '枚', '個', '本', '冊', '台', '階') and prev['pos'] in ('名詞',) : merge = True
            elif pos == '名詞' and g1 == '数' and prev['g1'] == '数': merge = True
            elif pos == '名詞' and g1 == '接尾' and prev['g1'] == '数': merge = True
        if merge:
            prev['sf'] += s; prev['rd'] += t['rd']
            if pos in ('助動詞', '動詞'): prev['pos'] = '動詞' if prev['pos'] == '助動詞' else prev['pos']
            prev['last'] = s
            continue
        out.append(dict(sf=s, rd=t['rd'], pos=pos, g1=g1, ct=ct, plain=False))
    # copula: だ / です (助動詞 特殊・ダ/デス) digabung berurutan jadi token polos
    res = []
    i = 0
    cop = []
    # lewati: karena gabung dilakukan di atas hanya untuk non-copula, copula tampil sebagai token sendiri; gabungkan copula + aux sesudahnya
    k = 0
    final = []
    for t in out:
        if not t.get('punct') and t['pos'] == '助動詞' and t['ct'] in ('特殊・ダ', '特殊・デス'):
            final.append(dict(sf=t['sf'], rd=t['rd'], pos='cop', g1='', ct=t['ct'], plain=True)); continue
        if not t.get('punct') and t['pos'] == '助動詞' and final and final[-1].get('pos') == 'cop':
            final[-1]['sf'] += t['sf']; final[-1]['rd'] += t['rd']; continue
        final.append(t)
    return final


def tokens(text):
    """-> daftar (sf, kana, ro, plain, punct) siap untuk DSL Sent8."""
    res = []
    for t in analyze(text):
        if t.get('punct'):
            res.append((t['sf'], None, None, True, True)); continue
        sf = t['sf']
        if sf in OVERRIDE:
            kana, ro = OVERRIDE[sf]
        else:
            kana = kata2hira(t['rd']); ro = romaji(kana)
        plain = False
        if t.get('plain') or (t['pos'] == '助詞' and sf in jalib.PLAIN):
            plain = True
            if sf in ('は', 'へ', 'を'): ro = {'は': 'wa', 'へ': 'e', 'を': 'o'}[sf]
            jalib.PLAIN.setdefault(sf, ro)
        elif t['pos'] == '助詞':
            # partikel lain dalam kata (mis. ので) diberi romaji biasa
            if sf == 'は': ro = 'wa'
        READINGS.setdefault(sf, set()).add((kana, ro))
        res.append((sf, kana, ro, plain, False))
    return res


def to_dsl(text):
    parts = []
    for sf, kana, ro, plain, punct in tokens(text):
        if punct: parts.append(sf); continue
        if plain: parts.append(sf); continue
        ro2 = ro.replace(' ', '_')
        if KANJI.search(sf): parts.append('%s|%s|%s' % (sf, kana, ro2))
        else: parts.append('%s|%s' % (sf, ro2))
    return ' '.join(parts)


_BLANK = '＿＿＿'
_PH = re.compile(r'(＿＿＿|★|\(\d\))')


def S(text):
    """teks dengan '＿＿＿' (celah), '★' (tanda susunan), atau '(1)' (nomor celah teks)."""
    parts = _PH.split(text)
    dsl_parts = []
    for ch in parts:
        if not ch: continue
        if ch == _BLANK: dsl_parts.append('___|＿')
        elif ch == '★': dsl_parts.append('___|★')
        elif _PH.fullmatch(ch): dsl_parts.append('___|%s' % ch)
        elif ch.strip(): dsl_parts.append(to_dsl(ch))
    return Sent8(' '.join(dsl_parts), fix={})


def J(text): return S(text).glyph()


def JK(surface, kana):
    """satu token dengan bacaan ditentukan sendiri (untuk pilihan ejaan salah: bunyinya sama dengan kata yang dimaksud)."""
    READINGS.setdefault(surface, set()).add((kana, romaji(kana)))
    OVERRIDE_RO[surface] = [kana, romaji(kana)]
    return Sent8('%s|%s|%s' % (surface, kana, romaji(kana)), fix={}).glyph()


OVERRIDE_RO = {}


def trs(sent, tr):
    used = set()

    def rep(m):
        key, txt = m.group(1), m.group(2)
        if not txt: return ''
        cands = [i for i, t in enumerate(sent.toks) if t['col'] and i not in used]
        for test in (lambda t: t['sf'] == key, lambda t: t['sf'].startswith(key), lambda t: key in t['sf'], lambda t: t['sf'][:1] == key[:1]):
            for i in cands:
                if test(sent.toks[i]):
                    used.add(i); return '<span class="hw w%d">%s</span>' % (sent.toks[i]['col'], txt)
        return txt
    return re.sub(r'\{([^:{}]+):([^{}]*)\}', rep, tr)


def ex(text, tr):
    s = S(text)
    return 'Contoh: %s = %s' % (s.glyph(), trs(s, tr))


def hw(text, label=None):
    """kata dengan warna: pakai di prosa penjelasan."""
    return J(text)


def shuf(opts, ans, why):
    perm = list(range(len(opts))); random.shuffle(perm)
    return [opts[i] for i in perm], perm.index(ans), [why[i] for i in perm]


def mq(q, opts, ans, why, tip, shuffle=True):
    """opts: daftar HTML; opsi pertama di daftar ditulis sebagai JAWABAN BENAR bila ans=0 (lalu diacak)."""
    assert len(opts) == len(why) and 0 <= ans < len(opts), q
    if shuffle: opts, ans, why = shuf(opts, ans, why)
    return dict(q=q, opts=opts, ans=ans, why=why, tip=tip)


def G(*texts):
    """opsi jawaban; deretan hiragana murni (pilihan cara baca, bisa bukan kata sungguhan) jadi satu token supaya tidak terpotong."""
    return [JK(t, t) if re.fullmatch(r'[ぁ-ゖー]{2,10}', t) else J(t) for t in texts]


COPY = []


def report_readings():
    """Cetak semua pasangan (surface -> kana, romaji) untuk diperiksa; tandai bacaan ganda."""
    for sf in sorted(READINGS):
        rs = READINGS[sf]
        print(('!! ' if len(rs) > 1 else '   ') + sf, ' | '.join('%s %s' % r for r in sorted(rs)))


def ro_dict_from(obj):
    """Kumpulkan semua deret Jepang di seluruh string data -> kamus [kana-untuk-furigana, romaji] untuk anotator runtime."""
    runs = set()

    def walk(o):
        if isinstance(o, str):
            for m in JPRUN.finditer(o): runs.add(m.group(0))
        elif isinstance(o, dict):
            for v in o.values(): walk(v)
        elif isinstance(o, (list, tuple)):
            for v in o: walk(v)
    walk(obj)
    d = {}
    for run in sorted(runs):
        try: toks = tokens(run)
        except ValueError: continue   # deret karangan (pengecoh JK) sudah berupa sel glyph; tidak perlu anotasi runtime
        for sf, kana, ro, plain, punct in toks:
            if punct: continue
            if sf in ('は', 'へ', 'を'): ro = {'は': 'wa', 'へ': 'e', 'を': 'o'}[sf]
            d.setdefault(sf, ['' if not KANJI.search(sf) else kana, ro])
    d.update({'っ': ['', 'tsu kecil'], 'ー': ['', 'chōonpu']})
    # kanji tunggal di prosa penjelasan (OpenJTalk tak memberi bacaan sendirian)
    for c, k in {'慣': 'かん', '約': 'やく', '沿': 'えん', '廷': 'てい', '肯': 'こう'}.items():
        d.setdefault(c, [k, romaji(k)])
    # sisa kana tunggal yang tak tersegmentasi oleh pencocokan terpanjang di runtime
    keys = sorted(d, key=len, reverse=True)
    for run in sorted(runs):
        i = 0
        while i < len(run):
            hit = next((k for k in keys if run.startswith(k, i)), None)
            if hit: i += len(hit); continue
            c = run[i]
            if '぀' <= c <= 'ヿ' and c != '・': d[c] = ['', romaji(c)]
            elif c == '・': d[c] = ['', '/']
            i += 1
    d.update({k: v for k, v in OVERRIDE_RO.items() if k not in d})
    return d
