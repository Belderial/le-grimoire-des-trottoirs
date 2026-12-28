"""Releves et photos du Museum pour une liste de plantes. Ex. : python3 releves.py liste.txt 4 80 [photos]
liste.txt : un nom latin par ligne, comme dans l'inventaire. Avec « photos », range les photos dans img/photos et fait une planche."""
import os;R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."));T="/tmp/grimoire";os.makedirs(T,exist_ok=True)
import json,re,sys
J=json.load(open(R+'/atelier/inventaire.json')); E=J['lignes']; N,L=int(sys.argv[2]),int(sys.argv[3]); PH=[]
for q in [l.strip() for l in open(sys.argv[1]) if l.strip()]:
    r=[x for x in E if x[0].lower().startswith(q.lower())]
    if not r: print('??',q); continue
    o=[re.sub(r'^Fleurs? (et fruits )?(le )?','F ',x[6]) for x in r if len(x[6])>16]; vu=set(); s_=[]
    for s in sorted(o,key=lambda s:(len(s)>L+30,-len(s))):
        k=re.sub(r'[\d/ F]+','',s)[:14]
        if k not in vu: vu.add(k); s_.append(s[:L])
    u=next((x[5] for x in r if x[5]),''); PH.append((q,u)); print('#',q,'|',r[0][1],'|',r[0][3],'|','photo' if u else '-','|',' | '.join(s_[:N]))
if 'photos' in sys.argv:
    from io import BytesIO; from urllib.request import urlopen; from concurrent.futures import ThreadPoolExecutor; from PIL import Image,ImageOps
    def ph(t):
        q,u=t; i=q.lower().replace(' ','-')
        if not u: return None
        try: im=ImageOps.exif_transpose(Image.open(BytesIO(urlopen(J['photos']+u,timeout=60).read()))).convert('RGB'); im.thumbnail((900,900)); im.save(f'{R}/img/photos/{i}.webp',quality=72,method=6); return i
        except Exception as e: print('ECHEC',i,str(e)[:60])
    with ThreadPoolExecutor(4) as x: ok=[i for i in x.map(ph,PH) if i]
    P=Image.new('RGB',(1400,max(1,-(-len(ok)//7))*142)); [P.paste(ImageOps.fit(Image.open(f'{R}/img/photos/{i}.webp'),(200,142)),(k%7*200,k//7*142)) for k,i in enumerate(ok)]; P.save(T+'/photos.jpg',quality=82); print(len(ok),'photos :',' '.join(ok))
