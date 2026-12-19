"""Pustaka bersama Evaluasi Minggu 20 Des 2026 (review-13, Mandarin HSK 1): leksikon gabungan minggu 14-18 Des + pembantu soal."""
import sys, os, random, re, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'gen_review'))
import zhlib
from zhlib import *
import zh1214_s, zh1215_gw_s, zh1216_v_s, zh1217_v_s, zh1218_v_s, zh1218_gw_s  # LEX minggu ini (FIX dikosongkan di bawah)
import zh1214_l_lex, zh1215_l_lex, zh1216_l_lex, zh1217_l_lex, zh1218_l_lex
from zh1209_s import disp

zhlib.FIX.clear()
zhlib.LEX.update({'三十': 'sān shí', '二十': 'èr shí', '十二月': 'shí èr yuè', '十九': 'shí jiǔ', '十七': 'shí qī', '十八': 'shí bā', '星期六': 'xīng qī liù', '星期五': 'xīng qī wǔ',
                  '十二': 'shí èr', '月': 'yuè', '号': 'hào', '十点半': 'shí diǎn bàn', '下边': 'xià bian', '上边': 'shàng bian', '前边': 'qián bian', '后边': 'hòu bian', '里边': 'lǐ bian', '外边': 'wài bian',
                  '吃饭': 'chī fàn', '一下': 'yí xià', '十一': 'shí yī', '十三': 'shí sān', '百': 'bǎi', '三百': 'sān bǎi', '请坐': 'qǐng zuò', '候': 'hòu'})
S = Sent
random.seed(20261220)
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
