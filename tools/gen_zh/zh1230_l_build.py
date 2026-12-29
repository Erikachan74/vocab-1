"""Bangun halaman Listening-47 (Mandarin HSK 1, Rabu 30 Des 2026): 20 soal."""
import sys, os, re, json, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zhlib
from zhlib import *
import zh1230_l_lex
import zh1230_l_data as D
from zh1230_l_lex import S, auto_tr, rich
ROOT = '/tmp/work-zh'
OUT = ROOT + '/listening-47/2026-12/listening-47_rabu_30_12_2026.html'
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
            f = 'audio/l47-zh-%s.mp3' % gid
        else:
            k = int(gid[1]) - 1
            sid, title, desc, ls = D.DIALOGS[k]
            head = 'Bagian B · Dialog %d: %s' % (k + 1, title)
            sub = '%s Dialog 2-4 baris diputar dua kali, lalu satu pertanyaan dibacakan.' % desc
            f = 'audio/l47-zh-%s.mp3' % gid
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
    a1 = art(['好 + 听 / 看 / 吃', '很 / 真 / 太 + 好看', '真 + 好听 ！'],
        'Kalimat predikat kata sifat (形容词谓语句, butir HSK 1) dan kalimat seru (感叹句): 好 (hǎo) + kata kerja membentuk kata sifat yang berarti “enak/layak untuk …”: 好听 (hǎo tīng) = enak didengar, 好看 (hǎo kàn) = bagus dilihat/seru ditonton, 好吃 (hǎo chī) = enak dimakan. Kata sifat langsung menjadi predikat tanpa 是, biasanya dengan 很 / 真 / 非常: 这个歌很好听; untuk seruan dipakai 真 (zhēn) atau 太…了: 真好听！ 太好看了！',
        [(S('有 一 个 中国 歌 真 好听 。'), 'Ada satu lagu Tiongkok yang enak sekali didengar.'), (S('电影 很 好看 ， 我们 都 很 喜欢 。'), 'Filmnya bagus, kami semua sangat menyukainya.'), (S('这个 电视 真 好看 ！'), 'TV ini seru sekali!')],
        fs('请问 ， 这 个 歌 好听 吗 ？', '这 个 歌 好听 吗 ？', 'Permisi, apakah lagu ini enak didengar?', 'Lagunya enak nggak?') + ' Salah umum: 这个 歌 是 很 好听 (kata sifat tanpa 是: 这个歌很好听); 这个 歌 好看 (lagu = 好听, bukan 好看).')
    a2 = art(['喜欢 + V / 名词', '想 + V', '会 + V / 不会 + V'],
        'Tiga kata “keinginan dan kemampuan” yang sering tertukar (能愿动词, butir HSK 1). 喜欢 (xǐ huan) = suka, boleh diikuti kata kerja atau kata benda: 我喜欢听歌, 我喜欢这个电影. 想 (xiǎng) = ingin (rencana/keinginan saat ini): 我也想唱. 会 (huì) = bisa karena sudah belajar (kemampuan): 我会唱, 我不会唱, 只会听 (只 zhǐ = hanya). Bedanya: suka belum tentu bisa, ingin belum tentu bisa.',
        [(S('我 很 喜欢 听 歌 。'), 'Aku sangat suka mendengarkan lagu.'), (S('我 也 想 唱 。'), 'Aku juga ingin menyanyikannya.'), (S('我 不 会 唱 ， 只 会 听 。'), 'Aku tidak bisa menyanyi, hanya bisa mendengarkan.')],
        fs('我 很 喜欢 听 中国 歌 ， 我 不 会 唱 。', '我 喜欢 听 歌 ， 不 会 唱 。', 'Saya sangat menyukai lagu Tiongkok, saya tidak bisa menyanyi.', 'Aku suka dengerin lagu, nggak bisa nyanyi.') + ' Salah umum: 我 喜欢 会 唱歌 (喜欢 + kata kerja: 我喜欢唱歌); 我 想 不 会 唱 (penyangkalan di depan 会: 我不会唱).')
    a3 = art(['听 / 听见', '看 / 看见', '没 + 听见'],
        'Kata kerja + 见 (jiàn) menunjukkan hasilnya (butir HSK 1: kata kerja dengan hasil). 听 (tīng) = mendengarkan (sengaja), 听见 (tīng jiàn) = mendengar (suara sampai ke telinga): 妈妈在外边听见了. Sama dengan 看 (menonton/melihat) dan 看见 (kàn jiàn) = melihat. Penyangkalan hasil dengan 没: 我没听见 = aku tidak mendengar (suaranya tidak sampai). 不听 berarti tidak mau mendengarkan.',
        [(S('妈妈 在 外边 听见 了 。'), 'Ibu mendengarnya dari luar.'), (S('我 听见 爸爸 说话 。'), 'Aku mendengar ayah berbicara.'), (S('对不起 ， 我 没 听见 ， 你 说 什么 ？'), 'Maaf, aku tidak mendengar, kamu bilang apa?')],
        fs('请问 ， 您 听见 了 吗 ？', '你 听见 了 吗 ？', 'Permisi, apakah Anda mendengarnya?', 'Kamu denger nggak?') + ' Salah umum: 我 不 听见 (hasil disangkal dengan 没: 我没听见); 我 听 他 说话 了 untuk “tidak sengaja mendengar” (pakai 听见).')
    a4 = art(['去 + tempat + V', '和 + orang + V', '请 + orang + 吃饭'],
        'Kalimat berantai (连动句, butir HSK 1): 去 + tempat + kata kerja = pergi ke tempat itu untuk melakukan sesuatu: 去电影院看电影, 去饭店吃晚饭. Kata depan 和 (hé) + orang + kata kerja = melakukan bersama seseorang: 我和朋友去电影院. 请 (qǐng) + orang + 吃饭 = mengajak sekaligus mentraktir seseorang makan: 我请你吃饭. Urutan kata sama dengan urutan kejadian.',
        [(S('我 和 朋友 去 电影院 看 电影 。'), 'Aku dan temanku pergi ke bioskop menonton film.'), (S('看 了 电影 ， 我们 去 饭店 吃 晚饭 。'), 'Setelah menonton film, kami pergi makan malam di restoran.'), (S('今天 我 请 你 吃 饭 。'), 'Hari ini aku traktir kamu makan.')],
        fs('请问 ， 您 想 去 电影院 吗 ？', '你 想 去 电影院 吗 ？', 'Permisi, apakah Anda ingin pergi ke bioskop?', 'Mau ke bioskop nggak?') + ' Salah umum: 我 看 电影 去 电影院 (urutan kejadian: 去电影院看电影); 我 去 看 电影 和 朋友 (和 + orang sebelum kata kerja: 我和朋友去看电影).')
    a5 = art(['在 + V', 'V + 了 + lama waktu', '不 + V + 了'],
        'Tiga cara menyatakan waktu dan perubahan. 在 + kata kerja = sedang melakukan (进行态): 爸爸在看电视. Kata kerja + 了 + lama waktu = sudah melakukan selama itu: 我唱了二十分钟, 他看了两个小时电视了. 不 + kata kerja + 了 = tidak … lagi (perubahan keadaan, 了2): 现在我不唱了. 了 di akhir kalimat menandai keadaan yang baru.',
        [(S('爸爸 在 看 电视 。'), 'Ayah sedang menonton TV.'), (S('我 在 房间 里 唱歌 ， 唱 了 二 十 分钟 。'), 'Aku menyanyi di dalam kamar, menyanyi selama dua puluh menit.'), (S('现在 我 听 歌 的 时候 ， 不 唱 了 。'), 'Sekarang saat mendengarkan lagu, aku tidak menyanyi lagi.')],
        fs('请问 ， 您 在 看 什么 ？', '你 在 看 什么 ？', 'Permisi, apa yang sedang Anda tonton?', 'Lagi nonton apa?') + ' Salah umum: 我 唱 二 十 分钟 了 歌 (了 sesudah kata kerja: 我唱了二十分钟歌); 我 不 唱 (tanpa 了, artinya “aku tidak menyanyi”, bukan “tidak lagi”).')
    return a1 + a2 + a3 + a4 + a5


