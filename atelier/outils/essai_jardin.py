"""Joue a Petit Jardin et aux mini-jeux avec une horloge simulee, puis mise a jour, sauvegarde et restauration. Captures dans /tmp/grimoire. Ex. : python3 essai_jardin.py [largeur]"""
import os;R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."));T=os.environ.get("GRIMOIRE_TMP","/tmp/grimoire");os.makedirs(T,exist_ok=True)
import http.server,threading,functools,sys,json,datetime
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8142),functools.partial(H,directory=R)); threading.Thread(target=srv.serve_forever,daemon=True).start(); B='http://127.0.0.1:8142/'
LG=int(sys.argv[1]) if len(sys.argv)>1 else 393; er=[]
IDS="bellis-perennis hedera-helix taraxacum-officinale urtica-dioica viola-odorata cymbalaria-muralis lamium-purpureum stellaria-media trifolium-repens plantago-lanceolata senecio-vulgaris chelidonium-majus".split()
SEME="""async l=>{for(const id of l){const x={id,date:'2026-12-20',lieu:'',note:'',photo:null,maj:Date.now()};await tx('trouvailles','readwrite',s=>s.put(x));D.set(id,x)}for(const id of ['deux','feuilles','lait','vies','fruits','familles']){const x={id,quand:new Date().toISOString()};await tx('lus','readwrite',s=>s.put(x));LU.set(id,x)}}"""
def ouvrir(p,sw='block',quand=datetime.datetime(2026,12,29,11,0)):
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); x=b.new_context(viewport={'width':LG,'height':780},device_scale_factor=1.6,has_touch=True,is_mobile=True,locale='fr-FR',timezone_id='Europe/Paris',service_workers=sw,accept_downloads=True); g=x.new_page()
    g.on('pageerror',lambda e:er.append(str(e)[:400])); g.on('console',lambda m:m.type=='error' and er.append(m.text[:200])); g.on('response',lambda r:r.status>=400 and er.append(f'{r.status} {r.url[-60:]}'))
    if quand: g.clock.install(time=quand)
    return b,g
