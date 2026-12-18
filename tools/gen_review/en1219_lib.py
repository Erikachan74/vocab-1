"""Pustaka kecil untuk generator Evaluasi Sabtu 19 Des 2026 (Inggris B2, review-12)."""
import os, re, json, random, shutil

ROOT = '/home/claude/vocab-1'
OUTDIR = ROOT + '/review-12/2026-12'
OUT = OUTDIR + '/review-12_sabtu_19_12_2026.html'
RND = random.Random(19122026)

CLASSES = {
    'L24': ROOT + '/listening-24/2026-12/listening-24_senin_14_12_2026.html',
    'L28': ROOT + '/listening-28/2026-12/listening-28_rabu_16_12_2026.html',
    'L32': ROOT + '/listening-32/2026-12/listening-32_jumat_18_12_2026.html',
    'V23': ROOT + '/vocab-23/2026-12/vocab-23_senin_14_12_2026.html',
    'V27': ROOT + '/vocab-27/2026-12/vocab-27_rabu_16_12_2026.html',
    'V31': ROOT + '/vocab-31/2026-12/vocab-31_jumat_18_12_2026.html',
    'G23': ROOT + '/grammar-writing-23/2026-12/grammar-writing-23_senin_14_12_2026.html',
    'G27': ROOT + '/grammar-writing-27/2026-12/grammar-writing-27_rabu_16_12_2026.html',
    'G31': ROOT + '/grammar-writing-31/2026-12/grammar-writing-31_jumat_18_12_2026.html',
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
