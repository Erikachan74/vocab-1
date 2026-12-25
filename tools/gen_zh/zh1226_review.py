"""Evaluasi Sabtu 26 Des 2026: Mandarin HSK 1 (review-15). Halaman data-shell + highlight per kata.
Materi: kelas Senin-Jumat 21-25 Des (Listening 33/35/37/39/41, Vocab 32/34/36/38/40, Grammar+Writing 32/34/36/38/40).
Jalankan: python3 zh1226_review.py  (hasil: review-15/2026-12/review-15_sabtu_26_12_2026.html + audio/ salinan dari kelas minggu ini)."""
from zh1226_lib import *
import shutil
import shell_patch
import zh1226_a, zh1226_b, zh1226_c

OUTD = ROOT + '/review-15/2026-12'
OUT = OUTD + '/review-15_sabtu_26_12_2026.html'


# =================== 6. WRITING + 7. KALIMAT VOCAB
def writing():
    m = S('去年 我 和 家人 去 北京 旅游 。 我们 坐 飞机 去 ， 要 三 个 小时 。 我 给 妈妈 买 了 茶 ， 也 买 了 水果 。 北京 很 好玩儿 ， 我 非常 高兴 ！')
    tr = ('{去年:Tahun lalu} {我:aku} {和:bersama} {家人:keluargaku} {去:pergi ke} {北京:Beijing} {旅游:berwisata}. {我们:Kami} {坐:naik} {飞机:pesawat} {去:pergi}, {要:memakan} {三:tiga} {个:} {小时:jam}. '
          '{我:Aku} {给:untuk} {妈妈:ibu} {买:membeli} {了:} {茶:teh}, {也:juga} {买:membeli} {了:} {水果:buah}. {北京:Beijing} {很:sangat} {好玩儿:menyenangkan}, {我:aku} {非常:sangat} {高兴:senang}!')
    prompt = ('Ceritakan satu perjalanan atau liburan (3 sampai 6 kalimat sederhana): (1) pergi ke mana dan bersama siapa (我和……去……旅游), (2) naik apa (坐飞机 / 坐地铁 / 走路), '
              '(3) berapa lama (要……小时 / 分钟), (4) membeli apa untuk siapa (给……买……), dan (5) tutup dengan perasaanmu (很高兴 / 好玩儿). Akhiri tiap kalimat dengan 。！？')
    copy = ('Tingkat: HSK 1 (Mandarin, Fase 1)\nKelas: Evaluasi Sabtu 26 Desember 2026 (Review 15), bagian Writing\nSoal: ' + prompt + '\n\nJawaban saya:\n{{ANSWER}}\n\n'
            'Tolong koreksi jawaban saya: tunjukkan setiap kesalahan beserta alasannya, tuliskan versi perbaikannya (hanzi plus pinyin), beri skor per kriteria (isi, pola, kosakata, hanzi dan tanda baca), dan beri 3 catatan prioritas untuk latihan berikutnya.')
    return dict(t='writing', title='Writing: ceritakan satu perjalananmu', level='HSK 1: 3 sampai 6 kalimat sederhana', prompt=prompt, placeholder='Contoh awal: 去年，我和家人去……旅游。',
        checks=[dict(label='3 sampai 6 kalimat', kind='sent', min=3, max=6),
                dict(label='Menyebut tujuan (去 …… 旅游 / 去)', kind='re', re='去'),
                dict(label='Menyebut teman atau keluarga (和 / 家人 / 朋友)', kind='re', re='和|家人|朋友|一起'),
                dict(label='Menyebut kendaraan atau cara (坐 / 走路)', kind='re', re='坐|走路'),
                dict(label='Menyebut lama atau jam (要 / 小时 / 分钟 / 点)', kind='re', re='要|小时|分钟|点'),
                dict(label='Memakai 买 (给……买……)', kind='re', re='买'),
                dict(label='Berakhir dengan tanda baca (。！？)', kind='end')],
        model=m.glyph() + '<br><span class="ir" lang="id">' + m.tr(tr) + '</span><br><span class="ir">' + m.py + '</span>',
        rubric=['Isi (2 poin): tujuan, teman atau keluarga, kendaraan, lama perjalanan, barang yang dibeli, dan perasaan.',
                'Pola (2 poin): 和 + orang + 去 + tempat + 旅游; 坐 + kendaraan + 去; 要 + lama waktu; 给 + penerima + 买 + benda; 了 sesudah kata kerja yang sudah selesai; waktu (去年) di depan.',
                'Kosakata dan hanzi (1 poin): kata dari kelas minggu ini, tanda baca 。！？ di akhir kalimat.'],
        copy=copy)


