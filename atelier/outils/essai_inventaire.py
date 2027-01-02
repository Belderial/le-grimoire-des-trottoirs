"""L'inventaire, les pièces des mini-jeux, le prix fixe des tuiles et la recherche du marché (essai-59). Part de la version en ligne avec une progression, met à jour. python3 essai_inventaire.py [commit]"""
import os;R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."));T=os.environ.get("GRIMOIRE_TMP","/tmp/grimoire");os.makedirs(T,exist_ok=True)
import http.server,threading,functools,shutil,subprocess,sys
from playwright.sync_api import sync_playwright
REF=sys.argv[1] if len(sys.argv)>1 else 'HEAD'
W=T+'/srvv';A=W+'/g';shutil.rmtree(W,ignore_errors=True);os.makedirs(A);subprocess.run(f'git -C {R} archive {REF} | tar x -C {A}',shell=True,check=True)
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8187),functools.partial(H,directory=W));threading.Thread(target=srv.serve_forever,daemon=True).start();B='http://127.0.0.1:8187/g/';err=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);c=b.new_context(viewport={'width':360,'height':780},device_scale_factor=2,has_touch=True,is_mobile=True,locale='fr-FR',timezone_id='Europe/Paris');g=c.new_page()
    g.on('pageerror',lambda e:err.append('EXC '+str(e)[:400]));g.on('response',lambda r:r.status>=400 and err.append(r.url[-70:]));att=g.wait_for_timeout;E=g.evaluate
    def S(x,**k):g.screenshot(path=T+f'/v-{x}.png',**k)
    def va(h):
        g.goto(B+h);att(400);d=E("document.documentElement.scrollWidth-innerWidth");assert d<=0,(h,d)
    noms=lambda:[x.replace('\u00a0',' ') for x in g.locator('.iv-l button span>b').all_inner_texts()]
    g.goto(B);g.wait_for_selector('.carte')
    E("""async()=>{for(const p of [...C.plantes.slice(0,38),P['urtica-dioica'],P['bellis-perennis'],P['viola-odorata']]){const x={id:p.id,date:'2026-12-20',lieu:'',note:'',photo:null,maj:Date.now()};await tx('trouvailles','readwrite',s=>s.put(x));D.set(p.id,x)}
      offrir();const n=Date.now(),t=(s,x,y,o={})=>({s,x,y,p:null,...o});Object.assign(JA,{pieces:5000,xpInit:1,revu:1,dechets:7,paillis:2,compost:1,composteur:true,broyeur:true,perso:{nom:'Test',voie:'ruse',look:NEUF(),porte:{tete:'foulard'},cree:1},objets:['foulard'],
        graines:{...JA.graines,'viola-odorata':5},recoltes:{'bellis-perennis':9,'urtica-dioica':3},meill:{'bellis-perennis':2,'urtica-dioica':1},panier:{'bellis-perennis':[2,4,1,0],'urtica-dioica':[0,3,0,0]},panierG:{'bellis-perennis':1},geants:{'bellis-perennis':1},branches:{'Urticacées':1},soins:{purin:3,coccinelle:2,ruche:1},
        tuiles:Array.from({length:12},(_,i)=>t('pelouse',i%4,i/4|0)),reserve:[t('haie'),t('haie',0,0,{p:{id:'hedera-helix',seme:n,t:n,g:.5,eau:n+1e8,n:0,soif:0,puc:n+9e9},gel:n}),t('tonneau',0,0,{r:'petit'}),t('statue',0,0,{st:'Urticacées'})]});JA.jeux.averse={las:0,n:3,niv:2,rec:41};await garderJ()}""")
    G="JSON.stringify([JA.pieces,JA.graines,JA.panier,JA.panierG,JA.meill,JA.soins,JA.dechets,JA.paillis,JA.compost,JA.objets,JA.tuiles.length,JA.reserve.length,JA.jeux,D.size])"
    av=E(G);g.wait_for_function("navigator.serviceWorker.controller",timeout=60000);att(4000)
    for x in os.listdir(A):
        q=A+'/'+x;shutil.rmtree(q) if os.path.isdir(q) else os.remove(q)
    subprocess.run(f'cd {R} && tar c --exclude=.git --exclude=atelier . | tar x -C {A}',shell=True,check=True)
    E("navigator.serviceWorker.getRegistration().then(r=>r.update())");g.wait_for_selector('#bandeau .bouton:visible',timeout=120000);g.click('#bandeau .bouton');att(3500);g.wait_for_selector('#menu a')
    assert E(G)==av,(av,E(G));print('mise a jour : rien de perdu',E("C.version"))
    # la barre du jardin : cinq portes, dans l'ordre, aucune ne déborde, même sur un petit écran
    for w in(320,360,412):
        g.set_viewport_size({'width':w,'height':780});va('#/jardin');assert g.locator('.jportes>*').evaluate_all("l=>l.map(x=>x.firstElementChild.nextSibling.textContent)")==['Mini-jeux','Marché','Inventaire','Construire','Arbre'];print(w,E("[...document.querySelectorAll('.jportes>*')].map(x=>[x.scrollWidth,x.clientWidth])"));S(f'jardin-{w}');assert E("[...document.querySelectorAll('.jportes>*')].every(x=>x.scrollWidth<=x.clientWidth)"),w;S(f'jardin-{w}')
    g.set_viewport_size({'width':360,'height':780})
    # l'inventaire
    g.click('.jportes [href="#/inventaire"]');att(400);S('tout',full_page=True);L=noms();assert E("[...document.querySelectorAll('#iv-liste h2')].map(x=>x.firstChild.textContent.trim())")==['Graines','Récoltes','Tuiles','Soins','Déchets et compost','Tonneaux et statues','Objets du personnage'],L
    def compte(k):return int(g.inner_text(f'[data-ivcat="{k}"] b'))
    assert [compte(k) for k in('recoltes','tuiles','soins','dechets','decor','objets')]==[11,14,6,10,2,1];assert compte('graines')==E("Object.values(JA.graines).reduce((a,b)=>a+b,0)")
    def filtre(s):g.click(s);att(150)
    g.fill('#iv-q','violette odo');att(150);assert noms()==[E("P['viola-odorata'].nom")],noms();assert g.inner_text('.iv-l strong')=='5';g.fill('#iv-q','zzz');att(100);assert 'Rien ne correspond' in g.inner_text('#iv-liste');g.fill('#iv-q','purin');att(100);assert len(noms())==1;g.fill('#iv-q','')
    filtre('[data-ivcat="graines"]');n=len(noms());filtre('[data-ivtri="nombre"]');assert g.locator('.iv-l strong').first.inner_text()=='5';filtre('[data-ivtri="nom"]');filtre('[data-ivsous="mur"]');assert 0<len(noms())<n;S('graines');g.click('.iv-l button');att(200);S('fiche-graine');x=g.inner_text('#choixt');g.click('[data-ivmarche]');att(400);assert E("location.hash")=='#/marche' and g.input_value('#gr-q').replace('\u00a0',' ')==x.replace('\u00a0',' ') and g.locator('[data-graine]').count()>=1
    va('#/recoltes/panier');assert E("location.hash")=='#/inventaire' and g.get_attribute('[data-ivcat="recoltes"]','aria-pressed')=='true';assert len(noms())==3;filtre('[data-filtreq="2"]');assert len(noms())==1;S('recoltes');filtre('[data-filtreq="-1"]')
    filtre('[data-ivcat="tuiles"]');assert len(noms())==2;S('tuiles');filtre('[data-ivsous="r"]');assert noms()==['Haie'];g.click('.iv-l button');att(200);S('fiche-tuile');g.click('#choix [data-placer="haie"]');att(500);assert E("location.hash")=='#/jardin/construire' and E("CH.pris.s")=='haie'
    va('#/inventaire');filtre('[data-ivcat="decor"]');assert len(noms())==2;S('decor');g.click('[data-ivtuile="statue:Urticacées"]');att(200);S('fiche-statue');assert g.locator('#choix [data-placer="statue:Urticacées"]').count()==1;g.keyboard.press('Escape')
    for k in('soins','dechets','objets'):filtre(f'[data-ivcat="{k}"]');S(k)
    filtre('[data-ivcat="soins"]');g.click('[data-ivsoin="purin"]');att(200);S('fiche-soin');g.keyboard.press('Escape')
    va('#/jardin');g.click('.jportes [href="#/recoltes"]');att(300);assert g.locator('#arbre').count()==1;S('arbre');print('inventaire ok')
    # le marché : recherche de graines, puis prix fixe des tuiles
    va('#/marche');g.click('[data-rayon="graines"]');att(200);n=g.locator('[data-graine]').count();g.fill('#gr-q','ortie');att(150);S('marche');assert 1<=g.locator('[data-graine]').count()<n;v=E("JA.graines['urtica-dioica']||0");g.click('[data-graine="urtica-dioica"]');att(200);assert E("JA.graines['urtica-dioica']")==v+1 and g.input_value('#gr-q')=='ortie';g.fill('#gr-q','xyz');att(100);assert 'ne correspond' in g.inner_text('#gr-liste')
    g.click('[data-rayon="tuiles"]');att(200);P0=E("Object.keys(SOLS).map(prixTuile)");assert P0==E("Object.values(SOLS).map(s=>s.prix)")
    for i in range(3):a=E("JA.pieces");g.click('[data-tuileneuve="pelouse"]');att(150);assert E("JA.pieces")==a-90
    assert E("Object.keys(SOLS).map(prixTuile)")==P0;S('tuiles-marche');print('marche ok')
    # les mini-jeux : +1 par bonne réponse, −0,5 par mauvaise, avec ou sans loupe, séries et vitesse comprises
    def pret(k,niv=1):
        E(f"jx('{k}').niv={niv}");va('#/jeux');va('#/jeu/'+k);g.click('[data-jouer]');att(500);E("document.querySelector('.rideau-m')?.click()");g.wait_for_function("PJ&&!PJ.bloc",timeout=15000);E("PJ.vies=99")
    JUSTE={'averse':"envoyer(PJ.it[1])",'echoppe':"servir(PJ.etal.findIndex((p,i)=>PJ.clients[PJ.actif].d.ok(p)&&document.querySelector(`[data-plante=\"${i}\"]`).className!=='vendu'&&!document.querySelector(`[data-plante=\"${i}\"]`).classList.contains('hors')))",'carre':"caseC(PJ.cases.findIndex(c=>c.oui&&!c.e))",'jumelles':"jugerJ(PJ.c.id)",'faussaire':"jugerF(PJ.et.findIndex(e=>e.faux))"}
    FAUX={'averse':"envoyer(1-PJ.it[1])",'echoppe':"servir(PJ.etal.findIndex((p,i)=>!PJ.clients[PJ.actif].d.ok(p)&&!document.querySelector(`[data-plante=\"${i}\"]`).classList.contains('hors')))",'carre':"caseC(PJ.cases.findIndex(c=>c.p&&!c.oui&&!c.e))",'jumelles':"jugerJ(PJ.haut.find(p=>p!==PJ.c).id)",'faussaire':"jugerF(PJ.et.findIndex(e=>!e.faux))"}
    LIBRE={'averse':"PJ.c&&!PJ.bloc",'echoppe':"PJ.clients.length&&!PJ.bloc&&PJ.etal.some((p,i)=>PJ.clients[PJ.actif].d.ok(p)&&!document.querySelector(`[data-plante=\"${i}\"]`).classList.contains('vendu'))",'carre':"!PJ.bloc",'jumelles':"!PJ.bloc&&PJ.r>0",'faussaire':"!PJ.bloc&&PJ.r>0"}
    for k in JUSTE:
        pret(k);r=[]
        for i,mode in enumerate(['faux']+['bon']*6+['faux','loupe']):
            if k=='carre' and E("PJ.reste")<2:break
            for _ in range(80): # fermer la correction ou le rideau, puis attendre la question suivante
                if E("!!("+LIBRE[k]+")"):break
                E("document.querySelector('.rideau-m,[data-suite]')?.click()");att(200)
            a=E("PJ.lot")
            if mode=='loupe' and k!='carre':E("loupe()");assert E("PJ.lot")==a,(k,'loupe')
            E((FAUX if mode=='faux' else JUSTE)[k]);d=E("PJ.lot")-a;r.append(d);assert d==(-.5 if mode=='faux' else 1),(k,i,mode,d)
            if i==1:assert g.inner_text('.jbar .lot').strip()=='0,5',g.inner_text('.jbar .lot')
            att(450)
        if k=='carre':a=E("PJ.lot");E("document.querySelector('[data-suite]')?.click()");att(300);E("loupe()");assert E("PJ.lot")==a
        S('jeu-'+k);l=E("PJ.lot");mult=E(f"JEUX['{k}'].mult");a=E("JA.pieces");E("PJ.fautes.size||PJ.fautes.set('x',{nom:'x',texte:'',href:''});jx(PJ.id).las=0;finir(true)");att(200);assert E("JA.pieces")-a==int(l*mult+.5),(k,l,mult);print(k,r,l,E("BILAN.net"))
        S('bilan-'+k)
    # la cloche et la verrière
    pret('cloche');r=[]
    for i in range(12):
        for _ in range(80):
            if E("!PJ.bloc&&PJ.r>0"):break
            E("document.querySelector('[data-suite]')?.click()");att(200)
        a=E("PJ.lot");m=E("PJ.c[0].famille===PJ.c[1].famille");bon=m and i!=0;x=m or i<6
        if x:E("jugerCl(true)");d=E("PJ.lot")-a;assert d==(1 if m else -.5),(i,m,d);r.append(d)
        else:E("jugerCl(false)");assert E("PJ.lot")==a
        att(300)
    print('cloche',r);assert 1 in r and -.5 in r;E("PJ.brut=PJ.lot=0;stopJ()")
    pret('verriere');r=[]
    for i in range(40):
        g.wait_for_function("!PJ||!PJ.vol&&!PJ.bloc",timeout=8000);E("PJ.r=PJ.tps");a=E("[PJ.lot,PJ.brut]")
        E("(()=>{let m=null;for(let k=8;k<172;k+=2){const t=vrTrajet(k*Math.PI/180);if(!t.but)continue;PJ.G.set(t.but,PJ.a);const n=vrGroupe(t.but,p=>p.famille===PJ.a.famille).size;PJ.G.delete(t.but);if(!m||n>m[1])m=[k*Math.PI/180,n]}vrTirer(m[0])})()");g.wait_for_function("!PJ||!PJ.vol",timeout=8000)
        if E("!PJ||PJ.bloc||PJ.fini"):break
        z=E("[PJ.lot,PJ.brut]");assert z[0]-a[0]==(1 if z[1]>a[1] else 0),(a,z);r.append(z[0]-a[0])
        if r.count(1)>=4:break
    print('verriere',r);assert 1 in r
    # un lot sous zéro ne coûte rien à la bourse
    va('#/jeux');assert E("(()=>{const a=JA.pieces;payer({id:'faussaire',brut:0,lot:-1.5});return JA.pieces-a})()")==0
    # un bilan de la version précédente, gardé par le téléphone, s'affiche encore
    E("BILAN={...BILAN,lot:12};location.hash='#/bilan'");att(300);assert '12 pièces' in g.inner_text('.j-calcul').replace('\u00a0',' ')
    b.close()
print('erreurs',err);assert not err
