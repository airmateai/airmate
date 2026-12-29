// Hero: el vídeo avanza y retrocede con el scroll
(function(){
const hs=document.querySelector('.hs'),hero=hs&&hs.querySelector('.hero'),v=hero&&hero.querySelector('video.hv');if(!v)return;
const src=v.dataset.src;
fetch(src).then(r=>r.blob()).then(b=>{v.src=URL.createObjectURL(b);v.load()}).catch(()=>{v.src=src});
let dur=0,obj=0,cur=0,pend=false;
v.addEventListener('loadedmetadata',()=>{dur=v.duration||8;v.pause();tick()});
function prog(){const r=hs.getBoundingClientRect(),hh=parseFloat(getComputedStyle(hero).top)||0,tot=hs.offsetHeight-hero.offsetHeight;return Math.max(0,Math.min(1,(hh-r.top)/Math.max(1,tot)))}
function tick(){
  if(!dur)return;obj=prog()*(dur-.05);
  cur+= (obj-cur)*.18; if(Math.abs(obj-cur)<.01)cur=obj;
  if(Math.abs(v.currentTime-cur)>.02&&!v.seeking)v.currentTime=cur;
  if(cur!==obj)requestAnimationFrame(tick);else pend=false;
}
addEventListener('scroll',()=>{if(!pend){pend=true;requestAnimationFrame(tick)}},{passive:true});
})();
