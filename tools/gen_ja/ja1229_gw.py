"""Grammar+Writing-45 Jepang JLPT N5 (Selasa 29 Des 2026): kesehatan, ke dokter dan apotek.
Pola utama: ～ に ～ が あります / います, ～ の 上 / 下 / 中 に; pendukung: ～ は どこ に あります か / 何, ～ と ～.
Bacaan: furigana di atas kanji (toggle), romaji SELALU di bawah tiap kata (jalib8). Tambahan: 5 soal Kalimat Vocab."""
import sys, os, re, json
sys.path.insert(0, os.path.dirname(__file__))
import jalib
from jalib import jdump, shell_data_page, HL_CSS, esc_attr  # noqa
from jalib8 import Sent8, JA8_CSS

ROOT = '/home/claude/vocab-1'
OUT = ROOT + '/grammar-writing-45/2026-12/grammar-writing-45_selasa_29_12_2026.html'
SHELL = ROOT + '/grammar-writing-9/2026-12/grammar-writing-9_kamis_3_12_2026.html'

jalib.PLAIN.update({'～': '', 'で': 'de', 'へ': 'e', 'から': 'kara', 'まで': 'made', '＿＿＿': '', 'この': 'kono', 'その': 'sono', 'あの': 'ano', 'どの': 'dono', 'ありません': 'arimasen', 'しか': 'shika'})
FIX = {'病院': 1, '医者': 2, '薬': 3, '風邪': 4, '頭': 5, '体': 6, '歯': 7, '手': 1, '足': 2, '目': 3, '痛い': 4, '痛く': 4, '病気': 5, '元気': 6, '休みます': 7, '休んで': 7, '大丈夫': 1, '熱': 2, 'お腹': 3, '咳': 4,
       '私': 5, '母': 3, '今日': 3, '朝': 2, '昨日': 6, '会社': 6, '風': 4, '重い': 1, '行きます': 7, '飲みます': 6, '飲んで': 6, '歯医者': 2, '座って': 1, '待って': 5, '少し': 3, '早く': 2, '寝て': 5, '休みましょう': 7, '行きましょう': 7, '言います': 1}


def S(dsl): return Sent8(dsl, fix=FIX)


def J(dsl):
    return '<span lang="ja">%s</span>' % S(dsl).glyph()


JPRUN = re.compile(r'[぀-ヿ一-鿿～ー]+')


def _lex():
    return set(jalib.LEX) | set(jalib.KANAONLY) | set(jalib.PLAIN)


def seg(run):
    """Pecah rangkaian karakter Jepang menjadi token leksikon (greedy terpanjang)."""
    L, out, i = _lex(), [], 0
    while i < len(run):
        for j in range(len(run), i, -1):
            if run[i:j] in L: out.append(run[i:j]); i = j; break
        else: raise KeyError('tidak ada di leksikon: %r dalam %r' % (run[i:], run))
    return out


def autojp(h):
    """Bungkus teks Jepang polos (di luar glyph lang=ja) menjadi glyph berbacaan."""
    out, depth, stack = [], 0, []
    for part in re.split(r'(<[^>]+>)', h):
        if part.startswith('<'):
            if part.startswith('</'):
                if stack and stack.pop(): depth -= 1
            elif not part.endswith('/>') and not re.match(r'<(br|img|input)\b', part):
                isja = 'lang="ja"' in part
                stack.append(isja); depth += isja
            out.append(part); continue
        if depth: out.append(part); continue
        out.append(JPRUN.sub(lambda m: J(' '.join(seg(m.group(0)))), part))
    return ''.join(out)


def kw(text):
    def rep(m):
        k, t = m.group(1), m.group(2)
        if JPRUN.search(t): return J(k)
        c = FIX.get(k)
        return '<span class="hw w%d">%s</span>' % (c, t) if c else t
    return re.sub(r'\{([^:{}]+):([^{}]+)\}', rep, text)


def T(text):
    """[[dsl]] -> glyph Jepang (dengan bacaan); {kunci:teks} -> teks Indonesia berwarna kata kuncinya; sisa teks Jepang polos otomatis diberi bacaan."""
    return autojp(kw(re.sub(r'\[\[(.+?)\]\]', lambda m: J(m.group(1)), text)))


def ex(dsl, trans):
    s = S(dsl)
    return 'Contoh: %s = %s' % (J(dsl), s.tr(trans))


def art(head_dsls, mean, exs, note):
    e = ''.join('<div class="exl"><div class="zhq" lang="ja">%s</div><div class="gloss tr" lang="id">%s</div></div>' % (S(d).glyph(), S(d).tr(t)) for d, t in exs)
    heads = ' / '.join(J(d) for d in head_dsls)
    return '<article class="gp"><h4 class="gph">%s</h4><p class="mean" lang="id">%s</p><div class="exs">%s</div><p class="note" lang="id">%s</p></article>' % (heads, T(mean), e, T(note))


