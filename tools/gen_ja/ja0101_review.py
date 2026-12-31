"""Evaluasi Fase 1 (Jumat 1 Jan 2027): Jepang JLPT N5 (review-21). Halaman data-shell + highlight per kata + romaji selalu di bawah.
Materi: SELURUH kelas Jepang Fase 1 (Selasa dan Kamis, 1-31 Des 2026): Listening 6-50, Vocab 5-49, Grammar+Writing 5-49 (sampel seimbang per minggu).
Jalankan: python3 ja0101_review.py -> review-21/2027-01/review-21_jumat_1_01_2027.html (+ salin mp3 Listening dan Pelafalan dari kelas asal ke audio/)."""
import sys, os, random, shutil, re, json, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ja0101_lib import *
import ja1213_review as R13
import zhlib
from zhlib import shell_data_page
from jalib8 import JA8_CSS
from jaann import ANN_JS, ANN_CSS
import shell_patch
import ja1210_gw as GW19
import ja0101_a, ja0101_b, ja0101_c

OUTD = ROOT + '/review-21/2027-01'
OUT = OUTD + '/review-21_jumat_1_01_2027.html'


def listening(): return ja0101_a.listening()
def reading(): return ja0101_a.reading()
def vocab(): return ja0101_b.vocab()
def pron(): return ja0101_c.pron()
def grammar(): return ja0101_c.grammar()


# =================== 6. WRITING
def writing():
    m = S('日曜日 、 私 は 友だち と 電車 で 公園 へ 行きます 。 公園 で 写真 を 撮ります 。 十二時 に レストラン で カレー を 食べます 。 カレー は 七百円 です 。 雨 です から 、 傘 を 使います 。 今日 は とても 楽しい です 。')
    tr = ('{日曜日:Hari Minggu}, {私:aku} bersama {友だち:temanku} pergi ke {公園:taman} naik {電車:kereta}. Di {公園:taman} aku {撮ります:memotret} {写真:foto}. Jam {十二時:dua belas} kami makan {カレー:kari} di {レストラン:restoran}. '
          '{カレー:Kari} {七百円:700 yen}. Karena {雨:hujan}, aku {使います:memakai} {傘:payung}. {今日:Hari ini} {楽しい:menyenangkan} sekali.')
    tr = trs(m, tr)
    prompt = ('Ceritakan satu hari liburmu dalam 3 sampai 6 kalimat sederhana: (1) kapan dan dengan siapa kamu pergi (日曜日 に 友だち と), (2) ke mana dan naik apa (電車 で 〜 へ 行きます), '
              '(3) makan atau membeli apa dan berapa harganya (〜 は 〜円 です), (4) satu alasan dengan 〜 です から (cuaca atau perasaan), dan (5) tutup dengan perasaanmu (楽しい です / 好き です). Akhiri tiap kalimat dengan 。 atau ？.')
    copy = ('Tingkat: JLPT N5 (Jepang, Fase 1)\nKelas: Evaluasi Fase 1 Jumat 1 Januari 2027 (Review 21), bagian Writing\nSoal: ' + prompt + '\n\nJawaban saya:\n{{ANSWER}}\n\n'
            'Tolong koreksi jawaban saya: tunjukkan setiap kesalahan beserta alasannya, tuliskan versi perbaikannya (kana plus romaji), beri skor per kriteria (isi, pola, kosakata, tulisan dan tanda baca), dan beri 3 catatan prioritas untuk latihan berikutnya.')
    return dict(t='writing', title='Writing: ceritakan satu hari liburmu', level='JLPT N5: 3 sampai 6 kalimat sederhana', prompt=prompt,
        placeholder='Contoh awal: 日曜日に 友だちと 公園へ 行きます。',
        checks=[dict(label='3 sampai 6 kalimat', kind='sent', min=3, max=6),
                dict(label='Menyebut tujuan dengan 〜 へ 行きます / 行きました', kind='re', re='(へ|に).*(行きます|行きました|いきます|いきました)'),
                dict(label='Menyebut alat angkut dengan 〜 で (電車 で / バス で / 歩いて)', kind='re', re='(電車|バス|でんしゃ|ばす|歩いて|あるいて).*(で|歩いて)|で.*(行きます|行きました|いきます|いきました)'),
                dict(label='Menyebut harga: 〜円', kind='re', re='円|えん'),
                dict(label='Memberi alasan dengan 〜 です から', kind='re', re='から'),
                dict(label='Menyebut perasaan atau penilaian: 楽しい / 好き / いい', kind='re', re='(楽しい|たのしい|好き|すき|いい|おいしい|きれい)'),
                dict(label='Diakhiri tanda baca 。 ！ ？', kind='end')],
        model=m.glyph() + '<br><span class="ir tr" lang="id">' + tr + '</span><br><span class="ir">' + m.ro + '</span>',
        modelplain=m.jp,
        rubric=['Isi (2 poin): kapan dan dengan siapa, tujuan dan alat angkut, makanan atau belanjaan dengan harga, satu alasan, dan satu perasaan.',
                'Pola (2 poin): 〜 と 〜 へ 行きます; 電車 で 行きます; 〜 を 食べます / 買います; 〜 は 〜円 です; 〜 です から; kata kerja atau です di akhir kalimat.',
                'Kosakata (1 poin): kata dari kelas Fase 1 (電車, 切符, レストラン, 写真, 傘, 雨, 楽しい, dan sebagainya).',
                'Tulisan dan tanda baca (1 poin): kana atau kanji tepat; tiap kalimat diakhiri 。 atau ？.'],
        copy=copy)


