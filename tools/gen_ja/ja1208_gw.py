"""Grammar+Writing-15 Jepang JLPT N5 (Selasa 8 Des 2026): memesan dan menyebut makanan dan minuman.
Pola utama: ～を ください / ～を 食べます・飲みます (partikel を); pendukung: おいしいです, いくらですか.
Bacaan: furigana di atas kanji (toggle), romaji SELALU di bawah tiap kata (jalib8)."""
import sys, os, re, json
sys.path.insert(0, os.path.dirname(__file__))
import jalib
from jalib import jdump, shell_data_page, HL_CSS, esc_attr  # noqa
from jalib8 import Sent8, JA8_CSS

ROOT = '/home/claude/vocab-1'
OUT = ROOT + '/grammar-writing-15/2026-12/grammar-writing-15_selasa_8_12_2026.html'
SHELL = ROOT + '/grammar-writing-9/2026-12/grammar-writing-9_kamis_3_12_2026.html'

jalib.PLAIN.update({'～': '', 'で': 'de', 'へ': 'e', 'から': 'kara', '＿＿＿': ''})
jalib.LEX.update({
    '何': ('なに', 'nani'), '円': ('えん', 'en'), '食べる': ('たべる', 'taberu'), '飲む': ('のむ', 'nomu'), '今日': ('きょう', 'kyou'), '友だち': ('ともだち', 'tomodachi'),
    '水': ('みず', 'mizu'), 'お茶': ('おちゃ', 'ocha'), '卵': ('たまご', 'tamago'), '魚': ('さかな', 'sakana'), '肉': ('にく', 'niku'),
    '食べます': ('たべます', 'tabemasu'), '食べません': ('たべません', 'tabemasen'), '飲みます': ('のみます', 'nomimasu'), '飲みません': ('のみません', 'nomimasen'),
    '百円': ('ひゃくえん', 'hyakuen'), '二百円': ('にひゃくえん', 'nihyakuen'), '五百円': ('ごひゃくえん', 'gohyakuen'),
})
jalib.KANAONLY.update({
    'ごはん': 'gohan', 'コーヒー': 'koohii', 'パン': 'pan', 'レストラン': 'resutoran', 'コンビニ': 'konbini', 'メニュー': 'menyuu',
    'おいしい': 'oishii', 'ください': 'kudasai', 'おねがいします': 'onegaishimasu', 'いくら': 'ikura', 'ひとつ': 'hitotsu', 'ふたつ': 'futatsu',
    'これ': 'kore', 'この': 'kono', 'どこ': 'doko', 'だれ': 'dare', 'カフェ': 'kafe', 'どうぞ': 'douzo', 'わたし': 'watashi', 'おいしくないです': 'oishikunai desu', 'です': 'desu', 'ます': 'masu', 'ません': 'masen', 'ない': 'nai', 'い': 'i', 'ですか': 'desuka', 'ますん': 'masun', 'べます': 'bemasu', 'ん': 'n',
})
FIX = {'ください': 1, 'おねがいします': 1, '食べます': 2, '食べません': 2, '飲みます': 3, '飲みません': 3, 'おいしい': 4, 'いくら': 5, 'ひとつ': 6, 'ふたつ': 6,
       'ごはん': 7, '百円': 6, '二百円': 6, '五百円': 6}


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
def kata_hari_ini():
    rows = [
        ('レストラン', 'restoran', ''), ('コンビニ', 'minimarket', 'tambahan'), ('メニュー', 'menu', 'tambahan'), ('ごはん', 'nasi; makan', ''),
        ('水', 'air putih', ''), ('お茶', 'teh', ''), ('コーヒー', 'kopi', ''), ('パン', 'roti', ''), ('卵', 'telur', ''), ('魚', 'ikan', ''),
        ('肉', 'daging', 'tambahan'), ('食べます', 'makan', ''), ('飲みます', 'minum', ''), ('ください', 'tolong beri saya', ''), ('おいしい', 'enak', ''),
        ('いくら', 'berapa (harga)', 'tambahan'), ('ひとつ', 'satu buah', 'tambahan'), ('ふたつ', 'dua buah', 'tambahan'),
        ('おねがいします', 'mohon (sopan)', 'tambahan baru'), ('これ', 'ini', 'tambahan baru'), ('百円', 'seratus yen', 'tambahan baru'),
    ]
    out = []
    for jp, ar, tag in rows:
        out.append('<div class="exl"><div class="zhq" lang="ja">%s</div><div class="gloss" lang="id">%s%s</div></div>' % (
            S(jp).glyph(), T('{%s:%s}' % (jp, ar)) if jp in FIX else ar, (' <span class="ir">(%s)</span>' % tag) if tag else ''))
    return '<div class="exs" style="display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:8px">%s</div>' % ''.join(out)


