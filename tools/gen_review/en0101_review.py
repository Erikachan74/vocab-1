#!/usr/bin/env python3
"""Generator Evaluasi Fase 1 Jumat 1 Jan 2027: Inggris B2 (review-20).

Basis halaman: shell data grammar-writing-41 (punya blok writing dan sent5) + tools/gen_review/shell_patch.py (blok 'sumry').
Isi: dari seluruh kelas Inggris B2 Fase 1 (Listening 8-48, Vocab 7-47, Grammar+Writing 7-47; 2-30 Des 2026). Soal semuanya BARU; audio salinan dari kelas asal.
Pakai: python3 tools/gen_review/en0101_review.py
"""
import os, re, json, html, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from en0101_lib import *
from shell_patch import patch
import en0101_a as A
import en0101_b as B
import en0101_c as C
import en0101_email as E

SHELL = CLASSES['G41']


def ringkasan(counts):
    how = ('<h3 lang="id">Evaluasi Fase 1: Inggris B2</h3>'
           '<p class="instr" lang="id">Penutup Fase 1 (30 November sampai 31 Desember 2026). Catatan level: awalnya rencana Inggris naik bertahap dari A1 ke B2, tetapi sejak 30 November 2026 semua materi Inggris minimal B2, jadi evaluasi ini mencakup kelas B2 pada 2 sampai 30 Desember '
           '(kerja hibrida dan burnout, misinformasi, konsumsi berkelanjutan, overtourism, AI, uang dan biaya hidup, perumahan, perubahan iklim, pendidikan, kesehatan masyarakat, privasi digital, dan sistem pangan) dengan pola grammar B2 dari conditional lanjut sampai bahasa data. '
           'Semua tipe soal ada: Listening, Reading, Vocab, Pelafalan, Grammar, dan Writing (termasuk email dan 5 kalimat dari vocab). Soalnya baru, bukan soal kelas yang diulang.</p>'
           '<ul lang="id"><li>Listening: %d soal dari 8 audio kelas Inggris Fase 1 (dialog, cerita, dan klip; audio dipakai ulang).</li><li>Reading: %d soal dari teks %d kata.</li><li>Vocab: %d pilihan ganda + %d isian.</li>'
           '<li>Pelafalan: %d soal, audio (empat tabel bunyi dan tekanan, kata, pasangan), dan daftar periksa mandiri (bukan penilaian suara).</li><li>Grammar: %d pilihan ganda + %d key word transformation dan open cloze.</li>'
           '<li>Writing: 1 esai 150 sampai 200 kata dan 5 kalimat dari vocab. Tab Email: %d soal pilihan ganda dan dua email (B1-B2 dan C1-C2). Tugas menulis dikoreksi lewat Project Claude (tombol salin) dan tidak dihitung dalam skor.</li></ul>'
           % (counts['lis'], counts['read'], counts['wc'], counts['voc'], counts['vocf'], counts['laf'], counts['gram'], counts['gramf'], counts['email']))
    sm = {'t': 'sumry', 'title': 'Skor per bagian', 'instr': 'Terisi otomatis saat kamu menjawab. Bagian di bawah 70% muncul di “Yang masih lemah”.', 'rows': [
        dict(label='Listening', key='listening-1', tip='putar ulang audio per soal, lalu baca transkrip dan pembahasan “kenapa salah”; latih membedakan fakta yang disebut langsung dan yang hanya tersirat (kalimat penutup, nada, syarat).'),
        dict(label='Reading', key='reading-1', tip='ulangi dengan menandai kalimat bukti di teks; untuk Not Given, tanya: apakah teks membahasnya sama sekali?'),
        dict(label='Vocab pilihan ganda', key='vocab-0', tip='ulangi kartu Vocab 7 sampai 47, fokus pada kolokasi dan idiom (data breach, face eviction, burn the candle at both ends, a double-edged sword).'),
        dict(label='Vocab isian', key='vocab-1', tip='tulis ulang kata yang salah dalam kalimat sendiri; perhatikan ejaan dan bentuk kata (word formation).'),
        dict(label='Pelafalan', key='lafal-3', tip='dengar ulang empat tabel bunyi dan tekanan, tirukan keras-keras, lalu centang daftar periksa.'),
        dict(label='Grammar pilihan ganda', key='gram-0', tip='baca ulang pola Grammar+Writing 7 (conditional lanjut), 11 dan 21 (passive reporting), 13 (inversion dan cleft), 17 (participle clauses), 23 (modal perfects dan future perfect), 27 (gerund, infinitive, causative), 31 (wishes dan relative clauses), 41 (the + adjektiva), dan 43 (subjunctive).'),
        dict(label='Grammar key word transformation dan open cloze', key='gram-1', tip='latih transformasi: tulis dulu pola kalimat aslinya, lalu cocokkan kata kunci.'),
        dict(label='Email (register dan frasa)', key='email-1', tip='baca ulang tangga register B1 sampai C2 dan tabel frasa; hindari kontraksi dan nada menuntut di email akademik.')]}
    return {'id': 'ring', 'label': '0 · Ringkasan', 'blocks': [{'t': 'html', 'html': how}, sm]}


def jdump(o):
    return json.dumps(o, ensure_ascii=False).replace('</', '<\\/')


