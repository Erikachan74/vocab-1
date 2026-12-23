"""VOICEVOX helper (Jepang). Pasang: lihat prompt tugas / CLAUDE.md (curl rilis GitHub; kamus dari pyopenjtalk)."""
import os, io, wave, numpy as np
VV = os.environ.get('VV_DIR', '/tmp/vv-ja')
_syn = None
SR = 24000
def syn():
    global _syn
    if _syn is None:
        import pyopenjtalk
        from voicevox_core.blocking import Onnxruntime, OpenJtalk, Synthesizer, VoiceModelFile
        ort = Onnxruntime.load_once(filename=VV + '/ort/voicevox_onnxruntime-linux-x64-1.17.3/lib/libvoicevox_onnxruntime.so')
        d = os.path.join(os.path.dirname(pyopenjtalk.__file__), 'open_jtalk_dic_utf_8-1.11')
        s = Synthesizer(ort, OpenJtalk(d))
        with VoiceModelFile.open(VV + '/0.vvm') as m:
            s.load_voice_model(m)
        _syn = s
    return _syn
METAN, TSUMUGI, ZUNDA, HAU = 2, 8, 3, 10
def say(text, style=METAN):
    from scipy.signal import resample_poly
    wav = syn().tts(text, style)
    w = wave.open(io.BytesIO(wav)); sr = w.getframerate(); n = w.getnframes()
    a = np.frombuffer(w.readframes(n), dtype=np.int16).astype(np.float32) / 32768
    if w.getnchannels() > 1: a = a.reshape(-1, w.getnchannels()).mean(1)
    if sr != SR:
        from math import gcd
        g = gcd(sr, SR); a = resample_poly(a, SR // g, sr // g).astype(np.float32)
    return a
def sil(sec): return np.zeros(int(SR * sec), dtype=np.float32)
def save_mp3(a, path):
    import subprocess, soundfile as sf, tempfile
    pk = np.abs(a).max() or 1
    a = a / pk * 0.89                      # normalisasi puncak sederhana
    t = tempfile.mktemp(suffix='.wav'); sf.write(t, a, SR)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', t, '-ac', '1', '-ar', '24000', '-b:a', '48k', '-af', 'loudnorm=I=-18:TP=-1.5:LRA=11', path], check=True)
    os.remove(t)