def pola():
    a1 = art(['コーヒー を ください', 'コーヒー を おねがいします'],
             'Pola utama 1: {ください:memesan atau meminta}. Susunan: Benda + を + ください. Kalau ada jumlah: Benda + を + ひとつ / ふたつ + ください. Untuk lebih sopan (restoran, hotel), pakai Benda + を + おねがいします. Partikel を menandai benda yang diminta.',
             [('水 を ください 。', '{水:Tolong beri saya air}.'), ('コーヒー を ひとつ ください 。', '{コーヒー:Tolong beri saya kopi} {ひとつ:satu}.'),
              ('パン を ふたつ ください 。', '{パン:Tolong beri saya roti} {ふたつ:dua}.'), ('メニュー を おねがいします 。', '{メニュー:Tolong menu-nya}, {おねがいします:mohon}.')],
            'Formal: [[コーヒー を おねがいします 。]] (sopan, di restoran). Sehari-hari: [[コーヒー ください 。]] atau [[コーヒー ひとつ 。]] (を sering dihilangkan saat bicara cepat di kasir). Hati-hati: [[ください]] sudah sopan, jadi tidak perlu ditambah apa-apa; menambah [[どうぞ]] justru artinya “silakan” (kamu yang mempersilakan orang).')
    a2 = art(['ごはん を 食べます', 'お茶 を 飲みます'],
             'Pola utama 2: partikel を menandai benda yang dikenai kata kerja (objek). Susunan: (Orang は) Benda + を + Kata kerja. [[食べます]] = makan (benda padat), [[飲みます]] = minum (cairan). Bentuk ます adalah bentuk sopan. Negatif: ～ません. Tanya: tambahkan か. Kata kerja selalu di akhir kalimat. を dibaca “o”, bukan “wo”.',
             [('私 は ごはん を 食べます 。', '{私:Aku} {食べます:makan} {ごはん:nasi}.'), ('私 は お茶 を 飲みます 。', '{私:Aku} {お茶:teh} {飲みます:minum}.'),
              ('肉 を 食べません 。', '{肉:Daging} tidak {食べません:dimakan} (aku tidak makan daging).'), ('パン を 食べます か 。', '{パン:Roti} {食べます:dimakan}? (Apakah kamu makan roti?)'),
              ('アリ さん は 何 を 飲みます か 。', '{アリ:Ali} {何:apa} {飲みます:diminum}? (Ali minum apa?)')],
             'Formal: [[パン を 食べます か 。]] (bentuk ます, sopan). Sehari-hari: [[パン 食べる ？]] (bentuk biasa, untuk teman; tambahan, bentuk kamus belum dibahas). Jawaban: [[はい 、 食べます 。]] atau [[いいえ 、 食べません 。]] Salah umum: [[水 を 食べます]] (air itu diminum, bukan dimakan) dan [[水 は ください]] (benda yang diminta memakai を, bukan は).')
    a3 = art(['ごはん は おいしい です'],
             'Pola pendukung 1: {おいしい:おいしい} adalah kata sifat い (enak). Kalimat: Benda + は + おいしいです. Tidak perlu です ganda atau kata kerja “ada”. Negatif (tambahan): おいしくないです (belum dibahas lengkap). Jangan campur dengan を: kata sifat tidak memakai を.',
             [('ごはん は おいしい です 。', '{ごはん:Nasinya} {おいしい:enak}.'), ('魚 は おいしい です 。', '{魚:Ikannya} {おいしい:enak}.'), ('コーヒー は おいしい です 。', '{コーヒー:Kopinya} {おいしい:enak}.')],
             'Formal: [[この コーヒー は おいしい です 。]] Sehari-hari: [[おいしい ！]] (seruan singkat saat makan). Salah umum: [[ごはん を おいしい です]] (を tidak dipakai di depan kata sifat).')
    a4 = art(['これ は いくら ですか'],
             'Pola pendukung 2: menanyakan harga. Susunan: Benda + は + いくら + ですか. Jawab: ～円 + です (円 = yen). Pakai angka yang sudah dipelajari; ratusan (tambahan): [[百円]] = 100 yen, [[二百円]] = 200 yen, [[五百円]] = 500 yen. いくら sudah berarti “berapa”, jadi tidak perlu 何.',
             [('これ は いくら ですか 。', '{これ:Ini} {いくら:berapa} harganya?'), ('コーヒー は いくら ですか 。', '{コーヒー:Kopi} {いくら:berapa}?'), ('コーヒー は 二百円 です 。', '{コーヒー:Kopi} {二百円:200 yen}.'), ('パン は 百円 です 。', '{パン:Roti} {百円:100 yen}.')],
             'Formal: [[すみません 、 これ は いくら ですか 。]] Sehari-hari: [[これ 、 いくら ？]] (naikkan nada akhir). Salah umum: [[これ は 何 ですか 。]] artinya “Ini apa?”, bukan menanyakan harga; untuk harga pakai [[いくら]].')
    intro = ('<h3 lang="id">Pola utama: ' + J('～ を ください') + ' dan ' + J('～ を 食べます') + ' (makan dan minum)</h3>'
             '<p class="instr" lang="id">Tema sama dengan Listening 16 dan Vocab 15 hari ini: memesan dan menyebut makanan dan minuman di restoran, minimarket, dan kafe. Butir dasar N5: partikel を (objek), kata kerja bentuk ます dan ません, kata sifat い, serta いくら untuk harga. Pola Jepang menaruh kata kerja di akhir kalimat; benda diberi を di depannya; kata tanya tetap di tempat jawaban.</p>')
    kata = ('<h3 lang="id">Kata hari ini</h3><p class="instr" lang="id">Semua kata di bawah sama dengan Vocab 15 (bertanda tambahan: di luar daftar inti). Tiga kata di bagian akhir (おねがいします, これ, 百円) adalah tambahan khusus kelas ini.</p>' + kata_hari_ini())
    return intro + '<div class="exs" style="gap:12px">' + a1 + a2 + a3 + a4 + '</div>' + kata


