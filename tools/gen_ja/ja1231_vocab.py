"""Bangun Vocab-49 Jepang N5 (Kamis 31 Des 2026): Akhir Tahun dan Tahun Baru di Jepang. Shell = vocab-9 (Jepang), furigana atas + romaji bawah selalu tampil."""
import sys, os, re
sys.path.insert(0, os.path.dirname(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'gen_zh'))
import zhlib
from zhlib import shell_data_page, HL_CSS
from jalib8 import JA8_CSS, Sent8
from jaann import ANN_JS, ANN_CSS
from ja1231_v_data import *
ROOT = '/tmp/vocab-ja'
OUT = ROOT + '/vocab-49/2026-12/vocab-49_kamis_31_12_2026.html'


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
     (S('あけまして|akemashite おめでとう|omedetou ございます|gozaimasu 。'), 'Formal: salam tahun baru yang lengkap dan sopan', S('あけおめ|akeome 。'), 'Sehari-hari: singkatan akrab antarteman (あけおめ), jangan dipakai kepada atasan'),
     (S('今年|ことし|kotoshi も よろしく|yoroshiku おねがいします|onegaishimasu 。'), 'Formal: “tahun ini pun mohon bantuannya” (sopan)', S('今年|ことし|kotoshi も よろしく|yoroshiku 。'), 'Sehari-hari: おねがいします dihilangkan'),
     (S('私|わたし|watashi は お年玉|おとしだま|otoshidama を もらいます|moraimasu 。'), 'Formal: menerima otoshidama (bentuk sopan ます)', S('お年玉|おとしだま|otoshidama 、 もらった|moratta 。'), 'Sehari-hari: bentuk biasa もらった (sudah menerima), partikel を dihilangkan'),
    ]
    r = ''.join('<tr><td>%s<br><span class="ir" lang="id">%s</span></td><td>%s<br><span class="ir" lang="id">%s</span></td></tr>' % (a.glyph(), an, b.glyph(), bn) for a, an, b, bn in rows)
    return '<h3 lang="id">Formal dan sehari-hari</h3><p class="instr" lang="id">Pasangan ungkapan di masa tahun baru: bentuk sopan dan ucapan santai.</p><div class="tw"><table><thead><tr><th>Formal</th><th>Sehari-hari</th></tr></thead><tbody>%s</tbody></table></div>' % r


def arti_q(target, distract, pos):
    order = list(distract); order.insert(pos, target); why = []
    for o in order:
        if o == target: why.append('Benar. {%s:%s} = %s. %s' % (o, gl_txt(o), VD[o][3], ex_for(o)))
        else: why.append('“%s” adalah arti {%s:%s}, bukan %s. %s' % (SHORT[o], o, gl_txt(o), SHORT[target], ex_for(o)))
    return order, [kw(w) for w in why]


def hz_q(target, gloss, distract, pos):
    order = list(distract); order.insert(pos, target); why = []
    for o in order:
        if o == target: why.append('Benar. {%s:%s} = %s. %s' % (o, gl_txt(o), SHORT[o], ex_for(o)))
        else: why.append('{%s:%s} = %s, bukan “%s”. %s' % (o, gl_txt(o), SHORT[o], gloss, ex_for(o)))
    return order, [kw(w) for w in why]


def gl_txt(sf):
    v = VD[sf]; return sf if v[1] == sf else '%s (%s)' % (sf, v[1])


