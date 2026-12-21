"""Bangun Vocab-35 Jepang N5 (Selasa 22 Des 2026): Cuaca dan Musim. Shell = vocab-9 (Jepang), furigana atas + romaji bawah selalu tampil."""
import sys, os, re
sys.path.insert(0, os.path.dirname(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'gen_zh'))
import zhlib
from zhlib import shell_data_page, HL_CSS
from jalib8 import JA8_CSS, Sent8
from jaann import ANN_JS, ANN_CSS
from ja1222_v_data import *
ROOT = '/home/claude/work-ja'
OUT = ROOT + '/vocab-35/2026-12/vocab-35_selasa_22_12_2026.html'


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
     (S('今日|きょう|kyou は 暑い|あつい|atsui です 。'), 'Formal: menyatakan cuaca dengan です (sopan)', S('今日|きょう|kyou 、 暑い|あつい|atsui ね 。'), 'Sehari-hari: は dan です dihilangkan, ね = “…, ya”'),
     (S('明日|あした|ashita は 雨|あめ|ame が 降ります|ふります|furimasu か 。'), 'Formal: menanyakan prakiraan cuaca (sopan)', S('明日|あした|ashita 、 雨|あめ|ame ？'), 'Sehari-hari: seruan singkat dengan nada naik'),
     (S('寒い|さむい|samui です から 、 コート|kooto を 着ます|きます|kimasu 。'), 'Formal: alasan dengan です から, kata kerja ます', S('寒い|さむい|samui から 、 コート|kooto 着る|きる|kiru 。'), 'Sehari-hari: bentuk biasa 着る (tanpa ます), から tanpa です'),
    ]
    r = ''.join('<tr><td>%s<br><span class="ir" lang="id">%s</span></td><td>%s<br><span class="ir" lang="id">%s</span></td></tr>' % (a.glyph(), an, b.glyph(), bn) for a, an, b, bn in rows)
    return '<h3 lang="id">Formal dan sehari-hari</h3><p class="instr" lang="id">Pasangan ungkapan saat membicarakan cuaca: bentuk sopan dan ucapan santai.</p><div class="tw"><table><thead><tr><th>Formal</th><th>Sehari-hari</th></tr></thead><tbody>%s</tbody></table></div>' % r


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
    o, w = arti_q('暑い', ['寒い', '涼しい', '暖かい'], 0)
    add('Apa arti %s?' % gl('暑い'), [SHORT[x] for x in o], 0, w, '暑い あつい = panas (cuaca); lawannya 寒い さむい = dingin.')
    o, w = arti_q('傘', ['帽子', 'コート', '雨'], 2)
    add('Apa arti %s?' % gl('傘'), [SHORT[x] for x in o], 2, w, '傘 かさ = payung. 帽子 = topi; コート = mantel; 雨 = hujan.')
    o, w = arti_q('雪', ['雨', '風', '曇り'], 1)
    add('Apa arti %s?' % gl('雪'), [SHORT[x] for x in o], 1, w, '雪 ゆき = salju. 雨 あめ = hujan; 風 かぜ = angin.')
    o, w = arti_q('暖かい', ['涼しい', '寒い', '暑い'], 3)
    add('Apa arti %s?' % gl('暖かい'), [SHORT[x] for x in o], 3, w, '暖かい あたたかい = hangat. 涼しい = sejuk; 寒い = dingin; 暑い = panas.')
    o, w = arti_q('降ります', ['晴れ', '曇り', '天気'], 0)
    add('Apa arti %s?' % gl('降ります'), [SHORT[x] for x in o], 0, w, '降ります ふります = turun (hujan, salju); dipakai dengan が: 雨が 降ります.')
    o, w = hz_q('寒い', 'dingin (cuaca)', ['暑い', '涼しい', '暖かい'], 2)
    add('Kata sifat untuk “dingin (cuaca)” adalah …', [gl(x) for x in o], 2, w, '寒い さむい = dingin (cuaca); 暑い あつい = panas.')
    o, w = hz_q('晴れ', 'cerah', ['曇り', '雨', '雪'], 0)
    add('Kata Jepang untuk “cerah” adalah …', [gl(x) for x in o], 0, w, '晴れ はれ = cerah; 曇り くもり = berawan.')
    o, w = hz_q('夏', 'musim panas', ['春', '秋', '冬'], 3)
    add('Kata Jepang untuk “musim panas” adalah …', [gl(x) for x in o], 3, w, '夏 なつ = musim panas. 春 はる = semi; 秋 あき = gugur; 冬 ふゆ = dingin.')
    why = ['Benar. {雨:雨 (ame)} = hujan: 今日は 雨です. ' + ex_for('雨'),
           '{雪:雪 (yuki)} = salju; tidak cocok untuk “hujan”. ' + ex_for('雪'),
           '{風:風 (kaze)} = angin, bukan hujan. ' + ex_for('風'),
           '{春:春 (haru)} = musim semi, bukan cuaca saat ini. ' + ex_for('春')]
    add('Hari ini hujan: %s' % S('今日|きょう|kyou は ___|＿ です 。').glyph(), [gl(x) for x in ['雨', '雪', '風', '春']], 0, [kw(x) for x in why], '今日は 雨です = hari ini hujan.')
    why = ['{暑い:暑い (atsui)} = panas; musim dingin tidak panas. ' + ex_for('暑い'),
           'Benar. {寒い:寒い (samui)} = dingin: 冬は 寒いです. ' + ex_for('寒い'),
           '{涼しい:涼しい (suzushii)} = sejuk; kurang dingin untuk musim dingin. ' + ex_for('涼しい'),
           '{晴れ:晴れ (hare)} = cerah; bukan kata sifat suhu. ' + ex_for('晴れ')]
    add('Musim dingin itu dingin: %s' % S('冬|ふゆ|fuyu は ___|＿ です 。').glyph(), [gl(x) for x in ['暑い', '寒い', '涼しい', '晴れ']], 1, [kw(x) for x in why], '冬は 寒いです. 夏は 暑いです.')
    why = ['Benar. {降ります:降ります (furimasu)} = turun: 雨が 降ります. ' + ex_for('降ります'),
           '{晴れ:晴れ (hare)} = cerah; tidak dipakai sebagai kata kerja. ' + ex_for('晴れ'),
           '{曇り:曇り (kumori)} = berawan; kata benda, bukan kata kerja. ' + ex_for('曇り'),
           '{傘:傘 (kasa)} = payung; benda, bukan kata kerja. ' + ex_for('傘')]
    add('Hujan turun: %s' % S('雨|あめ|ame が ___|＿ 。').glyph(), [gl(x) for x in ['降ります', '晴れ', '曇り', '傘']], 0, [kw(x) for x in why], 'Hujan dan salju + が + 降ります.')
    why = ['{春:春 (haru)} = musim semi; hangat, bukan sejuk. ' + ex_for('春'),
           '{夏:夏 (natsu)} = musim panas; panas, bukan sejuk. ' + ex_for('夏'),
           'Benar. {秋:秋 (aki)} = musim gugur; 秋は 涼しいです. ' + ex_for('秋'),
           '{冬:冬 (fuyu)} = musim dingin; dingin, bukan sejuk. ' + ex_for('冬')]
    add('Musim apa yang sejuk? %s' % S('＿|＿ は 涼しい|すずしい|suzushii です 。').glyph(), [gl(x) for x in ['春', '夏', '秋', '冬']], 2, [kw(x) for x in why], '秋は 涼しいです.')
    return dict(t='mcq', title='Pilihan ganda: kosakata cuaca dan musim', instr='Pilih satu jawaban. Pembahasan muncul setelah menjawab.', qs=qs)


