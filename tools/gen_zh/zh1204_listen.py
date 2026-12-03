import sys, os, re, json, html
sys.path.insert(0, os.path.dirname(__file__))
import zhlib
from zhlib import *
from zh1204_s import *
ROOT = '/home/claude/vocab-1'
OUT = ROOT + '/listening-11/2026-12/listening-11_jumat_4_12_2026.html'

# alasan per opsi: (alasan, (kalimat contoh, terjemahan))
R = [
 [("{块:三块} (sān kuài) = 3 yuan, kurang “lima” di belakangnya. 王先生 menyebut 三块五, yaitu 3,5 yuan.", (S('三 块 。'), '{三:Tiga} {块:kuai}.')),
  ("Benar. 王先生 berkata “三块五一个”: satu buah 3,5 yuan. Angka kecil sesudah 块 berarti bagian pecahan (三块五 = 3,5 yuan).", (S('三 块 五 。'), '{三:Tiga} {块:kuai} {五:lima} (3,5 yuan).')),
  ("五块三 (wǔ kuài sān) = 5,3 yuan. Urutan angkanya terbalik: yang disebut 三块五, bukan 五块三.", (S('五 块 三 。'), '{五:Lima} {块:kuai} {三:tiga} (5,3 yuan).')),
  ("{两:两块} (liǎng kuài) = 2 yuan. Itu harga 那个 (apel kedua), bukan harga 这个.", (S('那个 两 块 。'), '{那个:Yang itu} {两:dua} {块:kuai}.'))],
 [("Benar. 小红 berkata “太贵了！” sesudah mendengar harga 这个 苹果 (3,5 yuan), lalu bertanya tentang 那个.", (S('这个 太 贵 了 。'), '{这个:Yang ini} {太:terlalu} {贵:mahal}.')),
  ("那个 (nà ge) = yang itu. 那个 justru yang akhirnya ia beli karena lebih murah (两块).", (S('那个 很 便宜 。'), '{那个:Yang itu} {很:sangat} {便宜:murah}.')),
  ("都太贵 (dōu tài guì) = keduanya terlalu mahal. Tidak benar: sesudah “那个呢？” ia justru membeli 那个.", (S('苹果 都 太 贵 了 。'), '{苹果:Apel} {都:semuanya} {太:terlalu} {贵:mahal}.')),
  ("都不贵 (dōu bú guì) = keduanya tidak mahal. Salah: ia langsung berkata 太贵了 untuk 这个.", (S('苹果 都 不|bú 贵 。'), '{苹果:Apel} {都:semuanya} {不:tidak} {贵:mahal}.'))],
 [("Benar. 王先生 berkata “那个两块一个”: satu buah apel kedua 2 yuan. Pakai {两:两} (liǎng), bukan 二, di depan 块.", (S('那个 两 块 。'), '{那个:Yang itu} {两:dua} {块:kuai}.')),
  ("三块五 (sān kuài wǔ) = 3,5 yuan. Itu harga 这个 苹果, bukan 那个.", (S('这个 三 块 五 。'), '{这个:Yang ini} {三:tiga} {块:kuai} {五:lima}.')),
  ("四块 (sì kuài) = 4 yuan. Angka 四 hanya muncul sebagai jumlah apel (四个), bukan harga.", (S('四 块 。'), '{四:Empat} {块:kuai}.')),
  ("八块 (bā kuài) = 8 yuan. Itu total uang yang harus dibayar (4 × 2), bukan harga satu buah.", (S('八 块 。'), '{八:Delapan} {块:kuai}.'))],
 [("两个 (liǎng gè) = dua buah. 两 hanya muncul dalam 两块 (harga), bukan jumlah apel.", (S('两 个 苹果 。'), '{两:Dua} {个:buah} {苹果:apel}.')),
  ("三个 (sān gè) = tiga buah. 三 hanya muncul dalam 三块五 (harga 这个), tidak ada “三个”.", (S('三 个 苹果 。'), '{三:Tiga} {个:buah} {苹果:apel}.')),
  ("Benar. 小红 berkata “我要四个苹果”: ia mau empat buah apel. Pola: 要 + angka + 个 + benda.", (S('我 要 四 个 。'), '{我:Aku} {要:mau} {四:empat} {个:buah}.')),
  ("五个 (wǔ gè) = lima buah. 五 hanya muncul sebagai angka di belakang 三块五, bukan jumlah apel.", (S('五 个 苹果 。'), '{五:Lima} {个:buah} {苹果:apel}.'))],
 [("两块 (liǎng kuài) = 2 yuan. Itu harga satu buah 那个, belum dikali jumlahnya.", (S('一|yí 个 两 块 。'), '{一:Satu} {个:buah} {两:dua} {块:kuai}.')),
  ("Benar. Dialog tidak menyebut total. 小红 membeli 四个 那个 (两块一个): 4 × 2 = 8, jadi 八块.", (S('四 个 八 块 。'), '{四:Empat} {个:buah} {八:delapan} {块:kuai}.')),
  ("十四块 (shí sì kuài) = 14 yuan. Itu hasil 4 × 3,5 (kalau ia membeli 这个 yang mahal), padahal ia memilih 那个.", (S('十四 块 。'), '{块:kuai}.')),
  ("四块 (sì kuài) = 4 yuan. 四 adalah jumlah buah, bukan jumlah uang.", (S('四 个 苹果 。'), '{四:Empat} {个:buah} {苹果:apel}.'))],
]
ANS_TXT = [
 ('王先生', 2, 'Jawaban benar: B.'), ('小红', 3, 'Jawaban benar: A.'), ('王先生', 4, 'Jawaban benar: A.'), ('小红', 5, 'Jawaban benar: C.'), (None, 0, 'Jawaban benar: B.'),
]
CONTOH = [
 [S('这个 三 块 五 。'), '{这个:Yang ini} {三:tiga} {块:kuai} {五:lima}.', S('这个 苹果 多少 钱 ？'), '{这个:Apel} {苹果:ini} {多少:berapa} {钱:harganya}?'],
 [S('太 贵 了 ！'), '{太:Terlalu} {贵:mahal}!', S('那个 苹果 呢 ？'), '{那个:Yang itu} {苹果:apel} bagaimana?'],
 [S('那个 两 块 一|yí 个 。'), '{那个:Yang itu} {两:dua} {块:kuai} {一:satu} {个:buah}.', S('两 块 ， 不|bú 贵 。'), '{两:Dua} {块:kuai}, {不:tidak} {贵:mahal}.'],
 [S('我 要 四 个 苹果 。'), '{我:Aku} {要:mau} {四:empat} {个:buah} {苹果:apel}.', S('你 要 几 个 ？'), 'Kamu {要:mau} {几:berapa} {个:buah}?'],
 [S('四 个 两 块 ， 八 块 。'), '{四:Empat} {个:buah} {两:dua} {块:kuai}, {八:delapan} {块:kuai}.', S('给 您 八 块 。'), '{给:Ini} {您:untuk Anda} {八:delapan} {块:kuai}.'],
]
TIPS = [
 ['Harga ditulis: angka + 块 + angka kecil. 三块五 = 3,5 yuan.', 'Dengarkan urutan angkanya: 三块五 tidak sama dengan 五块三.'],
 ['太 + kata sifat + 了 = “terlalu …” (keluhan atau kesan kuat).', '那个呢？ = “yang itu bagaimana?”: tanda bahwa pilihan pertama ditolak.'],
 ['Soal harga: perhatikan benda yang ditanya (这个 atau 那个).', 'Di depan 块 dan 个, “dua” selalu 两 (liǎng), bukan 二.'],
 ['Cari pola 要 + angka + 个: jumlah benda yang diminta.', 'Jangan campur harga dan jumlah: 两块 = harga, 两个 = jumlah.'],
 ['Soal inferensi: hitung sendiri. Harga satuan × jumlah = total.', '那个 dua yuan × empat = delapan yuan; 这个 3,5 × 4 = 14 hanya jebakan.'],
]
CHIP = [q[3] for q in QS]
LET = 'ABCD'


