"""Evaluasi Fase 1: Mandarin HSK 1 (review-19), Jumat 1 Jan 2027. Halaman data-shell (template = review-17) yang soalnya dirakit dari SELURUH Fase 1:
minggu 1-4 = soal dari evaluasi mingguan (review 3,5,7,9,11,13,15,17), minggu 5 (28-31 Des) = soal dari kelas Vocab 42/44/46/48 + Grammar+Writing 42/44/46/48 + Listening 49 (baru).
Jalankan: python3 zh0101_review.py  -> review-19/2027-01/review-19_jumat_1_01_2027.html + audio/ (salinan mp3 kelas asal)."""
import sys, os, re, json, glob, random, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zh0101_pool as P
import zh0101_w5 as W5
from zh0101_lib import ROOT, H1
import zhlib

RNG = random.Random(20270101)
OUTD = ROOT + '/review-19/2027-01'
OUT = OUTD + '/review-19_jumat_1_01_2027.html'
TEMPLATE = ROOT + '/review-17/2026-12/review-17_minggu_27_12_2026.html'

# ---------- sumber minggu 5 (kelas)
W5V = {n: P.load_page(glob.glob('%s/vocab-%d/2026-12/vocab-%d_*.html' % (ROOT, n, n))[0]) for n in (42, 44, 46, 48)}
W5G = {n: P.load_page(glob.glob('%s/grammar-writing-%d/2026-12/grammar-writing-%d_*.html' % (ROOT, n, n))[0]) for n in (42, 44, 46, 48)}


def blk(D, tid):
    return [t for t in D['tabs'] if t['id'] == tid][0]['blocks']


def plain(s): return re.sub(r'<[^>]+>', '', s)


def pick(pool, n, used=None):
    """ambil n item acak (tanpa duplikat teks soal)."""
    pool = list(pool); RNG.shuffle(pool)
    out = []; seen = set(used or ())
    for x in pool:
        key = plain(x['q'])[:80]
        if key in seen: continue
        seen.add(key); out.append(x)
        if len(out) == n: break
    return out


def pool_review(tid, kind, week):
    out = []
    for n in P.WEEKS[week]:
        for b in P.tab(n, tid):
            if b.get('t') == kind: out += [dict(q, _src='review-%d' % n) for q in b['qs']]
    return out


def pool_w5_mcq(kind, which):
    """which = 'v' (vocab pilihan/isian) atau 'g' (grammar latihan)."""
    out = []
    src = W5V if which == 'v' else W5G
    tid = 'pilihan' if which == 'v' and kind == 'mcq' else 'isian' if which == 'v' else 'latihan'
    for n, D in src.items():
        for b in blk(D, tid):
            if b.get('t') == kind: out += [dict(q, _src=('vocab-%d' if which == 'v' else 'grammar-writing-%d') % n) for q in b['qs']]
    return out


AUDIO_RE = re.compile(r'audio/([A-Za-z0-9_\-\.]+\.mp3)')
COPY = []   # (path sumber absolut, nama tujuan)


def resolve_audio(name):
    """cari file mp3 asal untuk nama (r<N>-..., v<N>-..., l<N>-...) di repo."""
    m = re.match(r'(r|v|l)(\d+)-', name)
    kind = {'r': 'review', 'v': 'vocab', 'l': 'listening'}[m.group(1)]
    for d in glob.glob('%s/%s-%s/*/audio/%s' % (ROOT, kind, m.group(2), name)):
        return d
    return None


def harvest(o):
    """kumpulkan semua nama audio yang dirujuk objek (rekursif)."""
    s = json.dumps(o, ensure_ascii=False)
    for name in set(AUDIO_RE.findall(s)):
        if not name.startswith('r19-'): COPY.append(name)


def strip_meta(qs):
    for q in qs: q.pop('_src', None)
    return qs


