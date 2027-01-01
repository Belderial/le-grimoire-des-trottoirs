"""Un lot de cartes sans relire les anciens. Mode d'emploi : atelier/notes/cartes.md
  python3 atelier/lot.py nouveau 20 "Tordylium maximum" "Vicia villosa"   prepare atelier/lots/20.json et atelier/plantes20.py
  python3 atelier/lot.py verifier 20                                      dit seulement ce qui manque ou ne va pas
  python3 atelier/lot.py integrer 20                                      verifie, ajoute tout a l'appli, refait images et listes
Les noms latins sont ceux de l'inventaire (voir outils/reste.py). Rien n'est invente : ce que l'inventaire ne dit pas reste vide."""
import collections,glob,importlib,json,os,re,subprocess,sys
R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'));os.chdir(R);sys.path.insert(0,'atelier')
ORDRE='id n nom alias latin plantnet famille rarete type statut sosie scene signes sosies usage anecdote guide fleur fruit recolte visible couleurs feuille milieux lieux sources vie genre photos sansphoto repere pique seve wiki lien car'.split()
LIBRES={'n','car','alias','guide','photos','sansphoto','repere','pique','seve','wiki','wikiEn','lien','fruit','recolte','fleur','sosies','cadre','photo','_inventaire','caracteres'} # champs qui peuvent rester vides ou absents
lire=lambda f:json.load(open(f,encoding='utf-8'))
def ecrire(f,x):
    with open(f,'w',encoding='utf-8') as o:json.dump(x,o,ensure_ascii=False,indent=1)
slug=lambda s:re.sub(r'[^a-z0-9]+','-',s.lower()).strip('-')
def permis(P): # le vocabulaire, c'est celui des cartes deja publiees
    V={k:{p[k] for p in P} for k in('type','statut','sosie','scene','feuille','vie','genre','rarete')}
    V.update({k:{x for p in P for x in p[k]} for k in('milieux','couleurs')})
    c=collections.defaultdict(set)
    for p in P:
        for k,v in p['car'].items():c[k]|=set(v)
    return V,c
def codes(s):return {k:v.split(',') for k,v in (x.split('=',1) for x in s.split())}
def controler(p,V,C,familles,guides):
    e=[]
    for k in ORDRE:
        if k not in LIBRES and p.get(k) in(None,'',[]):e.append(f'{k} vide')
    for k in('type','statut','sosie','scene','feuille','vie','genre','rarete'):
        if p.get(k) and p[k] not in V[k]:e.append(f'{k} « {p[k]} » inconnu, choisir dans {sorted(V[k])}')
    for k in('milieux','couleurs'):
        x=set(p.get(k) or [])-V[k]
        if x:e.append(f'{k} {sorted(x)} inconnu, choisir dans {sorted(V[k])}')
    if p.get('famille') and p['famille'] not in familles:e.append(f"famille « {p['famille']} » absente : l'ajouter dans familles du lot")
    s=p.get('signes') or []
    if len(s)!=3:e.append(f'{len(s)} signes au lieu de 3')
    if any(not x.strip() for x in s):e.append('signes vides')
    e+=[f'signe trop long ({len(x)} caractères, 68 au plus) : {x}' for x in s if len(x)>68]
    for k in('fleur','fruit','recolte','visible'):
        if any(not isinstance(m,int) or not 1<=m<=12 for m in p.get(k) or []):e.append(f'{k} : mois de 1 à 12')
    if p.get('statut')=='comestible' and len(p.get('sources') or [])<2:e.append('comestible avec moins de deux sources')
    if p.get('sosie') in('danger','possible') and not p.get('sosies'):e.append('sosie annoncé mais sosies est vide')
    if p.get('sosie')=='danger' and p.get('sosies') and not any(x.get('toxique') for x in p['sosies']):e.append('sosie « danger » sans sosie marqué toxique')
    if p.get('guide') and p['guide'] not in guides:e.append(f"guide « {p['guide']} » inexistant")
    musee=os.path.exists(f"img/photos/{p['id']}.webp")
    if not musee and not p.get('photos'):e.append('aucune photo')
    if musee==bool(p.get('sansphoto')):e.append('sansphoto doit être '+('absent, la photo du Muséum existe' if musee else 'vrai, pas de photo du Muséum'))
    for x in p.get('photos') or []:
        if not os.path.exists(f"img/photos/{x.get('f')}.webp"):e.append(f"photo {x.get('f')}.webp absente")
        e+=[f"photo {x.get('f')} : {k} manque" for k in('par','lic','src') if not x.get(k)]
        if x.get('lic') and not re.match(r'(CC0|CC BY(-SA)? \d|domaine public|public domain)',x['lic'],re.I):e.append(f"licence « {x['lic']} » à vérifier")
    for t in [p.get('usage') and ' '.join(p['usage']),p.get('anecdote')]:
        if t and '—' in t:e.append('tiret long dans un texte')
    return e
