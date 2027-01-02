"""Try-out 1: Jepang JLPT N5 (Sabtu 2 Jan 2027). Halaman data-shell: 文字・語彙, 文法, 読解, 聴解 + Ringkasan.
Jalankan: python3 jt5_review.py -> tryout-1/2027-01/tryout-1_sabtu_2_01_2027.html (audio dibuat lewat jt5_audio.py)."""
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from jt5_lib import *
import ja1213_review as R13
from zhlib import shell_data_page
from jalib8 import JA8_CSS
from jaann import ANN_JS, ANN_CSS
import shell_patch
import ja1210_gw as GW19
import jt5_a, jt5_b

OUTD = ROOT + '/tryout-1/2027-01'
OUT = OUTD + '/tryout-1_sabtu_2_01_2027.html'


def build():
    MG = jt5_a.moji_goi(); BP = jt5_a.bunpo(); DK = jt5_b.dokkai(); CK = jt5_b.choukai()
    cnt = lambda bl: sum(len(b['qs']) for b in bl if b['t'] in ('mcq', 'fill'))
    n_mg, n_bp, n_dk, n_ck = cnt(MG), cnt(BP), cnt(DK), cnt(CK)
    tabs = [dict(id='ringkasan', label='Ringkasan', blocks=[None, None]),
            dict(id='moji', label='1 · Kosakata', blocks=MG),
            dict(id='bunpo', label='2 · Tata bahasa', blocks=BP),
            dict(id='dokkai', label='3 · Membaca', blocks=DK),
            dict(id='choukai', label='4 · Mendengar', blocks=CK)]
    rows = []
    for tid, bl, names in (('moji', MG, None), ('bunpo', BP, None), ('dokkai', DK, None), ('choukai', CK, None)):
        for i, b in enumerate(bl):
            if b['t'] not in ('mcq', 'fill'): continue
            rows.append(dict(label=b['title'].split(' (')[0], key='%s-%d' % (tid, i),
                             tip=dict(moji='ulangi kartu Vocab N5 yang salah; cek kata dan bacaannya di bawah teks.', bunpo='baca lagi pola dan partikel yang salah; buat satu kalimat baru dengan pola itu.',
                                      dokkai='baca ulang teks; cari kata kunci (jam, harga, alasan) sebelum melihat pilihan.', choukai='putar ulang audio, catat angka, tempat, dan alasan; lalu simpulkan yang tidak diucapkan langsung.')[tid]))
    ring = ('<h3 lang="id">Try-out 1: JLPT N5 (model ujian)</h3>'
            '<p class="instr" lang="id">Latihan soal ala JLPT N5 dalam empat bagian seperti ujiannya: Moji-Goi (kosakata), Bunpou (tata bahasa), Dokkai (membaca), dan Choukai (mendengar). '
            'Soal orisinal, kosakata dan kanji mengikuti daftar N5 (Tanos); kata di luar daftar ditandai tambahan. Romaji selalu tampil di bawah teks Jepang.</p>'
            '<ul lang="id"><li>Kosakata (Moji-Goi): %d soal.</li><li>Tata bahasa (Bunpou): %d soal.</li><li>Membaca (Dokkai): %d soal (pesan, teks sedang, daftar harga).</li><li>Mendengar (Choukai): %d soal beraudio (memahami tugas, memahami poin, ungkapan tepat, jawaban singkat).</li></ul>'
            '<p class="instr" lang="id">Catatan: soal “cara baca kanji” dan “cara tulis kanji” di JLPT asli diganti soal arti kata, karena bacaan selalu terlihat di halaman ini. Tanpa bagian Writing; untuk menulis, pakai kelas Grammar+Writing.</p>'
            '<p class="instr" lang="id">Total %d soal. Setelah selesai, lihat skor per bagian di bawah, lalu lanjut ke Try-out N4.</p>') % (n_mg, n_bp, n_dk, n_ck, n_mg + n_bp + n_dk + n_ck)
    tabs[0]['blocks'] = [dict(t='html', html=ring), dict(t='sumry', title='Skor per bagian', instr='Bagian di bawah 70% perlu diulang.', rows=rows)]
    sub = 'Try-out JLPT N5, Sabtu 2 Januari 2027. Empat bagian: kosakata, tata bahasa, membaca, mendengar.'
    how = ['Kerjakan tiap tab berurutan, atau satu per satu (boleh dicicil). Audio bagian mendengar diputar sesuai soal; pertanyaan dibacakan dan juga tertulis.',
           'Jawaban salah dibahas lengkap: kenapa pilihanmu salah, jawaban benar, contoh dengan warna per kata, dan tip. Tombol Furigana dan Terjemahan bisa dimatikan untuk menguji diri; romaji tetap di bawah teks.',
           'Tab Ringkasan menampilkan skor per bagian dan bagian yang masih lemah.']
    footer = ('Soal orisinal, pola jenis soal mengikuti format JLPT N5 (Moji-Goi, Bunpou, Dokkai, Choukai). Batas kosakata dan kanji N5: daftar Tanos (Jonathan Waller, tanos.co.uk, CC BY, lewat Bluskyo/JLPT_Vocabulary); kata di luar daftar ditandai tambahan. '
              'Daftar JLPT: Jonathan Waller, tanos.co.uk (CC BY). Audio bagian mendengar: Kokoro TTS, suara bawaan jf_alpha / jm_kumo (lewat misaki), dicek dengan ASR SenseVoice. Halaman dibuat dengan bantuan Claude.')
    ro = R13.ro_dict()
    data = {'tabs': tabs, 'ro': ro}
    shell = ROOT + '/vocab-9/2026-12/vocab-9_kamis_3_12_2026.html'
    os.makedirs(OUTD + '/audio', exist_ok=True)
    shell_data_page(shell, OUT, 'Try-out 1 · Jepang JLPT N5 (Sabtu 2 Jan 2027)', 'Try-out 1: Jepang JLPT N5 (Sabtu 2 Januari 2027)', sub, how, footer, data)
    s = open(OUT, encoding='utf-8').read()
    tools = ('<div class="tools"><span class="score" id="sumscore">Skor total 0 dari 0</span>'
             '<button type="button" class="btn" data-tog="nofg" data-l="Furigana" aria-pressed="true">Furigana: On</button>'
             '<button type="button" class="btn" data-tog="notr" data-l="Terjemahan" aria-pressed="true">Terjemahan: On</button></div>')
    s = re.sub(r'<div class="tools">.*?</div>', lambda _: tools, s, count=1, flags=re.S)
    s = s.replace('<body class="noromaji">', '<body>')
    s = s.replace('</style>', JA8_CSS + GW19.EXTRA_CSS + ANN_CSS + '</style>', 1)
    s = s.replace('</body>', ANN_JS + '</body>', 1)
    s = shell_patch.patch(s)
    open(OUT, 'w', encoding='utf-8').write(s)
    print('ok', OUT, len(s), 'soal:', n_mg, n_bp, n_dk, n_ck, 'fallback tr:', len(FALLBACK))
    for f in FALLBACK: print('  FB', f)


if __name__ == '__main__':
    build()
