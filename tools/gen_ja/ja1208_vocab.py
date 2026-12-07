"""Bangun Vocab-15 Jepang N5 (Selasa 8 Des 2026): Makan dan Minum. Shell = vocab-9 (Jepang), diberi furigana atas + romaji bawah selalu tampil."""
import sys, os, re
sys.path.insert(0, os.path.dirname(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'gen_zh'))
import zhlib
from zhlib import shell_data_page, HL_CSS
from jalib8 import JA8_CSS, Sent8
from jaann import ANN_JS, ANN_CSS
from ja1208_v_data import *
ROOT = '/home/claude/vocab-1'
OUT = ROOT + '/vocab-15/2026-12/vocab-15_selasa_8_12_2026.html'
SHORT = {'レストラン': 'restoran', 'コンビニ': 'minimarket (konbini)', 'メニュー': 'menu', 'ごはん': 'nasi; makanan', '水': 'air', 'お茶': 'teh', 'コーヒー': 'kopi', 'パン': 'roti', '卵': 'telur',
         '魚': 'ikan', '肉': 'daging', 'おいしい': 'enak', '食べます': 'makan', '飲みます': 'minum', 'ください': 'tolong beri saya', 'いくら': 'berapa (harga)', 'ひとつ': 'satu buah', 'ふたつ': 'dua buah'}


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
        tam = ' <span class="chip" style="font-size:.7rem;padding:1px 8px">tambahan</span>' if sf in ('コンビニ', 'メニュー', '肉', 'いくら', 'ひとつ', 'ふたつ') else ''
        h += ('<div class="vc"><div class="vh">%s</div><div class="vb"><p><b><span class="hw w%d">%s</span></b> <span class="ir" lang="id">(%s)</span>%s</p>'
              '<p class="exl2">%s<br><span class="ir tr" lang="id">%s</span></p><p class="cn" lang="id">%s</p></div></div>') % (gl(sf), col(sf), ar, cls, tam, S(dsl).glyph(), S(dsl).tr(tr), note)
    return h