# =================== 7. KALIMAT VOCAB
KAL = [
    dict(sf='午後', ar='sesudah tengah hari (PM)', cls='kata benda (waktu)', ctx='Katakan bahwa kamu pulang ke rumah jam tiga sore.', re='午後|ごご|gogo', minc=8,
         model='午後 三時 に 家 へ 帰ります 。', tr='{午後:Siang hari} jam {三時:tiga} pulang ke {家:rumah}.', note='午後 + jam + に: waktu di depan, kata kerja di akhir. 午前 (AM) adalah lawannya.', err='家 へ 帰ります 午後 三時 に (kata kerja harus di akhir kalimat).'),
    dict(sf='切符', ar='tiket', cls='kata benda', ctx='Katakan bahwa kamu membeli tiket kereta di stasiun.', re='切符|きっぷ|kippu', minc=8,
         model='駅 で 切符 を 買います 。', tr='Di {駅:stasiun} membeli {切符:tiket}.', note='Tempat kegiatan + で, benda yang dibeli + を + 買います.', err='駅 に 切符 を 買います (tempat kegiatan memakai で, bukan に).'),
    dict(sf='上手', ar='pandai', cls='kata sifat な', ctx='Katakan bahwa temanmu pandai bermain gitar.', re='上手|じょうず|jouzu', minc=8,
         model='友だち は ギター が 上手 です 。', tr='{友だち:Temanku} {ギター:gitar} {上手:pandai}.', note='Kemampuan ditandai が: ギター が 上手 です. 上手 adalah kata sifat な; jangan tambah い.', err='友だち は ギター を 上手 です (kemampuan memakai が, bukan を).'),
    dict(sf='傘', ar='payung', cls='kata benda', ctx='Katakan bahwa hari ini hujan, jadi kamu memakai payung.', re='傘|かさ|kasa', minc=8,
         model='今日 は 雨 です から 、 傘 を 使います 。', tr='{今日:Hari ini} {雨:hujan}, jadi {傘:payung} {使います:dipakai}.', note='Alasan + です から + 、 + tindakan. 傘 を 使います = memakai payung.', err='今日 は 雨 です が 、 傘 を 使います (が berarti “tetapi”; alasan memakai から).'),
    dict(sf='病院', ar='rumah sakit', cls='kata benda', ctx='Katakan bahwa kamu demam, jadi kamu pergi ke rumah sakit.', re='病院|びょういん|byouin', minc=8,
         model='熱 が あります から 、 病院 へ 行きます 。', tr='Karena ada {熱:demam}, pergi ke {病院:rumah sakit}.', note='Tujuan gerak + へ + 行きます. Demam memakai あります: 熱 が あります.', err='熱 が います から 、 病院 へ 行きます (demam benda mati: あります, bukan います).'),
]
ALLOWED = ''.join(sorted({c for k in LX for c in k if re.match(r'[一-鿿]', c)}))


