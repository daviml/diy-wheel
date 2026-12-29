// Raspberry Pi Pico e fiação dos volantes AMG, para os visores (visor/ e ../na-base/).
// Medidas da placa: ficha oficial (51 × 21 × 1, furos 47 × 11,4, pinos a 2,54, fileiras a 17,78). Posição dos componentes: tirada da foto oficial.
// criaPico: grupo no referencial do gerar_pico.py (centro do volante, z = 0 na face de trás da chapa). criaFios: lê modelos/fios_<volante>.json (fios.py).
import * as THREE from 'three';
import { mergeGeometries } from 'three/addons/utils/BufferGeometryUtils.js';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
export const PINO=['','GP0','GP1','GND','GP2','GP3','GP4','GP5','GND','GP6','GP7','GP8','GP9','GND','GP10','GP11','GP12','GP13','GND','GP14','GP15','GP16','GP17','GND','GP18','GP19','GP20','GP21','GND','GP22','RUN','GP26','GP27','GND (AGND)','GP28','ADC_VREF','3V3 (OUT)','3V3_EN','GND','VSYS','VBUS'];
const Z_PLACA=-9.1, GIRO=-Math.PI/3, L=21, C=51;             // altura da face dos componentes e direção do USB (gerar_pico.py)
const pinoXY=n=>n<=20?[-8.89,24.13-2.54*(n-1)]:[8.89,-24.13+2.54*(n-21)];
const mat=(c,m=0,r=.6,o={})=>new THREE.MeshStandardMaterial({color:c,metalness:m,roughness:r,...o});

