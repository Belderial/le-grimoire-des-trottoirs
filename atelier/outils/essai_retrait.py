"""Une plante retiree du deck quitte le jardin, la loupe de laiton est remboursee, le chat noir, le lot des mini-jeux, la barre du jardin, la liste rapide et la reprise. Part de l'essai-55, le dernier avec la loupe. python3 essai_retrait.py [commit]"""
import os;R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."));T=os.environ.get("GRIMOIRE_TMP","/tmp/grimoire");os.makedirs(T,exist_ok=True)
import http.server,threading,functools,shutil,subprocess,sys
from playwright.sync_api import sync_playwright
REF=sys.argv[1] if len(sys.argv)>1 else 'HEAD'
W=T+'/srvr';A=W+'/g';shutil.rmtree(W,ignore_errors=True);os.makedirs(A);subprocess.run(f'git -C {R} archive {REF} | tar x -C {A}',shell=True,check=True)
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8171),functools.partial(H,directory=W));threading.Thread(target=srv.serve_forever,daemon=True).start();B='http://127.0.0.1:8171/g/';err=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_context(viewport={'width':390,'height':844},has_touch=True,is_mobile=True).new_page()
    g.on('pageerror',lambda e:err.append('EXC '+str(e)[:400]));E=g.evaluate;att=g.wait_for_timeout
    va=lambda h:(E("h=>location.hash=h",h),att(450))
    g.goto(B);g.wait_for_selector('.carte')
    # Partie d'avant : trois trouvailles, et une violette semee par erreur, sans sa carte, sur l'ilot, en reserve et en graines.
    E("""async()=>{const ph=await(await fetch('img/photos/bellis-perennis.webp')).blob(),n=Date.now(),mk=id=>({id,seme:n,t:n,g:.5,eau:n+20*HEURE,n:1,soif:0,puc:n+9*JOUR});
      for(const id of['hedera-helix','bellis-perennis','taraxacum-officinale']){const x={id,date:'2026-12-20',lieu:'',note:'',photo:ph,maj:1};await tx('trouvailles','readwrite',s=>s.put(x));D.set(id,x)}
      offrir();JA.offerts.push('viola-odorata');JA.graines['viola-odorata']=3;JA.tuiles[1].p=mk('viola-odorata');JA.tuiles[2].p=mk('bellis-perennis');JA.reserve.push({s:'trottoir',p:mk('viola-odorata'),gel:n});
      Object.assign(JA,{pieces:1000,xpInit:1,revu:1,xp:{sagesse:13},objets:['verre','chat'],perso:{nom:'Test',voie:'ruse',look:NEUF(),porte:{main:'verre',ami:'chat'},cree:1}});JA.quiz.vu=JA.lect.vu=jourN();await garderJ()}""")
    g.wait_for_function("navigator.serviceWorker.controller",timeout=60000);att(6000)
    for x in os.listdir(A):
        q=A+'/'+x;shutil.rmtree(q) if os.path.isdir(q) else os.remove(q)
    subprocess.run(f'cd {R} && tar c --exclude=.git --exclude=atelier . | tar x -C {A}',shell=True,check=True)
    E("navigator.serviceWorker.getRegistration().then(r=>r.update())");g.wait_for_selector('#bandeau .bouton:visible',timeout=120000);g.click('#bandeau .bouton');att(3500);g.wait_for_selector('#menu a')
    assert E("[JA.v,JA.pieces,JA.objets.join(),JA.perso.porte.main,JA.perso.porte.ami]")==[8,1480,'chat',None,'chat']
    PROPRE="![...JA.tuiles,...JA.reserve].some(t=>t.p?.id==='viola-odorata')&&!JA.graines['viola-odorata']&&!JA.offerts.includes('viola-odorata')"
    assert E(PROPRE) and E("JA.tuiles[2].p.id==='bellis-perennis'&&JA.graines['hedera-helix']===1&&JA.reserve.length===1&&D.size===3")
    g.reload();g.wait_for_selector('#menu a');att(500);assert E("JA.pieces")==1480 and E(PROPRE)
    # retrouvee : un sachet neuf. Semee, puis retiree a la main : plus rien.
    E("""async()=>{await garderT('viola-odorata',finds(D.get('hedera-helix')).map(f=>({...f,k:'v'})));offrir()}""");assert E("JA.graines['viola-odorata']")==1
    E("JA.graines['viola-odorata']=2;semer(1,'viola-odorata')");assert E("JA.tuiles[1].p.id")=='viola-odorata'
    va('#/carte/viola-odorata');g.click('[data-tmodif]');g.wait_for_selector('#boite[open]');g.click('[data-retirer]');assert 'quitteront aussi ton jardin' in g.inner_text('#choix');g.click('#choix [data-oui]');att(900);assert E(PROPRE) and E("D.size===3&&JA.tuiles[2].p.id==='bellis-perennis'")
    # recolte : plus de prime
    E("JA.tuiles[2].p.g=1;JA.recoltes={};JA.pieces=0");v=E("valeur(P['bellis-perennis'],JA.tuiles[2].p,2)");r=E("recolter(2)");att(200);assert 0<r<=round(v*3) and 'première' not in g.inner_text('#mot'),(v,r)
    # chat noir : statues seulement
    assert E("(()=>{const n='Violacées',a=prixStatue(n),q=perteJour(1000);JA.perso.porte.ami=null;const b=prixStatue(n),r=perteJour(1000);JA.perso.porte.ami='chat';return a===Math.round(b*.75)&&q===r})()")
    va('#/perso');t=g.inner_text('.pz-talents');assert 'par tes récoltes' in t;g.locator('.pz-talents').scroll_into_view_if_needed();g.screenshot(path=T+'/talents.png')
    for k in('main','ami'):E(f"ouvrirPlace('{k}')");att(300);t=g.inner_text('#choix');g.screenshot(path=f'{T}/objets-{k}.png');assert 'Loupe' not in t and (k=='main' or 'statues coûtent 25' in t),t;E("$('#choix').close()")
    # la barre touche le menu, en haut comme en bas de page, sur trois ecrans
    for w,h in((360,640),(390,844),(412,1000)):
        g.set_viewport_size({'width':w,'height':h});va('#/jardin')
        for y in(0,99999):
            E("y=>scrollTo(0,y)",y);att(150);e=E("$('#menu').getBoundingClientRect().top-$('.joutils').getBoundingClientRect().bottom");assert -1.5<=e<=0,(w,h,y,e);g.screenshot(path=f'{T}/barre-{h}-{y}.png')
    assert not g.locator('[data-semer]').count();g.set_viewport_size({'width':390,'height':844})
    # mini-jeu : le lot seul pendant la partie, multiplie a la fin
    va('#/jeu/faussaire');g.click('[data-jouer]');att(300);E("JA.pieces=0;PJ.brut=20;PJ.lot=10;majBarre()");assert g.inner_text('.jbar .lot').strip()=='10';g.screenshot(path=T+'/partie.png')
    E("PJ.fautes.set('x',{nom:'x',texte:'x',href:'#/carte/hedera-helix'});finir(true)");att(300);t=g.inner_text('.bilan');assert '10 pièces ×2 = 20' in t.replace('\u00a0',' ') and '+20' in t and E("JA.pieces")==20,t;g.screenshot(path=T+'/bilan.png')
    # la liste des raretes : sans figer la page, et elle se ferme comme les autres
    va('#/');E("scrollTo(0,9000)");att(600);y=E("scrollY");OUV="(()=>{[...document.querySelectorAll('.colle button')].filter(e=>e.getBoundingClientRect().bottom>0)[0].click();return $('#choix').open&&!$('#choix').matches(':modal')&&getComputedStyle(document.documentElement).overflowY!=='hidden'})()"
    assert E(OUV);att(300);g.screenshot(path=T+'/raretes.png');g.mouse.click(195,30);att(200);assert not E("$('#choix').open") and E("$('#fondchoix').hidden") and abs(E("scrollY")-y)<3
    assert E(OUV);g.keyboard.press('Escape');att(200);assert not E("$('#choix').open") and E("$('#fondchoix').hidden")
    assert E(OUV);g.locator('#choix [data-v="2"]').click();att(400);assert abs(E("document.querySelectorAll('#liste .rang')[2].getBoundingClientRect().top"))<4 and E("document.querySelectorAll('.grille .carte').length===C.plantes.length")
    # reprise : arret force par le telephone, simule en rendant l'image que pagehide efface
    va('#/');E("scrollTo(0,12000)");att(700)
    for h in('#/','#/jardin','#/perso'):
        if h!='#/':va(h)
        y=E("scrollY");s=E("()=>{Object.defineProperty(document,'hidden',{value:true,configurable:true});document.dispatchEvent(new Event('visibilitychange'));return sessionStorage.getItem('grimoire-reprise')}");assert s,h
        E("s=>localStorage.setItem('zz',s)",s);g.add_init_script("if(localStorage.zz){sessionStorage.setItem('grimoire-reprise',localStorage.zz);delete localStorage.zz;document.addEventListener('DOMContentLoaded',()=>{window.VU=[!document.querySelector('.attente'),!!document.querySelector('#menu a'),scrollY]})}")
        g.reload();g.wait_for_function("JA&&ici");att(500);v=E("VU");print('reprise',h,len(s),v,E("scrollY"));assert v[0] and v[1] and abs(v[2]-y)<3 and abs(E("scrollY")-y)<3 and E("REPRIS===null")
    # une fermeture normale ne laisse rien
    assert E("sessionStorage.getItem('grimoire-reprise')") is None
    b.close()
assert not err,err
print('erreurs []')
