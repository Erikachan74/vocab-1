"""Bangun halaman Listening-35 (Mandarin HSK 1, Senin 21 Des 2026): 20 soal."""
import sys, os, re, json, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zhlib
from zhlib import *
import zh1222_l_lex
import zh1222_l_data as D
from zh1222_l_lex import S, auto_tr, rich
ROOT = '/home/claude/work-zh'
OUT = ROOT + '/listening-35/2026-12/listening-35_selasa_22_12_2026.html'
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
            f = 'audio/l35-zh-%s.mp3' % gid
        else:
            k = int(gid[1]) - 1
            sid, title, desc, ls = D.DIALOGS[k]
            head = 'Bagian B · Dialog %d: %s' % (k + 1, title)
            sub = '%s Dialog 2-4 baris diputar dua kali, lalu satu pertanyaan dibacakan.' % desc
            f = 'audio/l35-zh-%s.mp3' % gid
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
    a1 = art(['去年', '今年', '明年'],
        '去年 (qù nián) = tahun lalu, 今年 (jīn nián) = tahun ini, 明年 (míng nián) = tahun depan. Ketiganya kata waktu dan ditaruh SEBELUM kata kerja (atau sesudah subjek): 我今年学习汉语, 去年我认识了小红. Umur memakai 岁: 我今年二十岁, 明年二十一岁. Menanyakan umur: 你多大？ (butir HSK 1: 时量词 年, 岁; 年、月、日、星期表示法). Salah umum: 我学习汉语今年 (kata waktu sebelum kata kerja: 我今年学习汉语).',
        [(S('去年 我 认识 了 一 个 中国 朋友 。'), 'Tahun lalu aku berkenalan dengan seorang teman Tiongkok.'), (S('今年 我 星期一 、 星期三 和 星期五 学习 汉语 。'), 'Tahun ini aku belajar bahasa Mandarin hari Senin, Rabu, dan Jumat.'), (S('明年 我 二 十 一 岁 。'), 'Tahun depan aku dua puluh satu tahun.')],
        fs('请问 ， 您 今年 多 大 ？', '你 今年 多 大 ？', 'Permisi, tahun ini Anda berumur berapa?', 'Kamu umur berapa tahun ini?') + ' Salah umum: 我二十岁今年 (kata waktu di depan: 我今年二十岁).')
    a2 = art(['知道', '觉得'],
        '知道 (zhī dao) = tahu: 我知道一些汉字 (aku tahu beberapa aksara Han); negatif 不知道 (tidak tahu). 觉得 (jué de) = merasa / menurutku, menyatakan pendapat: 我觉得汉语非常好玩儿. Kata sifat sesudah 非常 atau 很 tanpa 是: 非常好玩儿. 非常 (fēi cháng) = sangat, lebih kuat daripada 很, ditaruh sebelum kata sifat (butir HSK 1: 程度副词 非常, 很, 太, 真; 形容词谓语句; 觉得 dan 知道 adalah kata kerja HSK 1). Salah umum: 我觉得是汉语非常好玩儿 (tanpa 是: 我觉得汉语非常好玩儿).',
        [(S('我 知道 一些 汉字 。'), 'Aku tahu beberapa aksara Han.'), (S('我 觉得 汉语 非常 好玩儿 。'), 'Aku merasa bahasa Mandarin sangat menyenangkan.'), (S('我 不 知道 她 的 名字 。'), 'Aku tidak tahu namanya.')],
        fs('我 觉得 他 非常 好 。', '我 觉得 他 很 好 。', 'Menurut saya, dia sangat baik.', 'Kurasa dia baik banget.') + ' Salah umum: 我知道是他的名字 (kalimat pendek: 我知道他的名字).')
    a3 = art(['一些', '少', '一点儿'],
        '一些 (yì xiē) = beberapa / sedikit (jumlah tak tentu), dipakai sebelum kata benda: 一些书, 一些汉字. 少 (shǎo) = sedikit (lawan 多): 人很少. 一点儿 (yì diǎn r) = sedikit sekali, sesudah kata kerja atau sebelum kata benda: 会说一点儿. Beda: 一些 untuk benda yang bisa dihitung, 一点儿 untuk jumlah kecil. Kata sifat dengan 很: 很少 (sangat sedikit); jangan katakan 很一些 (butir HSK 1: 数量短语; 程度副词 有(一)点儿; 形容词谓语句).',
        [(S('他 买 了 一些 书 。'), 'Dia membeli beberapa buku.'), (S('我 会 说 一点儿 汉语 。'), 'Aku bisa berbicara sedikit bahasa Mandarin.'), (S('来 书店 的 人 很 少 。'), 'Orang yang datang ke toko buku sangat sedikit.')],
        fs('我 只 会 说 一点儿 中文 。', '我 会 说 一点儿 。', 'Saya hanya bisa berbicara sedikit bahasa Mandarin.', 'Aku bisa dikit.') + ' Salah umum: 我很一些汉字 (pakai 知道一些汉字).')
    a4 = art(['看见', '听见'],
        '看见 (kàn jiàn) = melihat / sudah terlihat; 听见 (tīng jiàn) = mendengar / sudah terdengar. 见 menandai hasil: 看 = melihat (kegiatan), 看见 = ternyata terlihat. Negatif memakai 没有: 我没有看见, 我没有听见. 了 menandai selesai: 我看见了 (aku sudah melihat) (看见 dan 听见 termasuk kosakata HSK 1; penjelasan “见 menandai hasil” adalah catatan tambahan, bukan butir tata bahasa HSK 1 tersendiri). Salah umum: 我不看见 (negatif hasil: 我没有看见).',
        [(S('你 看见 我 的 手机 了 吗 ？'), 'Apakah kamu melihat ponselku?'), (S('对不起 ， 我 没有 听见 。'), 'Maaf, aku tidak mendengar.'), (S('我 看见 他 了 。'), 'Aku sudah melihatnya.')],
        fs('请问 ， 您 看见 我 的 手机 了 吗 ？', '你 看见 我 的 手机 了 吗 ？', 'Permisi, apakah Anda melihat ponsel saya?', 'Lihat ponselku nggak?') + ' Salah umum: 我没看见了 (没有 + kata kerja tanpa 了: 我没有看见).')
    a5 = art(['怎么 + kata kerja', '想 + kata kerja', '会 + kata kerja'],
        '怎么 (zěn me) + kata kerja = bagaimana melakukannya: 怎么读, 怎么写. 想 (xiǎng) + kata kerja = ingin: 我想学习汉语. 会 (huì) + kata kerja = bisa karena sudah belajar: 我会写我的名字. Ketiganya ditaruh SEBELUM kata kerja. 也 (yě) = juga, sebelum kata kerja: 我也会写 (butir HSK 1: 疑问代词 怎么; 能愿动词 想, 会).',
        [(S('这 个 字 怎么 读 ？'), 'Huruf ini dibaca bagaimana?'), (S('我 想 学习 汉语 。'), 'Aku ingin belajar bahasa Mandarin.'), (S('我 也 会 写 我 的 名字 。'), 'Aku juga bisa menulis namaku.')],
        fs('请问 ， 这 个 字 怎么 读 ？', '这 个 字 怎么 读 ？', 'Permisi, huruf ini dibaca bagaimana?', 'Ini bacanya gimana?') + ' Salah umum: 怎么读这个字 untuk pertanyaan (怎么 sebelum kata kerja: 这个字怎么读).')
    return a1 + a2 + a3 + a4 + a5


