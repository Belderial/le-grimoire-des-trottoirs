"""Photos libres (CC0, CC BY, CC BY-SA) d'iNaturalist, observations confirmées par la communauté, France d'abord. Commons bloque vite les téléchargements.
  python3 photos_inat.py voir liste.txt                      une planche par 5 plantes dans /tmp/grimoire/inat-N.jpg ; liste.txt : « id ; nom latin actuel »
  python3 photos_inat.py prendre typha-latifolia 2 5         range les photos 2 et 5 dans img/photos et affiche les lignes « photos » du lot
Regarder chaque photo avant de la prendre."""
import os;R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'));T='/tmp/grimoire';os.makedirs(T+'/inat',exist_ok=True)
import json,sys,time
from io import BytesIO
from urllib.parse import quote
from urllib.request import Request,urlopen
from PIL import Image,ImageDraw,ImageOps
LIC={'cc-by':'CC BY 4.0','cc0':'CC0','cc-by-sa':'CC BY-SA 4.0'};A='https://api.inaturalist.org/v1/'
def lire(u):
    for n in range(7): # iNaturalist freine vite (erreur 429) : attendre et recommencer
        try:return urlopen(Request(u,headers={'User-Agent':'GrimoireTrottoirs/1.0'}),timeout=60).read()
        except Exception as e:
            if n==6 or getattr(e,'code',0) in(401,403,404):raise
            time.sleep(4*(n+1))
def chercher(nom):
    t=json.loads(lire(A+'taxa?per_page=5&q='+quote(nom)))['results'];t=next((x for x in t if x['name'].lower()==nom.lower()),None);assert t,f'« {nom} » inconnu d\'iNaturalist'
    L=[];n={}
    for lieu in('&place_id=6753','&place_id=97391',''): # France, Europe, monde
        for o in json.loads(lire(A+f"observations?taxon_id={t['id']}&quality_grade=research&photo_license=cc-by,cc0,cc-by-sa&order_by=votes&per_page=30{lieu}"))['results']:
            q=(o['user'].get('name') or o['user']['login']).strip()
            for p in o['photos'][:2]:
                if p['license_code'] in LIC and p['url'] not in [x['url'] for x in L] and n.get(q,0)<3:n[q]=n.get(q,0)+1;L.append({'src':f"https://www.inaturalist.org/observations/{o['id']}",'par':q,'lic':LIC[p['license_code']],'url':p['url']})
        if len(L)>9:break
        time.sleep(.5)
    return L[:10]
if sys.argv[1]=='voir':
    N=[[y.strip() for y in l.split(';')] for l in open(sys.argv[2]) if l.strip()]
    for s in range(0,len(N),5):
        P=Image.new('RGB',(2000,1075),'white');d=ImageDraw.Draw(P)
        for r,(i,nom) in enumerate(N[s:s+5]):
            L=chercher(nom);json.dump(L,open(f'{T}/inat/{i}.json','w'))
            for k,x in enumerate(L):P.paste(ImageOps.contain(Image.open(BytesIO(lire(x['url'].replace('square','medium')))).convert('RGB'),(198,198)),(k*200,r*215+13));d.text((k*200+2,r*215),f'{i[:24]} {k}',fill='black')
        P.save(f'{T}/inat-{s//5}.jpg',quality=85)
else:
    i=sys.argv[2];L=json.load(open(f'{T}/inat/{i}.json'));S=[]
    for n,k in enumerate(sys.argv[3:],1):
        x=L[int(k)];im=ImageOps.exif_transpose(Image.open(BytesIO(lire(x['url'].replace('square','large'))))).convert('RGB');im.thumbnail((900,900));f=f'{i}-c{n}';im.save(f'{R}/img/photos/{f}.webp',quality=70,method=6)
        S.append({'f':f,'par':x['par'],'lic':x['lic'],'src':x['src'],'cadre':list(im.size)})
    print(json.dumps(S,ensure_ascii=False))
