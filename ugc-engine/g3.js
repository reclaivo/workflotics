import * as THREE from 'three';
import {RoomEnvironment} from 'three/addons/environments/RoomEnvironment.js';
import {FontLoader} from 'three/addons/loaders/FontLoader.js';
import {TextGeometry} from 'three/addons/geometries/TextGeometry.js';
const W=1080,H=1920,AD=THREE.AdditiveBlending;
const E=(a,b,t)=>Math.min(1,Math.max(0,(t-a)/(b-a)));const eo=x=>1-Math.pow(1-x,3);const ob=x=>{const c=1.70158;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const rnd=i=>{const x=Math.sin(i*127.1+311.7)*43758.5453;return x-Math.floor(x)};
let FONT=null,ENV=null,envR=null;
function tex(fn,w=128,h=128){const c=document.createElement('canvas');c.width=w;c.height=h;fn(c.getContext('2d'),w,h);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;return t}
const dot=tex((x,w,h)=>{const g=x.createRadialGradient(w/2,h/2,0,w/2,h/2,w/2);g.addColorStop(0,'rgba(255,255,255,1)');g.addColorStop(.25,'rgba(255,255,255,.55)');g.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=g;x.fillRect(0,0,w,h)});
const beamT=tex((x,w,h)=>{const im=x.createImageData(w,h);for(let j=0;j<h;j++)for(let i=0;i<w;i++){const u=(i/w-.5)*2,v=j/h;const a=Math.exp(-u*u*3.2)*Math.pow(1-v,1.3)*Math.min(1,v*8);const k=(j*w+i)*4;im.data[k]=im.data[k+1]=im.data[k+2]=255;im.data[k+3]=a*255}x.putImageData(im,0,0)},64,256);
const moonT=tex((x,w,h)=>{x.fillStyle='#a58ce0';x.fillRect(0,0,w,h);for(let i=0;i<46;i++){const r=4+rnd(i)*20,px=rnd(i+9)*w,py=rnd(i+21)*h;const g=x.createRadialGradient(px,py,0,px,py,r);g.addColorStop(0,'rgba(120,80,190,.55)');g.addColorStop(.8,'rgba(150,110,215,.25)');g.addColorStop(1,'rgba(150,110,215,0)');x.fillStyle=g;x.beginPath();x.arc(px,py,r,0,7);x.fill()}},256,256);
function mkLayer(full,ambient){
 const r=new THREE.WebGLRenderer({antialias:!ambient,alpha:true,preserveDrawingBuffer:true});r.setSize(ambient?W/2:W,ambient?H/2:H,false);r.setPixelRatio(1);r.toneMapping=THREE.ACESFilmicToneMapping;r.toneMappingExposure=1.05;r.setClearColor(0x000000,0);
 const gc=r.domElement;const c=document.createElement('canvas');c.width=gc.width;c.height=gc.height;c.style.cssText='position:absolute;left:0;top:0;width:1080px;height:1920px';const cx=c.getContext('2d');
 const scene=new THREE.Scene();{const pm=new THREE.PMREMGenerator(r);scene.environment=pm.fromScene(new RoomEnvironment(),.04).texture;pm.dispose()}scene.environmentIntensity=.9;
 const cam=new THREE.PerspectiveCamera(32,W/H,.1,200);cam.position.set(0,.2,12.5);
 const key=new THREE.DirectionalLight(0xf2e6ff,2.2);key.position.set(-3,4,6);scene.add(key);
 const rim1=new THREE.PointLight(0xff4fd8,70,0,2);rim1.position.set(4.5,2,-2);scene.add(rim1);
 const rim2=new THREE.PointLight(0x5b7bff,60,0,2);rim2.position.set(-4.5,-1,-2);scene.add(rim2);
 scene.add(new THREE.AmbientLight(0x6a3fb0,.5));
 const L={r,c,scene,cam,ups:[],draw(lt,dur){cam.position.x=Math.sin(lt*.4)*.5;cam.position.y=.2+Math.sin(lt*.3)*.15;cam.lookAt(0,.3,0);rim1.position.x=4.5+Math.sin(lt*.8)*1.2;rim2.position.y=-1+Math.cos(lt*.7)*1.2;L.ups.forEach(f=>f(lt,dur));r.render(scene,cam);cx.clearRect(0,0,c.width,c.height);cx.drawImage(gc,0,0)}};
 // backdrop
 if(full||ambient){const m=new THREE.ShaderMaterial({transparent:true,depthWrite:false,uniforms:{a:{value:1}},vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
  fragmentShader:'varying vec2 u;uniform float a;void main(){float d=length((u-vec2(.5,.52))*vec2(1.,.62));vec3 c=mix(vec3(.006,.002,.02),vec3(.05,.016,.13),smoothstep(.72,.0,d));c+=vec3(.16,.05,.36)*smoothstep(.28,.0,d)*.38;c*=1.-.5*smoothstep(.5,.62,abs(u.y-.5)+.0);gl_FragColor=vec4(c,a);}'});
  const p=new THREE.Mesh(new THREE.PlaneGeometry(70,120),m);p.position.z=-14;p.renderOrder=-10;scene.add(p)}
 // light beams
 const bm=[];if(full||ambient)for(let i=0;i<5;i++){const mt=new THREE.MeshBasicMaterial({map:beamT,color:i%2?0xb07aff:0xff7ae0,transparent:true,opacity:.2,blending:AD,depthWrite:false,side:THREE.DoubleSide});const p=new THREE.Mesh(new THREE.PlaneGeometry(2.2+rnd(i)*1.6,15),mt);p.position.set(-3.2+i*1.7,3.2,-6-i*.4);p.rotation.z=(i-2)*.16;scene.add(p);bm.push(p)}
 L.ups.push(lt=>bm.forEach((p,i)=>{p.rotation.z=(i-2)*.16+Math.sin(lt*.5+i)*.07;p.material.opacity=(full?.09:.05)*(.6+.4*Math.sin(lt*.9+i*1.7))}));
 // bokeh particles
 const N=ambient?70:full?110:40,pos=new Float32Array(N*3),ph=new Float32Array(N),sz=new Float32Array(N);for(let i=0;i<N;i++){pos[i*3]=(rnd(i)-.5)*9;pos[i*3+1]=(rnd(i+7)-.5)*15;pos[i*3+2]=-7+rnd(i+13)*10;ph[i]=rnd(i+3);sz[i]=(.05+Math.pow(rnd(i+5),2.2)*.5)}
 const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.BufferAttribute(pos,3));g.setAttribute('ph',new THREE.BufferAttribute(ph,1));g.setAttribute('sz',new THREE.BufferAttribute(sz,1));
 const bk=new THREE.Points(g,new THREE.ShaderMaterial({transparent:true,depthWrite:false,blending:AD,uniforms:{t:{value:0}},
  vertexShader:'attribute float ph;attribute float sz;uniform float t;varying float a;varying float s;void main(){vec3 p=position;p.y=mod(p.y+7.5+t*(.12+ph*.35),15.)-7.5;p.x+=sin(t*.5+ph*20.)*.25;vec4 mv=modelViewMatrix*vec4(p,1.);gl_Position=projectionMatrix*mv;gl_PointSize=sz*2300./-mv.z;a=(.25+ph*.55)*smoothstep(7.5,5.5,abs(p.y));s=sz;}',
  fragmentShader:'varying float a;varying float s;void main(){float d=length(gl_PointCoord-.5);float ring=smoothstep(.5,.44,d)*(.45+.55*smoothstep(.12,.48,d));vec3 col=mix(vec3(.75,.5,1.),vec3(1.,.55,.9),s*1.2);gl_FragColor=vec4(col,ring*a*.6);}'}));
 if(full||ambient){scene.add(bk);L.ups.push(lt=>bk.material.uniforms.t.value=lt)}
 // floor grid
 if(full){const fm=new THREE.ShaderMaterial({transparent:true,depthWrite:false,blending:AD,uniforms:{t:{value:0}},vertexShader:'varying vec3 w;void main(){w=(modelMatrix*vec4(position,1.)).xyz;gl_Position=projectionMatrix*viewMatrix*vec4(w,1.);}',
  fragmentShader:'varying vec3 w;uniform float t;void main(){vec2 g=vec2(w.x,w.z+t*.6);vec2 f=abs(fract(g*.9-.5)-.5)/fwidth(g*.9);float l=1.-min(min(f.x,f.y),1.);float fade=smoothstep(-26.,2.,w.z)*smoothstep(7.,0.,w.z-6.);float c=l*fade*.5;gl_FragColor=vec4(vec3(.62,.36,1.)*c,c);}'});
  const fl=new THREE.Mesh(new THREE.PlaneGeometry(40,60),fm);fl.rotation.x=-Math.PI/2;fl.position.y=-2.45;scene.add(fl);L.ups.push(lt=>fm.uniforms.t.value=lt)}
 // floating chrome spheres for depth
 if(full||ambient){const mt=new THREE.MeshPhysicalMaterial({color:0xa66bff,metalness:.55,roughness:.28,clearcoat:.6,envMapIntensity:2.2,emissive:0x3a1280,emissiveIntensity:.5});const S=ambient?[[-2.0,3.0,-2.5,.14],[1.9,2.4,-3,.18]]:[[-1.9,2.9,-1.5,.15],[1.95,3.2,-2,.2],[-1.8,-1.2,-1,.12],[2.0,-.5,-1.2,.17]];const ss=S.map(([x,y,z,s],i)=>{const m=new THREE.Mesh(new THREE.SphereGeometry(s,48,32),mt);m.position.set(x,y,z);scene.add(m);return m});L.ups.push(lt=>ss.forEach((m,i)=>{m.position.y=S[i][1]+Math.sin(lt*.9+i*2)*.18;m.position.x=S[i][0]+Math.cos(lt*.6+i)*.1}))}
 return L}
