// Thambapanni engine: renderer, textures, materials, geometry parts and rigs. MIT licence.
'use strict';
const T=THREE,PI=Math.PI,$=i=>document.getElementById(i);
const rnd=(a,b)=>a+Math.random()*(b-a),clamp=(v,a,b)=>Math.max(a,Math.min(b,v)),lerp=(a,b,t)=>a+(b-a)*t,ss=(a,b,x)=>{const t=clamp((x-a)/(b-a),0,1);return t*t*(3-2*t)};
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
let seed=11;const sr=()=>(seed=(seed*16807)%2147483647)/2147483647;
const calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
// ---- renderer ----
const R=new T.WebGLRenderer({canvas:$('gl'),antialias:true,powerPreference:'high-performance'});
R.shadowMap.enabled=true;R.shadowMap.type=T.PCFSoftShadowMap;R.toneMapping=T.ACESFilmicToneMapping;R.info.autoReset=true;
const cam=new T.PerspectiveCamera(40,1,.5,900);
// ---- textures ----
const TA={},U={t:{value:0},wind:{value:calm?.15:1},tA:{value:null},tG:{value:null},tN:{value:null},tF:{value:null},fOn:{value:0},half:{value:120}};
const pic=(u,x)=>new Promise((y,n)=>{const i=new Image;if(x)i.crossOrigin='anonymous';i.onload=()=>y(i);i.onerror=()=>n(new Error(u));i.src=u});
const img=async u=>{try{const r=await fetch(u);if(!r.ok)throw 0;return await pic(URL.createObjectURL(await r.blob()))}catch{return await pic(u,true)}};
// a sheet of equal squares becomes one texture array, so every solid object shares one material
function layers(i,cols,rows){const n=i.width/cols,c=document.createElement('canvas');c.width=n;c.height=n;const g=c.getContext('2d',{willReadFrequently:true}),d=new Uint8Array(n*n*4*cols*rows);for(let k=0;k<cols*rows;k++){g.save();g.translate(0,n);g.scale(1,-1);g.drawImage(i,(k%cols)*n,Math.floor(k/cols)*n,n,n,0,0,n,n);g.restore();d.set(g.getImageData(0,0,n,n).data,k*n*n*4)}
 const t=new T.DataArrayTexture(d,n,n,cols*rows);t.wrapS=t.wrapT=T.RepeatWrapping;t.minFilter=T.LinearMipmapLinearFilter;t.magFilter=T.LinearFilter;t.generateMipmaps=true;t.anisotropy=Math.min(8,R.capabilities.getMaxAnisotropy());t.needsUpdate=true;return t}