def mcq_vocab():
    qs = []
    def add(q, opts, ans, why, tip): qs.append(dict(q=q, opts=opts, ans=ans, why=why, tip=tip))
    o, w = arti_q('神社', ['初詣', 'お正月', '家族'], 1)
    add('Apa arti %s?' % gl('神社'), [SHORT[x] for x in o], 1, w, '神社 じんじゃ = kuil Shinto; 初詣 はつもうで = kunjungan pertama ke kuil pada tahun baru.')
    o, w = arti_q('年賀状', ['お年玉', 'おせち', 'おもち'], 3)
    add('Apa arti %s?' % gl('年賀状'), [SHORT[x] for x in o], 3, w, '年賀状 ねんがじょう = kartu tahun baru (ditulis dan dikirim 書きます / 出します).')
    o, w = arti_q('お年玉', ['年賀状', '神社', '大みそか'], 0)
    add('Apa arti %s?' % gl('お年玉'), [SHORT[x] for x in o], 0, w, 'お年玉 おとしだま = uang tahun baru untuk anak; diterima (もらいます) dari kerabat.')
    o, w = arti_q('去年', ['今年', '来年', '新しい'], 2)
    add('Apa arti %s?' % gl('去年'), [SHORT[x] for x in o], 2, w, 'Urutan: 去年 きょねん (lalu) → 今年 ことし (ini) → 来年 らいねん (depan).')
    o, w = arti_q('来年', ['去年', '今年', '休み'], 1)
    add('Apa arti %s?' % gl('来年'), [SHORT[x] for x in o], 1, w, '来年 らいねん = tahun depan; 来 = datang/akan datang.')
    o, w = arti_q('もらいます', ['書きます', '出します', '休み'], 3)
    add('Apa arti %s?' % gl('もらいます'), [SHORT[x] for x in o], 3, w, 'もらいます = menerima; lawannya あげます = memberi.')
    o, w = arti_q('出します', ['書きます', 'もらいます', '新しい'], 0)
    add('Apa arti %s?' % gl('出します'), [SHORT[x] for x in o], 0, w, '出します だします = mengirim (surat) / mengeluarkan; 出ます でます = keluar.')
    o, w = hz_q('お正月', 'tahun baru', ['大みそか', '家族', '休み'], 2)
    add('Kata Jepang untuk “tahun baru” (hari-hari awal Januari) adalah …', [gl(x) for x in o], 2, w, 'お正月 = tahun baru; 大みそか = malam 31 Desember.')
    o, w = hz_q('大みそか', 'malam tahun baru (31 Desember)', ['お正月', '今年', '初詣'], 1)
    add('Kata Jepang untuk “malam tahun baru (31 Desember)” adalah …', [gl(x) for x in o], 1, w, '大みそか おおみそか = hari terakhir tahun.')
    o, w = hz_q('新しい', 'baru', ['休み', '家族', '去年'], 3)
    add('Kata Jepang untuk “baru” adalah …', [gl(x) for x in o], 3, w, '新しい あたらしい = baru; kata sifat い.')
    why = ['Benar. {もらいます:もらいます (moraimasu)} = menerima: おじいさん から お年玉 を もらいます. ' + ex_for('もらいます'),
           '{書きます:書きます (kakimasu)} = menulis; tidak cocok dengan “menerima dari kakek”. ' + ex_for('書きます'),
           '{出します:出します (dashimasu)} = mengirim atau mengeluarkan; arah sebaliknya dari menerima. ' + ex_for('出します'),
           '{休み:休み (yasumi)} = libur; kata benda, bukan kata kerja. ' + ex_for('休み')]
    add('Aku menerima otoshidama dari kakek: %s' % S('私|わたし|watashi は おじいさん から お年玉|おとしだま|otoshidama を ___|＿ 。').glyph(), [gl(x) for x in ['もらいます', '書きます', '出します', '休み']], 0, [kw(x) for x in why], 'から (dari) + benda + を もらいます = menerima benda dari ~.')
    why = ['{出します:出します (dashimasu)} = mengirim; maknanya mirip, tetapi soal ini meminta “menulis”. ' + ex_for('出します'),
           '{もらいます:もらいます (moraimasu)} = menerima; bukan menulis. ' + ex_for('もらいます'),
           'Benar. {書きます:書きます (kakimasu)} = menulis: 年賀状 を 書きます. ' + ex_for('書きます'),
           '{新しい:新しい (atarashii)} = baru; kata sifat, bukan kata kerja. ' + ex_for('新しい')]
    add('Aku menulis kartu tahun baru: %s' % S('年賀状|ねんがじょう|nengajou を ___|＿ 。').glyph(), [gl(x) for x in ['出します', 'もらいます', '書きます', '新しい']], 2, [kw(x) for x in why], '書きます = menulis; 出します = mengirim (dilakukan setelah menulis).')
    return dict(t='mcq', title='Pilihan ganda: kosakata tahun baru', instr='Pilih satu jawaban. Pembahasan muncul setelah menjawab.', qs=qs)


