"""Leksikon kelas Mandarin Kamis 17 Des 2026 (Grammar+Writing-28): Telepon dan Janji Bertemu (HSK 1). Dasar = zh1214_s (LEX umum); warna tetap (FIX) untuk tema hari ini."""
import zhlib
from zhlib import Sent
import zh1214_s  # LEX dasar
from zh1209_s import disp

zhlib.LEX.update({'说话': 'shuō huà', '听见': 'tīng jiàn', '对': 'duì', '一起': 'yì qǐ', '等': 'děng', '时候': 'shí hou', '认识': 'rèn shi', '今天': 'jīn tiān',
                  '号': 'hào', '星期四': 'xīng qī sì', '星期五': 'xīng qī wǔ', '星期六': 'xīng qī liù', '星期': 'xīng qī', '吃饭': 'chī fàn', '打': 'dǎ', '喂': 'wèi',
                  '哪里': 'nǎ lǐ', '这里': 'zhè lǐ', '那里': 'nà lǐ', '一下': 'yí xià'})
zhlib.FIX.clear()
# 给 = 1; 打电话 = 2; 和 + 一起 = 3; 什么 + 时候 = 4; 时间 = 5; 请 + 等 = 6; 一下 + 号 + 月 = 7
zhlib.FIX.update({'给': 1, '打电话': 2, '和': 3, '一起': 3, '什么': 4, '时候': 4, '时间': 5, '请': 6, '等': 6, '一下': 7, '号': 7, '月': 7})
S = Sent
