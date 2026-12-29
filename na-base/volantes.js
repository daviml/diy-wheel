// Monta cada volante AMG a partir dos arquivos do projeto dele, sem os espaçadores e os parafusos deles (o index.html desenha).
// Devolve um grupo com o centro no eixo do motor e a face de TRÁS da chapa em z = 0 (o piloto fica em +z).
import * as THREE from 'three';
import { toCreasedNormals } from 'three/addons/utils/BufferGeometryUtils.js';
const CX=-151.10, CY=-16.76, ZT=2.104, V='?v='+Date.now();
const mat=c=>new THREE.MeshStandardMaterial(c);
const M={ alu:mat({color:0x8d939b,metalness:.55,roughness:.45}), impresso:mat({color:0x141416,roughness:.72}), botao:mat({color:0x26272b,roughness:.4}), micro:mat({color:0x1d1e22,roughness:.45}), ima:mat({color:0xdadbdd,metalness:1,roughness:.18}),
  aco:mat({color:0x8a8d92,metalness:.9,roughness:.35}), inox:mat({color:0xd5d8da,metalness:.95,roughness:.28}), embolo:mat({color:0xb3261e,roughness:.5}), latao:mat({color:0xc79a3a,metalness:.9,roughness:.35}), led:mat({color:0xffffff,emissive:0xeaf4ff,emissiveIntensity:1.1,roughness:.4}) };
for(const [k,c] of Object.entries({vermelho:0xff2a1e,amarelo:0xffc400,verde:0x19e05a,azul:0x2a7bff,branco:0xffffff,laranja:0xff6a00})) M['led_'+k]=new THREE.MeshBasicMaterial({color:c, toneMapped:false});
const DE={chapa:'alu',aluminio:'alu'}, material=k=>M[DE[k]||k]||M.aco;
const circ=F=>{ const f=F.find(f=>f.tipo==='motor'); return Math.round(2*Math.hypot(f.x,f.y)); };
const json=u=>fetch(u,{cache:'no-store'}).then(r=>{ if(!r.ok) throw new Error('não achei '+u); return r.json(); });
function peca(g,m,nome,tipo,pai){ if(!g.attributes.normal) g.computeVertexNormals(); const x=new THREE.Mesh(g,m); x.userData={nome,tipo,mat:m}; pai.add(x); return x; }

async function borboletas(stl,dir,pai){
  const J=await json(dir+'borboleta.json'), G={}; await Promise.all(J.pecas.map(async p=>{ if(!p.mat.startsWith('fio')) G[p.arq]=await stl.loadAsync(dir+p.arq+V); }));
  const phi=THREE.MathUtils.degToRad(J.tabela[0][1]), mi=J.micro, eixo=new THREE.Vector3(...mi.eixo_p), dir3=new THREE.Vector3(...(mi.emb_dir||[0,0,1]));
  for(const lado of ['dir','esq']){ const lg=new THREE.Group(); lg.matrixAutoUpdate=false; lg.matrix.set(...J.T[lado]); pai.add(lg);
    for(const p of J.pecas){ if(!G[p.arq]||(p.lado!=='ambos'&&p.lado!==lado)) continue;
      const m=peca(G[p.arq],material(p.mat),p.nome.split(' (')[0].split(' — ')[0]+(p.lado==='ambos'?(lado==='dir'?' (direita)':' (esquerda)'):''),'borboleta',lg);
      if(p.move==='micro_alavanca'){ m.position.copy(eixo).negate(); const q=new THREE.Group(); q.position.copy(eixo); q.quaternion.setFromAxisAngle(new THREE.Vector3(...mi.eixo_d),phi); lg.add(q); q.add(m); }
      if(p.move==='micro_embolo') m.position.copy(dir3).multiplyScalar((mi.n_eixo??mi.eixo_p[2])+mi.dy_embolo*Math.tan(phi)+mi.desl/Math.cos(phi)); } } }

export async function amgGT3(stl){
  const D='../amg-gt3/', r=new THREE.Group(), g=new THREE.Group(); g.position.set(-CX,-CY,-ZT); r.add(g);
  const [meta,bin,CH]=await Promise.all([json(D+'malha/amg.json'),fetch(D+'malha/amg.bin').then(x=>x.arrayBuffer()),json(D+'modelos/chapa.json')]);
  peca(await stl.loadAsync(D+'modelos/chapa.stl'+V),M.alu,'Chapa de 4 mm','chapa',g);
  await Promise.all(['dir_tras','dir_frente','esq_tras','esq_frente'].map(async n=>peca(await stl.loadAsync(D+`modelos/punhos/punho_${n}.stl`+V),M.impresso,'Punho','punho',g)));
  for(let i=2;i<=19;i++){ const p=meta[i], q=new THREE.BufferGeometry();      // parafusos e porcas dos punhos
    q.setAttribute('position',new THREE.BufferAttribute(new Float32Array(bin,p.p[0],p.p[1]),3)); q.setAttribute('normal',new THREE.BufferAttribute(new Float32Array(bin,p.n[0],p.n[1]),3)); q.setIndex(new THREE.BufferAttribute(new Uint32Array(bin,p.i[0],p.i[1]),1));
    peca(q,M.aco,'Parafuso do punho','punho',g).position.z = i<=7 ? CH.dz_frente : CH.dz_tras; }
  for(const b of await json(D+'modelos/botao/botao.json')){ const q=await stl.loadAsync(D+'modelos/botao/'+b.arq+V); for(const f of CH.furos) if(f.tipo==='botao') peca(q,material(b.mat==='led'?'led_'+f.led:b.mat),b.nome.split(' (')[0].split(' — ')[0],'botao',g).position.set(f.x+CX,f.y+CY,CH.z_frente); }
  await borboletas(stl,D+'modelos/borboleta/',g);
  return {grupo:r, chapa:CH.esp, circulo:circ(CH.furos), furos:CH.furos}; }

export async function amgGT(stl){
  const D='../amg-gt3/gt-edition/modelos/', r=new THREE.Group(), g=new THREE.Group(), J=await json(D+'gt.json'), G={}; g.position.z=-ZT; r.add(g);
  const usa=J.pecas.filter(p=>p.arq!=='parafusos_cubo.stl');
  await Promise.all([...new Set(usa.map(p=>p.arq))].map(async a=>{ G[a]=await stl.loadAsync(D+a+V); if(/^(punho|autor)_/.test(a)) G[a]=toCreasedNormals(G[a],.6); }));
  for(const p of usa){ const t=p.grupo==='Punhos'||/punho/.test(p.arq)?'punho':p.grupo==='Botões'?'botao':p.grupo==='Chapa'?'chapa':'outro', m=peca(G[p.arq],material(p.mat),p.nome.split(' (')[0].split(' — ')[0],t,g); m.position.set(...p.pos); if(p.esp) m.scale.x=-1; }
  const b=new THREE.Group(); b.position.set(-CX,-CY,0); g.add(b); await borboletas(stl,D+'borboleta/',b);
  return {grupo:r, chapa:J.esp, circulo:circ(J.furos), furos:J.furos}; }