# ------------------------------------------------------------------ tab 2: latihan
def mcq_g():
    qs = []
    def add(q, opts, ans, why, tip):
        assert len(opts) == 4 and len(why) == 4
        qs.append(dict(q=T(q), opts=[J(o) for o in opts], ans=ans, why=[T(w) for w in why], tip=T(tip)))

    add('Kamu di restoran dan ingin meminta air putih. Kalimat yang tepat adalah …',
        ['水 は ください 。', '水 を ください 。', '水 が 食べます 。', 'ください 水 を 。'], 1,
        ['は menandai topik, bukan benda yang diminta. ' + ex('水 を ください 。', '{水:Tolong beri saya air}.'),
         'Benar. Benda + {を:を} + {ください:ください}. ' + ex('水 を ください 。', '{水:Tolong beri saya air}.'),
         'Salah dua kali: 水 diminum (bukan dimakan) dan が tidak dipakai untuk meminta. ' + ex('水 を 飲みます 。', '{水:Air} {飲みます:diminum}.'),
         'Urutan salah: ください selalu di akhir. ' + ex('コーヒー を ください 。', '{コーヒー:Tolong beri saya kopi}.')],
        'Meminta sesuatu: Benda + を + ください.')
    add('Kata kerja yang tepat: ' + J('お茶 を ＿＿＿ 。') + ' (aku minum teh)',
        ['食べます', '飲みます', 'おいしい', 'いくら'], 1,
        ['食べます = makan benda padat. ' + ex('パン を 食べます 。', '{パン:Roti} {食べます:dimakan}.'),
         'Benar. Cairan (teh, kopi, air) memakai {飲みます:飲みます}. ' + ex('お茶 を 飲みます 。', '{お茶:Teh} {飲みます:diminum}.'),
         'おいしい adalah kata sifat (enak), bukan kata kerja. ' + ex('お茶 は おいしい です 。', '{お茶:Tehnya} {おいしい:enak}.'),
         'いくら = berapa (harga). ' + ex('お茶 は いくら ですか 。', '{お茶:Teh} {いくら:berapa}?')],
        'Padat → 食べます; cair → 飲みます.')
    add('Partikel yang tepat: ' + J('パン ＿＿＿ 食べます 。') + ' (aku makan roti)',
        ['の', 'を', 'か', 'です'], 1,
        ['の menghubungkan dua benda (milik), bukan menandai objek. ' + ex('私 の コーヒー です 。', '{私:Punyaku}, {コーヒー:kopi}.'),
         'Benar. {を:を} menandai benda yang dimakan. ' + ex('パン を 食べます 。', '{パン:Roti} {食べます:dimakan}.'),
         'か dipasang di akhir kalimat untuk bertanya, bukan di tengah. ' + ex('パン を 食べます か 。', '{パン:Roti} {食べます:dimakan}?'),
         'です tidak dipakai bersama kata kerja ます. ' + ex('パン は おいしい です 。', '{パン:Roti} {おいしい:enak}.')],
        'Objek kata kerja = を. Dibaca “o”.')
    add('Temanmu bertanya ' + J('何 を 飲みます か 。') + ' Jawaban yang tepat (kamu minum kopi) adalah …',
        ['コーヒー を ください 。', 'コーヒー を 飲みます 。', 'コーヒー は いくら ですか 。', 'コーヒー を 食べます 。'], 1,
        ['ください dipakai untuk meminta, bukan menjawab “minum apa”. ' + ex('コーヒー を ください 。', '{コーヒー:Tolong beri saya kopi}.'),
         'Benar. Jawab dengan kata kerja yang sama: Benda + を + {飲みます:飲みます}. ' + ex('コーヒー を 飲みます 。', '{コーヒー:Kopi} {飲みます:diminum}.'),
         'いくら menanyakan harga, bukan menjawab. ' + ex('コーヒー は いくら ですか 。', '{コーヒー:Kopi} {いくら:berapa}?'),
         'Kopi diminum, bukan dimakan. ' + ex('パン を 食べます 。', '{パン:Roti} {食べます:dimakan}.')],
        'Jawab pertanyaan 何 dengan Benda を kata kerja.')
    add('“Aku tidak makan daging.” dalam bahasa Jepang adalah …',
        ['肉 を 食べません 。', '肉 を 食べますん|たべますん|tabemasun 。', '肉 は ありません 。', '肉 を 食べない|たべない|tabenai です か 。'], 0,
        ['Benar. Bentuk negatif sopan: stem + {食べません:ません}. ' + ex('肉 を 食べません 。', '{肉:Daging} tidak {食べません:dimakan}.'),
         'Bentuk ます berubah menjadi ません, bukan ますん. ' + ex('お茶 を 飲みません 。', '{お茶:Teh} tidak {飲みません:diminum}.'),
         'ありません = tidak ada (barang), bukan tidak makan. ' + ex('水 は ありません 。', '{水:Airnya} tidak ada.'),
         'Bentuk ない belum dibahas, dan か di akhir membuatnya pertanyaan. ' + ex('肉 を 食べます か 。', '{肉:Daging} {食べます:dimakan}? (Apakah kamu makan daging?)')],
        'ます → ません: 食べます → 食べません; 飲みます → 飲みません.')
    add('Kamu ingin menanyakan harga sebuah roti di minimarket. Isi: ' + J('パン は ＿＿＿ ですか 。'),
        ['何', 'どこ', 'いくら', 'だれ'], 2,
        ['何 = apa, bukan harga. ' + ex('何 を 食べます か 。', '{何:Apa} {食べます:dimakan}?'),
         'どこ = di mana. ' + ex('コンビニ は どこ ですか 。', '{コンビニ:Minimarket} di mana?'),
         'Benar. {いくら:いくら} = berapa (harga). ' + ex('パン は いくら ですか 。', '{パン:Roti} {いくら:berapa}?'),
         'だれ = siapa. ' + ex('だれ ですか 。', 'Siapa?')],
        '何 = apa; いくら = berapa harganya; どこ = di mana.')
    add('Kamu minta teh kepada pelayan restoran dengan paling sopan. Pilihan terbaik …',
        ['お茶 ！', 'お茶 を 食べます 。', 'お茶 を おねがいします 。', 'お茶 は いくら ですか 。'], 2,
        ['お茶！ saja terdengar kasar kepada pelayan. ' + ex('お茶 を ください 。', '{お茶:Tolong beri saya teh}.'),
         'Teh diminum, bukan dimakan, dan itu pernyataan, bukan permintaan. ' + ex('お茶 を 飲みます 。', '{お茶:Teh} {飲みます:diminum}.'),
         'Benar. {おねがいします:おねがいします} paling sopan untuk memesan. ' + ex('お茶 を おねがいします 。', '{お茶:Teh}, {おねがいします:mohon}.'),
         'Itu menanyakan harga, bukan memesan. ' + ex('お茶 は いくら ですか 。', '{お茶:Teh} {いくら:berapa}?')],
        'Sopan: おねがいします; wajar: ください; sangat santai: Benda saja.')
    add('Kamu mau dua butir telur. Kalimat yang tepat adalah …',
        ['卵 を ふたつ ください 。', '卵 を ください ふたつ 。', '卵 は ふたつ です 。', 'ふたつ を 卵 ください 。'], 0,
        ['Benar. Benda + を + jumlah ({ふたつ:ふたつ}) + ください. ' + ex('卵 を ふたつ ください 。', '{卵:Tolong beri saya telur} {ふたつ:dua}.'),
         'ください harus di akhir; jumlah di depannya. ' + ex('パン を ひとつ ください 。', '{パン:Tolong roti} {ひとつ:satu}.'),
         'は ～です = “telur adalah dua”, bukan memesan. ' + ex('卵 は ふたつ です 。', '{卵:Telurnya} {ふたつ:ada dua}.'),
         'Urutan benda dan jumlah terbalik, dan を tidak menempel pada jumlah. ' + ex('コーヒー を ひとつ ください 。', '{コーヒー:Tolong kopi} {ひとつ:satu}.')],
        'Benda を jumlah ください. ひとつ = 1, ふたつ = 2 (tambahan).')
    add('Nasi yang kamu makan lezat. Kalimat yang tepat adalah …',
        ['ごはん を おいしい です 。', 'ごはん は おいしい ます|masu 。', 'ごはん は おいしい です 。', 'ごはん は ください 。'], 2,
        ['Kata sifat tidak memakai を. ' + ex('ごはん は おいしい です 。', '{ごはん:Nasinya} {おいしい:enak}.'),
         'ます dipakai untuk kata kerja, bukan kata sifat い. ' + ex('パン を 食べます 。', '{パン:Roti} {食べます:dimakan}.'),
         'Benar. Benda + は + {おいしい:おいしい} + です. ' + ex('魚 は おいしい です 。', '{魚:Ikannya} {おいしい:enak}.'),
         'ください = meminta; tidak menyatakan rasa. ' + ex('ごはん を ください 。', '{ごはん:Tolong beri saya nasi}.')],
        'Kata sifat い + です; kata kerja + ます.')
    add('Temanmu bertanya ' + J('パン を 食べます か 。') + ' Kamu setuju. Jawaban yang tepat adalah …',
        ['はい 、 食べません 。', 'いいえ 、 食べます 。', 'はい 、 食べます 。', 'はい 、 おいしい です か 。'], 2,
        ['はい (ya) tidak cocok dengan ません (tidak). ' + ex('いいえ 、 食べません 。', '{いいえ:Tidak}, {食べません:tidak makan}.'),
         'いいえ (tidak) tidak cocok dengan ます. ' + ex('はい 、 食べます 。', '{はい:Ya}, {食べます:makan}.'),
         'Benar. はい + kata kerja yang sama. ' + ex('はい 、 食べます 。', '{はい:Ya}, {食べます:makan}.'),
         'Itu jawaban kebalikan: bertanya balik dan tidak menjawab. ' + ex('パン は おいしい です 。', '{パン:Rotinya} {おいしい:enak}.')],
        'はい + ます; いいえ + ません.')
    return dict(t='mcq', title=T('Pilihan ganda: を ください, を 食べます / 飲みます, おいしい, いくら'), instr='Pilih satu jawaban. Pembahasan semua opsi muncul setelah menjawab.', qs=qs)


