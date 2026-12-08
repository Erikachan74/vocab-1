"""Leksikon, warna tetap, dan terjemahan berwarna untuk Listening-17 (Mandarin HSK 1, Rabu 9 Des 2026): tema Cuaca dan Pakaian."""
import re
import zhlib
from zhlib import Sent
from zh1209_s import S  # LEX + FIX hari ini

GLOSS = {
 '我': ['aku', 'saya'], '你': ['kamu'], '他': ['dia'], '她': ['dia'], '我们': ['kami', 'kita'], '他们': ['mereka'], '您': ['Anda'],
 '天气': ['cuaca'], '冷': ['dingin', 'kedinginan'], '热': ['panas', 'kepanasan'], '下雨': ['turun hujan', 'hujan'], '雨': ['hujan'], '雪': ['salju'], '下': ['turun'],
 '衣服': ['pakaian', 'baju'], '穿': ['memakai', 'mengenakan', 'pakai'], '件': ['buah'], '新': ['baru'], '好看': ['bagus', 'cantik'], '漂亮': ['cantik', 'indah'],
 '太': ['terlalu', 'sekali'], '真': ['sungguh', 'benar-benar'], '非常': ['sangat', 'amat'], '有点儿': ['agak'], '一点儿': ['sedikit'], '怎么样': ['bagaimana'], '白天': ['siang hari', 'siang'],
 '贵': ['mahal'], '便宜': ['murah'], '大': ['besar', 'deras'], '小': ['kecil'], '很': ['sangat'],
 '商店': ['toko'], '学校': ['sekolah'], '家': ['rumah'], '外边': ['di luar'], '医院': ['rumah sakit'], '电影': ['film'], '电影院': ['bioskop'], '中国': ['Tiongkok', 'Cina'],
 '买': ['membeli', 'beli'], '看': ['melihat', 'menonton', 'membaca', 'lihat'], '看见': ['melihat'], '说': ['berkata', 'bilang'], '给': ['memberi', 'kepada'], '想': ['mau', 'ingin'], '喜欢': ['suka'], '要': ['mau', 'ingin'],
 '妈妈': ['ibu'], '爸爸': ['ayah'], '女儿': ['putri', 'anak perempuan'], '朋友': ['teman'], '老师': ['guru'], '同学': ['teman sekelas'], '医生': ['dokter'], '生病': ['sakit'],
 '今天': ['hari ini'], '明天': ['besok'], '昨天': ['kemarin'], '星期六': ['hari Sabtu', 'Sabtu'], '星期天': ['hari Minggu', 'Minggu'], '现在': ['sekarang'], '晚上': ['malam'],
 '一': ['satu'], '两': ['dua'], '三': ['tiga'], '八十': ['delapan puluh'], '百': ['seratus'], '块': ['yuan'], '钱': ['uang'], '水': ['air'], '高兴': ['senang'], '喝': ['minum'], '吃': ['makan'],
 '不': ['tidak'], '没有': ['tidak ada', 'belum', 'tidak'], '没': ['tidak', 'belum'], '有': ['ada', 'punya'], '是': ['adalah'], '也': ['juga'], '都': ['semua', 'semuanya'],
 '休息': ['istirahat', 'beristirahat'], '学习': ['belajar'], '打电话': ['menelepon', 'telepon'], '谢谢': ['terima kasih'], '请问': ['permisi'], '汉语': ['bahasa Mandarin'], '手机': ['ponsel'],
 '知道': ['tahu'], '没关系': ['tidak apa-apa'], '对不起': ['maaf'], '什么': ['apa'], '谁': ['siapa'], '好': ['baik', 'bagus'], '回': ['pulang', 'kembali'], '去': ['pergi ke', 'pergi'],
 '小李': ['Xiao Li'], '小红': ['Xiao Hong'], '小明': ['Xiao Ming'], '小王': ['Xiao Wang'], '王先生': ['Pak Wang'], '大卫': ['David'], '李老师': ['Bu Li'],
}


def auto_tr(sent, text):
    """Terjemahan Indonesia berwarna: kata Indonesia yang padanannya jelas diberi warna kata Mandarinnya."""
    spans = []
    for t in sent.toks:
        if t['punct'] or not t['col'] or t['hz'] not in GLOSS: continue
        for cand in GLOSS[t['hz']]:
            hit = None
            for m in re.finditer(r'(?<![A-Za-z])' + re.escape(cand) + r'(?![A-Za-z])', text, re.I):
                if all(m.end() <= a or m.start() >= b for a, b, _ in spans):
                    hit = m; break
            if hit:
                spans.append((hit.start(), hit.end(), t['col'])); break
    spans.sort()
    out, pos = '', 0
    for a, b, c in spans:
        out += text[pos:a] + '<span class="hw w%d">%s</span>' % (c, text[a:b]); pos = b
    return out + text[pos:]


def rich(text):
    """Teks Indonesia yang memuat hanzi tema: beri warna tetap (hanya versi HTML)."""
    keys = sorted(zhlib.FIX, key=len, reverse=True)
    pat = re.compile('|'.join(re.escape(k) for k in keys))
    return pat.sub(lambda m: '<span class="hw w%d">%s</span>' % (zhlib.FIX[m.group(0)], m.group(0)), text)
