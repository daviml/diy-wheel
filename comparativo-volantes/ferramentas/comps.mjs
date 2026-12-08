// Lista os corpos soltos de cada STL binário com contagem de vértices e caixa envolvente. Uso: node comps.mjs a.stl [b.stl ...]
import fs from 'fs';
for (const f of process.argv.slice(2)) {
 const b=fs.readFileSync(f); const n=b.readUInt32LE(80); const key=new Map(); const par=[]; const find=x=>{while(par[x]!==x)x=par[x]=par[par[x]];return x};
 const tv=[]; const pts=[];
 for(let i=0;i<n;i++){const ids=[];for(let v=0;v<3;v++){const p=[0,1,2].map(k=>b.readFloatLE(84+i*50+12+v*12+k*4));const k=p.map(x=>x.toFixed(3)).join();let id=key.get(k);if(id===undefined){id=pts.length;key.set(k,id);pts.push(p);par.push(id)}ids.push(id)}tv.push(ids);par[find(ids[1])]=find(ids[0]);par[find(ids[2])]=find(ids[0])}
 const bb={};for(let i=0;i<pts.length;i++){const r=find(i);const B=bb[r]??={mn:[1e9,1e9,1e9],mx:[-1e9,-1e9,-1e9],c:0};B.c++;pts[i].forEach((x,k)=>{B.mn[k]=Math.min(B.mn[k],x);B.mx[k]=Math.max(B.mx[k],x)})}
 console.log(f.split('/').pop()); Object.values(bb).sort((a,b)=>b.c-a.c).slice(0,6).forEach(B=>console.log('  ',B.c,B.mn.map(x=>x.toFixed(1)).join(','),'|',B.mx.map(x=>x.toFixed(1)).join(',')));
}
