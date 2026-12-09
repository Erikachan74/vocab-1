"""Bangun Vocab-19 Jepang N5 (Kamis 10 Des 2026): Naik Kereta dan Bertanya Arah. Shell = vocab-9 (Jepang), furigana atas + romaji bawah selalu tampil."""
import sys, os, re
sys.path.insert(0, os.path.dirname(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'gen_zh'))
import zhlib
from zhlib import shell_data_page, HL_CSS
from jalib8 import JA8_CSS, Sent8
from jaann import ANN_JS, ANN_CSS
from ja1210_v_data import *
ROOT = '/home/claude/vocab-1'
OUT = ROOT + '/vocab-19/2026-12/vocab-19_kamis_10_12_2026.html'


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
     (S('私 は 電車|でんしゃ|densha に 乗ります|のります|norimasu 。'), 'Formal: bentuk ます (sopan, untuk orang baru, petugas, atasan)', S('電車|でんしゃ|densha に 乗る|のる|noru 。'), 'Sehari-hari: bentuk kamus 乗る (ke teman/keluarga); 私 は sering dihilangkan'),
     (S('すみません|sumimasen 、 駅|えき|eki は どこ|doko ですか|desuka 。'), 'Formal: bertanya ke orang asing dengan すみません', S('駅|えき|eki 、 どこ|doko ？'), 'Sehari-hari: ke teman, です か dihilangkan dan nada naik di akhir'),
     (S('駅|えき|eki は 近い|ちかい|chikai です 。'), 'Formal: ditambah です', S('駅|えき|eki 、 近い|ちかい|chikai ！'), 'Sehari-hari: seruan singkat, です dihilangkan'),
    ]
    r = ''.join('<tr><td>%s<br><span class="ir" lang="id">%s</span></td><td>%s<br><span class="ir" lang="id">%s</span></td></tr>' % (a.glyph(), an, b.glyph(), bn) for a, an, b, bn in rows)
    return '<h3 lang="id">Formal dan sehari-hari</h3><p class="instr" lang="id">Pasangan ungkapan naik kendaraan dan bertanya arah: bentuk sopan dan ucapan santai. Bentuk 乗る (bentuk kamus) baru dipelajari nanti; di sini hanya perkenalan.</p><div class="tw"><table><thead><tr><th>Formal</th><th>Sehari-hari</th></tr></thead><tbody>%s</tbody></table></div>' % r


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
    o, w = arti_q('駅', ['電車', '切符', '交番'], 1)
    add('Apa arti %s?' % gl('駅'), [SHORT[x] for x in o], 1, w, '駅 えき = stasiun. 電車 = kereta; 切符 = tiket; 交番 = pos polisi.')
    o, w = arti_q('隣', ['角', '道', '右'], 3)
    add('Apa arti %s?' % gl('隣'), [SHORT[x] for x in o], 3, w, '隣 となり = sebelah. Pola: A の 隣 = di sebelah A.')
    o, w = arti_q('切符', ['駅', 'バス', '電車'], 0)
    add('Apa arti %s?' % gl('切符'), [SHORT[x] for x in o], 0, w, '切符 きっぷ = tiket. Meminta tiket: 切符を ください.')
    o, w = hz_q('曲がります', 'belok', ['乗ります', '降ります', 'まっすぐ'], 2)
    add('Kata kerja untuk “belok” adalah …', [gl(x) for x in o], 2, w, '曲がります = belok di sudut: 角を 右に 曲がります. まっすぐ = lurus.')
    o, w = hz_q('まっすぐ', 'lurus', ['右', '左', '近い'], 0)
    add('Kata Jepang untuk “lurus” adalah …', [gl(x) for x in o], 0, w, 'まっすぐ 行きます = jalan lurus. 右 dan 左 adalah arah belok.')
    o, w = hz_q('降ります', 'turun', ['乗ります', '曲がります', '遠い'], 1)
    add('Kata kerja untuk “turun (dari kendaraan)” adalah …', [gl(x) for x in o], 1, w, '乗ります naik; 降ります turun. Sama-sama berakhiran ります.')
    o, w = hz_q('近い', 'dekat', ['遠い', '隣', '角'], 3)
    add('Kata sifat untuk “dekat” adalah …', [gl(x) for x in o], 3, w, '近い ちかい = dekat; 遠い とおい = jauh.')
    # kolokasi
    s1 = S('駅|えき|eki で 電車|でんしゃ|densha を ___|＿ 。')
    why = ['{乗ります:乗ります (norimasu)} = naik, bukan turun. Naik memakai に: 電車に乗ります. ' + ex_for('乗ります'),
           'Benar. {降ります:降ります (orimasu)} = turun dari kendaraan: 電車を降ります. ' + ex_for('降ります'),
           '{曲がります:曲がります (magarimasu)} = belok, dipakai pada sudut jalan, bukan pada kereta. ' + ex_for('曲がります'),
           '{近い:近い (chikai)} adalah kata sifat (dekat), bukan kata kerja. ' + ex_for('近い')]
    add('Di stasiun, kamu keluar dari kereta: %s' % s1.glyph(), [gl(x) for x in ['乗ります', '降ります', '曲がります', '近い']], 1, [kw(x) for x in why], 'Naik: 乗ります (に); turun: 降ります (を).')
    s2 = S('バス|basu に ___|＿ 。')
    why = ['{降ります:降ります (orimasu)} = turun. Pada bus yang akan kamu naiki, pakai 乗ります. ' + ex_for('降ります'),
           'Benar. {乗ります:乗ります (norimasu)} = naik: バスに乗ります. ' + ex_for('乗ります'),
           '{曲がります:曲がります (magarimasu)} = belok, bukan naik. ' + ex_for('曲がります'),
           '{遠い:遠い (tooi)} = jauh, kata sifat. ' + ex_for('遠い')]
    add('Kamu menaiki bus: %s' % s2.glyph(), [gl(x) for x in ['降ります', '乗ります', '曲がります', '遠い']], 1, [kw(x) for x in why], 'に + 乗ります = naik ke kendaraan.')
    why = ['Benar. {道:道 (michi)} = jalan; 道を聞きます = menanyakan jalan. ' + ex_for('道'),
           '{切符:切符 (kippu)} = tiket; tiket dibeli di loket, bukan ditanyakan di pos polisi. ' + ex_for('切符'),
           '{電車:電車 (densha)} = kereta, bukan sesuatu yang ditanyakan di pos polisi. ' + ex_for('電車'),
           '{駅:駅 (eki)} = stasiun; kamu bisa menanyakan letaknya, tapi “menanyakan stasiun” tidak sama dengan 道を聞く. ' + ex_for('駅')]
    add('Di pos polisi kamu menanyakan jalan: %s' % S('交番|こうばん|kouban で ___|＿ を 聞きます|ききます|kikimasu 。').glyph(), [gl(x) for x in ['道', '切符', '電車', '駅']], 0, [kw(x) for x in why], '道を聞きます = bertanya jalan.')
    return dict(t='mcq', title='Pilihan ganda: kosakata naik kereta dan bertanya arah', instr='Pilih satu jawaban. Pembahasan muncul setelah menjawab.', qs=qs)