# ------------------------------------------------------------------ tab 1: pola
jalib.PLAIN.update({'な': 'na', 'ます': 'masu', 'ない': 'nai', 'を': 'o', 'が': 'ga', 'に': 'ni', 'で': 'de', 'へ': 'e', 'と': 'to', 'の': 'no', 'から': 'kara', 'より': 'yori'})
jalib.LEX.update({
    '部屋': ('へや', 'heya'), '台所': ('だいどころ', 'daidokoro'), '窓': ('まど', 'mado'), '机': ('つくえ', 'tsukue'), '時計': ('とけい', 'tokei'), '庭': ('にわ', 'niwa'), '上': ('うえ', 'ue'), '下': ('した', 'shita'),
    '中': ('なか', 'naka'), '後ろ': ('うしろ', 'ushiro'), '広い': ('ひろい', 'hiroi'), '猫': ('ねこ', 'neko'), '犬': ('いぬ', 'inu'), '電気': ('でんき', 'denki'), '冷蔵庫': ('れいぞうこ', 'reizouko'), '隣': ('となり', 'tonari'),
    '前': ('まえ', 'mae'), '外': ('そと', 'soto'), '家': ('いえ', 'ie'), '私': ('わたし', 'watashi'), '本': ('ほん', 'hon'), '母': ('はは', 'haha'), '公園': ('こうえん', 'kouen'), '何': ('なに', 'nani'), 'お茶': ('おちゃ', 'ocha'),
    '小さい': ('ちいさい', 'chiisai'), '大きい': ('おおきい', 'ookii'), '好き': ('すき', 'suki'), '狭い': ('せまい', 'semai'), '木': ('き', 'ki'), '肉': ('にく', 'niku'), '卵': ('たまご', 'tamago'), '魚': ('さかな', 'sakana'),
    '今日': ('きょう', 'kyou'), '明日': ('あした', 'ashita'), '朝': ('あさ', 'asa'), '見ます': ('みます', 'mimasu'), '買います': ('かいます', 'kaimasu'), '食べます': ('たべます', 'tabemasu'), '行きます': ('いきます', 'ikimasu'),
    '来ます': ('きます', 'kimasu'), '入ります': ('はいります', 'hairimasu'), '走ります': ('はしります', 'hashirimasu'), '寝ます': ('ねます', 'nemasu'), '作ります': ('つくります', 'tsukurimasu'), '料理': ('りょうり', 'ryouri'),
    '毎日': ('まいにち', 'mainichi'), '友だち': ('ともだち', 'tomodachi'), '海': ('うみ', 'umi'), '人': ('ひと', 'hito'), '男': ('おとこ', 'otoko'), '女': ('おんな', 'onna'), '駅': ('えき', 'eki'), '店': ('みせ', 'mise'),
    '高い': ('たかい', 'takai'), '安い': ('やすい', 'yasui'), '近い': ('ちかい', 'chikai'), '遠い': ('とおい', 'tooi'), '新しい': ('あたらしい', 'atarashii'), '古い': ('ふるい', 'furui'), '空': ('そら', 'sora'), '雨': ('あめ', 'ame'),
    '降ります': ('ふります', 'furimasu'), '音楽': ('おんがく', 'ongaku'), '聞きます': ('ききます', 'kikimasu'), '休みます': ('やすみます', 'yasumimasu'), '一': ('いち', 'ichi'), '二': ('に', 'ni'), '三': ('さん', 'san'),
    # --- kesehatan (Selasa 29 Des 2026)
    '病院': ('びょういん', 'byouin'), '医者': ('いしゃ', 'isha'), '薬': ('くすり', 'kusuri'), '風邪': ('かぜ', 'kaze'), '頭': ('あたま', 'atama'), '体': ('からだ', 'karada'), '歯': ('は', 'ha'), '歯医者': ('はいしゃ', 'haisha'),
    '手': ('て', 'te'), '足': ('あし', 'ashi'), '目': ('め', 'me'), '痛い': ('いたい', 'itai'), '痛く': ('いたく', 'itaku'), '病気': ('びょうき', 'byouki'), '元気': ('げんき', 'genki'), '大丈夫': ('だいじょうぶ', 'daijoubu'),
    '熱': ('ねつ', 'netsu'), 'お腹': ('おなか', 'onaka'), '咳': ('せき', 'seki'), '休んで': ('やすんで', 'yasunde'), '飲みます': ('のみます', 'nomimasu'), '飲みません': ('のみません', 'nomimasen'), '飲んで': ('のんで', 'nonde'),
    '寝て': ('ねて', 'nete'), '座って': ('すわって', 'suwatte'), '待って': ('まって', 'matte'), '来て': ('きて', 'kite'), '行きました': ('いきました', 'ikimashita'), '行きましょう': ('いきましょう', 'ikimashou'), '行こう': ('いこう', 'ikou'), '休': ('やす', 'yasu'), '飲みて': ('のみて', 'nomite'), '飲って': ('のって', 'notte'), '飲いて': ('のいて', 'noite'), '座んで': ('すわんで', 'suwande'), '座て': ('すわて', 'suwate'), '座いて': ('すわいて', 'suwaite'), '飲む': ('のむ', 'nomu'), '飲ません': ('のません', 'nomasen'), '飲みない': ('のみない', 'nominai'), '飲まない': ('のまない', 'nomanai'), '休む': ('やすむ', 'yasumu'), '今朝': ('けさ', 'kesa'), '言います': ('いいます', 'iimasu'),
    '休みましょう': ('やすみましょう', 'yasumimashou'), '会社': ('かいしゃ', 'kaisha'), '昨日': ('きのう', 'kinou'), '夜': ('よる', 'yoru'), '水': ('みず', 'mizu'), '重い': ('おもい', 'omoi'), '白い': ('しろい', 'shiroi'),
    '冷たい': ('つめたい', 'tsumetai'), '出ます': ('でます', 'demasu'), '早く': ('はやく', 'hayaku'), '少し': ('すこし', 'sukoshi'), '三日': ('みっか', 'mikka'), '食べません': ('たべません', 'tabemasen'), '休みません': ('やすみません', 'yasumimasen'),
    '一緒': ('いっしょ', 'issho'), '先生': ('せんせい', 'sensei'), '帰ります': ('かえります', 'kaerimasu'), '電話': ('でんわ', 'denwa'), '呼びます': ('よびます', 'yobimasu'), '待ちます': ('まちます', 'machimasu'), '座ります': ('すわります', 'suwarimasu'),
    '行って': ('いって', 'itte'), '見て': ('みて', 'mite'), '持って': ('もって', 'motte'), '買って': ('かって', 'katte'), '風': ('かぜ', 'kaze'), '食べて': ('たべて', 'tabete'), '今': ('いま', 'ima'), '夕方': ('ゆうがた', 'yuugata'),
    '病院の前': ('びょういんのまえ', 'byouin no mae'), '土曜日': ('どようび', 'doyoubi'), '日曜日': ('にちようび', 'nichiyoubi'), '大': ('だい', 'dai'), '時': ('じ', 'ji'), '半': ('はん', 'han'),
})
jalib.KANAONLY.update({'おいしい': 'oishii', 'あと': 'ato', 'もっと': 'motto', 'どう': 'dou', 'どうして': 'doushite', 'します': 'shimasu', 'ぼく': 'boku', 'みんな': 'minna', 'いっしょ': 'issho', 'だ': 'da', 'する': 'suru',
                       'あります': 'arimasu', 'います': 'imasu', 'いません': 'imasen', 'ある': 'aru', 'いる': 'iru', 'ない': 'nai', 'どこ': 'doko', 'ここ': 'koko', 'そこ': 'soko', 'あそこ': 'asoko', 'いす': 'isu', 'ベッド': 'beddo',
                       'テレビ': 'terebi', 'たくさん': 'takusan', 'カレー': 'karee', 'とても': 'totemo', 'でも': 'demo', 'じゃ': 'ja', 'ちょっと': 'chotto', 'いくら': 'ikura', 'ください': 'kudasai', 'はい': 'hai', 'いいえ': 'iie',
                       'コンビニ': 'konbini', 'ホテル': 'hoteru', 'ごはん': 'gohan', 'ありがとう': 'arigatou', 'うち': 'uchi', 'ひとつ': 'hitotsu', 'ふたつ': 'futatsu', 'みっつ': 'mittsu', 'まず': 'mazu', 'いえ': 'ie', 'うえ': 'ue', 'した': 'shita',
                       'なか': 'naka', 'まえ': 'mae', 'うしろ': 'ushiro', 'となり': 'tonari', 'そと': 'soto', 'ひろい': 'hiroi', 'せまい': 'semai', 'まど': 'mado', 'ねこ': 'neko', 'いぬ': 'inu', 'へや': 'heya', 'だいどころ': 'daidokoro',
                       'にわ': 'niwa', 'つくえ': 'tsukue', 'とけい': 'tokei', 'でんき': 'denki', 'れいぞうこ': 'reizouko', 'ないです': 'naidesu', 'い': 'i', 'ー': '-', 'ませ': 'mase', 'ん': 'n', 'だれ': 'dare', 'この': 'kono', 'その': 'sono',
                       'あの': 'ano', 'ね': 'ne', 'よ': 'yo', 'か': 'ka', 'きょう': 'kyou', 'あした': 'ashita', 'やすみます': 'yasumimasu', 'やさしい': 'yasashii', 'おだいじに': 'odaiji ni', 'おねがいします': 'onegaishimasu', 'ましょう': 'mashou', 'なります': 'narimasu', 'ません': 'masen', 'だけ': 'dake', 'まで': 'made', 'より': 'yori', 'っ': 'tsu kecil', 'て': 'te', 'んで': 'nde', 'って': 'tte', 'いて': 'ite', 'む': 'mu', 'ぶ': 'bu', 'ぬ': 'nu', 'つ': 'tsu', 'る': 'ru', 'う': 'u', 'り': 'ri', 'く': 'ku', 'ま': 'ma', 'せ': 'se',
                       'ても': 'temo', 'ばかり': 'bakari', 'こわい': 'kowai', 'いたい': 'itai', 'しました': 'shimashita', 'です': 'desu', 'ませんでした': 'masendeshita', 'ました': 'mashita', 'ませんか': 'masenka', 'ほしい': 'hoshii'})