def fill_g():
    qs = []
    def add(q, ans, show, e, tip, hint='hiragana atau romaji'):
        qs.append(dict(q=T(q), ans=ans, show=T(show), e=T(e), hint=hint, tip=T(tip)))
    add(J('水 ＿＿＿ ください 。') + ' (partikel objek)', ['o', 'wo', 'を'], '[[を]]', 'Partikel objek {ください:を} dibaca “o”. ' + ex('水 を ください 。', '{水:Tolong beri saya air}.'), 'Benda yang diminta memakai を.', 'hiragana atau romaji')
    add(J('コーヒー を ＿＿＿ 。') + ' (minum; bentuk ます)', ['nomimasu', 'のみます', '飲みます'], '[[飲みます]] (nomimasu)', 'Cairan memakai {飲みます:飲みます}. ' + ex('コーヒー を 飲みます 。', '{コーヒー:Kopi} {飲みます:diminum}.'), '飲む = minum.')
    add(J('パン を ＿＿＿ 。') + ' (makan; bentuk ます)', ['tabemasu', 'たべます', '食べます'], '[[食べます]] (tabemasu)', 'Benda padat memakai {食べます:食べます}. ' + ex('パン を 食べます 。', '{パン:Roti} {食べます:dimakan}.'), 'Pada [[食べます]], kanji pertamanya dibaca “ta”, sisanya べます.')
    add(J('肉 を ＿＿＿ 。') + ' (tidak makan; bentuk ません)', ['tabemasen', 'たべません', '食べません'], '[[食べません]] (tabemasen)', 'Negatif sopan memakai {食べません:ません}. ' + ex('肉 を 食べません 。', '{肉:Daging} tidak {食べません:dimakan}.'), 'ます → ません.')
    add(J('これ は ＿＿＿ ですか 。') + ' (berapa harganya)', ['ikura', 'いくら'], '[[いくら]] (ikura)', '{いくら:いくら} menanyakan harga. ' + ex('これ は いくら ですか 。', '{これ:Ini} {いくら:berapa}?'), 'Jawab: ～円 です.')
    add(J('卵 を ＿＿＿ ください 。') + ' (dua buah)', ['futatsu', 'ふたつ'], '[[ふたつ]] (futatsu)', 'Dua buah = {ふたつ:ふたつ} (tambahan). ' + ex('卵 を ふたつ ください 。', '{卵:Tolong beri saya telur} {ふたつ:dua}.'), 'ひとつ = 1, ふたつ = 2.')
    return dict(t='fill', title='Isian', instr='Ketik jawaban lalu tekan Periksa. Hiragana, kanji, atau romaji diterima.', qs=qs)