# =========================== LISTENING
def listening():
    qs = []
    for w, n in ((1, 2), (2, 2), (3, 1), (4, 1)):
        qs += pick(pool_review('listening', 'mcq', w), n)
    qs = strip_meta(qs)
    qs += W5.listening_w5()
    harvest(qs)
    for src, dst in W5.COPY: COPY_ABS.append((ROOT + '/' + src, dst))
    return dict(t='mcq', title='Listening: %d soal dari audio kelas Fase 1 (minggu 1 sampai 5)' % len(qs),
                instr='Putar audio di tiap soal (cerita atau dialog dari kelas aslinya; pertanyaan kelas aslinya ikut dibacakan, tetapi kerjakan soal yang tertulis di sini). Pembahasan muncul setelah menjawab. Transkrip lengkap ada di kelas aslinya (tautan di bawah audio). Urutan: minggu 1 sampai 5 (30 Nov sampai 31 Des).', qs=qs)


COPY_ABS = []


# =========================== READING
def reading():
    out = []
    for n in (5, 17):
        b = P.tab(n, 'reading')
        out += [b[0], b[1]]
    for b in out:
        if b.get('t') == 'mcq': b['title'] = b['title']
    # judul bagian
    out[1] = dict(out[1], title='Reading 1 (dari evaluasi minggu 1): 5 soal')
    out[3] = dict(out[3], title='Reading 2 (dari evaluasi minggu 4): 5 soal')
    harvest(out)
    return out


# =========================== VOCAB
def vocab():
    qs = []
    for w, n in ((1, 3), (2, 3), (3, 3), (4, 3)): qs += pick(pool_review('vocab', 'mcq', w), n)
    qs += pick(pool_w5_mcq('mcq', 'v'), 4)
    fills = []
    for w, n in ((1, 2), (2, 2), (3, 1), (4, 1)): fills += pick(pool_review('vocab', 'fill', w), n)
    fills += pick(pool_w5_mcq('fill', 'v'), 2)
    qs, fills = strip_meta(qs), strip_meta(fills)
    mcq = dict(t='mcq', title='Pilihan ganda: kosakata dari seluruh Fase 1 (%d soal)' % len(qs), instr='Kata dari tema minggu 1 sampai 5 (salam dan perkenalan, angka, keluarga, makanan, waktu, tempat, belanja, cuaca, pekerjaan, olahraga, teknologi, film, Tahun Baru). Opsi sudah diacak.', qs=qs)
    fill = dict(t='fill', title='Isian: kosakata Fase 1 (%d soal)' % len(fills), instr='Ketik hanzi atau pinyin tanpa nada, lalu Periksa.', qs=fills)
    harvest([mcq, fill])
    return [mcq, fill]


# =========================== GRAMMAR
def grammar():
    qs = []
    for w, n in ((1, 3), (2, 3), (3, 3), (4, 3)): qs += pick(pool_review('grammar', 'mcq', w), n)
    qs += pick(pool_w5_mcq('mcq', 'g'), 3)
    fills = []
    for w, n in ((1, 2), (2, 1), (3, 1), (4, 2)): fills += pick(pool_review('grammar', 'fill', w), n)
    fills += pick(pool_w5_mcq('fill', 'g'), 2)
    qs, fills = strip_meta(qs), strip_meta(fills)
    mcq = dict(t='mcq', title='Pilihan ganda: pola grammar dari seluruh Fase 1 (%d soal)' % len(qs), instr='Pola dari minggu 1 sampai 5 (urutan kata, 是/有/在, 吗/呢/吧, 了, 不/没, 会/能/想, penggolong, 几/多少, perbandingan, 再/还, tanggal dan waktu). Opsi sudah diacak.', qs=qs)
    fill = dict(t='fill', title='Isian: grammar Fase 1 (%d soal)' % len(fills), instr='Ketik hanzi atau pinyin tanpa nada, lalu Periksa.', qs=fills)
    harvest([mcq, fill])
    return [mcq, fill]


# =========================== PELAFALAN
ROW_RE = re.compile(r'<tr>(?:(?!</tr>).)*</tr>', re.S)


def rows_of(html_s):
    return [r for r in ROW_RE.findall(html_s) if '<th>' not in r]