function core(L,sc=1){const g=new THREE.Group();L.scene.add(g);
 const NP=2600,pp=new Float32Array(NP*3),pb=new Float32Array(NP*3);for(let i=0;i<NP;i++){const y=1-2*(i+.5)/NP,rr=Math.sqrt(1-y*y),a=i*2.39996;pb[i*3]=Math.cos(a)*rr;pb[i*3+1]=y;pb[i*3+2]=Math.sin(a)*rr}
 const pgm=new THREE.BufferGeometry();pgm.setAttribute('position',new THREE.BufferAttribute(pp,3));const glass=new THREE.Points(pgm,new THREE.PointsMaterial({size:.055,map:dot,color:0xd9b8ff,transparent:true,blending:AD,depthWrite:false}));g.add(glass);
 const sh=new THREE.Mesh(new THREE.SphereGeometry(1.18,64,48),new THREE.MeshPhysicalMaterial({color:0x1a0838,metalness:.2,roughness:.25,clearcoat:1,envMapIntensity:1.2,transparent:true,opacity:.88}));g.add(sh);
 const cr=new THREE.Mesh(new THREE.SphereGeometry(.42,48,32),new THREE.MeshBasicMaterial({color:0xf0dcff}));g.add(cr);
 const gl=new THREE.Sprite(new THREE.SpriteMaterial({map:dot,color:0xb06cff,blending:AD,transparent:true,depthWrite:false}));gl.scale.set(4.2,4.2,1);gl.material.opacity=.35;g.add(gl);
 const wf=new THREE.Mesh(new THREE.IcosahedronGeometry(.95,1),new THREE.MeshBasicMaterial({color:0xe6ceff,wireframe:true,transparent:true,opacity:.4,blending:AD}));g.add(wf);
 const rings=[[2.0,.018,0xd9b8ff],[2.35,.02,0xff8ae6],[2.7,.016,0x9fb4ff]].map(([R,t,col],i)=>{const m=new THREE.Mesh(new THREE.TorusGeometry(R,t,16,220),new THREE.MeshBasicMaterial({color:col,transparent:true,opacity:.85,blending:AD}));g.add(m);return m});
 const chrome=new THREE.Mesh(new THREE.TorusGeometry(2.55,.07,32,240),new THREE.MeshPhysicalMaterial({color:0xb27bff,metalness:1,roughness:.16,clearcoat:1,envMapIntensity:1.6}));g.add(chrome);
 const sats=[];for(let i=0;i<6;i++){const s=new THREE.Mesh(new THREE.SphereGeometry(i%2?.14:.1,32,24),new THREE.MeshPhysicalMaterial({color:i%2?0xffffff:0xc08cff,metalness:1,roughness:.1,emissive:0x6a2bd0,emissiveIntensity:.5}));g.add(s);sats.push(s)}
 const NN=46,nd=[];for(let i=0;i<NN;i++){const u=rnd(i)*2-1,a=rnd(i+4)*6.283,R=3.05+rnd(i+8)*.5,q=Math.sqrt(1-u*u);nd.push(new THREE.Vector3(R*q*Math.cos(a),R*u*.8,R*q*Math.sin(a)))}
 const lp=[];for(let i=0;i<NN;i++)for(let j=i+1;j<NN;j++)if(nd[i].distanceTo(nd[j])<1.9){lp.push(nd[i].x,nd[i].y,nd[i].z,nd[j].x,nd[j].y,nd[j].z)}
 const net=new THREE.Group();g.add(net);const lg=new THREE.BufferGeometry();lg.setAttribute('position',new THREE.Float32BufferAttribute(lp,3));net.add(new THREE.LineSegments(lg,new THREE.LineBasicMaterial({color:0xb98cff,transparent:true,opacity:.3,blending:AD,depthWrite:false})));
 const pg=new THREE.BufferGeometry().setFromPoints(nd);net.add(new THREE.Points(pg,new THREE.PointsMaterial({size:.32,map:dot,color:0xe2c8ff,transparent:true,blending:AD,depthWrite:false})));
 L.ups.push((lt)=>{const k=ob(E(0,.7,lt));g.scale.setScalar(sc*(.5+.5*k));g.position.y=.3+Math.sin(lt*.9)*.08;{const q=glass.geometry.attributes.position.array;for(let i=0;i<NP;i++){const x=pb[i*3],y=pb[i*3+1],z=pb[i*3+2];const w=1.3+.09*Math.sin(x*4+lt*1.6)*Math.cos(y*3+lt*1.2)+.06*Math.sin(z*5-lt*2);q[i*3]=x*w;q[i*3+1]=y*w;q[i*3+2]=z*w}glass.geometry.attributes.position.needsUpdate=true}glass.rotation.set(lt*.15,lt*.3,0);sh.rotation.y=lt*.2;wf.rotation.set(-lt*.5,lt*.6,0);cr.scale.setScalar(1+.06*Math.sin(lt*3));gl.material.opacity=.3+.1*Math.sin(lt*2.4);
  rings.forEach((m,i)=>m.rotation.set(1.1+i*.55+Math.sin(lt*.3+i)*.2,lt*(.35+i*.12)*(i%2?-1:1),i*.9));chrome.rotation.set(1.25,lt*.22,.5);
  sats.forEach((s,i)=>{const a=lt*(.8+i*.13)+i*1.05,R=2.0+(i%3)*.35,tl=1.1+(i%3)*.55;const x=Math.cos(a)*R,z=Math.sin(a)*R;s.position.set(x,z*Math.sin(tl)*.0+Math.sin(a*1.0+i)*.45,z)});net.rotation.set(.2,lt*.12,0)});return g}
