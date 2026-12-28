"""Leksikon, GLOSS, terjemahan berwarna Listening-45 (Mandarin HSK 1, Selasa 29 Des 2026): Teknologi: Ponsel, Komputer, dan Internet."""
import re
import zhlib
from zhlib import Sent
from zh1211_l_lex import GLOSS, auto_tr, rich
from zh1209_s import disp
import zh1228_l_lex  # LEX + GLOSS dasar (kumulatif)

zhlib.LEX.update({'上网': 'shàng wǎng', '网上': 'wǎng shàng', '打开': 'dǎ kāi', '帮': 'bāng', '帮忙': 'bāng máng', '告诉': 'gào su', '忘': 'wàng', '记得': 'jì de',
                  '手': 'shǒu', '手表': 'shǒu biǎo', '完': 'wán', '一会儿': 'yí huì r', '有意思': 'yǒu yì si', '意思': 'yì si', '准备': 'zhǔn bèi', '可能': 'kě néng', '您': 'nín',
                  '手机': 'shǒu jī', '电脑': 'diàn nǎo', '问题': 'wèn tí', '玩': 'wán', '知道': 'zhī dào', '汉字': 'hàn zì', '汉语': 'hàn yǔ', '号': 'hào', '高兴': 'gāo xìng',
                  '新': 'xīn', '小红': 'xiǎo hóng', '小明': 'xiǎo míng', '小王': 'xiǎo wáng', '小李': 'xiǎo lǐ', '王老师': 'wáng lǎo shī', '岁': 'suì', '牛奶': 'niú nǎi',
                  '出租车': 'chū zū chē', '公司': 'gōng sī', '对不起': 'duì bu qǐ', '没关系': 'méi guān xi', '外边': 'wài bian', '找': 'zhǎo', '歌': 'gē', '上课': 'shàng kè',
                  '学习': 'xué xí', '问': 'wèn', '谁': 'shéi', '电影': 'diàn yǐng', '这个': 'zhè ge', '这': 'zhè', '本': 'běn', '书': 'shū', '桌子': 'zhuō zi', '电视': 'diàn shì',
                  '衣服': 'yī fu', '件': 'jiàn', '漂亮': 'piào liang', '便宜': 'pián yi', '商店': 'shāng diàn', '里': 'lǐ', '百': 'bǎi', '千': 'qiān', '两': 'liǎng', '半': 'bàn',
                  '分钟': 'fēn zhōng', '小时': 'xiǎo shí', '个': 'gè', '时间': 'shí jiān', '吃': 'chī', '饭': 'fàn', '说话': 'shuō huà', '说': 'shuō', '有点儿': 'yǒu diǎn r', '水果': 'shuǐ guǒ',
                  '茶': 'chá', '哥哥': 'gē ge', '妈妈': 'mā ma', '爸爸': 'bà ba', '朋友': 'péng you', '老师': 'lǎo shī', '学校': 'xué xiào', '家': 'jiā', '医院': 'yī yuàn',
                  '年': 'nián', '今年': 'jīn nián', '去年': 'qù nián', '昨天': 'zuó tiān', '明天': 'míng tiān', '晚上': 'wǎn shang', '今天': 'jīn tiān', '现在': 'xiàn zài', '时候': 'shí hou',
                  '经常': 'jīng cháng', '想': 'xiǎng', '喜欢': 'xǐ huan', '非常': 'fēi cháng', '怎么': 'zěn me', '怎么样': 'zěn me yàng', '为什么': 'wèi shén me', '什么': 'shén me',
                  '多少': 'duō shao', '几': 'jǐ', '累': 'lèi', '睡觉': 'shuì jiào', '看': 'kàn', '买': 'mǎi', '去': 'qù', '来': 'lái', '给': 'gěi', '请': 'qǐng', '再': 'zài', '一下': 'yí xià',
                  '等': 'děng', '会': 'huì', '可以': 'kě yǐ', '能': 'néng', '不': 'bù', '没有': 'méi yǒu', '太': 'tài', '很': 'hěn', '也': 'yě', '还': 'hái', '都': 'dōu', '和': 'hé',
                  '在': 'zài', '有': 'yǒu', '是': 'shì', '了': 'le', '的': 'de', '吗': 'ma', '吧': 'ba', '呢': 'ne', '我': 'wǒ', '你': 'nǐ', '他': 'tā', '她': 'tā', '它': 'tā',
                  '我们': 'wǒ men', '喂': 'wèi', '打': 'dǎ', '电话': 'diàn huà', '打电话': 'dǎ diàn huà', '叫': 'jiào', '回': 'huí', '睡': 'shuì', '起床': 'qǐ chuáng', '坐': 'zuò',
                  '一': 'yī', '二': 'èr', '三': 'sān', '四': 'sì', '五': 'wǔ', '六': 'liù', '七': 'qī', '八': 'bā', '九': 'jiǔ', '十': 'shí', '零': 'líng'})
