"""Bangun Listening-20 (Jepang JLPT N5, Kamis 10 Des 2026): 20 soal. Cangkang HTML/JS dari listening-13 (Mandarin 20 soal)."""
import sys, os, re, json, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ja1208_lib as L
from ja1208_lib import esc_attr, auto_tr, inl, Sent
import ja1210_l_data as D
S = D.S
ROOT = '/home/claude/vocab-1'
OUT = ROOT + '/listening-20/2026-12/listening-20_kamis_10_12_2026.html'
LET = 'ABCD'
NAMES = ['Cerita 1', 'Cerita 2', 'Cerita 3']


def plain_ex(sent, tr): return '%s (%s) = %s' % (sent.jp, sent.ro, tr)


def qb(i, q):
    why_h, why_p = [], []
    for reason, es, et in q['why']:
        e = S(es)
        why_p.append('%s Contoh: %s' % (inl(reason, False), plain_ex(e, et)))
        why_h.append('%s Contoh: <span class="exj">%s</span> (%s) = %s' % (inl(reason), e.glyph(), e.ro, auto_tr(e, et)))
    ans = q['ans']
    e_ok = S(q['why'][ans][1]); t_ok = q['why'][ans][2]
    e2 = S(q['ex2'][0]); t2 = q['ex2'][1]
    ob = ''.join('<button type="button" class="o" data-i="%d"><span class="L">%s</span><span class="ot zhq">%s</span></button>' % (k, LET[k], S(o).glyph()) for k, o in enumerate(q['opts']))
    qs = S(q['q'])
    return ('<div class="qb" data-why="%s" data-whyh="%s" data-ans="%d"><p class="qline zhq"><span class="qn" lang="id">Soal %d</span><span class="qx">%s<br><span class="ir tr" lang="id">%s</span></span></p>'
            '<div class="opts" style="padding-left:0">%s</div><span class="res" aria-live="polite" lang="id">Belum dijawab</span>'
            '<div class="qa" lang="id" hidden><span class="chip">Jenis soal: %s</span><div class="blk mine" hidden><p class="pill">Kenapa pilihanmu salah</p><p class="minetx"></p></div>'
            '<div class="blk"><p class="pill">Jawaban benar</p><p>%s</p></div>'
            '<div class="blk"><p class="pill">Contoh</p><ul><li><span class="exj">%s</span> (%s) = %s</li><li><span class="exj">%s</span> (%s) = %s</li></ul></div>'
            '<div class="blk"><p class="pill">Tip</p><ul><li>%s</li><li>%s</li></ul></div></div></div>') % (
        esc_attr(json.dumps(why_p, ensure_ascii=False)), esc_attr(json.dumps(why_h, ensure_ascii=False)), ans, i + 1, qs.glyph(), html.escape(q['qtr']), ob, q['kind'],
        inl(q['right']), e_ok.glyph(), e_ok.ro, auto_tr(e_ok, t_ok), e2.glyph(), e2.ro, auto_tr(e2, t2), inl(q['tips'][0]), inl(q['tips'][1]))


def cards():
    h = ''; n = 0
    GROUPS = [('s%d' % (i + 1), D.Q[i * 5:(i + 1) * 5]) for i in range(3)] + [('d%d' % (i + 1), [D.Q[15 + i]]) for i in range(5)]
    for gi, (gid, qs) in enumerate(GROUPS):
        if gid.startswith('s'):
            sid, title, tid, spk, desc, ss = D.STORIES[gi]
            head = 'Bagian A · %s: %s' % (NAMES[gi], tid)
            sub = '%s Audio: narator membuka, cerita diputar dua kali dengan jeda antarkalimat, lalu lima pertanyaan dibacakan (pilihan jawaban dibacakan いちばん, にばん, さんばん, よんばん = A, B, C, D).' % desc
            jt = S(title).glyph()
        else:
            k = int(gid[1]) - 1
            sid, title, tid, desc, ls = D.DIALOGS[k]
            head = 'Bagian B · Dialog %d: %s' % (k + 1, tid)
            sub = '%s Dialog 2-4 baris diputar dua kali, lalu satu pertanyaan dibacakan.' % desc
            jt = S(title).glyph()
        f = 'audio/l20-ja-%s.mp3' % gid
        body = ''.join(qb(n + j, q) for j, q in enumerate(qs)); n += len(qs)
        h += ('<div class="card quizbox2"><header><h2 lang="id">%s</h2><p class="zhq">%s</p><p class="sub" lang="id">%s</p></header>'
              '<audio controls preload="metadata" src="%s"></audio><p class="sub" lang="id"><a href="%s" download>Unduh mp3</a></p>%s</div>') % (html.escape(head), jt, inl(html.escape(sub)), f, f, body)
    return h


