"""Data bersama kelas Mandarin Jumat 4 Des 2026: belanja dan harga (HSK 1)."""
import zhlib
from zhlib import Sent

zhlib.LEX.update({
 '我':'wǒ','你':'nǐ','您':'nín','他':'tā','她':'tā','您好':'nín hǎo','你好':'nǐ hǎo','好':'hǎo',
 '这个':'zhè ge','那个':'nà ge','这':'zhè','那':'nà','请问':'qǐng wèn','谢谢':'xiè xie','不客气':'bú kè qi',
 '买':'mǎi','卖':'mài','钱':'qián','多少':'duō shao','块':'kuài','元':'yuán','贵':'guì','便宜':'pián yi',
 '太':'tài','很':'hěn','苹果':'píng guǒ','水果':'shuǐ guǒ','个':'gè','两':'liǎng','要':'yào','给':'gěi',
 '一':'yī','二':'èr','三':'sān','四':'sì','五':'wǔ','六':'liù','七':'qī','八':'bā','九':'jiǔ','十':'shí','零':'líng',
 '二十':'èr shí','十四':'shí sì','十二':'shí èr',
 '不':'bù','没有':'méi yǒu','有':'yǒu','是':'shì','吃':'chī','喜欢':'xǐ huan','大':'dà','小':'xiǎo','都':'dōu','也':'yě',
 '今天':'jīn tiān','明天':'míng tiān','我们':'wǒ men','水':'shuǐ','店':'diàn','水果店':'shuǐ guǒ diàn','茶':'chá','米饭':'mǐ fàn',
 '小红':'xiǎo hóng','王先生':'wáng xiān sheng','的':'de','了':'le','吗':'ma','呢':'ne','吧':'ba',
 '去':'qù','家':'jiā','人':'rén','想':'xiǎng','在':'zài','和':'hé','几':'jǐ','什么':'shén me','学校':'xué xiào',
 '段':'duàn','对话':'duì huà','请':'qǐng','听':'tīng','只':'zhǐ','件':'jiàn','衣服':'yī fu','书':'shū','本':'běn',
 '那里':'nà li','这里':'zhè li','有点儿':'yǒu diǎn r','再':'zài','再见':'zài jiàn','看':'kàn','哪个':'nǎ ge','哪':'nǎ',
 '老师':'lǎo shī','学生':'xué sheng','朋友':'péng you','妈妈':'mā ma','爸爸':'bà ba','哥哥':'gē ge','不要':'bú yào',
 '星期':'xīng qī','点':'diǎn','分':'fēn','半':'bàn','上午':'shàng wǔ','下午':'xià wǔ','晚上':'wǎn shang',
})
# kata kunci kelas: warna tetap (1..7)
zhlib.FIX.update({'买':1,'卖':2,'钱':3,'多少':4,'块':5,'元':6,'贵':7,'便宜':2,'太':1,'苹果':6,'水果':3,'个':4,'两':7,'要':5,'给':2,'请问':2,'这个':1,'那个':3,'谢谢':7})
S = Sent

# ---- dialog Listening (penutur: 小红 wanita sid 3, 王先生 pria sid 60, 旁白 guru sid 5)
D = [
 ('n', '旁白', S('旁白|páng_bái'), S('请 听 一|yí 段 对话|duì_huà 。'), 'Dengarkan sebuah percakapan.'),
 ('m', '小红', S('小红'), S('您好 ！ 请问 ， 这个 苹果 多少 钱 ？'),
  '{您好:Halo}! {请问:Permisi}, {苹果:apel} {这个:ini} {多少:berapa} {钱:harganya}?'),
 ('l', '王先生', S('王先生'), S('三 块 五 一|yí 个 。'), '{三:Tiga} {块:kuai} {五:lima}, {一:satu} {个:buah}. (Satu buah 3,5 yuan.)'),
 ('m', '小红', S('小红'), S('太 贵 了 ！ 那个 苹果 呢 ？'), '{太:Terlalu} {贵:mahal}! {苹果:Apel} {那个:yang itu} bagaimana?'),
 ('l', '王先生', S('王先生'), S('那个 两 块 一|yí 个 。'), '{那个:Yang itu} {两:dua} {块:kuai} {一:satu} {个:buah}.'),
 ('m', '小红', S('小红'), S('好 ， 我 要 四 个 苹果 。 谢谢 ！'), '{好:Baik}, {我:aku} {要:mau} {四:empat} {个:buah} {苹果:apel}. {谢谢:Terima kasih}!'),
 ('l', '王先生', S('王先生'), S('不客气|bú_kè_qi ， 给 您 。'), '{不客气:Sama-sama}, {给:ini} {您:untuk Anda}.'),
]
# teks audio (hanzi biasa) per giliran
D_AUDIO = [(k, s.hz) for k, _, _, s, _ in D]