def kalimat():
    items = []
    for k in KAL:
        v = S(k['sf'])
        ms = S(k['model'])
        trh = trs(ms, k['tr'])
        wh = v.glyph() + ' <span lang="id">· %s <span class="ir">(%s)</span></span>' % (k['ar'], k['cls'])
        items.append(dict(sf=k['sf'], lab=v.glyph(), wh=wh, ctx=k['ctx'], re=k['re'], minc=k['minc'],
                          model='<span lang="ja">%s</span><br><span class="ir" lang="id">%s</span>' % (ms.glyph(), trh),
                          note=k['note'], err=k['err'], plain='%s (%s, %s)' % (k['sf'], k['ar'], k['cls'])))
    head = ('Tingkat: JLPT N5 (Jepang, Fase 1)\nKelas: Evaluasi Fase 1 Jumat 1 Januari 2027 (Review 21), bagian Kalimat Vocab (lima kata dari lima pekan: 午後, 切符, 上手, 傘, 病院)\n'
            'Latihan: buat SATU kalimat sederhana (N5) dalam bahasa Jepang untuk tiap kata vocab Fase 1 (boleh memakai pola grammar yang sudah diajarkan).\n')
    tail = ('\nTolong koreksi tiap kalimat saya: tunjukkan kesalahan beserta alasannya, tuliskan versi perbaikannya (kana plus romaji), beri skor per kriteria (kata target dipakai dengan tepat, pola dan urutan kata, kosakata N5, tulisan dan tanda baca), '
            'lalu beri 3 catatan prioritas untuk latihan berikutnya.')
    return dict(t='kalimat', title='Buat kalimat dari vocab Fase 1', level='JLPT N5: 5 kalimat, satu kata per soal',
                intro='Tulis SATU kalimat bahasa Jepang yang memakai kata target di tiap soal. Boleh juga memakai pola grammar Fase 1 (〜 を ください, 〜 で 行きます, 〜 が 好き / 上手, 〜 です から, 〜 が あります / います, 〜 て ください, 〜 たい). Cek mandiri hanya berupa centang per kriteria karena kalimat bebas tidak bisa dinilai benar/salah mutlak; hasil lengkapnya dikoreksi Claude lewat tombol salin di bawah.',
                items=items, allowed=ALLOWED, copy_head=head, copy_tail=tail)


def make_semua():
    """Gabungkan 10 file kata (kata, kalimat contoh, jeda) menjadi satu file 'semua' (listen and repeat penuh)."""
    import tempfile
    files = [OUTD + '/audio/r21-ja-w%02d.mp3' % i for i in range(1, 11)]
    lst = tempfile.mktemp(suffix='.txt')
    sil = OUTD + '/audio/_sil.mp3'
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'lavfi', '-i', 'anullsrc=r=24000:cl=mono', '-t', '1', '-c:a', 'libmp3lame', '-b:a', '48k', sil], check=True)
    with open(lst, 'w') as f:
        for p in files: f.write("file '%s'\nfile '%s'\n" % (p, sil))
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-ac', '1', '-ar', '24000', '-c:a', 'libmp3lame', '-b:a', '48k', OUTD + '/audio/r21-ja-semua.mp3'], check=True)
    os.remove(sil)


