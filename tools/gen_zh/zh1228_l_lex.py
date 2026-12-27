"""Leksikon, GLOSS, terjemahan berwarna Listening-43 (Mandarin HSK 1, Senin 28 Des 2026): Olahraga dan Badan Sehat."""
import re
import zhlib
from zhlib import Sent
from zh1211_l_lex import GLOSS, auto_tr, rich
from zh1209_s import disp
import zh1225_l_lex  # LEX + GLOSS dasar (kumulatif)

zhlib.LEX.update({'运动': 'yùn dòng', '跑步': 'pǎo bù', '游泳': 'yóu yǒng', '篮球': 'lán qiú', '足球': 'zú qiú', '球': 'qiú', '踢': 'tī', '跳舞': 'tiào wǔ', '身体': 'shēn tǐ',
                  '累': 'lèi', '快': 'kuài', '慢': 'màn', '经常': 'jīng cháng', '开始': 'kāi shǐ', '跑': 'pǎo', '打': 'dǎ', '一起': 'yì qǐ', '休息': 'xiū xi', '热': 'rè', '玩': 'wán',
                  '觉得': 'jué de', '同学': 'tóng xué', '小明': 'xiǎo míng', '小红': 'xiǎo hóng', '小王': 'xiǎo wáng', '小李': 'xiǎo lǐ', '非常': 'fēi cháng', '对': 'duì',
                  '一下': 'yí xià', '椅子': 'yǐ zi', '医生': 'yī shēng', '王医生': 'wáng yī shēng', '王女士': 'wáng nǚ shì', '水': 'shuǐ', '喝': 'hē', '睡觉': 'shuì jiào',
                  '星期六': 'xīng qī liù', '星期天': 'xīng qī tiān', '下午': 'xià wǔ', '上午': 'shàng wǔ', '早上': 'zǎo shang', '晚上': 'wǎn shang', '时候': 'shí hou', '天气': 'tiān qì',
                  '现在': 'xiàn zài', '今年': 'jīn nián', '会': 'huì', '点': 'diǎn', '分钟': 'fēn zhōng', '个': 'gè', '两': 'liǎng', '老师': 'lǎo shī', '学生': 'xué sheng',
                  '工作': 'gōng zuò', '商店': 'shāng diàn', '电视': 'diàn shì', '电话': 'diàn huà', '唱': 'chàng', '歌': 'gē', '事': 'shì', '时间': 'shí jiān', '吧': 'ba',
                  '坐': 'zuò', '一点儿': 'yì diǎn r', '有点儿': 'yǒu diǎn r', '小时': 'xiǎo shí', '早饭': 'zǎo fàn', '饭': 'fàn', '吃': 'chī', '饭店': 'fàn diàn', '电影': 'diàn yǐng',
                  '妈妈': 'mā ma', '爸爸': 'bà ba', '妹妹': 'mèi mei', '朋友': 'péng you', '手机': 'shǒu jī', '杯子': 'bēi zi', '喂': 'wèi', '再': 'zài', '还': 'hái', '见': 'jiàn',
                  '回': 'huí', '家': 'jiā', '学校': 'xué xiào', '医院': 'yī yuàn', '百': 'bǎi', '块': 'kuài', '便宜': 'pián yi', '昨天': 'zuó tiān', '明天': 'míng tiān', '今天': 'jīn tiān',
                  '下': 'xià', '这': 'zhè', '那': 'nà', '这个': 'zhè ge', '那个': 'nà ge', '也': 'yě', '都': 'dōu', '很': 'hěn', '太': 'tài', '不': 'bù', '不要': 'bú yào', '没有': 'méi yǒu',
                  '生病': 'shēng bìng', '在': 'zài', '有': 'yǒu', '是': 'shì', '我': 'wǒ', '你': 'nǐ', '他': 'tā', '她': 'tā', '们': 'men', '我们': 'wǒ men', '想': 'xiǎng', '去': 'qù', '来': 'lái',
                  '和': 'hé', '好': 'hǎo', '好玩儿': 'hǎo wán r', '喜欢': 'xǐ huan', '说': 'shuō', '叫': 'jiào', '看': 'kàn', '买': 'mǎi', '要': 'yào', '做': 'zuò', '什么': 'shén me',
                  '几': 'jǐ', '多少': 'duō shao', '怎么样': 'zěn me yàng', '为什么': 'wèi shén me', '哪儿': 'nǎ r', '吗': 'ma', '了': 'le', '的': 'de', '呢': 'ne', '十': 'shí', '二': 'èr',
                  '三': 'sān', '四': 'sì', '五': 'wǔ', '六': 'liù', '七': 'qī', '八': 'bā', '九': 'jiǔ', '一': 'yī', '上': 'shàng', '里': 'lǐ', '睡': 'shuì', '起床': 'qǐ chuáng',
                  '学': 'xué', '人': 'rén', '干': 'gàn', '请问': 'qǐng wèn', '谢谢': 'xiè xie', '给': 'gěi', '到': 'dào', '谁': 'shéi', '电脑': 'diàn nǎo', '白天': 'bái tiān'})
