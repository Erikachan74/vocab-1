"""ASR opsi dalam konteks persis seperti di audio: '<一/二/三/四>，<opsi>。' (opsi pendek terisolasi tidak andal)."""
import sys, os, re, difflib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zh1224_l_audio as A
import sherpa_onnx
d = '/tmp/asr/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-2024-07-17/'
rec = sherpa_onnx.OfflineRecognizer.from_sense_voice(model=d + 'model.int8.onnx', tokens=d + 'tokens.txt', use_itn=False, num_threads=2)
norm = lambda t: re.sub(r'[^一-鿿]', '', t)
bad = 0; n = 0
for q in A.D.Q:
    for L, o in zip('一二三四', q['opts']):
        t = L + '，' + A.D.S(o).hz + '。'
        a = A.Z(t)
        s = rec.create_stream(); s.accept_waveform(A.ZH_SR, a); rec.decode_stream(s); r = s.result.text
        ok = difflib.SequenceMatcher(None, norm(t), norm(r)).ratio(); n += 1
        if ok < .85: bad += 1; print('%.2f %s -> %s' % (ok, t, r), flush=True)
print('opsi dicek', n, 'bermasalah', bad)
