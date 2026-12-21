"""Lembar tulis Vocab-35 Jepang (Selasa 22 Des 2026): semua kanji dari 18 kata hari itu + katakana baru (コート), satu halaman per huruf."""
import sys, os, json, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ja1222_v_data import V
ROOT = '/home/claude/work-ja'
OUT = ROOT + '/vocab-35/2026-12/vocab-35_selasa_22_12_2026_tulis.pdf'
# bacaan kanji (On / Kun, romaji; vokal panjang ditulis ou/uu seperti di kelas) dan arti; ditulis sendiri, dicek dengan pengetahuan sendiri (JMdict/Kanjidic tak dapat diunduh dari sesi ini)
KANJI = {
 '天': ('ten', 'ame, ama', 'langit; surga'), '気': ('ki, ke', '—', 'semangat; udara; suasana'), '雨': ('u', 'ame', 'hujan'),
 '雪': ('setsu', 'yuki', 'salju'), '風': ('fuu', 'kaze', 'angin'), '春': ('shun', 'haru', 'musim semi'),
 '夏': ('ka, ge', 'natsu', 'musim panas'), '秋': ('shuu', 'aki', 'musim gugur'), '冬': ('tou', 'fuyu', 'musim dingin'),
 '暑': ('sho', 'atsu(i)', 'panas (cuaca)'), '寒': ('kan', 'samu(i)', 'dingin (cuaca)'), '涼': ('ryou', 'suzu(shii)', 'sejuk'),
 '暖': ('dan', 'atata(kai)', 'hangat'), '晴': ('sei', 'ha(re)', 'cerah'), '傘': ('san', 'kasa', 'payung'),
 '降': ('kou', 'fu(ru), o(riru)', 'turun (hujan, salju)'), '曇': ('don', 'kumo(ri)', 'berawan'), '帽': ('bou', '—', 'topi'), '子': ('shi, su', 'ko', 'anak'),
}
KATA = {'コ': 'ko', 'ト': 'to'}
order = []
for sf, *_ in V:
    for c in sf:
        if c in KANJI and c not in order:
            order.append(c)
kata = [c for c in 'コート' if c in KATA]
M = {}
for c in order:
    on, kun, arti = KANJI[c]
    words = ['%s %s = %s' % (v[0], v[2], v[3]) for v in V if c in v[0]]
    M[c] = {'kategori': 'kanji', 'baca': 'On: %s  /  Kun: %s' % (on, kun), 'arti': arti, 'contoh': '; '.join(words[:3])}
for c in kata:
    M[c] = {'kategori': 'katakana', 'bushu': '—', 'baca': KATA[c], 'arti': 'huruf katakana',
            'contoh': '; '.join('%s %s = %s' % (v[0], v[2], v[3]) for v in V if c in v[0])}
mp = '/tmp/ja1222_tulis_meta.json'
json.dump(M, open(mp, 'w', encoding='utf-8'), ensure_ascii=False)
subprocess.run([sys.executable, ROOT + '/tools/buat_lembar_tulis.py', 'ja', *order, *kata, '-o', OUT, '--meta', mp], check=True)
print(len(order), 'kanji:', ''.join(order), '| katakana:', ''.join(kata))