# ------------------------------------------------------------------ tab 3: writing
def writing():
    model_dsl = ['すみません 。', 'コーヒー を ひとつ ください 。', 'パン を ふたつ おねがいします 。', 'パン は いくら ですか 。', 'パン は おいしい です 。', 'ありがとうございます 。']
    tr = ['Permisi.', 'Tolong beri saya kopi satu.', 'Tolong roti dua.', 'Roti berapa harganya?', 'Rotinya enak.', 'Terima kasih.']
    model = '<br>'.join('<span lang="ja">%s</span><br><span class="ir" lang="id">%s</span>' % (S(d).glyph(), t) for d, t in zip(model_dsl, tr))
    prompt = ('Kamu di kafe atau minimarket di Jepang. Tulis 3 sampai 6 kalimat sederhana untuk memesan: (1) sapa pelayan dengan ' + J('すみません') + ', (2) pesan satu minuman dengan ' + J('～ を ひとつ ください') + ', (3) pesan satu makanan dengan ' + J('～ を ふたつ おねがいします') + ' (boleh ganti jumlah), '
              '(4) tanya harga dengan ' + J('～ は いくら ですか') + ', (5) komentar rasa dengan ' + J('おいしい です') + ', dan (6) akhiri dengan ' + J('ありがとうございます') + '. Boleh hiragana saja; kanji seperti 食べます, 飲みます, 水 boleh dipakai. Setiap kalimat diakhiri 。 atau ？.')
    copy = ('Tingkat: JLPT N5 (Jepang, Fase 1)\nKelas: Grammar+Writing 15, Selasa 8 Desember 2026\nSoal: Kamu di kafe atau minimarket di Jepang. Tulis 3 sampai 6 kalimat sederhana untuk memesan: (1) sapa pelayan dengan すみません, (2) pesan minuman dengan ～を ひとつ ください, '
            '(3) pesan makanan dengan ～を ふたつ おねがいします, (4) tanya harga dengan ～は いくらですか, (5) komentar rasa dengan おいしいです, (6) akhiri dengan ありがとうございます.\n\nJawaban saya:\n{{ANSWER}}\n\n'
            'Tolong koreksi jawaban saya: tunjukkan setiap kesalahan beserta alasannya, tuliskan versi perbaikannya (kana plus romaji), beri skor per kriteria (isi, pola, kosakata, tulisan dan tanda baca), dan beri 3 catatan prioritas untuk latihan berikutnya.')
    return dict(t='writing', title='Writing: memesan di kafe atau minimarket', level='JLPT N5: 3 sampai 6 kalimat sederhana', prompt=autojp(prompt), placeholder='Tulis jawabanmu di sini (hiragana atau kanji).',
                checks=[dict(label='3 sampai 6 kalimat', kind='sent', min=3, max=6),
                        dict(label='Memesan dengan ' + J('ください') + ' atau ' + J('おねがいします'), kind='re', re='ください|くだ?さい|おねがいします|お願いします|kudasai|onegaishimasu'),
                        dict(label='Memakai partikel ' + J('を'), kind='re', re='を|(\\s|^)o(\\s|$)|wo'),
                        dict(label='Ada ' + J('ひとつ') + ' atau ' + J('ふたつ'), kind='re', re='ひとつ|ふたつ|一つ|二つ|hitotsu|futatsu'),
                        dict(label='Ada pertanyaan ' + J('いくら ですか'), kind='re', re='(いくら|ikura).*(ですか|か|[？?]|desu ?ka)'),
                        dict(label='Ada ' + J('おいしい'), kind='re', re='おいしい|oishii|美味しい'),
                        dict(label='Diakhiri tanda baca 。 ！ ？', kind='end')],
                model=model,
                rubric=[autojp(r) for r in ['Isi (2 poin): menyapa, memesan minuman dan makanan dengan jumlah, menanyakan harga, memberi komentar rasa, dan menutup dengan terima kasih.',
                        'Pola (2 poin): Benda + を + ください / おねがいします; jumlah (ひとつ, ふたつ) sebelum ください; ～は いくら ですか; おいしい + です (bukan を, bukan ます).',
                        'Kosakata (1 poin): memakai kata dari kelas hari ini (コーヒー, パン, 水, お茶, 卵, ください, いくら, おいしい).',
                        'Tulisan dan tanda baca (1 poin): hiragana/kanji tepat, setiap kalimat diakhiri 。 atau ？.']],
                copy=copy)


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
                     {'id': 'writing', 'label': '3 · Writing', 'blocks': [writing()]}]}
    sub = ('Fase 1, Selasa 8 Desember 2026. Pola utama memesan dengan “o kudasai” dan makan atau minum dengan “o tabemasu / nomimasu” (partikel o); pola pendukung kata sifat oishii dan menanyakan harga dengan ikura. '
           'Tema sama dengan Listening 16 dan Vocab 15 hari ini. Latihan lalu tugas Writing.')
    how = ['Baca tab Pola: rumus, contoh, pasangan Formal dan Sehari-hari. Romaji selalu tampil di bawah teks Jepang; tombol Furigana mengatur kana kecil di atas kanji.',
           'Kerjakan Latihan (pilihan ganda dan isian). Setiap jawaban salah dibahas: kenapa salah, jawaban benar, contoh, dan tip.',
           'Tulis jawaban di tab Writing, lihat cek mandiri, lalu salin dan tempel ke Project koreksi Writing di aplikasi Claude.']
    footer = ('Sumber/acuan: pola dasar JLPT N5 (partikel を, kata kerja bentuk ます dan ません, kata sifat い, kata tanya いくら; jenis soal mengacu pada pola latihan umum seperti isi partikel dan pilih bentuk; soal dan contoh ditulis sendiri). '
              'Kosakata dan bacaan dicek ke JMdict (EDRDG) dan daftar N5 Tanos; kanji di luar 79 kanji N5 diberi furigana. Kata bertanda tambahan berada di luar daftar inti. Kelas dibuat dengan bantuan Claude.')
    footer = autojp(footer)
    jalib.shell_data_page(SHELL, OUT, 'Grammar+Writing 15 · Jepang JLPT N5 · Memesan Makanan dan Minuman', 'Grammar+Writing 15: Jepang JLPT N5 · Memesan Makanan dan Minuman', sub, how, footer, data)
    s = open(OUT, encoding='utf-8').read()
    # tombol: Furigana + Terjemahan (romaji tidak bisa dimatikan)
    tools = ('<div class="tools"><span class="score" id="sumscore">Skor total 0 dari 0</span>'
             '<button type="button" class="btn" data-tog="nofg" data-l="Furigana" aria-pressed="true">Furigana: On</button>'
             '<button type="button" class="btn" data-tog="notr" data-l="Terjemahan" aria-pressed="true">Terjemahan: On</button></div>')
    s = re.sub(r'<div class="tools">.*?</div>', lambda _: tools, s, 1, flags=re.S)
    s = s.replace('<body class="noromaji">', '<body>')
    s = s.replace('</style>', JA8_CSS + EXTRA_CSS + '</style>', 1)
    open(OUT, 'w', encoding='utf-8').write(s)
    print('ok', OUT, len(s))


if __name__ == '__main__':
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    build()
