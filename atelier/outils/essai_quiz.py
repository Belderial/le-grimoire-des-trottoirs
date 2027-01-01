"""Essai du quiz et des chapitres lus : on part de la version en ligne (HEAD) avec des trouvailles, on met a jour, on lit, on repond, le temps passe, on sauvegarde, on restaure."""
import os;R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."));T=os.environ.get("GRIMOIRE_TMP","/tmp/grimoire");os.makedirs(T,exist_ok=True)
import http.server,threading,functools,shutil,subprocess,zipfile,json,sys
from playwright.sync_api import sync_playwright
REF=sys.argv[1] if len(sys.argv)>1 else 'HEAD'
W=T+'/srvq'; A=W+'/g'; shutil.rmtree(W,ignore_errors=True); os.makedirs(A)
subprocess.run(f'git -C {R} archive {REF} | tar x -C {A}',shell=True,check=True)
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
    def end_headers(s): s.send_header('Cache-Control','max-age=600'); super().end_headers()
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8141),functools.partial(H,directory=W)); threading.Thread(target=srv.serve_forever,daemon=True).start()
B='http://127.0.0.1:8141/g/'; err=[]
LIRE="(n)=>new Promise(r=>{const q=indexedDB.open('grimoire-trottoirs');q.onsuccess=()=>{const v=q.result.version,s=[...q.result.objectStoreNames];if(!s.includes(n)){q.result.close();return r({v,s,l:null})}const t=q.result.transaction(n).objectStore(n).getAll();t.onsuccess=()=>{q.result.close();r({v,s,l:t.result.map(e=>e.photo?{...e,photo:e.photo.size}:e)})}}})"
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); c=b.new_context(viewport={'width':393,'height':851},device_scale_factor=1.3,has_touch=True,is_mobile=True,locale='fr-FR',timezone_id='Europe/Paris',accept_downloads=True); g=c.new_page()
    g.on('console',lambda m:m.type=='error' and err.append(m.text[:200])); g.on('pageerror',lambda e:err.append('EXC '+str(e)[:300]))
    S=lambda n:g.screenshot(path=T+f'/q{n}.png'); att=g.wait_for_timeout
    g.goto(B); g.wait_for_selector('.carte'); g.wait_for_function("navigator.serviceWorker.controller",timeout=30000)
    for i in ('hedera-helix','bellis-perennis','viola-odorata','arum-italicum'):
        g.goto(B+'#/carte/'+i); att(250); g.click('[data-trouver]'); g.set_input_files('dialog input[type=file]',R+f'/img/photos/{i}.webp'); g.wait_for_function("!document.querySelector('[value=ok]').disabled"); g.click('[value=ok]'); att(2500)
    av=g.evaluate(LIRE,'trouvailles'); print('avant : base',av['v'],av['s'],len(av['l']),'trouvailles, version',g.evaluate("localStorage['grimoire-version']"))
    # la nouvelle version arrive
    shutil.rmtree(A); shutil.copytree(R,A,ignore=shutil.ignore_patterns('.git','atelier'))
    g.goto(B+'#/'); g.reload(); g.wait_for_selector('#bandeau .bouton',timeout=40000); g.click('#bandeau .bouton'); att(2500); g.wait_for_selector('.carte')
    ap=g.evaluate(LIRE,'trouvailles'); print('apres : base',ap['v'],ap['s'],len(ap['l']),'trouvailles, version',g.evaluate("localStorage['grimoire-version']")); assert ap['l']==av['l'],'trouvailles changees'
    c.set_offline(True)
    # lire un chapitre
    g.goto(B+'#/guide/parties'); att(600); print('lu en arrivant ?',len(g.evaluate(LIRE,'lus')['l'])); g.evaluate("scrollTo(0,document.documentElement.scrollHeight)"); att(500); print('trop vite ?',len(g.evaluate(LIRE,'lus')['l'])); att(1500); print('lu en bas :',[x['id'] for x in g.evaluate(LIRE,'lus')['l']]); S(1)
    g.click('[data-lu]'); att(1600); print('decoche :',len(g.evaluate(LIRE,'lus')['l'])); g.click('[data-lu]'); att(400)
    g.goto(B+'#/guides'); att(500); lu=g.locator('[data-lu="parties"]'); assert lu.get_attribute('aria-pressed')=='true'
    assert g.evaluate("paquet('botanique').length===0")
    g.click('[data-quizguide="parties"]');g.wait_for_selector('[data-quizguide="parties"][aria-pressed=true]')
    assert g.evaluate("paquet('botanique').length>0")
    print('lecture et quiz indépendants',g.inner_text('.avance')); S(2)
    g.goto(B+'#/quiz'); att(400); S(3); print(g.inner_text('#vue')[:420].replace('\n',' / '))
    def seance(d,k,juste=lambda i:True):
        g.goto(B+'#/quiz/'+d); att(350); n=0
        while g.locator('.question').count() and n<k:
            r=g.evaluate("SE.c.r"); libre=g.locator('[data-voir]').count()
            if d=='plantes' and n<3 or d=='botanique' and n<1: S(f'{d}{n}')
            if libre: g.click('[data-voir]'); att(60); g.click('[data-note="%d"]'%(3 if juste(n) else 1))
            else:
                j=g.evaluate("SE.ch.indexOf(SE.c.r)"); i=j if juste(n) else (j+1)%g.locator('[data-rep]').count(); g.click(f'[data-rep="{i}"]'); att(80 if n else 700)
                if n==0: S(f'{d}r')
                g.click('[data-note="%d"]'%((2,3,4)[n%3] if juste(n) and g.locator('[data-note="4"]').count() else 3 if juste(n) else 1))
            n+=1; att(60)
        att(200); return n
    print('seance plantes, reponses :',seance('plantes',60,lambda i:i not in(1,2))); S('fin'); print(g.inner_text('.fin').replace('\n',' / '))
    print('seance botanique :',seance('botanique',60)); rv=g.evaluate(LIRE,'revisions')['l']; print(len(rv),'revisions, ex.',{k:rv[0][k] for k in('id','s','f','n','e','h')})
    J=g.evaluate("jourN()"); from collections import Counter; print('delais',sorted(Counter(x['d']-J for x in rv).items()))
    g.goto(B+'#/quiz'); att(400); S(4); print(g.inner_text('#vue')[:420].replace('\n',' / ')); print('debord',g.evaluate("document.documentElement.scrollWidth-innerWidth"))
    g.goto(B+'#/quetes'); att(400); S(5)
    # le temps passe : on avance l'horloge
    c.set_offline(False)
    for j in (1,3,7,15,40):
        g.evaluate("0"); g.add_init_script(f"{{const D0=Date,dec={j}*864e5;window.Date=class extends D0{{constructor(...a){{a.length?super(...a):super(D0.now()+dec)}}static now(){{return D0.now()+dec}}}}}}") if j==1 else None
        if j!=1: g=c.new_page(); g.add_init_script(f"{{const D0=Date,dec={j}*864e5;window.Date=class extends D0{{constructor(...a){{a.length?super(...a):super(D0.now()+dec)}}static now(){{return D0.now()+dec}}}}}}"); att=g.wait_for_timeout; g.on('pageerror',lambda e:err.append('EXC '+str(e)[:300])); S=lambda n:g.screenshot(path=T+f'/q{n}.png')
        g.goto('about:blank'); g.goto(B+'#/quiz'); g.wait_for_selector('.paquet'); att(300); du=g.evaluate("aRevoir()"); pt=g.locator('#menu .point').count(); a=seance('plantes',80,lambda i:i%6!=5); b2=seance('botanique',80); rv=g.evaluate(LIRE,'revisions')['l']; print(f'jour +{j} : dues {du}, pastille {pt}, reponses {a}+{b2}, vues {len(rv)}, reste {g.evaluate("aRevoir()")}, stabilite max {max(x["s"] for x in rv):.0f}')
    g.goto(B+'#/quiz'); att(400); S(6)
    # sauvegarde, effacement, restauration
    g.goto(B+'#/sauvegarde'); att(300); S(7)
    with g.expect_download() as d: g.click('[data-sauver]')
    f=T+'/quiz.zip'; d.value.save_as(f); j=json.loads(zipfile.ZipFile(f).read('grimoire.json')); print('zip :',len(j['cartes']),'cartes',len(j['lus']),'lus',len(j['revisions']),'revisions')
    t0={n:g.evaluate(LIRE,n)['l'] for n in('trouvailles','lus','choixGuides','revisions')}
    g.evaluate("new Promise(r=>{const q=indexedDB.open('grimoire-trottoirs');q.onsuccess=()=>{const t=q.result.transaction(['trouvailles','lus','choixGuides','revisions'],'readwrite');for(const n of['trouvailles','lus','choixGuides','revisions'])t.objectStore(n).clear();t.oncomplete=()=>{q.result.close();r()}}})"); g.reload(); att(600); print('efface :',[len(g.evaluate(LIRE,n)['l']) for n in t0])
    with g.expect_file_chooser() as fc: g.click('[data-restaurer]')
    fc.value.set_files(f); att(1500); t1={n:g.evaluate(LIRE,n)['l'] for n in t0}; print('restaure :',[len(x) for x in t1.values()],'identique',t1['lus']==t0['lus'],t1['revisions']==t0['revisions'])
    assert t1['choixGuides']==t0['choixGuides']==j['choixGuides'] and t1['choixGuides'][0]['quiz']
    # une sauvegarde de l'ancien format se restaure encore
    z=T+'/vieux.zip'; j2={k:v for k,v in j.items() if k not in('lus','choixGuides','revisions')}
    s=zipfile.ZipFile(f); o=zipfile.ZipFile(z,'w')
    for n in s.namelist(): o.writestr(n,json.dumps(j2) if n=='grimoire.json' else s.read(n))
    o.close()
    with g.expect_file_chooser() as fc: g.click('[data-restaurer]')
    fc.value.set_files(z); att(1000); print('ancien fichier :',g.inner_text('#mot') if g.locator('#mot').count() else '?')
    print('erreurs:',[e for e in err if 'ERR_INTERNET' not in e][:6]); b.close()
