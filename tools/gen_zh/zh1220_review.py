"""Evaluasi Minggu 20 Des 2026: Mandarin HSK 1 (review-13). Halaman data-shell + highlight per kata.
Materi: kelas Senin-Jumat 14-18 Des (Listening 23/25/27/29/31, Vocab 22/24/26/28/30, Grammar+Writing 22/24/26/28/30).
Jalankan: python3 zh1220_review.py  (hasil: review-13/2026-12/review-13_minggu_20_12_2026.html + audio/ salinan dari kelas minggu ini)."""
from zh1220_lib import *
import shutil
import shell_patch
import zh1220_a, zh1220_b, zh1220_c

OUTD = ROOT + '/review-13/2026-12'
OUT = OUTD + '/review-13_minggu_20_12_2026.html'


# =================== 6. WRITING + 7. KALIMAT VOCAB
def writing():
    m = S('星期六 ， 我 和 朋友 一起 坐 火车 去 书店 。 火车 十 点 开 ， 要 半 个 小时 。 我 买 了 一|yì 本 汉语 书 ， 很 高兴 ！ 下午 我 回 家 ， 在 房间 里 看 书 。')
    tr = ('{星期六:Hari Sabtu}, {我:aku} {和:dengan} {朋友:temanku} {一起:bersama} {坐:naik} {火车:kereta api} {去:pergi ke} {书店:toko buku}. {火车:Kereta api} pukul {十:sepuluh} {点:} {开:berangkat}, {要:memakan} {半:setengah} {个:} {小时:jam}. '
          '{我:Aku} {买:membeli} {了:} {一:satu} {本:buah} {汉语:bahasa Mandarin} {书:buku}, {很:sangat} {高兴:senang}! {下午:Sore} {我:aku} {回:pulang} {家:rumah}, {在:di} {房间:kamar} {里:dalam} {看:membaca} {书:buku}.')
    prompt = ('Ceritakan satu hari Sabtumu (3 sampai 6 kalimat sederhana): (1) sebut harinya (星期六), (2) katakan kamu pergi ke mana bersama siapa (我和……一起去……), '
              '(3) sebut kendaraan yang kamu naiki (坐 / 开车), (4) sebut jam atau lama perjalanan (……点 / 要……分钟), dan (5) tutup dengan perasaanmu (很高兴 / 有点儿累) atau apa yang kamu lakukan di rumah. Akhiri tiap kalimat dengan 。！？')
    copy = ('Tingkat: HSK 1 (Mandarin, Fase 1)\nKelas: Evaluasi Minggu 20 Desember 2026 (Review 13), bagian Writing\nSoal: ' + prompt + '\n\nJawaban saya:\n{{ANSWER}}\n\n'
            'Tolong koreksi jawaban saya: tunjukkan setiap kesalahan beserta alasannya, tuliskan versi perbaikannya (hanzi plus pinyin), beri skor per kriteria (isi, pola, kosakata, hanzi dan tanda baca), dan beri 3 catatan prioritas untuk latihan berikutnya.')
    return dict(t='writing', title='Writing: ceritakan harimu hari Sabtu', level='HSK 1: 3 sampai 6 kalimat sederhana', prompt=prompt, placeholder='Contoh awal: 星期六，我和朋友一起去……',
        checks=[dict(label='3 sampai 6 kalimat', kind='sent', min=3, max=6),
                dict(label='Menyebut hari (星期六 / 星期)', kind='re', re='星期'),
                dict(label='Memakai 和…一起 atau 一起', kind='re', re='一起'),
                dict(label='Menyebut kendaraan (坐 / 开车)', kind='re', re='坐|开车'),
                dict(label='Menyebut jam atau lama (点 / 分钟 / 小时)', kind='re', re='点|分钟|小时'),
                dict(label='Berakhir dengan tanda baca (。！？)', kind='end')],
        model=m.glyph() + '<br><span class="ir" lang="id">' + m.tr(tr) + '</span><br><span class="ir">' + m.py + '</span>',
        rubric=['Isi (2 poin): hari, tujuan, teman, kendaraan, dan jam atau lama perjalanan.',
                'Pola (2 poin): 和 + orang + 一起 + kata kerja; 坐 + kendaraan + 去; jam (点) sebelum kata kerja; 要 + lama waktu.',
                'Kosakata dan hanzi (1 poin): kata dari kelas minggu ini, tanda baca 。！？ di akhir kalimat.'],
        copy=copy)


