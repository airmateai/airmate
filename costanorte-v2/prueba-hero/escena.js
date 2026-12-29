// Costa Norte · hero dibujado: surfista en silueta sobre fondo tie-dye, se mueve con el scroll
(function(){
const hs=document.querySelector('.hs'),hero=hs&&hs.querySelector('.hero');if(!hero)return;
const cv=hero.querySelector('.td-bg'),svg=hero.querySelector('.td-sc');
const NS='http://www.w3.org/2000/svg';
// ---- fondo tie-dye (se pinta una vez, a baja resolución; luego solo gira con el scroll)
(function(){
  const W=420,H=420;cv.width=W;cv.height=H;const x=cv.getContext('2d'),im=x.createImageData(W,H),d=im.data;
  const P=[[214,0,110],[255,96,0],[255,206,0],[0,170,150],[40,90,200],[110,30,160]];
  // ruido de valor
  const R=[];for(let i=0;i<512;i++)R.push(Math.random());
  const h=(i,j)=>R[(i*57+j*131)&511];
  const sm=t=>t*t*(3-2*t);
  const nz=(u,v)=>{const i=Math.floor(u),j=Math.floor(v),fu=sm(u-i),fv=sm(v-j);return h(i,j)*(1-fu)*(1-fv)+h(i+1,j)*fu*(1-fv)+h(i,j+1)*(1-fu)*fv+h(i+1,j+1)*fu*fv};
  const fbm=(u,v)=>nz(u,v)*.55+nz(u*2.1,v*2.1)*.3+nz(u*4.3,v*4.3)*.15;
  for(let j=0;j<H;j++)for(let i=0;i<W;i++){
    const dx=(i-W/2)/W,dy=(j-H/2)/H,r=Math.hypot(dx,dy),a=Math.atan2(dy,dx);
    let t=a/(Math.PI*2)*3+r*7+fbm(i/38,j/38)*1.4;      // 3 brazos en espiral
    t=((t%1)+1)%1;const k=t*P.length,c0=P[Math.floor(k)%P.length],c1=P[(Math.floor(k)+1)%P.length],f=sm(k%1);
    // pliegues blancos del tinte
    const pl=Math.pow(Math.abs(Math.sin((a*3+r*44+fbm(i/20,j/20)*5))),18)*.55;
    const o=(j*W+i)*4;
    for(let q=0;q<3;q++)d[o+q]=(c0[q]*(1-f)+c1[q]*f)*(1-pl)+255*pl;
    d[o+3]=255;
  }
  x.putImageData(im,0,0);
})();
// ---- ola
const VH=900;
const waveG=document.createElementNS(NS,'g');svg.appendChild(waveG);
const cuerpo=document.createElementNS(NS,'path'),labio=document.createElementNS(NS,'path'),espuma=document.createElementNS(NS,'path');
cuerpo.setAttribute('fill','#0e3a6a');labio.setAttribute('fill','#0e3a6a');
espuma.setAttribute('fill','none');espuma.setAttribute('stroke','#fff');espuma.setAttribute('stroke-width','5');espuma.setAttribute('stroke-linecap','round');espuma.setAttribute('opacity','.9');
waveG.append(cuerpo,labio,espuma);
// ---- surfista (silueta articulada)
const sG=document.createElementNS(NS,'g');svg.appendChild(sG);
const tabla=document.createElementNS(NS,'path');tabla.setAttribute('d','M-78 0 C-60 -9 50 -11 80 -3 C84 -1 84 2 80 3 C50 9 -60 8 -78 0Z');tabla.setAttribute('fill','#05090f');
const quilla=document.createElementNS(NS,'path');quilla.setAttribute('d','M-66 4 L-74 16 L-58 6Z');quilla.setAttribute('fill','#05090f');
const cuerpoS=document.createElementNS(NS,'g');cuerpoS.setAttribute('stroke','#05090f');cuerpoS.setAttribute('stroke-linecap','round');cuerpoS.setAttribute('stroke-linejoin','round');cuerpoS.setAttribute('fill','none');
const seg=w=>{const p=document.createElementNS(NS,'path');p.setAttribute('stroke-width',w);cuerpoS.appendChild(p);return p};
const pierA=seg(15),pierB=seg(15),tronco=seg(24),brazoA=seg(10),brazoB=seg(10);
const cabeza=document.createElementNS(NS,'circle');cabeza.setAttribute('r','11');cabeza.setAttribute('fill','#05090f');
sG.append(quilla,tabla,cuerpoS,cabeza);
// poses: cadera, ángulo del tronco (0=arriba, 90=derecha), pies y manos en coordenadas de la tabla
const POSES=[
 {hip:[-16,-12],tr:80,fa:[-74,-7],fb:[-68,-9],ha:[44,14],hb:[16,-3]},   // remando
 {hip:[-6,-40],tr:58,fa:[-30,-5],fb:[24,-5],ha:[36,-4],hb:[12,-4]},     // se pone de pie
 {hip:[-4,-66],tr:22,fa:[-32,-5],fb:[28,-5],ha:[64,-60],hb:[-56,-70]},  // de pie, brazos abiertos
 {hip:[-8,-50],tr:34,fa:[-32,-5],fb:[28,-5],ha:[66,-26],hb:[-48,-98]},  // bottom turn, agachado
 {hip:[-2,-70],tr:8,fa:[-32,-5],fb:[28,-5],ha:[40,-112],hb:[-64,-44]},  // estilo, brazo arriba
];
const L={th:34,sh:34,tr:46,ua:26,fa:26};
const lerp=(a,b,t)=>a+(b-a)*t,lp=(A,B,t)=>[lerp(A[0],B[0],t),lerp(A[1],B[1],t)];
const ease=t=>t<.5?2*t*t:1-Math.pow(-2*t+2,2)/2;
function pose(t){ // t de 0 a POSES.length-1
  const i=Math.min(Math.floor(t),POSES.length-2),f=ease(Math.min(1,t-i)),A=POSES[i],B=POSES[i+1];
  return{hip:lp(A.hip,B.hip,f),tr:lerp(A.tr,B.tr,f),fa:lp(A.fa,B.fa,f),fb:lp(A.fb,B.fb,f),ha:lp(A.ha,B.ha,f),hb:lp(A.hb,B.hb,f)};
}
function ik(a,b,l1,l2,dobla){ // articulación media entre a y b
  const dx=b[0]-a[0],dy=b[1]-a[1];let d=Math.hypot(dx,dy);const dm=Math.min(d,l1+l2-.01);
  const ca=(l1*l1+dm*dm-l2*l2)/(2*l1*dm),an=Math.atan2(dy,dx)+dobla*Math.acos(Math.max(-1,Math.min(1,ca)));
  const m=[a[0]+Math.cos(an)*l1,a[1]+Math.sin(an)*l1];
  const e=d>l1+l2?[m[0]+(dx/d)*l2*0+Math.cos(Math.atan2(b[1]-m[1],b[0]-m[0]))*l2,m[1]+Math.sin(Math.atan2(b[1]-m[1],b[0]-m[0]))*l2]:b;
  return[m,e];
}
const P2=(a,m,e)=>`M${a[0].toFixed(1)} ${a[1].toFixed(1)}L${m[0].toFixed(1)} ${m[1].toFixed(1)}L${e[0].toFixed(1)} ${e[1].toFixed(1)}`;
function dibujaSurfista(t){
  const p=pose(t),r=p.tr*Math.PI/180,hip=p.hip,sh=[hip[0]+Math.sin(r)*L.tr,hip[1]-Math.cos(r)*L.tr],hd=[sh[0]+Math.sin(r)*20,sh[1]-Math.cos(r)*20];
  let [k,e]=ik(hip,p.fa,L.th,L.sh,-1);pierA.setAttribute('d',P2(hip,k,e));
  [k,e]=ik(hip,p.fb,L.th,L.sh,-1);pierB.setAttribute('d',P2(hip,k,e));
  tronco.setAttribute('d',`M${hip[0]} ${hip[1]}L${sh[0]} ${sh[1]}`);
  [k,e]=ik(sh,p.ha,L.ua,L.fa,1);brazoA.setAttribute('d',P2(sh,k,e));
  [k,e]=ik(sh,p.hb,L.ua,L.fa,-1);brazoB.setAttribute('d',P2(sh,k,e));
  cabeza.setAttribute('cx',hd[0]);cabeza.setAttribute('cy',hd[1]);
}
// ---- ola de perfil que rompe hacia la izquierda (el surfista baja por la pared)
const bz=(a,b,c,d,t)=>{const u=1-t;return u*u*u*a+3*u*u*t*b+3*u*t*t*c+t*t*t*d};
const bzd=(a,b,c,d,t)=>{const u=1-t;return 3*u*u*(b-a)+6*u*t*(c-b)+3*t*t*(d-c)};
let F; // pared: cúbica de la base a la cresta
function dibujaOla(p){
  const H=lerp(290,400,Math.min(1,p*1.4)),base=VH-30,cx=900,top=base-H;
  F=[[cx-560,base],[cx-150,base],[cx-20,base-H*.55],[cx-10,top]];
  const lipL=lerp(110,230,Math.min(1,p*1.2)),lipX=cx-10-lipL,lipY=top+lerp(50,130,p);
  let d=`M-600 ${VH} L-600 ${base} L${F[0][0]} ${base} C${F[1][0]} ${F[1][1]} ${F[2][0]} ${F[2][1]} ${F[3][0]} ${F[3][1]}`;
  d+=` C${cx+20} ${top-40} ${cx+120} ${top-30} ${cx+200} ${top+40} C${cx+380} ${top+190} ${cx+640} ${base} ${cx+1300} ${base} L2600 ${base} L2600 ${VH}Z`;
  cuerpo.setAttribute('d',d);
  labio.setAttribute('d',`M${cx-10} ${top+10} C${cx-40} ${top-46} ${lipX-60} ${top-30} ${lipX} ${lipY} C${lipX+30} ${lipY-50} ${cx-90} ${top-4} ${cx-40} ${top+44}Z`);
  espuma.setAttribute('d',`M${cx+150} ${top+10} C${cx+60} ${top-52} ${cx-40} ${top-40} ${lipX-30} ${top-8} M${lipX-30} ${top-8} C${lipX-56} ${top+20} ${lipX-30} ${lipY-30} ${lipX+4} ${lipY-6}`);
  // agua plana delante
  return {base};
}
// ---- cámara y scroll
let vbW=1600;
function frame(){
  const r=hs.getBoundingClientRect(),hh=parseFloat(getComputedStyle(hero).top)||0,tot=hs.offsetHeight-hero.offsetHeight;
  const p=Math.max(0,Math.min(1,(hh-r.top)/Math.max(1,tot)));
  dibujaOla(p);
  // posición en la pared: arriba (remando) → baja → bottom turn → vuelve a subir
  const KT=[[0,.04],[.22,.1],[.48,.34],[.68,.16],[.88,.46],[1,.52]];
  let t=KT[KT.length-1][1];for(let k=0;k<KT.length-1;k++){if(p<=KT[k+1][0]){const f=ease((p-KT[k][0])/(KT[k+1][0]-KT[k][0]));t=lerp(KT[k][1],KT[k+1][1],f);break}}
  const X=[F[0][0],F[1][0],F[2][0],F[3][0]],Y=[F[0][1],F[1][1],F[2][1],F[3][1]];
  const sx=bz(...X,t),sy=bz(...Y,t),ang=Math.atan2(bzd(...Y,t),bzd(...X,t))*180/Math.PI; // ángulo de la pared
  const pt=Math.min(POSES.length-1,Math.max(0,(p-.08)/.8)*(POSES.length-1));
  dibujaSurfista(pt);
  // la tabla apoyada en la pared, mirando hacia la izquierda (espejo)
  const rot=ang+180; // la pared sube hacia la derecha; el surfista baja hacia la izquierda
  sG.setAttribute('transform',`translate(${sx.toFixed(1)} ${(sy-6).toFixed(1)}) rotate(${(rot-180).toFixed(1)}) scale(-2.3 2.3)`);
  const ar=hero.clientWidth/hero.clientHeight;vbW=Math.min(1600,VH*ar);
  const vx=Math.max(-300,Math.min(2000-vbW,(vbW<1100?sx-vbW*.42:sx-vbW*.45)));
  svg.setAttribute('viewBox',`${vx.toFixed(0)} 0 ${vbW.toFixed(0)} ${VH}`);
  cv.style.transform=`translate(-50%,-50%) rotate(${(p*140).toFixed(1)}deg) scale(${(1.25+p*.4).toFixed(3)})`;
}
let pend=false;addEventListener('scroll',()=>{if(!pend){pend=true;requestAnimationFrame(()=>{pend=false;frame()})}},{passive:true});
addEventListener('resize',frame);frame();
})();