def fills():
    qs = []
    def add(dsl, hint, ans, show, e, tip):
        qs.append(dict(q=S(dsl).glyph(), ans=ans, show=show, e=kw(e), hint=hint, tip=tip))
    add('私 は ___| に 乗ります|のります|norimasu 。', 'kereta; kana, romaji, atau kanji', ['でんしゃ', 'densha', '電車'], 'でんしゃ densha (電車)', '“Kereta” = {電車:電車}. ' + ex_for('電車'), '電車 = kereta; バス = bus.')
    add('___| 行きます|いきます|ikimasu 。', 'lurus; kana atau romaji', ['まっすぐ', 'massugu'], 'まっすぐ massugu', '“Lurus” = {まっすぐ:まっすぐ}. ' + ex_for('まっすぐ'), 'っ kecil: mas-sugu (ada dua s).')
    add('切符|きっぷ|kippu を ___| 。', 'tolong beri saya; kana atau romaji', ['ください', 'kudasai'], 'ください kudasai', '“Tolong beri saya” = {ください:ください}. ' + ex_for('切符'), 'Benda + を + ください.')
    add('駅|えき|eki は ___| です 。', 'dekat; kana, romaji, atau kanji', ['ちかい', 'chikai', '近い'], 'ちかい chikai (近い)', '“Dekat” = {近い:近い}. ' + ex_for('近い'), '近い (dekat) lawan 遠い (jauh).')
    add('駅|えき|eki で 電車|でんしゃ|densha を ___| 。', 'turun (bentuk ます); kana, romaji, atau kanji', ['おります', 'orimasu', '降ります'], 'おります orimasu (降ります)', '“Turun” = {降ります:降ります}. ' + ex_for('降ります'), '電車を降ります: turun dari kereta.')
    add('銀行|ぎんこう|ginkou の ___| に 郵便局|ゆうびんきょく|yuubinkyoku が あります|arimasu 。', 'sebelah; kana, romaji, atau kanji', ['となり', 'tonari', '隣'], 'となり tonari (隣)', '“Sebelah” = {隣:隣}. ' + ex_for('隣'), 'A の 隣 に B が あります = di sebelah A ada B.')
    return dict(t='fill', title='Isian', instr='Ketik jawaban lalu tekan Periksa. Kana, romaji, atau kanji diterima.', qs=qs)