BONUS_OLD = re.compile(r"\{l:'Bonus: memakai pola hari ini[^\n]*?bonus:true\}")
BONUS_NEW = ("{l:'Bonus: memakai pola Fase 1 (conditional campuran, passive reporting, inversion, cleft, participle clause, modal perfect, wishes, atau the + adjektiva)',f:function(t){return /\\bif\\b[^.!?]*\\b(would|could|might)\\b|\\b(is|are|was|were)\\s+(said|believed|thought|expected|reported|known|considered)\\s+to\\b|\\bnot only\\s+(do|does|did)\\b|\\bhardly had\\b|\\bno sooner\\b|\\bhaving\\s+\\w+|\\bwhat\\s+\\w+(\\s+\\w+){0,3}\\s+(is|was)\\b|\\b(must|can[’\\']t|should|shouldn[’\\']t)\\s+have\\s+\\w+|\\bwish(ed)?\\b|\\bthe (elderly|poor|sick|young|old|rich|unemployed|homeless|vulnerable|uninsured)\\b|\\bwhose\\b/i.test(t)},bonus:true}")


def build():
    lis = A.listening()
    rd, wc = A.reading()
    voc = B.vocab()
    laf = B.lafal()
    gra = C.grammar()
    wr, mwc = C.writing()
    em, e1, e2 = E.email()
    counts = dict(lis=len(lis['blocks'][1]['qs']), read=len(rd['blocks'][1]['qs']), wc=wc, voc=len(voc['blocks'][0]['qs']), vocf=len(voc['blocks'][1]['qs']),
                  laf=len(laf['blocks'][3]['qs']), gram=len(gra['blocks'][0]['qs']), gramf=len(gra['blocks'][1]['qs']), email=len(em['blocks'][1]['qs']))
    tabs = [ringkasan(counts), lis, rd, voc, laf, gra, wr, em]
    data = {'tabs': tabs}
    s = open(SHELL, encoding='utf-8').read()
    s = patch(s)
    assert BONUS_OLD.search(s), 'bonus sent5 tidak ditemukan'
    s = BONUS_OLD.sub(lambda m: BONUS_NEW, s, 1)
    title = 'Review 20 · Inggris B2 · Evaluasi Fase 1 (Jumat 1 Jan 2027)'
    s = re.sub(r'<title>.*?</title>', '<title>%s</title>' % html.escape(title), s, 1, flags=re.S)
    m = re.search(r'<div class="tools">.*?</div>', s, re.S)
    tools = m.group(0)
    sub = ('Jumat, 1 Januari 2027. Evaluasi penutup Fase 1 (30 November sampai 31 Desember 2026) untuk Inggris B2: pengulangan seluruh kelas Inggris B2 Desember (Listening, Vocab, dan Grammar+Writing dari minggu pertama sampai kelima). '
           'Lengkap dengan Listening, Reading, Vocab, Pelafalan, Grammar, Writing, dan Email.')
    how = ['Mulai dari tab Ringkasan, lalu kerjakan tab 1 sampai 5 sesuai urutan. Skor per bagian dan total terisi otomatis. Kerjakan maksimal 2 bahasa per hari.',
           'Jawaban salah dibahas lengkap: kenapa pilihanmu salah, jawaban benar, dan tip. Tombol Ulangi ada di tiap bagian.',
           'Tab 6 Writing (esai dan 5 kalimat vocab) dan tab 7 Email dikoreksi lewat Project khusus di aplikasi Claude (tombol salin); halaman ini hanya cek mandiri.']
    head = ('<main class="wrap">\n  <div style="display:flex;flex-direction:column;gap:10px">\n    <h1>Review 20: Inggris B2 · Evaluasi Fase 1</h1>\n    <p class="sub" lang="id">%s</p>\n    <ol class="how" lang="id">%s</ol>\n    %s\n  </div>\n  '
            % (sub, ''.join('<li>%s</li>' % x for x in how), tools))
    a = s.index('<main class="wrap">')
    b = s.index('<nav class="tabs"')
    s = s[:a] + head + s[b:]
    footer = ('Sumber/acuan: CEFR B2 sampai C1 (Cambridge English Profile; pola soal setara Cambridge B2 First: multiple choice, True/False/Not Given, key word transformation, open cloze, open writing; semua soal orisinal). '
              'Isi diadaptasi dari kelas Inggris B2 2 sampai 30 Desember 2026 (Listening 8, 12, 18, 24, 32, 42, 44, 48; Vocab 7 sampai 47; Grammar+Writing 7 sampai 47); teks Reading dibuat baru dan kota serta tokoh di dalamnya fiktif untuk latihan. '
              'Audio: Kokoro TTS, suara bawaan af_heart (narator dan penutur wanita) dan am_adam (penutur pria); audio dipakai ulang dari kelas asal. Kelas dibuat dengan bantuan Claude.')
    s = re.sub(r'<footer class="ft".*?</footer>', lambda _: '<footer class="ft" lang="id">%s</footer>' % footer, s, 1, flags=re.S)
    s = re.sub(r'<script type="application/json" id="data">.*?</script>', lambda _: '<script type="application/json" id="data">%s</script>' % jdump(data), s, 1, flags=re.S)
    os.makedirs(OUTDIR, exist_ok=True)
    open(OUT, 'w', encoding='utf-8').write(s)
    print('ok', OUT, counts, 'model essay words', mwc, 'model email words', e1, e2, 'audio disalin', len(COPIED))


if __name__ == '__main__':
    build()
