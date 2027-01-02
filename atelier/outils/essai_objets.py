"""Moulin, pépinière, cuisine et seuils d'achat (essai-65). Part de la version en ligne avec une progression, met à jour. python3 essai_objets.py [commit]"""
import json,os;R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."));T=os.environ.get("GRIMOIRE_TMP","/tmp/grimoire");os.makedirs(T,exist_ok=True)
import http.server,threading,functools,shutil,subprocess,sys
from playwright.sync_api import sync_playwright
REF=sys.argv[1] if len(sys.argv)>1 else 'HEAD'
W=T+'/srvo';A=W+'/g';shutil.rmtree(W,ignore_errors=True);os.makedirs(A);subprocess.run(f'git -C {R} archive {REF} | tar x -C {A}',shell=True,check=True)
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8193),functools.partial(H,directory=W));threading.Thread(target=srv.serve_forever,daemon=True).start();B='http://127.0.0.1:8193/g/';err=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);c=b.new_context(viewport={'width':360,'height':780},device_scale_factor=2,has_touch=True,is_mobile=True,locale='fr-FR',timezone_id='Europe/Paris');g=c.new_page()
    g.on('pageerror',lambda e:err.append('EXC '+str(e)[:400]));g.on('response',lambda r:r.status>=400 and err.append(r.url[-70:]));att=g.wait_for_timeout;E=g.evaluate
    def S(x,**k):g.screenshot(path=T+f'/o-{x}.png',**k)
    def large():d=E("document.documentElement.scrollWidth-innerWidth");f=E("$('#choix').scrollWidth-$('#choix').clientWidth");assert d<=0 and f<=0,(d,f)
    def va(h):g.goto(B+h);att(400);large()
    def rayon(r):va('#/marche');g.click(f'[data-rayon="{r}"]');att(200);large()
    def touche(k):va('#/jardin');g.click('[data-tuile="%s"]'%E(f"JA.tuiles.findIndex(t=>t.r==='{k}')"));att(250);large()
    def trouver(n):E("""async n=>{for(const id of ['urtica-dioica','hedera-helix','bellis-perennis','plantago-lanceolata',...C.plantes.map(p=>p.id)]){if(D.size>=n)break;if(D.has(id))continue;const x={id,date:'2026-12-20',lieu:'',note:'',photo:null,maj:Date.now()};await tx('trouvailles','readwrite',s=>s.put(x));D.set(id,x)}offrir()}""",n)
    g.goto(B);g.wait_for_selector('.carte');trouver(9)
    # une ruche, un grand tonneau et un composteur achetes avant les seuils
    E("""async()=>{const n=Date.now(),q=(id,g)=>({id,seme:n,t:n,g,eau:n+3e8,n:0,soif:0,puc:n+9e9});Object.assign(JA,{pieces:9000,xpInit:1,revu:1,composteur:true,dechets:4,soins:{ruche:1},
      panier:{'urtica-dioica':[2,1,0,0],'bellis-perennis':[0,1,1,1],'plantago-lanceolata':[0,2,0,0]},panierG:{'bellis-perennis':1},recoltes:{'urtica-dioica':3,'bellis-perennis':3},meill:{'urtica-dioica':1,'bellis-perennis':3},
      tuiles:[['pelouse',0,0,'plantago-lanceolata'],['pelouse',1,0],['pelouse',2,0,'bellis-perennis'],['pelouse',0,1],['pelouse',1,1],['haie',2,1]].map(([s,x,y,id])=>({s,x,y,p:id?q(id,.5):null})),
      reserve:[{s:'tonneau',r:'grand',p:null,gel:n},{s:'machine',r:'composteur',p:null,gel:n}]});await garderJ()}""")
    G="JSON.stringify([JA.pieces,JA.graines,JA.panier,JA.panierG,JA.meill,JA.soins,JA.dechets,JA.composteur,JA.tuiles.map(t=>[t.s,t.x,t.y,t.p?.id]),JA.reserve.map(t=>[t.s,t.r]),D.size])"
    av=E(G);g.wait_for_function("navigator.serviceWorker.controller",timeout=60000);att(4000)
    for x in os.listdir(A):
        q=A+'/'+x;shutil.rmtree(q) if os.path.isdir(q) else os.remove(q)
    subprocess.run(f'cd {R} && tar c --exclude=.git --exclude=atelier . | tar x -C {A}',shell=True,check=True)
    E("navigator.serviceWorker.getRegistration().then(r=>r.update())");g.wait_for_selector('#bandeau .bouton:visible',timeout=120000);g.click('#bandeau .bouton');att(3500);g.wait_for_selector('#menu a')
    assert E(G)==av,(av,E(G));assert E("[JA.jeunes,JA.pepiniere,JA.cuisine]")==[{},False,False];print('mise a jour : rien de perdu',E("C.version"))
    # les seuils : 9, 10, 19, 20 plantes trouvees ; le bouton et le geste refusent tous les deux
    BT={'moyen':'[data-tonneau=moyen]','grand':'[data-tonneau=grand]','broyeur':'[data-machine=broyeur]','ruche':'[data-achat=ruche]','moulin':'[data-achat=moulin]','hotel':'[data-achat=hotel]','pepiniere':'[data-machine=pepiniere]','cuisine':'[data-machine=cuisine]','composteur':'[data-machine=composteur]'}
    assert E("SEUIL")=={'moyen':10,'composteur':10,'grand':20,'broyeur':20,'ruche':20,'moulin':20,'hotel':20,'pepiniere':20,'cuisine':20}
    def ouverts():
        o=set()
        for r,K in(('eau',('moyen','grand','broyeur')),('soins',('ruche','moulin','hotel','pepiniere','cuisine','composteur'))):
            rayon(r)
            for k in K:
                l=g.locator(BT[k]);assert l.count()==1,k;f=g.locator('.j-ferme',has=l).count()==1;assert f==l.is_disabled(),k
                if not f:o.add(k)
        return o
    E("JA.composteur=false");assert E("JA.pieces")==9000
    assert ouverts()==set();rayon('soins');S('marche-ferme',full_page=True);rayon('eau');S('eau-ferme',full_page=True)
    E("for(const k of['ruche','moulin','hotel'])gesteJardin({achat:k});for(const k of['moyen','grand'])gesteJardin({tonneau:k});for(const k in MACHINES)gesteJardin({machine:k})");assert E("JA.pieces===9000&&JA.reserve.length===2")
    trouver(10);assert ouverts()=={'moyen','composteur'};trouver(19);assert ouverts()=={'moyen','composteur'};trouver(20);assert ouverts()==set(BT)
    E("JA.composteur=true");rayon('soins');S('marche-ouvert',full_page=True);print('seuils ok')
    # le moulin : les plantes du vent seulement, a deux cases, sans cumul
    V="[valeur(P['plantago-lanceolata'],JA.tuiles.find(t=>t.p?.id==='plantago-lanceolata').p,JA.tuiles.findIndex(t=>t.p?.id==='plantago-lanceolata')),valeur(P['bellis-perennis'],JA.tuiles.find(t=>t.p?.id==='bellis-perennis').p,JA.tuiles.findIndex(t=>t.p?.id==='bellis-perennis'))]"
    a=E(V);g.click('[data-achat=moulin]');att(200);assert E("JA.pieces")==8740 and '520' in g.inner_text('[data-achat=moulin]');va('#/jardin');g.click('[data-tuile="1"]');att(200);S('poser');g.click('[data-abri=moulin]');att(300)
    d=E(V);assert abs(d[0]-a[0]*1.33)<=1 and d[1]==a[1],(a,d);assert E("pointsQ(P['plantago-lanceolata'],JA.tuiles[0].p,0).some(x=>x[1]==='Moulin à vent'&&x[0]===4)&&!pointsQ(P['bellis-perennis'],JA.tuiles[2].p,2).some(x=>x[1]==='Moulin à vent')")
    assert E("C.plantes.every(p=>ventee(p,0)===!!parVent(p)&&!(ventee(p,0)&&pollinisee(p,0)))")
    E("JA.tuiles[1].x=9");assert E(V)==a;E("JA.tuiles[1].x=1;JA.soins.moulin=3");rayon('soins');assert g.locator('[data-achat=moulin]').is_disabled() and 'Assez de moulins' in g.inner_text('[data-achat=moulin]');E("JA.soins.moulin=0")
    touche('moulin');assert '1 plante à portée' in g.inner_text('#choix');S('fiche-moulin');g.click('[data-range]');att(200);assert E("JA.soins.moulin===1&&!JA.tuiles.some(t=>t.r==='moulin')");g.click('[data-tuile="1"]');att(200);g.click('[data-abri=moulin]');att(200)
    g.click('[data-tuile="0"]');att(200);assert 'moulin' in g.inner_text('#choix');g.keyboard.press('Escape');print('moulin ok')
    # acheter et poser : la tuile est offerte
    def poser(k):
        rayon('soins');x=E("JA.pieces");g.click(BT[k]);att(200);assert E("JA.pieces")==x-600;g.click(f'[data-placer="machine:{k}"]');att(500);E("document.querySelector('.il-permis').click()");att(200);g.click('[data-fini]');att(500);assert E(f"JA.pieces==={x-600}&&!!JA.tuiles.find(t=>t.r==='{k}')")
    nt=E("nbTuiles()");poser('pepiniere');poser('cuisine');assert E("nbTuiles()")==nt
    # la pepiniere
    assert E("C.plantes.filter(p=>p.bout).every(p=>BOUT[p.bout])") and not E("P['bellis-perennis'].bout||P['plantago-lanceolata'].bout||''")
    touche('pepiniere');S('pepiniere');assert E("[...document.querySelectorAll('[data-pepdon]')].map(x=>x.dataset.pepdon)")==['urtica-dioica'];g.click('[data-pepdon]');att(200)
    assert E("JA.panier['urtica-dioica']")==[1,1,0,0] and g.locator('[data-pepprend]').is_disabled();S('pepiniere-pousse');f=E("machineDe('pepiniere').pep.fin-Date.now()");assert abs(f-E("delaiPep(P['urtica-dioica'])"))<9e3;g.keyboard.press('Escape')
    assert E("aFaire()")==0;g.reload();g.wait_for_selector('#menu a');att(500);assert E("machineDe('pepiniere').pep.id")=='urtica-dioica'
    # sous le voile et en reserve, elle attend
    r=E("""()=>{const t=machineDe('pepiniere'),n=Date.now(),f=t.pep.fin;JA.voile=n-5*JOUR;avancerTout();const v=Math.abs(t.pep.fin-f-5*JOUR)<5e3&&!pepPrete(t);JA.voile=0;t.pep.fin=f;return v}""");assert r
    r=E("""()=>{const t=machineDe('pepiniere'),f=t.pep.fin;ouvrirC();const c=machineDe('cuisine'),X=CH.T.filter(a=>a.t===t||a.t===c).map(a=>({...a}));CH.T=CH.T.filter(a=>a.t!==t&&a.t!==c);CH.R.push(t,c);const mis=appliquer();t.gel-=5*JOUR;const dort=mis&&!pepPrete(t);CH.R=CH.R.filter(a=>a!==t&&a!==c);CH.T.push(...X);const ok=appliquer();CH=null;const d=t.pep.fin-f;t.pep.fin=f;return dort&&ok&&Math.abs(d-5*JOUR)<5e3}""");assert r
    E("machineDe('pepiniere').pep.fin=Date.now()-1;garderJ();montrer(true)");att(300);n=[E("aFaire()"),g.locator('.tuile .badge.panier').count()];assert n==[1,1],(n,E("[JA.voile,JSON.stringify(JA.tuiles)]"));E("document.querySelector('.il-cadre').scrollIntoView({block:'center'})");att(3500);S('ilot');touche('pepiniere');S('pepiniere-prete');g.click('[data-pepprend]');att(200)
    assert E("JA.jeunes['urtica-dioica']===2&&!machineDe('pepiniere').pep") and g.locator('[data-pepdon]').count()==1;g.keyboard.press('Escape')
    gr=E("JA.graines['urtica-dioica']");i=E("JA.tuiles.findIndex(t=>!t.p&&!t.r&&P['urtica-dioica'].milieux.includes(t.s))");g.click(f'[data-tuile="{i}"]');att(200);S('planter');g.click('[data-jeune="urtica-dioica"]');att(300)
    assert E(f"JA.tuiles[{i}].p.id==='urtica-dioica'&&Math.abs(JA.tuiles[{i}].p.g-.35)<.01&&JA.jeunes['urtica-dioica']===1") and E("JA.graines['urtica-dioica']")==gr
    va('#/inventaire');g.fill('#iv-q','jeune plant');att(150);S('inventaire');assert g.locator('[data-ivjeune]').count()==1 and g.inner_text('.iv-l strong')=='1';g.click('[data-ivjeune]');att(200);large();S('fiche-jeune');g.keyboard.press('Escape');g.fill('#iv-q','');att(100);assert all(x in g.inner_text('#iv-liste') for x in('Pépinière','Cuisine','Moulin'))
    # une plante retiree du deck emporte ses jeunes plants et la pepiniere en cours
    assert E("""()=>{const s=structuredClone([JA.jeunes,JA.tuiles,JA.graines,JA.offerts,JA.reserve]),x=D.get('urtica-dioica');machineDe('pepiniere').pep={id:'urtica-dioica',fin:1};D.delete('urtica-dioica');retirerIntrus();const ok=!JA.jeunes['urtica-dioica']&&!machineDe('pepiniere').pep;D.set('urtica-dioica',x);[JA.jeunes,JA.tuiles,JA.graines,JA.offerts,JA.reserve]=s;garderJ();return ok}""");print('pepiniere ok')
    # la cuisine : comestibles seulement, prix selon la qualite, la geante et l'arbre ne bougent pas
    touche('cuisine');S('cuisine');L=E("[...document.querySelectorAll('[data-cuire]')].map(x=>x.dataset.cuire)");assert L and E("l=>l.every(x=>P[x.split(':')[0]].statut==='comestible')",L) and 'bellis-perennis:3' in L,L
    x=E("[JA.pieces,JA.gagnees,prixCuisine(P['bellis-perennis'],1),prixCuisine(P['bellis-perennis'],3)]");assert x[3]>x[2]>0,x;g.click('[data-cuire="bellis-perennis:3"]');att(200);assert E("[JA.pieces,JA.gagnees]")==[x[0]+x[3],x[1]+x[3]] and E("JA.panier['bellis-perennis']")==[0,1,1,0] and not g.locator('[data-cuire="bellis-perennis:3"]').count() and E("JA.panierG['bellis-perennis']===1&&JA.meill['bellis-perennis']===3")
    E("()=>{const p=C.plantes.find(p=>p.statut==='toxique');JA.panier[p.id]=[1,0,0,0];ouvrirCuisine(machineDe('cuisine'));if(document.querySelector(`[data-cuire^=\"${p.id}\"]`))throw Error('toxique en cuisine');delete JA.panier[p.id]}")
    E("for(const p of C.plantes.filter(p=>p.statut==='comestible').slice(0,30))JA.panier[p.id]=[11,12,13,14];ouvrirCuisine(machineDe('cuisine'))");att(300);large();S('cuisine-pleine');E("$('#choix').scrollTop=900;document.querySelectorAll('[data-cuire]')[40].click()");att(100);assert E("$('#choix').scrollTop")>800;print('cuisine ok')
    # effacer le jardin puis le rendre depuis une copie
    assert E("""async()=>{machineDe('pepiniere').pep={id:'urtica-dioica',fin:Date.now()+JOUR};JA.jeunes={'urtica-dioica':3};await garderJ();const s=structuredClone(JA),k=x=>JSON.stringify([x.jeunes,x.pepiniere,x.cuisine,x.panier,x.pieces,x.tuiles.map(t=>[t.s,t.r,t.pep?.id])]);JA=neufJ();await rendreJ([s],new Date().toISOString());return k(JA)===k(s)}""");print('restaure identique True')
    b.close()
print('erreurs',err)
