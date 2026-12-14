"""Leksikon kelas Mandarin Selasa 15 Des 2026 (Grammar+Writing-24): Di Rumah: Kamar dan Barang (HSK 1). Dasar = zh1214_s (LEX umum); warna tetap (FIX) untuk tema hari ini."""
import zhlib
from zhlib import Sent
import zh1214_s  # LEX dasar
from zh1209_s import disp

zhlib.LEX.update({
 '哪里': 'nǎ lǐ', '这里': 'zhè lǐ', '那里': 'nà lǐ', '这边': 'zhè biān', '那边': 'nà biān', '这些': 'zhè xiē', '那些': 'nà xiē', '哪些': 'nǎ xiē', '有的': 'yǒu de',
 '外': 'wài', '上边': 'shàng bian', '下边': 'xià bian', '前边': 'qián bian', '后边': 'hòu bian',
})
zhlib.FIX.clear()
# demonstratif = 1;桌子 2; 椅子/东西 3; 手机 4; 房间 5; kata arah (上 下 里 外) = 6; 住/找 = 7
zhlib.FIX.update({'这里': 1, '那里': 1, '哪里': 1, '这边': 1, '那边': 1, '这些': 1, '那些': 1, '哪些': 1, '有的': 1,
                  '桌子': 2, '椅子': 3, '东西': 3, '手机': 4, '房间': 5,
                  '上': 6, '下': 6, '里': 6, '外': 6, '上边': 6, '下边': 6, '前边': 6, '后边': 6, '外边': 6,
                  '住': 7, '找': 7})
S = Sent
