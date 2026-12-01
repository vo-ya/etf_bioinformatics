"""Original SVG figures; structure views use reduced real PDB coordinates."""
from pathlib import Path
import json,math
from html import escape
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1]
data=json.loads((ROOT/'artifacts/week-07/data/structures.json').read_text())
colors={'A':'#0d7377','B':'#b84c36','C':'#325eaa','D':'#8953a0'}
def svg(name,body,desc):
 text=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1100 430" role="img" aria-labelledby="title desc"><title id="title">{escape(name.replace("-"," "))}</title><desc id="desc">{escape(desc)}</desc><rect width="1100" height="430" fill="#fcfcfa"/><g font-family="sans-serif" fill="#14243b">{body}</g></svg>\n'
 (HERE/(name+'.svg')).write_text(text)
def label(x,y,text,size=24,color='#14243b',anchor='start'):
 return f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" text-anchor="{anchor}">{escape(text)}</text>'
def model(pid,cx,cy,w,h,chains=None):
 m=data[pid];atoms=m['atoms'];selected=[a for a in atoms if chains is None or a['chain'] in chains];xs=[a['xyz'][0] for a in selected];ys=[a['xyz'][1] for a in selected];mx=(max(xs)+min(xs))/2;my=(max(ys)+min(ys))/2;scale=min(w/(max(xs)-min(xs)),h/(max(ys)-min(ys)))
 def project(a):x,y,z=a['xyz'];return cx+(x-mx)*scale,cy-(y-my)*scale
 out=[]
 for a,b in sorted(m['bonds'],key=lambda pair:sum(atoms[i]['xyz'][2] for i in pair)):
  if chains and atoms[a]['chain'] not in chains:continue
  x,y=project(atoms[a]);xx,yy=project(atoms[b]);out.append(f'<path d="M{x:.1f},{y:.1f}L{xx:.1f},{yy:.1f}" fill="none" stroke="{colors[atoms[a]["chain"]]}" stroke-width="2.5" stroke-linecap="round"/>')
 for a in m['heme']:
  if chains and a['chain'] not in chains:continue
  x,y=project(a);out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{5 if a["iron"] else 2}" fill="#c18b22"/>')
 for a in selected:
  if a['site']:
   x,y=project(a);out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7" fill="#d89c42"/>');out.append(label(x+10,y,a['residue']+a['number'],20))
 return ''.join(out)
for pid,slug,caption in [('1A3N','haemoglobin','Four chains · four heme groups · no oxygen bound'),('1LYZ','lysozyme','One chain · highlighted catalytic-region residues'),('1IGT','antibody','Two heavy chains + two light chains · no antigen bound')]:
 svg(slug,model(pid,550,205,800,320)+label(550,407,f'{pid} · {caption}',22,anchor='middle'),f'Real C-alpha backbone trace of {pid}. '+caption+'.')
svg('protein-gallery',''.join(model(pid,x,210,290,270)+label(x,42,name,27,anchor='middle')+label(x,385,pid,21,anchor='middle')for pid,x,name in [('1A3N',185,'Carry oxygen'),('1LYZ',550,'Catalyse a reaction'),('1IGT',915,'Recognise a target')]),'Experimental protein backbone views: haemoglobin, lysozyme, and an antibody. Colours distinguish protein chains; gold marks heme or selected catalytic-region residues.')
body=label(30,40,'Sequence',26)+label(30,100,'… A–L–E–G–K …',30)+label(30,150,'Order of residues',22)
body+=label(375,40,'Local structure',26)
pts=[(390+i*4,110+27*math.sin(i*.35))for i in range(55)];body+=f'<polyline points="{" ".join(f"{x},{y:.1f}"for x,y in pts)}" fill="none" stroke="#0d7377" stroke-width="6"/>'+label(375,175,'Helix (schematic)',22)
body+=label(735,40,'Folded chain',26)+model('1LYZ',875,180,285,210)
body+=label(40,330,'Secondary structure: local helices and sheets.',27)+label(40,375,'Tertiary structure: the overall fold of one chain.',27)
svg('structure-levels',body,'Sequence, a schematic helix, and a real folded lysozyme backbone illustrate primary, secondary, and tertiary structure. A helix sketch is not an atomic model.')
body=label(45,45,'A soluble protein in water',28)
body+='<ellipse cx="290" cy="235" rx="160" ry="130" fill="#dbece8" stroke="#0d7377" stroke-width="3"/>'
for x,y in [(260,190),(310,200),(270,250),(330,260),(235,230)]:body+=f'<circle cx="{x}" cy="{y}" r="18" fill="#bc8138"/>'
for x,y in [(170,180),(210,130),(360,145),(425,235),(350,340),(185,290)]:body+=f'<circle cx="{x}" cy="{y}" r="18" fill="#325eaa"/>'
body+=label(530,130,'Many nonpolar side chains pack inside.',27)+label(530,195,'Polar groups can interact with water.',27)+label(530,260,'Hydrogen bonds and other interactions',27)+label(530,295,'help stabilise the structure.',27)+label(530,375,'Schematic tendency, not a folding simulation.',21,'#526071')
svg('folding',body,'Schematic soluble protein with nonpolar side chains clustered internally and polar groups at the surface. Real folds also depend on backbone interactions, environment, and sequence.')
body=label(40,50,'An amino-acid sequence',27)+label(40,100,'Related sequences + structural examples',27)
body+='<path d="M550 95H680m-14 -10 14 10-14 10" stroke="#0d7377" stroke-width="5" fill="none"/>'
body+=label(725,85,'Learned model',30)+label(725,125,'(AlphaFold2 overview)',21,'#526071')
body+='<path d="M850 155V220m-10 -14 10 14 10-14" stroke="#0d7377" stroke-width="5" fill="none"/>'
body+=label(530,280,'Predicted coordinates + confidence',30)+label(40,375,'A predicted structure is not a movie of how the protein folds.',27)
svg('prediction',body,'Conceptual AlphaFold2 input-output diagram: sequence and supporting information feed a learned model that produces coordinates and confidence; it does not simulate a folding trajectory.')
body=label(40,40,'Same local confidence; different confidence in the arrangement',27)
for offset,cross,title in [(70,18,'Uncertain arrangement'),(620,3,'Confident arrangement')]:
 body+=label(offset+62,85,'A',24,anchor='middle')+label(offset+192,85,'B',24,anchor='middle')
 for y in range(2):
  for x in range(2):
   val=2 if x==y else cross;green='#1d6b41'if val<=3 else'#cce4ce'
   body+=f'<rect x="{offset+x*130}" y="{100+y*115}" width="125" height="110" fill="{green}"/>'+label(offset+x*130+62,165+y*115,f'{val} Å',28,'white'if val<=3 else'#14243b','middle')
 body+=label(offset,370,title,25)+label(offset+300,160,'A',26)+label(offset+300,275,'B',26)
body+=label(550,417,'Synthetic PAE blocks · rows: aligned-on domain · columns: evaluated domain',21,'#526071','middle')
svg('confidence',body,'Two synthetic two-domain PAE matrices have within-domain error 2 angstroms. Between-domain error is 18 angstroms in one and 3 in the other. Domain pLDDT can be high in both.')
print('Built eight original SVG figures.')