def transcript():
    h = ''
    for gi, (sid, title, tid, spk, desc, ss) in enumerate(D.STORIES):
        h += '<h4 lang="id">Cerita %d · %s</h4><div class="turns">' % (gi + 1, html.escape(tid))
        for a, b in ss:
            s = S(a)
            h += '<div class="turn %s"><div class="who"></div><div class="say zhq">%s<br><span class="ir tr" lang="id">%s</span></div></div>' % ('m' if spk == 'm' else 'l', s.glyph(), auto_tr(s, b))
        h += '</div>'
    for k, (sid, title, tid, desc, ls) in enumerate(D.DIALOGS):
        h += '<h4 lang="id">Dialog %d · %s</h4><div class="turns">' % (k + 1, html.escape(tid))
        for who, name, a, b in ls:
            s = S(a)
            h += '<div class="turn %s"><div class="who">%s</div><div class="say zhq">%s<br><span class="ir tr" lang="id">%s</span></div></div>' % ('m' if who == 'm' else 'l', S(name).glyph(), s.glyph(), auto_tr(s, b))
        h += '</div>'
    return h


def grammar():
    def art(head, mean, exs, note):
        e = ''.join('<div class="exl"><div class="zhq">%s</div><div class="gloss" lang="id">%s</div></div>' % (S(s).glyph(), auto_tr(S(s), t)) for s, t in exs)
        return '<article class="gp"><h4 class="gph">%s</h4><p class="mean" lang="id">%s</p><div class="exs">%s</div><p class="note" lang="id">%s</p></article>' % (S(head).glyph(), inl(mean), e, inl(note))
    def fs(f, ft, c, ct):
        return 'Formal: <span class="exj">%s</span> (%s) = %s. Sehari-hari: <span class="exj">%s</span> (%s) = %s.' % (S(f).glyph(), S(f).ro, ft.rstrip('.'), S(c).glyph(), S(c).ro, ct.rstrip('.'))
    a1 = art('〜 で 行きます', 'Alat transportasi: Kendaraan + {で} (de) + {行きます} (ikimasu) = pergi dengan ~. {で} menandai alat atau cara. Naik ke kendaraan: {に 乗ります} (ni norimasu); turun: {を 降ります} (o orimasu).',
        [('バス で おばあさん の 家 へ 行きます 。', 'Aku pergi ke rumah nenek naik bus.'), ('電車 で あさくさ へ 行きます 。', 'Aku pergi ke Asakusa naik kereta.'), ('私 は 車 で 行きます 。', 'Aku pergi naik mobil.'), ('五番 の バス に 乗ります 。', 'Aku naik bus nomor lima.')],
        fs('電車 で 行きます 。', 'Aku pergi naik kereta.', '電車 で 行く 。', 'Pergi naik kereta (bentuk biasa).') + ' Berjalan kaki memakai {歩いて} (aruite), bukan {で}.')
    a2 = art('〜 は どこ です か / 〜 の 隣 に あります', 'Menanyakan dan menyebut letak: {どこ} (doko) = di mana. Jawab dengan posisi relatif: {前} (mae) depan, {隣} (tonari) sebelah, {後ろ} (ushiro) belakang. {に あります} (ni arimasu) = ada di ~.',
        [('ホテル は どこ です か 。', 'Hotel di mana?'), ('ホテル は 銀行 の 隣 です 。', 'Hotel ada di sebelah bank.'), ('駅 の 前 に 交番 が あります 。', 'Di depan stasiun ada pos polisi.'), ('郵便局 は 銀行 の 隣 に あります 。', 'Kantor pos ada di sebelah bank.')],
        fs('すみません 、 駅 は どこ です か 。', 'Permisi, stasiun di mana?', '駅 、 どこ ？', 'Stasiun di mana?') + ' Jangan tertukar {前} (depan) dan {隣} (sebelah).')
    a3 = art('〜 から 〜 まで', 'Dari tempat awal sampai tempat tujuan: {A から B まで}. Lama waktu: angka + {分} (fun/pun). Contoh: {しぶや から あさくさ まで 電車 で 三十五分 です}. {まで に} = sebelum (batas waktu).',
        [('しぶや から あさくさ まで 三十五分 です 。', 'Dari Shibuya sampai Asakusa tiga puluh lima menit.'), ('ここ から 歩いて 五分 です 。', 'Dari sini berjalan kaki lima menit.'), ('郵便局 は 四時 まで です 。', 'Kantor pos buka sampai jam empat.'), ('あさくさ まで 二まい ください 。', 'Dua tiket sampai Asakusa, tolong.')],
        fs('駅 から 家 まで 十分 です 。', 'Dari stasiun sampai rumah sepuluh menit.', '駅 から 家 まで 十分 。', 'Stasiun ke rumah sepuluh menit.') + ' Bunyi {分}: {五分} gofun, {十分} juppun, {三十五分} sanjuugofun.')
    a4 = art('角 を 右 に 曲がります', 'Petunjuk jalan: {まっすぐ 行きます} (lurus), {角 を 右 / 左 に 曲がります} (belok kanan / kiri di sudut). Tempat yang dilewati memakai {を}; arah memakai {に}. Urutan: {一つ目} (hitotsume) pertama, {二つ目} (futatsume) kedua.',
        [('まっすぐ 行きます 。', 'Jalan lurus.'), ('二つ目 の 角 を 右 に 曲がります 。', 'Belok kanan di sudut kedua.'), ('交番 の 左 です 。', 'Di sebelah kiri pos polisi.'), ('郵便局 は 近い です 。', 'Kantor pos dekat.')],
        fs('二つ目 の 角 を 右 に 曲がります 。', 'Belok kanan di sudut kedua.', '二つ目 の 角 を 右 に 曲がる 。', 'Belok kanan di sudut kedua (bentuk biasa).') + ' Lawan {近い} (dekat) adalah {遠い} (jauh).')
    return a1 + a2 + a3 + a4


