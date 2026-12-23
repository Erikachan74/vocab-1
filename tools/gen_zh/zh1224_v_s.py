"""Leksikon Vocab-38 Mandarin (Kamis 24 Des 2026): Di Restoran: Memesan Makanan (HSK 1; beberapa kata HSK 2 ditandai baru). Dasar = zh1223_v_s (LEX umum); warna tetap (FIX) untuk tema hari ini."""
import zhlib
from zhlib import Sent
import zh1223_v_s  # LEX dasar
from zh1209_s import disp

zhlib.LEX.update({'饭馆': 'fàn guǎn', '午饭': 'wǔ fàn', '包子': 'bāo zi', '位': 'wèi', '咖啡': 'kā fēi', '奶茶': 'nǎi chá', '绿茶': 'lǜ chá', '鱼': 'yú', '肉': 'ròu',
                  '面': 'miàn', '最': 'zuì', '就': 'jiù', '慢': 'màn', '不好意思': 'bù hǎo yì si', '洗手间': 'xǐ shǒu jiān', '菜': 'cài', '要': 'yào',
                  '好吃': 'hǎo chī', '多少': 'duō shao', '雨': 'yǔ', '九': 'jiǔ', '忙': 'máng', '晚饭': 'wǎn fàn', '请': 'qǐng', '一点儿': 'yì diǎn r',
                  '杯': 'bēi', '茶': 'chá', '钱': 'qián', '吃': 'chī', '喝': 'hē', '想': 'xiǎng', '点': 'diǎn', '哪里': 'nǎ li', '什么': 'shén me',
                  '我': 'wǒ', '你': 'nǐ', '他': 'tā', '她': 'tā', '们': 'men', '两': 'liǎng', '三': 'sān', '个': 'gè', '一': 'yī', '很': 'hěn', '不': 'bù', '去': 'qù', '在': 'zài',
                  '这': 'zhè', '几': 'jǐ', '是': 'shì', '有': 'yǒu', '和': 'hé'})
zhlib.FIX.clear()
# warna tetap per kata kunci (kata dalam satu kalimat dibuat berbeda)
zhlib.FIX.update({'饭馆': 1, '午饭': 2, '包子': 3, '位': 4, '咖啡': 5, '奶茶': 6, '绿茶': 7, '鱼': 1, '肉': 2, '面': 3, '最': 4, '就': 5, '慢': 6, '不好意思': 7, '洗手间': 1,
                  '菜': 2, '要': 3, '好吃': 4, '多少': 5})
S = Sent