def kata_hari_ini():
    rows = [
        ('病院', 'rumah sakit; klinik', ''), ('医者', 'dokter', ''), ('薬', 'obat', ''), ('風邪', 'flu', ''), ('頭', 'kepala', ''), ('体', 'badan', ''), ('歯', 'gigi', ''), ('手', 'tangan', ''),
        ('足', 'kaki', ''), ('目', 'mata', ''), ('痛い', 'sakit; nyeri', ''), ('病気', 'penyakit', ''), ('元気', 'sehat', ''), ('休みます', 'istirahat; tidak masuk', ''), ('大丈夫', 'baik-baik saja', ''),
        ('熱', 'demam', 'tambahan'), ('お腹', 'perut', 'tambahan'), ('咳', 'batuk', 'tambahan'),
        ('飲みます', 'minum', 'pernah diajarkan'), ('あります', 'ada (benda)', 'pernah diajarkan'), ('会社', 'kantor', 'pernah dipakai'), ('どこ', 'di mana', 'pernah diajarkan'),
        ('～ て ください', 'tolong ~', 'pola baru'), ('～ から', 'karena ~', 'pola baru'), ('～ ましょう', 'ayo ~', 'pola baru'),
    ]
    out = []
    for jp, ar, tag in rows:
        if jp.startswith('～'): glyph = J(jp)
        else: glyph = S(jp).glyph()
        out.append('<div class="exl"><div class="zhq" lang="ja">%s</div><div class="gloss" lang="id">%s%s</div></div>' % (
            glyph, T('{%s:%s}' % (jp, ar)) if jp in FIX else ar, (' <span class="ir">(%s)</span>' % tag) if tag else ''))
    return '<div class="exs" style="display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:8px">%s</div>' % ''.join(out)


def pola():
    a1 = art(['頭 が 痛い です', 'どこ が 痛い です か'],
             'Pola utama 1: menyatakan bagian tubuh yang sakit. Bagian tubuh + が + 痛い + です. Menanyakannya: どこ が 痛い です か (bagian mana yang sakit?). Pertanyaan umum dokter: どう しました か (ada keluhan apa?). Negatif kata sifat い: 痛く ありません (tidak sakit). Bagian tubuh ditandai が (bukan を).',
             [('頭 が 痛い です 。', '{頭:Kepalaku} {痛い:sakit}.'), ('歯 が 痛い です 。', '{歯:Gigiku} {痛い:sakit}.'), ('お腹 が 痛い です 。', '{お腹:Perutku} {痛い:sakit}.'),
              ('足 は 痛く ありません 。', '{足:Kakiku} tidak {痛く:sakit}.'), ('どこ が 痛い です か 。', 'Bagian mana yang sakit?')],
             'Formal: [[足 が 痛い です 。]] Sehari-hari: [[足 、 痛い 。]] Salah umum: [[頭 を 痛い です]] (bagian tubuh yang sakit memakai が, bukan を) dan [[頭 は 痛い ありません]] (negatif い-adjektiva: 痛く ありません).')
    a2 = art(['薬 を 飲んで ください', '家 で 休んで ください'],
             'Pola utama 2: meminta atau menyuruh dengan sopan. Kata kerja bentuk te + ください. Bentuk te: 飲みます → 飲んで, 休みます → 休んで, 座ります → 座って, 待ちます → 待って, 寝ます → 寝て, 来ます → 来て. Kata kerja berakhiran む/ぶ/ぬ menjadi んで; berakhiran つ/る/う menjadi って; kelompok 2 (寝ます) cukup ます → て.',
             [('薬 を 飲んで ください 。', 'Tolong minum {薬:obat}.'), ('家 で 休んで ください 。', 'Tolong {休んで:istirahat} di {家:rumah}.'), ('ここ に 座って ください 。', 'Silakan {座って:duduk} di sini.'),
              ('少し 待って ください 。', 'Mohon {待って:tunggu} {少し:sebentar}.'), ('早く 寝て ください 。', 'Tolong {寝て:tidur} {早く:lebih awal}.')],
             'Formal: [[薬 を 飲んで ください 。]] Sehari-hari: [[薬 、 飲んで ね 。]] Salah umum: [[薬 を 飲みて ください]] (bentuk te: 飲んで, bukan 飲みて) dan [[ここ を 座って ください]] (tempat duduk ditandai に, bukan を).')
    a3 = art(['熱 が あります から 、 休みます'],
             'Pola pendukung 1: menyatakan sebab. Kalimat sebab + から + 、 + akibat. Sebab ditutup bentuk sopan (です / ます) lalu から. Urutannya sebab dahulu, akibat kemudian: 熱 が あります から 、 休みます (karena demam, aku istirahat).',
             [('熱 が あります から 、 休みます 。', 'Karena ada {熱:demam}, aku {休みます:tidak masuk}.'), ('歯 が 痛い です から 、 歯医者 へ 行きます 。', 'Karena {歯:gigiku} {痛い:sakit}, aku pergi ke {歯医者:dokter gigi}.'),
              ('風邪 です から 、 薬 を 飲みます 。', 'Karena {風邪:flu}, aku minum {薬:obat}.')],
             'Formal: [[頭 が 痛い です から 、 休みます 。]] Sehari-hari: [[頭 が 痛い から 、 休む 。]] Salah umum: [[休みます から 、 熱 が あります]] (urutan terbalik: sebab dulu, lalu akibat) dan [[熱 が あります 、 から 休みます]] (から menempel pada sebab, sebelum koma).')
    a4 = art(['病院 へ 行きましょう', '元気 に なります'],
             'Pola pendukung 2: mengajak dan perubahan. Kata kerja ます → ましょう = “ayo ~”: 行きましょう, 休みましょう. Kata sifat な atau benda + に なります = menjadi ~: 元気 に なります (menjadi sehat).',
             [('病院 へ 行きましょう 。', 'Ayo pergi ke {病院:rumah sakit}.'), ('ここ で 休みましょう 。', 'Ayo {休みましょう:istirahat} di sini.'), ('薬 を 飲んで 、 元気 に なります 。', 'Aku minum {薬:obat}, lalu menjadi {元気:sehat}.')],
             'Formal: [[一緒 に 行きましょう 。]] Sehari-hari: [[一緒 に 行こう 。]] Salah umum: [[病院 に 行きましょう ます]] (ましょう sudah menggantikan ます) dan [[元気 が なります]] (berubah menjadi memakai に, bukan が).')
    intro = ('<h3 lang="id">Pola utama: ' + J('頭 が 痛い です') + ' dan ' + J('薬 を 飲んで ください') + ' (kesehatan)</h3>'
             '<p class="instr" lang="id">Tema sama dengan Listening 46 dan Vocab 45 hari ini: ke dokter dan apotek. Butir dasar N5: bagian tubuh + が 痛い, bentuk te + ください, alasan dengan から, mengajak dengan ましょう, dan どう しました か.</p>')
    kata = ('<h3 lang="id">Kata hari ini</h3><p class="instr" lang="id">Semua kata di bawah sama dengan Vocab 45 (bertanda tambahan: di luar 15 kata inti). Bagian terakhir adalah kata yang sudah diajarkan dan pola baru yang dipakai di kelas ini.</p>' + kata_hari_ini())
    return intro + '<div class="exs" style="gap:12px">' + a1 + a2 + a3 + a4 + '</div>' + kata


