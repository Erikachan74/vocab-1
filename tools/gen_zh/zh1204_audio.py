import sys, os, subprocess, numpy as np, soundfile as sf
sys.path.insert(0, '/home/claude/vocab-1/tts'); sys.path.insert(0, os.path.dirname(__file__))
from suara import zh, ZH_GURU, ZH_WANITA, ZH_PRIA, ZH_SR
from zh1204_s import *
ROOT = '/home/claude/vocab-1'
_cache = {}
def Z(t, sid=ZH_GURU):
    k = (t, sid)
    if k not in _cache: _cache[k] = zh(t, sid=sid)
    return _cache[k]
def sil(s): return np.zeros(int(ZH_SR * s), dtype=np.float32)
def save(parts, path):
    a = np.concatenate(parts); os.makedirs(os.path.dirname(path), exist_ok=True)
    wav = path[:-4] + '.tmp.wav'; sf.write(wav, a, ZH_SR)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', wav, '-ac', '1', '-ar', '24000', '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11', '-b:a', '48k', path], check=True)
    os.remove(wav); print('ok', path, round(len(a) / ZH_SR, 1), 's', flush=True)
SID = {'n': ZH_GURU, 'm': ZH_WANITA, 'l': ZH_PRIA}
def listening():
    p = []
    def dlg():
        for k, t in D_AUDIO[1:]:
            p.extend([Z(t, SID[k]), sil(1.6)])
    p += [Z(D_AUDIO[0][1], ZH_GURU), sil(1.5)]; dlg(); p.append(sil(3))
    p += [Z('再听一遍。'), sil(1.5)]; dlg(); p.append(sil(3))
    for i, (q, opts, ans, _) in enumerate(QS):
        p += [Z(QNUM[i] + '。'), sil(.6), Z(q.hz), sil(.8)]
        for L, o in zip('一二三四', opts):
            p += [Z(L + '，' + o.hz + '。'), sil(.7)]
        p.append(sil(6))
    p += [Z('听力结束。谢谢！')]
    save(p, ROOT + '/listening-11/2026-12/audio/l11-zh.mp3')
def vocab():
    out = ROOT + '/vocab-11x'
    out = ROOT + '/vocab-10/2026-12/audio/'
    for i, v in enumerate(V, 1):
        hz, s = v[0], v[4]
        save([Z(hz + '。'), sil(1), Z(s.hz), sil(2.5), Z(hz + '。'), sil(2)], out + 'v10-zh-w%02d.mp3' % i)
    p = []
    for v in V: p += [Z(v[0] + '。'), sil(1), Z(v[4].hz), sil(2.5)]
    save(p, out + 'v10-zh-semua.mp3')
    for n, (t, items) in enumerate(PAIRS, 1):
        (h1, _, _, s1), (h2, _, _, s2) = items
        save([Z(h1 + '。'), sil(1), Z(s1.hz), sil(2.5), Z(h2 + '。'), sil(1), Z(s2.hz), sil(2.5), Z(h1 + '。'), sil(1.5), Z(h2 + '。'), sil(2)], out + 'v10-zh-pair%d.mp3' % n)
    for n, (t, nar, exs, note) in enumerate(FITUR, 1):
        p = [Z(nar), sil(1.2)]
        for e in exs:
            s = FITUR_EX[e]
            p += [Z(e + '。'), sil(.8), Z(s.hz), sil(2), Z(e + '。'), sil(1.6)]
        save(p, out + 'v10-zh-fitur%d.mp3' % n)
if __name__ == '__main__':
    for a in sys.argv[1:]: globals()[a]()
