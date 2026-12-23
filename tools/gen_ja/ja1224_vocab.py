"""Bangun Vocab-39 Jepang N5 (Kamis 24 Des 2026): Rumah dan Kamar. Shell = vocab-9 (Jepang), furigana atas + romaji bawah selalu tampil."""
import sys, os, re
sys.path.insert(0, os.path.dirname(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'gen_zh'))
import zhlib
from zhlib import shell_data_page, HL_CSS
from jalib8 import JA8_CSS, Sent8
from jaann import ANN_JS, ANN_CSS
from ja1224_v_data import *
ROOT = '/home/claude/work-ja'
OUT = ROOT + '/vocab-39/2026-12/vocab-39_kamis_24_12_2026.html'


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
     (S('机|つくえ|tsukue の 上|うえ|ue に 本|ほん|hon が あります|arimasu 。'), 'Formal: menyebut letak benda dengan あります (sopan)', S('机|つくえ|tsukue の 上|うえ|ue に 本|ほん|hon 、 ある|aru よ 。'), 'Sehari-hari: が dilesapkan, あります menjadi bentuk biasa ある, よ = “lho”'),
     (S('猫|ねこ|neko は どこ に います|imasu か 。'), 'Formal: menanyakan keberadaan hewan (sopan)', S('猫|ねこ|neko 、 どこ ？'), 'Sehari-hari: は, に います か dihilangkan; nada naik di akhir'),
     (S('私|わたし|watashi の 部屋|へや|heya は 広い|ひろい|hiroi です 。'), 'Formal: menggambarkan kamar dengan です (sopan)', S('私|わたし|watashi の 部屋|へや|heya 、 広い|ひろい|hiroi ね 。'), 'Sehari-hari: は dan です dihilangkan, ね = “…, ya”'),
    ]
    r = ''.join('<tr><td>%s<br><span class="ir" lang="id">%s</span></td><td>%s<br><span class="ir" lang="id">%s</span></td></tr>' % (a.glyph(), an, b.glyph(), bn) for a, an, b, bn in rows)
    return '<h3 lang="id">Formal dan sehari-hari</h3><p class="instr" lang="id">Pasangan ungkapan saat membicarakan rumah dan kamar: bentuk sopan dan ucapan santai.</p><div class="tw"><table><thead><tr><th>Formal</th><th>Sehari-hari</th></tr></thead><tbody>%s</tbody></table></div>' % r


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
    o, w = arti_q('台所', ['部屋', '庭', '窓'], 1)
    add('Apa arti %s?' % gl('台所'), [SHORT[x] for x in o], 1, w, '台所 だいどころ = dapur. 部屋 = kamar; 庭 = halaman; 窓 = jendela.')
    o, w = arti_q('時計', ['机', '窓', 'テレビ'], 2)
    add('Apa arti %s?' % gl('時計'), [SHORT[x] for x in o], 2, w, '時計 とけい = jam. 机 = meja; 窓 = jendela; テレビ = televisi.')
    o, w = arti_q('猫', ['犬', 'いす', '庭'], 0)
    add('Apa arti %s?' % gl('猫'), [SHORT[x] for x in o], 0, w, '猫 ねこ = kucing. 犬 いぬ = anjing; keduanya hewan sehingga memakai います.')
    o, w = arti_q('後ろ', ['上', '下', '中'], 3)
    add('Apa arti %s?' % gl('後ろ'), [SHORT[x] for x in o], 3, w, '後ろ うしろ = belakang. Lawannya 前 (まえ) = depan.')
    o, w = arti_q('冷蔵庫', ['テレビ', '電気', '時計'], 1)
    add('Apa arti %s?' % gl('冷蔵庫'), [SHORT[x] for x in o], 1, w, '冷蔵庫 れいぞうこ = kulkas (kata tambahan). Biasanya ada di 台所.')
    o, w = hz_q('ベッド', 'tempat tidur', ['いす', '机', 'テレビ'], 0)
    add('Kata Jepang untuk “tempat tidur” adalah …', [gl(x) for x in o], 0, w, 'ベッド beddo = tempat tidur; ッ = jeda kecil sebelum d.')
    o, w = hz_q('窓', 'jendela', ['庭', '部屋', '台所'], 2)
    add('Kata Jepang untuk “jendela” adalah …', [gl(x) for x in o], 2, w, '窓 まど = jendela. 庭 = halaman; 部屋 = kamar.')
    o, w = hz_q('上', 'atas', ['下', '中', '後ろ'], 3)
    add('Kata Jepang untuk “atas” adalah …', [gl(x) for x in o], 3, w, '上 うえ = atas; 下 した = bawah; 中 なか = dalam; 後ろ うしろ = belakang.')
    why = ['Benar. {上:上 (ue)} = atas: 机の 上に 本が あります. ' + ex_for('上'),
           '{下:下 (shita)} = bawah; buku di bawah meja, bukan di atas. ' + ex_for('下'),
           '{中:中 (naka)} = dalam; meja bukan wadah, jadi “di dalam meja” tidak cocok. ' + ex_for('中'),
           '{後ろ:後ろ (ushiro)} = belakang; bukan letak buku di atas meja. ' + ex_for('後ろ')]
    add('Buku ada di atas meja: %s' % S('机|つくえ|tsukue の ___|＿ に 本|ほん|hon が あります|arimasu 。').glyph(), [gl(x) for x in ['上', '下', '中', '後ろ']], 0, [kw(x) for x in why], '机の 上 = di atas meja; 机の 下 = di bawah meja.')
    why = ['{時計:時計 (tokei)} = jam; benda mati memakai あります, bukan います. ' + ex_for('時計'),
           'Benar. {猫:猫 (neko)} = kucing; hewan memakai います: 猫は ベッドの 上に います. ' + ex_for('猫'),
           '{いす:いす (isu)} = kursi; benda mati memakai あります, bukan います. ' + ex_for('いす'),
           '{机:机 (tsukue)} = meja; benda mati memakai あります, bukan います. ' + ex_for('机')]
    add('Pilih kata yang cocok dengan います: %s' % S('＿|＿ は ベッド|beddo の 上|うえ|ue に います|imasu 。').glyph(), [gl(x) for x in ['時計', '猫', 'いす', '机']], 1, [kw(x) for x in why], 'います untuk orang dan hewan; あります untuk benda mati dan tumbuhan.')
    why = ['{窓:窓 (mado)} = jendela; benda, bukan kata sifat. ' + ex_for('窓'),
           '{上:上 (ue)} = atas; kata posisi, bukan kata sifat. ' + ex_for('上'),
           '{机:机 (tsukue)} = meja; kata benda, tidak bisa menggambarkan “庭 itu …”. ' + ex_for('机'),
           'Benar. {広い:広い (hiroi)} = luas: 庭は とても 広いです. ' + ex_for('広い')]
    add('Halaman itu luas: %s' % S('庭|にわ|niwa は とても|totemo ___|＿ です 。').glyph(), [gl(x) for x in ['窓', '上', '机', '広い']], 3, [kw(x) for x in why], '広い ひろい = luas; lawannya 狭い せまい = sempit.')
    why = ['{ベッド:ベッド (beddo)} = tempat tidur; biasanya di kamar, bukan di dapur. ' + ex_for('ベッド'),
           '{窓:窓 (mado)} = jendela; tidak dipakai dengan 台所に あります pada kalimat ini. ' + ex_for('窓'),
           'Benar. {冷蔵庫:冷蔵庫 (reizouko)} = kulkas; 冷蔵庫は 台所に あります. ' + ex_for('冷蔵庫'),
           '{庭:庭 (niwa)} = halaman; letaknya di luar rumah, bukan di dapur. ' + ex_for('庭')]
    add('Kulkas ada di dapur: %s' % S('＿|＿ は 台所|だいどころ|daidokoro に あります|arimasu 。').glyph(), [gl(x) for x in ['ベッド', '窓', '冷蔵庫', '庭']], 2, [kw(x) for x in why], '冷蔵庫 = kulkas (kata tambahan hari ini).')
    return dict(t='mcq', title='Pilihan ganda: kosakata rumah dan kamar', instr='Pilih satu jawaban. Pembahasan muncul setelah menjawab.', qs=qs)


