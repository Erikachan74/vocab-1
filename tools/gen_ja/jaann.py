"""Anotator bacaan runtime: teks Jepang di prosa (di luar sel glyph .c / .rdc) otomatis ditumpuk dengan romaji di bawahnya
(furigana di atas bila berkanji). Kamus: D.ro = {teks: [kana_untuk_furigana, romaji]}. Teks tak dikenal dicatat di window.__unk (diuji)."""
ANN_JS = r"""
<script>
(function(){
var D=JSON.parse(document.getElementById('data').textContent),RO=D.ro||{};
var KEYS=Object.keys(RO).sort(function(a,b){return b.length-a.length});
var JP=/[぀-ヿ一-鿿ー々]/, RUN=/[぀-ヿ一-鿿ー々]+/g, KJ=/[一-鿿々]/;
window.__unk=[];
function cell(t,fg,ro){var s=document.createElement('span');s.className='g ann';
 s.innerHTML='<span class="c"><span class="fg">'+(fg&&KJ.test(t)?fg:'&nbsp;')+'</span><span class="h">'+t+'</span><span class="p"><span class="pr">'+ro+'</span></span></span>';return s}
function seg(run){var out=[],i=0;
 while(i<run.length){var hit=null;
  for(var k=0;k<KEYS.length;k++){if(run.substr(i,KEYS[k].length)===KEYS[k]){hit=KEYS[k];break}}
  if(!hit){window.__unk.push(run.substr(i,6));out.push(cell(run[i],'','?'));i++;continue}
  out.push(cell(hit,RO[hit][0],RO[hit][1]));i+=hit.length}
 return out}
function walk(root){
 var w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT,null),ns=[],n;
 while(n=w.nextNode()){if(!JP.test(n.nodeValue))continue;var p=n.parentElement;if(!p||p.closest('.c,.rdc,script,style,textarea,.ann'))continue;ns.push(n)}
 ns.forEach(function(n){var t=n.nodeValue,frag=document.createDocumentFragment(),pos=0,m;RUN.lastIndex=0;
  while((m=RUN.exec(t))){if(m.index>pos)frag.appendChild(document.createTextNode(t.slice(pos,m.index)));seg(m[0]).forEach(function(e){frag.appendChild(e)});pos=m.index+m[0].length}
  if(pos<t.length)frag.appendChild(document.createTextNode(t.slice(pos)));n.parentNode.replaceChild(frag,n)})}
var busy=false;function run(){if(busy)return;busy=true;try{walk(document.querySelector('main'))}finally{busy=false}}
new MutationObserver(function(){run()}).observe(document.querySelector('main'),{childList:true,subtree:true});
run();
})();
</script>
"""
ANN_CSS = """
.g.ann{margin-block:0;vertical-align:middle}
.ann .c .h{font-size:1em;line-height:1.25;font-weight:inherit}
.ann .c .fg{font-size:.6em}.ann .c .pr{font-size:.8em;color:var(--muted)}
.ann .c{padding:0 .5px}
"""
