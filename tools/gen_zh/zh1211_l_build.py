"""Bangun halaman Listening-21 (Mandarin HSK 1, Jumat 11 Des 2026): 20 soal."""
import sys, os, re, json, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zhlib
from zhlib import *
import zh1211_l_lex
import zh1211_l_data as D
from zh1211_l_lex import S, auto_tr, rich
ROOT = '/home/claude/vocab-1'
OUT = ROOT + '/listening-21/2026-12/listening-21_jumat_11_12_2026.html'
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
            f = 'audio/l21-zh-%s.mp3' % gid
        else:
            k = int(gid[1]) - 1
            sid, title, desc, ls = D.DIALOGS[k]
            head = 'Bagian B · Dialog %d: %s' % (k + 1, title)
            sub = '%s Dialog 2-4 baris diputar dua kali, lalu satu pertanyaan dibacakan.' % desc
            f = 'audio/l21-zh-%s.mp3' % gid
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
    a1 = art(['喜欢 / 爱 + kata kerja atau benda'],
        'Menyatakan kesukaan (butir HSK 1: 动宾短语, kata kerja dengan objek). 喜欢 (xǐ huan) = suka; 爱 (ài) = suka sekali, lebih kuat. Objeknya boleh kata kerja (喜欢睡觉, 喜欢玩) atau kata benda (喜欢猫). Negatif: 不喜欢. Penguat ditaruh di depan: 很喜欢. “Juga suka”: 也喜欢.',
        [(S('咪咪 喜欢 睡觉 ， 也 喜欢 玩 。'), 'Mimi suka tidur dan juga suka bermain.'), (S('我 很 喜欢 看 电影 。'), 'Aku sangat suka menonton film.'), (S('我 爱 咪咪 。'), 'Aku sayang Mimi.')],
        fs('我 非常 喜欢 唱 歌 。', '我 爱 唱 歌 ！', 'Aku sangat menyukai bernyanyi.', 'Aku cinta nyanyi!') + ' Salah umum: 我喜欢很唱歌 (penguat 很 harus di depan 喜欢: 我很喜欢唱歌).')
    a2 = art(['一 只 猫 · 两 只 狗 · 一 本 书'],
        'Penggolong (butir HSK 1: 名量词, 专用名量词 只 / 本 / 个). Pola: angka + penggolong + benda. 只 (zhī) untuk hewan; 本 (běn) untuk buku; 个 (gè) penggolong umum. “Dua” sebelum penggolong = 两 (liǎng), bukan 二. 一 (yī) berubah nada: 一只 dibaca yì zhī, 一个 dibaca yí ge.',
        [(S('我 有 一|yì 只 猫 。'), 'Aku punya seekor kucing.'), (S('他 有 两 只 狗 。'), 'Dia punya dua ekor anjing.'), (S('这 是 我 的 一|yì 本 书 。'), 'Ini adalah sebuah bukuku.')],
        fs('请问 ， 你 有 几 只 猫 ？', '你 家 有 猫 吗 ？', 'Permisi, kamu punya berapa ekor kucing?', 'Di rumahmu ada kucing nggak?') + ' Salah umum: 二只猫 (harus 两只猫); 一个猫 (hewan memakai 只).')
    a3 = art(['好 + kata kerja', '太 … 了'],
        'Kata sifat bentukan 好 + kata kerja berarti “enak/menyenangkan untuk …”: 好听 (enak didengar), 好看 (bagus dilihat), 好玩儿 (seru dimainkan). Penguat (butir HSK 1: 程度副词 很, 真, 太, 非常) ditaruh di depannya: 很好听, 真好看, 太好玩儿了 (太 … 了 = sekali/terlalu).',
        [(S('她 的 歌 很 好听 。'), 'Lagunya sangat enak didengar.'), (S('这 个 电影 真 好看 。'), 'Film ini sungguh bagus.'), (S('电影 很 好玩儿 。'), 'Filmnya seru.')],
        fs('这 个 电影 非常 好看 。', '这 个 电影 太 好看 了 ！', 'Film ini sangat bagus.', 'Film ini bagus banget!') + ' 好 sendirian = baik; 好 + kata kerja = enak untuk dilakukan, jadi 好听 bukan “baik mendengar”.')
    a4 = art(['也', '都', '再'],
        'Tiga kata keterangan (butir HSK 1: 也 关联副词, 都 范围副词, 再 频率副词) yang selalu di depan kata kerja. 也 (yě) = juga; 都 (dōu) = semuanya; 再 (zài) = lagi, untuk kejadian yang akan datang. Kalau berdampingan: 也 sebelum 都: 我们也都喜欢.',
        [(S('小王 喜欢 看 电影 ， 我 也 喜欢 。'), 'Xiao Wang suka menonton film, aku juga suka.'), (S('爸爸 妈妈 都 在 外边 听 。'), 'Ayah dan ibu semuanya mendengarkan di luar.'), (S('明天 我们 再 来 吧 。'), 'Besok kita datang lagi ya.')],
        fs('我们 都 喜欢 看 电影 。', '我们 也 都 爱 看 电影 。', 'Kami semua suka menonton film.', 'Kami juga semuanya suka nonton film.') + ' Salah umum: 我喜欢也 (也 harus sebelum kata kerja); 再 untuk masa depan, sedangkan perulangan yang sudah terjadi memakai 又 (belum dipelajari).')
    return a1 + a2 + a3 + a4


