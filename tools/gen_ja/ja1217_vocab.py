"""Bangun Vocab-29 Jepang N5 (Kamis 17 Des 2026): Belanja di Toko dan Konbini. Shell = vocab-9 (Jepang), furigana atas + romaji bawah selalu tampil."""
import sys, os, re
sys.path.insert(0, os.path.dirname(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'gen_zh'))
import zhlib
from zhlib import shell_data_page, HL_CSS
from jalib8 import JA8_CSS, Sent8
from jaann import ANN_JS, ANN_CSS
from ja1217_v_data import *
ROOT = '/home/claude/vocab-1'
OUT = ROOT + '/vocab-29/2026-12/vocab-29_kamis_17_12_2026.html'


def gl(sf): return W(sf).glyph()
def col(sf): return FIX[sf]
def kw(text):
    def rep(m):
        k, t = m.group(1), m.group(2)
        c = FIX.get(k)
        return '<span class="hw w%d">%s</span>' % (c, t) if c else t
    return re.sub(r'\{([^:{}]+):([^{}]+)\}', rep, text)
def ex(sent, trans): return 'Contoh: %s = %s' % (sent.glyph(), sent.tr(trans))
def ex_for(sf):
    v = VD[sf]; return ex(S(v[5]), v[6])
def hwp(sf, t=None): return '<span class="hw w%d">%s</span>' % (col(sf), t or VD[sf][2])


def cards():
    h = ''
    for sf, kana, ro, ar, cls, dsl, tr, note in V:
        tam = ' <span class="chip" style="font-size:.7rem;padding:1px 8px">tambahan</span>' if sf in TAMBAHAN else ''
        h += ('<div class="vc"><div class="vh">%s</div><div class="vb"><p><b><span class="hw w%d">%s</span></b> <span class="ir" lang="id">(%s)</span>%s</p>'
              '<p class="exl2">%s<br><span class="ir tr" lang="id">%s</span></p><p class="cn" lang="id">%s</p></div></div>') % (gl(sf), col(sf), ar, cls, tam, S(dsl).glyph(), S(dsl).tr(tr), note)
    return h


def form_table():
    rows = [
     (S('この 靴|くつ|kutsu を ください 。'), 'Formal: meminta dengan ください (sopan, ke penjual)', S('これ|kore 、 ください 。'), 'Sehari-hari: singkat, partikel を dihilangkan'),
     (S('この 服|ふく|fuku は いくら|ikura です か 。'), 'Formal: menanyakan harga dengan です か (sopan)', S('これ|kore 、 いくら|ikura ？'), 'Sehari-hari: seruan singkat dengan nada naik'),
     (S('ちょっと|chotto 高い|たかい|takai です ね 。'), 'Formal: “agak mahal, ya” (sopan, ke penjual)', S('高い|たかい|takai ！'), 'Sehari-hari: seruan singkat “mahal!” ke teman'),
    ]
    r = ''.join('<tr><td>%s<br><span class="ir" lang="id">%s</span></td><td>%s<br><span class="ir" lang="id">%s</span></td></tr>' % (a.glyph(), an, b.glyph(), bn) for a, an, b, bn in rows)
    return '<h3 lang="id">Formal dan sehari-hari</h3><p class="instr" lang="id">Pasangan ungkapan saat berbelanja: bentuk sopan dan ucapan santai.</p><div class="tw"><table><thead><tr><th>Formal</th><th>Sehari-hari</th></tr></thead><tbody>%s</tbody></table></div>' % r


def _unused(): pass


def arti_q(target, distract, pos):
    order = list(distract); order.insert(pos, target); why = []
    for o in order:
        if o == target: why.append('Benar. {%s:%s} = %s. %s' % (o, gl_txt(o), VD[o][3], ex_for(o)))
        else: why.append('“%s” adalah arti {%s:%s}, bukan %s. %s' % (SHORT[o], o, gl_txt(o), SHORT[target], ex_for(o)))
    return order, [kw_l(w) for w in why]


def hz_q(target, gloss, distract, pos):
    order = list(distract); order.insert(pos, target); why = []
    for o in order:
        if o == target: why.append('Benar. {%s:%s} = %s. %s' % (o, gl_txt(o), SHORT[o], ex_for(o)))
        else: why.append('{%s:%s} = %s, bukan “%s”. %s' % (o, gl_txt(o), SHORT[o], gloss, ex_for(o)))
    return order, [kw_l(w) for w in why]


