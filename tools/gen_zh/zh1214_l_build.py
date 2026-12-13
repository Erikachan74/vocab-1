"""Bangun halaman Listening-23 (Mandarin HSK 1, Senin 14 Des 2026): 20 soal."""
import sys, os, re, json, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zhlib
from zhlib import *
import zh1214_l_lex
import zh1214_l_data as D
from zh1214_l_lex import S, auto_tr, rich
ROOT = '/home/claude/vocab-1'
OUT = ROOT + '/listening-23/2026-12/listening-23_senin_14_12_2026.html'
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
            f = 'audio/l23-zh-%s.mp3' % gid
        else:
            k = int(gid[1]) - 1
            sid, title, desc, ls = D.DIALOGS[k]
            head = 'Bagian B · Dialog %d: %s' % (k + 1, title)
            sub = '%s Dialog 2-4 baris diputar dua kali, lalu satu pertanyaan dibacakan.' % desc
            f = 'audio/l23-zh-%s.mp3' % gid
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
    a1 = art(['生病 · 看病 · 睡觉 · 上课'],
        'Kata kerja + objek yang menyatu (butir HSK 1: 离合词, kata kerja berobjek yang bisa “dipisah”). 生病 (shēng bìng) = jatuh sakit, 看病 (kàn bìng) = berobat, 睡觉 (shuì jiào) = tidur, 上课 (shàng kè) = masuk kelas. Objeknya sudah ada di dalam kata, jadi tidak diberi objek lagi: tidak ada 睡觉床. Negatif: 不|bú 睡觉, 没来上课. Penguat (很, 太) tidak dipasang di depan 生病; yang benar: 生病了.',
        [(S('今天 早上 我 生病 了 。'), 'Pagi ini aku sakit.'), (S('妈妈 和 我 去 医院 看病 。'), 'Ibu dan aku pergi ke rumah sakit untuk berobat.'), (S('你 不|bú 睡觉 吗 ？'), 'Kamu tidak tidur?')],
        fs('我 今天 不 能 去 学校 ， 我 生病 了 。', '我 病 了 ， 今天 没 去 学校 。', 'Hari ini aku tidak dapat pergi ke sekolah, aku sakit.', 'Aku sakit, hari ini tidak ke sekolah.') + ' Salah umum: 我很生病 (penguat 很 tidak dipakai dengan 生病; pakai 生病了 atau 病了).')
    a2 = art(['了 (perubahan keadaan)'],
        'Partikel 了 di akhir kalimat (butir HSK 1: 了2, perubahan keadaan) berarti “sekarang sudah begitu” (tadinya tidak). 生病了 = sudah jadi sakit; 不热了 = sudah tidak panas lagi; 想吃饭了 = sekarang sudah mau makan. Bandingkan dengan 了 sesudah kata kerja untuk perbuatan selesai: 去了医院 = sudah pergi ke rumah sakit.',
        [(S('我 生病 了 。'), 'Aku sakit (sekarang jadi sakit).'), (S('我 不|bú 热 了 ， 也 想 吃 饭 了 。'), 'Aku sudah tidak panas lagi, dan sudah mau makan lagi.'), (S('我 去 了 医院 。'), 'Aku sudah pergi ke rumah sakit.')],
        fs('我 现在 不|bú 热 了 ， 好 一些 了 。', '我 好 多 了 。', 'Sekarang aku sudah tidak panas lagi, sudah lebih baik.', 'Aku sudah jauh mendingan.') + ' Salah umum: 我不热 untuk “sudah tidak panas lagi” (kurang 了; 我不热 hanya berarti “aku tidak panas”).')
    a3 = art(['去 医院 看病', '给 医生 打电话'],
        'Dua pola sering dipakai saat sakit. (1) Kalimat kata kerja beruntun (butir HSK 1: 连动句): 去医院看病 = pergi ke rumah sakit lalu berobat; tindakan pertama menuju tujuan yang kedua; urutan kata sama dengan urutan kejadian. (2) 给 + orang + kata kerja (frasa depan: 介宾短语): 给医生打电话 = menelepon dokter; 给 mengantar penerima tindakan.',
        [(S('下午 ， 妈妈 和 我 去 医院 看病 。'), 'Sore harinya ibu dan aku pergi ke rumah sakit untuk berobat.'), (S('妈妈 给 医生 打电话 。'), 'Ibu menelepon dokter.'), (S('我 给 小李 打电话 。'), 'Aku menelepon Xiao Li.')],
        fs('请问 ， 医生 在 医院 吗 ？', '喂 ， 医生 在 吗 ？', 'Permisi, apakah dokter ada di rumah sakit?', 'Halo, dokternya ada?') + ' Salah umum: 我打电话医生 (orang yang ditelepon harus didahului 给: 我给医生打电话).')
    a4 = art(['不要', '吧', '多 + kata kerja'],
        'Kalimat perintah dan saran (butir HSK 1: 祈使句). 不要 (bú yào) + kata kerja = jangan …: 不要上班. 吧 (ba) di akhir membuat saran lebih halus: 去医院吧, 在家休息吧. 多 + kata kerja = lebih banyak …: 多休息 = banyak-banyaklah istirahat. 请 (qǐng) + kalimat = silakan/tolong: 请你们下午来医院.',
        [(S('今天 不要 上班 ， 去 看 医生 。'), 'Hari ini jangan bekerja, pergilah menemui dokter.'), (S('你 在 家 休息 吧 。'), 'Istirahatlah di rumah, ya.'), (S('你 太 忙 了 ， 要 多 休息 。'), 'Kamu terlalu sibuk, harus lebih banyak istirahat.')],
        fs('请 你们 下午 来 医院 。', '你们 下午 来 吧 。', 'Silakan Anda sekalian datang ke rumah sakit sore ini.', 'Datang aja sore ini, ya.') + ' Salah umum: 不要 + 吗 (jangan dipakai bertanya); 多休息 bukan 很休息.')
    return a1 + a2 + a3 + a4


