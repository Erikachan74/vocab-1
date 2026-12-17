"""Leksikon kelas Mandarin Jumat 18 Des 2026 (Grammar+Writing-30): Di Kelas: Belajar Bersama (HSK 1). Dasar = zh1214_s (LEX umum); warna tetap (FIX) untuk tema hari ini."""
import zhlib
from zhlib import Sent
import zh1214_s  # LEX dasar
from zh1209_s import disp

zhlib.LEX.update({'教室': 'jiào shì', '上课': 'shàng kè', '下课': 'xià kè', '问题': 'wèn tí', '大家': 'dà jiā', '你们': 'nǐ men', '她们': 'tā men',
                  '哪个': 'nǎ ge', '有些': 'yǒu xiē', '小朋友': 'xiǎo péng you', '读': 'dú', '写': 'xiě', '汉字': 'hàn zì', '懂': 'dǒng', '学': 'xué',
                  '老师': 'lǎo shī', '学生': 'xué sheng', '同学': 'tóng xué', '学习': 'xué xí', '汉语': 'hàn yǔ', '一下': 'yí xià',
                  '这个': 'zhè ge', '那个': 'nà ge', '他们': 'tā men', '一起': 'yì qǐ', '今天': 'jīn tiān', '哪些': 'nǎ xiē', '那些': 'nà xiē', '这些': 'zhè xiē',
                  '星期': 'xīng qī', '再': 'zài', '您': 'nín', '正在': 'zhèng zài', '没有': 'méi yǒu', '上午': 'shàng wǔ', '明天': 'míng tiān'})
zhlib.FIX.clear()
# 上课, 下课 = 1; 问, 问题 = 2; 给 = 3; 们, 大家, 你们, 她们, 都 = 4; 哪个, 哪些, 哪 = 5; 怎么 = 6; 一下, 可以 = 7
zhlib.FIX.update({'上课': 1, '下课': 1, '问': 2, '问题': 2, '给': 3, '大家': 4, '你们': 4, '她们': 4, '都': 4, '哪个': 5, '哪些': 5, '有些': 5, '怎么': 6, '一下': 7, '可以': 7})
S = Sent
