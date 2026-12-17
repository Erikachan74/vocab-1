"""Bangun halaman Listening-31 (Mandarin HSK 1, Jumat 18 Des 2026): 20 soal."""
import sys, os, re, json, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zhlib
from zhlib import *
import zh1218_l_lex
import zh1218_l_data as D
from zh1218_l_lex import S, auto_tr, rich
ROOT = '/home/claude/vocab-1'
OUT = ROOT + '/listening-31/2026-12/listening-31_jumat_18_12_2026.html'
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
            f = 'audio/l31-zh-%s.mp3' % gid
        else:
            k = int(gid[1]) - 1
            sid, title, desc, ls = D.DIALOGS[k]
            head = 'Bagian B · Dialog %d: %s' % (k + 1, title)
            sub = '%s Dialog 2-4 baris diputar dua kali, lalu satu pertanyaan dibacakan.' % desc
            f = 'audio/l31-zh-%s.mp3' % gid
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
    a1 = art(['问', '问题', '请问'],
        '问 (wèn) = bertanya; 问题 (wèn tí) = pertanyaan atau masalah. Orang yang ditanya ditaruh langsung setelah 问: 问老师 = bertanya pada guru; 老师问大家 = guru bertanya kepada semuanya. 有问题 = punya pertanyaan / ada masalah: 我有一个问题. 请问 (qǐng wèn) = permisi, mau bertanya (sopan, dipakai di awal). 问一下 = bertanya sebentar (butir HSK 1: 动量补语 一下).',
        [(S('老师 问 大家 ： “ 你们 知道 吗 ？ ”'), 'Guru bertanya kepada semuanya: “Apakah kalian tahu?”'), (S('我 有 一|yí 个 问题 。'), 'Aku punya satu pertanyaan.'), (S('我 想 问 一|yí 下 老师 。'), 'Aku ingin bertanya sebentar pada guru.')],
        fs('请问 ， 我 可以 问 一|yí 个 问题 吗 ？', '我 有 一|yí 个 问题 。', 'Permisi, bolehkah saya mengajukan satu pertanyaan?', 'Aku punya satu pertanyaan.') + ' Salah umum: 我问给老师 (tanpa 给: 问老师).')
    a2 = art(['你们', '她们', '大家'],
        '们 (men) ditambahkan setelah kata ganti orang untuk jamak (butir HSK 1: 们): 我们 (kami / kita), 你们 (kalian), 他们 (mereka, laki-laki atau campuran), 她们 (mereka, semuanya perempuan). Bunyi tā men sama untuk 他们 dan 她们, hanya hanzinya beda. 大家 (dà jiā) = semuanya / semua orang, sudah jamak, jadi tidak ditambah 们: 大家好 = halo semuanya. 大家 sering diikuti 都: 大家都知道 = semua tahu. Salah umum: 大家们.',
        [(S('你们 是 学生 吗 ？'), 'Apakah kalian murid?'), (S('她们 都 是 小学生 。'), 'Mereka (perempuan) semuanya murid SD.'), (S('大家 都 喜欢 李老师 。'), 'Semuanya suka Bu Li.')],
        fs('大家 好 ， 请 坐 。', '你们 好 ， 坐 吧 。', 'Halo semuanya, silakan duduk.', 'Halo kalian, duduk saja.'))
    a3 = art(['哪个', '哪 本'],
        '哪 (nǎ) = yang mana (butir HSK 1: 疑问代词 哪). Pola: 哪 + penggolong + benda: 哪个老师 = guru yang mana; 哪本书 = buku yang mana; 哪个 sendirian = yang mana. Penggolong mengikuti bendanya: 个 untuk orang dan benda umum, 本 untuk buku. Jangan tertukar dengan 那 (nà, nada 4) = itu: 那个 = yang itu. Nada 3 pada 哪 (nǎ) = tanya, nada 4 pada 那 (nà) = menunjuk. Jawaban: 是 + pilihan atau 这个 / 那个.',
        [(S('你 的 老师 是 哪 个 ？'), 'Yang mana gurumu?'), (S('哪 本 书 好 ？'), 'Buku yang mana yang bagus?'), (S('我 想 买 那 本 书 。'), 'Aku ingin membeli buku yang itu.')],
        fs('请问 ， 哪 个 是 您 的 书 ？', '哪 个 是 你 的 书 ？', 'Permisi, yang mana bukumu?', 'Yang mana bukumu?') + ' Salah umum: 你的老师是哪? (tanpa penggolong terdengar aneh; pakai 哪个).')
    a4 = art(['会 + kata kerja', '不 会'],
        '会 (huì) + kata kerja = bisa / pandai karena sudah dipelajari (butir HSK 1: 能愿动词 会、能). 我会写这个字 = aku bisa menulis huruf ini. Negatif 不会 (bú huì, 不 berubah jadi bú sebelum nada 4): 我不会写 = aku belum bisa menulis. Tanya: 你会写吗？ atau bentuk ya-tidak: 你会不会写？ Topik boleh dipindah ke depan kalimat: 这个字，我不会写. 会 untuk kemampuan hasil belajar; bandingkan 可以 (boleh).',
        [(S('你 会 写 这 个 字 吗 ？'), 'Apakah kamu bisa menulis huruf ini?'), (S('这 个 字 我 不|bú 会 写 。'), 'Huruf ini aku tidak bisa menulisnya.'), (S('她 会 说 汉语 。'), 'Dia bisa berbicara bahasa Mandarin.')],
        fs('请问 ， 您 会 说 汉语 吗 ？', '你 会 说 汉语 吗 ？', 'Permisi, apakah Anda bisa berbicara bahasa Mandarin?', 'Kamu bisa bahasa Mandarin?') + ' Salah umum: 我会不写 (negatif ditaruh sebelum 会: 我不会写).')
    a5 = art(['都', '只 有'],
        '都 (dōu) = semua; ditaruh SEBELUM kata kerja dan mengumpulkan subjek yang jamak (butir HSK 1: 副词 都): 大家都不说话 = semua diam; 她们都是小学生 = mereka semuanya murid SD. 只 (zhǐ) = hanya (di sini dibaca zhǐ, nada 3; berbeda dengan penggolong hewan 只 zhī). 只有 + orang + kata kerja = hanya … yang …: 只有我说 = hanya aku yang berbicara. Tambahan: 也 (juga) dan 都 (semua) sama-sama sebelum kata kerja: 我也吃面条儿.',
        [(S('我们 都 是 学生 。'), 'Kami semua murid.'), (S('大家 都 不|bù 说话 ， 只|zhǐ 有 我 说 。'), 'Semua diam, hanya aku yang berbicara.'), (S('她们 都 会 写 汉字 。'), 'Mereka semua bisa menulis huruf Mandarin.')],
        fs('大家 都 来 了 ， 请 坐 。', '都 来 了 ， 坐 吧 。', 'Semuanya sudah datang, silakan duduk.', 'Semua sudah datang, duduk saja.') + ' Salah umum: 都我们是学生 (都 sesudah subjek: 我们都是学生).')
    return a1 + a2 + a3 + a4 + a5


