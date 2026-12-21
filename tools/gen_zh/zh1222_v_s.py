"""Leksikon Vocab-34 Mandarin (Selasa 22 Des 2026): Belajar Mandarin dan Mengenal Tiongkok (HSK 1). Dasar = zh1214_s (LEX umum); warna tetap (FIX) untuk tema hari ini."""
import zhlib
from zhlib import Sent
import zh1214_s  # LEX dasar
from zh1209_s import disp

zhlib.LEX.update({'学习': 'xué xí', '汉语': 'hàn yǔ', '中文': 'zhōng wén', '中国': 'zhōng guó', '国': 'guó', '年': 'nián', '去年': 'qù nián', '今年': 'jīn nián', '明年': 'míng nián',
                  '知道': 'zhī dao', '觉得': 'jué de', '非常': 'fēi cháng', '看见': 'kàn jiàn', '一些': 'yì xiē', '少': 'shǎo', '汉字': 'hàn zì', '写': 'xiě', '朋友': 'péng you', '认识': 'rèn shi',
                  '听见': 'tīng jiàn', '好玩儿': 'hǎo wán r', '一点儿': 'yì diǎn r', '读书': 'dú shū', '岁': 'suì', '书': 'shū', '字': 'zì', '老师': 'lǎo shī', '同学': 'tóng xué', '名字': 'míng zi'})
zhlib.FIX.clear()
# 学习, 非常 = 1; 汉语, 中文 = 2; 中国, 国 = 3; 去年, 看见 = 4; 今年, 少 = 5; 明年, 一些 = 6; 知道, 觉得 = 7; 年 = 6
zhlib.FIX.update({'学习': 1, '非常': 1, '汉语': 2, '中文': 2, '中国': 3, '国': 3, '去年': 4, '看见': 4, '今年': 5, '少': 5, '明年': 6, '一些': 6, '年': 6, '知道': 7, '觉得': 7,
                  '汉字': 2, '写': 3, '朋友': 4, '认识': 5})
S = Sent
