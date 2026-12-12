"""Audio baru review-10 (Jepang, Minggu 13 Des 2026): VOICEVOX:四国めたん (style 2; kelas bernomor genap). Teks sintesis ditulis dalam kana agar bacaan pasti benar."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import vv
from vv import say, sil, save_mp3, METAN

OUT = '/home/claude/vocab-1/review-10/2026-12/audio'
os.makedirs(OUT, exist_ok=True)
os.makedirs('/tmp/w', exist_ok=True)
PIECES = []


def S(t):
    a = say(t, METAN); PIECES.append(t); return a


def seq(*parts):
    return np.concatenate([p if not isinstance(p, (int, float)) else sil(p) for p in parts])

W = [
 ('コーヒー', 'コーヒーを ください。'),
 ('おいしい', 'ごはんは おいしいです。'),
 ('きっぷ', 'きっぷを ください。'),
 ('まっすぐ', 'まっすぐ いきます。'),
 ('でんしゃ', 'でんしゃに のります。'),
 ('こうばん', 'こうばんで みちを ききます。'),
 ('ゆうびんきょく', 'ゆうびんきょくは ぎんこうの となりです。'),
 ('レストラン', 'ここは レストランです。'),
]
for i, (w, k) in enumerate(W, 1):
    save_mp3(seq(S(w + '。'), 1.0, S(k), 2.5, S(w + '。'), 2.0), '%s/r10-ja-w%02d.mp3' % (OUT, i))
parts = []
for w, k in W:
    parts += [S(w + '。'), 0.8, S(k), 2.0]
save_mp3(seq(*parts), OUT + '/r10-ja-semua.mp3')
PAIRS = [
 [('ひとつ', 'コーヒーを ひとつ ください。'), ('ふたつ', 'コーヒーを ふたつ ください。')],
 [('たべます', 'パンを たべます。'), ('のみます', 'コーヒーを のみます。')],
 [('のります', 'バスに のります。'), ('おります', 'えきで バスを おります。')],
]
for i, pr in enumerate(PAIRS, 1):
    (a, ak), (b, bk) = pr
    save_mp3(seq(S(a + '。'), 1.0, S(ak), 1.5, S(b + '。'), 1.0, S(bk), 2.5, S(a + '。'), 2.0, S(b + '。'), 2.0), '%s/r10-ja-pair%d.mp3' % (OUT, i))
F = {
 1: ('ながい おとに ちゅういしましょう。', ['コーヒー', 'こうばん', 'とおい', 'おいしい'], None),
 2: ('ちいさい っ は、ひとつぶん とまります。', ['きっぷ', 'まっすぐ'], 'きっぷ。 きふ。'),
 3: ('ん は ひとつぶんの おとです。', ['でんしゃ', 'ぎんこう', 'パン'], None),
 4: ('ちいさい や ゆ よ は、まえの もじと ひとつに なります。', ['でんしゃ', 'ゆうびんきょく'], None),
 5: ('つと ふの おとに ちゅういしましょう。', ['ひとつ', 'ふたつ'], None),
 6: ('ぶんの は は わ、を は お、へ は え と よみます。', ['わたしは コーヒーを のみます', 'えきへ いきます', 'えきは どこですか'], None),
}
for n, (narr, ws, con) in F.items():
    parts = [S(narr), 1.2]
    for w in ws:
        t = w + '。'
        parts += [S(t), 2.0, S(t), 2.0]
    if con: parts += [S(con), 1.5]
    save_mp3(seq(*parts), '%s/r10-ja-fitur%d.mp3' % (OUT, n))
json.dump(PIECES, open('/tmp/w/pieces_ja13.json', 'w'), ensure_ascii=False)
print('selesai', len(PIECES), 'potongan')