def gl_txt(sf):
    v = VD[sf]; return sf if v[1] == sf else '%s (%s)' % (sf, v[1])


def kw_l(t): return kw(t)


def blank_q(prefix, suffix):
    return None


def mcq_vocab():
    qs = []
    def add(q, opts, ans, why, tip): qs.append(dict(q=q, opts=opts, ans=ans, why=why, tip=tip))
    o, w = arti_q('財布', ['お金', '店', '服'], 0)
    add('Apa arti %s?' % gl('財布'), [SHORT[x] for x in o], 0, w, '財布 さいふ = dompet. お金 = uang; 店 = toko; 服 = pakaian.')
    o, w = arti_q('安い', ['高い', '新しい', '欲しい'], 2)
    add('Apa arti %s?' % gl('安い'), [SHORT[x] for x in o], 2, w, '安い やすい = murah; lawannya 高い たかい = mahal.')
    o, w = arti_q('全部', ['円', '千', '色'], 1)
    add('Apa arti %s?' % gl('全部'), [SHORT[x] for x in o], 1, w, '全部 ぜんぶ = semuanya; 全部で = total keseluruhan.')
    o, w = arti_q('靴', ['服', '袋', '店'], 3)
    add('Apa arti %s?' % gl('靴'), [SHORT[x] for x in o], 3, w, '靴 くつ = sepatu. 服 ふく = pakaian; 袋 ふくろ = kantong.')
    o, w = arti_q('お金', ['円', '財布', '買い物'], 0)
    add('Apa arti %s?' % gl('お金'), [SHORT[x] for x in o], 0, w, 'お金 おかね = uang. 円 えん = satuan yen; 財布 さいふ = dompet.')
    o, w = hz_q('高い', 'mahal', ['安い', '新しい', '欲しい'], 1)
    add('Kata sifat untuk “mahal” adalah …', [gl(x) for x in o], 1, w, '高い たかい = mahal; 安い やすい = murah.')
    o, w = hz_q('店', 'toko', ['服', '買い物', 'レジ'], 2)
    add('Kata Jepang untuk “toko” adalah …', [gl(x) for x in o], 2, w, '店 みせ = toko; 買い物 かいもの = belanja; レジ = kasir.')
    o, w = hz_q('買います', 'membeli', ['欲しい', '買い物', '新しい'], 0)
    add('Kata kerja untuk “membeli” adalah …', [gl(x) for x in o], 0, w, '買います かいます = membeli (kata kerja); 買い物 = belanja (kata benda).')
    why = ['{高い:高い (takai)} = mahal; tidak cocok sebagai keinginan. ' + ex_for('高い'),
           'Benar. {欲しい:欲しい (hoshii)} = ingin punya benda: 靴が 欲しい です. ' + ex_for('欲しい'),
           '{買います:買います (kaimasu)} = membeli; tidak dipakai sebelum です. ' + ex_for('買います'),
           '{買い物:買い物 (kaimono)} = belanja (kata benda), bukan “ingin”. ' + ex_for('買い物')]
    add('Kamu ingin sepatu baru: %s' % S('新しい|あたらしい|atarashii 靴|くつ|kutsu が ___|＿ です 。').glyph(), [gl(x) for x in ['高い', '欲しい', '買います', '買い物']], 1, [kw(x) for x in why], 'Benda yang diinginkan + が + 欲しい です.')
    why = ['Benar. {円:円 (en)} = satuan yen, ditaruh setelah angka: 二百円. ' + ex_for('円'),
           '{千:千 (sen)} = seribu; ia bilangan, bukan satuan uang. ' + ex_for('千'),
           '{全部:全部 (zenbu)} = semuanya; tidak mengikuti angka seperti ini. ' + ex_for('全部'),
           '{色:色 (iro)} = warna, bukan satuan uang. ' + ex_for('色')]
    add('Roti ini dua ratus yen: %s' % S('この パン|pan は 二百|にひゃく|nihyaku ___|＿ です 。').glyph(), [gl(x) for x in ['円', '千', '全部', '色']], 0, [kw(x) for x in why], 'Angka + 円: 二百円.')
    why = ['{店:店 (mise)} = toko; tidak cocok untuk “warna apa”. ' + ex_for('店'),
           '{服:服 (fuku)} = pakaian, bukan warna. ' + ex_for('服'),
           '{財布:財布 (saifu)} = dompet, bukan warna. ' + ex_for('財布'),
           'Benar. {色:色 (iro)} = warna: どんな 色 が 好き ですか. ' + ex_for('色')]
    add('Kamu menanyakan warna favorit: %s' % S('どんな|donna ___|＿ が 好き|すき|suki です か 。').glyph(), [gl(x) for x in ['店', '服', '財布', '色']], 3, [kw(x) for x in why], 'どんな 色 = warna seperti apa.')
    why = ['Benar. {高い:高い (takai)} = mahal: ちょっと 高い です (agak mahal). ' + ex_for('高い'),
           '{安い:安い (yasui)} = murah; maknanya berlawanan dengan keluhan harga. ' + ex_for('安い'),
           '{新しい:新しい (atarashii)} = baru, bukan soal harga. ' + ex_for('新しい'),
           '{欲しい:欲しい (hoshii)} = ingin; bukan komentar tentang harga. ' + ex_for('欲しい')]
    add('Kamu bilang harganya agak mahal: %s' % S('ちょっと|chotto ___|＿ です ね 。').glyph(), [gl(x) for x in ['高い', '安い', '新しい', '欲しい']], 0, [kw(x) for x in why], 'ちょっと 高い です ね = agak mahal, ya.')
    return dict(t='mcq', title='Pilihan ganda: kosakata belanja', instr='Pilih satu jawaban. Pembahasan muncul setelah menjawab.', qs=qs)


