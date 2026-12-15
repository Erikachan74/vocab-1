"""Leksikon Vocab-26 Mandarin (Rabu 16 Des 2026): Bepergian: Naik Kendaraan (HSK 1). Dasar = zh1214_s (LEX umum); warna tetap (FIX) untuk tema hari ini."""
import zhlib
from zhlib import Sent
import zh1214_s  # LEX dasar
from zh1209_s import disp

zhlib.LEX.update({'飞机': 'fēi jī', '火车': 'huǒ chē', '出租车': 'chū zū chē', '车': 'chē', '开车': 'kāi chē', '坐': 'zuò', '到': 'dào', '开': 'kāi', '回': 'huí',
                  '分钟': 'fēn zhōng', '小时': 'xiǎo shí', '怎么': 'zěn me', '半': 'bàn', '电影院': 'diàn yǐng yuàn', '饭店': 'fàn diàn',
                  '一点儿': 'yì diǎn r', '一半': 'yí bàn', '我们': 'wǒ men', '你好': 'nǐ hǎo', '会': 'huì', '哪里': 'nǎ lǐ'})
zhlib.FIX.clear()
# kendaraan = 1; 开/开车 = 2; 坐 = 3; 到 = 4; 回 = 5; tempat (电影院, 饭店) = 6; 怎么 = 7; waktu (分钟, 小时, 半) = 7
zhlib.FIX.update({'飞机': 1, '火车': 1, '出租车': 1, '车': 1, '开车': 2, '开': 2, '坐': 3, '到': 4, '回': 5, '电影院': 6, '饭店': 6,
                  '怎么': 7, '分钟': 7, '小时': 7, '半': 7})
S = Sent
