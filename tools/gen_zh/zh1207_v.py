"""Data Vocab-12 (Mandarin HSK 1, Senin 7 Des 2026): makanan dan minuman."""
import zhlib
from zh1207_s import *

zhlib.LEX.update({'睡':'shuì','里':'lǐ','碗':'wǎn'})
del zhlib.LEX['碗']  # bukan HSK 1
zhlib.LEX.update({'我想':'wǒ xiǎng','你想':'nǐ xiǎng'})

# (hz, pinyin, arti, kelas, kalimat, terjemahan, catatan bunyi)
V = [
 ('吃','chī','makan','kata kerja', S('我们 吃 面包 。'), '{我们:Kita} {吃:makan} {面包:roti}.', 'Nada 1 (tinggi datar). ch- adalah bunyi “lidah menggulung”: ujung lidah ke langit-langit, berhembus.'),
 ('喝','hē','minum','kata kerja', S('你 喝 茶 吗 ？'), '{你:Kamu} {喝:minum} {茶:teh}?', 'Nada 1. h- terdengar dari tenggorokan; -e dibaca “ə” (bukan “e” Indonesia).'),
 ('饭','fàn','nasi; makanan (hidangan utama)','kata benda', S('妈妈 做 的 饭 很 好吃 。'), '{饭:Masakan} yang {做:dimasak} {妈妈:ibu} {很:sangat} {好吃:enak}.', 'Nada 4. f- bibir bawah menyentuh gigi atas; -an di akhir “an”.'),
 ('米饭','mǐ fàn','nasi (nasi putih)','kata benda', S('我 吃 米饭 ， 不|bù 吃 面包 。'), '{我:Aku} {吃:makan} {米饭:nasi}, {不:tidak} {吃:makan} {面包:roti}.', 'mǐ nada 3 + fàn nada 4. 米 = beras/butir nasi.'),
 ('菜','cài','lauk; sayur; hidangan','kata benda', S('这个 菜 很 好吃 。'), '{这个:Lauk} {菜:ini} {很:sangat} {好吃:enak}.', 'Nada 4. c- seperti “ts” berhembus, lidah datar (beda dari ch-).'),
 ('水','shuǐ','air','kata benda', S('杯子 里 有 水 。'), '{杯子:Gelas} {里:di dalam} {有:ada} {水:air}.', 'Nada 3. -ui dibaca “uei”: shuǐ ≈ “shwei”.'),
 ('茶','chá','teh','kata benda', S('爸爸 喜欢 喝 茶 。'), '{爸爸:Ayah} {喜欢:suka} {喝:minum} {茶:teh}.', 'Nada 2 (naik seperti bertanya “hah?”). ch- berhembus.'),
 ('好吃','hǎo chī','enak (untuk makanan)','kata sifat', S('饺子 很 好吃 。'), '{饺子:Pangsit} {很:sangat} {好吃:enak}.', 'hǎo nada 3 + chī nada 1. 好吃 hanya untuk makanan; minuman memakai 好喝.'),
 ('饭店','fàn diàn','restoran; hotel','kata benda', S('我们 去 饭店 吃 饭 。'), '{我们:Kita} {去:pergi} ke {饭店:restoran}, {吃:makan} {饭:(nasi)}.', 'Dua nada 4 berurutan: turun tegas dua kali. 店 diàn = toko/tempat.'),
 ('杯子','bēi zi','gelas; cangkir','kata benda', S('我 有 两 个 杯子 。'), '{我:Aku} {有:punya} {两:dua} {个:buah} {杯子:gelas}.', 'bēi nada 1; -zi netral (pendek dan ringan).'),
 ('面包','miàn bāo','roti','kata benda', S('早上 我 吃 面包 。'), '{早上:Pagi hari} {我:aku} {吃:makan} {面包:roti}.', 'miàn nada 4 + bāo nada 1. -ian dibaca “yen”.'),
 ('鸡蛋','jī dàn','telur ayam','kata benda', S('我 要 两 个 鸡蛋 。'), '{我:Aku} {要:mau} {两:dua} {个:butir} {鸡蛋:telur}.', 'jī nada 1 + dàn nada 4. j- tanpa hembusan, lidah rata.'),
 ('牛奶','niú nǎi','susu sapi','kata benda', S('孩子 喜欢 喝 牛奶 。'), '{孩子:Anak} {喜欢:suka} {喝:minum} {牛奶:susu}.', 'niú nada 2 + nǎi nada 3. -iu dibaca “iou”.'),
 ('饺子','jiǎo zi','pangsit (jiaozi)','kata benda', S('我 想 吃 饺子 。'), '{我:Aku} {想:ingin} {吃:makan} {饺子:pangsit}.', 'jiǎo nada 3; -zi netral. j- tanpa hembusan.'),
 ('想','xiǎng','ingin; berencana; rindu','kata kerja bantu', S('你 想 吃 什么 ？'), '{你:Kamu} {想:ingin} {吃:makan} {什么:apa}?', 'Nada 3. x- bunyi desis dengan lidah rata dan bibir tersenyum; -ang seperti “ang”.'),
 # pendukung (4)
 ('要','yào','mau; memesan','kata kerja bantu', S('我 要 一|yì 个 鸡蛋 。'), '{我:Aku} {要:mau} {一:satu} {个:butir} {鸡蛋:telur}.', '(pendukung) Nada 4. Sudah diajarkan Jumat; di sini dipakai untuk memesan.'),
 ('什么','shén me','apa','kata tanya', S('你 喝 什么 ？'), '{你:Kamu} {喝:minum} {什么:apa}?', '(pendukung) shén nada 2; me netral.'),
 ('早饭','zǎo fàn','sarapan','kata benda', S('我 早饭 吃 面包 。'), '{我:Aku} {早饭:sarapan} {吃:makan} {面包:roti}.', '(pendukung) zǎo nada 3 + fàn nada 4. Pola serupa: 午饭, 晚饭.'),
 ('晚饭','wǎn fàn','makan malam','kata benda', S('晚饭 我们 吃 饺子 吧 。'), '{晚饭:Makan malam} {我们:kita} {吃:makan} {饺子:pangsit} yuk.', '(pendukung) wǎn nada 3 + fàn nada 4.'),
]
# pasangan bunyi mirip: (judul, [(hz, pinyin, arti, kalimat) x2])
PAIRS = [
 ('水 shuǐ vs 睡 shuì', [('水','shuǐ','air', S('杯子 里 有 水 。')), ('睡','shuì','tidur', S('我 想 睡觉 。'))]),
 ('饺子 jiǎo zi vs 包子 bāo zi', [('饺子','jiǎo zi','pangsit', S('我 想 吃 饺子 。')), ('包子','bāo zi','bakpao', S('我 想 吃 包子 。'))]),
 ('吃 chī vs 七 qī', [('吃','chī','makan', S('我们 吃 面包 。')), ('七','qī','tujuh', S('我 有 七 个 杯子 。'))]),
 ('茶 chá vs 菜 cài', [('茶','chá','teh', S('爸爸 喜欢 喝 茶 。')), ('菜','cài','lauk; sayur', S('这个 菜 很 好吃 。'))]),
]
PAIR_NOTES = ['水 nada 3 (rendah), 睡 nada 4 (turun tegas). Bunyi huruf sama, arti beda total.',
              'j- (饺) tanpa hembusan dengan lidah rata, b- (包) tanpa hembusan bibir. Vokal beda: -iao vs -ao.',
              'ch- (吃) lidah menggulung dan berhembus; q- (七) lidah rata di belakang gigi bawah, berhembus. Nadanya juga beda: 吃 nada 1, 七 nada 1 (sama), jadi dengar konsonannya.',
              'Keduanya berhembus, tetapi 茶 memakai ch- (lidah menggulung, nada 2) dan 菜 memakai c- (lidah datar, nada 4).']