def fills():
    qs = []
    def add(dsl, hint, ans, show, e, tip):
        qs.append(dict(q=S(dsl).glyph(), ans=ans, show=show, e=kw(e), hint=hint, tip=tip))
    add('この 店|みせ|mise は ___| です 。', 'murah; kana, romaji, atau kanji', ['やすい', 'yasui', '安い'], 'やすい yasui (安い)', '“Murah” = {安い:安い}. ' + ex_for('安い'), '安い murah; 高い mahal.')
    add('この 服|ふく|fuku は ___| です 。', 'mahal; kana, romaji, atau kanji', ['たかい', 'takai', '高い'], 'たかい takai (高い)', '“Mahal” = {高い:高い}. ' + ex_for('高い'), '高い mahal (untuk harga) atau tinggi.')
    add('新しい|あたらしい|atarashii 靴|くつ|kutsu が ___| です 。', 'ingin (punya benda); kana, romaji, atau kanji', ['ほしい', 'hoshii', '欲しい'], 'ほしい hoshii (欲しい)', '“Ingin (punya benda)” = {欲しい:欲しい}. ' + ex_for('欲しい'), 'Benda + が + 欲しい です.')
    add('___| で 三百|さんびゃく|sanbyaku 円|えん|en です 。', 'semuanya; kana, romaji, atau kanji', ['ぜんぶ', 'zenbu', '全部'], 'ぜんぶ zenbu (全部)', '“Semuanya” = {全部:全部}. ' + ex_for('全部'), '全部で = total keseluruhan.')
    add('私|わたし|watashi の ___| は 家|いえ|ie に あります|arimasu 。', 'dompet; kana, romaji, atau kanji', ['さいふ', 'saifu', '財布'], 'さいふ saifu (財布)', '“Dompet” = {財布:財布}. ' + ex_for('財布'), '財布 dompet; お金 uang.')
    add('どんな|donna ___| が 好き|すき|suki です か 。', 'warna; kana, romaji, atau kanji', ['いろ', 'iro', '色'], 'いろ iro (色)', '“Warna” = {色:色}. ' + ex_for('色'), 'どんな 色 = warna seperti apa.')
    return dict(t='fill', title='Isian', instr='Ketik jawaban lalu tekan Periksa. Kana, romaji, atau kanji diterima.', qs=qs)


