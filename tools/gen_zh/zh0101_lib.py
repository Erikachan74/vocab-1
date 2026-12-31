"""Pustaka Evaluasi Fase 1 (review-19, Mandarin HSK 1, Jumat 1 Jan 2027): leksikon gabungan + pembantu soal (DSL kalimat per kata dengan highlight)."""
import sys, os, random, re, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'gen_review'))
import zhlib
from zhlib import *
import zh1231_gw_s  # LEX dasar + kata minggu terakhir
from zh1209_s import disp

zhlib.FIX.clear()
zhlib.LEX.update({'星期天': 'xīng qī tiān', '星期六': 'xīng qī liù', '二十四': 'èr shí sì', '四十': 'sì shí', '三十': 'sān shí', '二十': 'èr shí', '十': 'shí', '五': 'wǔ',
                  '去年': 'qù nián', '今年': 'jīn nián', '明年': 'míng nián', '新年': 'xīn nián', '足球': 'zú qiú', '篮球': 'lán qiú', '踢': 'tī', '打': 'dǎ', '跑': 'pǎo',
                  '唱': 'chàng', '歌': 'gē', '帮': 'bāng', '帮忙': 'bāng máng', '完': 'wán', '看完': 'kàn wán', '碗': 'wǎn', '一个': 'yí gè', '电影票': 'diàn yǐng piào',
                  '票': 'piào', '开始': 'kāi shǐ', '饭店': 'fàn diàn', '好听': 'hǎo tīng', '好看': 'hǎo kàn', '好玩儿': 'hǎo wánr', '运动': 'yùn dòng', '一起': 'yì qǐ',
                  '希望': 'xī wàng', '快乐': 'kuài lè', '认识': 'rèn shi', '时间': 'shí jiān', '中国': 'zhōng guó', '汉语': 'hàn yǔ', '便宜': 'pián yi', '旅游': 'lǚ yóu',
                  '经常': 'jīng cháng', '身体': 'shēn tǐ', '四': 'sì', '三': 'sān', '口': 'kǒu'})
S = Sent
random.seed(20270101)
ROOT = '/home/claude/vocab-1'
H1 = json.load(open('/tmp/hsk/New HSK (2025)/hsk_all_words.json'))['hsk1']

_orig_tr = Sent.tr


def _tr(self, text):
    """Terjemahan berwarna; kunci tanpa pasangan dibiarkan polos (lebih longgar dari zhlib)."""
    used = set()

    def rep(m):
        key, txt = m.group(1), m.group(2)
        if not txt: return ''
        for i, t in enumerate(self.toks):
            if t['hz'] == key and i not in used and t['col']:
                used.add(i); return '<span class="hw w%d">%s</span>' % (t['col'], txt)
        return txt
    return re.sub(r'\{([^:{}]+):([^{}]*)\}', rep, text)


Sent.tr = _tr


def shuf(opts, ans, why):
    perm = list(range(len(opts))); random.shuffle(perm)
    return [opts[i] for i in perm], perm.index(ans), [why[i] for i in perm]


def mq(q, opts, ans, why, tip, shuffle=True):
    if shuffle: opts, ans, why = shuf(opts, ans, why)
    return dict(q=q, opts=opts, ans=ans, why=[kw(w) for w in why], tip=tip)


def G(*sents): return [s.glyph() for s in sents]
def idq(t): return '<span lang="id">%s</span>' % t
def E(dsl, tr): return ex(S(dsl), tr)
