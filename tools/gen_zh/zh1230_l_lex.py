"""Leksikon, GLOSS, terjemahan berwarna Listening-47 (Mandarin HSK 1, Rabu 30 Des 2026): Film, Musik, dan Waktu Luang."""
import re
import zhlib
from zhlib import Sent
from zh1211_l_lex import GLOSS, auto_tr, rich
from zh1209_s import disp
import zh1229_l_lex  # LEX + GLOSS kumulatif (FIX hari ini diganti di bawah)

zhlib.LEX.update({'唱歌': 'chàng gē', '票': 'piào', '电影院': 'diàn yǐng yuàn', '好听': 'hǎo tīng', '好看': 'hǎo kàn', '好玩儿': 'hǎo wán r', '听见': 'tīng jiàn', '晚饭': 'wǎn fàn',
                  '女朋友': 'nǚ péng you', '男朋友': 'nán péng you', '开始': 'kāi shǐ', '休息': 'xiū xi', '星期天': 'xīng qī tiān', '星期六': 'xīng qī liù', '看书': 'kàn shū',
                  '外': 'wài', '外边': 'wài bian', '房间': 'fáng jiān', '只': 'zhǐ', '生日': 'shēng rì', '每': 'měi', '真': 'zhēn', '太': 'tài', '人': 'rén', '饭店': 'fàn diàn',
                  '大家': 'dà jiā', '请': 'qǐng', '下': 'xià', '个': 'gè', '半': 'bàn', '点': 'diǎn', '里': 'lǐ', '会': 'huì', '做': 'zuò', '想': 'xiǎng', '课': 'kè',
                  '早': 'zǎo', '睡觉': 'shuì jiào', '早上': 'zǎo shang', '上午': 'shàng wǔ', '下午': 'xià wǔ', '中午': 'zhōng wǔ', '吃饭': 'chī fàn', '做饭': 'zuò fàn',
                  '小红': 'xiǎo hóng', '小明': 'xiǎo míng', '小王': 'xiǎo wáng', '小李': 'xiǎo lǐ', '王老师': 'wáng lǎo shī', '老师': 'lǎo shī', '同学': 'tóng xué', '高兴': 'gāo xìng',
                  '米饭': 'mǐ fàn', '好吃': 'hǎo chī', '爸爸': 'bà ba', '妈妈': 'mā ma', '朋友': 'péng you', '家': 'jiā', '学校': 'xué xiào', '中国': 'zhōng guó',
                  '说': 'shuō', '听': 'tīng', '看': 'kàn', '歌': 'gē', '唱': 'chàng', '电视': 'diàn shì', '电影': 'diàn yǐng', '喜欢': 'xǐ huan', '经常': 'jīng cháng', '一会儿': 'yí huì r',
                  '知道': 'zhī dào', '觉得': 'jué de', '吗': 'ma', '呢': 'ne', '吧': 'ba', '没': 'méi'})
zhlib.FIX.clear()
# kata kunci hari ini punya warna tetap di semua baris
zhlib.FIX.update({'电影院': 1, '电影': 2, '电视': 3, '歌': 4, '唱歌': 5, '唱': 5, '听': 6, '好听': 7, '好看': 1, '好玩儿': 2, '休息': 3, '听见': 4, '晚饭': 5, '票': 6, '开始': 7,
                  '女朋友': 2, '星期天': 3, '喜欢': 4})
S = Sent

GLOSS.update({
 '电影院': ['bioskop', 'gedung bioskop'], '电影': ['film'], '电视': ['TV', 'televisi'], '歌': ['lagu'], '唱歌': ['menyanyi', 'bernyanyi', 'nyanyi'], '唱': ['menyanyikan', 'menyanyi', 'nyanyi'],
 '听': ['mendengarkan', 'mendengar', 'dengarkan', 'dengar'], '好听': ['enak didengar', 'merdu'], '好看': ['bagus', 'seru'], '好玩儿': ['seru', 'menyenangkan'], '休息': ['beristirahat', 'istirahat'],
 '听见': ['mendengar', 'terdengar', 'dengar'], '晚饭': ['makan malam'], '票': ['tiket', 'karcis'], '开始': ['mulai', 'dimulai'], '女朋友': ['pacar perempuan', 'pacar'], '男朋友': ['pacar laki-laki', 'pacar'],
 '星期天': ['hari Minggu', 'Minggu'], '星期六': ['hari Sabtu', 'Sabtu'], '喜欢': ['menyukai', 'suka'], '朋友': ['teman'], '看': ['menonton', 'melihat', 'membaca'], '饭店': ['restoran'],
 '房间': ['kamar'], '妈妈': ['ibu'], '爸爸': ['ayah'], '高兴': ['senang'], '小红': ['Xiao Hong'], '小明': ['Xiao Ming'], '小王': ['Xiao Wang'], '小李': ['Xiao Li'],
 '外边': ['di luar'], '中国': ['Tiongkok'], '生日': ['ulang tahun'], '经常': ['sering'], '一会儿': ['sebentar'], '下午': ['siang'], '晚上': ['malam'], '今天': ['hari ini'],
 '明天': ['besok'], '知道': ['tahu'], '觉得': ['merasa', 'menganggap'], '吃': ['makan'], '去': ['pergi'], '买': ['membeli', 'beli'], '块': ['yuan'], '分钟': ['menit'], '小时': ['jam'],
 '课': ['pelajaran'], '老师': ['guru'], '同学': ['teman sekelas'], '大家': ['semuanya'], '书': ['buku'], '做': ['membuat', 'melakukan'], '电脑': ['komputer'], '手机': ['ponsel'],
})
