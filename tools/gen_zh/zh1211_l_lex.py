"""Leksikon, warna tetap, dan terjemahan berwarna untuk Listening-21 (Mandarin HSK 1, Jumat 11 Des 2026): tema Hobi dan Hewan Peliharaan."""
import re
import zhlib
from zhlib import Sent
from zh1211_s import S  # LEX + FIX hari ini

zhlib.LEX.update({'房间': 'fáng jiān', '今年': 'jīn nián', '咪咪': 'mī mī', '东西': 'dōng xi', '人': 'rén', '怎么了': 'zěn me le'})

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

GLOSS.update({
 '起床': ['bangun', 'bangun tidur'], '上班': ['berangkat kerja', 'pergi bekerja', 'bekerja', 'kerja'], '下班': ['pulang kerja'], '上学': ['berangkat sekolah', 'pergi sekolah', 'sekolah'], '下课': ['pulang sekolah', 'selesai kelas', 'bubar kelas', 'selesai pelajaran'],
 '中午': ['siang'], '做饭': ['memasak', 'masak'], '读书': ['belajar', 'membaca'], '开车': ['mengemudi', 'menyetir'], '电视': ['televisi', 'TV'], '电脑': ['komputer'], '时间': ['waktu'],
 '小时': ['jam'], '分钟': ['menit'], '火车': ['kereta api', 'kereta'], '一下': ['sebentar', 'sejenak'], '可以': ['boleh', 'bisa'], '没事': ['tidak apa-apa'], '大学生': ['mahasiswa', 'mahasiswi'],
 '小学生': ['murid SD', 'siswa SD'], '中学生': ['siswa SMP', 'murid SMP'], '公司': ['perusahaan', 'kantor'], '早饭': ['sarapan'], '午饭': ['makan siang'], '晚饭': ['makan malam'], '坐': ['naik', 'duduk'],
 '正在': ['sedang'], '睡觉': ['tidur'], '工作': ['bekerja', 'pekerjaan', 'kerja'], '歌': ['lagu'], '书': ['buku'], '早上': ['pagi'], '下午': ['sore', 'siang'], '饭': ['nasi', 'makan'], '半': ['setengah'], '点': ['pukul', 'jam'],
 '孩子': ['anak'], '儿子': ['putra', 'anak laki-laki'], '车': ['mobil'], '问题': ['pertanyaan', 'masalah'], '晚': ['terlambat', 'lambat'], '找': ['mencari', 'menjemput'], '听': ['mendengarkan', 'mendengar'],
 '玩': ['bermain', 'main'], '到': ['tiba', 'sampai'], '来': ['datang'], '住': ['tinggal'], '十': ['sepuluh'], '二': ['dua'], '六': ['enam'], '四': ['empat'], '五': ['lima'], '七': ['tujuh'], '九': ['sembilan'],
})


GLOSS.update({
 '喜欢': ['suka', 'menyukai'], '爱': ['cinta', 'suka sekali', 'senang'], '唱': ['bernyanyi', 'menyanyi', 'nyanyi', 'menyanyikan'], '歌': ['lagu'], '玩': ['bermain', 'main', 'bersenang-senang'],
 '好玩儿': ['seru', 'menyenangkan'], '电影': ['film'], '听': ['mendengarkan', 'mendengar', 'dengar'], '好听': ['enak didengar', 'merdu', 'bagus'], '狗': ['anjing'], '猫': ['kucing'],
 '只': ['ekor'], '它': ['dia', 'ia'], '它们': ['mereka'], '写': ['menulis', 'tulis'], '星期天': ['hari Minggu', 'Minggu'], '会': ['bisa', 'akan', 'pandai'], '朋友': ['teman'], '本': ['buah', 'buku'],
 '都': ['semua', 'semuanya'], '漂亮': ['cantik', 'bagus'], '汉字': ['huruf Mandarin', 'aksara Mandarin'], '妹妹': ['adik perempuan', 'adikku'], '哥哥': ['kakak laki-laki', 'kakak'], '房间': ['kamar'],
 '再': ['lagi'], '岁': ['tahun'], '今年': ['tahun ini'], '觉得': ['merasa', 'menganggap'], '到': ['tiba', 'sampai'], '回家': ['pulang'], '睡觉': ['tidur'], '学习': ['belajar'], '电影院': ['bioskop'],
 '多少': ['berapa'], '钱': ['harga', 'uang'], '贵': ['mahal'], '想': ['mau', 'ingin', 'memikirkan'], '没有': ['tidak ada', 'tidak'], '妈妈': ['ibu'], '爸爸': ['ayah'], '儿子': ['putra', 'anak laki-laki'], '弟弟': ['adik laki-laki', 'adik'],
})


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
