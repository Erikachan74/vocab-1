"""Generator halaman Jepang berhighlight (6 Des 2026). Kalimat ditulis per kata: '私 は 学生 です 。'
Kata: 'surface' (cari di LEX) | 'surface|romaji' (kana saja) | 'surface|kana|romaji' (kanji). '_' dalam romaji = spasi."""
import re, json, html, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'gen_zh'))
from zhlib import HL_CSS, shell_data_page, jdump, esc_attr   # noqa  (CSS highlight + pembungkus shell data yang sama)

NCOL = 7
PUNCT = {'。': '.', '、': ',', '？': '?', '！': '!', '「': '"', '」': '"'}
# partikel dan kata fungsi: warna teks biasa
PLAIN = {'は': 'wa', 'も': 'mo', 'か': 'ka', 'です': 'desu', 'ですか': 'desuka', 'では': 'dewa', 'ありません': 'arimasen',
         'の': 'no', 'を': 'o', 'に': 'ni', 'が': 'ga', 'さん': 'san', 'より': 'yori', 'と': 'to', 'ね': 'ne', 'よ': 'yo'}
LEX = {
 '私': ('わたし', 'watashi'), '先生': ('せんせい', 'sensei'), '学生': ('がくせい', 'gakusei'), '日本人': ('にほんじん', 'nihonjin'),
 'インドネシア人': ('インドネシアじん', 'indoneshiajin'), '今': ('いま', 'ima'), '何時': ('なんじ', 'nanji'), '半': ('はん', 'han'),
 '午前': ('ごぜん', 'gozen'), '午後': ('ごご', 'gogo'), '授業': ('じゅぎょう', 'jugyou'), '前': ('まえ', 'mae'), '後': ('あと', 'ato'),
 '一時': ('いちじ', 'ichiji'), '二時': ('にじ', 'niji'), '三時': ('さんじ', 'sanji'), '四時': ('よじ', 'yoji'), '五時': ('ごじ', 'goji'),
 '六時': ('ろくじ', 'rokuji'), '七時': ('しちじ', 'shichiji'), '八時': ('はちじ', 'hachiji'), '九時': ('くじ', 'kuji'),
 '十時': ('じゅうじ', 'juuji'), '十一時': ('じゅういちじ', 'juuichiji'), '十二時': ('じゅうにじ', 'juuniji'),
 '六時半': ('ろくじはん', 'rokujihan'), '七時半': ('しちじはん', 'shichijihan'), '八時半': ('はちじはん', 'hachijihan'), '九時半': ('くじはん', 'kujihan'),
 '二時半': ('にじはん', 'nijihan'), '三時半': ('さんじはん', 'sanjihan'), '十時半': ('じゅうじはん', 'juujihan'), '十二時半': ('じゅうにじはん', 'juunijihan'),
 '一': ('いち', 'ichi'), '二': ('に', 'ni'), '三': ('さん', 'san'), '四': ('よん', 'yon'), '五': ('ご', 'go'), '六': ('ろく', 'roku'),
 '七': ('なな', 'nana'), '八': ('はち', 'hachi'), '九': ('きゅう', 'kyuu'), '十': ('じゅう', 'juu'),
}
KANAONLY = {  # surface -> romaji
 'おはようございます': 'ohayou gozaimasu', 'こんにちは': 'konnichiwa', 'こんばんは': 'konbanwa', 'ありがとうございます': 'arigatou gozaimasu',
 'すみません': 'sumimasen', 'はじめまして': 'hajimemashite', 'よろしくおねがいします': 'yoroshiku onegaishimasu', 'さようなら': 'sayounara',
 'こちらこそ': 'kochirakoso', 'はい': 'hai', 'いいえ': 'iie', 'そうですか': 'sou desu ka', 'さとう': 'satou', 'たなか': 'tanaka', 'さくら': 'sakura',
 'アリ': 'ari', 'おはよう': 'ohayou', 'ありがとう': 'arigatou', 'おばさん': 'obasan', 'おばあさん': 'obaasan', 'ここ': 'koko', 'きって': 'kitte', 'きて': 'kite',
}


class Sent:
    def __init__(self, dsl, fix=None):
        self.dsl = dsl
        toks = []
        for t in dsl.split():
            p = t.split('|')
            s = p[0]
            if s in PUNCT:
                toks.append(dict(sf=s, kana=None, ro=None, punct=True, plain=True, col=None)); continue
            if len(p) == 3: kana, ro = p[1], p[2].replace('_', ' ')
            elif len(p) == 2: kana, ro = None, p[1].replace('_', ' ')
            elif s in LEX: kana, ro = LEX[s]
            elif s in PLAIN: kana, ro = None, PLAIN[s]
            elif s in KANAONLY: kana, ro = None, KANAONLY[s]
            else: raise KeyError('tidak ada di LEX: %s dalam %s' % (s, dsl))
            toks.append(dict(sf=s, kana=kana, ro=ro, punct=False, plain=(s in PLAIN), col=None))
        fix = fix or {}
        used = {fix[t['sf']] for t in toks if not t['plain'] and t['sf'] in fix}
        free = [c for c in range(1, NCOL + 1) if c not in used] or list(range(1, NCOL + 1))
        k = 0
        for t in toks:
            if t['plain']: continue
            if t['sf'] in fix: t['col'] = fix[t['sf']]
            else: t['col'] = free[k % len(free)]; k += 1
        self.toks = toks

    @property
    def jp(self):
        return ''.join(t['sf'] for t in self.toks)

    @property
    def ro(self):
        out = []
        for t in self.toks:
            if t['punct']:
                if out: out[-1] += PUNCT[t['sf']]
            else: out.append(t['ro'])
        s = ' '.join(out)
        return s[:1].upper() + s[1:]

    def glyph(self):
        h = []
        for t in self.toks:
            if t['punct']:
                if h: h[-1] = h[-1][:-len('</span>')] + '<span class="c"><span class="h">%s</span><span class="p">&nbsp;</span></span></span>' % t['sf']
                else: h.append('<span class="g"><span class="c"><span class="h">%s</span><span class="p">&nbsp;</span></span></span>' % t['sf'])
                continue
            cls = 'g' + (' w%d' % t['col'] if t['col'] else '')
            h.append('<span class="%s"><span class="c"><span class="h">%s</span><span class="p"><span class="pk">%s</span><span class="pr">%s</span></span></span></span>' % (cls, t['sf'], t['kana'] or '&nbsp;', t['ro']))
        return ''.join(h)

    def tr(self, text):
        used = set()
        def rep(m):
            key, txt = m.group(1), m.group(2)
            for i, t in enumerate(self.toks):
                if t['sf'] == key and i not in used and t['col']:
                    used.add(i); return '<span class="hw w%d">%s</span>' % (t['col'], txt)
            raise KeyError('kunci terjemahan tidak ketemu: %s dalam %s' % (key, self.dsl))
        return re.sub(r'\{([^:{}]+):([^{}]+)\}', rep, text)

    def tr_plain(self, text):
        return re.sub(r'\{([^:{}]+):([^{}]+)\}', r'\2', text)


def ex(sent, trans):
    return 'Contoh: %s (%s) = %s' % (sent.glyph(), sent.ro, sent.tr(trans))


def ex_plain(sent, trans):
    return 'Contoh: %s (%s) = %s' % (sent.jp, sent.ro, sent.tr_plain(trans))
