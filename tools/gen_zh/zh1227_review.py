"""Evaluasi Minggu 27 Des 2026: Mandarin HSK 1 (review-17). Halaman data-shell + highlight per kata.
Materi: kelas Senin-Jumat 21-25 Des (Listening 33/35/37/39/41, Vocab 32/34/36/38/40, Grammar+Writing 32/34/36/38/40).
Jalankan: python3 zh1227_review.py  (hasil: review-17/2026-12/review-17_minggu_27_12_2026.html + audio/ salinan dari kelas minggu ini)."""
from zh1227_lib import *
import shutil
import shell_patch
import zh1227_a, zh1227_b, zh1227_c

OUTD = ROOT + '/review-17/2026-12'
OUT = OUTD + '/review-17_minggu_27_12_2026.html'


# =================== 6. WRITING + 7. KALIMAT VOCAB
def writing():
    m = S('星期六 ， 我 和 朋友 去 饭馆 吃 午饭 。 我 要 了 一 个 面 ， 十五 块 ， 很 好吃 。 吃 了 饭 ， 我们 去 商店 。 我 给 妈妈 买 了 一些 水果 。 今天 我 非常 高兴 ！')
    tr = ('{星期六:Hari Sabtu}, {我:aku} {和:bersama} {朋友:temanku} {去:pergi ke} {饭馆:restoran} {吃:makan} {午饭:makan siang}. {我:Aku} {要:memesan} {了:} {一:satu} {个:porsi} {面:mi}, {十五:lima belas} {块:yuan}, {很:sangat} {好吃:enak}. '
          '{吃:Makan} {了:} {饭:}, {我们:kami} {去:pergi ke} {商店:toko}. {我:Aku} {给:untuk} {妈妈:ibu} {买:membeli} {了:} {一些:beberapa} {水果:buah}. {今天:Hari ini} {我:aku} {非常:sangat} {高兴:senang}!')
    prompt = ('Ceritakan satu hari libur (3 sampai 6 kalimat sederhana): (1) hari apa dan pergi dengan siapa (星期六，我和朋友……), (2) makan apa di restoran dan berapa harganya (我要了……，……块), '
              '(3) ke mana sesudah makan (去商店 / 回家), (4) membeli apa untuk siapa (给……买……), dan (5) tutup dengan perasaanmu (很高兴 / 好玩儿). Akhiri tiap kalimat dengan 。！？')
    copy = ('Tingkat: HSK 1 (Mandarin, Fase 1)\nKelas: Evaluasi Minggu 27 Desember 2026 (Review 17), bagian Writing\nSoal: ' + prompt + '\n\nJawaban saya:\n{{ANSWER}}\n\n'
            'Tolong koreksi jawaban saya: tunjukkan setiap kesalahan beserta alasannya, tuliskan versi perbaikannya (hanzi plus pinyin), beri skor per kriteria (isi, pola, kosakata, hanzi dan tanda baca), dan beri 3 catatan prioritas untuk latihan berikutnya.')
    return dict(t='writing', title='Writing: ceritakan satu hari liburmu', level='HSK 1: 3 sampai 6 kalimat sederhana', prompt=prompt, placeholder='Contoh awal: 星期六，我和朋友去饭馆吃午饭。',
        checks=[dict(label='3 sampai 6 kalimat', kind='sent', min=3, max=6),
                dict(label='Menyebut hari atau waktu (星期 / 今天 / 昨天)', kind='re', re='星期|今天|昨天|明天'),
                dict(label='Menyebut teman atau keluarga (和 / 朋友 / 家人)', kind='re', re='和|朋友|家人|一起'),
                dict(label='Memesan atau makan (要 / 吃 / 喝)', kind='re', re='要|吃|喝'),
                dict(label='Menyebut harga (块 / 钱)', kind='re', re='块|钱'),
                dict(label='Memakai 买 (给……买……)', kind='re', re='买'),
                dict(label='Berakhir dengan tanda baca (。！？)', kind='end')],
        model=m.glyph() + '<br><span class="ir" lang="id">' + m.tr(tr) + '</span><br><span class="ir">' + m.py + '</span>',
        rubric=['Isi (2 poin): hari dan teman, makanan yang dipesan beserta harga, tempat sesudah makan, barang yang dibeli, dan perasaan.',
                'Pola (2 poin): 和 + orang + 去 + tempat; 要 + 了 + angka + penggolong + benda; harga + 块; 吃了饭 (了 sesudah kata kerja); 给 + penerima + 买 + benda.',
                'Kosakata dan hanzi (1 poin): kata dari kelas minggu ini, tanda baca 。！？ di akhir kalimat.'],
        copy=copy)


