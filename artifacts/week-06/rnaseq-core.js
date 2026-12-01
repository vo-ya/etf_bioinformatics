/* Adapted calculation patterns from bioinformatis-web lecture-05/05-normalization.html
 * and lecture-06/04-fdr-simulator.html, Apache-2.0. See README.md and the retained license.
 * Modified: strict inputs, missing normalization, explicit simulation and FDP semantics. */
(function(root,factory){const api=factory();if(typeof module==='object'&&module.exports)module.exports=api;else root.RNASeq=api;})(typeof globalThis!=='undefined'?globalThis:this,function(){
 'use strict';
 const median=a=>{const b=[...a].sort((x,y)=>x-y),n=b.length;return n?(n%2?b[(n-1)/2]:(b[n/2-1]+b[n/2])/2):null;};
 function normalize(rows){
  if(!rows.length||!rows[0].length)throw Error('Enter a nonempty count matrix.');
  const n=rows[0].length;
  if(rows.some(r=>r.length!==n||r.some(x=>!Number.isSafeInteger(x)||x<0)))throw Error('Counts must be nonnegative whole numbers.');
  const totals=Array.from({length:n},(_,j)=>rows.reduce((a,r)=>a+r[j],0));
  const positive=rows.filter(r=>r.every(x=>x>0));
  const gm=positive.map(r=>Math.exp(r.reduce((a,x)=>a+Math.log(x),0)/n));
  const factors=Array.from({length:n},(_,j)=>median(positive.map((r,i)=>r[j]/gm[i])));
  const relative=factors.map(f=>f===null?null:f/factors[0]);
  return {totals,usable:positive.length,factors:relative,
   cpm:rows.map(r=>r.map((x,j)=>totals[j]?x/totals[j]*1e6:null)),
   adjusted:rows.map(r=>r.map((x,j)=>relative[j]===null?null:x/relative[j]))};
 }
 function bh(p){
  if(p.some(x=>!Number.isFinite(x)||x<0||x>1))throw Error('P-values must be in [0,1].');
  const order=p.map((x,i)=>i).sort((i,j)=>p[i]-p[j]),out=Array(p.length);let previous=1;
  for(let rank=p.length;rank>0;rank--){const i=order[rank-1];previous=Math.min(previous,p[i]*p.length/rank);out[i]=previous;}
  return out;
 }
 function mulberry32(seed){let t=seed>>>0;return function(){t=(t+0x6D2B79F5)>>>0;let r=t;r=Math.imul(r^(r>>>15),r|1);r^=r+Math.imul(r^(r>>>7),r|61);return ((r^(r>>>14))>>>0)/4294967296;};}
 function simulate(m,fraction,seed){
  if(!Number.isInteger(m)||m<1||m>10000||!Number.isFinite(fraction)||fraction<0||fraction>1)throw Error('Invalid simulation settings.');
  const rng=mulberry32(seed),truth=[],p=[];
  for(let i=0;i<m;i++){const alt=rng()<fraction,u=rng();truth.push(alt);p.push(alt?Math.pow(u,5):u);}
  return {truth,p};
 }
 function metrics(rejected,truth){
  const total=truth.filter(Boolean).length;let R=0,FP=0,TP=0;
  rejected.forEach((yes,i)=>{if(yes){R++;if(truth[i])TP++;else FP++;}});
  return {R,FP,TP,fdp:R?FP/R:0,power:total?TP/total:null};
 }
 function compare(data,alpha){
  if(!Number.isFinite(alpha)||alpha<0||alpha>1)throw Error('Invalid alpha.');
  const q=bh(data.p);
  return {Unadjusted:metrics(data.p.map(p=>p<=alpha),data.truth),BH:metrics(q.map(p=>p<=alpha),data.truth),Bonferroni:metrics(data.p.map(p=>p<=alpha/data.p.length),data.truth)};
 }
 // Inclusive boundaries tolerate the same relative floating-point roundoff as Python.
 const atMost=(a,b)=>a<=b||Math.abs(a-b)<=1e-12*Math.max(Math.abs(a),Math.abs(b));
 function selected(rows,alpha,lfc){return rows.filter(r=>r.padj!==null&&r.log2FC!==null&&atMost(r.padj,alpha)&&atMost(lfc,Math.abs(r.log2FC)));}
 return {normalize,bh,mulberry32,simulate,metrics,compare,selected};
});
