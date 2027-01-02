"""Photos libres, recadrées en carré, pour les comparaisons d'un guide (bloc « g », voir notes/guides.md).
  python3 atelier/outils/photos_guides.py voir liste.txt     « id ; nom latin » par ligne, et « ; fruit » ou « ; fleur » au besoin : une planche par six plantes, /tmp/grimoire/g/planche-N.jpg
                                                             photos 0 à 9 : iNaturalist ; E0, E1… : celles de la carte
  python3 atelier/outils/photos_guides.py profond liste.txt  trente-trois vues de détail par plante (tige, dessous, fruit), deux plantes par planche, rangées sous « id+ »
  python3 atelier/outils/photos_guides.py commons cle "mots" cherche sur Wikimedia Commons, mêmes numéros
  python3 atelier/outils/photos_guides.py prendre choix.json [{"f","de","n","c":[x,y,côté]}], côté et centre en centièmes de la largeur et de la hauteur
Regarder chaque photo avant de la prendre, et la planche des recadrages après."""
import os,sys,json,re,time,html
from io import BytesIO
from urllib.parse import quote
from urllib.request import Request,urlopen
from PIL import Image,ImageDraw,ImageOps
R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'));T='/tmp/grimoire/g';os.makedirs(T,exist_ok=True)
A='https://api.inaturalist.org/v1/';LIC={'cc-by':'CC BY 4.0','cc0':'CC0','cc-by-sa':'CC BY-SA 4.0'}
def lire(u):
    for n in range(7):
        try:return urlopen(Request(u,headers={'User-Agent':'GrimoireTrottoirs/1.0 (https://github.com/Belderial/le-grimoire-des-trottoirs)'}),timeout=60).read()
        except Exception as e:
            if n==6 or getattr(e,'code',0) in(400,401,403,404):raise
            time.sleep(4*(n+1))
def inat(nom,lim=10,quoi=''):
    filtre={'':'','fruit':'&term_id=12&term_value_id=14','fleur':'&term_id=12&term_value_id=13'}[quoi]
    t=json.loads(lire(A+'taxa?per_page=8&q='+quote(nom)))['results'];t=next((x for x in t if x['name'].lower()==nom.lower()),None) or next((x for x in t if (x.get('matched_term')or'').lower()==nom.lower()),None)
    if not t:print('inconnu',nom);return []
    L=[];vu=set()
    for lieu in('&place_id=97391',''):
        for o in json.loads(lire(A+f"observations?taxon_id={t['id']}&quality_grade=research&photo_license=cc-by,cc0,cc-by-sa&order_by=votes&per_page=40{lieu}{filtre}"))['results']:
            if o['id'] in vu:continue
            vu.add(o['id']);q=(o['user'].get('name') or o['user']['login']).strip()
            for p in o['photos'][:2]:
                if p['license_code'] in LIC:L.append({'src':f"https://www.inaturalist.org/observations/{o['id']}",'par':q,'lic':LIC[p['license_code']],'url':p['url'].replace('square','medium'),'gr':p['url'].replace('square','large')})
        if len(L)>=lim:break
    return L[:lim]
def profond(nom,lim=33):
    t=json.loads(lire(A+'taxa?per_page=8&q='+quote(nom)))['results'];t=next(x for x in t if x['name'].lower()==nom.lower());L=[];n={}
    O=[o for lieu in('&place_id=97391','') for o in json.loads(lire(A+f"observations?taxon_id={t['id']}&quality_grade=research&photo_license=cc-by,cc0,cc-by-sa&order_by=votes&per_page=200{lieu}"))['results']]
    vu=set()
    for o in O:
        if o['id'] in vu or len(o['photos'])<3:continue
        vu.add(o['id']);q=(o['user'].get('name') or o['user']['login']).strip()
        for p in o['photos'][1:5]:
            if p['license_code'] in LIC and n.get(q,0)<8:n[q]=n.get(q,0)+1;L.append({'src':f"https://www.inaturalist.org/observations/{o['id']}",'par':q,'lic':LIC[p['license_code']],'url':p['url'].replace('square','small'),'gr':p['url'].replace('square','large')})
    return L[:lim]
def commons(mots,lim=10):
    r=json.loads(lire('https://commons.wikimedia.org/w/api.php?action=query&format=json&generator=search&gsrnamespace=6&gsrlimit=30&gsrsearch='+quote(mots)+'&prop=imageinfo&iiprop=url|extmetadata|mime&iiurlwidth=500'))
    L=[]
    for p in sorted(r.get('query',{}).get('pages',{}).values(),key=lambda x:x['index']):
        i=p['imageinfo'][0];m=i.get('extmetadata',{});l=m.get('LicenseShortName',{}).get('value','');a=re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>','',m.get('Artist',{}).get('value','')))).strip()
        if i['mime']!='image/jpeg' or not a or not re.match(r'(CC0|CC BY(-SA)? [\d.]+|Public domain)',l):continue
        L.append({'src':p['title'][5:],'par':a[:60],'lic':l.replace('Public domain','domaine public'),'url':i['thumburl'],'gr':i['thumburl'].replace('/500px-','/1280px-'),'plein':i['url']})
    return L[:lim]
