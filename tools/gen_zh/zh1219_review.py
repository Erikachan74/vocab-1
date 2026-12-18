"""Evaluasi Sabtu 19 Des 2026: Mandarin HSK 1 (review-11). Halaman data-shell + highlight per kata.
Materi: kelas Senin-Jumat 14-18 Des (Listening 23/25/27/29/31, Vocab 22/24/26/28/30, Grammar+Writing 22/24/26/28/30).
Jalankan: python3 zh1219_review.py  (hasil: review-11/2026-12/review-11_sabtu_19_12_2026.html + audio/ salinan dari kelas minggu ini)."""
from zh1219_lib import *
import shutil
import shell_patch
import zh1219_a, zh1219_b, zh1219_c

OUTD = ROOT + '/review-11/2026-12'
OUT = OUTD + '/review-11_sabtu_19_12_2026.html'


# =================== 6. WRITING + 7. KALIMAT VOCAB
def writing():
    m = S('喂 ， 小王 ， 你 好 ！ 星期六 你 什么 时候 有 时间 ？ 我 想 和 你 一起 去 电影院 看 电影 。 我们 下午 两 点 坐 出租车 去 ， 好 吗 ？ 星期六 见 ！')
    tr = ('{喂:Halo}, {小王:Xiao Wang}, {你:kamu} {好:baik}! {星期六:Hari Sabtu} {你:kamu} {什么:apa} {时候:waktu} {有:punya} {时间:waktu luang}? {我:Aku} {想:ingin} {和:dengan} {你:kamu} {一起:bersama} {去:pergi ke} {电影院:bioskop} {看:menonton} {电影:film}. '
          '{我们:Kita} {下午:sore} pukul {两:dua} {坐:naik} {出租车:taksi} {去:pergi}, {好:baik} {吗:}? {星期六:Sabtu} {见:bertemu}!')
    prompt = ('Kamu menelepon temanmu untuk mengajaknya pergi ke suatu tempat hari Sabtu (3 sampai 6 kalimat sederhana): (1) buka telepon dengan 喂 dan nama temanmu, (2) tanya kapan ia punya waktu (你什么时候有时间？), '
              '(3) katakan kamu ingin pergi ke mana bersamanya (我想和你一起去……, kata kerja sesudah 一起), (4) sebut jam dan cara pergi (下午两点, 坐出租车去 / 开车去) dan (5) tutup dengan 好吗？ atau 明天见 / 星期六见. Akhiri tiap kalimat dengan 。！？')
    copy = ('Tingkat: HSK 1 (Mandarin, Fase 1)\nKelas: Evaluasi Sabtu 19 Desember 2026 (Review 11), bagian Writing\nSoal: ' + prompt + '\n\nJawaban saya:\n{{ANSWER}}\n\n'
            'Tolong koreksi jawaban saya: tunjukkan setiap kesalahan beserta alasannya, tuliskan versi perbaikannya (hanzi plus pinyin), beri skor per kriteria (isi, pola, kosakata, hanzi dan tanda baca), dan beri 3 catatan prioritas untuk latihan berikutnya.')
    return dict(t='writing', title='Writing: mengajak teman lewat telepon', level='HSK 1: 3 sampai 6 kalimat sederhana', prompt=prompt, placeholder='Contoh awal: 喂，小明，你好！……',
        checks=[dict(label='3 sampai 6 kalimat', kind='sent', min=3, max=6),
                dict(label='Membuka dengan 喂 atau 你好', kind='re', re='喂|你好'),
                dict(label='Ada pertanyaan waktu (什么时候 / 时间 / 几点 / 点)', kind='re', re='什么时候|时间|几点|点'),
                dict(label='Menyebut cara pergi (坐 / 开车)', kind='re', re='坐|开车'),
                dict(label='Memakai 和…一起 atau 一起', kind='re', re='一起'),
                dict(label='Berakhir dengan tanda baca (。！？)', kind='end')],
        model=m.glyph() + '<br><span class="ir" lang="id">' + m.tr(tr) + '</span><br><span class="ir">' + m.py + '</span>',
        rubric=['Isi (2 poin): pembukaan telepon, pertanyaan kapan ada waktu, tempat tujuan, jam dan cara pergi.',
                'Pola (2 poin): 什么时候 + kata kerja; 和 + orang + 一起 + kata kerja; 坐 + kendaraan + 去; jam (点) sebelum kata kerja.',
                'Kosakata dan hanzi (1 poin): kata dari kelas minggu ini, tanda baca 。！？ di akhir kalimat.'],
        copy=copy)


