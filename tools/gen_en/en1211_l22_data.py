# -*- coding: utf-8 -*-
"""Gabungan data Listening 22; posisi jawaban benar sudah disebar oleh en1211_qlib.Q (A-D merata)."""
from en1211_l22_a import STORIES
from en1211_l22_b import DIALOGS, CLIPS, GRAMMAR, VOCAB
ALLQ = [q for s in STORIES for q in s['qs']] + [d['q'] for d in DIALOGS] + [c['q'] for c in CLIPS]
assert len(ALLQ) == 25
from collections import Counter
print(sorted(Counter(q['a'] for q in ALLQ).items())) if __name__ == '__main__' else None