VOC = [  # (token dsl, arti, catatan)
 ('電車', 'kereta (listrik)', 'kata tema hari ini'), ('駅', 'stasiun', 'kata tema hari ini'), ('バス', 'bus', 'kata tema hari ini'), ('切符', 'tiket', 'kata tema hari ini'), ('右', 'kanan', 'kata tema hari ini'), ('左', 'kiri', 'kata tema hari ini'),
 ('まっすぐ', 'lurus', 'kata tema hari ini'), ('道', 'jalan', 'kata tema hari ini'), ('近い', 'dekat', 'kata tema hari ini'), ('遠い', 'jauh', 'kata tema hari ini'), ('隣', 'sebelah', 'kata tema hari ini'), ('角', 'sudut; tikungan', 'kata tema hari ini'),
 ('交番', 'pos polisi', 'kata tema hari ini'), ('乗ります', 'naik (kendaraan)', 'kata tema hari ini'), ('降ります', 'turun (dari kendaraan)', 'kata tema hari ini'),
 ('郵便局', 'kantor pos', 'tambahan'), ('銀行', 'bank', 'tambahan'), ('手紙', 'surat', 'tambahan'), ('歩いて', 'berjalan kaki', 'tambahan'), ('曲がります', 'belok', 'tambahan'), ('どこ', 'di mana', 'tambahan'),
 ('二まい', 'dua lembar (tiket)', 'tambahan'), ('三十五分', 'tiga puluh lima menit', 'tambahan'), ('二百六十円', 'dua ratus enam puluh yen', 'tambahan'), ('もう', 'sudah; lagi', 'tambahan'), ('次', 'berikutnya', 'tambahan'),
 ('車', 'mobil', 'tambahan'), ('遅い', 'lambat; terlambat', 'tambahan'), ('やさしい', 'baik hati', 'tambahan'), ('まだ', 'belum', 'tambahan'),
]


def vocab_table():
    rows = ''
    for dsl, ar, note in VOC:
        s = S(dsl)
        c = next((t['col'] for t in s.toks if t['col']), 1)
        rows += '<tr><td class="w">%s</td><td class="mn" lang="id"><span class="hw w%d">%s</span> (%s)</td></tr>' % (s.glyph(), c, html.escape(ar), note)
    return '<div class="tw"><table><thead><tr><th>Kata (bacaan di bawah)</th><th>Arti</th></tr></thead><tbody>%s</tbody></table></div>' % rows


