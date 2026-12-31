"""Kolam soal Evaluasi Fase 1 (review-19, Mandarin HSK 1): memuat data semua evaluasi mingguan Mandarin (review-3,5,7,9,11,13,15,17)."""
import re, json, os
ROOT = '/home/claude/vocab-1'
WEEKS = {1: (3, 5), 2: (7, 9), 3: (11, 13), 4: (15, 17)}
def _path(n):
    d = '%s/review-%d/2026-12' % (ROOT, n)
    return d, [f for f in os.listdir(d) if f.endswith('.html')][0]
def load(n):
    d, f = _path(n)
    s = open(d + '/' + f, encoding='utf-8').read()
    return json.loads(re.search(r'<script type="application/json" id="data">(.*?)</script>', s, re.S).group(1))
DATA = {n: load(n) for w in WEEKS.values() for n in w}
def tab(n, tid):
    return [t for t in DATA[n]['tabs'] if t['id'] == tid][0]['blocks']
def audio_src(name):
    """cari file audio di folder audio review mana pun."""
    for w in WEEKS.values():
        for n in w:
            p = '%s/review-%d/2026-12/audio/%s' % (ROOT, n, name)
            if os.path.exists(p): return p
    return None


def load_page(path):
    s = open(path, encoding='utf-8').read()
    return json.loads(re.search(r'<script type="application/json" id="data">(.*?)</script>', s, re.S).group(1))
