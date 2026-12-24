"""Bangun halaman Listening-41 (Mandarin HSK 1, Jumat 25 Des 2026): 20 soal."""
import sys, os, re, json, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zhlib
from zhlib import *
import zh1225_l_lex
import zh1225_l_data as D
from zh1225_l_lex import S, auto_tr, rich
ROOT = '/home/claude/work-zh'
OUT = ROOT + '/listening-41/2026-12/listening-41_jumat_25_12_2026.html'
LET = 'ABCD'
SPK = {'m': 'm', 'l': 'l'}


def plain_ex(sent, tr): return '%s (%s) = %s' % (sent.hz, sent.py, tr)


def qb(i, q):
    why_h, why_p = [], []
    for reason, es, et in q['why']:
        e = S(es)
        why_p.append('%s Contoh: %s' % (reason, plain_ex(e, et)))
        why_h.append('%s Contoh: %s (%s) = %s' % (rich(reason), e.glyph(), e.py, auto_tr(e, et)))
    ans = q['ans']
    e_ok = S(q['why'][ans][1]); t_ok = q['why'][ans][2]
    e2 = S(q['ex2'][0]); t2 = q['ex2'][1]
    ob = ''.join('<button type="button" class="o" data-i="%d"><span class="L">%s</span><span class="ot zhq">%s</span></button>' % (k, LET[k], S(o).glyph()) for k, o in enumerate(q['opts']))
    return ('<div class="qb" data-why="%s" data-whyh="%s" data-ans="%d"><p class="qline zhq"><span class="qn" lang="id">Soal %d</span><span class="qx">%s</span></p>'
            '<div class="opts" style="padding-left:0">%s</div><span class="res" aria-live="polite" lang="id">Belum dijawab</span>'
            '<div class="qa" lang="id" hidden><span class="chip">Jenis soal: %s</span><div class="blk mine" hidden><p class="pill">Kenapa pilihanmu salah</p><p class="minetx"></p></div>'
            '<div class="blk"><p class="pill">Jawaban benar</p><p>%s</p></div>'
            '<div class="blk"><p class="pill">Contoh</p><ul><li>%s (%s) = %s</li><li>%s (%s) = %s</li></ul></div>'
            '<div class="blk"><p class="pill">Tip</p><ul><li>%s</li><li>%s</li></ul></div></div></div>') % (
        esc_attr(json.dumps(why_p, ensure_ascii=False)), esc_attr(json.dumps(why_h, ensure_ascii=False)), ans, i + 1, S(q['q']).glyph(), ob, q['kind'],
        rich(q['right']), e_ok.glyph(), e_ok.py, auto_tr(e_ok, t_ok), e2.glyph(), e2.py, auto_tr(e2, t2), rich(q['tips'][0]), rich(q['tips'][1]))


def cards():
    h = ''; n = 0
    NAMES = ['Cerita 1', 'Cerita 2', 'Cerita 3']
    for gi, (gid, qs) in enumerate(D.GROUPS):
        if gid.startswith('s'):
            sid, title, spk, desc, ss = D.STORIES[gi]
            head = 'Bagian A · %s: %s' % (NAMES[gi], title)
            sub = '%s Audio: narator membuka, cerita diputar dua kali dengan jeda antarkalimat, lalu lima pertanyaan dibacakan (pilihan jawaban dibacakan 一, 二, 三, 四 = A, B, C, D).' % desc
            f = 'audio/l41-zh-%s.mp3' % gid
        else:
            k = int(gid[1]) - 1
            sid, title, desc, ls = D.DIALOGS[k]
            head = 'Bagian B · Dialog %d: %s' % (k + 1, title)
            sub = '%s Dialog 2-4 baris diputar dua kali, lalu satu pertanyaan dibacakan.' % desc
            f = 'audio/l41-zh-%s.mp3' % gid
        body = ''.join(qb(n + j, q) for j, q in enumerate(qs)); n += len(qs)
        h += ('<div class="card quizbox2"><header><h2 lang="id">%s</h2><p class="sub" lang="id">%s</p></header>'
              '<audio controls preload="metadata" src="%s"></audio><p class="sub" lang="id"><a href="%s" download>Unduh mp3</a></p>%s</div>') % (html.escape(head), html.escape(sub), f, f, body)
    return h