function serigrafia(){ const s=56, c=document.createElement('canvas'); c.width=L*s; c.height=C*s; const g=c.getContext('2d'); g.scale(s,s);        // mm, USB para cima
  g.fillStyle='#0b7f47'; g.fillRect(0,0,L,C);
  const tr=(p,w=.16,cor='#17995c')=>{ g.strokeStyle=cor; g.lineWidth=w; g.lineJoin='round'; g.beginPath(); p.forEach(([x,y],i)=>i?g.lineTo(x,y):g.moveTo(x,y)); g.stroke(); };
  // planos de cobre sob o verniz (um tom mais claro) e trilhas do RP2040 até os pinos
  g.fillStyle='#0f8b50'; g.beginPath(); g.roundRect(3.2,31.4,15,14.6,.6); g.fill(); g.beginPath(); g.roundRect(10.2,7,7.8,9,.5); g.fill();
  for(let i=0;i<20;i++){ const y=1.37+2.54*i, t=22.7+i*.34; for(const e of [0,1]){ const X=x=>e?L-x:x, k=3.0+Math.min(i,19-i)*.17, dy=Math.abs(t-y), x1=Math.min(6.4,k+dy*.35); tr([[X(2.3),y],[X(k),y],[X(x1),y+Math.sign(t-y)*Math.min(dy,(x1-k)/.35)],[X(6.9),t]]); } }
  for(let i=0;i<9;i++) tr([[7.6+i*.62,22.2],[7.6+i*.62,20.9-(i%3)*.5],[6.8+i*.95,17.6-(i%2)],[6.8+i*.95,14.5]],.13);
  for(const x of [9.9,11.1]) tr([[x,5.6],[x,16],[x-.5,17],[x-.5,22.2]],.2);
  g.fillStyle='#0a6e3d'; for(let i=0;i<70;i++){ const x=3+((i*7.31)%15), y=6+((i*11.7)%42); g.beginPath(); g.arc(x,y,.16,0,7); g.fill(); g.fillStyle=i%2?'#0a6e3d':'#1ca566'; }
  // anéis dourados dos furos de fixação e pontos de teste
  for(const x of [4.8,16.2]) for(const y of [2,49]){ g.fillStyle='#d9b95c'; g.beginPath(); g.arc(x,y,1.75,0,7); g.fill(); } for(const [x,y] of [[4.6,7.5],[16.5,44.9]]){ g.fillStyle='#f4f4ee'; g.beginPath(); g.arc(x,y,.85,0,7); g.fill(); g.fillStyle='#d78a35'; g.beginPath(); g.arc(x,y,.62,0,7); g.fill(); }
  // serigrafia branca
  g.fillStyle='#f3f6f2'; g.textAlign='center'; g.textBaseline='middle'; const tx=(t,x,y,h,rot=0,w=0)=>{ g.save(); g.translate(x,y); g.rotate(rot); g.font=`500 ${h}px "DejaVu Sans Mono",Consolas,monospace`; w?g.fillText(t,0,0,w):g.fillText(t,0,0); g.restore(); };
  tx('LED',4.8,6.05,1.15); tx('USB',10.5,6.05,1.15); tx('1',2.85,1.5,1.0); tx('2',2.85,4,1.0); tx('39',18.2,4,1.0); tx('BOOTSEL',4.15,12,1.25,-Math.PI/2); tx('Raspberry Pi Pico',4.15,37.2,1.7,-Math.PI/2,16.5); tx('2020',4.15,24.6,1.5,-Math.PI/2);
  g.save(); g.translate(4.15,27.4); g.rotate(-Math.PI/2); g.strokeStyle='#f3f6f2'; g.lineWidth=.16; g.beginPath(); g.arc(0,0,.95,0,7); g.stroke(); g.restore(); tx('C',4.15,27.4,1.2,-Math.PI/2);
  tx('DEBUG',10.9,47.3,1.15); g.beginPath(); g.moveTo(7.3,47); g.lineTo(8.3,47); g.lineTo(7.8,47.7); g.fill();
  // framboesa: contorno branco com as bolinhas verdes
  const cx=10.5, cy=42.3; g.fillStyle='#f3f6f2'; g.beginPath(); g.ellipse(cx,cy,3.45,3.55,0,0,7); g.fill(); for(const e of [-1,1]){ g.beginPath(); g.moveTo(cx,cy-3); g.bezierCurveTo(cx+e*.4,cy-5.9,cx+e*2.6,cy-6.1,cx+e*3.1,cy-5.4); g.bezierCurveTo(cx+e*2.9,cy-3.8,cx+e*1.6,cy-2.8,cx,cy-3); g.fill(); g.fillStyle='#0f8b50'; g.beginPath(); g.ellipse(cx+e*1.55,cy-4.5,.95,.5,-e*.7,0,7); g.fill(); g.fillStyle='#f3f6f2'; }
  g.fillStyle='#0f8b50'; for(const [x,y,r] of [[0,-1.9,.82],[-1.85,-1.35,.72],[1.85,-1.35,.72],[-1,0,.88],[1,0,.88],[-2.6,.45,.58],[2.6,.45,.58],[0,1.55,.85],[-1.75,1.75,.66],[1.75,1.75,.66],[0,2.95,.42]]){ g.beginPath(); g.arc(cx+x,cy+y,r,0,7); g.fill(); }
  const t=new THREE.CanvasTexture(c); t.colorSpace=THREE.SRGBColorSpace; t.anisotropy=16; t.wrapS=t.wrapT=THREE.RepeatWrapping; t.repeat.set(1/L,1/C); t.offset.set(.5,.5); return t; }
function gravado(w,h,f){ const c=document.createElement('canvas'); c.width=w; c.height=h; f(c.getContext('2d'),w,h); const t=new THREE.CanvasTexture(c); t.colorSpace=THREE.SRGBColorSpace; t.anisotropy=8; return t; }