def form_table():
    rows = [
     (S('私 は ごはん|gohan を 食べます|たべます|tabemasu 。'), 'Formal: bentuk ます (sopan, untuk tamu, guru, orang baru)', S('ごはん|gohan 食べる|たべる|taberu 。'), 'Sehari-hari: bentuk kamus 食べる (ke teman/keluarga); わたし dan を sering dihilangkan'),
     (S('おいしい|oishii です 。'), 'Formal: ditambah です', S('おいしい|oishii ！'), 'Sehari-hari: seruan spontan, です dihilangkan'),
     (S('お茶|おちゃ|ocha を 飲みます|のみます|nomimasu か 。'), 'Formal: menawari dengan sopan (“Apakah Anda minum teh?”)', S('お茶|おちゃ|ocha 飲む|のむ|nomu ？'), 'Sehari-hari: ke teman (“Mau teh?”), naik di akhir'),
    ]
    r = ''.join('<tr><td>%s<br><span class="ir" lang="id">%s</span></td><td>%s<br><span class="ir" lang="id">%s</span></td></tr>' % (a.glyph(), an, b.glyph(), bn) for a, an, b, bn in rows)
    return '<h3 lang="id">Formal dan sehari-hari</h3><p class="instr" lang="id">Pasangan ungkapan makan dan minum: bentuk sopan dan ucapan santai. Bentuk 食べる dan 飲む (bentuk kamus) baru dipelajari nanti; di sini hanya perkenalan.</p><div class="tw"><table><thead><tr><th>Formal</th><th>Sehari-hari</th></tr></thead><tbody>%s</tbody></table></div>' % r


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
    o, w = arti_q('水', ['お茶', 'コーヒー', 'パン'], 0)
    add('Apa arti %s?' % gl('水'), [SHORT[x] for x in o], 0, w, '水 みず = air. Minuman lain hari ini: お茶 (teh) dan コーヒー (kopi).')
    o, w = arti_q('卵', ['魚', '肉', 'パン'], 2)
    add('Apa arti %s?' % gl('卵'), [SHORT[x] for x in o], 2, w, '卵 たまご = telur. Lauk lain: 魚 (ikan), 肉 (daging).')
    o, w = hz_q('肉', 'daging', ['魚', '卵', 'ごはん'], 0)
    add('Kata Jepang untuk “daging” adalah …', [gl(x) for x in o], 0, w, '肉 にく = daging; 魚 さかな = ikan. Dua-duanya ditulis dengan kanji di luar N5 sehingga diberi furigana.')
    o, w = hz_q('パン', 'roti', ['ごはん', 'メニュー', 'コンビニ'], 2)
    add('Kata Jepang untuk “roti” adalah …', [gl(x) for x in o], 2, w, 'パン (pan) = roti; ごはん = nasi. Sarapan Jepang bisa パン atau ごはん.')
    o, w = hz_q('飲みます', 'minum', ['食べます', 'ください', 'おいしい'], 1)
    add('Kata kerja untuk “minum” adalah …', [gl(x) for x in o], 1, w, '飲みます + minuman (お茶, コーヒー, 水); 食べます + makanan (パン, ごはん, 肉).')
    o, w = hz_q('おいしい', 'enak', ['レストラン', 'いくら', 'ください'], 0)
    add('Kata sifat untuk “enak” (rasa) adalah …', [gl(x) for x in o], 0, w, 'おいしい (oishii) = enak; bentuk sopan: おいしいです.')
    # kolokasi
    s1 = S('私 は ___|＿ を 食べます|たべます|tabemasu 。')
    why = ['{お茶:お茶 (ocha)} adalah minuman, jadi kata kerjanya 飲みます, bukan 食べます. ' + ex(S('私 は お茶|おちゃ|ocha を 飲みます|のみます|nomimasu 。'), '{私:Aku} {飲みます:minum} {お茶:teh}.'),
           '{コーヒー:コーヒー (koohii)} adalah minuman: 飲みます. ' + ex(S('コーヒー|koohii を 飲みます|のみます|nomimasu 。'), '{飲みます:Minum} {コーヒー:kopi}.'),
           'Benar. {パン:パン (pan)} adalah makanan: パンを食べます. ' + ex(S('パン|pan を 食べます|たべます|tabemasu 。'), '{食べます:Makan} {パン:roti}.'),
           '{水:水 (mizu)} diminum: 水を飲みます, bukan 食べます. ' + ex(S('私 は 水|みず|mizu を 飲みます|のみます|nomimasu 。'), '{私:Aku} {飲みます:minum} {水:air}.')]
    add('Lengkapi: %s “Aku makan …”' % s1.glyph(), [gl(x) for x in ['お茶', 'コーヒー', 'パン', '水']], 2, [kw(x) for x in why], 'Pasangan tetap: 食べます + makanan, 飲みます + minuman.')
    s2 = S('私 は ___|＿ を 飲みます|のみます|nomimasu 。')
    why = ['{パン:パン (pan)} dimakan: 食べます, bukan 飲みます. ' + ex(S('パン|pan を 食べます|たべます|tabemasu 。'), '{食べます:Makan} {パン:roti}.'),
           '{卵:卵 (たまご)} dimakan: 食べます. ' + ex(S('私 は 卵|たまご|tamago を 食べます|たべます|tabemasu 。'), '{私:Aku} {食べます:makan} {卵:telur}.'),
           'Benar. {コーヒー:コーヒー (koohii)} diminum: コーヒーを飲みます. ' + ex(S('コーヒー|koohii を 飲みます|のみます|nomimasu 。'), '{飲みます:Minum} {コーヒー:kopi}.'),
           '{ごはん:ごはん (gohan)} dimakan: ごはんを食べます. ' + ex(S('私 は ごはん|gohan を 食べます|たべます|tabemasu 。'), '{私:Aku} {食べます:makan} {ごはん:nasi}.')]
    add('Lengkapi: %s “Aku minum …”' % s2.glyph(), [gl(x) for x in ['パン', '卵', 'コーヒー', 'ごはん']], 2, [kw(x) for x in why], '飲みます hanya untuk cairan: 水, お茶, コーヒー.')
    why = ['Benar. {ください:ください (kudasai)} = “tolong beri saya”, dipakai meminta sesuatu: benda + を + ください. ' + ex_for('ください'),
           '{食べます:食べます (tabemasu)} = makan, bukan meminta. ' + ex_for('食べます'),
           '{いくら:いくら (ikura)} = berapa harganya, bukan meminta. ' + ex_for('いくら'),
           '{おいしい:おいしい (oishii)} = enak, bukan meminta. ' + ex_for('おいしい')]
    qs2 = dict(q='Di restoran kamu mau meminta menu: %s. Kata mana yang berarti “tolong beri saya”?' % S('メニュー|menyuu を ___|＿ 。').glyph(), opts=[gl('ください'), gl('食べます'), gl('いくら'), gl('おいしい')], ans=0, why=[kw(x) for x in why], tip='Benda + を + ください. Tambahkan ひとつ/ふたつ untuk jumlah.')
    qs.append(qs2)
    o, w = arti_q('いくら', ['ひとつ', 'ふたつ', 'おいしい'], 1)
    add('Kata apa yang dipakai untuk menanyakan harga: %s?' % S('コーヒー|koohii は ___|＿ ですか|desuka 。').glyph().replace('___', '＿'), [gl(x) for x in o], 1, [kw(x.replace('bukan %s' % SHORT['いくら'], 'bukan kata tanya harga')) for x in w], 'いくら = berapa (harga). ひとつ/ふたつ = jumlah benda.')
    return dict(t='mcq', title='Pilihan ganda: kosakata makan dan minum', instr='Pilih satu jawaban. Pembahasan muncul setelah menjawab.', qs=qs)