def fitur_table():
    rows = ''
    for n, (t, nar, exs, note) in enumerate(FITUR, 1):
        cells = '<br>'.join(W(e).glyph() for e in exs)
        rows += '<tr><td>%s</td><td>%s</td><td lang="id">%s<br><audio controls preload="metadata" src="audio/v29-ja-fitur%d.mp3" style="width:100%%;margin-top:6px"></audio><a class="dl" href="audio/v29-ja-fitur%d.mp3" download>Unduh mp3</a></td></tr>' % (t, cells, note, n, n)
    return ('<h3 lang="id">Bunyi dan tekanan yang perlu dijaga</h3><p class="instr" lang="id">Tiap baris punya audio contoh cara ngomongnya: dengarkan, lalu tirukan saat jeda.</p>'
            '<div class="tw"><table><thead><tr><th>Fitur</th><th>Contoh hari ini</th><th>Catatan dan audio</th></tr></thead><tbody>%s</tbody></table></div>'
            '<p class="instr" lang="id">Pasangan yang paling sering tertukar hari ini: 安い (yasui) dan 高い (takai), 買います (kaimasu) dan 買い物 (kaimono), 千 (sen) dan 全部 (zenbu), serta 服 (fuku) dan 袋 (fukuro). Latihan ada di bawah.</p>') % rows


def rd_item(sf):
    v = VD[sf]; ro = v[2] if v[1] == sf or not re.search(r'[一-鿿]', sf) else '%s (%s)' % (v[2], v[1])
    return [sf, ro, SHORT[sf], col(sf)]


def pron_blocks():
    items = [dict(w='Semua kata berurutan', m='listen and repeat penuh', n='Satu file: tiap kata dan kalimat contohnya, lalu jeda untuk menirukan.', a='audio/v29-ja-semua.mp3')]
    for i, v in enumerate(V, 1):
        sf = v[0]
        items.append(dict(w=W(sf).glyph(), m=SHORT[sf], rd=[rd_item(sf)], n=v[7], a='audio/v29-ja-w%02d.mp3' % i))
    b1 = dict(t='pron', title='Dengar lalu tirukan: 15 kata + 3 kata tambahan', instr='Setiap audio: kata, jeda, kalimat contoh, jeda untuk menirukan, lalu kata sekali lagi. Putar ulang sesukamu.', items=items)
    pit = []
    for n, (t, its, nt) in enumerate(PAIRS, 1):
        w = '<br>'.join(W(e).glyph() for e in its)
        pit.append(dict(w=w, m=t, rd=[rd_item(e) for e in its], n=nt + ' Tiap kata diikuti kalimat pendek.', a='audio/v29-ja-pair%d.mp3' % n))
    chk = ['Saya mengucap ん di 円 (en), 千 (sen), dan 全部 (zem-bu) sebagai ketukan sendiri.',
           'Saya mengucap 三百 (sanbyaku), 六百 (roppyaku), dan 八百 (happyaku) dengan bunyi yang benar.',
           'Saya mengucap い di akhir 高い, 安い, 新しい, dan 欲しい dengan jelas (しい = shi-i).',
           'Saya meniru turun-naik nada 店 (mi↗se↘), 靴, dan 色.',
           'Saya bisa mengucap この 靴は 安い です dan 新しい 服が 欲しい です dengan lancar tanpa melihat teks.']
    b2 = dict(t='pron', title='Pasangan bunyi mirip dan sering tertukar', instr='Dengarkan perbedaannya, lalu tirukan.', items=pit, check=chk)
    return b1, b2


