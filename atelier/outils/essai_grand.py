"""Un jardin sans limite (essai-58). Part de la version en ligne avec 40 sols, met à jour, achète et pose le 41e, recharge, monte à 400, mesure, sauvegarde et restaure. python3 essai_grand.py [commit]"""
import os;R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."));T=os.environ.get("GRIMOIRE_TMP","/tmp/grimoire");os.makedirs(T,exist_ok=True)
import http.server,threading,functools,shutil,subprocess,sys
from playwright.sync_api import sync_playwright
REF=sys.argv[1] if len(sys.argv)>1 else 'HEAD'
W=T+'/srvn';A=W+'/g';shutil.rmtree(W,ignore_errors=True);os.makedirs(A);subprocess.run(f'git -C {R} archive {REF} | tar x -C {A}',shell=True,check=True)
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8183),functools.partial(H,directory=W));threading.Thread(target=srv.serve_forever,daemon=True).start();B='http://127.0.0.1:8183/g/';err=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);c=b.new_context(viewport={'width':360,'height':780},device_scale_factor=2,has_touch=True,is_mobile=True,locale='fr-FR',timezone_id='Europe/Paris',accept_downloads=True);g=c.new_page()
    g.on('console',lambda m:m.type=='error' and err.append(m.text[:200]));g.on('pageerror',lambda e:err.append('EXC '+str(e)[:400]));g.on('response',lambda r:r.status>=400 and err.append(r.url[-70:]));att=g.wait_for_timeout;E=g.evaluate
    def S(x,**k):g.screenshot(path=T+f'/n-{x}.png',**k)
    def va(h):
        g.goto(B+h);att(450);d=E("document.documentElement.scrollWidth-innerWidth");assert d<=0,(h,d)
    g.goto(B);g.wait_for_selector('.carte')
    # 40 sols en prés et haies, semés, comme une vraie partie arrivée au bout de l'ancienne limite
    E("""async()=>{for(const id of['bellis-perennis','hedera-helix','urtica-dioica']){const x={id,date:'2026-12-20',lieu:'',note:'',photo:null,maj:Date.now()};await tx('trouvailles','readwrite',s=>s.put(x));D.set(id,x)}
      offrir();const n=Date.now();Object.assign(JA,{pieces:50000,xpInit:1,revu:1,perso:{nom:'Test',voie:'ruse',look:NEUF(),porte:{},cree:1},tuiles:Array.from({length:40},(_,i)=>({s:'pelouse',x:i%7,y:Math.floor(i/7),p:{id:'bellis-perennis',seme:n,t:n,g:.5,eau:n+30*HEURE,n:0,soif:0,puc:n+9*JOUR}}))});await garderJ()}""")
    G="JSON.stringify([JA.pieces,JA.graines,JA.tuiles.map(t=>[t.s,t.x,t.y,t.p&&[t.p.id,t.p.g>0,t.p.n]])])"
    av=E(G);g.wait_for_function("navigator.serviceWorker.controller",timeout=60000);att(5000)
    for x in os.listdir(A):
        q=A+'/'+x;shutil.rmtree(q) if os.path.isdir(q) else os.remove(q)
    subprocess.run(f'cd {R} && tar c --exclude=.git --exclude=atelier . | tar x -C {A}',shell=True,check=True)
    E("navigator.serviceWorker.getRegistration().then(r=>r.update())");g.wait_for_selector('#bandeau .bouton:visible',timeout=120000);g.click('#bandeau .bouton');att(3500);g.wait_for_selector('#menu a')
    assert E(G)==av;print('mise a jour : rien de perdu',E("C.version"))
    # le 41e, par les boutons
    va('#/marche');g.click('[data-rayon="tuiles"]');att(300);S('marche');px=E("[JA.pieces,prixTuile('pelouse')]")
    g.click('[data-tuileneuve="pelouse"]');att(300);assert E("nbTuiles()")==41 and E("JA.pieces")==px[0]-px[1];g.click('[data-placer="pelouse"]');att(500);E("document.querySelector('.il-permis').click()");att(300);S('pose');g.click('[data-fini]');att(500)
    assert E("JA.tuiles.length")==41;g.reload();g.wait_for_selector('#menu a');att(800);assert E("JA.tuiles.length")==41;print('41e sol garde')
    # 400 sols : plus de la moitié semée, toutes les pages du jardin tiennent
    E("""async()=>{const n=Date.now();JA.tuiles=Array.from({length:400},(_,i)=>({s:'pelouse',x:i%20,y:Math.floor(i/20),p:i%3?{id:i%2?'bellis-perennis':'urtica-dioica',seme:n,t:n,g:(i%10)/10,eau:n+(i%4?30:5)*HEURE,n:0,soif:0,puc:n+9*JOUR}:null}));await garderJ()}""")
    g.reload();g.wait_for_selector('#menu a');va('#/jardin');assert g.locator('[data-tuile]').count()==400
    ms=E("""()=>{const d=f=>{const t=performance.now();f();return Math.round(performance.now()-t)},r={majJardin:d(majJardin),redessiner:d(redessiner),aFaire:d(aFaire)};ouvrirC();r.plan=d(()=>fautes(CH.T));CH=null;return r}""")
    print('400 sols, ms',ms);assert max(ms.values())<1500,ms
    S('400');g.click('[data-zoom]');att(400);S('400-loin');va('#/jardin/construire');E("CH.pris=CH.T[0].t;majC()");att(300);S('400-plan');va('#/marche');g.click('[data-rayon="tuiles"]');att(200);assert not g.locator('[data-tuileneuve="pelouse"]').is_disabled()
    va('#/sauvegarde');x=E(G)
    with g.expect_download() as d:g.click('[data-sauver]')
    d.value.save_as(T+'/n.zip');E("tx('jeu','readwrite',x=>x.clear())");g.reload();g.wait_for_selector('#menu a');att(500);va('#/sauvegarde')
    with g.expect_file_chooser() as f:g.click('[data-restaurer]')
    f.value.set_files(T+'/n.zip');att(1500);print('restaure identique',E(G)==x)
    b.close()
print('erreurs',err);assert not err
