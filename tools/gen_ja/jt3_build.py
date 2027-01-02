"""Try-out JLPT N3 (tryout-3, Sabtu 2 Jan 2027). Halaman data-shell: tab Ringkasan, Kosakata, Tata bahasa, Bacaan, Listening.
Jalankan: python3 jt3_build.py -> tryout-3/2027-01/tryout-3_sabtu_2_01_2027.html"""
import sys, os, re, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from jt3_lib import *
import zhlib
from zhlib import shell_data_page
from jalib8 import JA8_CSS
from jaann import ANN_JS, ANN_CSS
import shell_patch
import jt3_goi, jt3_bunpo, jt3_dokkai, jt3_choukai

OUTD = ROOT + '/tryout-3/2027-01'
OUT = OUTD + '/tryout-3_sabtu_2_01_2027.html'

CSS = """
.ul{text-decoration:underline;text-underline-offset:.35em;text-decoration-thickness:2px}
.pcs{display:flex;flex-wrap:wrap;gap:8px;margin:8px 0}
.pc{border:1px solid var(--line);border-radius:10px;padding:2px 8px;background:var(--soft)}
audio{max-width:100%}
.ir.tr{color:var(--muted)}
"""


def build():
    G_ = jt3_goi.goi(); B_ = jt3_bunpo.bunpo(); D_ = jt3_dokkai.dokkai(); C_ = jt3_choukai.choukai()
    n = lambda bl: sum(len(b['qs']) for b in bl if b['t'] == 'mcq')
    ng, nb, nd, nc = n(G_), n(B_), n(D_), n(C_)
    tabs = [dict(id='ringkasan', label='Ringkasan', blocks=[None, None]),
            dict(id='goi', label='1 · Kosakata (moji-goi)', blocks=G_),
            dict(id='bunpo', label='2 · Tata bahasa (bunpō)', blocks=B_),
            dict(id='dokkai', label='3 · Bacaan (dokkai)', blocks=D_),
            dict(id='choukai', label='4 · Listening (chōkai)', blocks=C_)]
    dk = ['dokkai-%d' % i for i, b in enumerate(D_) if b['t'] == 'mcq']
    rows = [dict(label='Kosakata (moji-goi)', keys=['goi-%d' % i for i in range(len(G_))], tip='ulangi tab Kosakata: bacaan kanji (on-yomi vs kun-yomi, bunyi ganda), lalu pilih kata menurut kolokasi, bukan arti terdekat saja.'),
            dict(label='Tata bahasa (bunpō)', keys=['bunpo-%d' % i for i in range(len(B_))], tip='buka lagi pola yang salah (mis. 〜ものの, 〜ことになる, 〜わけではない, bentuk kausatif-pasif); kerjakan susun kalimat dengan mencari pasangan pola dulu.'),
            dict(label='Bacaan (dokkai)', keys=dk, tip='baca pertanyaan dulu, cari kalimat kunci di teks, lalu periksa kata penghubung (しかし, そのため); soal "tersirat" butuh kesimpulan, bukan kutipan.'),
            dict(label='Listening (chōkai)', keys=['choukai-%d' % i for i in range(len(C_))], tip='putar ulang audio yang salah sambil membaca transkrip di pembahasan; catat kata urutan (先に, それから) dan kalimat yang dibantah (いえ、〜).')]
    tot = ng + nb + nd + nc
    ring = ('<h3 lang="id">Try-out JLPT N3 (Sabtu 2 Januari 2027)</h3>'
            '<p class="instr" lang="id">Latihan berformat ujian JLPT N3 dengan soal baru: %d soal kosakata (moji-goi), %d tata bahasa (bunpō), %d bacaan (dokkai), dan %d listening (chōkai), total %d soal. '
            'Kosakata dan kanji memakai daftar N5 sampai N3 (Tanos); kata atau kanji di luar daftar diberi furigana dan ditandai "tambahan" bila perlu. Romaji selalu tampil di bawah teks Jepang; tombol Furigana dan Terjemahan boleh dimatikan untuk menguji diri.</p>'
            '<ul lang="id"><li>Waktu patokan: kosakata 20 menit, tata bahasa 25 menit, bacaan 35 menit, listening sekitar 35 menit (audio diputar sekali, seperti ujian).</li>'
            '<li>Skor dihitung per bagian dan total di tab ini. Bagian di bawah 70%% ditampilkan sebagai "yang masih lemah" beserta saran.</li>'
            '<li>Tombol "Ulangi semua dari awal" di bawah skor mengulang try-out dari nol.</li></ul>') % (ng, nb, nd, nc, tot)
    TAMB = ['企画', '工夫', '効率', '在宅', '回収', '各自', '定例', '対策', '自動的', '短縮', '整える', '戸惑う', '散らかる', '窓口', '納豆', '粗大ごみ', '血圧', '診断', '講座', '返却', '返品',
            '遠足', '評論', '肯定', '法廷', '沿線', '半径', '反面', '延長', '満員', '満開', '総務', '勤務', '出張', '出社', '残業', '通勤', '未熟', '快速', '在来', '新型', '英会話', '自宅', '自信',
            '特色', '観覧', '貸し出し', '引っ越し', '申し込み', '締め切り']
    ring += ('<h3 lang="id">Kata tambahan (di luar daftar Tanos N5 sampai N3)</h3><p class="instr" lang="id">Pemeriksaan otomatis membandingkan kata di soal dengan daftar Tanos; kata di bawah tidak ditemukan di daftar (atau bentuknya berbeda dari daftar), jadi diperlakukan sebagai "tambahan" dan selalu diberi furigana dan romaji. Nama tempat dan nama orang tidak dihitung.</p>'
             '<p lang="ja">%s</p>') % ' '.join(J(w) for w in TAMB)
    tabs[0]['blocks'] = [dict(t='html', html=ring), dict(t='sumry', title='Skor per bagian', instr='Tiap bagian memakai kunci tab dan blok; total di kanan atas ikut bertambah sambil menjawab.', rows=rows)]
    sub = 'Try-out JLPT N3, Sabtu 2 Januari 2027: kosakata, tata bahasa, bacaan, dan listening dengan skor per bagian. Soal orisinal, bukan salinan soal ujian resmi.'
    how = ['Kerjakan tab berurutan atau sesuai kebutuhan. Setiap jawaban langsung dibahas: kenapa pilihanmu salah atau benar, contoh kalimat berwarna per kata, dan tip.',
           'Listening: putar audio, jawab dari layar; transkrip bertingkat muncul di pembahasan setelah menjawab. File mp3 bisa diunduh.',
           'Lihat tab Ringkasan untuk skor per bagian dan saran bagian yang masih lemah.']
    footer = ('Acuan batas kosakata dan kanji: daftar N5 sampai N3 Tanos, lewat konversi Bluskyo/JLPT_Vocabulary (MIT). Daftar JLPT: Jonathan Waller, tanos.co.uk (CC BY). '
              'Audio Listening: Kokoro TTS, suara bawaan jf_alpha / jf_tebukuro / jm_kumo (lewat misaki), dicek dengan ASR SenseVoice. Soal dan teks dibuat orisinal dengan bantuan Claude; bacaan (furigana dan romaji) dibuat dengan OpenJTalk lalu diperiksa.')
    data = {'tabs': tabs}
    data['ro'] = ro_dict_from(data)
    shell = ROOT + '/vocab-9/2026-12/vocab-9_kamis_3_12_2026.html'
    os.makedirs(OUTD + '/audio', exist_ok=True)
    shell_data_page(shell, OUT, 'Try-out 3 · Jepang JLPT N3 (Sabtu 2 Jan 2027)', 'Try-out 3: Jepang JLPT N3 (Sabtu 2 Januari 2027)', sub, how, footer, data)
    s = open(OUT, encoding='utf-8').read()
    tools = ('<div class="tools"><span class="score" id="sumscore">Skor total 0 dari 0</span>'
             '<button type="button" class="btn" data-tog="nofg" data-l="Furigana" aria-pressed="true">Furigana: On</button>'
             '<button type="button" class="btn" data-tog="notr" data-l="Terjemahan" aria-pressed="true">Terjemahan: On</button></div>')
    s = re.sub(r'<div class="tools">.*?</div>', lambda _: tools, s, count=1, flags=re.S)
    s = s.replace('<body class="noromaji">', '<body>')
    s = s.replace('</style>', JA8_CSS + CSS + ANN_CSS + '</style>', 1)
    s = s.replace('</body>', ANN_JS + '</body>', 1)
    s = shell_patch.patch(s)
    old = "var tot=totals[r.key]||0,sc=scores[r.key]||0;"
    assert old in s
    s = s.replace(old, "var ks=r.keys||[r.key],tot=0,sc=0;ks.forEach(function(k){tot+=totals[k]||0;sc+=scores[k]||0});")
    open(OUT, 'w', encoding='utf-8').write(s)
    print('ok', OUT, len(s), 'soal', ng, nb, nd, nc, tot)
    report_readings() if '--rd' in sys.argv else None


if __name__ == '__main__':
    build()
