/* Costa Norte v2 · movimiento al hacer scroll, línea del tiempo con ventanas y newsletter */
(function(){
var reduce=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
var css=`
.rv{opacity:0;transform:translateY(46px);transition:opacity .9s cubic-bezier(.2,.7,.2,1),transform .9s cubic-bezier(.2,.7,.2,1)}
.rv.in{opacity:1;transform:none}
.rvi{overflow:hidden}
.rvi img{clip-path:inset(100% 0 0 0);transform:scale(1.18);transition:clip-path 1.1s cubic-bezier(.7,0,.2,1),transform 1.6s cubic-bezier(.2,.7,.2,1)}
.rvi.in img{clip-path:inset(0 0 0 0);transform:scale(1)}
.rvt{display:block;overflow:hidden}
.rvt>span{display:inline-block;transform:translateY(105%);transition:transform 1s cubic-bezier(.2,.7,.2,1)}
.rvt.in>span{transform:none}
.plx{will-change:transform}
/* línea del tiempo */
.tl-cab{position:relative;height:min(62vh,560px);overflow:hidden;margin:0 0 70px;background:#000}
.tl-cab img{position:absolute;inset:-8% 0;width:100%;height:116%;object-fit:cover;opacity:.7}
.tl-cab .c{position:absolute;left:0;right:0;bottom:0;padding:0 5% 46px}
.tl-cab .eti{color:#ff4d63}
.tl-cab b{display:block;font-stretch:72%;font-weight:900;font-size:clamp(64px,13vw,200px);line-height:.85;letter-spacing:-.02em;color:#fff;text-transform:uppercase}
.tl-cab b i{font-style:normal;color:var(--rojo)}
.tl{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,6fr);gap:70px;align-items:start;border-top:1px solid #2a2a2a;padding-top:70px}
.tl-iz{position:sticky;top:110px}
.tl-iz h3{font-size:clamp(36px,4vw,60px);margin:10px 0 26px}
.tl-foto{position:relative;aspect-ratio:4/5;overflow:hidden;background:#1b1b1b}
.tl-foto img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:0;transform:scale(1.08);transition:opacity .7s,transform 1.4s cubic-bezier(.2,.7,.2,1)}
.tl-foto img.on{opacity:1;transform:scale(1)}
.tl-foto .y{position:absolute;left:22px;bottom:14px;font-stretch:72%;font-weight:900;font-size:clamp(70px,8vw,130px);line-height:1;color:#fff;text-shadow:0 4px 30px rgba(0,0,0,.45);z-index:2}
.tl-foto:after{content:"";position:absolute;inset:0;background:linear-gradient(transparent 55%,rgba(0,0,0,.55));z-index:1}
.tl-de{position:relative;padding-left:44px}
.tl-de:before{content:"";position:absolute;left:6px;top:0;bottom:0;width:2px;background:#2c2c2c}
.tl-de .bar{position:absolute;left:6px;top:0;width:2px;height:100%;background:var(--rojo);transform-origin:top;transform:scaleY(0)}
.tl-it{display:block;width:100%;text-align:left;background:none;border:0;color:#fff;font:inherit;cursor:pointer;padding:0 0 26px;margin:0 0 70px;position:relative;border-bottom:1px solid #222}
.tl-it:before{content:"";position:absolute;left:-44px;top:14px;width:14px;height:14px;background:#2c2c2c;border:0;transition:background .3s,transform .3s}
.tl-it.on:before{background:var(--rojo);transform:scale(1.35)}
.tl-it .ay{display:block;font-stretch:72%;font-weight:900;font-size:clamp(54px,6vw,92px);line-height:.95;color:#3a3a3a;transition:color .4s}
.tl-it.on .ay,.tl-it:hover .ay{color:#fff}
.tl-it .tt{display:block;font-stretch:80%;font-weight:800;font-size:22px;text-transform:uppercase;margin:12px 0 8px}
.tl-it .tx{display:block;color:#c4c4c4;font-size:16px;line-height:1.55;max-width:520px}
.tl-it .mm{display:inline-block;margin-top:16px;font-weight:700;font-size:13px;letter-spacing:.14em;text-transform:uppercase;border-bottom:2px solid var(--rojo);padding-bottom:4px}
.tl-it .mini{display:none}
.tl-it:focus-visible{outline:2px solid #fff;outline-offset:6px}
.tl-det{display:none}
.tl-m{position:fixed;inset:0;z-index:200;display:flex;align-items:center;justify-content:center;padding:20px;background:rgba(0,0,0,.78);opacity:0;pointer-events:none;transition:opacity .35s}
.tl-m.open{opacity:1;pointer-events:auto}
.tl-m .bx{position:relative;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);width:min(1060px,100%);max-height:calc(100vh - 40px);background:#111;color:#fff;overflow:hidden;transform:translateY(30px) scale(.98);transition:transform .45s cubic-bezier(.2,.7,.2,1)}
.tl-m.open .bx{transform:none}
.tl-m .ft{position:relative;min-height:420px}
.tl-m .ft img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.tl-m .tx{padding:46px 44px 40px;overflow:auto}
.tl-m .ay{font-stretch:72%;font-weight:900;font-size:clamp(70px,8vw,120px);line-height:.9;color:var(--rojo)}
.tl-m h4{font-stretch:80%;font-weight:900;font-size:clamp(26px,3vw,38px);text-transform:uppercase;line-height:1.02;margin:14px 0 18px}
.tl-m p{color:#cfcfcf;font-size:16.5px;line-height:1.65;margin-bottom:14px}
.tl-m .nav{display:flex;gap:10px;margin-top:26px}
.tl-m .nav button,.tl-m .x{font:inherit;font-weight:700;font-size:13px;letter-spacing:.1em;text-transform:uppercase;background:none;color:#fff;border:1.5px solid #fff;padding:11px 16px;cursor:pointer}
.tl-m .nav button:hover,.tl-m .x:hover{background:#fff;color:#111}
.tl-m .x{position:absolute;top:14px;right:14px;z-index:3;background:rgba(0,0,0,.5);border-color:rgba(255,255,255,.7);padding:8px 12px}
@media (max-width:860px){
 .tl{grid-template-columns:1fr;gap:20px}.tl-iz{position:static}.tl-foto{display:none}
 .tl-de{padding-left:30px}.tl-it:before{left:-30px}.tl-it{margin-bottom:46px}
 .tl-it .mini{display:block;width:100%;aspect-ratio:16/10;object-fit:cover;margin:14px 0 4px}
 .tl-m .bx{grid-template-columns:1fr;overflow:auto}.tl-m .ft{min-height:0;aspect-ratio:16/10}.tl-m .tx{padding:28px 22px 26px}
}
/* newsletter */
.nlb{background:var(--rojo);color:#fff;padding:80px 0}
.nlb .w{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:60px;align-items:center}
.nlb .eti{color:#fff;opacity:.85;letter-spacing:.2em;text-transform:uppercase;font-size:13px;font-weight:700}
.nlb h2{font-stretch:72%;font-weight:900;font-size:clamp(44px,5.6vw,84px);line-height:.92;text-transform:uppercase;margin:10px 0 16px}
.nlb p{font-size:17px;line-height:1.55;color:#ffe3e7;max-width:520px}
.nlf{display:grid;gap:12px}
.nlf .fila{display:flex;gap:10px;flex-wrap:wrap}
.nlf input[type=email],.nlf select{flex:1 1 220px;font:inherit;font-size:16px;padding:15px 16px;border:0;background:#fff;color:#111;border-radius:0}
.nlf button{font:inherit;font-weight:700;font-size:14px;letter-spacing:.12em;text-transform:uppercase;padding:15px 26px;background:#111;color:#fff;border:0;cursor:pointer;transition:background .2s}
.nlf button:hover{background:#000}
.nlf label{display:flex;gap:9px;align-items:flex-start;font-size:13.5px;line-height:1.4;color:#ffe3e7}
.nlf label a{color:#fff;text-decoration:underline}
.nlf .msg{font-weight:700;min-height:1.4em}
.nlp{position:fixed;right:22px;bottom:96px;z-index:150;width:min(380px,calc(100vw - 30px));background:#111;color:#fff;padding:26px 24px 22px;box-shadow:0 20px 60px rgba(0,0,0,.4);border-top:4px solid var(--rojo);transform:translateY(30px);opacity:0;pointer-events:none;transition:transform .5s cubic-bezier(.2,.7,.2,1),opacity .4s}
.nlp.open{transform:none;opacity:1;pointer-events:auto}
.nlp b{display:block;font-stretch:72%;font-weight:900;font-size:34px;line-height:.95;text-transform:uppercase;margin-bottom:8px}
.nlp p{color:#c4c4c4;font-size:14.5px;line-height:1.5;margin-bottom:14px}
.nlp .x{position:absolute;top:8px;right:10px;background:none;border:0;color:#999;font-size:24px;cursor:pointer;line-height:1}
.nlp .nlf label{color:#aaa}.nlp .nlf label a{color:#ddd}
.nlp .nlf button{background:var(--rojo)}
@media (max-width:860px){.nlb .w{grid-template-columns:1fr;gap:26px}.nlp{right:15px;bottom:84px}}
`;
var st=document.createElement('style');st.textContent=css;document.head.appendChild(st);

/* --- aparición al hacer scroll --- */
if(!reduce&&'IntersectionObserver' in window){
 var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{rootMargin:'0px 0px -8% 0px',threshold:.08});
 function mark(sel,cls){document.querySelectorAll(sel).forEach(function(el){
  if(el.closest('.hero,.ph,.tl-m,.nlp,header,nav')||el.classList.contains(cls))return;
  var sib=el.parentElement?[].indexOf.call(el.parentElement.children,el):0;
  el.classList.add(cls);el.style.transitionDelay=Math.min(sib,5)*90+'ms';
  if(cls==='rvi'){var im=el.querySelector('img');if(im)im.style.transitionDelay=Math.min(sib,5)*90+'ms'}
  io.observe(el)})}
 mark('.card,.camp,.z,.prod,.hc .hf,.sede img','rvi');
 mark('section h2,.hist h2,.tl-iz h3,.datos .w>div,.hc .ht,.tl-it,.nlb .w>div,.sello,.eti,section p.lead,.foto-esc','rv');
 /* imágenes grandes: deriva suave al hacer scroll */
 var plx=[].slice.call(document.querySelectorAll('.foto-esc,.tl-cab img,.ph img,.kv-ancho img,.kv'));
 plx.forEach(function(i){i.classList.add('plx')});
 var tk=false;function moverP(){tk=false;var h=innerHeight;plx.forEach(function(i){var r=i.getBoundingClientRect();if(r.bottom<0||r.top>h)return;var p=(r.top+r.height/2-h/2)/h;i.style.transform='translateY('+(p*-40).toFixed(1)+'px) scale(1.08)'})}
 addEventListener('scroll',function(){if(!tk){tk=true;requestAnimationFrame(moverP)}},{passive:true});moverP();
}

/* --- línea del tiempo --- */
var tl=document.querySelector('.tl');
if(tl){
 var its=[].slice.call(tl.querySelectorAll('.tl-it')),fotos=[].slice.call(tl.querySelectorAll('.tl-foto img')),yy=tl.querySelector('.tl-foto .y'),bar=tl.querySelector('.tl-de .bar'),de=tl.querySelector('.tl-de');
 function activa(i){its.forEach(function(b,k){b.classList.toggle('on',k===i)});fotos.forEach(function(f,k){f.classList.toggle('on',k===i)});if(yy)yy.textContent=its[i].dataset.y}
 activa(0);
 function scr(){var r=de.getBoundingClientRect(),h=innerHeight;var p=Math.max(0,Math.min(1,(h*.55-r.top)/r.height));if(bar)bar.style.transform='scaleY('+p+')';
  var best=0;its.forEach(function(b,k){if(b.getBoundingClientRect().top<h*.55)best=k});activa(best)}
 addEventListener('scroll',function(){requestAnimationFrame(scr)},{passive:true});scr();
 its.forEach(function(b){b.addEventListener('mouseenter',function(){activa(its.indexOf(b))})});
 var m=document.querySelector('.tl-m'),cur=0,last=null;
 function abre(i){cur=(i+its.length)%its.length;var b=its[cur],d=b.querySelector('.tl-det');
  m.querySelector('.ft img').src=b.dataset.img;m.querySelector('.ft img').alt=b.querySelector('.tt').textContent;
  m.querySelector('.ay').textContent=b.dataset.y;m.querySelector('h4').textContent=b.querySelector('.tt').textContent;
  m.querySelector('.cuerpo').innerHTML=d.innerHTML;m.classList.add('open');m.setAttribute('aria-hidden','false');document.documentElement.style.overflow='hidden';m.querySelector('.x').focus()}
 function cierra(){m.classList.remove('open');m.setAttribute('aria-hidden','true');document.documentElement.style.overflow='';if(last)last.focus()}
 its.forEach(function(b,k){b.addEventListener('click',function(){last=b;abre(k)})});
 m.querySelector('.x').onclick=cierra;m.querySelector('.ant').onclick=function(){abre(cur-1)};m.querySelector('.sig').onclick=function(){abre(cur+1)};
 m.addEventListener('click',function(e){if(e.target===m)cierra()});
 addEventListener('keydown',function(e){if(!m.classList.contains('open'))return;if(e.key==='Escape')cierra();if(e.key==='ArrowRight')abre(cur+1);if(e.key==='ArrowLeft')abre(cur-1)});
}

/* --- newsletter --- */
var SB='https://vjofxmfwdybktpwiuanc.supabase.co/rest/v1/costanorte_newsletter',K='eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InZqb2Z4bWZ3ZHlia3Rwd2l1YW5jIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NzQ0NzU5NDYsImV4cCI6MjA5MDA1MTk0Nn0.ixU-33c0FEkO7F5xjWb3YHkvj_pQuR0gsJETrGA8ZTE';
var lang=(location.pathname.match(/\/(en|fr|de)\//)||[0,'es'])[1];
function envia(f){f.addEventListener('submit',function(e){e.preventDefault();var msg=f.querySelector('.msg'),em=f.querySelector('input[type=email]').value.trim(),ac=f.querySelector('input[type=checkbox]').checked,it=f.querySelector('select');
 if(!ac){msg.textContent=f.dataset.priv;return}
 msg.textContent='…';
 fetch(SB,{method:'POST',headers:{'apikey':K,'Authorization':'Bearer '+K,'Content-Type':'application/json','Prefer':'return=minimal'},body:JSON.stringify({email:em,interes:it?it.value:'todo',idioma:lang,origen:location.pathname,acepta_privacidad:true})})
 .then(function(r){if(r.ok||r.status===409){msg.textContent=f.dataset.ok;f.querySelector('input[type=email]').value='';try{localStorage.setItem('cn-nl','1')}catch(_){}}else{msg.textContent=f.dataset.err}})
 .catch(function(){msg.textContent=f.dataset.err})})}
document.querySelectorAll('.nlf').forEach(envia);
var pop=document.querySelector('.nlp');
if(pop){var visto=0;try{visto=+localStorage.getItem('cn-nlp')||0;if(localStorage.getItem('cn-nl'))visto=Date.now()}catch(_){}
 if(Date.now()-visto>7*864e5){var sh=false;function show(){if(sh)return;sh=true;pop.classList.add('open')}
  setTimeout(show,25000);addEventListener('scroll',function(){if(scrollY>(document.body.scrollHeight-innerHeight)*.55)show()},{passive:true})}
 pop.querySelector('.x').onclick=function(){pop.classList.remove('open');try{localStorage.setItem('cn-nlp',Date.now())}catch(_){}}}
})();
