(function(){
  var root=document.body.dataset.root||'';
  var KEY='mm-done';
  function load(){try{return JSON.parse(localStorage.getItem(KEY)||'{}')}catch(e){return{}}}
  function save(d){try{localStorage.setItem(KEY,JSON.stringify(d))}catch(e){}}
  function $(s,c){return (c||document).querySelector(s)} function $$(s,c){return Array.prototype.slice.call((c||document).querySelectorAll(s))}
  // math
  function renderMath(){ if(window.renderMathInElement){ renderMathInElement(document.body,{delimiters:[{left:'$$',right:'$$',display:true},{left:'\\[',right:'\\]',display:true},{left:'\\(',right:'\\)',display:false}],ignoredTags:['script','noscript','style','textarea','pre','code','input'],throwOnError:false}); document.documentElement.classList.add('math-ready'); } }
  if(document.readyState!=='loading') renderMath(); else document.addEventListener('DOMContentLoaded',renderMath);
  // theme
  $('.theme').addEventListener('click',function(){var t=document.documentElement.dataset.theme==='dark'?'light':'dark';document.documentElement.dataset.theme=t;try{localStorage.setItem('mm-theme',t)}catch(e){}});
  // mobile menu
  var mb=$('.menu');mb.addEventListener('click',function(){var o=document.body.classList.toggle('nav-open');mb.setAttribute('aria-expanded',o)});
  $('.main').addEventListener('click',function(){document.body.classList.remove('nav-open')});
  // progress
  function refresh(){
    var d=load(),total=window.MM_TOTAL||0,n=0;
    Object.keys(d).forEach(function(k){if(d[k])n++});
    $$('[data-qid]').forEach(function(el){ if(el.classList.contains('donebox')) el.checked=!!d[el.dataset.qid]; else el.classList.toggle('is-done',!!d[el.dataset.qid]); });
    var pt=$('#prog-text'),pb=$('#prog-bar'); if(pt) pt.textContent=n+' / '+total; if(pb) pb.style.width=(total?100*n/total:0)+'%';
    var mods=window.MM_MODS||{};
    Object.keys(mods).forEach(function(m){var ids=mods[m],c=ids.filter(function(i){return d[i]}).length;
      $$('[data-mod="'+m+'"]').forEach(function(e){e.textContent=c+'/'+ids.length});
      $$('[data-modbar="'+m+'"]').forEach(function(e){e.style.width=(100*c/ids.length)+'%'});
      $$('[data-modtext="'+m+'"]').forEach(function(e){e.textContent=c+' / '+ids.length+' done'});});
    var cont=$('#continue'); if(cont&&window.MM_INDEX){var next=window.MM_INDEX.filter(function(x){return x.n>0&&!d[x.id]})[0]; if(next&&n>0){cont.href=root+'q/'+next.id+'.html';cont.textContent='Continue: M'+next.m+' Q'+next.n+' →';} else if(!next){cont.textContent='All done! Review Module 1 →';}}
  }
  $$('.donebox').forEach(function(b){b.addEventListener('change',function(){var d=load();d[b.dataset.qid]=b.checked;save(d);refresh();})});
  window.addEventListener('storage',refresh);
  if(window.MM_TOTAL!==undefined) refresh(); else window.addEventListener('load',refresh);
  // MCQ
  $$('.mcq').forEach(function(m){var fb=$('.mcq-feedback',m);
    $$('.opt',m).forEach(function(b){b.addEventListener('click',function(){
      var ok=b.dataset.correct==='true'; b.classList.add(ok?'right':'wrong');
      fb.className='mcq-feedback '+(ok?'good':'bad');
      fb.textContent=ok?'Correct! Open the solution below to check your reasoning.':'Not quite. What made you pick this one? Think again, or open the hint.';
      if(ok) $$('.opt',m).forEach(function(o){o.disabled=true});
    })});});
  // search
  var input=$('#search'),box=$('#results'),sel=-1;
  function esc(s){return s.replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
  function search(q){
    q=q.trim().toLowerCase(); if(!q||!window.MM_INDEX){box.hidden=true;return}
    var terms=q.split(/\s+/);
    var res=window.MM_INDEX.map(function(it){var hay=(it.t+' '+it.c+' '+it.x).toLowerCase(),s=0;
      for(var i=0;i<terms.length;i++){var t=terms[i]; if(hay.indexOf(t)<0) return null; if(it.t.toLowerCase().indexOf(t)>=0)s+=5; if(it.c.toLowerCase().indexOf(t)>=0)s+=2; s+=1;} return {it:it,s:s}}).filter(Boolean).sort(function(a,b){return b.s-a.s}).slice(0,12);
    if(!res.length){box.innerHTML='<div class="muted small" style="padding:8px 10px">No matches</div>';box.hidden=false;return}
    box.innerHTML=res.map(function(r){var it=r.it,url=it.n?root+'q/'+it.id+'.html':root+'modules/'+it.id+'.html';
      return '<a href="'+url+'">'+(it.n?'M'+it.m+' Q'+it.n+' · ':'')+esc(it.t)+'<small>'+esc(it.c.slice(0,110))+'</small></a>'}).join('');
    box.hidden=false; sel=-1;
  }
  input.addEventListener('input',function(){search(input.value)});
  input.addEventListener('keydown',function(e){var a=$$('a',box); if(e.key==='ArrowDown'){sel=Math.min(sel+1,a.length-1);e.preventDefault()} else if(e.key==='ArrowUp'){sel=Math.max(sel-1,0);e.preventDefault()} else if(e.key==='Enter'){ if(a[sel<0?0:sel]) location.href=a[sel<0?0:sel].href; return} else if(e.key==='Escape'){box.hidden=true;input.blur();return} a.forEach(function(x,i){x.classList.toggle('sel',i===sel)})});
  document.addEventListener('click',function(e){if(!e.target.closest('.search'))box.hidden=true});
  document.addEventListener('keydown',function(e){
    if(/input|textarea/i.test(document.activeElement.tagName)) return;
    if(e.key==='/'){e.preventDefault();input.focus();}
    else if(e.key==='ArrowRight'&&!e.metaKey&&!e.altKey){var n=$('.pager .next');if(n)location.href=n.href}
    else if(e.key==='ArrowLeft'&&!e.metaKey&&!e.altKey){var p=$('.pager .prev');if(p)location.href=p.href}
  });
  // toc active
  var tl=$$('.toc a'); if(tl.length&&'IntersectionObserver' in window){var io=new IntersectionObserver(function(es){es.forEach(function(en){if(en.isIntersecting){tl.forEach(function(a){a.classList.toggle('active',a.getAttribute('href')==='#'+en.target.id)})}})},{rootMargin:'-80px 0px -70% 0px'});$$('main section[id]').forEach(function(s){io.observe(s)});}
  // keep current nav item visible
  var cur=$('.sidebar .current'),sb=$('.sidebar'); if(cur&&sb){var r=cur.getBoundingClientRect(),sr=sb.getBoundingClientRect(); sb.scrollTop+=r.top-sr.top-sr.height/2;}
})();
