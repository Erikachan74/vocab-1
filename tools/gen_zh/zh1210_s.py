"""Leksikon bersama kelas Mandarin Kamis 10 Des 2026: Rutinitas Harian (HSK 1). Dasar = zh1209_s (LEX umum); warna tetap (FIX) untuk tema hari ini."""
import re as _re
import zhlib
from zhlib import Sent
import zh1209_s  # LEX dasar
from zh1209_s import disp

zhlib.LEX.update({
 # tema hari ini
 '起床': 'qǐ chuáng', '上班': 'shàng bān', '下班': 'xià bān', '上学': 'shàng xué', '下课': 'xià kè', '中午': 'zhōng wǔ', '做饭': 'zuò fàn', '读书': 'dú shū',
 '开车': 'kāi chē', '电视': 'diàn shì', '电脑': 'diàn nǎo', '时间': 'shí jiān', '小时': 'xiǎo shí', '分钟': 'fēn zhōng', '火车': 'huǒ chē',
 '一下': 'yí xià', '可以': 'kě yǐ', '没事': 'méi shì', '大学生': 'dà xué shēng', '小学生': 'xiǎo xué shēng', '中学生': 'zhōng xué shēng',
 # pendukung (semua HSK 1)
 '公司': 'gōng sī', '早饭': 'zǎo fàn', '午饭': 'wǔ fàn', '晚饭': 'wǎn fàn', '坐': 'zuò', '正在': 'zhèng zài', '睡觉': 'shuì jiào', '工作': 'gōng zuò',
 '歌': 'gē', '课': 'kè', '上课': 'shàng kè', '事': 'shì', '问题': 'wèn tí', '只': 'zhǐ', '晚': 'wǎn', '找': 'zhǎo', '电影院': 'diàn yǐng yuàn',
 '七': 'qī', '四': 'sì', '五': 'wǔ', '六': 'liù', '九': 'jiǔ', '十': 'shí', '半': 'bàn', '点': 'diǎn', '几': 'jǐ', '个': 'gè', '百': 'bǎi',
 '上': 'shàng', '下': 'xià', '后': 'hòu', '前': 'qián', '没': 'méi', '没有': 'méi yǒu', '要': 'yào', '再': 'zài', '但': 'dàn', '爱': 'ài',
 '星期五': 'xīng qī wǔ', '星期': 'xīng qī', '男': 'nán', '女': 'nǚ', '学': 'xué', '学校': 'xué xiào', '老师': 'lǎo shī', '同学': 'tóng xué', '大学': 'dà xué',
 '饭店': 'fàn diàn', '饭': 'fàn', '电影': 'diàn yǐng', '玩': 'wán', '听': 'tīng', '看': 'kàn', '读': 'dú', '书': 'shū', '写': 'xiě', '字': 'zì', '汉字': 'hàn zì',
 '出租车': 'chū zū chē', '车': 'chē', '飞机': 'fēi jī', '医院': 'yī yuàn', '医生': 'yī shēng', '生病': 'shēng bìng', '看病': 'kàn bìng', '休息': 'xiū xi',
 '早上': 'zǎo shang', '下午': 'xià wǔ', '晚上': 'wǎn shang', '上午': 'shàng wǔ', '现在': 'xiàn zài', '时候': 'shí hou', '今天': 'jīn tiān', '明天': 'míng tiān', '昨天': 'zuó tiān',
 '给': 'gěi', '打电话': 'dǎ diàn huà', '电话': 'diàn huà', '手机': 'shǒu jī', '朋友': 'péng you', '孩子': 'hái zi', '儿子': 'ér zi', '女儿': 'nǚ ér', '妈妈': 'mā ma', '爸爸': 'bà ba',
 '住': 'zhù', '吃': 'chī', '喝': 'hē', '做': 'zuò', '回': 'huí', '去': 'qù', '来': 'lái', '到': 'dào', '在': 'zài', '家': 'jiā', '想': 'xiǎng', '说': 'shuō', '喜欢': 'xǐ huan',
 '什么': 'shén me', '怎么': 'zěn me', '怎么样': 'zěn me yàng', '哪儿': 'nǎ r', '哪': 'nǎ', '谁': 'shéi', '多少': 'duō shao', '多': 'duō', '少': 'shǎo', '大': 'dà', '小': 'xiǎo', '好': 'hǎo', '很': 'hěn',
 '忙': 'máng', '高兴': 'gāo xìng', '对不起': 'duì bu qǐ', '喂': 'wèi', '也': 'yě', '都': 'dōu', '还': 'hái', '和': 'hé', '不': 'bù', '不要': 'bú yào', '吗': 'ma', '呢': 'ne', '吧': 'ba', '了': 'le', '的': 'de',
 '我': 'wǒ', '你': 'nǐ', '他': 'tā', '她': 'tā', '我们': 'wǒ men', '你们': 'nǐ men', '他们': 'tā men', '一': 'yī', '二': 'èr', '两': 'liǎng', '三': 'sān', '八': 'bā',
 '是': 'shì', '有': 'yǒu', '这': 'zhè', '那': 'nà', '这个': 'zhè ge', '这儿': 'zhè r', '那儿': 'nà r', '里': 'lǐ', '外边': 'wài bian', '商店': 'shāng diàn', '超市': 'chāo shì',
 '名字': 'míng zi', '叫': 'jiào', '岁': 'suì', '年': 'nián', '月': 'yuè', '号': 'hào', '天': 'tiān', '分': 'fēn', '块': 'kuài', '钱': 'qián', '没关系': 'méi guān xi',
 '小红': 'xiǎo hóng', '小明': 'xiǎo míng', '小王': 'xiǎo wáng', '大卫': 'dà wèi', '王先生': 'wáng xiān sheng', '李老师': 'lǐ lǎo shī', '小李': 'xiǎo lǐ',
 '谢谢': 'xiè xie', '请问': 'qǐng wèn', '再见': 'zài jiàn', '中国': 'zhōng guó', '汉语': 'hàn yǔ', '面包': 'miàn bāo', '鸡蛋': 'jī dàn', '牛奶': 'niú nǎi', '水': 'shuǐ',
 '热': 'rè', '冷': 'lěng', '新': 'xīn', '天气': 'tiān qì', '衣服': 'yī fu', '穿': 'chuān', '买': 'mǎi', '好吃': 'hǎo chī', '好看': 'hǎo kàn', '好听': 'hǎo tīng', '太': 'tài', '真': 'zhēn', '非常': 'fēi cháng',
 '先生': 'xiān sheng', '会': 'huì', '能': 'néng', '开': 'kāi', '睡': 'shuì', '问': 'wèn', '知道': 'zhī dào', '觉得': 'jué de', '知': 'zhī', '一起': 'yì qǐ',
})
zhlib.FIX.clear()
# warna tetap kata tema (1..7)
zhlib.FIX.update({'起床': 1, '读书': 1, '火车': 1, '上班': 2, '小时': 2, '一下': 2, '下班': 3, '分钟': 3, '可以': 3, '上学': 4, '电视': 4,
                  '下课': 5, '电脑': 5, '中午': 6, '开车': 6, '做饭': 7, '时间': 7, '没事': 4})
S = Sent
