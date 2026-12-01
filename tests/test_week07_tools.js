'use strict';
const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');
const core=require('../artifacts/week-07/protein-core.js');
// Rotation must preserve distances: changing the viewpoint is not deforming a protein.
const distance=(a,b)=>Math.hypot(...a.map((v,i)=>v-b[i]));
const a=[3,-4,2],b=[-1,2,7];
for(const yaw of [0,.2,2])for(const pitch of [-1,0,.6])assert.ok(Math.abs(distance(a,b)-distance(core.rotate(a,yaw,pitch),core.rotate(b,yaw,pitch)))<1e-10);
// Check interpretation-changing examples: within-domain vs across-domain, fixed vs uncertain.
assert.equal(core.pae(9,59,'uncertain'),18);assert.equal(core.pae(9,59,'fixed'),3);
for(const mode of ['fixed','uncertain']){assert.equal(core.pae(9,19,mode),2);assert.equal(core.pae(9,9,mode),0);assert.equal(core.pae(9,39,mode),25);}
assert.equal(core.plddt(9),94);assert.equal(core.plddt(39),45);assert.equal(core.plddt(59),92);
const models=JSON.parse(fs.readFileSync('artifacts/week-07/data/structures.json','utf8'));
const sandbox={window:{}};vm.runInNewContext(fs.readFileSync('artifacts/week-07/structures-data.js','utf8'),sandbox);
assert.equal(JSON.stringify(models),JSON.stringify(sandbox.window.PROTEIN_STRUCTURES));
for(const [id,m] of Object.entries(models)){
 assert.equal(m.atoms.length,{'1A3N':572,'1LYZ':129,'1IGT':1316}[id]);
 assert.equal(new Set(m.atoms.map(a=>a.chain+':'+a.number)).size,m.atoms.length);
 for(const [i,j] of m.bonds){assert.equal(m.atoms[i].chain,m.atoms[j].chain);assert.ok(distance(m.atoms[i].xyz,m.atoms[j].xyz)<4.5);}
 for(const a of [...m.atoms,...m.heme])assert.ok(a.xyz.every(Number.isFinite));
}
assert.equal(models['1A3N'].heme.filter(a=>a.iron).length,4);
assert.deepEqual(models['1LYZ'].atoms.filter(a=>a.site).map(a=>a.residue+a.number),['GLU35','ASP52']);
console.log('Week 7 geometry, confidence examples, and coordinate data checks passed.');
