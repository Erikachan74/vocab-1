"""Bangun halaman Listening-19 (Mandarin HSK 1, Rabu 9 Des 2026): 20 soal."""
import sys, os, re, json, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zhlib
from zhlib import *
import zh1210_l_lex
import zh1210_l_data as D
from zh1210_l_lex import S, auto_tr, rich
ROOT = '/home/claude/vocab-1'
OUT = ROOT + '/listening-19/2026-12/listening-19_kamis_10_12_2026.html'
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
            f = 'audio/l19-zh-%s.mp3' % gid
        else:
            k = int(gid[1]) - 1
            sid, title, desc, ls = D.DIALOGS[k]
            head = 'Bagian B · Dialog %d: %s' % (k + 1, title)
            sub = '%s Dialog 2-4 baris diputar dua kali, lalu satu pertanyaan dibacakan.' % desc
            f = 'audio/l19-zh-%s.mp3' % gid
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
    a1 = art(['几 点 ？ / ……点 ……'],
        'Menyebut dan menanyakan jam (butir HSK 1: 钟点表示法). Jam = angka + 点 (diǎn); setengah = 半 (bàn): 六点半 = 06.30. Tanya: 几点？ (jam berapa?). Kata waktu ditaruh SEBELUM kata kerja: 我六点半起床 (bukan 我起床六点半). Bagian hari: 早上 (pagi), 中午 (siang), 下午 (sore), 晚上 (malam).',
        [(S('现在 几 点 了 ？'), 'Sekarang jam berapa?'), (S('我 六 点 半 起床 。'), 'Aku bangun pukul setengah tujuh.'), (S('下午 四 点 ， 女儿 下课 。'), 'Sore pukul empat putriku pulang sekolah.')],
        fs('请问 ， 现在 几 点 ？', '现在 几 点 了 ？', 'Permisi, sekarang pukul berapa?', 'Sekarang jam berapa nih?') + ' Salah umum: 我起床六点半 (kata waktu harus di depan kata kerja).')
    a2 = art(['在 / 正在 + kata kerja (+ 呢)'],
        'Aksi yang sedang berlangsung (butir HSK 1: 进行态 “在/正在 + 动词 (+呢)”). 在 + kata kerja = sedang …; 正在 menekankan “tepat sekarang”; 呢 di akhir menambah nuansa “sedang … (lho)”. Negatif memakai 没 (在): 我没在看电视. Tanya: 你在做什么？',
        [(S('你 在 做 什么 ？'), 'Kamu sedang apa?'), (S('我 正在 看 电视 呢 。'), 'Aku sedang menonton televisi.'), (S('儿子 在 玩 电脑 。'), 'Putraku sedang main komputer.')],
        fs('他 正在 工作 。', '他 在 工作 呢 。', 'Dia sedang bekerja.', 'Dia lagi kerja nih.') + ' 在 sebagai penunjuk tempat (我在家) dan 在 sebagai “sedang” berbeda: 在 + tempat vs 在 + kata kerja.')
    a3 = art(['开车 去 上班', '回 家 吃 饭'],
        'Dua kata kerja berurutan (butir HSK 1: 连动句). Urutan kata kerja = urutan kejadian atau cara dulu baru tujuan: 开车去上班 (mengemudi, lalu pergi bekerja: cara + tujuan); 回家吃饭 (pulang, lalu makan). Tidak perlu kata penghubung.',
        [(S('我 开车 去 上班 。'), 'Aku mengemudi pergi bekerja.'), (S('我 坐 火车 回 家 。'), 'Aku naik kereta pulang ke rumah.'), (S('你 回 家 吃 饭 吧 。'), 'Pulanglah untuk makan ya.')],
        fs('我 坐 火车 去 学校 。', '我 坐 火车 去 上课 。', 'Aku naik kereta pergi ke sekolah.', 'Aku naik kereta berangkat kuliah.') + ' Salah umum: 我去开车上班 (urutan terbalik, kecuali artinya “aku pergi lalu mengemudi”).')
    a4 = art(['可以 + kata kerja + 吗 ？', '想 / 要 + kata kerja'],
        'Meminta izin dan keinginan. 可以 (kě yǐ) = boleh, diizinkan; 可以…吗？ = bolehkah …? Negatif: 不可以 = tidak boleh. 想 = ingin; 要 = mau/harus (还要工作 = masih harus bekerja). Lama waktu ditaruh sesudah kata kerja: 看半个小时, 工作一个小时.',
        [(S('我 想 看 半 个 小时 ， 可以 吗 ？'), 'Aku mau menonton setengah jam, boleh?'), (S('现在 不 可以 看 电视 。'), 'Sekarang tidak boleh menonton televisi.'), (S('我 晚上 还 要 工作 一|yí 个 小时 。'), 'Malam hari aku masih harus bekerja satu jam.')],
        fs('请问 ， 我 可以 坐 这儿 吗 ？', '我 可以 看 电视 吗 ？', 'Permisi, bolehkah aku duduk di sini?', 'Boleh nonton TV?') + ' 可以 dan 能 sama-sama “bisa”, tetapi 可以 untuk izin; 能 untuk kemampuan atau kemungkinan.')
    return a1 + a2 + a3 + a4