def qb(i):
    q, opts, ans, kind = QS[i]
    why_h = []; why_p = []
    for k, (reason, (es, et)) in enumerate(R[i]):
        why_h.append(kw(reason) + ' ' + ex(es, et)); why_p.append(kw_plain(reason) + ' ' + ex_plain(es, et))
    # blok "Jawaban benar"
    spk, ti, tail = ANS_TXT[i]
    reason, (es, et) = R[i][ans]
    if spk:
        t = D[ti]
        right = '%s berkata “%s” (%s) = %s %s' % (spk, t[3].glyph(), t[3].py, t[3].tr(t[4]), tail)
    else:
        right = kw(reason) + ' ' + tail
    if spk and i != 4:
        right = right  # sudah memuat kutipan dialog
    ob = ''.join('<button type="button" class="o" data-i="%d"><span class="L">%s</span><span class="ot zhq">%s</span></button>' % (k, LET[k], o.glyph()) for k, o in enumerate(opts))
    c1, t1, c2, t2 = CONTOH[i]
    return ('<div class="qb" data-why="%s" data-whyh="%s" data-ans="%d"><p class="qline zhq"><span class="qn" lang="id">Soal %d</span><span class="qx">%s</span></p>'
            '<div class="opts" style="padding-left:0">%s</div><span class="res" aria-live="polite" lang="id">Belum dijawab</span>'
            '<div class="qa" lang="id" hidden><span class="chip">Jenis soal: %s</span><div class="blk mine" hidden><p class="pill">Kenapa pilihanmu salah</p><p class="minetx"></p></div>'
            '<div class="blk"><p class="pill">Jawaban benar</p><p>%s</p></div>'
            '<div class="blk"><p class="pill">Contoh</p><ul><li>%s (%s) = %s</li><li>%s (%s) = %s</li></ul></div>'
            '<div class="blk"><p class="pill">Tip</p><ul><li>%s</li><li>%s</li></ul></div></div></div>') % (
        esc_attr(json.dumps(why_p, ensure_ascii=False)), esc_attr(json.dumps(why_h, ensure_ascii=False)), ans, i + 1, q.glyph(), ob, kind,
        right, c1.glyph(), c1.py, c1.tr(t1), c2.glyph(), c2.py, c2.tr(t2), kw(TIPS[i][0]), kw(TIPS[i][1]))