KAL = [
 dict(hz='工作', py='gōng zuò', ar='bekerja; pekerjaan', cls='kata kerja / kata benda', ctx='Katakan di mana ayahmu bekerja.', re='工作', minc=8,
      model=S('我 爸爸 在 公司 工作 。'), tr='{我:Ayahku} {爸爸:} {在:di} {公司:perusahaan} {工作:bekerja}.',
      note='Tempat dengan 在 ditaruh sebelum 工作 (在公司工作); 工作 juga bisa jadi kata benda: 我的工作很忙.', err='我 爸爸 工作 在 公司 (tempat sebelum kata kerja: 我爸爸在公司工作).'),
 dict(hz='觉得', py='jué de', ar='merasa; menurutku', cls='kata kerja', ctx='Katakan menurutmu bahasa Mandarin menyenangkan.', re='觉得', minc=8,
      model=S('我 觉得 汉语 非常 好玩儿 。'), tr='{我:Aku} {觉得:merasa} {汉语:bahasa Mandarin} {非常:sangat} {好玩儿:menyenangkan}.',
      note='觉得 diikuti kalimat utuh; tingkatnya diberikan oleh 很 atau 非常 sebelum kata sifat.', err='我 觉得 很 好玩儿 汉语 (sesudah 觉得 harus kalimat utuh: 我觉得汉语很好玩儿).'),
 dict(hz='送', py='sòng', ar='memberi (hadiah)', cls='kata kerja (kata baru HSK 2)', ctx='Katakan temanmu memberimu hadiah ulang tahun.', re='送', minc=8,
      model=S('朋友 送 了 我 一 本 书 。'), tr='{朋友:Temanku} {送:memberi} {了:} {我:aku} {一:satu} {本:buah} {书:buku}.',
      note='送 + penerima + benda (dua objek berurutan); 了 sesudah 送 menandai tindakan sudah selesai.', err='朋友 送 一 本 书 我 (penerima sebelum benda: 朋友送我一本书).'),
 dict(hz='好吃', py='hǎo chī', ar='enak (dimakan)', cls='kata sifat', ctx='Katakan ikan di restoran itu enak.', re='好吃', minc=8,
      model=S('这 个 饭馆 的 鱼 很 好吃 。'), tr='{这:Ikan} {个:di} {饭馆:restoran} {的:ini} {鱼:} {很:sangat} {好吃:enak}.',
      note='好吃 kata sifat: pakai 很 dan tanpa 是; dipakai untuk makanan.', err='这 个 鱼 是 好吃 (kata sifat tidak memakai 是: 这个鱼很好吃).'),
 dict(hz='离', py='lí', ar='berjarak dari', cls='kata depan (kata baru HSK 2)', ctx='Katakan bandara jauh dari rumahmu.', re='离', minc=7,
      model=S('机场 离 我 家 很 远 。'), tr='{机场:Bandara} {离:dari} {我:rumahku} {家:} {很:sangat} {远:jauh}.',
      note='A + 离 + B + 远 / 不远: dua tempat berdiri di depan dan belakang 离, sifat jarak sesudahnya.', err='机场 从 我 家 很 远 (jarak memakai 离, bukan 从: 机场离我家很远).'),
]


