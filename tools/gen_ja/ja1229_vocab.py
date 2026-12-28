"""Bangun Vocab-45 Jepang N5 (Selasa 29 Des 2026): Rumah dan Kamar. Shell = vocab-9 (Jepang), furigana atas + romaji bawah selalu tampil."""
import sys, os, re
sys.path.insert(0, os.path.dirname(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'gen_zh'))
import zhlib
from zhlib import shell_data_page, HL_CSS
from jalib8 import JA8_CSS, Sent8
from jaann import ANN_JS, ANN_CSS
from ja1229_v_data import *
ROOT = '/home/claude/vocab-1'
OUT = ROOT + '/vocab-45/2026-12/vocab-45_selasa_29_12_2026.html'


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
     (S('頭|あたま|atama が 痛い|いたい|itai です 。'), 'Formal: menyatakan bagian tubuh yang sakit dengan です (sopan)', S('頭|あたま|atama 、 痛い|いたい|itai 。'), 'Sehari-hari: が dan です dihilangkan, bentuk biasa'),
     (S('私|わたし|watashi は 風邪|かぜ|kaze です 。'), 'Formal: menyatakan sakit flu dengan です (sopan)', S('風邪|かぜ|kaze だ|da よ 。'), 'Sehari-hari: だ + よ (ucapan santai, akrab)'),
     (S('大丈夫|だいじょうぶ|daijoubu です か 。'), 'Formal: menanyakan keadaan orang lain (sopan)', S('大丈夫|だいじょうぶ|daijoubu ？'), 'Sehari-hari: です か dihilangkan; nada naik di akhir'),
    ]
    r = ''.join('<tr><td>%s<br><span class="ir" lang="id">%s</span></td><td>%s<br><span class="ir" lang="id">%s</span></td></tr>' % (a.glyph(), an, b.glyph(), bn) for a, an, b, bn in rows)
    return '<h3 lang="id">Formal dan sehari-hari</h3><p class="instr" lang="id">Pasangan ungkapan saat membicarakan kesehatan: bentuk sopan dan ucapan santai.</p><div class="tw"><table><thead><tr><th>Formal</th><th>Sehari-hari</th></tr></thead><tbody>%s</tbody></table></div>' % r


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
    o, w = arti_q('病院', ['医者', '薬', '風邪'], 2)
    add('Apa arti %s?' % gl('病院'), [SHORT[x] for x in o], 2, w, '病院 びょういん = rumah sakit; klinik. 医者 いしゃ = dokter (orangnya).')
    o, w = arti_q('薬', ['病気', '風邪', '熱'], 0)
    add('Apa arti %s?' % gl('薬'), [SHORT[x] for x in o], 0, w, '薬 くすり = obat. Obat “diminum” (飲みます).')
    o, w = arti_q('頭', ['手', '足', '目'], 3)
    add('Apa arti %s?' % gl('頭'), [SHORT[x] for x in o], 3, w, '頭 あたま = kepala. 手 て = tangan; 足 あし = kaki; 目 め = mata.')
    o, w = arti_q('歯', ['目', '手', '頭'], 1)
    add('Apa arti %s?' % gl('歯'), [SHORT[x] for x in o], 1, w, '歯 は = gigi (ha), bukan partikel は (wa).')
    o, w = arti_q('元気', ['病気', '痛い', '大丈夫'], 2)
    add('Apa arti %s?' % gl('元気'), [SHORT[x] for x in o], 2, w, '元気 げんき = sehat; bugar. Lawannya 病気 (びょうき) = sakit.')
    o, w = arti_q('休みます', ['病院', '薬', '元気'], 0)
    add('Apa arti %s?' % gl('休みます'), [SHORT[x] for x in o], 0, w, '休みます やすみます = istirahat; tidak masuk (kerja). Bentuk te: 休んで.')
    o, w = arti_q('お腹', ['体', '頭', '歯'], 3)
    add('Apa arti %s?' % gl('お腹'), [SHORT[x] for x in o], 3, w, 'お腹 おなか = perut (kata tambahan hari ini).')
    o, w = hz_q('医者', 'dokter', ['病院', '薬', '風邪'], 1)
    add('Kata Jepang untuk “dokter” adalah …', [gl(x) for x in o], 1, w, '医者 いしゃ = dokter; 病院 びょういん = rumah sakit.')
    o, w = hz_q('足', 'kaki', ['手', '目', '頭'], 3)
    add('Kata Jepang untuk “kaki” adalah …', [gl(x) for x in o], 3, w, '足 あし = kaki; 手 て = tangan.')
    o, w = hz_q('痛い', 'sakit (nyeri)', ['病気', '元気', '風邪'], 0)
    add('Kata Jepang untuk “sakit (nyeri)” adalah …', [gl(x) for x in o], 0, w, '痛い いたい = nyeri; 病気 びょうき = penyakit.')
    why = ['Benar. {痛い:痛い (itai)} = sakit: 頭が 痛いです. ' + ex_for('痛い'),
           '{薬:薬 (kusuri)} = obat; kata benda, tidak cocok sebagai “sakit” setelah 頭が. ' + ex_for('薬'),
           '{医者:医者 (isha)} = dokter; kata benda orang, bukan keadaan sakit. ' + ex_for('医者'),
           '{病院:病院 (byouin)} = rumah sakit; tempat, bukan perasaan sakit. ' + ex_for('病院')]
    add('Kepalaku sakit: %s' % S('頭|あたま|atama が ___|＿ です 。').glyph(), [gl(x) for x in ['痛い', '薬', '医者', '病院']], 0, [kw(x) for x in why], '頭が 痛いです = kepalaku sakit.')
    why = ['{薬:薬 (kusuri)} = obat; bukan tempat, tidak bisa ditandai へ pada 行きます. ' + ex_for('薬'),
           '{風邪:風邪 (kaze)} = flu; penyakit, bukan tempat yang dituju. ' + ex_for('風邪'),
           'Benar. {病院:病院 (byouin)} = rumah sakit: 病院へ 行きます. ' + ex_for('病院'),
           '{熱:熱 (netsu)} = demam; keadaan badan, bukan tempat. ' + ex_for('熱')]
    add('Aku pergi ke rumah sakit: %s' % S('私|わたし|watashi は ___|＿ へ 行きます|いきます|ikimasu 。').glyph(), [gl(x) for x in ['薬', '風邪', '病院', '熱']], 2, [kw(x) for x in why], '病院へ 行きます = pergi ke rumah sakit.')
    why = ['{病気:病気 (byouki)} = penyakit; tidak cocok dengan を 休みます. ' + ex_for('病気'),
           '{元気:元気 (genki)} = sehat; tidak membentuk kalimat “tidak masuk kantor”. ' + ex_for('元気'),
           '{大丈夫:大丈夫 (daijoubu)} = baik-baik saja; bukan kata kerja. ' + ex_for('大丈夫'),
           'Benar. {休みます:休みます (yasumimasu)} = tidak masuk: 会社を 休みます. ' + ex_for('休みます')]
    add('Hari ini aku tidak masuk kantor: %s' % S('今日|きょう|kyou は 会社|かいしゃ|kaisha を ___|＿ 。').glyph(), [gl(x) for x in ['病気', '元気', '大丈夫', '休みます']], 3, [kw(x) for x in why], '会社を 休みます = tidak masuk kantor.')
    return dict(t='mcq', title='Pilihan ganda: kosakata kesehatan', instr='Pilih satu jawaban. Pembahasan muncul setelah menjawab.', qs=qs)