function text3(L,txt,t){const g=new THREE.Group();L.scene.add(g);const geo=new TextGeometry(txt,{font:FONT,size:1,height:.38,curveSegments:14,bevelEnabled:true,bevelThickness:.06,bevelSize:.04,bevelSegments:8});geo.computeBoundingBox();const bb=geo.boundingBox;geo.translate(-(bb.max.x+bb.min.x)/2,-(bb.max.y+bb.min.y)/2,-.19);
 const w=bb.max.x-bb.min.x,h=bb.max.y-bb.min.y;const s=Math.min(3.5/w,2.4/h);
 const m=new THREE.Mesh(geo,new THREE.MeshPhysicalMaterial({color:0xc49cff,metalness:.55,roughness:.2,clearcoat:1,clearcoatRoughness:.06,envMapIntensity:2.4,emissive:0x5b22b8,emissiveIntensity:.9}));g.add(m);g.scale.setScalar(s);
 const gl=new THREE.Sprite(new THREE.SpriteMaterial({map:dot,color:0x9a4dff,blending:AD,transparent:true,depthWrite:false,opacity:.55}));gl.scale.set(7/s,5/s,1);gl.position.z=-1;g.add(gl);
 L.ups.push(lt=>{const k=ob(E(0,.55,lt));g.scale.setScalar(s*(.55+.45*k));g.rotation.set(Math.sin(lt*.7)*.09,-.28+Math.sin(lt*.8)*.12,0);g.position.y=.25+Math.sin(lt*1.1)*.06})}
