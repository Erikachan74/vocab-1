# -*- coding: utf-8 -*-
"""Gabungan data Listening 18; posisi jawaban benar sudah disebar oleh en1209_qlib.Q (A-D merata)."""
from en1209_l18_a import STORIES
from en1209_l18_b import DIALOGS, CLIPS, GRAMMAR, VOCAB
ALLQ = [q for s in STORIES for q in s['qs']] + [d['q'] for d in DIALOGS] + [c['q'] for c in CLIPS]
assert len(ALLQ) == 25
from collections import Counter
print(sorted(Counter(q['a'] for q in ALLQ).items())) if __name__ == '__main__' else None
