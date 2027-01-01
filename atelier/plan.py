"""Fabrique plan.bin, le plan hors ligne de Toulouse Metropole affiche par plan.js. Demande : pip install shapely numpy.
Donnees : data.toulouse-metropole.fr, Licence Ouverte 2.0 (rues, noms de la base adresse, espaces verts, lacs, cimetieres, communes, secteurs).
Aucun jeu ouvert ne donne la Garonne ni les canaux : leur axe suit les limites de secteurs et de communes, qui passent au milieu de l'eau.
La largeur de la Garonne va de cet axe au premier quai ou parc. C'est un trace approche, et l'appli le dit.
  python3 atelier/plan.py            telecharge dans /tmp/plan-donnees si besoin, puis ecrit plan.bin"""
import collections,heapq,json,math,os,re,struct,urllib.request
import numpy as np
from shapely import STRtree,transform
from shapely.geometry import LineString,MultiLineString,Point,Polygon,shape
from shapely.ops import linemerge,unary_union
R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'));T='/tmp/plan-donnees';os.makedirs(T,exist_ok=True)
A='https://data.toulouse-metropole.fr/api/explore/v2.1/catalog/datasets/'
def lire(d,q='exports/geojson'):
    f=f'{T}/{d}.json'
    if not os.path.exists(f):urllib.request.urlretrieve(A+d+'/'+q,f)
    return json.load(open(f))
LA,LO=43.6,1.44;KY=111132.95-559.85*math.cos(2*math.radians(LA));KX=111412.84*math.cos(math.radians(LA))-93.5*math.cos(3*math.radians(LA)) # metres par degre
def geo(f):return transform(shape(f['geometry']),lambda c:np.column_stack([(c[:,0]-LO)*KX,(LA-c[:,1])*KY]))
def traits(d):return [(f['properties'],geo(f)) for f in lire(d)['features'] if f['geometry']]
def polys(g):return [p for p in getattr(g,'geoms',[g]) if p.geom_type=='Polygon']
pt=lambda lo,la:((lo-LO)*KX,(LA-la)*KY)
# --- rues
ban={r['id_ban_toponyme']:r['voie_nom'] for r in lire('base-adresse-locale','exports/json?select=id_ban_toponyme,voie_nom')}
rues=collections.defaultdict(list);tous=[]
for p,g in traits('filaire-de-voirie'):
    s=p['street'] or '';nom=ban.get(p['id_ban_voie']) or '';nom=re.sub(r'\s+',' ',nom).strip();m=re.match(r'Autoroute (\d+)$',nom)
    if m:nom='A'+m[1]
    c=0 if re.match('AUTOROUTE|ROCADE|NATIONALE',s) else 1 if re.match('(AV|BD|RTE|ALLEES|COURS|QU|PONT|DEPARTEMENTALE) ',s) or p['type']=='BRETELLE' else 2
    if 'ANONYME' in s or p['type']=='BRETELLE':nom=''
    rues[c,nom].append(g);tous.append((s,g))
F=[]
for (c,nom),l in rues.items():
    m=linemerge(unary_union(l)) if len(l)>1 else l[0]
    L=[x.simplify(1.6) for x in getattr(m,'geoms',[m]) if x.length>4]
    if nom or c<2:
        if L:F.append((c,nom,[list(x.coords) for x in L]))
    else: # les voies sans nom sont eparpillees : une par une, pour n'afficher que celles de l'ecran
        F+=[(c,'',[list(x.coords)]) for x in L]
# --- parcs
V=traits('espaces-verts');par=collections.defaultdict(list);lieux=[]
for p,g in V:par[p['nom'] or ''].append(g.buffer(0))
U=unary_union([g.buffer(4) for l in par.values() for g in l]).buffer(-4)
for p in polys(U):
    if p.area>500:
        q=p.simplify(3);F.append((3,'',[list(r.coords) for r in [q.exterior,*[h for h in q.interiors if Polygon(h).area>400]]]))