CSS_EXTRA = """
.blk[hidden]{display:none}.nofur .f{display:none}.notr .tr{display:none}.tools{display:flex;gap:8px;flex-wrap:wrap}
.f{font-size:.55em;line-height:1.1;color:var(--muted);font-weight:500;min-height:1.1em;white-space:nowrap}
.p .pr{display:block}
.inl{display:inline-block;vertical-align:bottom;margin:0 2px}.inl .g{margin-block:0}.inl .h{font-size:1.05em}
.exj{display:inline-block;vertical-align:bottom}
.g.w1 .f,.g.w2 .f,.g.w3 .f,.g.w4 .f,.g.w5 .f,.g.w6 .f,.g.w7 .f{color:inherit}
.g.w1 .f{color:var(--hl1)}.g.w2 .f{color:var(--hl2)}.g.w3 .f{color:var(--hl3)}.g.w4 .f{color:var(--hl4)}.g.w5 .f{color:var(--hl5)}.g.w6 .f{color:var(--hl6)}.g.w7 .f{color:var(--hl7)}
.g[class*=" w"] .f{font-weight:600}
@media print{.f{display:block!important}.quizbox2>header{break-after:avoid}.quizbox2>audio,.quizbox2>p{break-after:avoid}}
"""


def build():
    s = open(ROOT + '/listening-13/2026-12/listening-13_senin_7_12_2026.html', encoding='utf-8').read()
    s = s.replace('l13-zh', 'l20-ja').replace('lang="zh-Hans"', 'lang="ja"')
    s = re.sub(r'<title>.*?</title>', '<title>Listening 20 Short Conversation · Jepang JLPT N5</title>', s, count=1)
    a = s.index('<main class="wrap">'); b = s.index('</main>')
    sub = 'Fase 1, Kamis 10 Desember 2026. Format 20 soal: Bagian A tiga cerita berbeda (lima soal per cerita: tiga tersurat, dua tersirat), Bagian B lima dialog singkat (satu soal per dialog). Tema: naik kereta dan bus serta bertanya arah di tempat yang berbeda-beda (JLPT N5).'
    head = ('<main class="wrap">\n  <div style="display:flex;flex-direction:column;gap:10px">\n    <h1>Listening 20: Short Conversation · Jepang JLPT N5</h1>\n    <p class="sub" lang="id">%s</p>\n'
            '    <ol class="how" lang="id">\n      <li>Putar audio tiap kartu (cerita dan dialog diputar dua kali), lalu jawab soalnya. Boleh diputar ulang.</li>\n'
            '      <li>Setelah menjawab, pembahasan terbuka: alasan pilihanmu bila salah, jawaban benar, contoh, dan tip. Skor dihitung dari 20. Transkrip, grammar, dan vocabulary terbuka setelah semua soal dijawab.</li>\n'
            '      <li>Bacaan romaji selalu ada di bawah tiap teks Jepang; furigana (di atas kanji) bisa dimatikan.</li>\n    </ol>\n'
            '    <div class="tools"><button type="button" class="btn" data-tog="nofur" data-l="Furigana" aria-pressed="true">Furigana: On</button><button type="button" class="btn" data-tog="notr" data-l="Terjemahan" aria-pressed="true">Terjemahan: On</button></div>\n  </div>\n') % sub
    pack = ('<section class="pack ja-r" id="l20-ja" lang="ja">' + cards() +
            '<div class="card"><div class="bar"><span class="score" aria-live="polite" lang="id">Belum dijawab</span><span style="display:flex;gap:8px;flex-wrap:wrap"><button type="button" class="btn peek" lang="id">Lihat semua pembahasan</button><button type="button" class="btn reset" lang="id">Ulangi</button></span></div></div>'
            '<div class="shared" hidden><div class="card"><h3 lang="id">Transkrip</h3>' + transcript() + '</div>'
            '<div class="card"><h3 lang="id">Grammar</h3><div class="exs" style="gap:12px">' + grammar() + '</div></div>'
            '<div class="card"><h3 lang="id">Vocabulary</h3>' + vocab_table() + '</div></div></section>\n'
            '<p class="sub" lang="id" style="font-size:.85rem">Acuan: pola JLPT N5 (partikel で/に/を/から/まで, bentuk ます, posisi, angka dan waktu). Kata di luar kosakata kelas Jepang sebelumnya diberi catatan “tambahan” di tabel vocabulary. Audio: Kokoro TTS, suara bawaan jf_alpha / jm_kumo (lewat misaki), dicek dengan ASR SenseVoice; kelas dibuat dengan bantuan Claude.</p>\n')
    s = s[:a] + head + pack + s[b:]
    s = s.replace('</style>', CSS_EXTRA + '</style>', 1)
    s = s.replace("var ok=false; packs.forEach(function(p){ if(p.id===id) ok=true; });", "var ok=false; packs.forEach(function(p){ if(p.id===id) ok=true; });")
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    open(OUT, 'w', encoding='utf-8').write(s)
    print('ok', OUT, len(s))


if __name__ == '__main__':
    build()