VOC = [  # (hz, pinyin, arti, catatan)
 ('问题', 'wèn tí', 'pertanyaan; masalah', 'kata inti hari ini'), ('大家', 'dà jiā', 'semuanya', 'kata inti hari ini'), ('你们', 'nǐ men', 'kalian', 'kata inti hari ini'), ('她们', 'tā men', 'mereka (perempuan)', 'kata inti hari ini'),
 ('哪个', 'nǎ ge', 'yang mana', 'kata inti hari ini'), ('女士', 'nǚ shì', 'ibu; wanita (sopan)', 'kata inti hari ini'), ('问', 'wèn', 'bertanya', 'kata inti hari ini'), ('知道', 'zhī dào', 'tahu', 'kata inti hari ini'),
 ('字', 'zì', 'huruf; karakter', 'kata inti hari ini'), ('汉字', 'hàn zì', 'huruf Mandarin', 'kata inti hari ini'), ('写', 'xiě', 'menulis', 'kata inti hari ini'), ('读', 'dú', 'membaca', 'kata inti hari ini'),
 ('读书', 'dú shū', 'membaca; belajar', 'kata inti hari ini'), ('书', 'shū', 'buku', 'kata inti hari ini'), ('书店', 'shū diàn', 'toko buku', 'kata inti hari ini'), ('本', 'běn', 'penggolong buku', 'kata inti hari ini'),
 ('课', 'kè', 'pelajaran; kelas', 'kata inti hari ini'), ('下课', 'xià kè', 'kelas selesai', 'kata inti hari ini'), ('汉语', 'hàn yǔ', 'bahasa Mandarin', 'kata inti hari ini'), ('学习', 'xué xí', 'belajar', 'kata inti hari ini'),
 ('小学生', 'xiǎo xué shēng', 'murid SD', 'kata inti hari ini'), ('会', 'huì', 'bisa (karena belajar)', 'kata inti hari ini'), ('只', 'zhǐ', 'hanya', 'kata inti hari ini'), ('都', 'dōu', 'semua', 'kata inti hari ini'),
 ('爱', 'ài', 'cinta; suka', 'kata pendukung'), ('岁', 'suì', 'tahun (umur)', 'kata pendukung'), ('女儿', 'nǚ ér', 'putri', 'kata pendukung'), ('听见', 'tīng jiàn', 'mendengar (terdengar)', 'kata pendukung'),
 ('块', 'kuài', 'yuan', 'kata pendukung'), ('米饭', 'mǐ fàn', 'nasi', 'kata pendukung'), ('面条儿', 'miàn tiáo r', 'mi', 'kata pendukung'), ('老师', 'lǎo shī', 'guru', 'kata pendukung'), ('同学', 'tóng xué', 'teman sekelas', 'kata pendukung'),
 ('对', 'duì', 'benar', 'kata pendukung'), ('坐', 'zuò', 'duduk', 'kata pendukung'), ('没关系', 'méi guān xi', 'tidak apa-apa', 'kata pendukung'), ('对不起', 'duì bu qǐ', 'maaf', 'kata pendukung'),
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
    s = s.replace('l11-zh', 'l31-zh')
    s = re.sub(r'<title>.*?</title>', '<title>Listening 31 Short Conversation · Mandarin HSK 1</title>', s, count=1)
    a = s.index('<main class="wrap">'); b = s.index('</main>')
    sub = 'Fase 1, Jumat 18 Desember 2026. Format baru 20 soal: Bagian A tiga cerita berbeda (lima soal per cerita: tiga tersurat, dua tersirat), Bagian B lima dialog singkat (satu soal per dialog). Tema: di kelas: belajar bersama (HSK 1).'
    head = ('<main class="wrap">\n  <div style="display:flex;flex-direction:column;gap:10px">\n    <h1>Listening 31: Short Conversation · Mandarin HSK 1</h1>\n    <p class="sub" lang="id">%s</p>\n'
            '    <ol class="how" lang="id">\n      <li>Putar audio tiap kartu (cerita dan dialog diputar dua kali), lalu jawab soalnya. Boleh diputar ulang.</li>\n'
            '      <li>Setelah menjawab, pembahasan terbuka: alasan pilihanmu bila salah, jawaban benar, contoh, dan tip. Skor dihitung dari 20. Transkrip, grammar, dan vocabulary terbuka setelah semua soal dijawab.</li>\n    </ol>\n'
            '    <div class="tools"><button type="button" class="btn" data-tog="nopy" data-l="Pinyin" aria-pressed="true">Pinyin: On</button><button type="button" class="btn" data-tog="notr" data-l="Terjemahan" aria-pressed="true">Terjemahan: On</button></div>\n  </div>\n') % sub
    pack = ('<section class="pack" id="l31-zh" lang="zh-Hans">' + cards() +
            '<div class="card"><div class="bar"><span class="score" aria-live="polite" lang="id">Belum dijawab</span><span style="display:flex;gap:8px;flex-wrap:wrap"><button type="button" class="btn peek" lang="id">Lihat semua pembahasan</button><button type="button" class="btn reset" lang="id">Ulangi</button></span></div></div>'
            '<div class="shared" hidden><div class="card"><h3 lang="id">Transkrip</h3>' + transcript() + '</div>'
            '<div class="card"><h3 lang="id">Grammar</h3><div class="exs" style="gap:12px">' + grammar() + '</div></div>'
            '<div class="card"><h3 lang="id">Vocabulary</h3>' + vocab_table() + '</div></div></section>\n'
            '<p class="sub" lang="id" style="font-size:.85rem">Sumber/acuan: silabus HSK 3.0 (2025), HSK 1 (butir 疑问代词 哪, 们 pada kata ganti, 能愿动词 会, 副词 都, 量词 本、个、块). Semua kata cerita, dialog, dan soal dari daftar HSK 1 (nama tokoh seperti 小红, 小王, 小明, 大卫, 李老师 bukan kosakata target; 只有 = 只 + 有). Audio: Kokoro TTS v1.1-zh (suara bawaan Mandarin), dicek dengan ASR SenseVoice; kelas dibuat dengan bantuan Claude.</p>\n')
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
