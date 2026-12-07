"""Lib Listening-16 (Jepang JLPT N5, 8 Des 2026). Kalimat DSL: token dipisah spasi.
Kana murni -> romaji otomatis (Hepburn, vokal panjang ditulis dobel: oo, uu, aa, ii, ee; 'ou' tetap 'ou').
Kanji -> harus ada di LEX (hiragana). Furigana tampil hanya di atas kanji, romaji SELALU di bawah tiap token."""
import re, json, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'gen_zh'))
from zhlib import HL_CSS, esc_attr  # noqa

NCOL = 7
PUNCT = {'。': '.', '、': ',', '？': '?', '！': '!', '「': '"', '」': '"'}
PARTICLE_RO = {'は': 'wa', 'へ': 'e', 'を': 'o'}
RO_OVR = {'こんにちは': 'konnichiwa', 'こんばんは': 'konbanwa', 'ありがとうございます': 'arigatou gozaimasu', 'おはようございます': 'ohayou gozaimasu', 'もしもし': 'moshimoshi', 'わかりました': 'wakarimashita', 'いらっしゃいませ': 'irasshaimase', 'おねがいします': 'onegaishimasu', 'よろしくおねがいします': 'yoroshiku onegaishimasu', 'すみません': 'sumimasen', 'いただきます': 'itadakimasu', 'ください': 'kudasai'}
PLAIN = {'は', 'が', 'を', 'に', 'で', 'へ', 'と', 'も', 'の', 'か', 'ね', 'よ', 'から', 'まで', 'です', 'ですか', 'でした', 'じゃ', 'しか', 'だけ'}
LEX = {}   # surface(kanji) -> hiragana
FIX = {}

_H = {}
_base = 'あいうえお かきくけこ さしすせそ たちつてと なにぬねの はひふへほ まみむめも や ゆ よ らりるれろ わ を ん'
def _mk():
    rows = [('a i u e o', 'あいうえお'), ('ka ki ku ke ko', 'かきくけこ'), ('sa shi su se so', 'さしすせそ'), ('ta chi tsu te to', 'たちつてと'),
            ('na ni nu ne no', 'なにぬねの'), ('ha hi fu he ho', 'はひふへほ'), ('ma mi mu me mo', 'まみむめも'), ('ra ri ru re ro', 'らりるれろ'),
            ('ga gi gu ge go', 'がぎぐげご'), ('za ji zu ze zo', 'ざじずぜぞ'), ('da ji zu de do', 'だぢづでど'), ('ba bi bu be bo', 'ばびぶべぼ'), ('pa pi pu pe po', 'ぱぴぷぺぽ')]
    for r, k in rows:
        for a, b in zip(r.split(), k): _H[b] = a
    _H.update({'や': 'ya', 'ゆ': 'yu', 'よ': 'yo', 'わ': 'wa', 'を': 'o', 'ん': 'n', 'ゔ': 'vu'})
_mk()
_SM = {'ゃ': 'ya', 'ゅ': 'yu', 'ょ': 'yo'}
_KC = {'ティ': 'ti', 'ディ': 'di', 'ファ': 'fa', 'フィ': 'fi', 'フェ': 'fe', 'フォ': 'fo', 'シェ': 'she', 'ジェ': 'je', 'チェ': 'che', 'ウィ': 'wi', 'ウェ': 'we', 'ウォ': 'wo'}

def kata2hira(s): return ''.join(chr(ord(c) - 0x60) if '゠' <= c <= 'ヿ' and c not in 'ー・' else c for c in s)

def romaji(s):
    for k, v in _KC.items(): s = s.replace(k, '\0' + v + '\0')
    parts = s.split('\0'); out = ''
    for i, p in enumerate(parts):
        if i % 2 == 1: out += p; continue
        p = kata2hira(p); j = 0; geminate = False
        while j < len(p):
            c = p[j]
            if c == 'っ': geminate = True; j += 1; continue
            if c == 'ー': out += out[-1] if out and out[-1] in 'aiueo' else ''; j += 1; continue
            if j + 1 < len(p) and p[j + 1] in _SM and c in _H:
                b = _H[c]; sm = _SM[p[j + 1]]
                r = {'shi': 'sh', 'chi': 'ch', 'ji': 'j'}.get(b, b[:-1] + 'y') if b in ('shi', 'chi', 'ji') else b[:-1] + sm[:-1]
                if b in ('shi', 'chi', 'ji'): r = {'shi': 'sh', 'chi': 'ch', 'ji': 'j'}[b]
                r += sm[1:] if b in ('shi', 'chi', 'ji') else sm[-1]
                if b not in ('shi', 'chi', 'ji'): r = b[:-1] + sm
                j += 2
            elif c in _H: r = _H[c]; j += 1
            else: r = c; j += 1
            if geminate and r: r = (r[0] if r[0] != 'c' else 't') + r if r.startswith('ch') is False else 't' + r; geminate = False
            out += r
    return out

def has_kanji(s): return any('一' <= c <= '鿿' for c in s)

