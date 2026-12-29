"""Range dans img/photos les photos de Wikimedia Commons et ecrit leurs credits dans contenu.json (champ photos).
Usage : python3 atelier/photos_commons.py DOSSIER  -> DOSSIER contient coupes.json, coupes/*.png et credits*.txt (fichier|auteur|licence)."""
import glob,json,os,sys
from PIL import Image
D=sys.argv[1]; R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'); os.chdir(R)
C={}
for f in glob.glob(D+'/credits*.txt'):
    for l in open(f): a,b,c=l.rstrip('\n').split('|'); C[a]=(b,c)
c=json.load(open('contenu.json')); P={p['id']:p for p in c['plantes']}
for f in glob.glob('img/photos/*-c[0-9].webp'): os.remove(f)
for p in P.values(): p.pop('photos',None)
for x in json.load(open(D+'/coupes.json')):
    p=P[x['id']]; L=p.setdefault('photos',[]); f=f"{x['id']}-c{len(L)+1}"; par,lic=C[x['src']]; assert par,x
    im=Image.open(f"{D}/coupes/{x['id']}__{x['n']}.png").convert('RGB'); im.save(f'img/photos/{f}.webp',quality=80,method=6)
    L.append({'f':f,'par':par,'lic':lic,'src':x['src'],'cadre':list(im.size)})
json.dump(c,open('contenu.json','w'),ensure_ascii=False,indent=1)
n=[len(p.get('photos',[]))+(not p.get('sansphoto')) for p in P.values()]
print({k:n.count(k) for k in sorted(set(n))},'photos par plante')