zhlib.FIX.clear()
# kata kunci hari ini punya warna tetap di semua baris
zhlib.FIX.update({'上网': 1, '网上': 2, '打开': 3, '帮忙': 4, '帮': 4, '告诉': 5, '忘': 6, '记得': 7, '手': 3, '手表': 6, '完': 2, '一会儿': 1, '有意思': 5, '意思': 7, '准备': 4,
                  '手机': 1, '电脑': 2})
S = Sent

GLOSS.update({
 '上网': ['online', 'berinternet', 'internet'], '网上': ['online', 'di internet', 'internet'], '打开': ['membuka', 'menyalakan', 'buka'], '帮忙': ['membantu', 'bantuan', 'bantu', 'tolong'],
 '帮': ['membantu', 'membelikan', 'bantu'], '告诉': ['memberi tahu', 'menceritakan', 'mengatakan'], '忘': ['lupa', 'melupakan'], '记得': ['ingat', 'mengingat'], '手': ['tangan'],
 '手表': ['jam tangan'], '完': ['selesai', 'habis'], '一会儿': ['sebentar'], '有意思': ['menarik', 'seru'], '意思': ['arti', 'makna'], '准备': ['bersiap', 'menyiapkan'],
 '手机': ['ponsel', 'handphone'], '电脑': ['komputer', 'laptop'], '问题': ['masalah', 'pertanyaan'], '玩': ['bermain', 'memainkan'], '知道': ['tahu'], '汉字': ['karakter Mandarin', 'hanzi'],
 '汉语': ['bahasa Mandarin'], '号': ['nomor'], '高兴': ['senang', 'gembira'], '新': ['baru'], '小红': ['Xiao Hong'], '小明': ['Xiao Ming'], '小王': ['Xiao Wang'], '小李': ['Xiao Li'],
 '王老师': ['Guru Wang'], '岁': ['tahun', 'berumur'], '牛奶': ['susu'], '出租车': ['taksi'], '公司': ['perusahaan'], '对不起': ['maaf'], '没关系': ['tidak apa-apa'], '外边': ['di luar'],
 '找': ['mencari', 'menemui'], '歌': ['lagu'], '上课': ['pelajaran', 'kelas'], '学习': ['belajar'], '问': ['bertanya', 'menanyakan'], '谁': ['siapa'], '电影': ['film'],
 '书': ['buku'], '衣服': ['baju', 'pakaian'], '漂亮': ['bagus', 'cantik'], '便宜': ['murah'], '商店': ['toko'], '分钟': ['menit'], '小时': ['jam'], '时间': ['waktu'],
 '吃饭': ['makan'], '说话': ['berbicara', 'bicara'], '水果': ['buah'], '哥哥': ['kakak laki-laki', 'kakak'], '妈妈': ['ibu'], '爸爸': ['ayah'], '朋友': ['teman'], '老师': ['guru'],
 '学校': ['sekolah'], '家': ['rumah'], '去年': ['tahun lalu'], '今年': ['tahun ini'], '昨天': ['kemarin'], '明天': ['besok'], '晚上': ['malam'], '现在': ['sekarang'],
 '经常': ['sering'], '想': ['ingin'], '喜欢': ['suka', 'menyukai'], '非常': ['sangat'], '累': ['lelah', 'capek'], '睡觉': ['tidur'], '看': ['menonton', 'melihat', 'membaca', 'lihat'],
 '买': ['membeli', 'beli', 'membelikan'], '去': ['pergi'], '来': ['datang'], '请': ['meminta'], '等': ['menunggu'], '会': ['bisa'], '回': ['pulang'], '起床': ['bangun'],
 '千': ['ribu'], '百': ['ratus'], '半': ['setengah'], '电视': ['TV', 'televisi'], '打电话': ['menelepon', 'telepon'], '电话': ['telepon'],
})
