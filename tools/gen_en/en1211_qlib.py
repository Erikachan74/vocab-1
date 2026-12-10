# -*- coding: utf-8 -*-
"""Pembantu penyusun soal Inggris 11 Des 2026 (Listening 22): Q(...) menaruh jawaban benar di posisi target berurutan."""
TARGETS = [1,3,0,2,1, 2,0,3,1,2, 0,3,1,0,2, 3,1,2,0,3, 1,2,0,3,2]
_n = [0]
def Q(q, kind, ok, bad, right, ex, tip):
    """ok = teks opsi benar; bad = [(opsi, alasan), x3]; ex = [(en, id), (en, id)]; tip = [t1, t2]."""
    t = TARGETS[_n[0]]; _n[0] += 1
    o = [b[0] for b in bad]; why = [b[1] for b in bad]
    o.insert(t, ok); why.insert(t, 'Benar.')
    return dict(q=q, o=o, a=t, kind=kind, why=why, right=right, ex=ex, tip=tip)
