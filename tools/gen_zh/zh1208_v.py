"""Data Vocab-14 (Mandarin HSK 1, Selasa 8 Des 2026): Tempat dan Arah."""
import zhlib
from zh1208_s import *

zhlib.LEX.update({'睡':'shuì','学习':'xué xí','会':'huì'})

# (hz, pinyin untuk glyph, arti, kelas, kalimat, terjemahan, catatan bunyi)
V = [
 ('在','zài','ada di; berada di; di (kata depan tempat)','kata kerja / kata depan', S('妈妈 在 家 。'), '{妈妈:Ibu} {在:ada di} {家:rumah}.', 'Nada 4 (turun tegas). z- seperti “dz”, tanpa hembusan; -ai seperti “ai” dalam “pantai”.'),
 ('哪儿','nǎ r','di mana; ke mana','kata tanya', S('你 在 哪儿 ？'), '{你:Kamu} {在:ada} di {哪儿:mana}?', 'nǎ nada 3 + akhiran -r (儿 dibaca “r”): ditulis nǎr, dibaca satu suku kata, ujung lidah melengkung di akhir. Beda dengan 那儿 nàr (nada 4).'),
 ('这儿','zhè r','di sini','kata ganti penunjuk', S('我 在 这儿 。'), '{我:Aku} {在:ada} di {这儿:sini}.', 'Nada 4 + -r. zh- lidah menggulung (seperti “dj” tanpa getar). Pasangannya: 那儿 di sana.'),
 ('那儿','nà r','di sana','kata ganti penunjuk', S('商店 在 那儿 。'), '{商店:Toko} {在:ada} di {那儿:sana}.', 'Nada 4 + -r. Bedakan dari 哪儿 nǎr (nada 3, bertanya).'),
 ('去','qù','pergi (ke)','kata kerja', S('你 想 去 哪儿 ？'), '{你:Kamu} {想:mau} {去:pergi} ke {哪儿:mana}?', 'Nada 4. q- lidah rata, berhembus, bibir tersenyum; -ü dibaca “ü” (bibir bulat, bunyi “i”).'),
 ('回','huí','pulang; kembali (ke)','kata kerja', S('我 回 家 。'), '{我:Aku} {回:pulang} ke {家:rumah}.', 'Nada 2 (naik). h- dari tenggorokan; -ui dibaca “uei”: huí ≈ “hwei”. Beda dengan 会 huì (nada 4, “bisa”).'),
 ('学校','xué xiào','sekolah','kata benda', S('我 去 学校 。'), '{我:Aku} {去:pergi} ke {学校:sekolah}.', 'xué nada 2 + xiào nada 4. x- desis lembut dengan bibir tersenyum; -ue dibaca “üe”.'),
 ('医院','yī yuàn','rumah sakit','kata benda', S('妈妈 在 医院 。'), '{妈妈:Ibu} {在:ada} di {医院:rumah sakit}.', 'yī nada 1 + yuàn nada 4. yuan dibaca “yüan”: bibir bulat seperti mengucap “ü”.'),
 ('商店','shāng diàn','toko','kata benda', S('我 去 商店 买 东西 。'), '{我:Aku} {去:pergi} ke {商店:toko} {买:membeli} {东西:barang}.', 'shāng nada 1 + diàn nada 4. sh- lidah menggulung. 店 (diàn) = toko/tempat.'),
 ('书店','shū diàn','toko buku','kata benda', S('书店 在 学校 里 。'), '{书店:Toko buku} {在:ada} {里:di dalam} {学校:sekolah}.', 'shū nada 1 + diàn nada 4. 书 = buku, 店 = toko. Bedakan dari 商店 shāng diàn.'),
 ('电影院','diàn yǐng yuàn','bioskop','kata benda', S('我们 去 电影院 吧 。'), 'Ayo {我们:kita} {去:pergi} ke {电影院:bioskop}.', 'Nada 4 + 3 + 4: turun, rendah, turun. 电 = listrik, 影 = bayangan/film, 院 = gedung: gedung film.'),
 ('里','lǐ','di dalam','kata benda arah', S('孩子 在 家 里 。'), '{孩子:Anak} {在:ada} {里:di dalam} {家:rumah}.', 'Nada 3. -i dibaca “i”; l- seperti “l” Indonesia. Ditaruh SESUDAH tempat: 家里, 学校里.'),
 ('外边','wài bian','di luar; bagian luar','kata benda arah', S('他 在 学校 外边 。'), '{他:Dia} {在:ada} {外边:di luar} {学校:sekolah}.', 'wài nada 4 + bian netral (pendek dan ringan). 边 = sisi. Ditaruh sesudah tempat: 学校外边.'),
 ('前','qián','depan (dipakai dengan 边: 前边 qián bian = di depan)','kata benda arah', S('医院 在 学校 前边 。'), '{医院:Rumah sakit} {在:ada} {前边:di depan} {学校:sekolah}.', 'Nada 2 (naik). q- lidah rata, berhembus; -ian dibaca “yen”. 前 + 边 = 前边; bedakan dari 钱 qián (uang), sama bunyi tapi arti beda.'),
 ('后','hòu','belakang (dipakai dengan 边: 后边 hòu bian = di belakang)','kata benda arah', S('书店 在 医院 后边 。'), '{书店:Toko buku} {在:ada} {后边:di belakang} {医院:rumah sakit}.', 'Nada 4. h- dari tenggorokan; -ou dibaca “o-u”. 后 + 边 = 后边; lawannya 前边.'),
 # pendukung (4)
 ('到','dào','tiba; sampai di','kata kerja', S('我 到 学校 了 。'), '{我:Aku} {到:tiba di} {学校:sekolah}.', '(pendukung) Nada 4. d- tanpa hembusan; -ao seperti “au”. 到 + tempat = tiba di tempat itu.'),
 ('坐','zuò','naik (kendaraan); duduk','kata kerja', S('我 坐 出租车 去 医院 。'), '{我:Aku} {坐:naik} {出租车:taksi} {去:pergi} ke {医院:rumah sakit}.', '(pendukung) Nada 4. z- seperti “dz”; -uo seperti “wo”.'),
 ('出租车','chū zū chē','taksi','kata benda', S('我们 坐 出租车 去 商店 。'), '{我们:Kita} {坐:naik} {出租车:taksi} {去:pergi} ke {商店:toko}.', '(pendukung) chū nada 1 + zū nada 1 + chē nada 1: tiga suku kata tinggi datar berurutan.'),
 ('超市','chāo shì','supermarket','kata benda', S('超市 在 商店 前边 。'), '{超市:Supermarket} {在:ada} {前边:di depan} {商店:toko}.', '(pendukung) chāo nada 1 + shì nada 4. 超 = melebihi, 市 = pasar.'),
]
# pasangan bunyi mirip: (judul, [(hz, pinyin, arti, kalimat) x2])
PAIRS = [
 ('哪儿 nǎr vs 那儿 nàr', [('哪儿','nǎ r','di mana', S('你 在 哪儿 ？')), ('那儿','nà r','di sana', S('商店 在 那儿 。'))]),
 ('商店 shāng diàn vs 书店 shū diàn', [('商店','shāng diàn','toko', S('我 去 商店 买 东西 。')), ('书店','shū diàn','toko buku', S('书店 在 学校 里 。'))]),
 ('回 huí vs 会 huì', [('回','huí','pulang', S('我 回 家 。')), ('会','huì','bisa; dapat', S('我 会 做饭 。'))]),
 ('学校 xué xiào vs 学习 xué xí', [('学校','xué xiào','sekolah', S('我 去 学校 。')), ('学习','xué xí','belajar', S('我 在 学校 学习 。'))]),
]
PAIR_NOTES = ['哪儿 (nada 3, rendah) dipakai untuk bertanya “di mana”; 那儿 (nada 4, turun tegas) berarti “di sana”. Ejaan beda hanya nada, jadi nada penentu arti.',
              'sh- sama; bedanya vokal dan nada: shāng (-ang, nada 1) vs shū (-u, nada 1). 商 = berdagang, 书 = buku. Kata kedua sama: diàn.',
              'Bunyi hampir sama, nadanya beda: 回 huí nada 2 (naik, “pulang”), 会 huì nada 4 (turun, “bisa”).',
              'Awal sama xué; akhir beda: xiào (nada 4, “sekolah”) dan xí (nada 2, “mempelajari”). 校 = sekolah, 习 = latihan/belajar.']
