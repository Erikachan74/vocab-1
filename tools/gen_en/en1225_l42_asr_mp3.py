# -*- coding: utf-8 -*-
"""ASR SenseVoice pada mp3 jadi (dipotong di jeda), dibandingkan dengan teks yang diharapkan. Pakai: python3 en1225_l42_asr_mp3.py s1 s2 d1 ..."""
import sys, os, subprocess
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from en_lib import asr, norm, ratio, ROOT
from en1225_l42_data import STORIES, DIALOGS
ROOT = '/home/claude/clone-C'
D = ROOT + '/listening-42/2026-12/audio/'
def load(p):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-f', 'f32le', '-ac', '1', '-ar', '24000', '-'], capture_output=True, check=True)
    return np.frombuffer(r.stdout, dtype=np.float32)
def segs(a, sr=24000, thr=0.01, minsil=0.55, maxlen=28):
    fr = int(sr * 0.02); n = len(a) // fr
    e = np.sqrt(np.mean(a[:n * fr].reshape(n, fr) ** 2, axis=1)); v = e > thr
    out = []; st = None; last = None
    for i, x in enumerate(v):
        if x:
            if st is None: st = i
            last = i
        elif st is not None and (i - last) * 0.02 >= minsil:
            out.append((st, last + 1)); st = None
    if st is not None: out.append((st, last + 1))
    res = []
    for s, t in out:
        s0 = max(0, s - 5) * fr; t0 = min(n, t + 5) * fr
        res.append(a[s0:t0])
    return res
for k in sys.argv[1:]:
    item = [x for x in STORIES + DIALOGS if x['id'] == k][0]
    a = load(D + 'l42-en-%s.mp3' % k)
    txt = ' '.join(asr(seg) for seg in segs(a))
    if k[0] == 's': exp = item['intro'] + ' ' + ' '.join(p for p, _ in item['paras'])
    else: exp = item['intro'] + ' ' + ' '.join(t for _, t, _ in item['lines'])
    # bandingkan dengan bacaan pertama saja (separuh awal teks hasil ASR)
    w = norm(txt); n = len(norm(exp)); first = ' '.join(w[:n + 6])
    r = ratio(exp, first)
    print(k, 'ratio bacaan pertama: %.2f' % r, 'PERIKSA' if r < .9 else 'ok', flush=True)
    if r < .9: print('  ASR:', first[:400]); print('  EXP:', exp[:400])
