"""Lembar tulis Vocab-45 Jepang (Selasa 29 Des 2026): semua kanji dari 18 kata hari itu (tidak ada katakana baru), satu halaman per huruf."""
import sys, os, json, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ja1229_v_data import V
ROOT = '/home/claude/vocab-1'
OUT = ROOT + '/vocab-45/2026-12/vocab-45_selasa_29_12_2026_tulis.pdf'
# bacaan kanji (On / Kun, romaji; vokal panjang ditulis ou/uu seperti di kelas) dan arti; ditulis sendiri, dicek dengan pengetahuan sendiri (JMdict/Kanjidic tak dapat diunduh dari sesi ini)
KANJI = {
 '病': ('byou', 'yamai, ya(mu)', 'sakit; penyakit'), '院': ('in', '—', 'lembaga; gedung (rumah sakit)'),
 '医': ('i', '—', 'pengobatan; medis'), '者': ('sha', 'mono', 'orang (yang berkecimpung)'),
 '薬': ('yaku', 'kusuri', 'obat'), '風': ('fuu', 'kaze', 'angin'), '邪': ('ja', '—', 'jahat; gangguan (風邪 = flu)'),
 '頭': ('tou, zu', 'atama', 'kepala'), '体': ('tai', 'karada', 'tubuh'), '歯': ('shi', 'ha', 'gigi'),
 '手': ('shu', 'te', 'tangan'), '足': ('soku', 'ashi, ta(riru)', 'kaki; cukup'), '目': ('moku', 'me', 'mata'),
 '痛': ('tsuu', 'ita(i)', 'sakit; nyeri'), '気': ('ki, ke', '—', 'semangat; udara; suasana'),
 '元': ('gen, gan', 'moto', 'asal; awal'), '休': ('kyuu', 'yasu(mu)', 'istirahat; libur'),
 '大': ('dai, tai', 'oo(kii)', 'besar'), '丈': ('jou', 'take', 'panjang; kuat'), '夫': ('fu', 'otto', 'suami; pria dewasa'),
 '熱': ('netsu', 'atsu(i)', 'panas; demam'), '腹': ('fuku', 'hara', 'perut'), '咳': ('gai', 'seki, shiwabuki', 'batuk'),
}
KATA = {}
order = []
for sf, *_ in V:
    for c in sf:
        if c in KANJI and c not in order:
            order.append(c)
kata = []
M = {}
for c in order:
    on, kun, arti = KANJI[c]
    words = ['%s %s = %s' % (v[0], v[2], v[3]) for v in V if c in v[0]]
    M[c] = {'kategori': 'kanji', 'baca': 'On: %s  /  Kun: %s' % (on, kun), 'arti': arti, 'contoh': '; '.join(words[:3])}
for c in kata:
    M[c] = {'kategori': 'katakana', 'bushu': '—', 'baca': KATA[c], 'arti': 'huruf katakana',
            'contoh': '; '.join('%s %s = %s' % (v[0], v[2], v[3]) for v in V if c in v[0])}
mp = '/tmp/vocabwork/ja1229_tulis_meta.json'
json.dump(M, open(mp, 'w', encoding='utf-8'), ensure_ascii=False)
subprocess.run([sys.executable, ROOT + '/tools/buat_lembar_tulis.py', 'ja', *order, *kata, '-o', OUT, '--meta', mp], check=True)
print(len(order), 'kanji:', ''.join(order), '| katakana:', ''.join(kata))
