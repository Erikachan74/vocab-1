import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zh1231_l_data as D
from zh1231_hsk import report
sents = []
for sid, t, spk, d, ss in D.STORIES: sents += [D.S(a) for a, b in ss]
for sid, t, d, ls in D.DIALOGS: sents += [D.S(a) for k, n, a, b in ls]
for q in D.Q:
    sents.append(D.S(q['q'])); sents += [D.S(o) for o in q['opts']]
    for r, e, t in q['why']: sents.append(D.S(e))
    sents.append(D.S(q['ex2'][0]))
EXTRA = {'吃饭', '唱歌', '看书', '没', '北京', '新年', '没关系', '星期四', '星期五', '一些', '你好', '回家', '上海', '王先生', '先生', '王女士'}
bad = report(sents, EXTRA)
for w, (lv, s) in sorted(bad.items()): print(lv, w, '|', s)
print('token di luar hsk1:', len(bad))
