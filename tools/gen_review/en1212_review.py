#!/usr/bin/env python3
"""Generator Evaluasi Sabtu 12 Des 2026: Inggris B2 (review-8).

Basis halaman: shell data grammar-writing-21 (punya blok writing dan sent5) + tools/gen_review/shell_patch.py (blok 'sumry').
Isi: dari pekan 7-11 Des 2026 (Listening 14, 18, 22; Vocab 13, 17, 21; Grammar+Writing 13, 17, 21). Soal semuanya BARU; audio salinan dari kelas asal.
Pakai: python3 tools/gen_review/en1212_review.py
"""
import os, re, json, html, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from en1212_lib import *
from shell_patch import patch
import en1212_a as A
import en1212_b as B
import en1212_c as C

SHELL = CLASSES['G21']


def ringkasan(counts):
    how = ('<h3 lang="id">Ringkasan evaluasi Inggris B2</h3>'
           '<p class="instr" lang="id">Pengulangan materi pekan 7 sampai 11 Desember: Senin (konsumsi berkelanjutan dan greenwashing; inversion dan cleft sentences), Rabu (overtourism dan perjalanan bertanggung jawab; participle clauses, reduced relative clauses, causative), '
           'dan Jumat (AI dalam kehidupan sehari-hari; passive reporting, mixed conditionals). Semua tipe soal ada: Listening, Reading, Vocab, Pelafalan, Grammar, dan Writing (termasuk email dan 5 kalimat dari vocab). Soalnya baru, bukan soal kelas yang diulang.</p>'
           '<ul lang="id"><li>Listening: %d soal dari audio kelas Senin, Rabu, dan Jumat (cerita, dialog singkat, klip pendek; audio dipakai ulang).</li><li>Reading: %d soal dari teks %d kata.</li><li>Vocab: %d pilihan ganda + %d isian.</li>'
           '<li>Pelafalan: %d soal, audio (tabel bunyi dan tekanan, kata, pasangan), dan daftar periksa mandiri (bukan penilaian suara).</li><li>Grammar: %d pilihan ganda + %d key word transformation dan open cloze.</li>'
           '<li>Writing: 1 esai 150 sampai 200 kata, 1 email 100 sampai 140 kata, dan 5 kalimat dari vocab; dikoreksi lewat Project Claude (tombol salin). Bagian Writing tidak dihitung dalam skor.</li></ul>'
           % (counts['lis'], counts['read'], counts['wc'], counts['voc'], counts['vocf'], counts['laf'], counts['gram'], counts['gramf']))
    sm = {'t': 'sumry', 'title': 'Skor per bagian', 'instr': 'Terisi otomatis saat kamu menjawab. Bagian di bawah 70% muncul di “Yang masih lemah”.', 'rows': [
        dict(label='Listening', key='listening-1', tip='putar ulang audio per soal, lalu baca transkrip dan pembahasan “kenapa salah”; latih menangkap kalimat syarat (if / as long as) dan alasan (that’s why).'),
        dict(label='Reading', key='reading-1', tip='ulangi dengan menandai kalimat bukti di teks; untuk Not Given, tanya: apakah teks membahasnya sama sekali?'),
        dict(label='Vocab pilihan ganda', key='vocab-0', tip='ulangi kartu Vocab 13, 17, dan 21, fokus pada kolokasi dan phrasal verb (put a strain on, steer clear of, buy into).'),
        dict(label='Vocab isian', key='vocab-1', tip='tulis ulang kata yang salah dalam kalimat sendiri; perhatikan ejaan dan bentuk kata (word formation).'),
        dict(label='Pelafalan', key='lafal-3', tip='dengar ulang tabel bunyi dan tekanan, tirukan keras-keras, lalu centang daftar periksa.'),
        dict(label='Grammar pilihan ganda', key='gram-0', tip='baca ulang pola Grammar+Writing 13 (inversion, cleft), 17 (participle, causative), dan 21 (passive reporting, mixed conditionals).'),
        dict(label='Grammar key word transformation dan open cloze', key='gram-1', tip='latih transformasi: tulis dulu pola kalimat aslinya, lalu cocokkan kata kunci.')]}
    return {'id': 'ring', 'label': '0 · Ringkasan', 'blocks': [{'t': 'html', 'html': how}, sm]}


def jdump(o):
    return json.dumps(o, ensure_ascii=False).replace('</', '<\\/')


