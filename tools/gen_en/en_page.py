# -*- coding: utf-8 -*-
"""Halaman bergaya data (Vocab, Grammar+Writing) Inggris: pakai halaman lama sebagai cangkang, ganti judul, header, footer, dan data JSON."""
import re, json, html
ROOT = '/home/claude/vocab-1'
def jdump(o): return json.dumps(o, ensure_ascii=False).replace('</', '<\\/')
def shell_page(shell_path, out_path, title, h1, sub, how, footer, data):
    s = open(shell_path, encoding='utf-8').read()
    s = re.sub(r'<title>.*?</title>', lambda _: '<title>%s</title>' % html.escape(title), s, 1, flags=re.S)
    tools = re.search(r'<div class="tools">.*?</div>', s, re.S).group(0)
    head = ('<main class="wrap">\n  <div style="display:flex;flex-direction:column;gap:10px">\n    <h1>%s</h1>\n    <p class="sub" lang="id">%s</p>\n    <ol class="how" lang="id">%s</ol>\n    %s\n  </div>\n  ' %
            (html.escape(h1), sub, ''.join('<li>%s</li>' % x for x in how), tools))
    a = s.index('<main class="wrap">'); b = s.index('<nav class="tabs"')
    s = s[:a] + head + s[b:]
    s = re.sub(r'<footer class="ft".*?</footer>', lambda _: '<footer class="ft" lang="id">%s</footer>' % footer, s, 1, flags=re.S)
    s = re.sub(r'<script type="application/json" id="data">.*?</script>', lambda _: '<script type="application/json" id="data">%s</script>' % jdump(data), s, 1, flags=re.S)
    import os; os.makedirs(os.path.dirname(out_path), exist_ok=True)
    open(out_path, 'w', encoding='utf-8').write(s)
    print('ok', out_path, len(s))
