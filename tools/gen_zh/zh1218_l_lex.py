"""Leksikon, GLOSS, terjemahan berwarna Listening-31 (Mandarin HSK 1, Jumat 18 Des 2026): Di Kelas: Belajar Bersama."""
import re
import zhlib
from zhlib import Sent
from zh1211_l_lex import GLOSS, auto_tr, rich
from zh1209_s import disp
import zh1217_l_lex  # LEX dasar

zhlib.LEX.update({'面条儿': 'miàn tiáo r', '王老师': 'wáng lǎo shī', '回家': 'huí jiā', '星期五': 'xīng qī wǔ'})
zhlib.FIX.clear()
# masalah/pertanyaan = 1; 大家/你们/她们 (jamak) = 2; 哪个 = 3; 汉字/字/写 = 4; 书/书店 = 5; 老师/同学 = 6; 读/学习 = 7
zhlib.FIX.update({'问题': 1, '问': 1, '大家': 2, '你们': 2, '她们': 2, '哪个': 3, '哪': 3, '字': 4, '汉字': 4, '写': 4, '书': 5, '书店': 5, '女士': 5,
                  '老师': 6, '王老师': 6, '李老师': 6, '同学': 6, '读': 7, '读书': 7, '学习': 7, '汉语': 7})
S = Sent

GLOSS.update({
 '问题': ['pertanyaan', 'masalah'], '问': ['bertanya', 'tanya', 'menanyakan'], '大家': ['semuanya', 'semua orang', 'semua', 'kalian semua'], '你们': ['kalian'], '她们': ['mereka', 'keduanya'],
 '哪个': ['yang mana', 'mana'], '哪': ['yang mana', 'mana'], '字': ['huruf', 'karakter'], '汉字': ['huruf Mandarin', 'aksara Mandarin'], '写': ['menulis', 'tulis'], '读': ['membaca', 'baca'], '读书': ['membaca', 'belajar'],
 '书': ['buku'], '书店': ['toko buku'], '女士': ['ibu', 'wanita', 'perempuan'], '课': ['pelajaran', 'kelas'], '上课': ['belajar di kelas', 'pelajaran', 'belajar'], '下课': ['selesai kelas', 'kelas selesai'],
 '汉语': ['bahasa Mandarin'], '爱': ['cinta'], '学': ['belajar'], '小学生': ['murid SD', 'siswa SD'], '本': ['buah', 'buku'], '块': ['yuan'], '岁': ['tahun', 'tahun usia'],
 '大': ['besar', 'sulung', 'tua'], '女儿': ['putri', 'anak perempuan'], '小': ['kecil', 'bungsu', 'muda'], '知道': ['tahu'], '会': ['bisa', 'akan'], '只': ['hanya'], '都': ['semua', 'semuanya'],
 '米饭': ['nasi'], '面条儿': ['mi'], '午饭': ['makan siang'], '中午': ['siang'], '再': ['lagi'], '一下': ['sebentar', 'sekali'], '坐': ['duduk'], '没关系': ['tidak apa-apa'], '对不起': ['maaf'],
 '觉得': ['merasa', 'menganggap'], '怎么样': ['bagaimana'], '高兴': ['senang'], '喜欢': ['suka'], '中国': ['Tiongkok'], '王老师': ['Bu Wang', 'Pak Wang'], '李老师': ['Bu Li'],
 '小红': ['Xiao Hong'], '小明': ['Xiao Ming'], '小王': ['Xiao Wang'], '小李': ['Xiao Li'], '大卫': ['David'], '电脑': ['komputer'], '电影': ['film'], '用': ['memakai'],
})
