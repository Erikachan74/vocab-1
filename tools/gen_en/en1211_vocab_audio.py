# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from en_lib import *
from suara import en_kata
from en1211_vocab_data import W, PAIRS, FITUR
OUT = ROOT + '/vocab-21/2026-12/audio/'
_k = {}
def K(w):
    if w not in _k: _k[w] = en_kata(w)
    return _k[w]
def words():
    for i, w in enumerate(W, 1):
        save([K(w[0]), sil(2), K(w[0]), sil(2)], OUT + 'vocab-21-w%02d.mp3' % i)
    p = []
    for w in W: p += [K(w[0]), sil(2)]
    save(p, OUT + 'vocab-21-semua.mp3')
def pairs():
    for i, (t, m, rd, n, aw) in enumerate(PAIRS, 1):
        a, b = aw
        save([K(a), sil(2), K(b), sil(2), K(a), sil(2), K(b), sil(2)], OUT + 'vocab-21-pair%d.mp3' % i)
def fitur():
    for i, (f, ex, note, nar, ws, contrast) in enumerate(FITUR, 1):
        p = [E(nar), sil(1.2)]
        for w in ws: p += [K(w), sil(2), K(w), sil(1.6)]
        if contrast:
            p += [E('Now compare.'), sil(.8), K(contrast[0]), sil(1.5), K(contrast[1]), sil(2)]
        save(p, OUT + 'vocab-21-fitur%d.mp3' % i)
def check():
    bad = 0
    for w in [x[0] for x in W] + sorted({c for f in FITUR for c in (f[4] or [])} | {x for f in FITUR if f[5] for x in f[5]}) + [x for p in PAIRS for x in p[4]]:
        r = asr(K(w)); k = ratio(w, r)
        flag = '' if k >= .8 or w.replace(' ', '') in r.lower().replace(' ', '') else '  <<< PERIKSA'
        if flag: bad += 1
        print('%.2f %s -> %s%s' % (k, w, r, flag), flush=True)
    print('bermasalah:', bad)
if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for a in sys.argv[1:]: globals()[a]()
