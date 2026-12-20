"""Leksikon kelas Mandarin Senin 21 Des 2026 (Grammar+Writing-32): Pekerjaan dan Tempat Kerja (HSK 1). Dasar = zh1214_s (LEX umum); warna tetap (FIX) untuk tema hari ini."""
import zhlib
from zhlib import Sent
import zh1214_s  # LEX dasar
from zh1209_s import disp

zhlib.LEX.update({'王女士': 'wáng nǚ shì', '王医生': 'wáng yī shēng', '王先生': 'wáng xiān sheng', '工作': 'gōng zuò', '公司': 'gōng sī', '忙': 'máng', '事': 'shì',
                  '先生': 'xiān sheng', '女士': 'nǚ shì', '您': 'nín', '请问': 'qǐng wèn', '名字': 'míng zi', '高兴': 'gāo xìng', '再见': 'zài jiàn', '做': 'zuò',
                  '还': 'hái', '能': 'néng', '第': 'dì', '上班': 'shàng bān', '下班': 'xià bān', '医生': 'yī shēng', '休息': 'xiū xi', '医院': 'yī yuàn',
                  '面条儿': 'miàn tiáo r', '饺子': 'jiǎo zi', '星期一': 'xīng qī yī', '星期二': 'xīng qī èr', '星期四': 'xīng qī sì', '星期六': 'xīng qī liù',
                  '星期天': 'xīng qī tiān', '做饭': 'zuò fàn', '回家': 'huí jiā', '没有': 'méi yǒu', '生病': 'shēng bìng', '小时': 'xiǎo shí', '一下': 'yí xià'})
zhlib.FIX.clear()
# 工作 = 1; 在 = 2; 还, 也 = 3; 了, 没有 → 没有 = 4; 第 = 5; 能, 会, 可以 = 6; 请问, 您 = 7
zhlib.FIX.update({'工作': 1, '在': 2, '还': 3, '也': 3, '没有': 4, '第': 5, '能': 6, '会': 6, '可以': 6, '请问': 7, '您': 7})
S = Sent
