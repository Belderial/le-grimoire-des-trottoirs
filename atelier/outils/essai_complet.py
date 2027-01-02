"""Essai complet : hors ligne, trouvailles, sauvegarde, restauration, mise a jour sans perte."""
import os;R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."));T=os.environ.get("GRIMOIRE_TMP","/tmp/grimoire");os.makedirs(T,exist_ok=True)
import http.server,threading,functools,shutil,os,json,subprocess,zipfile,io,re,sys
from playwright.sync_api import sync_playwright
W=T+'/srv'; A=W+'/le-grimoire-des-trottoirs'; shutil.rmtree(W,ignore_errors=True); shutil.copytree(R,A,ignore=shutil.ignore_patterns('.git'))
LOG=[]
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): LOG.append(s.path)
    def end_headers(s): s.send_header('Cache-Control','max-age=600'); super().end_headers()
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8123),functools.partial(H,directory=W)); threading.Thread(target=srv.serve_forever,daemon=True).start()
B='http://127.0.0.1:8123/le-grimoire-des-trottoirs/'; err=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); c=b.new_context(viewport={'width':393,'height':851},device_scale_factor=1.5,has_touch=True,is_mobile=True,locale='fr-FR',timezone_id='Europe/Paris',accept_downloads=True); g=c.new_page()
    g.on('console',lambda m:m.type=='error' and err.append(m.text[:200])); g.on('pageerror',lambda e:err.append('EXC '+str(e)[:300]))
    S=lambda n,**k:g.screenshot(path=T+f'/{n}.png',**k)
    g.goto(B); g.wait_for_selector('.carte'); g.wait_for_timeout(700); S('1')
    g.wait_for_function("navigator.serviceWorker.controller",timeout=20000); print('hors-ligne pret, requetes:',len(LOG))
    ov=lambda: g.evaluate("document.documentElement.scrollWidth-innerWidth")
    c.set_offline(True); g.reload(); g.wait_for_selector('.carte'); g.goto(B+'#/carte/viola-odorata'); g.wait_for_timeout(500); S('2')
    # Les vignettes du bas de la carte ne reçoivent leur source qu'en approchant de l'écran.
    for zone in ('.barre','.parents'):
        g.locator(zone).first.scroll_into_view_if_needed()
        g.wait_for_function("""zone=>{
            const images=[...document.images].filter(i=>i.getBoundingClientRect().top<innerHeight && i.getBoundingClientRect().bottom>0 && i.width);
            return images.length>0 && images.every(i=>i.complete&&i.naturalWidth>0) &&
              (zone!=='.parents'||[...document.querySelectorAll('.parents img')].every(i=>i.complete&&i.naturalWidth>0))
        }""",arg=zone,timeout=5000)
    print('hors ligne: images visibles et plantes voisines chargées, debord',ov())
    g.evaluate("scrollTo(0,720)"); g.wait_for_timeout(300); S('3'); g.evaluate("scrollTo(0,0)")
    g.click('[data-trouver]'); g.set_input_files('dialog input[type=file]',R+'/img/photos/viola-odorata.webp'); g.wait_for_function("!document.querySelector('[value=ok]').disabled"); g.fill('[name=lieu]','Rue Henri Lanfant'); g.wait_for_timeout(200); S('4'); g.click('[value=ok]'); g.wait_for_timeout(2700); S('5')
    g.click('.barre [data-tourne]'); g.wait_for_timeout(900); g.goto(B+'#/carte/arum-italicum'); g.wait_for_timeout(400); S('2'); g.evaluate("document.querySelector('.mois').scrollIntoView({block:'center'})"); g.wait_for_timeout(300); S('3'); g.evaluate("document.querySelector('.parents').scrollIntoView({block:'end'})"); g.wait_for_timeout(300); S('6')
    for i in ('hedera-helix','bellis-perennis'):
        g.goto(B+'#/carte/'+i); g.wait_for_timeout(200); g.click('[data-trouver]'); g.set_input_files('dialog input[type=file]',R+f'/img/photos/{i}.webp'); g.wait_for_function("!document.querySelector('[value=ok]').disabled"); g.click('[value=ok]'); g.wait_for_timeout(2500)
    g.reload(); g.goto(B+'#/'); g.wait_for_selector('.carte'); g.wait_for_function("ici&&D.size&&document.querySelector('.carte.trouvee')",timeout=15000); print('apres rechargement hors ligne, trouvees:',g.locator('.carte.trouvee').count()); g.wait_for_timeout(400); S('7')
    for n,r in (('8','identifier'),('9','familles'),('10','quetes'),('11','sauvegarde'),('12','guide/cueillir')): g.goto(B+'#/'+r); g.wait_for_timeout(350); print(r,'debord',ov()); S(n)
    c.set_offline(False)
    g.goto(B+'#/sauvegarde'); g.wait_for_timeout(200)
    with g.expect_download() as d: g.click('[data-sauver]')
    f=T+'/sauvegarde.zip'; d.value.save_as(f); z=zipfile.ZipFile(f); print('zip',d.value.suggested_filename,z.testzip(),z.namelist())
    g.evaluate("new Promise(r=>{const q=indexedDB.open('grimoire-trottoirs');q.onsuccess=()=>{const t=q.result.transaction('trouvailles','readwrite');t.objectStore('trouvailles').clear();t.oncomplete=r}})"); g.reload(); g.goto(B+'#/'); g.wait_for_selector('.carte'); print('apres effacement:',g.locator('.carte.trouvee').count())
    g.goto(B+'#/sauvegarde'); g.wait_for_timeout(200)
    with g.expect_file_chooser() as fc: g.click('[data-restaurer]')
    fc.value.set_files(f); g.wait_for_timeout(900); g.goto(B+'#/'); g.wait_for_timeout(300); print('apres restauration:',g.locator('.carte.trouvee').count())
    # mise a jour : un 13e fichier et un contenu change
    j=json.load(open(A+'/contenu.json')); j['version']='essai-2'; j['nouveautes']='Une carte de plus.'; q=dict(j['plantes'][0]); q.update(id='test-nouvelle',n=99999,nom='Carte ajoutée',latin='Nova planta'); j['plantes'].append(q); json.dump(j,open(A+'/contenu.json','w'),ensure_ascii=False)
    for d_ in ('cartes','feux','vignettes','photos','pousses'): shutil.copy(A+f'/img/{d_}/viola-odorata.webp',A+f'/img/{d_}/test-nouvelle.webp'); open(A+f'/img/{d_}/test-nouvelle.webp','ab').write(b'0')
    subprocess.run(['python3',A+'/atelier/construire.py'],check=True); LOG.clear(); g.reload(); g.wait_for_selector('#bandeau .bouton',timeout=20000); S('13'); print('fichiers telecharges pour la mise a jour:',len([l for l in LOG if '?h=' in l]),[l.split('/')[-1][:40] for l in LOG if '?h=' in l])
    g.click('#bandeau .bouton'); g.wait_for_timeout(1500); g.wait_for_selector('.carte'); print('apres mise a jour: cartes',g.locator('.carte').count(),'trouvees',g.locator('.carte.trouvee').count(), 'version',g.evaluate("localStorage['grimoire-version']"))
    print('erreurs:',[e for e in err if 'ERR_INTERNET' not in e][:6]); b.close()
import cv2,numpy as np
I=[cv2.resize(cv2.imread(T+f'/{i}.png'),(393,851),interpolation=cv2.INTER_AREA) for i in range(1,13)]
cv2.imwrite(T+'/planche.jpg',np.hstack([I[6],I[1],I[2],I[5]]),[cv2.IMWRITE_JPEG_QUALITY,86])