VOC = [  # (hz, pinyin, arti, catatan)
 ('学习', 'xué xí', 'belajar', 'kata inti hari ini'), ('汉语', 'hàn yǔ', 'bahasa Mandarin', 'kata inti hari ini'), ('中文', 'zhōng wén', 'bahasa Mandarin (tulisan/umum)', 'kata inti hari ini'), ('中国', 'zhōng guó', 'Tiongkok', 'kata inti hari ini'),
 ('国', 'guó', 'negara', 'kata inti hari ini'), ('年', 'nián', 'tahun', 'kata inti hari ini'), ('去年', 'qù nián', 'tahun lalu', 'kata inti hari ini'), ('今年', 'jīn nián', 'tahun ini', 'kata inti hari ini'), ('明年', 'míng nián', 'tahun depan', 'kata inti hari ini'),
 ('知道', 'zhī dao', 'tahu', 'kata inti hari ini'), ('觉得', 'jué de', 'merasa; menurutku', 'kata inti hari ini'), ('非常', 'fēi cháng', 'sangat', 'kata inti hari ini'), ('看见', 'kàn jiàn', 'melihat; terlihat', 'kata inti hari ini'),
 ('一些', 'yì xiē', 'beberapa; sedikit', 'kata inti hari ini'), ('少', 'shǎo', 'sedikit', 'kata inti hari ini'), ('汉字', 'hàn zì', 'aksara Han; huruf Mandarin', 'kata pendukung'), ('字', 'zì', 'huruf; aksara', 'kata pendukung'),
 ('写', 'xiě', 'menulis', 'kata pendukung'), ('读', 'dú', 'membaca; dibaca', 'kata pendukung'), ('读书', 'dú shū', 'membaca; belajar', 'kata pendukung'), ('听见', 'tīng jiàn', 'mendengar', 'kata pendukung'),
 ('书店', 'shū diàn', 'toko buku', 'kata pendukung'), ('书', 'shū', 'buku', 'kata pendukung'), ('本', 'běn', 'penggolong buku', 'kata pendukung'), ('岁', 'suì', 'tahun (usia)', 'kata pendukung'),
 ('大学生', 'dà xué sheng', 'mahasiswa', 'kata pendukung'), ('朋友', 'péng you', 'teman', 'kata pendukung'), ('认识', 'rèn shi', 'berkenalan; mengenal', 'kata pendukung'), ('名字', 'míng zi', 'nama', 'kata pendukung'),
 ('好玩儿', 'hǎo wán r', 'menyenangkan; seru', 'kata pendukung'), ('便宜', 'pián yi', 'murah', 'kata pendukung'), ('怎么', 'zěn me', 'bagaimana', 'kata pendukung'), ('星期一', 'xīng qī yī', 'hari Senin', 'kata pendukung'),
 ('星期三', 'xīng qī sān', 'hari Rabu', 'kata pendukung'), ('星期五', 'xīng qī wǔ', 'hari Jumat', 'kata pendukung'), ('星期六', 'xīng qī liù', 'hari Sabtu', 'kata pendukung'), ('星期天', 'xīng qī tiān', 'hari Minggu', 'kata pendukung'),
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
    s = s.replace('l11-zh', 'l35-zh')
    s = re.sub(r'<title>.*?</title>', '<title>Listening 35 Short Conversation · Mandarin HSK 1</title>', s, count=1)
    a = s.index('<main class="wrap">'); b = s.index('</main>')
    sub = 'Fase 1, Selasa 22 Desember 2026. Format baru 20 soal: Bagian A tiga cerita berbeda (lima soal per cerita: tiga tersurat, dua tersirat), Bagian B lima dialog singkat (satu soal per dialog). Tema: belajar bahasa Mandarin dan mengenal Tiongkok (HSK 1).'
    head = ('<main class="wrap">\n  <div style="display:flex;flex-direction:column;gap:10px">\n    <h1>Listening 35: Short Conversation · Mandarin HSK 1</h1>\n    <p class="sub" lang="id">%s</p>\n'
            '    <ol class="how" lang="id">\n      <li>Putar audio tiap kartu (cerita dan dialog diputar dua kali), lalu jawab soalnya. Boleh diputar ulang.</li>\n'
            '      <li>Setelah menjawab, pembahasan terbuka: alasan pilihanmu bila salah, jawaban benar, contoh, dan tip. Skor dihitung dari 20. Transkrip, grammar, dan vocabulary terbuka setelah semua soal dijawab.</li>\n    </ol>\n'
            '    <div class="tools"><button type="button" class="btn" data-tog="nopy" data-l="Pinyin" aria-pressed="true">Pinyin: On</button><button type="button" class="btn" data-tog="notr" data-l="Terjemahan" aria-pressed="true">Terjemahan: On</button></div>\n  </div>\n') % sub
    pack = ('<section class="pack" id="l35-zh" lang="zh-Hans">' + cards() +
            '<div class="card"><div class="bar"><span class="score" aria-live="polite" lang="id">Belum dijawab</span><span style="display:flex;gap:8px;flex-wrap:wrap"><button type="button" class="btn peek" lang="id">Lihat semua pembahasan</button><button type="button" class="btn reset" lang="id">Ulangi</button></span></div></div>'
            '<div class="shared" hidden><div class="card"><h3 lang="id">Transkrip</h3>' + transcript() + '</div>'
            '<div class="card"><h3 lang="id">Grammar</h3><div class="exs" style="gap:12px">' + grammar() + '</div></div>'
            '<div class="card"><h3 lang="id">Vocabulary</h3>' + vocab_table() + '</div></div></section>\n'
            '<p class="sub" lang="id" style="font-size:.85rem">Sumber/acuan: silabus HSK 3.0 (2025), HSK 1 (butir 时量词 年 dan 岁, 年、月、日、星期表示法, 程度副词 非常 dan 有(一)点儿, 数量短语, 疑问代词 怎么, 能愿动词 想 dan 会, 否定副词 没(有)). Semua kata cerita, dialog, dan soal dari daftar HSK 1 (nama tokoh seperti 小红, 小王, 小明, 小李, 大卫, 王先生 bukan kosakata target). Audio: Kokoro TTS v1.1-zh (suara bawaan Mandarin), dicek dengan ASR SenseVoice; kelas dibuat dengan bantuan Claude.</p>\n')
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
