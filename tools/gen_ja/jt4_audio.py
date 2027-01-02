"""Audio 聴解 Try-out 2 (JLPT N4): Kokoro v1.0 lewat ja() (jf_alpha narator/wanita, jm_kumo pria), speed 1.0.
Pakai: python3 jt4_audio.py audio [kunci ...] | asr"""
import sys, os, re, difflib, subprocess
import numpy as np, soundfile as sf
sys.path.insert(0, '/home/claude/vocab-1/tts'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from suara import ja, JA_WANITA, JA_PRIA
import jt4_d as D
from jt4_lib import kanaof

SR = 24000
OUTD = '/home/claude/vocab-1/tryout-2/2027-01/audio/'
VOICE = {'f': JA_WANITA, 'm': JA_PRIA, 'n': JA_WANITA}
_c = {}
NUM = ['いち', 'に', 'さん', 'よん', 'ご', 'ろく', 'なな', 'はち', 'きゅう', 'じゅう', 'じゅういち', 'じゅうに', 'じゅうさん', 'じゅうよん', 'じゅうご', 'じゅうろく', 'じゅうなな', 'じゅうはち', 'じゅうきゅう']
OPTL = ['いちばん、', 'にばん、', 'さんばん、', 'よんばん、']
OVR = {}     # perbaikan teks TTS: {teks_kana: teks_pengganti}


def tts_text(t): return OVR.get(t, t).replace('…', '、')


def Z(t, v='f'):
    t = tts_text(t)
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


def make(i, it):
    p = [Z('もんだい、%sばん。' % NUM[i]), sil(1.0)]
    if it['kind'] in ('kadai', 'pointo'):
        q = kanaof(it['spoken_q'])
        p += [Z(q), sil(1.5)]
        for sp, dsl, idn in it['lines']: p += [Z(kanaof(dsl), sp), sil(1.2)]
        p += [sil(1.0), Z(q)]
    elif it['kind'] == 'hatsuwa':
        p += [Z(kanaof(it['sit'])), sil(1.5)]
        for k, o in enumerate(it['opts']): p += [Z(OPTL[k] + kanaof(o) + '。'), sil(1.0)]
    else:
        p += [Z(kanaof(it['utt']), it['spk']), sil(1.5)]
        for k, o in enumerate(it['opts']): p += [Z(OPTL[k] + kanaof(o) + '。'), sil(1.0)]
    p.append(sil(2.0))
    save(p, OUTD + 't2-ja-%s.mp3' % it['key'])


def audio(only=None):
    for i, it in enumerate(D.LQ):
        if only and it['key'] not in only: continue
        make(i, it)


def asr():
    import sherpa_onnx, pyopenjtalk
    d = '/tmp/asr/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-2024-07-17/'
    rec = sherpa_onnx.OfflineRecognizer.from_sense_voice(model=d + 'model.int8.onnx', tokens=d + 'tokens.txt', language='ja', use_itn=False, num_threads=4)

    def run(a):
        s = rec.create_stream(); s.accept_waveform(SR, a); rec.decode_stream(s); return s.result.text

    def ph(t):
        t = re.sub(r'[^0-9A-Za-z぀-ヿ一-鿿]', '', t)
        return pyopenjtalk.g2p(t, kana=True) if t else ''
    items = []
    for i, it in enumerate(D.LQ):
        items.append(('もんだい、%sばん。' % NUM[i], 'f'))
        if it['kind'] in ('kadai', 'pointo'):
            items.append((kanaof(it['spoken_q']), 'f'))
            for sp, dsl, idn in it['lines']: items.append((kanaof(dsl), sp))
        elif it['kind'] == 'hatsuwa':
            items.append((kanaof(it['sit']), 'f'))
            for k, o in enumerate(it['opts']): items.append((OPTL[k] + kanaof(o) + '。', 'f'))
        else:
            items.append((kanaof(it['utt']), it['spk']))
            for k, o in enumerate(it['opts']): items.append((OPTL[k] + kanaof(o) + '。', 'f'))
    bad = 0
    uniq = list(dict.fromkeys(items))
    for t, v in uniq:
        r = run(Z(t, v)); a, b = ph(t), ph(r)
        ratio = difflib.SequenceMatcher(None, a, b).ratio()
        flag = 'OK  ' if ratio >= 0.8 else 'JAUH'
        if ratio < 0.8: bad += 1
        print(flag, '%.2f' % ratio, v, t, '=>', r, flush=True)
    print('JAUH:', bad, 'dari', len(uniq))


if __name__ == '__main__':
    if sys.argv[1] == 'audio': audio(sys.argv[2:] or None)
    elif sys.argv[1] == 'both': audio(); asr()
    else: asr()
