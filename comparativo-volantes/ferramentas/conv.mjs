// Converte a montagem STEP do AMG GT3 em malha para o visor (amg.bin + amg.json), agrupando por subconjunto.
// Uso (dentro de ferramentas/, depois de `npm install`):
//   node conv.mjs "../../amg-gt3/originais/Turn GT GT3 Complete Assembly.step" ../../amg-gt3/malha/amg
import fs from 'fs';
import occt from 'occt-import-js';
const o = await occt();
const r = o.ReadStepFile(new Uint8Array(fs.readFileSync(process.argv[2])), { linearUnit: 'millimeter', linearDeflectionType: 'bounding_box_ratio', linearDeflection: 0.0015, angularDeflection: 0.4 });
const group = {};
r.root.children[0].children.forEach(c => { (function rec(n){ (n.meshes||[]).forEach(i => group[i] = c.name); (n.children||[]).forEach(rec); })(c); });
const parts = [], bufs = []; let off = 0;
r.meshes.forEach((m, i) => {
  const p = new Float32Array(m.attributes.position.array), n = new Float32Array(m.attributes.normal.array), ix = new Uint32Array(m.index.array);
  parts.push({ name: m.name, group: group[i] || '?', color: m.color || null, p: [off, p.length], n: [off + p.byteLength, n.length], i: [off + p.byteLength + n.byteLength, ix.length] });
  for (const a of [p, n, ix]) { bufs.push(Buffer.from(a.buffer)); off += a.byteLength; }
});
fs.writeFileSync(process.argv[3] + '.bin', Buffer.concat(bufs));
fs.writeFileSync(process.argv[3] + '.json', JSON.stringify(parts));
console.log(parts.length, 'malhas em', [...new Set(parts.map(p => p.group))].join(', '));
