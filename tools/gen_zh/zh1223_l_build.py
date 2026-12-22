"""Bangun halaman Listening-37 (Mandarin HSK 1, Rabu 23 Des 2026): 20 soal."""
import sys, os, re, json, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zhlib
from zhlib import *
import zh1223_l_lex
import zh1223_l_data as D
from zh1223_l_lex import S, auto_tr, rich
ROOT = '/home/claude/work-zh'
OUT = ROOT + '/listening-37/2026-12/listening-37_rabu_23_12_2026.html'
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
            f = 'audio/l37-zh-%s.mp3' % gid
        else:
            k = int(gid[1]) - 1
            sid, title, desc, ls = D.DIALOGS[k]
            head = 'Bagian B · Dialog %d: %s' % (k + 1, title)
            sub = '%s Dialog 2-4 baris diputar dua kali, lalu satu pertanyaan dibacakan.' % desc
            f = 'audio/l37-zh-%s.mp3' % gid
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
    a1 = art(['几 月 几 号', '岁'],
        'Tanggal ditulis dari yang besar ke kecil: 月 (yuè, bulan) lalu 号 (hào, tanggal): 十二月二十四号 = 24 Desember. Menanyakan tanggal: 几月几号？ (bulan berapa, tanggal berapa). Hari dalam sepekan: 星期 + angka (星期四 = Kamis) dan 星期天 = Minggu. Umur memakai 岁 (suì): 我今年二十岁. 生日 (shēng rì) = ulang tahun, kata baru HSK 2: 你的生日是几月几号？ (butir HSK 1: 时量词 日、号、岁、年; 年、月、日、星期表示法; 疑问代词 几). Salah umum: 我的生日是二十四号十二月 (urutan Indonesia terbalik; di Mandarin bulan dulu: 十二月二十四号).',
        [(S('你 的 生日 是 几 月 几 号 ？'), 'Ulang tahunmu bulan berapa tanggal berapa?'), (S('我 的 生日 是 十 二 月 二 十 四 号 。'), 'Ulang tahunku tanggal 24 Desember.'), (S('明天 是 星期四 ， 我 今年 二 十 岁 。'), 'Besok hari Kamis, tahun ini aku dua puluh tahun.')],
        fs('请问 ， 您 的 生日 是 几 月 几 号 ？', '你 的 生日 是 几 号 ？', 'Permisi, ulang tahun Anda bulan berapa tanggal berapa?', 'Ulang tahunmu tanggal berapa?') + ' Salah umum: 生日是几号月 (tidak ada urutan ini; pakai 几月几号).')
    a2 = art(['送 + orang + benda', '给 + orang + benda', '给 + orang + 打电话'],
        '送 (sòng) = memberi sebagai hadiah (kata baru HSK 2): 朋友送了我一本书. 给 (gěi) = memberi: 妈妈给我一个杯子. Pola dua objek: subjek + kata kerja + orang + benda (orang dulu, lalu benda). 给 juga dipakai sebelum kata kerja sebagai “kepada / untuk”: 我给妈妈打电话 (aku menelepon ibu), 给她买衣服 (membelikannya baju). Penggolong: 本 (buku), 个 (cangkir), 件 (baju) (butir HSK 1: 双宾语句 主语+动词+宾语1+宾语2; 介词 对; 专用名量词 本、个、件). Salah umum: 朋友送了一本书我 (orang di depan benda: 送了我一本书).',
        [(S('朋友 送 了 我 一 本 书 。'), 'Temanku memberiku sebuah buku.'), (S('妈妈 给 我 一 个 杯子 。'), 'Ibu memberiku sebuah cangkir.'), (S('我 给 妈妈 打电话 。'), 'Aku menelepon ibu.')],
        fs('我 想 送 您 一 本 书 。', '这 本 书 送 你 。', 'Saya ingin memberi Anda sebuah buku.', 'Buku ini buatmu.') + ' Salah umum: 我送一本书朋友 (urutan: 我送朋友一本书).')
    a3 = art(['太 … 了', '有点儿 + sifat', '非常 / 很 + sifat'],
        '太…了 (tài … le) = terlalu / sekali: 太贵了 = terlalu mahal, 太好了 = bagus sekali (bisa untuk keluhan maupun pujian). 有点儿 (yǒu diǎn r) + sifat = agak (biasanya hal yang kurang enak): 衣服有点儿大 = bajunya agak besar. 非常 (fēi cháng) dan 很 (hěn) = sangat, sebelum kata sifat tanpa 是. Perhatikan: 太…了 memakai 了 di akhir (butir HSK 1: 程度副词 非常、很、太、真、有(一)点儿; 形容词谓语句). Salah umum: 这件衣服是很贵 (tanpa 是: 这件衣服很贵) dan 太贵 tanpa 了 pada kalimat seru.',
        [(S('这 件 衣服 太 贵 了 。'), 'Baju ini terlalu mahal.'), (S('衣服 有点儿 大 。'), 'Bajunya agak besar.'), (S('新 的 那 件 非常 好看 。'), 'Yang baru itu sangat bagus.')],
        fs('这 件 衣服 非常 漂亮 。', '这 件 衣服 太 好看 了 ！', 'Baju ini sangat indah.', 'Baju ini bagus banget!') + ' Salah umum: 衣服有点儿很大 (pilih salah satu: 有点儿大 atau 很大).')
    a4 = art(['动词 + 了', '… 了', '没(有) + 动词'],
        '了 (le) sesudah kata kerja menandai tindakan sudah selesai: 妈妈做了饺子 (ibu sudah membuat pangsit), 我买了茶和苹果. 了 di akhir kalimat menandai perubahan atau keadaan baru: 朋友都回家了 (teman-teman sudah pulang), 我生病了 (aku jadi sakit). Negatif memakai 没(有) + kata kerja dan tanpa 了: 我没有来 (aku tidak datang), 他没买衣服 (butir HSK 1: 动态助词 了1; 语气助词 了2; 否定副词 没(有)). Salah umum: 我没来了 (negatif cukup 我没来).',
        [(S('妈妈 做 了 饺子 和 面条儿 。'), 'Ibu membuat pangsit dan mi.'), (S('朋友 都 回 家 了 。'), 'Teman-teman semuanya sudah pulang.'), (S('我 没有 买 衣服 。'), 'Aku tidak membeli baju.')],
        fs('对不起 ， 我 昨天 没有 来 。', '对不起 ， 我 昨天 没 来 。', 'Maaf, kemarin saya tidak datang.', 'Maaf, kemarin aku nggak datang.') + ' Salah umum: 我昨天没买了 (negatif: 我昨天没买).')
    a5 = art(['… 吧', '一起 + 动词', '多 + 动词'],
        '吧 (ba) di akhir kalimat = ajakan atau saran lembut: 你来我家吧 (datanglah ke rumahku), 那我穿新的吧 (kalau begitu aku pakai yang baru). 一起 (yì qǐ) = bersama (kata baru HSK 2), sebelum kata kerja: 我们一起吃饺子. 多 (duō) + kata kerja = banyak-banyaklah: 多休息, 多喝水 (butir HSK 1: 语气助词 吧1; 副词 也、再; 数词). Salah umum: 我们吃一起饺子 (一起 sebelum kata kerja: 我们一起吃饺子).',
        [(S('你 来 我 家 吧 。'), 'Datanglah ke rumahku.'), (S('我们 一起 吃 饺子 。'), 'Kami makan pangsit bersama.'), (S('你 多 休息 ， 多 喝 水 吧 。'), 'Banyaklah istirahat dan banyak minum air.')],
        fs('请 您 来 我 家 吃 饭 。', '来 我 家 吃 饭 吧 。', 'Silakan Anda datang makan di rumah saya.', 'Datang makan ke rumahku, yuk.') + ' Salah umum: 吧你来我家 (吧 di akhir kalimat: 你来我家吧).')
    return a1 + a2 + a3 + a4 + a5


