"""Leksikon, GLOSS, terjemahan berwarna Listening-37 (Mandarin HSK 1, Rabu 23 Des 2026): Ulang Tahun, Hadiah, dan Hari Raya."""
import re
import zhlib
from zhlib import Sent
from zh1211_l_lex import GLOSS, auto_tr, rich
from zh1209_s import disp
import zh1222_l_lex  # LEX + GLOSS dasar

zhlib.LEX.update({'生日': 'shēng rì', '快乐': 'kuài lè', '送': 'sòng', '过年': 'guò nián', '北京': 'běi jīng', '上海': 'shàng hǎi', '面条儿': 'miàn tiáo r',
                  '一起': 'yì qǐ', '先生': 'xiān sheng', '火车': 'huǒ chē', '饺子': 'jiǎo zi', '杯子': 'bēi zi', '苹果': 'píng guǒ', '衣服': 'yī fu', '医院': 'yī yuàn',
                  '医生': 'yī shēng', '电视': 'diàn shì', '生病': 'shēng bìng', '睡觉': 'shuì jiào', '休息': 'xiū xi', '没关系': 'méi guān xi', '对不起': 'duì bu qǐ',
                  '有点儿': 'yǒu diǎn r', '一点儿': 'yì diǎn r', '好看': 'hǎo kàn', '漂亮': 'piào liang', '便宜': 'pián yi', '喜欢': 'xǐ huan', '高兴': 'gāo xìng',
                  '打电话': 'dǎ diàn huà', '电话': 'diàn huà', '星期六': 'xīng qī liù', '星期天': 'xīng qī tiān', '星期四': 'xīng qī sì', '今年': 'jīn nián',
                  '明年': 'míng nián', '去年': 'qù nián', '时候': 'shí hou', '朋友': 'péng you', '妈妈': 'mā ma', '爸爸': 'bà ba', '哥哥': 'gē ge', '儿子': 'ér zi',
                  '商店': 'shāng diàn', '工作': 'gōng zuò', '公司': 'gōng sī', '学校': 'xué xiào', '小红': 'xiǎo hóng', '小明': 'xiǎo míng', '小王': 'xiǎo wáng',
                  '小李': 'xiǎo lǐ', '大卫': 'dà wèi', '王先生': 'wáng xiān sheng', '王女士': 'wáng nǚ shì', '家人': 'jiā rén', '吃饭': 'chī fàn', '回家': 'huí jiā'})
zhlib.FIX.clear()
# kata kunci hari ini punya warna tetap di semua baris
zhlib.FIX.update({'生日': 1, '快乐': 1, '送': 2, '给': 2, '过年': 3, '一起': 4, '朋友': 5, '饺子': 6, '面条儿': 6, '杯子': 7, '衣服': 7})
S = Sent

GLOSS.update({
 '生日': ['ulang tahunku', 'ulang tahunnya', 'ulang tahun', 'hari ulang tahun'], '快乐': ['selamat', 'bahagia'], '送': ['memberi', 'memberikan', 'menghadiahkan', 'menghadiahi', 'beri', 'hadiah'], '给': ['memberi', 'kepada', 'untuk', 'memberikan'],
 '过年': ['merayakan tahun baru', 'tahun baru', 'Imlek', 'merayakan'], '一起': ['bersama', 'sama-sama', 'bersama-sama'], '朋友': ['temanku', 'teman'], '饺子': ['pangsit', 'jiaozi'], '面条儿': ['mi', 'mie'],
 '杯子': ['cangkir', 'gelas'], '衣服': ['baju', 'pakaian'], '茶': ['teh'], '苹果': ['apel'], '火车': ['kereta api', 'kereta'], '医院': ['rumah sakit'], '医生': ['dokter'], '电视': ['televisi', 'TV'],
 '号': ['tanggal', 'nomor'], '月': ['bulan'], '岁': ['tahun'], '唱': ['bernyanyi', 'menyanyikan', 'nyanyi'], '歌': ['lagu'], '先生': ['Tuan', 'Pak'], '北京': ['Beijing'], '上海': ['Shanghai'],
 '太': ['terlalu', 'sekali'], '贵': ['mahal'], '便宜': ['murah'], '漂亮': ['cantik', 'indah'], '好看': ['bagus', 'cantik'], '新': ['baru'], '有点儿': ['agak'], '一点儿': ['sedikit', 'sedikit lagi'],
 '回': ['pulang', 'kembali'], '回家': ['pulang'], '家': ['rumah', 'keluarga'], '家人': ['keluarga'], '做': ['membuat', 'memasak', 'melakukan', 'masak'], '菜': ['lauk', 'masakan', 'sayur'], '吃': ['makan'],
 '坐': ['naik'], '开车': ['menyetir', 'mengemudi'], '电话': ['telepon'], '打电话': ['menelepon', 'telepon'], '喜欢': ['suka', 'menyukai'], '高兴': ['senang', 'gembira'], '生病': ['sakit'], '睡觉': ['tidur'],
 '休息': ['istirahat', 'beristirahat'], '没关系': ['tidak apa-apa'], '对不起': ['maaf'], '谢谢': ['terima kasih'], '工作': ['bekerja', 'kerja'], '商店': ['toko'], '买': ['membeli', 'beli'], '喝': ['minum'],
 '水果': ['buah'], '水': ['air'], '钱': ['uang', 'harga'], '块': ['yuan'], '多少': ['berapa'], '几': ['berapa'], '书': ['buku'], '本': ['buah', 'buku'], '件': ['potong'], '个': ['buah'], '只': ['ekor'],
 '今年': ['tahun ini'], '明年': ['tahun depan'], '去年': ['tahun lalu'], '今天': ['hari ini'], '明天': ['besok'], '昨天': ['kemarin'], '晚上': ['malam'], '星期六': ['hari Sabtu', 'Sabtu'], '星期天': ['hari Minggu', 'Minggu'],
 '星期四': ['hari Kamis', 'Kamis'], '儿子': ['putra', 'anak laki-laki'], '哥哥': ['kakak laki-laki', 'kakak'], '妈妈': ['ibuku', 'ibu', 'Ibu'], '爸爸': ['ayahku', 'ayah', 'Ayah'], '们': ['para'], '大': ['besar'], '小': ['kecil'],
 '看': ['melihat', 'menonton', 'membaca'], '想': ['ingin', 'mau'], '要': ['mau', 'harus', 'perlu'], '能': ['bisa', 'boleh'], '会': ['bisa', 'akan'], '去': ['pergi'], '来': ['datang'], '说': ['berkata', 'mengatakan'],
 '问': ['bertanya'], '怎么样': ['bagaimana'], '怎么': ['mengapa', 'bagaimana'], '什么': ['apa'], '哪儿': ['mana', 'di mana'], '谁': ['siapa'], '在': ['di'], '有': ['ada', 'punya'], '没有': ['tidak ada', 'belum'],
 '都': ['semuanya', 'semua'], '也': ['juga'], '还': ['masih', 'juga'], '很': ['sangat'], '真': ['sungguh', 'benar-benar'], '非常': ['sangat'], '多': ['banyak'], '不': ['tidak'],
 '小红': ['Xiao Hong'], '小明': ['Xiao Ming'], '小王': ['Xiao Wang'], '小李': ['Xiao Li'], '大卫': ['David'], '王先生': ['Tuan Wang', 'Pak Wang'], '王女士': ['Bu Wang', 'Ibu Wang'],
})
