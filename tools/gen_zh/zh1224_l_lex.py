"""Leksikon, GLOSS, terjemahan berwarna Listening-39 (Mandarin HSK 1, Kamis 24 Des 2026): Di Restoran: Memesan Makanan."""
import re
import zhlib
from zhlib import Sent
from zh1211_l_lex import GLOSS, auto_tr, rich
from zh1209_s import disp
import zh1223_l_lex  # LEX + GLOSS dasar
import zh1224_v_s    # LEX Vocab-38

zhlib.LEX.update({'为什么': 'wèi shén me', '饭馆': 'fàn guǎn', '午饭': 'wǔ fàn', '晚饭': 'wǎn fàn', '早饭': 'zǎo fàn', '包子': 'bāo zi', '位': 'wèi', '咖啡': 'kā fēi', '奶茶': 'nǎi chá', '绿茶': 'lǜ chá',
                  '鱼': 'yú', '肉': 'ròu', '面': 'miàn', '最': 'zuì', '就': 'jiù', '慢': 'màn', '不好意思': 'bù hǎo yì si', '洗手间': 'xǐ shǒu jiān', '米饭': 'mǐ fàn',
                  '一点儿': 'yì diǎn r', '同学': 'tóng xué', '女士': 'nǚ shì', '王女士': 'wáng nǚ shì', '王先生': 'wáng xiān sheng', '小红': 'xiǎo hóng', '小明': 'xiǎo míng',
                  '小王': 'xiǎo wáng', '小李': 'xiǎo lǐ', '大卫': 'dà wèi', '儿子': 'ér zi', '孩子': 'hái zi', '火车': 'huǒ chē', '上海': 'shàng hǎi', '北京': 'běi jīng',
                  '饺子': 'jiǎo zi', '面包': 'miàn bāo', '好吃': 'hǎo chī', '多少': 'duō shao', '桌子': 'zhuō zi', '没有': 'méi yǒu', '没关系': 'méi guān xi',
                  '对不起': 'duì bu qǐ', '打电话': 'dǎ diàn huà', '喜欢': 'xǐ huan', '高兴': 'gāo xìng', '今天': 'jīn tiān', '明天': 'míng tiān', '星期六': 'xīng qī liù',
                  '下个星期': 'xià ge xīng qī', '中午': 'zhōng wǔ', '晚上': 'wǎn shang', '早上': 'zǎo shang', '分钟': 'fēn zhōng', '谢谢': 'xiè xie', '朋友': 'péng you',
                  '您好': 'nín hǎo', '妈妈': 'mā ma', '爸爸': 'bà ba', '生日': 'shēng rì', '一些': 'yì xiē', '现在': 'xiàn zài', '时候': 'shí hou', '回家': 'huí jiā',
                  '什么': 'shén me', '怎么样': 'zěn me yàng', '一起': 'yì qǐ', '菜': 'cài', '杯': 'bēi', '块': 'kuài', '半': 'bàn', '开': 'kāi', '坐': 'zuò', '去': 'qù', '来': 'lái'})
zhlib.FIX.clear()
# kata kunci hari ini punya warna tetap di semua baris
zhlib.FIX.update({'饭馆': 1, '午饭': 2, '包子': 3, '位': 4, '咖啡': 5, '奶茶': 6, '绿茶': 7, '鱼': 1, '肉': 2, '面': 3, '最': 4, '就': 5, '慢': 6, '不好意思': 7, '洗手间': 1,
                  '点': 2, '要': 3, '吃': 4})
S = Sent

GLOSS.update({'为什么': ['mengapa', 'kenapa', 'alasan'], 
 '饭馆': ['restoran', 'rumah makan', 'warung'], '午饭': ['makan siang'], '晚饭': ['makan malam'], '早饭': ['sarapan'], '包子': ['bakpao'], '位': ['orang', 'tamu'],
 '咖啡': ['kopi'], '奶茶': ['teh susu'], '绿茶': ['teh hijau'], '鱼': ['ikan'], '肉': ['daging'], '面': ['mi'], '米饭': ['nasi'], '最': ['paling'], '就': ['kalau begitu', 'saja', 'langsung'],
 '慢': ['pelan', 'lambat'], '不好意思': ['permisi', 'maaf'], '洗手间': ['toilet', 'kamar kecil'], '点': ['memesan', 'pesan', 'jam'], '要': ['mau', 'memesan', 'ingin', 'pesan'], '吃': ['makan'],
 '同学': ['teman sekelas', 'temanku'], '女士': ['ibu', 'nyonya'], '儿子': ['putra', 'anak laki-lakiku', 'anak laki-laki'], '孩子': ['anak'], '火车': ['kereta'], '菜': ['hidangan', 'lauk', 'makanan', 'masakan'],
 '杯': ['gelas', 'cangkir'], '块': ['yuan'], '多少': ['berapa'], '桌子': ['meja'], '好吃': ['enak'], '喜欢': ['suka'], '高兴': ['senang'], '对不起': ['maaf'], '没关系': ['tidak apa-apa'],
 '谢谢': ['terima kasih'], '朋友': ['temanku', 'teman'], '您好': ['halo', 'selamat siang'], '生日': ['ulang tahun'], '一些': ['beberapa'], '一起': ['bersama'], '一点儿': ['sedikit'],
 '中午': ['siang'], '晚上': ['malam'], '早上': ['pagi'], '今天': ['hari ini'], '明天': ['besok'], '星期六': ['hari Sabtu', 'Sabtu'], '现在': ['sekarang'], '半': ['setengah'],
 '请': ['tolong', 'silakan', 'mengajak', 'mengundang'], '给': ['memberi', 'membayar', 'beri'], '钱': ['uang', 'harga'], '分钟': ['menit'], '坐': ['duduk', 'naik'], '开': ['berangkat', 'berjalan'],
 '想': ['ingin', 'mau'], '喝': ['minum'], '有': ['ada', 'punya'], '没有': ['tidak ada', 'belum', 'tidak'], '不': ['tidak'], '很': ['sangat'], '也': ['juga'], '都': ['semuanya', 'semua'],
 '两': ['dua'], '三': ['tiga'], '一': ['satu', 'sebuah'], '个': ['buah'], '人': ['orang'], '我们': ['kami', 'kita'], '大卫': ['David'], '小红': ['Xiao Hong'], '小明': ['Xiao Ming'], '小王': ['Xiao Wang'],
 '小李': ['Xiao Li'], '王先生': ['Tuan Wang', 'Pak Wang'], '王女士': ['Bu Wang', 'Ibu Wang'], '上海': ['Shanghai'], '北京': ['Beijing'], '在': ['di'], '去': ['pergi', 'ke'], '来': ['datang'],
 '说': ['berkata', 'mengatakan'], '做': ['membuat', 'memasak'], '等': ['menunggu'], '水': ['air'], '茶': ['teh'], '妈妈': ['ibuku', 'ibu'], '爸爸': ['ayahku', 'ayah'],
})
