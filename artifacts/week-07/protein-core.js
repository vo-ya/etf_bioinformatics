/* Original teaching geometry. Confidence values are synthetic, never model output. */
(function(root){
'use strict';
const domain=i=>i<35?'A':i<45?'linker':'B';
function plddt(i){return domain(i)==='linker'?45:domain(i)==='A'?94:92;}
function pae(row,col,mode){
 if(row===col)return 0;
 if(domain(row)==='linker'||domain(col)==='linker')return 25;
 if(domain(row)===domain(col))return 2;
 return mode==='fixed'?3:18;
}
function rotate([x,y,z],yaw,pitch){
 const a=x*Math.cos(yaw)+z*Math.sin(yaw),b=-x*Math.sin(yaw)+z*Math.cos(yaw);
 return [a,y*Math.cos(pitch)-b*Math.sin(pitch),y*Math.sin(pitch)+b*Math.cos(pitch)];
}
const api={domain,plddt,pae,rotate};if(typeof module!=='undefined')module.exports=api;root.ProteinCore=api;
})(typeof window!=='undefined'?window:globalThis);
