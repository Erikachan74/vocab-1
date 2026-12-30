"""Bangun Listening-50 (Jepang JLPT N5, Selasa 29 Des 2026): 20 soal. Cangkang HTML/JS dari listening-13 (Mandarin 20 soal)."""
import sys, os, re, json, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ja1208_lib as L
from ja1208_lib import esc_attr, auto_tr, inl, Sent
import ja1231_l_data as D
S = D.S
ROOT = '/tmp/vocab-ja'
OUT = ROOT + '/listening-50/2026-12/listening-50_kamis_31_12_2026.html'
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
        esc_attr(json.dumps(why_p, ensure_ascii=False)), esc_attr(json.dumps(why_h, ensure_ascii=False)), ans, i + 1, qs.glyph(), html.escape(q['qtr']), ob, inl(q['kind']),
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
        f = 'audio/l50-ja-%s.mp3' % gid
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
    a1 = art('～ に 行きます', 'Menyatakan tujuan kegiatan: Kata benda kegiatan + {に} + {行きます}. Contoh: {初詣 に 行きます} (pergi hatsumoude), {旅行 に 行きます} (pergi berwisata), {買い物 に 行きます} (pergi berbelanja). Tempat tujuan ditandai {へ} atau {に}: {神社 へ 行きます}.',
        [('初詣 に 行きます 。', 'Aku pergi hatsumoude.'), ('旅行 に 行きます 。', 'Aku pergi berwisata.'), ('買い物 に 行きます 。', 'Aku pergi berbelanja.'), ('神社 へ 行きます 。', 'Aku pergi ke kuil.')],
        fs('あした 、 初詣 に 行きます 。', 'Besok aku pergi hatsumoude.', 'あした 、 初詣 、 行く 。', 'Besok aku pergi hatsumoude.') + ' Setelah kata benda kegiatan, {に} berarti “untuk ~”; setelah tempat, {へ} atau {に} berarti “ke ~”.')
    a2 = art('～ を もらいます', 'Menerima dan memberi: {A から B を もらいます} = menerima B dari A; {A に B を あげます} = memberi B kepada A. Contoh: {おじいさん から お年玉 を もらいます} (menerima otoshidama dari kakek). Pemberi ditandai {から} (atau {に}), benda ditandai {を}.',
        [('おじいさん から お年玉 を もらいます 。', 'Aku menerima otoshidama dari kakek.'), ('友だち から 手紙 を もらいます 。', 'Aku menerima surat dari temanku.'), ('友だち に 本 を あげます 。', 'Aku memberi buku kepada temanku.')],
        fs('おばあさん から おもち を もらいます 。', 'Aku menerima mochi dari nenek.', 'おばあさん に おもち もらった 。', 'Aku dapat mochi dari nenek.') + ' Pemberi ditandai {から}, bukan {を}.')
    a3 = art('九時 に 会います', 'Kata waktu yang menunjuk titik waktu memakai {に}: {一月 一日 に}, {十二時 に}, {九時 に}. Kata {今年} (tahun ini), {来年} (tahun depan), {去年} (tahun lalu) TIDAK memakai {に}: {来年 も 来て ください}.',
        [('九時 に 駅 で 会いましょう 。', 'Ayo bertemu di stasiun jam sembilan.'), ('十二時 に 新しい 年 です 。', 'Jam dua belas sudah tahun yang baru.'), ('今年 も よろしく おねがいします 。', 'Tahun ini pun mohon bantuannya.'), ('来年 も 来て ください 。', 'Tahun depan datanglah lagi.')],
        fs('去年 は 家 で 休みました 。', 'Tahun lalu aku istirahat di rumah.', '去年 は 家 で 休んだ 。', 'Tahun lalu aku istirahat di rumah.') + ' Jam dan tanggal: pakai に; 今年 / 来年 / 去年 / 今日 / 明日: tanpa に.')
    a4 = art('～ ません か', 'Mengajak dengan sopan: kata kerja stem + {ませんか} (maukah ~?) dan {ましょう} (ayo ~). Contoh: {初詣 に 行きません か}, lalu menentukan: {九時 に 会いましょう}. Jawaban setuju: {いい です ね}.',
        [('初詣 に 行きません か 。', 'Maukah kita pergi hatsumoude?'), ('いい です ね 。', 'Boleh, ya.'), ('駅 の 前 で 会いましょう 。', 'Ayo bertemu di depan stasiun.')],
        fs('一緒 に 行きません か 。', 'Maukah pergi bersama?', '一緒 に 行かない ？', 'Mau pergi bareng?') + ' ませんか lebih halus daripada ましょう karena memberi pilihan menolak.')
    return a1 + a2 + a3 + a4