def transcript():
    h = ''
    for gi, (sid, title, spk, desc, ss) in enumerate(D.STORIES):
        h += '<h4 lang="id">Cerita %d · %s</h4><div class="turns">' % (gi + 1, html.escape(title))
        for a, b in ss:
            s = S(a)
            h += '<div class="turn %s"><div class="who"></div><div class="say zhq">%s<br><span class="ir tr" lang="id">%s</span></div></div>' % (spk, s.glyph(), auto_tr(s, b))
        h += '</div>'
    for k, (sid, title, desc, ls) in enumerate(D.DIALOGS):
        h += '<h4 lang="id">Dialog %d · %s</h4><div class="turns">' % (k + 1, html.escape(title))
        for who, name, a, b in ls:
            s = S(a)
            h += '<div class="turn %s"><div class="who">%s</div><div class="say zhq">%s<br><span class="ir tr" lang="id">%s</span></div></div>' % (who, S(name).glyph(), s.glyph(), auto_tr(s, b))
        h += '</div>'
    return h


def head_glyphs(sents): return ' · '.join(x if isinstance(x, str) else x.glyph() for x in sents)


def grammar():
    def art(heads, mean, exs, note):
        e = ''.join('<div class="exl"><div class="zhq">%s</div><div class="gloss" lang="id">%s</div></div>' % (s.glyph(), auto_tr(s, t)) for s, t in exs)
        return '<article class="gp"><h4 class="gph">%s</h4><p class="mean" lang="id">%s</p><div class="exs">%s</div><p class="note" lang="id">%s</p></article>' % (head_glyphs(heads), mean, e, note)
    def fs(f, fs_, fz, ff):
        return 'Formal: %s (%s) = %s. Sehari-hari: %s (%s) = %s.' % (S(f).glyph(), S(f).py, fz, S(fs_).glyph(), S(fs_).py, ff)
    a1 = art(['A 离 B 远 / 不 远', '从 A 到 B', '从 + tempat + 坐 + kendaraan'],
        'Menyatakan jarak dan titik awal. 离 (lí) = berjarak dari: 机场离我家很远 = bandara jauh dari rumahku; lawannya 不远 = tidak jauh (A 离 B + sifat). 从 (cóng) = dari titik awal: 从家坐地铁去机场 = dari rumah naik kereta bawah tanah ke bandara; 从这里走路五分钟就到 = dari sini berjalan kaki lima menit sudah sampai (离 dan 从 termasuk kata baru HSK 2; 远 juga kata baru HSK 2). Salah umum: 我家机场很远 (tanpa 离); 从家去机场坐地铁 terdengar janggal, urutan benar 从家坐地铁去机场.',
        [(S('机场 离 我 家 很 远 。'), 'Bandara jauh dari rumahku.'), (S('酒店 离 地铁 不 远 。'), 'Hotel tidak jauh dari kereta bawah tanah.'), (S('我们 从 家 坐 地铁 去 机场 。'), 'Kami naik kereta bawah tanah dari rumah ke bandara.')],
        fs('请问 ， 这 个 酒店 离 地铁 远 吗 ？', '酒店 离 地铁 远 不 远 ？', 'Permisi, apakah hotel ini jauh dari kereta bawah tanah?', 'Hotelnya jauh nggak dari kereta bawah tanah?') + ' Salah umum: 酒店 很 远 地铁 (urutan: A 离 B 远).')
    a2 = art(['动词 + 了', '没有 + 动词', '昨天 / 今天 + 动词 + 了'],
        '了 (le) sesudah kata kerja menandai perbuatan yang sudah selesai: 我们昨天买了机票 = kemarin kami membeli tiket (sudah selesai); 我给他买了茶 = aku membelikannya teh. Bentuk negatif memakai 没有 (méi yǒu) + kata kerja, tanpa 了: 我没有买 = aku tidak (jadi) membelinya. 了 di akhir kalimat juga menandai keadaan baru: 我只有两块钱了 = sekarang aku hanya punya dua yuan (butir HSK 1: 助词 了). Salah umum: 我没有买了 (negatif jangan ditambah 了).',
        [(S('我们 昨天 在 手机 上 买 了 机票 。'), 'Kemarin kami membeli tiket pesawat di ponsel.'), (S('我 没有 买 那 件 衣服 。'), 'Aku tidak membeli baju itu.'), (S('我 只 有 两 块 钱 了 。'), 'Sekarang aku hanya punya dua yuan.')],
        fs('我 昨天 在 手机 上 买 了 机票 。', '我 昨天 买 机票 了 。', 'Kemarin saya membeli tiket pesawat di ponsel.', 'Kemarin aku beli tiket pesawat.') + ' Salah umum: 昨天 我 买 机票 (tanpa 了 terasa belum selesai).')
    a3 = art(['给 + 人 + 买 + 东西', '想 + 给 + 人 + 动词', '买 (mǎi) lawan 卖 (mài)'],
        'Melakukan sesuatu untuk orang lain: 给 (gěi) + orang + kata kerja + benda. 我给他买了茶 = aku membelikannya teh; 我想给家人买一些东西 = aku ingin membelikan keluarga beberapa barang. Bedakan 买 (mǎi, membeli) dari 卖 (mài, menjual): 商店卖水果, 我买水果. Nada kedua kata ini membedakan artinya (butir HSK 1: 动词 给, 买, 卖). Salah umum: 我买给他茶 (urutan benar 我给他买茶).',
        [(S('我 想 给 家人 买 一些 东西 。'), 'Aku ingin membelikan keluarga beberapa barang.'), (S('我 给 他 买 了 茶 。'), 'Aku membelikannya teh.'), (S('商店 里 卖 水果 ， 我 买 苹果 。'), 'Toko itu menjual buah, aku membeli apel.')],
        fs('我 想 给 家人 买 一些 东西 。', '我 想 给 家人 买 东西 。', 'Saya ingin membelikan keluarga beberapa barang.', 'Aku mau beliin keluarga barang.') + ' Salah umum: 我 买 给 他 茶 (urutan benar: 我 给 他 买 茶).')
    a4 = art(['A 很 便宜 / 贵', '不 便宜 = agak mahal', '太 … 了'],
        'Membicarakan harga dengan sifat. 便宜 (pián yi) = murah dan 贵 (guì) = mahal: 水果很便宜, 衣服很贵. 不便宜 (tidak murah) adalah cara halus untuk berkata “mahal”: 三百块，不便宜，我没有买. 太…了 menekankan berlebihan: 太贵了 = terlalu mahal. Menyebut harga: angka + 块 (kuài), misalnya 八百块 = 800 yuan; menanyakan: 多少钱？ (butir HSK 1: 形容词 贵, 便宜; 程度副词 太, 很). Salah umum: 很太贵 (pilih 很贵 atau 太贵了).',
        [(S('这里 的 水果 很 便宜 。'), 'Buah di sini murah sekali.'), (S('这 件 衣服 不 便宜 。'), 'Baju ini tidak murah.'), (S('这 件 衣服 太 贵 了 。'), 'Baju ini terlalu mahal.')],
        fs('请问 ， 这 件 衣服 多少 钱 ？', '这 件 衣服 多少 钱 ？', 'Permisi, baju ini berapa harganya?', 'Baju ini berapa?') + ' Salah umum: 太 便宜 tanpa 了 (太…了 berpasangan).')
    a5 = art(['那 … 吧', '再 + 动词', '… 的 时候'],
        'Keputusan dan waktu. 那…吧 = “kalau begitu … saja”: 那我买明天的吧 = kalau begitu aku beli yang besok saja. 再 (zài) + kata kerja = melakukan lagi/nanti: 我明天再去 = aku pergi besok saja. …的时候 (de shí hou) = ketika …: 下雨的时候，人很少 = ketika hujan, orangnya sedikit. 就 (jiù) menekankan cepat/mudah: 五分钟就到 = hanya lima menit sudah sampai (就 kata baru HSK 2 yang sudah diajarkan). Salah umum: 我再明天去 (再 diletakkan sebelum kata kerja: 明天再去).',
        [(S('那 我 买 明天 的 吧 。'), 'Kalau begitu aku beli yang besok saja.'), (S('我 明天 再 去 吧 。'), 'Aku pergi besok saja.'), (S('下雨 的 时候 ， 人 很 少 。'), 'Ketika hujan, orangnya sedikit.')],
        fs('请问 ， 我 可以 明天 再 去 吗 ？', '我 明天 再 去 吧 。', 'Permisi, bolehkah saya pergi besok saja?', 'Aku pergi besok aja ya.') + ' Salah umum: 我 再 明天 去 (再 ditaruh sebelum kata kerja, sesudah kata waktu).')
    return a1 + a2 + a3 + a4 + a5


