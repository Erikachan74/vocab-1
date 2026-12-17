"""Leksikon Vocab-30 Mandarin (Jumat 18 Des 2026): Di Kelas: Belajar Bersama (HSK 1). Dasar = zh1214_s (LEX umum); warna tetap (FIX) untuk tema hari ini."""
import zhlib
from zhlib import Sent
import zh1214_s  # LEX dasar
from zh1209_s import disp

zhlib.LEX.update({'教室': 'jiào shì', '上课': 'shàng kè', '下课': 'xià kè', '问题': 'wèn tí', '大家': 'dà jiā', '你们': 'nǐ men', '她们': 'tā men',
                  '哪个': 'nǎ ge', '有些': 'yǒu xiē', '小朋友': 'xiǎo péng you', '读': 'dú', '写': 'xiě', '汉字': 'hàn zì', '懂': 'dǒng', '学': 'xué',
                  '老师': 'lǎo shī', '学生': 'xué sheng', '同学': 'tóng xué', '学习': 'xué xí', '汉语': 'hàn yǔ', '一下': 'yí xià', '写好': 'xiě hǎo',
                  '这个': 'zhè ge', '那个': 'nà ge', '他们': 'tā men', '一起': 'yì qǐ', '等': 'děng', '时候': 'shí hou', '认识': 'rèn shi', '今天': 'jīn tiān',
                  '吃饭': 'chī fàn', '这些': 'zhè xiē', '星期五': 'xīng qī wǔ', '星期': 'xīng qī', '再': 'zài', '您': 'nín', '哪里': 'nǎ lǐ', '这里': 'zhè lǐ'})
zhlib.FIX.clear()
# 上课, 下课 = 1; 问题, 问 = 2; 大家, 你们, 她们 = 3; 哪个 = 4; 有些, 小朋友 = 5; 读, 写, 汉字 = 6; 教室, 懂, 学 = 7
zhlib.FIX.update({'上课': 1, '下课': 1, '问题': 2, '问': 2, '大家': 3, '你们': 3, '她们': 3, '哪个': 4, '有些': 5, '小朋友': 5, '读': 6, '写': 6, '汉字': 6,
                  '教室': 7, '懂': 7, '学': 7})
S = Sent
