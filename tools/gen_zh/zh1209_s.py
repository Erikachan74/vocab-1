"""Leksikon bersama kelas Mandarin Rabu 9 Des 2026: Cuaca dan Pakaian (HSK 1). Dasar = zh1207_s (LEX umum); warna tetap (FIX) untuk tema hari ini."""
import re as _re
import zhlib
from zhlib import Sent
import zh1207_s  # LEX dasar (FIX Senin diganti di bawah)

zhlib.LEX.update({
 # tema hari ini
 '天气': 'tiān qì', '雨': 'yǔ', '下雨': 'xià yǔ', '雪': 'xuě', '下': 'xià', '衣服': 'yī fu', '穿': 'chuān', '件': 'jiàn', '新': 'xīn',
 '有点儿': 'yǒu diǎn r', '一点儿': 'yì diǎn r', '白天': 'bái tiān', '漂亮': 'piào liang', '非常': 'fēi cháng', '怎么样': 'zěn me yàng',
 '冷': 'lěng', '热': 'rè', '好看': 'hǎo kàn', '太': 'tài', '真': 'zhēn',
 # pendukung cerita/dialog (semua HSK 1)
 '看见': 'kàn jiàn', '百': 'bǎi', '十': 'shí', '八十': 'bā shí', '三': 'sān', '中国': 'zhōng guó', '汉语': 'hàn yǔ', '生病': 'shēng bìng', '休息': 'xiū xi',
 '星期': 'xīng qī', '星期六': 'xīng qī liù', '星期天': 'xīng qī tiān', '见': 'jiàn', '学': 'xué', '能': 'néng', '再见': 'zài jiàn', '便宜': 'pián yi', '贵': 'guì',
 '牛奶': 'niú nǎi', '喂': 'wèi', '手机': 'shǒu jī', '电影': 'diàn yǐng', '打电话': 'dǎ diàn huà', '电话': 'diàn huà', '那': 'nà', '这': 'zhè', '看': 'kàn', '玩': 'wán',
 '多': 'duō', '少': 'shǎo', '大': 'dà', '小': 'xiǎo', '女儿': 'nǚ ér', '爸爸': 'bà ba', '妈妈': 'mā ma', '孩子': 'hái zi', '朋友': 'péng you', '同学': 'tóng xué',
 '小王': 'xiǎo wáng', '李老师': 'lǐ lǎo shī', '大卫': 'dà wèi', '商店': 'shāng diàn', '学校': 'xué xiào', '家': 'jiā', '外边': 'wài bian', '里': 'lǐ', '到': 'dào',
 '买': 'mǎi', '要': 'yào', '想': 'xiǎng', '喜欢': 'xǐ huan', '觉得': 'jué de', '知道': 'zhī dào', '开': 'kāi', '给': 'gěi', '说': 'shuō', '不要': 'bú yào',
 '水': 'shuǐ', '饭': 'fàn', '吃': 'chī', '喝': 'hē', '回': 'huí', '去': 'qù', '来': 'lái', '做': 'zuò', '没': 'méi', '好': 'hǎo', '很': 'hěn',
 '明天': 'míng tiān', '今天': 'jīn tiān', '昨天': 'zuó tiān', '现在': 'xiàn zài', '时候': 'shí hou', '晚上': 'wǎn shang', '早上': 'zǎo shang', '下午': 'xià wǔ',
 '就是': 'jiù shì', '那个': 'nà ge', '这个': 'zhè ge', '这里': 'zhè li', '这儿': 'zhè r', '那儿': 'nà r', '哪儿': 'nǎ r', '一': 'yī', '二': 'èr', '两': 'liǎng',
 '块': 'kuài', '钱': 'qián', '多少': 'duō shao', '什么': 'shén me', '怎么': 'zěn me', '吗': 'ma', '呢': 'ne', '吧': 'ba', '了': 'le', '的': 'de',
 '书': 'shū', '电脑': 'diàn nǎo', '起床': 'qǐ chuáng', '上班': 'shàng bān', '下班': 'xià bān', '上课': 'shàng kè', '学习': 'xué xí', '睡觉': 'shuì jiào', '工作': 'gōng zuò',
 '再': 'zài', '都': 'dōu', '也': 'yě', '还': 'hái', '和': 'hé', '对不起': 'duì bu qǐ', '没关系': 'méi guān xi', '谢谢': 'xiè xie', '不客气': 'bú kè qi', '请问': 'qǐng wèn',
 '车': 'chē', '开车': 'kāi chē', '出租车': 'chū zū chē', '医院': 'yī yuàn', '医生': 'yī shēng', '电影院': 'diàn yǐng yuàn', '书店': 'shū diàn', '超市': 'chāo shì',
 '家人': 'jiā rén', '人': 'rén', '们': 'men', '姐姐': 'jiě jie', '哥哥': 'gē ge', '弟弟': 'dì di', '妹妹': 'mèi mei', '儿子': 'ér zi', '先生': 'xiān sheng',
 '名字': 'míng zi', '叫': 'jiào', '住': 'zhù', '岁': 'suì', '半': 'bàn', '点': 'diǎn', '分': 'fēn', '年': 'nián', '月': 'yuè', '号': 'hào', '天': 'tiān', '日': 'rì',
 '第': 'dì', '第一': 'dì yī', '正在': 'zhèng zài', '喂': 'wèi', '忙': 'máng', '高兴': 'gāo xìng', '快': 'kuài', '问': 'wèn', '找': 'zhǎo', '写': 'xiě', '读': 'dú', '听': 'tīng',
 '米饭': 'mǐ fàn', '好吃': 'hǎo chī', '茶': 'chá', '苹果': 'píng guǒ', '水果': 'shuǐ guǒ', '面包': 'miàn bāo', '鸡蛋': 'jī dàn', '杯子': 'bēi zi',
 '狗': 'gǒu', '猫': 'māo', '歌': 'gē', '唱': 'chàng', '分钟': 'fēn zhōng', '小时': 'xiǎo shí', '早': 'zǎo', '晚': 'wǎn', '白': 'bái', '边': 'bian',
 '热': 'rè', '冷': 'lěng', '前': 'qián', '后': 'hòu', '上': 'shàng', '一半': 'yí bàn', '桌子': 'zhuō zi', '椅子': 'yǐ zi', '房间': 'fáng jiān',
 '大学': 'dà xué', '大学生': 'dà xué sheng', '学生': 'xué sheng', '老师': 'lǎo shī', '一下': 'yí xià', '一起': 'yì qǐ',
})
zhlib.FIX.clear()
# warna tetap kata tema (1..7); kata yang sering satu kalimat dibuat beda warna
zhlib.FIX.update({'天气': 1, '新': 1, '冷': 2, '热': 2, '衣服': 3, '件': 3, '穿': 4, '好看': 5, '漂亮': 5, '怎么样': 5,
                  '太': 6, '真': 6, '非常': 6, '有点儿': 6, '一点儿': 6, '下雨': 7, '雨': 7, '雪': 7})
S = Sent

_orig_py = Sent.py.fget
Sent.py = property(lambda self: _re.sub(r'(?<=[a-zāáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜü]) r\b', 'r', _orig_py(self)))  # nǎ r -> nǎr (tampilan)


def disp(py):
    """pinyin LEX (yǒu diǎn r) -> tampilan (yǒu diǎnr)."""
    return _re.sub(r'(?<=[a-zāáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜü]) r\b', 'r', py)
