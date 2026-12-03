import sys, os, re, difflib
sys.path.insert(0, os.path.dirname(__file__))
import sherpa_onnx, numpy as np
from zh1204_audio import *
d = '/tmp/asr/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-2024-07-17/'
rec = sherpa_onnx.OfflineRecognizer.from_sense_voice(model=d + 'model.int8.onnx', tokens=d + 'tokens.txt', use_itn=False, num_threads=2)
def asr(a):
    s = rec.create_stream(); s.accept_waveform(ZH_SR, a); rec.decode_stream(s); return s.result.text
def norm(t): return re.sub(r'[^一-鿿]', '', t)
bad = 0
items = [(t, SID[k]) for k, t in D_AUDIO] + [(q.hz, ZH_GURU) for q, *_ in QS] + [(o.hz, ZH_GURU) for q, opts, *_ in QS for o in opts]
for t, sid in items:
    r = asr(Z(t, sid)); ok = difflib.SequenceMatcher(None, norm(t), norm(r)).ratio()
    flag = '' if ok >= .85 else '  <<< PERIKSA'
    if flag: bad += 1
    print('%.2f %s -> %s%s' % (ok, t, r, flag))
print('bermasalah:', bad)
