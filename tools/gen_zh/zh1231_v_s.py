"""Leksikon Vocab-48 Mandarin (Kamis 31 Des 2026): Tahun Baru: Kilas Balik dan Rencana (HSK 1; kata HSK 2 ditandai baru). Dasar = zh1231_l_lex (LEX umum + warna tetap tema)."""
import zhlib
from zhlib import Sent
import zh1231_l_lex  # LEX dasar + FIX tema hari ini
from zh1209_s import disp

zhlib.LEX.update({'字': 'zì', '半': 'bàn', '书': 'shū', '冷': 'lěng', '忙': 'máng', '你好': 'nǐ hǎo', '很好': 'hěn hǎo', '这个': 'zhè ge', '块': 'kuài', '一块': 'yí kuài',
                  '一起': 'yì qǐ', '一下': 'yí xià', '谢谢': 'xiè xie', '请': 'qǐng', '后': 'hòu', '明天': 'míng tiān', '做': 'zuò', '男': 'nán', '女': 'nǚ',
                  '上': 'shàng', '下': 'xià', '里': 'lǐ', '外': 'wài', '大': 'dà', '小': 'xiǎo', '多': 'duō', '少': 'shǎo', '快': 'kuài', '写': 'xiě', '星期': 'xīng qī',
                  '听': 'tīng', '读': 'dú', '说': 'shuō', '车': 'chē', '开': 'kāi', '去': 'qù', '来': 'lái', '玩': 'wán', '天': 'tiān', '前': 'qián', '三': 'sān',
                  '一些': 'yì xiē', '一个': 'yí gè', '一年': 'yì nián', '很想': 'hěn xiǎng', '我想': 'wǒ xiǎng', '不去': 'bú qù', '不爱': 'bú ài', '不想': 'bù xiǎng'})
S = Sent