PETITS={'DE','DU','DES','LA','LE','LES','ET','A','AU','AUX','EN','SUR'}
ACC={x.split(':')[0]:x.split(':')[1] for x in 'RAMEE:Ramée CITE:Cité CHATEAU:Château MUSEUM:Muséum SEMINAIRE:Séminaire CEDRES:Cèdres ILE:Île FELIX:Félix CLEMENCE:Clémence EXUPERY:Exupéry DOME:Dôme MARCHE:Marché MOUNEDE:Mounède SACRE:Sacré COEUR:Cœur SESQUIERES:Sesquières'.split()} # la source est en capitales sans accents
def joli(s):
    s=re.sub(r"\b([DL])(?:'| ) ?(?=[AEIOUYH])",r"\1'",re.sub(r'\s+',' ',s.strip()));r=[]
    for i,m in enumerate(s.split(' ')):
        k=re.match(r"([DL]')(.+)",m);e,c=(k[1].lower(),k[2]) if k else ('',m)
        r.append(m.lower() if i and m in PETITS else e+ACC.get(c,'-'.join(x.capitalize() for x in c.split('-'))))
    return ' '.join(r)
for n,l in par.items():
    N=n.upper();a=sum(g.area for g in l)
    if a<5000 or re.search(r'\d|_|ENFANT|PARKING|ABORDS|ANGLE|TALUS| ET ',N) or not re.match(r"(PARC|JARDINS?|SQUARE|PRAIRIE|BASE DE LOISIRS|BOIS) ",N):continue
    c=max(polys(unary_union(l).buffer(8)),key=lambda p:p.area).representative_point();lieux.append((c.x,c.y,joli(N),1 if a>60000 else 2))
for p,g in traits('cimetieres'):F+=[(5,'',[list(q.simplify(3).exterior.coords)]) for q in polys(g) if q.area>500]
# --- eau
eau=unary_union([g.buffer(1) for d in('lacs','lacs-des-bases-de-loisirs') for _,g in traits(d)])
com=traits('communes');lim=[g for _,g in com]+[g for _,g in traits('secteurs-de-democratie-locale')]
G=collections.defaultdict(dict);cle=lambda x,y:(round(x/6),round(y/6))
for g in lim:
    for q in polys(g):
        r=LineString(q.exterior.coords).segmentize(12).coords
        for a,b in zip(r,r[1:]):
            a,b=cle(*a),cle(*b)
            if a!=b:G[a][b]=G[b][a]=math.dist(a,b)
N=list(G);NA=np.array(N,float)*6
for i,j in STRtree([Point(*x) for x in NA]).query([Point(*x) for x in NA],predicate='dwithin',distance=14).T: # recoudre les limites presque confondues
    if i!=j:G[N[i]].setdefault(N[j],math.dist(N[i],N[j])*1.3)
def chemin(*P):
    out=[]
    for a,b in zip(P,P[1:]):
        a,b=[N[int(np.argmin(((NA-pt(*q))**2).sum(1)))] for q in(a,b)];D={a:0};av={};h=[(0,a)]
        while h:
            d,x=heapq.heappop(h)
            if x==b:break
            if d>D[x]:continue
            for y,w in G[x].items():
                if d+w<D.get(y,1e18):D[y]=d+w;av[y]=x;heapq.heappush(h,(d+w,y))
        l=[b]
        while l[-1]!=a:l.append(av[l[-1]])
        out+=[(x*6,y*6) for x,y in l[::-1]]
    return out
def lisse(l,pas=20,n=5):
    l=LineString(l);P=np.array([l.interpolate(d).coords[0] for d in np.arange(0,l.length,pas)]+[l.coords[-1]]);k=np.pad(P,((n,n),(0,0)),'edge');return np.array([k[i:i+2*n+1].mean(0) for i in range(len(P))])
