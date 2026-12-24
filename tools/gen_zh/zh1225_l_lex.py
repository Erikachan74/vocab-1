"""Leksikon, GLOSS, terjemahan berwarna Listening-41 (Mandarin HSK 1, Jumat 25 Des 2026): Jalan-jalan: Tiket, Hotel, dan Oleh-oleh."""
import re
import zhlib
from zhlib import Sent
from zh1211_l_lex import GLOSS, auto_tr, rich
from zh1209_s import disp
import zh1224_l_lex  # LEX + GLOSS dasar (kumulatif)

zhlib.LEX.update({'里': 'lǐ', '哪': 'nǎ', '你好': 'nǐ hǎo', '你们': 'nǐ men', '公司': 'gōng sī', '出租车': 'chū zū chē', '生病': 'shēng bìng', '休息': 'xiū xi', '上班': 'shàng bān', '好吃': 'hǎo chī', '不好意思': 'bù hǎo yì si',
                  '旅游': 'lǚ yóu', '机场': 'jī chǎng', '机票': 'jī piào', '酒店': 'jiǔ diàn', '地铁': 'dì tiě', '走路': 'zǒu lù', '远': 'yuǎn', '离': 'lí', '从': 'cóng',
                  '商店': 'shāng diàn', '卖': 'mài', '便宜': 'pián yi', '贵': 'guì', '水果': 'shuǐ guǒ', '家人': 'jiā rén', '买': 'mǎi', '东西': 'dōng xi', '手机': 'shǒu jī',
                  '好玩儿': 'hǎo wán r', '飞机': 'fēi jī', '北京': 'běi jīng', '上海': 'shàng hǎi', '李先生': 'lǐ xiān sheng', '房间': 'fáng jiān', '苹果': 'píng guǒ',
                  '电视': 'diàn shì', '起床': 'qǐ chuáng', '睡': 'shuì', '睡觉': 'shuì jiào', '衣服': 'yī fu', '茶': 'chá', '书': 'shū', '本': 'běn', '那边': 'nà biān',
                  '哪儿': 'nǎ r', '回': 'huí', '回家': 'huí jiā', '天': 'tiān', '住': 'zhù', '百': 'bǎi', '千': 'qiān', '半': 'bàn', '小时': 'xiǎo shí', '分钟': 'fēn zhōng',
                  '一些': 'yì xiē', '件': 'jiàn', '漂亮': 'piào liang', '累': 'lèi', '有点儿': 'yǒu diǎn r', '只': 'zhǐ', '看见': 'kàn jiàn', '会': 'huì', '喂': 'wèi',
                  '下雨': 'xià yǔ', '外边': 'wài bian', '热': 'rè', '少': 'shǎo', '见': 'jiàn', '那': 'nà', '再': 'zài', '晚': 'wǎn', '早': 'zǎo',
                  '到': 'dào', '开': 'kāi', '十': 'shí', '二': 'èr', '三': 'sān', '四': 'sì', '五': 'wǔ', '六': 'liù', '七': 'qī', '八': 'bā', '九': 'jiǔ', '零': 'líng',
                  '先生': 'xiān sheng', '女士': 'nǚ shì', '怎么': 'zěn me', '怎么样': 'zěn me yàng', '多少': 'duō shao', '几': 'jǐ', '谢谢': 'xiè xie', '请问': 'qǐng wèn',
                  '不要': 'bú yào', '还': 'hái', '太': 'tài', '可以': 'kě yǐ', '能': 'néng', '给': 'gěi', '喜欢': 'xǐ huan', '想': 'xiǎng', '打': 'dǎ', '电话': 'diàn huà',
                  '打电话': 'dǎ diàn huà', '什么': 'shén me', '哪里': 'nǎ li', '为什么': 'wèi shén me', '妈妈': 'mā ma', '爸爸': 'bà ba', '妹妹': 'mèi mei', '哥哥': 'gē ge',
                  '看': 'kàn', '时候': 'shí hou', '一点儿': 'yì diǎn r', '一起': 'yì qǐ', '等': 'děng', '钱': 'qián', '块': 'kuài', '元': 'yuán'})
zhlib.FIX.clear()
# kata kunci hari ini punya warna tetap di semua baris
zhlib.FIX.update({'旅游': 1, '机场': 2, '机票': 3, '酒店': 4, '地铁': 5, '走路': 6, '远': 7, '离': 1, '从': 2, '商店': 3, '卖': 4, '便宜': 5, '贵': 6, '水果': 7, '家人': 1})
S = Sent

GLOSS.update({
 '旅游': ['berwisata', 'wisata', 'jalan-jalan', 'bepergian'], '机场': ['bandara'], '机票': ['tiket pesawat', 'tiket'], '酒店': ['hotel'], '地铁': ['kereta bawah tanah', 'MRT', 'metro'],
 '走路': ['berjalan kaki', 'jalan kaki'], '远': ['jauh'], '离': ['dari', 'berjarak'], '从': ['dari'], '商店': ['toko'], '卖': ['menjual', 'dijual', 'jual'],
 '便宜': ['murah'], '贵': ['mahal'], '水果': ['buah-buahan', 'buah'], '家人': ['keluarga', 'anggota keluarga'], '房间': ['kamar'], '苹果': ['apel'], '飞机': ['pesawat'],
 '睡': ['tidur'], '茶': ['teh'], '书': ['buku'], '本': ['buah', 'buku'], '那边': ['di sana', 'sana'], '哪儿': ['di mana', 'mana'], '天': ['hari'], '住': ['menginap', 'tinggal'],
 '百': ['ratus'], '千': ['ribu'], '半': ['setengah'], '小时': ['jam'], '分钟': ['menit'], '累': ['lelah', 'capek'], '漂亮': ['cantik', 'indah'], '会': ['akan', 'bisa'], '起床': ['bangun'],
 '电视': ['televisi', 'TV'], '一些': ['beberapa'], '件': ['buah'], '东西': ['barang', 'oleh-oleh', 'sesuatu'], '手机': ['ponsel'], '下雨': ['hujan', 'turun hujan'], '外边': ['di luar'],
 '热': ['panas', 'gerah'], '少': ['sedikit'], '喂': ['halo'], '再': ['lagi'], '早': ['awal', 'pagi'], '晚': ['terlambat', 'larut'], '到': ['tiba', 'sampai'], '开': ['berangkat'],
 '李先生': ['Tuan Li', 'Pak Li'], '北京': ['Beijing'], '上海': ['Shanghai'], '回': ['pulang', 'kembali'], '回家': ['pulang'], '妹妹': ['adik perempuan', 'adikku'],
 '怎么样': ['bagaimana'], '多少': ['berapa'], '几': ['berapa'], '看': ['melihat', 'menonton', 'membaca', 'lihat'], '电话': ['telepon'], '打电话': ['menelepon', 'telepon'],
})
