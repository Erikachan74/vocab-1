"""Leksikon, GLOSS, terjemahan berwarna Listening-49 (Mandarin HSK 1, Kamis 31 Des 2026): Tahun Baru: Kilas Balik dan Rencana."""
import re
import zhlib
from zhlib import Sent
from zh1211_l_lex import GLOSS, auto_tr, rich
from zh1209_s import disp
import zh1230_l_lex  # LEX + GLOSS kumulatif (FIX hari ini diganti di bawah)

zhlib.LEX.update({'今年': 'jīn nián', '去年': 'qù nián', '明年': 'míng nián', '新': 'xīn', '新年': 'xīn nián', '年': 'nián', '家人': 'jiā rén', '学习': 'xué xí', '工作': 'gōng zuò',
                  '时间': 'shí jiān', '认识': 'rèn shi', '爱': 'ài', '钱': 'qián', '快乐': 'kuài lè', '希望': 'xī wàng', '现在': 'xiàn zài', '高兴': 'gāo xìng', '想': 'xiǎng',
                  '月': 'yuè', '号': 'hào', '岁': 'suì', '公司': 'gōng sī', '学校': 'xué xiào', '汉语': 'hàn yǔ', '飞机': 'fēi jī', '票': 'piào', '饺子': 'jiǎo zi', '电话': 'diàn huà',
                  '打电话': 'dǎ diàn huà', '喂': 'wèi', '千': 'qiān', '百': 'bǎi', '零': 'líng', '手机': 'shǒu jī', '北京': 'běi jīng', '回': 'huí', '回家': 'huí jiā', '哥哥': 'gē ge',
                  '姐姐': 'jiě jie', '好': 'hǎo', '多': 'duō', '一些': 'yì xiē', '忙': 'máng', '前': 'qián', '后': 'hòu', '星期五': 'xīng qī wǔ', '星期四': 'xīng qī sì',
                  '米饭': 'mǐ fàn', '电视': 'diàn shì', '电影': 'diàn yǐng', '看电视': 'kàn diàn shì', '事': 'shì', '带': 'dài', '请': 'qǐng', '谢谢': 'xiè xie', '你好': 'nǐ hǎo',
                  '上班': 'shàng bān', '休息': 'xiū xi', '昨天': 'zuó tiān', '明天': 'míng tiān', '今天': 'jīn tiān', '中国': 'zhōng guó', '汉字': 'hàn zì', '说': 'shuō',
                  '一起': 'yì qǐ', '经常': 'jīng cháng', '朋友': 'péng you', '吃': 'chī', '吃饭': 'chī fàn', '做': 'zuò', '买': 'mǎi', '贵': 'guì', '便宜': 'pián yi', '怎么样': 'zěn me yàng',
                  '同学': 'tóng xué', '小李': 'xiǎo lǐ', '小红': 'xiǎo hóng', '小明': 'xiǎo míng', '小王': 'xiǎo wáng', '再': 'zài', '只': 'zhǐ', '会': 'huì', '能': 'néng'})
zhlib.FIX.clear()
# kata kunci hari ini punya warna tetap di semua baris
zhlib.FIX.update({'今年': 1, '去年': 2, '明年': 3, '新年': 4, '新': 5, '家人': 6, '认识': 7, '工作': 1, '学习': 2, '时间': 3, '快乐': 4, '希望': 5, '钱': 6, '爱': 7})
S = Sent

GLOSS.update({
 '今年': ['tahun ini'], '去年': ['tahun lalu', 'tahun kemarin'], '明年': ['tahun depan'], '新': ['baru'], '新年': ['tahun baru'], '年': ['tahun'], '家人': ['keluarga', 'anggota keluarga'],
 '认识': ['mengenal', 'berkenalan', 'kenal'], '学习': ['belajar'], '工作': ['bekerja', 'pekerjaan', 'kerja'], '时间': ['waktu'], '快乐': ['bahagia', 'selamat'], '希望': ['berharap', 'harapan'],
 '钱': ['uang'], '爱': ['mencintai', 'menyukai', 'suka sekali', 'cinta'], '现在': ['sekarang'], '高兴': ['senang', 'gembira'], '想': ['ingin', 'mau', 'rindu', 'merindukan'], '月': ['bulan'], '号': ['tanggal'],
 '岁': ['tahun'], '公司': ['perusahaan', 'kantor'], '学校': ['sekolah'], '汉语': ['bahasa Mandarin'], '飞机': ['pesawat'], '票': ['tiket'], '饺子': ['pangsit', 'jiaozi'],
 '打电话': ['menelepon', 'telepon'], '电话': ['telepon'], '北京': ['Beijing'], '回家': ['pulang'], '回': ['pulang', 'kembali'], '哥哥': ['kakak laki-laki', 'kakak'], '姐姐': ['kakak perempuan', 'kakak'],
 '忙': ['sibuk'], '昨天': ['kemarin'], '明天': ['besok'], '今天': ['hari ini'], '手机': ['ponsel'], '再': ['lagi'], '一起': ['bersama'], '说': ['berkata', 'bilang', 'mengucapkan'],
 '星期五': ['hari Jumat', 'Jumat'], '星期四': ['hari Kamis', 'Kamis'], '贵': ['mahal'], '便宜': ['murah'], '上班': ['bekerja', 'berangkat kerja'], '休息': ['istirahat', 'beristirahat'],
})