def kalimat():
    items = []
    for i, k in enumerate(KAL, 1):
        wh = word(k['hz'], k['py']).glyph()
        trh = k['model'].tr(k['tr'])
        items.append(dict(hz=k['hz'], wh=wh + ' <span class="hw w%d"><b>%s</b></span> · <span lang="id">%s</span> <span class="ir" lang="id">(%s)</span>' % (word(k['hz']).toks[0]['col'], disp(k['py']), k['ar'], k['cls']),
                          ctx=k['ctx'], re=k['re'], minc=k['minc'],
                          model=k['model'].glyph() + '<br><span class="ir">%s</span><br><span class="ir" lang="id">%s</span>' % (k['model'].py, trh),
                          note=k['note'], err=k['err'], plain='%s (%s, %s)' % (k['hz'], disp(k['py']), k['ar'])))
    weekw = set()
    for vn in (32, 34, 36, 38, 40):
        for blk in zh1226_c.laf(vn):
            if blk.get('t') == 'pron':
                for it in blk['items']:
                    for r in it.get('rd', []): weekw.add(r[0])
    allowed = ''.join(sorted(set(''.join(H1)) | set(''.join(weekw))))
    head = ('Tingkat: HSK 1 (Mandarin, Fase 1)\nKelas: Evaluasi Sabtu 26 Desember 2026 (Review 15), tema minggu ini (pekerjaan, belajar Mandarin dan Tiongkok, ulang tahun dan hadiah, restoran, jalan-jalan)\n'
            'Latihan: buat SATU kalimat HSK 1 dalam bahasa Mandarin untuk tiap kata vocab minggu ini.\n')
    tail = ('\nTolong koreksi tiap kalimat saya: tunjukkan kesalahan beserta alasannya, tuliskan versi perbaikannya (hanzi plus pinyin), beri skor per kriteria (kata target dipakai dengan tepat, pola/urutan kata, kosakata HSK 1, hanzi dan tanda baca), '
            'lalu beri 3 catatan prioritas untuk latihan berikutnya.')
    return dict(t='kalimat', title='Buat kalimat dari vocab minggu ini', level='HSK 1: 5 kalimat, satu kata per soal',
                intro='Tulis SATU kalimat bahasa Mandarin yang memakai kata target di tiap soal. Boleh juga memakai pola grammar minggu ini. Cek mandiri hanya berupa centang per kriteria karena kalimat bebas tidak bisa dinilai benar/salah mutlak; hasil lengkapnya dikoreksi Claude lewat tombol salin di bawah. Skor evaluasi tidak dihitung dari bagian ini.',
                items=items, allowed=allowed, copy_head=head, copy_tail=tail)


def _kal_js():
    import zh1211_gw  # hanya untuk mengambil KALIMAT_JS yang sudah teruji
    return zh1211_gw.KALIMAT_JS


