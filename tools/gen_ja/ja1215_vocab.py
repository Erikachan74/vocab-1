"""Bangun Vocab-25 Jepang N5 (Selasa 15 Des 2026): Hobi dan Waktu Luang. Shell = vocab-9 (Jepang), furigana atas + romaji bawah selalu tampil."""
import sys, os, re
sys.path.insert(0, os.path.dirname(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'gen_zh'))
import zhlib
from zhlib import shell_data_page, HL_CSS
from jalib8 import JA8_CSS, Sent8
from jaann import ANN_JS, ANN_CSS
from ja1215_v_data import *
ROOT = '/home/claude/vocab-1'
OUT = ROOT + '/vocab-25/2026-12/vocab-25_selasa_15_12_2026.html'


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
     (S('私 は 写真|しゃしん|shashin が 好き|すき|suki です 。'), 'Formal: bentuk です (sopan, untuk orang baru atau atasan)', S('写真|しゃしん|shashin 、 好き|すき|suki ！'), 'Sehari-hari: seruan singkat, partikel が dan です dihilangkan'),
     (S('日曜日 に 映画|えいが|eiga を 見ません|みません|mimasen か 。'), 'Formal: mengajak dengan ませんか (sopan)', S('日曜日 、 映画|えいが|eiga 見る|みる|miru ？'), 'Sehari-hari: ke teman, bentuk kamus 見る dan nada naik. Bentuk 見る baru perkenalan'),
     (S('ゆか さん は 歌|うた|uta が 上手|じょうず|jouzu です ね 。'), 'Formal: memuji dengan です ね', S('歌|うた|uta 、 上手|じょうず|jouzu ！'), 'Sehari-hari: pujian singkat tanpa です'),
    ]
    r = ''.join('<tr><td>%s<br><span class="ir" lang="id">%s</span></td><td>%s<br><span class="ir" lang="id">%s</span></td></tr>' % (a.glyph(), an, b.glyph(), bn) for a, an, b, bn in rows)
    return '<h3 lang="id">Formal dan sehari-hari</h3><p class="instr" lang="id">Pasangan ungkapan tentang hobi: bentuk sopan dan ucapan santai.</p><div class="tw"><table><thead><tr><th>Formal</th><th>Sehari-hari</th></tr></thead><tbody>%s</tbody></table></div>' % r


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
    o, w = arti_q('写真', ['映画', '音楽', '料理'], 0)
    add('Apa arti %s?' % gl('写真'), [SHORT[x] for x in o], 0, w, '写真 しゃしん = foto. 映画 = film; 音楽 = musik; 料理 = masakan.')
    o, w = arti_q('公園', ['映画', '毎週', '料理'], 2)
    add('Apa arti %s?' % gl('公園'), [SHORT[x] for x in o], 2, w, '公園 こうえん = taman. Tempat kegiatan: 公園で 走ります.')
    o, w = arti_q('下手', ['上手', '好き', '歌'], 1)
    add('Apa arti %s?' % gl('下手'), [SHORT[x] for x in o], 1, w, '下手 へた = kurang pandai; lawannya 上手 じょうず = pandai.')
    o, w = arti_q('毎週', ['公園', '走ります', '歌'], 3)
    add('Apa arti %s?' % gl('毎週'), [SHORT[x] for x in o], 3, w, '毎週 まいしゅう = setiap minggu (tanpa に).')
    o, w = hz_q('走ります', 'berlari', ['泳ぎます', '読みます', '弾きます'], 0)
    add('Kata kerja untuk “berlari” adalah …', [gl(x) for x in o], 0, w, '走ります はしります = berlari; 泳ぎます およぎます = berenang.')
    o, w = hz_q('泳ぎます', 'berenang', ['走ります', '歌います', '読みます'], 2)
    add('Kata kerja untuk “berenang” adalah …', [gl(x) for x in o], 2, w, '泳ぎます およぎます = berenang. Tempat: プールで 泳ぎます.')
    o, w = hz_q('歌います', 'bernyanyi', ['弾きます', '読みます', '歌'], 1)
    add('Kata kerja untuk “bernyanyi” adalah …', [gl(x) for x in o], 1, w, '歌います = bernyanyi (kata kerja); 歌 = lagu (kata benda).')
    o, w = hz_q('上手', 'pandai', ['下手', '好き', '楽しい'], 3)
    add('Kata Jepang untuk “pandai” adalah …', [gl(x) for x in o], 3, w, '上手 じょうず = pandai; 下手 へた = kurang pandai; 好き = suka.')
    why = ['{走ります:走ります (hashirimasu)} = berlari; gitar tidak “dilari”. ' + ex_for('走ります'),
           '{泳ぎます:泳ぎます (oyogimasu)} = berenang; gitar tidak bisa “direnangi”. ' + ex_for('泳ぎます'),
           '{読みます:読みます (yomimasu)} = membaca; yang dibaca adalah buku. ' + ex_for('読みます'),
           'Benar. {弾きます:弾きます (hikimasu)} = memainkan alat musik: ギターを 弾きます. ' + ex_for('弾きます')]
    add('Kamu memainkan gitar: %s' % S('ギター|gitaa を ___|＿ 。').glyph(), [gl(x) for x in ['走ります', '泳ぎます', '読みます', '弾きます']], 3, [kw(x) for x in why], 'ギターを 弾きます = memainkan gitar.')
    why = ['Benar. {泳ぎます:泳ぎます (oyogimasu)} = berenang: プールで 泳ぎます. ' + ex_for('泳ぎます'),
           '{弾きます:弾きます (hikimasu)} = memainkan alat musik, bukan kegiatan di kolam renang. ' + ex_for('弾きます'),
           '{歌います:歌います (utaimasu)} = bernyanyi; kolam renang bukan tempat bernyanyi. ' + ex_for('歌います'),
           '{読みます:読みます (yomimasu)} = membaca buku. ' + ex_for('読みます')]
    add('Di kolam renang kamu berenang: %s' % S('プール|puuru で ___|＿ 。').glyph(), [gl(x) for x in ['泳ぎます', '弾きます', '歌います', '読みます']], 0, [kw(x) for x in why], 'Tempat kegiatan + で + kata kerja.')
    why = ['{写真:写真 (shashin)} = foto; bukan sesuatu yang dibaca di rumah seperti buku. ' + ex_for('写真'),
           '{音楽:音楽 (ongaku)} = musik, bukan sesuatu yang dibaca. ' + ex_for('音楽'),
           '{映画:映画 (eiga)} = film; film ditonton, bukan dibaca. ' + ex_for('映画'),
           'Benar. {読みます:読みます (yomimasu)} berpasangan dengan 本: 本を 読みます. ' + ex_for('読みます')]
    add('Kamu membaca buku: %s' % S('本|ほん|hon を ___|＿ 。').glyph(), [gl(x) for x in ['写真', '音楽', '映画', '読みます']], 3, [kw(x) for x in why], '本を 読みます = membaca buku.')
    return dict(t='mcq', title='Pilihan ganda: kosakata hobi dan waktu luang', instr='Pilih satu jawaban. Pembahasan muncul setelah menjawab.', qs=qs)