def lafal():
    tabs = {}   # minggu -> daftar blok lafal
    for w, ns in P.WEEKS.items():
        tabs[w] = [P.tab(n, 'lafal') for n in ns]
    # minggu 5: dari kelas
    w5 = [blk(W5V[n], 'lafal') for n in (44, 46, 48)]
    # --- tabel
    rows = []
    for w in (1, 2, 3, 4):
        pool = []
        for bl in tabs[w]:
            pool += rows_of(bl[0]['html'])
        RNG.shuffle(pool)
        seen_feat = {re.sub('<[^>]+>', '', r.split('</td>')[0])[:30] for r in rows}
        got = 0
        for r in pool:
            feat = re.sub('<[^>]+>', '', r.split('</td>')[0])[:30]
            if feat in seen_feat: continue
            seen_feat.add(feat); rows.append(r); got += 1
            if got == 2: break
    pool = []
    for bl in w5: pool += rows_of(bl[0]['html'])
    RNG.shuffle(pool)
    seen_feat = {re.sub('<[^>]+>', '', r.split('</td>')[0])[:30] for r in rows}
    got = 0
    for r in pool:
        feat = re.sub('<[^>]+>', '', r.split('</td>')[0])[:30]
        if feat in seen_feat: continue
        seen_feat.add(feat); rows.append(r); got += 1
        if got == 2: break
    tabel = ('<h3 lang="id">Nada dan bunyi yang perlu dijaga (dari seluruh Fase 1)</h3><p class="instr" lang="id">Tiap baris punya audio contoh cara ngomongnya: dengarkan, lalu tirukan saat jeda.</p>'
             '<div class="tw"><table><thead><tr><th>Fitur</th><th>Contoh dari kelas Fase 1</th><th>Catatan</th></tr></thead><tbody>' + ''.join(rows) + '</tbody></table></div>'
             '<p class="instr" lang="id">Baris tabel diambil dari kelas Vocab minggu 1 sampai 5. Pasangan yang mudah tertukar: 事 (shì) dan 是 (shì, sama bunyinya!), 今年 (jīn nián) dan 今天 (jīn tiān), 钱 (qián) dan 前 (qián), 鱼 (yú) dan 雨 (yǔ), 就 (jiù) dan 九 (jiǔ). Latihan ada di bawah.</p>')
    # --- kartu kata
    items = []
    for w in (1, 2, 3, 4):
        pool = []
        for bl in tabs[w]:
            for b in bl:
                if b.get('t') == 'pron' and 'Pasangan' not in (b.get('title') or '') and b.get('items') and not b.get('check') and any('rd' in i for i in b['items']):
                    pool += [i for i in b['items'] if i.get('rd') and 'Semua' not in i['w']]
        RNG.shuffle(pool)
        seen = {json.dumps(i['rd'], ensure_ascii=False) for i in items}
        got = 0
        for i in pool:
            k = json.dumps(i['rd'], ensure_ascii=False)
            if k in seen: continue
            seen.add(k); items.append(i); got += 1
            if got == 3: break
    pool = []
    for bl in w5:
        for b in bl:
            if b.get('t') == 'pron' and 'Pasangan' not in (b.get('title') or '') and b.get('items') and any('rd' in i for i in b['items']):
                pool += [i for i in b['items'] if i.get('rd') and 'Semua' not in i['w']]
    RNG.shuffle(pool)
    seen = {json.dumps(i['rd'], ensure_ascii=False) for i in items}
    got = 0
    for i in pool:
        k = json.dumps(i['rd'], ensure_ascii=False)
        if k in seen: continue
        seen.add(k); items.append(i); got += 1
        if got == 3: break
    p1 = dict(t='pron', title='Dengar lalu tirukan: %d kata dari seluruh Fase 1' % len(items), instr='Putar, tirukan keras-keras, dan bandingkan dengan pinyin di bawah tiap kata. Audio sama dengan kelas aslinya (kata, jeda, kalimat contoh, jeda, kata lagi).', items=items)
    # --- pasangan
    pairs = []
    for w in (1, 2, 3, 4):
        pool = []
        for bl in tabs[w]:
            for b in bl:
                if b.get('t') == 'pron' and 'Pasangan' in (b.get('title') or ''): pool += [i for i in b['items'] if i.get('rd')]
        RNG.shuffle(pool)
        seen = {json.dumps(i['rd'], ensure_ascii=False) for i in pairs}
        got = 0
        for i in pool:
            k = json.dumps(i['rd'], ensure_ascii=False)
            if k in seen: continue
            seen.add(k); pairs.append(i); got += 1
            if got == 1: break
    pool = []
    for bl in w5:
        for b in bl:
            if b.get('t') == 'pron' and 'Pasangan' in (b.get('title') or ''): pool += [i for i in b['items'] if i.get('rd')]
    RNG.shuffle(pool)
    seen = {json.dumps(i['rd'], ensure_ascii=False) for i in pairs}
    for i in pool:
        k = json.dumps(i['rd'], ensure_ascii=False)
        if k in seen: continue
        seen.add(k); pairs.append(i)
        if len(pairs) >= 6: break
    # tambah dari minggu 1-4 bila masih < 6
    allp = []
    for w in (1, 2, 3, 4):
        for bl in tabs[w]:
            for b in bl:
                if b.get('t') == 'pron' and 'Pasangan' in (b.get('title') or ''): allp += [i for i in b['items'] if i.get('rd')]
    RNG.shuffle(allp)
    for i in allp:
        if len(pairs) >= 6: break
        k = json.dumps(i['rd'], ensure_ascii=False)
        if any(k == json.dumps(x['rd'], ensure_ascii=False) for x in pairs): continue
        pairs.append(i)
    chk_items = [
        'Aku mengucapkan 不客气 sebagai bú kè qi (不 jadi nada 2 sebelum nada 4) dan 不想 tetap bù xiǎng (nada 3 sesudahnya).',
        'Aku mengucapkan 一年 sebagai yì nián, 一个 sebagai yí gè, dan 一起 sebagai yì qǐ (一 berubah menurut nada sesudahnya).',
        'Aku mengucapkan 你好 sebagai ní hǎo, 很好 sebagai hén hǎo, dan 水果 sebagai shuí guǒ (dua nada 3 berurutan: yang pertama naik).',
        'Aku membedakan 今年 jīn nián dari 今天 jīn tiān, juga 钱 qián (berhembus) dan 前 qián (sama bunyinya, beda konteks).',
        'Aku membedakan z-, c-, s- (lidah rata) dari zh-, ch-, sh- (lidah menggulung) pada kata seperti 做 zuò lawan 中国 zhōng guó.',
        'Aku menirukan satu kalimat contoh dari audio kelas (mis. 我们坐地铁去机场) dengan nada yang sama dengan audio.']
    chk = dict(t='pron', title='Daftar periksa pelafalan (dicentang sendiri)', instr='', items=[], check=chk_items)
    # --- soal pilihan ganda (tiap minggu 2)
    qs = []
    for w in (1, 2, 3, 4):
        pool = []
        for n in P.WEEKS[w]:
            for b in P.tab(n, 'lafal'):
                if b.get('t') == 'mcq': pool += [dict(q, _src=n) for q in b['qs']]
        qs += pick(pool, 2, used={plain(x['q'])[:80] for x in qs})
    pool = []
    for bl in w5:
        for b in bl:
            if b.get('t') == 'mcq': pool += b['qs']
    qs += pick(pool, 2)
    qs = strip_meta(qs)
    mcq = dict(t='mcq', title='Pilihan ganda: pelafalan (%d soal)' % len(qs), instr='Pembahasan muncul setelah menjawab.', qs=qs)
    blocks = [dict(t='html', html=tabel), p1, dict(t='pron', title='Pasangan bunyi mirip', instr='Dengarkan perbedaan tipis di tiap pasangan, lalu ulangi pelan-pelan.', items=pairs), chk, mcq]
    harvest(blocks)
    return blocks, len(items), len(pairs), len(rows), len(qs)


