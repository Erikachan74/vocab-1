"""Rakit halaman Try-out 2 (JLPT N4), Sabtu 2 Januari 2027: tryout-2/2027-01/tryout-2_sabtu_2_01_2027.html.
Jalankan: python3 jt4_review.py   (audio dibuat terpisah: jt4_audio.py)"""
import sys, os, re, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from jt4_lib import *
import zhlib
from zhlib import shell_data_page
from jalib8 import JA8_CSS
from jaann import ANN_JS, ANN_CSS
import shell_patch
import jt4_a, jt4_b, jt4_c, jt4_d
from bs4 import BeautifulSoup

OUTD = ROOT + '/tryout-2/2027-01'
OUT = OUTD + '/tryout-2_sabtu_2_01_2027.html'
SHELL = ROOT + '/vocab-9/2026-12/vocab-9_kamis_3_12_2026.html'

EXTRA_CSS = """
body.nofg .fg{visibility:hidden}
.mean .g .h,.note .g .h,.instr .g .h,.qa p .g .h,.qa li .g .h,.summary .g .h,.blk p .g .h,.blk div .g .h{font-size:1.02em}
.qa p .g,.qa li .g,.blk p .g,.blk div .g{margin-block:0}
.qa p .g .fg,.qa li .g .fg,.blk p .g .fg,.blk div .g .fg{font-size:.5em}
.qx audio{width:100%;max-width:420px;height:36px;vertical-align:middle}
@media print{body .c .p .pr{display:block!important}body.nofg .fg{visibility:visible}}
"""

# ---- rakit tab
MOJI = jt4_a.blocks()
BUN = jt4_b.blocks()
DOK = jt4_c.blocks()
CHO = jt4_d.blocks()


def keys(tab, blocks):
    return ['%s-%d' % (tab, i) for i, b in enumerate(blocks) if b['t'] == 'mcq']


def cnt(blocks): return sum(len(b['qs']) for b in blocks if b['t'] == 'mcq')


nM, nB, nD, nC = cnt(MOJI), cnt(BUN), cnt(DOK), cnt(CHO)
tabs = [dict(id='ringkasan', label='Ringkasan', blocks=[None, None, None]),
        dict(id='moji', label='1 · Moji dan Goi (kosakata)', blocks=MOJI),
        dict(id='bunpou', label='2 · Bunpō (tata bahasa)', blocks=BUN),
        dict(id='dokkai', label='3 · Dokkai (membaca)', blocks=DOK),
        dict(id='choukai', label='4 · Chōkai (mendengar)', blocks=CHO)]
KM, KB, KD, KC = keys('moji', MOJI), keys('bunpou', BUN), keys('dokkai', DOK), keys('choukai', CHO)

rows1 = [dict(label='文字・語彙 (moji, goi)', key=KM, tip='ulangi kanji N4 (bacaan on/kun), kata sambung seperti 〜て いる dan kata kerja transitif/intransitif (開ける/開く); baca lagi kartu Vocab Jepang kelas lama.'),
         dict(label='文法 (bunpō)', key=KB, tip='ulangi pola N4: bentuk potensial, pasif, kausatif, 〜ば/〜たら/〜と/〜なら, 〜ように する/なる, 〜そうです/〜らしい, 〜て しまう/〜て おく, dan keigo dasar; latihan Grammar+Writing Jepang.'),
         dict(label='読解 (dokkai)', key=KD, tip='baca teks pelan-pelan; tandai kata hubung (だから, でも, ので) dan angka/jam; untuk pengumuman cari tenggat dan syarat.'),
         dict(label='聴解 (chōkai)', key=KC, tip='putar ulang audio; catat angka, jam, dan kata urutan (まず, 先 に, それから) sebelum memilih; latihan Listening Jepang lama.')]
rows2 = []
for tab, blocks, lab in [('moji', MOJI, 'Moji/Goi'), ('bunpou', BUN, 'Bunpō'), ('dokkai', DOK, 'Dokkai'), ('choukai', CHO, 'Chōkai')]:
    for i, b in enumerate(blocks):
        if b['t'] != 'mcq': continue
        rows2.append(dict(label='%s · %s' % (lab, b['title'].split(':')[0]), key=['%s-%d' % (tab, i)], tip='ulangi jenis soal ini; buka pembahasan semua opsi untuk soal yang salah.'))

# kata/kanji tambahan (perkiraan: bentuk dasar tidak ada di daftar Tanos N5+N4)
def extras():
    kw, kj = {}, set()
    for sf in list(REG):
        if not KANJI.search(sf) or sf in ('?',): continue
        for c in sf:
            if KANJI.match(c) and c not in KJ: kj.add(c)
        if any(c not in KJ for c in sf if KANJI.match(c)): kw[sf] = 1
    return sorted(kw), sorted(kj)


def tambahan():
    """kata (bentuk dasar lewat frontend) yang tidak ada di TV dan tidak sepenuhnya kana."""
    out = {}
    for sf in REG:
        if not KANJI.search(sf): continue
        for m in pyopenjtalk.run_frontend(sf):
            o = m['orig']
            if not KANJI.search(o): continue
            if all(c in KJ for c in o if KANJI.match(c)): continue
            out.setdefault(o, sf)
    return out