def fills():
    qs = []
    def add(dsl, hint, ans, show, e, tip):
        qs.append(dict(q=S(dsl).glyph(), ans=ans, show=show, e=kw(e), hint=hint, tip=tip))
    add('私 は 写真|しゃしん|shashin が ___| です 。', 'suka; kana, romaji, atau kanji', ['すき', 'suki', '好き'], 'すき suki (好き)', '“Suka” = {好き:好き}. ' + ex_for('好き'), 'Hal yang disukai + が + 好き です.')
    add('母 は 料理|りょうり|ryouri が ___| です 。', 'pandai; kana, romaji, atau kanji', ['じょうず', 'jouzu', '上手'], 'じょうず jouzu (上手)', '“Pandai” = {上手:上手}. ' + ex_for('上手'), '上手 pandai; 下手 kurang pandai.')
    add('公園|こうえん|kouen で ___| 。', 'berlari (bentuk ます); kana, romaji, atau kanji', ['はしります', 'hashirimasu', '走ります'], 'はしります hashirimasu (走ります)', '“Berlari” = {走ります:走ります}. ' + ex_for('走ります'), '公園で 走ります: tempat + で.')
    add('プール|puuru で ___| 。', 'berenang (bentuk ます); kana, romaji, atau kanji', ['およぎます', 'oyogimasu', '泳ぎます'], 'およぎます oyogimasu (泳ぎます)', '“Berenang” = {泳ぎます:泳ぎます}. ' + ex_for('泳ぎます'), 'ぎ di tengah kata: o-yo-gi-ma-su.')
    add('___| を 弾きます|ひきます|hikimasu 。', 'gitar; katakana atau romaji', ['ギター', 'gitaa', 'ぎたー', 'gita'], 'ギター gitaa', '“Gitar” = {ギター:ギター}. ' + ex_for('ギター'), 'ギター dengan ー (vokal panjang): gi-ta-a.')
    add('本|ほん|hon を ___| 。', 'membaca (bentuk ます); kana, romaji, atau kanji', ['よみます', 'yomimasu', '読みます'], 'よみます yomimasu (読みます)', '“Membaca” = {読みます:読みます}. ' + ex_for('読みます'), '本を 読みます: buku + を.')
    return dict(t='fill', title='Isian', instr='Ketik jawaban lalu tekan Periksa. Kana, romaji, atau kanji diterima.', qs=qs)


