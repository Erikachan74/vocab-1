"""Lembar tulis Vocab-36 Mandarin (Rabu 23 Des 2026): semua hanzi dari 19 kata hari itu, satu halaman per hanzi."""
import sys, os, json, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from zh1223_v import V
ROOT = '/home/claude/work-zh-b'
OUT = ROOT + '/vocab-36/2026-12/vocab-36_rabu_23_12_2026_tulis.pdf'
meta, order = {}, []
for hz, py, arti, *_ in V:
    sy = py.split()
    for i, c in enumerate(hz):
        if not ('\u4e00' <= c <= '\u9fff'):
            continue
        m = meta.setdefault(c, {'py': [], 'words': []})
        if c not in order:
            order.append(c)
        if len(sy) == len(hz) and sy[i] not in m['py']:
            m['py'].append(sy[i])
        m['words'].append((hz, py, arti))
M = {}
for c in order:
    m = meta[c]
    hz, py, arti = m['words'][0]
    a = arti if hz == c else '%s %s = %s' % (hz, py, arti)
    contoh = '; '.join('%s %s' % (w[0], w[1]) for w in m['words'])
    M[c] = {'pinyin': ', '.join(m['py']), 'arti': a, 'contoh': 'Kata hari ini: ' + contoh}
M['儿']['pinyin'] = 'ér (r pada akhir kata)'; M['不']['pinyin'] = 'bù (bú sebelum nada 4)'
mp = '/tmp/zh1223_tulis_meta.json'
json.dump(M, open(mp, 'w', encoding='utf-8'), ensure_ascii=False)
subprocess.run([sys.executable, ROOT + '/tools/buat_lembar_tulis.py', 'zh', *order, '-o', OUT, '--meta', mp], check=True)
print(len(order), 'hanzi:', ''.join(order))
