"""Pustaka kecil untuk generator Evaluasi Sabtu 26 Des 2026 (Inggris B2, review-16)."""
import os, re, json, random, shutil

ROOT = '/home/claude/vocab-1'
OUTDIR = ROOT + '/review-16/2026-12'
OUT = OUTDIR + '/review-16_sabtu_26_12_2026.html'
RND = random.Random(26122026)

CLASSES = {
    'L34': ROOT + '/listening-34/2026-12/listening-34_senin_21_12_2026.html',
    'L38': ROOT + '/listening-38/2026-12/listening-38_rabu_23_12_2026.html',
    'L42': ROOT + '/listening-42/2026-12/listening-42_jumat_25_12_2026.html',
    'V33': ROOT + '/vocab-33/2026-12/vocab-33_senin_21_12_2026.html',
    'V37': ROOT + '/vocab-37/2026-12/vocab-37_rabu_23_12_2026.html',
    'V41': ROOT + '/vocab-41/2026-12/vocab-41_jumat_25_12_2026.html',
    'G33': ROOT + '/grammar-writing-33/2026-12/grammar-writing-33_senin_21_12_2026.html',
    'G37': ROOT + '/grammar-writing-37/2026-12/grammar-writing-37_rabu_23_12_2026.html',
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
