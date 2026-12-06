"""Data Listening-13 (Mandarin HSK 1, Senin 7 Des 2026): 3 cerita x 5 soal + 5 dialog singkat x 1 soal = 20 soal."""
import re
import zhlib
from zhlib import Sent
import zh1207_s
from zh1207_s import S

zhlib.LEX.update({
 '起床': 'qǐ chuáng', '口': 'kǒu', '百': 'bǎi', '十二': 'shí èr', '十': 'shí', '时间': 'shí jiān', '桌子': 'zhuō zi', '上': 'shàng', '打电话': 'dǎ diàn huà',
 '衣服': 'yī fu', '没': 'méi', '啊': 'a', '人': 'rén', '什么': 'shén me', '怎么样': 'zěn me yàng', '一样': 'yí yàng', '有点儿': 'yǒu diǎn r', '面条儿': 'miàn tiáo r',
 '吃饭': 'chī fàn', '一家': 'yì jiā', '带': 'dài', '饭钱': 'fàn qián', '小红': 'xiǎo hóng', '小明': 'xiǎo míng', '王先生': 'wáng xiān sheng', '小王': 'xiǎo wáng', '小李': 'xiǎo lǐ',
 '一起': 'yì qǐ', '里': 'lǐ', '这': 'zhè', '哪': 'nǎ', '谁': 'shéi', '几': 'jǐ', '了': 'le', '的': 'de', '好': 'hǎo', '也': 'yě',
})

# ---------- terjemahan berwarna otomatis: kata Indonesia -> warna kata Mandarin padanannya ----------
GLOSS = {
 '我': ['aku', 'saya'], '你': ['kamu'], '他': ['dia'], '她': ['dia'], '我们': ['kami', 'kita'], '他们': ['mereka'], '您': ['Anda'],
 '吃': ['makan'], '喝': ['minum'], '饭': ['nasi', 'makan', 'masakan'], '米饭': ['nasi'], '菜': ['sayur', 'lauk', 'masakan', 'hidangan'], '水': ['air'], '茶': ['teh'],
 '好吃': ['enak', 'lezat'], '饭店': ['restoran'], '杯子': ['gelas', 'cangkir'], '面包': ['roti'], '鸡蛋': ['telur'], '牛奶': ['susu'], '饺子': ['pangsit', 'jiaozi'], '包子': ['bakpao'],
 '想': ['mau', 'ingin'], '要': ['mau', 'ingin', 'minta'], '买': ['membeli', 'beli', 'membeli'], '卖': ['menjual'], '做': ['membuat', 'memasak', 'buat'], '给': ['memberi', 'beri', 'untuk'],
 '去': ['pergi'], '来': ['datang'], '在': ['di', 'ada di'], '家': ['rumah', 'keluarga'], '学校': ['sekolah'], '超市': ['supermarket'], '朋友': ['teman'], '妈妈': ['ibu'], '爸爸': ['ayah'], '哥哥': ['kakak laki-laki'],
 '起床': ['bangun'], '早饭': ['sarapan'], '晚饭': ['makan malam'], '午饭': ['makan siang'], '早上': ['pagi'], '晚上': ['malam'], '中午': ['siang'], '下午': ['sore'], '今天': ['hari ini'], '明天': ['besok'],
 '星期天': ['hari Minggu'], '点': ['jam'], '半': ['setengah', 'tiga puluh'], '钱': ['uang'], '块': ['yuan', 'kuai'], '多少': ['berapa'], '几': ['berapa'], '贵': ['mahal'], '便宜': ['murah'], '太': ['terlalu'],
 '很': ['sangat', 'cukup'], '热': ['panas'], '冷': ['dingin'], '好': ['baik', 'bagus'], '高兴': ['senang'], '漂亮': ['cantik', 'bagus'], '喜欢': ['suka'], '不': ['tidak'], '没有': ['tidak ada', 'belum', 'tidak'], '没': ['tidak'],
 '有': ['ada', 'punya'], '是': ['adalah'], '和': ['dan'], '也': ['juga'], '都': ['semua', 'semuanya'], '还': ['masih', 'juga'], '东西': ['barang'], '水果': ['buah'], '苹果': ['apel'], '个': ['buah', 'butir'], '两': ['dua'],
 '一': ['satu'], '三': ['tiga'], '四': ['empat'], '五': ['lima'], '六': ['enam'], '七': ['tujuh'], '八': ['delapan'], '九': ['sembilan'], '十': ['sepuluh'], '十二': ['dua belas'], '百': ['seratus'], '口': ['orang'],
 '什么': ['apa'], '谁': ['siapa'], '时间': ['waktu'], '请问': ['permisi'], '谢谢': ['terima kasih'], '再见': ['sampai jumpa'], '桌子': ['meja'], '上': ['di atas'], '知道': ['tahu'], '说': ['berkata', 'bilang'],
 '看': ['melihat'], '老师': ['guru'], '学生': ['pelajar'], '小明': ['Xiao Ming'], '小红': ['Xiao Hong'], '小王': ['Xiao Wang'], '小李': ['Xiao Li'], '王先生': ['Pak Wang'],
 '这个': ['ini'], '那个': ['itu'], '这': ['ini'], '打电话': ['menelepon'], '星期': ['hari'], '衣服': ['baju'], '人': ['orang'], '饭钱': ['uang makan'],
}


def auto_tr(sent, text):
    """Terjemahan Indonesia berwarna: kata Indonesia yang padanannya jelas diberi warna kata Mandarinnya."""
    spans = []
    for t in sent.toks:
        if t['punct'] or not t['col'] or t['hz'] not in GLOSS: continue
        for cand in GLOSS[t['hz']]:
            hit = None
            for m in re.finditer(r'(?<![A-Za-z])' + re.escape(cand) + r'(?![A-Za-z])', text, re.I):
                if all(m.end() <= a or m.start() >= b for a, b, _ in spans):
                    hit = m; break
            if hit:
                spans.append((hit.start(), hit.end(), t['col'])); break
    spans.sort()
    out, pos = '', 0
    for a, b, c in spans:
        out += text[pos:a] + '<span class="hw w%d">%s</span>' % (c, text[a:b]); pos = b
    return out + text[pos:]