FITUR = [
 ('Nada 1 (tinggi datar)', '第一声，声音又高又平。', ['吃', '喝', '鸡蛋'], 'Tinggi dan datar seperti nada panjang “aaa”: 吃 chī, 喝 hē, 鸡 jī, 杯 bēi, 包 bāo.'),
 ('Nada 2 (naik)', '第二声，声音从低往上升。', ['茶', '牛奶'], 'Naik seperti bertanya “hah?”: 茶 chá, 牛 niú.'),
 ('Nada 3 (rendah)', '第三声，声音很低。', ['水', '想', '饺子'], 'Rendah dan sedikit turun lalu naik tipis: 水 shuǐ, 想 xiǎng, 饺 jiǎo, 米 mǐ.'),
 ('Nada 4 (turun)', '第四声，声音从高往下降。', ['饭', '菜', '面包'], 'Turun tegas dan cepat: 饭 fàn, 菜 cài, 面 miàn, 蛋 dàn.'),
 ('Nada netral', '轻声，又短又轻。', ['杯子', '饺子'], 'Suku kata kedua pendek dan ringan, tanpa tanda nada: 杯子 bēi zi, 饺子 jiǎo zi, 什么 shén me.'),
 ('Dua nada 3 berurutan', '两个第三声在一起，第一个读第二声。', ['我想', '你想'], '我想 ditulis wǒ xiǎng, diucapkan wó xiǎng; 你想 ditulis nǐ xiǎng, diucapkan ní xiǎng. Tulisan pinyin tetap nada 3.'),
 ('ch (menggulung) vs c (datar)', '吃，翘舌音。菜，平舌音。', ['吃', '菜', '茶'], 'ch- 吃/茶: ujung lidah naik ke langit-langit. c- 菜: ujung lidah datar di belakang gigi. Keduanya berhembus.'),
 ('j, q, x (lidah datar, bibir tersenyum)', '想，饺子，鸡蛋，舌头放平，嘴角往两边。', ['想', '饺子', '鸡蛋'], 'j- (饺, 鸡) tanpa hembusan; x- (想) desis lembut; bibir tersenyum seperti mengucap “i”.'),
]
FITUR_EX = {
 '吃': S('我们 吃 面包 。'), '喝': S('你 喝 茶 吗 ？'), '鸡蛋': S('我 要 两 个 鸡蛋 。'),
 '茶': S('爸爸 喜欢 喝 茶 。'), '牛奶': S('孩子 喜欢 喝 牛奶 。'),
 '水': S('杯子 里 有 水 。'), '想': S('你 想 吃 什么 ？'), '饺子': S('我 想 吃 饺子 。'),
 '饭': S('妈妈 做 的 饭 很 好吃 。'), '菜': S('这个 菜 很 好吃 。'), '面包': S('早上 我 吃 面包 。'),
 '杯子': S('我 有 两 个 杯子 。'),
 '我想': S('我 想 喝 水 。'), '你想': S('你 想 吃 什么 ？'),
}
