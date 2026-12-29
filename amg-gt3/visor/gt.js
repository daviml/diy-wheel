// Aba "GT Edition": monta as peças de amg-gt3/gt-edition/modelos (gerar_gt.py) na mesma cena do visor.
export async function montaGT({THREE, stl, pai, CX, CY, mat, IMPRESSO, MATP, montaBorboletas, addPeca, novas, matEspac, matChapa, matBotao, poePico, matPico, matFios}){
  const D='../gt-edition/modelos/', v='?v='+Date.now(), J=await fetch(D+'gt.json',{cache:'no-store'}).then(r=>{ if(!r.ok) throw new Error('falta gt-edition/modelos/gt.json (rode gerar_gt.py)'); return r.json(); });
  const M={ chapa:matChapa, impresso:IMPRESSO, botao:matBotao,
    aco:MATP.aco, latao:MATP.latao, led:MATP.led, micro:MATP.micro, ...Object.fromEntries(Object.entries(MATP).filter(([k])=>k.startsWith('led_'))) };
  const GR={ 'Chapa':matChapa, 'Punhos':IMPRESSO, 'Botões':matBotao, 'Espaçadores M5 × 50':matEspac, 'Borboletas (mecanismo)':IMPRESSO, 'Pás GT':MATP.aluminio, 'Microswitch':MATP.micro, 'Ímãs':MATP.ima, 'Parafusos e porcas':MATP.aco, 'Raspberry Pi Pico e suporte':matPico, 'Fios dos botões':matFios };
  const geo={}; await Promise.all([...new Set([...J.pecas.map(p=>p.arq)])].map(async a=>{ geo[a]=await stl.loadAsync(D+a+v); geo[a].computeVertexNormals(); geo[a].computeBoundingBox(); }));
  // punhos: normais suaves (a malha é fina e a forma é lisa; só as quinas dos cortes ficam vivas)
  const { toCreasedNormals } = await import('three/addons/utils/BufferGeometryUtils.js');
  for(const a in geo) if(a.startsWith('punho_')||a.startsWith('autor_')) geo[a]=toCreasedNormals(geo[a], .6);
  const V=a=>new THREE.Vector3(...a), g0=new THREE.Group(); g0.position.set(CX,CY,0); pai.add(g0);
  const poe=(g,m,o)=>{ g.computeBoundingBox(); const x=new THREE.Mesh(g,m), bb=g.boundingBox, c=bb.getCenter(new THREE.Vector3()); if(o.esp) c.x*=-1; c.add(o.pos).add(new THREE.Vector3(CX,CY,0));
    if(o.esp) x.scale.x=-1; x.userData={i:o.arq, grp:o.grupo, label:o.nome, info:{name:'', center:c, size:bb.getSize(new THREE.Vector3())}, off:o.expl, mat:m, base:o.pos}; g0.add(x); addPeca(x); return x; };
  for(const p of J.pecas) poe(geo[p.arq], M[p.mat], {arq:p.arq, grupo:p.grupo, nome:p.nome, esp:p.esp, pos:V(p.pos), expl:V(p.expl)});
  // espaçadores: os mesmos da outra aba (malha já no referencial do volante)
  { const g=novas.espacadores, bb=g.boundingBox, x=new THREE.Mesh(g,matEspac); x.userData={i:'espacadores.stl',grp:'Espaçadores M5 × 50',label:'6 espaçadores sextavados M5 × 50, rosca passante: um lado no parafuso do motor, o outro recebe o parafuso do volante',info:{name:'',center:bb.getCenter(new THREE.Vector3()),size:bb.getSize(new THREE.Vector3())},off:V([0,0,-90]),mat:matEspac,base:V([0,0,0])}; pai.add(x); addPeca(x); }
  await poePico(pai,'gt',addPeca);
  // borboletas: posição e pá próprias da GT Edition, mecanismo do outro volante (borboleta_anterior.py)
  const DB=D+'borboleta/', BJ=await fetch(DB+'borboleta.json',{cache:'no-store'}).then(r=>r.json()), GB={};
  await Promise.all(BJ.pecas.map(async p=>{ const g=await stl.loadAsync(DB+p.arq+v); g.computeVertexNormals(); g.computeBoundingBox(); GB[p.arq]=g; }));
  montaBorboletas(pai, BJ, GB);
  return { mat:GR, BJ, braco:J.braco_pa, titulo:'AMG GT Edition — chapa de recortes',
    texto:`Chapa de alumínio de ${J.esp} mm, mesma largura (292 mm; 300,4 com os punhos). Mesmos botões de 16 mm e mesmo mecanismo de borboleta do outro volante, com o bloco 5 mm mais curto e a regulagem fechada (pá a 32 mm do punho). Pá com + na direita e − na esquerda. Clique numa peça para ver o nome.` };
}