def plain_tr(text): return text


def rich(text):
    """Teks Indonesia yang memuat hanzi: beri warna tetap pada kata kunci tema (hanya versi HTML)."""
    keys = sorted(zhlib.FIX, key=len, reverse=True)
    pat = re.compile('|'.join(re.escape(k) for k in keys))
    def rep(m): return '<span class="hw w%d">%s</span>' % (zhlib.FIX[m.group(0)], m.group(0))
    return pat.sub(rep, text)


# ---------- CERITA ----------
# (id, judul, penutur sid-key, deskripsi, [(kalimat dsl, terjemahan)])
STORIES = [
 ('s1', 'Sarapan Xiao Ming', 'l', 'Sarapan di rumah: jam bangun, makanan dan minuman kesukaan, dan telur yang tinggal dua.', [
  ('我 叫 小明 ， 是 学生 。', 'Aku bernama Xiao Ming, seorang pelajar.'),
  ('早上 七 点 ， 我 起床 ， 吃 早饭 。', 'Pagi jam tujuh aku bangun, lalu sarapan.'),
  ('我 喜欢 吃 面包 和 鸡蛋 ， 也 喜欢 喝 牛奶 。', 'Aku suka makan roti dan telur, juga suka minum susu.'),
  ('我 不 喝 茶 ， 妈妈 喜欢 喝 茶 。', 'Aku tidak minum teh, ibu suka minum teh.'),
  ('今天 早上 ， 妈妈 做 了 两 个 鸡蛋 。', 'Pagi ini ibu membuat dua butir telur.'),
  ('我 吃 了 一|yí 个 ， 爸爸 吃 了 一|yí 个 。', 'Aku makan satu butir, ayah makan satu butir.'),
  ('爸爸 说 ： “ 好吃 ！ ”', 'Ayah berkata: “Enak!”'),
  ('我 说 ： “ 我 还 想 吃 一|yí 个 ！ ”', 'Aku berkata: “Aku masih mau makan satu lagi!”'),
  ('没有 鸡蛋 了 ， 我 吃 了 面包 。', 'Telurnya sudah habis, aku makan roti.'),
 ]),
 ('s2', 'Makan malam keluarga di restoran', 'm', 'Satu keluarga empat orang makan malam di restoran: pesanan, minuman, dan uang yang dibayar ayah.', [
  ('星期天 ， 我们 一|yì 家 四 口 去 饭店 吃 晚饭 。', 'Hari Minggu, kami sekeluarga empat orang pergi ke restoran untuk makan malam.'),
  ('爸爸 想 吃 饺子 ， 妈妈 想 吃 米饭 和 菜 。', 'Ayah mau makan pangsit, ibu mau makan nasi dan sayur.'),
  ('哥哥 想 吃 面条儿 ， 我 想 吃 包子 。', 'Kakak mau makan mi, aku mau makan bakpao.'),
  ('爸爸 喝 水 ， 妈妈 喝 茶 ， 哥哥 和 我 喝 牛奶 。', 'Ayah minum air, ibu minum teh, kakak dan aku minum susu.'),
  ('这 家 饭店 的 菜 很 好吃 ， 也 有点儿 贵 。', 'Masakan restoran ini enak sekali, tetapi juga agak mahal.'),
  ('爸爸 给 了 一|yì 百 块 钱 。', 'Ayah memberikan seratus yuan.'),
  ('他 说 ： “ 太 贵 了 ！ ”', 'Dia berkata: “Terlalu mahal!”'),
 ]),
 ('s3', 'Mengundang teman makan malam', 'l', 'Hari Sabtu: belanja di supermarket, menelepon teman, dan makan malam di rumah.', [
  ('今天 是 星期 六 ， 我 想 在 家 做 晚饭 。', 'Hari ini hari Sabtu, aku mau memasak makan malam di rumah.'),
  ('下午 三 点 ， 我 去 超市 买 东西 。', 'Sore jam tiga, aku pergi ke supermarket membeli barang.'),
  ('我 买 了 菜 、 鸡蛋 和 两 个 苹果 。', 'Aku membeli sayur, telur, dan dua buah apel.'),
  ('苹果 很 便宜 ， 两 块 钱 一|yí 个 。', 'Apelnya murah, dua yuan satu buah.'),
  ('我 给 朋友 小王 打电话 ： “ 你 晚上 来 我 家 吃 饭 吧 ！ ”', 'Aku menelepon temanku Xiao Wang: “Datanglah malam ini ke rumahku untuk makan!”'),
  ('小王 说 ： “ 好 ！ 我 买 水果 和 茶 ， 去 你 家 。 ”', 'Xiao Wang berkata: “Baik! Aku beli buah dan teh, lalu ke rumahmu.”'),
  ('晚上 六 点 ， 小王 来 了 。 我们 吃 了 饭 ， 都 很 高兴 。', 'Malam jam enam, Xiao Wang datang. Kami makan, dan kami berdua senang.'),
 ]),
]

