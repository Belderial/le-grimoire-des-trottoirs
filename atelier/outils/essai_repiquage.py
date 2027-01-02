"""Essai-26 vers essai-27, puis achats, déplacements et nouvelles cartes hors ligne à 360 px."""
import functools, http.server, os, shutil, subprocess, sys, tempfile, threading
from pathlib import Path
from playwright.sync_api import sync_playwright

R=Path(__file__).resolve().parents[2]
REF=sys.argv[1] if len(sys.argv)>1 else '1f64f8e'
D=Path(tempfile.mkdtemp(prefix='essai-repiquage-'))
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
    assert E('C.version')=='essai-26'
    g.wait_for_function('navigator.serviceWorker.controller',timeout=120000)
    E("""async()=>{
      const n=Date.now(),photo=await(await fetch('img/photos/hedera-helix.webp')).blob();
      await garderT('hedera-helix',[{k:'unique',date:'2026-12-29',lieu:'Essai',note:'Mon lierre',photos:[photo]}]);
      await tx('revisions','readwrite',s=>s.put({id:'p:hedera-helix:photo',n:3,s:6,f:5,d:jourN()+6,der:jourN()}));
      offrir();JA.pieces=4000;JA.broyeur=true;JA.dechets=3;JA.paillis=2;
      JA.tuiles[1].p={id:'hedera-helix',seme:n,t:n,g:.42,eau:n+20*HEURE,n:3,fert:1,vers:1,quiz:2,puc:n+99*JOUR};
      JA.reserve.push({s:'tonneau',r:'petit',gel:n,p:null});
      for(const p of plantesB('Orchidacées'))JA.meill[p.id]=2;
      majBranches();await garderJ()
    }""")
    assert E("JA.v===5&&JA.branches['Orchidacées']===2")
    shutil.copytree(R,w,dirs_exist_ok=True,ignore=shutil.ignore_patterns('.git'))
    E("navigator.serviceWorker.getRegistration().then(r=>r.update())")
    g.wait_for_selector('#bandeau .bouton:visible',timeout=120000)
    with g.expect_navigation(wait_until='load'): g.click('#bandeau .bouton')
    g.wait_for_selector('.carte')
    assert E("C.plantes.length>=347&&JA.v===10&&JA.pieces===5000&&JA.remise===1000&&JA.paillis===2&&JA.broyeur&&JA.dechets===3&&JA.reserve.filter(t=>t.s==='machine'&&t.r==='broyeur').length===1")
    assert E("JA.branches['Orchidacées']===2&&plantesB('Orchidacées').length>=6&&JA.reserve[0].r==='petit'")
    assert E("D.size===1&&photosMoi(D.get('hedera-helix')).length===1&&RV.get('p:hedera-helix:photo').n===3")
    assert E("async()=>{const j=(await tx('copies','readonly',s=>s.getAll())).at(-1).jeu[0];return j.v===5&&j.tuiles[1].p.puc-j.tuiles[1].p.t===99*JOUR}")
    assert E("document.querySelector('#menu a[href*=perso]').textContent.includes('RPG')")
    date=E("JA.tuiles[1].p.puc")
    assert 11.99<=E("(JA.tuiles[1].p.puc-Date.now())/HEURE")<=36
    print('Mise à jour, copie de secours, plantation, photo, révisions et statue conservées')
    g.context.set_offline(True)
    g.reload();g.wait_for_selector('.carte')
    aller('jardin')
    assert E("JA.tuiles[1].p.puc")==date
    # Une annulation qui remonte avant l'achat doit aussi conserver la nouvelle tuile.
    clic('[data-construire]')
    def echange():
        clic('[data-pose="0"]')
        clic('[data-pose="1"]')
    echange()
    clic('.il-achat')
    clic('[data-tuileneuve=pelouse]')
    clic('[data-retour]')
    g.wait_for_selector('.il-reserve [data-reserve="2"]')
    assert E('JA.reserve.length===3&&CH.R[2]===JA.reserve[2]')
    photo('achat')
    clic('[data-defaire]')
    assert E('JA.reserve[2].s==="pelouse"&&CH.R[2]===JA.reserve[2]')
    echange()
    assert E('JA.reserve.length===3&&JA.tuiles[0].p.id==="hedera-helix"')
    clic('[data-defaire]')
    clic('[data-fini]')
    print('Achat visible, échange et annulation sans perte')
    def deplacer():
        clic('[data-tuile="1"]')
        clic('[data-bouge]')
    deplacer()
    clic('[data-tuile="2"]')
    assert E('!!repiquage&&JA.tuiles[1].p.id==="hedera-helix"')
    clic('[data-annuler-plante]')
    deplacer()
    photo('deplacer')
    clic('[data-tuile="0"]')
    photo('muret')
    assert E("""()=>{
      const [m,t]=JA.tuiles,q=m.p;
      return m.s==='mur'&&m.x===0&&t.s==='trottoir'&&t.x===1&&!t.p&&q.id==='hedera-helix'
         &&q.g>=.42&&q.g<.43&&q.quiz===2&&q.n===3&&q.fert&&q.vers&&Math.abs(humide(m)-.5)<.002
    }""")
    g.reload();g.wait_for_selector('[data-tuile]')
    assert E("JA.tuiles[0].p.puc")==date
    assert E("JA.reserve.length===3&&JA.reserve[2].s==='pelouse'&&JA.pieces<5000")
    print('Lierre déplacé seul, sol incompatible refusé, humidité et soins conservés après redémarrage')
    assert E("""()=>{
      const h=Array.from({length:5000},()=>pucerons()/HEURE);
      const n=Date.now(), t=structuredClone(JA.tuiles[0]), q=t.p;
      q.t=n;q.puc=n+18*HEURE;avancer(t,n+17*HEURE,0);if(q.inf)return false;
      avancer(t,n+19*HEURE,0);
      return q.inf===q.puc&&Math.min(...h)>=12&&Math.min(...h)<13&&Math.max(...h)<=36&&Math.max(...h)>35
    }""")
    print('Délais des pucerons et attaque vérifiés')
    aller('carte/ophrys-apifera')
    photo('ophrys')
    bilan=E("""async()=>{
      const l=C.plantes.slice(307,347),ids=new Set();let jardin=0;
      for(const p of l){
        if(p.rarete!=='PC'||photosDe(p).length!==2||!p.car||!p.milieux.every(k=>SOLS[k]))throw Error(p.id);
        const images=photosDe(p).map(x=>x.img).concat(['pousses','vignettes','cartes','feux'].map(k=>'img/'+k+'/'+p.id+'.webp'));
        await Promise.all(images.map(src=>{const i=new Image();i.src=src;return i.decode()}));
        D.set(p.id,{id:p.id,date:'2026-12-30',lieu:'',note:''});
        const Q=questionsPlante(p),J=questionsJ(p);
        if(Q.length<4||J.length!==5)throw Error(p.id);
        jardin+=J.length;
        for(const it of Q){if(ids.has(it.id))throw Error(it.id);ids.add(it.id)}
        for(const q of [...Q.map(it=>it.pose()),...J]){
          if(!q.r||q.f.includes(q.r)||q.f.some(x=>!x))throw Error(p.id+' '+q.q)
        }
      }
      return [l.length,ids.size,jardin]
    }""")
    assert bilan[0]==40 and bilan[2]==200
    print('Cartes, questions du quiz et questions au jardin',bilan)
    assert not erreurs,erreurs
    b.close()
