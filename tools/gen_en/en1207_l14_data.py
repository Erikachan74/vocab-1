# -*- coding: utf-8 -*-
"""Gabungan data Listening 14; posisi jawaban benar disebar (A-D merata)."""
from en1207_l14_a import STORIES
from en1207_l14_b import DIALOGS, GRAMMAR, VOCAB
TARGETS = [2,0,3,1,2,  3,1,0,2,0,  1,3,2,1,0,  3,0,1,2,3]
def _place(q, t):
    a = q['a']
    if a != t:
        q['o'][a], q['o'][t] = q['o'][t], q['o'][a]
        q['why'][a], q['why'][t] = q['why'][t], q['why'][a]
        q['a'] = t
ALLQ = [q for s in STORIES for q in s['qs']] + [d['q'] for d in DIALOGS]
assert len(ALLQ) == 20
for q, t in zip(ALLQ, TARGETS):
    _place(q, t)
    q['why'] = [w if w is not None else 'Benar.' for w in q['why']]
assert sorted(TARGETS.count(i) for i in range(4)) == [5,5,5,5]
