"""Bangun halaman Listening-27 (Mandarin HSK 1, Rabu 16 Des 2026): 20 soal."""
import sys, os, re, json, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zhlib
from zhlib import *
import zh1216_l_lex
import zh1216_l_data as D
from zh1216_l_lex import S, auto_tr, rich
ROOT = '/home/claude/vocab-1'
OUT = ROOT + '/listening-27/2026-12/listening-27_rabu_16_12_2026.html'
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
            f = 'audio/l27-zh-%s.mp3' % gid
        else:
            k = int(gid[1]) - 1
            sid, title, desc, ls = D.DIALOGS[k]
            head = 'Bagian B · Dialog %d: %s' % (k + 1, title)
            sub = '%s Dialog 2-4 baris diputar dua kali, lalu satu pertanyaan dibacakan.' % desc
            f = 'audio/l27-zh-%s.mp3' % gid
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
    a1 = art(['坐 + kendaraan + 去'],
        'Kata kerja berurutan (连动句, butir HSK 1): cara ditaruh DI DEPAN tujuan. 坐 (zuò) = naik/duduk di dalam kendaraan, jadi 坐飞机去中国 = “naik pesawat pergi ke Tiongkok”. Mandarin tidak memakai kata “dengan” atau “ke”; cukup 坐 + kendaraan lalu 去 + tempat. Untuk mengemudi sendiri dipakai 开车 (kāi chē), bukan 坐: 我开车去 = aku mengemudi ke sana.',
        [(S('我 明天 坐 飞机 去 中国 。'), 'Besok aku naik pesawat ke Tiongkok.'), (S('我们 坐 出租车 去 饭店 。'), 'Kami naik taksi ke restoran.'), (S('我 开车 去 电影院 。'), 'Aku mengemudi ke bioskop.')],
        fs('请问 ， 您 坐 什么 去 学校 ？', '你 怎么 去 学校 ？', 'Permisi, Anda naik apa ke sekolah?', 'Kamu ke sekolah pakai apa?') + ' Salah umum: 我去中国坐飞机 (urutan terbalik; yang benar 我坐飞机去中国). Bandingkan 坐 (zuò, naik) dengan 做 (zuò, membuat): nadanya sama, hanzinya beda.')
    a2 = art(['怎么 + kata kerja'],
        '怎么 (zěn me) + kata kerja menanyakan CARA melakukan sesuatu (butir HSK 1: 疑问代词 怎么). 你怎么去？ = “kamu pergi dengan cara apa / bagaimana pergi?”. Jawabannya cara atau alat: 坐出租车去, 开车去. Jangan tertukar dengan 怎么样 (zěn me yàng) = “bagaimana (keadaannya)?”, yang menanyakan penilaian: 天气怎么样？ = bagaimana cuacanya?',
        [(S('你 怎么 去 电影院 ？'), 'Kamu pergi ke bioskop dengan apa?'), (S('我 坐 出租车 去 。'), 'Aku pergi naik taksi.'), (S('您 怎么 去 学校 ？'), 'Anda pergi ke sekolah dengan apa?')],
        fs('请问 ， 我 怎么 去 医院 ？', '去 医院 怎么 去 ？', 'Permisi, bagaimana cara saya pergi ke rumah sakit?', 'Ke rumah sakit gimana, ya?') + ' Salah umum: 你去怎么？ (怎么 harus sebelum kata kerja: 你怎么去？).')
    a3 = art(['要 + lama waktu', '个 半 小时', '分钟'],
        'Lama waktu ditaruh sesudah 要 (yào) “butuh”: 要四个小时 = butuh empat jam; 要二十分钟 = butuh dua puluh menit. 小时 (xiǎo shí) = jam (lama) memakai penggolong 个: 四个小时; 分钟 (fēn zhōng) = menit tanpa 个: 二十分钟. 半 (bàn) = setengah: 两个半小时 = dua setengah jam, 半个小时 = setengah jam (= 三十分钟). Untuk “dua” sebelum penggolong dipakai 两, bukan 二. Tanyakan lama waktu dengan 几个小时 (berapa jam) atau 多少分钟 (berapa menit).',
        [(S('坐 飞机 要 四 个 小时 。'), 'Naik pesawat butuh empat jam.'), (S('坐 火车 要 两 个 半 小时 。'), 'Naik kereta api butuh dua setengah jam.'), (S('开车 要 二 十 分钟 。'), 'Mengemudi butuh dua puluh menit.')],
        fs('请问 ， 去 学校 要 多少 分钟 ？', '去 学校 要 多少 分钟 ？', 'Permisi, ke sekolah butuh berapa menit?', 'Ke sekolah butuh berapa menit?') + ' Salah umum: 二个小时 (yang benar 两个小时); 两半个小时 (yang benar 两个半小时: 半 sesudah 个).')
    a4 = art(['到', '回家', '几点开/到'],
        '到 (dào) = tiba/sampai: 飞机下午两点到 = pesawat tiba pukul dua siang; 你到了 = kamu sudah sampai. 回 (huí) = pulang/kembali: 回家 = pulang ke rumah (tanpa 去 atau 到). 开 (kāi) untuk kendaraan umum = berangkat/jalan: 火车三点开 = kereta berangkat pukul tiga. Tanyakan waktu dengan 几点 (jǐ diǎn): 几点开？ = berangkat pukul berapa? 几点到？ = tiba pukul berapa? Jam pukul memakai 点, setengah = 半: 五点半 = pukul 5.30.',
        [(S('飞机 几 点 开 ？ 几 点 到 ？'), 'Pesawat berangkat pukul berapa? Tiba pukul berapa?'), (S('你 到 了 ， 给 我 打电话 。'), 'Kalau kamu sudah sampai, telepon aku.'), (S('晚上 八 点 ， 我们 回 家 。'), 'Pukul delapan malam, kami pulang ke rumah.')],
        fs('请问 ， 火车 几 点 到 ？', '火车 几 点 到 ？', 'Permisi, kereta api tiba pukul berapa?', 'Kereta tiba jam berapa?') + ' Salah umum: 我回去家 (yang benar 我回家); 我到家了 (tiba di rumah) memakai 到 + tempat tanpa 在.')
    return a1 + a2 + a3 + a4