def fills():
    qs = []
    def add(dsl, hint, ans, show, e, tip):
        qs.append(dict(q=S(dsl).glyph(), ans=ans, show=show, e=kw(e), hint=hint, tip=tip))
    add('今日|きょう|kyou は ___| です 。', 'cerah; kana, romaji, atau kanji', ['はれ', 'hare', '晴れ'], 'はれ hare (晴れ)', '“Cerah” = {晴れ:晴れ}. ' + ex_for('晴れ'), '晴れ cerah; 曇り berawan; 雨 hujan.')
    add('冬|ふゆ|fuyu は ___| です 。', 'dingin (cuaca); kana, romaji, atau kanji', ['さむい', 'samui', '寒い'], 'さむい samui (寒い)', '“Dingin (cuaca)” = {寒い:寒い}. ' + ex_for('寒い'), '寒い dingin; 暑い panas.')
    add('夏|なつ|natsu は ___| です 。', 'panas (cuaca); kana, romaji, atau kanji', ['あつい', 'atsui', '暑い'], 'あつい atsui (暑い)', '“Panas (cuaca)” = {暑い:暑い}. ' + ex_for('暑い'), '暑い (cuaca) dan 熱い (benda) sama-sama dibaca あつい.')
    add('雨|あめ|ame が ___| 。', 'turun (hujan); kata kerja ます, kana atau romaji', ['ふります', 'furimasu', '降ります'], 'ふります furimasu (降ります)', '“Turun (hujan)” = {降ります:降ります}. ' + ex_for('降ります'), 'Hujan / salju + が + 降ります.')
    add('冬|ふゆ|fuyu に ___| が 降ります|ふります|furimasu 。', 'salju; kana, romaji, atau kanji', ['ゆき', 'yuki', '雪'], 'ゆき yuki (雪)', '“Salju” = {雪:雪}. ' + ex_for('雪'), '雪 salju; 雨 hujan.')
    add('今日|きょう|kyou の ___| は いい です 。', 'cuaca; kana, romaji, atau kanji', ['てんき', 'tenki', '天気'], 'てんき tenki (天気)', '“Cuaca” = {天気:天気}. ' + ex_for('天気'), '天気が いい = cuacanya bagus.')
    add('秋|あき|aki の 風|かぜ|kaze は ___| です 。', 'sejuk; kana, romaji, atau kanji', ['すずしい', 'suzushii', '涼しい'], 'すずしい suzushii (涼しい)', '“Sejuk” = {涼しい:涼しい}. ' + ex_for('涼しい'), '涼しい sejuk; 暖かい hangat.')
    return dict(t='fill', title='Isian', instr='Ketik jawaban lalu tekan Periksa. Kana, romaji, atau kanji diterima.', qs=qs)


