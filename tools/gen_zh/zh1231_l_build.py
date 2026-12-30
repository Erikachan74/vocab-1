"""Bangun halaman Listening-49 (Mandarin HSK 1, Kamis 31 Des 2026): 20 soal."""
import sys, os, re, json, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zhlib
from zhlib import *
import zh1231_l_lex
import zh1231_l_data as D
from zh1231_l_lex import S, auto_tr, rich
ROOT = '/tmp/work-zh'
OUT = ROOT + '/listening-49/2026-12/listening-49_kamis_31_12_2026.html'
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
            f = 'audio/l49-zh-%s.mp3' % gid
        else:
            k = int(gid[1]) - 1
            sid, title, desc, ls = D.DIALOGS[k]
            head = 'Bagian B · Dialog %d: %s' % (k + 1, title)
            sub = '%s Dialog 2-4 baris diputar dua kali, lalu satu pertanyaan dibacakan.' % desc
            f = 'audio/l49-zh-%s.mp3' % gid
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
    a1 = art(['去年 / 今年 / 明年 + V', 'Waktu + V + 了', '想 / 要 + V'],
        'Kata waktu (时间词) menjadi keterangan waktu (状语, butir HSK 1) dan ditaruh SEBELUM kata kerja atau sesudah subjek: 去年 (qù nián) = tahun lalu, 今年 (jīn nián) = tahun ini, 明年 (míng nián) = tahun depan. Untuk hal yang sudah terjadi dipakai kata kerja + 了 (完成态): 今年我工作了一年. Untuk rencana dipakai 想 / 要 + kata kerja: 明年我想去中国. Kata waktu tidak berubah bentuk; yang menunjukkan masa lalu atau rencana adalah 了 dan 想 / 要.',
        [(S('去年 我 在 学校 学习 ， 今年 我 在 公司 工作 。'), 'Tahun lalu aku belajar di sekolah, tahun ini aku bekerja di perusahaan.'), (S('今年 我 工作 了 一 年 。'), 'Tahun ini aku sudah bekerja satu tahun.'), (S('明年 我 想 去 中国 学习 汉语 。'), 'Tahun depan aku ingin pergi ke Tiongkok belajar bahasa Mandarin.')],
        fs('请问 ， 您 明年 想 去 哪儿 ？', '你 明年 想 去 哪儿 ？', 'Permisi, ke mana Anda ingin pergi tahun depan?', 'Tahun depan mau ke mana?') + ' Salah umum: 我 在 学校 去年 学习 (kata waktu sebelum 在: 我去年在学校学习); 明年 我 去 了 中国 untuk rencana (了 untuk yang sudah terjadi: 明年我想去中国).')
    a2 = art(['bulan + 月 + tanggal + 号', 'angka + 点', '星期 + angka'],
        'Urutan tanggal dari satuan besar ke kecil (年、月、日、星期表示法, butir HSK 1): bulan + 月 (yuè) + tanggal + 号 (hào), lalu hari: 一月一号 (1 Januari), 十二月三十一号 (31 Desember), 星期五 (hari Jumat). Jam: angka + 点 (diǎn): 十一点 = pukul sebelas, 十二点 = pukul dua belas. Nomor bulan memakai 二 (二月), bukan 两. 几月几号？ = tanggal berapa?',
        [(S('今天 十 二 月 三 十 一 号 ， 星期四 。'), 'Hari ini tanggal tiga puluh satu Desember, hari Kamis.'), (S('明天 是 一 月 一 号 ， 星期五 。'), 'Besok tanggal satu Januari, hari Jumat.'), (S('晚上 十 一 点 ， 我们 一起 吃 饺子 。'), 'Pukul sebelas malam, kami makan pangsit bersama.')],
        fs('请问 ， 今天 是 几 月 几 号 ？', '今天 几 号 ？', 'Permisi, hari ini tanggal berapa?', 'Tanggal berapa hari ini?') + ' Salah umum: 一 号 一 月 (bulan dulu: 一月一号); 两 月 (nama bulan pakai 二: 二月).')
    a3 = art(['认识 + 人', '在 + tempat + 认识', '很 多 + 名词'],
        'Kata kerja 认识 (rèn shi) = mengenal atau berkenalan; objeknya orang: 认识你, 认识了很多新朋友. Tempat perkenalan ditaruh sebelum kata kerja dengan 在: 在公司认识. Sapaan saat pertama bertemu: 认识你很高兴. Untuk “banyak”, 很多 (hěn duō) langsung di depan benda, tanpa 的 dan tanpa 个: 很多新朋友, 很多钱. 新 (xīn) + benda = benda baru: 新朋友, 新手机.',
        [(S('在 公司 ， 我 认识 了 很 多 新 朋友 。'), 'Di perusahaan aku berkenalan dengan banyak teman baru.'), (S('去年 我 不 认识 他们 。'), 'Tahun lalu aku tidak mengenal mereka.'), (S('认识 你 很 高兴 。'), 'Senang berkenalan denganmu.')],
        fs('认识 您 很 高兴 。', '认识 你 很 高兴 。', 'Senang berkenalan dengan Anda.', 'Senang kenal kamu.') + ' Salah umum: 我 认识 很 多 的 朋友 (很多 tanpa 的: 很多朋友); 我 认识 去年 他 (kata waktu sebelum kata kerja: 我去年认识他).')
    a4 = art(['想 + V', '想 + orang', '不 太 + adj', '只 会 + V'],
        'Kata 想 (xiǎng) punya dua arti. 想 + kata kerja = ingin melakukan: 我想去中国. 想 + orang = merindukan: 我们很想你. Untuk menghaluskan penilaian dipakai 不太 + kata sifat (tidak terlalu …): 汉语不太好 lebih lembut daripada 汉语不好. 只 (zhǐ) + 会 + kata kerja = hanya bisa …: 只会说“你好”. Rencana dengan waktu pasti memakai 要: 一月我要买飞机票.',
        [(S('现在 我 的 汉语 不 太 好 ， 只 会 说 “ 你好 ” 。'), 'Sekarang bahasa Mandarinku belum terlalu bagus, hanya bisa mengucapkan “halo”.'), (S('你 去 中国 ， 我们 很 想 你 。'), 'Kalau kamu pergi ke Tiongkok, kami akan sangat merindukanmu.'), (S('一 月 我 要 买 飞机 票 。'), 'Bulan Januari aku akan membeli tiket pesawat.')],
        fs('请问 ， 您 想 去 哪儿 ？', '你 想 去 哪儿 ？', 'Permisi, Anda ingin pergi ke mana?', 'Mau ke mana?') + ' Salah umum: 我 想 去 你 untuk “aku merindukanmu” (rindu: 我想你); 我 只 会 说 你好 了 (untuk batas kemampuan cukup 只会说你好).')
    a5 = art(['再 + V', '还 + 要 / 想 + V', '吧'],
        '再 (zài) + kata kerja = melakukan lagi di waktu yang BELUM terjadi: 明年再买 = tahun depan baru beli lagi. 还 (hái) di depan 要 / 想 = masih / tetap: 明年我们还要一起吃饺子. 吧 (ba) di akhir kalimat melunakkan keputusan atau ajakan: 明年再买吧. Perbedaan: 再 untuk pengulangan atau penundaan di masa depan, 还 untuk keadaan yang masih berlanjut.',
        [(S('太 贵 了 ， 明年 再 买 吧 。'), 'Terlalu mahal, tahun depan beli lagi saja.'), (S('明年 我们 还 要 一起 吃 饺子 。'), 'Tahun depan kami masih akan makan pangsit bersama.'), (S('明天 晚上 你 有 时间 吗 ？'), 'Besok malam apakah kamu punya waktu?')],
        fs('请问 ， 您 明年 还 来 吗 ？', '你 明年 还 来 吗 ？', 'Permisi, apakah Anda masih akan datang tahun depan?', 'Tahun depan masih datang nggak?') + ' Salah umum: 明年 还 买 吧 untuk menunda (menunda = 再: 明年再买吧); 我 想 再 买 了 (了 tidak dipakai untuk rencana: 我想再买).')
    return a1 + a2 + a3 + a4 + a5