VOC = [  # (hz, pinyin, arti, catatan)
 ('电影院', 'diàn yǐng yuàn', 'bioskop', 'kata HSK 1, kata inti Vocab 46'), ('电影', 'diàn yǐng', 'film', 'kata HSK 1, kata inti Vocab 46'), ('电视', 'diàn shì', 'TV; televisi', 'kata HSK 1, kata inti Vocab 46'),
 ('歌', 'gē', 'lagu', 'kata HSK 1, kata inti Vocab 46'), ('唱歌', 'chàng gē', 'menyanyi', '唱 + 歌, kata HSK 1, kata inti Vocab 46'), ('听', 'tīng', 'mendengarkan', 'kata HSK 1, kata inti Vocab 46'),
 ('好听', 'hǎo tīng', 'enak didengar', 'kata HSK 1, kata inti Vocab 46'), ('好看', 'hǎo kàn', 'bagus dilihat; seru ditonton', 'kata HSK 1, kata inti Vocab 46'), ('休息', 'xiū xi', 'beristirahat', 'kata HSK 1, kata inti Vocab 46'),
 ('听见', 'tīng jiàn', 'mendengar', 'kata HSK 1, kata inti Vocab 46'), ('晚饭', 'wǎn fàn', 'makan malam', 'kata HSK 1, kata inti Vocab 46'), ('女朋友', 'nǚ péng you', 'pacar perempuan', 'kata HSK 1, kata inti Vocab 46'),
 ('票', 'piào', 'tiket; karcis', 'kata baru HSK 2, kata inti Vocab 46'), ('开始', 'kāi shǐ', 'mulai', 'kata baru HSK 2, kata inti Vocab 46'),
 ('星期天', 'xīng qī tiān', 'hari Minggu', 'kata HSK 1'), ('喜欢', 'xǐ huan', 'suka', 'kata HSK 1'), ('朋友', 'péng you', 'teman', 'kata HSK 1'), ('饭店', 'fàn diàn', 'restoran', 'kata HSK 1'),
 ('房间', 'fáng jiān', 'kamar', 'kata HSK 1'), ('外边', 'wài bian', 'di luar', 'kata HSK 1'), ('看书', 'kàn shū', 'membaca buku', '看 + 书, kata HSK 1'), ('做', 'zuò', 'membuat; memasak', 'kata HSK 1'),
 ('只', 'zhǐ', 'hanya', 'kata HSK 1'), ('请', 'qǐng', 'mengajak; meminta', 'kata HSK 1'), ('会', 'huì', 'bisa (kemampuan)', 'kata HSK 1'), ('课', 'kè', 'pelajaran', 'kata HSK 1'),
 ('生日', 'shēng rì', 'ulang tahun', 'kata HSK 2 yang sudah diajarkan'), ('经常', 'jīng cháng', 'sering', 'kata HSK 2 yang sudah diajarkan'), ('一起', 'yì qǐ', 'bersama', 'kata HSK 2 yang sudah diajarkan'),
 ('一会儿', 'yí huì r', 'sebentar', 'kata HSK 2 yang sudah diajarkan'), ('为什么', 'wèi shén me', 'mengapa', 'kata HSK 2, hanya dalam soal'), ('可能', 'kě néng', 'mungkin', 'kata HSK 2, hanya dalam soal'),
]


