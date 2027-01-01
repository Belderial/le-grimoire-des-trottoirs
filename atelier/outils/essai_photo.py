"""Essai du viseur, de la galerie, du brouillon et d une photo de 12 Mpx."""
import os;R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."));T=os.environ.get("GRIMOIRE_TMP","/tmp/grimoire");os.makedirs(T,exist_ok=True)
import http.server,threading,functools
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8125),functools.partial(H,directory=R)); threading.Thread(target=srv.serve_forever,daemon=True).start()
from PIL import Image; import numpy as np
Image.fromarray((np.random.rand(3024,4032,3)*255).astype('uint8')).resize((4032,3024)).save(T+'/12mp.jpg',quality=70)
B='http://localhost:8125/'; err=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-fake-device-for-media-stream','--use-fake-ui-for-media-stream']); c=b.new_context(viewport={'width':393,'height':851},device_scale_factor=1,has_touch=True,is_mobile=True,locale='fr-FR',permissions=['camera']); g=c.new_page(); g.on('pageerror',lambda e:err.append(str(e)[:300])); g.on('console',lambda m:m.type=='error' and err.append(m.text[:200]))
    g.goto(B+'#/carte/hedera-helix'); g.wait_for_selector('[data-trouver]'); g.click('[data-trouver]'); g.click('[data-photo]'); g.wait_for_selector('#viseur[open] video'); g.wait_for_function("document.querySelector('#viseur video').videoWidth>0"); g.wait_for_timeout(400); g.screenshot(path=T+'/v1.png'); print('video',g.evaluate("[document.querySelector('#viseur video').videoWidth,document.querySelector('#viseur video').videoHeight]"))
    g.click('.declic'); g.wait_for_function("!document.querySelector('[value=ok]').disabled"); print('viseur ferme',g.evaluate("!document.querySelector('#viseur').open && !document.querySelector('#viseur video')")); g.wait_for_timeout(200); g.screenshot(path=T+'/v2.png'); g.click('[value=ok]'); g.wait_for_timeout(2600)
    g.reload(); g.wait_for_selector('.carte'); print('gardee apres rechargement',g.locator('.tourne .trouvee').count())
    g.goto(B+'#/carte/viola-odorata'); g.wait_for_timeout(300); g.click('[data-trouver]'); g.fill('[name=lieu]','Pech-David')
    with g.expect_file_chooser() as fc: g.click('[data-galerie]')
    print('brouillon',g.evaluate("localStorage['grimoire-encours']")); g.reload(); g.wait_for_selector('#boite[open]'); print('repris apres fermeture:',g.input_value('[name=lieu]'),'|',g.inner_text('#mot'))
    g.set_input_files('#boite input[type=file]',T+'/12mp.jpg'); g.wait_for_function("!document.querySelector('[value=ok]').disabled",timeout=30000); g.click('[value=ok]'); g.wait_for_timeout(2600)
    print('photos',g.evaluate("""new Promise(r=>{const q=indexedDB.open('grimoire-trottoirs');q.onsuccess=()=>{const t=q.result.transaction('trouvailles').objectStore('trouvailles').getAll();t.onsuccess=async()=>r(await Promise.all(t.result.map(async e=>{const b=await createImageBitmap(e.photo);return [e.id,b.width,b.height,Math.round(e.photo.size/1024)+' Ko',e.lieu]})))}})""")); g.goto(B+'#/quetes'); g.wait_for_timeout(200); print('erreurs',err); b.close()
import cv2; cv2.imwrite(T+'/v.jpg',np.hstack([cv2.imread(T+'/v1.png'),cv2.imread(T+'/v2.png')]))