def fitur_table():
    rows = ''
    for n, (t, nar, exs, note) in enumerate(FITUR, 1):
        cells = '<br>'.join(W(e).glyph() for e in exs)
        rows += '<tr><td>%s</td><td>%s</td><td lang="id">%s<br><audio controls preload="metadata" src="audio/v25-ja-fitur%d.mp3" style="width:100%%;margin-top:6px"></audio><a class="dl" href="audio/v25-ja-fitur%d.mp3" download>Unduh mp3</a></td></tr>' % (t, cells, note, n, n)
    return ('<h3 lang="id">Bunyi dan tekanan yang perlu dijaga</h3><p class="instr" lang="id">Tiap baris punya audio contoh cara ngomongnya: dengarkan, lalu tirukan saat jeda.</p>'
            '<div class="tw"><table><thead><tr><th>Fitur</th><th>Contoh hari ini</th><th>Catatan dan audio</th></tr></thead><tbody>%s</tbody></table></div>'
            '<p class="instr" lang="id">Pasangan yang paling sering tertukar hari ini: 上手 (jouzu) dan 下手 (heta), 歌 (uta) dan 歌います (utaimasu), 毎週 (maishuu) dan 先週 (senshuu), serta 読みます (yomimasu) dan 飲みます (nomimasu). Latihan ada di bawah.</p>') % rows


def rd_item(sf):
    v = VD[sf]; ro = v[2] if v[1] == sf or not re.search(r'[一-鿿]', sf) else '%s (%s)' % (v[2], v[1])
    return [sf, ro, SHORT[sf], col(sf)]


def pron_blocks():
    items = [dict(w='Semua kata berurutan', m='listen and repeat penuh', n='Satu file: tiap kata dan kalimat contohnya, lalu jeda untuk menirukan.', a='audio/v25-ja-semua.mp3')]
    for i, v in enumerate(V, 1):
        sf = v[0]
        items.append(dict(w=W(sf).glyph(), m=SHORT[sf], rd=[rd_item(sf)], n=v[7], a='audio/v25-ja-w%02d.mp3' % i))
    b1 = dict(t='pron', title='Dengar lalu tirukan: 15 kata + 3 kata tambahan', instr='Setiap audio: kata, jeda, kalimat contoh, jeda untuk menirukan, lalu kata sekali lagi. Putar ulang sesukamu.', items=items)
    pit = []
    for n, (t, its, nt) in enumerate(PAIRS, 1):
        w = '<br>'.join(W(e).glyph() for e in its)
        pit.append(dict(w=w, m=t, rd=[rd_item(e) for e in its], n=nt + ' Tiap kata diikuti kalimat pendek.', a='audio/v25-ja-pair%d.mp3' % n))
    chk = ['Saya mengucap 料理 (ryoori) dan 公園 (kou-en) dengan vokal panjang (dua ketukan penuh).',
           'Saya mengucap しゃ di 写真 (shashin) sebagai satu ketukan, bukan shi-ya.',
           'Saya mengucap ん di 音楽 (on-gaku) sebagai ketukan sendiri, seperti “ng” sebelum g.',
           'Saya meniru turun-naik nada 音楽 (naik lalu tinggi) dan 料理 (tinggi lalu turun).',
           'Saya bisa mengucap 公園で 走ります dan プールで 泳ぎます dengan lancar tanpa melihat teks.']
    b2 = dict(t='pron', title='Pasangan bunyi mirip dan sering tertukar', instr='Dengarkan perbedaannya, lalu tirukan.', items=pit, check=chk)
    return b1, b2