# ------------------------------------------------------------------ tab 2: latihan
def mcq_g():
    qs = []
    def add(q, opts, ans, why, tip):
        assert len(opts) == 4 and len(why) == 4
        k = len(qs) % 4  # putar urutan opsi supaya jawaban benar tidak selalu A
        opts = opts[k:] + opts[:k]; why = why[k:] + why[:k]; ans = (ans - k) % 4
        qs.append(dict(q=T(q), opts=[J(o) for o in opts], ans=ans, why=[T(w) for w in why], tip=T(tip)))

    add('Dokter ingin menanyakan bagian mana yang sakit. Kalimat yang tepat adalah …',
        ['どこ が 痛い です か 。', 'どこ を 痛い です か 。', 'どこ に 痛い です か 。', '何 が 痛い です か 。'], 0,
        ['Benar. Bagian yang sakit ditandai {が:が} dan ditanyakan dengan {どこ:どこ}. ' + ex('どこ が 痛い です か 。', 'Bagian mana yang sakit?'),
         'を menandai benda yang dikenai kata kerja; 痛い adalah kata sifat, jadi bagian tubuh ditandai が. ' + ex('頭 が 痛い です 。', '{頭:Kepalaku} {痛い:sakit}.'),
         'に menandai tempat atau tujuan; bagian tubuh yang sakit bukan tempat. ' + ex('歯 が 痛い です 。', '{歯:Gigiku} {痛い:sakit}.'),
         '何 berarti “apa”; untuk bagian tubuh yang sakit dipakai どこ (di mana/bagian mana). ' + ex('お腹 が 痛い です 。', '{お腹:Perutku} {痛い:sakit}.')],
        'どこ が 痛い です か = bagian mana yang sakit?')
    add('Partikel yang tepat: ' + J('頭 ＿＿＿ 痛い です 。') + ' (kepalaku sakit)',
        ['が', 'を', 'に', 'で'], 0,
        ['Benar. Bagian tubuh yang sakit ditandai {が:が}. ' + ex('頭 が 痛い です 。', '{頭:Kepalaku} {痛い:sakit}.'),
         'を dipakai dengan kata kerja tindakan seperti 飲みます, bukan kata sifat 痛い. ' + ex('薬 を 飲みます 。', 'Aku minum {薬:obat}.'),
         'に menandai tempat atau tujuan. ' + ex('病院 へ 行きます 。', 'Aku pergi ke {病院:rumah sakit}.'),
         'で menandai tempat kegiatan. ' + ex('家 で 休みます 。', 'Aku istirahat di {家:rumah}.')],
        'Bagian tubuh + が + 痛い.')
    add('Bentuk te dari ' + J('飲みます') + ' dalam ' + J('薬 を ＿＿＿ ください 。') + ' adalah …',
        ['飲んで', '飲みて', '飲って', '飲いて'], 0,
        ['Benar. Kata kerja berakhiran む/ぶ/ぬ menjadi {飲んで:んで}: 飲みます → 飲んで. ' + ex('薬 を 飲んで ください 。', 'Tolong minum {薬:obat}.'),
         '“飲みて” tidak ada; む harus berubah menjadi ん. ' + ex('家 で 休んで ください 。', 'Tolong {休んで:istirahat} di {家:rumah}.'),
         'って dipakai untuk kata kerja berakhiran つ/る/う, bukan む. ' + ex('少し 待って ください 。', 'Mohon {待って:tunggu} {少し:sebentar}.'),
         'いて dipakai untuk akhiran く; む tidak memakainya. ' + ex('ここ に 座って ください 。', 'Silakan {座って:duduk} di sini.')],
        'む/ぶ/ぬ → んで; つ/る/う → って.')
    add('Bentuk te dari ' + J('座ります') + ' dalam ' + J('ここ に ＿＿＿ ください 。') + ' adalah …',
        ['座って', '座んで', '座て', '座いて'], 0,
        ['Benar. 座ります berakhiran り (dari る/り), maka berubah menjadi {座って:って}. ' + ex('ここ に 座って ください 。', 'Silakan {座って:duduk} di sini.'),
         'んで dipakai untuk む/ぶ/ぬ, bukan り. ' + ex('薬 を 飲んで ください 。', 'Tolong minum {薬:obat}.'),
         '“座て” menghilangkan っ yang wajib ada. ' + ex('少し 待って ください 。', 'Mohon {待って:tunggu} {少し:sebentar}.'),
         'いて dipakai untuk akhiran く. ' + ex('早く 寝て ください 。', 'Tolong {寝て:tidur} {早く:lebih awal}.')],
        '座ります → 座って; 待ちます → 待って.')
    add('Partikel yang tepat: ' + J('熱 が あります ＿＿＿ 、 休みます 。') + ' (karena demam)',
        ['から', 'まで', 'より', 'だけ'], 0,
        ['Benar. Sebab + {から:から} = karena. ' + ex('熱 が あります から 、 休みます 。', 'Karena ada {熱:demam}, aku {休みます:tidak masuk}.'),
         'まで berarti “sampai”, bukan sebab. ' + ex('夜 まで 休みます 。', 'Aku istirahat sampai malam.'),
         'より berarti “daripada” (perbandingan). ' + ex('今日 は 昨日 より 元気 です 。', '{今日:Hari ini} lebih {元気:sehat} daripada kemarin.'),
         'だけ berarti “hanya”. ' + ex('咳 だけ です 。', 'Hanya {咳:batuk}.')],
        'Sebab + から + 、 + akibat.')
    add('Karena gigiku sakit, aku pergi ke dokter gigi. Kalimat yang tepat adalah …',
        ['歯 が 痛い です から 、 歯医者 へ 行きます 。', '歯医者 へ 行きます から 、 歯 が 痛い です 。', '歯 を 痛い です から 、 歯医者 へ 行きます 。', '歯 が 痛い です 、 から 歯医者 へ 行きます 。'], 0,
        ['Benar. Sebab ({歯 が 痛い です}) + {から:から} + 、 + akibat. ' + ex('歯 が 痛い です から 、 歯医者 へ 行きます 。', 'Karena {歯:gigiku} {痛い:sakit}, aku pergi ke {歯医者:dokter gigi}.'),
         'Urutannya terbalik: kalimat ini berarti “karena aku pergi ke dokter gigi, gigiku sakit”. ' + ex('熱 が あります から 、 休みます 。', 'Karena ada {熱:demam}, aku {休みます:tidak masuk}.'),
         'Bagian tubuh yang sakit memakai が, bukan を. ' + ex('頭 が 痛い です 。', '{頭:Kepalaku} {痛い:sakit}.'),
         'から harus menempel pada kalimat sebab, sebelum koma. ' + ex('風邪 です から 、 薬 を 飲みます 。', 'Karena {風邪:flu}, aku minum {薬:obat}.')],
        'から menempel pada kalimat sebab.')
    add('Ajakan “Ayo istirahat di sini” dalam bahasa Jepang adalah …',
        ['ここ で 休みましょう 。', 'ここ を 休みましょう 。', 'ここ で 休みます よ 。', 'ここ で 休んで ください 。'], 0,
        ['Benar. Kata kerja + {ましょう:ましょう} = ajakan; tempat kegiatan ditandai で. ' + ex('ここ で 休みましょう 。', 'Ayo {休みましょう:istirahat} di sini.'),
         'Tempat kegiatan ditandai で, bukan を. ' + ex('家 で 休みます 。', 'Aku istirahat di {家:rumah}.'),
         'Itu pernyataan (“aku istirahat di sini”), bukan ajakan. ' + ex('今日 は 休みます 。', '{今日:Hari ini} aku {休みます:tidak masuk}.'),
         'Itu permintaan (“tolong istirahat di sini”), bukan ajakan bersama. ' + ex('家 で 休んで ください 。', 'Tolong {休んで:istirahat} di {家:rumah}.')],
        'ましょう = ayo ~ (ajakan).')
    add('Kepalaku tidak sakit. Kalimat yang tepat adalah …',
        ['頭 は 痛く ありません 。', '頭 は 痛い ありません 。', '頭 は 痛い じゃ ありません 。', '頭 は 痛い ません 。'], 0,
        ['Benar. Negatif kata sifat い: い → {痛く:く} + ありません. ' + ex('頭 は 痛く ありません 。', '{頭:Kepalaku} tidak {痛く:sakit}.'),
         'い harus berubah menjadi く sebelum ありません. ' + ex('足 は 痛く ありません 。', '{足:Kakiku} tidak {痛く:sakit}.'),
         'じゃ ありません dipakai untuk kata benda dan kata sifat な, bukan kata sifat い. ' + ex('私 は 元気 じゃ ありません 。', '{私:Aku} tidak {元気:sehat}.'),
         'ません hanya dipakai untuk kata kerja ます. ' + ex('薬 を 飲みません 。', 'Aku tidak minum {薬:obat}.')],
        '痛い → 痛く ありません.')
    add('Temanmu bertanya ' + J('大丈夫 です か 。') + ' Kepalamu masih sakit. Jawaban yang tepat adalah …',
        ['いいえ 、 頭 が 痛い です 。', 'はい 、 元気 です 。', 'はい 、 頭 が 痛い です 。', 'いいえ 、 元気 です 。'], 0,
        ['Benar. Kamu masih sakit, jadi menjawab {いいえ:いいえ} (belum baik-baik saja), lalu menyebut keluhannya. ' + ex('いいえ 、 頭 が 痛い です 。', 'Belum, {頭:kepalaku} {痛い:sakit}.'),
         'はい 、 元気 です berarti “ya, aku sehat”; itu bertentangan dengan keadaanmu. ' + ex('はい 、 大丈夫 です 。', 'Ya, {大丈夫:tidak apa-apa}.'),
         'はい di sini berarti “ya, baik-baik saja”, sehingga bertentangan dengan 頭が 痛いです. ' + ex('いいえ 、 痛く ありません 。', 'Tidak, tidak {痛く:sakit}.'),
         'いいえ 、 元気 です saling bertentangan: “tidak” lalu “aku sehat”. ' + ex('はい 、 元気 です 。', 'Ya, {元気:sehat}.')],
        'Pertanyaan 大丈夫ですか dijawab はい (baik) atau いいえ (belum baik) + alasan.')
    add('Aku tidak minum obat. Kalimat yang tepat adalah …',
        ['薬 を 飲みません 。', '薬 を 飲む ません 。', '薬 を 飲ません 。', '薬 を 飲みない 。'], 0,
        ['Benar. Negatif sopan: {飲みます:ます} → {飲みません:ません}. ' + ex('薬 を 飲みません 。', 'Aku tidak minum {薬:obat}.'),
         'Bentuk kamus tidak ditambah ません; pakai bentuk ます → ません. ' + ex('ごはん を 食べません 。', 'Aku tidak makan nasi.'),
         'Bentuk ます harus utuh: 飲みます → 飲みません. ' + ex('今日 は 休みません 。', '{今日:Hari ini} aku tidak {休みません:libur}.'),
         'ない dipakai pada bentuk biasa (飲まない), bukan pada stem ます. ' + ex('薬 を 飲みます 。', 'Aku minum {薬:obat}.')],
        'ます → ません.')
    return dict(t='mcq', title=T('Pilihan ganda: が 痛い, て ください, から, ましょう'), instr='Pilih satu jawaban. Pembahasan semua opsi muncul setelah menjawab.', qs=qs)