VOC = [  # (token dsl, arti, catatan)
 ('お正月', 'tahun baru', 'tambahan'), ('大みそか', 'malam tahun baru (31 Desember)', 'tambahan'), ('神社', 'kuil Shinto', 'tambahan'), ('初詣', 'hatsumoude: kunjungan pertama ke kuil di tahun baru', 'tambahan'),
 ('年賀状', 'kartu ucapan tahun baru', 'tambahan'), ('お年玉', 'otoshidama: uang tahun baru untuk anak', 'tambahan'), ('おせち', 'osechi: masakan tahun baru', 'tambahan'), ('年越しそば', 'soba tahun baru', 'tambahan'),
 ('おもち', 'mochi; kue beras ketan', 'tambahan'), ('今年', 'tahun ini', 'kata tema hari ini'), ('来年', 'tahun depan', 'kata tema hari ini'), ('去年', 'tahun lalu', 'kata tema hari ini'), ('新しい', 'baru', 'kata tema hari ini'),
 ('休み', 'libur; istirahat', 'kata tema hari ini'), ('家族', 'keluarga', 'sudah diajarkan'), ('書きます', 'menulis', 'sudah diajarkan'), ('出します', 'mengirim; mengeluarkan; menghidangkan', 'sudah diajarkan'),
 ('もらいます', 'menerima', 'tambahan'), ('切手', 'perangko', 'sudah diajarkan'), ('雪', 'salju', 'sudah diajarkan'), ('寒い', 'dingin', 'sudah diajarkan'), ('旅行', 'perjalanan; wisata', 'sudah diajarkan'),
 ('熱い', 'panas (benda)', 'sudah diajarkan'), ('うれしい', 'senang', 'tambahan'),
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
    s = s.replace('l13-zh', 'l50-ja').replace('lang="zh-Hans"', 'lang="ja"')
    s = re.sub(r'<title>.*?</title>', '<title>Listening 50 Short Conversation · Jepang JLPT N5</title>', s, count=1)
    a = s.index('<main class="wrap">'); b = s.index('</main>')
    sub = 'Fase 1, Kamis 31 Desember 2026. Format 20 soal: Bagian A tiga cerita berbeda (lima soal per cerita: tiga tersurat, dua tersirat), Bagian B lima dialog singkat (satu soal per dialog). Tema: Akhir Tahun dan Tahun Baru di Jepang (malam tahun baru di rumah, hatsumoude di kuil, otoshidama di rumah nenek; telepon, supermarket, stasiun, kantor, rumah) (JLPT N5).'
    head = ('<main class="wrap">\n  <div style="display:flex;flex-direction:column;gap:10px">\n    <h1>Listening 50: Short Conversation · Jepang JLPT N5</h1>\n    <p class="sub" lang="id">%s</p>\n'
            '    <ol class="how" lang="id">\n      <li>Putar audio tiap kartu (cerita dan dialog diputar dua kali), lalu jawab soalnya. Boleh diputar ulang.</li>\n'
            '      <li>Setelah menjawab, pembahasan terbuka: alasan pilihanmu bila salah, jawaban benar, contoh, dan tip. Skor dihitung dari 20. Transkrip, grammar, dan vocabulary terbuka setelah semua soal dijawab.</li>\n'
            '      <li>Bacaan romaji selalu ada di bawah tiap teks Jepang; furigana (di atas kanji) bisa dimatikan.</li>\n    </ol>\n'
            '    <div class="tools"><button type="button" class="btn" data-tog="nofur" data-l="Furigana" aria-pressed="true">Furigana: On</button><button type="button" class="btn" data-tog="notr" data-l="Terjemahan" aria-pressed="true">Terjemahan: On</button></div>\n  </div>\n') % sub
    pack = ('<section class="pack ja-r" id="l50-ja" lang="ja">' + cards() +
            '<div class="card"><div class="bar"><span class="score" aria-live="polite" lang="id">Belum dijawab</span><span style="display:flex;gap:8px;flex-wrap:wrap"><button type="button" class="btn peek" lang="id">Lihat semua pembahasan</button><button type="button" class="btn reset" lang="id">Ulangi</button></span></div></div>'
            '<div class="shared" hidden><div class="card"><h3 lang="id">Transkrip</h3>' + transcript() + '</div>'
            '<div class="card"><h3 lang="id">Grammar</h3><div class="exs" style="gap:12px">' + grammar() + '</div></div>'
            '<div class="card"><h3 lang="id">Vocabulary</h3>' + vocab_table() + '</div></div></section>\n'
            '<p class="sub" lang="id" style="font-size:.85rem">Acuan: pola JLPT N5 (～ に 行きます, ～ を もらいます, kata waktu dengan に, ～ ませんか / ～ ましょう). Kata di luar kosakata kelas Jepang sebelumnya diberi catatan “tambahan” di tabel vocabulary. Audio: Kokoro TTS, suara bawaan jf_alpha / jm_kumo (lewat misaki), dicek dengan ASR SenseVoice; kelas dibuat dengan bantuan Claude.</p>\n')
    s = s[:a] + head + pack + s[b:]
    s = s.replace('</style>', CSS_EXTRA + '</style>', 1)
    s = s.replace("var ok=false; packs.forEach(function(p){ if(p.id===id) ok=true; });", "var ok=false; packs.forEach(function(p){ if(p.id===id) ok=true; });")
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    open(OUT, 'w', encoding='utf-8').write(s)
    print('ok', OUT, len(s))


if __name__ == '__main__':
    build()