def fills():
    qs = []
    def add(dsl, hint, ans, show, e, tip):
        qs.append(dict(q=S(dsl).glyph(), ans=ans, show=show, e=kw(e), hint=hint, tip=tip))
    add('私 は ___| を 飲みます|のみます|nomimasu 。', 'teh; kana, romaji, atau kanji', ['おちゃ', 'ocha', 'お茶'], 'おちゃ ocha (お茶)', '“Teh” = {お茶:お茶}. ' + ex(S('私 は お茶|おちゃ|ocha を 飲みます|のみます|nomimasu 。'), '{私:Aku} {飲みます:minum} {お茶:teh}.'), '飲みます untuk minuman: お茶, 水, コーヒー.')
    add('___| を ください|kudasai 。', 'air; kana, romaji, atau kanji', ['みず', 'mizu', '水'], 'みず mizu (水)', '“Air” = {水:水}. ' + ex(S('水|みず|mizu を ください|kudasai 。'), '{ください:Tolong beri saya} {水:air}.'), '水 (mizu) bukan 氷 (koori, es).')
    add('___| を 食べます|たべます|tabemasu 。', 'roti; kana atau romaji', ['パン', 'pan'], 'パン pan', '“Roti” = {パン:パン}. ' + ex(S('パン|pan を 食べます|たべます|tabemasu 。'), '{食べます:Makan} {パン:roti}.'), 'Katakana: パン, bukan ぱん.')
    add('ごはん|gohan は ___| です 。', 'enak; kana atau romaji', ['おいしい', 'oishii', 'oishi'], 'おいしい oishii', '“Enak” = {おいしい:おいしい}. ' + ex(S('ごはん|gohan は おいしい|oishii です 。'), '{ごはん:Nasinya} {おいしい:enak}.'), 'おいしい berakhir dengan い; ii = vokal panjang.')
    add('コーヒー|koohii は ___| ですか|desuka 。', 'berapa (harga); kana atau romaji', ['いくら', 'ikura'], 'いくら ikura', '“Berapa harga” = {いくら:いくら}. ' + ex(S('コーヒー|koohii は いくら|ikura です か|ka 。'), '{コーヒー:Kopi} {いくら:berapa} harganya?'), 'いくら menanyakan harga; です か di akhir menjadikannya pertanyaan.')
    add('卵|たまご|tamago を ___| ください|kudasai 。', 'dua buah; kana atau romaji', ['ふたつ', 'futatsu'], 'ふたつ futatsu', '“Dua buah” = {ふたつ:ふたつ}. ' + ex(S('卵|たまご|tamago を ふたつ|futatsu ください|kudasai 。'), '{ください:Tolong beri saya} {卵:telur} {ふたつ:dua butir}.'), 'ひとつ = 1, ふたつ = 2 (penghitung benda).')
    for q in qs: q['q'] = q['q']
    return dict(t='fill', title='Isian', instr='Ketik jawaban lalu tekan Periksa. Kana, romaji, atau kanji diterima.', qs=qs)