function bars3(L){const g=new THREE.Group();g.position.y=-2.4;g.scale.setScalar(.84);L.scene.add(g);const Hs=[.9,1.45,2.1,2.9,3.9],cols=[0x7d3fe0,0x8d4cf0,0xa05eff,0xb67bff,0xd2a2ff];
 const cs=Hs.map((h,i)=>{const geo=new THREE.CylinderGeometry(.3,.3,h,56,1);geo.translate(0,h/2,0);const m=new THREE.Mesh(geo,new THREE.MeshPhysicalMaterial({color:cols[i],metalness:.55,roughness:.16,clearcoat:1,emissive:0x2a0a60,emissiveIntensity:.5,envMapIntensity:1.5}));m.position.x=-1.6+i*.8;g.add(m);
  const cap=new THREE.Mesh(new THREE.TorusGeometry(.3,.02,12,64),new THREE.MeshBasicMaterial({color:0xf0e0ff,blending:AD,transparent:true}));cap.rotation.x=Math.PI/2;m.add(cap);cap.position.y=h;return {m,cap,h}});
 const pts=Hs.map((h,i)=>new THREE.Vector3(-1.6+i*.8,h+.55,0.1));const cv=new THREE.CatmullRomCurve3(pts);const tube=new THREE.TubeGeometry(cv,120,.045,10,false);const tm=new THREE.Mesh(tube,new THREE.MeshBasicMaterial({color:0xffe9ff,blending:AD,transparent:true}));g.add(tm);const tot=tube.index.count;
 const hd=new THREE.Mesh(new THREE.SphereGeometry(.13,24,16),new THREE.MeshBasicMaterial({color:0xffffff}));g.add(hd);const glh=new THREE.Sprite(new THREE.SpriteMaterial({map:dot,color:0xd29bff,blending:AD,transparent:true,depthWrite:false}));glh.scale.set(1.2,1.2,1);hd.add(glh);
 L.ups.push(lt=>{g.rotation.y=-.35+Math.sin(lt*.6)*.1;cs.forEach((c,i)=>{const k=eo(E(.1+i*.15,.7+i*.15,lt));c.m.scale.y=Math.max(.02,k);c.cap.position.y=c.h*(1/Math.max(.02,k))*k;c.cap.scale.y=1/Math.max(.02,k)});
  const p=eo(E(.9,2.3,lt));tube.setDrawRange(0,Math.floor(tot*p/3)*3);hd.position.copy(cv.getPoint(Math.max(.001,p)));hd.visible=p>.01})}
