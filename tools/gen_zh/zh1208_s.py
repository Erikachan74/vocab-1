"""Leksikon bersama kelas Mandarin Selasa 8 Des 2026: Tempat dan Arah (HSK 1). Dasar = zh1207_s (LEX umum); warna tetap (FIX) diganti untuk tema hari ini."""
import json
import zhlib
from zhlib import Sent
import zh1207_s  # mengisi LEX dasar (dan FIX Senin, yang diganti di bawah)

import os
_W = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'zh1208_words.json')))
zhlib.LEX.update(_W['lex'])
zhlib.LEX.update({'书':'shū','书店':'shū diàn','外':'wài','边':'bian','出租车':'chū zū chē','超市':'chāo shì','下':'xià','上':'shàng','买':'mǎi','东西':'dōng xi',
                  '桌子':'zhuō zi','书包':'shū bāo','哪里':'nǎ li','那边':'nà bian','这边':'zhè bian','里面':'lǐ miàn','岁':'suì'})
zhlib.FIX.clear()
zhlib.FIX.update(_W['fix'])
S = Sent

import re as _re
_orig_py = Sent.py.fget
Sent.py = property(lambda self: _re.sub(r'(?<=[a-zāáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜü]) r\b', 'r', _orig_py(self)))  # 哪儿 -> nǎr (tampilan teks)
zhlib.LEX.update({'啊':'a','学习':'xué xí','会':'huì','现在':'xiàn zài','你好':'nǐ hǎo','我想':'wǒ xiǎng','中文':'zhōng wén','看':'kàn','电影':'diàn yǐng','做饭':'zuò fàn','了':'le'})


def disp(py):
    """pinyin LEX (nǎ r) -> tampilan (nǎr)."""
    return _re.sub(r'(?<=[a-zāáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜü]) r\b', 'r', py)