FITUR = [
 ('Nada 1 (tinggi datar)', '第一声，声音又高又平。', ['商店', '书店', '医院'], 'Tinggi dan datar seperti nada panjang “aaa”: 商 shāng, 书 shū, 医 yī, 出 chū, 租 zū, 车 chē, 超 chāo.'),
 ('Nada 2 (naik)', '第二声，声音从低往上升。', ['学校', '回', '前边'], 'Naik seperti bertanya “hah?”: 学 xué, 回 huí, 前 qián.'),
 ('Nada 3 (rendah)', '第三声，声音很低。', ['哪儿', '里', '电影院'], 'Rendah dan sedikit turun lalu naik tipis: 哪 nǎ, 里 lǐ, 影 yǐng.'),
 ('Nada 4 (turun)', '第四声，声音从高往下降。', ['去', '在', '后边'], 'Turun tegas dan cepat: 去 qù, 在 zài, 后 hòu, 院 yuàn, 店 diàn, 校 xiào.'),
 ('Nada netral', '轻声，又短又轻。', ['外边', '前边', '后边'], 'Suku kata kedua pendek dan ringan, tanpa tanda nada: 外边 wài bian, 前边 qián bian, 后边 hòu bian.'),
 ('Akhiran -r (儿 dibaca menyatu)', '儿化音，舌头卷起来。', ['哪儿', '这儿', '那儿'], 'Dua hanzi, satu suku kata: 哪儿 nǎr, 这儿 zhèr, 那儿 nàr. Ujung lidah melengkung ke belakang di akhir, tanpa jeda sebelum -r.'),
 ('q dan x (lidah rata, bibir tersenyum)', '去，前，学校，舌头放平，嘴角往两边。', ['去', '前边', '学校'], 'q- (去, 前) berhembus; x- (学) desis lembut; bibir tersenyum seperti mengucap “i”. 去 qù memakai ü: bibir bulat.'),
 ('sh (menggulung) dan yu- (ü)', '商店，医院，舌头卷起来，嘴巴圆圆的。', ['商店', '医院'], 'sh- 商/书: ujung lidah naik, desis. 院 yuàn dibaca “yüan”: bibir bulat seperti mengucap “ü”.'),
 ('Dua nada 3 berurutan', '两个第三声在一起，第一个读第二声。', ['你好', '我想'], '你好 ditulis nǐ hǎo, diucapkan ní hǎo; 我想 wǒ xiǎng diucapkan wó xiǎng. Tulisan pinyin tetap nada 3.'),
]
FITUR_EX = {
 '商店': S('我 去 商店 买 东西 。'), '书店': S('书店 在 学校 里 。'), '医院': S('妈妈 在 医院 。'),
 '学校': S('我 去 学校 。'), '回': S('我 回 家 。'), '前边': S('医院 在 学校 前边 。'),
 '哪儿': S('你 在 哪儿 ？'), '里': S('孩子 在 家 里 。'), '电影院': S('我们 去 电影院 吧 。'),
 '去': S('你 想 去 哪儿 ？'), '在': S('妈妈 在 家 。'), '后边': S('书店 在 医院 后边 。'),
 '外边': S('他 在 学校 外边 。'), '这儿': S('我 在 这儿 。'), '那儿': S('商店 在 那儿 。'),
 '你好': S('你 好 ！'), '我想': S('我 想 去 学校 。'),
}
