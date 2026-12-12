import os, sys
os.environ['LXSCAN'] = '1'
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ja1213_review as R, ja1213_lib as L
for f in [R.listening, R.reading, R.vocab] + [getattr(R, n) for n in ('pron','grammar','writing','kalimat') if hasattr(R, n)]:
    f()
print('MISSING', sorted(L.MISSING)); print('FALLBACK', len(L.FALLBACK)); [print(x) for x in L.FALLBACK[:20]]