function night3(L){const g=new THREE.Group();L.scene.add(g);const m=new THREE.Mesh(new THREE.SphereGeometry(1.5,64,48),new THREE.MeshStandardMaterial({map:moonT,emissiveMap:moonT,emissive:0x4a2a90,emissiveIntensity:.25,roughness:.85,metalness:0}));g.add(m);
 const gl=new THREE.Sprite(new THREE.SpriteMaterial({map:dot,color:0xa06cff,blending:AD,transparent:true,depthWrite:false}));gl.scale.set(5.2,5.2,1);gl.material.opacity=.28;g.add(gl);
 const ring=new THREE.Mesh(new THREE.TorusGeometry(2.4,.02,16,220),new THREE.MeshBasicMaterial({color:0xe6ceff,transparent:true,opacity:.8,blending:AD}));g.add(ring);const sat=new THREE.Mesh(new THREE.SphereGeometry(.12,24,16),new THREE.MeshBasicMaterial({color:0xffffff}));g.add(sat);
 L.ups.push(lt=>{const k=ob(E(0,.6,lt));g.scale.setScalar(.6+.4*k);g.position.y=.3+Math.sin(lt*.8)*.08;m.rotation.y=lt*.1;ring.rotation.set(1.2,0,lt*.4);const a=lt*1.2;sat.position.set(Math.cos(a)*2.4,0,0).applyEuler(ring.rotation)})}