def pron_mcq():
    qs = []
    def add(q, opts, ans, why, tip): qs.append(dict(q=q, opts=opts, ans=ans, why=[kw(w) for w in why], tip=tip))
    add('Berapa ketukan (mora) %s?' % gl('写真'), ['2 ketukan', '3 ketukan (しゃ, し, ん)', '4 ketukan', '5 ketukan'], 1,
        ['Itu mengabaikan ん; ん adalah ketukan tersendiri. ' + ex_for('写真'),
         'Benar. しゃ (1) + し (1) + ん (1) = 3 ketukan; ゃ kecil menyatu dengan し. ' + ex_for('写真'),
         'Terlalu banyak: ゃ kecil tidak dihitung sebagai ketukan terpisah. ' + ex_for('写真'),
         'Terlalu banyak: しゃしん hanya tiga ketukan. ' + ex_for('写真')], 'Ketukan = jumlah kana (ゃゅょ tidak dihitung terpisah, ん dihitung).')
    add('Bagaimana %s dibaca?' % gl('公園'), ['ko-en (o pendek, tiga ketukan)', 'koo-en (ko ditahan dua ketukan, lalu e, n)', 'ku-en', 'kon-en'], 1,
        ['こう bukan o pendek; う dibaca memanjangkan o. ' + ex_for('公園'),
         'Benar. こう dibaca “koo”: o ditahan dua ketukan, lalu え, ん: koo-en (4 ketukan). ' + ex_for('公園'),
         'Tidak ada bunyi “ku”; う memanjangkan o, bukan bunyi u yang jelas. ' + ex_for('公園'),
         'Tidak ada ん setelah こ; yang ada う. ' + ex_for('公園')], 'おう dan おお sama-sama dibaca “oo” panjang.')
    add('Bagaimana %s dibaca?' % gl('料理'), ['ryo-ri (tanpa う)', 'ryoo-ri (りょう = ryo + o, panjang)', 'ri-yo-u-ri', 'ryu-ri'], 1,
        ['う tidak boleh dibuang; ia memanjangkan o. ' + ex_for('料理'),
         'Benar. りょう = ryo + o (vokal panjang): ryoo-ri, 3 ketukan. ' + ex_for('料理'),
         'りょ satu ketukan dan う memanjangkannya; jangan dipecah ri-yo. ' + ex_for('料理'),
         'りょ bukan りゅ; りゅ dibaca ryu. ' + ex_for('料理')], 'りょう = ryoo (vokal panjang).')
    add('Bagaimana pola nada umum %s (りょうり)?' % gl('料理'), ['Rendah lalu naik dan tetap tinggi', 'Tinggi di りょ lalu turun', 'Datar tinggi dari awal sampai akhir', 'Rendah, tinggi, rendah'], 1,
        ['Itu pola 音楽 (naik lalu tetap tinggi), bukan 料理. ' + ex_for('音楽'),
         'Benar (standar Tokyo): 料理 turun setelah ketukan pertama: ryo↘ori. ' + ex_for('料理'),
         'Bukan pola datar; 料理 turun setelah りょ. ' + ex_for('料理'),
         'Pola itu milik kata dua ketukan seperti 歌 (u↗ta↘); 料理 mulai tinggi. ' + ex_for('歌')], 'Pola nada bisa berbeda sedikit antar daerah dan kamus.')
    return dict(t='mcq', title='Pilihan ganda: pelafalan', instr='Pilih satu jawaban. Pembahasan muncul setelah menjawab.', qs=qs)