VOC = [  # (hz, pinyin, arti, catatan)
 ('生日', 'shēng rì', 'ulang tahun', 'kata baru HSK 2, kata inti hari ini'), ('快乐', 'kuài lè', 'selamat; bahagia', 'kata baru HSK 2, kata inti hari ini'), ('送', 'sòng', 'memberi (hadiah)', 'kata baru HSK 2, kata inti hari ini'),
 ('过年', 'guò nián', 'merayakan tahun baru', 'kata baru HSK 2, kata inti hari ini'), ('一起', 'yì qǐ', 'bersama', 'kata baru HSK 2, kata inti hari ini'), ('给', 'gěi', 'memberi; kepada; untuk', 'kata inti hari ini'),
 ('朋友', 'péng you', 'teman', 'kata inti hari ini'), ('饺子', 'jiǎo zi', 'pangsit', 'kata inti hari ini'), ('面条儿', 'miàn tiáo r', 'mi', 'kata inti hari ini'), ('杯子', 'bēi zi', 'cangkir; gelas', 'kata inti hari ini'),
 ('衣服', 'yī fu', 'baju; pakaian', 'kata inti hari ini'), ('件', 'jiàn', 'penggolong baju', 'kata inti hari ini'), ('茶', 'chá', 'teh', 'kata inti hari ini'), ('苹果', 'píng guǒ', 'apel', 'kata inti hari ini'),
 ('火车', 'huǒ chē', 'kereta api', 'kata inti hari ini'), ('医生', 'yī shēng', 'dokter', 'kata inti hari ini'), ('医院', 'yī yuàn', 'rumah sakit', 'kata inti hari ini'), ('号', 'hào', 'tanggal', 'kata inti hari ini'),
 ('月', 'yuè', 'bulan', 'kata inti hari ini'), ('岁', 'suì', 'tahun (usia)', 'kata inti hari ini'), ('块', 'kuài', 'yuan', 'kata inti hari ini'), ('百', 'bǎi', 'ratus', 'kata inti hari ini'),
 ('太', 'tài', 'terlalu; sekali', 'kata pendukung'), ('有点儿', 'yǒu diǎn r', 'agak', 'kata pendukung'), ('贵', 'guì', 'mahal', 'kata pendukung'), ('好看', 'hǎo kàn', 'bagus; cantik', 'kata pendukung'),
 ('喜欢', 'xǐ huan', 'suka', 'kata pendukung'), ('高兴', 'gāo xìng', 'senang', 'kata pendukung'), ('唱', 'chàng', 'bernyanyi', 'kata pendukung'), ('歌', 'gē', 'lagu', 'kata pendukung'),
 ('回家', 'huí jiā', 'pulang', 'kata pendukung'), ('工作', 'gōng zuò', 'bekerja; pekerjaan', 'kata pendukung'), ('打电话', 'dǎ diàn huà', 'menelepon', 'kata pendukung'), ('对不起', 'duì bu qǐ', 'maaf', 'kata pendukung'),
 ('没关系', 'méi guān xi', 'tidak apa-apa', 'kata pendukung'), ('生病', 'shēng bìng', 'sakit', 'kata pendukung'), ('睡觉', 'shuì jiào', 'tidur', 'kata pendukung'), ('休息', 'xiū xi', 'istirahat', 'kata pendukung'),
 ('星期四', 'xīng qī sì', 'hari Kamis', 'kata pendukung'), ('星期六', 'xīng qī liù', 'hari Sabtu', 'kata pendukung'),
]


