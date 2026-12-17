"""Lembar tulis Vocab-29 Jepang (Kamis 17 Des 2026): semua kanji dari 18 kata hari itu + katakana baru (シャツ, レジ), satu halaman per huruf."""
import sys, os, json, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ja1217_v_data import V
ROOT = '/home/claude/vocab-1'
OUT = ROOT + '/vocab-29/2026-12/vocab-29_kamis_17_12_2026_tulis.pdf'
# bacaan kanji (On / Kun, romaji; vokal panjang ditulis ou/uu seperti di kelas) dan arti; ditulis sendiri, dicek dengan pengetahuan sendiri (JMdict/Kanjidic tak dapat diunduh dari sesi ini)
KANJI = {
 '買': ('bai', 'ka(u)', 'membeli'), '店': ('ten', 'mise', 'toko'), '物': ('butsu, motsu', 'mono', 'benda; barang'),
 '金': ('kin', 'kane', 'uang; emas'), '財': ('zai, sai', '—', 'harta; kekayaan'), '布': ('fu', 'nuno', 'kain'),
 '円': ('en', 'maru(i)', 'yen; bulat'), '千': ('sen', 'chi', 'seribu'), '安': ('an', 'yasu(i)', 'murah; tenteram'),
 '高': ('kou', 'taka(i)', 'tinggi; mahal'), '欲': ('yoku', 'ho(shii)', 'ingin; berhasrat'), '全': ('zen', 'matta(ku)', 'seluruh; semua'),
 '部': ('bu', '—', 'bagian'), '新': ('shin', 'atara(shii)', 'baru'), '服': ('fuku', '—', 'pakaian'),
 '靴': ('ka', 'kutsu', 'sepatu'), '色': ('shoku, shiki', 'iro', 'warna'), '袋': ('tai', 'fukuro', 'kantong; tas'),
}
KATA = {'シ': 'shi', 'ャ': 'ya (kecil)', 'ツ': 'tsu', 'レ': 're', 'ジ': 'ji'}
order = []
for sf, *_ in V:
    for c in sf:
        if c in KANJI and c not in order:
            order.append(c)
kata = [c for c in 'シャツレジ' if c in KATA]
M = {}
for c in order:
    on, kun, arti = KANJI[c]
    words = ['%s %s = %s' % (v[0], v[2], v[3]) for v in V if c in v[0]]
    M[c] = {'kategori': 'kanji', 'baca': 'On: %s  /  Kun: %s' % (on, kun), 'arti': arti, 'contoh': '; '.join(words[:3])}
for c in kata:
    M[c] = {'kategori': 'katakana', 'bushu': '—', 'baca': KATA[c], 'arti': 'huruf katakana',
            'contoh': '; '.join('%s %s = %s' % (v[0], v[2], v[3]) for v in V if c in v[0])}
mp = '/tmp/ja1217_tulis_meta.json'
json.dump(M, open(mp, 'w', encoding='utf-8'), ensure_ascii=False)
subprocess.run([sys.executable, ROOT + '/tools/buat_lembar_tulis.py', 'ja', *order, *kata, '-o', OUT, '--meta', mp], check=True)
print(len(order), 'kanji:', ''.join(order), '| katakana:', ''.join(kata))
