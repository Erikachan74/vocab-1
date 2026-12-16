"""Bangun Listening-30 (Jepang JLPT N5, Kamis 17 Des 2026): 20 soal. Cangkang HTML/JS dari listening-13 (Mandarin 20 soal)."""
import sys, os, re, json, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ja1208_lib as L
from ja1208_lib import esc_attr, auto_tr, inl, Sent
import ja1217_l_data as D
S = D.S
ROOT = '/home/claude/vocab-1'
OUT = ROOT + '/listening-30/2026-12/listening-30_kamis_17_12_2026.html'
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
        f = 'audio/l30-ja-%s.mp3' % gid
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
    a1 = art('〜 は いくら です か', 'Menanyakan harga: {～ は いくら です か} (ikura desu ka). Jawaban: {～ 円 です} (en desu). Benda ditunjuk dengan {この} (ini, dekat penutur), {その} (itu, dekat lawan bicara), {あの} (itu, jauh dari keduanya).',
        [('この りんご は いくら です か 。', 'Apel ini berapa harganya?'), ('おにぎり は 一つ 百五十円 です 。', 'Onigiri satu buah 150 yen.'), ('全部 で 四百三十円 です 。', 'Semuanya 430 yen.'), ('三つ で 二百円 です 。', 'Tiga buah 200 yen.')],
        fs('この 服 は いくら です か 。', 'Pakaian ini berapa harganya?', 'これ 、 いくら ？', 'Ini berapa?') + ' Satuan uang {円} (en) diletakkan setelah angka tanpa spasi: {二千円}. Bunyi berubah: {三百} sanbyaku, {六百} roppyaku, {八百} happyaku, {三千} sanzen, {八千} hassen.')
    a2 = art('〜 を ください / 〜 を 買います', 'Meminta atau membeli: {～ を ください} (o kudasai) = “tolong beri saya ~”. Dengan hitungan benda: {三つ ください} (tolong tiga). {～ を 買います} = membeli ~. Hitungan umum: {一つ} hitotsu, {二つ} futatsu, {三つ} mittsu.',
        [('じゃ 、 三つ ください 。', 'Kalau begitu, tolong tiga.'), ('これ を ください 。', 'Tolong yang ini.'), ('私 は おにぎり を 二つ 買います 。', 'Aku membeli dua onigiri.'), ('ぼく は 青い シャツ を 買います 。', 'Aku membeli kemeja biru.')],
        fs('この 靴 を ください 。', 'Tolong sepatu ini.', 'これ 、 ください 。', 'Yang ini, ya.') + ' Jumlah ditaruh sebelum kata kerja atau setelah partikel: {おにぎり を 二つ 買います}, bukan {二つ を}.')
    a3 = art('〜 が 欲しい です / 〜 い です が 、 〜 い です', 'Ingin punya benda: {～ が 欲しい です} (ga hoshii desu). Membandingkan dua sifat dengan {が} (tetapi): {安い です が 、 小さい です} = “murah, tetapi kecil”. Kata sifat い: {高い} mahal, {安い} murah, {大きい} besar, {小さい} kecil, {新しい} baru, {古い} lama.',
        [('新しい シャツ が 欲しい です 。', 'Aku ingin kemeja baru.'), ('青い シャツ は 安い です が 、 小さい です 。', 'Kemeja biru murah, tapi kecil.'), ('ちょっと 高い です ね 。', 'Agak mahal, ya.'), ('もっと 安い の は ありません か 。', 'Apakah tidak ada yang lebih murah?')],
        fs('新しい 靴 が 欲しい です 。', 'Aku ingin sepatu baru.', '新しい 靴 、 欲しい 。', 'Pengin sepatu baru.') + ' Benda yang diinginkan memakai {が}, bukan {を}. {ちょっと} melunakkan: {ちょっと 高い です} = agak mahal.')
    return a1 + a2 + a3


