"""Lembar tulis Vocab-49 Jepang (Kamis 31 Des 2026): semua kanji dari 18 kata hari itu (tidak ada katakana baru), satu halaman per huruf."""
import sys, os, json, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ja1231_v_data import V
ROOT = '/tmp/vocab-ja'
OUT = ROOT + '/vocab-49/2026-12/vocab-49_kamis_31_12_2026_tulis.pdf'
# bacaan kanji (On / Kun, romaji; vokal panjang ditulis ou/uu seperti di kelas) dan arti; ditulis sendiri, dicek dengan pengetahuan sendiri (JMdict/Kanjidic tak dapat diunduh dari sesi ini)
KANJI = {
 '正': ('sei, shou', 'tada(shii), masa', 'benar; tepat'), '月': ('getsu, gatsu', 'tsuki', 'bulan; bulan (kalender)'), '大': ('dai, tai', 'oo(kii)', 'besar'),
 '今': ('kon, kin', 'ima', 'sekarang; kini'), '年': ('nen', 'toshi', 'tahun'), '来': ('rai', 'ku(ru), ki(masu)', 'datang; yang akan datang'),
 '去': ('kyo, ko', 'sa(ru)', 'pergi; lalu'), '新': ('shin', 'atara(shii), nii', 'baru'), '休': ('kyuu', 'yasu(mu)', 'istirahat; libur'),
 '家': ('ka, ke', 'ie, uchi', 'rumah; keluarga'), '族': ('zoku', '—', 'suku; keluarga; kerabat'), '神': ('shin, jin', 'kami', 'dewa; kami'),
 '社': ('sha', 'yashiro', 'kuil; perusahaan'), '初': ('sho', 'hatsu, haji(me), ui', 'pertama; awal'), '詣': ('kei', 'mou(deru)', 'berziarah; mengunjungi'),
 '賀': ('ga', '—', 'ucapan selamat'), '状': ('jou', '—', 'surat; keadaan'), '玉': ('gyoku', 'tama', 'bola; permata'),
 '書': ('sho', 'ka(ku)', 'menulis'), '出': ('shutsu', 'da(su), de(ru)', 'keluar; mengeluarkan'), '越': ('etsu', 'ko(su), ko(shi)', 'melewati; melampaui'),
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
mp = '/tmp/vocabwork/ja1231_tulis_meta.json'
json.dump(M, open(mp, 'w', encoding='utf-8'), ensure_ascii=False)
subprocess.run([sys.executable, ROOT + '/tools/buat_lembar_tulis.py', 'ja', *order, *kata, '-o', OUT, '--meta', mp], check=True)
print(len(order), 'kanji:', ''.join(order), '| katakana:', ''.join(kata))
