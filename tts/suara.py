"""Mesin suara standar kelas (Mandarin, Inggris, dan Listening Jepang). Tidak memakai suara Erika/Nabila lagi.

Pasang (sekali per sesi):
  pip install --break-system-packages kokoro-onnx sherpa-onnx soundfile scipy
  # Mandarin: Kokoro v1.1-zh (jauh lebih natural daripada Kokoro v1.0 untuk Mandarin)
  curl -sL https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/kokoro-multi-lang-v1_1.tar.bz2 | tar xj -C /tmp/tts
  # Inggris dan Jepang: Kokoro v1.0 (af_heart, am_adam; jf_alpha, jm_kumo). Jepang butuh: pip install --break-system-packages "misaki[ja]"
  curl -sL -o /tmp/tts/kokoro-v1.0.int8.onnx https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.int8.onnx
  curl -sL -o /tmp/tts/voices-v1.0.bin https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin

Pakai:
  import sys; sys.path.insert(0, "<repo>/tts"); from suara import zh, en_kalimat, en_kata, ZH_SR, EN_SR
  zh("你好！我叫小红。", sid=ZH_WANITA)  -> numpy float32 pada ZH_SR
  en_kalimat("My name is Anna.")          -> numpy float32 pada EN_SR (af_heart)
  en_kata("country")                      -> satu kata Inggris yang jelas (lihat catatan)
  ja("こんにちは。わたしはアリです。")        -> Listening Jepang, Kokoro jf_alpha (penutur kedua: voice=JA_PRIA)
"""
import os
import numpy as np

TTS_DIR = os.environ.get("TTS_DIR", "/tmp/tts")
ZH_GURU, ZH_WANITA, ZH_PRIA = 5, 3, 60  # narator/guru, penutur wanita, penutur pria (Kokoro v1.1-zh)
EN_SR = 24000
_zh = _en = None


def _zh_engine():
    global _zh
    if _zh is None:
        import sherpa_onnx
        d = os.path.join(TTS_DIR, "kokoro-multi-lang-v1_1") + "/"
        _zh = sherpa_onnx.OfflineTts(sherpa_onnx.OfflineTtsConfig(
            model=sherpa_onnx.OfflineTtsModelConfig(
                kokoro=sherpa_onnx.OfflineTtsKokoroModelConfig(
                    model=d + "model.onnx", voices=d + "voices.bin", tokens=d + "tokens.txt",
                    data_dir=d + "espeak-ng-data", dict_dir=d + "dict",
                    lexicon=d + "lexicon-us-en.txt," + d + "lexicon-zh.txt"),
                num_threads=4),
            rule_fsts=d + "date-zh.fst," + d + "phone-zh.fst," + d + "number-zh.fst"))
    return _zh


def _en_engine():
    global _en
    if _en is None:
        from kokoro_onnx import Kokoro
        _en = Kokoro(os.path.join(TTS_DIR, "kokoro-v1.0.int8.onnx"), os.path.join(TTS_DIR, "voices-v1.0.bin"))
    return _en


ZH_SR = 24000
JA_WANITA, JA_PRIA = "jf_alpha", "jm_kumo"   # narator/penutur wanita, penutur pria (Kokoro v1.0)
_ja_g2p = None


def ja(text, voice=JA_WANITA, speed=1.0):
    """Jepang (Listening). JANGAN kirim teks mentah ke Kokoro (espeak membaca Jepang seperti bahasa Inggris, hasilnya kacau):
    teks diubah dulu ke fonem lewat misaki (OpenJTalk) lalu is_phonemes=True. Teks boleh kanji+kana; beri tanda baca (、。？) supaya jeda natural.
    Uji dengan ASR SenseVoice (bahasa ja): teks hasil ASR harus cocok dengan transkrip."""
    global _ja_g2p
    if _ja_g2p is None:
        from misaki import ja as _mj
        _ja_g2p = _mj.JAG2P()
    r = _ja_g2p(text)
    ps = r[0] if isinstance(r, tuple) else r
    a, _ = _en_engine().create(ps, voice=voice, lang="ja", is_phonemes=True, speed=speed)
    return np.asarray(a, dtype=np.float32)


def zh(text, sid=ZH_GURU, speed=1.0):
    """Mandarin. SELALU speed 1.0: speed di bawah 1 membuat bunyi tambahan dan nada kabur.
    Kata tunggal: beri titik ("老师。") dan selalu ikuti dengan kalimat contoh pendek; suku kata tunggal tetap kurang jelas."""
    return np.array(_zh_engine().generate(text, sid=sid, speed=speed).samples, dtype=np.float32)


def en_kalimat(text, voice="af_heart", speed=0.85):
    a, _ = _en_engine().create(text, voice=voice, lang="en-us", speed=speed)
    return a.astype(np.float32)


def _trim(a, sr):
    idx = np.where(np.abs(a) > 0.01 * np.abs(a).max())[0]
    return a if len(idx) == 0 else a[max(0, idx[0] - int(sr * .15)):idx[-1] + int(sr * .2)]


def _cut_after_carrier(a, sr, min_gap):
    w = int(sr * .01)
    env = np.convolve(np.abs(a), np.ones(w) / w, "same")
    q = env < 0.01 * env.max()
    runs, st = [], None
    for i, v in enumerate(q):
        if v and st is None:
            st = i
        if not v and st is not None:
            if i - st >= min_gap * sr:
                runs.append((st, i))
            st = None
    return a[runs[-1][1] - int(sr * .05):] if runs else None


def en_kata(word, voice="af_heart", speed=0.85):
    """Kata tunggal Inggris. Kokoro merusak kata yang diucapkan sendirian (bunyi terpotong/berlebih),
    jadi kata diucapkan dalam kalimat pembawa "Repeat after me. <Kata>." lalu bagian pembawanya dipotong."""
    for g in (0.18, 0.12, 0.08):
        c = _cut_after_carrier(en_kalimat("Repeat after me. " + word.capitalize() + ".", voice, speed), EN_SR, g)
        if c is not None and len(c) < 1.3 * EN_SR:
            return _trim(c, EN_SR)
    return _trim(en_kalimat(word.capitalize() + ".", voice, speed), EN_SR)