def fills():
    qs = []
    def add(dsl, hint, ans, show, e, tip):
        qs.append(dict(q=S(dsl).glyph(), ans=ans, show=show, e=kw(e), hint=hint, tip=tip))
    add('頭|あたま|atama が ___| です 。', 'sakit (nyeri); kata sifat い, kana, romaji, atau kanji', ['いたい', 'itai', '痛い'], 'いたい itai (痛い)', '“Sakit” = {痛い:痛い}. ' + ex_for('痛い'), '痛い sakit; 病気 penyakit.')
    add('___| は やさしい|yasashii です 。', 'dokter; kana, romaji, atau kanji', ['いしゃ', 'isha', '医者'], 'いしゃ isha (医者)', '“Dokter” = {医者:医者}. ' + ex_for('医者'), '医者 dokter; 病院 rumah sakit.')
    add('___| が 痛い|いたい|itai です 。', 'gigi; kana, romaji, atau kanji', ['は', 'ha', '歯'], 'は ha (歯)', '“Gigi” = {歯:歯}. ' + ex_for('歯'), '歯 (ha) gigi; partikel は dibaca wa.')
    add('母|はは|haha は ___| です 。', 'sakit (penyakit); kata benda, kana, romaji, atau kanji', ['びょうき', 'byouki', '病気'], 'びょうき byouki (病気)', '“Penyakit; sakit” = {病気:病気}. ' + ex_for('病気'), '病気 sakit; 元気 sehat.')
    add('私|わたし|watashi は ___| です 。', 'sehat; kana, romaji, atau kanji', ['げんき', 'genki', '元気'], 'げんき genki (元気)', '“Sehat” = {元気:元気}. ' + ex_for('元気'), '元気 sehat; 病気 sakit.')
    add('今日|きょう|kyou は 会社|かいしゃ|kaisha を ___| 。', 'tidak masuk; kata kerja ます, kana, romaji, atau kanji', ['やすみます', 'yasumimasu', '休みます'], 'やすみます yasumimasu (休みます)', '“Istirahat; tidak masuk” = {休みます:休みます}. ' + ex_for('休みます'), '休みます istirahat; bentuk te: 休んで.')
    add('___| が 出ます|でます|demasu 。', 'batuk; kana, romaji, atau kanji', ['せき', 'seki', '咳'], 'せき seki (咳)', '“Batuk” = {咳:咳}. ' + ex_for('咳'), '咳が 出ます = batuk.')
    return dict(t='fill', title='Isian', instr='Ketik jawaban lalu tekan Periksa. Kana, romaji, atau kanji diterima.', qs=qs)


