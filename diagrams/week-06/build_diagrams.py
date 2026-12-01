"""Original teaching figures, generated from the same synthetic data as the notebook."""
from pathlib import Path
import sys
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'practicals/week-06'))
import rnaseq_examples as ex
plt.rcParams.update({'svg.fonttype':'none','svg.hashsalt':'week06','font.family':'sans-serif','font.sans-serif':['DejaVu Sans','Arial'],'font.size':16,'axes.spines.top':False,'axes.spines.right':False,'figure.facecolor':'#fcfcfa','axes.facecolor':'#fcfcfa','text.color':'#14243b','axes.labelcolor':'#14243b'})
norm=ex.normalize(ex.COUNTS,ex.size_factors(ex.COUNTS))
def save(fig,name):
 fig.tight_layout();fig.savefig(HERE/(name+'.svg'),metadata={'Date':None});plt.close(fig)
 path=HERE/(name+'.svg');path.write_text('\n'.join(line.rstrip() for line in path.read_text().splitlines())+'\n')
fig,axes=plt.subplots(1,2,figsize=(11,4))
for ax,g in zip(axes,['G08','G10']):
 ax.scatter(range(6),norm[g],s=85,c=['#0d7377']*3+['#ad4936']*3)
 ax.set(xticks=range(6),xticklabels=ex.SAMPLES,ylim=(0,220),ylabel='Normalized count',title=f'{g}: means 20 → 80')
 ax.axvline(2.5,color='#bac7cc',ls='--')
save(fig,'replicates')
x=np.log2(np.array(list(norm.values())).T+1);x-=x.mean(axis=0)
u,s,vt=np.linalg.svd(x,full_matrices=False);scores=u[:,:2]*s[:2];frac=s*s/sum(s*s)
# Stabilize the arbitrary signs for reproducible figures, without changing distances.
for j in range(2):
 if scores[-1,j]<0:scores[:,j]*=-1
fig,ax=plt.subplots(figsize=(10,4.3))
for label,ids,c in [('Control',[0,1,2],'#0d7377'),('Treated',[3,4,5],'#ad4936')]:
 ax.scatter(scores[ids,0],scores[ids,1],s=90,color=c,label=label)
offsets=[(7,10),(7,7),(-27,-12),(7,10),(-27,-15),(7,7)]
for i,name in enumerate(ex.SAMPLES):ax.annotate(name,scores[i],xytext=offsets[i],textcoords='offset points')
ax.set(xlabel=f'PC1 ({frac[0]:.1%})',ylabel=f'PC2 ({frac[1]:.1%})',title='PCA of log₂(normalized count + 1); genes centered')
ax.margins(.2);ax.legend();save(fig,'pca')
fig,ax=plt.subplots(figsize=(10,4.3))
for r in ex.results_table():
 selected=r['padj']<=.05 and abs(r['log2FC'])>=1
 ax.scatter(r['log2FC'],-np.log10(r['padj']),s=65,c='#ad4936' if selected else '#7b8997')
 if r['gene']>='G08':ax.annotate(r['gene'],(r['log2FC'],-np.log10(r['padj'])),xytext=(6,6),textcoords='offset points')
ax.axhline(-np.log10(.05),c='#0d7377',ls='--');ax.axvline(-1,c='#0d7377',ls='--');ax.axvline(1,c='#0d7377',ls='--')
ax.set(xlim=(-3,3),ylim=(-.05,3.4),xlabel='log₂ fold change: treated / control',ylabel='−log₁₀(adjusted p)',title='Illustrative results · p-values hand-assigned, not fitted')
save(fig,'volcano')
fig,ax=plt.subplots(figsize=(10,4.3));genes=['G08','G09','G10','G11','G12'];h=np.log2(np.array([norm[g]for g in genes])+1);z=(h-h.mean(axis=1,keepdims=True))/h.std(axis=1,keepdims=True)
im=ax.imshow(z,cmap='RdBu_r',vmin=-2,vmax=2,aspect='auto');ax.set(xticks=range(6),xticklabels=ex.SAMPLES,yticks=range(5),yticklabels=genes,title='Heatmap · each gene is standardized separately')
fig.colorbar(im,ax=ax,label='Within-gene z-score');save(fig,'heatmap')
fig,axes=plt.subplots(1,2,figsize=(11,4))
for ax,vals,title,ylabel in [(axes[0],[100,100],'Gene A: same raw count','Assigned fragments'),(axes[1],[250000,100/1200*1e6],'Gene A: different proportion','Counts per million')]:
 ax.bar(['Sample 1','Sample 2'],vals,color=['#0d7377','#ad4936']);ax.set(title=title,ylabel=ylabel);ax.set_ylim(0,max(vals)*1.25)
 for i,v in enumerate(vals):ax.text(i,v*1.04,f'{v:,.0f}',ha='center')
save(fig,'composition')
(HERE/'workflow.svg').write_text('''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1100 390" role="img" aria-labelledby="t d"><title id="t">From cultures to RNA-seq counts</title><desc id="d">Independent cultures provide RNA. Library preparation samples fragments, sequencing produces reads, assignment produces a gene-by-sample matrix, and a model compares conditions.</desc><rect width="1100" height="390" fill="#fcfcfa"/><g font-family="sans-serif" fill="#14243b"><text x="40" y="55" font-size="28">Control: C1 · C2 · C3    /    Treated: T1 · T2 · T3</text><g font-size="26"><text x="40" y="145">RNA</text><text x="200" y="145">Fragments</text><text x="420" y="145">Reads</text><text x="610" y="145">Assignments</text><text x="870" y="145">Count matrix</text></g><g stroke="#0d7377" stroke-width="4"><path d="M110 135H170m-12 -8 12 8-12 8M340 135H390m-12 -8 12 8-12 8M510 135H580m-12 -8 12 8-12 8M785 135H840m-12 -8 12 8-12 8" fill="none"/></g><text x="40" y="240" font-size="24">Preparation and sampling affect what we observe.</text><text x="40" y="285" font-size="24">Sample metadata tells us which conditions and batches to compare.</text><text x="40" y="340" font-size="21" fill="#526071">Counts are observations; a condition effect is an inference.</text></g></svg>''')
print('Wrote six original figures.')