def fills():
    qs = []
    def add(dsl, hint, ans, show, e, tip):
        qs.append(dict(q=S(dsl).glyph(), ans=ans, show=show, e=kw(e), hint=hint, tip=tip))
    add('母|はは|haha は ___| に います|imasu 。', 'dapur; kana, romaji, atau kanji', ['だいどころ', 'daidokoro', '台所'], 'だいどころ daidokoro (台所)', '“Dapur” = {台所:台所}. ' + ex_for('台所'), '台所 dapur; 部屋 kamar.')
    add('机|つくえ|tsukue の ___| に 本|ほん|hon が あります|arimasu 。', 'bawah; kana, romaji, atau kanji', ['した', 'shita', '下'], 'した shita (下)', '“Bawah” = {下:下}. ' + ex_for('下'), '上 atas; 下 bawah.')
    add('___| は 部屋|へや|heya に あります|arimasu 。', 'televisi; katakana atau romaji', ['テレビ', 'terebi'], 'テレビ terebi', '“Televisi” = {テレビ:テレビ}. ' + ex_for('テレビ'), 'テレビ ditulis katakana.')
    add('猫|ねこ|neko は 庭|にわ|niwa に ___|＿ 。', 'ada (hewan); kata kerja ます, kana atau romaji', ['います', 'imasu'], 'います imasu', 'Hewan memakai {猫:います}. ' + ex_for('猫'), 'Hewan dan orang: います; benda mati: あります.')
    add('机|つくえ|tsukue の 下|した|shita に ___| が あります|arimasu 。', 'kursi; kana atau romaji', ['いす', 'isu'], 'いす isu', '“Kursi” = {いす:いす}. ' + ex_for('いす'), 'いす biasanya ditulis kana.')
    add('家|いえ|ie の ___| に 庭|にわ|niwa が あります|arimasu 。', 'belakang; kana, romaji, atau kanji', ['うしろ', 'ushiro', '後ろ'], 'うしろ ushiro (後ろ)', '“Belakang” = {後ろ:後ろ}. ' + ex_for('後ろ'), '後ろ belakang; 前 depan.')
    return dict(t='fill', title='Isian', instr='Ketik jawaban lalu tekan Periksa. Kana, romaji, atau kanji diterima.', qs=qs)


