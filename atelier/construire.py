"""A lancer apres chaque changement : calcule l'empreinte de chaque fichier et la version du service hors-ligne."""
import hashlib,json,os,re
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
L=['index.html','style.css','app.js','dessins.js','contenu.json','manifest.webmanifest']+sorted(os.path.join(d,f) for r in('img','polices') for d,_,fs in os.walk(r) for f in fs)
F={p:hashlib.sha1(open(p,'rb').read()).hexdigest()[:10] for p in L}; v=hashlib.sha1(json.dumps(F,sort_keys=True).encode()).hexdigest()[:10]
json.dump({'version':v,'fichiers':F},open('fichiers.json','w'),indent=0)
s=open('sw.js').read(); open('sw.js','w').write(re.sub(r"const V='[^']*'",f"const V='{v}'",s)); print(v,len(F),'fichiers',round(sum(os.path.getsize(p) for p in L)/1e6,2),'Mo')