# =================== RAKIT
def build():
    L = zh1226_a.listening(); R = zh1226_a.reading(); V = zh1226_b.vocab(); P = zh1226_c.pron(); Gm = zh1226_c.grammar(); W_ = writing(); K = kalimat()
    nv, nf = len(V[0]['qs']), len(V[1]['qs']); ng, ngf = len(Gm[0]['qs']), len(Gm[1]['qs']); npq = len(P['mcq']['qs'])
    tabs = []
    tabs.append(dict(id='ringkasan', label='Ringkasan', blocks=[None, None]))
    tabs.append(dict(id='listening', label='1 · Listening', blocks=[L]))
    tabs.append(dict(id='reading', label='2 · Reading', blocks=R))
    tabs.append(dict(id='vocab', label='3 · Vocab', blocks=V))
    tabs.append(dict(id='lafal', label='4 · Pelafalan', blocks=[P['tabel'], P['p1'], P['p2'], P['chk'], P['mcq']]))
    tabs.append(dict(id='grammar', label='5 · Grammar', blocks=Gm))
    tabs.append(dict(id='writing', label='6 · Writing', blocks=[W_]))
    tabs.append(dict(id='kalimat', label='7 · Kalimat Vocab', blocks=[K]))
    rows = [dict(label='Listening', key='listening-0', tip='putar ulang audio kelas Listening 33, 35, 37, 39, 41; catat angka, jam, dan siapa yang bicara.'),
            dict(label='Reading', key='reading-1', tip='baca ulang teks pelan-pelan; bedakan yang tertulis dan yang harus disimpulkan atau dihitung.'),
            dict(label='Vocab (pilihan ganda)', key='vocab-0', tip='buka lagi kartu kelas Vocab 32, 34, 36, 38, 40.'),
            dict(label='Vocab (isian)', key='vocab-1', tip='ulangi 公司, 觉得, 快乐, 洗手间, 机票, 远.'),
            dict(label='Pelafalan', key='lafal-4', tip='dengarkan lagi tabel bunyi dan nada di tab Pelafalan (不 jadi bú, 一 jadi yì/yí, 洗手间, ü, 买/卖, 忙/慢).'),
            dict(label='Grammar (pilihan ganda)', key='grammar-0', tip='baca ulang pola di Grammar+Writing 32, 34, 36, 38, 40.'),
            dict(label='Grammar (isian)', key='grammar-1', tip='ulangi pola 在 + tempat, 也, 没有, 给 + 买, 离, 再.')]
    ring_html = ('<h3 lang="id">Evaluasi Minggu: Mandarin HSK 1, pekan 21 sampai 25 Desember</h3>'
                 '<p class="instr" lang="id">Pengulangan materi Senin sampai Jumat: pekerjaan dan tempat kerja, belajar Mandarin dan mengenal Tiongkok, ulang tahun dan hadiah, di restoran, serta jalan-jalan (tiket, hotel, oleh-oleh). Tidak ada materi baru; semua kata dan pola sudah diajarkan (kata HSK 2 yang diajarkan minggu ini ditandai di pembahasan). Soal di sini baru dan berbeda dari kelas aslinya. Tujuh bagian: Listening, Reading, Vocab, Pelafalan, Grammar, Writing, dan Kalimat Vocab.</p>'
                 '<ul lang="id"><li>Listening: 5 soal baru dari cerita dan dialog kelas minggu ini.</li><li>Reading: satu teks pendek, 5 soal.</li><li>Vocab: %d pilihan ganda dan %d isian.</li><li>Pelafalan: audio kata, pasangan bunyi, tabel bunyi dan nada beraudio, daftar periksa, %d soal.</li><li>Grammar: %d pilihan ganda dan %d isian.</li><li>Writing: 3 sampai 6 kalimat, dan 5 soal Kalimat Vocab (tanpa skor otomatis; dikoreksi Claude lewat tombol salin).</li></ul>' % (nv, nf, npq, ng, ngf))
    tabs[0]['blocks'] = [dict(t='html', html=ring_html), dict(t='sumry', title='Skor per bagian', instr='Writing, Kalimat Vocab, dan daftar periksa pelafalan tidak punya skor otomatis.', rows=rows)]
    sub = ('Evaluasi pengulangan, Sabtu 26 Desember 2026. Mandarin HSK 1: materi 21 sampai 25 Desember (pekerjaan dan tempat kerja, belajar Mandarin dan Tiongkok, ulang tahun dan hadiah, di restoran, jalan-jalan). '
           'Semua tipe soal: Listening, Reading, Vocab, Pelafalan, Grammar, Writing, dan Kalimat Vocab.')
    how = ['Kerjakan tiap tab berurutan. Audio Listening dan Pelafalan dipakai ulang dari kelas minggu ini.',
           'Jawaban salah dibahas lengkap: kenapa pilihanmu salah, jawaban benar, contoh dengan warna per kata, dan tip. Tombol Pinyin dan Terjemahan bisa dimatikan untuk menguji diri.',
           'Lihat tab Ringkasan untuk skor per bagian dan bagian yang masih lemah (di bawah 70%). Writing dan Kalimat Vocab dikoreksi lewat Project Claude (tombol salin).']
    footer = ('Sumber/acuan: materi kelas Mandarin HSK 1 minggu ini di repo ini (Listening 33, 35, 37, 39, 41; Vocab 32, 34, 36, 38, 40; Grammar+Writing 32, 34, 36, 38, 40); level kata mengikuti silabus HSK 3.0 (2025), acuan daftar krmanik/HSK-3.0. '
              'Audio: Kokoro TTS v1.1-zh (suara bawaan Mandarin), dipakai ulang dari kelas asalnya. Halaman dibuat dengan bantuan Claude.')
    data = {'tabs': tabs}
    shell = ROOT + '/vocab-10/2026-12/vocab-10_jumat_4_12_2026.html'
    os.makedirs(OUTD + '/audio', exist_ok=True)
    shell_data_page(shell, OUT, 'Review 15 · Mandarin HSK 1 · Evaluasi Sabtu 26 Des 2026', 'Review 15: Mandarin HSK 1 · Evaluasi Sabtu 26 Desember 2026', sub, how, footer, data)
    s = open(OUT, encoding='utf-8').read()
    s = shell_patch.patch(s)
    a = "var tabs=D.tabs;"
    assert a in s
    s = s.replace(a, _kal_js() + a, 1)
    b = "else if(b.t==='writing')writing(card,b);"
    assert b in s
    s = s.replace(b, b + "else if(b.t==='kalimat')kalimat(card,b);", 1)
    open(OUT, 'w', encoding='utf-8').write(s)
    for src, dst in dict.fromkeys(COPY):
        shutil.copyfile(ROOT + '/' + src, OUTD + '/audio/' + dst)
    print('ok', OUT, len(dict.fromkeys(COPY)), 'audio')
    return SEEN


if __name__ == '__main__':
    build()