BONUS_OLD = re.compile(r"\{l:'Bonus: memakai pola hari ini[^\n]*?bonus:true\}")
BONUS_NEW = ("{l:'Bonus: memakai pola pekan ini (inversion / cleft / participle / passive reporting / causative)',f:function(t){return /(^|[.!?]\\s+)(never|rarely|seldom|little|hardly|not only|only (after|when)|having\\s+\\w+|not\\s+\\w+ing)\\b|\\bit\\s+(is|was)\\b[^.!?]{1,60}\\bthat\\b|\\bwhat\\b[^.!?]{1,60}\\b(is|was)\\b|\\b(is|are|was|were)\\s+(said|believed|reported|thought|expected)\\s+to\\b|\\b(have|has|had|get|gets|got)\\s+(\\w+\\s+){1,4}(\\w+ed|done|made|built|cut|taken|stolen)\\b/i.test(t)},bonus:true}")


def build():
    lis = A.listening()
    rd, wc = A.reading()
    voc = B.vocab()
    laf = B.lafal()
    gra = C.grammar()
    wr, mwc, ewc = C.writing()
    counts = dict(lis=len(lis['blocks'][1]['qs']), read=len(rd['blocks'][1]['qs']), wc=wc, voc=len(voc['blocks'][0]['qs']), vocf=len(voc['blocks'][1]['qs']),
                  laf=len(laf['blocks'][3]['qs']), gram=len(gra['blocks'][0]['qs']), gramf=len(gra['blocks'][1]['qs']))
    tabs = [ringkasan(counts), lis, rd, voc, laf, gra, wr]
    data = {'tabs': tabs}
    s = open(SHELL, encoding='utf-8').read()
    s = patch(s)
    assert BONUS_OLD.search(s), 'bonus sent5 tidak ditemukan'
    s = BONUS_OLD.sub(lambda m: BONUS_NEW, s, 1)
    title = 'Review 8 · Inggris B2 · Evaluasi Sabtu 12 Des 2026'
    s = re.sub(r'<title>.*?</title>', '<title>%s</title>' % html.escape(title), s, 1, flags=re.S)
    m = re.search(r'<div class="tools">.*?</div>', s, re.S)
    tools = m.group(0)
    sub = ('Sabtu, 12 Desember 2026. Evaluasi pengulangan pekan 7 sampai 11 Desember (materi Inggris B2: konsumsi berkelanjutan dan greenwashing, overtourism, AI dalam kehidupan sehari-hari). '
           'Lengkap dengan Listening, Reading, Vocab, Pelafalan, Grammar, dan Writing.')
    how = ['Mulai dari tab Ringkasan, lalu kerjakan tab 1 sampai 6 sesuai urutan. Skor per bagian dan total terisi otomatis.',
           'Jawaban salah dibahas lengkap: kenapa pilihanmu salah, jawaban benar, dan tip. Tombol Ulangi ada di tiap bagian.',
           'Writing (esai, email, dan 5 kalimat vocab) dikoreksi lewat Project khusus di aplikasi Claude (tombol salin); halaman ini hanya cek mandiri.']
    head = ('<main class="wrap">\n  <div style="display:flex;flex-direction:column;gap:10px">\n    <h1>Review 8: Inggris B2 · Evaluasi Sabtu</h1>\n    <p class="sub" lang="id">%s</p>\n    <ol class="how" lang="id">%s</ol>\n    %s\n  </div>\n  '
            % (sub, ''.join('<li>%s</li>' % x for x in how), tools))
    a = s.index('<main class="wrap">')
    b = s.index('<nav class="tabs"')
    s = s[:a] + head + s[b:]
    footer = ('Sumber/acuan: CEFR B2 sampai C1 (Cambridge English Profile; pola soal setara Cambridge B2 First: multiple choice, True/False/Not Given, key word transformation, open cloze, open writing; semua soal orisinal). '
              'Isi diadaptasi dari Listening 14, 18, 22, Vocab 13, 17, 21, serta Grammar+Writing 13, 17, 21 (7, 9, dan 11 Desember 2026); teks Reading dibuat baru dan perusahaan, survei, serta peraturan di dalamnya fiktif untuk latihan. '
              'Audio: Kokoro TTS, suara bawaan af_heart (narator dan penutur wanita) dan am_adam (penutur pria); audio dipakai ulang dari kelas asal. Kelas dibuat dengan bantuan Claude.')
    s = re.sub(r'<footer class="ft".*?</footer>', lambda _: '<footer class="ft" lang="id">%s</footer>' % footer, s, 1, flags=re.S)
    s = re.sub(r'<script type="application/json" id="data">.*?</script>', lambda _: '<script type="application/json" id="data">%s</script>' % jdump(data), s, 1, flags=re.S)
    os.makedirs(OUTDIR, exist_ok=True)
    open(OUT, 'w', encoding='utf-8').write(s)
    print('ok', OUT, counts, 'model essay words', mwc, 'model email words', ewc, 'audio disalin', len(COPIED))


if __name__ == '__main__':
    build()
