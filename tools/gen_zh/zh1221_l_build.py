"""Bangun halaman Listening-33 (Mandarin HSK 1, Senin 21 Des 2026): 20 soal."""
import sys, os, re, json, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zhlib
from zhlib import *
import zh1221_l_lex
import zh1221_l_data as D
from zh1221_l_lex import S, auto_tr, rich
ROOT = '/home/claude/vocab-1'
OUT = ROOT + '/listening-33/2026-12/listening-33_senin_21_12_2026.html'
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
            f = 'audio/l33-zh-%s.mp3' % gid
        else:
            k = int(gid[1]) - 1
            sid, title, desc, ls = D.DIALOGS[k]
            head = 'Bagian B · Dialog %d: %s' % (k + 1, title)
            sub = '%s Dialog 2-4 baris diputar dua kali, lalu satu pertanyaan dibacakan.' % desc
            f = 'audio/l33-zh-%s.mp3' % gid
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
    a1 = art(['在 + tempat + 工作', '做 什么 工作'],
        '在 (zài) + tempat + 工作 (gōng zuò) = bekerja di …: 我在饭店工作. 在 + tempat ditaruh SEBELUM kata kerja (butir HSK 1: 介词 在 引出处所). 工作 bisa jadi kata kerja (bekerja) atau kata benda (pekerjaan): 我的工作很忙. Menanyakan pekerjaan: 你做什么工作？ (做 = melakukan; 什么 = apa); jawab dengan 是 + profesi: 我是老师 / 我是医生 (butir HSK 1: 动词谓语句, “是”字句 表示等同或类属). 你呢？ = kalau kamu?',
        [(S('大卫 在 饭店 工作 。'), 'David bekerja di restoran.'), (S('你 做 什么 工作 ？'), 'Kamu bekerja sebagai apa?'), (S('我 是 老师 ， 在 学校 工作 。'), 'Aku guru, bekerja di sekolah.')],
        fs('请问 ， 您 做 什么 工作 ？', '你 做 什么 工作 ？', 'Permisi, Anda bekerja sebagai apa?', 'Kamu kerja apa?') + ' Salah umum: 我工作在饭店 (在 + tempat sebelum kata kerja: 我在饭店工作).')
    a2 = art(['上班', '下班', '休息'],
        '上班 (shàng bān) = masuk kerja; 下班 (xià bān) = pulang kerja; 休息 (xiū xi) = istirahat / libur. 上班 dan 下班 adalah kata kerja terpisah (离合词; butir HSK 1: 上班, 下班). Karena 班 sudah menjadi “objek” di dalam kata, tidak ditambah objek lagi, dan kata waktu ditaruh SEBELUM kata kerja: 我中午十一点上班, 晚上九点下班. Hari dalam seminggu: 星期一, 星期二, 星期三, 星期四, 星期五, 星期六, 星期天. 都 (semua) sebelum kata kerja: 星期六和星期天都休息.',
        [(S('我 中午 十 一 点 上班 。'), 'Aku masuk kerja pukul sebelas siang.'), (S('我 晚上 九 点 下班 。'), 'Aku pulang kerja pukul sembilan malam.'), (S('我 星期六 和 星期天 都 休息 。'), 'Hari Sabtu dan Minggu aku libur semuanya.')],
        fs('请问 ， 您 星期六 上班 吗 ？', '你 星期六 上班 吗 ？', 'Permisi, apakah hari Sabtu Anda masuk kerja?', 'Sabtu kamu masuk?') + ' Salah umum: 我上班九点 (kata waktu sebelum kata kerja: 我九点上班).')
    a3 = art(['先生', '女士', '医生'],
        'Sapaan dan profesi ditaruh SESUDAH nama keluarga: 王先生 (Tuan/Pak Wang), 王女士 (Bu Wang), 王医生 (dokter Wang), 李老师 (Bu/Pak guru Li). 先生 (xiān sheng) untuk laki-laki, 女士 (nǚ shì) untuk perempuan, keduanya sopan. 您 (nín) = Anda, bentuk sopan dari 你 (butir HSK 1: 人称代词 您). 请问 (qǐng wèn) = permisi, mau bertanya: pembuka sopan sebelum bertanya. Pembuka telepon: 喂 (wèi) = halo. Salah umum: 先生王 (nama dulu: 王先生).',
        [(S('喂 ， 您 好 ！ 请问 王先生 在 吗 ？'), 'Halo! Permisi, apakah Tuan Wang ada?'), (S('王女士 说 ： “ 请 坐 。 ”'), 'Bu Wang berkata: “Silakan duduk.”'), (S('我 是 王医生 。'), 'Aku dokter Wang.')],
        fs('请问 ， 王先生 在 吗 ？', '王先生 在 吗 ？', 'Permisi, apakah Tuan Wang ada?', 'Pak Wang ada?') + ' Salah umum: 你好先生 untuk menyapa dokter (pakai profesinya: 王医生，您好).')
    a4 = art(['了 sesudah kata kerja', '没有'],
        'Aspek selesai (完成态 了1, butir HSK 1): kata kerja + 了 = tindakan sudah selesai; biasanya dengan jumlah: 喝了一杯茶 (sudah minum secangkir teh). 了 di akhir kalimat (变化态 了2) menandai perubahan keadaan: 他生病了 (dia jadi sakit), 明天会好的 memakai 会 untuk perkiraan. Negatif tindakan lampau memakai 没(有) dan TANPA 了: 我没有喝水 (aku tidak minum air), bukan 我没喝了水. Salah umum: 我不喝了一杯茶 (negatif: 我没有喝茶).',
        [(S('我 喝 了 一 杯 茶 。'), 'Aku sudah minum secangkir teh.'), (S('他 生病 了 。'), 'Dia sakit (jadi sakit).'), (S('我 没有 喝 水 。'), 'Aku tidak minum air.')],
        fs('请问 ， 您 喝 了 茶 吗 ？', '你 喝 茶 了 吗 ？', 'Permisi, apakah Anda sudah minum teh?', 'Sudah minum teh?') + ' Catatan: untuk menanyakan sudah atau belum, akhiri dengan 了吗.')
    a5 = art(['没有 vs 不', '和'],
        '没有 (méi yǒu) = tidak ada / tidak punya (kebalikan 有): 饭店没有面条儿, 我没有车, 我没有时间. 不 (bù) = tidak (kebiasaan, kemauan, atau sifat) dan ditaruh sebelum kata kerja atau kata sifat: 我星期六不上班, 他不高兴. Jangan katakan 不有 (salah): kebalikan 有 selalu 没有. 和 (hé) = dan, menghubungkan dua kata benda (butir HSK 1: 连词 和): 米饭和饺子. Bila lebih dari dua, pakai tanda 、 lalu 和 sebelum yang terakhir: 星期六、星期天和星期一.',
        [(S('饭店 里 没有 面条儿 。'), 'Di restoran tidak ada mi.'), (S('我 星期六 不 上班 。'), 'Hari Sabtu aku tidak masuk kerja.'), (S('我们 有 米饭 和 饺子 。'), 'Kami ada nasi dan pangsit.')],
        fs('对不起 ， 现在 没有 面条儿 。', '没有 面条儿 了 。', 'Maaf, sekarang tidak ada mi.', 'Mi-nya habis / tidak ada.') + ' Salah umum: 我不有时间 (有 hanya dinegasikan dengan 没: 我没有时间).')
    return a1 + a2 + a3 + a4 + a5