export function criaPico(usados=[]){
  const G=new THREE.Group(), add=(g,m,nome,pai=G)=>{ const x=new THREE.Mesh(g,m); x.userData={nome}; pai.add(x); return x; }, P='Raspberry Pi Pico';
  const cx=(a,b,w,h,z0,al)=>{ const g=new THREE.BoxGeometry(w,h,al); g.translate(a-L/2,C/2-b,z0+al/2); return g; };                           // a, b = mm a partir do canto de cima à esquerda, USB para cima
  // placa com os 40 meios-furos da borda, os 40 furos e os 4 de fixação
  const s=new THREE.Shape(), Y=[...Array(20)].map((_,i)=>24.13-2.54*i); s.moveTo(-L/2,C/2); for(const y of Y){ s.lineTo(-L/2,y+.45); s.absarc(-L/2,y,.45,Math.PI/2,-Math.PI/2,true); } s.lineTo(-L/2,-C/2); s.lineTo(L/2,-C/2); for(const y of [...Y].reverse()){ s.lineTo(L/2,y-.45); s.absarc(L/2,y,.45,-Math.PI/2,-3*Math.PI/2,true); } s.lineTo(L/2,C/2); s.closePath();
  const furo=(x,y,r)=>{ const p=new THREE.Path(); p.absarc(x,y,r,0,7,true); s.holes.push(p); }; for(let n=1;n<=40;n++) furo(...pinoXY(n),.5); for(const x of [-5.7,5.7]) for(const y of [-23.5,23.5]) furo(x,y,1.05);
  const gp=new THREE.ExtrudeGeometry(s,{depth:1,bevelEnabled:false,curveSegments:10}); gp.translate(0,0,-1); add(gp,[mat(0xa6a6a6,.05,.45,{map:serigrafia()}),mat(0x9fae6a,0,.8)],P);
  // pinos: ilha dourada com furo e meio-furo; os de GND têm a ponta quadrada, como na placa
  const OURO=mat(0xe2bd63,.95,.28), ilha=q=>{ const h=new THREE.Shape(), r=.8; h.moveTo(0,r); h.lineTo(q?2.45:1.65,r); if(q) h.lineTo(2.45,-r); else h.absarc(1.65,0,r,Math.PI/2,-Math.PI/2,true); h.lineTo(0,-r); h.lineTo(0,-.45); h.absarc(0,0,.45,-Math.PI/2,Math.PI/2,false); h.lineTo(0,r); const f=new THREE.Path(); f.absarc(1.61,0,.5,0,7,true); h.holes.push(f); const g=new THREE.ExtrudeGeometry(h,{depth:1.07,bevelEnabled:false,curveSegments:12}); g.translate(0,0,-1.035); return g; }, I=[ilha(false),ilha(true)];
  for(let n=1;n<=40;n++){ const m=add(I[PINO[n].startsWith('GND')?1:0],OURO,`Pico — pino ${n}: ${PINO[n]}`), [x,y]=pinoXY(n); m.position.set(n<=20?-L/2:L/2,y,0); if(n>20) m.rotation.z=Math.PI; }
  const dbg=[7.96,10.5,13.04].map((a,i)=>{ const g=cx(a,49.9,1.55,2.1,-1.03,1.06); return g; }); add(mergeGeometries(dbg),OURO,'Pico — DEBUG: SWCLK, GND, SWDIO');
  // RP2040 7 × 7 com o texto gravado, terminais em volta
  const PRETO=mat(0x17181a,.1,.55), PRATA=mat(0xc9cdd2,.95,.3), tex=gravado(512,512,(g,w)=>{ g.fillStyle='#1a1b1d'; g.fillRect(0,0,w,w); g.strokeStyle=g.fillStyle='#8d9095'; g.lineWidth=5; for(const [x,y,r] of [[256,150,26],[212,166,22],[300,166,22],[232,208,27],[280,208,27],[190,216,18],[322,216,18],[256,256,26],[212,262,20],[300,262,20]]){ g.beginPath(); g.arc(x,y,r,0,7); g.stroke(); } for(const e of [-1,1]){ g.beginPath(); g.ellipse(256+e*34,98,30,15,e*-.6,0,7); g.stroke(); } g.font='500 46px monospace'; g.textAlign='center'; g.fillText('RP2-B2  21/19',256,372,430); g.fillText('P64M15.00  TTT',256,430,430); g.beginPath(); g.arc(52,460,13,0,7); g.fill(); });
  add(cx(10.6,26,7,7,.05,.85),[PRETO,PRETO,PRETO,PRETO,mat(0xffffff,.05,.5,{map:tex}),PRETO],'Pico — processador RP2040'); const pt=[]; for(let i=0;i<14;i++){ const d=-2.6+i*.4; pt.push(cx(10.6+d,22.45,.2,.34,.02,.1),cx(10.6+d,29.55,.2,.34,.02,.1),cx(7.05,26+d,.34,.2,.02,.1),cx(14.15,26+d,.34,.2,.02,.1)); } add(mergeGeometries(pt),PRATA,'Pico — processador RP2040');
  // outros chips: memória, regulador, diodo, transistor
  add(mergeGeometries([cx(6.5,18.9,2.3,3,.05,.75),cx(13.4,10.8,3,3,.05,.85),cx(16.6,6.5,1.5,2.7,.05,.9),cx(17.4,17.6,1.3,1.6,.05,.8)]),PRETO,'Pico — memória, regulador e diodo'); const pn=[]; for(let i=0;i<4;i++) pn.push(cx(5.2,17.75+i*.77,.5,.35,.02,.14),cx(7.8,17.75+i*.77,.5,.35,.02,.14)); for(let i=0;i<5;i++) pn.push(cx(11.8,9.7+i*.55,.4,.26,.02,.14),cx(15,9.7+i*.55,.4,.26,.02,.14)); pn.push(cx(16.6,5,1.1,.5,.02,.3),cx(16.6,8,1.1,.5,.02,.3),cx(16.95,18.65,.35,.5,.02,.14),cx(17.85,18.65,.35,.5,.02,.14),cx(17.4,16.6,.35,.5,.02,.14)); add(mergeGeometries(pn),PRATA,'Pico — memória, regulador e diodo');
  const ind=new RoundedBoxGeometry(2.5,2.9,1.2,3,.25); ind.translate(16.8-L/2,C/2-10.9,.65); add(ind,mat(0x4a4d52,.3,.65),'Pico — indutor');
  // capacitores (marrom) e resistores (preto) com as pontas estanhadas
  const co=[],re=[],po=[], smd=(l,a,b,w,h,al,v)=>{ l.push(cx(a,b,v?w:w*.62,v?h*.62:h,.03,al)); for(const e of [-1,1]) po.push(cx(a+(v?0:e*w*.4),b+(v?e*h*.4:0),v?w:w*.22,v?h*.22:h,.02,al+.02)); };
  smd(co,13.6,8.4,2.1,1.35,1); smd(co,13.6,13.5,2.1,1.35,1); for(let i=0;i<8;i++) smd(i%3?co:re,9.3+i*.82,20.6,.5,1,.45,true); for(const [a,b,v] of [[5.4,16.2,1],[4.9,22.5,1],[5.2,24,1],[15.3,16.3,1],[17,14.6,0],[18,21.4,0],[16.6,23.6,0],[16.6,24.9,0],[16.2,27.2,0],[9,31.2,0],[10.4,31.2,0],[11.8,33.4,1],[10.8,34.6,1],[16.4,28.8,1],[6.6,22,0],[8.8,6.9,0],[11.9,6.9,0]]) smd((a*10|0)%2?co:re,a,b,v?.5:1,v?1:.5,.42,!!v);
  add(mergeGeometries(co),mat(0xa07a52,0,.6),'Pico — capacitores'); add(mergeGeometries(re),mat(0x1f2022,0,.5),'Pico — resistores'); add(mergeGeometries(po),PRATA,'Pico — capacitores e resistores');
  const cr=new RoundedBoxGeometry(3.2,2.5,.75,3,.2); cr.translate(8.1-L/2,C/2-34.4,.4); add(cr,mat(0xd9d2b8,.9,.32),'Pico — cristal de 12 MHz'); add(cx(4.8,4.75,.9,.85,.03,.55),mat(0xe9f7e4,0,.35,{emissive:0x1f6b2a,emissiveIntensity:.35}),'Pico — LED (GP25)'); add(mergeGeometries([cx(4.15,4.75,.35,.85,.02,.5),cx(5.45,4.75,.35,.85,.02,.5)]),PRATA,'Pico — LED (GP25)');
  // BOOTSEL
  const ar=new RoundedBoxGeometry(3.3,4.2,1.3,3,.25); ar.translate(7-L/2,C/2-12,.7); add(ar,mat(0xc4c8cc,.9,.35),'Pico — botão BOOTSEL'); add(mergeGeometries([cx(5.6,9.8,.7,.6,.02,.3),cx(8.4,9.8,.7,.6,.02,.3),cx(5.6,14.2,.7,.6,.02,.3),cx(8.4,14.2,.7,.6,.02,.3)]),PRATA,'Pico — botão BOOTSEL'); const bt=new THREE.CylinderGeometry(1,1.05,.7,32); bt.rotateX(Math.PI/2); bt.scale(1,1.45,1); bt.translate(7-L/2,C/2-12,1.6); add(bt,mat(0xf4f3ec,0,.4),'Pico — botão BOOTSEL');
  // conector micro-USB
  const us=new THREE.Shape(); us.moveTo(-3.75,2.6); us.lineTo(3.75,2.6); us.lineTo(3.75,1.1); us.lineTo(2.9,.1); us.lineTo(-2.9,.1); us.lineTo(-3.75,1.1); us.closePath(); const ui=new THREE.Path(); ui.moveTo(-3.45,2.3); ui.lineTo(-3.45,1.2); ui.lineTo(-2.75,.4); ui.lineTo(2.75,.4); ui.lineTo(3.45,1.2); ui.lineTo(3.45,2.3); ui.closePath(); us.holes.push(ui);
  const gu=new THREE.ExtrudeGeometry(us,{depth:5.4,bevelEnabled:false}); gu.rotateX(Math.PI/2); gu.translate(0,26.8,0); const ACO=mat(0xd3d7db,.95,.25,{side:THREE.DoubleSide}); add(gu,ACO,'Pico — conector micro-USB'); add(mergeGeometries([cx(10.5,3.9,6.8,.5,.4,1.9),cx(8.2,1.2,.9,1.9,2.58,.06),cx(12.8,1.2,.9,1.9,2.58,.06)]),mat(0x16171a,0,.6),'Pico — conector micro-USB'); add(mergeGeometries([cx(6.4,3.4,.8,1.3,.02,.5),cx(14.6,3.4,.8,1.3,.02,.5),cx(6.4,.9,.8,1.3,.02,.5),cx(14.6,.9,.8,1.3,.02,.5),...[-2,-1,0,1,2].map(i=>cx(10.5+i*.65,5,.3,.8,.02,.2))]),PRATA,'Pico — conector micro-USB');
  // solda nos pinos usados
  if(usados.length){ const b=usados.map(n=>{ const g=new THREE.SphereGeometry(.92,16,10,0,7,0,Math.PI/2); g.rotateX(Math.PI/2); g.scale(1,1,.8); const [x,y]=pinoXY(n); g.translate(x,y,.03); return g; }); add(mergeGeometries(b),mat(0xd8dbde,.95,.22),'Solda dos fios'); }
  // cabo USB: ponta de metal, corpo, alívio e o cabo dando a volta por fora do motor
  const cabo=new THREE.Group(); G.add(cabo); cabo.name='cabo'; const BOR=mat(0x111214,0,.62); add((()=>{ const g=new THREE.BoxGeometry(6.6,1.8,1.7); g.translate(0,27.4,1.4); return g; })(),ACO,'Plugue micro-USB',cabo); const co2=new RoundedBoxGeometry(10.4,17,7,5,1.6); co2.translate(0,36.6,1.4); add(co2,BOR,'Plugue micro-USB',cabo); const al=[]; for(let i=0;i<6;i++){ const g=new THREE.CylinderGeometry(2.9-i*.16,2.9-i*.16,.9,20); g.translate(0,45.7+i*1.35,1.4); al.push(g); const h=new THREE.CylinderGeometry(2.2,2.2,.5,16); h.translate(0,46.4+i*1.35,1.4); al.push(h); } add(mergeGeometries(al),BOR,'Cabo USB',cabo);
  add(new THREE.TubeGeometry(new THREE.CatmullRomCurve3([[0,53,1.4],[0,60,2.2],[0,69,7],[.5,76,18],[1.5,79,34],[4,81,52],[9,84,70]].map(p=>new THREE.Vector3(...p))),60,1.9,12),BOR,'Cabo USB',cabo);
  // do desenho da placa para o volante: direita = −v, cima = u (USB), frente = para trás do volante
  const c=Math.cos(GIRO), n=Math.sin(GIRO); G.matrixAutoUpdate=false; G.matrix.makeBasis(new THREE.Vector3(-n,c,0),new THREE.Vector3(c,n,0),new THREE.Vector3(0,0,-1)).setPosition(0,0,Z_PLACA); return G; }