def scan_runs(obj, acc):
    if isinstance(obj, str):
        soup = BeautifulSoup(obj, 'html.parser')
        for e in soup.select('.g, .rdc'): e.decompose()
        for r in re.findall(r'[぀-ヿ一-鿿ー々]+', soup.get_text(' ')): acc.add(r)
    elif isinstance(obj, dict):
        for v in obj.values(): scan_runs(v, acc)
    elif isinstance(obj, list):
        for v in obj: scan_runs(v, acc)


def run_reading(run):
    """run Jepang -> [kana_furigana (atau ''), romaji]."""
    kana, ro = '', []
    for m in pyopenjtalk.run_frontend(run):
        s = m['string']
        if not re.search(r'[぀-ヿ一-鿿ー々]', s):
            kana += s; ro.append('·' if s == '・' else s); continue
        if m['pos'] == '助詞' and s in ('は', 'へ', 'を'):
            k, r = s, {'は': 'wa', 'へ': 'e', 'を': 'o'}[s]
        elif s in jalib.PLAIN: k, r = s, jalib.PLAIN[s]
        else:
            k = OV.get(s) or kata2hira(m['read']); r = romaji(k)
            if KANA_ONLY.match(s) and s in ROOV: r = ROOV[s]
        kana += k; ro.append(r)
    return [kana if KANJI.search(run) else '', ' '.join(ro)]


def build_ro(data):
    d = {}
    for sf, (k, r) in REG.items(): d[sf] = [k if KANJI.search(sf) else '', r]
    for k, v in jalib.PLAIN.items(): d.setdefault(k, ['', v])
    for c in 'ぁあぃいぅうぇえぉおかがきぎくぐけげこごさざしじすずせぜそぞただちぢっつづてでとどなにぬねのはばぱひびぴふぶぷへべぺほぼぽまみむめもゃやゅゆょよらりるれろゎわをん':
        d.setdefault(c, ['', {'っ': 'tsu kecil', 'ゃ': 'ya', 'ゅ': 'yu', 'ょ': 'yo', 'を': 'o'}.get(c, romaji(c))])
    for c in 'ァアィイゥウェエォオカガキギクグケゲコゴサザシジスズセゼソゾタダチヂッツヅテデトドナニヌネノハバパヒビピフブプヘベペホボポマミムメモャヤュユョヨラリルレロヮワヲンー':
        d.setdefault(c, ['', {'ー': 'chōonpu', 'ッ': 'tsu kecil'}.get(c, romaji(c))])
    d.update({'・': ['', '·'], '〜': ['', '〜'], 'は': ['', 'wa'], 'へ': ['', 'e'], 'を': ['', 'o']})
    runs = set(); scan_runs(data, runs)
    n = 0
    for r in sorted(runs):
        if r not in d: d[r] = run_reading(r); n += 1
    return d, n