def fitur_table():
    rows = ''
    for n, (t, nar, exs, note) in enumerate(FITUR, 1):
        cells = '<br>'.join(W(e).glyph() for e in exs)
        rows += '<tr><td>%s</td><td>%s</td><td lang="id">%s<br><audio controls preload="metadata" src="audio/v35-ja-fitur%d.mp3" style="width:100%%;margin-top:6px"></audio><a class="dl" href="audio/v35-ja-fitur%d.mp3" download>Unduh mp3</a></td></tr>' % (t, cells, note, n, n)
    return ('<h3 lang="id">Bunyi dan tekanan yang perlu dijaga</h3><p class="instr" lang="id">Tiap baris punya audio contoh cara ngomongnya: dengarkan, lalu tirukan saat jeda.</p>'
            '<div class="tw"><table><thead><tr><th>Fitur</th><th>Contoh hari ini</th><th>Catatan dan audio</th></tr></thead><tbody>%s</tbody></table></div>'
            '<p class="instr" lang="id">Pasangan yang paling sering tertukar hari ini: 暑い (atsui) dan 寒い (samui), 涼しい (suzushii) dan 暖かい (atatakai), 雨 (ame) dan 雪 (yuki), serta 春 (haru) dan 晴れ (hare). Latihan ada di bawah.</p>') % rows


def rd_item(sf):
    v = VD[sf]; ro = v[2] if v[1] == sf or not re.search(r'[一-鿿]', sf) else '%s (%s)' % (v[2], v[1])
    return [sf, ro, SHORT[sf], col(sf)]


def pron_blocks():
    items = [dict(w='Semua kata berurutan', m='listen and repeat penuh', n='Satu file: tiap kata dan kalimat contohnya, lalu jeda untuk menirukan.', a='audio/v35-ja-semua.mp3')]
    for i, v in enumerate(V, 1):
        sf = v[0]
        items.append(dict(w=W(sf).glyph(), m=SHORT[sf], rd=[rd_item(sf)], n=v[7], a='audio/v35-ja-w%02d.mp3' % i))
    b1 = dict(t='pron', title='Dengar lalu tirukan: 15 kata + 3 kata tambahan', instr='Setiap audio: kata, jeda, kalimat contoh, jeda untuk menirukan, lalu kata sekali lagi. Putar ulang sesukamu.', items=items)
    pit = []
    for n, (t, its, nt) in enumerate(PAIRS, 1):
        w = '<br>'.join(W(e).glyph() for e in its)
        pit.append(dict(w=w, m=t, rd=[rd_item(e) for e in its], n=nt + ' Tiap kata diikuti kalimat pendek.', a='audio/v35-ja-pair%d.mp3' % n))
    chk = ['Saya mengucap い di akhir 暑い, 寒い, 涼しい, dan 暖かい dengan jelas (しい = shi-i).',
           'Saya mengucap つ pada 夏 (natsu) dan 暑い (atsui) sebagai tsu, bukan “tu”.',
           'Saya mengucap ふ pada 冬 (fuyu) dan 降ります (furimasu) dengan bibir hampir tertutup, bukan f Inggris.',
           'Saya meniru turun-naik nada 雨 (a↘me), 傘 (ka↘sa), dan 雪 (yu↗ki↘).',
           'Saya bisa mengucap 今日は 暑いです dan 冬は 寒いです dengan lancar tanpa melihat teks.']
    b2 = dict(t='pron', title='Pasangan bunyi mirip dan sering tertukar', instr='Dengarkan perbedaannya, lalu tirukan.', items=pit, check=chk)
    return b1, b2


