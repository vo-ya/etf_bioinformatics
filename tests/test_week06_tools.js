'use strict';
const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');
const core=require('../artifacts/week-06/rnaseq-core.js');
const close=(a,b)=>assert.ok(Math.abs(a-b)<1e-9,`${a} != ${b}`);
const composition=core.normalize([[100,100],[100,100],[100,100],[100,900]]);
assert.deepEqual(composition.totals,[400,1200]);
assert.deepEqual(composition.factors,[1,1]);close(composition.cpm[0][1],100/1200*1e6);
assert.deepEqual(core.normalize([[100,200],[40,80]]).factors,[1,2]);
assert.deepEqual(core.normalize([[0,3],[2,0]]).factors,[null,null]);
assert.equal(core.normalize([[0,3]]).cpm[0][0],null);
for(const rows of [[],[[]],[[-1,2]],[[1.2,3]],[[NaN,1]],[[1,2],[3]]])assert.throws(()=>core.normalize(rows));
core.bh([.001,.008,.04,.05,.2,.5]).forEach((x,i)=>close(x,[.006,.024,.075,.075,.24,.5][i]));
assert.deepEqual(core.bh([.01,.01,1]),[.015,.015,1]);assert.deepEqual(core.bh([]),[]);
assert.throws(()=>core.bh([NaN]));assert.throws(()=>core.bh([1.1]));
const d=core.simulate(1000,.1,1);assert.deepEqual(d,core.simulate(1000,.1,1));
assert.notDeepEqual(d.p,core.simulate(1000,.1,2).p);
assert.ok(d.p.every(p=>p>=0&&p<=1));assert.ok(d.truth.some(Boolean));
const c=core.compare(d,.05);
assert.ok(c.BH.R<=c.Unadjusted.R);assert.ok(c.Bonferroni.R<=c.BH.R);
// Independently obtain the BH rejection count by its step-up rule.
const sorted=[...d.p].sort((a,b)=>a-b);let cutoff=0;
sorted.forEach((p,i)=>{if(p<=(i+1)/sorted.length*.05)cutoff=i+1;});assert.equal(c.BH.R,cutoff);
for(const r of Object.values(c)){assert.equal(r.R,r.FP+r.TP);close(r.fdp,r.R?r.FP/r.R:0);}
for(const r of Object.values(core.compare(core.simulate(200,0,1),.05))){assert.equal(r.TP,0);assert.equal(r.power,null);assert.equal(r.fdp,r.R?1:0);}
assert.equal(core.metrics([false],[false]).fdp,0);
const ctx={window:{}};vm.runInNewContext(fs.readFileSync(require.resolve('../artifacts/week-06/results-data.js'),'utf8'),ctx);
const rows=JSON.parse(JSON.stringify(ctx.window.RNA_RESULTS));
assert.equal(rows.length,12);core.bh(rows.map(r=>r.pvalue)).forEach((x,i)=>close(x,rows[i].padj));
assert.deepEqual(core.selected(rows,.05,1).map(r=>r.gene),['G08','G09']);
assert.deepEqual(core.selected(rows,.05,0).map(r=>r.gene),['G08','G09','G11']);
assert.equal(core.selected([{log2FC:1,padj:.05}],.05,1).length,1);
assert.deepEqual(core.selected(rows,.25,2).map(r=>r.gene),['G08','G09','G10']);
assert.deepEqual(core.selected(rows,.0012,2).map(r=>r.gene),['G08','G09']);
assert.equal(core.selected([{log2FC:1,padj:1e-16}],0,1).length,0);
assert.equal(core.selected([{log2FC:.999,padj:.05}],.05,1).length,0);
console.log('Week 6 normalization, BH, simulation, and shared-result checks passed.');