def main():
    ext = tambahan()
    ring = ('<h3 lang="id">Try-out JLPT N4 (Sabtu 2 Januari 2027)</h3>'
            '<p class="instr" lang="id">Simulasi ujian JLPT N4 dalam satu halaman, urutannya mengikuti ujian sebenarnya: 文字・語彙 (kosakata dan kanji), 文法 (tata bahasa), 読解 (membaca), 聴解 (mendengar). Semua soal baru dan orisinal, dengan topik sehari-hari yang beragam (kerja paruh waktu, kesehatan, perjalanan, belanja, hobi, pengumuman, rencana, email dan pesan). '
            'Waktu ujian sebenarnya kira-kira 100 menit; di sini tidak ada batas waktu, tetapi cobalah mengerjakan tiap bagian tanpa membuka catatan.</p>'
            '<ul lang="id"><li>文字・語彙 (moji, goi): %d soal (cara baca kanji, penulisan kanji, konteks kalimat, sinonim, pemakaian kata).</li><li>文法 (bunpō): %d soal (pola kalimat, menyusun kalimat ★, tata bahasa dalam teks).</li>'
            '<li>読解 (dokkai): %d soal (teks pendek, teks menengah, mencari informasi).</li><li>聴解 (chōkai): %d soal dengan audio (memahami tugas, poin, ungkapan, jawaban cepat). Audio bisa diputar ulang dan diunduh.</li></ul>'
            '<p class="instr" lang="id">Total %d soal. Setiap jawaban langsung dibahas (semua pilihan dijelaskan). Romaji selalu tampil di bawah teks Jepang; tombol Furigana dan Terjemahan bisa dimatikan untuk menguji diri. Kanji di luar daftar N5 dan N4 diberi furigana. Setelah selesai, lihat skor per bagian di bawah dan bagian yang masih lemah, lalu kembali ke chat Claude.</p>') % (nM, nB, nD, nC, nM + nB + nD + nC)
    tam = '<h3 lang="id">Kata dengan kanji di luar daftar N5 dan N4 (tambahan)</h3><p class="instr" lang="id">Kata berikut dipakai di soal dan memuat kanji di luar 79 kanji N5 dan 167 kanji N4 Tanos (daftar otomatis; kanji-nya diberi furigana di soal):</p><p>' + ' '.join(one(w) for w in sorted(ext)) + '</p>'
    tabs[0]['blocks'] = [dict(t='html', html=ring), dict(t='sumry', title='Skor per bagian', instr='Skor total dan skor tiap bagian muncul sambil kamu mengerjakan.', rows=rows1),
                         dict(t='sumry', title='Detail per jenis soal', instr='Dipakai untuk melihat jenis soal yang paling lemah.', rows=rows2)]
    tabs[0]['blocks'].append(dict(t='html', html=tam))
    sub = ('Try-out 2, Sabtu 2 Januari 2027. Simulasi ujian JLPT N4 lengkap: kosakata, tata bahasa, membaca, dan mendengar. Semua soal orisinal; daftar kosakata dan kanji mengacu pada daftar N5 dan N4 Tanos.')
    how = ['Kerjakan tab berurutan dari Moji dan Goi sampai Chōkai. Tiap soal langsung dibahas setelah dijawab: kenapa pilihanmu salah, jawaban benar, contoh dengan warna per kata, dan tip.',
           'Di tab Chōkai putar audio dulu, lalu jawab; pertanyaan dan pilihan tampil di layar dan transkrip muncul sesudah menjawab. Romaji selalu tampil di bawah teks Jepang; furigana dan terjemahan bisa dimatikan.',
           'Lihat tab Ringkasan untuk skor per bagian dan bagian yang masih lemah (di bawah 70%). Tombol Ulangi ada di tiap kartu soal.']
    footer = ('Sumber/acuan: jenis soal mengacu pada format ujian JLPT N4 (文字・語彙, 文法, 読解, 聴解); semua soal dan kalimat ditulis sendiri. Batas kosakata dan kanji mengikuti daftar Tanos (Jonathan Waller, tanos.co.uk, CC BY, lewat Bluskyo/JLPT_Vocabulary). '
              'Daftar JLPT: Jonathan Waller, tanos.co.uk (CC BY). Audio Chōkai: Kokoro TTS suara bawaan jf_alpha / jm_kumo (lewat misaki), dicek dengan ASR SenseVoice. Halaman dibuat dengan bantuan Claude.')
    data = {'tabs': tabs}
    ro, n = build_ro(data)
    data['ro'] = ro
    os.makedirs(OUTD + '/audio', exist_ok=True)
    shell_data_page(SHELL, OUT, 'Try-out 2 · Jepang JLPT N4 (Sabtu 2 Jan 2027)', 'Try-out 2: Jepang JLPT N4 (Sabtu 2 Januari 2027)', sub, how, footer, data)
    s = open(OUT, encoding='utf-8').read()
    tools = ('<div class="tools"><span class="score" id="sumscore">Skor total 0 dari 0</span>'
             '<button type="button" class="btn" data-tog="nofg" data-l="Furigana" aria-pressed="true">Furigana: On</button>'
             '<button type="button" class="btn" data-tog="notr" data-l="Terjemahan" aria-pressed="true">Terjemahan: On</button></div>')
    s = re.sub(r'<div class="tools">.*?</div>', lambda _: tools, s, count=1, flags=re.S)
    s = s.replace('<body class="noromaji">', '<body>')
    s = s.replace('</style>', JA8_CSS + EXTRA_CSS + ANN_CSS + '</style>', 1)
    s = s.replace('</body>', ANN_JS + '</body>', 1)
    s = shell_patch.patch(s)
    # skor ringkasan: kunci bisa berupa daftar
    old = "var tot=totals[r.key]||0,sc=scores[r.key]||0;"
    assert old in s
    s = s.replace(old, "var tot=0,sc=0;[].concat(r.key).forEach(function(k){tot+=totals[k]||0;sc+=scores[k]||0});")
    # transkrip (q.tr) tampil sesudah menjawab; tip dalam div
    old = """      if(q.tip)h+='<div class="blk"><p class="pill">Tip</p><p>'+q.tip+'</p></div>';
      h+='<details class="det"><summary>Alasan semua opsi</summary>"""
    assert old in s
    new = """      if(q.tr)h+='<div class="blk"><p class="pill">Transkrip dan terjemahan</p><div>'+q.tr+'</div></div>';
      if(q.tip)h+='<div class="blk"><p class="pill">Tip</p><p>'+q.tip+'</p></div>';
      h+='<details class="det"><summary>Alasan semua opsi</summary>"""
    s = s.replace(old, new, 1)
    open(OUT, 'w', encoding='utf-8').write(s)
    kj = sorted({c for k in REG for c in k if KANJI.match(c) and c not in KJ})
    print('ok', OUT, len(s), 'soal', nM, nB, nD, nC, 'ro', len(ro), 'runs baru', n, 'FALLBACK', len(FALLBACK))
    print('kanji di luar N5+N4:', ''.join(kj))
    print('kata tambahan:', ' '.join(sorted(ext)))
    for f in FALLBACK: print('FB', f)


if __name__ == '__main__':
    main()