KAL = [
 dict(hz='生病', py='shēng bìng', ar='jatuh sakit', cls='kata kerja', ctx='Katakan temanmu sakit dan ia istirahat di rumah.', re='生病', minc=8,
      model=S('我 的 朋友 生病 了 ， 他 在 家 休息 。'), tr='{我:Temanku} {的:} {朋友:} {生病:jatuh sakit} {了:}, {他:dia} {在:di} {家:rumah} {休息:istirahat}.',
      note='生病 (+ 了) sudah memuat objek, jadi tidak diikuti benda; kata waktu ditaruh sebelum kata kerja.', err='他 生病 昨天 (kata waktu sebelum kata kerja: 他昨天生病了).'),
 dict(hz='房间', py='fáng jiān', ar='kamar', cls='kata benda', ctx='Ceritakan kamarmu besar dan ada meja di dalamnya.', re='房间', minc=8,
      model=S('我 的 房间 很 大 ， 里 有 桌子 。'), tr='{我:Kamarku} {的:} {房间:} {很:sangat} {大:besar}, {里:di dalam} {有:ada} {桌子:meja}.',
      note='Tempat + 有 + benda untuk isi kamar; kata sifat memakai 很, tanpa 是.', err='房间 里 在 桌子 (isi tempat memakai 有, bukan 在: 房间里有桌子).'),
 dict(hz='怎么', py='zěn me', ar='bagaimana (cara)', cls='kata tanya', ctx='Tanya temanmu bagaimana cara ia pergi ke bioskop.', re='怎么', minc=6,
      model=S('你 怎么 去 电影院 ？'), tr='{你:Kamu} {怎么:bagaimana} {去:pergi ke} {电影院:bioskop}?',
      note='怎么 selalu sebelum kata kerja untuk menanyakan cara; jawabannya 坐……去 / 开车去.', err='你 去 电影院 怎么 (怎么 harus sebelum kata kerja: 你怎么去电影院).'),
 dict(hz='打电话', py='dǎ diàn huà', ar='menelepon', cls='kata kerja terpisah', ctx='Katakan kamu menelepon temanmu setelah tiba di rumah.', re='打电话', minc=6,
      model=S('我 到 家 ， 给 朋友 打电话 。'), tr='{我:Aku} {到:tiba di} {家:rumah}, {给:kepada} {朋友:teman} {打电话:menelepon}.',
      note='Penerima telepon dengan 给 di depan 打电话 (给 + orang + 打电话).', err='我 打电话 朋友 (penerima di depan dengan 给: 我给朋友打电话).'),
 dict(hz='小时', py='xiǎo shí', ar='jam (lama waktu)', cls='kata benda', ctx='Katakan naik kereta api memakan waktu tiga jam.', re='小时', minc=8,
      model=S('坐 火车 要 三 个 小时 。'), tr='{坐:Naik} {火车:kereta api} {要:memakan} {三:tiga} {个:} {小时:jam}.',
      note='Lama waktu: angka + 个 + 小时 sesudah 要; bedakan dari jam pukul (点).', err='坐 火车 要 三 点 (lama waktu memakai 个小时, bukan 点).'),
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
    head = ('Tingkat: HSK 1 (Mandarin, Fase 1)\nKelas: Evaluasi Sabtu 19 Desember 2026 (Review 11), tema minggu ini (kesehatan, rumah dan barang, kendaraan, telepon dan janji, kelas)\n'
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
    L = zh1219_a.listening(); R = zh1219_a.reading(); V = zh1219_b.vocab(); P = zh1219_c.pron(); Gm = zh1219_c.grammar(); W_ = writing(); K = kalimat()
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
            dict(label='Vocab (isian)', key='vocab-1', tip='ulangi 生病, 哪里, 开, 半, 学, 号.'),
            dict(label='Pelafalan', key='lafal-4', tip='dengarkan lagi tabel bunyi dan nada di tab Pelafalan (哪/那, 学/写, 上课/下课, 3+3, 一).'),
            dict(label='Grammar (pilihan ganda)', key='grammar-0', tip='baca ulang pola di Grammar+Writing 22, 24, 26, 28, 30.'),
            dict(label='Grammar (isian)', key='grammar-1', tip='ulangi pola 和…一起, 怎么, 上课/下课, kata arah, 一下.')]
    ring_html = ('<h3 lang="id">Evaluasi Minggu: Mandarin HSK 1, pekan 14 sampai 18 Desember</h3>'
                 '<p class="instr" lang="id">Pengulangan materi Senin sampai Jumat: kesehatan dan ke dokter, rumah dan barang, bepergian naik kendaraan, telepon dan janji bertemu, serta belajar di kelas. Tidak ada materi baru; semua kata dan pola sudah diajarkan. Soal di sini baru dan berbeda dari kelas aslinya. Tujuh bagian: Listening, Reading, Vocab, Pelafalan, Grammar, Writing, dan Kalimat Vocab.</p>'
                 '<ul lang="id"><li>Listening: 5 soal baru dari cerita dan dialog kelas minggu ini.</li><li>Reading: satu teks pendek, 5 soal.</li><li>Vocab: %d pilihan ganda dan %d isian.</li><li>Pelafalan: audio kata, pasangan bunyi, tabel bunyi dan nada beraudio, daftar periksa, %d soal.</li><li>Grammar: %d pilihan ganda dan %d isian.</li><li>Writing: 3 sampai 6 kalimat, dan 5 soal Kalimat Vocab (tanpa skor otomatis; dikoreksi Claude lewat tombol salin).</li></ul>' % (nv, nf, npq, ng, ngf))
    tabs[0]['blocks'] = [dict(t='html', html=ring_html), dict(t='sumry', title='Skor per bagian', instr='Writing, Kalimat Vocab, dan daftar periksa pelafalan tidak punya skor otomatis.', rows=rows)]
    sub = ('Evaluasi pengulangan, Sabtu 19 Desember 2026. Mandarin HSK 1: materi 14 sampai 18 Desember (kesehatan dan ke dokter, rumah dan barang, bepergian naik kendaraan, telepon dan janji bertemu, belajar di kelas). '
           'Semua tipe soal: Listening, Reading, Vocab, Pelafalan, Grammar, Writing, dan Kalimat Vocab.')
    how = ['Kerjakan tiap tab berurutan. Audio Listening dan Pelafalan dipakai ulang dari kelas minggu ini.',
           'Jawaban salah dibahas lengkap: kenapa pilihanmu salah, jawaban benar, contoh dengan warna per kata, dan tip. Tombol Pinyin dan Terjemahan bisa dimatikan untuk menguji diri.',
           'Lihat tab Ringkasan untuk skor per bagian dan bagian yang masih lemah (di bawah 70%). Writing dan Kalimat Vocab dikoreksi lewat Project Claude (tombol salin).']
    footer = ('Sumber/acuan: materi kelas Mandarin HSK 1 minggu ini di repo ini (Listening 23, 25, 27, 29, 31; Vocab 22, 24, 26, 28, 30; Grammar+Writing 22, 24, 26, 28, 30); level kata mengikuti silabus HSK 3.0 (2025), acuan daftar krmanik/HSK-3.0. '
              'Audio: Kokoro TTS v1.1-zh (suara bawaan Mandarin), dipakai ulang dari kelas asalnya. Halaman dibuat dengan bantuan Claude.')
    data = {'tabs': tabs}
    shell = ROOT + '/vocab-10/2026-12/vocab-10_jumat_4_12_2026.html'
    os.makedirs(OUTD + '/audio', exist_ok=True)
    shell_data_page(shell, OUT, 'Review 11 · Mandarin HSK 1 · Evaluasi Sabtu 19 Des 2026', 'Review 11: Mandarin HSK 1 · Evaluasi Sabtu 19 Desember 2026', sub, how, footer, data)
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
