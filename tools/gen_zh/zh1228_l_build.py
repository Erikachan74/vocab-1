"""Bangun halaman Listening-43 (Mandarin HSK 1, Jumat 25 Des 2026): 20 soal."""
import sys, os, re, json, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zhlib
from zhlib import *
import zh1228_l_lex
import zh1228_l_data as D
from zh1228_l_lex import S, auto_tr, rich
ROOT = '/home/claude/vocab-1'
OUT = ROOT + '/listening-43/2026-12/listening-43_senin_28_12_2026.html'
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
            f = 'audio/l43-zh-%s.mp3' % gid
        else:
            k = int(gid[1]) - 1
            sid, title, desc, ls = D.DIALOGS[k]
            head = 'Bagian B · Dialog %d: %s' % (k + 1, title)
            sub = '%s Dialog 2-4 baris diputar dua kali, lalu satu pertanyaan dibacakan.' % desc
            f = 'audio/l43-zh-%s.mp3' % gid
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
    a1 = art(['会 + 动词', '很 会 + 动词', '不 会 + 动词'],
        '会 (huì) + kata kerja = bisa/pandai karena sudah belajar (keterampilan): 小李很会踢足球 = Xiao Li sangat pandai bermain sepak bola; 我现在会一点儿 = sekarang aku bisa sedikit; lawannya 不会 = tidak bisa. 会 termasuk kata kerja bantu HSK 1 (butir 能愿动词: 会、能). Untuk kemampuan karena keadaan atau izin dipakai 能 (dibahas di Grammar+Writing 42).',
        [(S('我 的 朋友 小李 很 会 踢 足球 。'), 'Temanku Xiao Li sangat pandai bermain sepak bola.'), (S('我 今年 开始 学 游泳 ， 现在 会 一点儿 。'), 'Aku mulai belajar berenang tahun ini, sekarang bisa sedikit.'), (S('我 不 会 跳舞 。'), 'Aku tidak bisa menari.')],
        fs('请问 ， 你 会 游泳 吗 ？', '你 会 游泳 吗 ？', 'Permisi, apakah Anda bisa berenang?', 'Kamu bisa berenang nggak?') + ' Salah umum: 我 会 游泳 很 好 (urutan benar: 我 游泳 游 得 很 好 atau 我 很 会 游泳).')
    a2 = art(['去 + tempat + 动词', '和 + 人 + 一起 + 动词', '想 + 和 + 人 + 一起 + 动词'],
        'Dua pola yang sering muncul pada olahraga. (1) Kalimat berantai: 去 + tempat + kata kerja = pergi ke tempat lalu melakukan sesuatu: 去学校跑步 = pergi ke sekolah untuk berlari. (2) 和 (hé) + orang + 一起 (yì qǐ) + kata kerja = melakukan sesuatu bersama seseorang: 我和朋友在学校踢足球, 我想和你一起去. 和 menandai teman bersama; 一起 = bersama-sama. 和 juga bisa berarti “dan” antara dua benda (butir HSK 1: 介词 和, 连词 和).',
        [(S('我 经常 早上 六 点 起床 ， 去 学校 跑步 。'), 'Aku sering bangun pukul enam pagi, pergi ke sekolah untuk berlari.'), (S('他 也 想 和 我 一起 跑步 。'), 'Dia juga ingin berlari bersamaku.'), (S('星期六 上午 ， 我 和 爸爸 一起 去 游泳 。'), 'Sabtu pagi, aku dan ayah pergi berenang bersama.')],
        fs('请问 ， 我 可以 和 你 一起 去 吗 ？', '我 想 和 你 一起 去 。', 'Permisi, bolehkah saya pergi bersama Anda?', 'Aku mau ikut pergi sama kamu.') + ' Salah umum: 我 一起 和 他 去 (urutan benar: 我 和 他 一起 去).')
    a3 = art(['在 + 动词', '动词 + 了 + lama waktu', '经常 + 动词'],
        '在 (zài) + kata kerja = sedang melakukan: 我在看电视 = aku sedang menonton TV (butir HSK 1: 时间副词 在、正在). Kata kerja + 了 + lama waktu = perbuatan yang sudah berlangsung selama waktu tertentu: 跑了三十分钟 = berlari selama tiga puluh menit; 踢了两个小时 = bermain dua jam. 经常 (jīng cháng) + kata kerja = sering melakukan: 我经常早上六点起床 (kata baru HSK 2).',
        [(S('我 在 看 电视 ， 很 热 。'), 'Aku sedang menonton TV, panas sekali.'), (S('今天 我 跑 了 三 十 分钟 。'), 'Hari ini aku berlari tiga puluh menit.'), (S('我们 踢 了 两 个 小时 。'), 'Kami bermain dua jam.')],
        fs('请问 ， 你 现在 在 做 什么 ？', '你 在 做 什么 ？', 'Permisi, Anda sekarang sedang melakukan apa?', 'Lagi ngapain?') + ' Salah umum: 我 看 在 电视 (在 harus sebelum kata kerja).')
    a4 = art(['动词 + 一下', '不要 + 太 + 形容词', '… 吧'],
        '一下 (yí xià) sesudah kata kerja = “sebentar/coba”: 休息一下 = istirahat sebentar (butir HSK 1: 动量补语). 不要 (bú yào) = jangan; 不要太累 = jangan terlalu lelah. 吧 (ba) di akhir kalimat = ajakan atau saran lembut: 我们休息一下吧 = kita istirahat sebentar yuk; 我们去学校打篮球吧 = kita main basket di sekolah yuk. Kalimat ini dipakai untuk mengajak teman berolahraga.',
        [(S('我们 休息 一下 吧 。'), 'Kita istirahat sebentar yuk.'), (S('不要 太 累 ， 对 身体 不 好 。'), 'Jangan terlalu lelah, tidak baik untuk badan.'), (S('我们 去 学校 打 篮球 吧 。'), 'Kita pergi main basket di sekolah yuk.')],
        fs('请问 ， 我们 可以 休息 一下 吗 ？', '我们 休息 一下 吧 。', 'Permisi, bolehkah kita istirahat sebentar?', 'Istirahat bentar yuk.') + ' Salah umum: 休息 吧 一下 (一下 menempel pada kata kerja, 吧 di akhir kalimat).')
    a5 = art(['打 + 篮球 / 踢 + 足球', '对 + 身体 + 好', '开始 + 动词'],
        'Kata kerja bola berbeda: 打 (dǎ) untuk bola yang dipukul/dilempar (打篮球), 踢 (tī) untuk bola yang ditendang (踢足球). Manfaat: 对 (duì) + sasaran + 好 = baik untuk …: 运动对身体好 = olahraga baik untuk badan. 开始 (kāi shǐ) + kata kerja = mulai melakukan: 我今年开始学游泳 = aku mulai belajar berenang tahun ini (打, 踢, 开始, 运动, 身体 = kata baru HSK 2).',
        [(S('我们 去 学校 打 篮球 吧 。'), 'Kita pergi main basket di sekolah yuk.'), (S('我 和 朋友 在 学校 踢 足球 。'), 'Aku dan teman-teman bermain sepak bola di sekolah.'), (S('我 今年 开始 学 游泳 。'), 'Aku mulai belajar berenang tahun ini.')],
        fs('请问 ， 你 喜欢 什么 运动 ？', '你 喜欢 打 篮球 吗 ？', 'Permisi, olahraga apa yang Anda sukai?', 'Kamu suka main basket?') + ' Salah umum: 踢 篮球 atau 打 足球 (打 untuk basket, 踢 untuk sepak bola).')
    return a1 + a2 + a3 + a4 + a5


