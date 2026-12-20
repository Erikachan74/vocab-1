"""Leksikon, GLOSS, terjemahan berwarna Listening-33 (Mandarin HSK 1, Senin 21 Des 2026): Pekerjaan dan Tempat Kerja."""
import re
import zhlib
from zhlib import Sent
from zh1211_l_lex import GLOSS, auto_tr, rich
from zh1209_s import disp
import zh1217_l_lex  # LEX dasar

zhlib.LEX.update({'回家': 'huí jiā', '星期一': 'xīng qī yī', '星期二': 'xīng qī èr', '星期三': 'xīng qī sān', '星期四': 'xīng qī sì', '星期五': 'xīng qī wǔ',
                  '王先生': 'wáng xiān sheng', '王女士': 'wáng nǚ shì', '王医生': 'wáng yī shēng', '杯': 'bēi', '第一': 'dì yī', '面条儿': 'miàn tiáo r'})
zhlib.FIX.clear()
# 工作 = 1; 公司 = 2; 忙 = 3; 上班/下班 = 4; 先生/女士/医生 (sapaan, profesi) = 5; 休息 = 6; 饭店/医院 (tempat kerja) = 7
zhlib.FIX.update({'工作': 1, '公司': 2, '忙': 3, '上班': 4, '下班': 4, '先生': 5, '女士': 5, '医生': 5, '王先生': 5, '王女士': 5, '王医生': 5,
                  '休息': 6, '饭店': 7, '医院': 7})
S = Sent

GLOSS.update({
 '工作': ['bekerja', 'pekerjaan', 'kerja'], '公司': ['perusahaan', 'kantor'], '忙': ['sibuk'], '上班': ['masuk kerja', 'berangkat kerja', 'bekerja', 'kerja'], '下班': ['pulang kerja'],
 '先生': ['tuan', 'Tuan', 'Pak', 'pria'], '女士': ['Bu', 'ibu', 'nyonya'], '医生': ['dokter'], '王先生': ['Tuan Wang', 'Pak Wang'], '王女士': ['Bu Wang'], '王医生': ['dokter Wang', 'Dokter Wang'],
 '医院': ['rumah sakit'], '饭店': ['restoran'], '休息': ['istirahat', 'beristirahat'], '看病': ['berobat', 'memeriksa', 'memeriksa pasien'], '生病': ['sakit'], '小朋友': ['anak kecil', 'anak'],
 '星期一': ['hari Senin', 'Senin'], '星期二': ['hari Selasa', 'Selasa'], '星期三': ['hari Rabu', 'Rabu'], '星期四': ['hari Kamis', 'Kamis'], '星期五': ['hari Jumat', 'Jumat'], '星期六': ['hari Sabtu', 'Sabtu'], '星期天': ['hari Minggu', 'Minggu'],
 '杯': ['gelas', 'cangkir', 'secangkir', 'segelas'], '茶': ['teh'], '水': ['air'], '第一': ['pertama'], '第': ['ke-', 'pertama'], '天': ['hari'], '半': ['setengah'], '点': ['pukul', 'jam'], '小时': ['jam'], '时间': ['waktu'],
 '面条儿': ['mi'], '米饭': ['nasi'], '饺子': ['pangsit'], '没有': ['tidak ada', 'tidak punya', 'tidak sempat', 'tidak'], '没关系': ['tidak apa-apa'], '对不起': ['maaf'], '谢谢': ['terima kasih'], '再见': ['sampai jumpa'],
 '起床': ['bangun'], '到': ['tiba', 'sampai'], '坐': ['naik', 'duduk'], '车': ['kendaraan', 'mobil'], '开车': ['mengemudi', 'menyetir'], '火车': ['kereta api', 'kereta'], '出租车': ['taksi'],
 '高兴': ['senang'], '喜欢': ['suka'], '再': ['lagi'], '来': ['datang'], '去': ['pergi'], '回家': ['pulang'], '回': ['pulang'], '外边': ['di luar'], '下雨': ['hujan', 'turun hujan'], '打电话': ['menelepon', 'telepon'],
 '请问': ['permisi'], '您': ['Anda'], '现在': ['sekarang'], '下午': ['sore'], '上午': ['pagi'], '中午': ['siang'], '晚上': ['malam'], '早上': ['pagi'], '今天': ['hari ini'], '明天': ['besok'],
 '孩子': ['anak'], '电脑': ['komputer'], '读': ['membaca', 'baca'], '书': ['buku', 'bacaan'], '新': ['baru'], '很': ['sangat'], '多': ['banyak'], '人': ['orang'], '看': ['melihat', 'membaca'],
 '小红': ['Xiao Hong'], '小明': ['Xiao Ming'], '小王': ['Xiao Wang'], '小李': ['Xiao Li'], '大卫': ['David'], '一起': ['bersama'], '不': ['tidak'], '没': ['tidak', 'belum'], '会': ['akan', 'bisa'],
 '喝': ['minum'], '吃': ['makan'], '晚饭': ['makan malam'], '想': ['ingin', 'mau'], '好': ['baik', 'bagus'], '家': ['rumah', 'sebuah'], '怎么': ['bagaimana'], '什么': ['apa'], '和': ['dan'], '只': ['hanya'], '有点儿': ['agak'],
})