def fitur_table():
    rows = ''
    for n, (t, nar, exs, note) in enumerate(FITUR, 1):
        cells = '<br>'.join(W(e).glyph() for e in exs)
        rows += '<tr><td>%s</td><td>%s</td><td lang="id">%s<br><audio controls preload="metadata" src="audio/v39-ja-fitur%d.mp3" style="width:100%%;margin-top:6px"></audio><a class="dl" href="audio/v39-ja-fitur%d.mp3" download>Unduh mp3</a></td></tr>' % (t, cells, note, n, n)
    return ('<h3 lang="id">Bunyi dan tekanan yang perlu dijaga</h3><p class="instr" lang="id">Tiap baris punya audio contoh cara ngomongnya: dengarkan, lalu tirukan saat jeda.</p>'
            '<div class="tw"><table><thead><tr><th>Fitur</th><th>Contoh hari ini</th><th>Catatan dan audio</th></tr></thead><tbody>%s</tbody></table></div>'
            '<p class="instr" lang="id">Pasangan yang paling sering tertukar hari ini: 上 (ue) dan 下 (shita), 猫 (neko) dan 犬 (inu), 後ろ (ushiro) dan 白い (shiroi), serta 電気 (denki) dan 天気 (tenki). Latihan ada di bawah.</p>') % rows


def rd_item(sf):
    v = VD[sf]; ro = v[2] if v[1] == sf or not re.search(r'[一-鿿]', sf) else '%s (%s)' % (v[2], v[1])
    return [sf, ro, SHORT[sf], col(sf)]


