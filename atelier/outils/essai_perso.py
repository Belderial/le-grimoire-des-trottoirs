"""Essai du personnage, de la preparation, des corrections, du bilan et de la seance de quiz du jour. Part de la version en ligne avec un jardin, puis met a jour. python3 essai_perso.py [commit]"""
import os;R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."));T=os.environ.get("GRIMOIRE_TMP","/tmp/grimoire");os.makedirs(T,exist_ok=True)
import http.server,threading,functools,shutil,subprocess,sys
from playwright.sync_api import sync_playwright
REF=sys.argv[1] if len(sys.argv)>1 else 'HEAD'
W=T+'/srvp';A=W+'/g';shutil.rmtree(W,ignore_errors=True);os.makedirs(A);subprocess.run(f'git -C {R} archive {REF} | tar x -C {A}',shell=True,check=True)
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8144),functools.partial(H,directory=W));threading.Thread(target=srv.serve_forever,daemon=True).start();B='http://127.0.0.1:8144/g/';err=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);c=b.new_context(viewport={'width':393,'height':800},device_scale_factor=1.5,has_touch=True,is_mobile=True,locale='fr-FR',timezone_id='Europe/Paris',accept_downloads=True);g=c.new_page()
    g.on('console',lambda m:m.type=='error' and err.append(m.text[:200]));g.on('pageerror',lambda e:err.append('EXC '+str(e)[:400]));att=g.wait_for_timeout;E=g.evaluate
    def S(x):g.screenshot(path=T+f'/p-{x}.png')
    def bord():
        d=E("document.documentElement.scrollWidth-innerWidth");assert d<=0,(g.url,d)
    def va(h):g.goto(B+h);att(450);bord()
    g.goto(B);g.wait_for_selector('.carte')
    E("""async()=>{for(const id of['viola-odorata','taraxacum-officinale','hedera-helix','urtica-dioica','bellis-perennis','arum-italicum']){const x={id,date:'2026-12-20',lieu:'',note:'',photo:new Blob(['x'],{type:'image/jpeg'}),maj:Date.now()-5*864e5};await tx('trouvailles','readwrite',s=>s.put(x));D.set(id,x)}
      for(const id of['parties','feuilles','deux'])await marquer(id,true);offrir();JA.pieces=700;JA.recoltes={'viola-odorata':4,'arum-italicum':2,'urtica-dioica':3};JA.graines={'viola-odorata':2};JA.tuiles.push({s:'haie',p:null});await garderJ()}""")
    g.wait_for_function("navigator.serviceWorker.controller",timeout=60000);att(5000)
    for x in os.listdir(A):
        q=A+'/'+x;shutil.rmtree(q) if os.path.isdir(q) else os.remove(q)
    subprocess.run(f'cd {R} && tar c --exclude=.git --exclude=atelier . | tar x -C {A}',shell=True,check=True)
    E("navigator.serviceWorker.getRegistration().then(r=>r.update())");g.wait_for_selector('#bandeau .bouton:visible',timeout=120000);g.click('#bandeau .bouton');att(3500);g.wait_for_selector('#menu a')
    print('apres mise a jour',E("[C.version,D.size,JA.pieces,JA.tuiles.length,LU.size,JSON.stringify(JA.recoltes),JSON.stringify(JA.xp),JSON.stringify(JA.quiz)]"))
    g.click('#menu a:last-child');att(500);S('creer');bord();E("scrollTo(0,520)");att(200);S('creer2');E("scrollTo(0,1150)");att(200);S('creer3')
    g.click('[data-naitre]');att(300);g.fill('#pznom','Mélisse');g.click('[data-allure=coupe][data-v=nattes]');g.click('[data-allure=visage][data-v=lunettes]');assert g.input_value('#pznom')=='Mélisse'
    g.click('[data-naitre]');att(300);g.click('[data-voie=ruse]');g.click('[data-naitre]');att(700);print('ne',E("[location.hash,JA.perso.nom,JA.perso.look.coupe,libresP(),JA.badges.map(b=>b.t).join()]"));S('perso');bord()
    n=E("libresP()");k=E("lotP('main')");g.click('[data-talent=main]');att(200);assert k>0 and E("libresP()")==n-k and E("talent('main')")>=1
    E("scrollTo(0,760)");att(300);S('perso2');g.click('[data-place=tete]');att(300);S('objets');av_=E('JA.pieces');g.click('[data-objet=foulard]');att(300);assert E("porte('foulard')&&JA.pieces")==av_-120
    # le merle : soixante jours, une graine par jour, toujours dans la liste du marche
    m=E("""()=>{const o=structuredClone(JA),s={};JA.objets.push('merle');JA.perso.porte={...JA.perso.porte,ami:'merle'};if(!porte('merle'))return 'pas porte';JA.graines={};
      for(let i=0;i<60;i++){JA.merle='';merleJ();merleJ()}const n=Object.values(JA.graines).reduce((a,b)=>a+b,0),k=Object.keys(JA.graines);
      const marche=[...new DOMParser().parseFromString(listeGraines(),'text/html').querySelectorAll('[data-graine]')].map(b=>b.dataset.graine);
      JA.graines=o.graines;JA.objets=o.objets;JA.perso=o.perso;JA.merle=o.merle;garderJ();return [n,k.length>1||D.size<2,k.every(i=>D.has(i)&&marche.includes(i))]}""");assert m==[60,True,True],m;print('merle ok')
    assert E("questionsDe('noms').map(q=>q.id).join()")=='b:noms:b' and not E("C.plantes.some(p=>questionsJ(p).some(q=>/latin/i.test(q.q)||q.r===p.latin))")
    # tous les objets portes, une tenue apres l'autre
    E("""()=>{const d=document.createElement('div');d.id='galerie';d.style.cssText='position:fixed;inset:0;z-index:99;background:#b9c3e6;display:grid;grid-template-columns:repeat(8,1fr);gap:4px;align-content:start';const K=Object.keys(OBJETS),par=t=>K.filter(k=>OBJETS[k].t===t);d.innerHTML=Array.from({length:24},(_,i)=>{const L={peau:i%6,iris:i%5,coupe:Object.keys(COUPES)[i%8],crin:i%10,visage:Object.keys(VISAGES)[i%5],tenue:Object.keys(TENUES)[i%4],etoffe:(i*3)%8},pick=(t,n)=>i<8?null:par(t)[(i+n)%(par(t).length)];return avatar(L,{tete:pick('tete',0),dos:pick('dos',0),main:pick('main',0),cou:pick('cou',0),ami:pick('ami',0)})}).join('')+K.map(objetSeul).join('');document.body.append(d)}""");g.set_viewport_size({'width':1100,'height':1000});att(300);S('galerie');E("document.querySelector('#galerie').remove()");g.set_viewport_size({'width':393,'height':800})
    va('#/jardin');S('jardin');va('#/quetes');S('quetes');print('volet garde',g.get_attribute('#menu a:last-child','href'))
    # quiz manque
    va('#/quiz');S('quiz');print('avant',E("JA.pieces"));E("JA.quiz.vu=jourN()-1;verifierQuiz()");att(1500);S('manque');print('un jour',E("JA.pieces"),g.inner_text('#bandeau'));E("JA.quiz.vu=jourN()-9;JA.quiz.fait=0;verifierQuiz()");print('neuf jours',E("JA.pieces"));E("JA.voile=1;JA.quiz.vu=jourN()-5;verifierQuiz();JA.voile=0");print('sous le voile',E("JA.pieces"))
    va('#/quiz/botanique');E("async()=>{while(!SE.fin){classer(3)}}");print('seance',E("[SE.total,JA.quiz.fait===jourN(),JA.pieces]"));E("JA.quiz.vu=jourN()-0;verifierQuiz()");va('#/quiz');S('quizfait')
    # les cinq jeux
    for k in ('averse','echoppe','carre','jumelles','faussaire'):
        if k=='carre':E("MIN_J.carre=0") # de fausses trouvailles donneraient des medailles
        va('#/jeu/'+k);E("document.querySelector('.pz-regles').open=false;document.querySelector('.pz-prep').scrollIntoView()");att(500);S('prep-'+k);t=E("document.querySelector('.pz-prep').textContent");l=g.locator('.pz-prep a[href^="#/"]').first
        if l.count():
            l.click();att(400);g.go_back();att(500);assert E("document.querySelector('.pz-prep').textContent")==t,k
        E("document.querySelector('[data-jouer]').click()");att(500)
        fautes=0
        for i in range(60):
            if not E("!!PJ"):break
            if g.locator('.rideau-m').count():g.click('.rideau-m');att(300)
            if k=='averse':
                E("PJ.c&&!PJ.bloc&&envoyer(1-PJ.it[1])")
            elif k=='echoppe':
                E("(()=>{const c=PJ.clients[PJ.actif];if(c&&!PJ.bloc){c.r=.01}})()")
            elif k=='carre':
                # Avec six cartes, il peut rester moins de trois mauvaises réponses.
                E('()=>{if(PJ.bloc)return;const i=PJ.cases.findIndex(c=>c.p&&!c.oui&&!c.e);caseC(i>=0?i:PJ.cases.findIndex(c=>c.oui&&!c.e))}')
            elif k=='jumelles':
                E("!PJ.bloc&&jugerJ(PJ.haut.find(p=>p!==PJ.c).id)")
            else:E("!PJ.bloc&&jugerF(PJ.et.findIndex(e=>!e.faux))")
            att(1100)
            if g.locator('[data-suite]').count():
                if not fautes:S('faute-'+k)
                fautes+=1;v=E("PJ.vies");att(1500);assert E("!!PJ&&!!document.querySelector('[data-suite]')");g.locator('[data-suite]').first.click();att(250)
        att(500);print(k,'fautes',fautes,E("[location.hash,BILAN.L.length,BILAN.net]"));bord()
        S('bilan-'+k);g.locator('[data-lire]').first.click();att(500);h=E("location.hash");g.go_back();att(500);assert E("location.hash==='#/bilan'&&BILAN.vus.length===1&&document.querySelectorAll('[data-lire]').length===BILAN.L.length"),(k,h)
        g.click('[data-rejouer]');att(400);assert E("location.hash")=='#/jeu/'+k
    va('#/bilan');S('bilan2')
    # sauvegarde et restauration du personnage
    va('#/sauvegarde')
    with g.expect_download() as d:g.click('[data-sauver]')
    d.value.save_as(T+'/p.zip');av=E("JSON.stringify([JA.perso,JA.objets,JA.badges,JA.pts,JA.xp])");E("(async()=>{await tx('jeu','readwrite',x=>x.clear())})()");g.reload();g.wait_for_selector('#menu a');att(600);assert E("!JA.perso");va('#/sauvegarde')
    with g.expect_file_chooser() as f:g.click('[data-restaurer]')
    f.value.set_files(T+'/p.zip');att(1200);print('restaure',E("JSON.stringify([JA.perso,JA.objets,JA.badges,JA.pts,JA.xp])")==av,E("JA.quiz.vu===jourN()"))
    print('effets',E("(()=>{JA.pts={vigueur:100,ruse:100,agilite:100,main:100,sagesse:100};const a=Object.keys(TALENTS).map(talent);return[a,perteJour(1000)]})()"));b.close()
print('erreurs',err)