def fitur_table():
    rows = ''
    for n, (t, nar, exs, note) in enumerate(FITUR, 1):
        cells = '<br>'.join(W(e).glyph() for e in exs)
        rows += '<tr><td>%s</td><td>%s</td><td lang="id">%s<br><audio controls preload="metadata" src="audio/v19-ja-fitur%d.mp3" style="width:100%%;margin-top:6px"></audio><a class="dl" href="audio/v19-ja-fitur%d.mp3" download>Unduh mp3</a></td></tr>' % (t, cells, note, n, n)
    return ('<h3 lang="id">Bunyi dan tekanan yang perlu dijaga</h3><p class="instr" lang="id">Tiap baris punya audio contoh cara ngomongnya: dengarkan, lalu tirukan saat jeda.</p>'
            '<div class="tw"><table><thead><tr><th>Fitur</th><th>Contoh hari ini</th><th>Catatan dan audio</th></tr></thead><tbody>%s</tbody></table></div>'
            '<p class="instr" lang="id">Pasangan yang paling sering tertukar hari ini: 右 dan 左, 近い dan 遠い, 乗ります dan 降ります, serta 電車 dan 電話. Latihan ada di bawah.</p>') % rows


def rd_item(sf):
    v = VD[sf]; ro = v[2] if v[1] == sf or not re.search(r'[一-鿿]', sf) else '%s (%s)' % (v[2], v[1])
    return [sf, ro, SHORT[sf], col(sf)]