# ---------- DIALOG ----------
# (id, judul, [(kode penutur, nama dsl, kalimat dsl, terjemahan)])   m = wanita (sid 3), l = pria (sid 60)
DIALOGS = [
 ('d1', 'Teh atau air', 'Di rumah, hari yang panas.', [
  ('m', '小红', '小明 ， 你 想 喝 茶 吗 ？', 'Xiao Ming, kamu mau minum teh?'),
  ('l', '小明', '不 想 ， 我 想 喝 水 。 今天 很 热 。', 'Tidak, aku mau minum air. Hari ini panas.'),
  ('m', '小红', '好 ， 给 你 水 。', 'Baik, ini air untukmu.'),
 ]),
 ('d2', 'Harga roti', 'Di toko, menanyakan harga.', [
  ('m', '小红', '请问 ， 这个 面包 多少 钱 ？', 'Permisi, roti ini berapa harganya?'),
  ('l', '王先生', '五 块 一|yí 个 。', 'Lima yuan satu buah.'),
  ('m', '小红', '太 贵 了 。 谢谢 ， 再见 ！', 'Terlalu mahal. Terima kasih, sampai jumpa!'),
 ]),
 ('d3', 'Rencana hari Minggu', 'Dua teman membuat janji.', [
  ('l', '小明', '星期天 你 有 时间 吗 ？', 'Hari Minggu kamu ada waktu?'),
  ('m', '小红', '有 。 怎么样 ？', 'Ada. Kenapa?'),
  ('l', '小明', '我们 去 饭店 吃 饺子 吧 。', 'Ayo kita ke restoran makan pangsit.'),
  ('m', '小红', '好 ！ 谢谢 你 。', 'Baik! Terima kasih ya.'),
 ]),
 ('d4', 'Nasi di meja', 'Ibu dan anak di rumah.', [
  ('m', '妈妈', '你 吃 饭 了 吗 ？', 'Kamu sudah makan?'),
  ('l', '小明', '还 没有 。', 'Belum.'),
  ('m', '妈妈', '米饭 和 菜 在 桌子 上 。', 'Nasi dan sayur ada di atas meja.'),
  ('l', '小明', '好 ， 谢谢 妈妈 ！', 'Baik, terima kasih, Bu!'),
 ]),
 ('d5', 'Gelas baru', 'Memuji gelas teman.', [
  ('m', '小红', '你 的 杯子 很 漂亮 ！', 'Gelasmu bagus sekali!'),
  ('l', '小明', '谢谢 ， 我 妈妈 给 我 买 了 这个 杯子 。', 'Terima kasih, ibuku membelikanku gelas ini.'),
  ('m', '小红', '多少 钱 ？', 'Berapa harganya?'),
  ('l', '小明', '我 不 知道 。', 'Aku tidak tahu.'),
 ]),
]

# ---------- SOAL ----------
# tiap soal: dict(q, opts, ans, kind, why[4]=(alasan, contoh dsl, contoh tr), right, ex2=(dsl,tr), tips[2])
Q = []


def q(qd, opts, ans, kind, why, right, ex2, tips):
    Q.append(dict(q=qd, opts=opts, ans=ans, kind=kind, why=why, right=right, ex2=ex2, tips=tips))


# ===== Cerita 1 (S1-1 .. S1-5)
q('小明 早上 几 点 起床 ？', ['六 点', '七 点', '八 点', '七 点 半'], 1, 'tersurat: jam bangun',
  [('六点 (liù diǎn) = jam 6. Di cerita tidak ada jam 6; yang disebut 七点 (jam 7).', '妈妈 六 点 做 饭 。', 'Ibu memasak jam enam.'),
   ('Benar. Xiao Ming berkata “早上七点，我起床”.', '我 七 点 吃 早饭 。', 'Aku sarapan jam tujuh.'),
   ('八点 (bā diǎn) = jam 8. Jam 8 tidak disebut di cerita.', '我 八 点 去 学校 。', 'Aku pergi ke sekolah jam delapan.'),
   ('七点半 (qī diǎn bàn) = 7.30. Cerita hanya menyebut 七点 (7.00), tanpa 半 (setengah).', '我们 七 点 半 吃 饭 。', 'Kami makan jam setengah delapan (7.30).')],
  'Xiao Ming berkata “早上七点，我起床，吃早饭” (Zǎo shang qī diǎn, wǒ qǐ chuáng, chī zǎo fàn) = pagi jam tujuh aku bangun, lalu sarapan. Jawaban benar: B.',
  ('你 几 点 起床 ？', 'Kamu bangun jam berapa?'),
  ['Soal jam: dengarkan angka + 点. 七点 (7.00) tidak sama dengan 七点半 (7.30).', '起床 = bangun tidur; kata tanya jam = 几点.'])
q('小明 喜欢 吃 什么 ？', ['米饭 和 菜', '饺子 和 包子', '面包 和 鸡蛋', '面包 和 茶'], 2, 'tersurat: makanan kesukaan',
  [('米饭和菜 (mǐ fàn hé cài) = nasi dan sayur. Itu tidak disebut di cerita Xiao Ming.', '妈妈 想 吃 米饭 和 菜 。', 'Ibu mau makan nasi dan sayur.'),
   ('饺子和包子 (jiǎo zi hé bāo zi) = pangsit dan bakpao. Tidak ada di cerita sarapan ini.', '我 想 吃 饺子 和 包子 。', 'Aku mau makan pangsit dan bakpao.'),
   ('Benar. Xiao Ming berkata “我喜欢吃面包和鸡蛋”.', '我 喜欢 吃 面包 和 鸡蛋 。', 'Aku suka makan roti dan telur.'),
   ('面包和茶 (miàn bāo hé chá): roti memang benar, tetapi 茶 (teh) ia tidak minum; teh kesukaan ibunya.', '妈妈 喜欢 喝 茶 。', 'Ibu suka minum teh.')],
  'Xiao Ming berkata “我喜欢吃面包和鸡蛋，也喜欢喝牛奶” (Wǒ xǐ huan chī miàn bāo hé jī dàn, yě xǐ huan hē niú nǎi) = aku suka makan roti dan telur, juga suka minum susu. Jawaban benar: C.',
  ('你 喜欢 吃 什么 ？', 'Kamu suka makan apa?'),
  ['喜欢 + kata kerja = suka melakukan sesuatu. Dengar kata sesudah 吃 (makan) dan 喝 (minum) secara terpisah.', 'Awas jebakan: 茶 disebut, tetapi sebagai kesukaan ibu, bukan Xiao Ming.'])