def fill_g():
    qs = []
    def add(q, ans, show, e, tip, hint='hiragana atau romaji'):
        qs.append(dict(q=T(q), ans=ans, show=T(show), e=T(e), hint=hint, tip=T(tip)))
    add(J('頭 ＿＿＿ 痛い です 。') + ' (partikel bagian tubuh yang sakit)', ['ga', 'が'], '[[が]] (ga)', 'Bagian tubuh yang sakit ditandai が. ' + ex('頭 が 痛い です 。', '{頭:Kepalaku} {痛い:sakit}.'), 'Bagian tubuh + が + 痛い.')
    add(J('薬 を ＿＿＿ ください 。') + ' (minum; bentuk te)', ['nonde', 'のんで', '飲んで'], '[[飲んで]] (nonde)', 'Bentuk te dari 飲みます adalah {飲んで:飲んで}. ' + ex('薬 を 飲んで ください 。', 'Tolong minum {薬:obat}.'), 'む → んで.', 'hiragana, romaji, atau kanji')
    add(J('ここ に ＿＿＿ ください 。') + ' (duduk; bentuk te)', ['suwatte', 'すわって', '座って'], '[[座って]] (suwatte)', 'Bentuk te dari 座ります adalah {座って:座って}. ' + ex('ここ に 座って ください 。', 'Silakan {座って:duduk} di sini.'), 'り → って.', 'hiragana, romaji, atau kanji')
    add(J('熱 が あります ＿＿＿ 、 休みます 。') + ' (karena)', ['kara', 'から'], '[[から]] (kara)', 'Sebab diikuti {から:から}. ' + ex('熱 が あります から 、 休みます 。', 'Karena ada {熱:demam}, aku {休みます:tidak masuk}.'), 'Sebab + から + akibat.')
    add(J('病院 へ ＿＿＿ 。') + ' (ayo pergi; ajakan)', ['ikimashou', 'いきましょう', '行きましょう'], '[[行きましょう]] (ikimashou)', 'Ajakan: {行きましょう:行きましょう}. ' + ex('病院 へ 行きましょう 。', 'Ayo pergi ke {病院:rumah sakit}.'), 'ます → ましょう.', 'hiragana, romaji, atau kanji')
    add(J('足 は ＿＿＿ ありません 。') + ' (tidak sakit; kata sifat い)', ['itaku', 'いたく', '痛く'], '[[痛く]] (itaku)', 'Negatif い-adjektiva: い → く. ' + ex('足 は 痛く ありません 。', '{足:Kakiku} tidak {痛く:sakit}.'), '痛い → 痛く ありません.', 'hiragana, romaji, atau kanji')
    return dict(t='fill', title='Isian', instr='Ketik jawaban lalu tekan Periksa. Hiragana, kanji, atau romaji diterima.', qs=qs)


