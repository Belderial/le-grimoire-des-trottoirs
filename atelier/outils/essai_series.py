"""Essai-27 vers essai-28. Séries, prêts de cartes, quiz et soins à 360 px."""
import functools, http.server, os, shutil, subprocess, sys, tempfile, threading
from pathlib import Path
from playwright.sync_api import sync_playwright

R=Path(__file__).resolve().parents[2]
REF=sys.argv[1] if len(sys.argv)>1 else '1312589'
D=Path(tempfile.mkdtemp(prefix='essai-series-'))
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
    import json, zipfile
    assert E('C.version')=='essai-27'
    g.wait_for_function('navigator.serviceWorker.controller',timeout=120000)
    E("""async()=>{
      const n=Date.now();
      for(const id of ['urtica-dioica','hedera-helix'])await garderT(id,[{k:'unique',date:'2026-12-30',lieu:'Essai',note:'',photos:[]}]);
      offrir();JA.pieces=400;JA.jeux.averse={n:17,niv:3,rec:42,las:15,t:n};
      JA.tuiles[0].p={id:'hedera-helix',g:.35,t:n,seme:n,n:2,eau:n+HEURE,puc:n+JOUR};
      reglage('neuves','20');await garderJ()
    }""")
    shutil.copytree(R,w,dirs_exist_ok=True,ignore=shutil.ignore_patterns('.git'))
    E("navigator.serviceWorker.getRegistration().then(r=>r.update())")
    g.wait_for_selector('#bandeau .bouton:visible',timeout=120000)
    with g.expect_navigation(wait_until='load'): g.click('#bandeau .bouton')
    g.wait_for_selector('.carte')
    assert E("JA.v===7&&D.size===2&&JA.pieces===400&&parJour()===20&&JA.tuiles[0].p.n===2")
    assert E("async()=>{const c=(await tx('copies','readonly',s=>s.getAll())).at(-1);return c.neuves===20&&c.jeu[0].jeux.averse.las===15}")
    g.context.set_offline(True)
    g.reload();g.wait_for_selector('.carte')
    aller('jeux')
    photo('jeux')
    assert E("jx('averse').las===0&&jx('averse').rec===42&&jx('averse').niv===3&&jx('averse').n===17&&jx('carre').rec===0")
    assert E("""()=>{
      const l=bassin();return l.length===6&&Object.keys(JEUX).every(k=>{
        const a=preparer(k).B;return a.length===6&&a.every((p,i)=>p===l[i])
      })&&D.size===2
    }""")
    print('Mise à jour, copie automatique, records et prêts communs à tous les jeux OK')
    assert E("""()=>{
      const gains=Object.keys(JEUX).map(k=>gainJeu(k,10));
      return gains.join()==='15,15,10,15,20,10,15'
    }""")
    assert E("Array.from({length:11},()=>payer({id:'averse',brut:200,lot:100}).net)")==[150,150,150,150,128,105,83,60,38,15,0]
    assert E("""()=>{
      const x=JA.pieces;
      if(payer({id:'averse',brut:250,lot:125}).net||JA.pieces!==x||jx('averse').rec!==250)return false;
      jx('averse').t-=24*HEURE;
      payer({id:'echoppe',brut:3,lot:1.5},500,false);
      if(jx('averse').las!==12)return false;
      payer({id:'echoppe',brut:15,lot:7.5});
      return jx('averse').las===11&&taux_('averse')===0
    }""")
    aller('jeu/averse')
    clic('[data-jouer]')
    assert E('PJ.id==="averse"')
    E("stopJ()")
    print('Gains, onzième partie, record à zéro pièce et reprise sans blocage OK')
    aller('jardin')
    photo('jardin')
    def icones():
        return E("""[...document.querySelectorAll('[data-tuile="0"] .badge')].map(e=>e.classList[1])""")
    assert icones()==['purin','vers','quiz','soif']
    for k in ('purin','vers'):
        clic('[data-tuile="0"]');clic('[data-soin='+k+']')
        assert k not in icones()
    clic('[data-tuile="0"]');clic('[data-quizj]')
    for i in range(5):
        clic('[data-qj="0"]');clic('[data-qsuite]')
    assert icones()==['soif']
    g.keyboard.press('Escape')
    print('Les trois icônes suivent les soins et le quiz')
    E("""async()=>{
      for(const p of C.plantes.slice(0,10))if(!D.has(p.id))await garderT(p.id,[{k:'t',date:'2026-12-30',lieu:'Essai',note:'',photos:[]}]);
      reglerQuiz(10)
    }""")
    aller('quiz/plantes')
    assert E("SE.total===10")
    E("classer(1)")
    aller('quiz')
    clic('[data-neuves]');clic('[data-v="20"]')
    assert E("parJour()===20&&SE.total===20&&SE.rates.size===1&&new Set([SE.it,...SE.file].map(x=>x.id)).size===20")
    aller('quiz/plantes')
    assert E('SE.total===20')
    aller('sauvegarde')
    with g.expect_download() as dl: clic('[data-sauver]')
    z=D/'partie.zip';dl.value.save_as(z)
    with zipfile.ZipFile(z) as f: j=json.loads(f.read('grimoire.json'))
    assert j['neuves']==20 and len(j['revisions'])==1 and j['jeu'][0]['jeux']['averse']['rec']==250
    h=ouvrir()
    h.evaluate("location.hash='#/sauvegarde'")
    with h.expect_file_chooser() as fc: h.click('[data-restaurer]')
    fc.value.set_files(z)
    h.wait_for_function("parJour()===20&&D.size>=10&&RV.size===1&&jx('averse').rec===250&&JA.v===7")
    assert h.evaluate("JA.jeux.averse.las===11&&JA.tuiles[0].p.vers===1")
    print('Séance de 10 à 20 en cours, erreur conservée, restauration du ZIP dans un profil vierge OK')
    assert not erreurs,erreurs
    b.close()
