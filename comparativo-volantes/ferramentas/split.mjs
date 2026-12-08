// Separa um STL binário em corpos soltos (saida0.stl, saida1.stl...), do maior para o menor. Uso: node split.mjs peca.stl saida_
import fs from 'fs';
const [f,outPrefix]=process.argv.slice(2);
const b=fs.readFileSync(f); const n=b.readUInt32LE(80); const key=new Map(); const par=[]; const find=x=>{while(par[x]!==x)x=par[x]=par[par[x]];return x};
const tv=[];let np=0;
for(let i=0;i<n;i++){const ids=[];for(let v=0;v<3;v++){const k=[0,1,2].map(k=>b.readFloatLE(84+i*50+12+v*12+k*4).toFixed(3)).join();let id=key.get(k);if(id===undefined){id=np++;key.set(k,id);par.push(id)}ids.push(id)}tv.push(ids);par[find(ids[1])]=find(ids[0]);par[find(ids[2])]=find(ids[0])}
const groups=new Map(); tv.forEach((ids,i)=>{const r=find(ids[0]);if(!groups.has(r))groups.set(r,[]);groups.get(r).push(i)});
[...groups.values()].sort((a,b)=>b.length-a.length).forEach((tris,gi)=>{const o=Buffer.alloc(84+tris.length*50);o.writeUInt32LE(tris.length,80);tris.forEach((t,j)=>b.copy(o,84+j*50,84+t*50,84+t*50+50));fs.writeFileSync(`${outPrefix}${gi}.stl`,o)});
