"""A lancer apres chaque changement : calcule l'empreinte de chaque fichier et la version du service hors-ligne."""
import hashlib,json,os,re
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
import struct
def cadre(p): # largeur et hauteur d'une image webp, lues dans son en-tete
    b=open(p,'rb').read(40); k=b[12:16]
    if k==b'VP8X': return [1+int.from_bytes(b[24:27],'little'),1+int.from_bytes(b[27:30],'little')]
    if k==b'VP8L': n=struct.unpack('<I',b[21:25])[0]; return [(n&0x3FFF)+1,(n>>14&0x3FFF)+1]
    return [struct.unpack('<H',b[26:28])[0]&0x3FFF,struct.unpack('<H',b[28:30])[0]&0x3FFF]
c=json.load(open('contenu.json')) # la page reserve la place de la photo : le retour arriere retombe juste
for x in c['plantes']:
    f=f"img/photos/{x['id']}.webp"; x.pop('cadre',None)
    if os.path.exists(f): x['cadre']=cadre(f)
for x in c['plantes']: assert x.get('genre') in('m','f','mp'),('champ genre : m, f ou mp, pour « géant » ou « géante »',x['id'])
for x in c['plantes']: assert x.get('vie') in('annuelle','bisannuelle','vivace','ligneuse') and os.path.exists(f"img/pousses/{x['id']}.webp"),('Petit Jardin a besoin du champ vie et de atelier/pousses.py',x['id'])
json.dump(c,open('contenu.json','w'),ensure_ascii=False,indent=1)
L=['index.html','style.css','app.js','base.js','guides.js','familles.js','quetes.js','sauvegarde.js','reprise.js','quiz.js','testeur.js','jardin.js','ilot.js','geantes.js','ilot.css','statues.js','quizjardin.js','progres.js','progres.css','jeux.js','jeux2.js','jeux2.css','jeu.css','identifier.js','identifier.css','perso.js','perso.css','trouvailles.js','recoltes.js','inventaire.js','recoltes.css','plan.js','plan.css','plan.bin','dessins.js','contenu.json','questions.json','jeux.json','manifest.webmanifest']+sorted(os.path.join(d,f) for r in('img','polices') for d,_,fs in os.walk(r) for f in fs)
for f in re.findall(r'(?:src|href)="([\w.-]+\.(?:js|css|webmanifest))"',open('index.html').read()): assert f in L,('absent du mode hors-ligne',f)
for x in c['plantes']: assert x.get('plantnet','').strip(),('nom complet de la fiche Pl@ntNet manquant',x['id'])
for x in c['plantes']: assert x.get('car'),('lancer atelier/caracteres.py',x['id'])
import sys;sys.path.insert(0,'atelier')
from controler import controler;_m=controler();assert not _m,_m[:8] # liens morts, images manquantes, valeurs inconnues
import unicodedata
for n in {x['famille'] for x in c['plantes']}: q='img/statues/'+''.join(k for k in unicodedata.normalize('NFD',n) if k.isascii()).lower()+'.webp'; assert os.path.exists(q),('lancer atelier/statues.py',q)
import subprocess,shutil # deux fichiers qui declarent le meme nom : l'appli ne demarre plus
if shutil.which('node'): r=subprocess.run(['node','--check','-'],input='\n'.join(open(f).read() for f in re.findall(r'src="([\w.-]+\.js)"',open('index.html').read())),text=True,capture_output=True); assert not r.returncode,r.stderr[:400]
_f=[x for f in re.findall(r'src="([\w.-]+\.js)"',open('index.html').read()) for x in re.findall(r'^(?:async )?function (\w+)',open(f).read(),re.M)]; assert len(_f)==len(set(_f)),('fonction declaree deux fois',{x for x in _f if _f.count(x)>1})
F={p:hashlib.sha1(open(p,'rb').read()).hexdigest()[:10] for p in L}; v=hashlib.sha1(json.dumps(F,sort_keys=True).encode()).hexdigest()[:10]
json.dump({'version':v,'fichiers':F},open('fichiers.json','w'),indent=0)
s=open('sw.js').read(); open('sw.js','w').write(re.sub(r"const V='[^']*'",f"const V='{v}'",s)); print(v,len(F),'fichiers',round(sum(os.path.getsize(p) for p in L)/1e6,2),'Mo')
