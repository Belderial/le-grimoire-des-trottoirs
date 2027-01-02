"""Essai de l'îlot, du mode construction, du mode testeur et des fiches qui glissent. Part d'une version d'avant l'îlot avec un jardin planté. python3 essai_ilot.py [commit]"""
import os;R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."));T=os.environ.get("GRIMOIRE_TMP","/tmp/grimoire");os.makedirs(T,exist_ok=True)
import http.server,threading,functools,shutil,subprocess,sys,json
from playwright.sync_api import sync_playwright
REF=sys.argv[1] if len(sys.argv)>1 else '6a2189a'
W=T+'/srvi';A=W+'/g';shutil.rmtree(W,ignore_errors=True);os.makedirs(A);subprocess.run(f'git -C {R} archive {REF} | tar x -C {A}',shell=True,check=True)
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8151),functools.partial(H,directory=W));threading.Thread(target=srv.serve_forever,daemon=True).start();B='http://127.0.0.1:8151/g/';err=[]
import atexit;atexit.register(lambda:err and print('ERR',err))
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);c=b.new_context(viewport={'width':393,'height':851},device_scale_factor=1.5,has_touch=True,is_mobile=True,locale='fr-FR',timezone_id='Europe/Paris');g=c.new_page();cdp=c.new_cdp_session(g)
    g.on('console',lambda m:m.type=='error' and err.append(m.text[:200]));g.on('response',lambda r:r.status>=400 and err.append(r.url[-70:]));g.on('pageerror',lambda e:err.append('EXC '+str(e)[:400]));att=g.wait_for_timeout;E=g.evaluate
    def S(x,**k):g.screenshot(path=T+f'/i-{x}.png',**k)
    def va(h):
        E(f"location.hash='{h}'");att(500);d=E("document.documentElement.scrollWidth-innerWidth");assert d<=0,(h,d)
    def glisse(x,y0,y1,n=8):
        cdp.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':x,'y':y0}]})
        for i in range(1,n+1): cdp.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':x,'y':y0+(y1-y0)*i/n}]});att(16)
        cdp.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]});att(400)
    g.goto(B);g.wait_for_selector('.carte')
    g.wait_for_function('navigator.serviceWorker.controller',timeout=120000)
    E("""async()=>{const n=Date.now();for(const id of['viola-odorata','bellis-perennis','urtica-dioica','arum-italicum','parietaria-judaica','hedera-helix','plantago-major','taraxacum-officinale']){const e={id,date:'2026-11-02',lieu:'Au bord du canal',note:'',photo:null,maj:1};await tx('trouvailles','readwrite',s=>s.put(e));D.set(id,e)}
      offrir();JA.pieces=1234;JA.gagnees=2000;const mk=(id,g)=>({id,seme:n,t:n,g,eau:n+30*HEURE,n:1,soif:0,puc:n+99*JOUR});
      JA.tuiles=[['trottoir','viola-odorata',.4],['pelouse','bellis-perennis',1],['trottoir','urtica-dioica',.7],['pelouse'],['sous-bois','arum-italicum',.5],['trottoir'],['mur','parietaria-judaica',.3],['haie','hedera-helix',.2],['eau'],['sous-bois'],['trottoir','plantago-major',.9],['trottoir'],['pelouse','taraxacum-officinale',.5],['mur']].map(([s,id,g])=>({s,p:id?mk(id,g):null}));JA.tuiles[3].r='ruche';await garderJ()}""")
    P_="JSON.stringify(JA.tuiles.filter(t=>t.p).map(t=>[t.s,t.p.id,+t.p.g.toFixed(2),Math.round(t.p.eau/6e4)]).sort())"
    av=E("[JA.pieces,JA.tuiles.length,D.size]"),E(P_)
    subprocess.run(f'cd {R} && tar c --exclude=.git . | tar x -C {A}',shell=True,check=True)
    E("navigator.serviceWorker.getRegistration().then(r=>r.update())");g.wait_for_selector('#bandeau .bouton:visible',timeout=120000);g.click('#bandeau .bouton');att(3500);g.wait_for_selector('#menu a')
    ap=E("[JA.pieces,JA.tuiles.filter(t=>1).length+JA.reserve.length,D.size]"),E(P_);print('avant',av[0],'apres',ap[0],E("[JA.v,JA.reserve.length,JA.ilot,C.version]"));assert av[1]==ap[1],(av[1],ap[1]);assert E("fautes(JA.tuiles).length")==0;assert E("JA.tuiles.some(t=>t.r)")
    print('badge guides',E("document.querySelector('#menu a[href=\"#/guides\"] .point')?.textContent"));assert E("document.querySelector('#menu a[href=\"#/guides\"] .point')?.textContent")=='1'
    va('#/jardin');att(500);S('message');g.click('#choix [data-fermer]');att(200);S('jardin',full_page=True)
    E("marquer('toucher',true)");att(300);assert not E("document.querySelector('#menu a[href=\"#/guides\"] .point')")
    # regles, une par une
    print('regles',E("""()=>{const M=l=>grille(l.map(([s,x,y])=>({s,x,y}))),q=(l,s,x,y)=>interdit(M(l),s,x,y)?'non':'oui';return{
      isolee:q([['pelouse',0,0]],'pelouse',2,0),diagonale:q([['pelouse',0,0]],'pelouse',1,1),bloc:q([['mur',0,0],['mur',1,0],['mur',0,1]],'mur',1,1),ligne:q([['mur',0,0],['mur',1,0]],'mur',2,0),anneau:q([['mur',0,0],['mur',1,0],['mur',2,0],['mur',0,1],['pelouse',1,1],['mur',2,1],['mur',0,2],['mur',1,2]],'mur',2,2),
      trottoirSeul:q([['pelouse',0,0]],'trottoir',1,0),trottoirMur:q([['mur',0,0]],'trottoir',1,0),trottoirCoin:q([['mur',0,0],['pelouse',1,0]],'trottoir',1,1),trottoirTrottoir:q([['mur',0,0],['trottoir',1,0]],'trottoir',2,0),boisMur:q([['mur',0,0]],'sous-bois',1,0),boisTrottoir:q([['mur',0,0],['trottoir',1,0],['pelouse',2,1]],'sous-bois',2,0),boisPre:q([['pelouse',0,0]],'sous-bois',1,0),boisMare:q([['eau',0,0]],'sous-bois',1,0),murBois:q([['sous-bois',0,0]],'mur',1,0)}}"""))
    # jardins de toutes sortes : aucun ne perd une tuile, tous sont permis
    print('dispositions',E("""()=>{let n=0,pire=0,r=0,F=0;const K=Object.keys(SOLS);for(let k=0;k<1500;k++){const L=Array.from({length:4+Math.random()*37|0},()=>({s:K[Math.random()**(1+k%3)*6|0],p:null})),m=L.length,x=disposer(L);if(x.T.length+x.R.length!==m+x.plus)n++;if(fautes(x.T).length)F++;r+=x.R.length;pire=Math.max(pire,x.plus)}return{perdues:n,interdites:F,reserve:r,murets_offerts_max:pire}}"""))
    # fiche : glisser vers le bas la ferme, un petit geste non, et la page ne bouge pas
    i=E("JA.tuiles.findIndex(t=>t.p?.id==='viola-odorata')");g.click(f'[data-tuile="{i}"]');att(300);S('fiche');y=E("document.querySelector('#choix').getBoundingClientRect().top");glisse(200,y+40,y+70,12);assert E("document.querySelector('#choix').open");glisse(200,y+40,y+330);assert not E("document.querySelector('#choix').open"),'la fiche ne se ferme pas';print('glisser ferme la fiche')
    # construction, au doigt
    n0=E("JA.tuiles.length");E("JA.pieces=1000");va('#/marche');E("onglet='tuiles';montrer(true)");att(200)
    for s in('mur','pelouse','pelouse'): g.click(f'[data-tuileneuve={s}]');att(150)
    S('marche',full_page=True);assert E("JA.reserve.length")==3;g.click('[data-placer=mur]');att(500);S('tenue',full_page=True)
    print('cases',E("[document.querySelectorAll('.il-permis').length,document.querySelectorAll('.il-interdit').length]"));E("document.querySelector('.il-permis').scrollIntoView({block:'center',inline:'center'})");att(150);g.click('.il-permis >> nth=0');att(300);assert E("JA.tuiles.length")==n0+1;print('posee',E("JA.reserve.length"))
    # une plante dont la tuile peut partir sans rien casser
    print('choisie',E("window.QUI=CH.T.find(a=>a.t.p&&!fautes(CH.T.filter(b=>b!==a)).length).t.p.id"))
    k=E("CH.T.findIndex(a=>a.t.p?.id===window.QUI)");av=E("(({id,g})=>[id,+g.toFixed(2)])(JA.tuiles.find(t=>t.p?.id===window.QUI).p)")
    E(f"toucherC({k})");att(100);S('tenue2');g.click('[data-ranger]');att(300);S('rangee');print('rangee',E("JA.reserve.filter(t=>t.p).map(t=>[t.p.id,!!t.gel]).join()"));assert E("vivantes()")==E("JA.tuiles.filter(t=>t.p).length")
    E("JA.reserve.find(t=>t.p).gel-=20*JOUR;{const t=JA.reserve.find(t=>t.p);for(const c of['seme','t','eau','puc'])t.p[c]-=20*JOUR}");g.click('.il-reserve button:has(img)');att(200);E("document.querySelector('.il-permis').click()");att(300);x=E("(()=>{const t=JA.tuiles.find(t=>t.p?.id===window.QUI);return[t.p.id,+t.p.g.toFixed(2),!!t.p.mort,t.gel||0,humide(t)>.5]})()");print('vingt jours en reserve',av,x);assert x[:2]==av and not x[2] and x[4]
    # au hasard : mille gestes, jamais une tuile perdue ni un jardin interdit
    print('au hasard',E("""()=>{const tot=()=>JA.tuiles.length+JA.reserve.length,pl_=()=>possede().filter(t=>t.p).length,a=tot(),q=pl_(),m=document.querySelector('#mot');let refusT=0,faux=0;for(let i=0;i<1000;i++){const r=Math.random();
      if(r<.45)toucherC(Math.random()*CH.T.length|0);else if(r<.75){const l=[...document.querySelectorAll('.il-case')];if(l.length)l[Math.random()*l.length|0].click()}else if(r<.85&&CH.R.length)gesteIlot({reserve:Math.random()*CH.R.length|0});else if(r<.92)gesteIlot({ranger:''});else gesteIlot({defaire:''});
      if(tot()!==a||pl_()!==q)refusT++;if(fautes(JA.tuiles).length)faux++;if(CH.T.length+CH.R.length!==a)refusT++}ouvrirC();majC();return{pertes:refusT,interdits:faux,plan:fautes(CH.T).length}}"""))
    g.click('[data-fini]');att(400);assert E("location.hash")=='#/jardin' and not E("!!CH");S('fini',full_page=True)
    g.click('[data-zoom]');att(200);S('loin');g.click('[data-zoom]')
    g.go_back();att(300);print('retour',E("location.hash"))
    va('#/jardin');g.reload();g.wait_for_selector('.ile');assert E("fautes(JA.tuiles).length")==0
    # mode testeur
    E("garderJ()");att(300);vrai="(async()=>{const b=await ouvrirB('grimoire-trottoirs'),r={};for(const s of b.objectStoreNames)r[s]=await new Promise(o=>{const q=b.transaction(s).objectStore(s).getAll();q.onsuccess=()=>o(q.result)});b.close();for(const j of r.jeu)delete j.vu;return JSON.stringify([r.jeu,r.trouvailles.map(e=>({...e,photo:0})),r.lus,r.revisions,Object.keys(localStorage).filter(k=>!/essai|testeur/.test(k)).sort().map(k=>[k,localStorage[k]])])})()"
    a0=E(vrai);g.click('[data-testeur]');att(200);S('entrer');g.click('#choix [data-oui]');att(2500);g.wait_for_selector('.ile');att(600);S('test');print('test',E("[TEST,JA.pieces,D.size,LU.size,JA.reserve.length,JA.tuiles.length,fautes(JA.tuiles).length,JA.perso.nom,JA.objets.length]"))
    for h in('#/','#/perso','#/quetes','#/recoltes','#/marche','#/sauvegarde','#/guides','#/quiz','#/jeux','#/carte/viola-odorata'): va(h);S('t-'+h[2:].replace('/','-'))
    va('#/jardin/construire');S('test-c');E("""()=>{const pose=(s,x,y)=>{const i=CH.R.findIndex(t=>t.s===s&&!t.p);CH.pris=CH.R[i];poserC(x,y)};for(const[s,x,y]of[['mur',0,2],['mur',0,3],['mur',1,3],['mur',2,3],['sous-bois',4,2],['sous-bois',4,3],['eau',5,1],['eau',5,2],['eau',5,0],['pelouse',4,0],['haie',3,-1],['haie',4,-1],['pelouse',2,-1],['pelouse',-1,0],['pelouse',-1,1],['pelouse',-1,2],['pelouse',3,3],['sous-bois',3,4],['pelouse',5,3]])pose(s,x,y)}""");att(300);S('test-c2',full_page=True);print('pose',E("CH.T.length"));g.click('[data-fini]');att(300);E("""()=>{JA.tuiles.forEach((t,i)=>{if(t.p||t.r||t.st)return;const id=Object.keys(JA.graines).filter(x=>P[x].milieux.includes(t.s)).sort((a,b)=>JA.graines[b]-JA.graines[a])[0];if(id)semer(i,id)});majJardin()}""");att(400);E("JA.tuiles.forEach((t,i)=>{if(t.p){t.p.g=[.05,.2,.5,.8,1][i%5]}});majJardin()");att(300);S('grand',full_page=True);g.click('[data-zoom]');att(200);S('grand-loin',full_page=True);g.click('[data-zoom]')
    a1=E(vrai);assert a0==a1,'la vraie partie a bouge'
    g.click('#te-bande button');att(2500);g.wait_for_selector('.ile');a2=E(vrai);print('sortie',E("[TEST,JA.pieces,D.size,JA.tuiles.length]"),'identique',a0==a2);
    if a0!=a2:
        for u,v in zip(json.loads(a0),json.loads(a2)):
            if u!=v: print(str(u)[:1500],'\n',str(v)[:1500])
    b.close()
print('erreurs',err)