VOC = [  # (hz, pinyin, arti, catatan)
 ('喜欢', 'xǐ huan', 'suka', 'kata baru hari ini'), ('爱', 'ài', 'suka sekali; cinta', 'kata baru hari ini'), ('唱', 'chàng', 'bernyanyi', 'kata baru hari ini'), ('歌', 'gē', 'lagu', 'kata baru hari ini'),
 ('玩', 'wán', 'bermain', 'kata baru hari ini'), ('好玩儿', 'hǎo wán r', 'seru; menyenangkan', 'kata baru hari ini'), ('电影', 'diàn yǐng', 'film', 'kata baru hari ini'), ('听', 'tīng', 'mendengarkan', 'kata baru hari ini'),
 ('好听', 'hǎo tīng', 'enak didengar', 'kata baru hari ini'), ('狗', 'gǒu', 'anjing', 'kata baru hari ini'), ('猫', 'māo', 'kucing', 'kata baru hari ini'), ('只', 'zhī', 'ekor (penggolong hewan)', 'kata baru hari ini'),
 ('它', 'tā', 'dia (untuk hewan atau benda)', 'kata baru hari ini'), ('写', 'xiě', 'menulis', 'kata baru hari ini'), ('星期天', 'xīng qī tiān', 'hari Minggu', 'kata baru hari ini'),
 ('朋友', 'péng you', 'teman', 'kata pendukung'), ('都', 'dōu', 'semuanya', 'kata pendukung'),
 ('汉字', 'hàn zì', 'huruf Mandarin', 'kata baru, HSK 1'), ('漂亮', 'piào liang', 'cantik; bagus', 'kata baru, HSK 1'), ('妹妹', 'mèi mei', 'adik perempuan', 'kata baru, HSK 1'), ('房间', 'fáng jiān', 'kamar', 'kata baru, HSK 1'),
 ('岁', 'suì', 'tahun (umur)', 'kata baru, HSK 1'), ('再', 'zài', 'lagi', 'kata baru, HSK 1'), ('电影院', 'diàn yǐng yuàn', 'bioskop', 'kata baru, HSK 1'), ('觉得', 'jué de', 'merasa; menganggap', 'kata baru, HSK 1'),
 ('钱', 'qián', 'uang; harga', 'kata baru, HSK 1'), ('贵', 'guì', 'mahal', 'kata baru, HSK 1'), ('弟弟', 'dì di', 'adik laki-laki', 'kata baru, HSK 1'), ('生病', 'shēng bìng', 'sakit', 'kata baru, HSK 1'), ('医院', 'yī yuàn', 'rumah sakit', 'kata baru, HSK 1'),
 ('睡觉', 'shuì jiào', 'tidur', 'kata baru, HSK 1'), ('学习', 'xué xí', 'belajar', 'kata baru, HSK 1'),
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
    s = s.replace('l11-zh', 'l21-zh')
    s = re.sub(r'<title>.*?</title>', '<title>Listening 21 Short Conversation · Mandarin HSK 1</title>', s, count=1)
    a = s.index('<main class="wrap">'); b = s.index('</main>')
    sub = 'Fase 1, Jumat 11 Desember 2026. Format baru 20 soal: Bagian A tiga cerita berbeda (lima soal per cerita: tiga tersurat, dua tersirat), Bagian B lima dialog singkat (satu soal per dialog). Tema: hobi dan hewan peliharaan (HSK 1).'
    head = ('<main class="wrap">\n  <div style="display:flex;flex-direction:column;gap:10px">\n    <h1>Listening 21: Short Conversation · Mandarin HSK 1</h1>\n    <p class="sub" lang="id">%s</p>\n'
            '    <ol class="how" lang="id">\n      <li>Putar audio tiap kartu (cerita dan dialog diputar dua kali), lalu jawab soalnya. Boleh diputar ulang.</li>\n'
            '      <li>Setelah menjawab, pembahasan terbuka: alasan pilihanmu bila salah, jawaban benar, contoh, dan tip. Skor dihitung dari 20. Transkrip, grammar, dan vocabulary terbuka setelah semua soal dijawab.</li>\n    </ol>\n'
            '    <div class="tools"><button type="button" class="btn" data-tog="nopy" data-l="Pinyin" aria-pressed="true">Pinyin: On</button><button type="button" class="btn" data-tog="notr" data-l="Terjemahan" aria-pressed="true">Terjemahan: On</button></div>\n  </div>\n') % sub
    pack = ('<section class="pack" id="l21-zh" lang="zh-Hans">' + cards() +
            '<div class="card"><div class="bar"><span class="score" aria-live="polite" lang="id">Belum dijawab</span><span style="display:flex;gap:8px;flex-wrap:wrap"><button type="button" class="btn peek" lang="id">Lihat semua pembahasan</button><button type="button" class="btn reset" lang="id">Ulangi</button></span></div></div>'
            '<div class="shared" hidden><div class="card"><h3 lang="id">Transkrip</h3>' + transcript() + '</div>'
            '<div class="card"><h3 lang="id">Grammar</h3><div class="exs" style="gap:12px">' + grammar() + '</div></div>'
            '<div class="card"><h3 lang="id">Vocabulary</h3>' + vocab_table() + '</div></div></section>\n'
            '<p class="sub" lang="id" style="font-size:.85rem">Sumber/acuan: silabus HSK 3.0 (2025), HSK 1 (butir 动宾短语 喜欢/爱, 名量词 只/本/个, 程度副词 很/真/太, 副词 也/都/再). Semua kata cerita dan soal dari daftar HSK 1; nama tokoh (小明, 小红, 小王, 小李, 大卫, 咪咪) bukan kosakata target. Audio: Kokoro TTS v1.1-zh (suara bawaan Mandarin), dicek dengan ASR SenseVoice; kelas dibuat dengan bantuan Claude.</p>\n')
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
