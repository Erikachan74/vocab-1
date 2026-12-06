"""Bangun halaman Listening-13 (Mandarin HSK 1, Senin 7 Des 2026): 20 soal."""
import sys, os, re, json, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zhlib
from zhlib import *
import zh1207_s
import zh1207_l_data as D
from zh1207_l_data import S, auto_tr, rich
ROOT = '/home/claude/vocab-1'
OUT = ROOT + '/listening-13/2026-12/listening-13_senin_7_12_2026.html'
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
            f = 'audio/l13-zh-%s.mp3' % gid
        else:
            k = int(gid[1]) - 1
            sid, title, desc, ls = D.DIALOGS[k]
            head = 'Bagian B · Dialog %d: %s' % (k + 1, title)
            sub = '%s Dialog 2-4 baris diputar dua kali, lalu satu pertanyaan dibacakan.' % desc
            f = 'audio/l13-zh-%s.mp3' % gid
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
    a1 = art(['想 + kata kerja (xiǎng + …)'],
        'Menyatakan keinginan: 想 + kata kerja = ingin/mau melakukan sesuatu. Susunan: Subjek + 想 + kata kerja + objek. Negatif: 不想 (tidak ingin). Ini butir resmi HSK 1 (能愿动词 想, 要).',
        [(S('爸爸 想 吃 饺子 。'), 'Ayah mau makan pangsit.'), (S('我 还 想 吃 一|yí 个 。'), 'Aku masih mau makan satu lagi.'), (S('我 想 在 家 做 晚饭 。'), 'Aku mau memasak makan malam di rumah.')],
        fs('请问 ， 您 想 喝 什么 ？', '喝 什么 ？', 'Permisi, Anda ingin minum apa?', 'Mau minum apa?') + ' Subjek boleh dilesapkan bila sudah jelas.')
    a2 = art(['… 吧 (ba)'],
        'Partikel 吧 di akhir kalimat = ajakan atau saran (“…ya / …yuk”). Ia melunakkan perintah dan sering dipakai bersama 我们 (kita).',
        [(S('我们 去 饭店 吃 饺子 吧 。'), 'Ayo kita pergi ke restoran makan pangsit.'), (S('你 晚上 来 我 家 吃 饭 吧 ！'), 'Datanglah malam ini ke rumahku untuk makan!'), (S('我们 吃 饭 吧 。'), 'Ayo kita makan.')],
        fs('请 来 我 家 吃 饭 。', '来 我 家 吃 饭 吧 。', 'Silakan datang makan di rumahku.', 'Datang makan di rumahku, yuk.') + ' 吧 tidak menyatakan paksaan.')
    a3 = art(['kata kerja + 了 (le)'],
        'Partikel 了 sesudah kata kerja = tindakan sudah terjadi (HSK 1: 了1). Belum terjadi: 还没有 / 没(有) + kata kerja (tanpa 了). Tanya: …了吗？',
        [(S('妈妈 做 了 两 个 鸡蛋 。'), 'Ibu sudah membuat dua butir telur.'), (S('你 吃 饭 了 吗 ？'), 'Kamu sudah makan?'), (S('还 没有 。'), 'Belum.')],
        fs('请问 ， 您 吃 饭 了 吗 ？', '吃 了 吗 ？', 'Permisi, apakah Anda sudah makan?', 'Sudah makan?') + ' Jangan pakai 不 untuk “belum”: pakai 没有.')
    return a1 + a2 + a3


VOC = [  # (hz, pinyin, arti, catatan)
 ('起床', 'qǐ chuáng', 'bangun (dari tidur)', 'kata baru, HSK 1'), ('早饭', 'zǎo fàn', 'sarapan', 'kata pendukung'), ('面包', 'miàn bāo', 'roti', 'kata baru hari ini'),
 ('鸡蛋', 'jī dàn', 'telur', 'kata baru hari ini'), ('牛奶', 'niú nǎi', 'susu', 'kata baru hari ini'), ('茶', 'chá', 'teh', 'kata baru hari ini'), ('水', 'shuǐ', 'air', 'kata baru hari ini'),
 ('饺子', 'jiǎo zi', 'pangsit', 'kata baru hari ini'), ('包子', 'bāo zi', 'bakpao', 'kata baru, HSK 1'), ('面条儿', 'miàn tiáor', 'mi', 'kata baru, HSK 1'), ('米饭', 'mǐ fàn', 'nasi', 'kata baru hari ini'),
 ('菜', 'cài', 'sayur; masakan', 'kata baru hari ini'), ('好吃', 'hǎo chī', 'enak (makanan)', 'kata baru hari ini'), ('饭店', 'fàn diàn', 'restoran', 'kata baru hari ini'), ('杯子', 'bēi zi', 'gelas, cangkir', 'kata baru hari ini'),
 ('超市', 'chāo shì', 'supermarket', 'kata baru, HSK 1'), ('打电话', 'dǎ diàn huà', 'menelepon', 'kata baru, HSK 1'), ('桌子', 'zhuō zi', 'meja', 'kata baru, HSK 1'), ('漂亮', 'piào liang', 'cantik, bagus', 'kata baru, HSK 1'),
 ('时间', 'shí jiān', 'waktu', 'kata baru, HSK 1'), ('水果', 'shuǐ guǒ', 'buah', 'kelas 4 Des'), ('想', 'xiǎng', 'mau, ingin', 'kata baru hari ini'),
]