def pron_blocks():
    items = [dict(w='Semua kata berurutan', m='listen and repeat penuh', n='Satu file: tiap kata dan kalimat contohnya, lalu jeda untuk menirukan.', a='audio/v19-ja-semua.mp3')]
    for i, v in enumerate(V, 1):
        sf = v[0]
        items.append(dict(w=W(sf).glyph(), m=SHORT[sf], rd=[rd_item(sf)], n=v[7], a='audio/v19-ja-w%02d.mp3' % i))
    b1 = dict(t='pron', title='Dengar lalu tirukan: 15 kata + 3 kata tambahan', instr='Setiap audio: kata, jeda, kalimat contoh, jeda untuk menirukan, lalu kata sekali lagi. Putar ulang sesukamu.', items=items)
    pit = []
    for n, (t, its, nt) in enumerate(PAIRS, 1):
        w = '<br>'.join(W(e).glyph() for e in its)
        pit.append(dict(w=w, m=t, rd=[rd_item(e) for e in its], n=nt + ' Tiap kata diikuti kalimat pendek.', a='audio/v19-ja-pair%d.mp3' % n))
    chk = ['Saya mengucap 遠い dan 交番 dengan vokal panjang (dua ketukan penuh).',
           'Saya mengucap っ di 切符 dan まっすぐ sebagai jeda satu ketukan sebelum konsonan.',
           'Saya mengucap しゃ di 電車 sebagai satu ketukan (sha), bukan shi-ya.',
           'Saya meniru turun-naik nada バス (tinggi lalu turun) dan 電車 (naik lalu tetap tinggi).',
           'Saya bisa mengucap 電車に乗ります dan 駅で降ります dengan lancar tanpa melihat teks.']
    b2 = dict(t='pron', title='Pasangan bunyi mirip dan sering tertukar', instr='Dengarkan perbedaannya, lalu tirukan.', items=pit, check=chk)
    return b1, b2


def pron_mcq():
    qs = []
    def add(q, opts, ans, why, tip): qs.append(dict(q=q, opts=opts, ans=ans, why=[kw(w) for w in why], tip=tip))
    add('Berapa ketukan (mora) %s?' % gl('切符'), ['2 ketukan (kip-pu)', '3 ketukan (ki, っ, pu)', '4 ketukan', '5 ketukan'], 1,
        ['Itu menganggap っ bukan ketukan. Padahal っ adalah satu ketukan hening. ' + ex_for('切符'),
         'Benar. きっぷ = ki + っ + ぷ = 3 ketukan; っ adalah ketukan hening sebelum p. ' + ex_for('切符'),
         'Terlalu banyak: きっぷ hanya tiga huruf kana, jadi tiga ketukan. ' + ex_for('切符'),
         'Terlalu banyak: tidak ada vokal panjang pada きっぷ. ' + ex_for('切符')], 'Ketukan = jumlah kana (ゃゅょ tidak dihitung terpisah, っ dihitung).')
    add('Bagaimana %s dibaca?' % gl('交番'), ['ko-ban (o pendek)', 'koo-ban (ko ditahan dua ketukan)', 'ko-u-ban dengan “u” jelas', 'kon-ban'], 1,
        ['こう bukan o pendek; うditulis tetapi dibaca memanjangkan o. ' + ex_for('交番'),
         'Benar. こう dibaca “koo”: o ditahan dua ketukan, lalu ばん. ' + ex_for('交番'),
         'う setelah お tidak dibaca u yang jelas; ia memanjangkan o. ' + ex_for('交番'),
         'Tidak ada ん setelah こ; yang ada うdan hurufnya ばん. ' + ex_for('交番')], 'おう dan おお sama-sama dibaca “oo” panjang.')
    add('Bunyi %s pada %s (densha) dibaca …' % ('“しゃ”', gl('電車')), ['shi-ya (dua ketukan)', 'sha (satu ketukan)', 'sa', 'cha'], 1,
        ['ゃ kecil menyatu dengan し menjadi satu ketukan, bukan dua. ' + ex_for('電車'),
         'Benar. しゃ = sha, satu ketukan: den-sha. ' + ex_for('電車'),
         'sa adalah さ; しゃ memiliki bunyi sh. ' + ex_for('電車'),
         'cha adalah ちゃ, bukan しゃ. ' + ex_for('電車')], 'ゃ ゅ ょ kecil menyatu dengan huruf di depannya.')
    add('Bagaimana ん pada %s (ginkou) dibaca?' % gl('銀行'), ['Dibuang, hanya gi-kou', 'Ketukan sendiri, seperti “ng” sebelum こ', 'Dibaca “m” karena sebelum b', 'Ditambah vokal u: gin-u-kou'], 1,
        ['ん tidak dibuang; ia ketukan tersendiri. ' + ex_for('銀行'),
         'Benar. ん sebelum k/g terdengar seperti “ng”: gin-kou, dan tetap satu ketukan. ' + ex_for('銀行'),
         'Bunyi “m” terjadi sebelum b/p/m (交番 kouban → koo-mban), bukan sebelum こ. ' + ex_for('銀行'),
         'Jangan menambah vokal; ん tidak diikuti vokal. ' + ex_for('銀行')], 'ん sebelum b/p/m: m; sebelum k/g: ng; sebelum t/d/n: n.')
    return dict(t='mcq', title='Pilihan ganda: pelafalan', instr='Pilih satu jawaban. Pembahasan muncul setelah menjawab.', qs=qs)


