"""Leksikon, warna tetap, dan terjemahan berwarna untuk Listening-15 (Mandarin HSK 1, Selasa 8 Des 2026): tema Tempat dan Arah."""
import re
import zhlib
from zhlib import Sent
import zh1207_s   # leksikon dasar (kelas Senin); warna tetap Senin dibuang di bawah

zhlib.FIX.clear()
zhlib.LEX.update({
 # kata tema (儿 dipisah 'r' supaya cocok jumlah suku kata)
 '哪儿': 'nǎ r', '这儿': 'zhè r', '那儿': 'nà r', '书店': 'shū diàn', '电影院': 'diàn yǐng yuàn', '前边': 'qián bian', '后边': 'hòu bian', '外边': 'wài bian',
 '出租车': 'chū zū chē', '坐': 'zuò', '到': 'dào', '回': 'huí', '里': 'lǐ', '上': 'shàng', '医院': 'yī yuàn', '商店': 'shāng diàn', '超市': 'chāo shì',
 # pendukung
 '书': 'shū', '手机': 'shǒu jī', '桌子': 'zhuō zi', '电影': 'diàn yǐng', '看电影': 'kàn diàn yǐng', '打电话': 'dǎ diàn huà', '电话': 'diàn huà', '喂': 'wèi', '啊': 'a',
 '生病': 'shēng bìng', '病': 'bìng', '医生': 'yī shēng', '休息': 'xiū xi', '一下': 'yí xià', '上课': 'shàng kè', '学习': 'xué xí', '汉语': 'hàn yǔ', '没事': 'méi shì',
 '怎么': 'zěn me', '没关系': 'méi guān xi', '对不起': 'duì bu qǐ', '不客气': 'bú kè qi', '小时': 'xiǎo shí', '住': 'zhù', '老师': 'lǎo shī', '学生': 'xué sheng',
 '星期六': 'xīng qī liù', '星期天': 'xīng qī tiān', '下午': 'xià wǔ', '上午': 'shàng wǔ', '早上': 'zǎo shang', '现在': 'xiàn zài', '时候': 'shí hou', '明天': 'míng tiān',
 '看': 'kàn', '买': 'mǎi', '说': 'shuō', '给': 'gěi', '想': 'xiǎng', '去': 'qù', '来': 'lái', '在': 'zài', '家': 'jiā', '学校': 'xué xiào', '朋友': 'péng you', '哥哥': 'gē ge',
 '爸爸': 'bà ba', '妈妈': 'mā ma', '谢谢': 'xiè xie', '请问': 'qǐng wèn', '知道': 'zhī dào', '喜欢': 'xǐ huan', '高兴': 'gāo xìng', '工作': 'gōng zuò', '钱': 'qián', '水': 'shuǐ',
 '两': 'liǎng', '点': 'diǎn', '半': 'bàn', '本': 'běn', '个': 'gè', '很': 'hěn', '太': 'tài', '贵': 'guì', '大': 'dà', '小': 'xiǎo', '也': 'yě', '都': 'dōu', '没': 'méi', '有': 'yǒu', '没有': 'méi yǒu',
 '哪里': 'nǎ li', '中国': 'zhōng guó', '开车': 'kāi chē', '火车': 'huǒ chē', '飞机': 'fēi jī', '电脑': 'diàn nǎo', '公司': 'gōng sī', '再见': 'zài jiàn',
 '小李': 'xiǎo lǐ', '小红': 'xiǎo hóng', '小明': 'xiǎo míng', '王先生': 'wáng xiān sheng', '大卫': 'dà wèi', '先生': 'xiān sheng',
})
# warna tetap kata tema (1..7). Kata yang sering satu kalimat dibuat beda warna.
zhlib.FIX.update({'在': 1, '去': 2, '回': 2, '哪儿': 3, '这儿': 3, '那儿': 3, '里': 4, '外边': 4, '前边': 4, '后边': 4,
                  '学校': 5, '电影院': 5, '医院': 6, '书店': 6, '商店': 7, '出租车': 7})
S = Sent

GLOSS = {
 '我': ['aku', 'saya'], '你': ['kamu'], '他': ['dia'], '她': ['dia'], '我们': ['kami', 'kita'], '他们': ['mereka'], '您': ['Anda'],
 '在': ['berada di', 'ada di', 'di'], '去': ['pergi ke', 'pergi'], '回': ['pulang', 'kembali'], '哪儿': ['di mana', 'ke mana'], '这儿': ['di sini'], '那儿': ['di sana'],
 '学校': ['sekolah'], '医院': ['rumah sakit'], '商店': ['toko'], '书店': ['toko buku'], '电影院': ['bioskop'], '里': ['di dalam', 'dalam'], '外边': ['di luar', 'luar'], '前边': ['di depan', 'depan'], '后边': ['di belakang', 'belakang'],
 '出租车': ['taksi'], '坐': ['naik'], '到': ['tiba', 'sampai'], '超市': ['supermarket'], '家': ['rumah'], '书': ['buku'], '手机': ['ponsel', 'handphone'], '桌子': ['meja'], '电影': ['film'],
 '买': ['membeli', 'beli'], '看': ['melihat', 'menonton', 'membaca', 'lihat'], '说': ['berkata', 'bilang'], '给': ['memberi', 'kepada'], '想': ['mau', 'ingin'], '喜欢': ['suka'],
 '妈妈': ['ibu'], '爸爸': ['ayah'], '哥哥': ['kakak laki-laki', 'kakak'], '朋友': ['teman'], '老师': ['guru'], '学生': ['pelajar'], '医生': ['dokter'], '生病': ['sakit'], '病': ['sakit'],
 '今天': ['hari ini'], '明天': ['besok'], '星期六': ['hari Sabtu', 'Sabtu'], '星期天': ['hari Minggu', 'Minggu'], '下午': ['sore'], '上午': ['pagi'], '早上': ['pagi'], '现在': ['sekarang'],
 '两': ['dua'], '点': ['jam'], '半': ['setengah'], '一': ['satu'], '本': ['buah', 'buku'], '钱': ['uang'], '水': ['air'], '贵': ['mahal'], '高兴': ['senang'],
 '不': ['tidak'], '没有': ['tidak ada', 'belum', 'tidak'], '没': ['tidak', 'belum'], '有': ['ada', 'punya'], '是': ['adalah'], '也': ['juga'], '都': ['semua', 'semuanya'],
 '休息': ['istirahat', 'beristirahat'], '上课': ['belajar', 'masuk kelas'], '学习': ['belajar'], '住': ['menginap', 'tinggal'], '打电话': ['menelepon', 'telepon'], '谢谢': ['terima kasih'], '请问': ['permisi'],
 '知道': ['tahu'], '没关系': ['tidak apa-apa'], '对不起': ['maaf'], '小时': ['jam'], '怎么': ['bagaimana', 'dengan apa'], '什么': ['apa'], '谁': ['siapa'], '汉语': ['bahasa Mandarin'],
 '小李': ['Xiao Li'], '小红': ['Xiao Hong'], '小明': ['Xiao Ming'], '王先生': ['Pak Wang'], '大卫': ['David'],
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