def vocab_table():
    rows = ''
    for hz, py, ar, note in VOC:
        w = word(hz, py); c = w.toks[0]['col']
        pd = py.replace(' r', 'r') if hz.endswith('儿') else py
        rows += '<tr><td class="w"><span class="hw w%d">%s</span></td><td><span class="hw w%d">%s</span></td><td class="mn" lang="id">%s (%s)</td></tr>' % (c, hz, c, pd, ar, note)
    return '<div class="tw"><table><thead><tr><th>Kata</th><th>Pinyin</th><th>Arti</th></tr></thead><tbody>%s</tbody></table></div>' % rows


def build():
    s = open(ROOT + '/listening-11/2026-12/listening-11_jumat_4_12_2026.html', encoding='utf-8').read()
    s = s.replace('l11-zh', 'l37-zh')
    s = re.sub(r'<title>.*?</title>', '<title>Listening 37 Short Conversation · Mandarin HSK 1</title>', s, count=1)
    a = s.index('<main class="wrap">'); b = s.index('</main>')
    sub = 'Fase 1, Rabu 23 Desember 2026. Format baru 20 soal: Bagian A tiga cerita berbeda (lima soal per cerita: tiga tersurat, dua tersirat), Bagian B lima dialog singkat (satu soal per dialog). Tema: ulang tahun, hadiah, dan hari raya (HSK 1). Kata HSK 2 (生日, 快乐, 送, 过年, 一起) ditandai sebagai kata baru.'
    head = ('<main class="wrap">\n  <div style="display:flex;flex-direction:column;gap:10px">\n    <h1>Listening 37: Short Conversation · Mandarin HSK 1</h1>\n    <p class="sub" lang="id">%s</p>\n'
            '    <ol class="how" lang="id">\n      <li>Putar audio tiap kartu (cerita dan dialog diputar dua kali), lalu jawab soalnya. Boleh diputar ulang.</li>\n'
            '      <li>Setelah menjawab, pembahasan terbuka: alasan pilihanmu bila salah, jawaban benar, contoh, dan tip. Skor dihitung dari 20. Transkrip, grammar, dan vocabulary terbuka setelah semua soal dijawab.</li>\n    </ol>\n'
            '    <div class="tools"><button type="button" class="btn" data-tog="nopy" data-l="Pinyin" aria-pressed="true">Pinyin: On</button><button type="button" class="btn" data-tog="notr" data-l="Terjemahan" aria-pressed="true">Terjemahan: On</button></div>\n  </div>\n') % sub
    pack = ('<section class="pack" id="l37-zh" lang="zh-Hans">' + cards() +
            '<div class="card"><div class="bar"><span class="score" aria-live="polite" lang="id">Belum dijawab</span><span style="display:flex;gap:8px;flex-wrap:wrap"><button type="button" class="btn peek" lang="id">Lihat semua pembahasan</button><button type="button" class="btn reset" lang="id">Ulangi</button></span></div></div>'
            '<div class="shared" hidden><div class="card"><h3 lang="id">Transkrip</h3>' + transcript() + '</div>'
            '<div class="card"><h3 lang="id">Grammar</h3><div class="exs" style="gap:12px">' + grammar() + '</div></div>'
            '<div class="card"><h3 lang="id">Vocabulary</h3>' + vocab_table() + '</div></div></section>\n'
            '<p class="sub" lang="id" style="font-size:.85rem">Sumber/acuan: silabus HSK 3.0 (2025), HSK 1 (butir 时量词 号、日、岁、年, 年、月、日、星期表示法, 双宾语句, 程度副词 非常、太、有(一)点儿, 动态助词 了, 语气助词 吧, 否定副词 没(有)). Semua kata cerita, dialog, dan soal dari daftar HSK 1, kecuali lima kata HSK 2 yang ditandai sebagai kata baru (生日, 快乐, 送, 过年, 一起); nama tokoh dan kota (小红, 小王, 小明, 小李, 大卫, 王先生, 北京, 上海) bukan kosakata target. Audio: Kokoro TTS v1.1-zh (suara bawaan Mandarin), dicek dengan ASR SenseVoice; kelas dibuat dengan bantuan Claude.</p>\n')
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
