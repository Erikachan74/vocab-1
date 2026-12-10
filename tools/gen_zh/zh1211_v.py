"""Data Vocab-20 (Mandarin HSK 1, Jumat 11 Des 2026): Hobi dan Hewan Peliharaan."""
import zhlib
from zh1211_s import *

# (hz, pinyin untuk glyph, arti, kelas, kalimat, terjemahan, catatan bunyi)
V = [
 ('喜欢', 'xǐ huan', 'suka', 'kata kerja', S('我 喜欢 听 歌 。'), '{我:Aku} {喜欢:suka} {听:mendengarkan} {歌:lagu}.', 'xǐ nada 3 (rendah) + huan netral (pendek dan ringan). x- desis tipis dengan bibir tersenyum; h- hembusan dari tenggorokan. 喜欢 + kata kerja = suka melakukan sesuatu.'),
 ('爱', 'ài', 'cinta; sayang; gemar', 'kata kerja', S('我 爱 我 的 狗 。'), '{我:Aku} {爱:sayang} pada {狗:anjing}ku.', 'ài nada 4 (turun tegas), mulut terbuka seperti “ai”. 爱 lebih kuat daripada 喜欢: untuk orang dan hewan yang disayang, atau hobi yang sangat digemari.'),
 ('唱', 'chàng', 'menyanyi', 'kata kerja', S('她 在 唱 歌 。'), '{她:Dia} sedang {唱:menyanyikan} {歌:lagu}.', 'chàng nada 4. ch- lidah menggulung dengan hembusan kuat; -ang mulut terbuka lalu pangkal lidah ke belakang (-ng). Sering berpasangan: 唱歌 = bernyanyi.'),
 ('歌', 'gē', 'lagu', 'kata benda', S('这 是 小红 的 歌 。'), '{这:Ini} adalah {歌:lagu} {小红:Xiao Hong}.', 'gē nada 1 (tinggi datar). g- tanpa hembusan, -e seperti “ê” ditarik ke belakang. Bunyinya sama dengan 哥 gē (kakak laki-laki) tetapi hanzi dan konteksnya beda.'),
 ('玩', 'wán', 'bermain; bersenang-senang', 'kata kerja', S('星期天 我 想 去 玩 。'), '{星期天:Hari Minggu} {我:aku} {想:mau} pergi {玩:bermain}.', 'wán nada 2 (naik). w- bibir bulat seperti “u” lalu “an”; ujung lidah di gigi atas pada -n. Bedakan dari 晚 wǎn (malam; terlambat).'),
 ('好玩儿', 'hǎo wán r', 'seru; menyenangkan', 'kata sifat', S('今天 很 好玩儿 ！'), '{今天:Hari ini} {很:sangat} {好玩儿:seru}!', 'hǎo nada 3 + wán nada 2 + r (儿 menyatu: wánr). 好 + kata kerja = “enak/asyik untuk …”: 好玩 (asyik dimainkan), 好听, 好看.'),
 ('电影', 'diàn yǐng', 'film', 'kata benda', S('我们 去 看 电影 吧 。'), '{我们:Kita} {去:pergi} {看:menonton} {电影:film} yuk.', 'diàn nada 4 + yǐng nada 3 (rendah). d- tanpa hembusan; -ing diakhiri -ng (pangkal lidah). 电 = listrik, 影 = bayangan: “bayangan listrik”. Menonton film: 看电影.'),
 ('听', 'tīng', 'mendengarkan', 'kata kerja', S('你 喜欢 听 什么 歌 ？'), '{你:Kamu} {喜欢:suka} {听:mendengarkan} {歌:lagu} {什么:apa}?', 'tīng nada 1 (tinggi datar). t- berhembus; -ing diakhiri -ng. Bedakan dari 天 tiān (hari; langit) yang berakhiran -n.'),
 ('好听', 'hǎo tīng', 'enak didengar', 'kata sifat', S('他 唱 的 歌 很 好听 。'), '{歌:Lagu} yang {他:dia} {唱:nyanyikan} {很:sangat} {好听:enak didengar}.', 'hǎo nada 3 + tīng nada 1. Pola 好 + kata kerja: 好听 (enak didengar), 好看 (enak dilihat), 好吃 (enak dimakan). Di kalimat 好 sebelum nada 1 tetap rendah.'),
 ('狗', 'gǒu', 'anjing', 'kata benda', S('我 家 有 一|yì 只 狗 。'), 'Di {家:rumah}ku ada satu {只:ekor} {狗:anjing}.', 'gǒu nada 3 (rendah). g- tanpa hembusan (bukan k-); -ou seperti “o-u”. Bedakan dari 口 kǒu (k- berhembus).'),
 ('猫', 'māo', 'kucing', 'kata benda', S('我 的 猫 很 漂亮 。'), '{猫:Kucing}ku {很:sangat} {漂亮:cantik}.', 'māo nada 1 (tinggi datar). m- bibir rapat; -ao seperti “au”. Bedakan dari 忙 máng (sibuk) yang berakhiran -ng dan nada 2.'),
 ('只', 'zhī', 'ekor (penggolong hewan kecil)', 'penggolong', S('我 家 有 一|yì 只 猫 。'), 'Di {家:rumah}ku ada satu {只:ekor} {猫:kucing}.', '(Audio mengucap 一只 supaya terbaca zhī.) zhī nada 1. zh- lidah menggulung TANPA hembusan; -i pendek (“zr”). 只 sebagai penggolong: 一只猫, 两只狗. (只 zhǐ nada 3 = “hanya”, kata yang berbeda.)'),
 ('它', 'tā', 'ia (untuk hewan atau benda)', 'kata ganti', S('它 是 一|yì 只 猫 。'), '{它:Ia} adalah satu {只:ekor} {猫:kucing}.', 'tā nada 1, bunyinya sama dengan 他 (dia, laki-laki) dan 她 (dia, perempuan). Hanzi membedakan: 它 untuk hewan atau benda, 它们 = mereka (hewan).'),
 ('写', 'xiě', 'menulis', 'kata kerja', S('他 在 写 汉字 。'), '{他:Dia} sedang {写:menulis} {汉字:aksara Han}.', 'xiě nada 3. x- desis tipis dengan bibir tersenyum; -ie seperti “yê”. Menulis aksara: 写汉字. Bedakan dari 谢 xiè (nada 4) dalam 谢谢.'),
 ('星期天', 'xīng qī tiān', 'hari Minggu', 'kata benda waktu', S('星期天 我 在 家 看 电影 。'), '{星期天:Hari Minggu} {我:aku} di rumah {看:menonton} {电影:film}.', 'xīng nada 1, qī nada 1, tiān nada 1: tiga nada tinggi datar. -ng pada xīng, -n pada tiān. Sama artinya dengan 星期日; 星期 = pekan, jadi 星期天 = “hari ke-7 pekan”.'),
 # pendukung (4)
 ('会', 'huì', 'bisa (karena belajar); akan', 'kata kerja bantu', S('我 会 唱 歌 。'), '{我:Aku} {会:bisa} {唱:menyanyikan} {歌:lagu}.', '(pendukung) huì nada 4. h- hembusan tenggorokan; -ui diucapkan “wei”. 会 = bisa karena dipelajari (menyanyi, berenang); 能 = mampu secara kondisi.'),
 ('朋友', 'péng you', 'teman', 'kata benda', S('我 朋友 喜欢 猫 。'), '{朋友:Temanku} {喜欢:suka} {猫:kucing}.', '(pendukung) péng nada 2 (naik) + you netral. p- berhembus; -eng diakhiri -ng. 朋友 = teman; 男朋友 / 女朋友 = pacar.'),
 ('本', 'běn', 'buah (penggolong buku)', 'penggolong', S('我 有 两 本 书 。'), '{我:Aku} punya {两:dua} {本:buah} {书:buku}.', '(pendukung) běn nada 3. b- tanpa hembusan; -en diakhiri -n. 本 untuk buku dan majalah: 一本书, 两本书.'),
 ('都', 'dōu', 'semua; sama-sama', 'kata keterangan', S('我们 都 喜欢 电影 。'), '{我们:Kami} {都:semua} {喜欢:suka} {电影:film}.', '(pendukung) dōu nada 1. d- tanpa hembusan; -ou seperti “o-u”. 都 ditaruh sebelum kata kerja dan merujuk ke subjek yang jamak: 我们都…'),
]
# pasangan bunyi mirip: (judul, [(hz, pinyin, arti, kalimat) x2])
PAIRS = [
 ('写 xiě vs 谢谢 xiè xie', [('写', 'xiě', 'menulis', S('他 在 写 汉字 。')), ('谢谢', 'xiè xie', 'terima kasih', S('谢谢 你 ！'))]),
 ('只 zhī vs 知道 zhī dào', [('只', 'zhī', 'ekor (penggolong hewan)', S('我 家 有 一|yì 只 猫 。')), ('知道', 'zhī dào', 'tahu', S('我 知道 。'))]),
 ('歌 gē vs 哥哥 gē ge', [('歌', 'gē', 'lagu', S('这 是 小红 的 歌 。')), ('哥哥', 'gē ge', 'kakak laki-laki', S('他 是 我 哥哥 。'))]),
 ('玩 wán vs 晚上 wǎn shang', [('玩', 'wán', 'bermain', S('星期天 我 想 去 玩 。')), ('晚上', 'wǎn shang', 'malam', S('晚上 我 在 家 。'))]),
]
PAIR_NOTES = ['写 (xiě, nada 3) dan 谢 (xiè, nada 4) sama-sama x- dan -ie; yang beda hanya nada. Tulisan: 写汉字 (menulis aksara) vs 谢谢 (terima kasih).',
              '只 (zhī, penggolong hewan) dan 知道 (zhī dào, tahu) dimulai dengan zhī yang sama: zh- tanpa hembusan, nada 1. Konteks yang membedakan: 两只猫 vs 我知道.',
              '歌 (gē, lagu) dan 哥哥 (gē ge, kakak laki-laki) bunyinya sama: g- + e nada 1. Suku kedua ge pada 哥哥 netral dan pendek. Hanzi dan konteks yang membedakan.',
              '玩 (wán, nada 2 naik) dan 晚 (wǎn, nada 3 rendah) sama-sama w- + an; hanya nada yang beda. 玩 = bermain, 晚上 = malam hari.']