def vocab_table():
    rows = ''
    for hz, py, ar, note in VOC:
        w = word(hz, py); c = w.toks[0]['col']
        pd = py.replace(' r', 'r') if hz.endswith('儿') else py
        rows += '<tr><td class="w"><span class="hw w%d">%s</span></td><td><span class="hw w%d">%s</span></td><td class="mn" lang="id">%s (%s)</td></tr>' % (c, hz, c, pd, ar, note)
    return '<div class="tw"><table><thead><tr><th>Kata</th><th>Pinyin</th><th>Arti</th></tr></thead><tbody>%s</tbody></table></div>' % rows


def build():
    s = open('/tmp/work-zh/listening-11/2026-12/listening-11_jumat_4_12_2026.html', encoding='utf-8').read()
    s = s.replace('l11-zh', 'l47-zh')
    s = re.sub(r'<title>.*?</title>', '<title>Listening 47 Short Conversation · Mandarin HSK 1</title>', s, count=1)
    a = s.index('<main class="wrap">'); b = s.index('</main>')
    sub = 'Fase 1, Rabu 30 Desember 2026. Format 20 soal: Bagian A tiga cerita berbeda (lima soal per cerita: tiga tersurat, dua tersirat), Bagian B lima dialog singkat (satu soal per dialog). Tema: Film, Musik, dan Waktu Luang (HSK 1). Kata HSK 2 yang baru (票, 开始) ditandai sebagai kata baru dan sama dengan Vocab 46.'
    head = ('<main class="wrap">\n  <div style="display:flex;flex-direction:column;gap:10px">\n    <h1>Listening 47: Short Conversation · Mandarin HSK 1</h1>\n    <p class="sub" lang="id">%s</p>\n'
            '    <ol class="how" lang="id">\n      <li>Putar audio tiap kartu (cerita dan dialog diputar dua kali), lalu jawab soalnya. Boleh diputar ulang.</li>\n'
            '      <li>Setelah menjawab, pembahasan terbuka: alasan pilihanmu bila salah, jawaban benar, contoh, dan tip. Skor dihitung dari 20. Transkrip, grammar, dan vocabulary terbuka setelah semua soal dijawab.</li>\n    </ol>\n'
            '    <div class="tools"><button type="button" class="btn" data-tog="nopy" data-l="Pinyin" aria-pressed="true">Pinyin: On</button><button type="button" class="btn" data-tog="notr" data-l="Terjemahan" aria-pressed="true">Terjemahan: On</button></div>\n  </div>\n') % sub
    pack = ('<section class="pack" id="l47-zh" lang="zh-Hans">' + cards() +
            '<div class="card"><div class="bar"><span class="score" aria-live="polite" lang="id">Belum dijawab</span><span style="display:flex;gap:8px;flex-wrap:wrap"><button type="button" class="btn peek" lang="id">Lihat semua pembahasan</button><button type="button" class="btn reset" lang="id">Ulangi</button></span></div></div>'
            '<div class="shared" hidden><div class="card"><h3 lang="id">Transkrip</h3>' + transcript() + '</div>'
            '<div class="card"><h3 lang="id">Grammar</h3><div class="exs" style="gap:12px">' + grammar() + '</div></div>'
            '<div class="card"><h3 lang="id">Vocabulary</h3>' + vocab_table() + '</div></div></section>\n'
            '<p class="sub" lang="id" style="font-size:.85rem">Sumber/acuan: silabus HSK 3.0 (2025), HSK 1 (butir 形容词谓语句, 感叹句, 能愿动词 想、会, 连动句, 介词 和, 副词 在, 动态助词 了, 语气助词 吧). Semua kata cerita, dialog, dan soal dari daftar HSK 1, kecuali kata HSK 2 yang ditandai sebagai kata baru (票, 开始) dan kata HSK 2 yang sudah diajarkan di kelas sebelumnya (一起, 经常, 一会儿, 生日, 等, 累, 为什么, 可能); nama tokoh (小红, 小王, 小明, 王老师) bukan kosakata target. Audio: Kokoro TTS v1.1-zh (suara bawaan Mandarin), dicek dengan ASR SenseVoice; kelas dibuat dengan bantuan Claude.</p>\n')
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
