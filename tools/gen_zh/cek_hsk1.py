"""Cek karakter hanzi di halaman terhadap daftar HSK 1 (krmanik/HSK-3.0 2025). Cetak karakter di luar hsk1 beserta konteks."""
import sys, re, json
d = json.load(open('/tmp/hsk/New HSK (2025)/hsk_all_words.json'))
ch1 = set(''.join(d['hsk1']))
ch2 = set(''.join(d['hsk2']))
extra = set(sys.argv[2].split(',')) if len(sys.argv) > 2 else set()
bad = 0
for path in sys.argv[1].split(','):
    s = open(path, encoding='utf-8').read()
    s = re.sub(r'<style.*?</style>', '', s, flags=re.S); s = re.sub(r'<link[^>]*>', '', s)
    seen = {}
    for m in re.finditer(r'[一-鿿]', s):
        c = m.group()
        if c not in ch1 and c not in extra and c not in seen:
            seen[c] = s[max(0, m.start() - 15):m.end() + 15].replace('\n', ' ')
    for c, ctx in seen.items():
        print(path.split('/')[-1], c, 'HSK2' if c in ch2 else 'LUAR', ctx); bad += 1
print('karakter di luar HSK1:', bad)