def fills():
    qs = []
    def add(dsl, hint, ans, show, e, tip):
        qs.append(dict(q=S(dsl).glyph(), ans=ans, show=show, e=kw(e), hint=hint, tip=tip))
    add('一月|いちがつ|ichigatsu 一日|ついたち|tsuitachi に ___| に 行きます|いきます|ikimasu 。', 'kunjungan pertama ke kuil; kana, romaji, atau kanji', ['はつもうで', 'hatsumoude', '初詣'], 'はつもうで hatsumoude (初詣)', '“Hatsumoude” = {初詣:初詣}. ' + ex_for('初詣'), '初詣 に 行きます = pergi hatsumoude.')
    add('大みそか|おおみそか|oomisoka に ___| を 食べます|たべます|tabemasu 。', 'soba tahun baru; kana, romaji, atau kanji', ['としこしそば', 'toshikoshisoba', '年越しそば'], 'としこしそば toshikoshisoba (年越しそば)', '“Soba tahun baru” = {年越しそば:年越しそば}. ' + ex_for('年越しそば'), '大みそか に 年越しそば を 食べます.')
    add('私|わたし|watashi は おじいさん から ___| を もらいます|moraimasu 。', 'uang tahun baru untuk anak; kana, romaji, atau kanji', ['おとしだま', 'otoshidama', 'お年玉'], 'おとしだま otoshidama (お年玉)', '“Otoshidama” = {お年玉:お年玉}. ' + ex_for('お年玉'), 'お年玉 を もらいます = menerima otoshidama.')
    add('___| は 十二月|じゅうにがつ|juunigatsu 三十一日|さんじゅういちにち|sanjuuichinichi です 。', 'malam tahun baru; kana, romaji, atau kanji', ['おおみそか', 'oomisoka', '大みそか'], 'おおみそか oomisoka (大みそか)', '“Malam tahun baru” = {大みそか:大みそか}. ' + ex_for('大みそか'), '大みそか = 31 Desember.')
    add('___| は 日本|にほん|nihon へ 行きます|いきます|ikimasu 。', 'tahun depan; kana, romaji, atau kanji', ['らいねん', 'rainen', '来年'], 'らいねん rainen (来年)', '“Tahun depan” = {来年:来年}. ' + ex_for('来年'), '来年 tanpa に.')
    add('年賀状|ねんがじょう|nengajou を ___| 。', 'menulis; kata kerja ます, kana, romaji, atau kanji', ['かきます', 'kakimasu', '書きます'], 'かきます kakimasu (書きます)', '“Menulis” = {書きます:書きます}. ' + ex_for('書きます'), '書きます = menulis; 書いて = bentuk te.')
    add('___| は 家|いえ|ie で 休みました|やすみました|yasumimashita 。', 'tahun lalu; kana, romaji, atau kanji', ['きょねん', 'kyonen', '去年'], 'きょねん kyonen (去年)', '“Tahun lalu” = {去年:去年}. ' + ex_for('去年'), '去年 = tahun lalu.')
    return dict(t='fill', title='Isian', instr='Ketik jawaban lalu tekan Periksa. Kana, romaji, atau kanji diterima.', qs=qs)