VOC = [  # (hz, pinyin, arti, catatan)
 ('起床', 'qǐ chuáng', 'bangun tidur', 'kata baru hari ini'), ('上班', 'shàng bān', 'berangkat/masuk kerja', 'kata baru hari ini'), ('下班', 'xià bān', 'pulang kerja', 'kata baru hari ini'),
 ('上学', 'shàng xué', 'berangkat sekolah', 'kata baru hari ini'), ('下课', 'xià kè', 'pulang sekolah, kelas selesai', 'kata baru hari ini'), ('中午', 'zhōng wǔ', 'siang hari (sekitar jam 12)', 'kata baru hari ini'),
 ('做饭', 'zuò fàn', 'memasak', 'kata baru hari ini'), ('读书', 'dú shū', 'belajar, membaca buku', 'kata baru hari ini'), ('开车', 'kāi chē', 'mengemudi', 'kata baru hari ini'),
 ('电视', 'diàn shì', 'televisi', 'kata baru hari ini'), ('电脑', 'diàn nǎo', 'komputer', 'kata baru hari ini'), ('时间', 'shí jiān', 'waktu', 'kata baru hari ini'),
 ('小时', 'xiǎo shí', 'jam (satuan waktu)', 'kata baru hari ini'), ('分钟', 'fēn zhōng', 'menit', 'kata baru hari ini'), ('火车', 'huǒ chē', 'kereta api', 'kata baru hari ini'),
 ('一下', 'yí xià', 'sebentar (setelah kata kerja)', 'kata pendukung'), ('可以', 'kě yǐ', 'boleh; bisa', 'kata pendukung'), ('没事', 'méi shì', 'tidak apa-apa', 'kata pendukung'), ('大学生', 'dà xué shēng', 'mahasiswa', 'kata pendukung'),
 ('公司', 'gōng sī', 'perusahaan, kantor', 'kata baru, HSK 1'), ('坐', 'zuò', 'naik, duduk', 'kata baru, HSK 1'), ('正在', 'zhèng zài', 'sedang', 'kata baru, HSK 1'), ('睡觉', 'shuì jiào', 'tidur', 'kata baru, HSK 1'),
 ('工作', 'gōng zuò', 'bekerja; pekerjaan', 'kata baru, HSK 1'), ('午饭', 'wǔ fàn', 'makan siang', 'kata baru, HSK 1'), ('早饭', 'zǎo fàn', 'sarapan', 'kata baru, HSK 1'), ('孩子', 'hái zi', 'anak', 'kata baru, HSK 1'),
 ('找', 'zhǎo', 'mencari; menjemput', 'kata baru, HSK 1'), ('晚', 'wǎn', 'terlambat; malam', 'kata baru, HSK 1'), ('半', 'bàn', 'setengah', 'kata baru, HSK 1'),
]


