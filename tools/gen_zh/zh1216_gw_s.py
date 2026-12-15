"""Leksikon kelas Mandarin Rabu 16 Des 2026 (Grammar+Writing-26): Bepergian: Naik Kendaraan (HSK 1). Dasar = zh1214_s (LEX umum); warna tetap (FIX) untuk tema hari ini."""
import zhlib
from zhlib import Sent
import zh1214_s  # LEX dasar
from zh1209_s import disp

zhlib.LEX.update({'哪里': 'nǎ lǐ', '哪儿': 'nǎ r', '吃饭': 'chī fàn', '这里': 'zhè lǐ', '那里': 'nà lǐ'})
zhlib.FIX.clear()
# 坐 = 1; kendaraan (出租车 火车 飞机 车) = 2; 开车/开 = 3; 去/来 = 4; 到/回 = 5; 怎么 = 6; jam (点 半 分 小时 分钟) = 7
zhlib.FIX.update({'坐': 1, '出租车': 2, '火车': 2, '飞机': 2, '车': 2, '开车': 3, '开': 3, '去': 4, '来': 4, '到': 5, '回': 5, '怎么': 6,
                  '点': 7, '半': 7, '分': 7, '小时': 7, '分钟': 7})
S = Sent