class Sent:
    def __init__(self, dsl, fix=None):
        self.dsl = dsl; toks = []
        for t in dsl.split():
            if t in PUNCT: toks.append(dict(sf=t, kana=None, ro=PUNCT[t], punct=True, plain=True, col=None)); continue
            if '|' in t: sf, kana = t.split('|', 1)
            else: sf, kana = t, None
            if sf.startswith('〜') and len(sf) > 1:
                toks.append(dict(sf=sf, kana=None, ro='-' + romaji(sf[1:]), punct=False, plain=False, col=None)); continue
            if has_kanji(sf):
                kana = kana or LEX.get(sf)
                if not kana: raise KeyError('LEX tidak punya: %s dalam %s' % (sf, dsl))
                ro = romaji(kana)
            else:
                ro = RO_OVR.get(sf) or PARTICLE_RO.get(sf) or romaji(sf); kana = None
            toks.append(dict(sf=sf, kana=kana, ro=ro, punct=False, plain=(sf in PLAIN), col=None))
        fx = dict(FIX); fx.update(fix or {})
        used = {fx[t['sf']] for t in toks if not t['plain'] and t['sf'] in fx}
        free = [c for c in range(1, NCOL + 1) if c not in used] or list(range(1, NCOL + 1))
        k = 0
        for t in toks:
            if t['plain']: continue
            if t['sf'] in fx: t['col'] = fx[t['sf']]
            else: t['col'] = free[k % len(free)]; k += 1
        self.toks = toks

    @property
    def jp(self): return ''.join(t['sf'] for t in self.toks)

    @property
    def ro(self):
        out = []
        for t in self.toks:
            if t['punct']:
                if out: out[-1] += t['ro']
            else: out.append(t['ro'])
        s = ' '.join(out); return s[:1].upper() + s[1:]

    def glyph(self):
        h = []
        P = '<span class="c"><span class="f">&nbsp;</span><span class="h">%s</span><span class="p"><span class="pr">&nbsp;</span></span></span>'
        for t in self.toks:
            if t['punct']:
                cell = P % t['sf']
                if h: h[-1] = h[-1][:-len('</span>')] + cell + '</span>'
                else: h.append('<span class="g">' + cell + '</span>')
                continue
            cls = 'g' + (' w%d' % t['col'] if t['col'] else '')
            h.append('<span class="%s"><span class="c"><span class="f">%s</span><span class="h">%s</span><span class="p"><span class="pr">%s</span></span></span></span>' % (cls, t['kana'] or '&nbsp;', t['sf'], t['ro']))
        return ''.join(h)

GLOSS = {}  # surface -> [kata Indonesia]

def auto_tr(sent, text):
    spans = []
    for t in sent.toks:
        if t['punct'] or not t['col'] or t['sf'] not in GLOSS: continue
        for cand in GLOSS[t['sf']]:
            hit = None
            for m in re.finditer(r'(?<![A-Za-z])' + re.escape(cand) + r'(?![A-Za-z])', text, re.I):
                if all(m.end() <= a or m.start() >= b for a, b, _ in spans): hit = m; break
            if hit: spans.append((hit.start(), hit.end(), t['col'])); break
    spans.sort(); out, pos = '', 0
    for a, b, c in spans:
        out += text[pos:a] + '<span class="hw w%d">%s</span>' % (c, text[a:b]); pos = b
    return out + text[pos:]

def rich(text):
    keys = sorted(FIX, key=len, reverse=True)
    if not keys: return text
    pat = re.compile('|'.join(re.escape(k) for k in keys))
    return pat.sub(lambda m: '<span class="hw w%d">%s</span>' % (FIX[m.group(0)], m.group(0)), text)


# ---------- segmentasi teks Jepang inline (untuk alasan/tip: tiap potongan Jepang diberi bacaan) ----------
JR = '぀-ヿ一-鿿ー〜'
_dict_cache = None
def _vocab():
    global _dict_cache
    if _dict_cache is None:
        ks = set(LEX) | set(GLOSS) | set(FIX) | set(PLAIN) | set(RO_OVR)
        _dict_cache = sorted((k for k in ks if k), key=len, reverse=True)
    return _dict_cache

def segment(tok):
    """Pecah satu token Jepang tanpa spasi (mis. 駅の前) menjadi token DSL lewat pencocokan terpanjang."""
    out = []; i = 0; V = _vocab()
    while i < len(tok):
        for k in V:
            if tok.startswith(k, i): out.append(k); i += len(k); break
        else:
            j = i
            while j < len(tok) and not has_kanji(tok[j]) and not any(tok.startswith(k, j) for k in V if len(k) > 1): j += 1
            if j == i: j = i + 1
            run = tok[i:j]
            out.append(run); i = j
    return out

def run_to_dsl(run):
    res = []
    for t in run.split():
        res += segment(t)
    return ' '.join(res)

JRUN = re.compile('[' + JR + ']+(?:[ ]+[' + JR + ']+)*')

def inl(text, html=True):
    """Ganti tiap potongan Jepang pada teks Indonesia: HTML = glyph bertumpuk (furigana, kanji, romaji); plain = 'jp (romaji)'."""
    text = text.replace('{', '').replace('}', '')
    def rep(m):
        sn = Sent(run_to_dsl(m.group(0)))
        if html: return '<span class="inl">' + sn.glyph() + '</span>'
        return sn.jp + ' (' + sn.ro.lower() + ')'
    return JRUN.sub(rep, text)
