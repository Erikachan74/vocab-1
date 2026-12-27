"""Leksikon Vocab-42 Mandarin (Senin 28 Des 2026): Olahraga dan Badan Sehat (HSK 1; kata HSK 2 ditandai baru). Dasar = zh1228_l_lex (LEX umum + warna tetap tema)."""
import zhlib
from zhlib import Sent
import zh1228_l_lex  # LEX dasar + FIX tema hari ini
from zh1209_s import disp

zhlib.LEX.update({'大': 'dà', '块': 'kuài', '有': 'yǒu', '吃': 'chī', '鱼': 'yú', '女朋友': 'nǚ péng you', '东西': 'dōng xi', '朋友': 'péng you', '你好': 'nǐ hǎo', '很好': 'hěn hǎo',
                  '水果': 'shuǐ guǒ', '不': 'bù', '饭': 'fàn', '学': 'xué', '那': 'nà', '个': 'gè', '一': 'yī', '买': 'mǎi', '便宜': 'pián yi', '五': 'wǔ', '十': 'shí', '想': 'xiǎng',
                  '她': 'tā', '他': 'tā', '很': 'hěn', '会': 'huì', '好': 'hǎo', '对': 'duì', '今天': 'jīn tiān', '早上': 'zǎo shang', '去': 'qù', '学校': 'xué xiào', '星期六': 'xīng qī liù',
                  '爸爸': 'bà ba', '我们': 'wǒ men', '星期天': 'xīng qī tiān', '在': 'zài', '今年': 'jīn nián', '分钟': 'fēn zhōng', '了': 'le', '三': 'sān', '休息': 'xiū xi', '一下': 'yí xià',
                  '吧': 'ba', '热': 'rè', '慢': 'màn', '也': 'yě', '和': 'hé', '一起': 'yì qǐ', '喜欢': 'xǐ huan', '你': 'nǐ', '呢': 'ne', '我': 'wǒ', '的': 'de', '经常': 'jīng cháng',
                  '累': 'lèi', '非常': 'fēi cháng', '游泳': 'yóu yǒng', '我们': 'wǒ men', '没有': 'méi yǒu', '时间': 'shí jiān', '身体': 'shēn tǐ', '开始': 'kāi shǐ', '喝': 'hē', '水': 'shuǐ'})
S = Sent