def fitur_table():
    rows = ''
    for n, (t, nar, exs, note) in enumerate(FITUR, 1):
        cells = '<br>'.join(W(e).glyph() for e in exs)
        rows += '<tr><td>%s</td><td>%s</td><td lang="id">%s<br><audio controls preload="metadata" src="audio/v49-ja-fitur%d.mp3" style="width:100%%;margin-top:6px"></audio><a class="dl" href="audio/v49-ja-fitur%d.mp3" download>Unduh mp3</a></td></tr>' % (t, cells, note, n, n)
    return ('<h3 lang="id">Bunyi dan tekanan yang perlu dijaga</h3><p class="instr" lang="id">Tiap baris punya audio contoh cara ngomongnya: dengarkan, lalu tirukan saat jeda.</p>'
            '<div class="tw"><table><thead><tr><th>Fitur</th><th>Contoh hari ini</th><th>Catatan dan audio</th></tr></thead><tbody>%s</tbody></table></div>'
            '<p class="instr" lang="id">Pasangan yang paling sering tertukar hari ini: 来年 (rainen) dan 去年 (kyonen), 休み (yasumi) dan 安い (yasui), 出します (dashimasu) dan 出ます (demasu), serta 書きます (kakimasu) dan 聞きます (kikimasu). Latihan ada di bawah.</p>') % rows


def rd_item(sf):
    v = VD[sf]; ro = v[2] if v[1] == sf or not re.search(r'[一-鿿]', sf) else '%s (%s)' % (v[2], v[1])
    return [sf, ro, SHORT[sf], col(sf) if sf in FIX else 1]


def pron_blocks():
    items = [dict(w='Semua kata berurutan', m='listen and repeat penuh', n='Satu file: tiap kata dan kalimat contohnya, lalu jeda untuk menirukan.', a='audio/v49-ja-semua.mp3')]
    for i, v in enumerate(V, 1):
        sf = v[0]
        items.append(dict(w=W(sf).glyph(), m=SHORT[sf], rd=[rd_item(sf)], n=v[7], a='audio/v49-ja-w%02d.mp3' % i))
    b1 = dict(t='pron', title='Dengar lalu tirukan: 15 kata inti + 3 kata pendukung', instr='Setiap audio: kata, jeda, kalimat contoh, jeda untuk menirukan, lalu kata sekali lagi. Putar ulang sesukamu.', items=items)
    pit = []
    for n, (t, its, nt) in enumerate(PAIRS, 1):
        w = '<br>'.join(W(e).glyph() for e in its)
        pit.append(dict(w=w, m=t, rd=[rd_item(e) for e in its], n=nt + ' Tiap kata diikuti kalimat pendek.', a='audio/v49-ja-pair%d.mp3' % n))
    chk = ['Saya mengucap しょう, おお, dan じょう sebagai vokal panjang (“shoo”, “oo”, “joo”), bukan versi pendek.',
           'Saya menahan ん sebagai satu ketukan penuh pada 年賀状 dan 神社.',
           'Saya mengucap つ (tsu), ち (chi), dan し (shi) dengan jelas berbeda pada 初詣, おせち, dan お年玉.',
           'Saya mengucap ら pada 来年 dan もらいます sebagai satu ketukan ringan lidah, bukan r yang digulung.',
           'Saya bisa mengucap あけましておめでとうございます dan 今年もよろしくおねがいします dengan lancar, nada akhir turun.']
    b2 = dict(t='pron', title='Pasangan bunyi mirip dan sering tertukar', instr='Dengarkan perbedaannya, lalu tirukan.', items=pit, check=chk)
    return b1, b2