def fitur_table():
    rows = ''
    for n, (t, nar, exs, note) in enumerate(FITUR, 1):
        cells = '<br>'.join(W(e).glyph() for e in exs)
        rows += '<tr><td>%s</td><td>%s</td><td lang="id">%s<br><audio controls preload="metadata" src="audio/v15-ja-fitur%d.mp3" style="width:100%%;margin-top:6px"></audio><a class="dl" href="audio/v15-ja-fitur%d.mp3" download>Unduh mp3</a></td></tr>' % (t, cells, note, n, n)
    return ('<h3 lang="id">Bunyi dan tekanan yang perlu dijaga</h3><p class="instr" lang="id">Tiap baris punya audio contoh cara ngomongnya: dengarkan, lalu tirukan saat jeda.</p>'
            '<div class="tw"><table><thead><tr><th>Fitur</th><th>Contoh hari ini</th><th>Catatan dan audio</th></tr></thead><tbody>%s</tbody></table></div>'
            '<p class="instr" lang="id">Pasangan yang paling sering tertukar hari ini: ひとつ dan ふたつ, 食べます dan 飲みます, serta ごはん dan パン (akhiran ん). Latihan ada di bawah.</p>') % rows


def rd_item(sf):
    v = VD[sf]; ro = v[2] if v[1] == sf or not re.search(r'[一-鿿]', sf) else '%s (%s)' % (v[2], v[1])
    return [sf, ro, SHORT[sf], col(sf)]


def pron_blocks():
    items = [dict(w='Semua kata berurutan', m='listen and repeat penuh', n='Satu file: tiap kata dan kalimat contohnya, lalu jeda untuk menirukan.', a='audio/v15-ja-semua.mp3')]
    for i, v in enumerate(V, 1):
        sf = v[0]
        items.append(dict(w=W(sf).glyph(), m=SHORT[sf], rd=[rd_item(sf)], n=v[7], a='audio/v15-ja-w%02d.mp3' % i))
    b1 = dict(t='pron', title='Dengar lalu tirukan: 15 kata + 3 kata tambahan', instr='Setiap audio: kata, jeda, kalimat contoh, jeda untuk menirukan, lalu kata sekali lagi. Putar ulang sesukamu.', items=items)
    pit = []
    for n, (t, its, nt) in enumerate(PAIRS, 1):
        w = '<br>'.join(W(e).glyph() for e in its)
        pit.append(dict(w=w, m=t, rd=[rd_item(e) for e in its], n=nt + ' Tiap kata diikuti kalimat pendek.', a='audio/v15-ja-pair%d.mp3' % n))
    chk = ['Saya mengucap コーヒー dan メニュー dengan vokal panjang (dua ketukan penuh).',
           'Saya mengucap ん di ごはん, パン, dan レストラン sebagai satu ketukan penuh tanpa vokal tambahan.',
           'Saya mengucap つ di ひとつ dan ふたつ sebagai “tsu”, bukan “tu”.',
           'Saya meniru turun-naik nada ごはん (tinggi lalu turun) dan コーヒー (naik, lalu turun di akhir).',
           'Saya bisa mengucap 私はごはんを食べます dan コーヒーを飲みます dengan lancar tanpa melihat teks.']
    b2 = dict(t='pron', title='Pasangan bunyi mirip dan sering tertukar', instr='Dengarkan perbedaannya, lalu tirukan.', items=pit, check=chk)
    return b1, b2