VOC = [  # (hz, pinyin, arti, catatan)
 ('旅游', 'lǚ yóu', 'berwisata; bepergian', 'kata baru HSK 2, kata inti Vocab 40'), ('机场', 'jī chǎng', 'bandara', 'kata baru HSK 2, kata inti Vocab 40'), ('机票', 'jī piào', 'tiket pesawat', 'kata baru HSK 2, kata inti Vocab 40'),
 ('酒店', 'jiǔ diàn', 'hotel', 'kata baru HSK 2, kata inti Vocab 40'), ('地铁', 'dì tiě', 'kereta bawah tanah', 'kata baru HSK 2, kata inti Vocab 40'), ('走路', 'zǒu lù', 'berjalan kaki', 'kata baru HSK 2, kata inti Vocab 40'),
 ('远', 'yuǎn', 'jauh', 'kata baru HSK 2, kata inti Vocab 40'), ('离', 'lí', 'berjarak dari', 'kata baru HSK 2, kata inti Vocab 40'), ('从', 'cóng', 'dari', 'kata baru HSK 2, kata inti Vocab 40'),
 ('商店', 'shāng diàn', 'toko', 'kata inti Vocab 40'), ('卖', 'mài', 'menjual', 'kata inti Vocab 40'), ('便宜', 'pián yi', 'murah', 'kata inti Vocab 40'), ('贵', 'guì', 'mahal', 'kata inti Vocab 40'),
 ('水果', 'shuǐ guǒ', 'buah-buahan', 'kata inti Vocab 40'), ('家人', 'jiā rén', 'anggota keluarga', 'kata inti Vocab 40'), ('买', 'mǎi', 'membeli', 'kata pendukung'), ('东西', 'dōng xi', 'barang', 'kata pendukung'),
 ('手机', 'shǒu jī', 'ponsel', 'kata pendukung'), ('飞机', 'fēi jī', 'pesawat terbang', 'kata HSK 1'), ('房间', 'fáng jiān', 'kamar', 'kata HSK 1'), ('苹果', 'píng guǒ', 'apel', 'kata HSK 1'),
 ('电视', 'diàn shì', 'televisi', 'kata HSK 1'), ('起床', 'qǐ chuáng', 'bangun tidur', 'kata HSK 1'), ('茶', 'chá', 'teh', 'kata HSK 1'), ('下雨', 'xià yǔ', 'turun hujan', 'kata HSK 1'),
 ('为什么', 'wèi shén me', 'mengapa', 'kata HSK 2, hanya dalam soal'), ('就', 'jiù', 'sudah ... saja; kalau begitu', 'kata HSK 2 yang sudah diajarkan'), ('一起', 'yì qǐ', 'bersama', 'kata HSK 2 yang sudah diajarkan'),
 ('等', 'děng', 'menunggu', 'kata HSK 2 yang sudah diajarkan'), ('不好意思', 'bù hǎo yì si', 'permisi; maaf', 'kata HSK 2 yang sudah diajarkan'),
]


