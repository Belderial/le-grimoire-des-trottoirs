"""Essai des medailles apres un retrait. Part de la version en ligne avec une medaille de trop, met a jour, puis retire une trouvaille a la main. python3 essai_medailles.py [commit]"""
import os;R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."));T=os.environ.get("GRIMOIRE_TMP","/tmp/grimoire");os.makedirs(T,exist_ok=True)
import http.server,threading,functools,shutil,subprocess,sys
from playwright.sync_api import sync_playwright
REF=sys.argv[1] if len(sys.argv)>1 else 'HEAD'
W=T+'/srvm';A=W+'/g';shutil.rmtree(W,ignore_errors=True);os.makedirs(A);subprocess.run(f'git -C {R} archive {REF} | tar x -C {A}',shell=True,check=True)
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8163),functools.partial(H,directory=W));threading.Thread(target=srv.serve_forever,daemon=True).start();B='http://127.0.0.1:8163/g/';err=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_context(viewport={'width':360,'height':780},has_touch=True,is_mobile=True).new_page()
    g.on('pageerror',lambda e:err.append('EXC '+str(e)[:400]));E=g.evaluate;att=g.wait_for_timeout
    g.goto(B);g.wait_for_selector('.carte')
    # trois plantes, trois couleurs. Arc-en-ciel est de trop, Passe-muraille aussi ; Premiere page et la medaille inconnue restent.
    E("""async()=>{const ph=await(await fetch('img/photos/bellis-perennis.webp')).blob();
      for(const id of['hedera-helix','urtica-urens','medicago-arabica']){const x={id,date:'2026-12-20',lieu:'',note:'',photo:ph,maj:1};await tx('trouvailles','readwrite',s=>s.put(x));D.set(id,x)}
      offrir();Object.assign(JA,{pieces:321,perso:{nom:'Test',voie:'ruse',look:NEUF(),porte:{},cree:1},pts:{ruse:4},badges:[['Premier sortilège',1],['Arc-en-ciel',2],['Première page',1],['Bonne mémoire',2],['Belle récolte',2],['x',1]].map(([t,p],i)=>({t,p,q:i+1}))});await garderJ()}""")
    g.wait_for_function("navigator.serviceWorker.controller",timeout=60000);att(6000)
    for x in os.listdir(A):
        q=A+'/'+x;shutil.rmtree(q) if os.path.isdir(q) else os.remove(q)
    subprocess.run(f'cd {R} && tar c --exclude=.git --exclude=atelier . | tar x -C {A}',shell=True,check=True)
    E("navigator.serviceWorker.getRegistration().then(r=>r.update())");g.wait_for_selector('#bandeau .bouton:visible',timeout=120000);g.click('#bandeau .bouton');att(3500);g.wait_for_selector('#menu a')
    M="JA.badges.map(b=>b.t)";m=E(M);print('apres mise a jour',m)
    assert 'Arc-en-ciel' not in m and all(x in m for x in('Premier sortilège','Première page','Bonne mémoire','Belle récolte','x')),m
    assert E("[JA.pieces<=321,JA.pts.ruse,JA.revu,D.size]")==[True,20,1,3]
    assert E("JA.badges.find(b=>b.t==='Premier sortilège').q")==1
    # deux plantes de plus : gagnee pour de vrai, puis l'erreur est retiree a la main
    E("""async()=>{const L=finds(D.get('hedera-helix'));for(const id of['viola-odorata','papaver-rhoeas'])await garderT(id,L.map(f=>({...f,k:id})));badges()}""")
    assert 'Arc-en-ciel' in E(M)
    g.goto(B+'#/carte/viola-odorata');att(500);g.click('[data-tmodif]');g.wait_for_selector('#boite[open]');g.click('[data-retirer]');g.click('#choix [data-oui]');att(1000)
    print('retrait :',g.inner_text('#mot'));E("(async()=>{await garderT('papaver-rhoeas',finds(D.get('papaver-rhoeas')))})()")
    g.goto(B+'#/carte/papaver-rhoeas');att(500);g.click('[data-tmodif]');g.wait_for_selector('#boite[open]');g.click('[data-retirer]');g.click('#choix [data-oui]');att(1000)
    assert 'Arc-en-ciel' not in E(M) and E("D.size")==3;g.reload();g.wait_for_selector('#menu a');att(800);assert 'Arc-en-ciel' not in E(M)
    g.goto(B+'#/quetes');att(500);t=g.locator('.quete',has_text='Arc-en-ciel').inner_text();print(t.replace('\n',' | '));assert '3 sur 5' in t;g.locator('.quete',has_text='Arc-en-ciel').scroll_into_view_if_needed();g.screenshot(path=T+'/quetes.png')
    # points deja places au-dela des medailles restantes : expliques, pas repris
    E("JA.pts={ruse:60};garderJ()");g.goto(B+'#/perso');att(500);E("ouvrirPoints()");att(300);d=E("document.querySelector('dialog[open]').innerText");assert 'les remboursent' in d,d;assert E("JA.pts.ruse")==60
    g.screenshot(path=T+'/points.png');b.close()
assert not err,err
print('erreurs []')