def turns():
    h = ''
    for k, name, ns, s, tr in D:
        h += '<div class="turn %s"><div class="who">%s</div><div class="say zhq">%s<br><span class="ir tr" lang="id">%s</span></div></div>' % (k, ns.glyph(), s.glyph(), s.tr(tr))
    return h


def grammar():
    def art(heads, mean, exs, note):
        e = ''.join('<div class="exl"><div class="zhq">%s</div><div class="gloss" lang="id">%s</div></div>' % (s.glyph(), s.tr(t)) for s, t in exs)
        return '<article class="gp"><h4 class="gph">%s</h4><p class="mean" lang="id">%s</p><div class="exs">%s</div><p class="note" lang="id">%s</p></article>' % (head_glyphs(heads), mean, e, note)
    a1 = art([S('这个 多少 钱 ？'), S('三 块 五')],
        'Tanya dan sebut harga. Tanya: 多少钱？ (berapa uang = berapa harganya). Jawab: angka + 块 (+ angka kecil). Harga satuan: harga + 一个. Kata kerja tidak diperlukan.',
        [(S('这个 多少 钱 ？'), '{这个:Ini} {多少:berapa} {钱:harganya}?'), (S('三 块 五 一|yí 个 。'), '{三:Tiga} {块:kuai} {五:lima}, {一:satu} {个:buah}.'), (S('两 块 。'), '{两:Dua} {块:kuai}.')],
        'Formal/tulis: ' + S('这个 苹果 多少 钱 ？').glyph() + ' (Zhè ge píng guǒ duō shao qián?) dan satuan ' + S('五 元').glyph() + ' (wǔ yuán). Sehari-hari: ' + S('这个 多少 钱 ？').glyph() + ' dan ' + S('五 块').glyph() + ' (wǔ kuài). 元 dipakai di tulisan dan label harga; 块 dipakai saat bicara.')
    a2 = art([S('要 四 个 苹果')],
        'Jumlah benda: angka + 个 + benda. 个 adalah kata penggolong umum. Untuk “dua” di depan 个 dan 块 dipakai 两, bukan 二.',
        [(S('我 要 四 个 。'), '{我:Aku} {要:mau} {四:empat} {个:buah}.'), (S('我 买 两 个 苹果 。'), '{我:Aku} {买:membeli} {两:dua} {个:buah} {苹果:apel}.'), (S('你 要 几 个 ？'), 'Kamu {要:mau} {几:berapa} {个:buah}?')],
        'Formal: ' + S('请问 ， 您 要 几 个 ？').glyph() + ' (Qǐng wèn, nín yào jǐ gè?) Sehari-hari: ' + S('要 几 个 ？').glyph() + ' (Yào jǐ gè?). Kata benda tidak berubah menurut jumlah (tidak ada bentuk jamak).')
    a3 = art([S('太 贵 了'), S('很 便宜')],
        'Menilai harga. 太 + kata sifat + 了 = terlalu / sangat (keluhan atau kesan kuat). 很 + kata sifat = cukup/sangat (netral). Kata sifat langsung jadi predikat, tanpa 是.',
        [(S('太 贵 了 ！'), '{太:Terlalu} {贵:mahal}!'), (S('那个 很 便宜 。'), '{那个:Yang itu} {很:sangat} {便宜:murah}.'), (S('这个 太 好 了 ！'), '{这个:Ini} {太:bagus} {好:sekali}!')],
        'Formal: ' + S('这个 苹果 很 贵 。').glyph() + ' (Zhè ge píng guǒ hěn guì.) Sehari-hari: ' + S('太 贵 了 ！').glyph() + ' (Tài guì le!). Pinyin 不 jadi bú sebelum nada 4: ' + S('不|bú 贵').glyph() + ' (bú guì) = tidak mahal.')
    return a1 + a2 + a3