q('谁 喜欢 喝 茶 ？', ['小明', '妈妈', '爸爸', '小明 和 爸爸'], 1, 'tersurat: siapa suka teh',
  [('小明 (Xiao Ming) justru berkata “我不喝茶” (aku tidak minum teh).', '我 不 喝 茶 。', 'Aku tidak minum teh.'),
   ('Benar. Cerita berkata “妈妈喜欢喝茶”.', '妈妈 喜欢 喝 茶 。', 'Ibu suka minum teh.'),
   ('爸爸 (ayah) hanya disebut makan telur dan berkata 好吃. Minum teh tidak disebut untuk ayah.', '爸爸 吃 了 一|yí 个 鸡蛋 。', 'Ayah makan satu butir telur.'),
   ('小明和爸爸: Xiao Ming tidak minum teh, jadi pilihan ini salah.', '我们 都 喝 水 。', 'Kami semua minum air.')],
  'Cerita berkata “我不喝茶，妈妈喜欢喝茶” (Wǒ bù hē chá, mā ma xǐ huan hē chá) = aku tidak minum teh, ibu suka minum teh. Jawaban benar: B.',
  ('谁 喜欢 喝 茶 ？', 'Siapa yang suka minum teh?'),
  ['Soal “siapa”: catat nama dan kata kerjanya. Di sini ada dua orang dengan jawaban berlawanan (不喝 vs 喜欢喝).', '不 + kata kerja = tidak melakukan; tidak sama dengan suka.'])
q('妈妈 吃 鸡蛋 了 吗 ？', ['吃 了', '没 吃', '吃 了 两 个', '不 知道'], 1, 'tersirat: hitung jumlah telur',
  [('吃了 (chī le) = sudah makan. Tidak ada kalimat yang menyebut ibu makan telur.', '我 吃 了 面包 。', 'Aku sudah makan roti.'),
   ('Benar (tersirat). Ibu membuat 两个鸡蛋; Xiao Ming makan 一个, ayah makan 一个. Dua butir sudah habis, jadi ibu tidak makan telur. Tidak ada kalimat “ibu tidak makan”, kamu harus menghitung.', '我 没 吃 面包 。', 'Aku tidak makan roti.'),
   ('吃了两个 (chī le liǎng gè) = makan dua butir. Dua butir itu dimakan oleh Xiao Ming dan ayah, satu-satu.', '我 吃 了 两 个 苹果 。', 'Aku makan dua buah apel.'),
   ('不知道 (bù zhī dào) = tidak tahu. Bisa dihitung dari cerita, jadi jawabannya bisa dipastikan.', '我 不 知道 。', 'Aku tidak tahu.')],
  '2 butir telur − 1 (Xiao Ming) − 1 (ayah) = 0, lalu cerita berkata “没有鸡蛋了” (méi yǒu jī dàn le) = telurnya habis. Jadi ibu tidak makan telur. Jawaban benar: B.',
  ('妈妈 没 吃 鸡蛋 。', 'Ibu tidak makan telur.'),
  ['Soal tersirat: kumpulkan angka (两个, 一个, 一个) lalu hitung sisanya.', '没有 ... 了 = “sudah tidak ada”; menandakan jumlahnya habis.'])
q('小明 觉得 鸡蛋 好吃 吗 ？', ['好吃', '不 好吃', '不 想 吃', '不 知道'], 0, 'tersirat: kesan dari ucapan',
  [('Benar (tersirat). Ia tidak berkata “鸡蛋好吃” langsung, tetapi berkata “我还想吃一个！” = aku masih mau satu lagi. Orang yang minta tambah biasanya menganggap makanannya enak.', '这个 菜 很 好吃 。', 'Masakan ini enak sekali.'),
   ('不好吃 (bù hǎo chī) = tidak enak. Kalau tidak enak, ia tidak akan minta tambah.', '那个 面包 不 好吃 。', 'Roti itu tidak enak.'),
   ('不想吃 (bù xiǎng chī) = tidak mau makan. Salah: ia berkata 我还想吃一个 (masih mau makan satu lagi).', '我 不 想 吃 面包 。', 'Aku tidak mau makan roti.'),
   ('不知道 (bù zhī dào) = tidak tahu. Bisa disimpulkan dari ucapannya, jadi jawabannya bisa dipastikan.', '我 不 知道 。', 'Aku tidak tahu.')],
  'Xiao Ming berkata “我还想吃一个！” (Wǒ hái xiǎng chī yí gè!) = aku masih mau makan satu lagi. Itu tanda ia menganggap telurnya enak. Jawaban benar: A.',
  ('我 还 想 吃 一|yí 个 。', 'Aku masih mau makan satu lagi.'),
  ['Soal tersirat: tanyakan “apa yang ia lakukan?” (minta tambah), lalu simpulkan perasaannya.', '还 + 想 + kata kerja = “masih ingin …”.'])

