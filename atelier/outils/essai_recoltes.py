"""Essai des trouvailles multiples, de l'album vers la carte, des recoltes et de leur qualite, de la lecture du jour. Part de la version en ligne avec une progression, met a jour. python3 essai_recoltes.py [commit]"""
import os;R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."));T=os.environ.get("GRIMOIRE_TMP","/tmp/grimoire");os.makedirs(T,exist_ok=True)
import http.server,threading,functools,shutil,subprocess,sys,zipfile,json
from playwright.sync_api import sync_playwright
REF=sys.argv[1] if len(sys.argv)>1 else 'HEAD'
W=T+'/srvr';A=W+'/g';shutil.rmtree(W,ignore_errors=True);os.makedirs(A);subprocess.run(f'git -C {R} archive {REF} | tar x -C {A}',shell=True,check=True)
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8147),functools.partial(H,directory=W));threading.Thread(target=srv.serve_forever,daemon=True).start();B='http://127.0.0.1:8147/g/';err=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-fake-ui-for-media-stream','--use-fake-device-for-media-stream']);c=b.new_context(viewport={'width':393,'height':851},device_scale_factor=1.5,has_touch=True,is_mobile=True,locale='fr-FR',timezone_id='Europe/Paris',accept_downloads=True,permissions=['camera']);g=c.new_page()
    g.on('console',lambda m:m.type=='error' and err.append(m.text[:200]));g.on('response',lambda r:r.status>=400 and err.append(r.url[-70:]));g.on('pageerror',lambda e:err.append('EXC '+str(e)[:400]));att=g.wait_for_timeout;E=g.evaluate
    def S(x,**k):g.screenshot(path=T+f'/r-{x}.png',**k)
    def va(h):
        g.goto(B+h);att(500);d=E("document.documentElement.scrollWidth-innerWidth");assert d<=0,(h,d)
    g.goto(B);g.wait_for_selector('.carte')
    E("""async()=>{const im=async n=>(await fetch('img/photos/'+n+'.webp')).blob();
      for(const id of['viola-odorata','taraxacum-officinale','urtica-dioica']){const x={id,date:'2026-11-0'+(id.length%9+1),lieu:'Rue A',note:'n',photo:await im(id==='taraxacum-officinale'?'bellis-perennis':id),maj:Date.now()-5*864e5};await tx('trouvailles','readwrite',s=>s.put(x));D.set(id,x)}
      for(const[i,l]of[['a1',['bellis-perennis','hedera-helix']],['a2',['viola-odorata']]]){const e={id:i,photos:await Promise.all(l.map(im)),date:'2026-12-20',lieu:'Canal',note:'au pied du mur',nom:'',maj:1};await tx('album','readwrite',s=>s.put(e));AL.set(i,e)}
      offrir();Object.assign(JA,{pieces:900,recoltes:{'viola-odorata':4,'urtica-dioica':3},xp:{main:100,sagesse:20},xpInit:1,perso:{nom:'Test',voie:'ruse',look:NEUF(),porte:{tete:'foulard'},cree:1},objets:['foulard'],pts:{ruse:2}});JA.jeux.averse={las:0,t:Date.now(),n:3,niv:2,rec:41};await garderJ()}""")
    av=E("[palier(100).n,palier(20).n,talent('main'),talent('sagesse'),talent('ruse')]");k=5 if E('JA.v')<11 else 1 # avant la version 11, les talents comptaient sur vingt
    g.wait_for_function("navigator.serviceWorker.controller",timeout=60000);att(6000)
    for x in os.listdir(A):
        q=A+'/'+x;shutil.rmtree(q) if os.path.isdir(q) else os.remove(q)
    subprocess.run(f'cd {R} && tar c --exclude=.git --exclude=atelier . | tar x -C {A}',shell=True,check=True)
    E("navigator.serviceWorker.getRegistration().then(r=>r.update())");g.wait_for_selector('#bandeau .bouton:visible',timeout=120000);g.click('#bandeau .bouton');att(3500);g.wait_for_selector('#menu a')
    print('apres mise a jour',E("[C.version,D.size,AL.size,JA.v,JA.pieces,JSON.stringify(JA.panier),JSON.stringify(JA.meill),JSON.stringify(JA.objets),JA.jeux.averse.rec]"));ap=E("[palier(JA.xp.main).n,palier(JA.xp.sagesse).n,talent('main'),talent('sagesse'),talent('ruse')]");print('talents gardes',av,ap);assert ap[2:]==av[2:] if k==1 else all(y>=k*x for x,y in zip(av,ap))
    # album -> carte neuve, toutes les photos d'un coup
    va('#/album/a1');S('album');g.click('[data-reconnue]');att(300);g.fill('#choix input','paquer');att(200);S('choisir');g.click('[data-pour=bellis-perennis]');g.wait_for_selector('#boite[open]');att(600);S('forme');print('reprise',E("[document.querySelectorAll('.tr-photos .apercu').length,document.querySelector('[name=lieu]').value,document.querySelector('[name=date]').value]"));g.click('[value=ok]');att(3000);print('neuve',E("[nFois('bellis-perennis'),photosMoi(D.get('bellis-perennis')).length,AL.size,JA.graines['bellis-perennis']]"));S('carte',full_page=False)
    # carte -> photo de l'album, plante deja trouvee
    va('#/carte/viola-odorata');S('avant');g.click('[data-delalbum]');att(300);S('delalbum');g.click('[data-photo-de]');att(300);S('question');print('choix',g.inner_text('#choix').replace('\n',' / '));g.click('#choix [data-v="+"]');g.wait_for_selector('#boite[open]');att(300);g.click('[value=ok]');att(800);print('deux fois',E("[nFois('viola-odorata'),AL.size,D.get('viola-odorata').date,D.get('viola-odorata').fois[0].lieu]"));E("document.querySelector('.tr-moi').scrollIntoView({block:'center'})");att(400);S('moi')
    g.click('.tr-moi [data-pile-pas="1"]');att(200);print('photo',g.inner_text('.tr-moi figcaption:not(.off)'))
    with g.expect_download() as d:g.click('[data-tgalerie]')
    print('galerie',d.value.suggested_filename);h=E("D.get('viola-odorata').dos||''");g.click('[data-tdos]');att(400);print('dos',h,'->',E("D.get('viola-odorata').dos"));g.evaluate("scrollTo(0,0)");g.click('.barre [data-tourne]');att(900);S('dos')
    with g.expect_download() as d:g.click('[data-dgalerie]')
    print('galerie du dos',d.value.suggested_filename)
    # une troisieme fois par la camera, puis modifier, puis effacer
    g.click('[data-trouver]');g.wait_for_selector('#boite[open]');assert g.locator('[value=ok]').is_disabled();g.click('[data-photo]');g.wait_for_selector('.declic');att(900);g.click('.declic');att(700);g.set_input_files('#boite input[type=file]',[R+'/img/photos/viola-odorata.webp',R+'/img/photos/urtica-dioica.webp']);g.wait_for_function("document.querySelectorAll('.tr-photos .apercu').length===3");S('forme3');g.click('[data-ote="1"]');g.click('[value=ok]');att(900);print('trois',E("[nFois('viola-odorata'),photosMoi(D.get('viola-odorata')).length]"))
    g.click('[data-tmodif]');g.wait_for_selector('#boite[open]');g.fill('[name=note]','Changée');g.click('[value=ok]');att(700);print('modif',E("[nFois('viola-odorata'),finds(D.get('viola-odorata')).map(f=>f.note+f.photos.length).join()]"))
    va('#/');E("scrollTo(0,300)");att(400);S('grille')
    # jardin
    E("""()=>{const n=Date.now();delete JA.ilot;JA.tuiles=[['trottoir','viola-odorata'],['pelouse','taraxacum-officinale'],['trottoir','urtica-dioica'],['pelouse','bellis-perennis']].map(([s,id],i)=>({s,x:i,y:0,p:{id,seme:n,t:n,g:i?1:.6,eau:n+9e7,n:0,soif:0,puc:n+9e9}}));garderJ()}""");va('#/jardin');S('jardin');g.click('[data-tuile="0"]');att(300);E("document.querySelector('.rc-chances').open=true");att(200);S('chances');g.keyboard.press('Escape');n=E("JA.pieces");g.click('[data-tuile="1"]');att(300);S('recolte');print('une',g.inner_text('#mot'));g.click('[data-recolter]');att(300);print('tout',g.inner_text('#mot'),E("[JA.pieces]"),n)
    # tirages : jamais extreme sans trois trouvailles
    print('tirages',E("(()=>{const q={soif:0,vers:1,fert:1,g:1},r={};for(const id of['bellis-perennis','viola-odorata']){r[id]=[0,0,0,0];for(let i=0;i<4000;i++)r[id][tirerQ(P[id],q,-1).k]++}return JSON.stringify(r)})()"))
    E("""()=>{let k=0;for(const p of C.plantes.filter(p=>p.famille==='Lamiacées'||p.famille==='Urticacées'||p.n<60)){const q=p.famille==='Urticacées'?3:p.famille==='Lamiacées'?1+(k++%3):k++%4;for(let i=0;i<=k%3;i++)rangerR(p,q);JA.recoltes[p.id]=1}garderJ()}""");va('#/recoltes');S('arbre',full_page=True);va('#/recoltes/panier');att(400);S('panier');g.click('[data-filtreq="3"]');att(300);S('panier3');g.click('.rc-panier button');att(300);S('fiche')
    # personnage, lecture, jeux
    E("JA.badges.push({t:'x',p:3,q:1});JA.pieces=300;garderJ()");va('#/perso');E("document.querySelector('.rc-lignes').scrollIntoView()");att(300);S('perso');a=E("[prixPoint('main'),JA.pieces,gagneP('main')]");g.click('[data-talent=main]');att(200);print('point',a,E("[prixPoint('main'),JA.pieces,gagneP('main')]"));g.click('[data-place=main]');att(300);S('objets');g.keyboard.press('Escape')
    va('#/guides');S('guides');E("JA.pieces=1000;JA.quiz.vu=jourN();JA.lect.vu=jourN()-1;verifierQuiz()");att(1500);print('sans lecture',E("JA.pieces"),g.inner_text('#bandeau'));S('bandeau');E("marquer('toucher',true)");att(300);print('lue',g.inner_text('#mot'),E("JA.lect.fait===jourN()"));E("JA.pieces=1000;JA.quiz.vu=JA.lect.vu=jourN()-2;JA.quiz.fait=JA.lect.fait=0;verifierQuiz()");att(1400);print('les deux',E("JA.pieces"),g.inner_text('#bandeau'))
    # lecture du jour : décocher l'annule, recocher un chapitre déjà lu hier ne compte pas
    print('lecture',E("""async()=>{const l=new Map(LU),s={...JA.lect},J=()=>JA.lect.fait===jourN()&&lectureFaite(),r=[];LU.clear();JA.lect={vu:jourN(),fait:0};
      await marquer('mots',true);r.push(J());await marquer('mots',false);r.push(J());await marquer('mots',true);r.push(J());await marquer('mots',false);
      LU.set('fleur',{id:'fleur',quand:new Date(Date.now()-864e5).toISOString()});r.push(J());await marquer('fleur',false);await marquer('fleur',true);r.push(J());await marquer('fruit',true);r.push(J());
      for(const k of['fleur','fruit'])await marquer(k,false);LU.clear();for(const[k,x]of l)LU.set(k,x);JA.lect=s;garderJ();
      if(r.join()!=='true,false,true,false,false,true')throw Error('lecture du jour '+r);return r}"""))
    E("(async()=>{for(const x of GUIDES())LU.set(x.id,{id:x.id,quand:new Date().toISOString()});JA.pieces=1000;JA.quiz.vu=jourN();JA.lect.vu=jourN()-3;JA.lect.fait=0;verifierQuiz()})()");print('tout lu',E("JA.pieces"))
    va('#/jeux');S('jeux');va('#/jeu/averse');E("document.querySelector('.pz-regles').open=false");S('seuil');E("document.querySelector('[data-jouer]').click()");att(500);E("PJ.lot=12.5;majBarre()");att(100);S('enjeu');E("finir(true)");att(400);S('bilan');print('bilan',g.inner_text('.bilan .gain'));va('#/quetes');print('medailles',E("JA.badges.map(b=>b.t).join()"))
    # sauvegarde, puis reunion avec un telephone vide et avec un telephone plus avance
    va('#/sauvegarde')
    with g.expect_download() as d:g.click('[data-sauver]')
    d.value.save_as(T+'/r.zip');print('zip',zipfile.ZipFile(T+'/r.zip').testzip(),[n for n in zipfile.ZipFile(T+'/r.zip').namelist() if 'viola' in n])
    etat="JSON.stringify([...D.values()].map(e=>[e.id,e.dos,finds(e).map(f=>[f.k,f.date,f.lieu,f.note,f.photos.map(b=>b.size)])]).sort())+JSON.stringify([JA.panier,JA.meill,JA.recoltes,JA.xp])";x=E(etat);E("(async()=>{for(const s of['trouvailles','album','jeu'])await tx(s,'readwrite',x=>x.clear())})()");g.reload();g.wait_for_selector('#menu a');att(500)
    def rend():
        va('#/sauvegarde')
        with g.expect_file_chooser() as f:g.click('[data-restaurer]')
        f.value.set_files(T+'/r.zip');att(1500)
    rend();y=E(etat);print('restaure identique',x==y,E("D.size"));x!=y and print(x[:600],'\n',y[:600])
    E("(async()=>{const L=finds(D.get('viola-odorata'));await garderT('viola-odorata',[L[0],{k:'zz',date:'2027-01-01',lieu:'ici',note:'',photos:L[0].photos}])})()");att(300);rend();print('reunis',E("finds(D.get('viola-odorata')).map(f=>f.k)"));g.reload();g.wait_for_selector('#menu a');print('relu',E("[nFois('viola-odorata'),photosMoi(D.get('viola-odorata')).length]"))
    # effacer la premiere trouvaille, puis tout
    va('#/carte/viola-odorata')
    for i in range(4):
        g.click('[data-tmodif]');g.wait_for_selector('#boite[open]');g.click('[data-retirer]');g.click('#choix [data-oui]');att(500)
    print('retiree',E("D.has('viola-odorata')"),g.locator('.tr-moi').count());b.close()
print('erreurs',err)