def pron_mcq():
    qs = []
    def add(q, opts, ans, why, tip): qs.append(dict(q=q, opts=opts, ans=ans, why=[kw(w) for w in why], tip=tip))
    add('Berapa ketukan (mora) %s?' % gl('コーヒー'), ['2 ketukan (ko-hi)', '3 ketukan (ko-hi-i)', '4 ketukan (ko-o-hi-i)', '5 ketukan'], 2,
        ['Itu menghitung ー dan ー sebagai satu. Tiap ー menambah satu ketukan penuh. ' + ex_for('コーヒー'),
         'Itu hanya menghitung satu ー. コーヒー punya dua vokal panjang (ko-o dan hi-i). ' + ex_for('コーヒー'),
         'Benar. コーヒー = ko + ー + hi + ー = 4 ketukan; tiap ー adalah ketukan sendiri. ' + ex_for('コーヒー'),
         'Terlalu banyak: コーヒー hanya punya 4 ketukan (ko, ー, hi, ー). ' + ex_for('コーヒー')], 'ー menandai vokal sebelumnya ditahan satu ketukan lagi (koo-hii).')
    add('Bunyi %s pada %s (hitotsu) dibaca …' % (gl('ひとつ').replace('', ''), '“つ”') if False else 'Bunyi “つ” pada %s dibaca …' % gl('ひとつ'), ['tu', 'tsu', 'chu', 'su'], 1,
        ['つ bukan “tu”: bunyinya ts + u. ' + ex_for('ひとつ'), 'Benar. つ = tsu (ujung lidah menyentuh gigi lalu bunyi s). ' + ex_for('ひとつ'), 'chu adalah bunyi ち (chi) atau ちゅ, bukan つ. ' + ex_for('ひとつ'), 'su adalah す (di tabemasu). つ berbeda: ts. ' + ex_for('ひとつ')], 'つ = tsu. す = su. Dua huruf berbeda.')
    add('Bagaimana ん pada %s (gohan) dibaca?' % gl('ごはん'), ['Dibuang, hanya go-ha', 'Ketukan sendiri: “n” yang ditahan satu ketukan', 'Ditambah vokal: go-ha-no', 'Dua ketukan penuh: go-ha-nn'], 1,
        ['ん bukan dibuang; tanpa ん artinya berbeda dan ketukan hilang. ' + ex_for('ごはん'), 'Benar. ん = satu ketukan penuh, mulut tetap tertutup ke “n”. ' + ex_for('ごはん'), 'Jangan menambah vokal: gohan, bukan gohano. ' + ex_for('ごはん'), 'ん hanya satu ketukan, bukan dua. ' + ex_for('ごはん')], 'ご-は-ん = 3 ketukan sama panjang.')
    add('Pola nada %s (gohan) yang wajar adalah …' % gl('ごはん'), ['rendah lalu naik terus', 'tinggi lalu turun (go↘han)', 'datar semuanya', 'turun lalu naik'], 1,
        ['ごはん tidak naik terus di akhir. ' + ex_for('ごはん'), 'Benar. ごはん: ご tinggi, lalu は dan ん turun (accent pada ketukan pertama). ' + ex_for('ごはん'), 'Jepang jarang datar semua pada kata seperti ごはん; ada turun nada. ' + ex_for('ごはん'), 'Urutan turun-naik terbalik. ごはん dimulai tinggi, bukan rendah. ' + ex_for('ごはん')], 'Dengarkan audio ごはん dan パン: sama-sama tinggi di ketukan pertama, lalu turun.')
    return dict(t='mcq', title='Pilihan ganda: pelafalan', instr='Pilih satu jawaban. Pembahasan muncul setelah menjawab.', qs=qs)