# ===== Cerita 2
q('他们 什么 时候 去 饭店 ？', ['星期天 晚上', '星期天 中午', '明天 晚上', '今天 早上'], 0, 'tersurat: waktu makan',
  [('Benar. Cerita berkata “星期天，我们一家四口去饭店吃晚饭”. 晚饭 = makan malam.', '星期天 晚上 我们 吃 饭 。', 'Hari Minggu malam kami makan.'),
   ('星期天中午 (xīng qī tiān zhōng wǔ) = Minggu siang. Yang disebut 晚饭 (makan malam), bukan 午饭 (makan siang).', '星期天 中午 我 在 家 。', 'Hari Minggu siang aku ada di rumah.'),
   ('明天晚上 (míng tiān wǎn shang) = besok malam. Cerita tidak menyebut 明天; harinya 星期天.', '明天 晚上 我 去 朋友 家 。', 'Besok malam aku ke rumah teman.'),
   ('今天早上 (jīn tiān zǎo shang) = pagi ini. Itu waktu sarapan; yang mereka makan adalah 晚饭.', '今天 早上 我 吃 面包 。', 'Pagi ini aku makan roti.')],
  'Cerita berkata “星期天，我们一家四口去饭店吃晚饭” (Xīng qī tiān, wǒ men yì jiā sì kǒu qù fàn diàn chī wǎn fàn) = hari Minggu, kami sekeluarga empat orang pergi ke restoran untuk makan malam. Jawaban benar: A.',
  ('我们 去 饭店 吃 晚饭 。', 'Kami pergi ke restoran untuk makan malam.'),
  ['早饭 = sarapan, 午饭 = makan siang, 晚饭 = makan malam. Dengar kata sebelum 饭.', '星期天 = hari Minggu; kata waktu biasanya muncul di awal kalimat.'])
q('哥哥 想 吃 什么 ？', ['饺子', '包子', '面条儿', '米饭'], 2, 'tersurat: pesanan kakak',
  [('饺子 (jiǎo zi) = pangsit. Itu pesanan ayah, bukan kakak.', '爸爸 想 吃 饺子 。', 'Ayah mau makan pangsit.'),
   ('包子 (bāo zi) = bakpao. Itu pesanan si pencerita (Xiao Hong).', '我 想 吃 包子 。', 'Aku mau makan bakpao.'),
   ('Benar. Cerita berkata “哥哥想吃面条儿”.', '哥哥 想 吃 面条儿 。', 'Kakak mau makan mi.'),
   ('米饭 (mǐ fàn) = nasi. Itu pesanan ibu (bersama sayur).', '妈妈 想 吃 米饭 。', 'Ibu mau makan nasi.')],
  'Cerita berkata “哥哥想吃面条儿，我想吃包子” (Gē ge xiǎng chī miàn tiáor, wǒ xiǎng chī bāo zi) = kakak mau makan mi, aku mau makan bakpao. Jawaban benar: C.',
  ('哥哥 想 吃 什么 ？', 'Kakak mau makan apa?'),
  ['Ada empat orang dengan empat pesanan: pasangkan tiap nama dengan makanannya sambil mendengar.', '想 + 吃 + makanan = “ingin makan …”.'])
q('小红 喝 什么 ？', ['水', '茶', '牛奶', '苹果'], 2, 'tersurat: minuman si pencerita',
  [('水 (shuǐ) = air. Itu minuman ayah.', '爸爸 喝 水 。', 'Ayah minum air.'),
   ('茶 (chá) = teh. Itu minuman ibu.', '妈妈 喝 茶 。', 'Ibu minum teh.'),
   ('Benar. Cerita berkata “哥哥和我喝牛奶” (kakak dan aku minum susu); 我 = Xiao Hong.', '我 喝 牛奶 。', 'Aku minum susu.'),
   ('苹果 (píng guǒ) = apel. Itu buah, bukan minuman, dan tidak disebut.', '我 想 吃 苹果 。', 'Aku mau makan apel.')],
  'Cerita berkata “爸爸喝水，妈妈喝茶，哥哥和我喝牛奶” (Bà ba hē shuǐ, mā ma hē chá, gē ge hé wǒ hē niú nǎi) = ayah minum air, ibu minum teh, kakak dan aku minum susu. Jawaban benar: C.',
  ('哥哥 和 我 喝 牛奶 。', 'Kakak dan aku minum susu.'),
  ['“我” di cerita ini adalah Xiao Hong sendiri; 哥哥和我 = kakak dan aku.', '喝 dipakai untuk minuman, 吃 untuk makanan (苹果 tidak bisa dengan 喝).'])
q('谁 没有 喝 牛奶 ？', ['爸爸 和 妈妈', '哥哥 和 小红', '爸爸 和 哥哥', '妈妈 和 小红'], 0, 'tersirat: siapa yang sisa',
  [('Benar (tersirat). Yang minum susu: 哥哥 dan 我 (Xiao Hong). Sisanya, 爸爸 (air) dan 妈妈 (teh), tidak minum susu. Cerita tidak berkata “ayah dan ibu tidak minum susu”, kamu harus menyimpulkan.', '爸爸 和 妈妈 没有 喝 茶 。', 'Ayah dan ibu tidak minum teh.'),
   ('哥哥和小红 (gē ge hé xiǎo hóng) justru yang minum susu, jadi mereka bukan jawabannya.', '哥哥 和 我 都 喝 水 。', 'Kakak dan aku sama-sama minum air.'),
   ('爸爸和哥哥: kakak minum susu, jadi pilihan ini salah. Hanya ayah yang tidak.', '爸爸 和 哥哥 在 饭店 。', 'Ayah dan kakak ada di restoran.'),
   ('妈妈和小红: Xiao Hong minum susu, jadi pilihan ini salah. Hanya ibu yang tidak.', '妈妈 和 我 喝 茶 。', 'Ibu dan aku minum teh.')],
  'Yang minum 牛奶 (susu): 哥哥 dan 我. Sisanya 爸爸 (喝水) dan 妈妈 (喝茶) tidak minum susu. Jawaban benar: A.',
  ('爸爸 没有 喝 牛奶 ， 喝 水 。', 'Ayah tidak minum susu, ia minum air.'),
  ['Soal “siapa yang tidak”: tulis dulu siapa yang IYA, lalu ambil sisanya.', '没有 + kata kerja = tidak (melakukan/belum melakukan) sesuatu.'])
