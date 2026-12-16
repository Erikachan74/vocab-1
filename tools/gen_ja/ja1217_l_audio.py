"""Audio Listening-30 (Jepang N5): 3 cerita + 5 dialog. Kokoro v1.0 lewat ja() (jf_alpha / jm_kumo), speed 1.0.
Pakai: python3 ja1210_l_audio.py audio | asr"""
import sys, os, re, difflib, subprocess
import numpy as np, soundfile as sf
sys.path.insert(0, '/home/claude/vocab-1/tts'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from suara import ja, JA_WANITA, JA_PRIA
import ja1217_l_data as D
SR = 24000
ROOT = '/home/claude/vocab-1'
OUTD = ROOT + '/listening-30/2026-12/audio/'
VOICE = {'f': JA_WANITA, 'm': JA_PRIA, 'n': JA_WANITA}
_c = {}
def clean(t):
    t = t.replace('「', '').replace('」', '')
    for a, b in [('四百三十円', 'よんひゃくさんじゅうえん'), ('五百七十円', 'ごひゃくななじゅうえん'), ('百五十円', 'ひゃくごじゅうえん'), ('百三十円', 'ひゃくさんじゅうえん'), ('二百六十円', 'にひゃくろくじゅうえん'),
                 ('千百円', 'せんひゃくえん'), ('三千円', 'さんぜんえん'), ('二千円', 'にせんえん'), ('四千円', 'よんせんえん'), ('五千円', 'ごせんえん'), ('千円', 'せんえん'),
                 ('八百円', 'ハッピャクえん'), ('六百円', 'ロッピャクえん'), ('五百円', 'ごひゃくえん'), ('四百円', 'よんひゃくえん'), ('三百円', 'サンビャクえん'), ('二百円', 'にひゃくえん'), ('百円', 'ひゃくえん'),
                 ('十二時', 'じゅうにじ'), ('日曜日', 'にちようび'), ('土曜日', 'どようび'), ('夕方', 'ゆうがた'), ('今日', 'きょう'), ('全部', 'ぜんぶ'), ('三つ', 'みっつ'), ('二つ', 'ふたつ'), ('一つ', 'ひとつ'),
                 ('母', 'はは'), ('弁当', 'べんとう'), ('買います', 'かいます'), ('買いません', 'かいません'), ('買い物', 'かいもの'), ('払います', 'はらいます'), ('出します', 'だします'), ('言います', 'いいます'), ('言って', 'いって')]:
        t = t.replace(a, b)
    return t
def Z(t, v='f'):
    t = clean(t)
    if (t, v) not in _c:
        sents = [x for x in re.split(r'(?<=。)', t) if x.strip()]
        parts = []
        for x in sents: parts += [ja(x, voice=VOICE[v]), np.zeros(int(SR * .35), dtype=np.float32)]
        _c[(t, v)] = np.concatenate(parts[:-1]) if len(parts) > 1 else parts[0]
    return _c[(t, v)]
def sil(s): return np.zeros(int(SR * s), dtype=np.float32)
def save(parts, path):
    a = np.concatenate(parts); os.makedirs(os.path.dirname(path), exist_ok=True)
    wav = path[:-4] + '.tmp.wav'; sf.write(wav, a, SR)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', wav, '-ac', '1', '-ar', '24000', '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11', '-b:a', '48k', path], check=True)
    os.remove(wav); print('ok', path, round(len(a) / SR, 1), 's', flush=True)
MON = ['もんだい、いちばんめ。', 'もんだい、にばんめ。', 'もんだい、さんばんめ。', 'もんだい、よんばんめ。', 'もんだい、ごばんめ。']
OPT = ['いちばん、', 'にばん、', 'さんばん、', 'よんばん、']
STIT = ['ひとつめの おはなしです。よく きいて ください。', 'ふたつめの おはなしです。よく きいて ください。', 'みっつめの おはなしです。よく きいて ください。']
def qparts(q, label):
    p = [Z(label), sil(.6), Z(D.S(q['q']).jp), sil(.8)]
    for L, o in zip(OPT, q['opts']): p += [Z(L + D.S(o).jp + '。'), sil(.7)]
    p.append(sil(6)); return p
def story(i):
    sid, title, tid, spk, desc, ss = D.STORIES[i]
    body = []
    for a, b in ss: body += [Z(D.S(a).jp, spk), sil(1.5)]
    p = [Z(STIT[i]), sil(1.5)] + body + [sil(3), Z('もう いちど きいて ください。'), sil(1.5)] + body + [sil(3)]
    for k, q in enumerate(D.Q[i * 5:(i + 1) * 5]): p += qparts(q, MON[k])
    p.append(Z('この おはなしの しつもんは、これで おわりです。'))
    save(p, OUTD + 'l30-ja-s%d.mp3' % (i + 1))
def dialog(i):
    sid, title, tid, desc, ls = D.DIALOGS[i]
    body = []
    for k, n, a, b in ls: body += [Z(D.S(a).jp, k), sil(1.6)]
    p = [Z('かいわ、%s。よく きいて ください。' % ['いち', 'に', 'さん', 'よん', 'ご'][i]), sil(1.5)] + body + [sil(3), Z('もう いちど きいて ください。'), sil(1.5)] + body + [sil(3)]
    p += qparts(D.Q[15 + i], 'しつもん。')
    save(p, OUTD + 'l30-ja-d%d.mp3' % (i + 1))
def audio():
    for i in range(3): story(i)
    for i in range(5): dialog(i)
def only(*a):
    for x in a:
        (story if x[0] == 's' else dialog)(int(x[1]) - 1)
def asr():
    import sherpa_onnx, pyopenjtalk
    d = '/tmp/asr/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-2024-07-17/'
    rec = sherpa_onnx.OfflineRecognizer.from_sense_voice(model=d + 'model.int8.onnx', tokens=d + 'tokens.txt', language='ja', use_itn=False, num_threads=2)
    def run(a):
        s = rec.create_stream(); s.accept_waveform(SR, a); rec.decode_stream(s); return s.result.text
    def ph(t):
        t = re.sub(r'[^0-9A-Za-z぀-ヿ一-鿿]', '', t)
        return pyopenjtalk.g2p(t, kana=True) if t else ''
    items = [(x, 'f') for x in D.STIT] if hasattr(D, 'STIT') else []
    items = [(t, 'f') for t in STIT + ['もう いちど きいて ください。', 'この おはなしの しつもんは、これで おわりです。', 'しつもん。'] + MON + ['かいわ、%s。よく きいて ください。' % x for x in ['いち', 'に', 'さん', 'よん', 'ご']]]
    for sid, title, tid, spk, desc, ss in D.STORIES: items += [(D.S(a).jp, spk) for a, b in ss]
    for sid, title, tid, desc, ls in D.DIALOGS: items += [(D.S(a).jp, k) for k, n, a, b in ls]
    for q in D.Q: items += [(D.S(q['q']).jp, 'f')] + [(L + D.S(o).jp + '。', 'f') for L, o in zip(OPT, q['opts'])]
    bad = 0
    for t, v in dict.fromkeys(items):
        r = run(Z(t, v)); a, b = ph(t), ph(r)
        ok = difflib.SequenceMatcher(None, a, b).ratio()
        flag = '' if ok >= .85 else '  <<< PERIKSA'
        if flag: bad += 1
        print('%.2f %s -> %s%s' % (ok, clean(t), r, flag), flush=True)
    print('bermasalah:', bad)
def asr3():
    import sherpa_onnx, pyopenjtalk
    d = '/tmp/asr/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-2024-07-17/'
    rec = sherpa_onnx.OfflineRecognizer.from_sense_voice(model=d + 'model.int8.onnx', tokens=d + 'tokens.txt', language='ja', use_itn=False, num_threads=2)
    def ph(x):
        x = re.sub(r'[^0-9A-Za-z぀-ヿ一-鿿]', '', x); return pyopenjtalk.g2p(x, kana=True) if x else ''
    for t_ in ['にばん、いいえ。今日だけです。', 'よんばん、料理。', 'いちばん、はい、好きです。', 'さんばん、はい、好きです。', 'にばん、はい、好きです。']:
        s = rec.create_stream(); s.accept_waveform(SR, Z(t_, 'f')); rec.decode_stream(s); r = s.result.text
        print('%.2f %s -> %s' % (difflib.SequenceMatcher(None, ph(t_), ph(r)).ratio(), t_, r), flush=True)
def asr2():
    """ASR hanya untuk butir yang berubah: label soal, baris dua kalimat, baris dengan と お茶, dialog 4."""
    import sherpa_onnx, pyopenjtalk
    d = '/tmp/asr/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-2024-07-17/'
    rec = sherpa_onnx.OfflineRecognizer.from_sense_voice(model=d + 'model.int8.onnx', tokens=d + 'tokens.txt', language='ja', use_itn=False, num_threads=2)
    def ph(x):
        x = re.sub(r'[^0-9A-Za-z぀-ヿ一-鿿]', '', x); return pyopenjtalk.g2p(x, kana=True) if x else ''
    items = [(t_, 'f') for t_ in MON]
    for sid, title, tid, spk, desc, ss in D.STORIES: items += [(D.S(a_).jp, spk) for a_, b in ss if a_.count('。') > 1]
    for sid, title, tid, desc, ls in D.DIALOGS: items += [(D.S(a_).jp, k) for k, n, a_, b in ls if a_.count('。') > 1 or '四つ' in a_]
    for q in D.Q:
        for L_, o in zip(OPT, q['opts']):
            x = L_ + D.S(o).jp + '。'
            if 'お茶' in x: items.append((x, 'f'))
        if 'お茶' in D.S(q['q']).jp: items.append((D.S(q['q']).jp, 'f'))
    bad = 0
    for t_, v in dict.fromkeys(items):
        s = rec.create_stream(); s.accept_waveform(SR, Z(t_, v)); rec.decode_stream(s); r = s.result.text
        ok = difflib.SequenceMatcher(None, ph(t_), ph(r)).ratio()
        flag = '' if ok >= .85 else '  <<< PERIKSA'; bad += bool(flag)
        print('%.2f %s -> %s%s' % (ok, clean(t_), r, flag), flush=True)
    print('bermasalah:', bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if a and a[0] == 'only': only(*a[1:])
    else:
        for x in a: globals()[x]()