EXTRA = {'い': ('', 'i'), 'ぎ': ('', 'gi'), 'ご': ('', 'go'), 'ゃ': ('', 'ya'), 'ゅ': ('', 'yu'), 'ょ': ('', 'yo'), 'しゃ': ('', 'sha'), 'ちゃ': ('', 'cha'), 'きょ': ('', 'kyo'), 'ん': ('', 'n'), 'ー': ('', 'chōonpu'), 'す': ('', 'su'), 'く': ('', 'ku'),
         'つ': ('', 'tsu'), 'ふ': ('', 'fu'), 'ち': ('', 'chi'), 'ひ': ('', 'hi'), 'ます': ('', 'masu'), 'です': ('', 'desu'), 'を': ('', 'o'), 'は': ('', 'wa'), 'に': ('', 'ni'), 'で': ('', 'de'), 'の': ('', 'no'), 'が': ('', 'ga'), 'か': ('', 'ka'), 'お': ('', 'o'),
         'わたし': ('', 'watashi'), '私': ('わたし', 'watashi'), '行きます': ('いきます', 'ikimasu'), '聞きます': ('ききます', 'kikimasu'), '聞く': ('きく', 'kiku'), '乗る': ('のる', 'noru'), '電話': ('でんわ', 'denwa'), 'でんわ': ('', 'denwa'),
         'こうばん': ('', 'kouban'), 'ぎんこう': ('', 'ginkou'), 'とおい': ('', 'tooi'), 'ゆうびんきょく': ('', 'yuubinkyoku'), 'きっぷ': ('', 'kippu'), 'まっすぐ': ('', 'massugu'), 'でんしゃ': ('', 'densha'),
         'あそこ': ('', 'asoko'), 'どこ': ('', 'doko'), 'ください': ('', 'kudasai'), 'すみません': ('', 'sumimasen'), 'ここ': ('', 'koko'), 'あります': ('', 'arimasu'), 'ばん': ('', 'ban'), 'こう': ('', 'kou'), 'おう': ('', 'oo'), 'おお': ('', 'oo'),
         'ぷ': ('', 'pu'), 'ぱ': ('', 'pa'), 'ば': ('', 'ba'), 'ぎん': ('', 'gin'), 'ぎんこう': ('', 'ginkou'), 'ましょう': ('', 'mashou'), '家': ('いえ', 'ie'), 'いえ': ('', 'ie'), '前': ('まえ', 'mae'), '食べます': ('たべます', 'tabemasu'),
         '春日部つむぎ': ('かすかべつむぎ', 'Kasukabe Tsumugi'), '手紙': ('てがみ', 'tegami'), '何': ('なに', 'nani'), '乗ります': ('のります', 'norimasu'), '降ります': ('おります', 'orimasu'), '曲がります': ('まがります', 'magarimasu'),
         '切符': ('きっぷ', 'kippu'), 'ふたつ': ('', 'futatsu'), 'とおい': ('', 'tooi'), 'ひだり': ('', 'hidari'), 'みぎ': ('', 'migi'), 'ちかい': ('', 'chikai'), 'となり': ('', 'tonari'), 'かど': ('', 'kado'), 'みち': ('', 'michi'), 'えき': ('', 'eki')}