def pron_blocks():
    items = [dict(w='Semua kata berurutan', m='listen and repeat penuh', n='Satu file: tiap kata dan kalimat contohnya, lalu jeda untuk menirukan.', a='audio/v39-ja-semua.mp3')]
    for i, v in enumerate(V, 1):
        sf = v[0]
        items.append(dict(w=W(sf).glyph(), m=SHORT[sf], rd=[rd_item(sf)], n=v[7], a='audio/v39-ja-w%02d.mp3' % i))
    b1 = dict(t='pron', title='Dengar lalu tirukan: 15 kata + 3 kata tambahan', instr='Setiap audio: kata, jeda, kalimat contoh, jeda untuk menirukan, lalu kata sekali lagi. Putar ulang sesukamu.', items=items)
    pit = []
    for n, (t, its, nt) in enumerate(PAIRS, 1):
        w = '<br>'.join(W(e).glyph() for e in its)
        pit.append(dict(w=w, m=t, rd=[rd_item(e) for e in its], n=nt + ' Tiap kata diikuti kalimat pendek.', a='audio/v39-ja-pair%d.mp3' % n))
    chk = ['Saya mengucap けい pada 時計 dan れい pada 冷蔵庫 sebagai “kee” dan “ree” (e panjang).',
           'Saya menahan sebentar pada ッ di ベッド (be-d-do), tanpa memanjangkan e.',
           'Saya mengucap つ pada 机 sebagai tsu, bukan “tu”.',
           'Saya mengucap r pada 広い, 後ろ, dan テレビ dengan satu ketukan ringan lidah, tidak digulung.',
           'Saya bisa mengucap 机の 上に 本が あります dan 猫は 庭に います dengan lancar tanpa melihat teks.']
    b2 = dict(t='pron', title='Pasangan bunyi mirip dan sering tertukar', instr='Dengarkan perbedaannya, lalu tirukan.', items=pit, check=chk)
    return b1, b2


def pron_mcq():
    qs = []
    def add(q, opts, ans, why, tip): qs.append(dict(q=q, opts=opts, ans=ans, why=[kw(w) for w in why], tip=tip))
    add('Berapa ketukan (mora) %s?' % gl('台所'), ['3 ketukan', '4 ketukan', '5 ketukan (だ, い, ど, こ, ろ)', '6 ketukan'], 2,
        ['Terlalu sedikit: だいどころ ditulis lima kana, dan tiap kana satu ketukan. ' + ex_for('台所'),
         'Hampir: い pada だい tetap satu ketukan sendiri, jadi totalnya bukan empat. ' + ex_for('台所'),
         'Benar. だ (1) + い (1) + ど (1) + こ (1) + ろ (1) = 5 ketukan. ' + ex_for('台所'),
         'Terlalu banyak: tidak ada kana kecil atau ん yang menambah ketukan. ' + ex_for('台所')], 'Ketukan = jumlah kana (ゃゅょ tidak dihitung terpisah, ッ dan ん dihitung).')
    add('Bagaimana %s dibaca?' % gl('ベッド'), ['be-do (tanpa jeda)', 'be-(jeda)-do: ッ menahan sebentar sebelum d', 'be-doo (o panjang)', 'be-ddu'], 1,
        ['Itu menghilangkan ッ; ベッド tidak sama dengan ベド. ' + ex_for('ベッド'),
         'Benar. ッ adalah jeda singkat sebelum d (be-d-do, 3 ketukan). ' + ex_for('ベッド'),
         'Vokal akhir pendek (do), bukan panjang; ッ bukan tanda vokal panjang (ー). ' + ex_for('ベッド'),
         'Vokal akhirnya o (do), bukan u. ' + ex_for('ベッド')], 'ッ = jeda sebelum konsonan; ー = vokal diperpanjang.')
    add('Bagaimana %s dibaca?' % gl('時計'), ['to-ke-e (e panjang, dua ketukan)', 'to-ka-i', 'to-ki', 'to-ku-i'], 0,
        ['Benar. けい dibaca “kee”: e diperpanjang, dihitung dua ketukan. ' + ex_for('時計'),
         'Vokal tengahnya e (け), bukan a (か). ' + ex_for('時計'),
         'Itu memotong kata; 時計 punya tiga ketukan (to, ke, i). ' + ex_for('時計'),
         'Vokalnya け (ke), bukan く (ku). ' + ex_for('時計')], 'Pasangan え + い dibaca “ee”: 時計 とけい, 冷蔵庫 れいぞうこ.')
    add('Bagaimana %s dibaca?' % gl('机'), ['tsu-ku-e (つ = ts + u, u hampir tak terdengar)', 'tu-ku-e', 'chu-ku-e', 'su-ku-e'], 0,
        ['Benar. つ = tsu (t dan s menyatu), dan u di antara tsu dan ku hampir hilang. ' + ex_for('机'),
         'Tidak ada bunyi “tu” dalam bahasa Jepang baku; つ selalu tsu. ' + ex_for('机'),
         'ち dibaca chi, bukan つ; 机 tidak berbunyi “chu”. ' + ex_for('机'),
         'す (su) dan つ (tsu) berbeda; 机 diawali tsu, bukan su. ' + ex_for('机')], 'つ = tsu; ち = chi; す = su.')
    add('Apa bedanya %s dan %s?' % (gl('電気'), gl('天気')), ['Awalnya: で (d, bersuara) lawan て (t, tidak bersuara)', 'Akhirnya: 気 lawan き', 'Jumlah ketukannya berbeda', 'Keduanya dibaca persis sama'], 0,
        ['Benar. 電気 でんき diawali d (bersuara, getar), 天気 てんき diawali t. Maknanya jauh berbeda: lampu lawan cuaca. ' + ex_for('電気'),
         'Akhirnya sama-sama き (ki); 気 hanyalah kanji untuk き. ' + ex_for('天気'),
         'Keduanya tiga ketukan (de-n-ki dan te-n-ki). ' + ex_for('天気'),
         'Bunyinya tidak sama: d dan t berbeda. ' + ex_for('電気')], 'で (de) dan て (te): bandingkan getaran suara di tenggorokan.')
    return dict(t='mcq', title='Pilihan ganda: pelafalan', instr='Pilih satu jawaban. Pembahasan muncul setelah menjawab.', qs=qs)


