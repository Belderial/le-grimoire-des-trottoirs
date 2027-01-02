"""Essai de la pluie et des soins à 360 px. python3 atelier/outils/essai_pluie.py [commit essai-25]"""
import functools, http.server, os, shutil, subprocess, sys, tempfile, threading
from pathlib import Path
from playwright.sync_api import sync_playwright

R=Path(__file__).resolve().parents[2]
REF=sys.argv[1] if len(sys.argv)>1 else '35646d5'
D=Path(tempfile.mkdtemp(prefix='essai-pluie-'))
print('Captures',D)
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
    def end_headers(self):
        self.send_header('Cache-Control','no-store')
        super().end_headers()

with tempfile.TemporaryDirectory() as w, sync_playwright() as pw:
    with subprocess.Popen(['git','-C',str(R),'archive',REF],stdout=subprocess.PIPE) as archive:
        subprocess.run(['tar','-x','-C',w],stdin=archive.stdout,check=True)
        assert not archive.wait()
    srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=w))
    threading.Thread(target=srv.serve_forever,daemon=True).start()
    url='http://127.0.0.1:%s/'%srv.server_port
    b=pw.chromium.launch(executable_path=os.getenv('CHROME') or (shutil.which('google-chrome') or None))
    params=dict(viewport={'width':360,'height':760},is_mobile=True,has_touch=True,locale='fr-FR',timezone_id='Europe/Paris')
    erreurs=[]
    def ouvrir():
        page=b.new_page(**params)
        page.set_default_timeout(10000)
        page.on('pageerror',lambda e:erreurs.append(str(e)))
        page.on('response',lambda r:r.status>=400 and erreurs.append(r.url))
        page.goto(url)
        page.wait_for_selector('.carte')
        return page
    g=ouvrir()
    E=g.evaluate
    def aller(route):
        E('r=>location.hash=r','#/'+route)
        g.wait_for_timeout(300)
    def photo(n):
        g.wait_for_timeout(250)
        assert E("document.documentElement.scrollWidth<=innerWidth"),n
        assert E("[...document.querySelectorAll('dialog[open]')].every(d=>d.scrollWidth<=d.clientWidth)"),n
        g.screenshot(path=D/(n+'.png'),full_page=not E("!!document.querySelector('dialog[open]')"))
    def clic(selecteur):
        g.click(selecteur)
        g.wait_for_timeout(100)
    assert E('C.version')=='essai-25'
    g.wait_for_function('navigator.serviceWorker.controller',timeout=60000)
    E("""async()=>{
      const n=Date.now(),photo=await(await fetch('img/photos/hedera-helix.webp')).blob();
      await garderT('hedera-helix',[{k:'unique',date:'2026-12-29',lieu:'Essai',note:'Note',photos:[photo]}]);await garderT('bellis-perennis',[{k:'paquerette',date:'2026-12-29',lieu:'Essai',note:'',photos:[photo]}]);
      offrir();JA.pieces=8500;JA.gagnees=8400;JA.ton={niv:3,eau:900,t:n};JA.soins={compost:3};
      JA.tuiles[2].p={id:'bellis-perennis',seme:n,t:n,g:.6,eau:n+27*HEURE,n:1,comp:1,puc:n+JOUR};
      JA.reserve.push({s:'haie',gel:n,p:{...JA.tuiles[2].p,id:'hedera-helix'}});
      JA.jeux.averse={n:17};JA.panier={'bellis-perennis':[1,1,1,0]};JA.meill={'bellis-perennis':2};
      await garderJ()
    }""")
    shutil.copytree(R,w,dirs_exist_ok=True,ignore=shutil.ignore_patterns('.git'))
    E("navigator.serviceWorker.getRegistration().then(r=>r.update())")
    g.wait_for_selector('#bandeau .bouton:visible',timeout=90000)
    with g.expect_navigation(wait_until='load'): g.click('#bandeau .bouton')
    g.wait_for_selector('.carte')
    assert E('JA.v===10 && JA.pieces===9825 && JA.ton.eau===900 && JA.jeux.averse.n===17 && JA.panier["bellis-perennis"][2]===1')
    assert E("JA.tuiles[2].p.g===.6 && !JA.tuiles[2].p.comp && JA.reserve[0].p.g===.6 && JA.meill['bellis-perennis']===2")
    assert E("D.size===2 && photosMoi(D.get('hedera-helix')).length===1")
    assert E("async()=>{const j=(await tx('copies','readonly',s=>s.getAll())).at(-1).jeu[0];return j.v===4&&j.soins.compost===3&&j.ton.niv===3}")
    g.context.set_offline(True)
    g.reload();g.wait_for_selector('.carte')
    assert E("JA.pieces===9825 && JA.remboursement===1325 && !JA.soins.compost")
    print('Migration, copie avant migration, eau, photos et remboursement unique OK')
    aller('marche')
    clic('[data-creditvu]')
    clic('[data-rayon=soins]')
    assert g.locator('[data-achat=purin]').is_disabled()
    assert not g.locator('[data-achat=compost]').count()
    photo('soins')
    E("gesteJardin({achat:'purin'})")
    assert E("JA.pieces===9825 && !JA.soins.purin")
    aller('jardin')
    clic('[data-tuile="0"]')
    clic('[data-seme=hedera-helix]')
    assert E("JA.tuiles[0].s==='mur' && JA.tuiles[0].p.id==='hedera-helix'")
    photo('lierre')
    clic('[data-tuile="0"]')
    assert g.locator('[data-soin=purin]').is_disabled()
    g.keyboard.press('Escape')
    assert E("""()=>{
      const t=JA.tuiles[0];soin('purin',0);
      if(t.p.fert||JA.pieces!==9825)return false;
      const dessins=[0,.2,.4,.6,.8,1].map(g=>plante({...t,p:{...t.p,g}}));
      const tailles=dessins.map(r=>Number(r.match(/--k:([0-9.]+)/)[1]));
      return dessins.every(r=>r.includes('pousses/hedera-helix.webp'))&&tailles.every((v,i)=>!i||v>tailles[i-1])
    }""")
    E("""async()=>{const a={id:'urtica-dioica',date:'2026-12-29',lieu:'',note:'',photo:null,maj:1};await tx('trouvailles','readwrite',s=>s.put(a));D.set(a.id,a);offrir()}""")
    aller('marche')
    clic('[data-rayon=soins]')
    assert g.locator('[data-achat=ruche]').is_disabled();E("for(const k in SEUIL)SEUIL[k]=0;montrer(true)")
    for k in ('purin','vers','hotel','ruche','coccinelle'): clic('[data-achat='+k+']')
    aller('jardin')
    clic('[data-tuile="0"]')
    g0=E("JA.tuiles[0].p.g")
    clic('[data-soin=purin]')
    assert E("JA.tuiles[0].p.fert===1 && JA.soins.purin===0 && pointsQ(P['hedera-helix'],JA.tuiles[0].p,0).some(([x,t])=>x===12&&t.startsWith('Purin'))")
    assert abs(E("JA.tuiles[0].p.g")-g0)<.0001
    clic('[data-tuile="0"]')
    assert g.locator('[data-soin=purin]').is_disabled()
    gain="valeur(P['hedera-helix'],JA.tuiles[0].p,0)"
    avant=E(gain)
    clic('[data-soin=vers]')
    assert abs(E(gain)-avant*1.25)<=1
    for i,k in [(1,'hotel'),(3,'ruche')]:
        clic('[data-tuile="%s"]'%i);clic('[data-abri='+k+']')
    photo('abris')
    clic('[data-tuile="0"]');photo('fiche');g.keyboard.press('Escape')
    assert E("""()=>{
      const t=JA.tuiles[0],h=JA.tuiles[1],r=JA.tuiles[3],p=P[t.p.id],n=Date.now();
      const ok=pollinisee(p,0)&&protegee(0);h.x=2;h.y=2;r.x=-2;r.y=-2;t.p.puc=n-1;avancer(t,n+10,0);
      const coin=protegee(0)&&pollinisee(p,0)&&!t.p.inf;
      h.x=3;r.y=-3;t.p.puc=n;avancer(t,n+100,0);
      const loin=!protegee(0)&&!pollinisee(p,0)&&!!t.p.inf;
      h.x=1;h.y=0;r.x=1;r.y=1;majJardin();return ok&&coin&&loin
    }""")
    clic('[data-tuile="0"]');photo('pucerons');clic('[data-soin=coccinelle]')
    assert E('!JA.tuiles[0].p.inf && !JA.soins.coccinelle')
    print('Lierre sur muret, croissance, purin, vers, ruche et hôtel à deux cases OK')
    E("JA.ton.eau=0;JA.ton.t-=JOUR;remplir()")
    assert E("!JA.ton.eau && capaciteJ()===280 && boitJ(JA.tuiles[0])===12")
    clic('[data-onglet=eau]')
    clic('[data-eau="25"]')
    assert E('JA.ton.eau===25')
    photo('eau')
    for k in ('petit','grand'):
        clic('[data-tonneau='+k+']')
        assert E('nbTuiles()===5')
        clic('[data-placer="tonneau:'+k+'"]')
        clic('.il-permis')
        clic('[data-fini]')
        g.wait_for_selector('[data-onglet=eau]')
        clic('[data-onglet=eau]')
    assert E("pluieJ()===112&&capaciteJ()===560&&nbTuiles()===5")
    E("JA.ton.t-=JOUR;remplir()")
    assert abs(E('JA.ton.eau')-137)<.02
    E("JA.ton.t-=10*JOUR;remplir()")
    assert E('JA.ton.eau===560')
    aller('jardin');photo('tonneaux')
    clic('[data-construire]')
    clic('[data-pose="%s"]'%E("CH.T.findIndex(a=>a.t.r==='grand')"))
    clic('[data-ranger]')
    assert E("pluieJ()===32 && JA.ton.eau===560 && capaciteJ()===360")
    clic('[data-defaire]');clic('[data-fini]')
    assert E('pluieJ()===112')
    print('Eau achetée, aucune pluie sans tonneau, placement, réserve, plafond et surplus OK')
    for i in range(5):
        E("JA.tuiles.find(t=>t.p?.id==='hedera-helix').p.g=1;majJardin()")
        clic('[data-recolter]')
    assert E("JA.dechets===5&&JA.recoltes['hedera-helix']===5&&!JA.tuiles.find(t=>t.p?.id==='hedera-helix').p.vers")
    aller('recoltes/panier');photo('panier');clic('[data-onglet=eau]')
    clic('[data-machine=broyeur]');assert E("JA.reserve.some(t=>t.r==='broyeur')") and not g.locator('[data-mbroyer]').count()
    clic('[data-placer="machine:broyeur"]');clic('.il-permis');clic('[data-fini]')
    def toucher():
        g.keyboard.press('Escape');aller('jardin');clic('[data-tuile="%s"]'%E("JA.tuiles.findIndex(t=>t.r==='broyeur')"))
    toucher();photo('machine');clic('[data-mbroyer]')
    assert E("JA.broyeur&&JA.dechets===3&&JA.paillis===1")
    E("JA.dechets=1;garderJ()");toucher()
    assert g.locator('[data-mbroyer]').is_disabled()
    eau="JA.tuiles.filter(t=>t.p).map(t=>boitJ(t))"
    a=E(eau)
    clic('[data-mpailler]')
    assert E(eau)==[v*.75 for v in a]
    assert E("JA.paillis===0 && pailleJ() && JA.pailleFin-Date.now()<=JOUR && JA.pailleFin-Date.now()>JOUR-10000")
    photo('paillis');g.keyboard.press('Escape')
    aller('jardin')
    # Deux sols différents, chacun à sec. Mesurer ce qui sort effectivement de la réserve.
    def arroser_tout():
        E("JA.tuiles.forEach(t=>{if(t.p)t.p.eau=Date.now()});majJardin()")
        depart=E("JA.ton.eau")
        clic('[data-arroser]')
        assert E("JA.tuiles.every(t=>!t.p||humide(t)>.99)")
        return depart-E("JA.ton.eau")
    avec=arroser_tout()
    assert abs(avec-(12*3+17.6*1.5)*.75)<.02
    aller('sauvegarde')
    with g.expect_download() as dl: clic('[data-sauver]')
    fichier=D/'jardin.zip';dl.value.save_as(fichier)
    h=ouvrir()
    h.goto(url+'#/sauvegarde')
    with h.expect_file_chooser() as fc:h.click('[data-restaurer]')
    fc.value.set_files(fichier)
    h.wait_for_function('JA.broyeur')
    assert h.evaluate("pailleJ()&&pluieJ()===112&&JA.recoltes['hedera-helix']===5&&JA.pieces")==E('JA.pieces')
    h.close()
    assert E("""()=>{
      const fin=JA.pailleFin;JA.voile=Date.now()-3*JOUR;avancerTout();
      const ok=JA.pailleFin-fin>=3*JOUR && pailleJ();
      JA.voile=0;JA.pailleFin=fin-JOUR;
      return ok && !pailleJ()
    }""")
    assert E(eau)==a
    aller('jardin')
    assert abs(avec-.75*arroser_tout())<.02
    print('Déchets, paillis, voile et restauration du zip OK')
    b.close()
    print('erreurs',erreurs)
    assert not erreurs
