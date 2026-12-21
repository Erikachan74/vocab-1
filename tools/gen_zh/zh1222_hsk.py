"""Cek tingkat kata: token DSL di luar daftar hsk1 (word-level) diberi catatan. Pakai: from zh1222_hsk import report"""
import json
H = json.load(open('/tmp/hsk/New HSK (2025)/hsk_all_words.json'))
H1 = set(H['hsk1']); H2 = set(H['hsk2'])
NAMES = {'小红', '小明', '小王', '小李', '大卫', '李老师', '王老师', '王先生', '王女士', '王医生', '李先生', '李老师', '星期一', '星期二', '星期三', '星期四', '星期五', '星期六',
         '十', '一', '二'}
def report(sents, extra=()):
    bad = {}
    for s in sents:
        for t in s.toks:
            if t['punct']: continue
            w = t['hz']
            if w in H1 or w in NAMES or w in extra: continue
            bad.setdefault(w, ('HSK2' if w in H2 else 'LUAR', s.hz))
    return bad
