"""ASR SenseVoice (ja) pada kalimat contoh Vocab-19 (suara VOICEVOX 春日部つむぎ). Hasil: fonem g2p ASR vs teks."""
import sys, os, difflib
sys.path.insert(0, os.path.dirname(__file__))
import sherpa_onnx, pyopenjtalk
import vv
from ja1210_v_audio import sent_of, wordtxt, FITUR_EX
from ja1210_v_data import *
D = '/tmp/asr/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-2024-07-17/'
rec = sherpa_onnx.OfflineRecognizer.from_sense_voice(model=D + 'model.int8.onnx', tokens=D + 'tokens.txt', language='ja', use_itn=False, num_threads=2)
pieces = sorted({sent_of(v[0]) for v in V} | set(FITUR_EX.values()))
bad = 0
for t in pieces:
    a = vv.say(t, vv.TSUMUGI)
    s = rec.create_stream(); s.accept_waveform(24000, a); rec.decode_stream(s); r = s.result.text
    r2 = ''.join(c for c in r if c.isalnum() or '぀' <= c <= '鿿' or '゠' <= c <= 'ヿ')
    p1 = pyopenjtalk.g2p(t.replace(' ', ''), kana=False).replace(' ', '').lower()
    p2 = pyopenjtalk.g2p(r2, kana=False).replace(' ', '').lower() if r2 else ''
    ratio = difflib.SequenceMatcher(None, p1, p2).ratio()
    if ratio < 0.85: bad += 1
    print('OK ' if ratio >= 0.85 else 'JAUH', '%.2f' % ratio, t, '=>', r)
print('JAUH:', bad, 'dari', len(pieces))