# ------------------------------------------------------------------ tab 3: writing
def writing():
    model_dsl = ['今日 は 頭 が 痛い です 。', '熱 も あります から 、 会社 を 休みます 。', '病院 へ 行きます 。', '医者 は 「 風邪 です 。 薬 を 飲んで ください 。 」 と 言います 。', '家 で 休んで 、 元気 に なります 。']
    tr = ['Hari ini kepalaku sakit.', 'Karena aku juga demam, aku tidak masuk kantor.', 'Aku pergi ke rumah sakit.', 'Dokter berkata: “Flu. Tolong minum obat.”', 'Aku istirahat di rumah dan menjadi sehat.']
    model = '<br>'.join('<span lang="ja">%s</span><br><span class="ir" lang="id">%s</span>' % (S(d).glyph(), t) for d, t in zip(model_dsl, tr))
    prompt = ('Kamu sakit dan menceritakannya kepada temanmu. Tulis 3 sampai 6 kalimat sederhana: (1) sebut bagian tubuh yang sakit dengan ' + J('～ が 痛い です') + ', (2) sebut sebab dan akibatnya dengan ' + J('～ から 、 ～') + ' (mis. ' + J('熱 が あります から 、 休みます') + '), '
              '(3) tulis satu saran atau permintaan dengan ' + J('～ て ください') + ' (mis. ' + J('薬 を 飲んで ください') + '), dan (4) bila mau, sebut ' + J('病院') + ' atau ' + J('医者') + ' dan ajak temanmu dengan ' + J('～ ましょう') + '. Boleh hiragana saja; kanji seperti 頭, 薬, 休 boleh dipakai bila kamu sudah bisa.')
    copy = ('Tingkat: JLPT N5 (Jepang, Fase 1)\nKelas: Grammar+Writing 45, Selasa 29 Desember 2026\nSoal: Kamu sakit dan menceritakannya kepada temanmu. Tulis 3 sampai 6 kalimat sederhana: (1) sebut bagian tubuh yang sakit dengan ～が 痛いです, (2) sebut sebab dan akibatnya dengan ～から、～ (mis. 熱が ありますから、休みます), '
            '(3) tulis satu saran atau permintaan dengan ～て ください (mis. 薬を 飲んで ください), (4) bila mau, sebut 病院 atau 医者 dan ajak temanmu dengan ～ましょう.\n\nJawaban saya:\n{{ANSWER}}\n\n'
            'Tolong koreksi jawaban saya: tunjukkan setiap kesalahan beserta alasannya, tuliskan versi perbaikannya (kana plus romaji), beri skor per kriteria (isi, pola, kosakata, tulisan dan tanda baca), dan beri 3 catatan prioritas untuk latihan berikutnya.')
    return dict(t='writing', title='Writing: ketika badan tidak enak', level='JLPT N5: 3 sampai 6 kalimat sederhana', prompt=autojp(prompt), placeholder='Tulis jawabanmu di sini (hiragana atau kanji).',
                checks=[dict(label='3 sampai 6 kalimat', kind='sent', min=3, max=6),
                        dict(label='Ada ' + J('～ が 痛い です'), kind='re', re='痛|いたい|itai'),
                        dict(label='Ada sebab dengan ' + J('～ から'), kind='re', re='から|kara'),
                        dict(label='Ada ' + J('～ て ください') + ' (bentuk te)', kind='re', re='んで|って|[てで]\\s*ください|nonde|yasunde|matte|suwatte|nete|kudasai|ください'),
                        dict(label='Ada ' + J('です') + ' atau ' + J('ます'), kind='re', re='です|ます|desu|masu'),
                        dict(label='Diakhiri tanda baca 。 ！ ？', kind='end')],
                model=model,
                rubric=[autojp(r) for r in ['Isi (2 poin): menyebut bagian tubuh yang sakit, sebab dan akibat, serta satu saran atau permintaan.',
                        'Pola (2 poin): ～ が 痛い です; ～ から 、 ～; ～ て ください; ～ ましょう (bukan 頭 を 痛い です).',
                        'Kosakata (1 poin): memakai kata dari kelas hari ini (病院, 医者, 薬, 風邪, 頭, 体, 歯, 手, 足, 目, 痛い, 病気, 元気, 休みます, 大丈夫).',
                        'Tulisan dan tanda baca (1 poin): hiragana/kanji tepat, setiap kalimat diakhiri 。 atau ？.']],
                copy=copy)


