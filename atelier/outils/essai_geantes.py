"""Essai des récoltes géantes, du composteur et des talents de l'essai-39. Part de la version en ligne avec une progression, met à jour, joue, sauvegarde et restaure. python3 essai_geantes.py [commit]"""
import os;R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."));T=os.environ.get("GRIMOIRE_TMP","/tmp/grimoire");os.makedirs(T,exist_ok=True)
import http.server,threading,functools,shutil,subprocess,sys
from playwright.sync_api import sync_playwright
REF=sys.argv[1] if len(sys.argv)>1 else 'HEAD'
W=T+'/srvg';A=W+'/g';shutil.rmtree(W,ignore_errors=True);os.makedirs(A);subprocess.run(f'git -C {R} archive {REF} | tar x -C {A}',shell=True,check=True)
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8153),functools.partial(H,directory=W));threading.Thread(target=srv.serve_forever,daemon=True).start();B='http://127.0.0.1:8153/g/';err=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);c=b.new_context(viewport={'width':360,'height':780},device_scale_factor=2,has_touch=True,is_mobile=True,locale='fr-FR',timezone_id='Europe/Paris',accept_downloads=True);g=c.new_page()
    g.on('console',lambda m:m.type=='error' and err.append(m.text[:200]));g.on('pageerror',lambda e:err.append('EXC '+str(e)[:400]));g.on('response',lambda r:r.status>=400 and err.append(r.url[-70:]));att=g.wait_for_timeout;E=g.evaluate
    def S(x,**k):g.screenshot(path=T+f'/g-{x}.png',**k)
    def va(h):
        g.goto(B+h);att(450);d=E("document.documentElement.scrollWidth-innerWidth");assert d<=0,(h,d)
    g.goto(B);g.wait_for_selector('.carte')
    E("""async()=>{for(const id of['bellis-perennis','hedera-helix','urtica-dioica','viola-odorata']){const x={id,date:'2026-12-20',lieu:'',note:'',photo:null,maj:Date.now()};await tx('trouvailles','readwrite',s=>s.put(x));D.set(id,x)}
      offrir();const n=Date.now();Object.assign(JA,{pieces:5000,dechets:3,xpInit:1,xp:{main:130,sagesse:50,ruse:300,vigueur:45,agilite:120},pts:{ruse:2,vigueur:3},badges:[{t:'x',p:9,q:1}],revu:1,perso:{nom:'Test',voie:'ruse',look:NEUF(),porte:{tete:'foulard'},cree:1},objets:['foulard'],recoltes:{'urtica-dioica':3},panier:{'urtica-dioica':[1,2,0,0]},meill:{'urtica-dioica':1},
        tuiles:[['mur',0,0,'hedera-helix'],['mur',1,0,'hedera-helix'],['mur',2,0,'hedera-helix'],['mur',2,1,'hedera-helix'],['trottoir',1,1],['pelouse',0,2,'bellis-perennis'],['pelouse',1,2,'bellis-perennis'],['pelouse',0,3,'bellis-perennis'],['pelouse',1,3,'bellis-perennis'],['pelouse',2,3,'bellis-perennis'],['pelouse',2,2,'urtica-dioica']].map(([s,x,y,id],i)=>({s,x,y,p:id?{id,seme:n,t:n,g:.5+i*.02,eau:n+30*HEURE,n:0,soif:0,puc:n+9*JOUR}:null}))});await garderJ()}""")
    G="JSON.stringify([JA.pieces,JA.xp,JA.pts,JA.perso,JA.objets,JA.recoltes,JA.panier,JA.meill,JA.dechets,JA.graines,JA.tuiles.map(t=>[t.s,t.x,t.y,t.p&&t.p.id,t.p&&t.p.seme])].concat(Object.keys({vigueur:1,ruse:1,agilite:1,main:1,sagesse:1}).map(talent)))"
    # avant la version 11, les talents comptaient sur vingt : chaque point en vaut cinq
    vieux=E('JA.v')<11;G2=G.replace('JA.pts,','').split('].concat(')[0]+'])';TA="Object.keys({vigueur:1,ruse:1,agilite:1,main:1,sagesse:1}).map(talent)"
    av=E(G);av2=E(G2);ta=E(TA);g.wait_for_function("navigator.serviceWorker.controller",timeout=60000);att(5000)
    for x in os.listdir(A):
        q=A+'/'+x;shutil.rmtree(q) if os.path.isdir(q) else os.remove(q)
    subprocess.run(f'cd {R} && tar c --exclude=.git --exclude=atelier . | tar x -C {A}',shell=True,check=True)
    E("navigator.serviceWorker.getRegistration().then(r=>r.update())");g.wait_for_selector('#bandeau .bouton:visible',timeout=120000);g.click('#bandeau .bouton');att(3500);g.wait_for_selector('#menu a')
    assert E(G2)==av2 and all(y>=5*x for x,y in zip(ta,E(TA))) if vieux else E(G)==av,(av,E(G));assert E("[JA.composteur,JA.compost,Object.keys(JA.geants).length].join()")=='false,0,0';print('progression et talents gardes',E("C.version"))
    # quels groupes : deux carres ne comptent pas s'il manque un coin, le mur suit un angle
    va('#/jardin');assert E("possiblesG().map(cleG).join('|')")=='0,0 1,0 2,0 2,1|0,2 0,3 1,2 1,3',E("possiblesG().map(cleG)")
    formes=E("""()=>{const T=JA.tuiles,n=Date.now(),essai=L=>{JA.tuiles=L.map(([x,y])=>({s:'mur',x,y,p:{id:'hedera-helix',g:.5,t:n,eau:n+9e7}}));return possiblesG().length};const r={ligne:essai([[0,0],[1,0],[2,0],[3,0]]),zigzag:essai([[0,0],[1,0],[1,1],[2,1]]),angle:essai([[0,0],[0,1],[0,2],[1,2]]),te:essai([[0,0],[1,0],[2,0],[1,1]]),trois:essai([[0,0],[1,0],[2,0]]),cinq:essai([[0,0],[1,0],[2,0],[3,0],[4,0]])};JA.tuiles=T;return r}""")
    assert formes=={'ligne':1,'zigzag':1,'angle':1,'te':0,'trois':0,'cinq':2},formes;print('formes',formes)
    S('possible');assert g.locator('.gj-signe').count()==2
    # tenter le carre, puis les murets depuis la fiche d'une plante
    g.click('[data-tenter="0,2 0,3 1,2 1,3"]');att(300);S('tenter');g.click('[data-cloture]');att(400);g.click('[data-tuile="0"]');att(300);S('fiche');g.click('#choix [data-geante]');att(300);g.click('[data-cloture]');att(3500);S('clotures')
    assert E("document.querySelectorAll('.gj-essai').length")==2 and E("document.querySelectorAll('.gj-devant').length")==5,E("document.querySelectorAll('.gj-devant').length")
    i="JA.tuiles.findIndex(t=>t.x===0&&t.y===2)";base=E(f"chanceG(essaiG(JA.tuiles[{i}]))")
    # composteur : une ortie et un dechet, la moins belle d'abord, trois composts au plus
    va('#/marche');g.click('[data-rayon=soins]');att(200);S('marche');assert g.locator('[data-machine=composteur]').is_disabled();E("SEUIL.composteur=0;montrer(true)");g.click('[data-machine=composteur]');att(200);assert E("JA.pieces")==4400 and g.locator('[data-mcomposter]').count()==0;g.click('[data-placer="machine:composteur"]');att(500);E("document.querySelector('.il-permis').click()");att(200);g.click('[data-fini]');att(500);g.click('[data-tuile="%s"]'%E("JA.tuiles.findIndex(t=>t.r==='composteur')"));att(300);S('composteur');g.click('[data-mcomposter]');att(200);assert E("JSON.stringify([JA.panier['urtica-dioica'],JA.dechets,JA.compost,JA.meill['urtica-dioica'],JA.recoltes['urtica-dioica']])")=='[[0,2,0,0],2,1,1,3]'
    for _ in range(2):g.click('[data-mcomposter]');att(150)
    assert g.locator('[data-mcomposter]').is_disabled();g.keyboard.press('Escape');E("JA.compost=5;garderJ()");va('#/jardin');g.click('[data-essaig] >> nth=1');att(300)
    for k in range(3):g.click('[data-compostg]');att(250)
    assert g.locator('[data-compostg]').is_disabled();S('essai');ch=E(f"chanceG(essaiG(JA.tuiles[{i}]))");assert abs(ch-base-.18)<1e-9 and E("JA.compost")==2;print('chances',base,ch)
    # l'entretien compte : soif, pucerons, soins, talent
    d=E("""i=>{const L=essaiG(JA.tuiles[i]),c=()=>Math.round(chanceG(L)*1000)/10,r=[c()],q=L[0].p;q.soif=1;r.push(c());q.soif=0;q.inf=1;r.push(c());q.inf=0;q.fert=1;r.push(c());q.fert=0;const x=JA.xp.vigueur;JA.xp.vigueur=9999;r.push(c());JA.xp.vigueur=x;return r}""",E(i));print('soins',d);assert d[1]<d[0] and d[2]<d[0]<d[3]<d[4]
    g.click('#choix [data-fermer]');att(200)
    # mures en partie : elles attendent, rien ne se recolte
    E(f"JA.tuiles[{i}].p.g=1;garderJ();majJardin()");att(200);n=E("[JA.pieces,aFaire()]");assert g.locator('[data-recolter]').is_disabled();g.click(f'[data-tuile="{E(i)}"]');att(300);assert g.locator('#choix [data-abandon]').count()==1;g.keyboard.press('Escape');assert E("[JA.pieces,aFaire()]")==n
    # reussite : trois fois les pieces, quatre plantes au panier
    E("window.R0=Math.random;JA.tuiles.forEach(t=>{if(t.p&&t.s==='pelouse'&&t.x<2)t.p.g=1});majJardin();Math.random=()=>0");a=E("[JA.pieces,JA.dechets,(JA.panier['bellis-perennis']||[]).reduce((a,b)=>a+b,0)]");att(200);S('mures');g.click('[data-recolter]');att(1500);S('geante');z=E("[JA.pieces,JA.dechets,(JA.panier['bellis-perennis']||[]).reduce((a,b)=>a+b,0),JA.geants['bellis-perennis'],membresG(0).length,JA.tuiles.filter(t=>t.p?.geant).length]");print('reussite',a,z);assert z[1]==a[1]+4 and z[2]==a[2] and E("JA.panierG['bellis-perennis']")==1 and E("JA.meill['bellis-perennis']")>=0 and z[3]==1 and z[5]==4
    g.click('#choix [data-fermer]');att(200);geante=z[0]-a[0]-25
    # echec sur les murets : quatre recoltes ordinaires
    E("JA.tuiles.forEach(t=>{if(t.s==='mur')t.p.g=1});majJardin();Math.random=()=>.99");a=E("[JA.pieces,JA.dechets]");v=E("JA.tuiles.filter(t=>t.s==='mur').map(t=>valeur(P['hedera-helix'],t.p,JA.tuiles.indexOf(t))).reduce((a,b)=>a+b,0)");g.click('[data-essaig]');att(500);S('echec');z=E("[JA.pieces,JA.dechets,JA.panier['hedera-helix'].reduce((a,b)=>a+b,0),JA.geants['hedera-helix']||0,JA.tuiles.filter(t=>t.p?.geant).length]");print('echec',a,z,v,g.inner_text('#mot'));assert z[1]==a[1]+4 and z[2]==4 and z[3]==0 and z[4]==0 and 'pas de géante' in g.inner_text('#mot')
    E("Math.random=R0");x=E("(()=>{const p=P['bellis-perennis'];return valeur(p,{n:0},0)})()");assert geante>3*4*x*.7*.9,(geante,x)
    # annulations : arracher, mourir, repiquer, bouger la tuile ; un retour arriere garde tout
    def poser():
        E("""()=>{const n=Date.now(),T=JA.tuiles.filter(t=>t.s==='pelouse'&&t.x<2);T.forEach(t=>{t.p={id:'bellis-perennis',seme:n,t:n,g:.5,eau:n+30*HEURE,n:0,soif:0,puc:n+9*JOUR,geant:{id:77,x:t.x,y:t.y,c:1}}});garderJ();majJardin()}""");att(100);assert E("!!essaiG(membresG(77)[0])")
    reste="JA.tuiles.concat(JA.reserve).filter(t=>t.p?.geant).length"
    poser();E(f"JA.tuiles[{i}].p=null;majJardin()");assert E(reste)==0;att(900);assert 'annulé' in g.inner_text('#mot')
    poser();E(f"JA.tuiles[{i}].p.mort=1;majJardin()");assert E(reste)==0
    poser();g.click(f'[data-tuile="{E(i)}"]');att(250);g.click('#choix [data-bouge]');att(300);S('repiquer');g.click('dialog[open] .bouton:has-text("Déplacer")');att(300);l=E("JA.tuiles.findIndex(t=>!t.p&&t.s==='pelouse')");
    if l<0:E("repiquage=null;majJardin()");l=-1
    if l>=0:g.click(f'[data-tuile="{l}"]');att(300);assert E(reste)==0
    poser();va('#/jardin/construire');E("toucherC(CH.T.findIndex(a=>a.x===0&&a.y===3))");att(200);S('construire');g.click('[data-ranger]');att(300);assert E("JA.reserve.length")==1;g.click('[data-defaire]');att(300);g.click('[data-fini]');att(500);assert E(reste)==4,'retour arriere'
    va('#/jardin/construire');E("toucherC(CH.T.findIndex(a=>a.x===0&&a.y===3))");g.click('[data-ranger]');att(300);g.click('[data-fini]');att(600);assert E(reste)==0;print('annulations ok')
    E("JA.tuiles.push({...JA.reserve.pop(),x:0,y:3});JA.tuiles.at(-1).p=null;JA.tuiles.sort(parPlace);garderJ()");poser()
    # talents : leurs effets, et plus rien dans les mini-jeux
    t=E("""()=>{const q={n:0},p=P['bellis-perennis'],u=JA.tuiles.find(t=>t.p),m=()=>[valeur(p,{n:0},0),+boitJ(u).toFixed(2),Math.round(10*baseQ(p,q,0))/10],o=JA.xp,t=JA.pts;JA.pts={};JA.xp={};const a=m();JA.pts={vigueur:100,ruse:100,agilite:100,main:100,sagesse:100};const b=m();let n=0;for(let i=0;i<3000;i++){const c={s:'pelouse',x:99,y:99,p:{id:'bellis-perennis',t:Date.now()-HEURE,g:.1,eau:Date.now()+JOUR,puc:Date.now()-1-i*977}};avancer(c,Date.now(),-1);if(c.p.inf)n++}JA.xp=o;JA.pts=t;return[a,b,n/3000]}""");print('talents a 0 puis a 20',t);assert abs(t[1][0]/t[0][0]-1.2)<.05 and abs(t[1][1]/t[0][1]-.85)<.01 and abs(t[1][2]-t[0][2]-5.7)<.11 and .65<t[2]<.75
    va('#/perso');S('perso',full_page=True);va('#/recoltes');S('arbre',full_page=True);assert g.locator('#arbre path[fill="url(#rc-arc-a)"]').count()==1;va('#/recoltes/panier');S('panier',full_page=True);assert g.inner_text('.rc-geant b')=='Pâquerette géante';g.click('[data-filtreq="4"]');att(200);assert g.locator('.rc-panier button').count()==1;S('geant');g.click('.rc-panier [data-feuille="bellis-perennis"]');att(300);S('recolte');g.keyboard.press('Escape')
    # sauvegarde et restauration, essai en cours compris
    va('#/sauvegarde');F="JSON.stringify([JA.geants,JA.panierG,JA.compost,JA.composteur,JA.tuiles.map(t=>t.p?.geant),JA.pts,JA.xp])";x=E(F)
    with g.expect_download() as d:g.click('[data-sauver]')
    d.value.save_as(T+'/g.zip');E("tx('jeu','readwrite',x=>x.clear())");g.reload();g.wait_for_selector('#menu a');att(500);va('#/sauvegarde')
    with g.expect_file_chooser() as f:g.click('[data-restaurer]')
    f.value.set_files(T+'/g.zip');att(1500);print('restaure identique',E(F)==x);assert E("!!essaiG(membresG(77)[0])")
    b.close()
print('erreurs',err)
