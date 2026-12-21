"""Leksikon, GLOSS, terjemahan berwarna Listening-35 (Mandarin HSK 1, Selasa 22 Des 2026): Belajar Mandarin dan Mengenal Tiongkok."""
import re
import zhlib
from zhlib import Sent
from zh1211_l_lex import GLOSS, auto_tr, rich
from zh1209_s import disp
import zh1217_l_lex  # LEX dasar

zhlib.LEX.update({'去年': 'qù nián', '明年': 'míng nián', '今年': 'jīn nián', '国': 'guó', '中文': 'zhōng wén', '大学生': 'dà xué sheng', '星期一': 'xīng qī yī', '星期二': 'xīng qī èr',
                  '星期三': 'xīng qī sān', '星期四': 'xīng qī sì', '星期五': 'xīng qī wǔ', '星期六': 'xīng qī liù', '星期天': 'xīng qī tiān', '李先生': 'lǐ xiān sheng', '书店': 'shū diàn',
                  '一些': 'yì xiē', '一点儿': 'yì diǎn r', '读书': 'dú shū', '汉字': 'hàn zì', '汉语': 'hàn yǔ', '中国': 'zhōng guó', '知道': 'zhī dao', '觉得': 'jué de', '非常': 'fēi cháng',
                  '看见': 'kàn jiàn', '听见': 'tīng jiàn', '学习': 'xué xí', '好玩儿': 'hǎo wán r', '小学': 'xiǎo xué', '中学': 'zhōng xué', '大学': 'dà xué', '说话': 'shuō huà'})
zhlib.FIX.clear()
# 学习, 非常 = 1; 汉语, 中文 = 2; 中国, 国 = 3; 去年, 看见 = 4; 今年, 少 = 5; 明年, 一些 = 6; 知道, 觉得 = 7
zhlib.FIX.update({'学习': 1, '非常': 1, '汉语': 2, '中文': 2, '中国': 3, '国': 3, '去年': 4, '看见': 4, '今年': 5, '少': 5, '明年': 6, '一些': 6, '知道': 7, '觉得': 7})
S = Sent

GLOSS.update({
 '学习': ['belajar', 'mempelajari'], '非常': ['sangat', 'sekali'], '汉语': ['bahasa Mandarin'], '中文': ['bahasa Mandarin'], '中国': ['Tiongkok'], '国': ['negara', 'negeri'],
 '去年': ['tahun lalu'], '今年': ['tahun ini'], '明年': ['tahun depan'], '看见': ['melihat', 'terlihat'], '少': ['sedikit'], '一些': ['beberapa', 'sedikit'], '知道': ['tahu', 'mengetahui'], '觉得': ['merasa', 'rasa', 'menurutku'],
 '汉字': ['aksara Han', 'huruf Mandarin', 'hanzi'], '字': ['huruf', 'aksara'], '写': ['menulis', 'tulis'], '读书': ['membaca', 'belajar'], '朋友': ['teman'], '认识': ['berkenalan', 'mengenal', 'kenal'],
 '大学生': ['mahasiswa'], '大学': ['universitas'], '小学': ['sekolah dasar'], '中学': ['sekolah menengah'], '书店': ['toko buku'], '书': ['buku'], '买': ['membeli', 'beli'], '便宜': ['murah'], '贵': ['mahal'],
 '好玩儿': ['menyenangkan', 'seru'], '好看': ['bagus', 'indah', 'cantik'], '星期一': ['hari Senin', 'Senin'], '星期二': ['hari Selasa', 'Selasa'], '星期三': ['hari Rabu', 'Rabu'], '星期四': ['hari Kamis', 'Kamis'],
 '星期五': ['hari Jumat', 'Jumat'], '星期六': ['hari Sabtu', 'Sabtu'], '星期天': ['hari Minggu', 'Minggu'], '岁': ['tahun (usia)', 'tahun'], '年': ['tahun'], '说': ['berkata', 'mengatakan', 'berbicara', 'bicara'],
 '听见': ['mendengar'], '会': ['bisa', 'akan'], '想': ['ingin', 'mau'], '去': ['pergi'], '来': ['datang'], '电话': ['telepon'], '家': ['rumah'], '爸爸': ['ayah', 'Ayah'], '妈妈': ['ibu', 'Ibu'],
 '老师': ['guru'], '学生': ['pelajar', 'murid'], '同学': ['teman sekelas'], '学校': ['sekolah'], '高兴': ['senang'], '喜欢': ['suka'], '很': ['sangat'], '不': ['tidak'], '没有': ['tidak', 'tidak ada'],
 '请': ['silakan', 'tolong'], '再': ['lagi'], '一下': ['sebentar'], '手机': ['ponsel'], '桌子': ['meja'], '多': ['banyak'], '太': ['terlalu'], '块': ['yuan', 'keping'], '钱': ['uang'], '儿子': ['putra', 'anak laki-laki'],
 '什么': ['apa'], '哪儿': ['mana', 'di mana'], '谁': ['siapa'], '几': ['berapa'], '时候': ['waktu'], '现在': ['sekarang'], '今天': ['hari ini'], '明天': ['besok'], '昨天': ['kemarin'],
 '小红': ['Xiao Hong'], '小明': ['Xiao Ming'], '小王': ['Xiao Wang'], '小李': ['Xiao Li'], '大卫': ['David'], '李先生': ['Tuan Li', 'Pak Li'], '王女士': ['Bu Wang'], '李老师': ['Bu Li', 'Pak Li', 'guru Li'],
 '好': ['baik', 'bagus'], '对不起': ['maaf'], '谢谢': ['terima kasih'], '再见': ['sampai jumpa'], '工作': ['bekerja', 'pekerjaan'], '看': ['melihat', 'membaca'], '做': ['melakukan', 'membuat'], '吃': ['makan'],
 '和': ['dan'], '都': ['semuanya', 'semua'], '也': ['juga'], '只': ['hanya'], '有': ['ada', 'punya'], '是': ['adalah'], '在': ['di'], '的': [], '大': ['besar'], '小': ['kecil'], '新': ['baru'],
})