def pron_mcq():
    qs = []
    def add(q, opts, ans, why, tip): qs.append(dict(q=q, opts=opts, ans=ans, why=[kw(w) for w in why], tip=tip))
    add('Berapa ketukan (mora) %s?' % gl('年賀状'), ['3 ketukan', '4 ketukan', '5 ketukan (ね, ん, が, じょ, う)', '7 ketukan'], 2,
        ['Terlalu sedikit: ねんがじょう terdiri atas ね, ん, が, じょ, う. ' + ex_for('年賀状'),
         'Hampir: ん dan う masing-masing tetap satu ketukan, jadi totalnya bukan empat. ' + ex_for('年賀状'),
         'Benar. ね (1) + ん (1) + が (1) + じょ (1) + う (1) = 5 ketukan; じょ ditulis dua kana tetapi satu ketukan. ' + ex_for('年賀状'),
         'Terlalu banyak: ょ kecil tidak dihitung terpisah. ' + ex_for('年賀状')], 'Kana kecil ゃゅょ menyatu dengan kana sebelumnya (satu ketukan); ん dihitung sendiri.')
    add('Bagaimana %s dibaca?' % gl('お正月'), ['o-sho-o-ga-tsu (しょう = “shoo”, 5 ketukan)', 'o-sho-ga-tsu (tanpa o panjang)', 'o-shi-yo-u-ga-tsu', 'o-sho-o-ga-chi'], 0,
        ['Benar. しょう dibaca “shoo”: o diperpanjang, dihitung dua ketukan. ' + ex_for('お正月'),
         'Itu memendekkan しょう menjadi しょ; vokal う memperpanjang o. ' + ex_for('お正月'),
         'しょ ditulis satu ketukan “sho”, bukan “shi-yo”. ' + ex_for('お正月'),
         'Akhirnya つ (tsu), bukan ち (chi). ' + ex_for('お正月')], 'う setelah お/ょ memanjangkan vokal: しょう = shoo.')
    add('Apa bedanya %s dan %s?' % (gl('来年'), gl('去年')), ['らいねん: ra-i-ne-n (4 ketukan); きょねん: kyo-ne-n (3 ketukan)', 'Keduanya 4 ketukan', 'Hanya nadanya berbeda', 'Keduanya dibaca persis sama'], 0,
        ['Benar. らいねん = ra-i-ne-n (4), きょねん = kyo-ne-n (3); awalnya juga berbeda (ra / kyo). ' + ex_for('来年'),
         'きょねん hanya 3 ketukan karena きょ satu ketukan. ' + ex_for('去年'),
         'Bunyi awal dan jumlah ketukannya berbeda, bukan hanya nada. ' + ex_for('来年'),
         'Bunyinya tidak sama: ra-i-nen dan kyo-nen. ' + ex_for('去年')], 'らいねん = depan, きょねん = lalu.')
    add('Bagaimana %s dibaca?' % gl('大みそか'), ['oo-mi-so-ka (おお = o panjang, 5 ketukan)', 'o-mi-so-ka (tanpa o panjang)', 'dai-mi-so-ka', 'oo-mi-shi-ka'], 0,
        ['Benar. おお = “oo”, o panjang (dua ketukan): おお-み-そ-か = 5 ketukan. ' + ex_for('大みそか'),
         'Itu memendekkan おお menjadi お; 大 di sini dibaca おお. ' + ex_for('大みそか'),
         '大 dibaca だい pada kata lain, tetapi pada 大みそか dibaca おお. ' + ex_for('大みそか'),
         'Ketukan ketiga adalah そ (so), bukan し (shi). ' + ex_for('大みそか')], '大 dibaca おお pada 大みそか, 大きい; だい pada 大学, 大丈夫.')
    add('Apa bedanya %s dan %s?' % (gl('休み'), gl('安い')), ['Akhirnya: み (mi, libur) lawan い (i, murah)', 'Awalnya berbeda', 'Jumlah ketukannya berbeda', 'Keduanya dibaca persis sama'], 0,
        ['Benar. やすみ = ya-su-mi (libur), やすい = ya-su-i (murah). Salah ucap bisa mengubah arti. ' + ex_for('休み'),
         'Awal keduanya sama (やす). ' + ex_for('安い'),
         'Keduanya tiga ketukan. ' + ex_for('休み'),
         'Bunyinya berbeda di akhir. ' + ex_for('安い')], 'み = mi (bibir menutup); い = i.')
    return dict(t='mcq', title='Pilihan ganda: pelafalan', instr='Pilih satu jawaban. Pembahasan muncul setelah menjawab.', qs=qs)


from ja1215_vocab import EXTRA as _OLDEXTRA
EXTRA = dict(_OLDEXTRA)
EXTRA.update({'冬休み': ('ふゆやすみ', 'fuyuyasumi'), '餅': ('もち', 'mochi'), 'ぞうに': ('', 'zouni'), 'げます': ('', 'gemasu'), 'ぞ': ('', 'zo'), '寺': ('てら', 'tera'), '学': ('がく', 'gaku')})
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



