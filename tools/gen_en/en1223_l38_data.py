# -*- coding: utf-8 -*-
"""Gabungan data Listening 38; posisi jawaban benar disebar oleh en1221_qlib.Q (A-D merata)."""
from en1223_l38_a import STORIES
from en1223_l38_b import DIALOGS, CLIPS, GRAMMAR, VOCAB
ALLQ = [q for s in STORIES for q in s['qs']] + [d['q'] for d in DIALOGS] + [c['q'] for c in CLIPS]
assert len(ALLQ) == 25
from collections import Counter
print(sorted(Counter(q['a'] for q in ALLQ).items())) if __name__ == '__main__' else None
