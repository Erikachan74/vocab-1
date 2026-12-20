"""Leksikon Vocab-32 Mandarin (Senin 21 Des 2026): Pekerjaan dan Tempat Kerja (HSK 1). Dasar = zh1214_s (LEX umum); warna tetap (FIX) untuk tema hari ini."""
import zhlib
from zhlib import Sent
import zh1214_s  # LEX dasar
from zh1209_s import disp

zhlib.LEX.update({'王女士': 'wáng nǚ shì', '王医生': 'wáng yī shēng', '王先生': 'wáng xiān sheng', '工作': 'gōng zuò', '公司': 'gōng sī', '忙': 'máng', '事': 'shì',
                  '先生': 'xiān sheng', '女士': 'nǚ shì', '您': 'nín', '请问': 'qǐng wèn', '名字': 'míng zi', '高兴': 'gāo xìng', '再见': 'zài jiàn', '做': 'zuò',
                  '还': 'hái', '能': 'néng', '第': 'dì', '上班': 'shàng bān', '下班': 'xià bān', '医生': 'yī shēng', '休息': 'xiū xi', '医院': 'yī yuàn',
                  '面条儿': 'miàn tiáo r', '饺子': 'jiǎo zi', '你好': 'nǐ hǎo', '可以': 'kě yǐ'})
zhlib.FIX.clear()
# 工作, 高兴 = 1; 公司, 再见 = 2; 忙, 做 = 3; 事, 还 = 4; 先生, 女士, 能 = 5; 您, 请问, 第 = 6; 名字, 上班, 下班 = 7; 医生 = 1; 休息 = 4
zhlib.FIX.update({'工作': 1, '高兴': 1, '医生': 1, '王医生': 1, '公司': 2, '再见': 2, '忙': 3, '做': 3, '事': 4, '还': 4, '休息': 4,
                  '先生': 5, '女士': 5, '王先生': 5, '王女士': 5, '能': 5, '您': 6, '请问': 6, '第': 6, '名字': 7, '上班': 7, '下班': 7})
S = Sent