EXTRA.update({'乗': ('の', 'no'), '降': ('お', 'o'), '曲': ('ま', 'ma'), '電': ('でん', 'den'), '車': ('しゃ', 'sha'), '停': ('てい', 'tei'), '切': ('き', 'ki'), '符': ('ふ', 'fu'),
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
            {'t': 'html', 'html': '<h3 lang="id">15 kata tema “Naik kereta dan bertanya arah” (+3 kata tambahan)</h3><p class="instr" lang="id">Tema sama dengan Listening 20 dan Grammar+Writing 19 hari ini. 15 kata inti: 電車, 駅, バス, 切符, 右, 左, まっすぐ, 道, 近い, 遠い, 隣, 角, 交番, 乗ります, 降ります. Tiga kartu terakhir (郵便局, 曲がります, 銀行) adalah kata tambahan untuk petunjuk jalan; 曲がります juga tidak ada di daftar Tanos N5. Kanji di luar 79 kanji N5 (駅, 切符, 道, 近い, 遠い, 隣, 角, 交番, 乗, 降, 曲, 郵便局, 銀行) diberi furigana di atas; romaji selalu tampil di bawah setiap teks Jepang. Warna tiap kata sama di tulisan, bacaan, arti, dan contoh.</p><div class="vcs">' + cards() + '</div>'},
            {'t': 'html', 'html': form_table()}]},
        {'id': 'pilihan', 'label': '2 · Pilihan ganda', 'blocks': [mcq_vocab()]},
        {'id': 'isian', 'label': '3 · Isian', 'blocks': [fills()]},
        {'id': 'lafal', 'label': '4 · Pelafalan', 'blocks': [{'t': 'html', 'html': fitur_table()}, b1, b2, pron_mcq()]},
    ]}
    data['ro'] = ro_dict()
    shell = ROOT + '/vocab-9/2026-12/vocab-9_kamis_3_12_2026.html'
    sub = 'Fase 1, Kamis 10 Desember 2026. 15 kata tema naik kereta dan bertanya arah (sama dengan Listening 20 hari ini) plus 3 kata tambahan, pilihan ganda, isian, dan bagian Pelafalan dengan audio “dengar lalu tirukan”.'
    how = ['Mulai dari tab Kartu: baca kata, bacaan, dan contoh. Furigana (kana di atas kanji) bisa dimatikan; romaji di bawah setiap teks Jepang selalu tampil. Terjemahan menyembunyikan arti Indonesia. Warna kata tetap.',
           'Kerjakan Pilihan ganda dan Isian. Setiap jawaban salah dibahas: kenapa salah, jawaban benar, contoh, dan tip.',
           'Buka tab Pelafalan: putar audio, tirukan keras-keras, lalu centang daftar periksa. Daftar itu penilaian mandiri, bukan penilaian suara otomatis.']
    footer = ('Sumber/acuan: kosakata JLPT N5 (batas kata dan kanji memakai daftar Tanos; bacaan dicek dengan pyopenjtalk dan Tanos; Tanos tidak memuat 曲がる, jadi 曲がります ditandai tambahan bersama 郵便局 dan 銀行 yang di luar 15 kata inti). '
              'Tidak ada data yang disalin langsung dari JMdict/Tanos ke halaman. Audio: VOICEVOX:春日部つむぎ (Kasukabe Tsumugi). Kelas dibuat dengan bantuan Claude.')
    shell_data_page(shell, OUT, 'Vocab 19 · Jepang JLPT N5 · Naik Kereta dan Bertanya Arah', 'Vocab 19: Jepang JLPT N5 · Naik Kereta dan Bertanya Arah', sub, how, footer, data)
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