def fichiers(n):return f'atelier/lots/{n}.json',f'atelier/plantes{n}.py'
def nouveau(n,noms):
    L,D=fichiers(n);assert noms,'donner les noms latins';assert not os.path.exists(L) and not os.path.exists(D),f'le lot {n} existe déjà'
    avant=max(int(re.search(r'(\d+)\.py',f)[1]) for f in glob.glob('atelier/plantes[0-9]*.py'));assert n==avant+1,f'le prochain lot est le {avant+1}'
    c=lire('contenu.json');ids={p['id'] for p in c['plantes']};fam={f['latin']:f['nom'] for f in c['familles']};J=lire('atelier/inventaire.json')['lignes'];F=[]
    for q in noms:
        r=[x for x in J if x[0].lower()==q.lower()];assert r,f'« {q} » absent de l\'inventaire, orthographe exacte avec outils/reste.py'
        i=slug(r[0][0]);assert i not in ids,f'{i} a déjà sa carte'
        F.append({'_inventaire':{'famille':r[0][2],'photo':next((x[5] for x in r if x[5]),''),'releves':[x[6] for x in r if len(x[6])>12][:5]},
          'id':i,'nom':r[0][1] or '','alias':[],'latin':r[0][0],'plantnet':'','famille':fam.get(r[0][2],''),'rarete':collections.Counter(x[3] for x in r).most_common(1)[0][0],'type':'herbe','statut':'inconnu','sosie':'','scene':'',
          'signes':['','',''],'sosies':[],'usage':[],'anecdote':'','guide':'','fleur':[],'fruit':[],'recolte':[],'visible':[],'couleurs':[],'feuille':'','milieux':[],'lieux':[],'sources':[],'vie':'','genre':'','photos':[],'caracteres':''})
    os.makedirs('atelier/lots',exist_ok=True);ecrire(L,{'familles':[],'plantes':F})
    t=open('atelier/modele_dessin.py',encoding='utf-8').read();tete,corps=t.split('# --- une plante ---\n')
    open(D,'w',encoding='utf-8').write(tete.replace('NUMERO',str(n)).replace('AVANT',str(avant))+''.join(corps.replace('ID',p['id']).replace('NOM',p['nom']).replace('FONCTION','f_'+p['id'].replace('-','_')) for p in F)+"if __name__=='__main__':\n    from multiprocessing import Pool\n    cv2.setNumThreads(1)\n    with Pool() as pool:pool.map(rendre,sys.argv[1:] or list(RECETTES),chunksize=1)\n")
    print(f'{len(F)} plantes prêtes : {L} (textes) et {D} (dessins)')