def pron_mcq():
    qs = []
    def add(q, opts, ans, why, tip): qs.append(dict(q=q, opts=opts, ans=ans, why=[kw(w) for w in why], tip=tip))
    add('Berapa ketukan (mora) %s?' % gl('天気'), ['2 ketukan', '3 ketukan (て, ん, き)', '4 ketukan', '5 ketukan'], 1,
        ['Itu mengabaikan ん; ん adalah ketukan tersendiri. ' + ex_for('天気'),
         'Benar. て (1) + ん (1) + き (1) = 3 ketukan. ' + ex_for('天気'),
         'Terlalu banyak: てんき hanya tiga kana, tiga ketukan. ' + ex_for('天気'),
         'Terlalu banyak: tidak ada ketukan tambahan. ' + ex_for('天気')], 'Ketukan = jumlah kana (ゃゅょ tidak dihitung terpisah, ん dihitung).')
    add('Bagaimana %s dibaca?' % gl('夏'), ['natu (つ dibaca “tu”)', 'natsu (つ = tsu)', 'nachu', 'nasu'], 1,
        ['Tidak ada bunyi “tu” dalam bahasa Jepang baku; つ selalu tsu. ' + ex_for('夏'),
         'Benar. 夏 = なつ (natsu): つ dibaca tsu, t dan s menyatu. ' + ex_for('夏'),
         'ち dibaca chi, bukan つ; 夏 tidak berbunyi “nachu”. ' + ex_for('夏'),
         'つ tidak dilewati; ia berbunyi tsu, bukan s saja. ' + ex_for('夏')], 'つ = tsu; ち = chi; す = su.')
    add('Bagaimana pola nada umum %s (あめ)?' % gl('雨'), ['Rendah lalu tinggi (a↗me)', 'Tinggi lalu turun langsung (a↘me)', 'Datar tinggi dari awal sampai akhir', 'Rendah, naik, lalu turun pada partikel'], 1,
        ['Itu pola 飴 (permen), kata dengan bunyi sama tetapi nada berbeda. ' + ex_for('雨'),
         'Benar (standar Tokyo): 雨 tinggi pada あ lalu turun pada め: a↘me. ' + ex_for('雨'),
         'Pola datar tinggi bukan pola 雨. ' + ex_for('雨'),
         'Itu pola kata seperti 雪 (yu↗ki↘); 雨 sudah turun di ketukan kedua. ' + ex_for('雪')], 'Pola nada bisa berbeda sedikit antar daerah dan kamus.')
    add('暑い dan 熱い sama-sama dibaca あつい. 暑い dipakai untuk …', ['cuaca atau ruangan yang panas', 'teh atau air yang panas', 'badan yang demam', 'benda yang dingin'], 0,
        ['Benar. 暑い (atsui) = panas untuk cuaca atau ruangan: 夏は 暑いです. ' + ex_for('夏'),
         'Teh atau air panas memakai 熱い (atsui), kanji berbeda. ' + ex_for('暑い'),
         'Badan yang demam tidak memakai 暑い; ada kata lain (熱が あります). ' + ex_for('暑い'),
         'Benda dingin memakai 冷たい (tsumetai), bukan 暑い. ' + ex_for('寒い')], 'Bunyi sama, kanji dan pemakaian berbeda: 暑い (cuaca) dan 熱い (benda).')
    return dict(t='mcq', title='Pilihan ganda: pelafalan', instr='Pilih satu jawaban. Pembahasan muncul setelah menjawab.', qs=qs)