VOC = [  # (hz, pinyin, arti, catatan)
 ('医院', 'yī yuàn', 'rumah sakit', 'kata inti hari ini'), ('医生', 'yī shēng', 'dokter', 'kata inti hari ini'), ('病', 'bìng', 'sakit; penyakit', 'kata inti hari ini'), ('生病', 'shēng bìng', 'jatuh sakit', 'kata inti hari ini'),
 ('看病', 'kàn bìng', 'berobat; periksa ke dokter', 'kata inti hari ini'), ('休息', 'xiū xi', 'istirahat', 'kata inti hari ini'), ('睡觉', 'shuì jiào', 'tidur', 'kata inti hari ini'), ('没事', 'méi shì', 'tidak apa-apa; tidak masalah', 'kata inti hari ini'),
 ('没关系', 'méi guān xi', 'tidak apa-apa (membalas maaf)', 'kata inti hari ini'), ('对不起', 'duì bu qǐ', 'maaf', 'kata inti hari ini'), ('热', 'rè', 'panas', 'kata inti hari ini'), ('冷', 'lěng', 'dingin', 'kata inti hari ini'),
 ('打电话', 'dǎ diàn huà', 'menelepon', 'kata inti hari ini'),
 ('给', 'gěi', 'kepada; memberi', 'kata pendukung'), ('多', 'duō', 'banyak; lebih', 'kata pendukung'), ('少', 'shǎo', 'sedikit; kurang', 'kata pendukung'), ('能', 'néng', 'bisa; boleh', 'kata pendukung'),
 ('不要', 'bú yào', 'jangan', 'kata pendukung'), ('觉得', 'jué de', 'merasa; menganggap', 'kata pendukung'), ('昨天', 'zuó tiān', 'kemarin', 'kata pendukung'), ('上课', 'shàng kè', 'masuk kelas', 'kata pendukung'),
 ('下课', 'xià kè', 'kelas selesai', 'kata pendukung'), ('公司', 'gōng sī', 'perusahaan; kantor', 'kata pendukung'), ('工作', 'gōng zuò', 'bekerja; pekerjaan', 'kata pendukung'), ('喂', 'wèi', 'halo (di telepon)', 'kata pendukung'),
 ('您', 'nín', 'Anda (sopan)', 'kata pendukung'), ('一些', 'yì xiē', 'sedikit; beberapa', 'kata pendukung'),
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
    s = s.replace('l11-zh', 'l23-zh')
    s = re.sub(r'<title>.*?</title>', '<title>Listening 23 Short Conversation · Mandarin HSK 1</title>', s, count=1)
    a = s.index('<main class="wrap">'); b = s.index('</main>')
    sub = 'Fase 1, Senin 14 Desember 2026. Format baru 20 soal: Bagian A tiga cerita berbeda (lima soal per cerita: tiga tersurat, dua tersirat), Bagian B lima dialog singkat (satu soal per dialog). Tema: kesehatan, ke dokter dan sakit (HSK 1).'
    head = ('<main class="wrap">\n  <div style="display:flex;flex-direction:column;gap:10px">\n    <h1>Listening 23: Short Conversation · Mandarin HSK 1</h1>\n    <p class="sub" lang="id">%s</p>\n'
            '    <ol class="how" lang="id">\n      <li>Putar audio tiap kartu (cerita dan dialog diputar dua kali), lalu jawab soalnya. Boleh diputar ulang.</li>\n'
            '      <li>Setelah menjawab, pembahasan terbuka: alasan pilihanmu bila salah, jawaban benar, contoh, dan tip. Skor dihitung dari 20. Transkrip, grammar, dan vocabulary terbuka setelah semua soal dijawab.</li>\n    </ol>\n'
            '    <div class="tools"><button type="button" class="btn" data-tog="nopy" data-l="Pinyin" aria-pressed="true">Pinyin: On</button><button type="button" class="btn" data-tog="notr" data-l="Terjemahan" aria-pressed="true">Terjemahan: On</button></div>\n  </div>\n') % sub
    pack = ('<section class="pack" id="l23-zh" lang="zh-Hans">' + cards() +
            '<div class="card"><div class="bar"><span class="score" aria-live="polite" lang="id">Belum dijawab</span><span style="display:flex;gap:8px;flex-wrap:wrap"><button type="button" class="btn peek" lang="id">Lihat semua pembahasan</button><button type="button" class="btn reset" lang="id">Ulangi</button></span></div></div>'
            '<div class="shared" hidden><div class="card"><h3 lang="id">Transkrip</h3>' + transcript() + '</div>'
            '<div class="card"><h3 lang="id">Grammar</h3><div class="exs" style="gap:12px">' + grammar() + '</div></div>'
            '<div class="card"><h3 lang="id">Vocabulary</h3>' + vocab_table() + '</div></div></section>\n'
            '<p class="sub" lang="id" style="font-size:.85rem">Sumber/acuan: silabus HSK 3.0 (2025), HSK 1 (butir 离合词 生病/看病/睡觉/上课, 了2 perubahan keadaan, 连动句, 介宾短语 给…, 祈使句 不要/吧). Semua kata cerita dan soal dari daftar HSK 1; nama tokoh (小红, 小王, 小李, 小明, 大卫) bukan kosakata target. Audio: Kokoro TTS v1.1-zh (suara bawaan Mandarin), dicek dengan ASR SenseVoice; kelas dibuat dengan bantuan Claude.</p>\n')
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
