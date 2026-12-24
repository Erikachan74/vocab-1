"""Leksikon Vocab-40 Mandarin (Jumat 25 Des 2026): Jalan-jalan: Tiket, Hotel, dan Oleh-oleh (HSK 1; kata HSK 2 ditandai baru). Dasar = zh1224_v_s (LEX umum); warna tetap (FIX) untuk tema hari ini."""
import zhlib
from zhlib import Sent
import zh1224_v_s  # LEX dasar
from zh1209_s import disp

zhlib.LEX.update({'旅游': 'lǚ yóu', '机场': 'jī chǎng', '机票': 'jī piào', '酒店': 'jiǔ diàn', '地铁': 'dì tiě', '走路': 'zǒu lù', '离': 'lí', '远': 'yuǎn', '从': 'cóng',
                  '商店': 'shāng diàn', '卖': 'mài', '便宜': 'pián yi', '贵': 'guì', '水果': 'shuǐ guǒ', '家人': 'jiā rén', '买': 'mǎi', '东西': 'dōng xi', '好玩儿': 'hǎo wán r',
                  '手机': 'shǒu jī', '北京': 'běi jīng', '院': 'yuàn', '国': 'guó', '上海': 'shàng hǎi', '明年': 'míng nián', '飞机': 'fēi jī', '坐': 'zuò', '上班': 'shàng bān', '工作': 'gōng zuò', '医院': 'yī yuàn',
                  '中国': 'zhōng guó', '里': 'lǐ', '回': 'huí', '钱': 'qián', '朋友': 'péng you', '女朋友': 'nǚ péng you', '鱼': 'yú', '绿茶': 'lǜ chá', '想': 'xiǎng', '你好': 'nǐ hǎo',
                  '牛奶': 'niú nǎi', '苹果': 'píng guǒ', '喜欢': 'xǐ huan', '爸爸': 'bà ba', '妈妈': 'mā ma', '学校': 'xué xiào', '今天': 'jīn tiān', '天气': 'tiān qì', '好': 'hǎo',
                  '一': 'yī', '两': 'liǎng', '个': 'gè', '有': 'yǒu', '很': 'hěn', '太': 'tài', '不': 'bù', '在': 'zài', '的': 'de', '了': 'le', '吗': 'ma', '吧': 'ba', '也': 'yě', '都': 'dōu',
                  '我': 'wǒ', '你': 'nǐ', '他': 'tā', '她': 'tā', '们': 'men', '我们': 'wǒ men', '你们': 'nǐ men', '去': 'qù', '来': 'lái', '这': 'zhè', '这里': 'zhè li', '那': 'nà', '和': 'hé',
                  '给': 'gěi', '要': 'yào', '什么': 'shén me', '多少': 'duō shao', '请问': 'qǐng wèn', '请': 'qǐng', '家': 'jiā', '到': 'dào', '说': 'shuō', '想': 'xiǎng', '吃': 'chī', '看': 'kàn',
                  '小时': 'xiǎo shí', '分钟': 'fēn zhōng', '十': 'shí', '二': 'èr', '三': 'sān', '百': 'bǎi', '块': 'kuài', '等': 'děng', '玩': 'wán', '没': 'méi', '没有': 'méi yǒu'})
zhlib.FIX.clear()
# warna tetap per kata kunci (kata dalam satu kalimat dibuat berbeda)
zhlib.FIX.update({'旅游': 1, '机场': 2, '机票': 3, '酒店': 4, '地铁': 5, '走路': 6, '离': 7, '远': 1, '从': 2, '商店': 3, '卖': 4, '便宜': 5, '贵': 6, '水果': 7, '家人': 1,
                  '买': 2, '东西': 3, '好玩儿': 4})
S = Sent
