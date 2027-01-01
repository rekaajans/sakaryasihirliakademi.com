/* Ortak 3D dünya. TEMA verilmezse Zekâ Adaları çizilir; temalar MOOD, simge yapılar, zemin, merkez ve gökyüzünü değiştirir. Üç mod: 1. sınıf sabah, 2. sınıf altın saat, 3. sınıf alacakaranlık. */
window.Dunya=(X,main,GAMES,still,lite,TEMA={})=>{
/* lite: telefonda ara tampon kullanmadan doğrudan ekrana çizilir; renk düzenleme ton eşleme adımına gömülür */
X.ShaderChunk.tonemapping_pars_fragment=X.ShaderChunk.tonemapping_pars_fragment.replace(/vec3 CustomToneMapping\(\s*vec3 color\s*\)\s*\{\s*return color;\s*\}/,`vec3 CustomToneMapping(vec3 color){vec3 x=max(color*toneMappingExposure*.82,vec3(0.));x=clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.);x=pow(x,vec3(1./2.2));float l=dot(x,vec3(.3,.59,.11));x=clamp((mix(vec3(l),x,1.11)-.5)*1.06+.5,0.,1.);return pow(x,vec3(2.2));}`);
{const N=lite?9:16,B=lite?0:8,c=X.ShaderChunk.shadowmap_pars_fragment,i=c.indexOf('#if defined( SHADOWMAP_TYPE_PCF )'),j=c.indexOf('#elif defined( SHADOWMAP_TYPE_PCF_SOFT )');if(i>0&&j>i)X.ShaderChunk.shadowmap_pars_fragment=c.slice(0,i)+`#if defined( SHADOWMAP_TYPE_PCF )
vec2 sT=vec2(1.)/shadowMapSize;float sA=6.2831*fract(52.9829*fract(dot(gl_FragCoord.xy,vec2(.06711,.00584)))),sP=${lite?'2.4':'1.2'};
${B?`float bD=0.,bC=0.;for(int i=0;i<${B};i++){float q=float(i)*2.39996+sA;vec2 o=vec2(cos(q),sin(q))*sqrt((float(i)+.5)/${B}.)*9.*sT;float z=unpackRGBAToDepth(texture2D(shadowMap,shadowCoord.xy+o));if(z<shadowCoord.z){bD+=z;bC+=1.;}}
if(bC>.5)sP=clamp((shadowCoord.z-bD/bC)*420.,1.3,10.);`:''}
shadow=0.;for(int i=0;i<${N};i++){float q=float(i)*2.39996+sA;vec2 o=vec2(cos(q),sin(q))*sqrt((float(i)+.5)/${N}.)*sP*sT;shadow+=texture2DCompare(shadowMap,shadowCoord.xy+o,shadowCoord.z);}shadow/=${N}.;
`+c.slice(j)}
const OUT='\n#include <tonemapping_fragment>\n#include <colorspace_fragment>\n';
const V=(x=0,y=0,z=0)=>new X.Vector3(x,y,z),C=c=>new X.Color(c),PI=Math.PI,TAU=PI*2,lerp=(a,b,t)=>a+(b-a)*t,cl=(v,a=0,b=1)=>Math.min(b,Math.max(a,v)),ss=(a,b,v)=>{v=cl((v-a)/(b-a));return v*v*(3-2*v)};
/* ---- 1. prosedürel üretim: tohumlu rastgele + katmanlı gürültü ---- */
const rnd=s=>()=>{s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
const hash=(x,y,s)=>{const n=Math.sin(x*127.1+y*311.7+s*74.7)*43758.5453;return n-Math.floor(n)};
const vn=(x,y,s)=>{const i=Math.floor(x),j=Math.floor(y);let u=x-i,v=y-j;u=u*u*(3-2*u);v=v*v*(3-2*v);return lerp(lerp(hash(i,j,s),hash(i+1,j,s),u),lerp(hash(i,j+1,s),hash(i+1,j+1,s),u),v)};
const fbm=(x,y,s,o=4)=>{let a=.5,v=0;while(o--){v+=a*vn(x,y,s);x*=2.03;y*=2.03;a*=.5}return v};
const U={t:{value:0}};
/* normal map: döşenebilir pürüz dokusu (rgb: yüzey yönü, a: yükseklik) */
const NM=(()=>{const n=256,h=new Float32Array(n*n),per=(x,y,p,s)=>{const i=Math.floor(x),j=Math.floor(y);let u=x-i,v=y-j;u=u*u*(3-2*u);v=v*v*(3-2*v);const w=k=>(k%p+p)%p;return lerp(lerp(hash(w(i),w(j),s),hash(w(i+1),w(j),s),u),lerp(hash(w(i),w(j+1),s),hash(w(i+1),w(j+1),s),u),v)};
 for(let y=0;y<n;y++)for(let x=0;x<n;x++){let a=.5,v=0,p=6;for(let o=0;o<5;o++){v+=a*per(x/n*p,y/n*p,p,o+3);p*=2;a*=.52}h[y*n+x]=v}
 const d=new Uint8Array(n*n*4),H=(x,y)=>h[((y+n)%n)*n+(x+n)%n];for(let y=0;y<n;y++)for(let x=0;x<n;x++){const a=(H(x-1,y)-H(x+1,y))*9,b=(H(x,y-1)-H(x,y+1))*9,l=Math.hypot(a,b,1),i=(y*n+x)*4;d[i]=(a/l*.5+.5)*255;d[i+1]=(b/l*.5+.5)*255;d[i+2]=(1/l*.5+.5)*255;d[i+3]=cl(h[y*n+x])*255}
 const t=new X.DataTexture(d,n,n);t.wrapS=t.wrapT=X.RepeatWrapping;t.magFilter=X.LinearFilter;t.minFilter=X.LinearMipmapLinearFilter;t.generateMipmaps=true;t.anisotropy=lite?2:8;t.needsUpdate=true;return t})();
const puruz=(m,k)=>{m.onBeforeCompile=s=>{s.uniforms.nm={value:NM};s.vertexShader='varying vec3 vWP;\n'+s.vertexShader.replace('#include <project_vertex>',`#include <project_vertex>
vec4 wq=vec4(transformed,1.);
#ifdef USE_INSTANCING
wq=instanceMatrix*wq;
#endif
vWP=(modelMatrix*wq).xyz;`);s.fragmentShader='varying vec3 vWP;uniform sampler2D nm;\n'+s.fragmentShader.replace('#include <normal_fragment_maps>',`{vec3 wN=inverseTransformDirection(normal,viewMatrix),bw=pow(abs(wN),vec3(4.));bw/=bw.x+bw.y+bw.z;
#define TP(f) (bw.x*vec3(0.,(texture2D(nm,vWP.zy*f).yx-.5))+bw.y*(texture2D(nm,vWP.xz*f).xyz-.5)*vec3(1.,0.,0.)+bw.y*vec3(0.,0.,texture2D(nm,vWP.xz*f).y-.5)+bw.z*vec3(texture2D(nm,vWP.xy*f).xy-.5,0.))
vec3 dN=TP(.42)*${(k*2).toFixed(2)}${lite?'':`+TP(1.7)*${(k*1.3).toFixed(2)}`};float far=clamp(1.5-length(cameraPosition-vWP)*.02,.25,1.);
normal=normalize((viewMatrix*vec4(normalize(wN+dN*far),0.)).xyz);}`)};m.customProgramCacheKey=()=>'nm'+k;return m};
const MOOD=TEMA.MOOD||[
 {seed:11,sun:[-.80,.56,-.10],sunC:'#fff1d6',sunI:3.9,hemi:['#cfe9ff','#9ab884',.85],env:.55,ray:1,mie:.5,skyT:'#ffffff',base:'#1a5fae',star:0,fog:'#a8dcf3',deep:'#0a74a8',shal:'#4fe0cf',grass:['#4fae48','#8fd158'],leaf:['#3f9d4a','#79c653'],petal:['#ffc3d8','#ffffff'],glow:0,exp:1.08,sat:1.12,con:1.05,lift:[0,.004,.012],gain:[1.02,1.01,.99],vig:.16,bulut:.46,huz:.55,toz:'#fff6d8',tozG:.5,buhar:'#ffffff',gol:[-.012,.004,.03],par:[.02,.012,-.012]},
 {seed:47,sun:[-.80,.36,-.26],sunC:'#ffc27a',sunI:4.6,hemi:['#ffd9c0','#8a7564',.75],env:.5,ray:.75,mie:1.5,skyT:'#ffb684',base:'#6d5aa0',star:0,fog:'#ffcf9f',deep:'#1c6485',shal:'#63cdb8',grass:['#8fa53a','#d0b545'],leaf:['#e08a2c','#e8b63a'],petal:['#ff9a3d','#e8503f'],glow:0,exp:1.02,sat:1.14,con:1.08,lift:[.014,.004,.02],gain:[1.06,1.0,.93],vig:.24,bulut:.40,huz:.75,toz:'#ffd08a',tozG:.95,buhar:'#ffe6cc',gol:[.012,-.006,.035],par:[.035,.012,-.03]},
 {seed:83,sun:[.74,.5,-.16],sunC:'#ffe9d6',sunI:2.7,hemi:['#bcb6ff','#5a5080',1.0],env:.5,ray:.30,mie:.35,skyT:'#a994e6',base:'#2b2459',star:1,fog:'#6f6cc0',deep:'#1b3a72',shal:'#3cb7c4',grass:['#2f8f78','#57b98a'],leaf:['#2b8f86','#7c6fd6'],petal:['#fff29a','#9dffe0'],glow:1,exp:1.15,sat:1.06,con:1.06,lift:[.01,.008,.035],gain:[1.0,1.0,1.08],vig:.30,bulut:.47,huz:.34,toz:'#cfe4ff',tozG:.8,buhar:'#c3ccff',gol:[.004,-.004,.04],par:[.02,.008,.006]}];
let mood=MOOD[0],moodI=-1,wide=null;
const sunDir=V();

/* ---- 2. modelleme takımı: parçaları tek ağda birleştirir ---- */
const pre=(g,c)=>{const q=g.index?g.toNonIndexed():g.clone();if(c){const k=C(c),n=q.attributes.position.count,a=new Float32Array(n*3);for(let i=0;i<n;i++)a.set([k.r,k.g,k.b],i*3);q.setAttribute('color',new X.BufferAttribute(a,3))}return q};
const merge=l=>{let n=0;for(const g of l)n+=g.attributes.position.count;const o=new X.BufferGeometry();for(const k of['position','normal','color']){const a=new Float32Array(n*3);let p=0;for(const g of l){a.set(g.attributes[k].array,p);p+=g.attributes[k].array.length}o.setAttribute(k,new X.BufferAttribute(a,3))}l.forEach(g=>g.dispose());return o};
class Kit{constructor(){this.p={}}
 add(g,c,x=0,y=0,z=0,o={}){const q=pre(g,c),s=o.s??1;q.applyMatrix4(new X.Matrix4().compose(V(x,y,z),new X.Quaternion().setFromEuler(new X.Euler(...(o.r||[0,0,0]))),Array.isArray(s)?V(...s):V(s,s,s)));(this.p[o.k||'mat']||=[]).push(q);return this}
 geo(){return merge(Object.values(this.p).flat())}
 build(sh=true){const g=new X.Group();for(const k in this.p){const m=new X.Mesh(merge(this.p[k]),MAT[k]);m.castShadow=sh&&k!=='glass'&&k!=='glow';m.receiveShadow=k==='mat';g.add(m)}return g}}
const std=o=>new X.MeshStandardMaterial({vertexColors:true,...o});
const MAT={mat:puruz(std({roughness:.78}),.62),gloss:std({roughness:.36}),metal:std({roughness:.3,metalness:.62}),glass:std({roughness:.04,metalness:.2,transparent:true,opacity:.42}),glow:new X.MeshBasicMaterial({vertexColors:true})};
const box=(w,h,d)=>new X.BoxGeometry(w,h,d),cyl=(a,b,h,n=20)=>new X.CylinderGeometry(a,b,h,n),sph=(r,a=20,b=14)=>new X.SphereGeometry(r,a,b),cone=(r,h,n=18)=>new X.ConeGeometry(r,h,n),tor=(r,t,a=TAU)=>new X.TorusGeometry(r,t,10,36,a);
const poly=a=>{const s=new X.Shape();a.forEach((p,i)=>s[i?'lineTo':'moveTo'](...p));return s};
const ext=(s,d,b=.04)=>new X.ExtrudeGeometry(s,{depth:d,bevelEnabled:b>0,bevelSize:b,bevelThickness:b,bevelSegments:3,curveSegments:14}).translate(0,0,-d/2);
const rbox=(w,h,d,r=.05)=>{const a=w/2-r,b=h/2-r;return ext(poly([[-a,-b],[a,-b],[a,b],[-a,b]]),d-2*r,r)};
const dent=(g,k,s)=>{const p=g.attributes.position;for(let i=0;i<p.count;i++){const v=V().fromBufferAttribute(p,i),n=1+(fbm(v.x*1.9+v.y+5,v.z*1.9-v.y+5,s,3)-.45)*k;p.setXYZ(i,v.x*n,v.y*n,v.z*n)}g.computeVertexNormals();return g};
const wind=(m,k)=>{m.onBeforeCompile=s=>{s.uniforms.uT=U.t;s.vertexShader='uniform float uT;\n'+s.vertexShader.replace('#include <begin_vertex>',`#include <begin_vertex>
#ifdef USE_INSTANCING
float ph=instanceMatrix[3].x*1.7+instanceMatrix[3].z*1.3,hh=position.y*position.y*${k.toFixed(3)};
transformed.x+=sin(uT*1.7+ph)*hh;transformed.z+=cos(uT*1.25+ph)*hh*.6;
#endif`)};m.customProgramCacheKey=()=>'w'+k;return m};
const leafM=wind(std({roughness:.8}),.05),grassM=wind(std({roughness:.9,side:X.DoubleSide}),1.1),flowM=wind(std({roughness:.6,side:X.DoubleSide}),.9);

/* ---- simge yapılar ---- */
const H=['#e8483f','#2f7de1','#f7b916','#2fa866','#8a56c9'];
const DECO={
 oruntu(k){for(const s of[-1,1]){k.add(cyl(.06,.08,1.35),'#8a5a34',s*.85,.67,0).add(sph(.1),'#f7b916',s*.85,1.4,0,{k:'metal'}).add(cyl(.15,.18,.1),'#cfd5d8',s*.85,.05,0)}
  for(let i=0;i<7;i++){const t=i/6,x=lerp(-.72,.72,t),y=1.27-Math.sin(PI*t)*.42;k.add(i%2?sph(.15):rbox(.25,.25,.25,.04),i%2?H[1]:H[0],x,y,0,{k:'gloss',r:[0,.5,0]})}
  for(let i=0;i<12;i++){const f=t=>[lerp(-.85,.85,t),1.33-Math.sin(PI*t)*.42],a=f(i/12),b=f((i+1)/12);k.add(cyl(.02,.02,Math.hypot(b[0]-a[0],b[1]-a[1])),'#f4e3b5',(a[0]+b[0])/2,(a[1]+b[1])/2,0,{r:[0,0,Math.atan2(b[1]-a[1],b[0]-a[0])-PI/2]})}},
 matris(k){k.add(rbox(1.62,1.62,.2,.06),'#fff6e0',0,.95,0).add(rbox(1.8,.16,.36,.05),'#d9a23a',0,.1,0).add(rbox(1.8,.14,.3,.05),'#d9a23a',0,1.82,0);for(let i=0;i<9;i++)if(i!==8)k.add(rbox(.42,.42,.14,.05),H[((i%3)+(i/3|0))%3],-.48+i%3*.48,1.43-(i/3|0)*.48,.12,{k:'gloss'});k.add(rbox(.42,.42,.08,.03),'#0b5f73',.48,.47,.1).add(tor(.09,.025,PI*1.4),'#ffffff',.48,.52,.17,{r:[0,0,-.9]}).add(sph(.03),'#ffffff',.48,.36,.17)},
 kup(k){[[0,0,0,3],[1,0,0,3],[0,0,1,3],[1,0,1,3],[0,1,0,2],[1,1,0,2],[0,2,0,0]].forEach(([x,y,z,c])=>k.add(rbox(.5,.5,.5,.045),['#e8483f','','#f0813c','#f7b916'][c],-.28+x*.51,.26+y*.51,-.25+z*.51,{k:'gloss'}))},
 dondur(k,g){k.add(cyl(.55,.66,.16,32),'#f3efe6',0,.08,0).add(cyl(.42,.5,.16,32),'#e2dccd',0,.24,0).add(tor(.46,.03),'#f7b916',0,.34,0,{k:'metal',r:[PI/2,0,0]});const q=new Kit;[[0,0,0],[1,0,0],[1,1,0],[1,1,1]].forEach(p=>q.add(rbox(.42,.42,.42,.04),H[1],(p[0]-.75)*.43,(p[1]-.5)*.43,(p[2]-.25)*.43,{k:'gloss'}));const s=q.build();s.position.y=1.15;g.add(s);g.userData.spin=s},
 gorunum(k,g){k.add(cyl(.62,.72,.18,28),'#b9b2a4',0,.09,0);[['#ffffff',.5],['#e8483f',.45],['#ffffff',.4],['#e8483f',.35]].forEach(([c,r],i)=>k.add(cyl(r-.05,r,.4,28),c,0,.38+i*.4,0,{k:'gloss'}));k.add(cyl(.42,.36,.08,28),'#33485a',0,1.8,0).add(tor(.4,.018),'#33485a',0,1.98,0,{r:[PI/2,0,0]});for(let i=0;i<10;i++){const a=i/10*TAU;k.add(cyl(.012,.012,.17,6),'#33485a',Math.cos(a)*.4,1.9,Math.sin(a)*.4)}
  k.add(cyl(.2,.2,.32,16),'#ffe68a',0,2.0,0,{k:'glow'}).add(cone(.32,.34,24),'#e8483f',0,2.32,0,{k:'gloss'}).add(sph(.05),'#f7b916',0,2.51,0,{k:'metal'}).add(rbox(.24,.36,.08,.03),'#7b4a26',0,.36,.48).add(rbox(.13,.16,.05,.02),'#33485a',0,1.0,.41).add(rbox(.13,.16,.05,.02),'#33485a',0,1.42,.36);
  const b=new X.Mesh(new X.ConeGeometry(.75,4.4,24,1,true).translate(0,-2.2,0).rotateZ(PI/2),new X.ShaderMaterial({transparent:true,depthWrite:false,side:X.DoubleSide,blending:X.AdditiveBlending,uniforms:{k:{value:1}},vertexShader:'varying float d;void main(){d=position.x/4.4;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'varying float d;uniform float k;void main(){float a=pow(1.-abs(d),2.)*.34*k;gl_FragColor=vec4(vec3(1.,.87,.5)*a,a);}'}));b.position.y=2;b.layers.set(1);g.add(b);g.userData.beam=b},
 ayna(k){k.add(cyl(.5,.6,.12,28),'#e2dccd',0,.06,0).add(cyl(.07,.13,.3),'#d9a23a',0,.25,0,{k:'metal'}).add(cyl(.66,.66,.07,44).rotateX(PI/2),'#f2fbff',0,1.05,0,{k:'mirror'}).add(tor(.68,.09),'#e8b035',0,1.05,0,{k:'metal'});for(let i=0;i<8;i++){const a=i/8*TAU+.39;k.add(sph(.08,14,10),i%2?'#e8483f':'#2f7de1',Math.cos(a)*.68,1.05+Math.sin(a)*.68,.09,{k:'gloss'})}k.add(ext(poly([[-.2,0],[-.26,.24],[-.1,.12],[0,.3],[.1,.12],[.26,.24],[.2,0]]),.06,.02),'#f7b916',0,1.76,0,{k:'metal'})},
 hafiza(k){k.add(rbox(1.3,.6,.82,.05),'#96592a',0,.32,0);const lid=ext((()=>{const s=new X.Shape();s.moveTo(-.4,0);s.absarc(0,0,.4,PI,0,true);s.lineTo(-.4,0);return s})(),1.24,.02).rotateY(PI/2);k.add(lid,'#a9682f',0,.86,-.38,{r:[-.95,0,0]});for(const x of[-.5,0,.5])k.add(rbox(.12,.66,.88,.03),'#e8b035',x,.33,0,{k:'metal'});k.add(rbox(.24,.24,.1,.03),'#f7cf5a',0,.48,.43,{k:'metal'});const r=rnd(5);for(let i=0;i<22;i++)k.add(cyl(.1,.1,.03,18),'#ffcf3f',(r()-.5)*1.05,.62+r()*.1,(r()-.5)*.6,{k:'metal',r:[r()*1.2-.6,0,r()*1.2-.6]});[['#e8483f',-.3],['#2fa866',.08],['#2f7de1',.38]].forEach(([c,x])=>k.add(new X.OctahedronGeometry(.13),c,x,.77,.12,{k:'gloss'}))},
 dikkat(k){k.add(cyl(.5,.6,.12,28),'#e2dccd',0,.06,0).add(tor(.56,.09),'#e8483f',0,1.22,0,{k:'gloss'}).add(tor(.56,.035),'#ffd66b',0,1.22,.08,{k:'metal'}).add(cyl(.53,.53,.05,40).rotateX(PI/2),'#dff8ff',0,1.22,0,{k:'glass'}).add(cyl(.09,.12,.5),'#33485a',0,.4,0).add(cyl(.11,.11,.08),'#ffd66b',0,.64,0,{k:'metal'});k.add(ext(starS(.24,.1),.05,.02),'#f7b916',0,1.22,-.06,{k:'gloss'})},
 sifre(k){k.add(rbox(1.2,1,.52,.1),'#f0813c',0,.58,0,{k:'gloss'}).add(tor(.36,.1,PI),'#e4edf0',0,1.18,0,{k:'metal'}).add(cyl(.1,.1,.22),'#e4edf0',-.36,1.1,0,{k:'metal'}).add(cyl(.1,.1,.22),'#e4edf0',.36,1.1,0,{k:'metal'}).add(cyl(.2,.2,.06,28).rotateX(PI/2),'#ffd66b',0,.66,.27,{k:'metal'}).add(cyl(.09,.09,.08,20).rotateX(PI/2),'#3a2414',0,.68,.28).add(box(.08,.24,.08),'#3a2414',0,.56,.28);const kx=.78;k.add(tor(.13,.04),'#f7cf5a',kx,.2,.42,{k:'metal',r:[-1.2,0,0]}).add(cyl(.035,.035,.42),'#f7cf5a',kx,.1,.7,{k:'metal',r:[PI/2,0,0]}).add(box(.12,.04,.05),'#f7cf5a',kx+.06,.1,.86,{k:'metal'})}};
function starS(a,b){const p=[];for(let i=0;i<10;i++){const r=i%2?b:a,t=PI/2+i*PI/5;p.push([Math.cos(t)*r,Math.sin(t)*r])}return poly(p)}
MAT.mirror=std({roughness:.03,metalness:1});
/* temaların kullandığı alet çantası */
const A={X,V,C,PI,TAU,lerp,cl,ss,rnd,hash,vn,fbm,Kit,MAT,std,puruz,wind,box,cyl,sph,cone,tor,poly,ext,rbox,dent,pre,merge,starS,U,OUT,H,lite,get mood(){return mood},get wide(){return wide},
 levha(w,h,ciz,o={}){const c=document.createElement('canvas'),k=o.px||128;c.width=Math.round(w*k);c.height=Math.round(h*k);ciz(c.getContext('2d'),c.width,c.height);const t=new X.CanvasTexture(c);t.colorSpace=X.SRGBColorSpace;t.anisotropy=4;const m=new X.Mesh(new X.PlaneGeometry(w,h),new X.MeshStandardMaterial({map:t,roughness:.75,transparent:!!o.saydam,alphaTest:o.saydam?.4:0,side:o.cift?X.DoubleSide:X.FrontSide}));m.receiveShadow=true;m.castShadow=!!o.golge;return m}};
if(TEMA.deco)Object.assign(DECO,TEMA.deco(A));
/* ---- 3. modüler mimari: kule + sur + köprü parçaları ---- */
const tower=(k,x,y,z,r,h,roof)=>{k.add(cyl(r,r*1.12,h,18),'#efe6d2',x,y+h/2,z).add(cyl(r*1.18,r*1.05,.12,18),'#d9cba9',x,y+h,z);for(let i=0;i<8;i++){const a=i/8*TAU;k.add(box(.09,.13,.07),'#efe6d2',x+Math.cos(a)*r*1.1,y+h+.12,z+Math.sin(a)*r*1.1,{r:[0,-a+PI/2,0]})}k.add(cone(r*1.05,r*2.5,18),roof,x,y+h+r*1.35,z,{k:'gloss'}).add(cyl(.012,.012,.4,5),'#7b5230',x,y+h+r*2.75,z).add(box(.24,.13,.01),'#f7b916',x+.12,y+h+r*2.75+.12,z).add(box(.07,.17,.05),'#ffe08a',x,y+h*.62,z+r*1.04,{k:'glow'})};
const wall=(k,x1,z1,x2,z2,y,h)=>{const L=Math.hypot(x2-x1,z2-z1),a=-Math.atan2(z2-z1,x2-x1),n=Math.round(L/.2);k.add(box(L,h,.16),'#e6dabf',(x1+x2)/2,y+h/2,(z1+z2)/2,{r:[0,a,0]});for(let i=0;i<n;i+=2){const t=(i+.5)/n;k.add(box(.12,.1,.17),'#efe6d2',lerp(x1,x2,t),y+h+.05,lerp(z1,z2,t),{r:[0,a,0]})}};
function castle(k,y){const a=1.05,b=.72;wall(k,-a,b,a,b,y,.62);wall(k,-a,-b,a,-b,y,.62);wall(k,-a,-b,-a,b,y,.62);wall(k,a,-b,a,b,y,.62);for(const[x,z]of[[-a,b],[a,b],[-a,-b],[a,-b]])tower(k,x,y,z,.26,1.05,'#3f7fd0');tower(k,0,y,-.1,.44,1.9,'#e0503f');tower(k,-.52,y,-.3,.24,1.5,'#8a56c9');tower(k,.52,y,-.3,.24,1.35,'#2fa866');k.add(box(.44,.5,.2),'#7b4a26',0,y+.25,b+.02).add(cyl(.22,.22,.2,20).rotateX(PI/2),'#7b4a26',0,y+.5,b+.02)}

const scene=new X.Scene();scene.fog=new X.Fog('#bfe4ee',30,90);
const cam=new X.PerspectiveCamera(38,1,.5,260);cam.layers.enable(1);
const hemi=new X.HemisphereLight(),sun=new X.DirectionalLight();sun.castShadow=true;sun.shadow.mapSize.set(lite?1024:2048,lite?1024:2048);Object.assign(sun.shadow.camera,{left:-13,right:13,top:13,bottom:-13,near:8,far:62});sun.shadow.bias=-.0012;sun.shadow.normalBias=.03;scene.add(hemi,sun,sun.target);
main.shadowMap.enabled=true;main.shadowMap.type=X.PCFShadowMap;main.shadowMap.autoUpdate=false;

/* ---- 8. atmosfer: tek saçılımlı Rayleigh + Mie yaklaşımı ---- */
const GOK=`uniform vec3 sun,tint,base,fogC;uniform float ray,mie,bulut;
float h2(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5);}
float n2(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+1.),f.x),f.y);}
float fb(vec2 p){float a=.5,v=0.;for(int i=0;i<6;i++){v+=a*n2(p);p=mat2(1.6,1.2,-1.2,1.6)*p+3.1;a*=.5;}return v;}
float yog(vec2 p){float b=fb(p*.55);return smoothstep(bulut,bulut+.34,fb(p+b*1.3));}
vec3 gok(vec3 v){float h=max(v.y,0.),mu=dot(v,sun);vec3 bR=vec3(.058,.135,.331)*ray;float bM=.05*mie,od=1./(h+.13),g=.78,pR=.75*(1.+mu*mu),pM=(1.-g*g)/pow(1.+g*g-2.*g*mu,1.5)*.4;
 vec3 ex=exp(-(bR+bM)*od*1.15),L=(bR*pR+bM*pM)/(bR+bM)*(1.-ex);return base*.55*ex+L*tint*1.15+tint*pow(max(mu,0.),60.)*.35;}
${TEMA.gok||''}
void main(){float th=(u.x-.5)*6.2831853,ph=(u.y-.5)*3.1415927;vec3 v=vec3(cos(ph)*sin(th),sin(ph),-cos(ph)*cos(th));${TEMA.gok?'gl_FragColor=vec4(min(uzay(v),vec3(40.)),1.);return;':''}vec3 c=gok(v);float h=max(v.y,0.),mu=dot(v,sun);
 if(v.y>.01){vec2 p=v.xz/(v.y+.16)*1.25+vec2(4.,9.);float d=yog(p);if(d>.001){vec2 l=sun.xz/(sun.y+.35)*.16;float g=0.;for(int i=1;i<5;i++)g+=yog(p+l*float(i));float isik=exp(-g*.62),kenar=pow(max(mu,0.),8.)*(1.-d)*2.2;
  vec3 gol=mix(base*.75,fogC,.55)*.8,ay=tint*(1.05+pow(max(mu,0.),4.)*1.6)+fogC*.12;vec3 b=mix(gol,ay,isik)+tint*kenar;c=mix(c,b,d*.94*smoothstep(.01,.13,v.y));}}
 float az=atan(v.x,-v.z);vec2 q=vec2(az*2.6+3.,v.y*8.5);vec2 lz=vec2(clamp(sun.x*.22,-.2,.2),.2);float eg=.55+(v.y-.03)*1.75-.16*sin(az*2.3+1.)-.1*sin(az*5.1);
 #define KM(o) smoothstep(0.,.16,fb(q*1.25+fb(q*2.1+(o)*1.25)*.55+(o)*1.25)*1.12-eg)
 float kd=KM(vec2(0.));if(kd>.001&&v.y>-.01){float g=KM(lz*.6)+KM(lz*1.3);float ik=exp(-g*.75);vec3 b=mix(mix(base*.7,fogC,.62)*.86,tint*(1.12+pow(max(mu,0.),3.)*1.4)+fogC*.15,ik);c=mix(c,b,kd*smoothstep(-.005,.05,v.y));}
 c=mix(fogC,c,smoothstep(-.01,.075,v.y));c+=tint*(smoothstep(.9985,.9997,mu)*9.+pow(max(mu,0.),900.)*3.)*(1.-.6*step(.01,0.));gl_FragColor=vec4(min(c,vec3(40.)),1.);}`;
const hdr=new X.WebGLRenderTarget(lite?1024:2048,lite?512:1024,{type:X.HalfFloatType,wrapS:X.RepeatWrapping,depthBuffer:false});
const pisM=new X.ShaderMaterial({depthTest:false,depthWrite:false,uniforms:{sun:{value:sunDir},ray:{value:1},mie:{value:1},bulut:{value:.5},tint:{value:C('#fff')},base:{value:C('#00f')},fogC:{value:C('#fff')},nb1:{value:C('#fff')},nb2:{value:C('#fff')},nb3:{value:C('#fff')}},vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}',fragmentShader:'varying vec2 u;'+GOK}),pisS=new X.Scene();pisS.add(new X.Mesh(new X.PlaneGeometry(2,2),pisM));
const skyM=new X.ShaderMaterial({side:X.BackSide,depthWrite:false,depthTest:false,fog:false,uniforms:{hdr:{value:hdr.texture},star:{value:0},t:U.t},
 vertexShader:'varying vec3 d;void main(){d=position;vec4 p=projectionMatrix*vec4(mat3(viewMatrix)*position,1.);p.z=0.;gl_Position=p;}',
 fragmentShader:`varying vec3 d;uniform sampler2D hdr;uniform float star,t;float h3(vec3 p){return fract(sin(dot(p,vec3(12.9,78.2,37.7)))*43758.5);}
void main(){vec3 v=normalize(d);float h=max(v.y,0.);vec3 c=texture2D(hdr,vec2(atan(v.x,-v.z)/6.2831853+.5,asin(clamp(v.y,-1.,1.))/3.1415927+.5)).rgb;
 if(star>.5){vec3 q=v*90.,f=floor(q);float s=h3(f);vec3 o=fract(q)-.5;c+=step(.985,s)*(1.-smoothstep(0.,.32,length(o)))*(.6+.4*sin(t*2.+s*900.))*${TEMA.gok?'1.5':'smoothstep(.06,.3,h)*1.4'};
  ${TEMA.gok?'vec3 q2=v*38.,f2=floor(q2);float s2=h3(f2+7.);vec3 o2=fract(q2)-.5;c+=vec3(.9,.95,1.)*step(.992,s2)*exp(-dot(o2,o2)*60.)*(.7+.5*sin(t*1.5+s2*700.))*3.;':''}float a=${TEMA.gok?'0.':'sin(v.x*5.+sin(v.x*9.+t*.2)*.6+t*.15)*.5+.5'};c+=vec3(.15,.9,.6)*a*smoothstep(.1,.28,h)*(1.-smoothstep(.3,.65,h))*.3;}
 gl_FragColor=vec4(c,1.);${OUT}}`});
const dome=new X.Mesh(new X.SphereGeometry(1,32,20),skyM);dome.frustumCulled=false;dome.renderOrder=-10;scene.add(dome);
const envS=new X.Scene();{const d2=new X.Mesh(dome.geometry,skyM);d2.frustumCulled=false;envS.add(d2)}
const pm=new X.PMREMGenerator(main);let env=null;

/* ---- 4+5+7. su: düzlemsel yansıma, güneş parıltısı, akan dalga dokusu ---- */
const refRT=new X.WebGLRenderTarget(512,512,{type:X.HalfFloatType}),vcam=new X.PerspectiveCamera(),texM=new X.Matrix4();
const isU=[...Array(12)].map(()=>V(0,0,-99));
const seaM=new X.ShaderMaterial({uniforms:{ref:{value:refRT.texture},nm:{value:NM},tm:{value:texM},t:U.t,sun:{value:sunDir},sunC:{value:C('#fff')},deep:{value:C('#000')},shal:{value:C('#000')},fogC:{value:C('#fff')},fogR:{value:new X.Vector2(30,90)},isl:{value:isU},rk:{value:1}},
 vertexShader:'uniform mat4 tm;varying vec4 r;varying vec3 w;void main(){vec4 p=modelMatrix*vec4(position,1.);w=p.xyz;r=tm*p;gl_Position=projectionMatrix*viewMatrix*p;}',
 fragmentShader:`uniform sampler2D ref,nm;uniform float t,rk;uniform vec3 sun,sunC,deep,shal,fogC,isl[12];uniform vec2 fogR;varying vec4 r;varying vec3 w;
void main(){vec2 p=w.xz;vec3 vd=cameraPosition-w;float dist=length(vd);vd/=dist;float far=1.-smoothstep(18.,70.,dist);
 vec4 n1=texture2D(nm,p*.085+vec2(t*.011,t*.007)),n2=texture2D(nm,p*.21-vec2(t*.016,-t*.012)),n3=texture2D(nm,p*.55+vec2(-t*.03,t*.026));float a=(n1.a*.9+n2.a*.6+n3.a*.3)*1.0;
 vec2 nx=(n1.xy-.5)*.9+(n2.xy-.5)*.75+(n3.xy-.5)*.55*far;vec3 N=normalize(vec3(nx.x*.62*(.35+.65*far),1.,nx.y*.62*(.35+.65*far)));
 float s=99.;for(int i=0;i<12;i++)s=min(s,length(p-isl[i].xy)-isl[i].z);
 vec3 c=mix(shal,deep,smoothstep(-.1,2.3,s+(a-.9)*.7));c*=.88+.22*a;
 float fr=.02+.98*pow(1.-max(dot(vd,N),0.),5.);vec2 uv=r.xy/r.w+N.xz*vec2(.05,.085);vec3 rf=texture2D(ref,uv).rgb;c=mix(c,rf,clamp(.27+fr*1.5,0.,.9)*rk);
 vec3 H=normalize(vd+sun);float sp=pow(max(dot(N,H),0.),340.)*5.+pow(max(dot(N,H),0.),60.)*.22;c+=sunC*sp;
 float f1=(1.-smoothstep(0.,.13,abs(s-.1-.1*sin(t*1.1+a*5.))))*smoothstep(.62,.95,a+.25);float f2=(1.-smoothstep(0.,.06,abs(s-.55-.12*sin(t*.8+a*4.))))*smoothstep(.85,1.15,a);c=mix(c,vec3(1.)*(.55+.45*sunC.r),clamp(f1*.95+f2*.6,0.,1.));
 c=mix(c,fogC,smoothstep(fogR.x,fogR.y,dist));gl_FragColor=vec4(c,1.);${OUT}}`});
const sea=new X.Mesh(new X.PlaneGeometry(420,420).rotateX(-PI/2),seaM);sea.layers.set(1);sea.visible=TEMA.deniz!==false;scene.add(sea);
function reflect(){vcam.position.set(cam.position.x,-cam.position.y,cam.position.z);const l=V(0,0,-1).applyQuaternion(cam.quaternion).add(cam.position);l.y*=-1;const u=V(0,1,0).applyQuaternion(cam.quaternion);u.y*=-1;vcam.up.copy(u).negate();vcam.up.copy(u);vcam.lookAt(l);vcam.near=cam.near;vcam.far=cam.far;vcam.updateMatrixWorld();vcam.projectionMatrix.copy(cam.projectionMatrix);
 // yansımada resim sağ-sol yer değiştirmesin diye merceğin kaydırması da aynalanır
 texM.set(.5,0,0,.5,0,.5,0,.5,0,0,.5,.5,0,0,0,1).multiply(vcam.projectionMatrix).multiply(vcam.matrixWorldInverse);
 const pl=new X.Plane(V(0,1,0),.02).applyMatrix4(vcam.matrixWorldInverse),c=new X.Vector4(pl.normal.x,pl.normal.y,pl.normal.z,pl.constant),E=vcam.projectionMatrix.elements,q=new X.Vector4((Math.sign(c.x)+E[8])/E[0],(Math.sign(c.y)+E[9])/E[5],-1,(1+E[10])/E[14]);c.multiplyScalar(2/c.dot(q));E[2]=c.x;E[6]=c.y;E[10]=c.z+1;E[14]=c.w;
 main.setRenderTarget(refRT);main.clear();main.render(scene,vcam)}

/* bulutlar + gemi + kahraman */
const ship=TEMA.gemi?(g=>{scene.add(g);return g})(TEMA.gemi(A)):(()=>{const k=new Kit,h=new X.Shape();h.moveTo(-1,.35);h.quadraticCurveTo(-.85,-.25,-.4,-.28);h.lineTo(.5,-.28);h.quadraticCurveTo(.95,-.15,1.25,.45);h.lineTo(-1,.35);k.add(ext(h,.4,.09),'#8c4a24').add(rbox(2.0,.07,.62,.02),'#f7cf5a',.05,.36,0,{k:'metal',r:[0,0,.03]}).add(rbox(.5,.35,.5,.04),'#c9803f',-.65,.55,0);for(const[x,s]of[[-.2,1],[.5,.8]]){k.add(cyl(.03,.04,1.9*s),'#6a4020',x,.4+.95*s,0);const sl=new X.SphereGeometry(1,14,10,PI*.75,PI*.5,PI*.32,PI*.36);k.add(sl,'#fffaf0',x-.45*s,.42+1.0*s,0,{s:[.62*s,.95*s,.6*s],r:[0,PI*.5*0,0]}).add(box(.28*s,.14*s,.01),'#e8483f',x+.14*s,.4+1.86*s,0)}const g=k.build();g.traverse(o=>{if(o.isMesh)o.material=o.material===MAT.mat?std({roughness:.7,side:X.DoubleSide}):o.material});g.scale.setScalar(.62);scene.add(g);return g})();
/* maskot: videodan kesilmiş 40 karelik canlandırma, kameraya dönen levha */
const heroT=new X.TextureLoader().load((window.KOK??'../')+'bilsem/gorsel/hoca.webp?v=1');heroT.colorSpace=X.SRGBColorSpace;heroT.repeat.set(1/8,1/5);heroT.anisotropy=4;
const heroM=new X.MeshBasicMaterial({map:heroT,transparent:true,alphaTest:.35,side:X.DoubleSide}),hero=new X.Mesh(new X.PlaneGeometry(1.15,1.15*560/307).translate(0,1.15*560/614,0),heroM);hero.castShadow=true;hero.scale.setScalar(TEMA.heroBoy||1);hero.customDepthMaterial=new X.MeshDepthMaterial({depthPacking:X.RGBADepthPacking,map:heroT,alphaTest:.5});scene.add(hero);
let heroF=0;const kare=f=>{f=Math.floor(f)%40;heroT.offset.set((f%8)/8,1-(Math.floor(f/8)+1)/5)};kare(0);

/* ---- 10. parçacıklar: taç yaprağı / yaprak / ateş böceği ---- */
const PN=lite?110:190,petM=new X.ShaderMaterial({transparent:true,depthWrite:false,uniforms:{t:U.t,a:{value:C('#fff')},b:{value:C('#fff')},glow:{value:0},px:{value:1},box:{value:V(22,8,24)},hm:{value:TEMA.harfler?(()=>{const c=document.createElement('canvas');c.width=c.height=512;const g=c.getContext('2d');g.font='800 104px "Baloo 2","Trebuchet MS",sans-serif';g.textAlign='center';g.textBaseline='middle';g.fillStyle='#fff';[...TEMA.harfler].slice(0,16).forEach((h,i)=>g.fillText(h,i%4*128+64,(i>>2)*128+70));const t=new X.CanvasTexture(c);return t})():null}},
 vertexShader:`attribute vec4 s;uniform float t,px,glow;uniform vec3 box;varying float r,m,k,hr;void main(){float sp=.35+s.w*.5;vec3 p=vec3(fract(s.x+t*.018*(1.+s.w)),fract(s.y-t*sp*.05*(1.-glow*.92)),fract(s.z+t*.008));k=smoothstep(0.,.12,p.y)*(1.-smoothstep(.85,1.,p.y));p=(p-vec3(.5,0.,.5))*box+vec3(0.,.4,0.);p.x+=sin(t*sp*1.6+s.x*40.)*.6;p.z+=cos(t*sp*1.2+s.z*40.)*.5;p.y+=glow*sin(t*.9+s.y*50.)*.5;r=t*(1.+s.w)+s.x*30.;m=s.w;hr=floor(fract(s.z*17.3)*16.);vec4 q=viewMatrix*vec4(p,1.);gl_PointSize=px*(glow>.5?80.:74.)${TEMA.harfler?'*1.45':''}*(.6+s.w*.7)/max(-q.z,9.)*3.;gl_Position=projectionMatrix*q;if(glow>.5)k*=.45+.55*sin(t*2.+s.x*60.);}`,
 fragmentShader:`uniform vec3 a,b;uniform float glow;varying float r,m,k,hr;${TEMA.harfler?'uniform sampler2D hm;':''}void main(){vec2 p=gl_PointCoord-.5;${TEMA.harfler?'if(m>.35){float w=sin(r*.6)*.6,c2=cos(w),s2=sin(w);p=mat2(c2,-s2,s2,c2)*p*1.35;if(max(abs(p.x),abs(p.y))>.5)discard;float ha=texture2D(hm,vec2((mod(hr,4.)+p.x+.5)/4.,1.-(floor(hr/4.)+p.y+.5)/4.)).a;if(ha<.3)discard;gl_FragColor=vec4(mix(a,b,step(.68,m))*(glow>.5?1.5:.95),ha*k);'+OUT+'return;}':''}if(glow>.5){float d=length(p);float g=exp(-d*d*26.)-.01;gl_FragColor=vec4(mix(a,b,step(.5,m))*2.2,max(g*k,0.));return;}
 float c=cos(r),s=sin(r);p=mat2(c,-s,s,c)*p;p.y*=1.6+1.2*abs(sin(r*.7));p.x+=p.y*p.y*1.4;float d=length(p*vec2(1.,1.35));if(d>.4)discard;gl_FragColor=vec4(mix(a,b,m)*(.82+.5*(.4-d)),k*.95);${OUT}}`});
{const r=rnd(3),g=new X.BufferGeometry(),a=new Float32Array(PN*4).map(()=>r());g.setAttribute('s',new X.BufferAttribute(a,4));g.setAttribute('position',new X.BufferAttribute(new Float32Array(PN*3),3));const p=new X.Points(g,petM);p.frustumCulled=false;p.layers.set(1);p.renderOrder=5;scene.add(p)}

/* hacimsel ışık: güneş yönünde süzülen huzmeler */
const huzM=new X.ShaderMaterial({transparent:true,depthWrite:false,side:X.DoubleSide,blending:X.AdditiveBlending,uniforms:{t:U.t,c:{value:C('#fff')},g:{value:.2}},
 vertexShader:'attribute float id;varying vec2 u;varying float i;varying float z;void main(){u=uv;i=id;vec4 p=modelViewMatrix*vec4(position,1.);z=-p.z;gl_Position=projectionMatrix*p;}',
 fragmentShader:`varying vec2 u;varying float i,z;uniform float t,g;uniform vec3 c;void main(){float x=abs(u.x-.5)*2.,e=1.-smoothstep(0.,1.,x);e*=e;float s=.62+.38*sin(u.x*19.+i*5.+t*.12)*sin(u.x*7.-i*3.-t*.07);float a=e*s*smoothstep(0.,.32,u.y)*(1.-smoothstep(.55,1.,u.y))*(.55+.45*sin(t*.22+i*2.1))*g;gl_FragColor=vec4(c*a,a);${OUT}}`});
let huz=null;function huzme(){if(huz){scene.remove(huz);huz.geometry.dispose()}const P=[],UV=[],ID=[],R=rnd(21),d=sunDir.clone();d.y=Math.max(d.y,.42);d.normalize();const yan=V().crossVectors(d,V(0,0,1)).normalize(),n=lite?7:12;for(let i=0;i<n;i++){const w=1.1+R()*2.6,L=26,b=V((i/(n-1)-.5)*(wide?34:17)+(R()-.5)*3-d.x*3,-.5,(wide?-6:-9)-R()*16),a=b.clone().addScaledVector(d,L),q=[b.clone().addScaledVector(yan,-w),b.clone().addScaledVector(yan,w),a.clone().addScaledVector(yan,-w*.55),a.clone().addScaledVector(yan,w*.55)];for(const k of[0,1,2,2,1,3]){P.push(...q[k].toArray());UV.push(k%2,k>1?1:0);ID.push(i)}}const g=new X.BufferGeometry();g.setAttribute('position',new X.Float32BufferAttribute(P,3));g.setAttribute('uv',new X.Float32BufferAttribute(UV,2));g.setAttribute('id',new X.Float32BufferAttribute(ID,1));huz=new X.Mesh(g,huzM);huz.layers.set(1);huz.frustumCulled=false;huz.renderOrder=4;scene.add(huz)}
/* ışık tozu ve şelale buharı */
const tozM=(vs,fs,o)=>new X.ShaderMaterial({transparent:true,depthWrite:false,uniforms:{t:U.t,c:{value:C('#fff')},px:petM.uniforms.px,o:{value:V()},g:{value:1}},vertexShader:'attribute vec4 s;uniform float t,px;uniform vec3 o;varying float k;void main(){vec3 p;float z;'+vs+'vec4 q=viewMatrix*vec4(p,1.);gl_PointSize=px*z/max(-q.z,7.);gl_Position=projectionMatrix*q;}',fragmentShader:`uniform vec3 c;uniform float g;varying float k;void main(){float d=length(gl_PointCoord-.5)*2.;if(d>1.)discard;${fs}${OUT}}`,...o});
const nokta=(n,m)=>{const g=new X.BufferGeometry(),r=rnd(n);g.setAttribute('s',new X.BufferAttribute(new Float32Array(n*4).map(()=>r()),4));g.setAttribute('position',new X.BufferAttribute(new Float32Array(n*3),3));const p=new X.Points(g,m);p.frustumCulled=false;p.layers.set(1);p.renderOrder=6;scene.add(p)};
const isikM=tozM("p=vec3(fract(s.x+sin(t*.05+s.w*40.)*.02)-.5,fract(s.y+t*.006*(1.+s.w)),fract(s.z)-.5)*vec3(24.,6.,24.);p.y+=.3;p.x+=sin(t*.4+s.w*30.)*.35;k=(.35+.65*pow(.5+.5*sin(t*(.6+s.w)+s.x*60.),3.))*smoothstep(0.,.1,fract(s.y+t*.006*(1.+s.w)));z=34.+s.w*46.;","float a=exp(-d*d*5.)*k*g;gl_FragColor=vec4(c*a*1.6,a);",{blending:X.AdditiveBlending});nokta(lite?90:220,isikM);
const buharM=tozM("float f=fract(s.x+t*(.11+s.w*.09));p=o+vec3((s.y-.5)*2.3+(s.w-.5)*f*2.2,.05+f*(1.1+s.z*.9),(s.z-.3)*1.3+f*.9);k=smoothstep(0.,.18,f)*(1.-smoothstep(.35,1.,f));z=620.+f*1150.;","float a=(1.-smoothstep(0.,1.,d));gl_FragColor=vec4(c,a*a*k*.2);",{});nokta(lite?26:54,buharM);

/* ---- kara: adalar, bitkiler, köprüler, şelaleli kale ---- */
let A2=A,land=null,spots=[],fallM,sik=1;const isl=[];
const outline=(a,i,s)=>1.66+(fbm(Math.cos(a)*1.4+9,Math.sin(a)*1.4+i*7.3,s)-.47)*.85;
const ih=(i,x,z,s)=>{const r=Math.hypot(x,z),t=r/outline(Math.atan2(z,x),i,s);let h=.44+ss(.42,.66,t)*(fbm(x*2+i*3,z*2+7,s)-.42)*.34;h=lerp(h,.12,ss(.68,.86,t));h=lerp(h,-.03,ss(.86,1,t));return[lerp(h,-.7,ss(1,1.3,t)),t]};
function inst(geo,m,L,cast,layer){if(!L.length)return;const q=new X.InstancedMesh(geo,m,L.length);L.forEach(([mx,c],i)=>{q.setMatrixAt(i,mx);q.setColorAt(i,c)});q.castShadow=cast;q.receiveShadow=true;q.frustumCulled=false;if(layer)q.layers.set(1);land.add(q);return q}
const TM=(x,y,z,s=1,ry=0,rx=0,rz=0)=>new X.Matrix4().compose(V(x,y,z),new X.Quaternion().setFromEuler(new X.Euler(rx,ry,rz)),Array.isArray(s)?V(...s):V(s,s,s));
const treeG=(()=>{const k=new Kit;k.add(cyl(.045,.075,.55,8),'#8a5a34',0,.27,0);[[0,.78,0,.34],[-.2,.62,.06,.24],[.21,.66,-.03,.25],[.03,.62,.2,.22],[0,1.0,-.02,.22]].forEach(([x,y,z,r],i)=>k.add(dent(new X.IcosahedronGeometry(r,3),.5,i+2),['#ffffff','#e6efe0','#f2f6ea','#dbe8d6','#ffffff'][i],x,y,z));return k.geo()})();
const pineG=(()=>{const k=new Kit;k.add(cyl(.04,.07,.4,8),'#7b4f2c',0,.2,0);[[.34,.55,.5],[.27,.5,.78],[.19,.42,1.04]].forEach(([r,h,y],i)=>k.add(cone(r,h,10),['#dfe9df','#eef4ea','#ffffff'][i],0,y,0));return k.geo()})();
const palmG=(()=>{const k=new Kit;for(let i=0;i<6;i++)k.add(cyl(.05-.003*i,.06-.003*i,.22,8),i%2?'#a97a45':'#96683a',.012*i*i,.1+i*.2,0,{r:[0,0,-.05*i]});for(let i=0;i<7;i++){const a=i/7*TAU,q=new X.PlaneGeometry(.72,.17,6,1).rotateX(-PI/2).translate(.36,0,0),p=q.attributes.position;for(let j=0;j<p.count;j++){const x=p.getX(j);p.setY(j,x*.35-x*x*1.05);p.setZ(j,p.getZ(j)*(1-x*.9))}q.computeVertexNormals();k.add(q,'#ffffff',.34,1.24,0,{r:[0,a,0]})}k.add(sph(.05),'#7b4a26',.36,1.17,.05).add(sph(.05),'#7b4a26',.29,1.17,-.03);return k.geo()})();
const palmM=wind(std({roughness:.7,side:X.DoubleSide}),.035);
const grassG=(()=>{const k=new Kit,r=rnd(2);for(let i=0;i<5;i++){const b=new X.BufferGeometry(),h=.1+r()*.09,w=.014;b.setAttribute('position',new X.Float32BufferAttribute([-w,0,0,w,0,0,.03,h,.02],3));b.setAttribute('normal',new X.Float32BufferAttribute([0,1,.2,0,1,.2,0,1,.2],3));k.add(b,'#ffffff',(r()-.5)*.09,0,(r()-.5)*.09,{r:[0,r()*6,0]})}return k.geo()})();
const flowG=(()=>{const k=new Kit;k.add(cyl(.006,.006,.14,4),'#5da24a',0,.07,0);for(let i=0;i<5;i++){const a=i/5*TAU;k.add(new X.CircleGeometry(.032,8),'#ffffff',Math.cos(a)*.034,.145,Math.sin(a)*.034,{r:[-PI/2+.25,0,0]})}return k.add(sph(.018,8,6),'#ffd84a',0,.15,0).geo()})();
const rockG=pre(dent(new X.IcosahedronGeometry(1,2),.8,8),'#ffffff');
function build(){
 if(land){scene.remove(land);land.traverse(o=>{if(o.isMesh&&![treeG,pineG,palmG,grassG,flowG,rockG].includes(o.geometry))o.geometry.dispose();if(o.isInstancedMesh)o.dispose()})}
 land=new X.Group();scene.add(land);isl.length=0;const s=mood.seed,R=rnd(s*97),L={tree:[],pine:[],palm:[],grass:[],flow:[],rock:[],plank:[],post:[]};
 spots=TEMA.spots?TEMA.spots(wide,sik):wide?[[-7.7,4.4],[-3.85,5.2],[0,5.5],[3.85,5.2],[7.7,4.4],[-5.8,-3.4],[-1.95,-4.1],[1.95,-4.1],[5.8,-3.4]]:[[-3.05,10.8],[.05,11.6],[3.1,10.6],[-3.1,1.5],[0,2.3],[3.1,1.3],[-3.05,-7],[.05,-6.3],[3.1,-7.2]].map(([x,y])=>[x,y*sik]);
 const g1=C(mood.grass[0]),g2=C(mood.grass[1]),l1=C(mood.leaf[0]),l2=C(mood.leaf[1]),sand=C('#f6dfa6'),wet=C('#d9b877'),rk=C('#a59a8a');
 const ortam={A,land,L,TM,R,s,inst,g1,g2,l1,l2,isU,isl};
 GAMES.forEach((G,i)=>{const[sx,sz]=[spots[i][0],-spots[i][1]],P=[],K=[],I=[],Rn=26,A=72;
  if(TEMA.zemin){TEMA.zemin(i,sx,sz,ortam);const d=new X.Group(),k=new Kit;DECO[G.id](k,d);d.add(k.build());d.position.set(sx,.42,sz);d.scale.setScalar(.92);d.rotation.y=-sx*.035;land.add(d);isl.push({x:sx,z:sz,d});return}
  for(let r=0;r<=Rn;r++)for(let a=0;a<=A;a++){const an=a/A*TAU,o=outline(an,i,s)*1.3*r/Rn,x=Math.cos(an)*o,z=Math.sin(an)*o,[h,t]=ih(i,x,z,s);P.push(x,h,z);const c=g1.clone().lerp(g2,cl(fbm(x*3+3,z*3+i,s)*1.6-.3));c.lerp(sand,ss(.74,.82,t+(hash(a,r,s)-.5)*.03)).lerp(wet,ss(.97,1.04,t));K.push(c.r,c.g,c.b)}
  for(let r=0;r<Rn;r++)for(let a=0;a<A;a++){const p=r*(A+1)+a,q=p+A+1;I.push(p,p+1,q,q,p+1,q+1)}
  const g=new X.BufferGeometry();g.setAttribute('position',new X.Float32BufferAttribute(P,3));g.setAttribute('color',new X.Float32BufferAttribute(K,3));g.setIndex(I);g.computeVertexNormals();
  const m=new X.Mesh(g,MAT.mat);m.position.set(sx,0,sz);m.castShadow=m.receiveShadow=true;land.add(m);isU[i].set(sx,sz,1.6);
  const d=new X.Group(),k=new Kit;DECO[G.id](k,d);d.add(k.build());d.position.set(sx,.42,sz);d.scale.setScalar(TEMA.olcek||.92);d.rotation.y=-sx*.035+(G.id==='kup'?.62:0);land.add(d);if(d.userData.beam)d.userData.beam.material.uniforms.k.value=.5+mood.glow*1.1+(moodI===1?.4:0);isl.push({x:sx,z:sz,d});
  const put=(n,lo,hi,ok,fn)=>{for(let c=0,t=0;c<n&&t<n*14;t++){const an=R()*TAU,r=lo+(hi-lo)*Math.sqrt(R()),o=outline(an,i,s)*r,x=Math.cos(an)*o,z=Math.sin(an)*o;if(!ok(x,z))continue;fn(sx+x,ih(i,x,z,s)[0],sz+z);c++}};
  const col=()=>l1.clone().lerp(l2,R());let last=[];const spaced=(x,z)=>z<.05&&(z<-.75||Math.abs(x)>.95)&&last.every(q=>Math.hypot(q[0]-x,q[1]-z)>.42)&&last.push([x,z]);
  put(3+(R()*2|0),.55,.76,spaced,(x,y,z)=>L[R()<.55?'tree':'pine'].push([TM(x,y-.03,z,.62+R()*.42,R()*6),col()]));
  if(R()<.75)put(1,.78,.88,(x,z)=>Math.abs(x)>.9&&z<.5,(x,y,z)=>L.palm.push([TM(x,y-.04,z,.72+R()*.25,R()*6,0,.08),col()]));
  put(lite?95:150,.12,.77,()=>1,(x,y,z)=>L.grass.push([TM(x,y-.01,z,.7+R()*.7,R()*6),g1.clone().lerp(g2,R()*1.1).multiplyScalar(1.12)]));
  put(15,.45,.76,(x,z)=>1,(x,y,z)=>L.flow.push([TM(x,y,z,1+R()*.6,R()*6),C(['#ff7fa8','#ffffff','#ffcf3f','#c79bff','#ff8a5c'][R()*5|0])]));
  put(4,.84,1.05,()=>1,(x,y,z)=>L.rock.push([TM(x,y,z,[.1+R()*.12,.07+R()*.08,.1+R()*.1],R()*6),rk.clone().multiplyScalar(.85+R()*.3)]))});
 // köprüler
 const wood=C('#b98a52'),cift=TEMA.kopru?TEMA.kopru(wide):[...Array(8).keys()].filter(i=>wide?i!==4:i%3!==2).map(i=>[i,i+1]);if(TEMA.yol)TEMA.yol(cift,ortam);else for(const[ia,ib]of cift){const a=isl[ia],b=isl[ib],D=Math.hypot(b.x-a.x,b.z-a.z),ux=(b.x-a.x)/D,uz=(b.z-a.z)/D,A=Math.atan2(uz,ux),e=1.18,Ln=D-e*2,n=Math.ceil(Ln/.13),pt=t=>[a.x+ux*(e+Ln*t),.3+Math.sin(PI*t)*.26,a.z+uz*(e+Ln*t)];for(let j=0;j<=n;j++){const t=j/n,p=pt(t),q=pt(Math.min(1,t+.01));L.plank.push([TM(...p,[.1,.035,.52],-A,0,j<n?Math.atan2(q[1]-p[1],Ln*.01):0),(TEMA.tahta?C(TEMA.tahta[j%TEMA.tahta.length]):wood.clone()).multiplyScalar(.85+R()*.3)]);if(j%4===0||j===n)for(const o of[-1,1])L.post.push([TM(p[0]-uz*o*.25,p[1]+.13,p[2]+ux*o*.25,[.035,.3,.035],-A),C('#7b5230')]);if(j<n)for(const o of[-1,1])L.plank.push([TM(p[0]-uz*o*.25,p[1]+.25,p[2]+ux*o*.25,[Ln/n*1.05,.022,.022],-A,0,Math.atan2(q[1]-p[1],Ln*.01)),C('#e9d3a0')])}}
 // kayalık + kale + şelale (7. UV animasyonu)
 const cz=TEMA.merkezZ?TEMA.merkezZ(wide,sik):wide?-13.5:-20.5*sik-(1-sik)*6,ch=2.7;if(TEMA.merkez)TEMA.merkez(cz,ortam);else{const P=[],K=[],I=[],A=90,Rn=26,ro=C('#9c8f80'),rd=C('#6f655c');for(let r=0;r<=Rn;r++){const v=r/Rn,top=v>.72;for(let a=0;a<=A;a++){const an=a/A*TAU,fr=ss(.55,.95,Math.sin(an)),y=top?ch+(1-(v-.72)/.28)*0+fbm(Math.cos(an)*2+5,v*5,s)*.12:lerp(-.6,ch,v/.72),nz=(fbm(Math.cos(an)*2.2+9,Math.sin(an)*2.2+y*1.15+4,s)-.45)*(1-fr*.85),o=top?lerp(2.15,0,(v-.72)/.28)+(1-(v-.72)/.28)*nz*1.1:lerp(2.75,2.15,Math.pow(v/.72,.7))+nz*1.1;P.push(Math.cos(an)*o*1.12,y,Math.sin(an)*o*.92);const c=ro.clone().lerp(rd,cl(vn(an*5,y*4,s)*1.1-.1));if(top||y>ch-.25)c.lerp(g1.clone().lerp(g2,vn(an*4,v*9,s)),ss(ch-.28,ch-.05,y));K.push(c.r,c.g,c.b)}}
  for(let r=0;r<Rn;r++)for(let a=0;a<A;a++){const p=r*(A+1)+a,q=p+A+1;I.push(p,q,p+1,q,q+1,p+1)}const g=new X.BufferGeometry();g.setAttribute('position',new X.Float32BufferAttribute(P,3));g.setAttribute('color',new X.Float32BufferAttribute(K,3));g.setIndex(I);g.computeVertexNormals();const m=new X.Mesh(g,MAT.mat);m.position.set(0,0,cz);m.castShadow=m.receiveShadow=true;land.add(m);isU[9].set(0,cz,2.65);
  const k=new Kit;(TEMA.kale||castle)(k,ch+.02,A2);const c=k.build();c.position.set(0,0,cz-.35);land.add(c);
  for(let i=0;i<11;i++){const an=R()*TAU;if(Math.sin(an)>.5&&Math.abs(Math.cos(an))<.75)continue;L[R()<.6?'pine':'tree'].push([TM(Math.cos(an)*1.95,ch-.02,cz+Math.sin(an)*1.6,.6+R()*.35,R()*6),l1.clone().lerp(l2,R())])}
  const W=new X.PlaneGeometry(1,1,8,24),p=W.attributes.position;for(let i=0;i<p.count;i++){const v=W.attributes.uv.getY(i),x=p.getX(i),y=lerp(-.05,ch+.06,v);p.setXYZ(i,x*(1.25-.35*v),y,(v>.94?1.55+(1-v)*8:2.12+Math.pow(1-v,.6)*.5)-x*x*.5)}W.computeVertexNormals();
  fallM||=new X.ShaderMaterial({transparent:true,side:X.DoubleSide,uniforms:{t:U.t,c:{value:C('#fff')}},vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:`varying vec2 u;uniform float t;uniform vec3 c;float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5);}float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+1.),f.x),f.y);}
void main(){vec2 p=vec2(u.x*11.,u.y*3.+t*1.5);float a=n(p)*.6+n(p*vec2(2.1,1.6)+3.+vec2(0.,t*.8))*.4;float e=smoothstep(0.,.14,u.x)*(1.-smoothstep(.86,1.,u.x));vec3 k=mix(vec3(.42,.8,.92),vec3(1.),smoothstep(.32,.68,a));k=mix(k,vec3(1.),(1.-smoothstep(0.,.16,u.y)));gl_FragColor=vec4(k*c,e*(.8+.2*a));${OUT}}`});
  const w=new X.Mesh(W,fallM);w.position.set(0,0,cz);land.add(w)}
 // ufuktaki adacıklar
 if(TEMA.ufuk)TEMA.ufuk(ortam);else for(let i=0;i<16;i++){const a=PI*(.06+.88*i/15)+(R()-.5)*.12,d=30+R()*22,x=Math.cos(a)*d*1.25,z=-Math.sin(a)*d;if(Math.abs(x)<4)continue;const q=1.6+R()*2.4;L.rock.push([TM(x,.1,z,[q*1.3,q*(.5+R()*.7),q],R()*6),g1.clone().lerp(rk,.45)]);for(let j=0;j<4;j++)L.pine.push([TM(x+(R()-.5)*q*1.3,q*.42,z+(R()-.5)*q,1.3+R(),R()*6),l1.clone().lerp(l2,R())])}
 inst(treeG,leafM,L.tree,1);inst(pineG,leafM,L.pine,1);inst(palmG,palmM,L.palm,1);const gr=inst(grassG,grassM,L.grass,0,1);land.userData.gr=gr;if(gr){gr.userData.n=gr.count;if(q>=2)gr.count=gr.count>>1}inst(flowG,flowM,L.flow,0,1);inst(rockG,MAT.mat,L.rock,1);const bx=pre(box(1,1,1),'#ffffff');inst(bx,MAT.mat,L.plank,1);inst(bx,MAT.mat,L.post,1);
 buharM.uniforms.o.value.set(0,0,cz+2.75);huzme();isU[10].set(0,0,-99);isU[11].set(0,0,-99);ship.userData.o=TEMA.gemiYer?TEMA.gemiYer(wide):wide?[0,.35]:[0,-1.6]}
function setMood(i){moodI=i;mood=MOOD[i];const m=mood;sunDir.set(...m.sun).normalize();sun.color.set(m.sunC);sun.intensity=m.sunI;sun.position.copy(sunDir).multiplyScalar(34);hemi.color.set(m.hemi[0]);hemi.groundColor.set(m.hemi[1]);hemi.intensity=m.hemi[2];
 const u=pisM.uniforms;u.ray.value=m.ray;u.mie.value=m.mie;u.bulut.value=m.bulut;u.tint.value.set(m.skyT);u.base.value.set(m.base);skyM.uniforms.star.value=m.star;scene.fog.color.set(m.fog).multiplyScalar(m.sis||(i===2?1.05:1.3));u.fogC.value.copy(scene.fog.color);if(m.neb)['nb1','nb2','nb3'].forEach((k,j)=>u[k].value.set(m.neb[j]));const w=seaM.uniforms;w.sunC.value.set(m.sunC);w.deep.value.set(m.deep);w.shal.value.set(m.shal);w.fogC.value.copy(scene.fog.color);
 petM.uniforms.a.value.set(m.petal[0]);petM.uniforms.b.value.set(m.petal[1]);petM.uniforms.glow.value=m.glow;petM.blending=m.glow?X.AdditiveBlending:X.NormalBlending;petM.needsUpdate=true;huzM.uniforms.c.value.set(m.sunC);huzM.uniforms.g.value=m.huz;isikM.uniforms.c.value.set(m.toz);isikM.uniforms.g.value=m.tozG;buharM.uniforms.c.value.set(m.buhar);heroM.color.set(m.hero||['#ffffff','#ffe9d2','#c9c2ee'][i]);
 main.setRenderTarget(hdr);main.render(pisS,pcam);main.setRenderTarget(null);env?.dispose();env=pm.fromScene(envS,.02);scene.environment=env.texture;for(const k in MAT)if(MAT[k].isMeshStandardMaterial)MAT[k].envMapIntensity=k==='mat'?m.env*.7:k==='gloss'?m.env:m.env*1.5;for(const k of[leafM,grassM,flowM,palmM])k.envMapIntensity=m.env*.7;
 const p=postM.uniforms;p.ex.value=m.exp;p.sat.value=m.sat;p.con.value=m.con;p.lift.value.set(...m.lift);p.gain.value.set(...m.gain);p.vig.value=m.vig;p.gol.value.set(...m.gol);p.par.value.set(...m.par);p.gc.value.set(m.sunC);if(fallM)fallM.uniforms.c.value.set(m.star?'#9fb0ff':'#ffffff');if(wide!==null)build();if(fallM)fallM.uniforms.c.value.set(m.star?'#9fb0ff':'#ffffff')}

/* ---- 12. renk düzenleme: ton eşleme + ışıma + renk ---- */
const rt=lite?null:new X.WebGLRenderTarget(4,4,{type:X.HalfFloatType,samples:4,generateMipmaps:true,minFilter:X.LinearMipmapLinearFilter});
const postM=new X.ShaderMaterial({depthTest:false,depthWrite:false,uniforms:{m:{value:rt?.texture},ex:{value:1},sat:{value:1},con:{value:1},lift:{value:V()},gain:{value:V(1,1,1)},vig:{value:.2},px:{value:new X.Vector2()},gol:{value:V()},par:{value:V()},gs:{value:V()},gc:{value:C('#fff')}},vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}',
 fragmentShader:`varying vec2 u;uniform sampler2D m;uniform float ex,sat,con,vig;uniform vec3 lift,gain,gol,par,gs,gc;uniform vec2 px;
vec3 aces(vec3 x){return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.);}
vec3 hi(vec2 o){return min(max(texture2D(m,u+o*px,4.2).rgb-.85,0.),vec3(1.6));}
void main(){vec3 c=texture2D(m,u).rgb;c+=(hi(vec2(14.,6.))+hi(vec2(-14.,-6.))+hi(vec2(6.,-14.))+hi(vec2(-6.,14.)))*.16;
 if(gs.z>.01){vec2 dv=(gs.xy-u)/20.,q=u;float w=1.,z=0.;for(int i=0;i<20;i++){q+=dv;vec2 e=step(vec2(0.),q)*step(q,vec2(1.));z+=max(dot(texture2D(m,q,2.5).rgb,vec3(.333))-.8,0.)*w*e.x*e.y;w*=.94;}c+=gc*min(z*.035,.6)*gs.z;}
 c=aces(c*ex*.82);c=pow(c,vec3(1./2.2));c=c*gain+lift*(1.-c);float l=dot(c,vec3(.3,.59,.11));c+=gol*(1.-smoothstep(0.,.5,l))+par*smoothstep(.5,1.,l);c=mix(vec3(l),c,sat);c=mix(c,c*c*(3.-2.*c),.18);c=(c-.5)*con+.5;vec2 q=u-.5;c*=1.-vig*smoothstep(.15,.75,dot(q,q)*1.6);gl_FragColor=vec4(clamp(c,0.,1.),1.);}`});
const postS=new X.Scene();postS.add(new X.Mesh(new X.PlaneGeometry(2,2),postM));const pcam=new X.OrthographicCamera(-1,1,1,-1,0,1);

/* ---- 11. kamera: yaklaşırken FOV açılıp kapanır ---- */
let W=1,Hh=1,q=0,fr=0,base={p:V(0,10,20),l:V(),f:38,ox:0,oy:0},cur={p:V(),l:V(),f:38,ox:0,oy:0},an=null,foc=-1,ptr=[0,0],pt=[0,0],heroI=TEMA.heroI??4;
addEventListener('pointermove',e=>{ptr=[e.clientX/innerWidth-.5,e.clientY/innerHeight-.5]});
const view=()=>{cam.fov=cur.f;cam.aspect=W/Hh;cam.setViewOffset(W,Hh,cur.ox,cur.oy,W,Hh)};
function resize(w,h,ins){W=w;Hh=h;const wd=w/h>1.12,sk=wd?1:Math.round(cl(1-(2.02-h/w)*.72,.55,1)*20)/20;if(wd!==wide||sk!==sik){wide=wd;sik=sk;build()}const pr=main.getPixelRatio();main.setSize(w,h,false);rt?.setSize(w*pr,h*pr);postM.uniforms.px.value.set(1/w,1/h);petM.uniforms.px.value=pr*h/900;const k=q>1?.35:lite?.5:.85;refRT.setSize(Math.max(64,w*k|0),Math.max(64,h*k|0));
 const pit=(wide?16.5:23.5)*PI/180,cz=spots.reduce((a,s)=>a-s[1],0)/spots.length,tg=V(0,.4,cz),dir=V(0,Math.sin(pit),Math.cos(pit)),P=[];for(const s of spots)P.push(V(s[0]-1.75,0,-s[1]),V(s[0]+1.75,0,-s[1]),V(s[0],2.6,-s[1]),V(s[0],0,-s[1]+2.6));
 const F=wide?49:44;cam.fov=F;cam.aspect=w/h;cam.clearViewOffset();let D=12,b;for(;D<90;D*=1.025){cam.position.copy(tg).addScaledVector(dir,D);cam.lookAt(tg);cam.updateMatrixWorld();b=[9,-9,9,-9];for(const p of P){const v=p.clone().project(cam);b=[Math.min(b[0],v.x),Math.max(b[1],v.x),Math.min(b[2],v.y),Math.max(b[3],v.y)]}if(b[1]-b[0]<=1.98&&(b[3]-b[2])/2<=(h-ins[0]-ins[1])/h)break}
 const sc=1-(ins[0]+h-ins[1])/h;base={p:cam.position.clone(),l:tg,f:F,ox:0,oy:(sc-(b[2]+b[3])/2)*h/2};scene.fog.near=D*1.15;scene.fog.far=D*1.15+58;seaM.uniforms.fogR.value.set(D*1.2,D*1.2+62);sun.target.position.set(0,0,cz);sun.position.copy(sunDir).multiplyScalar(34).add(sun.target.position);
 if(foc>=0&&!an)Object.assign(cur,focV(foc));else if(!an)Object.assign(cur,{...base,p:base.p.clone(),l:base.l.clone()});main.shadowMap.needsUpdate=true}
const focV=i=>{const s=isl[i];return{p:V(s.x+(wide?.6:0),2.7,s.z+(wide?6.4:8.6)),l:V(s.x,1.0,s.z),f:34,ox:wide?W*.2:0,oy:wide?0:Hh*.21}};
const go=(to,ms,kick)=>new Promise(r=>{if(still){Object.assign(cur,to);r();return}an={a:{...cur,p:cur.p.clone(),l:cur.l.clone()},b:to,t:0,ms,kick,r}});
const focus=i=>{foc=i;heroI=i;return go(focV(i),950,24)},blur=()=>{if(foc<0)return;foc=-1;go({...base,p:base.p.clone(),l:base.l.clone()},800,8)};
const v3=V(),yon=V();
function project(i,h){h?v3.set(isl[i].x,h,isl[i].z):v3.set(isl[i].x,0,isl[i].z+1.45);v3.project(cam);return[(v3.x+1)/2*W,(1-v3.y)/2*Hh]}
function render(t,dt){fr++;U.t.value=still?6:t;const T=U.t.value;
 if(an){an.t+=dt*1000/an.ms;const e=an.t>=1?1:an.t<.5?4*an.t**3:1-Math.pow(-2*an.t+2,3)/2,{a,b}=an;cur.p.lerpVectors(a.p,b.p,e);cur.l.lerpVectors(a.l,b.l,e);cur.ox=lerp(a.ox,b.ox,e);cur.oy=lerp(a.oy,b.oy,e);cur.f=lerp(a.f,b.f,e)+Math.sin(PI*e)*an.kick;if(an.t>=1){const r=an.r;an=null;r()}}
 view();for(const i of[0,1])pt[i]+=((still?0:ptr[i])-pt[i])*Math.min(1,dt*3);const k=foc>=0?.3:.4;cam.position.set(cur.p.x+pt[0]*k+Math.sin(T*.25)*.12*k,cur.p.y-pt[1]*k*.6,cur.p.z);cam.lookAt(cur.l);cam.updateMatrixWorld();
 isl.forEach(({d})=>{if(d.userData.spin){d.userData.spin.rotation.set(.35,T*.7,0);d.userData.spin.position.y=1.15+Math.sin(T*1.4)*.07}if(d.userData.beam)d.userData.beam.rotation.y=T*.5});
 const h=isl[heroI];const hy=typeof TEMA.heroYer==='function'?TEMA.heroYer(heroI):TEMA.heroYer;hero.position.set(h.x+(hy?.[0]??1.08),hy?.[1]??.3,h.z+(hy?.[2]??.78));TEMA.kare?.(T,isl,ship);hero.rotation.y=Math.atan2(cam.position.x-hero.position.x,cam.position.z-hero.position.z);if(!still){const c=T%9;kare(c<4?c*10:32+Math.abs((T*3)%14-7))}
 const o=ship.userData.o;if(!TEMA.gemiKare)ship.position.set(Math.sin(T*.07)*(wide?6:1.3)+o[0],.16+Math.sin(T*1.3)*.03,o[1]);if(!TEMA.gemiKare)ship.rotation.set(Math.sin(T*.9)*.05,Math.cos(T*.07)>0?0:PI,Math.sin(T*1.1)*.04);else TEMA.gemiKare(T,ship,o,wide);
 if(fr%(q>2?30:q?4:2)===0)main.shadowMap.needsUpdate=true;
 if(sea.visible&&(fr%(q>1?3:lite?2:1)===0||fr<3))reflect();if(lite){main.setRenderTarget(null);main.toneMapping=X.CustomToneMapping;main.toneMappingExposure=mood.exp;main.render(scene,cam);main.toneMapping=X.NoToneMapping;return}main.setRenderTarget(rt);main.clear();main.render(scene,cam);main.setRenderTarget(null);v3.copy(cam.position).addScaledVector(sunDir,100).project(cam);const on=sunDir.dot(cam.getWorldDirection(yon))>0,uz=Math.max(Math.abs(v3.x),Math.abs(v3.y));postM.uniforms.gs.value.set((v3.x+1)/2,(v3.y+1)/2,on?cl(2.4-uz)*.8:0);main.render(postS,pcam)}
function setQ(n){if(n<0||n>3)return false;q=n;main.setPixelRatio(Math.min(devicePixelRatio,[1.75,1.4,1.1,.85][q]));if(land){const g=land.userData.gr;if(g)g.count=q>=2?g.userData.n>>1:g.userData.n}return true}
const lower=()=>setQ(q+1);
const grab=()=>{render(U.t.value,0);const c=document.createElement('canvas'),k=480/Math.max(W,Hh);c.width=W*k;c.height=Hh*k;c.getContext('2d').drawImage(main.domElement,0,0,c.width,c.height);return c.toDataURL('image/jpeg',.7)};
return{A,setMood,resize,render,project,focus,blur,grab,lower,setQ,get q(){return q},Kit,MAT,rbox,get mood(){return moodI},set hero(i){heroI=i},get busy(){return!!an},get focused(){return foc>=0}}};
