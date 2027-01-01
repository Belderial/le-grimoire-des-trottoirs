"""Plantes de l'inventaire qui n'ont pas encore leur carte. Ex. : python3 reste.py C (CC tres commune, C commune, PC peu commune, R rare, RR tres rare)"""
import os;R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."));T="/tmp/grimoire";os.makedirs(T,exist_ok=True)
import json,re,sys
from collections import Counter,OrderedDict
ARBRES='Alnus,Robinia,Quercus,Ficus,Morus,Fraxinus,Platanus,Prunus domestica,Populus,Salix,Acer,Ailanthus,Celtis,Ulmus,Paulownia,Ligustrum lucidum'.split(','); HERBES=('Poaceae','Cyperaceae','Juncaceae')
AUTRES={'equisetum-x-moorei-hybride-de-e-hyemale-et-e-ramosissimum':'equisetum-x-moorei','ophrys-aranifera':'ophrys-sphegodes','juncus-inflexus':'juncus-glaucus','taraxacum-gr-officinale':'taraxacum-officinale','portulacca-oleracea':'portulaca-oleracea','euphorbia-helioscopa':'euphorbia-helioscopia','crepis-sancta-ssp-nemausensis':'crepis-sancta','ranunculus-bulbosus-ssp-aleae':'ranunculus-bulbosus','crepis-vesicaria-ssp-taraxacifolia':'crepis-vesicaria','euphorbia-flavicoma-ssp-verrucosa':'euphorbia-flavicoma','carex-divulsa-ssp-divulsa':'carex-divulsa','setaria-verticillata-ssp-adhaerens':'setaria-verticillata'}
rang=(sys.argv[1:] or ['C'])[0]; ids={p['id'] for p in json.load(open(R+'/contenu.json'))['plantes']}; g=OrderedDict()
for x in json.load(open(R+'/atelier/inventaire.json'))['lignes']: g.setdefault(x[0],[]).append(x)
def sl(s): i=re.sub(r'[^a-z0-9]+','-',s.lower()).strip('-'); return AUTRES.get(i,i)
K=[k for k,v in g.items() if Counter(y[3] for y in v).most_common(1)[0][0]==rang and sl(k) not in ids]; F={}
for k in K: F.setdefault('Arbres, pour plus tard' if any(k.startswith(a) for a in ARBRES) else 'Herbes, laiches et joncs, a la fin' if g[k][0][2] in HERBES else g[k][0][2],[]).append(f'{k} ({g[k][0][1]})')
for f in sorted(F): print(f'{f} [{len(F[f])}] :',' ; '.join(F[f]))
print(sum(len(v) for f,v in F.items() if not f.startswith('Arbres')),'plantes a faire, sans les arbres')