def vocab_table():
    rows = ''
    for hz, py, ar, note in VOC:
        w = word(hz, py); c = w.toks[0]['col']
        pd = py.replace(' r', 'r') if hz.endswith('儿') else py
        rows += '<tr><td class="w"><span class="hw w%d">%s</span></td><td><span class="hw w%d">%s</span></td><td class="mn" lang="id">%s (%s)</td></tr>' % (c, hz, c, pd, ar, note)
    return '<div class="tw"><table><thead><tr><th>Kata</th><th>Pinyin</th><th>Arti</th></tr></thead><tbody>%s</tbody></table></div>' % rows


def build():
    s = open('/home/claude/clone-B/listening-11/2026-12/listening-11_jumat_4_12_2026.html', encoding='utf-8').read()
    s = s.replace('l11-zh', 'l41-zh')
    s = re.sub(r'<title>.*?</title>', '<title>Listening 41 Short Conversation · Mandarin HSK 1</title>', s, count=1)
    a = s.index('<main class="wrap">'); b = s.index('</main>')
    sub = 'Fase 1, Jumat 25 Desember 2026. Format baru 20 soal: Bagian A tiga cerita berbeda (lima soal per cerita: tiga tersurat, dua tersirat), Bagian B lima dialog singkat (satu soal per dialog). Tema: Jalan-jalan: Tiket, Hotel, dan Oleh-oleh (HSK 1). Kata HSK 2 yang baru (旅游, 机场, 机票, 酒店, 地铁, 走路, 远, 离, 从) ditandai sebagai kata baru dan sama dengan Vocab 40.'
    head = ('<main class="wrap">\n  <div style="display:flex;flex-direction:column;gap:10px">\n    <h1>Listening 41: Short Conversation · Mandarin HSK 1</h1>\n    <p class="sub" lang="id">%s</p>\n'
            '    <ol class="how" lang="id">\n      <li>Putar audio tiap kartu (cerita dan dialog diputar dua kali), lalu jawab soalnya. Boleh diputar ulang.</li>\n'
            '      <li>Setelah menjawab, pembahasan terbuka: alasan pilihanmu bila salah, jawaban benar, contoh, dan tip. Skor dihitung dari 20. Transkrip, grammar, dan vocabulary terbuka setelah semua soal dijawab.</li>\n    </ol>\n'
            '    <div class="tools"><button type="button" class="btn" data-tog="nopy" data-l="Pinyin" aria-pressed="true">Pinyin: On</button><button type="button" class="btn" data-tog="notr" data-l="Terjemahan" aria-pressed="true">Terjemahan: On</button></div>\n  </div>\n') % sub
    pack = ('<section class="pack" id="l41-zh" lang="zh-Hans">' + cards() +
            '<div class="card"><div class="bar"><span class="score" aria-live="polite" lang="id">Belum dijawab</span><span style="display:flex;gap:8px;flex-wrap:wrap"><button type="button" class="btn peek" lang="id">Lihat semua pembahasan</button><button type="button" class="btn reset" lang="id">Ulangi</button></span></div></div>'
            '<div class="shared" hidden><div class="card"><h3 lang="id">Transkrip</h3>' + transcript() + '</div>'
            '<div class="card"><h3 lang="id">Grammar</h3><div class="exs" style="gap:12px">' + grammar() + '</div></div>'
            '<div class="card"><h3 lang="id">Vocabulary</h3>' + vocab_table() + '</div></div></section>\n'
            '<p class="sub" lang="id" style="font-size:.85rem">Sumber/acuan: silabus HSK 3.0 (2025), HSK 1 (butir 助词 了, 介词 在、从、离, 动词 给、买、卖, 形容词 贵、便宜, 程度副词 太、很, 语气助词 吧). Semua kata cerita, dialog, dan soal dari daftar HSK 1, kecuali kata HSK 2 yang ditandai sebagai kata baru (旅游, 机场, 机票, 酒店, 地铁, 走路, 远, 离, 从, 为什么) dan kata HSK 2 yang sudah diajarkan di kelas sebelumnya (就, 一起, 等, 不好意思); nama tokoh dan kota (小红, 小王, 小明, 小李, 大卫, 李先生, 王女士, 北京, 上海) bukan kosakata target. Audio: Kokoro TTS v1.1-zh (suara bawaan Mandarin), dicek dengan ASR SenseVoice; kelas dibuat dengan bantuan Claude.</p>\n')
    s = s[:a] + head + pack + s[b:]
    s = s.replace('</style>', '.blk[hidden]{display:none}.nopy .p{display:none}.notr .tr{display:none}.tools{display:flex;gap:8px;flex-wrap:wrap}\n</style>', 1)
    tog = ("document.querySelectorAll('[data-tog]').forEach(function(b){b.addEventListener('click',function(){var c=b.getAttribute('data-tog');var on=document.body.classList.toggle(c);b.setAttribute('aria-pressed',on?'false':'true');b.textContent=b.getAttribute('data-l')+': '+(on?'Off':'On');});});\n")
    k = s.rindex('})();')
    s = s[:k] + tog + s[k:]
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    open(OUT, 'w', encoding='utf-8').write(s)
    print('ok', OUT, len(s))


if __name__ == '__main__':
    build()