zhlib.FIX.clear()
# kata kunci hari ini punya warna tetap di semua baris (打 dan 篮球 tidak sama; 踢 dan 足球 tidak sama; 累 dan 打 tidak sama)
zhlib.FIX.update({'运动': 1, '跑步': 2, '游泳': 3, '篮球': 4, '足球': 5, '身体': 6, '累': 7, '踢': 2, '打': 1, '球': 6, '跳舞': 3, '快': 1, '经常': 3, '开始': 6, '跑': 2, '慢': 5})
S = Sent

GLOSS.update({
 '运动': ['berolahraga', 'olahraga'], '跑步': ['berlari', 'lari'], '游泳': ['berenang', 'renang'], '篮球': ['basket'], '足球': ['sepak bola'], '球': ['bola'], '踢': ['bermain', 'menendang'],
 '打': ['bermain'], '跳舞': ['menari'], '身体': ['badan', 'tubuh'], '累': ['lelah', 'capek'], '快': ['cepat'], '慢': ['lambat', 'pelan'], '经常': ['sering'], '开始': ['mulai'], '跑': ['berlari'],
 '一起': ['bersama', 'bersama-sama'], '休息': ['istirahat', 'beristirahat'], '热': ['panas', 'kepanasan'], '水': ['air'], '喝': ['minum'], '椅子': ['kursi'], '医生': ['dokter'],
 '王医生': ['Dokter Wang'], '王女士': ['Bu Wang'], '觉得': ['merasa'], '同学': ['teman sekelas', 'teman'], '一下': ['sebentar'], '对': ['untuk'], '时候': ['saat', 'ketika'],
 '星期六': ['Sabtu', 'hari Sabtu'], '星期天': ['Minggu', 'hari Minggu'], '下午': ['sore', 'siang'], '上午': ['pagi'], '早上': ['pagi'], '晚上': ['malam'], '点': ['pukul', 'jam'],
 '分钟': ['menit'], '工作': ['bekerja', 'pekerjaan'], '商店': ['toko'], '电视': ['TV', 'televisi'], '天气': ['cuaca'], '现在': ['sekarang'], '今年': ['tahun ini'], '会': ['bisa', 'pandai'],
 '便宜': ['murah'], '块': ['yuan'], '百': ['seratus'], '非常': ['sangat'], '小红': ['Xiao Hong'], '小明': ['Xiao Ming'], '小王': ['Xiao Wang'], '小李': ['Xiao Li'], '学校': ['sekolah'],
 '睡觉': ['tidur'], '手机': ['ponsel'], '朋友': ['teman'], '妈妈': ['ibu'], '爸爸': ['ayah'], '妹妹': ['adik perempuan'], '喜欢': ['suka'], '好玩儿': ['seru'],
})