# ------------------------------------------------------------------ tab 4: kalimat vocab (5 soal)
KAL = [
 dict(sf='薬', ar='obat', cls='kata benda', ctx='Ceritakan bahwa kamu minum obat pagi ini.', re='薬|くすり|kusuri', minc=7,
      model='今朝 、 薬 を 飲みます 。', tr='Pagi ini aku minum {薬:obat}.', note='Obat “diminum”: 薬 を 飲みます. Waktu (今朝) ditaruh di depan.', err='薬 を 食べます (obat memakai 飲みます, bukan 食べます).'),
 dict(sf='頭', ar='kepala', cls='kata benda', ctx='Ceritakan bahwa kepalamu sakit hari ini.', re='頭|あたま|atama', minc=7,
      model='今日 は 頭 が 痛い です 。', tr='{今日:Hari ini} {頭:kepalaku} {痛い:sakit}.', note='Bagian tubuh + が + 痛い です.', err='頭 を 痛い です (bagian tubuh yang sakit memakai が, bukan を).'),
 dict(sf='病院', ar='rumah sakit; klinik', cls='kata benda', ctx='Ajak temanmu pergi ke rumah sakit.', re='病院|びょういん|byouin', minc=7,
      model='病院 へ 行きましょう 。', tr='Ayo pergi ke {病院:rumah sakit}.', note='Tujuan ditandai へ (atau に): 病院 へ 行きます. Ajakan: ～ ましょう.', err='病院 を 行きましょう (tujuan gerak ditandai へ, bukan を).'),
 dict(sf='休みます', ar='istirahat; tidak masuk', cls='kata kerja ます', ctx='Ceritakan bahwa karena demam kamu tidak masuk kantor hari ini.', re='休みます|やすみます|yasumimasu|休み|やすみ', minc=10,
      model='熱 が あります から 、 会社 を 休みます 。', tr='Karena ada {熱:demam}, aku {休みます:tidak masuk} {会社:kantor}.', note='会社 を 休みます = tidak masuk kantor; sebab + から + akibat.', err='会社 に 休みます (yang dilewatkan ditandai を, bukan に).'),
 dict(sf='大丈夫', ar='baik-baik saja', cls='kata sifat な', ctx='Tanyakan kepada temanmu apakah ia baik-baik saja.', re='大丈夫|だいじょうぶ|daijoubu', minc=6,
      model='大丈夫 です か 。', tr='Apakah {大丈夫:baik-baik saja}?', note='Pertanyaan sopan: 大丈夫 です か. Jawaban: はい、大丈夫 です.', err='大丈夫 が です か (大丈夫 adalah kata sifat な, bentuknya 大丈夫 です か tanpa が).'),
]
for k in KAL:
    k['sent'] = k['model']


def kalimat():
    items = []
    plain = ''
    for i, k in enumerate(KAL, 1):
        v = S(k['sf'])
        col = next((t['col'] for t in v.toks if t['col']), 1)
        wh = v.glyph() + ' <span lang="id">· %s <span class="ir">(%s)</span></span>' % (k['ar'], autojp(k['cls']))
        ms = S(k['model'])
        try:
            trh = ms.tr(k['tr'])
        except KeyError:
            trh = re.sub(r'\{([^:{}]+):([^{}]+)\}', r'\2', k['tr'])
        items.append(dict(sf=k['sf'], lab=v.glyph(), wh=wh, ctx=k['ctx'], re=k['re'], minc=k['minc'],
                          model='<span lang="ja">%s</span><br><span class="ir" lang="id">%s</span>' % (ms.glyph(), trh),
                          note=autojp(k['note']), err=autojp(k['err']), plain='%s (%s, %s)' % (k['sf'], k['ar'], k['cls'])))
    allowed = '日一国人年大十二本中長出三時行見月後前生五間上東四今金九入学高円子外八六下来気小七山話女北午百書先名川千水半男西電校語土木聞食車何南万毎白天母火右読友左休父雨' + '駅切符道近遠隣角交番乗降曲郵便局銀歩私分雪風春夏秋冬暑寒涼暖晴傘降曇帽季節昨' + '買店物財布円安高欲全部新服靴色袋家' + '明好海使着洗濯早帰朝夕' + '部屋台所窓机計庭広猫犬冷蔵庫電気公園料理音楽古肉卵魚' + '病院医者薬邪頭体歯手足目痛元丈夫熱腹咳重会社飲'
    head = ('Tingkat: JLPT N5 (Jepang, Fase 1)\nKelas: Grammar+Writing 45, Selasa 29 Desember 2026 (tema Kesehatan: ke Dokter dan Apotek)\n'
            'Latihan: buat SATU kalimat sederhana (N5) dalam bahasa Jepang untuk tiap kata vocab hari ini (boleh memakai pola grammar hari ini).\n')
    tail = ('\nTolong koreksi tiap kalimat saya: tunjukkan kesalahan beserta alasannya, tuliskan versi perbaikannya (kana plus romaji), beri skor per kriteria (kata target dipakai dengan tepat, pola dan urutan kata, kosakata N5, tulisan dan tanda baca), '
            'lalu beri 3 catatan prioritas untuk latihan berikutnya.')
    return dict(t='kalimat', title='Buat kalimat dari vocab hari ini', level='JLPT N5: 5 kalimat, satu kata per soal',
                intro=autojp('Tulis SATU kalimat bahasa Jepang yang memakai kata target di tiap soal. Boleh juga memakai pola grammar hari ini (～ が 痛い です, ～ て ください, ～ から, ～ ましょう). Cek mandiri hanya berupa centang per kriteria karena kalimat bebas tidak bisa dinilai benar/salah mutlak; hasil lengkapnya dikoreksi Claude lewat tombol salin di bawah.'),
                items=items, allowed=allowed, copy_head=head, copy_tail=tail)


