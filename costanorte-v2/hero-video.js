// Costa Norte · hero: el vídeo avanza con el scroll y las letras gigantes
// quedan DETRÁS de la ola (solo se pintan donde el vídeo es rojo).
(function(){
const hs=document.querySelector('.hs'),hero=hs&&hs.querySelector('.hero'),v=hero&&hero.querySelector('video.hv');if(!v)return;
const TXT=(hero.dataset.letras||'COSTA NORTE'),src=v.dataset.src;
fetch(src).then(r=>r.blob()).then(b=>{v.src=URL.createObjectURL(b);v.load()}).catch(()=>{v.src=src});

// ---- WebGL: vídeo + letras con máscara de rojo
const cv=document.createElement('canvas');cv.className='hvc';cv.setAttribute('aria-hidden','true');
const gl=cv.getContext('webgl',{premultipliedAlpha:false,alpha:false,preserveDrawingBuffer:true});
let ok=!!gl,prog,tV,tL,uS,uO,uP;
const lc=document.createElement('canvas'),lx=lc.getContext('2d');
if(ok){
  try{
    const vs='attribute vec2 p;varying vec2 uv;void main(){uv=vec2(p.x*.5+.5,.5-p.y*.5);gl_Position=vec4(p,0.,1.);}';
    const fs='precision mediump float;varying vec2 uv;uniform sampler2D V,L;uniform vec2 S,O;void main(){vec2 t=uv*S+O;vec4 c=texture2D(V,t);float m=texture2D(L,uv).a;float r=c.r-max(c.g,c.b);float k=smoothstep(.22,.42,r)*m;gl_FragColor=vec4(mix(c.rgb,c.rgb*vec3(.56,.42,.5),k),1.);}';
    const sh=(t,s)=>{const o=gl.createShader(t);gl.shaderSource(o,s);gl.compileShader(o);if(!gl.getShaderParameter(o,gl.COMPILE_STATUS))throw 0;return o};
    prog=gl.createProgram();gl.attachShader(prog,sh(gl.VERTEX_SHADER,vs));gl.attachShader(prog,sh(gl.FRAGMENT_SHADER,fs));gl.linkProgram(prog);gl.useProgram(prog);
    const b=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,1,-1,-1,1,1,1]),gl.STATIC_DRAW);
    const a=gl.getAttribLocation(prog,'p');gl.enableVertexAttribArray(a);gl.vertexAttribPointer(a,2,gl.FLOAT,false,0,0);
    const tex=u=>{const t=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,t);[gl.TEXTURE_WRAP_S,gl.TEXTURE_WRAP_T].forEach(w=>gl.texParameteri(gl.TEXTURE_2D,w,gl.CLAMP_TO_EDGE));gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,gl.LINEAR);return t};
    tV=tex();tL=tex();
    gl.uniform1i(gl.getUniformLocation(prog,'V'),0);gl.uniform1i(gl.getUniformLocation(prog,'L'),1);
    uS=gl.getUniformLocation(prog,'S');uO=gl.getUniformLocation(prog,'O');
    v.after(cv);
  }catch(e){ok=false}
}

function prog01(){const r=hs.getBoundingClientRect(),hh=parseFloat(getComputedStyle(hero).top)||0,tot=hs.offsetHeight-hero.offsetHeight;return Math.max(0,Math.min(1,(hh-r.top)/Math.max(1,tot)))}

let fuente=false;(document.fonts?document.fonts.load('400 200px Anton'):Promise.resolve()).then(()=>{fuente=true;pinta()});
function letras(p){
  const W=cv.width,H=cv.height;lc.width=W;lc.height=H;lx.clearRect(0,0,W,H);
  const movil=W<H,fs=movil?W*.42:W*.24;lx.font=`400 ${fs}px Anton, Archivo, sans-serif`;lx.textBaseline='alphabetic';lx.fillStyle='#000';
  const tw=lx.measureText(TXT).width,x=W*.08-(tw-W*.6)*p,y=H*(movil?.5:.46)+fs*.85-p*H*.06;
  lx.fillText(TXT,x,y);
}
function pinta(){
  if(!ok||!v.videoWidth)return;
  const dpr=Math.min(2,devicePixelRatio||1),W=Math.round(hero.clientWidth*dpr),H=Math.round(hero.clientHeight*dpr);
  if(cv.width!==W||cv.height!==H){cv.width=W;cv.height=H;gl.viewport(0,0,W,H)}
  // object-fit:cover con object-position 58% 50%
  const va=v.videoWidth/v.videoHeight,ca=W/H;let sx=1,sy=1;if(ca>va)sy=va/ca;else sx=ca/va;
  gl.uniform2f(uS,sx,sy);gl.uniform2f(uO,(1-sx)*.58,(1-sy)*.5);
  gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,tV);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,v);
  if(fuente)letras(prog01());else{lc.width=W;lc.height=H}
  gl.activeTexture(gl.TEXTURE1);gl.bindTexture(gl.TEXTURE_2D,tL);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,lc);
  gl.drawArrays(gl.TRIANGLE_STRIP,0,4);
  if(gl.getError()===0)hero.classList.add('gl');else{ok=false;hero.classList.remove('gl');cv.remove()}
}
v.addEventListener('seeked',pinta);v.addEventListener('loadeddata',pinta);addEventListener('resize',pinta);

// ---- scroll → tiempo del vídeo (suavizado)
let dur=0,cur=0,pend=false;
v.addEventListener('loadedmetadata',()=>{dur=v.duration||8;v.pause();tick()});
function tick(){
  if(!dur){pend=false;return}
  const obj=prog01()*(dur-.05);cur+=(obj-cur)*.18;if(Math.abs(obj-cur)<.01)cur=obj;
  if(Math.abs(v.currentTime-cur)>.02&&!v.seeking)v.currentTime=cur;else pinta();
  if(cur!==obj)requestAnimationFrame(tick);else pend=false;
}
addEventListener('scroll',()=>{if(!pend){pend=true;requestAnimationFrame(tick)}},{passive:true});
})();
