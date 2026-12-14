"""Leksikon, GLOSS, terjemahan berwarna Listening-25 (Mandarin HSK 1, Selasa 15 Des 2026): Di Rumah, kamar dan barang."""
import re
import zhlib
from zh1211_l_lex import GLOSS, auto_tr, rich
from zh1209_s import disp
from zhlib import Sent

# kata hari ini (semua hsk1; 前边/后边/上边/下边/里边 = kata hsk1 + 边, sama dengan konvensi Vocab-14 dan Vocab-24)
zhlib.LEX.update({'这里': 'zhè lǐ', '那里': 'nà lǐ', '哪里': 'nǎ lǐ', '这边': 'zhè bian', '那边': 'nà bian', '这些': 'zhè xiē', '那些': 'nà xiē', '有的': 'yǒu de',
                  '前边': 'qián bian', '后边': 'hòu bian', '上边': 'shàng bian', '下边': 'xià bian', '里边': 'lǐ bian', '上': 'shàng', '下': 'xià', '外': 'wài', '对': 'duì',
                  '口': 'kǒu', '说话': 'shuō huà', '桌子': 'zhuō zi', '椅子': 'yǐ zi', '手机': 'shǒu jī', '东西': 'dōng xi', '住': 'zhù', '找': 'zhǎo', '房间': 'fáng jiān'})
zhlib.FIX.clear()
zhlib.FIX.update({'房间': 1, '桌子': 2, '椅子': 3, '手机': 4, '东西': 5, '住': 6, '找': 7, '这里': 1, '那里': 2, '哪里': 3, '这边': 4, '那边': 5, '这些': 6, '那些': 7})
S = Sent

GLOSS.update({
 '房间': ['kamar', 'ruangan'], '桌子': ['meja'], '椅子': ['kursi'], '手机': ['ponsel', 'HP'], '东西': ['barang', 'benda'], '住': ['tinggal'], '找': ['mencari', 'cari'],
 '这里': ['di sini', 'sini'], '那里': ['di sana', 'sana'], '哪里': ['mana', 'di mana'], '这边': ['sebelah sini', 'sini'], '那边': ['sebelah sana', 'sana', 'di sana'], '这些': ['semua ini', 'barang-barang ini', 'ini'], '那些': ['itu', 'yang itu'], '有的': ['sebagian', 'ada yang'],
 '前边': ['di depan', 'depan'], '后边': ['di belakang', 'belakang'], '上边': ['di atas', 'atas'], '下边': ['di bawah', 'bawah'], '里边': ['di dalam', 'dalam'], '上': ['di atas'], '里': ['di dalam'], '杯子': ['gelas', 'cangkir'], '书': ['buku'],
 '电脑': ['komputer'], '电视': ['TV', 'televisi'], '学校': ['sekolah'], '医院': ['rumah sakit'], '商店': ['toko'], '月': ['bulan'], '钱': ['uang', 'harga'], '块': ['yuan'], '便宜': ['murah'], '贵': ['mahal'], '大': ['besar'], '小': ['kecil'],
 '家': ['rumah'], '看见': ['melihat'], '知道': ['tahu'], '高兴': ['senang'], '谢谢': ['terima kasih'], '喜欢': ['suka'], '歌': ['lagu'], '听': ['mendengarkan'], '睡觉': ['tidur'], '晚上': ['malam'], '妹妹': ['adik perempuan'],
 '一下': ['sebentar'], '不要': ['jangan'], '新': ['baru'], '很': ['sangat'], '太': ['terlalu', 'sekali'], '多': ['banyak'], '朋友': ['teman'], '工作': ['bekerja', 'kerja'], '中国': ['Tiongkok'],
})
