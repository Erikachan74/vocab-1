"""Audio Vocab-19 Jepang (VOICEVOX 春日部つむぎ style 8). Jalankan: flock /tmp/cpu.lock python3 ja1210_v_audio.py all"""
import sys, os, subprocess, numpy as np
sys.path.insert(0, os.path.dirname(__file__))
import vv
from vv import say, sil, save_mp3, TSUMUGI
from ja1210_v_data import *
ROOT = '/home/claude/vocab-1'
OUT = ROOT + '/vocab-19/2026-12/audio/'
_c = {}
def J(t):
    if t not in _c: _c[t] = say(t, TSUMUGI)
    return _c[t]
def wordtxt(sf): return VD[sf][1] + '。'
def senttxt(dsl):
    s = S(dsl); out = ''
    for t in s.toks: out += t['sf'] if t['punct'] else (t['kana'] or t['sf'])
    return out
def sent_of(sf): return senttxt(VD[sf][5])
def save(parts, name):
    os.makedirs(OUT, exist_ok=True); a = np.concatenate(parts); save_mp3(a, OUT + name); print('ok', name, round(len(a) / 24000, 1), flush=True)
def words():
    for i, sf in enumerate([v[0] for v in V], 1):
        save([J(wordtxt(sf)), sil(1), J(sent_of(sf)), sil(2.5), J(wordtxt(sf)), sil(2)], 'v19-ja-w%02d.mp3' % i)
    p = []
    for v in V: p += [J(wordtxt(v[0])), sil(1), J(sent_of(v[0])), sil(2.5)]
    save(p, 'v19-ja-semua.mp3')
def pairs():
    for n, (t, its, note) in enumerate(PAIRS, 1):
        a, b = its
        save([J(wordtxt(a)), sil(1), J(sent_of(a)), sil(2.5), J(wordtxt(b)), sil(1), J(sent_of(b)), sil(2.5), J(wordtxt(a)), sil(1.5), J(wordtxt(b)), sil(2)], 'v19-ja-pair%d.mp3' % n)
def fitur():
    for n, (t, nar, exs, note) in enumerate(FITUR, 1):
        p = [J(nar), sil(1.2)]
        for e in exs:
            p += [J(wordtxt(e)), sil(.8), J(wordtxt(e)), sil(2), J(FITUR_EX[e]), sil(2)]
        save(p, 'v19-ja-fitur%d.mp3' % n)
def all_(): words(); pairs(); fitur()
if __name__ == '__main__':
    for a in sys.argv[1:]: globals()[a if a != 'all' else 'all_']()