def fitur_table():
    rows = ''
    for n, (t, nar, exs, note) in enumerate(FITUR, 1):
        cells = '<br>'.join(W(e).glyph() for e in exs)
        rows += '<tr><td>%s</td><td>%s</td><td lang="id">%s<br><audio controls preload="metadata" src="audio/v45-ja-fitur%d.mp3" style="width:100%%;margin-top:6px"></audio><a class="dl" href="audio/v45-ja-fitur%d.mp3" download>Unduh mp3</a></td></tr>' % (t, cells, note, n, n)
    return ('<h3 lang="id">Bunyi dan tekanan yang perlu dijaga</h3><p class="instr" lang="id">Tiap baris punya audio contoh cara ngomongnya: dengarkan, lalu tirukan saat jeda.</p>'
            '<div class="tw"><table><thead><tr><th>Fitur</th><th>Contoh hari ini</th><th>Catatan dan audio</th></tr></thead><tbody>%s</tbody></table></div>'
            '<p class="instr" lang="id">Pasangan yang paling sering tertukar hari ini: 病院 (byouin) dan 病気 (byouki), 目 (me) dan 手 (te), 足 (ashi) dan 朝 (asa), serta 風邪 dan 風 (sama-sama kaze). Latihan ada di bawah.</p>') % rows


def rd_item(sf):
    v = VD[sf]; ro = v[2] if v[1] == sf or not re.search(r'[一-鿿]', sf) else '%s (%s)' % (v[2], v[1])
    return [sf, ro, SHORT[sf], col(sf) if sf in FIX else 1]


def pron_blocks():
    items = [dict(w='Semua kata berurutan', m='listen and repeat penuh', n='Satu file: tiap kata dan kalimat contohnya, lalu jeda untuk menirukan.', a='audio/v45-ja-semua.mp3')]
    for i, v in enumerate(V, 1):
        sf = v[0]
        items.append(dict(w=W(sf).glyph(), m=SHORT[sf], rd=[rd_item(sf)], n=v[7], a='audio/v45-ja-w%02d.mp3' % i))
    b1 = dict(t='pron', title='Dengar lalu tirukan: 15 kata + 3 kata tambahan', instr='Setiap audio: kata, jeda, kalimat contoh, jeda untuk menirukan, lalu kata sekali lagi. Putar ulang sesukamu.', items=items)
    pit = []
    for n, (t, its, nt) in enumerate(PAIRS, 1):
        w = '<br>'.join(W(e).glyph() for e in its)
        pit.append(dict(w=w, m=t, rd=[rd_item(e) for e in its], n=nt + ' Tiap kata diikuti kalimat pendek.', a='audio/v45-ja-pair%d.mp3' % n))
    chk = ['Saya mengucap びょう dan じょう sebagai “byoo” dan “joo” (o panjang), bukan “byo” dan “jo”.',
           'Saya menahan ん sebagai satu ketukan penuh pada 病院 dan 元気.',
           'Saya mengucap め (me) dan て (te) dengan konsonan awal yang jelas berbeda.',
           'Saya mengucap し pada 足 (ashi) dan さ pada 朝 (asa) dengan jelas berbeda.',
           'Saya bisa mengucap 頭が 痛いです dan 大丈夫ですか↗ dengan lancar, nada akhir pertanyaan naik.']
    b2 = dict(t='pron', title='Pasangan bunyi mirip dan sering tertukar', instr='Dengarkan perbedaannya, lalu tirukan.', items=pit, check=chk)
    return b1, b2


