'use strict';
const $=id=>document.getElementById(id),C=window.ProteinCore;
if($('structure')){
 const data=window.PROTEIN_STRUCTURES,canvas=$('structure'),ctx=canvas.getContext('2d');
 const colors={A:'#0d7377',B:'#b84c36',C:'#325eaa',D:'#8953a0'};
 let model,yaw=0,pitch=0,selected=0,projected=[],drag=null;
 function visible(a){return $('chain').value==='all'||a.chain===$('chain').value;}
 function draw(){
  const w=canvas.width,h=canvas.height;ctx.clearRect(0,0,w,h);
  const rotated=model.atoms.map(a=>C.rotate(a.xyz,yaw,pitch));
  const extent=Math.max(...model.atoms.map(a=>Math.hypot(...a.xyz)))*2;
  const scale=Math.min(w,h)*.85/extent*Number($('zoom').value);
  const project=xyz=>{const [x,y,z]=C.rotate(xyz,yaw,pitch);return [w/2+x*scale,h/2-y*scale,z];};
  projected=rotated.map(([x,y,z])=>[w/2+x*scale,h/2-y*scale,z]);
  const segments=model.bonds.filter(([a,b])=>visible(model.atoms[a])&&visible(model.atoms[b])).map(([a,b])=>({a,b,z:(projected[a][2]+projected[b][2])/2})).sort((a,b)=>a.z-b.z);
  ctx.lineCap='round';ctx.lineJoin='round';
  for(const {a,b} of segments){ctx.beginPath();ctx.moveTo(...projected[a].slice(0,2));ctx.lineTo(...projected[b].slice(0,2));ctx.strokeStyle=colors[model.atoms[a].chain];ctx.lineWidth=3;ctx.stroke();}
  if($('features').checked){
   for(const a of model.heme.filter(visible).sort((a,b)=>project(a.xyz)[2]-project(b.xyz)[2])){const p=project(a.xyz);ctx.fillStyle=a.iron?'#a56400':'#d5a53a';ctx.beginPath();ctx.arc(p[0],p[1],a.iron?7:2.7,0,Math.PI*2);ctx.fill();}
   model.atoms.forEach((a,i)=>{if(a.site&&visible(a)){ctx.fillStyle='#d89c42';ctx.beginPath();ctx.arc(...projected[i].slice(0,2),8,0,Math.PI*2);ctx.fill();ctx.fillStyle='#14243b';ctx.font='bold 17px sans-serif';ctx.fillText(a.residue+a.number,projected[i][0]+10,projected[i][1]);}});
  }
  const a=model.atoms[selected];if(a&&visible(a)){ctx.strokeStyle='#14243b';ctx.lineWidth=2;ctx.beginPath();ctx.arc(...projected[selected].slice(0,2),7,0,Math.PI*2);ctx.stroke();}
  $('zoom-value').textContent=Number($('zoom').value).toFixed(1)+'×';
 }
 function residue(){
  selected=Number($('residue').value);
  const a=model.atoms[selected];$('residue-detail').textContent=`Chain ${a.chain} (${model.chains[a.chain]}), ${a.residue} ${a.number}. C-alpha position; residue numbers follow the PDB author numbering.`;draw();
 }
 function updateResidues(){
  $('residue').replaceChildren(...model.atoms.map((a,i)=>({a,i})).filter(({a})=>visible(a)).map(({a,i})=>new Option(`${a.chain}: ${a.residue} ${a.number}`,i)));
  residue();
 }
 function reset(){yaw=0;pitch=0;$('zoom').value='1';$('features').checked=true;draw();}
 function load(){
  model=data[$('protein').value];$('chain').replaceChildren(new Option('All chains','all'),...Object.entries(model.chains).map(([id,type])=>new Option(`${id} — ${type}`,id)));
  $('model-summary').textContent=`${model.name} · ${model.id} · ${model.atoms.length} resolved C-alpha positions · experimental X-ray structure.`;
  $('question').textContent=model.question;$('answer').textContent=model.answer;$('model-note').textContent=model.note;$('source').href=model.source;$('source').textContent='Open '+model.id+' in RCSB PDB';$('worked').open=false;
  $('legend').replaceChildren(...Object.entries(model.chains).map(([id,type])=>{const e=document.createElement('span');e.style.setProperty('--chain',colors[id]);e.textContent=`${id}: ${type}`;return e;}));
  updateResidues();reset();
 }
 $('protein').addEventListener('change',load);$('chain').addEventListener('change',updateResidues);$('residue').addEventListener('change',residue);$('zoom').addEventListener('input',draw);$('features').addEventListener('change',draw);$('reset').addEventListener('click',()=>{$('protein').value='1A3N';load();});
 for(const [id,dy,dp] of [['left',-.2,0],['right',.2,0],['up',0,.2],['down',0,-.2]])$(id).addEventListener('click',()=>{yaw+=dy;pitch+=dp;draw();});
 canvas.addEventListener('pointerdown',e=>{drag={x:e.clientX,y:e.clientY,moved:false};canvas.setPointerCapture(e.pointerId);});
 canvas.addEventListener('pointermove',e=>{if(!drag)return;const dx=e.clientX-drag.x,dy=e.clientY-drag.y;if(Math.abs(dx)+Math.abs(dy)>1)drag.moved=true;yaw+=dx*.01;pitch+=dy*.01;drag.x=e.clientX;drag.y=e.clientY;draw();});
 canvas.addEventListener('pointerup',e=>{if(drag&&!drag.moved){const r=canvas.getBoundingClientRect(),x=(e.clientX-r.left)*canvas.width/r.width,y=(e.clientY-r.top)*canvas.height/r.height;let best=20;
 projected.forEach((p,i)=>{const d=Math.hypot(p[0]-x,p[1]-y);if(visible(model.atoms[i])&&d<best){best=d;selected=i;}});$('residue').value=selected;residue();}drag=null;});
 canvas.addEventListener('pointercancel',()=>{drag=null;});
 canvas.addEventListener('keydown',e=>{const action={ArrowLeft:'left',ArrowRight:'right',ArrowUp:'up',ArrowDown:'down'}[e.key];if(action){e.preventDefault();$(action).click();}});
 load();
}
if($('pae')){
 const canvas=$('pae'),ctx=canvas.getContext('2d');
 function draw(){
  const mode=$('scenario').value,row=Number($('align').value)-1,col=Number($('evaluate').value)-1;
  const start=55,size=480,cell=size/80;ctx.clearRect(0,0,560,560);
  for(let y=0;y<80;y++)for(let x=0;x<80;x++){const v=C.pae(y,x,mode)/30;ctx.fillStyle=`rgb(${Math.round(10+235*v)},${Math.round(85+165*v)},${Math.round(45+200*v)})`;ctx.fillRect(start+x*cell,start+y*cell,cell+.2,cell+.2);}
  ctx.strokeStyle='#b84c36';ctx.lineWidth=3;ctx.strokeRect(start+col*cell-2,start+row*cell-2,cell+4,cell+4);
  ctx.fillStyle='#14243b';ctx.font='16px sans-serif';ctx.textAlign='center';ctx.fillText('Evaluated residue → (1–80)',295,24);ctx.save();ctx.translate(18,300);ctx.rotate(-Math.PI/2);ctx.fillText('Aligned-on residue (1–80)',0,0);ctx.restore();
  for(const [t,p]of [['1',start],['35',start+35*cell],['45',start+45*cell],['80',start+size]]){ctx.textAlign='center';ctx.fillText(t,p,552);ctx.textAlign='right';ctx.fillText(t,48,p+5);}ctx.textAlign='center';
  $('readout').textContent=`Align on residue ${row+1} (${C.domain(row)}); evaluate residue ${col+1} (${C.domain(col)}): predicted aligned error ${C.pae(row,col,mode)} Å. Lower means more confidence in relative placement.`;
  $('scenario-answer').textContent=mode==='fixed'?'Both domains have high local confidence; low between-domain PAE also supports their relative placement. This still does not establish a biological function.':'Both domains have high local confidence, but high between-domain PAE leaves their relative placement uncertain. The confident pieces need not form a confidently positioned whole.';
  $('angle-value').textContent=$('angle').value+'°';$('moving-domain').setAttribute('transform',`rotate(${$('angle').value} 250 130)`);
  $('align-value').textContent=row+1;$('evaluate-value').textContent=col+1;
 }
 for(const id of ['scenario','align','evaluate','angle'])$(id).addEventListener(id==='scenario'?'change':'input',draw);
 $('pae-reset').addEventListener('click',()=>{$('scenario').value='uncertain';$('align').value=10;$('evaluate').value=60;$('angle').value=0;draw();});
 canvas.addEventListener('click',e=>{const r=canvas.getBoundingClientRect(),x=(e.clientX-r.left)*560/r.width,y=(e.clientY-r.top)*560/r.height;if(x>=55&&x<535&&y>=55&&y<535){$('evaluate').value=1+Math.floor((x-55)/6);$('align').value=1+Math.floor((y-55)/6);draw();}});
 for(let i=0;i<80;i++){const e=document.createElement('span');e.style.background=C.plddt(i)>90?'#0053d6':'#ff7d45';e.title=`Residue ${i+1}: pLDDT ${C.plddt(i)}`;$('local-confidence').append(e);}
 draw();
}