q('爸爸 给 了 一|yì 百 块 钱 ， 是 什么 钱 ？', ['吃饭 的 钱', '买 衣服 的 钱', '给 哥哥 的 钱', '买 水果 的 钱'], 0, 'tersirat: tujuan uang',
  [('Benar (tersirat). Mereka ada di restoran dan baru selesai makan; ayah bilang “太贵了”. Uang seratus yuan itu dipakai membayar makanan, walau tidak ada kalimat “bayar makan”.', '这 是 饭钱 。', 'Ini uang makan.'),
   ('买衣服的钱 (mǎi yī fu de qián) = uang untuk beli baju. Mereka di restoran, tidak ada toko baju.', '我 想 买 衣服 。', 'Aku mau membeli baju.'),
   ('给哥哥的钱 (gěi gē ge de qián) = uang untuk kakak. Tidak ada kalimat tentang memberi uang ke kakak.', '我 给 哥哥 五 块 钱 。', 'Aku memberi kakak lima yuan.'),
   ('买水果的钱 (mǎi shuǐ guǒ de qián) = uang untuk beli buah. Di restoran tidak ada pembelian buah.', '我们 去 超市 买 水果 。', 'Kami pergi ke supermarket membeli buah.')],
  'Konteksnya restoran: mereka makan malam, lalu 爸爸给了一百块钱, dan berkata “太贵了”. Jadi itu uang makan. Jawaban benar: A.',
  ('这个 饭店 太 贵 了 。', 'Restoran ini terlalu mahal.'),
  ['Soal tersirat: gabungkan tempat (饭店), kegiatan (吃饭), dan ucapan (太贵了).', '一百 (yì bǎi) = 100; 百 = ratusan.'])

# ===== Cerita 3
q('他 什么 时候 去 超市 ？', ['上午 九 点', '中午 十二 点', '下午 三 点', '晚上 六 点'], 2, 'tersurat: waktu ke supermarket',
  [('上午九点 (shàng wǔ jiǔ diǎn) = pagi jam 9. Cerita tidak menyebutnya; ke supermarket jam 3 sore.', '我 上午 九 点 在 学校 。', 'Pagi jam sembilan aku di sekolah.'),
   ('中午十二点 (zhōng wǔ shí èr diǎn) = siang jam 12. Tidak disebut di cerita.', '中午 十二 点 我们 吃 饭 。', 'Siang jam dua belas kami makan.'),
   ('Benar. Cerita berkata “下午三点，我去超市买东西”.', '下午 三 点 我 去 学校 。', 'Sore jam tiga aku pergi ke sekolah.'),
   ('晚上六点 (wǎn shang liù diǎn) = malam jam 6. Itu waktu Xiao Wang datang, bukan waktu ke supermarket.', '晚上 六 点 小王 来 了 。', 'Malam jam enam Xiao Wang datang.')],
  'Cerita berkata “下午三点，我去超市买东西” (Xià wǔ sān diǎn, wǒ qù chāo shì mǎi dōng xi) = sore jam tiga, aku pergi ke supermarket membeli barang. Jawaban benar: C.',
  ('下午 我 去 超市 。', 'Sore aku pergi ke supermarket.'),
  ['Ada dua jam di cerita (三点 dan 六点): cocokkan masing-masing dengan kegiatannya.', '下午 = sore; 晚上 = malam; 上午 = pagi menjelang siang.'])
q('苹果 多少 钱 一|yí 个 ？', ['一 块', '两 块', '三 块', '五 块'], 1, 'tersurat: harga apel',
  [('一块 (yí kuài) = 1 yuan. Harga di cerita 两块 (2 yuan).', '这个 一|yí 块 钱 。', 'Ini satu yuan.'),
   ('Benar. Cerita berkata “苹果很便宜，两块钱一个”. Di depan 块 dipakai 两, bukan 二.', '苹果 两 块 钱 一|yí 个 。', 'Apel dua yuan satu buah.'),
   ('三块 (sān kuài) = 3 yuan. Angka 三 hanya muncul sebagai jam (下午三点).', '这个 三 块 钱 。', 'Ini tiga yuan.'),
   ('五块 (wǔ kuài) = 5 yuan. Tidak ada harga 5 yuan di cerita.', '面包 五 块 钱 一|yí 个 。', 'Roti lima yuan satu buah.')],
  'Cerita berkata “苹果很便宜，两块钱一个” (Píng guǒ hěn pián yi, liǎng kuài qián yí gè) = apelnya murah, dua yuan satu buah. Jawaban benar: B.',
  ('苹果 很 便宜 。', 'Apelnya murah.'),
  ['Awas angka lain: 三 (jam 3) dan 两个 (dua buah apel) muncul juga. Pilih angka yang diikuti 块.', '两 dipakai di depan 块 dan 个.'])
q('小王 说 他 买 什么 ？', ['菜 和 鸡蛋', '水果 和 茶', '米饭 和 水', '面包 和 牛奶'], 1, 'tersurat: yang dibawa teman',
  [('菜和鸡蛋 (cài hé jī dàn) = sayur dan telur. Itu yang dibeli si pencerita, bukan Xiao Wang.', '我 买 了 菜 和 鸡蛋 。', 'Aku membeli sayur dan telur.'),
   ('Benar. Xiao Wang berkata “我买水果和茶，去你家”.', '我 买 水果 和 茶 。', 'Aku membeli buah dan teh.'),
   ('米饭和水 (mǐ fàn hé shuǐ) = nasi dan air. Tidak disebut di cerita.', '我 想 吃 米饭 ， 喝 水 。', 'Aku mau makan nasi, minum air.'),
   ('面包和牛奶 (miàn bāo hé niú nǎi) = roti dan susu. Itu menu sarapan di cerita lain, tidak ada di sini.', '我 吃 面包 ， 喝 牛奶 。', 'Aku makan roti, minum susu.')],
  'Xiao Wang berkata “好！我买水果和茶，去你家” (Hǎo! Wǒ mǎi shuǐ guǒ hé chá, qù nǐ jiā) = baik! aku beli buah dan teh, lalu ke rumahmu. Jawaban benar: B.',
  ('我 买 水果 ， 去 你 家 。', 'Aku beli buah, lalu ke rumahmu.'),
  ['Dua orang membeli barang yang berbeda: tulis siapa membeli apa.', '去 + tempat = pergi ke; 你家 = rumahmu.'])
