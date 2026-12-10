# -*- coding: utf-8 -*-
"""Tambahan en_page untuk 9 Des: pron() menampilkan bacaan (rd) selalu terlihat; blok 'sent5' (5 kalimat dari vocab) untuk Grammar+Writing."""
import re
from en_page import *
OLD_PRON = """r.innerHTML='<div class="top"><span class="pw">'+it.w+'</span><span class="ir">'+it.m+'</span></div>'+(it.n?'<p class="cn">'+it.n+'</p>':'')+"""
NEW_PRON = """var rd=(it.rd||[]).map(function(x){return '<li class="rw"><b>'+x[0]+'</b> <span class="rdr">'+x[1]+'</span>'+(x[2]?' = <span class="rda">'+x[2]+'</span>':'')+'</li>'}).join('');
    r.innerHTML='<div class="top"><span class="pw">'+it.w+'</span><span class="ir">'+it.m+'</span></div>'+(rd?'<ul class="rd">'+rd+'</ul>':'')+(it.n?'<p class="cn">'+it.n+'</p>':'')+"""
RD_CSS = ".rd{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:2px;font-size:.95rem}\n.rd .rdr{font-style:italic;color:var(--head,inherit)}\n.rd .rda{color:var(--muted)}\n"
def patch_pron(path):
    s = open(path, encoding='utf-8').read()
    assert OLD_PRON in s, 'pron lama tidak ditemukan'
    s = s.replace(OLD_PRON, NEW_PRON, 1)
    s = s.replace('</style>', RD_CSS + '</style>', 1)
    open(path, 'w', encoding='utf-8').write(s)
    print('patched pron', path)
