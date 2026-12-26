"""Cek tingkat kata review-17: kata (token) di luar hsk1."""
import json, sys
import zh1227_review as R
seen = R.build()
H = json.load(open('/tmp/hsk/New HSK (2025)/hsk_all_words.json'))
H1 = set(H['hsk1']); H2 = set(H['hsk2'])
NAMES = {'小红', '小明', '小王', '小李', '大卫', '李老师', '王老师', '王先生', '王女士', '王医生', '李先生', '星期一', '星期二', '星期三', '星期四', '星期五', '星期六', '十', '一', '二'}
bad = sorted(w for w in seen if w not in H1 and w not in NAMES)
print('di luar hsk1:', [(w, 'HSK2' if w in H2 else 'LUAR') for w in bad])
