"""Essai-28 vers essai-29. Révisions des deux paquets et entraînement libre hors ligne."""
import functools, http.server, os, shutil, subprocess, sys, tempfile, threading
from pathlib import Path
from playwright.sync_api import sync_playwright

R=Path(__file__).resolve().parents[2]
REF=sys.argv[1] if len(sys.argv)>1 else '4257294'
D=Path(tempfile.mkdtemp(prefix='essai-libre-'))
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
    assert E('C.version')=='essai-28'
    g.wait_for_function('navigator.serviceWorker.controller',timeout=120000)
    E("""async()=>{
      const J=jourN(),n=Date.now();
      for(const p of C.plantes.slice(0,4))
        await garderT(p.id,[{k:'essai',date:'2026-12-30',lieu:'Essai',note:'',photos:[]}]);
      for(const id of ['carte','fleur']){
        const x={id,quand:new Date(n-864e5).toISOString()};
        LU.set(id,x);await tx('lus','readwrite',s=>s.put(x))
      }
      const pret=paquet('plantes').filter(q=>q.k!=='sosie').slice(0,10).map(q=>q.id);
      for(const id of [...pret,'b:fleur:a','b:carte:a','p:'+C.plantes[0].id+':sosie'])
        await tx('revisions','readwrite',s=>s.put({id,d:J,p:J-3,der:J-3,n:3,f:5,s:3,vu:n}));
      offrir();JA.pieces=400;JA.jeux.carre={las:1,n:35,niv:4,rec:42};
      JA.jour={d:aujourdhui(),ms:60000,p:117,n:3};reglage('neuves','10');await garderJ()
    }""")
    shutil.copytree(R,w,dirs_exist_ok=True,ignore=shutil.ignore_patterns('.git'))
    E("navigator.serviceWorker.getRegistration().then(r=>r.update())")
    g.wait_for_selector('#bandeau .bouton:visible',timeout=120000)
    with g.expect_navigation(wait_until='load'): g.click('#bandeau .bouton')
    g.wait_for_selector('.carte')
    g.context.set_offline(True)
    g.reload();g.wait_for_selector('.carte')
    # Depuis l'essai-35, un chapitre n'entre dans le quiz que si elle le choisit.
    assert E("aRevoir()===10&&![...CHOIXG.values()].some(x=>x.quiz)")
    E("for(const id of ['carte','fleur'])CHOIXG.set(id,{id,quiz:Date.now(),maj:Date.now()})")
    assert E("JA.pieces===400&&JA.jeux.carre.niv===4&&JA.jeux.carre.rec===42&&D.size===4&&RV.size===13&&aRevoir()===11")
    assert E("async()=>{const c=(await tx('copies','readonly',s=>s.getAll())).at(-1);return c.revisions.length===13&&c.jeu[0].jour.p===117}")
    aller('jeux')
    assert E("!(/niveau|117|min de jeu/i.test(document.querySelector('#vue').innerText))")
    assert E("['averse','carre','echoppe','jumelles','faussaire'].map(k=>gainJeu(k,10)).join()==='15,10,15,15,20'")
    assert E("""()=>{
      for(const p of C.plantes){
        const j=questionsJ(p);
        if(j.length!==5||new Set(j.map(q=>q.q)).size!==5||j.some(q=>/sosie/i.test(q.q)))return false;
        if(questionsPlante(p).some(it=>it.k==='sosie')||etiquettes(p).some(e=>e.k==='sos'))return false;
      }
      return !criteres().some(c=>c.k==='sosie')&&!TRIS.some(t=>C.guides.some(g=>g.id===t.ch&&g.rayon==='duels'))
    }""")
    print('Mise à jour, historiques conservés, gains, niveaux masqués, 347 plantes sans question de sosie OK')
    aller('quiz/plantes')
    E("for(let i=0;i<10;i++)classer(3)")
    assert E("aRevoir()===1&&JA.quiz.fait!==jourN()&&SE.it.k!=='sosie'&&!RV.has(SE.it.id)")
    aller('quiz')
    photo('reste')
    def libre(paquet):
        etat='JSON.stringify([[...RV],JA.quiz,JA.pieces,SE?.it?.id,SE?.file.map(q=>q.id),D.size])'
        avant=E(etat)
        clic('[data-entrainement='+paquet+']')
        g.wait_for_selector('[data-rep]')
        clic('[data-rep]')
        assert not g.locator('.notes small').count()
        clic('[data-note]')
        E("while(!exercice.fin){repondre(0,exercice);classer(3,exercice)};montrer(true)")
        assert avant==E(etat)
        assert E("document.querySelector('.fin').innerText.includes('Entraînement terminé')")
        aller('quiz')
    libre('botanique')
    assert E("aRevoir()===1&&JA.quiz.fait!==jourN()")
    # Vérifier les conséquences d'une révision oubliée sans toucher à la vraie horloge.
    def lendemain():
        return E("""()=>{
          const avant=JA.pieces,quiz={...JA.quiz},lect={...JA.lect},horloge=Date.now,n=Date.now(),J=jourN();
          JA.lect.fait=J;
          try{
            Date.now=()=>n+86400000;
            verifierQuiz();const cout=avant-JA.pieces;verifierQuiz();
            return [cout,avant-JA.pieces]
          }finally{Date.now=horloge;JA.pieces=avant;JA.quiz=quiz;JA.lect=lect;garderJ()}
        }""")
    assert lendemain()==[48,48]
    aller('quiz/botanique')
    assert E("SE.it.id==='b:fleur:a'")
    E("classer(3)")
    assert E("aRevoir()===0&&JA.quiz.fait===jourN()&&etatPaquet('botanique').neufs.length>0")
    assert lendemain()==[0,0]
    aller('quiz')
    libre('plantes')
    assert E("RV.size===13&&JA.pieces===400")
    E("SE=null;for(const it of paquet('plantes'))RV.set(it.id,{id:it.id,d:jourN()+1,n:2,s:30})")
    aller('quiz')
    assert E("etatPaquet('plantes').neufs.length===0&&aRevoir()===0")
    libre('plantes')
    print('Dix réponses insuffisantes si une question reste due, pénalité unique et entraînement libre sans effet OK')
    assert not erreurs,erreurs
    b.close()