def pron_mcq():
    qs = []
    def add(q, opts, ans, why, tip): qs.append(dict(q=q, opts=opts, ans=ans, why=[kw(w) for w in why], tip=tip))
    add('Berapa ketukan (mora) %s?' % gl('病院'), ['2 ketukan', '3 ketukan', '4 ketukan (びょ, う, い, ん)', '6 ketukan'], 2,
        ['Terlalu sedikit: びょういん terdiri atas びょ, う, い, ん. ' + ex_for('病院'),
         'Hampir: ん tetap satu ketukan sendiri, jadi totalnya bukan tiga. ' + ex_for('病院'),
         'Benar. びょ (1) + う (1) + い (1) + ん (1) = 4 ketukan; びょ ditulis dua kana tetapi satu ketukan. ' + ex_for('病院'),
         'Terlalu banyak: ょ kecil tidak dihitung terpisah. ' + ex_for('病院')], 'Kana kecil ゃゅょ menyatu dengan kana sebelumnya (satu ketukan); ん dan ッ dihitung sendiri.')
    add('Bagaimana %s dibaca?' % gl('大丈夫'), ['da-i-jo-o-bu (じょう = “joo”, 5 ketukan)', 'da-i-jo-bu (tanpa o panjang)', 'da-i-ju-bu', 'da-i-zo-u-pu'], 0,
        ['Benar. じょう dibaca “joo”: o diperpanjang, dihitung dua ketukan. ' + ex_for('大丈夫'),
         'Itu memendekkan じょう menjadi じょ; vokal う memperpanjang o. ' + ex_for('大丈夫'),
         'Vokalnya ょ (yo), bukan ゅ (yu). ' + ex_for('大丈夫'),
         'Bunyi awalnya じ (ji), bukan ず (zu), dan akhirnya ぶ (bu), bukan ぷ (pu). ' + ex_for('大丈夫')], 'う setelah お/ょ memanjangkan vokal: じょう = joo.')
    add('Apa bedanya %s dan %s?' % (gl('目'), gl('手')), ['Konsonan awalnya: め (m, bibir) lawan て (t, ujung lidah)', 'Vokalnya berbeda', 'Jumlah ketukannya berbeda', 'Keduanya dibaca persis sama'], 0,
        ['Benar. め = me (bibir menutup, bunyi hidung), て = te (ujung lidah menyentuh gigi). Maknanya jauh: mata lawan tangan. ' + ex_for('目'),
         'Vokalnya sama-sama e. ' + ex_for('手'),
         'Keduanya satu ketukan. ' + ex_for('手'),
         'Bunyinya tidak sama: m dan t berbeda. ' + ex_for('目')], 'm = bibir tertutup; t = ujung lidah ke gigi atas.')
    add('Bagaimana %s dibaca, dan apa bedanya dengan partikel は?' % gl('歯'), ['歯 dibaca ha; partikel は dibaca wa', 'Keduanya selalu dibaca wa', 'Keduanya selalu dibaca ha', '歯 dibaca hi'], 0,
        ['Benar. Sebagai kata, 歯 dibaca は (ha) = gigi; sebagai partikel topik, は dibaca wa. ' + ex_for('歯'),
         'Partikel は memang wa, tetapi 歯 (kata “gigi”) dibaca ha. ' + ex_for('歯'),
         'Partikel は dibaca wa, bukan ha. ' + ex_for('歯'),
         'Bacaan 歯 adalah は (ha), bukan ひ (hi). ' + ex_for('歯')], 'は sebagai partikel = wa; 歯 = ha.')
    add('Apa bedanya %s dan %s?' % (gl('足'), gl('朝')), ['Konsonan kedua: し (sh) lawan さ (s)', 'Awalnya berbeda', 'Jumlah ketukannya berbeda', 'Keduanya dibaca persis sama'], 0,
        ['Benar. あし = a-shi (sh), あさ = a-sa (s). Maknanya: kaki lawan pagi. ' + ex_for('足'),
         'Awal keduanya sama (あ). ' + ex_for('朝'),
         'Keduanya dua ketukan. ' + ex_for('足'),
         'Bunyinya berbeda di konsonan kedua. ' + ex_for('朝')], 'し = shi (desis lembut); さ = sa.')
    return dict(t='mcq', title='Pilihan ganda: pelafalan', instr='Pilih satu jawaban. Pembahasan muncul setelah menjawab.', qs=qs)


