"""Bangun halaman Listening-27 (Mandarin HSK 1, Rabu 16 Des 2026): 20 soal."""
import sys, os, re, json, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zhlib
from zhlib import *
import zh1217_l_lex
import zh1217_l_data as D
from zh1217_l_lex import S, auto_tr, rich
ROOT = '/home/claude/vocab-1'
OUT = ROOT + '/listening-29/2026-12/listening-29_kamis_17_12_2026.html'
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
            f = 'audio/l29-zh-%s.mp3' % gid
        else:
            k = int(gid[1]) - 1
            sid, title, desc, ls = D.DIALOGS[k]
            head = 'Bagian B · Dialog %d: %s' % (k + 1, title)
            sub = '%s Dialog 2-4 baris diputar dua kali, lalu satu pertanyaan dibacakan.' % desc
            f = 'audio/l29-zh-%s.mp3' % gid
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
    a1 = art(['什么时候', '有时间'],
        '什么时候 (shén me shí hou) = kapan. Kata tanya waktu diletakkan SEBELUM kata kerja, sama seperti kata waktu lain: 你什么时候有时间？ = kapan kamu punya waktu? 有时间 (yǒu shí jiān) = punya waktu luang (pola 有 + benda, butir HSK 1: 有字句 “表示领有”). Jawabannya kata waktu di tempat yang sama: 明天下午有时间 = besok sore ada waktu. Kata waktu dalam sehari: 上午 (pagi), 中午 (siang), 下午 (sore), 晚上 (malam).',
        [(S('你 什么 时候 有 时间 ？'), 'Kapan kamu punya waktu?'), (S('我 明天 下午 有 时间 。'), 'Besok sore aku punya waktu.'), (S('我们 什么 时候 见 ？'), 'Kapan kita bertemu?')],
        fs('请问 ， 您 什么 时候 有 时间 ？', '你 什么 时候 有 时间 ？', 'Permisi, kapan Anda punya waktu?', 'Kapan kamu ada waktu?') + ' Salah umum: 你有时间什么时候？ (kata tanya sebelum kata kerja: 你什么时候有时间？).')
    a2 = art(['给 + orang + 打电话'],
        '打电话 (dǎ diàn huà) = menelepon. Penerima telepon ditaruh DI DEPAN dengan 给 (gěi): 我给小明打电话 = aku menelepon Xiao Ming. 给 (kata HSK 1) dipakai di sini hanya sebagai pola 给 + orang + 打电话. 打电话 termasuk kata kerja terpisah (离合词, seperti 睡觉 dan 看病): kata kerja 打 (dǎ, memukul/menelepon; kata tambahan HSK 2 bila berdiri sendiri) dan 电话 bisa dipisah, jadi 打一个电话 = menelepon satu kali. Saat telepon tersambung orang berkata 喂 (wèi) = halo.',
        [(S('我 给 朋友 打电话 。'), 'Aku menelepon temanku.'), (S('你 到 家 给 我 打电话 。'), 'Kalau kamu sudah sampai rumah, telepon aku.'), (S('我 想 打 一 个 电话 。'), 'Aku ingin menelepon sebentar.')],
        fs('请问 ， 我 可以 给 您 打电话 吗 ？', '我 给 你 打电话 ， 好 吗 ？', 'Permisi, bolehkah saya menelepon Anda?', 'Aku telepon kamu ya?') + ' Salah umum: 我打电话小明 (penerima harus pakai 给 di depan: 我给小明打电话).')
    a3 = art(['和 + orang + 一起'],
        '和 (hé) + orang + 一起 (yì qǐ) + kata kerja = melakukan sesuatu bersama seseorang (butir HSK 1: 介词 和 “引出对象”). 和 + orang selalu SEBELUM kata kerja: 我想和朋友一起去看电影 = aku ingin pergi menonton film bersama temanku. 一起 adalah kata tambahan dari HSK 2 (bukan HSK 1) yang memang dipakai untuk mengajak; kalimat tanpa 一起 tetap benar: 我和朋友去看电影. Ajakan ditutup dengan 吧: 我们一起去吧！ = yuk pergi bersama!',
        [(S('我 和 朋友 一起 去 看 电影 。'), 'Aku pergi menonton film bersama temanku.'), (S('我们 一起 学习 汉语 吧 ！'), 'Yuk kita belajar bahasa Mandarin bersama!'), (S('他 想 和 同学 一起 吃饭 。'), 'Dia ingin makan bersama teman sekelasnya.')],
        fs('我 想 和 您 一起 去 医院 。', '我 和 你 一起 去 吧 ！', 'Saya ingin pergi ke rumah sakit bersama Anda.', 'Aku ikut pergi bareng kamu, yuk!') + ' Salah umum: 我去和朋友 (和 + orang sebelum kata kerja: 我和朋友去).')
    a4 = art(['请 + 等 一下', '问 一下'],
        '请 (qǐng) + kata kerja = “tolong …”, sopan: 请等一下 = tolong tunggu sebentar; 请问 = permisi (mau bertanya). 一下 (yí xià) di belakang kata kerja = “sebentar / sedikit”, membuat permintaan lebih lembut (butir HSK 1: 动词 + 动量补语): 问一下, 看一下, 等一下. 等 (děng) = menunggu (kata tambahan HSK 2). Dalam telepon: 喂, 请问 + nama + 在吗？ = halo, apakah … ada?; 我找 + nama = aku mencari …; 他不在 = dia tidak ada.',
        [(S('请 等 一下 。'), 'Tolong tunggu sebentar.'), (S('请问 ， 小明 在 吗 ？'), 'Permisi, apakah Xiao Ming ada?'), (S('我 看 一下 手机 。'), 'Aku lihat ponselku sebentar.')],
        fs('喂 ， 请问 李老师 在 吗 ？', '喂 ， 李老师 在 吗 ？', 'Halo, permisi, apakah Bu Li ada?', 'Halo, Bu Li ada?') + ' Salah umum: 等一下请 (请 harus di depan kata kerja: 请等一下).')
    a5 = art(['号', '几 月 几 号'],
        '号 (hào) = nomor atau tanggal. Nomor ponsel: 手机号; dibaca angka demi angka, dan angka 一 pada nomor telepon biasanya dibaca yāo (supaya tidak tertukar dengan 七 qī). Tanggal: bulan + 月 + hari + 号, tanya dengan 几月几号 (jǐ yuè jǐ hào): 十二月十八号 = 18 Desember. Hari: 星期 + angka. Contoh urutan: 十二月十八号, 星期五. Tambahan: 对 (duì) = benar: 号不对 = nomornya tidak benar; 对不起 = maaf.',
        [(S('明天 是 十 二 月 十 八 号 。'), 'Besok tanggal 18 Desember.'), (S('你 的 手机 号 是 多少 ？'), 'Berapa nomor ponselmu?'), (S('今天 几 月 几 号 ？'), 'Hari ini tanggal berapa?')],
        fs('请问 ， 您 的 手机 号 是 多少 ？', '你 的 手机 号 是 多少 ？', 'Permisi, berapa nomor ponsel Anda?', 'Nomor HP kamu berapa?') + ' Catatan: dalam percakapan nyata orang juga berkata 号码 (nomor), tetapi 号码 bukan kata HSK 1; di kelas ini cukup 手机号.')
    return a1 + a2 + a3 + a4 + a5