# ---- 15 kata inti + 4 kata pendukung: (hz, pinyin, arti, kelas, kalimat, terjemahan, catatan nada, baru?)
V = [
 ('买','mǎi','membeli','kata kerja', S('我 买 一|yí 个 苹果 。'), '{我:Aku} {买:membeli} {一:satu} {个:buah} {苹果:apel}.', 'Nada 3 (rendah). Bedakan dari 卖 mài (nada 4).'),
 ('卖','mài','menjual','kata kerja', S('他 卖 水果 。'), '{他:Dia} {卖:menjual} {水果:buah}.', 'Nada 4 (turun tegas). Huruf mirip 买, hanya nada dan sedikit tulisan beda.'),
 ('钱','qián','uang','kata benda', S('我 没有 钱 。'), '{我:Aku} {没有:tidak punya} {钱:uang}.', 'Nada 2. q berhembus; -ian dibaca “yen”.'),
 ('多少','duō shao','berapa (jumlah besar atau belum diketahui)','kata tanya', S('这个 多少 钱 ？'), '{这个:Ini} {多少:berapa} {钱:harganya}?', 'duō nada 1; shao netral (pendek, ringan).'),
 ('块','kuài','kuai (satuan uang, lisan)','kata satuan', S('三 块 五 。'), '{三:Tiga} {块:kuai} {五:lima} (3,5 yuan).', 'Nada 4. k berhembus (beda dari g pada 贵).'),
 ('元','yuán','yuan (satuan uang, tulisan)','kata satuan', S('这个 苹果 五 元 。'), '{这个:Apel} {苹果:ini} {五:lima} {元:yuan}.', 'Nada 2. yu- memakai bunyi ü (bibir bulat seperti “i”).'),
 ('贵','guì','mahal','kata sifat', S('这个 苹果 很 贵 。'), '{这个:Apel} {苹果:ini} {很:sangat} {贵:mahal}.', 'Nada 4. g tanpa hembusan; -ui dibaca “uei”.'),
 ('便宜','pián yi','murah','kata sifat', S('那个 很 便宜 。'), '{那个:Yang itu} {很:sangat} {便宜:murah}.', 'pián nada 2; yi netral. Jangan dibaca “pianni”.'),
 ('太','tài','terlalu; sangat (太…了)','kata keterangan', S('太 好 了 ！'), '{好:Bagus} {太:sekali}!', 'Nada 4. Sering berpasangan dengan 了 di akhir.'),
 ('苹果','píng guǒ','apel','kata benda', S('我 吃 苹果 。'), '{我:Aku} {吃:makan} {苹果:apel}.', 'píng nada 2 + guǒ nada 3.'),
 ('水果','shuǐ guǒ','buah','kata benda', S('苹果 是 水果 。'), '{苹果:Apel} {是:adalah} {水果:buah}.', 'Dua nada 3 berurutan: shuǐ dibaca naik (shuí guǒ).'),
 ('个','gè','buah (penggolong umum)','kata penggolong', S('我 要 三 个 苹果 。'), '{我:Aku} {要:mau} {三:tiga} {个:buah} {苹果:apel}.', 'Nada 4; di 这个/那个 jadi netral (ge).'),
 ('两','liǎng','dua (di depan penggolong)','kata bilangan', S('我 买 两 个 苹果 。'), '{我:Aku} {买:membeli} {两:dua} {个:buah} {苹果:apel}.', 'Nada 3; -ng akhir seperti “ng” di “sayang”.'),
 ('要','yào','mau; ingin (memesan)','kata kerja bantu', S('我 要 这个 。'), '{我:Aku} {要:mau} {这个:yang ini}.', 'Nada 4. Bukan “yau” yang pendek; turun tegas.'),
 ('给','gěi','memberi','kata kerja', S('我 给 你 五 块 钱 。'), '{我:Aku} {给:memberi} {你:kamu} {五:lima} {块:kuai} {钱:uang}.', 'Nada 3. g tanpa hembusan; -ei seperti “ei” di “survei”.'),
 # pendukung (4)
 ('请问','qǐng wèn','permisi, boleh tanya','ungkapan', S('请问 ， 这个 多少 钱 ？'), '{请问:Permisi}, {这个:ini} {多少:berapa} {钱:harganya}?', '(pendukung) qǐng nada 3, wèn nada 4.'),
 ('这个','zhè ge','ini','kata tunjuk', S('这个 是 苹果 。'), '{这个:Ini} {是:adalah} {苹果:apel}.', '(pendukung) zhè nada 4, ge netral.'),
 ('那个','nà ge','itu','kata tunjuk', S('那个 太 贵 了 。'), '{那个:Yang itu} {太:terlalu} {贵:mahal}.', '(pendukung) nà nada 4, ge netral.'),
 ('谢谢','xiè xie','terima kasih','ungkapan', S('谢谢 你 。'), '{谢谢:Terima kasih} {你:kamu}.', '(pendukung) xiè nada 4, xie netral.'),
]
PAIRS = [
 ('买 mǎi vs 卖 mài', [('买','mǎi','membeli', S('我 买 苹果 。')), ('卖','mài','menjual', S('他 卖 苹果 。'))]),
 ('贵 guì vs 块 kuài', [('贵','guì','mahal', S('太 贵 了 。')), ('块','kuài','kuai (uang)', S('三 块 五 。'))]),
 ('太 tài vs 大 dà', [('太','tài','terlalu', S('太 贵 了 。')), ('大','dà','besar', S('这个 苹果 很 大 。'))]),
 ('两块 vs 二十块', [('两块','liǎng kuài','dua kuai', S('两 块 。')), ('二十块','èr shí kuài','dua puluh kuai', S('二十 块 。'))]),
]
# baris tabel "Bunyi dan tekanan": (judul, narator, [contoh: (hz, kalimat)], catatan)
FITUR = [
 ('Nada 2 (naik)', '第二声，声音从低往上升。', ['钱','元','苹果'], 'Naik seperti bertanya “hah?”: 钱 qián, 元 yuán, 苹 píng.'),
 ('Nada 3 (rendah)', '第三声，声音很低。', ['买','给','两'], 'Rendah dan sedikit turun: 买 mǎi, 给 gěi, 两 liǎng, 果 guǒ.'),
 ('Nada 4 (turun)', '第四声，声音从高往下降。', ['卖','贵','太'], 'Turun tegas dan cepat: 卖 mài, 贵 guì, 太 tài, 块 kuài, 要 yào.'),
 ('Nada netral', '轻声，又短又轻。', ['多少','便宜'], 'Suku kata kedua pendek dan ringan, tanpa tanda nada: 多少 duō shao, 便宜 pián yi, 谢谢 xiè xie.'),
 ('Dua nada 3 berurutan', '两个第三声在一起，第一个读第二声。', ['水果','买'], '水果 ditulis shuǐ guǒ, diucapkan shuí guǒ; 我买 wǒ mǎi diucapkan wó mǎi. Tulisan pinyin tetap nada 3.'),
 ('g tanpa hembusan vs k berhembus', '贵，声音不送气。块，要送气。', ['贵','块'], 'Telapak tangan di depan mulut: k (块) terasa hembusan, g (贵) tidak.'),
 ('q dan bunyi ü', '钱，要送气。元，嘴唇要圆。', ['钱','元'], 'q berhembus, lidah rata; yu- pada 元 memakai bibir bulat seperti mengucap “i”.'),
 ('两 liǎng vs 二 èr', '两，不是二。', ['两','二十'], '两 liǎng berakhir -ng (nada 3); 二 èr berakhir r ringan (nada 4). Di depan penggolong dipakai 两 (两块, 两个).'),
]
FITUR_EX = {  # kalimat contoh untuk audio tiap kata contoh
 '钱': S('我 没有 钱 。'), '元': S('这个 苹果 五 元 。'), '苹果': S('我 吃 苹果 。'),
 '买': S('我 买 苹果 。'), '给': S('我 给 你 五 块 钱 。'), '两': S('我 买 两 个 苹果 。'),
 '卖': S('他 卖 水果 。'), '贵': S('这个 苹果 很 贵 。'), '太': S('太 好 了 ！'),
 '多少': S('这个 多少 钱 ？'), '便宜': S('那个 很 便宜 。'), '水果': S('苹果 是 水果 。'),
 '块': S('三 块 五 。'), '二十': S('二十 块 。'),
}

zhlib.LEX.update({'说':'shuō','觉得':'jué de'})
QS = [  # (kalimat soal, [opsi], jawaban index, jenis)
 (S('这个 苹果 一|yí 个 多少 钱 ？'), [S('三 块'), S('三 块 五'), S('五 块 三'), S('两 块')], 1, 'detail: harga disebut langsung'),
 (S('小红 说 哪个 苹果 太 贵 ？'), [S('这个'), S('那个'), S('都 太 贵'), S('都 不|bú 贵')], 0, 'detail: yang dikomentari “太贵了”'),
 (S('那个 苹果 一|yí 个 多少 钱 ？'), [S('两 块'), S('三 块 五'), S('四 块'), S('八 块')], 0, 'detail: harga kedua disebut langsung'),
 (S('小红 要 买 几 个 ？'), [S('两 个'), S('三 个'), S('四 个'), S('五 个')], 2, 'detail: jumlah disebut langsung'),
 (S('小红 要 给 王先生 多少 钱 ？'), [S('两 块'), S('八 块'), S('十四 块'), S('四 块')], 1, 'inferensi: 4 × 2 = 8 (dihitung sendiri)'),
]
QNUM = ['第一题', '第二题', '第三题', '第四题', '第五题']
