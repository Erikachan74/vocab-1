import sys, os, re, difflib
sys.path.insert(0, os.path.dirname(__file__))
import sherpa_onnx, numpy as np
from zh1210_audio import *
d = '/tmp/asr_zh/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-2024-07-17/'
rec = sherpa_onnx.OfflineRecognizer.from_sense_voice(model=d + 'model.int8.onnx', tokens=d + 'tokens.txt', use_itn=False, num_threads=2)
def asr(a):
    s = rec.create_stream(); s.accept_waveform(ZH_SR, a); rec.decode_stream(s); return s.result.text
def norm(t): return re.sub(r'[^一-鿿]', '', t)
bad = 0
items = [v[4].hz for v in V] + [s.hz for s in FITUR_EX.values() if s is not None] + [f[1] for f in FITUR]
for _, its in PAIRS: items += [i[3].hz for i in its]
for t in dict.fromkeys(items):
    r = asr(Z(t)); ok = difflib.SequenceMatcher(None, norm(t), norm(r)).ratio()
    flag = '' if ok >= .85 else '  <<< PERIKSA'
    if flag: bad += 1
    print('%.2f %s -> %s%s' % (ok, t, r, flag), flush=True)
print('bermasalah:', bad)
