"""Pustaka kecil generator Evaluasi Fase 1 Jumat 1 Jan 2027 (Inggris B2, review-20)."""
import os, re, json, random, shutil

ROOT = '/home/claude/vocab-1'
OUTDIR = ROOT + '/review-20/2027-01'
OUT = OUTDIR + '/review-20_jumat_1_01_2027.html'
RND = random.Random(20270101)

CLASSES = {
    'V11': ROOT + '/vocab-11/2026-12/vocab-11_jumat_4_12_2026.html',
    'V21': ROOT + '/vocab-21/2026-12/vocab-21_jumat_11_12_2026.html',
    'V31': ROOT + '/vocab-31/2026-12/vocab-31_jumat_18_12_2026.html',
    'V47': ROOT + '/vocab-47/2026-12/vocab-47_rabu_30_12_2026.html',
    'G41': ROOT + '/grammar-writing-41/2026-12/grammar-writing-41_jumat_25_12_2026.html',
}


def data_of(path):
    s = open(path, encoding='utf-8').read()
    return json.loads(re.search(r'<script type="application/json" id="data">(.*?)</script>', s, re.S).group(1))


def blocks(key, tab, t):
    d = data_of(CLASSES[key])
    return [b for tb in d['tabs'] if tb['id'] == tab for b in tb['blocks'] if b['t'] == t]


def shuf(q):
    """Acak urutan opsi; why mengikuti, ans disesuaikan."""
    idx = list(range(len(q['opts'])))
    RND.shuffle(idx)
    q = dict(q)
    q['opts'] = [q['opts'][i] for i in idx]
    q['why'] = [q['why'][i] for i in idx]
    q['ans'] = idx.index(q['ans'])
    return q


def mcq(q, opts, why, tip, ans=0):
    """Tulis opsi dengan jawaban benar di indeks `ans` (default 0); fungsi ini mengacaknya."""
    assert len(opts) == len(why) == 4, q
    return shuf(dict(q=q, opts=opts, ans=ans, why=why, tip=tip))


COPIED = []


def copy_audio(src, name):
    os.makedirs(OUTDIR + '/audio', exist_ok=True)
    if not os.path.exists(src):
        raise FileNotFoundError(src)
    shutil.copy(src, OUTDIR + '/audio/' + name)
    COPIED.append(name)
    return 'audio/' + name
