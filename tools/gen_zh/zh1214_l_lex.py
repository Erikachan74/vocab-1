"""Leksikon, GLOSS, terjemahan berwarna Listening-23 (Mandarin HSK 1, Senin 14 Des 2026): Kesehatan."""
import re
import zhlib
from zh1211_l_lex import GLOSS, auto_tr, rich
from zh1214_s import S, disp

GLOSS.update({
 '病': ['sakit', 'penyakit'], '生病': ['sakit', 'jatuh sakit'], '看病': ['berobat', 'periksa ke dokter', 'ke dokter', 'periksa'], '医院': ['rumah sakit'], '医生': ['dokter'],
 '休息': ['istirahat', 'beristirahat'], '睡觉': ['tidur'], '没事': ['tidak apa-apa', 'tidak masalah'], '没关系': ['tidak apa-apa', 'tidak masalah'], '对不起': ['maaf'],
 '热': ['panas', 'kepanasan'], '冷': ['dingin', 'kedinginan'], '打电话': ['menelepon', 'telepon'], '给': ['kepada', 'untuk', 'memberi'], '多': ['banyak', 'lebih banyak'], '少': ['sedikit', 'kurang'],
 '能': ['bisa', 'boleh'], '不要': ['jangan'], '上课': ['masuk kelas', 'kelas', 'belajar'], '下课': ['pulang sekolah', 'selesai kelas'], '公司': ['kantor', 'perusahaan'], '工作': ['bekerja', 'kerja'],
 '昨天': ['kemarin'], '喂': ['halo'], '您': ['Anda'], '上午': ['pagi'], '见': ['bertemu', 'sampai jumpa'], '一些': ['sedikit', 'lebih'], '觉得': ['merasa'], '太': ['terlalu', 'sekali'],
 '时间': ['waktu'], '忙': ['sibuk'], '谢谢': ['terima kasih'], '电视': ['TV', 'televisi'], '上学': ['berangkat sekolah', 'sekolah'], '小红': ['Xiao Hong'], '小李': ['Xiao Li'], '小王': ['Xiao Wang'], '小明': ['Xiao Ming'], '大卫': ['David'],
 '女儿': ['putri', 'anak perempuan'], '爸爸': ['ayah'], '妈妈': ['ibu'], '老师': ['guru'], '朋友': ['teman'], '衣服': ['baju', 'pakaian'], '天气': ['cuaca'], '穿': ['memakai', 'pakai'], '件': ['helai'],
 '两': ['dua'], '天': ['hari'], '晚上': ['malam'], '早上': ['pagi'], '下午': ['sore'], '明天': ['besok'], '回': ['pulang', 'kembali'], '家': ['rumah'], '好': ['baik', 'bagus', 'baik-baik'],
})
