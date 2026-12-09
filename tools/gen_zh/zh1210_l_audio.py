"""Audio Listening-19 (Mandarin HSK 1): 3 cerita + 5 dialog. Kokoro v1.1-zh, speed 1.0. Pakai: python3 zh1210_l_audio.py audio|asr"""
import sys, os, re, difflib, subprocess
import numpy as np, soundfile as sf
sys.path.insert(0, '/home/claude/vocab-1/tts'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from suara import zh, ZH_GURU, ZH_WANITA, ZH_PRIA, ZH_SR
import zh1210_l_data as D
ROOT = '/home/claude/vocab-1'
OUTD = ROOT + '/listening-19/2026-12/audio/'
SID = {'n': ZH_GURU, 'm': ZH_WANITA, 'l': ZH_PRIA}
_c = {}
def Z(t, sid=ZH_GURU):
    if (t, sid) not in _c: _c[(t, sid)] = zh(t, sid=sid)
    return _c[(t, sid)]
def sil(s): return np.zeros(int(ZH_SR * s), dtype=np.float32)
def save(parts, path):
    a = np.concatenate(parts); os.makedirs(os.path.dirname(path), exist_ok=True)
    wav = path[:-4] + '.tmp.wav'; sf.write(wav, a, ZH_SR)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', wav, '-ac', '1', '-ar', '24000', '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11', '-b:a', '48k', path], check=True)
    os.remove(wav); print('ok', path, round(len(a) / ZH_SR, 1), 's', flush=True)
NUM = ['第一题', '第二题', '第三题', '第四题', '第五题']
STITLE = ['第一个故事。', '第二个故事。', '第三个故事。']
def qparts(q, label):
    p = [Z(label + '。'), sil(.6), Z(q['q'].replace(' ', '') if False else D.S(q['q']).hz), sil(.8)]
    for L, o in zip('一二三四', q['opts']):
        p += [Z(L + '，' + D.S(o).hz + '。'), sil(.7)]
    p.append(sil(6)); return p
def story(i):
    sid, title, spk, desc, ss = D.STORIES[i]
    sents = [(D.S(a).hz, SID[spk]) for a, b in ss]
    body = []
    for t, s in sents: body += [Z(t, s), sil(1.5)]
    p = [Z(STITLE[i] + '请听。'), sil(1.5)] + body + [sil(3), Z('再听一遍。'), sil(1.5)] + body + [sil(3)]
    for k, q in enumerate(D.GROUPS[i][1]): p += qparts(q, NUM[k])
    p.append(Z('这个故事的问题结束了。'))
    save(p, OUTD + 'l19-zh-s%d.mp3' % (i + 1))
def dialog(i):
    sid, title, desc, ls = D.DIALOGS[i]
    body = []
    for k, n, a, b in ls: body += [Z(D.S(a).hz, SID[k]), sil(1.6)]
    p = [Z('对话%s。请听。' % '一二三四五'[i]), sil(1.5)] + body + [sil(3), Z('再听一遍。'), sil(1.5)] + body + [sil(3)]
    p += qparts(D.GROUPS[3 + i][1][0], '问题')
    save(p, OUTD + 'l19-zh-d%d.mp3' % (i + 1))
def audio():
    for i in range(3): story(i)
    for i in range(5): dialog(i)
def asr():
    import sherpa_onnx
    d = '/tmp/asr_zh/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-2024-07-17/'
    rec = sherpa_onnx.OfflineRecognizer.from_sense_voice(model=d + 'model.int8.onnx', tokens=d + 'tokens.txt', use_itn=False, num_threads=2)
    def run(a):
        s = rec.create_stream(); s.accept_waveform(ZH_SR, a); rec.decode_stream(s); return s.result.text
    norm = lambda t: re.sub(r'[^一-鿿]', '', t)
    items = []
    for sid, title, spk, desc, ss in D.STORIES: items += [(D.S(a).hz, SID[spk]) for a, b in ss]
    for sid, title, desc, ls in D.DIALOGS: items += [(D.S(a).hz, SID[k]) for k, n, a, b in ls]
    for q in D.Q: items += [(D.S(q['q']).hz, ZH_GURU)] + [(D.S(o).hz, ZH_GURU) for o in q['opts']]
    bad = 0
    for t, s in dict.fromkeys(items):
        r = run(Z(t, s)); ok = difflib.SequenceMatcher(None, norm(t), norm(r)).ratio()
        flag = '' if ok >= .85 else '  <<< PERIKSA'
        if flag: bad += 1
        print('%.2f %s -> %s%s' % (ok, t, r, flag), flush=True)
    print('bermasalah:', bad)
if __name__ == '__main__':
    for a in sys.argv[1:]: globals()[a]()