def vocab_table():
    rows = ''
    for hz, py, ar, note in VOC:
        w = word(hz, py.replace('tiáor', 'tiáo r')); c = w.toks[0]['col']
        rows += '<tr><td class="w"><span class="hw w%d">%s</span></td><td><span class="hw w%d">%s</span></td><td class="mn" lang="id">%s (%s)</td></tr>' % (c, hz, c, py, ar, note)
    return '<div class="tw"><table><thead><tr><th>Kata</th><th>Pinyin</th><th>Arti</th></tr></thead><tbody>%s</tbody></table></div>' % rows


def build():
    s = open(ROOT + '/listening-11/2026-12/listening-11_jumat_4_12_2026.html', encoding='utf-8').read()
    s = s.replace('l11-zh', 'l13-zh')
    s = re.sub(r'<title>.*?</title>', '<title>Listening 13 Short Conversation · Mandarin HSK 1</title>', s, count=1)
    a = s.index('<main class="wrap">'); b = s.index('</main>')
    sub = 'Fase 1, Senin 7 Desember 2026. Format baru 20 soal: Bagian A tiga cerita berbeda (lima soal per cerita: tiga tersurat, dua tersirat), Bagian B lima dialog singkat (satu soal per dialog). Tema: makanan dan minuman (HSK 1).'
    head = ('<main class="wrap">\n  <div style="display:flex;flex-direction:column;gap:10px">\n    <h1>Listening 13: Short Conversation · Mandarin HSK 1</h1>\n    <p class="sub" lang="id">%s</p>\n'
            '    <ol class="how" lang="id">\n      <li>Putar audio tiap kartu (cerita dan dialog diputar dua kali), lalu jawab soalnya. Boleh diputar ulang.</li>\n'
            '      <li>Setelah menjawab, pembahasan terbuka: alasan pilihanmu bila salah, jawaban benar, contoh, dan tip. Skor dihitung dari 20. Transkrip, grammar, dan vocabulary terbuka setelah semua soal dijawab.</li>\n    </ol>\n'
            '    <div class="tools"><button type="button" class="btn" data-tog="nopy" data-l="Pinyin" aria-pressed="true">Pinyin: On</button><button type="button" class="btn" data-tog="notr" data-l="Terjemahan" aria-pressed="true">Terjemahan: On</button></div>\n  </div>\n') % sub
    pack = ('<section class="pack" id="l13-zh" lang="zh-Hans">' + cards() +
            '<div class="card"><div class="bar"><span class="score" aria-live="polite" lang="id">Belum dijawab</span><span style="display:flex;gap:8px;flex-wrap:wrap"><button type="button" class="btn peek" lang="id">Lihat semua pembahasan</button><button type="button" class="btn reset" lang="id">Ulangi</button></span></div></div>'
            '<div class="shared" hidden><div class="card"><h3 lang="id">Transkrip</h3>' + transcript() + '</div>'
            '<div class="card"><h3 lang="id">Grammar</h3><div class="exs" style="gap:12px">' + grammar() + '</div></div>'
            '<div class="card"><h3 lang="id">Vocabulary</h3>' + vocab_table() + '</div></div></section>\n'
            '<p class="sub" lang="id" style="font-size:.85rem">Sumber/acuan: silabus HSK 3.0 (2025), HSK 1 (butir 能愿动词 想/要, 助词 吧, 动态助词 了, 量词 个/块/口); ide pembahasan dari topik grammar Mandarin Bean. Semua kata cerita dan soal dari daftar HSK 1; nama tokoh (小明, 小红, 小王, 小李, 王先生) bukan kosakata target. Audio: Kokoro TTS v1.1-zh (suara bawaan Mandarin), dicek dengan ASR SenseVoice; kelas dibuat dengan bantuan Claude.</p>\n')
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
