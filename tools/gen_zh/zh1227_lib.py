"""Pustaka bersama Evaluasi Minggu 27 Des 2026 (review-17, Mandarin HSK 1): leksikon gabungan minggu 21-25 Des + pembantu soal."""
import sys, os, random, re, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'gen_review'))
import zhlib
from zhlib import *
import zh1221_v_s, zh1221_gw_s, zh1222_v_s, zh1222_gw_s, zh1223_v_s, zh1223_gw_s, zh1224_v_s, zh1224_gw_s, zh1225_v_s, zh1225_gw_s  # LEX minggu ini
import zh1221_l_lex, zh1222_l_lex, zh1223_l_lex, zh1224_l_lex, zh1225_l_lex
from zh1209_s import disp

zhlib.FIX.clear()
zhlib.LEX.update({'星期天': 'xīng qī tiān', '星期六': 'xīng qī liù', '一千': 'yì qiān', '四百': 'sì bǎi', '六百': 'liù bǎi', '十一': 'shí yī', '十二月': 'shí èr yuè', '二十七': 'èr shí qī', '二十六': 'èr shí liù', '十': 'shí', '二十': 'èr shí', '三十': 'sān shí', '六十': 'liù shí', '三百': 'sān bǎi',
                  '八百': 'bā bǎi', '五百': 'wǔ bǎi', '百': 'bǎi', '半': 'bàn', '十点半': 'shí diǎn bàn', '一个半': 'yí ge bàn', '教室': 'jiào shì', '十二': 'shí èr', '十五': 'shí wǔ', '二十五': 'èr shí wǔ', '十八': 'shí bā', '下边': 'xià bian', '上边': 'shàng bian', '里边': 'lǐ bian'})
S = Sent
random.seed(20261227)
ROOT = '/home/claude/vocab-1'
H1 = json.load(open('/tmp/hsk/New HSK (2025)/hsk_all_words.json'))['hsk1']

_orig_tr = Sent.tr


def _tr(self, text):
    """Terjemahan berwarna; kunci tanpa pasangan dibiarkan polos (lebih longgar dari zhlib)."""
    used = set()

    def rep(m):
        key, txt = m.group(1), m.group(2)
        if not txt: return ''
        for i, t in enumerate(self.toks):
            if t['hz'] == key and i not in used and t['col']:
                used.add(i); return '<span class="hw w%d">%s</span>' % (t['col'], txt)
        return txt
    return re.sub(r'\{([^:{}]+):([^{}]*)\}', rep, text)


Sent.tr = _tr


def shuf(opts, ans, why):
    perm = list(range(len(opts))); random.shuffle(perm)
    return [opts[i] for i in perm], perm.index(ans), [why[i] for i in perm]


def mq(q, opts, ans, why, tip, shuffle=True):
    if shuffle: opts, ans, why = shuf(opts, ans, why)
    return dict(q=q, opts=opts, ans=ans, why=[kw(w) for w in why], tip=tip)


def G(*sents): return [s.glyph() for s in sents]
def idq(t): return '<span lang="id">%s</span>' % t
def E(dsl, tr): return ex(S(dsl), tr)
COPY = []   # (sumber relatif root, tujuan di audio/)

# pelacak: semua kata yang dipakai di soal (untuk cek HSK 1 / kata minggu ini)
SEEN = set()
_orig_init = Sent.__init__


def _init(self, dsl):
    _orig_init(self, dsl)
    for t in self.toks:
        if not t['punct']: SEEN.add(t['hz'])


Sent.__init__ = _init
