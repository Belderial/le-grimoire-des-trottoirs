"""Essai du quiz des plantes, des statues, de la couleur cachée dans les mini-jeux et de la progression. python3 essai_statues.py [commit d'avant]"""
import os;R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."));T=os.environ.get("GRIMOIRE_TMP","/tmp/grimoire");os.makedirs(T,exist_ok=True)
import http.server,threading,functools,shutil,subprocess,sys,atexit
from playwright.sync_api import sync_playwright
REF=sys.argv[1] if len(sys.argv)>1 else 'c0' ;REF=subprocess.run(['git','-C',R,'log','--format=%h','--grep=essai-23','-1'],capture_output=True,text=True).stdout.strip() if REF=='c0' else REF
W=T+'/srvs';A=W+'/g';shutil.rmtree(W,ignore_errors=True);os.makedirs(A);subprocess.run(f'git -C {R} archive {REF} | tar x -C {A}',shell=True,check=True)
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8153),functools.partial(H,directory=W));threading.Thread(target=srv.serve_forever,daemon=True).start();B='http://127.0.0.1:8153/g/';err=[];atexit.register(lambda:print('erreurs',err))
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);c=b.new_context(viewport={'width':360,'height':780},device_scale_factor=1.5,has_touch=True,is_mobile=True,locale='fr-FR',timezone_id='Europe/Paris');g=c.new_page()
    g.on('console',lambda m:m.type=='error' and err.append(m.text[:200]));g.on('response',lambda r:r.status>=400 and err.append(r.url[-70:]));g.on('pageerror',lambda e:err.append('EXC '+str(e)[:400]));att=g.wait_for_timeout;E=g.evaluate
    def S(x,**k):g.screenshot(path=T+f'/s-{x}.png',**k)
    def va(h):
        E(f"location.hash='{h}'");att(500);d=E("document.documentElement.scrollWidth-innerWidth");assert d<=0,(h,d)
    g.goto(B);g.wait_for_selector('.carte')
    E("""async()=>{const n=Date.now(),mk=(id,g)=>({id,seme:n,t:n,g,eau:n+30*HEURE,n:0,soif:0,puc:n+30*HEURE,comp:0});const j=k=>new Date(n-k*864e5).toISOString().slice(0,10);let i=0;
      for(const p of C.plantes.slice(0,34)){const e={id:p.id,date:j([0,1,1,3,8,9,9,10,12,15,16,18,24,25,33,34,36,41,44,50,58,61,63,64,70,71,72,73,80,81,82,90,95,99][i]),lieu:'',note:'',photo:null,maj:1};if(i%7==3)e.fois=[{k:'a'+i,date:j(i%2?0:7),lieu:'',note:'',photos:[]}];i++;await tx('trouvailles','readwrite',s=>s.put(e));D.set(p.id,e)}
      offrir();JA.pieces=3000;JA.tuiles[0].p=mk('viola-odorata',.4);JA.tuiles[1].p=mk('hedera-helix',1);JA.tuiles[2].p=mk('viola-odorata',.6);JA.meill={'arum-italicum':2};JA.recoltes={'arum-italicum':1};JA.panier={'arum-italicum':[0,0,1,0]};await garderJ()}""")
    X="JSON.stringify([JA.pieces,JA.tuiles,JA.meill,JA.graines,D.size,JA.recoltes].map(x=>x))";av=E(X)
    subprocess.run(f'cd {R} && tar c --exclude=.git . | tar x -C {A}',shell=True,check=True)
    E("navigator.serviceWorker.getRegistration().then(r=>r.update())");g.wait_for_selector('#bandeau .bouton:visible',timeout=120000);g.click('#bandeau .bouton');att(3500);g.wait_for_selector('#menu a')
    assert av==E(X),(av,E(X));print('mise a jour',E("[C.version,JA.branches]"))
    S('grimoire');att(3600);va('#/progression');S('progression',full_page=True);g.click('[data-pgpar=m]');att(300);S('mois',full_page=True);g.click('[data-pgk] >> nth=0');att(200);print('barre',g.locator('.feuille h2').nth(1).inner_text())
    print('semaines',E("""(()=>{const f=(d,n=1)=>({date:d,neuf:n});const L=[f('2026-12-21'),f('2026-12-27'),f('2026-12-28'),f('2026-12-29',0),f('2027-01-03'),f('2027-01-04')];return JSON.stringify([periodes('s',L,'2027-01-05').map(x=>[x.k,x.n,x.r]),periodes('m',L,'2027-01-05').map(x=>[x.k,x.n,x.r])])})()"""))
    # quiz d'une plante
    va('#/jardin');i=E("JA.tuiles.findIndex(t=>t.p?.id==='viola-odorata')");g.click(f'[data-tuile="{i}"]');att(300);S('fiche');q0=E("chancesQ(P['viola-odorata'],JA.tuiles[%d].p,%d)"%(i,i));g.click('[data-quizj]');att(300)
    for n in range(5):
        S(f'q{n}');faux=n in(1,3);g.evaluate("""faux=>{const l=[...document.querySelectorAll('[data-qj]')],bon=questionsJ(P['viola-odorata'])[essaiQ('viola-odorata').i].r,t=x=>x.querySelector('img')?.getAttribute('src')??x.textContent,k=l.findIndex(x=>t(x)===typo(bon)||t(x)===bon||x.innerHTML===typo(bon));if(k<0)throw Error('reponse absente '+bon);l[faux?(k+1)%l.length:k].click()}""",faux);att(200);S(f'q{n}b')
        if n==2: g.keyboard.press('Escape');att(200);g.click(f'[data-tuile="{i}"]');att(200);print('repris',g.inner_text('[data-quizj]').replace('\n',' '));g.click('[data-quizj]');att(200)
        else: g.click('[data-qsuite]');att(200)
    S('qfin');print('fin',g.inner_text('#choix').replace('\n',' '));g.click('[data-revenir]');att(200);assert g.locator('[data-quizj]').is_disabled();print('bonus',E("JA.tuiles.filter(t=>t.p?.id==='viola-odorata').map(t=>t.p.quiz)"),'chances',[round(x,3) for x in q0],E("chancesQ(P['viola-odorata'],JA.tuiles[%d].p,%d).map(x=>+x.toFixed(3))"%(i,i)));E("document.querySelector('.rc-chances').open=true");S('fiche2');g.keyboard.press('Escape')
    print('lendemain',E("(()=>{JA.quizP['viola-odorata'].j--;return essaiQ('viola-odorata').i})()"));print('plafond',E("(()=>{for(let k=0;k<30;k++)nourrirQ('viola-odorata',.4);return JA.tuiles.find(t=>t.p?.id==='viola-odorata').p.quiz})()"))
    print('questions de toutes',E("""(()=>{const m=[],s={};for(const p of C.plantes){const L=questionsJ(p);if(L.length!==5)m.push([p.id,L.length]);for(const c of L){const ch=c.ordre||[c.r,...c.f];if(!c.ordre&&(new Set(ch).size!==4)||!ch.includes(c.r))m.push([p.id,c.q,ch])}}return JSON.stringify(m.slice(0,8))})()"""))
    # statues : recolter le lierre complete la branche des Araliacees
    k=E("JA.tuiles.findIndex(t=>t.p?.id==='hedera-helix')");n=E("plantesB('Araliacées').length");g.click(f'[data-tuile="{k}"]');att(3700);print('branche',n,g.inner_text('#mot'),E("JSON.stringify(JA.branches)"))
    E("JA.meill['hedera-helix']=0;JA.branches['Araliacées']=0;onglet='statues'");va('#/marche');S('marche',full_page=True);t0=E("[nbTuiles(),prixTuile('mur')]");g.click('[data-statue="Araliacées"]');att(200);assert E("[nbTuiles(),prixTuile('mur')]")==t0;g.click('[data-placer="statue:Araliacées"]');att(400);S('tenue');E("document.querySelector('.il-permis').click()");att(200);g.click('[data-fini]');att(400);S('posee')
    E("JA.meill['hedera-helix']=2;garderJ();majBranche('Araliacées');majJardin()");att(200);z=E("JA.tuiles.findIndex(t=>t.st)");S('argent');g.click(f'[data-tuile="{z}"]');att(200);S('statue');print('statue',g.inner_text('#choix').replace('\n',' '));g.keyboard.press('Escape');assert E("possede().filter(t=>t.st).length")==1
    print('diagonale',E("[interdit(grille([{s:'mur',x:0,y:0},{s:'pelouse',x:1,y:0}]),'trottoir',1,1),interdit(grille([{s:'mur',x:0,y:0},{s:'pelouse',x:1,y:0},{s:'pelouse',x:2,y:0}]),'trottoir',2,1)]"))
    # couleurs cachees
    va('#/jeu/echoppe');E("document.querySelector('[data-jouer]').click()");att(900);E("(()=>{const c=PJ.clients[0],d=criteres().find(x=>x.k==='c:jaune');c.d=d;c.r=999;fileJ()})()");att(100);S('echoppe');assert E("getComputedStyle(document.querySelector('.etal .mini img')).visibility")=='hidden';E("PJ.clients[0].d=criteres()[0];fileJ()");assert E("getComputedStyle(document.querySelector('.etal .mini img')).visibility")=='visible';g.click('[data-quitter]');att(300);S('quit')
    va('#/jeux');va('#/jeu/averse');E("""(()=>{let t;for(let i=0;i<80&&!t;i++)t=lesTris().find(x=>x.t==='c');if(!t)throw Error('pas de tri');document.querySelector('[data-jouer]').click();PJ.tris=[t,t,t];PJ.m=-1;PJ.t=t;manche()})()""");att(300);E("document.querySelectorAll('[data-lever]').forEach(x=>x.click())");att(1300);S('averse');print('averse',E("[!!document.querySelector('.chute.sans-image')]"))
    g.click('[data-quitter]');att(300);va('#/jeux');va('#/jeu/faussaire');E("document.querySelector('[data-jouer]').click()");att(500);E("for(let i=0;i<200&&!PJ.et.some(e=>e.k==='coul');i++)tourF()");att(150);S('faussaire');assert g.locator('.herbier .cachee').count()==1;E('jugerF(PJ.et.findIndex(e=>!e.faux))');att(200);assert g.locator('.herbier img').count()==1
    # mode testeur : statues de toutes les couleurs
    g.click('[data-suite]');g.click('[data-quitter]');att(300);va('#/jardin');E("entrerTest()");att(3000);g.wait_for_selector('.ile');E("""location.hash='#/jardin/construire'""");att(500);E("for(const[i,[x,y]]of[[4,0],[4,2],[-1,0],[-1,1]].entries()){CH.pris=CH.R.find(t=>t.st);poserC(x,y)}");att(300);S('test-res');g.click('[data-fini]');att(4000);S('test');va('#/marche');E("onglet='statues';montrer(true)");att(300);S('test-marche');va('#/progression');va('#/recoltes');S('test-arbre',full_page=True);g.click('#te-bande button');att(2500);assert not E('TEST')
    b.close()