VOC = [  # (hz, pinyin, arti, catatan)
 ('运动', 'yùn dòng', 'olahraga', 'kata baru HSK 2, kata inti Vocab 42'), ('跑步', 'pǎo bù', 'berlari', 'kata baru HSK 2, kata inti Vocab 42'), ('游泳', 'yóu yǒng', 'berenang', 'kata baru HSK 2, kata inti Vocab 42'),
 ('篮球', 'lán qiú', 'bola basket', 'kata baru HSK 2, kata inti Vocab 42'), ('足球', 'zú qiú', 'sepak bola', 'kata baru HSK 2, kata inti Vocab 42'), ('打', 'dǎ', 'bermain (basket); memukul', 'kata baru HSK 2, kata inti Vocab 42'),
 ('踢', 'tī', 'menendang; bermain (sepak bola)', 'kata baru HSK 2, kata inti Vocab 42'), ('身体', 'shēn tǐ', 'badan; tubuh', 'kata baru HSK 2, kata inti Vocab 42'), ('累', 'lèi', 'lelah', 'kata baru HSK 2, kata inti Vocab 42'),
 ('快', 'kuài', 'cepat', 'kata baru HSK 2, kata inti Vocab 42'), ('经常', 'jīng cháng', 'sering', 'kata baru HSK 2, kata inti Vocab 42'), ('开始', 'kāi shǐ', 'mulai', 'kata baru HSK 2, kata inti Vocab 42'),
 ('跑', 'pǎo', 'berlari', 'kata baru HSK 2, kata inti Vocab 42'), ('休息', 'xiū xi', 'istirahat', 'kata pendukung'), ('一起', 'yì qǐ', 'bersama', 'kata HSK 2 yang sudah diajarkan'),
 ('慢', 'màn', 'lambat', 'kata HSK 2 yang sudah diajarkan'), ('热', 'rè', 'panas', 'kata pendukung'), ('水', 'shuǐ', 'air', 'kata HSK 1'), ('喝', 'hē', 'minum', 'kata HSK 1'),
 ('医生', 'yī shēng', 'dokter', 'kata HSK 1'), ('同学', 'tóng xué', 'teman sekelas', 'kata HSK 1'), ('觉得', 'jué de', 'merasa', 'kata HSK 1'), ('椅子', 'yǐ zi', 'kursi', 'kata HSK 1'),
 ('天气', 'tiān qì', 'cuaca', 'kata HSK 1'), ('时候', 'shí hou', 'saat; ketika', 'kata HSK 1'), ('商店', 'shāng diàn', 'toko', 'kata HSK 1'), ('电视', 'diàn shì', 'televisi', 'kata HSK 1'),
 ('睡觉', 'shuì jiào', 'tidur', 'kata HSK 1'), ('会', 'huì', 'bisa; pandai', 'kata HSK 1'), ('为什么', 'wèi shén me', 'mengapa', 'kata HSK 2, hanya dalam soal'), ('等', 'děng', 'menunggu', 'kata HSK 2 yang sudah diajarkan, hanya dalam pembahasan'),
]