def verifier(n):
    L,D=fichiers(n);l=lire(L);c=lire('contenu.json');V,C=permis(c['plantes']);ids={p['id'] for p in c['plantes']};fam={f['nom'] for f in c['familles']}|{f['nom'] for f in l['familles']};G={g['id'] for g in c['guides']};mal=0
    src=open(D,encoding='utf-8').read();rec=importlib.import_module(f'plantes{n}').RECETTES
    for f in l['familles']:
        e=[k+' manque' for k in('nom','latin','groupe','signe','surnom','dessin','nombre','texte','signes','celebres','anecdote','apres') if not f.get(k)]
        if f.get('apres') and f['apres'] not in fam:e.append('apres : famille inconnue')
        if e:mal+=len(e);print(f"{f.get('nom')} : "+' ; '.join(e))
    for p in l['plantes']:
        i=p['id'];e=controler(p,V,C,fam,G)
        if i in ids:e.append('a déjà sa carte')
        try:k=codes(p['caracteres'])
        except ValueError:k={};e.append('caracteres : écrire lettre=code,code')
        if not k:e.append('caracteres vide')
        for a,v in k.items():
            x=set(v)-C.get(a,set())-{'-'}
            if x:e.append(f'caractère {a}={",".join(sorted(x))} jamais vu, connus : {",".join(sorted(C.get(a,[])))}')
        if i not in rec or f'A DESSINER {i}' in src:e.append('carte à dessiner')
        else:
            if rec[i]()[0]!=p['scene']:e.append(f'scene « {p["scene"]} » dans le lot, « {rec[i]()[0]} » dans le dessin')
            e+=[f'img/{d}/{i}.webp absent, lancer {D}' for d in('cartes','vignettes','feux') if not os.path.exists(f'img/{d}/{i}.webp')]
        if e:mal+=len(e);print(f'{i} : '+' ; '.join(e))
    print(f"{len(l['plantes'])} plantes, "+(f'{mal} points à régler' if mal else 'tout est bon'));return not mal
def lancer(*a):
    r=subprocess.run([sys.executable,*a],capture_output=True,text=True)
    if r.returncode:sys.exit(f'{a[0]} a échoué\n'+(r.stdout+r.stderr)[-1200:])
    return r.stdout
def integrer(n):
    if not verifier(n):sys.exit(1)
    L,D=fichiers(n);l=lire(L);c=lire('contenu.json');num=max(p['n'] for p in c['plantes'])
    for f in l['familles']:
        a=f.pop('apres');i=next(k for k,x in enumerate(c['familles']) if x['nom']==a);c['familles'].insert(i+1,f)
    lignes=[f'# Lot{n}']
    for p in l['plantes']:
        num+=1;p['n']=num;lignes.append(f"{p['id']} {p.pop('caracteres')}");p.pop('_inventaire',None)
        q={k:p[k] for k in ORDRE if k in p and (p[k] not in('',None) and (p[k]!=[] or k in('sosies','fleur','fruit','recolte','alias')))};q.update({k:v for k,v in p.items() if k not in q and v not in('',None,[])});c['plantes'].append(q)
    s=open('atelier/caracteres.py',encoding='utf-8').read();i=s.index("\n'''\ndef lire");open('atelier/caracteres.py','w',encoding='utf-8').write(s[:i]+'\n'+'\n'.join(lignes)+s[i:])
    ecrire('contenu.json',c);o=lancer('atelier/caracteres.py');ids={p['id'] for p in l['plantes']}
    for x in o.split('\n'):
        if x.startswith('? ') and x.split()[1] in ids:print('à relire',x)
    lancer('atelier/pousses.py')
    if l['familles']: # les statues deja en ligne restent telles quelles, pour ne pas alourdir la mise a jour
        git=lambda *a:subprocess.run(['git',*a],capture_output=True,text=True).stdout.split('\n')
        avant=set(git('diff','--name-only','--','img'));lancer('atelier/statues.py');x=[f for f in git('diff','--name-only','--','img') if f and f not in avant]
        if x:git('checkout','--',*x)
    lancer('atelier/construire.py');lancer('atelier/passation/fabriquer.py');os.remove(L)
    print(f"cartes {num-len(ids)+1} à {num} ajoutées. Reste : version, date et nouveautes dans contenu.json, puis atelier/tester.py complete")
if __name__=='__main__':
    a=sys.argv[1:]
    if len(a)<2 or a[0] not in('nouveau','verifier','integrer'):sys.exit(__doc__)
    n=int(a[1]);ok={'nouveau':lambda:nouveau(n,a[2:]),'verifier':lambda:verifier(n),'integrer':lambda:integrer(n)}[a[0]]();sys.exit(ok is False)