VOC = [  # (token dsl, arti, catatan)
 ('買います', 'membeli', 'kata tema hari ini'), ('店', 'toko', 'kata tema hari ini'), ('安い', 'murah', 'kata tema hari ini'), ('高い', 'mahal; tinggi', 'kata tema hari ini'), ('お金', 'uang', 'kata tema hari ini'),
 ('財布', 'dompet', 'kata tema hari ini'), ('全部', 'semuanya', 'kata tema hari ini'), ('新しい', 'baru', 'kata tema hari ini'), ('服', 'pakaian', 'kata tema hari ini'), ('靴', 'sepatu', 'kata tema hari ini'),
 ('色', 'warna', 'kata tema hari ini'), ('欲しい', 'ingin (punya)', 'kata tema hari ini'), ('大きい', 'besar', 'kata tema hari ini'), ('小さい', 'kecil', 'kata tema hari ini'), ('払います', 'membayar', 'tambahan'),
 ('おにぎり', 'onigiri', 'tambahan'), ('弁当', 'bento', 'tambahan'), ('シャツ', 'kemeja', 'tambahan'), ('レジ', 'kasir', 'tambahan'), ('袋', 'kantong', 'tambahan'),
 ('おつり', 'uang kembalian', 'tambahan'), ('赤い', 'merah', 'tambahan'), ('青い', 'biru', 'tambahan'), ('薬', 'obat', 'tambahan'), ('りんご', 'apel', 'tambahan'),
 ('同じ', 'sama', 'tambahan'), ('値段', 'harga', 'tambahan'), ('いつも', 'selalu', 'tambahan'),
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
    s = s.replace('l13-zh', 'l30-ja').replace('lang="zh-Hans"', 'lang="ja"')
    s = re.sub(r'<title>.*?</title>', '<title>Listening 30 Short Conversation · Jepang JLPT N5</title>', s, count=1)
    a = s.index('<main class="wrap">'); b = s.index('</main>')
    sub = 'Fase 1, Kamis 17 Desember 2026. Format 20 soal: Bagian A tiga cerita berbeda (lima soal per cerita: tiga tersurat, dua tersirat), Bagian B lima dialog singkat (satu soal per dialog). Tema: belanja di toko dan konbini (makan siang di konbini, kemeja di toko pakaian, dompet tertinggal di supermarket, kios buah, toko sepatu, apotek, toko roti, toko oleh-oleh) (JLPT N5).'
    head = ('<main class="wrap">\n  <div style="display:flex;flex-direction:column;gap:10px">\n    <h1>Listening 30: Short Conversation · Jepang JLPT N5</h1>\n    <p class="sub" lang="id">%s</p>\n'
            '    <ol class="how" lang="id">\n      <li>Putar audio tiap kartu (cerita dan dialog diputar dua kali), lalu jawab soalnya. Boleh diputar ulang.</li>\n'
            '      <li>Setelah menjawab, pembahasan terbuka: alasan pilihanmu bila salah, jawaban benar, contoh, dan tip. Skor dihitung dari 20. Transkrip, grammar, dan vocabulary terbuka setelah semua soal dijawab.</li>\n'
            '      <li>Bacaan romaji selalu ada di bawah tiap teks Jepang; furigana (di atas kanji) bisa dimatikan.</li>\n    </ol>\n'
            '    <div class="tools"><button type="button" class="btn" data-tog="nofur" data-l="Furigana" aria-pressed="true">Furigana: On</button><button type="button" class="btn" data-tog="notr" data-l="Terjemahan" aria-pressed="true">Terjemahan: On</button></div>\n  </div>\n') % sub
    pack = ('<section class="pack ja-r" id="l30-ja" lang="ja">' + cards() +
            '<div class="card"><div class="bar"><span class="score" aria-live="polite" lang="id">Belum dijawab</span><span style="display:flex;gap:8px;flex-wrap:wrap"><button type="button" class="btn peek" lang="id">Lihat semua pembahasan</button><button type="button" class="btn reset" lang="id">Ulangi</button></span></div></div>'
            '<div class="shared" hidden><div class="card"><h3 lang="id">Transkrip</h3>' + transcript() + '</div>'
            '<div class="card"><h3 lang="id">Grammar</h3><div class="exs" style="gap:12px">' + grammar() + '</div></div>'
            '<div class="card"><h3 lang="id">Vocabulary</h3>' + vocab_table() + '</div></div></section>\n'
            '<p class="sub" lang="id" style="font-size:.85rem">Acuan: pola JLPT N5 (いくら です か, ～ 円, ～ を ください, ～ つ, が 欲しい です, kata sifat い, が = tetapi). Kata di luar kosakata kelas Jepang sebelumnya diberi catatan “tambahan” di tabel vocabulary. Audio: Kokoro TTS, suara bawaan jf_alpha / jm_kumo (lewat misaki), dicek dengan ASR SenseVoice; kelas dibuat dengan bantuan Claude.</p>\n')
    s = s[:a] + head + pack + s[b:]
    s = s.replace('</style>', CSS_EXTRA + '</style>', 1)
    s = s.replace("var ok=false; packs.forEach(function(p){ if(p.id===id) ok=true; });", "var ok=false; packs.forEach(function(p){ if(p.id===id) ok=true; });")
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    open(OUT, 'w', encoding='utf-8').write(s)
    print('ok', OUT, len(s))


if __name__ == '__main__':
    build()
