"""PDF Try-out 2 (JLPT N4): salin halaman ke folder sementara dengan transkrip 聴解 digabung ke tip (buat_pdf.py tidak memuat q.tr), lalu jalankan tools/buat_pdf.py."""
import re, json, os, shutil, subprocess, tempfile, sys
ROOT = '/home/claude/vocab-1'
SRC = ROOT + '/tryout-2/2027-01/tryout-2_sabtu_2_01_2027.html'
d = tempfile.mkdtemp(prefix='jt4pdf_')
dst = d + '/tryout-2_sabtu_2_01_2027.html'
s = open(SRC, encoding='utf-8').read()
m = re.search(r'(<script type="application/json" id="data">)(.*?)(</script>)', s, re.S)
D = json.loads(m.group(2))
for t in D['tabs']:
    for b in t['blocks']:
        if b['t'] == 'mcq':
            for q in b['qs']:
                if q.get('tr'):
                    q['tip'] = (q.get('tip') or '') + ' <span style="display:block;margin-top:6px"><b>Transkrip dan terjemahan:</b></span>' + q['tr']
                    q['tr'] = ''
s = s[:m.start(2)] + json.dumps(D, ensure_ascii=False).replace('</', '<\\/') + s[m.end(2):]
open(dst, 'w', encoding='utf-8').write(s)
subprocess.run([sys.executable, ROOT + '/tools/buat_pdf.py', dst], check=True)
shutil.copyfile(dst[:-5] + '.pdf', SRC[:-5] + '.pdf')
shutil.rmtree(d)
print('ok', SRC[:-5] + '.pdf')