EXTRA = {'い': ('', 'i'), 'ぎ': ('', 'gi'), 'ご': ('', 'go'), 'ゃ': ('', 'ya'), 'ゅ': ('', 'yu'), 'ょ': ('', 'yo'), 'しゃ': ('', 'sha'), 'ちゃ': ('', 'cha'), 'きょ': ('', 'kyo'), 'ん': ('', 'n'), 'ー': ('', 'chōonpu'), 'す': ('', 'su'), 'く': ('', 'ku'),
         'つ': ('', 'tsu'), 'ふ': ('', 'fu'), 'ち': ('', 'chi'), 'ひ': ('', 'hi'), 'ます': ('', 'masu'), 'です': ('', 'desu'), 'を': ('', 'o'), 'は': ('', 'wa'), 'に': ('', 'ni'), 'で': ('', 'de'), 'の': ('', 'no'), 'が': ('', 'ga'), 'か': ('', 'ka'), 'お': ('', 'o'),
         'わたし': ('', 'watashi'), '私': ('わたし', 'watashi'), '行きます': ('いきます', 'ikimasu'), '聞きます': ('ききます', 'kikimasu'), '聞く': ('きく', 'kiku'), '乗る': ('のる', 'noru'), '電話': ('でんわ', 'denwa'), 'でんわ': ('', 'denwa'),
         'こうばん': ('', 'kouban'), 'ぎんこう': ('', 'ginkou'), 'とおい': ('', 'tooi'), 'ゆうびんきょく': ('', 'yuubinkyoku'), 'きっぷ': ('', 'kippu'), 'まっすぐ': ('', 'massugu'), 'でんしゃ': ('', 'densha'),
         'あそこ': ('', 'asoko'), 'どこ': ('', 'doko'), 'ください': ('', 'kudasai'), 'すみません': ('', 'sumimasen'), 'ここ': ('', 'koko'), 'あります': ('', 'arimasu'), 'ばん': ('', 'ban'), 'こう': ('', 'kou'), 'おう': ('', 'oo'), 'おお': ('', 'oo'),
         'ぷ': ('', 'pu'), 'ぱ': ('', 'pa'), 'ば': ('', 'ba'), 'ぎん': ('', 'gin'), 'ぎんこう': ('', 'ginkou'), 'ましょう': ('', 'mashou'), '家': ('いえ', 'ie'), 'いえ': ('', 'ie'), '前': ('まえ', 'mae'), '食べます': ('たべます', 'tabemasu'),
         '春日部つむぎ': ('かすかべつむぎ', 'Kasukabe Tsumugi'), '手紙': ('てがみ', 'tegami'), '何': ('なに', 'nani'), '乗ります': ('のります', 'norimasu'), '降ります': ('おります', 'orimasu'), '曲がります': ('まがります', 'magarimasu'),
         '切符': ('きっぷ', 'kippu'), 'ふたつ': ('', 'futatsu'), 'とおい': ('', 'tooi'), 'ひだり': ('', 'hidari'), 'みぎ': ('', 'migi'), 'ちかい': ('', 'chikai'), 'となり': ('', 'tonari'), 'かど': ('', 'kado'), 'みち': ('', 'michi'), 'えき': ('', 'eki')}