from ja1215_vocab import EXTRA as _OLDEXTRA
EXTRA = dict(_OLDEXTRA)
EXTRA.update({'ざ': ('', 'za'), 'ん': ('', 'n'), 'ー': ('', 'chōonpu')})
_K = {'病': ('びょう', 'byou'), '院': ('いん', 'in'), '医': ('い', 'i'), '者': ('しゃ', 'sha'), '薬': ('くすり', 'kusuri'), '風': ('かぜ', 'kaze'), '邪': ('', 'ja'), '頭': ('あたま', 'atama'), '体': ('からだ', 'karada'), '歯': ('は', 'ha'),
      '手': ('て', 'te'), '足': ('あし', 'ashi'), '目': ('め', 'me'), '痛': ('いた', 'ita'), '気': ('き', 'ki'), '元': ('げん', 'gen'), '休': ('やす', 'yasu'), '大': ('だい', 'dai'), '丈': ('じょう', 'jou'), '夫': ('ぶ', 'bu'),
      '熱': ('ねつ', 'netsu'), '腹': ('はら', 'hara'), '咳': ('せき', 'seki'), '重': ('おも', 'omo'), '朝': ('あさ', 'asa'), '雨': ('あめ', 'ame'), '飴': ('あめ', 'ame'), '今': ('きょ', 'kyo'), '日': ('う', 'u'), '会': ('かい', 'kai'), '社': ('しゃ', 'sha'),
      '行': ('い', 'i'), '飲': ('の', 'no'), '出': ('で', 'de'), '母': ('はは', 'haha'), '私': ('わたし', 'watashi'), '冷': ('つめ', 'tsume'), '白': ('しろ', 'shiro'), '小': ('ちい', 'chii'), '涼': ('すず', 'suzu'), '先': ('せん', 'sen'), '生': ('せい', 'sei')}
