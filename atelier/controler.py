"""Verifie contenu.json, questions.json et jeux.json : liens, images, champs, valeurs permises. Lance par construire.py, qui s'arrete a la premiere liste d'erreurs.
  python3 atelier/controler.py     ne dit rien si tout va bien"""
import collections,json,os,re,sys
from urllib.parse import unquote
PERMIS={'rarete':{'CC','C','PC','R','RR','RRR'},'type':{'herbe','grimpante','liane','arbuste'},'statut':{'comestible','toxique','inconnu'},'sosie':{'danger','possible','aucun'},'scene':{'ville','colline','mur','canal'},
 'feuille':set('coeur ronde ovale spatule fleche lame decoupee etoile trefle plume main lobee aucune'.split()),'vie':{'annuelle','bisannuelle','vivace','ligneuse'},'genre':{'m','f','mp'},'bout':set('srtbfp')|{None},
 'couleurs':set('violet bleu rose rouge orange jaune blanc vert noir'.split()),'milieux':{'trottoir','mur','pelouse','haie','sous-bois','eau'}}
LISTES=('signes','sosies','usage','lieux','sources','fleur','fruit','recolte','visible','couleurs','milieux')
def controler():
    c=json.load(open('contenu.json'));Q=json.load(open('questions.json'));T=json.load(open('jeux.json'))['tris'];P,F,G,GR,GL=(c[k] for k in('plantes','familles','guides','groupes','glossaire'));mal=[]
    def e(ok,*a):
        if not ok:mal.append(' '.join(map(str,a)))
    def unique(nom,l):e(not(d:=[x for x,k in collections.Counter(l).items() if k>1]),nom,'en double :',d)
    ids={p['id'] for p in P};fam={f['nom'] for f in F};gr={g['id'] for g in GR};gui={g['id'] for g in G}|{'carte','cueillir'};dessins=set(re.findall(r'^    (\w+):',open('dessins.js').read(),re.M));img=lambda p:os.path.exists('img/'+p+'.webp')
    for k in('id','n','nom','latin'):unique('plante, '+k,[p[k] for p in P])
    unique('guide',[g['id'] for g in G]);unique('mot du glossaire',[x[0].lower() for x in GL])
    for p in P:
        i=p['id']
        for k in LISTES:e(isinstance(p.get(k),list),i,'liste manquante :',k)
        for k,v in PERMIS.items():
            for x in p[k] if isinstance(p.get(k),list) else [p.get(k)]:e(x in v,i,k,'inconnu :',x)
        e(p['famille'] in fam,i,'famille inconnue :',p['famille']);e(p.get('guide') is None or p['guide'] in gui,i,'guide inconnu :',p.get('guide'));e(len(p['signes'])==3,i,'il faut trois signes')
        for k in('usage','milieux','couleurs','visible','anecdote'):e(p[k],i,'vide :',k)
        for k in('fleur','fruit','recolte','visible'):e(len(set(p[k]))==len(p[k]) and all(m in range(1,13) for m in p[k]),i,'mois :',k,p[k])
        for d in('cartes','feux','vignettes','pousses'):e(img(f'{d}/{i}'),i,'image manquante :',d)
        e(p.get('sansphoto') or img('photos/'+i),i,'photo du Museum manquante')
        e(not p.get('mare') or 'eau' in p['milieux'],i,'mare sans le milieu eau');e('aq' not in p['car'].get('p',[]) or p.get('mare'),i,'aquatique, mais sans mare : atelier/mare.py')
        for x in p.get('photos',[]):e(img('photos/'+x['f']) and x.get('par') and x.get('lic') and x.get('src') and x.get('cadre'),i,'photo sans fichier ou sans credit :',x.get('f'))
    for f in F:e(f['groupe'] in gr and f['dessin'] in dessins and (not f.get('guide') or f['guide'] in gui) and any(p['famille']==f['nom'] for p in P),'famille mal reliee :',f['nom'])
    for x in GL:e(len(x)<3 or not x[2] or x[2] in gui,'glossaire, guide inconnu :',x[0])
    for g in G:
        for b in g['blocs']:
            if isinstance(b,str):continue
            for x in b.get('c',[]):e(x in ids,g['id'],'carte inconnue :',x)
            for x in b.get('vues',[]):e(x[0] in ids,g['id'],'carte inconnue :',x[0])
            for x in b.get('g',[]):e(img('guides/'+x['f']) and x.get('par') and x.get('lic') and (not x.get('id') or x['id'] in ids),g['id'],'photo mal reliee :',x['f'])
            for x in b.get('f',[]):e(x[0] in dessins,g['id'],'dessin inconnu :',x[0])
            e('p' not in b or img('planches/'+b['p'][0]),g['id'],'planche manquante')
        e(not g.get('image') or img('planches/mini/'+g['image']),g['id'],'petite planche manquante')
    for k,l in Q.items():
        e(k in gui,'questions sans guide :',k);unique('question de '+k,[x[0] for x in l])
        for x in l:e(x[2] not in x[3] and len(set(x[3]))==len(x[3])>1,'question',k,x[0],': choix en double ou manquants')
    for g in gui:e(g in Q,'guide sans question :',g)
    for t in T:e(t['ch'] in gui,'tri sans guide :',t['ch'])
    VERS={'guide':gui,'carte':ids,'famille':fam,'groupe':gr}
    for h in set(re.findall(r'\]\((#/[^)]+)\)',json.dumps([c,Q,T],ensure_ascii=False))):r=h.split('/');e(r[1] not in VERS or unquote('/'.join(r[2:])) in VERS[r[1]],'lien mort :',h)
    return mal
if __name__=='__main__':
    os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'));m=controler();print('\n'.join(m[:40]));sys.exit(bool(m))
