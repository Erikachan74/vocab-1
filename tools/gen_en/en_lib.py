# -*- coding: utf-8 -*-
"""Util audio Inggris (Kokoro v1.0 lewat tts/suara.py): jeda, simpan mp3, ASR SenseVoice."""
import sys, os, re, subprocess, difflib
import numpy as np, soundfile as sf
ROOT = '/home/claude/vocab-1'
sys.path.insert(0, ROOT + '/tts')
from suara import en_kalimat, en_kata, EN_SR
_cache = {}
def E(text, voice='af_heart', speed=0.85):
    k = (text, voice, speed)
    if k not in _cache:
        _cache[k] = en_kalimat(text, voice=voice, speed=speed)
    return _cache[k]
def sil(s): return np.zeros(int(EN_SR * s), dtype=np.float32)
def save(parts, path):
    a = np.concatenate(parts); os.makedirs(os.path.dirname(path), exist_ok=True)
    wav = path[:-4] + '.tmp.wav'; sf.write(wav, a, EN_SR)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', wav, '-ac', '1', '-ar', '24000', '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11', '-b:a', '48k', path], check=True)
    os.remove(wav); print('ok', path, round(len(a) / EN_SR, 1), 's', flush=True)
def sentences(par):
    return [s for s in re.split(r'(?<=[.!?])\s+', par.strip()) if s]
_rec = None
def asr(a):
    global _rec
    import sherpa_onnx
    if _rec is None:
        d = os.environ.get('ASR_DIR', '/tmp/asr') + '/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-2024-07-17/'
        _rec = sherpa_onnx.OfflineRecognizer.from_sense_voice(model=d + 'model.int8.onnx', tokens=d + 'tokens.txt', use_itn=False, num_threads=2)
    s = _rec.create_stream(); s.accept_waveform(EN_SR, a); _rec.decode_stream(s); return s.result.text
def norm(t): return re.sub(r'[^a-z0-9 ]', '', t.lower().replace('’', "'").replace("'", '')).split()
def ratio(t, r):
    return difflib.SequenceMatcher(None, norm(t), norm(r)).ratio()
