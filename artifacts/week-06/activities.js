/* Focused Week 6 interfaces adapted from the upstream RNA-seq activities; see README.md. */
(()=>{'use strict';const $=id=>document.getElementById(id),core=window.RNASeq,kind=document.querySelector('[data-kind]').dataset.kind;
 const num=x=>x===null?'undefined':(Number(Number(x).toFixed(4)) || 0).toLocaleString('en',{maximumFractionDigits:4});
 function table(headers,rows){return '<table><thead><tr>'+headers.map(x=>'<th scope="col">'+x+'</th>').join('')+'</tr></thead><tbody>'+rows.map(row=>'<tr>'+row.map(x=>'<td>'+x+'</td>').join('')+'</tr>').join('')+'</tbody></table>';}
 if(kind==='normalization'){
  let counts=[[100,100],[100,100],[100,100],[100,100]];
  function update(){try{const r=core.normalize(counts);$('error').textContent='';$('summary').textContent=`Library totals: ${r.totals.map(num).join(' / ')}. Relative ratio factors: ${r.factors.map(num).join(' / ')} (${r.usable} usable genes).`;
   $('output').innerHTML=table(['Gene','CPM 1','CPM 2','Ratio-normalized 1','Ratio-normalized 2'],counts.map((row,i)=>[String.fromCharCode(65+i),...r.cpm[i].map(num),...r.adjusted[i].map(num)]));
  }catch(e){$('error').textContent=e.message;$('summary').textContent='Correct the input to calculate results.';$('output').textContent='';}}
  function render(){ $('matrix').replaceChildren();counts.forEach((row,i)=>{const tr=document.createElement('tr');const th=document.createElement('th');th.scope='row';th.textContent=String.fromCharCode(65+i);tr.append(th);
   row.forEach((value,j)=>{const td=document.createElement('td'),input=document.createElement('input');input.type='number';input.min=0;input.step=1;input.value=value;input.setAttribute('aria-label',`Gene ${String.fromCharCode(65+i)}, sample ${j+1}`);input.addEventListener('input',()=>{counts[i][j]=input.value.trim()===''?NaN:Number(input.value);update();});td.append(input);tr.append(td);});$('matrix').append(tr);});update();}
  $('reset').onclick=()=>{counts=[[100,100],[100,100],[100,100],[100,100]];render();};$('depth').onclick=()=>{counts=[[100,200],[100,200],[100,200],[100,200]];render();};$('composition').onclick=()=>{counts=[[100,100],[100,100],[100,100],[100,900]];render();};render();
 }
 if(kind==='fdr'){
  let seed=1;function settings(){return [Number($('tests').value),Number($('fraction').value),Number($('alpha').value)];}
  function update(){const [m,f,a]=settings(),d=core.simulate(m,f,seed),r=core.compare(d,a);$('summary').textContent=`Seed ${seed}: ${d.truth.filter(Boolean).length} true alternatives among ${m} tests.`;
   $('output').innerHTML=table(['Rule','Discoveries R','True positives','False positives','FDP this draw','Detected alternatives'],Object.entries(r).map(([name,x])=>[name,x.R,x.TP,x.FP,(x.fdp*100).toFixed(1)+'%',x.power===null?'not applicable':(x.power*100).toFixed(1)+'%']));$('repeats').textContent='';}
  ['tests','fraction','alpha'].forEach(id=>$(id).onchange=()=>{seed=1;update();});$('next').onclick=()=>{seed++;update();};$('reset').onclick=()=>{$('tests').value='1000';$('fraction').value='.1';if(!$('fraction').value)$('fraction').value='0.1';$('alpha').value='.05';seed=1;update();};
  $('repeat').onclick=()=>{const [m,f,a]=settings(),means={Unadjusted:0,BH:0,Bonferroni:0};for(let k=0;k<20;k++){const r=core.compare(core.simulate(m,f,seed+k),a);for(const method in means)means[method]+=r[method].fdp/20;}$('repeats').textContent=`Mean FDP across seeds ${seed}–${seed+19}: `+Object.entries(means).map(([k,v])=>`${k} ${(100*v).toFixed(1)}%`).join('; ')+'. This is a finite simulation estimate, not a per-draw guarantee.';};update();
 }
 if(kind==='volcano'){
  const rows=window.RNA_RESULTS,ns='http://www.w3.org/2000/svg',svg=$('plot');
  function el(tag,attrs,text){const e=document.createElementNS(ns,tag);for(const [k,v]of Object.entries(attrs))e.setAttribute(k,v);if(text!==undefined)e.textContent=text;svg.append(e);return e;}
  const xx=x=>80+(x+3)/6*740,yy=y=>315-y/4*280;
  function update(){const a=Number($('alpha').value),f=Number($('lfc').value),hits=core.selected(rows,a,f),ids=new Set(hits.map(r=>r.gene));$('lfc-value').textContent=f.toFixed(1);svg.replaceChildren();
   el('rect',{x:80,y:35,width:740,height:280,fill:'#fcfcfa',stroke:'#bac7cc'});
   for(const x of [-3,-2,-1,0,1,2,3])el('text',{x:xx(x),y:337,'text-anchor':'middle','font-size':16},x);
   for(const y of [0,1,2,3,4])el('text',{x:67,y:yy(y)+5,'text-anchor':'end','font-size':16},y);
   for(const x of [-f,f])el('line',{x1:xx(x),x2:xx(x),y1:35,y2:315,stroke:'#0d7377','stroke-dasharray':'6 5'});
   el('line',{x1:80,x2:820,y1:yy(-Math.log10(a)),y2:yy(-Math.log10(a)),stroke:'#0d7377','stroke-dasharray':'6 5'});
   el('text',{x:450,y:373,'text-anchor':'middle','font-size':18},'log₂ fold change: treated / control');
   el('text',{x:18,y:180,transform:'rotate(-90 18 180)','text-anchor':'middle','font-size':17},'−log₁₀(adjusted p)');
   rows.forEach(r=>{const x=xx(r.log2FC),y=yy(-Math.log10(Math.max(r.padj,1e-12)));const c=el('circle',{cx:x,cy:y,r:7,fill:ids.has(r.gene)?'#ad4936':'#7b8997',tabindex:0,role:'button','aria-label':`${r.gene}, log2FC ${num(r.log2FC)}, adjusted p ${num(r.padj)}`,class:'plot-point'});const info=()=>{$('detail').textContent=`${r.gene}: log₂FC=${num(r.log2FC)}, adjusted p=${num(r.padj)}; ${ids.has(r.gene)?'passes':'does not pass'} both filters.`;};c.onclick=info;c.onfocus=info;c.onkeydown=e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();info();}};
    if(r.gene>='G08')el('text',{x:x+10,y:y-9,'font-size':16,fill:'#14243b'},r.gene);
   });$('summary').textContent=`${hits.length} / ${rows.length} genes pass: ${hits.map(r=>r.gene).join(', ')||'none'}.`;$('detail').textContent='Select a point or use the numerical table below.';
   $('output').innerHTML=table(['Gene','log₂FC','Adjusted p','Passes both?'],rows.map(r=>[r.gene,num(r.log2FC),num(r.padj),ids.has(r.gene)?'Yes':'No']));
  }
  $('alpha').onchange=update;$('lfc').oninput=update;$('reset').onclick=()=>{$('alpha').value='.05';$('lfc').value=1;update();};update();
 }
 document.querySelectorAll('[disabled]').forEach(e=>e.disabled=false);
})();
