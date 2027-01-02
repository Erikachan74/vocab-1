"""Audio 聴解 Try-out 1 (JLPT N5): Kokoro v1.0 lewat ja() (jf_alpha narator/wanita, jm_kumo pria), speed 1.0.
Pakai: python3 jt5_audio.py audio | asr"""
import sys, os, re, difflib, subprocess
import numpy as np, soundfile as sf
sys.path.insert(0, '/home/claude/vocab-1/tts'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from suara import ja, JA_WANITA, JA_PRIA
import jt5_b as D
from jt5_lib import kana_of

SR = 24000
OUTD = '/home/claude/vocab-1/tryout-1/2027-01/audio/'
VOICE = {'f': JA_WANITA, 'm': JA_PRIA, 'n': JA_WANITA}
_c = {}
NUM = ['いち', 'に', 'さん', 'よん', 'ご', 'ろく', 'なな', 'はち', 'きゅう', 'じゅう', 'じゅういち', 'じゅうに', 'じゅうさん', 'じゅうよん', 'じゅうご', 'じゅうろく']


def Z(t, v='f'):
    if (t, v) not in _c:
        sents = [x for x in re.split(r'(?<=[。？])', t) if x.strip()]
        parts = []
        for x in sents: parts += [ja(x, voice=VOICE[v]), np.zeros(int(SR * .3), dtype=np.float32)]
        _c[(t, v)] = np.concatenate(parts[:-1]) if len(parts) > 1 else parts[0]
    return _c[(t, v)]


def sil(s): return np.zeros(int(SR * s), dtype=np.float32)


def save(parts, path):
    a = np.concatenate(parts); os.makedirs(os.path.dirname(path), exist_ok=True)
    wav = path[:-4] + '.tmp.wav'; sf.write(wav, a, SR)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', wav, '-ac', '1', '-ar', '24000', '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11', '-b:a', '48k', path], check=True)
    os.remove(wav); print('ok', path, round(len(a) / SR, 1), 's', flush=True)


def body(it):
    p = []
    for sp, d in it['lines']:
        k = kana_of(d)
        p += [Z(k, sp), sil(1.3 if sp != 'n' else .8)]
    return p


def make(i, it):
    no = NUM[i]
    intro = Z('もんだい、%sばん。' % no if i < 9 else 'もんだい、%sばん。' % no)
    p = [intro, sil(1.2)]
    p += body(it)
    if it['repeat']:
        p += [sil(2.0), Z('もう いちど きいて ください。'), sil(1.2)]
        p += body(it)
    if it['spoken_q']:
        p += [sil(1.0), Z(kana_of(it['spoken_q']))]
    p.append(sil(2.5))
    save(p, OUTD + 't1-%s.mp3' % it['key'])


def audio(only=None):
    for i, it in enumerate(D.LQ):
        if only and it['key'] not in only: continue
        make(i, it)


def asr():
    import sherpa_onnx, pyopenjtalk
    d = '/tmp/vv/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-2024-07-17/'
    rec = sherpa_onnx.OfflineRecognizer.from_sense_voice(model=d + 'model.int8.onnx', tokens=d + 'tokens.txt', language='ja', use_itn=False, num_threads=4)

    def run(a):
        s = rec.create_stream(); s.accept_waveform(SR, a); rec.decode_stream(s); return s.result.text

    def ph(t):
        t = re.sub(r'[^0-9A-Za-z぀-ヿ一-鿿]', '', t)
        return pyopenjtalk.g2p(t, kana=True) if t else ''
    items = []
    for it in D.LQ:
        for sp, dsl in it['lines']: items.append((kana_of(dsl), sp))
        if it['spoken_q']: items.append((kana_of(it['spoken_q']), 'f'))
    bad = 0
    for t, v in dict.fromkeys(items):
        r = run(Z(t, v)); a, b = ph(t), ph(r)
        ratio = difflib.SequenceMatcher(None, a, b).ratio()
        flag = 'OK  ' if ratio >= 0.8 else 'JAUH'
        if ratio < 0.8: bad += 1
        print(flag, '%.2f' % ratio, v, t, '=>', r, flush=True)
    print('JAUH:', bad, 'dari', len(dict.fromkeys(items)))


if __name__ == '__main__':
    if sys.argv[1] == 'audio': audio(sys.argv[2:] or None)
    else: asr()