VOC = [  # (hz, pinyin, arti, catatan)
 ('今年', 'jīn nián', 'tahun ini', 'kata HSK 1, kata inti Vocab 48'), ('去年', 'qù nián', 'tahun lalu', 'kata HSK 1, kata inti Vocab 48'), ('明年', 'míng nián', 'tahun depan', 'kata HSK 1, kata inti Vocab 48'),
 ('新', 'xīn', 'baru', 'kata HSK 1, kata inti Vocab 48'), ('新年', 'xīn nián', 'tahun baru', '新 + 年, kata inti Vocab 48'), ('年', 'nián', 'tahun', 'kata HSK 1, kata inti Vocab 48'),
 ('家人', 'jiā rén', 'keluarga; anggota keluarga', 'kata HSK 1, kata inti Vocab 48'), ('学习', 'xué xí', 'belajar', 'kata HSK 1, kata inti Vocab 48'), ('工作', 'gōng zuò', 'bekerja; pekerjaan', 'kata HSK 1, kata inti Vocab 48'),
 ('时间', 'shí jiān', 'waktu', 'kata HSK 1, kata inti Vocab 48'), ('认识', 'rèn shi', 'mengenal; berkenalan', 'kata HSK 1, kata inti Vocab 48'), ('爱', 'ài', 'mencintai; suka sekali', 'kata HSK 1, kata inti Vocab 48'),
 ('钱', 'qián', 'uang', 'kata HSK 1, kata inti Vocab 48'), ('快乐', 'kuài lè', 'bahagia; selamat (ucapan)', 'kata baru HSK 2, kata inti Vocab 48'), ('希望', 'xī wàng', 'berharap', 'kata baru HSK 2, kata inti Vocab 48'),
 ('月', 'yuè', 'bulan', 'kata HSK 1'), ('号', 'hào', 'tanggal', 'kata HSK 1'), ('岁', 'suì', 'tahun (umur)', 'kata HSK 1'), ('公司', 'gōng sī', 'perusahaan; kantor', 'kata HSK 1'),
 ('学校', 'xué xiào', 'sekolah', 'kata HSK 1'), ('汉语', 'hàn yǔ', 'bahasa Mandarin', 'kata HSK 1'), ('飞机', 'fēi jī', 'pesawat', 'kata HSK 1'), ('饺子', 'jiǎo zi', 'pangsit; jiaozi', 'kata HSK 1'),
 ('回家', 'huí jiā', 'pulang ke rumah', '回 + 家, kata HSK 1'), ('上班', 'shàng bān', 'berangkat kerja', 'kata HSK 1'), ('忙', 'máng', 'sibuk', 'kata HSK 1'), ('想', 'xiǎng', 'ingin; merindukan', 'kata HSK 1'),
 ('再', 'zài', 'lagi (nanti)', 'kata HSK 1'), ('票', 'piào', 'tiket', 'kata baru HSK 2, sama dengan Vocab 46'), ('一起', 'yì qǐ', 'bersama', 'kata HSK 2 yang sudah diajarkan'),
 ('经常', 'jīng cháng', 'sering', 'kata HSK 2 yang sudah diajarkan'), ('为什么', 'wèi shén me', 'mengapa', 'kata HSK 2, hanya dalam soal'), ('可能', 'kě néng', 'mungkin', 'kata HSK 2, hanya dalam soal'),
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
    s = s.replace('l11-zh', 'l49-zh')
    s = re.sub(r'<title>.*?</title>', '<title>Listening 49 Short Conversation · Mandarin HSK 1</title>', s, count=1)
    a = s.index('<main class="wrap">'); b = s.index('</main>')
    sub = 'Fase 1, Kamis 31 Desember 2026. Format 20 soal: Bagian A tiga cerita berbeda (lima soal per cerita: tiga tersurat, dua tersirat), Bagian B lima dialog singkat (satu soal per dialog). Tema: Tahun Baru: Kilas Balik dan Rencana (HSK 1). Kata HSK 2 yang baru (票, 快乐, 希望) ditandai sebagai kata baru dan sama dengan Vocab 48.'
    head = ('<main class="wrap">\n  <div style="display:flex;flex-direction:column;gap:10px">\n    <h1>Listening 49: Short Conversation · Mandarin HSK 1</h1>\n    <p class="sub" lang="id">%s</p>\n'
            '    <ol class="how" lang="id">\n      <li>Putar audio tiap kartu (cerita dan dialog diputar dua kali), lalu jawab soalnya. Boleh diputar ulang.</li>\n'
            '      <li>Setelah menjawab, pembahasan terbuka: alasan pilihanmu bila salah, jawaban benar, contoh, dan tip. Skor dihitung dari 20. Transkrip, grammar, dan vocabulary terbuka setelah semua soal dijawab.</li>\n    </ol>\n'
            '    <div class="tools"><button type="button" class="btn" data-tog="nopy" data-l="Pinyin" aria-pressed="true">Pinyin: On</button><button type="button" class="btn" data-tog="notr" data-l="Terjemahan" aria-pressed="true">Terjemahan: On</button></div>\n  </div>\n') % sub
    pack = ('<section class="pack" id="l49-zh" lang="zh-Hans">' + cards() +
            '<div class="card"><div class="bar"><span class="score" aria-live="polite" lang="id">Belum dijawab</span><span style="display:flex;gap:8px;flex-wrap:wrap"><button type="button" class="btn peek" lang="id">Lihat semua pembahasan</button><button type="button" class="btn reset" lang="id">Ulangi</button></span></div></div>'
            '<div class="shared" hidden><div class="card"><h3 lang="id">Transkrip</h3>' + transcript() + '</div>'
            '<div class="card"><h3 lang="id">Grammar</h3><div class="exs" style="gap:12px">' + grammar() + '</div></div>'
            '<div class="card"><h3 lang="id">Vocabulary</h3>' + vocab_table() + '</div></div></section>\n'
            '<p class="sub" lang="id" style="font-size:.85rem">Sumber/acuan: silabus HSK 3.0 (2025), HSK 1 (butir 年、月、日、星期表示法, 动态助词 了, 能愿动词 想、要、会, 副词 再、还、也, 语气助词 吧, 连动句, 数量补语). Semua kata cerita, dialog, dan soal dari daftar HSK 1, kecuali kata HSK 2 yang ditandai sebagai kata baru (票, 快乐, 希望), kata majemuk 新年 (新 + 年, keduanya HSK 1), dan kata HSK 2 yang sudah diajarkan di kelas sebelumnya (一起, 经常, 等, 累, 为什么, 可能); nama tokoh (小红, 小王, 小明, 小李) bukan kosakata target. Audio: Kokoro TTS v1.1-zh (suara bawaan Mandarin), dicek dengan ASR SenseVoice; kelas dibuat dengan bantuan Claude.</p>\n')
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