VOC = [  # (hz, pinyin, arti, catatan)
 ('飞机', 'fēi jī', 'pesawat', 'kata inti hari ini'), ('火车', 'huǒ chē', 'kereta api', 'kata inti hari ini'), ('出租车', 'chū zū chē', 'taksi', 'kata inti hari ini'), ('车', 'chē', 'mobil; kendaraan', 'kata inti hari ini'),
 ('开车', 'kāi chē', 'mengemudi', 'kata inti hari ini'), ('坐', 'zuò', 'naik; duduk', 'kata inti hari ini'), ('到', 'dào', 'tiba; sampai', 'kata inti hari ini'), ('开', 'kāi', 'berangkat; membuka', 'kata inti hari ini'),
 ('回', 'huí', 'pulang; kembali', 'kata inti hari ini'), ('分钟', 'fēn zhōng', 'menit', 'kata inti hari ini'), ('小时', 'xiǎo shí', 'jam (lama)', 'kata inti hari ini'), ('怎么', 'zěn me', 'bagaimana; dengan cara apa', 'kata inti hari ini'),
 ('半', 'bàn', 'setengah', 'kata inti hari ini'), ('电影院', 'diàn yǐng yuàn', 'bioskop', 'kata inti hari ini'), ('饭店', 'fàn diàn', 'restoran; hotel', 'kata inti hari ini'),
 ('去', 'qù', 'pergi', 'kata pendukung'), ('来', 'lái', 'datang', 'kata pendukung'), ('点', 'diǎn', 'pukul; jam', 'kata pendukung'), ('钱', 'qián', 'uang; harga', 'kata pendukung'), ('块', 'kuài', 'yuan', 'kata pendukung'),
 ('多少', 'duō shao', 'berapa', 'kata pendukung'), ('晚', 'wǎn', 'terlambat; malam', 'kata pendukung'), ('下班', 'xià bān', 'pulang kerja', 'kata pendukung'), ('饺子', 'jiǎo zi', 'pangsit', 'kata pendukung'),
 ('星期五', 'xīng qī wǔ', 'hari Jumat', 'kata pendukung'), ('大学生', 'dà xué sheng', 'mahasiswa', 'kata pendukung'),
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
    s = s.replace('l11-zh', 'l27-zh')
    s = re.sub(r'<title>.*?</title>', '<title>Listening 27 Short Conversation · Mandarin HSK 1</title>', s, count=1)
    a = s.index('<main class="wrap">'); b = s.index('</main>')
    sub = 'Fase 1, Rabu 16 Desember 2026. Format baru 20 soal: Bagian A tiga cerita berbeda (lima soal per cerita: tiga tersurat, dua tersirat), Bagian B lima dialog singkat (satu soal per dialog). Tema: bepergian, naik kendaraan (HSK 1).'
    head = ('<main class="wrap">\n  <div style="display:flex;flex-direction:column;gap:10px">\n    <h1>Listening 27: Short Conversation · Mandarin HSK 1</h1>\n    <p class="sub" lang="id">%s</p>\n'
            '    <ol class="how" lang="id">\n      <li>Putar audio tiap kartu (cerita dan dialog diputar dua kali), lalu jawab soalnya. Boleh diputar ulang.</li>\n'
            '      <li>Setelah menjawab, pembahasan terbuka: alasan pilihanmu bila salah, jawaban benar, contoh, dan tip. Skor dihitung dari 20. Transkrip, grammar, dan vocabulary terbuka setelah semua soal dijawab.</li>\n    </ol>\n'
            '    <div class="tools"><button type="button" class="btn" data-tog="nopy" data-l="Pinyin" aria-pressed="true">Pinyin: On</button><button type="button" class="btn" data-tog="notr" data-l="Terjemahan" aria-pressed="true">Terjemahan: On</button></div>\n  </div>\n') % sub
    pack = ('<section class="pack" id="l27-zh" lang="zh-Hans">' + cards() +
            '<div class="card"><div class="bar"><span class="score" aria-live="polite" lang="id">Belum dijawab</span><span style="display:flex;gap:8px;flex-wrap:wrap"><button type="button" class="btn peek" lang="id">Lihat semua pembahasan</button><button type="button" class="btn reset" lang="id">Ulangi</button></span></div></div>'
            '<div class="shared" hidden><div class="card"><h3 lang="id">Transkrip</h3>' + transcript() + '</div>'
            '<div class="card"><h3 lang="id">Grammar</h3><div class="exs" style="gap:12px">' + grammar() + '</div></div>'
            '<div class="card"><h3 lang="id">Vocabulary</h3>' + vocab_table() + '</div></div></section>\n'
            '<p class="sub" lang="id" style="font-size:.85rem">Sumber/acuan: silabus HSK 3.0 (2025), HSK 1 (butir 连动句 坐 + kendaraan + 去, 疑问代词 怎么, 量词 个 dan 半, 动词 到 dan 回, 几点). Semua kata cerita dan soal dari daftar HSK 1 (星期五/星期六 = 星期 + angka); nama tokoh (小红, 小王, 小李, 小明, 大卫, 李老师) bukan kosakata target. Audio: Kokoro TTS v1.1-zh (suara bawaan Mandarin), dicek dengan ASR SenseVoice; kelas dibuat dengan bantuan Claude.</p>\n')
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