def pron_mcq():
    qs = []
    def add(q, opts, ans, why, tip): qs.append(dict(q=q, opts=opts, ans=ans, why=[kw(w) for w in why], tip=tip))
    add('Berapa ketukan (mora) %s?' % gl('全部'), ['2 ketukan', '3 ketukan (ぜ, ん, ぶ)', '4 ketukan', '5 ketukan'], 1,
        ['Itu mengabaikan ん; ん adalah ketukan tersendiri. ' + ex_for('全部'),
         'Benar. ぜ (1) + ん (1) + ぶ (1) = 3 ketukan. ' + ex_for('全部'),
         'Terlalu banyak: ぜんぶ hanya tiga kana, tiga ketukan. ' + ex_for('全部'),
         'Terlalu banyak: tidak ada ketukan tambahan. ' + ex_for('全部')], 'Ketukan = jumlah kana (ゃゅょ tidak dihitung terpisah, ん dihitung).')
    add('Bagaimana %s dibaca?' % gl('三百'), ['sanhyaku (ひゃく tanpa perubahan)', 'sanbyaku (ひゃく menjadi びゃく)', 'sanpyaku (ひゃく menjadi ぴゃく)', 'sambyuku'], 1,
        ['Bunyi ひゃく berubah setelah angka tertentu; 三百 tidak dibaca sanhyaku. ' + ex_for('三百'),
         'Benar. 三百 = さんびゃく (sanbyaku): h menjadi b setelah 三. ' + ex_for('三百'),
         'ぴゃく dipakai pada 六百 (roppyaku) dan 八百 (happyaku), bukan 三百. ' + ex_for('六百'),
         'Tidak ada bunyi “byuku”; yang benar びゃく (byaku). ' + ex_for('三百')], '三百 さんびゃく, 六百 ろっぴゃく, 八百 はっぴゃく.')
    add('Bagaimana %s dibaca?' % gl('八百'), ['hachihyaku', 'happyaku (っぴゃ)', 'hatsuhyaku', 'hakkyaku'], 1,
        ['Itu bacaan angka biasa; dalam 八百 bunyinya berubah. ' + ex_for('八百'),
         'Benar. 八百 = はっぴゃく (happyaku): ち menjadi っ lalu ひゃく menjadi ぴゃく. ' + ex_for('八百'),
         'Tidak ada bunyi “hatsu”. ' + ex_for('八百'),
         'Tidak ada bunyi “kyaku”; yang benar ぴゃく (pyaku). ' + ex_for('八百')], 'っ (konsonan ganda) menahan sedikit sebelum ぴゃ.')
    add('Bagaimana pola nada umum %s (みせ)?' % gl('店'), ['Datar tinggi dari awal sampai akhir', 'Rendah lalu tinggi, tetap tinggi', 'Rendah lalu tinggi, lalu turun pada partikel (mi↗se↘)', 'Tinggi lalu rendah'], 2,
        ['Pola datar tinggi bukan pola 店. ' + ex_for('店'),
         'Itu pola kata seperti 音楽 (rendah lalu tinggi terus), bukan 店. ' + ex_for('店'),
         'Benar (standar Tokyo): 店 naik dari mi ke se, lalu turun setelah se: mi↗se↘. ' + ex_for('店'),
         'Tinggi di awal lalu turun adalah pola kata seperti 料理; 店 mulai rendah. ' + ex_for('店')], 'Pola nada bisa berbeda sedikit antar daerah dan kamus.')
    return dict(t='mcq', title='Pilihan ganda: pelafalan', instr='Pilih satu jawaban. Pembahasan muncul setelah menjawab.', qs=qs)


from ja1215_vocab import EXTRA as _OLDEXTRA
EXTRA = dict(_OLDEXTRA)
EXTRA.update({'き': ('', 'ki'), 'ぜ': ('', 'ze'), 'ぜん': ('', 'zen'), 'と': ('', 'to'), 'どんな': ('', 'donna'), 'びゃく': ('', 'byaku'), 'ぴゃ': ('', 'pya'), 'ぴゃく': ('', 'pyaku'), 'ぶ': ('', 'bu'), 'ろっぴゃく': ('', 'roppyaku'), 'ツ': ('', 'tsu'),
              '三': ('さん', 'san'), '三千': ('さんぜん', 'sanzen'), '三百': ('さんびゃく', 'sanbyaku'), '二百円': ('にひゃくえん', 'nihyakuen'), '全': ('ぜん', 'zen'), '八千': ('はっせん', 'hassen'), '八百': ('はっぴゃく', 'happyaku'), '六百': ('ろっぴゃく', 'roppyaku'),
              '古い': ('ふるい', 'furui'), '安': ('やす', 'yasu'), '布': ('ふ', 'fu'), '新': ('あたら', 'atara'), '欲': ('ほ', 'ho'), '物': ('もの', 'mono'), '百': ('ひゃく', 'hyaku'), '百円': ('ひゃくえん', 'hyakuen'), '財': ('さい', 'sai'), '買': ('か', 'ka'),
              '部': ('ぶ', 'bu'), '金': ('かね', 'kane'), '高': ('たか', 'taka')})


def ro_dict():
    d = {}
    for sf, kana, ro, *_ in V:
        d[sf] = [kana if re.search(r'[一-鿿]', sf) else '', ro]
        d[kana] = ['', ro]
    for k, (f, r) in EXTRA.items(): d.setdefault(k, [f, r])
    return d


