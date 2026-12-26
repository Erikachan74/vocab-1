"""Evaluasi Minggu 27 Des 2026: Jepang JLPT N5 (review-18). Halaman data-shell + highlight per kata + romaji selalu di bawah.
Materi: kelas Jepang Selasa 22 Des (Listening 36, Vocab 35 cuaca dan musim, Grammar+Writing 35) dan Kamis 24 Des (Listening 40, Vocab 39 rumah dan kamar, Grammar+Writing 39).
Jalankan: python3 ja1227_review.py -> review-18/2026-12/review-18_minggu_27_12_2026.html (+ salin mp3 Listening dan Pelafalan dari kelas asal ke audio/)."""
import sys, os, random, shutil, re, json, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ja1227_lib import *
import ja1213_review as R13
import zhlib
from zhlib import shell_data_page
from jalib8 import JA8_CSS
from jaann import ANN_JS, ANN_CSS
import shell_patch
import ja1210_gw as GW19
import ja1227_a, ja1227_b, ja1227_c

OUTD = ROOT + '/review-18/2026-12'
OUT = OUTD + '/review-18_minggu_27_12_2026.html'


def listening(): return ja1227_a.listening()
def reading(): return ja1227_a.reading()
def vocab(): return ja1227_b.vocab()
def pron(): return ja1227_c.pron()
def grammar(): return ja1227_c.grammar()


# =================== 6. WRITING
def writing():
    m = S('今日 は 寒い です 。 雨 が 降ります 。 私 の 部屋 に ベッド と 机 が あります 。 机 の 上 に 時計 が あります 。 寒い です から 、 部屋 で お茶 を 飲みます 。')
    tr = ('{今日:Hari ini} {寒い:dingin}. {雨:Hujan} {降ります:turun}. Di {部屋:kamar} {私:ku} ada {ベッド:tempat tidur} dan {机:meja}. Di {上:atas} {机:meja} ada {時計:jam}. '
          'Karena {寒い:dingin}, aku minum {お茶:teh} di {部屋:kamar}.')
    tr = trs(m, tr)
    prompt = ('Ceritakan cuaca hari ini dan kamarmu dalam 3 sampai 6 kalimat sederhana: (1) cuaca hari ini (今日 は 暑い / 寒い / 雨 です), (2) apa yang turun atau terjadi (雨 / 雪 が 降ります), '
              '(3) satu benda di kamarmu beserta letaknya (〜 の 上 / 下 / 中 に 〜 が あります), (4) satu hewan atau orang di rumah (〜 が います), dan (5) satu alasan dengan 〜 です から. Akhiri tiap kalimat dengan 。 atau ？.')
    copy = ('Tingkat: JLPT N5 (Jepang, Fase 1)\nKelas: Evaluasi Minggu 27 Desember 2026 (Review 18), bagian Writing\nSoal: ' + prompt + '\n\nJawaban saya:\n{{ANSWER}}\n\n'
            'Tolong koreksi jawaban saya: tunjukkan setiap kesalahan beserta alasannya, tuliskan versi perbaikannya (kana plus romaji), beri skor per kriteria (isi, pola, kosakata, tulisan dan tanda baca), dan beri 3 catatan prioritas untuk latihan berikutnya.')
    return dict(t='writing', title='Writing: cuaca hari ini dan kamarmu', level='JLPT N5: 3 sampai 6 kalimat sederhana', prompt=prompt,
        placeholder='Contoh awal: 今日は 寒いです。',
        checks=[dict(label='3 sampai 6 kalimat', kind='sent', min=3, max=6),
                dict(label='Menyebut cuaca: 暑い / 寒い / 涼しい / 暖かい / 雨 / 雪 / 晴れ', kind='re', re='(暑い|寒い|涼しい|暖かい|雨|雪|晴れ|曇り|あつい|さむい|すずしい|あたたかい|あめ|ゆき|はれ|くもり)'),
                dict(label='Memakai 〜 に 〜 が あります / います', kind='re', re='に.*が.*(あります|います|ありません|いません)'),
                dict(label='Menyebut posisi: 上 / 下 / 中 / 後ろ / 隣', kind='re', re='(上|下|中|後ろ|隣|うえ|した|なか|うしろ|となり)'),
                dict(label='Memberi alasan dengan 〜 です から', kind='re', re='(です|ですから|から)'),
                dict(label='Diakhiri tanda baca 。 ！ ？', kind='end')],
        model=m.glyph() + '<br><span class="ir tr" lang="id">' + tr + '</span><br><span class="ir">' + m.ro + '</span>',
        modelplain=m.jp,
        rubric=['Isi (2 poin): cuaca hari ini, peristiwa cuaca, benda dan letaknya, hewan atau orang di rumah, dan satu alasan.',
                'Pola (2 poin): 今日 は 〜 です; 雨 / 雪 が 降ります; 〜 の 上 / 下 / 中 に 〜 が あります / います; 〜 です から; kata kerja atau です di akhir kalimat.',
                'Kosakata (1 poin): kata dari kelas minggu ini (天気, 雨, 雪, 寒い, 暑い, 傘, 部屋, 机, 窓, 猫, 時計, 台所).',
                'Tulisan dan tanda baca (1 poin): kana atau kanji tepat; tiap kalimat diakhiri 。 atau ？.'],
        copy=copy)


