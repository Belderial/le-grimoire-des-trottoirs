"""La carte : position du telephone, choix a la main, points, retour, brouillon, sauvegarde, hors ligne, et la mise a jour depuis l'ancienne version (argument : commit)."""
import os,sys,re,io,json,zipfile,tarfile,shutil,subprocess,http.server,threading,functools
from playwright.sync_api import sync_playwright
from PIL import Image
R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'));T=os.environ.get('GRIMOIRE_TMP','/tmp/grimoire');os.makedirs(T,exist_ok=True);REF=sys.argv[1]
S=T+'/site';shutil.rmtree(S,ignore_errors=True);os.makedirs(S)
def poser(c=None):
    for f in os.listdir(S):(shutil.rmtree if os.path.isdir(S+'/'+f) else os.remove)(S+'/'+f)
    if c:tarfile.open(fileobj=io.BytesIO(subprocess.run(['git','-C',R,'archive',c,'--','.',':!atelier'],capture_output=True,check=True).stdout)).extractall(S,filter='data')
    else:
        for f in os.listdir(R):
            if f not in('.git','atelier'):(shutil.copytree if os.path.isdir(R+'/'+f) else shutil.copy)(R+'/'+f,S+'/'+f)
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8157),functools.partial(H,directory=S));threading.Thread(target=srv.serve_forever,daemon=True).start();B='http://localhost:8157/'
Image.new('RGB',(600,800),'#6a8f3a').save(T+'/p.jpg');err=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    x=b.new_context(viewport={'width':393,'height':851},device_scale_factor=2,has_touch=True,is_mobile=True,locale='fr-FR',timezone_id='Europe/Paris',permissions=['geolocation'],geolocation={'latitude':43.5990,'longitude':1.4437,'accuracy':9},accept_downloads=True)
    g=x.new_page();g.on('pageerror',lambda e:err.append(str(e)[:300]));g.on('request',lambda r:r.url.startswith(('http://localhost:8157','data:','blob:')) or err.append('dehors '+r.url[:90]))
    att=lambda n=350:g.wait_for_timeout(n)
    def ouvre(h):g.goto('about:blank');g.goto(B+h);g.wait_for_selector('#menu a');att()
    def photo():g.set_input_files('#boite input[type=file]',T+'/p.jpg');g.wait_for_function("!document.querySelector('#boite [value=ok]').disabled")
    fiche=lambda i:g.evaluate("i=>finds(D.get(i)).map(f=>[f.lieu,f.geo||null,f.photos.length])",i)
    # 1. deux trouvailles dans l'ancienne version, puis la mise a jour
    poser(REF);ouvre('#/carte/hedera-helix');g.evaluate("navigator.serviceWorker.ready.then(()=>1)")
    for l in('Rue du Taur','Parc'):g.click('[data-trouver]');g.fill('#boite [name=lieu]',l);photo();g.click('#boite [value=ok]');att(2700)
    avant=g.evaluate("JSON.stringify(finds(D.get('hedera-helix')).map(f=>[f.k,f.date,f.lieu,f.note,f.photos.map(b=>b.size)]))")
    poser();ouvre('#/');g.evaluate("reg.update()");g.wait_for_selector('#bandeau:not([hidden]) button',timeout=90000);g.click('#bandeau button');g.wait_for_function("v=>typeof C!=='undefined'&&C?.version===v&&D.size&&JA",arg=json.load(open(R+'/contenu.json'))['version'],timeout=30000);att(800)
    assert avant==g.evaluate("JSON.stringify(finds(D.get('hedera-helix')).map(f=>[f.k,f.date,f.lieu,f.note,f.photos.map(b=>b.size)]))"),'trouvailles changees';print('mise a jour : rien de perdu')
    # 2. placer une ancienne trouvaille a la main : pas de bouton de position, la rue ecrite est retrouvee
    ouvre('#/carte/hedera-helix');assert g.locator('[data-situer]').count()==2
    g.click('.tr-moi [data-pile-pas="1"]');g.click('.tr-moi figcaption:not(.off) [data-situer]');g.wait_for_selector('#endroit[open] canvas');att(500);assert g.locator('#endroit [data-position]').count()==0
    assert 'Taur' in g.inner_text('.pl-rue'),g.inner_text('.pl-rue');g.screenshot(path=T+'/1.png')
    g.fill('#endroit input','grand rond');g.wait_for_selector('.pl-trouve button');g.screenshot(path=T+'/2.png');g.locator('.pl-trouve button').first.click();att(500)
    q=g.locator('#endroit canvas').bounding_box();r0=g.inner_text('.pl-rue');g.mouse.move(q['x']+200,q['y']+200);g.mouse.down();g.mouse.move(q['x']+60,q['y']+320,steps=6);g.mouse.up();att(500);g.screenshot(path=T+'/9.png');assert g.inner_text('.pl-rue')!=r0,(r0,'le plan ne glisse pas')
    g.click('#endroit [data-ici]');att(600);F=fiche('hedera-helix');assert F[0][1] and not F[1][1] and F[0][2]==1,F;print('place a la main',F[0])
    g.locator('.tr-moi').scroll_into_view_if_needed();att();g.screenshot(path=T+'/3.png')
    # 3. nouvelle plante avec la position du telephone
    ouvre('#/carte/viola-odorata');g.click('[data-trouver]');photo();g.click('[data-position]');g.wait_for_function("/près/.test(document.querySelector('.pl-ou')?.textContent)");print('position',g.inner_text('.pl-ou'));g.locator('.pl-champ').scroll_into_view_if_needed();g.screenshot(path=T+'/4.png')
    with g.expect_file_chooser():g.click('[data-galerie]')
    g.reload();g.wait_for_selector('#boite[open] [data-sanslieu]');photo();g.click('#boite [value=ok]');att(2700);F=fiche('viola-odorata');assert F[0][1]=={'la':43.599,'lo':1.4437,'p':9},F;print('brouillon et position gardes')
    # position refusee, puis enregistrement pendant la recherche
    g.evaluate("void(navigator.geolocation.getCurrentPosition=(o,k)=>setTimeout(()=>k({code:1}),300))");g.click('[data-trouver]');photo();g.click('[data-position]');g.wait_for_function("/Autorise/.test(document.querySelector('.pl-ou')?.textContent)")
    g.evaluate("void(navigator.geolocation.getCurrentPosition=(o,k)=>setTimeout(()=>o({coords:{latitude:43.61,longitude:1.46,accuracy:80}}),900))");g.click('[data-position]');g.click('#boite [value=ok]');att(2000);F=fiche('viola-odorata');assert len(F)==2 and F[1][1]['lo']==1.46,F
    # modifier la note garde le lieu ; le retirer l'efface
    g.click('[data-tmodif]');g.wait_for_selector('#boite[open]');assert g.locator('#boite [data-position]').count()==0;g.fill('#boite [name=note]','coin');g.click('#boite [value=ok]');att(600);assert sum(bool(f[1]) for f in fiche('viola-odorata'))==2
    # 4. la carte
    g.goto(B+'#/');att();g.click('[data-filtre=trouvees]');att();g.screenshot(path=T+'/5.png');g.click('a.pl-carte');g.wait_for_selector('.pl-toile');att(900);g.screenshot(path=T+'/6.png');print(g.inner_text('.pl-bilan'))
    def point(i):return g.evaluate("i=>{const c=document.querySelector('.pl-toile').getBoundingClientRect(),p=lieuxT().filter(x=>x.id===i)[0],[x,y]=versXY(p.geo),v=VUEP.v;return[c.left+(x-v.x)*v.s+c.width/2,c.top+(y-v.y)*v.s+c.height/2]}",i)
    g.touchscreen.tap(*point('hedera-helix'));att(600);assert g.url.endswith('#/carte/hedera-helix'),g.url;v=g.evaluate("JSON.stringify(VUEP.v)");g.go_back();att(700);assert v==g.evaluate("JSON.stringify(VUEP.v)");print('point vers fiche, puis retour OK')
    g.click('[data-pzplus]');att();g.goto(B+'#/carte/hedera-helix');att();g.click('.tr-moi [data-pile-pas="1"]');g.click('.tr-moi figcaption:not(.off) a');att(900);assert '#/plan/hedera' in g.url;g.screenshot(path=T+'/7.png')
    vif=g.evaluate("()=>{const c=document.querySelector('.pl-toile'),d=c.getContext('2d').getImageData(c.width/2,c.height/2,1,1).data;return[...d].slice(0,3)}");assert vif==[212,42,92],vif;print('point mis en avant',vif)
    for n in range(7):g.click('[data-pzmoins]')
    att(600);g.screenshot(path=T+'/8.png')
    # la liste mene au point, qui reste marque au retour d'une fiche
    assert g.locator('.pl-liste button').count()==3;g.locator('.pl-liste button',has_text='Violette').first.click();att(900);z=g.evaluate("[VUEP.ici,VUEP.v.s,scrollY]");assert z[0].startswith('viola-odorata|') and z[1]>=.9 and z[2]==0,z;g.screenshot(path=T+'/8.png')
    m=g.locator('.pl-toile').bounding_box();g.touchscreen.tap(m['x']+m['width']/2,m['y']+m['height']/2);att(600);assert g.url.endswith('#/carte/viola-odorata'),g.url;g.go_back();att(700);assert g.evaluate("VUEP.ici")==z[0];print('liste vers point OK')
    # 5. hors ligne, sauvegarde, effacement, restauration
    x.set_offline(True);srv.shutdown();g.reload();g.wait_for_selector('.pl-toile');att(900);assert g.evaluate("!!PLAN&&!document.querySelector('.pl-dit:not([hidden])')");print('hors ligne OK')
    tout=lambda:g.evaluate("JSON.stringify(lieuxT().map(p=>[p.id,p.k,p.geo]).sort())");L=tout();g.goto(B+'#/sauvegarde');att()
    with g.expect_download() as d:g.click('[data-sauver]')
    d.value.save_as(T+'/s.zip');assert zipfile.ZipFile(T+'/s.zip').read('grimoire.json').count(b'"geo"')==3
    g.evaluate("tx('trouvailles','readwrite',s=>s.clear()).then(()=>D.clear())")
    with g.expect_file_chooser() as f:g.click('[data-restaurer]')
    f.value.set_files(T+'/s.zip');g.wait_for_function('D.size===2');att(500);assert tout()==L,(tout(),L);print('restaure identique True')
    b.close()
I=[Image.open(f'{T}/{i}.png').resize((393,851)) for i in range(1,9)];P=Image.new('RGB',(393*4,851*2));[P.paste(m,(393*(i%4),851*(i//4))) for i,m in enumerate(I)];P.save(T+'/planche.jpg',quality=85);print('erreurs',err)