KAL = [
 dict(hz='休息', py='xiū xi', ar='beristirahat', cls='kata kerja', ctx='Katakan hari ini kamu ingin istirahat di rumah.', re='休息', minc=8,
      model=S('今天 我 想 在 家 休息 。'), tr='{今天:Hari ini} {我:aku} {想:ingin} {在:di} {家:rumah} {休息:beristirahat}.',
      note='休息 sendiri sudah kata kerja; tempat dengan 在 ditaruh sebelumnya (在家休息).', err='我 休息 在 家 (tempat ditaruh sebelum kata kerja: 我在家休息).'),
 dict(hz='手机', py='shǒu jī', ar='ponsel', cls='kata benda', ctx='Katakan ponselmu ada di bawah buku.', re='手机', minc=8,
      model=S('我 的 手机 在 书 下边 。'), tr='{我:Ponselku} {的:} {手机:} {在:ada di} {书:buku} {下边:bawah}.',
      note='Benda tertentu (我的手机) + 在 + tempat + kata arah.', err='我 的 手机 有 书 下边 (benda tertentu memakai 在, bukan 有).'),
 dict(hz='火车', py='huǒ chē', ar='kereta api', cls='kata benda', ctx='Katakan kamu ingin naik kereta api pulang ke rumah.', re='火车', minc=8,
      model=S('我 想 坐 火车 回 家 。'), tr='{我:Aku} {想:ingin} {坐:naik} {火车:kereta api} {回:pulang ke} {家:rumah}.',
      note='坐 + kendaraan + 回/去 + tempat; cara dulu, baru tujuan.', err='我 想 回 家 坐 火车 (cara harus sebelum tujuan: 我想坐火车回家).'),
 dict(hz='热', py='rè', ar='panas', cls='kata sifat', ctx='Katakan cuaca hari ini panas dan kamu ingin minum air.', re='热', minc=8,
      model=S('今天 天气 很 热 ， 我 想 喝 水 。'), tr='{今天:Hari ini} {天气:cuaca} {很:sangat} {热:panas}, {我:aku} {想:ingin} {喝:minum} {水:air}.',
      note='Kata sifat memakai 很 dan tanpa 是 (很热, bukan 是热).', err='今天 天气 是 热 (kata sifat tidak memakai 是: 今天天气很热).'),
 dict(hz='问题', py='wèn tí', ar='pertanyaan; masalah', cls='kata benda', ctx='Katakan kamu punya satu pertanyaan untuk gurumu.', re='问题', minc=6,
      model=S('老师 ， 我 有 一|yí 个 问题 。'), tr='{老师:Guru}, {我:aku} {有:punya} {一:satu} {个:buah} {问题:pertanyaan}.',
      note='Satu pertanyaan = 一个问题 (penggolong 个); 一 sebelum 个 dibaca yí.', err='我 有 问题 一 个 (angka + penggolong sebelum benda: 一个问题).'),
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
    allowed = ''.join(sorted(set(''.join(H1))))
    head = ('Tingkat: HSK 1 (Mandarin, Fase 1)\nKelas: Evaluasi Minggu 20 Desember 2026 (Review 13), tema minggu ini (kesehatan, rumah dan barang, kendaraan, telepon dan janji, kelas)\n'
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
    L = zh1220_a.listening(); R = zh1220_a.reading(); V = zh1220_b.vocab(); P = zh1220_c.pron(); Gm = zh1220_c.grammar(); W_ = writing(); K = kalimat()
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
    rows = [dict(label='Listening', key='listening-0', tip='putar ulang audio kelas Listening 23, 25, 27, 29, 31; catat siapa yang bicara, jam, dan tanggal.'),
            dict(label='Reading', key='reading-1', tip='baca ulang teks pelan-pelan; bedakan yang tertulis dan yang harus disimpulkan.'),
            dict(label='Vocab (pilihan ganda)', key='vocab-0', tip='buka lagi kartu kelas Vocab 22, 24, 26, 28, 30.'),
            dict(label='Vocab (isian)', key='vocab-1', tip='ulangi 医院, 电话, 钱, 热, 朋友, 昨天.'),
            dict(label='Pelafalan', key='lafal-4', tip='dengarkan lagi tabel bunyi dan nada di tab Pelafalan (不 jadi bú, 一 jadi yí, zh-/z-, -n/-ng, 睡/水).'),
            dict(label='Grammar (pilihan ganda)', key='grammar-0', tip='baca ulang pola di Grammar+Writing 22, 24, 26, 28, 30.'),
            dict(label='Grammar (isian)', key='grammar-1', tip='ulangi pola 有点儿, 没 vs 不, 给 + 打电话, 请 + 一下, 都, 要 + lama waktu.')]
    ring_html = ('<h3 lang="id">Evaluasi Minggu: Mandarin HSK 1, pekan 14 sampai 18 Desember</h3>'
                 '<p class="instr" lang="id">Pengulangan materi Senin sampai Jumat: kesehatan dan ke dokter, rumah dan barang, bepergian naik kendaraan, telepon dan janji bertemu, serta belajar di kelas. Tidak ada materi baru; semua kata dan pola sudah diajarkan. Soal di sini baru dan berbeda dari kelas aslinya. Tujuh bagian: Listening, Reading, Vocab, Pelafalan, Grammar, Writing, dan Kalimat Vocab.</p>'
                 '<ul lang="id"><li>Listening: 5 soal baru dari cerita dan dialog kelas minggu ini.</li><li>Reading: satu teks pendek, 5 soal.</li><li>Vocab: %d pilihan ganda dan %d isian.</li><li>Pelafalan: audio kata, pasangan bunyi, tabel bunyi dan nada beraudio, daftar periksa, %d soal.</li><li>Grammar: %d pilihan ganda dan %d isian.</li><li>Writing: 3 sampai 6 kalimat, dan 5 soal Kalimat Vocab (tanpa skor otomatis; dikoreksi Claude lewat tombol salin).</li></ul>' % (nv, nf, npq, ng, ngf))
    tabs[0]['blocks'] = [dict(t='html', html=ring_html), dict(t='sumry', title='Skor per bagian', instr='Writing, Kalimat Vocab, dan daftar periksa pelafalan tidak punya skor otomatis.', rows=rows)]
    sub = ('Evaluasi pengulangan, Minggu 20 Desember 2026. Mandarin HSK 1: materi 14 sampai 18 Desember (kesehatan dan ke dokter, rumah dan barang, bepergian naik kendaraan, telepon dan janji bertemu, belajar di kelas). '
           'Semua tipe soal: Listening, Reading, Vocab, Pelafalan, Grammar, Writing, dan Kalimat Vocab.')
    how = ['Kerjakan tiap tab berurutan. Audio Listening dan Pelafalan dipakai ulang dari kelas minggu ini.',
           'Jawaban salah dibahas lengkap: kenapa pilihanmu salah, jawaban benar, contoh dengan warna per kata, dan tip. Tombol Pinyin dan Terjemahan bisa dimatikan untuk menguji diri.',
           'Lihat tab Ringkasan untuk skor per bagian dan bagian yang masih lemah (di bawah 70%). Writing dan Kalimat Vocab dikoreksi lewat Project Claude (tombol salin).']
    footer = ('Sumber/acuan: materi kelas Mandarin HSK 1 minggu ini di repo ini (Listening 23, 25, 27, 29, 31; Vocab 22, 24, 26, 28, 30; Grammar+Writing 22, 24, 26, 28, 30); level kata mengikuti silabus HSK 3.0 (2025), acuan daftar krmanik/HSK-3.0. '
              'Audio: Kokoro TTS v1.1-zh (suara bawaan Mandarin), dipakai ulang dari kelas asalnya. Halaman dibuat dengan bantuan Claude.')
    data = {'tabs': tabs}
    shell = ROOT + '/vocab-10/2026-12/vocab-10_jumat_4_12_2026.html'
    os.makedirs(OUTD + '/audio', exist_ok=True)
    shell_data_page(shell, OUT, 'Review 13 · Mandarin HSK 1 · Evaluasi Minggu 20 Des 2026', 'Review 13: Mandarin HSK 1 · Evaluasi Minggu 20 Desember 2026', sub, how, footer, data)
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


if __name__ == '__main__':
    build()