EXTRA = {'い': ('', 'i'), 'ぎ': ('', 'gi'), 'ご': ('', 'go'), 'ゅ': ('', 'yu'), 'ュ': ('', 'yu'), 'ニュ': ('', 'nyu'), 'メニュ': ('', 'menyu'), 'むぎ': ('', 'mugi'),
         '茶': ('ちゃ', 'cha'), '食': ('た', 'ta'), '飲': ('の', 'no'), '春日部つむぎ': ('かすかべつむぎ', 'Kasukabe Tsumugi'), 'ん': ('', 'n'), 'ー': ('', 'chōonpu'), 'す': ('', 'su'), 'く': ('', 'ku'), 'つ': ('', 'tsu'), 'ふ': ('', 'fu'), 'ち': ('', 'chi'), 'ひ': ('', 'hi'), 'ます': ('', 'masu'), 'です': ('', 'desu'), 'を': ('', 'o'), 'は': ('', 'wa'),
         'お': ('', 'o'), 'あさごはん': ('', 'asagohan'), '牛肉': ('ぎゅうにく', 'gyuuniku'), '食べる': ('たべる', 'taberu'), '飲む': ('のむ', 'nomu'), '氷': ('こおり', 'koori'), 'ぱん': ('', 'pan'),
         'コンビニエンスストア': ('', 'konbiniensu sutoa'), 'おみず': ('', 'omizu'), 'わたし': ('', 'watashi'), 'おねがいします': ('', 'onegaishimasu'), '私': ('わたし', 'watashi'),
         '食べます': ('たべます', 'tabemasu'), 'ご飯': ('ごはん', 'gohan'), '御飯': ('ごはん', 'gohan'), 'ごはん': ('', 'gohan'), 'ひとつ': ('', 'hitotsu'), 'ふたつ': ('', 'futatsu'),
         'コーヒー': ('', 'koohii'), 'こうひ': ('', 'koohi'), 'さかな': ('', 'sakana'), '飲みます': ('のみます', 'nomimasu'), '午前': ('ごぜん', 'gozen'), '七時': ('しちじ', 'shichiji')}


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
            {'t': 'html', 'html': '<h3 lang="id">15 kata tema “Makan dan minum” (+3 kata tambahan)</h3><p class="instr" lang="id">Tema sama dengan Listening 16 dan Grammar+Writing 15 hari ini. 15 kata inti: レストラン, コンビニ, メニュー, ごはん, 水, お茶, コーヒー, パン, 卵, 魚, 肉, おいしい, 食べます, 飲みます, ください. Tiga kartu terakhir (いくら, ひとつ, ふたつ) adalah kata tambahan untuk memesan; コンビニ, メニュー, dan 肉 juga bertanda tambahan karena tidak ada di daftar Tanos N5 (bentuk 肉 saja). Kanji di luar 79 kanji N5 (魚, 肉, 卵, お茶, 飲みます) diberi furigana di atas; romaji selalu tampil di bawah setiap teks Jepang. Warna tiap kata sama di tulisan, bacaan, arti, dan contoh.</p><div class="vcs">' + cards() + '</div>'},
            {'t': 'html', 'html': form_table()}]},
        {'id': 'pilihan', 'label': '2 · Pilihan ganda', 'blocks': [mcq_vocab()]},
        {'id': 'isian', 'label': '3 · Isian', 'blocks': [fills()]},
        {'id': 'lafal', 'label': '4 · Pelafalan', 'blocks': [{'t': 'html', 'html': fitur_table()}, b1, b2, pron_mcq()]},
    ]}
    data['ro'] = ro_dict()
    shell = ROOT + '/vocab-9/2026-12/vocab-9_kamis_3_12_2026.html'
    sub = 'Fase 1, Selasa 8 Desember 2026. 15 kata tema makan dan minum (sama dengan Listening 16 hari ini) plus 3 kata tambahan, pilihan ganda, isian, dan bagian Pelafalan dengan audio “dengar lalu tirukan”.'
    how = ['Mulai dari tab Kartu: baca kata, bacaan, dan contoh. Furigana (kana di atas kanji) bisa dimatikan; romaji di bawah setiap teks Jepang selalu tampil. Terjemahan menyembunyikan arti Indonesia. Warna kata tetap.',
           'Kerjakan Pilihan ganda dan Isian. Setiap jawaban salah dibahas: kenapa salah, jawaban benar, contoh, dan tip.',
           'Buka tab Pelafalan: putar audio, tirukan keras-keras, lalu centang daftar periksa. Daftar itu penilaian mandiri, bukan penilaian suara otomatis.']
    footer = ('Sumber/acuan: kosakata JLPT N5 (batas kata dan kanji memakai daftar Tanos; bacaan dicek dengan pyopenjtalk dan Tanos; Tanos tidak memuat コンビニ, メニュー, dan 肉 sebagai entri tersendiri, jadi ketiganya ditandai tambahan). '
              'Tidak ada data yang disalin langsung dari JMdict/Tanos ke halaman. Audio: VOICEVOX:春日部つむぎ (Kasukabe Tsumugi). Kelas dibuat dengan bantuan Claude.')
    shell_data_page(shell, OUT, 'Vocab 15 · Jepang JLPT N5 · Makan dan Minum', 'Vocab 15: Jepang JLPT N5 · Makan dan Minum', sub, how, footer, data)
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
