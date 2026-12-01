"""Rebuild compact C-alpha teaching views from public PDB coordinates.
Downloads use curl with certificate verification; no viewer needs network access.
"""
from pathlib import Path
import hashlib,json,subprocess,tempfile
import numpy as np
HERE=Path(__file__).resolve().parent
DESCRIPTIONS={
'1A3N':dict(name='Human haemoglobin',chains={'A':'alpha','B':'beta','C':'alpha','D':'beta'},question='How many chains and heme groups can you identify?',answer='Four protein chains (two alpha, two beta) surround four heme groups. This is a deoxygenated structure: oxygen is not shown.',note='X-ray structure; deposited coordinates contain the four-chain assembly. Small gold points are heme atoms; larger gold spheres mark iron. Waters are omitted.'),
'1LYZ':dict(name='Hen egg-white lysozyme',chains={'A':'lysozyme'},question='Are residues 35 and 52 near each other despite being separated in the sequence?',answer='Glu35 and Asp52 belong to the catalytic region. Folding brings sequence-separated residues into the same neighbourhood. A backbone trace alone does not show the full pocket or its chemistry.',note='X-ray structure; one chain. Highlighted spheres mark the C-alpha positions of Glu35 and Asp52, not their catalytic side-chain atoms. No substrate is shown.'),
'1IGT':dict(name='Mouse IgG2a antibody',chains={'A':'light','B':'heavy','C':'light','D':'heavy'},question='Which chains are longer, and how many chains make the antibody?',answer='Two long heavy chains and two shorter light chains form the antibody. The arms recognise targets; this structure has no bound antigen, so it does not reveal a target-binding pose.',note='X-ray structure; four protein chains. Sugars and waters are omitted. This is one antibody conformation; the hinge permits movement.')}
all_data={}
for pid,info in DESCRIPTIONS.items():
    with tempfile.TemporaryDirectory() as tmp:
        path=Path(tmp)/f'{pid}.pdb'
        subprocess.run(['curl','--fail','--silent','--show-error',f'https://files.rcsb.org/download/{pid}.pdb','-o',str(path)],check=True)
        raw=path.read_bytes()
    atoms=[];heme=[];seen=set()
    for line in raw.decode().splitlines():
        if line.startswith('ENDMDL'):break
        if not line.startswith(('ATOM  ','HETATM')) or line[16] not in ' A':continue
        name=line[12:16].strip();res=line[17:20].strip();chain=line[21];num=line[22:27].strip()
        if chain not in info['chains']:continue
        coord=[float(line[i:i+8]) for i in [30,38,46]]
        if line.startswith('ATOM') and name=='CA':
            key=(chain,num)
            if key in seen:continue
            seen.add(key);atoms.append(dict(chain=chain,residue=res,number=num,xyz=coord,site=pid=='1LYZ' and num in ['35','52']))
        elif res=='HEM':heme.append(dict(chain=chain,atom=name,xyz=coord,iron=name=='FE',number=num))
    # A rigid change of coordinate frame makes a useful first view; distances are unchanged.
    xyz=np.array([a['xyz'] for a in atoms]);center=xyz.mean(0);_,_,v=np.linalg.svd(xyz-center,full_matrices=False)
    if pid=='1IGT':v=v[[1,0,2]]
    # Preserve handedness: an SVD basis can otherwise mirror a chiral molecule.
    if np.linalg.det(v)<0:v[-1]*=-1
    assert np.linalg.det(v)>0
    for a in atoms+heme:a['xyz']=np.round((np.array(a['xyz'])-center)@v.T,3).tolist()
    bonds=[]
    for i in range(1,len(atoms)):
        a,b=atoms[i-1:i+1]
        if a['chain']==b['chain'] and np.linalg.norm(np.array(a['xyz'])-b['xyz'])<4.5:bonds.append([i-1,i])
    all_data[pid]={**info,'id':pid,'source':f'https://www.rcsb.org/structure/{pid}','download':f'https://files.rcsb.org/download/{pid}.pdb','retrieved':'2026-12-01','sha256':hashlib.sha256(raw).hexdigest(),'atoms':atoms,'heme':heme,'bonds':bonds}
(HERE/'data/structures.json').write_text(json.dumps(all_data,separators=(',',':'))+'\n')
(HERE/'structures-data.js').write_text('/* Reduced real PDB coordinates; provenance in data/structures.json. */\nwindow.PROTEIN_STRUCTURES = '+json.dumps(all_data,separators=(',',':'))+';\n')
print({k:len(v['atoms']) for k,v in all_data.items()})
