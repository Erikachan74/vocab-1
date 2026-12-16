"""Leksikon Vocab-28 Mandarin (Kamis 17 Des 2026): Telepon dan Janji Bertemu (HSK 1). Dasar = zh1214_s (LEX umum); warna tetap (FIX) untuk tema hari ini."""
import zhlib
from zhlib import Sent
import zh1214_s  # LEX dasar
from zh1209_s import disp

zhlib.LEX.update({'说话': 'shuō huà', '听见': 'tīng jiàn', '对': 'duì', '一起': 'yì qǐ', '等': 'děng', '时候': 'shí hou', '认识': 'rèn shi', '今天': 'jīn tiān',
                  '号': 'hào', '星期四': 'xīng qī sì', '十': 'shí', '听': 'tīng', '你好': 'nǐ hǎo', '等你': 'děng nǐ', '不对': 'bú duì', '一下': 'yí xià',
                  '打': 'dǎ', '吃饭': 'chī fàn', '什么时候': 'shén me shí hou', '哪里': 'nǎ lǐ', '星期': 'xīng qī'})
zhlib.FIX.clear()
# telepon (电话, 打电话) = 1; 喂 = 2; 手机 = 3; 号 = 4; bicara/tanya/dengar (说话, 问, 听见) = 5; waktu (时间, 时候, 现在, 上午, 昨天) = 6; 等, 一起 = 7; 对 = 2; 认识 = 3
zhlib.FIX.update({'电话': 1, '打电话': 1, '喂': 2, '手机': 3, '号': 4, '说话': 5, '问': 5, '听见': 5, '时间': 6, '时候': 6, '现在': 6, '上午': 6, '昨天': 6,
                  '等': 7, '一起': 7, '对': 2, '认识': 3})
S = Sent
