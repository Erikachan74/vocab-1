"""Leksikon bersama kelas Mandarin Jumat 11 Des 2026: Hobi dan Hewan Peliharaan (HSK 1). Dasar = zh1210_s (LEX umum); warna tetap (FIX) untuk tema hari ini."""
import zhlib
from zhlib import Sent
import zh1210_s  # LEX dasar (memuat zh1209_s dst.)
from zh1209_s import disp

zhlib.LEX.update({
 # tema hari ini (15 kata inti)
 '喜欢': 'xǐ huan', '爱': 'ài', '唱': 'chàng', '歌': 'gē', '玩': 'wán', '好玩儿': 'hǎo wán r', '电影': 'diàn yǐng', '听': 'tīng', '好听': 'hǎo tīng',
 '狗': 'gǒu', '猫': 'māo', '只': 'zhī', '它': 'tā', '写': 'xiě', '星期天': 'xīng qī tiān',
 # pendukung (semua HSK 1)
 '一些': 'yì xiē', '不要': 'bú yào', '请': 'qǐng', '会': 'huì', '朋友': 'péng you', '星期六': 'xīng qī liù', '都': 'dōu', '它们': 'tā men', '本': 'běn', '书': 'shū', '好看': 'hǎo kàn',
 '可爱': 'kě ài', '漂亮': 'piào liang', '汉字': 'hàn zì', '汉语': 'hàn yǔ', '说': 'shuō', '做': 'zuò', '吃': 'chī', '水果': 'shuǐ guǒ', '苹果': 'píng guǒ',
 '女朋友': 'nǚ péng you', '男朋友': 'nán péng you', '同学': 'tóng xué', '大家': 'dà jiā', '问': 'wèn', '学习': 'xué xí', '看见': 'kàn jiàn', '玩儿': 'wán r',
 '姐姐': 'jiě jie', '哥哥': 'gē ge', '妹妹': 'mèi mei', '弟弟': 'dì di', '星期': 'xīng qī', '六': 'liù', '天': 'tiān', '每': 'měi',
})
zhlib.FIX.clear()
# warna tetap kata tema (1..7)
zhlib.FIX.update({'喜欢': 1, '唱': 2, '歌': 2, '玩': 3, '好玩儿': 3, '电影': 4, '听': 5, '好听': 5, '狗': 6, '猫': 7, '只': 4, '它': 6, '爱': 7, '写': 1, '星期天': 2,
                  '会': 6, '朋友': 3})
S = Sent