q('晚上 他们 有 什么 水果 ？', ['没有 水果', '苹果', '小王 买 的 水果', '苹果 和 小王 买 的 水果'], 3, 'tersirat: gabungan dua sumber',
  [('没有水果 (méi yǒu shuǐ guǒ) = tidak ada buah. Salah: ada apel dan buah dari Xiao Wang.', '家 里 没有 水果 。', 'Di rumah tidak ada buah.'),
   ('苹果 saja kurang lengkap: Xiao Wang juga membawa 水果, jadi bukan hanya apel.', '我 买 了 两 个 苹果 。', 'Aku membeli dua buah apel.'),
   ('小王买的水果 saja kurang lengkap: tuan rumah juga membeli dua apel.', '小王 买 水果 。', 'Xiao Wang membeli buah.'),
   ('Benar (tersirat). Si pencerita membeli 两个苹果, dan Xiao Wang membeli 水果. Dua-duanya ada di malam itu, tetapi cerita tidak menyebutkannya sekaligus.', '我们 有 苹果 ， 也 有 水果 。', 'Kami ada apel, dan juga ada buah.')],
  'Si pencerita membeli 两个苹果, dan Xiao Wang berkata “我买水果”. Keduanya ada di malam itu. Jawaban benar: D.',
  ('我 买 了 苹果 ， 小王 也 买 了 水果 。', 'Aku membeli apel, Xiao Wang juga membeli buah.'),
  ['Soal tersirat: kadang jawabannya gabungan dua kalimat yang terpisah di cerita.', '也 = juga; menambah sesuatu yang sama.'])
q('晚上 在 小李 家 吃 饭 的 有 几 个 人 ？', ['一 个', '两 个', '三 个', '四 个'], 1, 'tersirat: hitung orang',
  [('一个 (yí gè) = satu orang. Salah: ada tuan rumah dan temannya.', '家 里 有 一|yí 个 人 。', 'Di rumah ada satu orang.'),
   ('Benar (tersirat). Yang makan: 我 (Xiao Li) dan 小王. Cerita berkata “我们吃了饭” (kami makan), dan “都很高兴” (keduanya senang). Jumlah “dua” tidak diucapkan, kamu harus menghitung.', '我们 两 个 人 吃 饭 。', 'Kami berdua makan.'),
   ('三个 (sān gè) = tiga orang. Tidak ada orang ketiga di cerita.', '我 家 有 三 个 人 。', 'Di rumahku ada tiga orang.'),
   ('四个 (sì gè) = empat orang. Tidak ada empat orang; itu jumlah keluarga di cerita lain.', '我 家 有 四 口 人 。', 'Keluargaku ada empat orang.')],
  'Yang makan di rumah Xiao Li: 我 (Xiao Li) dan 小王. Jadi dua orang. Jawaban benar: B.',
  ('我们 两 个 人 都 很 高兴 。', 'Kami berdua sama-sama senang.'),
  ['Soal “berapa orang”: hitung tokoh yang disebut (Xiao Li dan Xiao Wang), jangan tambahkan orang yang tidak ada.', '我们 + 都 = “kami semua”; di sini dua orang.'])

# ===== Dialog 1-5 (satu soal per dialog)
q('小明 想 喝 什么 ？', ['茶', '水', '牛奶', '什么 都 不 想 喝'], 1, 'tersurat: dialog 1',
  [('茶 (chá) = teh. Xiao Hong menawarkan teh, tetapi Xiao Ming menolak: “不想”.', '妈妈 喜欢 喝 茶 。', 'Ibu suka minum teh.'),
   ('Benar. Xiao Ming berkata “不想，我想喝水” (tidak, aku mau minum air).', '我 想 喝 水 。', 'Aku mau minum air.'),
   ('牛奶 (niú nǎi) = susu. Tidak disebut di dialog ini.', '我 喜欢 喝 牛奶 。', 'Aku suka minum susu.'),
   ('Ia tidak menolak semuanya; ia hanya menolak teh dan berkata 想喝水 (mau minum air).', '我 什么 都 不 想 吃 。', 'Aku tidak mau makan apa-apa.')],
  'Xiao Ming berkata “不想，我想喝水。今天很热” (Bù xiǎng, wǒ xiǎng hē shuǐ. Jīn tiān hěn rè) = tidak, aku mau minum air. Hari ini panas. Jawaban benar: B.',
  ('今天 很 热 ， 我 想 喝 水 。', 'Hari ini panas, aku mau minum air.'),
  ['Dialog pendek: dengar kata yang ditolak (茶) dan yang diminta (水).', '什么 都 不 + kata kerja = tidak … apa pun.'])
q('小红 买 面包 了 吗 ？', ['买 了 一 个', '买 了 两 个', '没 买', '不 知道'], 2, 'tersirat: tidak jadi beli',
  [('买了一个 (mǎi le yí gè) = membeli satu. Tidak ada kalimat membeli; ia malah berkata “太贵了” lalu pamit.', '我 买 了 一|yí 个 苹果 。', 'Aku membeli satu buah apel.'),
   ('买了两个 (mǎi le liǎng gè) = membeli dua. Tidak ada pembelian di dialog ini.', '我 买 了 两 个 面包 。', 'Aku membeli dua buah roti.'),
   ('Benar (tersirat). Xiao Hong berkata “太贵了。谢谢，再见！” Ia tidak berkata “aku tidak beli”, tetapi menganggap harganya terlalu mahal lalu pergi, artinya tidak jadi membeli.', '我 没 买 苹果 。', 'Aku tidak membeli apel.'),
   ('不知道 (bù zhī dào) = tidak tahu. Bisa disimpulkan dari “太贵了” dan “再见”.', '我 不 知道 。', 'Aku tidak tahu.')],
  'Xiao Hong berkata “太贵了。谢谢，再见！” (Tài guì le. Xiè xie, zài jiàn!). Harganya terlalu mahal, lalu ia pamit tanpa membeli. Jawaban benar: C.',
  ('太 贵 了 ， 我 不 买 。', 'Terlalu mahal, aku tidak beli.'),
  ['Soal tersirat: pembeli yang bilang 太贵了 lalu 再见 biasanya tidak membeli.', '没 + kata kerja = tidak/belum melakukan (di sini: tidak membeli).'])