for k, (f, r) in _K.items(): EXTRA.setdefault(k, (f, r))
EXTRA.update({'お腹': ('おなか', 'onaka'), 'おなか': ('', 'onaka'), '病院': ('びょういん', 'byouin'), '医者': ('いしゃ', 'isha'), '風邪': ('かぜ', 'kaze'), '病気': ('びょうき', 'byouki'), '元気': ('げんき', 'genki'), '休みます': ('やすみます', 'yasumimasu'),
              '大丈夫': ('だいじょうぶ', 'daijoubu'), '痛い': ('いたい', 'itai'), '熱': ('ねつ', 'netsu'), '咳': ('せき', 'seki'), '頭': ('あたま', 'atama'), '体': ('からだ', 'karada'), '歯': ('は', 'ha'), '薬': ('くすり', 'kusuri'), '重い': ('おもい', 'omoi'),
              'びょういん': ('', 'byouin'), 'いしゃ': ('', 'isha'), 'くすり': ('', 'kusuri'), 'かぜ': ('', 'kaze'), 'あたま': ('', 'atama'), 'からだ': ('', 'karada'), 'は': ('', 'wa'), 'て': ('', 'te'), 'あし': ('', 'ashi'), 'め': ('', 'me'), 'いたい': ('', 'itai'),
              'びょうき': ('', 'byouki'), 'げんき': ('', 'genki'), 'やすみます': ('', 'yasumimasu'), 'だいじょうぶ': ('', 'daijoubu'), 'ねつ': ('', 'netsu'), 'せき': ('', 'seki'), 'じょう': ('', 'jou'), 'びょう': ('', 'byou'), 'いん': ('', 'in'),
              'き': ('', 'ki'), 'げん': ('', 'gen'), 'ぶ': ('', 'bu'), 'じょ': ('', 'jo'), 'じゅ': ('', 'ju'), 'ず': ('', 'zu'), 'ぷ': ('', 'pu'), 'ひ': ('', 'hi'), 'し': ('', 'shi'), 'さ': ('', 'sa'), 'ま': ('', 'ma'), 'と': ('', 'to'), 'あさ': ('', 'asa'),
              '朝': ('あさ', 'asa'), '風': ('かぜ', 'kaze'), '会社': ('かいしゃ', 'kaisha'), '今日': ('きょう', 'kyou'), '先生': ('せんせい', 'sensei'), '足': ('あし', 'ashi'), '手': ('て', 'te'), '目': ('め', 'me'),
              'あ': ('', 'a'), 'ありません': ('', 'arimasen'), 'じ': ('', 'ji'), 'せい': ('', 'sei'), 'せん': ('', 'sen'), 'せんせい': ('', 'sensei'), 'た': ('', 'ta'), 'だ': ('', 'da'), 'び': ('', 'bi'), 'びょ': ('', 'byo'),
              'へ': ('', 'e'), 'やすんで': ('', 'yasunde'), 'よ': ('', 'yo'), 'ッ': ('', 'tsu kecil'), '願いします': ('ねがいします', 'negaishimasu'), '願': ('ねが', 'nega'), '邪': ('じゃ', 'ja')})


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
            {'t': 'html', 'html': '<h3 lang="id">15 kata tema “Kesehatan: ke dokter dan apotek” (+3 kata tambahan)</h3><p class="instr" lang="id">Tema sama dengan Listening 46 dan Grammar+Writing 45 hari ini. 15 kata inti: 病院, 医者, 薬, 風邪, 頭, 体, 歯, 手, 足, 目, 痛い, 病気, 元気, 休みます, 大丈夫. Tiga kartu terakhir (熱, お腹, 咳) adalah kata tambahan. Kanji di luar 79 kanji N5 (病, 院, 医, 者, 薬, 風, 邪, 頭, 体, 歯, 手, 足, 目, 痛, 元, 丈, 夫, 熱, 腹, 咳) diberi furigana di atas; romaji selalu tampil di bawah setiap teks Jepang. Warna tiap kata sama di tulisan, bacaan, arti, dan contoh.</p><div class="vcs">' + cards() + '</div>'},
            {'t': 'html', 'html': form_table()}]},
        {'id': 'pilihan', 'label': '2 · Pilihan ganda', 'blocks': [mcq_vocab()]},
        {'id': 'isian', 'label': '3 · Isian', 'blocks': [fills()]},
        {'id': 'lafal', 'label': '4 · Pelafalan', 'blocks': [{'t': 'html', 'html': fitur_table()}, b1, b2, pron_mcq()]},
    ]}
    data['ro'] = ro_dict()
    shell = ROOT + '/vocab-9/2026-12/vocab-9_kamis_3_12_2026.html'
    sub = 'Fase 1, Selasa 29 Desember 2026. 15 kata tema kesehatan: ke dokter dan apotek (sama dengan Listening 46 hari ini) plus 3 kata tambahan, pilihan ganda, isian, dan bagian Pelafalan dengan audio “dengar lalu tirukan”.'
    how = ['Mulai dari tab Kartu: baca kata, bacaan, dan contoh. Furigana (kana di atas kanji) bisa dimatikan; romaji di bawah setiap teks Jepang selalu tampil. Terjemahan menyembunyikan arti Indonesia. Warna kata tetap.',
           'Kerjakan Pilihan ganda dan Isian. Setiap jawaban salah dibahas: kenapa salah, jawaban benar, contoh, dan tip.',
           'Buka tab Pelafalan: putar audio, tirukan keras-keras, lalu centang daftar periksa. Daftar itu penilaian mandiri, bukan penilaian suara otomatis.']
    footer = ('Sumber/acuan: kosakata JLPT N5 (batas kata dan kanji memakai daftar Tanos; bacaan dicek dengan pyopenjtalk dan Tanos; 熱, お腹, dan 咳 ditandai tambahan di luar 15 kata inti). '
              'Tidak ada data yang disalin langsung dari JMdict/Tanos ke halaman. Audio: VOICEVOX:春日部つむぎ (Kasukabe Tsumugi). Kelas dibuat dengan bantuan Claude.')
    shell_data_page(shell, OUT, 'Vocab 45 · Jepang JLPT N5 · Kesehatan: ke Dokter dan Apotek', 'Vocab 45: Jepang JLPT N5 · Kesehatan: ke Dokter dan Apotek', sub, how, footer, data)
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
