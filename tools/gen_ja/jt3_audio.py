"""Audio 聴解 Try-out JLPT N3: Kokoro v1.0 lewat ja() (narator jf_alpha, penutur wanita jf_tebukuro, penutur pria jm_kumo), speed 1.0.
Pakai: python3 jt3_audio.py audio | asr"""
import sys, os, re, difflib, subprocess, json
sys.path.insert(0, '/home/claude/vocab-1/tts'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, soundfile as sf
from suara import ja
import jt3_choukai as C

SR = 24000
OUTD = '/home/claude/vocab-1/tryout-3/2027-01/audio/'
VOICE = {'n': 'jf_alpha', 'f': 'jf_tebukuro', 'm': 'jm_kumo'}
OPT = ['いちばん、', 'にばん、', 'さんばん、', 'よんばん、']
_c = {}
CACHE = '/tmp/jt3_cache/'; os.makedirs(CACHE, exist_ok=True)
import hashlib


def jac(x, v):
    """ja() dengan cache disk per (kalimat, suara)."""
    f = CACHE + hashlib.md5((v + '|' + x).encode()).hexdigest() + '.npy'
    if os.path.exists(f): return np.load(f)
    a = np.asarray(ja(x, voice=VOICE[v]), dtype=np.float32); np.save(f, a); return a


def norm(t): return t.replace('?', '？').replace('「', '').replace('」', '')


def sents(t): return [x for x in re.split(r'(?<=[。？])', norm(t)) if x.strip()]


def Z(t, v='n'):
    k = (t, v)
    if k not in _c:
        parts = []
        for x in sents(t): parts += [jac(x, v), np.zeros(int(SR * .35), dtype=np.float32)]
        _c[k] = np.concatenate(parts[:-1])
    return _c[k]


def sil(s): return np.zeros(int(SR * s), dtype=np.float32)


def save(parts, path):
    a = np.concatenate(parts); os.makedirs(os.path.dirname(path), exist_ok=True)
    wav = path[:-4] + '.tmp.wav'; sf.write(wav, a, SR)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', wav, '-ac', '1', '-ar', '24000', '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11', '-b:a', '48k', path], check=True)
    os.remove(wav); print('ok', path, round(len(a) / SR, 1), 's', flush=True)


def plan(it):
    """-> daftar (teks, suara, jeda sesudah)"""
    s = it['sect']; P = [(it['intro'], 'n', 1.0)]
    if s in (1, 2):
        P += [(it['q'], 'n', 1.2)]
        P += [(t, v, 0.9) for v, t, _ in it['script']]
        P += [(' ', None, 1.5), (it['q'], 'n', 2.0)]
    elif s == 3:
        P += [(t, v, 1.2) for v, t, _ in it['script']]
        P += [(it['q'], 'n', 2.0)]
    elif s == 4:
        P += [(it['q'], 'n', 1.2)]
        for L, o in zip(OPT, it['opts']): P += [(L + o, 'n', 2.5)]
    else:
        P += [(t, v, 1.5) for v, t, _ in it['script']]
        for L, o in zip(OPT, it['opts']): P += [(L + o, 'n', 2.0)]
    return [x for x in P if x[1]]


def audio():
    for i, it in enumerate(C.ITEMS):
        p = []
        for t, v, gap in plan(it): p += [Z(t, v), sil(gap)]
        save(p, OUTD + 't3-ch%02d.mp3' % (i + 1))


def asr():
    import sherpa_onnx, pyopenjtalk
    D = '/tmp/vv/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-2024-07-17/'
    rec = sherpa_onnx.OfflineRecognizer.from_sense_voice(model=D + 'model.int8.onnx', tokens=D + 'tokens.txt', language='ja', use_itn=False, num_threads=4)
    todo = {}
    for it in C.ITEMS:
        for t, v, _ in plan(it):
            for x in sents(t):
                todo[(x, v)] = 1
    bad = []
    for (x, v) in todo:
        a = jac(x, v)
        s = rec.create_stream(); s.accept_waveform(SR, a); rec.decode_stream(s)
        r = s.result.text
        r2 = ''.join(c for c in r if c.isalnum() or '぀' <= c <= '鿿' or '゠' <= c <= 'ヿ')
        p1 = pyopenjtalk.g2p(x.replace(' ', ''), kana=False).replace(' ', '').lower()
        p2 = pyopenjtalk.g2p(r2, kana=False).replace(' ', '').lower() if r2 else ''
        ratio = difflib.SequenceMatcher(None, p1, p2).ratio()
        flag = 'OK ' if ratio >= 0.8 else 'JAUH'
        if ratio < 0.8: bad.append((x, v, r, ratio))
        print(flag, '%.2f' % ratio, v, x, '=>', r, flush=True)
    print('JAUH:', len(bad), 'dari', len(todo))
    json.dump(bad, open('/tmp/jt3_asr_bad.json', 'w'), ensure_ascii=False, indent=1)


if __name__ == '__main__':
    {'audio': audio, 'asr': asr}[sys.argv[1]]()