# =================== 7. KALIMAT VOCAB
KAL = [
    dict(sf='降ります', ar='turun (hujan, salju)', cls='kata kerja', ctx='Katakan bahwa besok hujan akan turun.', re='降ります|ふります|furimasu|降り|ふり', minc=6,
         model='明日 は 雨 が 降ります 。', tr='{明日:Besok} {雨:hujan} {降ります:turun}.', note='Cuaca sebagai subjek ditandai が: 雨 が 降ります, 雪 が 降ります. Negatif: 降りません.', err='雨 を 降ります (hujan adalah subjek, bukan objek: 雨 が 降ります).'),
    dict(sf='涼しい', ar='sejuk', cls='kata sifat い', ctx='Katakan bahwa angin di musim gugur terasa sejuk.', re='涼しい|すずしい|suzushii', minc=6,
         model='秋 の 風 は 涼しい です 。', tr='{風:Angin} {秋:musim gugur} {涼しい:sejuk}.', note='Kata sifat い langsung diikuti です (涼しい です); jangan menambah な. Lawan yang terlalu dingin: 寒い.', err='秋 の 風 は 涼しいな です (kata sifat い tidak memakai な: 涼しい です).'),
    dict(sf='台所', ar='dapur', cls='kata benda', ctx='Katakan bahwa ibumu sedang berada di dapur.', re='台所|だいどころ|daidokoro', minc=6,
         model='母 は 台所 に います 。', tr='{母:Ibu} ada di {台所:dapur}.', note='Orang berada di tempat: tempat + に + います (bukan あります). Kegiatan di dapur memakai で: 台所 で 料理 を 作ります.', err='母 は 台所 に あります (orang memakai います, bukan あります).'),
    dict(sf='時計', ar='jam', cls='kata benda', ctx='Katakan bahwa jam ada di atas meja.', re='時計|とけい|tokei', minc=8,
         model='時計 は 机 の 上 に あります 。', tr='{時計:Jam} ada di {上:atas} {机:meja}.', note='Benda mati berada di tempat: tempat + に + あります. Posisi dirangkai dengan の: 机 の 上 に.', err='時計 は 机 の 上 で あります (letak benda memakai に, bukan で).'),
    dict(sf='暖かい', ar='hangat', cls='kata sifat い', ctx='Katakan bahwa hari ini cuacanya hangat.', re='暖かい|あたたかい|atatakai', minc=6,
         model='今日 は 暖かい です ね 。', tr='{今日:Hari ini} {暖かい:hangat}, ya.', note='今日 は + kata sifat + です. ね di akhir meminta persetujuan (“ya?”).', err='今日 は 暖かい です か 。 (か membuat kalimat jadi pertanyaan; untuk pernyataan akhiri です atau です ね).'),
]
ALLOWED = ('日一国人年大十二本中長出三時行見月後前生五間上東四今金九入学高円子外八六下来気小七山話女北午百書先名川千水半男西電校語土木聞食車何南万毎白天母火右読友左休父雨'
           '駅切符道近遠隣角交番乗降曲郵便局銀歩私分次公園魚肉卵朝飲手紙家'
           '写真映画料理歌好上手毎週走泳弾読撮楽買店物財布全部新服靴色袋欲安夜'
           '雪風春夏秋冬暑寒涼暖晴傘降曇帽空部屋台所窓机庭広猫犬計蔵庫冷青熱着夕')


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
    head = ('Tingkat: JLPT N5 (Jepang, Fase 1)\nKelas: Evaluasi Minggu 27 Desember 2026 (Review 18), bagian Kalimat Vocab (tema cuaca dan musim, rumah dan kamar)\n'
            'Latihan: buat SATU kalimat sederhana (N5) dalam bahasa Jepang untuk tiap kata vocab minggu ini (boleh memakai pola grammar minggu ini).\n')
    tail = ('\nTolong koreksi tiap kalimat saya: tunjukkan kesalahan beserta alasannya, tuliskan versi perbaikannya (kana plus romaji), beri skor per kriteria (kata target dipakai dengan tepat, pola dan urutan kata, kosakata N5, tulisan dan tanda baca), '
            'lalu beri 3 catatan prioritas untuk latihan berikutnya.')
    return dict(t='kalimat', title='Buat kalimat dari vocab minggu ini', level='JLPT N5: 5 kalimat, satu kata per soal',
                intro='Tulis SATU kalimat bahasa Jepang yang memakai kata target di tiap soal. Boleh juga memakai pola grammar minggu ini (今日 は 〜 です, 雨 が 降ります, 〜 です から, 〜 より, 〜 に 〜 が あります / います, 〜 の 上 / 下 / 中). Cek mandiri hanya berupa centang per kriteria karena kalimat bebas tidak bisa dinilai benar/salah mutlak; hasil lengkapnya dikoreksi Claude lewat tombol salin di bawah.',
                items=items, allowed=ALLOWED, copy_head=head, copy_tail=tail)


