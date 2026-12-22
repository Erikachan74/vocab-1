import sys, os, subprocess, numpy as np, soundfile as sf
sys.path.insert(0, '/home/claude/work-zh-b/tts'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from suara import zh, ZH_GURU, ZH_WANITA, ZH_PRIA, ZH_SR
from zh1223_v_s import *
from zh1223_v import *
ROOT = '/home/claude/work-zh-b'
_cache = {}
def Z(t, sid=ZH_GURU):
    k = (t, sid)
    if k not in _cache: _cache[k] = zh(t, sid=sid)
    return _cache[k]
def sayw(h): return SAYW.get(h, h) + '。'
def sil(s): return np.zeros(int(ZH_SR * s), dtype=np.float32)
def save(parts, path):
    a = np.concatenate(parts); os.makedirs(os.path.dirname(path), exist_ok=True)
    wav = path[:-4] + '.tmp.wav'; sf.write(wav, a, ZH_SR)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', wav, '-ac', '1', '-ar', '24000', '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11', '-b:a', '48k', path], check=True)
    os.remove(wav); print('ok', path, round(len(a) / ZH_SR, 1), 's', flush=True)
def vocab():
    out = ROOT + '/vocab-36/2026-12/audio/'
    for i, v in enumerate(V, 1):
        hz, s = v[0], v[4]
        save([Z(sayw(hz)), sil(1), Z(s.hz), sil(2.5), Z(sayw(hz)), sil(2)], out + 'v36-zh-w%02d.mp3' % i)
    p = []
    for v in V: p += [Z(sayw(v[0])), sil(1), Z(v[4].hz), sil(2.5)]
    save(p, out + 'v36-zh-semua.mp3')
    for n, (t, items) in enumerate(PAIRS, 1):
        (h1, _, _, s1), (h2, _, _, s2) = items
        save([Z(sayw(h1)), sil(1), Z(s1.hz), sil(2.5), Z(sayw(h2)), sil(1), Z(s2.hz), sil(2.5), Z(sayw(h1)), sil(1.5), Z(sayw(h2)), sil(2)], out + 'v36-zh-pair%d.mp3' % n)
    for n, (t, nar, exs, note) in enumerate(FITUR, 1):
        p = [Z(nar), sil(1.2)]
        for e in exs:
            say = FITUR_SAY.get(e, e + '。')
            s = FITUR_EX.get(e)
            p += [Z(say), sil(.8), Z(say), sil(2)]   # kata 2 kali, jeda 2 detik untuk menirukan
            if s is not None: p += [Z(s.hz), sil(2)]
        save(p, out + 'v36-zh-fitur%d.mp3' % n)
def fitur_only(*idx):
    out = ROOT + '/vocab-36/2026-12/audio/'
    for n in idx:
        t, nar, exs, note = FITUR[n - 1]
        p = [Z(nar), sil(1.2)]
        for e in exs:
            say = FITUR_SAY.get(e, e + '。'); s = FITUR_EX.get(e)
            p += [Z(say), sil(.8), Z(say), sil(2)]
            if s is not None: p += [Z(s.hz), sil(2)]
        save(p, out + 'v36-zh-fitur%d.mp3' % n)
def redo():
    out = ROOT + '/vocab-36/2026-12/audio/'
    for i, v in enumerate(V, 1):
        if v[0] == '喜欢':
            hz, s = v[0], v[4]
            save([Z(sayw(hz)), sil(1), Z(s.hz), sil(2.5), Z(sayw(hz)), sil(2)], out + 'v36-zh-w%02d.mp3' % i)
    p = []
    for v in V: p += [Z(sayw(v[0])), sil(1), Z(v[4].hz), sil(2.5)]
    save(p, out + 'v36-zh-semua.mp3')
    fitur_only(3, 5, 10)
if __name__ == '__main__':
    if sys.argv[1:2] == ['fitur_only']:
        fitur_only(*[int(x) for x in sys.argv[2:]]); sys.exit()
    for a in sys.argv[1:]: globals()[a]()
