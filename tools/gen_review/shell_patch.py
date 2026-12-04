"""Menambah blok 'sumry' (ringkasan skor per bagian + 'yang masih lemah' + tombol ulangi) ke shell halaman data
(vocab/grammar). Dipakai halaman Evaluasi Sabtu/Minggu. patch(html) -> html.

Blok: {'t':'sumry','title':..,'rows':[{'label':..,'key':'<tabid>-<indeks blok>','tip':'saran bila skor < 70%'}]}
key = id tab + '-' + indeks blok di tab itu (sama dengan kunci skor di JS shell)."""

CSS = """
.srow{display:flex;justify-content:space-between;gap:10px;padding:8px 0;border-top:1px solid var(--line)}
.srow:first-of-type{border-top:0}.srow b{white-space:nowrap}
.weak{margin:10px 0 0;padding:10px 12px;border-left:4px solid var(--line);border-radius:8px;background:var(--soft)}
.weak.warn{border-left-color:var(--bad)}.weak.fine{border-left-color:var(--good)}
.weak ul{margin:6px 0 0;padding-left:20px}
"""

JS_FN = r"""
function sumry(card,b){
  card.innerHTML='';
  card.appendChild(el('h3',null,b.title||'Skor per bagian'));
  if(b.instr)card.appendChild(el('p','instr',b.instr));
  var box=el('div',null,'');card.appendChild(box);
  var weak=el('div','weak','');card.appendChild(weak);
  var rb=el('button','btn','Ulangi semua dari awal');rb.type='button';rb.style.marginTop='12px';
  rb.addEventListener('click',function(){location.hash='';location.reload()});card.appendChild(rb);
  function refresh(){
    var a=0,t=0,h='',lw=[],all=true;
    b.rows.forEach(function(r){
      var tot=totals[r.key]||0,sc=scores[r.key]||0;a+=sc;t+=tot;
      var pct=tot?Math.round(sc/tot*100):0;
      h+='<div class="srow"><span>'+r.label+'</span><b>'+sc+' dari '+tot+(tot?' ('+pct+'%)':'')+'</b></div>';
      if(tot&&pct<70)lw.push('<li><b>'+r.label+'</b>: '+(r.tip||'ulangi bagian ini.')+'</li>');
    });
    h+='<div class="srow"><span><b>Total</b></span><b>'+a+' dari '+t+(t?' ('+Math.round(a/t*100)+'%)':'')+'</b></div>';
    box.innerHTML=h;
    if(!a){weak.className='weak';weak.innerHTML='<b>Yang masih lemah</b><br>Kerjakan dulu soal di tab lain; ringkasan muncul di sini sambil jalan.'}
    else if(lw.length){weak.className='weak warn';weak.innerHTML='<b>Yang masih lemah (di bawah 70%)</b><ul>'+lw.join('')+'</ul>'}
    else{weak.className='weak fine';weak.innerHTML='<b>Yang masih lemah</b><br>Belum ada bagian di bawah 70%. Kalau masih ada soal yang belum dijawab, selesaikan dulu supaya ringkasan ini lengkap.'}
  }
  (window.__ref=window.__ref||[]).push(refresh);refresh();
}
"""

def patch(s):
    s = s.replace('</style>', CSS + '</style>', 1)
    old = "function updSum(){"
    assert old in s
    s = s.replace(old, "function updSum(){(window.__ref||[]).forEach(function(f){f()});", 1)
    s = s.replace("var tabs=D.tabs;", JS_FN + "\nvar tabs=D.tabs;", 1)
    old2 = "else if(b.t==='writing')writing(card,b);"
    assert old2 in s
    s = s.replace(old2, old2 + "\n    else if(b.t==='sumry')sumry(card,b);", 1)
    return s
