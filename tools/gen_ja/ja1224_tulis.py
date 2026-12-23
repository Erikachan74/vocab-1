"""Lembar tulis Vocab-39 Jepang (Kamis 24 Des 2026): semua kanji dari 18 kata hari itu + katakana baru (ベッド, テレビ), satu halaman per huruf."""
import sys, os, json, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ja1224_v_data import V
ROOT = '/home/claude/work-ja'
OUT = ROOT + '/vocab-39/2026-12/vocab-39_kamis_24_12_2026_tulis.pdf'
# bacaan kanji (On / Kun, romaji; vokal panjang ditulis ou/uu seperti di kelas) dan arti; ditulis sendiri, dicek dengan pengetahuan sendiri (JMdict/Kanjidic tak dapat diunduh dari sesi ini)
KANJI = {
 '部': ('bu', '—', 'bagian; seksi'), '屋': ('oku', 'ya', 'rumah; toko; ruangan'), '台': ('dai, tai', '—', 'alas; dasar; unit'), '所': ('sho', 'tokoro', 'tempat'),
 '窓': ('sou', 'mado', 'jendela'), '机': ('ki', 'tsukue', 'meja'), '時': ('ji', 'toki', 'waktu; jam'), '計': ('kei', 'haka(ru)', 'mengukur; rencana'),
 '庭': ('tei', 'niwa', 'halaman'), '上': ('jou', 'ue, a(geru)', 'atas'), '下': ('ka, ge', 'shita, sa(geru)', 'bawah'), '中': ('chuu', 'naka', 'dalam; tengah'),
 '後': ('go, kou', 'ushi(ro), nochi, ato', 'belakang; sesudah'), '広': ('kou', 'hiro(i)', 'luas'), '猫': ('byou', 'neko', 'kucing'), '犬': ('ken', 'inu', 'anjing'),
 '電': ('den', '—', 'listrik'), '気': ('ki, ke', '—', 'semangat; udara; suasana'), '冷': ('rei', 'tsume(tai), hi(eru)', 'dingin'), '蔵': ('zou', 'kura', 'gudang; menyimpan'), '庫': ('ko, ku', '—', 'gudang'),
}
KATA = {'ベ': 'be', 'ッ': 'tsu kecil (jeda sebelum konsonan)', 'ド': 'do', 'テ': 'te', 'レ': 're', 'ビ': 'bi'}
order = []
for sf, *_ in V:
    for c in sf:
        if c in KANJI and c not in order:
            order.append(c)
kata = [c for c in 'ベッドテレビ' if c in KATA]
M = {}
for c in order:
    on, kun, arti = KANJI[c]
    words = ['%s %s = %s' % (v[0], v[2], v[3]) for v in V if c in v[0]]
    M[c] = {'kategori': 'kanji', 'baca': 'On: %s  /  Kun: %s' % (on, kun), 'arti': arti, 'contoh': '; '.join(words[:3])}
for c in kata:
    M[c] = {'kategori': 'katakana', 'bushu': '—', 'baca': KATA[c], 'arti': 'huruf katakana',
            'contoh': '; '.join('%s %s = %s' % (v[0], v[2], v[3]) for v in V if c in v[0])}
mp = '/tmp/ja1224_tulis_meta.json'
json.dump(M, open(mp, 'w', encoding='utf-8'), ensure_ascii=False)
subprocess.run([sys.executable, ROOT + '/tools/buat_lembar_tulis.py', 'ja', *order, *kata, '-o', OUT, '--meta', mp], check=True)
print(len(order), 'kanji:', ''.join(order), '| katakana:', ''.join(kata))