KAL = [
 dict(hz='认识', py='rèn shi', ar='mengenal; berkenalan', cls='kata kerja', ctx='Katakan kamu berkenalan dengan seorang teman baru tahun ini.', re='认识', minc=8,
      model=S('今年 我 认识 了 一 个 新 朋友 。'), tr='{今年:Tahun ini} {我:aku} {认识:berkenalan dengan} {了:} {一:seorang} {个:} {新:baru} {朋友:teman}.',
      note='认识 + orang atau huruf; 了 sesudah 认识 menandai perkenalan yang sudah terjadi, dan 一个 + benda menerangkan siapa.', err='我 认识 了 朋友 新 一 个 (kata sifat 新 sebelum benda: 一个新朋友).'),
 dict(hz='旅游', py='lǚ yóu', ar='berwisata', cls='kata kerja', ctx='Katakan tahun depan kamu ingin berwisata ke Tiongkok.', re='旅游', minc=8,
      model=S('明年 我 想 去 中国 旅游 。'), tr='{明年:Tahun depan} {我:aku} {想:ingin} {去:pergi ke} {中国:Tiongkok} {旅游:berwisata}.',
      note='去 + tempat + 旅游: tempat tujuan sebelum 旅游; kata waktu (明年) di depan kalimat.', err='我 旅游 想 去 中国 明年 (urutan: kata waktu, subjek, 想, 去 + tempat, 旅游).'),
 dict(hz='便宜', py='pián yi', ar='murah', cls='kata sifat', ctx='Katakan apel di toko itu murah.', re='便宜', minc=8,
      model=S('这 个 商店 的 苹果 很 便宜 。'), tr='{这:Apel} {个:di} {商店:toko} {的:ini} {苹果:} {很:sangat} {便宜:murah}.',
      note='便宜 kata sifat: pakai 很 dan tanpa 是; bisa juga 便宜一点儿 (lebih murah sedikit) untuk menawar.', err='这 个 苹果 是 便宜 (kata sifat tidak memakai 是: 这个苹果很便宜).'),
 dict(hz='包子', py='bāo zi', ar='bakpao', cls='kata benda', ctx='Katakan kamu memesan dua bakpao di restoran.', re='包子', minc=7,
      model=S('我 要 两 个 包子 。'), tr='{我:Aku} {要:mau} {两:dua} {个:buah} {包子:bakpao}.',
      note='Urutan pesanan: 要 + angka + penggolong + benda; sebelum penggolong “dua” memakai 两, bukan 二.', err='我 要 二 个 包子 (sebelum penggolong pakai 两: 两个包子).'),
 dict(hz='生日', py='shēng rì', ar='ulang tahun', cls='kata benda', ctx='Katakan hari ini adalah ulang tahun temanmu.', re='生日', minc=7,
      model=S('今天 是 我 朋友 的 生日 。'), tr='{今天:Hari ini} {是:adalah} {我:ulang tahun} {朋友:temanku} {的:} {生日:}.',
      note='Pemilik sebelum 的 dan benda sesudahnya: 朋友的生日 = ulang tahun teman; pernyataan identitas memakai 是.', err='今天 是 生日 朋友 我 的 (pemilik + 的 harus sebelum 生日: 我朋友的生日).'),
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
        for blk in zh1227_c.laf(vn):
            if blk.get('t') == 'pron':
                for it in blk['items']:
                    for r in it.get('rd', []): weekw.add(r[0])
    allowed = ''.join(sorted(set(''.join(H1)) | set(''.join(weekw))))
    head = ('Tingkat: HSK 1 (Mandarin, Fase 1)\nKelas: Evaluasi Minggu 27 Desember 2026 (Review 17), tema minggu ini (pekerjaan, belajar Mandarin dan Tiongkok, ulang tahun dan hadiah, restoran, jalan-jalan)\n'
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
    L = zh1227_a.listening(); R = zh1227_a.reading(); V = zh1227_b.vocab(); P = zh1227_c.pron(); Gm = zh1227_c.grammar(); W_ = writing(); K = kalimat()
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
            dict(label='Vocab (isian)', key='vocab-1', tip='ulangi 问, 作, 字, 酒, 商, 慢.'),
            dict(label='Pelafalan', key='lafal-4', tip='dengarkan lagi tabel bunyi dan nada di tab Pelafalan (不 jadi bú, 一 jadi yì/yí, 很远 jadi hén yuǎn, erhua 儿, z- lawan zh-, q-).'),
            dict(label='Grammar (pilihan ganda)', key='grammar-0', tip='baca ulang pola di Grammar+Writing 32, 34, 36, 38, 40.'),
            dict(label='Grammar (isian)', key='grammar-1', tip='ulangi pola 岁, 怎么, 个, 时候, 回, 里.')]
    ring_html = ('<h3 lang="id">Evaluasi Minggu: Mandarin HSK 1, pekan 21 sampai 25 Desember</h3>'
                 '<p class="instr" lang="id">Pengulangan materi Senin sampai Jumat: pekerjaan dan tempat kerja, belajar Mandarin dan mengenal Tiongkok, ulang tahun dan hadiah, di restoran, serta jalan-jalan (tiket, hotel, oleh-oleh). Tidak ada materi baru; semua kata dan pola sudah diajarkan (beberapa kata HSK 2 yang sudah diajarkan di kelas minggu ini ikut muncul). Soal di sini baru dan berbeda dari kelas aslinya. Tujuh bagian: Listening, Reading, Vocab, Pelafalan, Grammar, Writing, dan Kalimat Vocab.</p>'
                 '<ul lang="id"><li>Listening: 5 soal baru dari cerita dan dialog kelas minggu ini.</li><li>Reading: satu teks pendek, 5 soal.</li><li>Vocab: %d pilihan ganda dan %d isian.</li><li>Pelafalan: audio kata, pasangan bunyi, tabel bunyi dan nada beraudio, daftar periksa, %d soal.</li><li>Grammar: %d pilihan ganda dan %d isian.</li><li>Writing: 3 sampai 6 kalimat, dan 5 soal Kalimat Vocab (tanpa skor otomatis; dikoreksi Claude lewat tombol salin).</li></ul>' % (nv, nf, npq, ng, ngf))
    tabs[0]['blocks'] = [dict(t='html', html=ring_html), dict(t='sumry', title='Skor per bagian', instr='Writing, Kalimat Vocab, dan daftar periksa pelafalan tidak punya skor otomatis.', rows=rows)]
    sub = ('Evaluasi pengulangan, Minggu 27 Desember 2026. Mandarin HSK 1: materi 21 sampai 25 Desember (pekerjaan dan tempat kerja, belajar Mandarin dan Tiongkok, ulang tahun dan hadiah, di restoran, jalan-jalan). '
           'Semua tipe soal: Listening, Reading, Vocab, Pelafalan, Grammar, Writing, dan Kalimat Vocab.')
    how = ['Kerjakan tiap tab berurutan. Audio Listening dan Pelafalan dipakai ulang dari kelas minggu ini.',
           'Jawaban salah dibahas lengkap: kenapa pilihanmu salah, jawaban benar, contoh dengan warna per kata, dan tip. Tombol Pinyin dan Terjemahan bisa dimatikan untuk menguji diri.',
           'Lihat tab Ringkasan untuk skor per bagian dan bagian yang masih lemah (di bawah 70%). Writing dan Kalimat Vocab dikoreksi lewat Project Claude (tombol salin).']
    footer = ('Sumber/acuan: materi kelas Mandarin HSK 1 minggu ini di repo ini (Listening 33, 35, 37, 39, 41; Vocab 32, 34, 36, 38, 40; Grammar+Writing 32, 34, 36, 38, 40); level kata mengikuti silabus HSK 3.0 (2025), acuan daftar krmanik/HSK-3.0. '
              'Audio: Kokoro TTS v1.1-zh (suara bawaan Mandarin), dipakai ulang dari kelas asalnya. Halaman dibuat dengan bantuan Claude.')
    data = {'tabs': tabs}
    shell = ROOT + '/vocab-10/2026-12/vocab-10_jumat_4_12_2026.html'
    os.makedirs(OUTD + '/audio', exist_ok=True)
    shell_data_page(shell, OUT, 'Review 17 · Mandarin HSK 1 · Evaluasi Minggu 27 Des 2026', 'Review 17: Mandarin HSK 1 · Evaluasi Minggu 27 Desember 2026', sub, how, footer, data)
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