FITUR = [
 ('Nada 1 (tinggi datar)', '第一声，声音又高又平。', ['猫', '歌', '听'], 'Tinggi dan datar seperti nada panjang “aaa”: 猫 māo, 歌 gē, 听 tīng, 星期天 xīng qī tiān.'),
 ('Nada 2 (naik)', '第二声，声音从低往上升。', ['玩', '朋友'], 'Naik seperti bertanya “hah?”: 玩 wán, 朋 péng. Suara naik tegas dari rendah ke tinggi.'),
 ('Nada 3 (rendah)', '第三声，声音很低。', ['狗', '写', '喜欢'], 'Rendah dan sedikit turun lalu naik tipis: 狗 gǒu, 写 xiě, 喜 xǐ, 影 yǐng.'),
 ('Nada 4 (turun)', '第四声，声音从高往下降。', ['爱', '唱', '电影'], 'Turun tegas dan cepat: 爱 ài, 唱 chàng, 电 diàn, 会 huì.'),
 ('Nada netral', '轻声，又短又轻。', ['喜欢', '朋友'], 'Suku kata ringan dan pendek, tanpa tanda nada: 喜欢 xǐ huan, 朋友 péng you, 哥哥 gē ge.'),
 ('Dua nada 3 berurutan', '两个第三声在一起，第一个读第二声。', ['小狗', '很好'], '小狗 ditulis xiǎo gǒu, diucapkan xiáo gǒu; 很好 hěn hǎo diucapkan hén hǎo. Suku pertama naik, suku kedua tetap rendah.'),
 ('Perubahan nada 一 (yī → yì / yí)', '一只，一个，一些，一变调。', ['一只', '一个', '一些'], '一 sebelum nada 1, 2, 3 dibaca yì (一只 yì zhī, 一些 yì xiē); sebelum nada 4 dibaca yí (一个 yí ge). Tulisan pinyin dasarnya yī, tetapi di kalimat diucapkan berbeda.'),
 ('Perubahan nada 不 (bù → bú)', '不会，不要，不变调。', ['不会', '不要'], '不 (bù) berubah menjadi bú sebelum nada 4: 不会 bú huì, 不要 bú yào. Sebelum nada lain tetap bù: 不听 bù tīng.'),
 ('zh- (tanpa hembusan) vs ch- (berhembus)', '只，唱，舌头卷起来。', ['只', '唱'], 'zh- 只 zhī: lidah menggulung, lepas tanpa hembusan. ch- 唱 chàng: lidah menggulung dan lepas dengan hembusan kuat. Uji dengan selembar kertas di depan mulut: ch- menggerakkannya, zh- hampir tidak.'),
 ('Akhiran -n dan -ng', '玩，唱，听，最后的声音不一样。', ['玩', '唱', '听'], '-n: ujung lidah menyentuh gigi atas (玩 wán, 天 tiān). -ng: pangkal lidah ke belakang, mulut tetap terbuka (唱 chàng, 听 tīng, 影 yǐng).'),
]
FITUR_EX = {
 '猫': S('我 的 猫 很 漂亮 。'), '歌': S('我 喜欢 听 歌 。'), '听': S('你 喜欢 听 什么 歌 ？'),
 '玩': S('星期天 我 想 去 玩 。'), '朋友': S('我 朋友 喜欢 猫 。'),
 '狗': S('我 家 有 一|yì 只 狗 。'), '写': S('他 在 写 汉字 。'), '喜欢': S('我 喜欢 听 歌 。'),
 '爱': S('我 爱 我 的 狗 。'), '唱': S('她 在 唱 歌 。'), '电影': S('我们 去 看 电影 吧 。'),
 '小狗': S('我 有 一|yì 只 小 狗 。'), '很好': S('今天 很 好 。'),
 '一只': S('我 家 有 一|yì 只 狗 。'), '一些': S('我 有 一些 朋友 。'), '一个': S('我 有 一|yí 个 朋友 。'),
 '不要': S('请 不要 唱 歌 。'), '不会': S('我 不 会 唱 歌 。'),
 '只': S('我 家 有 一|yì 只 猫 。'),
}
# teks yang diucapkan untuk tiap contoh fitur
FITUR_SAY = {'很好': '很好。', '小狗': '小狗。', '一只': '一只。', '一个': '一个。', '一些': '一些。', '不会': '不会。', '不要': '不要。', '只': '一只。'}
# kata yang diucapkan pada audio kata tunggal (只 sendirian terbaca zhǐ oleh TTS, jadi diucapkan sebagai 一只)
SAYW = {'只': '一只'}

# tampilan pinyin untuk contoh fitur yang bukan satu kata di LEX
FITUR_PY = {'小狗': 'xiǎo gǒu → xiáo gǒu', '很好': 'hěn hǎo → hén hǎo', '一只': 'yī zhī → yì zhī', '一些': 'yī xiē → yì xiē', '一个': 'yī gè → yí ge', '不要': 'bù yào → bú yào', '不会': 'bù huì → bú huì'}