def im(u):
    if not u.startswith('http'):return Image.open(u).convert('RGB')
    return ImageOps.exif_transpose(Image.open(BytesIO(lire(u)))).convert('RGB')
def rang(P,d,r,nom,L,c=180,h=200):
    for k,x in enumerate(L):
        try:i=im(x['url']);i.thumbnail((c,h-4));P.paste(i,(k*c,r*(h+16)+16))
        except Exception as e:print(nom,k,e)
        d.text((k*c+2,r*(h+16)+3),f"{x.get('n',k)}"+(f'  {nom}' if k==0 else ''),fill='red' if k==0 else 'black')
def cartes():return {p['id']:p for p in json.load(open(R+'/contenu.json'))['plantes']}
def existantes(p):
    L=[] if p.get('sansphoto') else [{'url':f"{R}/img/photos/{p['id']}.webp",'par':'Boris Presseq','lic':'Muséum de Toulouse','src':''}]
    L+=[{'url':f"{R}/img/photos/{x['f']}.webp",'par':x['par'],'lic':x['lic'],'src':x['src']} for x in p.get('photos',[])]
    return [{**x,'gr':x['url'],'n':f'E{k}'} for k,x in enumerate(L)]
if __name__=='__main__':
    m=sys.argv[1]
    if m=='voir':
        P_=cartes();N=[[y.strip() for y in l.split(';')] for l in open(sys.argv[2]) if l.strip()]
        for s in range(0,len(N),6):
            P=Image.new('RGB',(180*11,216*6),'white');d=ImageDraw.Draw(P)
            for r,(i,nom,*q) in enumerate(N[s:s+6]):
                E=existantes(P_[i])[:3] if i in P_ else [];L=inat(nom,11-len(E),*q);json.dump(L+E,open(f'{T}/{i}.json','w'));rang(P,d,r,i,L+E);time.sleep(.6)
            P.save(f'{T}/planche-{s//6}.jpg',quality=80)
    elif m=='profond':
        N=[[y.strip() for y in l.split(';')] for l in open(sys.argv[2]) if l.strip()]
        for s in range(0,len(N),2):
            P=Image.new('RGB',(180*11,196*6),'white');d=ImageDraw.Draw(P)
            for r,(i,nom) in enumerate(N[s:s+2]):
                L=[{**x,'n':k} for k,x in enumerate(profond(nom))];json.dump(L,open(f'{T}/{i}+.json','w'))
                for z in range(3):rang(P,d,r*3+z,i,L[z*11:z*11+11],180,180)
            P.save(f'{T}/detail-{s//2}.jpg',quality=80)
    elif m=='commons':
        K=sys.argv[2:];P=Image.new('RGB',(180*10,216*(len(K)//2)),'white');d=ImageDraw.Draw(P)
        for r in range(len(K)//2):L=commons(K[2*r+1]);json.dump(L,open(f'{T}/{K[2*r]}.json','w'));rang(P,d,r,K[2*r],L);time.sleep(1)
        P.save(f'{T}/commons-{K[0]}.jpg',quality=80)
    elif m=='prendre':
        os.makedirs(R+'/img/guides',exist_ok=True);C=json.load(open(sys.argv[2]));S={}
        for x in C:
            L=json.load(open(f"{T}/{x['de']}.json"));q=next(y for k,y in enumerate(L) if str(y.get('n',k))==str(x['n']))
            try:i=im(q['gr'])
            except Exception:i=im(q.get('plein',q['url']))
            w,h=i.size;a,b,c=x.get('c',[50,50,100]);z=min(w,h)*c/100;l=min(max(w*a/100-z/2,0),w-z);t=min(max(h*b/100-z/2,0),h-z)
            i.crop((int(l),int(t),int(l+z),int(t+z))).resize((520,520) if z>=520 else (int(z),int(z)),Image.LANCZOS).save(f"{R}/img/guides/{x['f']}.webp",quality=74,method=6);S[x['f']]={k:q[k] for k in('par','lic','src')};S[x['f']]['px']=int(z)
        json.dump(S,open(f'{T}/credits-'+os.path.basename(sys.argv[2]),'w'),ensure_ascii=False,indent=0)
        n=len(C);P=Image.new('RGB',(7*260,((n+6)//7)*280),'white');d=ImageDraw.Draw(P)
        for k,x in enumerate(C):
            i=Image.open(f"{R}/img/guides/{x['f']}.webp");i=i.resize((256,256));P.paste(i,(k%7*260,k//7*280+18));d.text((k%7*260,k//7*280+3),f"{x['f']} {S[x['f']]['px']}px",fill='red')
        P.save(f'{T}/recadrages.jpg',quality=82)