VOC = [  # (hz, pinyin, arti, catatan)
 ('喂', 'wèi', 'halo (di telepon)', 'kata inti hari ini'), ('电话', 'diàn huà', 'telepon', 'kata inti hari ini'), ('号', 'hào', 'nomor; tanggal', 'kata inti hari ini'), ('问', 'wèn', 'bertanya', 'kata inti hari ini'),
 ('说话', 'shuō huà', 'berbicara', 'kata inti hari ini'), ('听见', 'tīng jiàn', 'mendengar (terdengar)', 'kata inti hari ini'), ('时候', 'shí hou', 'waktu; saat', 'kata inti hari ini'), ('现在', 'xiàn zài', 'sekarang', 'kata inti hari ini'),
 ('上午', 'shàng wǔ', 'pagi (sampai tengah hari)', 'kata inti hari ini'), ('昨天', 'zuó tiān', 'kemarin', 'kata inti hari ini'), ('时间', 'shí jiān', 'waktu; waktu luang', 'kata inti hari ini'), ('对', 'duì', 'benar; betul', 'kata inti hari ini'),
 ('认识', 'rèn shi', 'kenal; mengenal', 'kata inti hari ini'), ('等', 'děng', 'menunggu', 'kata tambahan HSK 2'), ('一起', 'yì qǐ', 'bersama', 'kata tambahan HSK 2'),
 ('打电话', 'dǎ diàn huà', 'menelepon', 'kata pendukung'), ('手机', 'shǒu jī', 'ponsel', 'kata pendukung'), ('明天', 'míng tiān', 'besok', 'kata pendukung'), ('朋友', 'péng you', 'teman', 'kata pendukung'),
 ('见', 'jiàn', 'bertemu', 'kata pendukung'), ('请问', 'qǐng wèn', 'permisi (mau bertanya)', 'kata pendukung'), ('同学', 'tóng xué', 'teman sekelas', 'kata pendukung'), ('下午', 'xià wǔ', 'sore; siang', 'kata pendukung'), ('晚上', 'wǎn shang', 'malam', 'kata pendukung'),
 ('中午', 'zhōng wǔ', 'siang', 'kata pendukung'), ('星期', 'xīng qī', 'minggu; hari', 'kata pendukung'), ('月', 'yuè', 'bulan', 'kata pendukung'), ('睡觉', 'shuì jiào', 'tidur', 'kata pendukung'),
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
    s = s.replace('l11-zh', 'l29-zh')
    s = re.sub(r'<title>.*?</title>', '<title>Listening 29 Short Conversation · Mandarin HSK 1</title>', s, count=1)
    a = s.index('<main class="wrap">'); b = s.index('</main>')
    sub = 'Fase 1, Kamis 17 Desember 2026. Format baru 20 soal: Bagian A tiga cerita berbeda (lima soal per cerita: tiga tersurat, dua tersirat), Bagian B lima dialog singkat (satu soal per dialog). Tema: telepon dan janji bertemu (HSK 1).'
    head = ('<main class="wrap">\n  <div style="display:flex;flex-direction:column;gap:10px">\n    <h1>Listening 29: Short Conversation · Mandarin HSK 1</h1>\n    <p class="sub" lang="id">%s</p>\n'
            '    <ol class="how" lang="id">\n      <li>Putar audio tiap kartu (cerita dan dialog diputar dua kali), lalu jawab soalnya. Boleh diputar ulang.</li>\n'
            '      <li>Setelah menjawab, pembahasan terbuka: alasan pilihanmu bila salah, jawaban benar, contoh, dan tip. Skor dihitung dari 20. Transkrip, grammar, dan vocabulary terbuka setelah semua soal dijawab.</li>\n    </ol>\n'
            '    <div class="tools"><button type="button" class="btn" data-tog="nopy" data-l="Pinyin" aria-pressed="true">Pinyin: On</button><button type="button" class="btn" data-tog="notr" data-l="Terjemahan" aria-pressed="true">Terjemahan: On</button></div>\n  </div>\n') % sub
    pack = ('<section class="pack" id="l29-zh" lang="zh-Hans">' + cards() +
            '<div class="card"><div class="bar"><span class="score" aria-live="polite" lang="id">Belum dijawab</span><span style="display:flex;gap:8px;flex-wrap:wrap"><button type="button" class="btn peek" lang="id">Lihat semua pembahasan</button><button type="button" class="btn reset" lang="id">Ulangi</button></span></div></div>'
            '<div class="shared" hidden><div class="card"><h3 lang="id">Transkrip</h3>' + transcript() + '</div>'
            '<div class="card"><h3 lang="id">Grammar</h3><div class="exs" style="gap:12px">' + grammar() + '</div></div>'
            '<div class="card"><h3 lang="id">Vocabulary</h3>' + vocab_table() + '</div></div></section>\n'
            '<p class="sub" lang="id" style="font-size:.85rem">Sumber/acuan: silabus HSK 3.0 (2025), HSK 1 (butir 疑问代词 什么时候 dan 几, 有字句 有时间, 介词 和, 动量补语 一下, 时间表示法 月 号 星期, 叹词 喂). Semua kata cerita dan soal dari daftar HSK 1 kecuali dua kata tambahan HSK 2 yang ditandai (等, 一起) dan pola 给 + orang + 打电话 (tambahan); 星期四 dan 星期六 = 星期 + angka; nama tokoh (小红, 小王, 小李, 小明, 大卫, 李老师) bukan kosakata target. Audio: Kokoro TTS v1.1-zh (suara bawaan Mandarin), dicek dengan ASR SenseVoice; kelas dibuat dengan bantuan Claude.</p>\n')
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