from ja1215_vocab import EXTRA as _OLDEXTRA
EXTRA = dict(_OLDEXTRA)
EXTRA.update({'ざ': ('', 'za'), 'ん': ('', 'n'), 'ー': ('', 'chōonpu')})
EXTRA.update({
    'あ': ('', 'a'), 'あつ': ('', 'atsu'), 'き': ('', 'ki'), 'ず': ('', 'zu'), 'せん': ('', 'sen'), 'たい': ('', 'tai'), 'て': ('', 'te'), 'ません': ('', 'masen'), 'む': ('', 'mu'), 'め': ('', 'me'),
    'めたい': ('', 'metai'), 'つめたい': ('', 'tsumetai'), 'ら': ('', 'ra'), 'れ': ('', 're'),
    '今日': ('きょう', 'kyou'), '使います': ('つかいます', 'tsukaimasu'), '冷たい': ('つめたい', 'tsumetai'), '熱い': ('あつい', 'atsui'), '熱': ('ねつ', 'netsu'), '着ます': ('きます', 'kimasu'), '着る': ('きる', 'kiru'),
    '腫れ': ('はれ', 'hare'), '風邪': ('かぜ', 'kaze'), '邪': ('じゃ', 'ja'), '飴': ('あめ', 'ame'),
    '天': ('てん', 'ten'), '気': ('き', 'ki'), '子': ('こ', 'ko'), '寒': ('さむ', 'samu'), '暑': ('あつ', 'atsu'), '涼': ('すず', 'suzu'), '暖': ('あたた', 'atata'), '晴': ('は', 'ha'), '曇': ('くも', 'kumo'), '帽': ('ぼう', 'bou'),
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
            {'t': 'html', 'html': '<h3 lang="id">15 kata tema “Cuaca dan musim” (+3 kata tambahan)</h3><p class="instr" lang="id">Tema sama dengan Listening 36 dan Grammar+Writing 35 hari ini. 15 kata inti: 天気, 雨, 雪, 風, 春, 夏, 秋, 冬, 暑い, 寒い, 涼しい, 暖かい, 晴れ, 傘, 降ります. Tiga kartu terakhir (曇り, 帽子, コート) adalah kata tambahan. Kanji di luar 79 kanji N5 (雪, 風, 春, 夏, 秋, 冬, 暑, 寒, 涼, 暖, 晴, 傘, 降, 曇, 帽) diberi furigana di atas; romaji selalu tampil di bawah setiap teks Jepang. Warna tiap kata sama di tulisan, bacaan, arti, dan contoh.</p><div class="vcs">' + cards() + '</div>'},
            {'t': 'html', 'html': form_table()}]},
        {'id': 'pilihan', 'label': '2 · Pilihan ganda', 'blocks': [mcq_vocab()]},
        {'id': 'isian', 'label': '3 · Isian', 'blocks': [fills()]},
        {'id': 'lafal', 'label': '4 · Pelafalan', 'blocks': [{'t': 'html', 'html': fitur_table()}, b1, b2, pron_mcq()]},
    ]}
    data['ro'] = ro_dict()
    shell = ROOT + '/vocab-9/2026-12/vocab-9_kamis_3_12_2026.html'
    sub = 'Fase 1, Selasa 22 Desember 2026. 15 kata tema cuaca dan musim (sama dengan Listening 36 hari ini) plus 3 kata tambahan, pilihan ganda, isian, dan bagian Pelafalan dengan audio “dengar lalu tirukan”.'
    how = ['Mulai dari tab Kartu: baca kata, bacaan, dan contoh. Furigana (kana di atas kanji) bisa dimatikan; romaji di bawah setiap teks Jepang selalu tampil. Terjemahan menyembunyikan arti Indonesia. Warna kata tetap.',
           'Kerjakan Pilihan ganda dan Isian. Setiap jawaban salah dibahas: kenapa salah, jawaban benar, contoh, dan tip.',
           'Buka tab Pelafalan: putar audio, tirukan keras-keras, lalu centang daftar periksa. Daftar itu penilaian mandiri, bukan penilaian suara otomatis.']
    footer = ('Sumber/acuan: kosakata JLPT N5 (batas kata dan kanji memakai daftar Tanos; bacaan dicek dengan pyopenjtalk dan Tanos; 曇り, 帽子, dan コート ditandai tambahan di luar 15 kata inti). '
              'Tidak ada data yang disalin langsung dari JMdict/Tanos ke halaman. Audio: VOICEVOX:春日部つむぎ (Kasukabe Tsumugi). Kelas dibuat dengan bantuan Claude.')
    shell_data_page(shell, OUT, 'Vocab 35 · Jepang JLPT N5 · Cuaca dan Musim', 'Vocab 35: Jepang JLPT N5 · Cuaca dan Musim', sub, how, footer, data)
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
