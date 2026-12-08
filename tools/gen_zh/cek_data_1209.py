import sys,json,re
sys.path.insert(0,'/home/claude/vocab-1/tools/gen_zh')
import zh1209_l_data as D
d=json.load(open('/tmp/hskz/r/New HSK (2025)/hsk_all_words.json'))
h1=set(d['hsk1']); chars=set(''.join(h1))
names={'小明','小红','小王','小李','王先生','大卫','李老师'}
allt=[]
for sid,t,spk,desc,ss in D.STORIES: allt+= [a for a,b in ss]
for sid,t,desc,ls in D.DIALOGS: allt+= [a for k,n,a,b in ls]
for q in D.Q: allt+=[q['q']]+q['opts']+[w[1] for w in q['why']]+[q['ex2'][0]]
bad=set(); toks=set()
for t in allt:
    for tk in t.split():
        hz=tk.split('|')[0]
        if re.search('[一-鿿]',hz): toks.add(hz)
for hz in sorted(toks):
    if hz in h1 or hz in names: continue
    bad.add(hz+('*' if all(c in chars for c in hz) else '!'))
print('bukan kata hsk1 (* = semua karakter hsk1):',sorted(bad))
for t in allt: D.S(t)
print('parse ok', len(allt))