const plain=(i,srgb)=>{const t=new T.Texture(i);t.wrapS=t.wrapT=T.RepeatWrapping;if(srgb)t.colorSpace=T.SRGBColorSpace;t.anisotropy=4;t.needsUpdate=true;return t};
const GSS='float ss(float a,float b,float x){float k=clamp((x-a)/(b-a),0.,1.);return k*k*(3.-2.*k);}';
const BUMP=`vec3 bump(vec3 n,float h,float a,float fd){vec3 sx=dFdx(-vViewPosition),sy=dFdy(-vViewPosition),r1=cross(sy,n),r2=cross(n,sx);float d=dot(sx,r1)*fd;vec3 g=sign(d)*a*(dFdx(h)*r1+dFdy(h)*r2);return normalize(abs(d)*n-g);}`;
// fog of war: one map texture, sampled by every material in the world
const FOW='uniform sampler2D tF;uniform float fOn,half_;varying vec3 vFw;vec3 fow(vec3 c){if(fOn<.5)return c;float f=texture2D(tF,vFw.xz/half_*.5+.5).r;vec2 e=abs(vFw.xz)/half_;f*=1.-smoothstep(.985,1.02,max(e.x,e.y));float g=dot(c,vec3(.3,.55,.15));c=mix(mix(vec3(g),c,.45)*.42,c,smoothstep(.5,.95,f));return mix(vec3(.018,.016,.015),c,smoothstep(.02,.45,f));}';
const FV='vec4 fw_=vec4(transformed,1.);\n#ifdef USE_INSTANCING\nfw_=instanceMatrix*fw_;\n#endif\nvFw=(modelMatrix*fw_).xyz;';
function fowPatch(q){Object.assign(q.uniforms,{tF:U.tF,fOn:U.fOn,half_:U.half});q.vertexShader=q.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 vFw;').replace('#include <project_vertex>','#include <project_vertex>\n'+FV);q.fragmentShader=q.fragmentShader.replace('#include <common>','#include <common>\n'+FOW).replace('#include <opaque_fragment>','#include <opaque_fragment>\ngl_FragColor.rgb=fow(gl_FragColor.rgb);')}
// layers: 0 cloth 1 skin 2 hide 3 brick 4 plaster 5 roof tile 6 wood 7 metal 8 bark 9 rock 10 straw 11 far forest 12 fur 13 woven palm 14 mud wall 15 ship planks; 16 spotted deer and 17 leopard reuse fur
const TS=[1.6,1.5,.55,.42,.2,.5,.6,1.1,.6,.3,.8,.055,2.2,.7,.45,.42,2.2,2.2];
const mat=new T.MeshStandardMaterial({vertexColors:true,side:T.DoubleSide,roughness:.85});
mat.onBeforeCompile=q=>{Object.assign(q.uniforms,{tA:U.tA,tN:U.tN});q.vertexShader=q.vertexShader.replace('#include <common>','#include <common>\nattribute vec3 tuv;varying vec3 vT;varying vec3 vP;').replace('#include <begin_vertex>','#include <begin_vertex>\nvT=tuv;vP=position;');
 q.fragmentShader=q.fragmentShader.replace('#include <common>','#include <common>\nuniform mediump sampler2DArray tA;uniform sampler2D tN;varying vec3 vT;varying vec3 vP;'+BUMP+`
 vec3 h3(vec3 p){p=fract(p*vec3(.1031,.1030,.0973));p+=dot(p,p.yxz+33.33);return fract((p.xxy+p.yxx)*p.zyx);}
 vec2 cell(vec3 p){vec3 i=floor(p),f=fract(p);float d=9.,e=9.;for(int x=-1;x<2;x++)for(int y=-1;y<2;y++)for(int z=-1;z<2;z++){vec3 g=vec3(x,y,z),r=g+h3(i+g+40.)*.75-f;float q=dot(r,r);if(q<d){e=d;d=q;}else e=min(e,q);}return sqrt(vec2(d,e));}`)
 .replace('#include <color_fragment>',`#include <color_fragment>
 float ly=floor(vT.z+.5);if(ly>15.5){if(ly<16.5){vec2 k=cell(vP*vec3(9.,10.,9.));float s=smoothstep(.26,.18,k.x)*smoothstep(.44,.56,vP.y);diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.86,.78,.62),s*.9);}else{vec2 k=cell(vP*vec3(11.,12.,11.));float s=smoothstep(.2,.28,k.x)*smoothstep(.47,.4,k.x);diffuseColor.rgb*=mix(1.,.09,s);}ly=12.;}
 vec3 tx=texture(tA,vec3(vT.xy,ly)).rgb;vec3 tm=tx*tx*4.;diffuseColor.rgb*=ly>2.5&&ly<5.5?mix(vec3(1.),tm,.6):ly>10.5&&ly<11.5?mix(vec3(.9),tm,.45):ly<.5?mix(vec3(1.),tm,.42):ly>12.5&&ly<14.5?mix(vec3(1.),tm,.5):tm;if(ly==3.||ly==4.){float g=texture2D(tN,vP.xz*.05+vP.y*.07).r;diffuseColor.rgb*=mix(vec3(.5,.56,.42),vec3(1.),smoothstep(-.4,1.7,vP.y+(g-.5)*3.));}`)
 .replace('#include <roughnessmap_fragment>','float roughnessFactor=ly==7.?.34:ly==1.?.62:ly==2.?.8:.92;').replace('#include <metalnessmap_fragment>','float metalnessFactor=ly==7.?.85:0.;')
 .replace('#include <normal_fragment_maps>','normal=bump(normal,tx.g,ly==3.||ly==5.?.05:ly==2.?.045:ly==1.||ly==7.?.01:ly==0.||ly==12.?.012:ly==11.?.35:.045,faceDirection);');fowPatch(q)};
// ---- parts: merged, textured geometry. Colour strings are '#rrggbb:layer'
const box=(x,y,z)=>new T.BoxGeometry(x,y,z),cyl=(a,b,h,n=14)=>new T.CylinderGeometry(a,b,h,n),sph=(r,a=16,b=11)=>new T.SphereGeometry(r,a,b),cone=(r,h,n=12)=>new T.ConeGeometry(r,h,n),ico=(r,d=2)=>new T.IcosahedronGeometry(r,d),lathe=(p,n=20)=>new T.LatheGeometry(p.map(a=>new T.Vector2(a[0],a[1])),n);
const _o=new T.Object3D,_c=new T.Color;
function finish(g,col,ly,sc,ao){const N=g.attributes.position.count,c=new Float32Array(N*3),t=new Float32Array(N*3),q=g.parameters||{},uv=g.attributes.uv,po=g.attributes.position,no=g.attributes.normal,k=TS[ly]*sc,ty=g.type;_c.set(col);
 for(let i=0;i<N;i++){const a=ao?ao[i]:1;c[i*3]=_c.r*a;c[i*3+1]=_c.g*a;c[i*3+2]=_c.b*a;let u,v;
  if(ty==='BoxGeometry'){const f=Math.floor(i/6);u=uv.getX(i)*(f<2?q.depth:q.width);v=uv.getY(i)*(f===2||f===3?q.depth:q.height)}
  else if(ty==='CylinderGeometry'||ty==='ConeGeometry'){const r=Math.max(q.radiusTop??0,q.radiusBottom??q.radius);if(Math.abs(no.getY(i))>.98){u=po.getX(i);v=po.getZ(i)}else{u=uv.getX(i)*r*6.28;v=uv.getY(i)*Math.hypot(q.height,r-(q.radiusTop??0))}}
  else if(ty==='SphereGeometry'){u=uv.getX(i)*q.radius*6.28;v=uv.getY(i)*q.radius*3.14}
  else{const j=i-i%3,x=Math.abs(no.getX(j)),y=Math.abs(no.getY(j)),z=Math.abs(no.getZ(j));if(x>y&&x>z){u=po.getZ(i);v=po.getY(i)}else if(y>z){u=po.getX(i);v=po.getZ(i)}else{u=po.getX(i);v=po.getY(i)}}
  t[i*3]=u*k;t[i*3+1]=v*k;t[i*3+2]=ly}
 g.setAttribute('color',new T.BufferAttribute(c,3));g.setAttribute('tuv',new T.BufferAttribute(t,3));return g}
function P(g,col,p=[0,0,0],r=[0,0,0],s=[1,1,1]){const[h,l]=col.split(':');if(g.index){const q=g.toNonIndexed();q.parameters=g.parameters;q.type=g.type;g=q}finish(g,h,+(l||1),(s[0]+s[1]+s[2])/3);_o.position.set(...p);_o.rotation.set(...r);_o.scale.set(...s);_o.updateMatrix();return g.applyMatrix4(_o.matrix)}
function join(l){let n=0;l.forEach(g=>n+=g.attributes.position.count);const o=new T.BufferGeometry;for(const[k,z]of[['position',3],['normal',3],['color',3],['tuv',3],...(l[0].attributes.skinIndex?[['skinIndex',4],['skinWeight',4]]:[])]){const a=k==='skinIndex'?new Uint16Array(n*z):new Float32Array(n*z);let i=0;for(const g of l){a.set(g.attributes[k].array,i);i+=g.attributes[k].array.length}o.setAttribute(k,new T.BufferAttribute(a,z))}return o}
const mesh=(g,cs=true)=>{const m=new T.Mesh(g,mat);m.castShadow=cs;m.receiveShadow=true;return m};

// ---- rigs: smooth bodies bend with bones, equipment is fixed to one bone ----
const GOLD='#ffbf3f:7',IRON='#a9b0b4:7',COPPER='#d98a55:7',WOOD='#7a4a26:6',B64=s=>Uint8Array.from(atob(s),c=>c.charCodeAt(0)).buffer;
const human=k=>{const s=k?.91:1,w=k?.83:1,a=k?1.315:1.46,e=k?1.09:1.2;return[['hip',-1,[0,.95*s,0],[0,.85*s,0],.15],['chest',0,[0,1.1*s,0],[0,1.42*s,0],.17],['head',1,[0,1.55*s,0],[.01,1.78*s,0],.1],
 ['ur',1,[0,a,.2*w],[0,e,.33*w],.055],['fr',3,[0,e,.33*w],[.04,.92*(k?.96:1),.43*w],.045],['ul',1,[0,a,-.2*w],[0,e,-.33*w],.055],['fl',5,[0,e,-.33*w],[.04,.92*(k?.96:1),-.43*w],.045],
 ['tr',0,[0,.92*s,.1*w],[.015,.5*s,.115*w],.085],['sr',7,[.015,.5*s,.115*w],[-.02,.05,.13*w],.06],['tl',0,[0,.92*s,-.1*w],[.015,.5*s,-.115*w],.085],['sl',9,[.015,.5*s,-.115*w],[-.02,.05,-.13*w],.06]]};
// same numbers as build/mdl2.py quad(): length, shoulder, hip, chest, head joint, head size, snout, tail
const QD={deer:[.95,.92,.94,.21,[.68,1.3],.13,.13,[.14,-.12]],leopard:[1.05,.66,.66,.18,[.7,.72],.135,.07,[.75,-.15]],dog:[.6,.5,.49,.12,[.42,.6],.085,.085,[.22,.2]],boar:[.85,.68,.62,.23,[.58,.6],.17,.2,[.16,-.14]]};
const quadRig=([L,sh,hp,k,nk,hd,sn,tl])=>{const fx=L*.36,bx=-L*.41,w=k*.52,x0=-L/2-k*.35,y0=hp-k*.35;const l=[['body',-1,[bx,hp-k,0],[fx,sh-k,0],k],['neck',0,[L*.43,sh-k*.55,0],[nk[0],nk[1],0],k*.6],['head',1,[nk[0],nk[1],0],[nk[0]+hd*.6+sn,nk[1]-sn*.4,0],hd*.7],['tail',0,[x0,y0,0],[x0-tl[0],y0+tl[1],0],.05]];
 for(const[s,z]of[['r',w],['l',-w]])l.push(['f'+s,0,[fx,sh-k*1.2,z],[fx+.01,sh*.46,z],k*.35],['f'+s+'k',l.length,[fx+.01,sh*.46,z],[fx,.03,z],k*.2],['b'+s,0,[bx,hp-k,z],[bx+k*.35,hp*.54,z],k*.42],['b'+s+'k',l.length+2,[bx+k*.35,hp*.54,z],[bx-k*.12,.03,z],k*.22]);return l};
const RG={h:human(0),w:human(1),croc:[['body',-1,[-.5,.3,0],[.6,.3,0],.3],['head',0,[.75,.3,0],[1.6,.22,0],.16],['t0',0,[-.7,.3,0],[-1.35,.2,0],.18],['t1',2,[-1.35,.2,0],[-2.05,.1,0],.12]],peacock:[['body',-1,[-.1,.42,0],[.12,.42,0],.12],['head',0,[.15,.5,0],[.26,.82,0],.06],['tail',0,[-.2,.42,0],[-.36,.36,0],.08]],
e:[['body',-1,[-1.1,2.2,0],[1.1,2.3,0],.95],['head',0,[1.5,2.65,0],[2.25,2.8,0],.55],['t0',1,[2.42,2.45,0],[2.74,2.02,0],.24],['t1',2,[2.74,2.02,0],[2.86,1.52,0],.2],['t2',3,[2.86,1.52,0],[2.9,1.05,0],.16],['t3',4,[2.9,1.05,0],[3,.62,0],.13],['t4',5,[3,.62,0],[3.42,.42,0],.1],
 ['er',1,[1.86,2.6,.62],[1.35,2.4,1.02],.22],['el',1,[1.86,2.6,-.62],[1.35,2.4,-1.02],.22],
 ['fr',0,[.94,1.75,.52],[.98,1.1,.54],.33],['frk',9,[.98,1.1,.54],[.96,.1,.54],.25],['fl',0,[.94,1.75,-.52],[.98,1.1,-.54],.33],['flk',11,[.98,1.1,-.54],[.96,.1,-.54],.25],
 ['br',0,[-1.05,1.75,.5],[-.92,1.12,.52],.4],['brk',13,[-.92,1.12,.52],[-1.08,.1,.52],.25],['bl',0,[-1.05,1.75,-.5],[-.92,1.12,-.52],.4],['blk',15,[-.92,1.12,-.52],[-1.08,.1,-.52],.25]]};
for(const k in QD)RG[k]=quadRig(QD[k]);
function skin(g,rig,bone){const p=g.attributes.position,n=p.count,si=new Uint16Array(n*4),sw=new Float32Array(n*4),bs=RG[rig];if(bone!=null){const b=bs.findIndex(q=>q[0]===bone);for(let i=0;i<n;i++){si[i*4]=b;sw[i*4]=1}}
 else for(let i=0;i<n;i++){const x=p.getX(i),y=p.getY(i),z=p.getZ(i),w=bs.map(([,,a,b,r],j)=>{const dx=b[0]-a[0],dy=b[1]-a[1],dz=b[2]-a[2],t=clamp(((x-a[0])*dx+(y-a[1])*dy+(z-a[2])*dz)/(dx*dx+dy*dy+dz*dz),0,1),d=Math.hypot(x-a[0]-dx*t,y-a[1]-dy*t,z-a[2]-dz*t)/r;return[j,1/(.02+d*d*d*d*d*d)]}).sort((a,b)=>b[1]-a[1]).slice(0,4),s=w.reduce((q,a)=>q+a[1],0);w.forEach((a,j)=>{si[i*4+j]=a[0];sw[i*4+j]=a[1]/s})}
 g.setAttribute('skinIndex',new T.BufferAttribute(si,4));g.setAttribute('skinWeight',new T.BufferAttribute(sw,4));return g}
function sculpt(k,rig,col,ly,paint){const m=MODELS[k],v=new Int16Array(B64(m.v)),n=new Int8Array(B64(m.n)),a=new Uint8Array(B64(m.a)),t=new Uint16Array(B64(m.t)),N=t.length,po=new Float32Array(N*3),no=new Float32Array(N*3),ao=new Float32Array(N);for(let i=0;i<N;i++){const j=t[i];for(let c=0;c<3;c++){po[i*3+c]=v[j*3+c]/4000;no[i*3+c]=n[j*3+c]/127}ao[i]=.35+.65*a[j]/255}
 const g=new T.BufferGeometry;g.setAttribute('position',new T.BufferAttribute(po,3));g.setAttribute('normal',new T.BufferAttribute(no,3));finish(g,col,ly,1,ao);if(paint){const c=g.attributes.color,u=g.attributes.tuv;for(let i=0;i<N;i++){const j=i-i%3,x=(po[j*3]+po[j*3+3]+po[j*3+6])/3,y=(po[j*3+1]+po[j*3+4]+po[j*3+7])/3,z=(po[j*3+2]+po[j*3+5]+po[j*3+8])/3,q=paint(po[i*3],po[i*3+1],po[i*3+2],x,y,z);if(q){const[h,l]=q.split(':');_c.set(h);c.setXYZ(i,_c.r*ao[i],_c.g*ao[i],_c.b*ao[i]);if(l){const f=TS[+l]/TS[ly];u.setXYZ(i,u.getX(i)*f,u.getY(i)*f,+l)}}}}return skin(g,rig)}
function rigged(g,rig,c,r){const bs=RG[rig],B={},A=bs.map(([n,p,h])=>{const b=new T.Bone,q=p<0?[0,0,0]:bs[p][2];b.position.set(h[0]-q[0],h[1]-q[1],h[2]-q[2]);B[n]=b;return b});bs.forEach(([,p],i)=>{if(p>=0)A[p].add(A[i])});const m=new T.SkinnedMesh(g,mat);m.add(A[0]);m.updateMatrixWorld(true);m.bind(new T.Skeleton(A));m.castShadow=m.receiveShadow=true;m.boundingSphere=new T.Sphere(new T.Vector3(...c),r);m.boundingBox=new T.Box3().setFromCenterAndSize(new T.Vector3(...c),new T.Vector3(r*2,r*2,r*2));B.y0=bs[0][2][1];B.x0=bs[0][2][0];return{m,B}}