# =================== RAKIT
def build():
    L = listening(); R = reading(); V = vocab(); P = pron(); Gm = grammar(); W_ = writing(); K = kalimat()
    nl = len(L['qs']); nr = len(R[1]['qs']); nv, nf = len(V[0]['qs']), len(V[1]['qs']); npq = len(P['mcq']['qs']); ng, ngf = len(Gm[0]['qs']), len(Gm[1]['qs'])
    tabs = []
    tabs.append(dict(id='ringkasan', label='Ringkasan', blocks=[None, None]))
    tabs.append(dict(id='listening', label='1 · Listening', blocks=[L]))
    tabs.append(dict(id='reading', label='2 · Reading', blocks=R))
    tabs.append(dict(id='vocab', label='3 · Vocab', blocks=V))
    tabs.append(dict(id='lafal', label='4 · Pelafalan', blocks=[P['tabel'], P['p1'], P['p2'], P['chk'], P['mcq']]))
    tabs.append(dict(id='grammar', label='5 · Grammar', blocks=Gm))
    tabs.append(dict(id='writing', label='6 · Writing', blocks=[W_]))
    tabs.append(dict(id='kalimat', label='7 · Kalimat Vocab', blocks=[K]))
    rows = [dict(label='Listening', key='listening-0', tip='putar ulang audio Listening 16, 20, 26, 30, 36, 40, 46, 50; catat harga, tempat, dan alasan yang disebut, lalu simpulkan yang tidak diucapkan langsung.'),
            dict(label='Reading', key='reading-1', tip='baca ulang teks pelan-pelan; hubungkan kalimat cuaca atau perasaan dengan tindakan sesudahnya.'),
            dict(label='Vocab (pilihan ganda)', key='vocab-0', tip='buka lagi kartu Vocab 5, 9, 15, 19, 25, 29, 35, 39, 45, 49; ulangi pasangan berlawanan (安い/高い, 上手/下手, 右/左).'),
            dict(label='Vocab (isian)', key='vocab-1', tip='ulangi 飲みます, 郵便局, 財布, 冬, 頭, 来年 beserta bacaannya.'),
            dict(label='Pelafalan', key='lafal-4', tip='dengarkan lagi tabel bunyi di tab Pelafalan; hitung ketukan kata satu per satu (病院, 切符, 郵便局) dan bunyi ratusan (三百, 六百, 八百).'),
            dict(label='Grammar (pilihan ganda)', key='grammar-0', tip='baca ulang pola di Grammar+Writing 5, 9, 15, 19, 25, 29, 35, 39, 45, 49; fokus partikel を, で, が, に, へ.'),
            dict(label='Grammar (isian)', key='grammar-1', tip='ulangi partikel か, に, も, bentuk te + ください, dan あります / います.')]
    ring_html = ('<h3 lang="id">Evaluasi Fase 1: Jepang JLPT N5 (1 sampai 31 Desember 2026)</h3>'
                 '<p class="instr" lang="id">Pengulangan seluruh kelas Jepang Fase 1 (Selasa dan Kamis, 10 hari kelas): salam dan perkenalan, angka dan jam, makan dan minum, naik kereta dan bertanya arah, hobi, belanja, cuaca dan musim, rumah dan kamar, kesehatan, serta akhir tahun dan tahun baru. Tidak ada materi baru; soal di sini baru dan berbeda dari kelas aslinya, dengan sampel seimbang dari tiap pekan. Tujuh bagian: Listening, Reading, Vocab, Pelafalan, Grammar, Writing, dan Kalimat Vocab.</p>'
                 '<ul lang="id"><li>Listening: %d soal baru dari audio 8 kelas Listening (pekan 2 sampai 5).</li><li>Reading: satu teks pendek, %d soal.</li><li>Vocab: %d pilihan ganda dan %d isian.</li><li>Pelafalan: tabel bunyi beraudio, audio kata, pasangan bunyi, daftar periksa, %d soal.</li><li>Grammar: %d pilihan ganda dan %d isian.</li><li>Writing: 3 sampai 6 kalimat.</li><li>Kalimat Vocab: 5 kalimat dari vocab Fase 1 (tanpa skor otomatis; dikoreksi Claude lewat tombol salin).</li></ul>'
                 '<p class="instr" lang="id">Setelah selesai, lihat tab Ringkasan, lalu kembali ke chat Claude untuk memutuskan: lanjut ke tahap berikutnya atau mengulang Fase 1.</p>') % (nl, nr, nv, nf, npq, ng, ngf)
    tabs[0]['blocks'] = [dict(t='html', html=ring_html), dict(t='sumry', title='Skor per bagian', instr='Writing, Kalimat Vocab, dan daftar periksa pelafalan tidak punya skor otomatis.', rows=rows)]
    sub = ('Evaluasi Fase 1, Jumat 1 Januari 2027. Jepang JLPT N5: materi seluruh kelas Selasa dan Kamis 1 sampai 31 Desember 2026. '
           'Semua tipe soal: Listening, Reading, Vocab, Pelafalan, Grammar, Writing, dan Kalimat Vocab.')
    how = ['Kerjakan tiap tab berurutan (maksimal 2 bahasa per hari; bagian ini boleh dicicil). Audio Listening dan Pelafalan dipakai ulang dari kelas Jepang Fase 1. Romaji selalu tampil di bawah teks Jepang; tombol Furigana dan Terjemahan bisa dimatikan untuk menguji diri.',
           'Jawaban salah dibahas lengkap: kenapa pilihanmu salah, jawaban benar, contoh dengan warna per kata, dan tip.',
           'Lihat tab Ringkasan untuk skor per bagian dan bagian yang masih lemah (di bawah 70%). Writing dan Kalimat Vocab dikoreksi lewat Project Claude (tombol salin).']
    footer = ('Sumber/acuan: materi kelas Jepang Fase 1 di repo ini (Listening 16, 20, 26, 30, 36, 40, 46, 50; Vocab 5, 9, 15, 19, 25, 29, 35, 39, 45, 49; Grammar+Writing 5, 9, 15, 19, 25, 29, 35, 39, 45, 49); batas kosakata dan kanji N5 mengikuti daftar Tanos (Jonathan Waller, tanos.co.uk, CC BY, lewat Bluskyo/JLPT_Vocabulary); '
              'kata di luar daftar (お正月, 大みそか, 年越しそば, おせち, 熱, 電気, 冷蔵庫, 犬, 帽子) ditandai tambahan di kelas asalnya. Daftar JLPT: Jonathan Waller, tanos.co.uk (CC BY). Audio Pelafalan (tabel bunyi, kata, pasangan bunyi): VOICEVOX:春日部つむぎ, dipakai ulang dari Vocab 15, 19, 25, 29, 35, 39, 45, 49. '
              'Audio Listening dipakai ulang dari kelas asalnya: Kokoro TTS, suara bawaan jf_alpha / jm_kumo (lewat misaki), dicek dengan ASR SenseVoice. Halaman dibuat dengan bantuan Claude.')
    ro = R13.ro_dict(); ro.update({'春日部つむぎ': ['', 'Kasukabe Tsumugi'], '春日部': ['かすかべ', 'Kasukabe'], 'つむぎ': ['', 'Tsumugi']})
    data = {'tabs': tabs, 'ro': ro}
    shell = ROOT + '/vocab-9/2026-12/vocab-9_kamis_3_12_2026.html'
    os.makedirs(OUTD + '/audio', exist_ok=True)
    shell_data_page(shell, OUT, 'Review 21 · Jepang JLPT N5 · Evaluasi Fase 1 (Jumat 1 Jan 2027)', 'Review 21: Jepang JLPT N5 · Evaluasi Fase 1 (Jumat 1 Januari 2027)', sub, how, footer, data)
    s = open(OUT, encoding='utf-8').read()
    tools = ('<div class="tools"><span class="score" id="sumscore">Skor total 0 dari 0</span>'
             '<button type="button" class="btn" data-tog="nofg" data-l="Furigana" aria-pressed="true">Furigana: On</button>'
             '<button type="button" class="btn" data-tog="notr" data-l="Terjemahan" aria-pressed="true">Terjemahan: On</button></div>')
    s = re.sub(r'<div class="tools">.*?</div>', lambda _: tools, s, count=1, flags=re.S)
    s = s.replace('<body class="noromaji">', '<body>')
    s = s.replace('</style>', JA8_CSS + GW19.EXTRA_CSS + ANN_CSS + '</style>', 1)
    s = s.replace('</body>', ANN_JS + '</body>', 1)
    old = """'<li><b>'+x[0]+'</b> <span class="rdr">'+x[1]+'</span>'+(x[2]?' = <span class="rda">'+x[2]+'</span>':'')+'</li>'"""
    assert old in s
    s = s.replace(old, """'<li class="rw'+(x[3]?' w'+x[3]:'')+'"><span class="rdc"><b>'+x[0]+'</b><span class="rdr">'+x[1]+'</span></span>'+(x[2]?' = <span class="rda">'+x[2]+'</span>':'')+'</li>'""")
    a = "var tabs=D.tabs;"
    assert a in s
    s = s.replace(a, GW19.KALIMAT_JS + a, 1)
    b = "else if(b.t==='writing')writing(card,b);"
    assert b in s
    s = s.replace(b, b + "else if(b.t==='kalimat')kalimat(card,b);", 1)
    s = shell_patch.patch(s)
    open(OUT, 'w', encoding='utf-8').write(s)
    for src, dst in dict.fromkeys(COPY):
        shutil.copyfile(ROOT + '/' + src, OUTD + '/audio/' + dst)
    make_semua()
    print('ok', OUT, len(s), len(dict.fromkeys(COPY)), 'audio disalin; fallback tr:', len(FALLBACK))
    for f in FALLBACK: print('  FB', f)


if __name__ == '__main__':
    build()
