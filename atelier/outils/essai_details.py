"""Les corrections de l'essai-75 : tout recolter d'un coup, messages au-dessus des fenetres, fenetres qui se suivent, echoppe sans client perdu, niveau, pucerons, dates locales, sauvegarde relue, recompressee, abimee ou coupee."""
import os;R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."));T=os.environ.get("GRIMOIRE_TMP","/tmp/grimoire");os.makedirs(T,exist_ok=True)
import http.server,threading,functools,datetime,zipfile
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=R));threading.Thread(target=srv.serve_forever,daemon=True).start();B=f'http://127.0.0.1:{srv.server_port}/';er=[]
PLANT="const n=Date.now(),mk=(id,x,g=1)=>({id,seme:n,t:n,g,eau:n+30*HEURE,n:0,soif:0,puc:n+99*JOUR,...x});"
# tout le deck, photos comprises, l'album, les lectures, les choix et les pieces
EMPREINTE="""async()=>{const h=async b=>[...new Uint8Array(await crypto.subtle.digest('SHA-1',await b.arrayBuffer()))].join('').slice(0,12),o=[];for(const e of[...D.values()].sort((a,b)=>a.id<b.id?-1:1))for(const f of finds(e))o.push([e.id,f.k,f.date,f.lieu,f.note,...await Promise.all(f.photos.map(h))].join());for(const a of AL.values())o.push(a.id,...await Promise.all(a.photos.map(h)));return[o.join('|'),LU.size,CHOIXG.size,JA.pieces,JA.tuiles.length]}"""
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    def neuf(quand=None):
        x=b.new_context(viewport={'width':360,'height':780},has_touch=True,is_mobile=True,locale='fr-FR',timezone_id='Europe/Paris',service_workers='block',accept_downloads=True);g=x.new_page();g.on('pageerror',lambda e:er.append(str(e)[:300]))
        if quand:g.clock.install(time=quand)
        g.goto(B);g.wait_for_selector('.carte');return x,g
    x,g=neuf(datetime.datetime(2027,1,2,0,30));E=g.evaluate
    # dates : il est minuit et demi a Toulouse, encore la veille en temps universel
    assert E("[aujourdhui(),jourDe('2027-01-01T23:10:00.000Z')]")==['2027-01-02','2 janvier 2027']
    assert E("[[1,2,3,4,11,12],[4,5,6],[10],[1,2,3,4,5,6,7,8,9,10,11,12],[8,9,10]].map(quandF)")==['de novembre à avril',"d'avril à juin",'en octobre',"toute l'année","d'août à octobre"];print('dates ok')
    E("async()=>{for(const q of C.plantes.slice(0,120)){const x={id:q.id,date:'2026-12-20',lieu:'',note:'',photo:null,maj:1};await tx('trouvailles','readwrite',s=>s.put(x));D.set(q.id,x)}offrir();badges();await garderJ()}");g.clock.run_for(9000)
    # seize plantes mures, dont quatre en essai de geante : seize envols, une seule ecriture
    E("()=>{"+PLANT+"const L=C.plantes.slice(0,120).filter(p=>p.milieux.includes('pelouse')&&p.id!=='trifolium-repens');JA.tuiles=Array.from({length:16},(_,i)=>{const x=i%4,y=i/4|0;return{s:'pelouse',x,y,p:x<2&&y<2?mk('trifolium-repens',{geant:{id:7,x,y,c:3}}):mk(L[i].id)}});JA.pieces=0;JA.gagnees=0;location.hash='#/jardin'}");g.wait_for_timeout(400)
    E("()=>{window.R0=Math.random;Math.random=()=>.99;window.EC=0;const gj=IDBObjectStore.prototype.put;IDBObjectStore.prototype.put=function(...a){if(this.name==='jeu')EC++;return gj.apply(this,a)}}");g.locator('[data-recolter]').click();r=E("[document.querySelectorAll('.envol').length,JA.dechets,Object.values(JA.recoltes).reduce((a,b)=>a+b,0),JA.pieces===JA.gagnees&&JA.pieces>0,EC,$('#mot').textContent.startsWith('16 récoltes')]");print('tout recolter',r);assert r[:4]==[16,16,16,True] and r[4]<4 and r[5];E("Math.random=R0")
    # une geante seule, puis une recolte simple
    E("()=>{"+PLANT+"for(const t of JA.tuiles)t.p=mk('trifolium-repens',t.x<2&&t.y<2?{geant:{id:9,x:t.x,y:t.y,c:0}}:{});Math.random=()=>0;majJardin();gesteGeantes({essaig:'9'});Math.random=R0}");g.clock.run_for(900);assert E("[document.querySelectorAll('.envol').length,JA.geants['trifolium-repens'],$('#choix').open]")==[4,1,True];E("$('#choix').close()")
    # une plante mure avant l'heure de l'attaque y echappe, les autres non
    assert E("()=>{"+PLANT+"const d=pousseMs(P['bellis-perennis']),f=(g,k)=>{const t={s:'pelouse',x:50,y:50,p:mk('bellis-perennis',{puc:n+k*d},g)};avancer(t,n+30*HEURE,-1);return!!t.p.inf};return[f(.9,.2),f(.5,.1),f(.9,.05)]}")==[False,True,True];print('pucerons ok')
    # deux fenetres de suite : la seconde garde son fond et se ferme en touchant a cote
    E("()=>{AL.set('a1',{id:'a1',photos:[new Blob(['x'],{type:'image/jpeg'})],date:'2027-01-01',lieu:'',note:'',nom:'',maj:1});location.hash='#/carte/viola-odorata'}");g.wait_for_timeout(300);E("choisirPhoto('viola-odorata')");g.locator('[data-photo-de]').click();g.wait_for_timeout(300)
    assert E("[!$('#fondchoix').hidden,$('#choix').classList.contains('vif')]")==[True,True];g.mouse.click(180,20);g.wait_for_timeout(300);assert E("[$('#choix').open,$('#fondchoix').hidden]")==[False,True];E("AL.delete('a1')")
    # un message se voit par-dessus une fenetre, et le suivant attend son tour
    E("()=>{MOTS.length=0;trouver('viola-odorata');mot('Premier');motApres('Second')}");g.clock.run_for(400);assert E("(()=>{const m=$('#mot');return[m.matches(':popover-open'),m.textContent,getComputedStyle(m).opacity>0]})()")==[True,'Premier',True];g.clock.run_for(3300);assert E("$('#mot').textContent")=='Second';E("$('#boite').close()");print('fenetres ok')
    # arreter une partie ne change pas le niveau
    E("()=>{jx('jumelles').niv=4;jouer('jumelles')}");g.wait_for_timeout(200);E("finir(false,'Partie arrêtée')");assert E("jx('jumelles').niv")==4
    # l'echoppe, en vitesse : aucun client qui attend ne perd sa derniere reponse, ni son indice
    r=E("""()=>{let mal=0,n=0;for(let k=0;k<90;k++){delete PREP.echoppe;jx('echoppe').niv=1+k%6;jouer('echoppe');const S=PJ;cancelAnimationFrame(S.raf);for(let e=0;e<12;e++){while(S.clients.length<3&&S.arrives<S.total)arrivee();const c=S.clients[S.actif];if(!c)break;if(k%3===0&&!c.aide){S.loupes=3;loupe()}const i=S.etal.findIndex(c.d.ok);if(i<0){mal++;break}
      const p=S.etal[i];S.clients.splice(S.actif,1);S.actif=0;n++;regarnir(i,p);if(new Set(S.etal).size!==S.etal.length)mal++;for(const c of S.clients)if(!S.etal.some(y=>c.d.ok(y)&&(!c.aide||c.aide.includes(y.id))))mal++;fileJ()}S.lot=0;stopJ()}return[n,mal]}""");print('echoppe',r);assert r==[1080,0];x.close()
    # --- sauvegarde
    x,g=neuf();E=g.evaluate
    E("""async()=>{const im=k=>{const c=document.createElement('canvas');c.width=c.height=60;const x=c.getContext('2d');x.fillStyle=`hsl(${k*40} 80% 50%)`;x.fillRect(0,0,60,60);return new Promise(ok=>c.toBlob(ok,'image/jpeg'))};
      for(const[i,q]of C.plantes.slice(0,8).entries())await garderT(q.id,[{k:'a',date:'2026-12-0'+(i+1),lieu:'Rue é',note:'n',photos:[await im(i),await im(i+9)]},{k:'b',date:'2027-01-01',lieu:'',note:'',photos:[await im(i+3)]}]);
      await rangerA({id:'al1',photos:[await im(1),await im(2)],date:'2027-01-01',lieu:'x',note:'',nom:'y'});await marquer('sol',true);await choisirGuide('sol','quiz');offrir();JA.pieces=555;await garderJ();location.hash='#/sauvegarde'}""");g.wait_for_timeout(300);avant=E(EMPREINTE)
    with g.expect_download() as d:g.locator('[data-sauver]').click()
    d.value.save_as(T+'/a.zip');z=zipfile.ZipFile(T+'/a.zip');assert z.testzip() is None;x.close()
    with zipfile.ZipFile(T+'/b.zip','w',zipfile.ZIP_DEFLATED) as y:
        for n in z.namelist():y.writestr(n,z.read(n))
    open(T+'/c.zip','wb').write(b'PK pas un zip'*30)
    def rendre(g,f):
        with g.expect_file_chooser() as c:g.locator('[data-restaurer]').click()
        c.value.set_files(f'{T}/{f}.zip');g.wait_for_timeout(900);return g.inner_text('#mot')
    for f in 'ab':
        x,g=neuf();g.evaluate("location.hash='#/sauvegarde'");g.wait_for_timeout(200);assert "n'est pas une sauvegarde" in rendre(g,'c');m=rendre(g,f),rendre(g,f);assert m==('8 cartes restaurées','Ton grimoire avait déjà tout') and g.evaluate(EMPREINTE)==avant,(f,m);g.reload();g.wait_for_selector('#menu a');g.wait_for_timeout(300);assert g.evaluate(EMPREINTE)==avant;x.close()
    x,g=neuf();g.evaluate("()=>{location.hash='#/sauvegarde';const o=IDBObjectStore.prototype.put;let n=0;IDBObjectStore.prototype.put=function(v){if(this.name==='trouvailles'&&++n>3)throw new DOMException('x','QuotaExceededError');return o.call(this,v)}}");g.wait_for_timeout(200);assert 'plein' in rendre(g,'a') and g.evaluate('D.size')==3;print('sauvegardes ok');b.close()
print('erreurs',er)
