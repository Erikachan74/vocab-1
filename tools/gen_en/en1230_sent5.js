function sent5(card,b){
  card.innerHTML='';
  card.appendChild(el('h3',null,b.title));
  card.appendChild(el('p','instr',b.instr));
  card.appendChild(el('div','blk','<p class="pill">Tingkat</p><p>'+b.level+'</p>'));
  var areas=[];
  function words(t){return (t.trim().match(/\S+/g)||[]).length}
  function nsent(t){return (t.match(/[^.!?。！？]+[.!?。！？]+|[^.!?。！？]+$/g)||[]).filter(function(x){return x.trim()}).length}
  b.items.forEach(function(it,i){
    var box=el('div','qb');
    box.innerHTML='<p class="qline"><span class="qn">Soal '+(i+1)+'</span><span class="qx"><b>'+it.w+'</b> <span class="ir">'+it.ipa+' · '+it.pos+'</span> = <span lang="id">'+it.mean+'</span></span></p><p class="sub" lang="id">Konteks: '+it.ctx+'</p>';
    var ta=el('textarea','wr');ta.rows=3;ta.setAttribute('aria-label','Kalimat soal '+(i+1));ta.placeholder='Tulis satu kalimat dengan “'+it.w+'”...';box.appendChild(ta);
    var cnt=el('p','sub','');box.appendChild(cnt);
    var crits=[
      {l:'Memakai kata target “'+it.w+'”',f:function(t){return new RegExp(it.re,'i').test(t)}},
      {l:'Minimal 10 kata',f:function(t){return words(t)>=10}},
      {l:'Tepat satu kalimat',f:function(t){return nsent(t)===1}},
      {l:'Diawali huruf kapital dan diakhiri tanda baca (. ! ?)',f:function(t){return /^[A-Z]/.test(t.trim())&&/[.!?]\s*$/.test(t.trim())}},
      {l:'Level B2+: ada klausa bertingkat atau penghubung (because / although / which / who / when / while / since / so / but / participle)',f:function(t){return /\b(because|although|though|which|who|whom|whose|when|while|whereas|since|so that|so|but|before|after|once|if|unless|as|that)\b|(^|[.!?]\s+|,\s+)(having|not|\w+ing|\w+ed)\b/i.test(t)}},
      {l:'Bonus: memakai pola hari ini (perbandingan seperti the more …, the less … / twice as … as / far more, bentuk masa depan seperti be due to / be bound to / will have + V3, atau bahasa tren seperti rise by / account for)',f:function(t){return /\bthe (more|less|fewer|greater|higher|lower)\b[^.?!]+\bthe (more|less|fewer|greater|higher|lower)\b|\b(twice|three times|half) as\b|\b(far|much|considerably) (more|less|fewer)\b|\bby far the\b|\b(is|are|was|were) (due|set|bound|about) to\b|\bwill have \w+\b|\b(rise|rose|fall|fell|increase|increased|climb|climbed)\b[^.?!]{0,25}\bby\b|\baccount(s)? for\b/i.test(t)},bonus:true}
    ];
    var ul=el('ul','ck');crits.forEach(function(c){ul.appendChild(el('li',null,c.l+(c.bonus?' (tidak wajib)':'')))});box.appendChild(ul);
    function run(){var t=ta.value;cnt.textContent=words(t)+' kata · '+nsent(t)+' kalimat';
      crits.forEach(function(c,k){var ok=false;try{ok=c.f(t)}catch(e){}ul.children[k].className=t.trim()?(ok?'ok':(c.bonus?'':'no')):''})}
    ta.addEventListener('input',run);run();areas.push(ta);
    box.appendChild(el('details','det','<summary>Contoh kalimat model, terjemahan, catatan, dan kesalahan umum</summary><div class="mdl" style="margin-top:8px"><p>'+it.model+'</p><p class="ir tr" lang="id">'+it.tr+'</p></div><div class="blk" style="margin-top:8px"><p class="pill">Catatan pemakaian</p><p lang="id">'+it.note+'</p></div><div class="blk"><p class="pill">Kesalahan umum</p><p lang="id">'+it.err+'</p></div>'));
    card.appendChild(box);
  });
  card.appendChild(el('div','summary','<b>Koreksi oleh Claude.</b> Halaman ini tidak bisa menilai kalimat bebas, jadi centang di atas hanya memeriksa hal yang bisa dihitung (bukan benar/salah mutlak). Tekan tombol di bawah, lalu tempel hasilnya di Project khusus (mis. “Koreksi Writing”) di aplikasi Claude. Skor kelas tidak dihitung dari bagian ini.'));
  var cb=el('button','btn','Salin untuk dikoreksi Claude');cb.type='button';
  var msg=el('p','sub','');msg.setAttribute('aria-live','polite');
  cb.addEventListener('click',function(){
    var txt=b.copy_head+'\n\n';
    b.items.forEach(function(it,i){txt+=(i+1)+'. Kata target: '+it.w+' ('+it.ipa+', '+it.pos+') = '+it.mean+'\nKonteks: '+it.ctx+'\nKalimat saya: '+(areas[i].value.trim()||'(belum ditulis)')+'\n\n'});
    txt+=b.copy_tail;
    function ok(){msg.textContent='Tersalin. Tempel di Project koreksi Writing.'}
    function fb(){var t=el('textarea');t.value=txt;t.style.position='fixed';t.style.opacity='0';document.body.appendChild(t);t.select();try{document.execCommand('copy');ok()}catch(e){msg.textContent='Gagal menyalin. Blok teksnya manual.'}document.body.removeChild(t)}
    if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(txt).then(ok,fb)}else{fb()}
  });
  card.appendChild(cb);card.appendChild(msg);
}
