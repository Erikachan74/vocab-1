"""Audio baru review-6 (Jepang): VOICEVOX:四国めたん (style 2). Teks sintesis ditulis dalam kana agar bacaan pasti benar."""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
import vv
from vv import say, sil, save_mp3, METAN

OUT = '/home/claude/vocab-1/review-6/2026-12/audio'
os.makedirs(OUT, exist_ok=True)
PIECES = []     # (teks diucapkan, file) untuk cek ASR


def S(t):
    a = say(t, METAN); PIECES.append(t); return a


def seq(*parts):
    return np.concatenate([p if not isinstance(p, (int, float)) else sil(p) for p in parts])

# kata -> (teks kana untuk TTS, kalimat contoh kana)
W = [
 ('はじめまして', 'はじめまして。わたしは さとうです。'),
 ('ありがとうございます', 'せんせい、ありがとうございます。'),
 ('にほんじん', 'たなかさんは にほんじんです。'),
 ('じゅぎょう', 'じゅぎょうは くじです。'),
 ('しちじ', 'いま しちじです。'),
 ('くじはん', 'じゅぎょうは くじはんです。'),
 ('じゅうにじ', 'いま じゅうにじです。'),
 ('ごご', 'ごご さんじです。'),
]
# file kata: kata, 1 s, kalimat, 2,5 s, kata, 2 s
for i, (w, k) in enumerate(W, 1):
    save_mp3(seq(S(w + '。'), 1.0, S(k), 2.5, S(w + '。'), 2.0), '%s/r6-ja-w%02d.mp3' % (OUT, i))
# semua: tiap kata + kalimat + jeda
parts = []
for w, k in W:
    parts += [S(w + '。'), 0.8, S(k), 2.0]
save_mp3(seq(*parts), OUT + '/r6-ja-semua.mp3')
# pasangan bunyi mirip
PAIRS = [
 [('くじ', 'じゅぎょうは くじです。'), ('じゅうじ', 'じゅぎょうは じゅうじです。')],
 [('がくせい', 'わたしは がくせいです。'), ('せんせい', 'たなかさんは せんせいです。')],
 [('こんにちは', 'さくらさん、こんにちは。'), ('こんばんは', 'さくらさん、こんばんは。')],
]
for i, pr in enumerate(PAIRS, 1):
    (a, ak), (b, bk) = pr
    save_mp3(seq(S(a + '。'), 1.0, S(ak), 1.5, S(b + '。'), 1.0, S(bk), 2.5, S(a + '。'), 2.0, S(b + '。'), 2.0), '%s/r6-ja-pair%d.mp3' % (OUT, i))
# tabel bunyi: narator + contoh 2x (jeda 2 detik) + kontras
F = {
 1: ('ながい おとに ちゅういしましょう。', [('おはよう', 2), ('ありがとう', 2), ('おばさん', 2), ('おばあさん', 2)]),
 2: ('ん は ひとつぶんの おとです。', [('こんにちは', 2), ('さんじ', 2), ('はん', 2)]),
 3: ('よじ、しちじ、くじ。とくべつな よみかたです。', [('よじ', 2), ('しちじ', 2), ('くじ', 2)]),
 4: ('にごる おとと、にごらない おと。', [('ごご', 2), ('ここ', 2)]),
 5: ('ちいさい っ は、ひとつぶん とまります。', [('きって', 2), ('きて', 2)]),
 6: ('じょしの は は、わと よみます。', [('こんにちは', 2), ('わたしは がくせいです', 2), ('はじめまして', 2)]),
}
for n, (narr, ws) in F.items():
    parts = [S(narr), 1.2]
    for w, _ in ws:
        t = w if w.endswith('。') else w + '。'
        parts += [S(t), 2.0, S(t), 2.0]
    if n == 1: parts += [S('おばさん。 おばあさん。'), 1.5]       # kontras pendek-panjang
    if n == 4: parts += [S('ごご。 ここ。'), 1.5]
    if n == 5: parts += [S('きって。 きて。'), 1.5]
    save_mp3(seq(*parts), '%s/r6-ja-fitur%d.mp3' % (OUT, n))
json.dump(PIECES, open('/tmp/w/pieces_ja.json', 'w'), ensure_ascii=False)
print('selesai', len(PIECES), 'potongan')