KALIMAT_JS = r"""
function kalimat(card,b){
  card.innerHTML='';
  card.appendChild(el('h3',null,b.title));
  card.appendChild(el('div','blk','<p class="pill">Tingkat</p><p>'+b.level+'</p>'));
  card.appendChild(el('p','sub',b.intro));
  var tas=[];
  b.items.forEach(function(it,i){
    var box=el('div','blk','');box.style.marginTop='14px';
    box.appendChild(el('p','pill','Soal '+(i+1)+' dari '+b.items.length));
    box.appendChild(el('div',null,'<div class="zhq">'+it.wh+'</div><p class="sub" lang="id">Konteks: '+it.ctx+'</p>'));
    var ta=el('textarea','wr');ta.setAttribute('aria-label','Kalimatmu '+(i+1));ta.placeholder='Tulis satu kalimat dengan kata target di atas...';ta.rows=2;box.appendChild(ta);tas.push(ta);
    var cnt=el('p','sub','');box.appendChild(cnt);
    var labels=['Memakai kata target '+it.lab,'Kalimat lengkap (minimal '+it.minc+' karakter kana atau kanji)','Diakhiri tanda baca (。！？)','Ditulis dengan kana atau kanji, tidak ada kata romaji kosong','Kanji hanya yang sudah diajarkan (peringatan lembut)'];
    var ul=el('ul','ck');labels.forEach(function(l){ul.appendChild(el('li',null,l))});box.appendChild(ul);
    function run(){
      var t=ta.value;var jc=t.match(/[぀-ヿ一-鿿]/g)||[];cnt.textContent=jc.length+' karakter kana/kanji';
      var kj=(t.match(/[一-鿿]/g)||[]);
      var unk=kj.filter(function(c,j){return b.allowed.indexOf(c)<0&&kj.indexOf(c)===j});
      var res=[new RegExp(it.re).test(t),jc.length>=it.minc,/[。！？!?]\s*$/.test(t.trim()),jc.length>0&&!/[A-Za-z]{2,}/.test(t),unk.length===0];
      res.forEach(function(ok,k){var li=ul.children[k];li.className=t.trim()?(ok?'ok':'no'):'';});
      ul.children[4].textContent=labels[4]+(unk.length&&t.trim()?': di luar daftar kelas → '+unk.join(' '):'');
    }
    ta.addEventListener('input',run);run();
    var det=el('details','det','<summary>Contoh kalimat model, catatan, dan kesalahan umum</summary><div class="mdl" style="margin-top:8px">'+it.model+'</div><div class="blk" style="margin-top:8px"><p class="pill">Catatan pemakaian</p><p>'+it.note+'</p></div><div class="blk" style="margin-top:8px"><p class="pill">Kesalahan umum</p><p>'+it.err+'</p></div>');
    box.appendChild(det);card.appendChild(box);
  });
  card.appendChild(el('div','summary','<b>Koreksi oleh Claude.</b> Halaman ini tidak bisa mengoreksi kalimat bebas, dan skor kelas tidak dihitung dari soal ini. Tekan tombol di bawah, lalu tempel hasilnya di Project khusus (mis. “Koreksi Writing”) di aplikasi Claude.'));
  var cb=el('button','btn','Salin untuk dikoreksi Claude');cb.type='button';
  var msg=el('p','sub','');msg.setAttribute('aria-live','polite');
  cb.addEventListener('click',function(){
    var txt=b.copy_head+'\n';
    b.items.forEach(function(it,i){txt+=(i+1)+'. Kata target: '+it.plain+'\n   Konteks: '+it.ctx+'\n   Kalimat saya: '+(tas[i].value.trim()||'(belum ditulis)')+'\n'});
    txt+=b.copy_tail;
    function ok(){msg.textContent='Tersalin. Tempel di Project koreksi Writing.'}
    function fb(){var t=el('textarea');t.value=txt;t.style.position='fixed';t.style.opacity='0';document.body.appendChild(t);t.select();try{document.execCommand('copy');ok()}catch(e){msg.textContent='Gagal menyalin. Blok teksnya manual.'}document.body.removeChild(t)}
    if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(txt).then(ok,fb)}else{fb()}
  });
  card.appendChild(cb);card.appendChild(msg);
}
"""


# ------------------------------------------------------------------ build
EXTRA_CSS = """
/* Jepang aturan 7 Des 2026: romaji selalu terlihat di bawah teks (juga di PDF), furigana di atas kanji */
body.nofg .fg{visibility:hidden}
.mean .g .h,.note .g .h,.instr .g .h,.qa p .g .h,.qa li .g .h,.summary .g .h,.blk p .g .h{font-size:1.02em}
.mean .g,.note .g,.instr .g,.qa p .g,.qa li .g,.blk p .g{margin-block:0}
.mean .g .fg,.note .g .fg,.instr .g .fg,.qa p .g .fg,.qa li .g .fg,.blk p .g .fg{font-size:.5em}
@media print{body .c .p .pr{display:block!important}body.nofg .fg{visibility:visible}}
"""


def build():
    data = {'tabs': [{'id': 'pola', 'label': '1 · Pola', 'blocks': [{'t': 'html', 'html': autojp(pola())}]},
                     {'id': 'latihan', 'label': '2 · Latihan', 'blocks': [mcq_g(), fill_g()]},
                     {'id': 'writing', 'label': '3 · Writing', 'blocks': [writing()]},
                     {'id': 'kalimat', 'label': '4 · Kalimat Vocab', 'blocks': [kalimat()]}]}
    sub = ('Fase 1, Selasa 29 Desember 2026. Pola utama menyebut bagian tubuh yang sakit dengan “... ga itai desu” dan bertanya “doko ga itai desu ka”; pola pendukung meminta dengan bentuk te “... te kudasai”, menyebut sebab dengan “... kara”, mengajak “... mashou”, dan perubahan keadaan “... ni narimasu”. '
           'Tema sama dengan Listening 46 dan Vocab 45 hari ini (kesehatan: ke dokter dan apotek). Latihan, tugas Writing, lalu 5 soal membuat kalimat dari vocab hari ini.')
    how = ['Baca tab Pola: rumus, contoh, pasangan Formal dan Sehari-hari. Romaji selalu tampil di bawah teks Jepang; tombol Furigana mengatur kana kecil di atas kanji.',
           'Kerjakan Latihan (pilihan ganda dan isian). Setiap jawaban salah dibahas: kenapa salah, jawaban benar, contoh, dan tip.',
           'Tulis jawaban di tab Writing dan tab Kalimat Vocab, lihat cek mandiri, lalu salin dan tempel ke Project koreksi Writing di aplikasi Claude.']
    footer = ('Sumber/acuan: pola dasar JLPT N5 (～ が 痛い です, ～ て ください, ～ から, ～ ましょう, ～ に なります; jenis soal mengacu pada pola latihan umum seperti isi partikel dan pilih bentuk; soal dan contoh ditulis sendiri). '
              'Kosakata dan bacaan dicek ke JMdict (EDRDG) dan daftar N5 Tanos; kanji di luar 79 kanji N5 diberi furigana. Kata bertanda tambahan berada di luar daftar inti. Kelas dibuat dengan bantuan Claude.')
    footer = autojp(footer)
    jalib.shell_data_page(SHELL, OUT, 'Grammar+Writing 45 · Jepang JLPT N5 · Kesehatan: ke Dokter dan Apotek', 'Grammar+Writing 45: Jepang JLPT N5 · Kesehatan: ke Dokter dan Apotek', sub, how, footer, data)
    s = open(OUT, encoding='utf-8').read()
    tools = ('<div class="tools"><span class="score" id="sumscore">Skor total 0 dari 0</span>'
             '<button type="button" class="btn" data-tog="nofg" data-l="Furigana" aria-pressed="true">Furigana: On</button>'
             '<button type="button" class="btn" data-tog="notr" data-l="Terjemahan" aria-pressed="true">Terjemahan: On</button></div>')
    s = re.sub(r'<div class="tools">.*?</div>', lambda _: tools, s, count=1, flags=re.S)
    s = s.replace('<body class="noromaji">', '<body>')
    s = s.replace('</style>', JA8_CSS + EXTRA_CSS + '</style>', 1)
    a = "var tabs=D.tabs;"
    assert a in s
    s = s.replace(a, KALIMAT_JS + a, 1)
    b = "else if(b.t==='writing')writing(card,b);"
    assert b in s
    s = s.replace(b, b + "else if(b.t==='kalimat')kalimat(card,b);", 1)
    open(OUT, 'w', encoding='utf-8').write(s)
    print('ok', OUT, len(s))


if __name__ == '__main__':
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    build()
