"""Suara Kokoro 'Erika' (campuran suara bawaan Kokoro yang disetel mendekati suara Erika).
Pakai: from erika_voice import erika_voice; kok.create(teks, voice=erika_voice(kok), lang="cmn"/"en-us", speed=0.8)
Hanya untuk Mandarin dan Inggris. Jepang tidak memakai ini."""
import json, os, numpy as np
def erika_voice(kok):
    p = json.load(open(os.path.join(os.path.dirname(__file__), "erika_voice.json")))
    V = np.stack([kok.get_voice_style(n) for n in p["base"]])
    w = np.array(p["w"]); w = w / w.sum()
    return (np.tensordot(w, V, axes=1) + np.array(p["o"]).reshape(1, 1, 256)).astype(np.float32)


def nabila_voice(kok):
    """Suara Kokoro 'Nabila' (disetel mendekati rekaman teman Reza). Hanya untuk Inggris (lang='en-us')."""
    p = json.load(open(os.path.join(os.path.dirname(__file__), "nabila_voice.json")))
    V = np.stack([kok.get_voice_style(n) for n in p["base"]])
    w = np.array(p["w"]); w = w / w.sum()
    return (np.tensordot(w, V, axes=1) + np.array(p["o"]).reshape(1, 1, 256)).astype(np.float32)
