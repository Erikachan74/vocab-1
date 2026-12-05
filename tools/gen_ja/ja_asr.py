"""Cek ASR SenseVoice (sherpa-onnx) pada potongan audio Jepang: bandingkan fonem (OpenJTalk g2p) hasil ASR vs teks."""
import sys, os, json, difflib
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np, sherpa_onnx, pyopenjtalk
import vv
D = '/tmp/vv/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-2024-07-17/'
rec = sherpa_onnx.OfflineRecognizer.from_sense_voice(model=D + 'model.int8.onnx', tokens=D + 'tokens.txt', language='ja', use_itn=False, num_threads=4)
pieces = sorted(set(json.load(open(sys.argv[1]))))
bad = 0
for t in pieces:
    a = vv.say(t, vv.METAN)
    s = rec.create_stream(); s.accept_waveform(24000, a); rec.decode_stream(s)
    r = s.result.text
    r2 = ''.join(c for c in r if c.isalnum() or '぀' <= c <= '鿿' or '゠' <= c <= 'ヿ')
    p1 = pyopenjtalk.g2p(t.replace(' ', ''), kana=False).replace(' ', '').lower()
    p2 = pyopenjtalk.g2p(r2, kana=False).replace(' ', '').lower() if r2 else ''
    ratio = difflib.SequenceMatcher(None, p1.replace('o', 'o'), p2).ratio()
    flag = 'OK ' if ratio >= 0.8 else 'JAUH'
    if ratio < 0.8: bad += 1
    print(flag, '%.2f' % ratio, t, '=>', r)
print('JAUH:', bad, 'dari', len(pieces))