nord=chemin((1.4005,43.6665),(1.4066,43.652),(1.4013,43.6235),(1.4124,43.6094),(1.4388,43.5985),(1.4293,43.584),(1.4309,43.5712));sud=chemin((1.4388,43.568),(1.438,43.565),(1.4384,43.5460))
AX=lisse(nord+sud);axe=LineString(AX)
ponts=[g for s,g in tous if re.match('PONT|PASSERELLE|AUTOROUTE|ROCADE',s) or g.distance(axe)<25]
bord=[g for s,g in tous if not any(g is q for q in ponts)]+[g for _,g in V if g.distance(axe)<300 and not g.intersects(axe)];arbre=STRtree(bord)
def rive(sens):
    w=[]
    for i,(x,y) in enumerate(AX):
        t=AX[min(i+2,len(AX)-1)]-AX[max(i-2,0)];n=np.array([-t[1],t[0]])/math.hypot(*t)*sens;s=LineString([(x,y),(x+n[0]*120,y+n[1]*120)]);d=120
        for j in arbre.query(s,predicate='intersects'):d=min(d,Point(x,y).distance(s.intersection(bord[j])))
        w.append((max(28,min(95,d-6)),n))
    d=np.array([a for a,_ in w]);k=np.pad(d,9,'edge');d=np.array([np.percentile(k[i:i+19],40) for i in range(len(d))]);k=np.pad(d,5,'edge');d=np.array([k[i:i+11].mean() for i in range(len(d))])
    return [(AX[i]+w[i][1]*d[i]).tolist() for i in range(len(AX))]
gar=Polygon(rive(1)+rive(-1)[::-1]).buffer(0);print('Garonne',round(gar.area/axe.length),'m de large en moyenne')
for p in polys(unary_union([eau,gar])):
    q=p.simplify(2);F.append((4,'',[list(r.coords) for r in [q.exterior,*q.interiors]]))
CM=chemin((1.4145,43.6097),(1.4335,43.6155),(1.4435,43.616),(1.457,43.605),(1.4567,43.595),(1.4603,43.588),(1.470,43.5736),(1.4716,43.5637),(1.4802,43.557));CL=chemin((1.4165,43.6103),(1.4239,43.652))
for n,l in(('Canal du Midi',CM),('Canal latéral à la Garonne',CL)):F.append((6,n,[LineString(lisse(l,15,2)).simplify(2).coords[:]]))
F.append((8,'La Garonne',[axe.simplify(5).coords[:]])) # l'axe ne sert qu'a poser le nom
# --- communes
b=linemerge(unary_union([p.exterior.simplify(6) for _,g in com for p in polys(g)]));F+=[(7,'',[list(x.coords)]) for x in getattr(b,'geoms',[b])]
for p,g in com:c=g.representative_point() if p['libelle']!='Toulouse' else Point(*pt(1.4437,43.6045));lieux.append((c.x,c.y,p['libelle'],0))
# --- ecriture : entete JSON, puis entiers en ecarts (un octet pour la plupart), au metre pres
def vi(n):
    o=bytearray()
    while n>127:o.append(n&127|128);n>>=7
    o.append(n);return bytes(o)
zz=lambda n:n*2 if n>=0 else -n*2-1
F.sort(key=lambda f:({3:0,5:1,4:2,7:3,6:4,2:5,1:6,0:7,8:8}[f[0]],f[1]));noms=sorted({f[1] for f in F});ix={n:i for i,n in enumerate(noms)};o=bytearray();pts=0;X=Y=0
for k,n,L in F:
    o+=bytes([k])+vi(ix[n]);Q=[]
    for l in L:
        q=[(round(x),round(y)) for x,y in l];q=[a for i,a in enumerate(q) if not i or a!=q[i-1]]
        if len(q)>1:Q.append(q)
    o+=vi(len(Q))
    for q in Q:
        o+=vi(len(q));pts+=len(q)
        for x,y in q:o+=vi(zz(x-X))+vi(zz(y-Y));X,Y=x,y
H=json.dumps({'o':[LA,LO],'k':[KX,KY],'n':len(F),'noms':noms,'lieux':[[round(x),round(y),n,r] for x,y,n,r in lieux]},ensure_ascii=False,separators=(',',':')).encode()
open(R+'/plan.bin','wb').write(struct.pack('<I',len(H))+H+o);print(len(F),'traces',pts,'points',len(noms),'noms',round((4+len(H)+len(o))/1024),'Ko');print(sorted(x[2] for x in lieux if x[3]))
