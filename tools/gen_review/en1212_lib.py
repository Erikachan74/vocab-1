"""Pustaka kecil untuk generator Evaluasi Sabtu 12 Des 2026 (Inggris B2, review-8)."""
import os, re, json, random, shutil

ROOT = '/home/claude/vocab-1'
OUTDIR = ROOT + '/review-8/2026-12'
OUT = OUTDIR + '/review-8_sabtu_12_12_2026.html'
RND = random.Random(12122026)

CLASSES = {
    'L14': ROOT + '/listening-14/2026-12/listening-14_senin_7_12_2026.html',
    'L18': ROOT + '/listening-18/2026-12/listening-18_rabu_9_12_2026.html',
    'L22': ROOT + '/listening-22/2026-12/listening-22_jumat_11_12_2026.html',
    'V13': ROOT + '/vocab-13/2026-12/vocab-13_senin_7_12_2026.html',
    'V17': ROOT + '/vocab-17/2026-12/vocab-17_rabu_9_12_2026.html',
    'V21': ROOT + '/vocab-21/2026-12/vocab-21_jumat_11_12_2026.html',
    'G13': ROOT + '/grammar-writing-13/2026-12/grammar-writing-13_senin_7_12_2026.html',
    'G17': ROOT + '/grammar-writing-17/2026-12/grammar-writing-17_rabu_9_12_2026.html',
    'G21': ROOT + '/grammar-writing-21/2026-12/grammar-writing-21_jumat_11_12_2026.html',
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