def vocab_table():
    rows = ''
    for hz, py, ar, note in VOC:
        w = word(hz, py); c = w.toks[0]['col']
        pd = py.replace(' r', 'r') if hz.endswith('儿') else py
        rows += '<tr><td class="w"><span class="hw w%d">%s</span></td><td><span class="hw w%d">%s</span></td><td class="mn" lang="id">%s (%s)</td></tr>' % (c, hz, c, pd, ar, note)
    return '<div class="tw"><table><thead><tr><th>Kata</th><th>Pinyin</th><th>Arti</th></tr></thead><tbody>%s</tbody></table></div>' % rows


def build():
    s = open('/home/claude/vocab-1/listening-11/2026-12/listening-11_jumat_4_12_2026.html', encoding='utf-8').read()
    s = s.replace('l11-zh', 'l43-zh')
    s = re.sub(r'<title>.*?</title>', '<title>Listening 43 Short Conversation · Mandarin HSK 1</title>', s, count=1)
    a = s.index('<main class="wrap">'); b = s.index('</main>')
    sub = 'Fase 1, Senin 28 Desember 2026. Format 20 soal: Bagian A tiga cerita berbeda (lima soal per cerita: tiga tersurat, dua tersirat), Bagian B lima dialog singkat (satu soal per dialog). Tema: Olahraga dan Badan Sehat (HSK 1). Kata HSK 2 yang baru (运动, 跑步, 游泳, 篮球, 足球, 打, 踢, 身体, 累, 快, 经常, 开始, 跑) ditandai sebagai kata baru dan sama dengan Vocab 42.'
    head = ('<main class="wrap">\n  <div style="display:flex;flex-direction:column;gap:10px">\n    <h1>Listening 43: Short Conversation · Mandarin HSK 1</h1>\n    <p class="sub" lang="id">%s</p>\n'
            '    <ol class="how" lang="id">\n      <li>Putar audio tiap kartu (cerita dan dialog diputar dua kali), lalu jawab soalnya. Boleh diputar ulang.</li>\n'
            '      <li>Setelah menjawab, pembahasan terbuka: alasan pilihanmu bila salah, jawaban benar, contoh, dan tip. Skor dihitung dari 20. Transkrip, grammar, dan vocabulary terbuka setelah semua soal dijawab.</li>\n    </ol>\n'
            '    <div class="tools"><button type="button" class="btn" data-tog="nopy" data-l="Pinyin" aria-pressed="true">Pinyin: On</button><button type="button" class="btn" data-tog="notr" data-l="Terjemahan" aria-pressed="true">Terjemahan: On</button></div>\n  </div>\n') % sub
    pack = ('<section class="pack" id="l43-zh" lang="zh-Hans">' + cards() +
            '<div class="card"><div class="bar"><span class="score" aria-live="polite" lang="id">Belum dijawab</span><span style="display:flex;gap:8px;flex-wrap:wrap"><button type="button" class="btn peek" lang="id">Lihat semua pembahasan</button><button type="button" class="btn reset" lang="id">Ulangi</button></span></div></div>'
            '<div class="shared" hidden><div class="card"><h3 lang="id">Transkrip</h3>' + transcript() + '</div>'
            '<div class="card"><h3 lang="id">Grammar</h3><div class="exs" style="gap:12px">' + grammar() + '</div></div>'
            '<div class="card"><h3 lang="id">Vocabulary</h3>' + vocab_table() + '</div></div></section>\n'
            '<p class="sub" lang="id" style="font-size:.85rem">Sumber/acuan: silabus HSK 3.0 (2025), HSK 1 (butir 能愿动词 会、能, 介词 和、在, 时间副词 在, 动量补语 一下, 语气助词 吧). Semua kata cerita, dialog, dan soal dari daftar HSK 1, kecuali kata HSK 2 yang ditandai sebagai kata baru (运动, 跑步, 游泳, 篮球, 足球, 打, 踢, 身体, 累, 快, 经常, 开始, 跑, 为什么) dan kata HSK 2 yang sudah diajarkan di kelas sebelumnya (一起, 慢, 等); nama tokoh (小红, 小王, 小明, 小李, 王医生, 王女士) bukan kosakata target. Audio: Kokoro TTS v1.1-zh (suara bawaan Mandarin), dicek dengan ASR SenseVoice; kelas dibuat dengan bantuan Claude.</p>\n')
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