function clock3(L){const g=new THREE.Group();L.scene.add(g);
 const face=new THREE.Mesh(new THREE.CylinderGeometry(1.5,1.5,.18,96),new THREE.MeshPhysicalMaterial({color:0x1a0838,metalness:.3,roughness:.25,clearcoat:1,envMapIntensity:1.2}));face.rotation.x=Math.PI/2;g.add(face);
 const rim=new THREE.Mesh(new THREE.TorusGeometry(1.5,.09,32,160),new THREE.MeshPhysicalMaterial({color:0xb27bff,metalness:1,roughness:.18,clearcoat:1,envMapIntensity:1.8}));g.add(rim);
 for(let i=0;i<60;i++){const big=i%5===0,m=new THREE.Mesh(new THREE.CylinderGeometry(big?.028:.014,big?.028:.014,big?.2:.08,8),new THREE.MeshBasicMaterial({color:big?0xf0e0ff:0xa985e8}));const a=i/60*6.2832;m.position.set(Math.sin(a)*1.28,Math.cos(a)*1.28,.12);m.rotation.z=-a;g.add(m)}
 const hand=(len,w,col,z)=>{const p=new THREE.Group();const m=new THREE.Mesh(new THREE.CylinderGeometry(w,w,len,16),new THREE.MeshPhysicalMaterial({color:col,metalness:.8,roughness:.2,emissive:col,emissiveIntensity:.5}));m.position.y=len/2-.1;p.add(m);p.position.z=z;g.add(p);return p};
 const hh=hand(.8,.06,0xd9b8ff,.16),mh=hand(1.12,.045,0xf0e0ff,.2),sh=hand(1.25,.016,0xff7ae0,.24);
 const cap=new THREE.Mesh(new THREE.SphereGeometry(.1,32,24),new THREE.MeshPhysicalMaterial({color:0xffffff,metalness:1,roughness:.1}));cap.position.z=.26;g.add(cap);
 const gl=new THREE.Sprite(new THREE.SpriteMaterial({map:dot,color:0x9a4dff,blending:AD,transparent:true,depthWrite:false,opacity:.35}));gl.scale.set(5,5,1);gl.position.z=-.4;g.add(gl);
 L.ups.push(lt=>{const k=ob(E(0,.6,lt));g.scale.setScalar(1.05*(.55+.45*k));g.position.y=.3;g.rotation.set(-.16,Math.sin(lt*.6)*.28,0);
  const n=lt*(4+lt*2.4);sh.rotation.z=-Math.floor(n)*Math.PI/30;mh.rotation.z=-lt*3.2;hh.rotation.z=-lt*.27})}
const G3={ready:false,layer(type,full,s){const amb=type==='ambient';const L=mkLayer(full,amb);
  if(type==='core'||type==='cube'||type==='flow')core(L,full?.66:.6);else if(type==='big')text3(L,s.text||'AI');else if(type==='bars')bars3(L);else if(type==='night')night3(L);else if(type==='clock')clock3(L);
  L.draw(0,1);return L}};
window.G3=G3;
new FontLoader().load('/node_modules/three/examples/fonts/helvetiker_bold.typeface.json',f=>{FONT=f;G3.ready=true});
