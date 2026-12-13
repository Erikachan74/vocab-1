# -*- coding: utf-8 -*-
"""Gabungan data Listening 24; posisi jawaban benar sudah disebar oleh en1214_qlib.Q (A-D merata)."""
from en1214_l24_a import STORIES
from en1214_l24_b import DIALOGS, CLIPS, GRAMMAR, VOCAB
ALLQ = [q for s in STORIES for q in s['qs']] + [d['q'] for d in DIALOGS] + [c['q'] for c in CLIPS]
assert len(ALLQ) == 25
from collections import Counter
print(sorted(Counter(q['a'] for q in ALLQ).items())) if __name__ == '__main__' else None