const CORES={amarelo:0xf2c21a,laranja:0xf07a1c,branco:0xeeeeea,cinza:0x8c9096,roxo:0x7b3fb0,azul:0x1f62d0,vermelho:0xcf2419,verde:0x1f9a48,marrom:0x7a4a26,rosa:0xf08bb0,preto:0x141416,turquesa:0x18b8a6,lima:0x9bd32a,ciano:0x35b6ee,bege:0xd9c39a,'lilás':0xb79be8,ouro:0xb8860b};
export async function criaFios(stl,base,vol){
  const F=await fetch(base+`modelos/fios_${vol}.json`,{cache:'no-store'}).then(r=>{ if(!r.ok) throw new Error('falta fios_'+vol+'.json (rode pico/fios.py)'); return r.json(); }), G=new THREE.Group(), M={}, tub=[], sol=[], usados=[];
  const add=(g,m,nome)=>{ const x=new THREE.Mesh(g,m); x.userData={nome,fio:true}; G.add(x); return x; };
  for(const f of F){ const p=f.p.map(a=>new THREE.Vector3(...a)); add(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(p),p.length*2,.65,9),M[f.cor]??=mat(CORES[f.cor],0,.5),`Fio ${f.cor}: ${f.liga} → ${f.nome}`); const n=/pino (\d+)/.exec(f.nome); if(n) usados.push(+n[1]);
    for(const q of n?[p]:[p,[...p].reverse()]){ let d=0,k=1; while(k<q.length-1&&d<6.5) d+=q[k].distanceTo(q[k-1]),k++; if(k>3) tub.push(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(q.slice(1,k)),14,1.0,10)); const s=new THREE.SphereGeometry(.85,12,9); s.scale(1,1,1.3); s.translate(q[0].x,q[0].y,q[0].z+.2); sol.push(s); } }
  add(mergeGeometries(tub),mat(0x1b1c1f,0,.75),'Termorretrátil nos terminais'); add(mergeGeometries(sol),mat(0xd8dbde,.95,.25),'Solda nos terminais');
  const v='?v='+Date.now(), [fi,ba]=await Promise.all(['fita','base'].map(n=>stl.loadAsync(base+`modelos/fios_${vol}_${n}.stl`+v))); fi.computeVertexNormals(); ba.computeVertexNormals(); add(fi,mat(0x0e0f11,0,.5),'Abraçadeira fina'); add(ba,mat(0xe6e4dc,0,.7),'Base adesiva 10 × 10 para abraçadeira'); return {grupo:G, usados}; }
