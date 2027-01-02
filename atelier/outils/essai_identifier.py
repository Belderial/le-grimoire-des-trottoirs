"""Essai de l'onglet Identifier : part de la version en ligne avec une carte trouvee, met a jour, puis recherche simple et avancee, album, preuve-trophee, partage, sauvegarde. python3 essai_identifier.py [commit]"""
import os;R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."));T=os.environ.get("GRIMOIRE_TMP","/tmp/grimoire");os.makedirs(T,exist_ok=True)
import http.server,threading,functools,shutil,subprocess,zipfile,json,sys
from playwright.sync_api import sync_playwright
REF=sys.argv[1] if len(sys.argv)>1 else 'HEAD'
W=T+'/srvi';A=W+'/g';shutil.rmtree(W,ignore_errors=True);os.makedirs(A);subprocess.run(f'git -C {R} archive {REF} | tar x -C {A}',shell=True,check=True)
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8143),functools.partial(H,directory=W));threading.Thread(target=srv.serve_forever,daemon=True).start();B='http://127.0.0.1:8143/g/';err=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-fake-device-for-media-stream','--use-fake-ui-for-media-stream']);c=b.new_context(viewport={'width':393,'height':800},device_scale_factor=1.5,has_touch=True,is_mobile=True,locale='fr-FR',timezone_id='Europe/Paris',accept_downloads=True,permissions=['camera'],user_agent='Mozilla/5.0 (Linux; Android 14) Chrome/140 Mobile');g=c.new_page()
    g.on('console',lambda m:m.type=='error' and err.append(m.text[:200]));g.on('pageerror',lambda e:err.append('EXC '+str(e)[:300]));att=g.wait_for_timeout;n=[0]
    def S(x):g.screenshot(path=T+f'/i-{x}.png')
    def bord():
        d=g.evaluate("document.documentElement.scrollWidth-innerWidth");assert d<=0,(g.url,d)
    def trouve(id):
        g.goto(B+'#/carte/'+id);att(300);g.click('[data-trouver]');g.set_input_files('#boite input[type=file]',R+f'/img/photos/{id}.webp');g.wait_for_function("!document.querySelector('[value=ok]').disabled");g.click('[value=ok]');att(2600)
    g.goto(B);g.wait_for_selector('.carte');trouve('viola-odorata')
    g.wait_for_function("navigator.serviceWorker.controller",timeout=60000);att(6000)
    # mise a jour
    for x in os.listdir(A):
        q=A+'/'+x;shutil.rmtree(q) if os.path.isdir(q) else os.remove(q)
    subprocess.run(f'cd {R} && tar c --exclude=.git --exclude=atelier . | tar x -C {A}',shell=True,check=True)
    g.evaluate("navigator.serviceWorker.getRegistration().then(r=>r.update())");g.wait_for_selector('#bandeau .bouton:visible',timeout=120000);g.click('#bandeau .bouton');att(3500);g.wait_for_selector('#menu a')
    print('apres mise a jour',g.evaluate("[C.version,D.size,AL.size,!!D.get('viola-odorata').photo]"))
    g.goto(B+'#/identifier');att(500);S('simple');bord();print('menu',g.evaluate("[...document.querySelectorAll('#menu a')].map(a=>a.textContent+' '+(a.scrollWidth>a.clientWidth))"))
    # une photo prise dans l'appli
    g.click('[data-prise]');g.wait_for_selector('.declic');att(900);g.click('.declic');g.wait_for_selector('.negatif');att(400);S('fiche-album');bord();print('album',g.evaluate("[AL.size,location.hash,[...AL.values()][0].photos[0].size]"))
    g.click('.encore');g.wait_for_selector('.declic');att(700);g.click('.declic');g.wait_for_function("[...AL.values()][0].photos.length===2");att(300)
    # changer de photo en glissant le doigt, sur la fiche puis en grand écran
    cdp=c.new_cdp_session(g)
    def glisse(x0,x1,y):
        P=lambda x:[{'x':x,'y':y}];cdp.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':P(x0)})
        for k in range(1,9):cdp.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':P(x0+(x1-x0)*k/8)})
        cdp.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]});att(350)
    et=lambda:g.evaluate("[vuA,$('.negatif img').src===photoA([...AL.values()][0],vuA),[...document.querySelectorAll('[data-vue]')].findIndex(b=>b.getAttribute('aria-pressed')==='true'),$('#loupe').open]")
    g.evaluate("scrollTo(0,0)");att(200);assert et()==[1,True,1,False],et()
    glisse(300,90,260);assert et()==[0,True,0,False],et();glisse(90,300,260);assert et()==[1,True,1,False],et();glisse(200,215,260);assert et()[0]==1,et()
    if g.evaluate("$('#loupe').open"):g.click('#loupe .rond')
    g.click('.negatif button');att(300);S('grand');assert et()[3];glisse(300,90,400);assert et()==[0,True,0,True],et();assert g.evaluate("$('#loupe img').src===photoA([...AL.values()][0],0)&&!$('#loupe').classList.contains('zoome')");S('grand2')
    g.touchscreen.tap(200,400);att(200);assert g.evaluate("$('#loupe').classList.contains('zoome')");glisse(300,90,400);assert et()[0]==0,et();g.click('#loupe .rond');att(200);assert et()==[0,True,0,False],et()
    g.click('[data-vue="1"]');att(150);assert et()==[1,True,1,False],et();print('glisser ok')
    g.fill('[data-champa=lieu]','Rue du Faubourg');g.fill('[data-champa=note]','Sent la menthe');g.fill('#nomA','mentha sua');att(700);g.evaluate("document.querySelector('#nomA').scrollIntoView({block:'center'})");att(400);S('nom');bord()
    # partage
    g.evaluate("()=>{window.ENVOI=null;navigator.canShare=d=>!!d.files;navigator.share=async d=>{window.ENVOI=[d.files[0].name,d.files[0].type,d.files[0].size]}}");g.click('[data-partage]');att(200);print('partage',g.evaluate('ENVOI'))
    with g.expect_download() as d:g.click('[data-copie]')
    print('copie',d.value.suggested_filename,g.get_attribute('.chambre-b a[href^=intent]','href') if g.locator('.chambre-b a[href^=intent]').count() else '')
    # enquete avancee
    g.click('[data-enquete]');att(400);g.click('[data-volet=avance]');att(300);S('avancee');bord();assert not g.locator('#conseil,.aiguille').count() and g.locator('[data-cle]').count()
    for k,v in (('t','ca'),('d','op'),('o','ar'),('b','cr')):
        g.click(f'.cles [data-cle={k}]');att(250)
        if k=='d':S('cle')
        print(k,g.evaluate("[...document.querySelectorAll('#choix [data-v] em')].map(e=>e.textContent).join(' ')"),end=' ');g.click(f'#choix [data-v={v}]');att(200);print('->',g.inner_text('#res').split('\n')[0])
    bord();S('avancee2');g.click('[data-resultats]');att(500);S('resultats');print('oui',g.evaluate("fouille().oui.map(p=>p.id)"),'presque',g.evaluate("fouille().presque.map(x=>x[0].id+':'+x[1])"))
    g.reload();g.wait_for_selector('.cles');print('garde apres fermeture',g.evaluate("[MODE,!!ET,JSON.stringify(QA),Q.mois]"))
    g.goto(B+'#/carte/mentha-suaveolens');att(500);g.evaluate("scrollTo(0,520)");att(300);S('celle');bord();g.click('[data-celle]');g.wait_for_selector('#boite[open]');att(500);S('boite');print('repris',g.evaluate("[document.querySelector('[name=lieu]').value,document.querySelector('[name=note]').value,document.querySelectorAll('.apercu').length]"))
    g.click('[value=ok]');att(3300);S('reste');print('trophee',g.evaluate("[D.size,D.get('mentha-suaveolens')?.photo?.size>0,[...AL.values()].map(e=>[e.nom,e.photos.length]),ET]"))
    g.click('[data-prise]') if g.locator('[data-prise]').count() else None;g.evaluate("(()=>{viser().then(b=>ajouterA([b]))})()");g.wait_for_selector('.declic');att(700);g.click('.declic');att(700);g.fill('[data-champa=lieu]','Quai');att(100);g.goto(B+'#/carte/mentha-suaveolens');att(500)
    g.evaluate("document.querySelector('.botaniste').open=true;document.querySelector('.botaniste').scrollIntoView()");att(400);S('botaniste');bord()
    # carte deja trouvee : on demande
    g.goto(B+'#/album');att(300);S('album');bord();g.click('.tirage-a');att(300);g.fill('#nomA','violette odo');att(600);g.click('.noms [data-celle]');att(300);print('deja',g.inner_text('#choixt'));g.keyboard.press('Escape');assert g.evaluate("D.get('viola-odorata').date===aujourdhui()&&AL.size===1")
    # sauvegarde, effacement, restauration
    g.goto(B+'#/sauvegarde');att(300)
    with g.expect_download() as d:g.click('[data-sauver]')
    d.value.save_as(T+'/i.zip');print('zip',zipfile.ZipFile(T+'/i.zip').testzip(),zipfile.ZipFile(T+'/i.zip').namelist())
    g.evaluate("(async()=>{for(const s of['trouvailles','album'])await tx(s,'readwrite',x=>x.clear())})()");g.reload();g.wait_for_selector('#menu a');att(500);print('efface',g.evaluate('[D.size,AL.size]'))
    with g.expect_file_chooser() as f:g.click('[data-restaurer]')
    f.value.set_files(T+'/i.zip');att(1200);print('restaure',g.evaluate("[D.size,AL.size,[...AL.values()][0].photos[0].size>0,[...AL.values()][0].lieu]"))
    # guides lus, quiz, familles
    g.evaluate("Promise.all(['parties','mots'].map(i=>marquer(i,true)))");g.goto(B+'#/guides');att(700);g.evaluate("document.querySelector('.guide.lu').scrollIntoView({block:'center'})");att(500);S('lus');bord()
    g.goto(B+'#/quiz');att(400);g.evaluate("scrollTo(0,120)");att(200);S('quiz');g.goto(B+'#/famille/Plantaginac%C3%A9es');att(400);S('famille')
    # effacer
    g.goto(B+'#/album');att(300);g.click('.tirage-a');att(300);g.click('[data-jeter]');g.click('#choix [data-oui]');att(500);print('vide',g.evaluate("[AL.size,location.hash]"));b.close()
print('erreurs',err)