EXTRA.update({'お正月': ('おしょうがつ', 'oshougatsu'), '正月': ('しょうがつ', 'shougatsu'), '大みそか': ('おおみそか', 'oomisoka'), '今年': ('ことし', 'kotoshi'), '来年': ('らいねん', 'rainen'), '去年': ('きょねん', 'kyonen'), '新しい': ('あたらしい', 'atarashii'),
              '休み': ('やすみ', 'yasumi'), '家族': ('かぞく', 'kazoku'), '神社': ('じんじゃ', 'jinja'), '初詣': ('はつもうで', 'hatsumoude'), '年賀状': ('ねんがじょう', 'nengajou'), 'お年玉': ('おとしだま', 'otoshidama'),
              '書きます': ('かきます', 'kakimasu'), '出します': ('だします', 'dashimasu'), '出ます': ('でます', 'demasu'), '聞きます': ('ききます', 'kikimasu'), '安い': ('やすい', 'yasui'), 'もらいます': ('', 'moraimasu'), 'おせち': ('', 'osechi'),
              '年越しそば': ('としこしそば', 'toshikoshisoba'), 'おもち': ('', 'omochi'), 'あけましておめでとう': ('', 'akemashite omedetou'), 'あけまして': ('', 'akemashite'), 'おめでとう': ('', 'omedetou'), 'ございます': ('', 'gozaimasu'),
              'よろしく': ('', 'yoroshiku'), 'おねがいします': ('', 'onegaishimasu'), 'あけおめ': ('', 'akeome'), 'もらった': ('', 'moratta'), '一月': ('いちがつ', 'ichigatsu'), '十二月': ('じゅうにがつ', 'juunigatsu'), '三十一日': ('さんじゅういちにち', 'sanjuuichinichi'),
              '一日': ('ついたち', 'tsuitachi'), '年': ('とし', 'toshi'), '月': ('つき', 'tsuki'), '大': ('おお', 'oo'), '正': ('しょう', 'shou'), '今': ('こ', 'ko'), '来': ('らい', 'rai'), '去': ('きょ', 'kyo'), '新': ('あたら', 'atara'), '休': ('やす', 'yasu'),
              '家': ('いえ', 'ie'), '族': ('ぞく', 'zoku'), '神': ('じん', 'jin'), '社': ('じゃ', 'ja'), '初': ('はつ', 'hatsu'), '詣': ('もうで', 'moude'), '賀': ('が', 'ga'), '状': ('じょう', 'jou'), '玉': ('だま', 'dama'), '書': ('か', 'ka'),
              '出': ('だ', 'da'), '越': ('こ', 'ko'), 'お': ('', 'o'), 'せ': ('', 'se'), 'ち': ('', 'chi'), 'も': ('', 'mo'), 'そ': ('', 'so'), 'ば': ('', 'ba'), 'み': ('', 'mi'), 'い': ('', 'i'), 'し': ('', 'shi'), 'つ': ('', 'tsu'), 'ら': ('', 'ra'),
              'ょ': ('', 'yo'), 'う': ('', 'u'), 'き': ('', 'ki'), 'か': ('', 'ka'), 'ん': ('', 'n'), 'ま': ('', 'ma'), 'す': ('', 'su'), 'じょ': ('', 'jo'), 'しょ': ('', 'sho'), 'じ': ('', 'ji'), 'ね': ('', 'ne'), 'が': ('', 'ga'), 'ざ': ('', 'za'),
              'や': ('', 'ya'), 'だ': ('', 'da'), 'お正': ('', 'oshou'), 'おお': ('', 'oo'), 'しょう': ('', 'shou'), 'じょう': ('', 'jou'), 'きょ': ('', 'kyo'), 'ね': ('', 'ne'), 'らいねん': ('', 'rainen'), 'きょねん': ('', 'kyonen'), 'やすみ': ('', 'yasumi'), 'やすい': ('', 'yasui'),
              'だします': ('', 'dashimasu'), 'でます': ('', 'demasu'), 'かきます': ('', 'kakimasu'), 'ききます': ('', 'kikimasu'), 'ねんがじょう': ('', 'nengajou'), 'おしょうがつ': ('', 'oshougatsu'), 'おおみそか': ('', 'oomisoka'), 'じんじゃ': ('', 'jinja'),
              'はつもうで': ('', 'hatsumoude'), 'おとしだま': ('', 'otoshidama'), 'ことし': ('', 'kotoshi'), 'としこしそば': ('', 'toshikoshisoba'), 'おせち': ('', 'osechi'), 'ら': ('', 'ra')})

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
            {'t': 'html', 'html': '<h3 lang="id">15 kata tema “Akhir Tahun dan Tahun Baru di Jepang” (+3 kata pendukung)</h3><p class="instr" lang="id">Tema sama dengan Listening 50 dan Grammar+Writing 49 hari ini. 15 kata inti: お正月, 大みそか, 今年, 来年, 去年, 新しい, 休み, 家族, 神社, 初詣, 年賀状, お年玉, 書きます, 出します, もらいます. Tiga kartu terakhir (おせち, 年越しそば, おもち) adalah kata pendukung. Kata bertanda “tambahan” berada di luar daftar Tanos N5 (kata tema tahun baru dan もらいます). Kanji di luar 79 kanji N5 (正, 去, 新, 家, 族, 神, 初, 詣, 賀, 状, 玉, 越) diberi furigana di atas; romaji selalu tampil di bawah setiap teks Jepang. Warna tiap kata sama di tulisan, bacaan, arti, dan contoh.</p><div class="vcs">' + cards() + '</div>'},
            {'t': 'html', 'html': form_table()}]},
        {'id': 'pilihan', 'label': '2 · Pilihan ganda', 'blocks': [mcq_vocab()]},
        {'id': 'isian', 'label': '3 · Isian', 'blocks': [fills()]},
        {'id': 'lafal', 'label': '4 · Pelafalan', 'blocks': [{'t': 'html', 'html': fitur_table()}, b1, b2, pron_mcq()]},
    ]}
    data['ro'] = ro_dict()
    shell = ROOT + '/vocab-9/2026-12/vocab-9_kamis_3_12_2026.html'
    sub = 'Fase 1, Kamis 31 Desember 2026. 15 kata tema akhir tahun dan tahun baru di Jepang (sama dengan Listening 50 hari ini) plus 3 kata pendukung, pilihan ganda, isian, dan bagian Pelafalan dengan audio “dengar lalu tirukan”.'
    how = ['Mulai dari tab Kartu: baca kata, bacaan, dan contoh. Furigana (kana di atas kanji) bisa dimatikan; romaji di bawah setiap teks Jepang selalu tampil. Terjemahan menyembunyikan arti Indonesia. Warna kata tetap.',
           'Kerjakan Pilihan ganda dan Isian. Setiap jawaban salah dibahas: kenapa salah, jawaban benar, contoh, dan tip.',
           'Buka tab Pelafalan: putar audio, tirukan keras-keras, lalu centang daftar periksa. Daftar itu penilaian mandiri, bukan penilaian suara otomatis.']
    footer = ('Sumber/acuan: kosakata JLPT N5 (batas kata dan kanji memakai daftar Tanos; bacaan dicek dengan pyopenjtalk dan Tanos; kata tema tahun baru dan もらいます ditandai tambahan di luar daftar Tanos N5). '
              'Tidak ada data yang disalin langsung dari JMdict/Tanos ke halaman. Audio: VOICEVOX:春日部つむぎ (Kasukabe Tsumugi). Kelas dibuat dengan bantuan Claude.')
    shell_data_page(shell, OUT, 'Vocab 49 · Jepang JLPT N5 · Akhir Tahun dan Tahun Baru di Jepang', 'Vocab 49: Jepang JLPT N5 · Akhir Tahun dan Tahun Baru di Jepang', sub, how, footer, data)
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
