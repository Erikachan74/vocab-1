"""Leksikon, GLOSS, terjemahan berwarna Listening-29 (Mandarin HSK 1, Kamis 17 Des 2026): Telepon dan Janji Bertemu."""
import re
import zhlib
from zh1211_l_lex import GLOSS, auto_tr, rich
from zh1209_s import disp
from zhlib import Sent

zhlib.LEX.update({'说话': 'shuō huà', '听见': 'tīng jiàn', '对': 'duì', '星期四': 'xīng qī sì', '吃饭': 'chī fàn', '哪里': 'nǎ lǐ', '这里': 'zhè lǐ', '那里': 'nà lǐ',
                  '一起': 'yì qǐ', '打': 'dǎ', '等': 'děng', '时候': 'shí hou', '什么时候': 'shén me shí hou'})
zhlib.FIX.clear()
# telepon = 1; 喂 = 2; 手机 = 3; 号 = 4; waktu = 5; bertanya/bicara/dengar = 6; 等/一起 = 7
zhlib.FIX.update({'电话': 1, '打电话': 1, '喂': 2, '手机': 3, '号': 4, '时间': 5, '时候': 5, '现在': 5, '上午': 5, '昨天': 5,
                  '问': 6, '说话': 6, '听见': 6, '等': 7, '一起': 7})
S = Sent

GLOSS.update({
 '喂': ['halo'], '电话': ['telepon'], '打电话': ['menelepon', 'telepon', 'meneleponnya'], '手机': ['ponsel', 'HP'], '号': ['nomor', 'tanggal'], '问': ['bertanya', 'tanya'], '说话': ['berbicara', 'bicara'],
 '听见': ['mendengar', 'dengar', 'mendengarnya'], '时候': ['kapan', 'waktu'], '什么时候': ['kapan'], '现在': ['sekarang'], '上午': ['pagi'], '昨天': ['kemarin'], '时间': ['waktu luang', 'waktu'],
 '对': ['benar'], '认识': ['kenal', 'mengenal'], '等': ['menunggu', 'tunggu'], '一起': ['bersama', 'sama-sama'], '星期四': ['hari Kamis', 'Kamis'], '星期五': ['hari Jumat', 'Jumat'],
 '见': ['bertemu', 'ketemu'], '再': ['lagi', 'kembali'], '同学': ['teman sekelas', 'teman'], '课': ['pelajaran', 'kelas'], '女': ['wanita', 'perempuan'], '谁': ['siapa'], '事': ['urusan', 'perlu'], '没事': ['tidak apa-apa', 'tidak ada urusan'],
 '请': ['silakan', 'tolong'], '那': ['kalau begitu', 'itu'], '新': ['baru'], '忙': ['sibuk'], '睡觉': ['tidur'], '正在': ['sedang'], '在': ['di', 'sedang'], '会': ['akan', 'bisa'], '上课': ['belajar', 'kelas', 'pelajaran'],
 '医院': ['rumah sakit'], '中午': ['siang'], '下午': ['sore', 'siang'], '晚上': ['malam'], '月': ['bulan'], '点': ['pukul', 'jam'], '半': ['setengah'],
})