def vocab_table():
    rows = ''
    for hz, py, ar, cls, s, tr, note in V[:15]:
        w = word(hz, py)
        c = w.toks[0]['col']
        rows += '<tr><td class="w"><span class="hw w%d">%s</span></td><td><span class="hw w%d">%s</span></td><td class="mn" lang="id">%s (kata baru, HSK 1)</td></tr>' % (c, hz, c, py, ar)
    for hz, py, ar in [('请问', 'qǐng wèn', 'permisi, boleh tanya (kata baru, HSK 1)'), ('谢谢', 'xiè xie', 'terima kasih'), ('这个', 'zhè ge', 'ini'), ('那个', 'nà ge', 'itu'), ('好的', 'hǎo de', 'baik, oke (好 + partikel 的)')]:
        rows += '<tr><td class="w">%s</td><td>%s</td><td class="mn" lang="id">%s</td></tr>' % (hz, py, ar)
    return '<div class="tw"><table><thead><tr><th>Kata</th><th>Pinyin</th><th>Arti</th></tr></thead><tbody>%s</tbody></table></div>' % rows


def build():
    s = open(ROOT + '/listening-9/2026-12/listening-9_kamis_3_12_2026.html', encoding='utf-8').read()
    s = s.replace('l9-zh', 'l11-zh')
    s = re.sub(r'<title>.*?</title>', '<title>Listening 11 Short Conversation · Mandarin HSK 1</title>', s, count=1)
    a = s.index('<main class="wrap">'); b = s.index('</main>')
    sub = 'Fase 1, Jumat 4 Desember 2026. Satu percakapan pendek di toko buah tentang harga dan jumlah (HSK 1), lima soal. Pinyin dan terjemahan Indonesia ada di transkrip.'
    head = ('<main class="wrap">\n  <div style="display:flex;flex-direction:column;gap:10px">\n    <h1>Listening 11: Short Conversation · Mandarin HSK 1</h1>\n    <p class="sub" lang="id">%s</p>\n'
            '    <ol class="how" lang="id">\n      <li>Putar audio, lalu jawab lima soal. Boleh diputar ulang.</li>\n      <li>Setelah menjawab, pembahasan terbuka: alasan pilihanmu bila salah, jawaban benar, contoh, dan tip. Transkrip, grammar, dan vocabulary terbuka setelah semua soal dijawab.</li>\n    </ol>\n  </div>\n') % sub
    pack = ('<section class="pack" id="l11-zh" lang="zh-Hans"><div class="card quizbox2"><header><h2 lang="id">Short conversation · Mandarin HSK 1</h2><p class="sub" lang="id">Belanja di toko buah: menanyakan harga, menawar pilihan lain, dan menyebut jumlah. Audio sekitar 2,5 menit: percakapan diputar dua kali dengan jeda panjang antarkalimat, lalu lima pertanyaan dibacakan. Pilihan jawaban dibacakan berurutan: “一” = A, “二” = B, “三” = C, “四” = D.</p></header>'
            '<audio controls preload="metadata" src="audio/l11-zh.mp3"></audio><p class="sub" lang="id"><a href="audio/l11-zh.mp3" download>Unduh mp3</a></p>'
            + ''.join(qb(i) for i in range(5)) +
            '<div class="bar"><span class="score" aria-live="polite" lang="id">Belum dijawab</span><span style="display:flex;gap:8px;flex-wrap:wrap"><button type="button" class="btn peek" lang="id">Lihat semua pembahasan</button><button type="button" class="btn reset" lang="id">Ulangi</button></span></div></div>'
            '<div class="shared" hidden><div class="card"><h3 lang="id">Transkrip</h3><div class="turns">' + turns() + '</div></div>'
            '<div class="card"><h3 lang="id">Grammar</h3><div class="exs" style="gap:12px">' + grammar() + '</div></div>'
            '<div class="card"><h3 lang="id">Vocabulary</h3>' + vocab_table() + '</div></div></section>\n'
            '<p class="sub" lang="id" style="font-size:.85rem">Sumber/acuan: silabus HSK 3.0 (2025), HSK 1 (butir 钱数表示法, 量词 个/块/元, 疑问代词 多少, 程度副词 太/很); ide pembahasan dari topik grammar Mandarin Bean. Kata baru ditandai di Vocabulary; narator “请听一段对话” dan nama 小红 / 王先生 bukan kosakata target. Audio: Kokoro TTS v1.1-zh (suara bawaan Mandarin); kelas dibuat dengan bantuan Claude.</p>\n')
    s = s[:a] + head + pack + s[b:]
    # pembahasan pilihan salah: pakai versi HTML (data-whyh) bila ada; data-why tetap teks polos
    old = "qb.querySelector('.minetx').textContent='('+LET.charAt(pick)+') '+why[pick];"
    assert old in s
    new = "var wh=qb.getAttribute('data-whyh'),tx=qb.querySelector('.minetx'); if(wh){ tx.innerHTML='('+LET.charAt(pick)+') '+JSON.parse(wh)[pick]; } else { tx.textContent='('+LET.charAt(pick)+') '+why[pick]; }"
    s = s.replace(old, new)
    s = s.replace('</style>', HL_CSS + '</style>', 1)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    open(OUT, 'w', encoding='utf-8').write(s)
    print('ok', OUT, len(s))


if __name__ == '__main__':
    build()