def build():
    b1, b2 = pron_blocks()
    data = {'tabs': [
        {'id': 'kartu', 'label': '1 · Kartu', 'blocks': [
            {'t': 'html', 'html': '<h3 lang="id">15 kata tema “Belanja di toko dan konbini” (+3 kata tambahan)</h3><p class="instr" lang="id">Tema sama dengan Listening 30 dan Grammar+Writing 29 hari ini. 15 kata inti: 買います, 店, 買い物, お金, 財布, 円, 千, 安い, 高い, 欲しい, 全部, 新しい, 服, 靴, 色. Tiga kartu terakhir (シャツ, レジ, 袋) adalah kata tambahan. Kanji di luar 79 kanji N5 (買, 店, 物, 財, 布, 安, 欲, 全, 部, 新, 服, 靴, 色, 袋) diberi furigana di atas; romaji selalu tampil di bawah setiap teks Jepang. Warna tiap kata sama di tulisan, bacaan, arti, dan contoh.</p><div class="vcs">' + cards() + '</div>'},
            {'t': 'html', 'html': form_table()}]},
        {'id': 'pilihan', 'label': '2 · Pilihan ganda', 'blocks': [mcq_vocab()]},
        {'id': 'isian', 'label': '3 · Isian', 'blocks': [fills()]},
        {'id': 'lafal', 'label': '4 · Pelafalan', 'blocks': [{'t': 'html', 'html': fitur_table()}, b1, b2, pron_mcq()]},
    ]}
    data['ro'] = ro_dict()
    shell = ROOT + '/vocab-9/2026-12/vocab-9_kamis_3_12_2026.html'
    sub = 'Fase 1, Kamis 17 Desember 2026. 15 kata tema belanja di toko dan konbini (sama dengan Listening 30 hari ini) plus 3 kata tambahan, pilihan ganda, isian, dan bagian Pelafalan dengan audio “dengar lalu tirukan”.'
    how = ['Mulai dari tab Kartu: baca kata, bacaan, dan contoh. Furigana (kana di atas kanji) bisa dimatikan; romaji di bawah setiap teks Jepang selalu tampil. Terjemahan menyembunyikan arti Indonesia. Warna kata tetap.',
           'Kerjakan Pilihan ganda dan Isian. Setiap jawaban salah dibahas: kenapa salah, jawaban benar, contoh, dan tip.',
           'Buka tab Pelafalan: putar audio, tirukan keras-keras, lalu centang daftar periksa. Daftar itu penilaian mandiri, bukan penilaian suara otomatis.']
    footer = ('Sumber/acuan: kosakata JLPT N5 (batas kata dan kanji memakai daftar Tanos; bacaan dicek dengan pyopenjtalk dan Tanos; シャツ, レジ, dan 袋 ditandai tambahan di luar 15 kata inti). '
              'Tidak ada data yang disalin langsung dari JMdict/Tanos ke halaman. Audio: VOICEVOX:春日部つむぎ (Kasukabe Tsumugi). Kelas dibuat dengan bantuan Claude.')
    shell_data_page(shell, OUT, 'Vocab 29 · Jepang JLPT N5 · Belanja di Toko dan Konbini', 'Vocab 29: Jepang JLPT N5 · Belanja di Toko dan Konbini', sub, how, footer, data)
    s = open(OUT, encoding='utf-8').read()
    # toggle: furigana (bisa dimatikan) + terjemahan; romaji tidak bisa dimatikan
    s = re.sub(r'<div class="tools">.*?</div>', '<div class="tools"><span class="score" id="sumscore">Skor total 0 dari 0</span><button type="button" class="btn" data-tog="nofg" data-l="Furigana" aria-pressed="true">Furigana: On</button><button type="button" class="btn" data-tog="notr" data-l="Terjemahan" aria-pressed="true">Terjemahan: On</button></div>', s, 1, flags=re.S)
    s = s.replace('<body class="noromaji">', '<body>')
    s = s.replace('</style>', JA8_CSS + ANN_CSS + '</style>', 1)
    s = s.replace('</body>', ANN_JS + '</body>', 1)
    old = """'<li><b>'+x[0]+'</b> <span class="rdr">'+x[1]+'</span>'+(x[2]?' = <span class="rda">'+x[2]+'</span>':'')+'</li>'"""
    assert old in s
    s = s.replace(old, """'<li class="rw'+(x[3]?' w'+x[3]:'')+'"><span class="rdc"><b>'+x[0]+'</b><span class="rdr">'+x[1]+'</span></span>'+(x[2]?' = <span class="rda">'+x[2]+'</span>':'')+'</li>'""")
    open(OUT, 'w', encoding='utf-8').write(s)
    print('ok', OUT, len(s))


if __name__ == '__main__':
    os.makedirs(os.path.dirname(OUT), exist_ok=True); build()