EXTRA.update({'え': ('', 'e'), 'えい': ('', 'ei'), 'じょ': ('', 'jo'), 'じょう': ('', 'jou'), 'せんか': ('', 'senka'), 'とる': ('', 'toru'), 'な': ('', 'na'), 'ね': ('', 'ne'), 'ませんか': ('', 'masenka'), 'みます': ('', 'mimasu'), 'ら行': ('らぎょう', 'ra-gyou'), '作ります': ('つくります', 'tsukurimasu'), '本': ('ほん', 'hon'), '本を': ('ほんを', 'hon o'), '見ます': ('みます', 'mimasu'), '見る': ('みる', 'miru'), '写': ('しゃ', 'sha'), '真': ('しん', 'shin'), '音': ('おん', 'on'), '楽': ('がく', 'gaku'), '映': ('えい', 'ei'), '画': ('が', 'ga'), '料': ('りょう', 'ryou'), '理': ('り', 'ri'), '歌': ('うた', 'uta'), '好': ('す', 'su'), '上': ('じょう', 'jou'), '手': ('ず', 'zu'), '下': ('へ', 'he'), '公': ('こう', 'kou'), '園': ('えん', 'en'), '毎': ('まい', 'mai'), '週': ('しゅう', 'shuu'), '走': ('はし', 'hashi'), '泳': ('およ', 'oyo'), '弾': ('ひ', 'hi'), '読': ('よ', 'yo'), '撮': ('と', 'to'), '飲': ('の', 'no'), '先': ('せん', 'sen'), 'ギター': ('', 'gitaa'), 'プール': ('', 'puuru'), 'カラオケ': ('', 'karaoke'), 'じょうず': ('', 'jouzu'), 'へた': ('', 'heta'), 'うた': ('', 'uta'), 'しゃしん': ('', 'shashin'), 'おんがく': ('', 'ongaku'), 'えいが': ('', 'eiga'), 'りょうり': ('', 'ryouri'), 'こうえん': ('', 'kouen'), 'まいしゅう': ('', 'maishuu'), 'はしります': ('', 'hashirimasu'), 'およぎます': ('', 'oyogimasu'), 'ひきます': ('', 'hikimasu'), 'うたいます': ('', 'utaimasu'), 'よみます': ('', 'yomimasu'), 'すき': ('', 'suki'), 'ましょう': ('', 'mashou'), '乗': ('の', 'no'), '降': ('お', 'o'), '曲': ('ま', 'ma'), '電': ('でん', 'den'), '車': ('しゃ', 'sha'), '停': ('てい', 'tei'), '切': ('き', 'ki'), '符': ('ふ', 'fu'),
              '口': ('くち', 'kuchi'), '工': ('こう', 'kou'), '近': ('ちか', 'chika'), '遠': ('とお', 'too'), '交': ('こう', 'kou'), '番': ('ばん', 'ban'), '郵': ('ゆう', 'yuu'), '便': ('びん', 'bin'),
              '局': ('きょく', 'kyoku'), '銀': ('ぎん', 'gin'), '行': ('い', 'i'), '駅': ('えき', 'eki'), '右': ('みぎ', 'migi'), '左': ('ひだり', 'hidari'), '道': ('みち', 'michi'),
              'る': ('', 'ru'), 'ゆ': ('', 'yu'), 'う': ('', 'u'), 'っ': ('', 'tsu kecil'), 'り': ('', 'ri'), 'さ': ('', 'sa'), 'し': ('', 'shi'), 'こ': ('', 'ko'), 'きふ': ('', 'kifu'), 'ります': ('', 'rimasu'), '曲がる': ('まがる', 'magaru')})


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
            {'t': 'html', 'html': '<h3 lang="id">15 kata tema “Hobi dan waktu luang” (+3 kata tambahan)</h3><p class="instr" lang="id">Tema sama dengan Listening 26 dan Grammar+Writing 25 hari ini. 15 kata inti: 写真, 音楽, 映画, 料理, 歌, 好き, 上手, 下手, 公園, 毎週, 走ります, 泳ぎます, 弾きます, 歌います, 読みます. Tiga kartu terakhir (ギター, 撮ります, 楽しい) adalah kata tambahan. Kanji di luar 79 kanji N5 (写, 真, 音, 楽, 映, 画, 料, 理, 歌, 好, 手, 公, 園, 毎, 週, 走, 泳, 弾, 撮) diberi furigana di atas; romaji selalu tampil di bawah setiap teks Jepang. Warna tiap kata sama di tulisan, bacaan, arti, dan contoh.</p><div class="vcs">' + cards() + '</div>'},
            {'t': 'html', 'html': form_table()}]},
        {'id': 'pilihan', 'label': '2 · Pilihan ganda', 'blocks': [mcq_vocab()]},
        {'id': 'isian', 'label': '3 · Isian', 'blocks': [fills()]},
        {'id': 'lafal', 'label': '4 · Pelafalan', 'blocks': [{'t': 'html', 'html': fitur_table()}, b1, b2, pron_mcq()]},
    ]}
    data['ro'] = ro_dict()
    shell = ROOT + '/vocab-9/2026-12/vocab-9_kamis_3_12_2026.html'
    sub = 'Fase 1, Selasa 15 Desember 2026. 15 kata tema hobi dan waktu luang (sama dengan Listening 26 hari ini) plus 3 kata tambahan, pilihan ganda, isian, dan bagian Pelafalan dengan audio “dengar lalu tirukan”.'
    how = ['Mulai dari tab Kartu: baca kata, bacaan, dan contoh. Furigana (kana di atas kanji) bisa dimatikan; romaji di bawah setiap teks Jepang selalu tampil. Terjemahan menyembunyikan arti Indonesia. Warna kata tetap.',
           'Kerjakan Pilihan ganda dan Isian. Setiap jawaban salah dibahas: kenapa salah, jawaban benar, contoh, dan tip.',
           'Buka tab Pelafalan: putar audio, tirukan keras-keras, lalu centang daftar periksa. Daftar itu penilaian mandiri, bukan penilaian suara otomatis.']
    footer = ('Sumber/acuan: kosakata JLPT N5 (batas kata dan kanji memakai daftar Tanos; bacaan dicek dengan pyopenjtalk dan Tanos; ギター, 撮ります, dan 楽しい ditandai tambahan di luar 15 kata inti). '
              'Tidak ada data yang disalin langsung dari JMdict/Tanos ke halaman. Audio: VOICEVOX:春日部つむぎ (Kasukabe Tsumugi). Kelas dibuat dengan bantuan Claude.')
    shell_data_page(shell, OUT, 'Vocab 25 · Jepang JLPT N5 · Hobi dan Waktu Luang', 'Vocab 25: Jepang JLPT N5 · Hobi dan Waktu Luang', sub, how, footer, data)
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