VOC = [  # (hz, pinyin, arti, catatan)
 ('工作', 'gōng zuò', 'bekerja; pekerjaan', 'kata inti hari ini'), ('公司', 'gōng sī', 'perusahaan; kantor', 'kata inti hari ini'), ('忙', 'máng', 'sibuk', 'kata inti hari ini'), ('上班', 'shàng bān', 'masuk kerja', 'kata inti hari ini'),
 ('下班', 'xià bān', 'pulang kerja', 'kata inti hari ini'), ('休息', 'xiū xi', 'istirahat; libur', 'kata inti hari ini'), ('先生', 'xiān sheng', 'tuan; pak (sapaan pria)', 'kata inti hari ini'), ('女士', 'nǚ shì', 'ibu; nyonya (sapaan wanita)', 'kata inti hari ini'),
 ('医生', 'yī shēng', 'dokter', 'kata inti hari ini'), ('医院', 'yī yuàn', 'rumah sakit', 'kata inti hari ini'), ('饭店', 'fàn diàn', 'restoran; hotel', 'kata inti hari ini'), ('看病', 'kàn bìng', 'berobat; memeriksa pasien', 'kata inti hari ini'),
 ('请问', 'qǐng wèn', 'permisi, mau bertanya', 'kata inti hari ini'), ('您', 'nín', 'Anda (sopan)', 'kata inti hari ini'), ('高兴', 'gāo xìng', 'senang', 'kata inti hari ini'), ('第', 'dì', 'ke- (penanda urutan)', 'kata inti hari ini'),
 ('时间', 'shí jiān', 'waktu', 'kata inti hari ini'), ('小时', 'xiǎo shí', 'jam (lama waktu)', 'kata inti hari ini'), ('半', 'bàn', 'setengah', 'kata inti hari ini'), ('杯', 'bēi', 'gelas; cangkir (penggolong)', 'kata inti hari ini'),
 ('星期一', 'xīng qī yī', 'hari Senin', 'kata pendukung'), ('星期二', 'xīng qī èr', 'hari Selasa', 'kata pendukung'), ('星期三', 'xīng qī sān', 'hari Rabu', 'kata pendukung'), ('星期四', 'xīng qī sì', 'hari Kamis', 'kata pendukung'),
 ('星期五', 'xīng qī wǔ', 'hari Jumat', 'kata pendukung'), ('星期六', 'xīng qī liù', 'hari Sabtu', 'kata pendukung'), ('星期天', 'xīng qī tiān', 'hari Minggu', 'kata pendukung'),
 ('面条儿', 'miàn tiáo r', 'mi', 'kata pendukung'), ('米饭', 'mǐ fàn', 'nasi', 'kata pendukung'), ('饺子', 'jiǎo zi', 'pangsit', 'kata pendukung'), ('茶', 'chá', 'teh', 'kata pendukung'),
 ('没有', 'méi yǒu', 'tidak ada; tidak punya', 'kata pendukung'), ('没关系', 'méi guān xi', 'tidak apa-apa', 'kata pendukung'), ('对不起', 'duì bu qǐ', 'maaf', 'kata pendukung'), ('再见', 'zài jiàn', 'sampai jumpa', 'kata pendukung'),
 ('小朋友', 'xiǎo péng you', 'anak kecil', 'kata pendukung'), ('坐', 'zuò', 'naik; duduk', 'kata pendukung'), ('开车', 'kāi chē', 'mengemudi', 'kata pendukung'), ('回家', 'huí jiā', 'pulang', 'kata pendukung'),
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
    s = s.replace('l11-zh', 'l33-zh')
    s = re.sub(r'<title>.*?</title>', '<title>Listening 33 Short Conversation · Mandarin HSK 1</title>', s, count=1)
    a = s.index('<main class="wrap">'); b = s.index('</main>')
    sub = 'Fase 1, Senin 21 Desember 2026. Format baru 20 soal: Bagian A tiga cerita berbeda (lima soal per cerita: tiga tersurat, dua tersirat), Bagian B lima dialog singkat (satu soal per dialog). Tema: pekerjaan dan tempat kerja (HSK 1).'
    head = ('<main class="wrap">\n  <div style="display:flex;flex-direction:column;gap:10px">\n    <h1>Listening 33: Short Conversation · Mandarin HSK 1</h1>\n    <p class="sub" lang="id">%s</p>\n'
            '    <ol class="how" lang="id">\n      <li>Putar audio tiap kartu (cerita dan dialog diputar dua kali), lalu jawab soalnya. Boleh diputar ulang.</li>\n'
            '      <li>Setelah menjawab, pembahasan terbuka: alasan pilihanmu bila salah, jawaban benar, contoh, dan tip. Skor dihitung dari 20. Transkrip, grammar, dan vocabulary terbuka setelah semua soal dijawab.</li>\n    </ol>\n'
            '    <div class="tools"><button type="button" class="btn" data-tog="nopy" data-l="Pinyin" aria-pressed="true">Pinyin: On</button><button type="button" class="btn" data-tog="notr" data-l="Terjemahan" aria-pressed="true">Terjemahan: On</button></div>\n  </div>\n') % sub
    pack = ('<section class="pack" id="l33-zh" lang="zh-Hans">' + cards() +
            '<div class="card"><div class="bar"><span class="score" aria-live="polite" lang="id">Belum dijawab</span><span style="display:flex;gap:8px;flex-wrap:wrap"><button type="button" class="btn peek" lang="id">Lihat semua pembahasan</button><button type="button" class="btn reset" lang="id">Ulangi</button></span></div></div>'
            '<div class="shared" hidden><div class="card"><h3 lang="id">Transkrip</h3>' + transcript() + '</div>'
            '<div class="card"><h3 lang="id">Grammar</h3><div class="exs" style="gap:12px">' + grammar() + '</div></div>'
            '<div class="card"><h3 lang="id">Vocabulary</h3>' + vocab_table() + '</div></div></section>\n'
            '<p class="sub" lang="id" style="font-size:.85rem">Sumber/acuan: silabus HSK 3.0 (2025), HSK 1 (butir 介词 在, 离合词 上班 dan 下班, 完成态 了, 否定副词 没(有) dan 不, 连词 和, 人称代词 您, 量词 杯、家、个). Semua kata cerita, dialog, dan soal dari daftar HSK 1 (nama tokoh seperti 小红, 小王, 小明, 小李, 大卫, 王先生 bukan kosakata target). Audio: Kokoro TTS v1.1-zh (suara bawaan Mandarin), dicek dengan ASR SenseVoice; kelas dibuat dengan bantuan Claude.</p>\n')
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