def make_semua():
    """Gabungkan 8 file kata (kata, kalimat contoh, jeda) menjadi satu file 'semua' (listen and repeat penuh)."""
    import tempfile
    files = [OUTD + '/audio/r18-ja-w%02d.mp3' % i for i in range(1, 9)]
    lst = tempfile.mktemp(suffix='.txt')
    sil = OUTD + '/audio/_sil.mp3'
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'lavfi', '-i', 'anullsrc=r=24000:cl=mono', '-t', '1', '-c:a', 'libmp3lame', '-b:a', '48k', sil], check=True)
    with open(lst, 'w') as f:
        for p in files: f.write("file '%s'\nfile '%s'\n" % (p, sil))
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-ac', '1', '-ar', '24000', '-c:a', 'libmp3lame', '-b:a', '48k', OUTD + '/audio/r18-ja-semua.mp3'], check=True)
    os.remove(sil)


# =================== RAKIT
def build():
    L = listening(); R = reading(); V = vocab(); P = pron(); Gm = grammar(); W_ = writing(); K = kalimat()
    tabs = []
    tabs.append(dict(id='ringkasan', label='Ringkasan', blocks=[None, None]))
    tabs.append(dict(id='listening', label='1 · Listening', blocks=[L]))
    tabs.append(dict(id='reading', label='2 · Reading', blocks=R))
    tabs.append(dict(id='vocab', label='3 · Vocab', blocks=V))
    tabs.append(dict(id='lafal', label='4 · Pelafalan', blocks=[P['tabel'], P['p1'], P['p2'], P['chk'], P['mcq']]))
    tabs.append(dict(id='grammar', label='5 · Grammar', blocks=Gm))
    tabs.append(dict(id='writing', label='6 · Writing', blocks=[W_]))
    tabs.append(dict(id='kalimat', label='7 · Kalimat Vocab', blocks=[K]))
    rows = [dict(label='Listening', key='listening-0', tip='putar ulang audio Listening 36 (Selasa) dan Listening 40 (Kamis); catat alasan, tempat, dan harga yang disebut, lalu simpulkan yang tidak diucapkan langsung.'),
            dict(label='Reading', key='reading-1', tip='baca ulang teks pelan-pelan; cari kata cuaca dan letak benda, lalu hubungkan sebab-akibat yang tidak ditulis.'),
            dict(label='Vocab (pilihan ganda)', key='vocab-0', tip='buka lagi kartu Vocab 35 (cuaca dan musim) dan Vocab 39 (rumah dan kamar).'),
            dict(label='Vocab (isian)', key='vocab-1', tip='ulangi kata 暑い, 寒い, 傘, 窓, 猫 beserta bacaannya.'),
            dict(label='Pelafalan', key='lafal-4', tip='dengarkan lagi tabel bunyi dan pasangan bunyi mirip di tab Pelafalan; hitung ketukan kata satu per satu dan bedakan 電気 dan 天気.'),
            dict(label='Grammar (pilihan ganda)', key='grammar-0', tip='baca ulang pola di Grammar+Writing 35 (どう, が 降ります, ですから, より) dan 39 (に あります / います, 上 下 中 後ろ, どこ, と).'),
            dict(label='Grammar (isian)', key='grammar-1', tip='ulangi partikel が, と, kata から, dan pasangan あります / います.')]
    ring_html = ('<h3 lang="id">Evaluasi Minggu: Jepang JLPT N5, minggu keempat</h3>'
                 '<p class="instr" lang="id">Pengulangan materi kelas Jepang pekan ini (Selasa 22 Desember dan Kamis 24 Desember 2026): cuaca dan musim (今日 の 天気 は どう です か, 雨 が 降ります, 〜 です から, 〜 より) serta rumah dan kamar (〜 に 〜 が あります / います, 〜 の 上 / 下 / 中 / 後ろ に, 〜 は どこ に あります か, 〜 と 〜). Tidak ada materi baru; soal di sini baru dan berbeda dari kelas aslinya. Tujuh bagian: Listening, Reading, Vocab, Pelafalan, Grammar, Writing, dan Kalimat Vocab.</p>'
                 '<ul lang="id"><li>Listening: 5 soal baru dari audio Listening 36 dan 40.</li><li>Reading: satu teks pendek, 5 soal.</li><li>Vocab: 10 pilihan ganda dan 5 isian.</li><li>Pelafalan: tabel bunyi beraudio, audio kata, pasangan bunyi, daftar periksa, 6 soal.</li><li>Grammar: 9 pilihan ganda dan 5 isian.</li><li>Writing: 3 sampai 6 kalimat.</li><li>Kalimat Vocab: 5 kalimat dari vocab minggu ini (tanpa skor otomatis; dikoreksi Claude lewat tombol salin).</li></ul>')
    tabs[0]['blocks'] = [dict(t='html', html=ring_html), dict(t='sumry', title='Skor per bagian', instr='Writing, Kalimat Vocab, dan daftar periksa pelafalan tidak punya skor otomatis.', rows=rows)]
    sub = ('Evaluasi pengulangan, Minggu 27 Desember 2026. Jepang JLPT N5: materi Selasa 22 dan Kamis 24 Desember (cuaca dan musim; rumah dan kamar). '
           'Semua tipe soal: Listening, Reading, Vocab, Pelafalan, Grammar, Writing, dan Kalimat Vocab.')
    how = ['Kerjakan tiap tab berurutan. Audio Listening dan Pelafalan dipakai ulang dari kelas Jepang pekan ini. Romaji selalu tampil di bawah teks Jepang; tombol Furigana dan Terjemahan bisa dimatikan untuk menguji diri.',
           'Jawaban salah dibahas lengkap: kenapa pilihanmu salah, jawaban benar, contoh dengan warna per kata, dan tip.',
           'Lihat tab Ringkasan untuk skor per bagian dan bagian yang masih lemah (di bawah 70%). Writing dan Kalimat Vocab dikoreksi lewat Project Claude (tombol salin).']
    footer = ('Sumber/acuan: materi kelas Jepang pekan ini di repo ini (Listening 36 dan 40; Vocab 35 dan 39; Grammar+Writing 35 dan 39); batas kosakata dan kanji N5 mengikuti daftar Tanos (Jonathan Waller, tanos.co.uk, CC BY, lewat Bluskyo/JLPT_Vocabulary); '
              'kata di luar daftar (曇り kumori, 帽子 boushi, コート kooto, 犬 inu, 電気 denki, 冷蔵庫 reizouko) ditandai tambahan di kelas asalnya. Daftar JLPT: Jonathan Waller, tanos.co.uk (CC BY). Audio Pelafalan (tabel bunyi, kata, pasangan bunyi): VOICEVOX:春日部つむぎ, dipakai ulang dari Vocab 35 dan 39. '
              'Audio Listening dipakai ulang dari kelas asalnya: Kokoro TTS, suara bawaan jf_alpha / jm_kumo (lewat misaki), dicek dengan ASR SenseVoice. Halaman dibuat dengan bantuan Claude.')
    ro = R13.ro_dict(); ro.update({'春日部つむぎ': ['', 'Kasukabe Tsumugi'], '春日部': ['かすかべ', 'Kasukabe'], 'つむぎ': ['', 'Tsumugi']})
    data = {'tabs': tabs, 'ro': ro}
    shell = ROOT + '/vocab-9/2026-12/vocab-9_kamis_3_12_2026.html'
    os.makedirs(OUTD + '/audio', exist_ok=True)
    shell_data_page(shell, OUT, 'Review 18 · Jepang JLPT N5 · Evaluasi Minggu 27 Des 2026', 'Review 18: Jepang JLPT N5 · Evaluasi Minggu 27 Desember 2026', sub, how, footer, data)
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