from ja1215_vocab import EXTRA as _OLDEXTRA
EXTRA = dict(_OLDEXTRA)
EXTRA.update({'ざ': ('', 'za'), 'ん': ('', 'n'), 'ー': ('', 'chōonpu')})
EXTRA.update({
    '今日': ('きょう', 'kyou'), '天': ('てん', 'ten'), '電': ('でん', 'den'), '気': ('き', 'ki'), '部': ('へ', 'he'), '屋': ('や', 'ya'), '台': ('だい', 'dai'), '所': ('ところ', 'tokoro'), '窓': ('まど', 'mado'), '机': ('つくえ', 'tsukue'),
    '計': ('けい', 'kei'), '庭': ('にわ', 'niwa'), '広': ('ひろ', 'hiro'), '猫': ('ねこ', 'neko'), '犬': ('いぬ', 'inu'), '冷': ('れい', 'rei'), '蔵': ('ぞう', 'zou'), '庫': ('こ', 'ko'), '後': ('うし', 'ushi'), '時': ('と', 'to'), '下': ('した', 'shita'), '上': ('うえ', 'ue'), '中': ('なか', 'naka'),
    'あ': ('', 'a'), 'い': ('', 'i'), 'う': ('', 'u'), 'え': ('', 'e'), 'け': ('', 'ke'), 'れ': ('', 're'), 'ぞ': ('', 'zo'), 'て': ('', 'te'), 'で': ('', 'de'), 'ど': ('', 'do'), 'だ': ('', 'da'), 'こ': ('', 'ko'), 'ろ': ('', 'ro'), 'べ': ('', 'be'),
    'き': ('', 'ki'), 'つ': ('', 'tsu'), 'ち': ('', 'chi'), 'す': ('', 'su'), 'ッ': ('', 'ッ'), 'ー': ('', 'chōonpu'), 'へや': ('', 'heya'), 'だいどころ': ('', 'daidokoro'), 'まど': ('', 'mado'), 'つくえ': ('', 'tsukue'), 'いす': ('', 'isu'), 'ベッド': ('', 'beddo'), 'テレビ': ('', 'terebi'),
    'とけい': ('', 'tokei'), 'にわ': ('', 'niwa'), 'うえ': ('', 'ue'), 'した': ('', 'shita'), 'なか': ('', 'naka'), 'うしろ': ('', 'ushiro'), 'ひろい': ('', 'hiroi'), 'ねこ': ('', 'neko'), 'いぬ': ('', 'inu'), 'でんき': ('', 'denki'), 'てんき': ('', 'tenki'), 'れいぞうこ': ('', 'reizouko'),
    '冷蔵庫': ('れいぞうこ', 'reizouko'), '台所': ('だいどころ', 'daidokoro'), '部屋': ('へや', 'heya'), '時計': ('とけい', 'tokei'), '後ろ': ('うしろ', 'ushiro'), '広い': ('ひろい', 'hiroi'), '電気': ('でんき', 'denki'), '天気': ('てんき', 'tenki'),
    '机の': ('つくえの', 'tsukue no'), '本': ('ほん', 'hon'), '外': ('そと', 'soto'), '隣': ('となり', 'tonari'), '家': ('いえ', 'ie'), '母': ('はは', 'haha'), '私': ('わたし', 'watashi'), '白い': ('しろい', 'shiroi'), 'べ': ('', 'be'), 'ど': ('', 'do'), 'ぞう': ('', 'zou'), 'せまい': ('', 'semai'), '狭い': ('せまい', 'semai'), 'と': ('', 'to'), 'とても': ('', 'totemo'), 'まい': ('', 'mai'), 'まえ': ('', 'mae'), 'も': ('', 'mo'), 'や': ('', 'ya'), 'よ': ('', 'yo'), 'わ': ('', 'wa'), 'テーブル': ('', 'teeburu'), 'ド': ('', 'do'), 'ブル': ('', 'buru'), 'ベド': ('', 'bedo'), 'ル': ('', 'ru'), '子': ('こ', 'ko'), '椅子': ('いす', 'isu'), 'れい': ('', 'rei'), 'けい': ('', 'kei'), 'だい': ('', 'dai'),
})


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
            {'t': 'html', 'html': '<h3 lang="id">15 kata tema “Rumah dan kamar” (+3 kata tambahan)</h3><p class="instr" lang="id">Tema sama dengan Listening 40 dan Grammar+Writing 39 hari ini. 15 kata inti: 部屋, 台所, 窓, 机, いす, ベッド, テレビ, 時計, 庭, 上, 下, 中, 後ろ, 広い, 猫. Tiga kartu terakhir (犬, 電気, 冷蔵庫) adalah kata tambahan. Kanji di luar 79 kanji N5 (部, 屋, 台, 所, 窓, 机, 計, 庭, 広, 猫, 犬, 冷, 蔵, 庫) diberi furigana di atas; romaji selalu tampil di bawah setiap teks Jepang. Warna tiap kata sama di tulisan, bacaan, arti, dan contoh.</p><div class="vcs">' + cards() + '</div>'},
            {'t': 'html', 'html': form_table()}]},
        {'id': 'pilihan', 'label': '2 · Pilihan ganda', 'blocks': [mcq_vocab()]},
        {'id': 'isian', 'label': '3 · Isian', 'blocks': [fills()]},
        {'id': 'lafal', 'label': '4 · Pelafalan', 'blocks': [{'t': 'html', 'html': fitur_table()}, b1, b2, pron_mcq()]},
    ]}
    data['ro'] = ro_dict()
    shell = ROOT + '/vocab-9/2026-12/vocab-9_kamis_3_12_2026.html'
    sub = 'Fase 1, Kamis 24 Desember 2026. 15 kata tema rumah dan kamar (sama dengan Listening 40 hari ini) plus 3 kata tambahan, pilihan ganda, isian, dan bagian Pelafalan dengan audio “dengar lalu tirukan”.'
    how = ['Mulai dari tab Kartu: baca kata, bacaan, dan contoh. Furigana (kana di atas kanji) bisa dimatikan; romaji di bawah setiap teks Jepang selalu tampil. Terjemahan menyembunyikan arti Indonesia. Warna kata tetap.',
           'Kerjakan Pilihan ganda dan Isian. Setiap jawaban salah dibahas: kenapa salah, jawaban benar, contoh, dan tip.',
           'Buka tab Pelafalan: putar audio, tirukan keras-keras, lalu centang daftar periksa. Daftar itu penilaian mandiri, bukan penilaian suara otomatis.']
    footer = ('Sumber/acuan: kosakata JLPT N5 (batas kata dan kanji memakai daftar Tanos; bacaan dicek dengan pyopenjtalk dan Tanos; 犬, 電気, dan 冷蔵庫 ditandai tambahan di luar 15 kata inti). '
              'Tidak ada data yang disalin langsung dari JMdict/Tanos ke halaman. Audio: VOICEVOX:春日部つむぎ (Kasukabe Tsumugi). Kelas dibuat dengan bantuan Claude.')
    shell_data_page(shell, OUT, 'Vocab 39 · Jepang JLPT N5 · Rumah dan Kamar', 'Vocab 39: Jepang JLPT N5 · Rumah dan Kamar', sub, how, footer, data)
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
