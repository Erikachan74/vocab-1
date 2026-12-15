"""Leksikon, GLOSS, terjemahan berwarna Listening-27 (Mandarin HSK 1, Rabu 16 Des 2026): Bepergian, naik kendaraan."""
import re
import zhlib
from zh1211_l_lex import GLOSS, auto_tr, rich
from zh1209_s import disp
from zhlib import Sent

# kata hari ini (semua hsk1)
zhlib.LEX.update({'飞机': 'fēi jī', '火车': 'huǒ chē', '饭店': 'fàn diàn', '饺子': 'jiǎo zi', '面条儿': 'miàn tiáo r', '星期五': 'xīng qī wǔ', '小明': 'xiǎo míng',
                  '星期六': 'xīng qī liù', '回家': 'huí jiā', '哪里': 'nǎ lǐ', '这里': 'zhè lǐ', '那里': 'nà lǐ'})
zhlib.FIX.clear()
zhlib.FIX.update({'飞机': 1, '火车': 2, '出租车': 3, '车': 3, '开车': 4, '开': 4, '坐': 6, '到': 7, '回': 5, '分钟': 1, '小时': 2, '半': 5, '怎么': 4, '电影院': 5, '饭店': 5})
S = Sent

GLOSS.update({
 '飞机': ['pesawat'], '火车': ['kereta api', 'kereta'], '出租车': ['taksi'], '车': ['mobil', 'kendaraan', 'taksi'], '开车': ['mengemudi', 'menyetir', 'mengemudikan mobil'], '开': ['berangkat', 'jalan'],
 '坐': ['naik'], '到': ['tiba', 'sampai'], '回': ['pulang', 'kembali'], '分钟': ['menit'], '小时': ['jam'], '半': ['setengah', 'lewat setengah'], '怎么': ['bagaimana', 'dengan apa', 'cara'],
 '电影院': ['bioskop'], '饭店': ['restoran'], '去': ['pergi', 'ke'], '来': ['datang'], '点': ['pukul', 'jam'], '钱': ['uang', 'harga', 'bayar'], '给': ['membayar', 'bayar', 'memberi', 'kepada'], '块': ['yuan'],
 '饺子': ['pangsit', 'jiaozi'], '米饭': ['nasi'], '面条儿': ['mi'], '面包': ['roti'], '大学生': ['mahasiswa'], '星期五': ['hari Jumat', 'Jumat'], '星期六': ['hari Sabtu', 'Sabtu'], '睡觉': ['tidur'], '早': ['lebih awal', 'awal', 'pagi'],
 '电话': ['telepon'], '打电话': ['menelepon', 'telepon'], '工作': ['bekerja', 'kerja'], '朋友': ['teman'], '中国': ['Tiongkok'], '高兴': ['senang'], '想': ['mau', 'ingin'], '玩': ['bermain', 'jalan-jalan'], '看': ['membaca', 'melihat', 'menonton'],
 '下班': ['pulang kerja'], '起床': ['bangun'], '晚': ['terlambat', 'lambat'], '做饭': ['memasak'], '做': ['membuat', 'memasak'], '吃': ['makan'], '饭': ['makan', 'nasi'], '觉得': ['merasa'], '贵': ['mahal'], '便宜': ['murah'],
 '见': ['bertemu'], '家': ['rumah'], '在': ['di'], '那里': ['di sana', 'sana'], '这里': ['di sini', 'sini'], '医院': ['rumah sakit'], '学校': ['sekolah'], '老师': ['guru'], '李老师': ['Bu Li', 'Pak Li'],
 '月': ['bulan'], '下': ['depan'], '个': [], '什么': ['apa'], '怎么样': ['bagaimana'], '一下': ['sebentar'], '休息': ['istirahat'], '读书': ['belajar'], '电视': ['TV', 'televisi'], '电影': ['film'],
})