def vocab_table():
    rows = ''
    for hz, py, ar, note in VOC:
        w = word(hz, py.replace('tiáor', 'tiáo r')); c = w.toks[0]['col']
        rows += '<tr><td class="w"><span class="hw w%d">%s</span></td><td><span class="hw w%d">%s</span></td><td class="mn" lang="id">%s (%s)</td></tr>' % (c, hz, c, py, ar, note)
    return '<div class="tw"><table><thead><tr><th>Kata</th><th>Pinyin</th><th>Arti</th></tr></thead><tbody>%s</tbody></table></div>' % rows


def build():
    s = open(ROOT + '/listening-11/2026-12/listening-11_jumat_4_12_2026.html', encoding='utf-8').read()
    s = s.replace('l11-zh', 'l19-zh')
    s = re.sub(r'<title>.*?</title>', '<title>Listening 19 Short Conversation · Mandarin HSK 1</title>', s, count=1)
    a = s.index('<main class="wrap">'); b = s.index('</main>')
    sub = 'Fase 1, Kamis 10 Desember 2026. Format baru 20 soal: Bagian A tiga cerita berbeda (lima soal per cerita: tiga tersurat, dua tersirat), Bagian B lima dialog singkat (satu soal per dialog). Tema: cuaca dan pakaian (HSK 1).'
    head = ('<main class="wrap">\n  <div style="display:flex;flex-direction:column;gap:10px">\n    <h1>Listening 19: Short Conversation · Mandarin HSK 1</h1>\n    <p class="sub" lang="id">%s</p>\n'
            '    <ol class="how" lang="id">\n      <li>Putar audio tiap kartu (cerita dan dialog diputar dua kali), lalu jawab soalnya. Boleh diputar ulang.</li>\n'
            '      <li>Setelah menjawab, pembahasan terbuka: alasan pilihanmu bila salah, jawaban benar, contoh, dan tip. Skor dihitung dari 20. Transkrip, grammar, dan vocabulary terbuka setelah semua soal dijawab.</li>\n    </ol>\n'
            '    <div class="tools"><button type="button" class="btn" data-tog="nopy" data-l="Pinyin" aria-pressed="true">Pinyin: On</button><button type="button" class="btn" data-tog="notr" data-l="Terjemahan" aria-pressed="true">Terjemahan: On</button></div>\n  </div>\n') % sub
    pack = ('<section class="pack" id="l19-zh" lang="zh-Hans">' + cards() +
            '<div class="card"><div class="bar"><span class="score" aria-live="polite" lang="id">Belum dijawab</span><span style="display:flex;gap:8px;flex-wrap:wrap"><button type="button" class="btn peek" lang="id">Lihat semua pembahasan</button><button type="button" class="btn reset" lang="id">Ulangi</button></span></div></div>'
            '<div class="shared" hidden><div class="card"><h3 lang="id">Transkrip</h3>' + transcript() + '</div>'
            '<div class="card"><h3 lang="id">Grammar</h3><div class="exs" style="gap:12px">' + grammar() + '</div></div>'
            '<div class="card"><h3 lang="id">Vocabulary</h3>' + vocab_table() + '</div></div></section>\n'
            '<p class="sub" lang="id" style="font-size:.85rem">Sumber/acuan: silabus HSK 3.0 (2025), HSK 1 (butir 钟点表示法 jam dengan 点/半 dan 几点, 进行态 在/正在 + kata kerja (+呢), 连动句 开车去上班, 可以 untuk izin). Semua kata cerita dan soal dari daftar HSK 1; nama tokoh (小明, 小红, 小王, 大卫, 王先生, 李老师) bukan kosakata target. Audio: Kokoro TTS v1.1-zh (suara bawaan Mandarin), dicek dengan ASR SenseVoice; kelas dibuat dengan bantuan Claude.</p>\n')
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