q('他们 星期天 想 做 什么 ？', ['去 学校', '去 饭店 吃 饺子', '在 家 做 饭', '去 超市 买 东西'], 1, 'tersurat: rencana Minggu',
  [('去学校 (qù xué xiào) = pergi ke sekolah. Tidak disebut di dialog.', '我 去 学校 。', 'Aku pergi ke sekolah.'),
   ('Benar. Xiao Ming berkata “我们去饭店吃饺子吧”, dan Xiao Hong setuju “好”.', '我们 去 饭店 吧 。', 'Ayo kita pergi ke restoran.'),
   ('在家做饭 (zài jiā zuò fàn) = memasak di rumah. Mereka justru pergi ke restoran.', '妈妈 在 家 做 饭 。', 'Ibu memasak di rumah.'),
   ('去超市买东西 (qù chāo shì mǎi dōng xi) = ke supermarket membeli barang. Tidak ada di dialog.', '我 去 超市 买 东西 。', 'Aku pergi ke supermarket membeli barang.')],
  'Xiao Ming berkata “我们去饭店吃饺子吧” (Wǒ men qù fàn diàn chī jiǎo zi ba) = ayo kita ke restoran makan pangsit. Xiao Hong menjawab “好！” (baik). Jawaban benar: B.',
  ('我们 吃 饺子 吧 。', 'Ayo kita makan pangsit.'),
  ['吧 di akhir kalimat = ajakan atau saran (“… yuk”).', '有 + 时间 吗 = “apakah ada waktu?”, kalimat pembuka janji.'])
q('妈妈 做 饭 了 吗 ？', ['做 了', '没 做', '在 做', '不 知道'], 0, 'tersirat: nasi sudah ada',
  [('Benar (tersirat). Ibu berkata “米饭和菜在桌子上” (nasi dan sayur ada di atas meja). Berarti makanannya sudah matang. Tidak ada kalimat “aku sudah masak”.', '我 做 了 饭 。', 'Aku sudah memasak.'),
   ('没做 (méi zuò) = tidak masak. Salah: nasi dan sayur sudah ada di meja.', '我 没 做 饭 。', 'Aku tidak memasak.'),
   ('在做 (zài zuò) = sedang masak. Salah: makanan sudah ada di meja, bukan sedang dimasak.', '妈妈 在 做 饭 。', 'Ibu sedang memasak.'),
   ('不知道 (bù zhī dào) = tidak tahu. Bisa disimpulkan dari “在桌子上”.', '我 不 知道 。', 'Aku tidak tahu.')],
  'Ibu berkata “米饭和菜在桌子上” (Mǐ fàn hé cài zài zhuō zi shàng). Nasi dan sayur sudah di atas meja, jadi ibu sudah memasak. Jawaban benar: A.',
  ('米饭 在 桌子 上 。', 'Nasinya ada di atas meja.'),
  ['在 + tempat + 上 = berada di atas ... Kata benda sudah di meja berarti sudah siap.', '还 没有 = belum (anak itu belum makan); 了 = sudah.'])
q('谁 买 了 杯子 ？', ['小红', '小明', '小明 的 妈妈', '小红 的 朋友'], 2, 'tersurat: pembeli gelas',
  [('小红 (Xiao Hong) justru yang memuji gelasnya (“你的杯子很漂亮”), bukan yang membeli.', '小红 的 杯子 很 漂亮 。', 'Gelas Xiao Hong cantik.'),
   ('小明 (Xiao Ming) adalah pemilik gelas, tetapi ia berkata ibunya yang membelikan.', '我 的 杯子 很 好看 。', 'Gelasku bagus.'),
   ('Benar. Xiao Ming berkata “我妈妈给我买了这个杯子” (ibuku membelikanku gelas ini).', '妈妈 给 我 买 了 水果 。', 'Ibu membelikanku buah.'),
   ('小红的朋友 (xiǎo hóng de péng you) = teman Xiao Hong. Tidak disebut di dialog.', '小红 的 朋友 在 学校 。', 'Teman Xiao Hong ada di sekolah.')],
  'Xiao Ming berkata “谢谢，我妈妈给我买了这个杯子” (Xiè xie, wǒ mā ma gěi wǒ mǎi le zhè ge bēi zi) = terima kasih, ibuku membelikanku gelas ini. Jawaban benar: C.',
  ('妈妈 给 我 买 了 一|yí 个 杯子 。', 'Ibu membelikanku sebuah gelas.'),
  ['给 + orang + 买 = membelikan untuk seseorang. Pembeli = subjek (妈妈), penerima = sesudah 给 (我).', '的 menghubungkan pemilik dan benda: 小明的妈妈 = ibu Xiao Ming.'])

assert len(Q) == 20, len(Q)
# kelompok soal ke kartu: 3 cerita (5 soal) + 5 dialog (1 soal)
GROUPS = [('s1', Q[0:5]), ('s2', Q[5:10]), ('s3', Q[10:15])] + [('d%d' % (i + 1), [Q[15 + i]]) for i in range(5)]