# =========================== RAKIT
def build():
    L = listening(); R = reading(); V = vocab(); Gm = grammar()
    LB, nitems, npairs, nrows, npq = lafal()
    W_ = W5.writing()
    # kata yang diperbolehkan di Kalimat Vocab: semua hanzi kata HSK1 + hanzi dari kartu kata Pelafalan & kelas
    chars = set(''.join(H1))
    for D in list(P.DATA.values()) + list(W5V.values()):
        for t in D['tabs']:
            for b in t['blocks']:
                for it in b.get('items', []) if b.get('t') == 'pron' else []:
                    for r in it.get('rd', []): chars |= set(r[0])
    allowed = ''.join(sorted(chars))
    K = W5.kalimat(allowed)
    nl = len(L['qs']); nr = len(R[1]['qs']) + len(R[3]['qs']); nv, nf = len(V[0]['qs']), len(V[1]['qs']); ng, ngf = len(Gm[0]['qs']), len(Gm[1]['qs'])
    tabs = [dict(id='ringkasan', label='Ringkasan', blocks=[None, None]),
            dict(id='listening', label='1 · Listening', blocks=[L]),
            dict(id='reading', label='2 · Reading', blocks=R),
            dict(id='vocab', label='3 · Vocab', blocks=V),
            dict(id='lafal', label='4 · Pelafalan', blocks=LB),
            dict(id='grammar', label='5 · Grammar', blocks=Gm),
            dict(id='writing', label='6 · Writing', blocks=[W_]),
            dict(id='kalimat', label='7 · Kalimat Vocab', blocks=[K])]
    rows = [dict(label='Listening', key='listening-0', tip='putar ulang audio kelas Listening Mandarin (tiap minggu); catat angka, jam, dan siapa yang bicara.'),
            dict(label='Reading 1 (minggu 1)', key='reading-1', tip='baca ulang teks pelan-pelan; bedakan yang tertulis dan yang harus disimpulkan.'),
            dict(label='Reading 2 (minggu 4)', key='reading-3', tip='baca ulang teks pelan-pelan; hitung dan simpulkan dari isi teks.'),
            dict(label='Vocab (pilihan ganda)', key='vocab-0', tip='buka lagi kartu kelas Vocab (salam, angka, keluarga, makanan, waktu, tempat, belanja, cuaca, pekerjaan, olahraga, teknologi, film, Tahun Baru).'),
            dict(label='Vocab (isian)', key='vocab-1', tip='ulangi hanzi yang salah: tulis ulang sambil menyebut pinyin dan nadanya.'),
            dict(label='Pelafalan', key='lafal-4', tip='dengarkan lagi tabel bunyi dan nada di tab Pelafalan (perubahan nada 不 dan 一, dua nada 3 berurutan, z- lawan zh-, q-, -n lawan -ng).'),
            dict(label='Grammar (pilihan ganda)', key='grammar-0', tip='baca ulang pola di Grammar+Writing (urutan kata, 了, 会/能/想, penggolong, 再/还, tanggal).'),
            dict(label='Grammar (isian)', key='grammar-1', tip='ulangi partikel dan penggolong yang salah; buat satu kalimat baru tiap pola.')]
    ring_html = ('<h3 lang="id">Evaluasi Fase 1: Mandarin HSK 1 (30 November sampai 31 Desember 2026)</h3>'
                 '<p class="instr" lang="id">Penutup Fase 1: pengulangan SELURUH materi Mandarin HSK 1 selama lima pekan, dari pelafalan dan salam sampai Tahun Baru. Soal dirakit dari semua pekan secara seimbang (minggu 1 sampai 5), bukan hanya pekan terakhir. Tidak ada materi baru. Soal-soalnya adalah soal-soal pilihan dari evaluasi mingguan dan kelas Fase 1, ditambah soal baru untuk pekan 28 sampai 31 Desember. Tujuh bagian: Listening, Reading, Vocab, Pelafalan, Grammar, Writing, dan Kalimat Vocab.</p>'
                 '<ul lang="id"><li>Listening: %d soal dari audio kelas (minggu 1 sampai 5).</li><li>Reading: dua teks pendek, %d soal.</li><li>Vocab: %d pilihan ganda dan %d isian.</li><li>Pelafalan: %d baris tabel bunyi dan nada beraudio, %d kartu kata, %d pasangan bunyi mirip, daftar periksa, %d soal.</li>'
                 '<li>Grammar: %d pilihan ganda dan %d isian.</li><li>Writing: 3 sampai 6 kalimat, dan 5 soal Kalimat Vocab (tanpa skor otomatis; dikoreksi Claude lewat tombol salin).</li></ul>'
                 % (nl, nr, nv, nf, nrows, nitems, npairs, npq, ng, ngf))
    tabs[0]['blocks'] = [dict(t='html', html=ring_html), dict(t='sumry', title='Skor per bagian', instr='Writing, Kalimat Vocab, dan daftar periksa pelafalan tidak punya skor otomatis.', rows=rows)]
    sub = ('Evaluasi Fase 1, Jumat 1 Januari 2027. Mandarin HSK 1: seluruh materi 30 November sampai 31 Desember 2026 (Listening, Vocab, Pelafalan, Grammar+Writing). '
           'Semua tipe soal: Listening, Reading, Vocab, Pelafalan, Grammar, Writing, dan Kalimat Vocab.')
    how = ['Kerjakan tiap tab berurutan. Audio Listening dan Pelafalan dipakai ulang dari kelas Fase 1.',
           'Jawaban salah dibahas lengkap: kenapa pilihanmu salah, jawaban benar, contoh dengan warna per kata, dan tip. Tombol Pinyin dan Terjemahan bisa dimatikan untuk menguji diri.',
           'Lihat tab Ringkasan untuk skor per bagian dan bagian yang masih lemah (di bawah 70%). Writing dan Kalimat Vocab dikoreksi lewat Project Claude (tombol salin). Setelah selesai, kembali ke chat untuk memutuskan lanjut ke tahap berikutnya atau mengulang Fase 1.']
    footer = ('Sumber/acuan: seluruh materi kelas Mandarin HSK 1 Fase 1 di repo ini (Listening, Vocab, Grammar+Writing 30 November sampai 31 Desember 2026, dan evaluasi mingguan Review 3 sampai 17); level kata mengikuti silabus HSK 3.0 (2025), acuan daftar krmanik/HSK-3.0. '
              'Audio: Kokoro TTS v1.1-zh (suara bawaan Mandarin), dipakai ulang dari kelas asalnya. Halaman dibuat dengan bantuan Claude.')
    data = {'tabs': tabs}
    # bersihkan rujukan 'minggu ini'/'hari Senin.' dari soal lama
    js = zhlib.jdump(data)
    js = js.replace('dari kelas minggu ini', 'dari kelas Fase 1').replace('belum diajarkan minggu ini', 'belum diajarkan di Fase 1')
    js = re.sub(r'"n": "(Senin|Selasa|Rabu|Kamis|Jumat|Sabtu)\. ', '"n": "', js)
    data_js = js
    s = open(TEMPLATE, encoding='utf-8').read()
    esc = lambda x: x.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
    s = re.sub(r'<title>.*?</title>', '<title>Review 19 · Mandarin HSK 1 · Evaluasi Fase 1 (Jumat 1 Jan 2027)</title>', s, 1, flags=re.S)
    s = re.sub(r'<h1>.*?</h1>', '<h1>Review 19: Mandarin HSK 1 · Evaluasi Fase 1 (Jumat 1 Januari 2027)</h1>', s, 1, flags=re.S)
    s = re.sub(r'<p class="sub" lang="id">.*?</p>', lambda m: '<p class="sub" lang="id">%s</p>' % sub, s, 1, flags=re.S)
    s = re.sub(r'<ol class="how" lang="id">.*?</ol>', lambda m: '<ol class="how" lang="id">%s</ol>' % ''.join('<li>%s</li>' % x for x in how), s, 1, flags=re.S)
    s = re.sub(r'<footer class="ft" lang="id">.*?</footer>', lambda m: '<footer class="ft" lang="id">%s</footer>' % footer, s, 1, flags=re.S)
    s = re.sub(r'<script type="application/json" id="data">.*?</script>', lambda m: '<script type="application/json" id="data">%s</script>' % data_js, s, 1, flags=re.S)
    os.makedirs(OUTD + '/audio', exist_ok=True)
    open(OUT, 'w', encoding='utf-8').write(s)
    # salin audio
    missing = []
    for name in dict.fromkeys(COPY):
        src = resolve_audio(name)
        if not src: missing.append(name); continue
        shutil.copyfile(src, OUTD + '/audio/' + name)
    for src, dst in COPY_ABS:
        shutil.copyfile(src, OUTD + '/audio/' + dst)
    print('ok', OUT, 'audio:', len(set(COPY)) + len(COPY_ABS), 'missing:', missing)
    print(dict(listening=nl, reading=nr, vocab=(nv, nf), grammar=(ng, ngf), lafal=dict(rows=nrows, items=nitems, pairs=npairs, mcq=npq)))
    return data


if __name__ == '__main__':
    build()