def aller(g,h): g.evaluate("h=>location.hash=h",h); g.wait_for_timeout(350)
vue=lambda g,n:g.screenshot(path=f'{T}/j-{n}.png')
# semer chaque tuile libre, la graine la plus nombreuse d'abord, en variant les plantes
TOUT="""()=>{JA.tuiles.forEach((t,i)=>{if(t.p||t.r||t.st)return;const n=x=>JA.tuiles.filter(u=>u.p?.id===x).length,id=Object.keys(JA.graines).filter(x=>P[x].milieux.includes(t.s)).sort((a,b)=>JA.graines[b]-JA.graines[a]||n(a)-n(b))[0];if(id)semer(i,id)});majJardin()}"""
def etat(g): return g.evaluate("JSON.stringify(JA.tuiles.map(t=>[t.s,t.p&&t.p.id,t.p&&+t.p.g.toFixed(2),t.p&&+humide(t).toFixed(2),t.p&&t.p.mort||0]))")
def saut(g,h):
    for _ in range(int(h//6)): g.clock.fast_forward(6*3600*1000)
    g.wait_for_timeout(250)
def essai(p):
    b,g=ouvrir(p); g.goto(B); g.wait_for_selector('.carte'); g.evaluate(SEME,IDS); aller(g,'#/jardin'); assert g.evaluate('JA.pieces')==100 and len(json.loads(g.evaluate('JSON.stringify(JA.graines)')))==12
    g.evaluate("window.PUC=pucerons"); g.evaluate(TOUT); g.wait_for_timeout(200); print('semees      ',etat(g)); g.evaluate("JA.ton.eau=300"); g.locator('[data-arroser]').click(); g.wait_for_timeout(400); print('arrosees    ',etat(g),'eau',g.evaluate('Math.round(JA.ton.eau)'))
    g.evaluate("JA.tuiles.forEach(t=>t.p.puc=Date.now()+99*JOUR);JA.pieces=900;garderJ()"); saut(g,24); print('+1 jour     ',etat(g)); g.locator('[data-arroser]').click(); g.wait_for_timeout(400)
    if g.locator('[data-seau]').count(): print('il manque   ',g.locator('[data-seau]').inner_text()); g.locator('[data-seau]').click(); g.wait_for_timeout(300)
    print('arrosees    ',etat(g),'pieces',g.evaluate('JA.pieces')); saut(g,30); g.evaluate("JA.ton.eau=200"); g.locator('[data-arroser]').click(); g.wait_for_timeout(300); saut(g,30); print('+3,5 jours  ',etat(g)); vue(g,'mure')
    n=g.evaluate("JA.tuiles.filter(t=>t.p&&etat(t).mure).length"); a=g.evaluate('JA.pieces'); g.locator('[data-recolter]').click(); g.wait_for_timeout(800); print('recoltes    ',n,'pieces',a,'->',g.evaluate('JA.pieces'),etat(g))
    # pucerons, voisine aromatique, ruche, engrais
    regles=g.evaluate("""()=>{const n=Date.now(),mk=(id,g=.5)=>({id,seme:n,t:n,g,eau:n+30*HEURE,n:0,soif:0,puc:n+99*JOUR});JA.tuiles=[{s:'pelouse',p:mk('trifolium-repens')},{s:'pelouse',p:null},{s:'pelouse',p:mk('trifolium-repens')},{s:'pelouse',p:mk('trifolium-repens')},{s:'pelouse',p:null}];JA.tuiles.forEach((t,i)=>{t.x=i;t.y=0});const T=JA.tuiles,p=P['trifolium-repens'],o={};
      T[0].p.inf=n;const a={s:'pelouse',p:{...T[0].p}},b={s:'pelouse',p:{...T[0].p,inf:0}};avancer(a,n+20*HEURE,0);avancer(b,n+20*HEURE,0);o.puceron_moitie=+((a.p.g-.5)/(b.p.g-.5)).toFixed(2);
      T[0].p.inf=0;T[0].p.puc=n-1;T[1].p=mk('mentha-suaveolens');avancer(T[0],n+HEURE,0);o.protegee=!T[0].p.inf;T[1].p=null;T[0].p.puc=n-1;avancer(T[0],n+2*HEURE,0);o.attaquee=!!T[0].p.inf;
      const v=valeur(p,T[2].p,2);T[1].r='ruche';o.ruche=[v,valeur(p,T[2].p,2),valeur(p,T[3].p,3)];soin('vers',2);o.vers=valeur(p,T[2].p,2);const g0=T[3].p.g;soin('purin',3);o.purin_h=Math.round((T[3].p.g-g0)*pousseMs(p)/HEURE);o.vent=[parVent(P['urtica-dioica']),parVent(P['bellis-perennis'])];
      const e=JSON.stringify(T.map(t=>t.p&&t.p.g)),h=T.map(t=>t.p&&humide(t).toFixed(3)).join();JA.voile=Date.now();return o}""")
    print('regles      ',regles)
    assert regles['puceron_moitie']==.5 and regles['protegee'] and regles['attaquee']
    a1,a2,a3=regles['ruche']
    assert regles['purin_h']==0 and a1<a2==a3<regles['vers']
    e=etat(g); saut(g,24*12); g.evaluate('avancerTout()'); print('voile 12 j  ',etat(g)==e); g.evaluate("JA.voile=0;garderJ()"); aller(g,'#/marche'); aller(g,'#/jardin')
    # sauvegarde, puis dix jours d'oubli
    aller(g,'#/sauvegarde')
    with g.expect_download() as d: g.locator('[data-sauver]').click()
    z=T+'/jardin.zip'; d.value.save_as(z); avant=g.evaluate('JSON.stringify([JA.pieces,JA.tuiles.length,JA.recoltes,JA.soins])'); aller(g,'#/jardin'); av=etat(g)
    saut(g,24*10); g.evaluate('majJardin()'); print('+10 jours   ',etat(g)); vue(g,'morte'); print('a faire',g.evaluate('aFaire()'))
    # telephone neuf, deux semaines plus tard : le jardin reprend ou il en etait
    g.evaluate("async()=>{for(const s of['trouvailles','jeu','lus'])await tx(s,'readwrite',x=>x.clear())}"); g.reload(); g.wait_for_selector('#menu a'); print('neuf        ',g.evaluate('[JA.pieces,D.size]')); aller(g,'#/sauvegarde')
    with g.expect_file_chooser() as f: g.locator('[data-restaurer]').click()
    f.value.set_files(z); g.wait_for_timeout(900); print('restaure    ',g.evaluate('JSON.stringify([JA.pieces,JA.tuiles.length,JA.recoltes,JA.soins])')==avant,etat(g)); print('avant       ',av); aller(g,'#/jardin'); vue(g,'rendu')
    print('quitter en pleine partie'); aller(g,'#/jeu/echoppe'); g.locator('[data-jouer]').click(); g.wait_for_timeout(300); g.clock.run_for(2500); vue(g,'jeu'); i=g.evaluate("PJ.etal.findIndex(PJ.clients[0].d.ok)"); g.locator(f'[data-plante="{i}"]').click(); g.wait_for_timeout(150); a=g.evaluate('JA.pieces'); g.evaluate('history.back()'); g.wait_for_timeout(400); print('arretee',g.evaluate('[!!PJ,document.body.className,JA.pieces]'),a); b.close()
if __name__=='__main__':
    with sync_playwright() as p: essai(p)
    print('erreurs',er)
