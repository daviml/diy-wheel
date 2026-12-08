// Vista ortográfica de STL binário em PNG (cor = peça, brilho = altura). Uso: node raster.mjs saida.png xy|xz|yz a.stl [b.stl ...]
import fs from 'fs'; import zlib from 'zlib';
const [out, axes, ...files] = process.argv.slice(2);
const A={x:0,y:1,z:2}; const a0=A[axes[0]], a1=A[axes[1]], ad=3-a0-a1;
const tris=[]; const mn=[1e9,1e9,1e9], mx=[-1e9,-1e9,-1e9];
files.forEach((f,fi)=>{const b=fs.readFileSync(f); const n=b.readUInt32LE(80);
 for(let i=0;i<n;i++){const t=[];for(let v=0;v<3;v++){const p=[0,1,2].map(k=>b.readFloatLE(84+i*50+12+v*12+k*4));p.forEach((x,k)=>{mn[k]=Math.min(mn[k],x);mx[k]=Math.max(mx[k],x)});t.push(p)}tris.push([t,fi])}});
const S=3; const W=Math.ceil((mx[a0]-mn[a0])*S)+1, H=Math.ceil((mx[a1]-mn[a1])*S)+1;
const zb=new Float32Array(W*H).fill(-1e9); const id=new Int8Array(W*H).fill(-1);
for(const [t,fi] of tris){const P=t.map(p=>[(p[a0]-mn[a0])*S,(mx[a1]-p[a1])*S,p[ad]]);
 const x0=Math.max(0,Math.floor(Math.min(...P.map(p=>p[0])))),x1=Math.min(W-1,Math.ceil(Math.max(...P.map(p=>p[0]))));
 const y0=Math.max(0,Math.floor(Math.min(...P.map(p=>p[1])))),y1=Math.min(H-1,Math.ceil(Math.max(...P.map(p=>p[1]))));
 const [a,b,c]=P; const d=(b[0]-a[0])*(c[1]-a[1])-(c[0]-a[0])*(b[1]-a[1]); if(Math.abs(d)<1e-9)continue;
 for(let y=y0;y<=y1;y++)for(let x=x0;x<=x1;x++){const w1=((x-a[0])*(c[1]-a[1])-(c[0]-a[0])*(y-a[1]))/d, w2=((b[0]-a[0])*(y-a[1])-(x-a[0])*(b[1]-a[1]))/d, w0=1-w1-w2;
  if(w0<-0.01||w1<-0.01||w2<-0.01)continue; const z=w0*a[2]+w1*b[2]+w2*c[2]; const k=y*W+x; if(z>zb[k]){zb[k]=z;id[k]=fi}}}
const cols=[[230,60,60],[60,160,230],[80,200,90],[230,180,40],[180,90,220],[240,130,40],[60,210,200],[200,200,200]];
const raw=Buffer.alloc((W*3+1)*H);
for(let y=0;y<H;y++){raw[y*(W*3+1)]=0;for(let x=0;x<W;x++){const k=y*W+x;let c=[255,255,255];if(id[k]>=0){const s=0.45+0.55*(zb[k]-mn[ad])/(mx[ad]-mn[ad]+1e-6);c=cols[id[k]%8].map(v=>v*s)}
 // grid every 10mm
 const gx=mn[a0]+x/S, gy=mx[a1]-y/S; if(id[k]<0&&(Math.abs(gx%50)<0.4||Math.abs(gy%50)<0.4))c=[200,200,255];
 if(id[k]<0&&(Math.abs(gx)<0.5||Math.abs(gy)<0.5))c=[0,0,0];
 raw.set(c.map(Math.round),y*(W*3+1)+1+x*3)}}
const crc=(buf)=>{let c,crc=0xffffffff;for(const by of buf){c=(crc^by)&0xff;for(let k=0;k<8;k++)c=c&1?0xedb88320^(c>>>1):c>>>1;crc=(crc>>>8)^c}return (crc^0xffffffff)>>>0};
const chunk=(t,d)=>{const l=Buffer.alloc(4);l.writeUInt32BE(d.length);const td=Buffer.concat([Buffer.from(t),d]);const c=Buffer.alloc(4);c.writeUInt32BE(crc(td));return Buffer.concat([l,td,c])};
const ih=Buffer.alloc(13);ih.writeUInt32BE(W,0);ih.writeUInt32BE(H,4);ih[8]=8;ih[9]=2;
fs.writeFileSync(out,Buffer.concat([Buffer.from([137,80,78,71,13,10,26,10]),chunk('IHDR',ih),chunk('IDAT',zlib.deflateSync(raw)),chunk('IEND',Buffer.alloc(0))]));
console.log(out,W,H,'x',mn[a0].toFixed(1),mx[a0].toFixed(1),'y',mn[a1].toFixed(1),mx[a1].toFixed(1));
