"""La verriere et la cloche : parties entieres aux six niveaux, petit et grand deck, gestes reels, erreurs, indices, pause, captures. python3 essai_familles.py"""
import os;R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'));T=os.environ.get('GRIMOIRE_TMP','/tmp/grimoire-familles');os.makedirs(T,exist_ok=True)
import http.server,threading,functools
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8171),functools.partial(H,directory=R)); threading.Thread(target=srv.serve_forever,daemon=True).start();B='http://127.0.0.1:8171/';err=[]
# Le meilleur tir : le plus grand groupe de la famille, d'abord avec la bulle chargee.
TIR="""()=>{const S=PJ;if(!S||S.vol||S.bloc)return null;let m=null;for(let i=5;i<=85;i++){const a=Math.PI*i/90,t=vrTrajet(a);if(!t.but)continue;S.G.set(t.but,S.a);const n=vrGroupe(t.but,p=>p.famille===S.a.famille).size;S.G.delete(t.but);const r=+t.but.split(',')[0],v=n*10-r;if(!m||v>m.v)m={v,a,n}}return m}"""
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    def page(w,h):
        g=b.new_page(viewport={'width':w,'height':h},has_touch=True,is_mobile=True,device_scale_factor=1.5);g.on('pageerror',lambda e:err.append(str(e)[:300]));g.goto(B);g.wait_for_selector('#menu a');g.wait_for_timeout(300);return g
    g=page(360,740);E=g.evaluate;att=g.wait_for_timeout;S=lambda n:g.screenshot(path=f'{T}/{n}.png')
    def lance(k,niv=None):
        if niv:E(f"jx('{k}').niv={niv}")
        g.goto(B+'#/jeux');att(150);g.goto(B+'#/jeu/'+k);g.wait_for_selector('[data-jouer]')
        assert E("document.documentElement.scrollWidth<=innerWidth"),'debord'
        g.click('[data-jouer]')
        try:g.wait_for_function("PJ&&!PJ.bloc",timeout=9000)
        except Exception:print(err,E("[location.hash,!!PJ,PJ?.bloc,PJ?.G?.size,document.querySelector('#vue').innerText.slice(0,200)]"));raise
    # petit deck : jeux fermes, et les memes cartes pretees partout
    for n in(0,4,9,17):
        E(f"D.clear();C.plantes.filter(p=>p.rarete!=='CC').slice(0,{n}).forEach(p=>D.set(p.id,{{id:p.id}}))")
        for k,m in(('verriere',10),('carre',18)):
            g.goto(B+'#/jeux');att(80);g.goto(B+'#/jeu/'+k);att(150);assert (g.locator('[data-jouer]').count()==0)==(n<m),(k,n);E(f"jouer('{k}')");assert E("!!PJ")==(n>=m);E("stopJ()")
        if n==4:S('ferme');g.goto(B+'#/jeux');att(200);S('jeux')
        assert E("(()=>{const B=new Set(bassin());for(let i=0;i<60;i++)for(let v=1;v<7;v++)if(preparerF('cloche',v,bassin()).F.some(f=>f.l.some(p=>!B.has(p))))return 0;return 1})()"),n
    E("D.clear()");assert E("bassin().length===6&&!manqueJ('cloche')");lance('cloche');assert E("PJ.L.every(([a,b])=>a!==b&&PJ.Z.B.includes(a)&&PJ.Z.B.includes(b))&&PJ.L.filter(([a,b])=>a.famille===b.famille).length===11");E("stopJ()")
    # une manche sans rien frapper : les deux familles s'affichent quand meme
    lance('cloche');E("PJ.c=PJ.L.find(([a,b])=>a.famille!==b.famille);PJ.r=.05");g.wait_for_function("document.querySelector('.cl-dit').textContent==='Deux familles différentes'");assert E("[...document.querySelectorAll('.cl-pile small')].every(s=>s.textContent)&&PJ.vies===3");S('passee');g.wait_for_function("PJ.n===1&&!PJ.bloc");E("stopJ()")
    E("C.plantes.slice(0,24).forEach(p=>D.set(p.id,{id:p.id}))")
    # le carre : 36 cases, une seule solution, jamais deux fois la meme plante
    for v in range(1,7):
        for n in(18,24,60):
            E(f"D.clear();C.plantes.slice(0,{n}).forEach(p=>D.set(p.id,{{id:p.id}}));jx('carre').niv={v}");lance0=E("(()=>{const t=performance.now();delete PREP.carre;jouer('carre');const S=PJ,q=S.cases.filter(c=>c.p),z=[S.w,S.h,S.unique,new Set(q.map(c=>c.p)).size===q.length&&q.every(c=>!!c.oui===!!S.crit.ok(c.p)),q.length,S.reste,Math.round(performance.now()-t)];return z})()")
            assert lance0[0]==6 and lance0[1]>=6 and lance0[2] and lance0[3],lance0
            if n!=24:print('carre niveau',v,'deck',n,lance0)
            if (v,n)in((1,18),(6,60)):att(300);S(f'carre{v}');z=E("[...document.querySelectorAll('.grille-c button')].map(b=>{const r=b.getBoundingClientRect();return[r.width,r.height]}).sort((a,b)=>a[0]-b[0])[0]");assert z[0]>=44 and z[1]>=44,z
            E("stopJ()")
    E("D.clear();C.plantes.slice(0,24).forEach(p=>D.set(p.id,{id:p.id}))")
    g.goto(B+'#/jeu/verriere');att(400);S('prep-verriere')
    # un vrai geste de doigt, ricochet compris ; relacher sous le canon annule
    lance("verriere");S("verriere");E("PJ.r=99");n=E("PJ.G.size");q=g.locator('.vr-toile').bounding_box();cx=q['x']+q['width']/2;cy=q['y']+E("PJ.cy")
    g.mouse.move(cx,cy-60);g.mouse.down();g.mouse.move(cx+150,cy-95);att(80);assert E("PJ.vise&&vrTrajet(PJ.angle).P.length>2&&!PJ.traj"),'pas de ricochet';S('ricochet');g.mouse.move(cx,cy+30);g.mouse.up();att(200);assert E("!PJ.vol&&PJ.G.size")==n
    av=E("[PJ.a.id,PJ.b.id]");g.click('[data-echange]');assert E("[PJ.b.id,PJ.a.id]")==av
    g.click('[data-loupe]');att(80);assert E("PJ.aide&&PJ.loupes")==2;S('loupe')
    g.mouse.move(cx,cy-60);g.mouse.down();g.mouse.move(cx+150,cy-95);g.mouse.up();g.wait_for_function("!PJ.vol");assert E("PJ.G.size")!=n and not E("PJ.aide")
    # sans rien faire : le toit descend tout seul, les coeurs partent, la partie finit ; en pause, le temps s'arrete
    E("PJ.tps=.5;PJ.r=.5");g.wait_for_function("PJ.desc>0");S('toit')
    E("Object.defineProperty(document,'hidden',{value:true,configurable:true});document.dispatchEvent(new Event('visibilitychange'))");r=E("[PJ.r,PJ.desc]");att(900);assert E("[PJ.r,PJ.desc]")==r and E("PJ.pause");E("delete document.hidden");g.click('[data-reprendre]')
    g.wait_for_function("!PJ",timeout=60000)
    att(1300);print('verriere perdue',E("[BILAN.id,BILAN.gagne,BILAN.L.length>0,location.hash]"));S('bilan-verriere')
    for niv in range(1,7):
        lance('verriere',niv);tirs=0
        for i in range(400):
            if not E("!!PJ"):break
            m=E(TIR)
            if m:
                if m['n']<3:
                    E("vrEchange()");m2=E(TIR)
                    if m2['n']>m['n']:m=m2
                    else:E("vrEchange()")
                E(f"vrTirer({m['a']})");tirs+=1
                if niv==3 and tirs in(4,7):att(330);S(f'eclat{tirs}')
            att(40)
        att(300);print('verriere niveau',niv,E("[BILAN.gagne,BILAN.brut,BILAN.net]"),'tirs',tirs);assert E("BILAN.id==='verriere'&&BILAN.gagne"),niv
    # la cloche : sans faute, puis fausse alerte, paire manquee, geste trop tot, pause
    for niv in(1,6):
        lance('cloche',niv)
        if niv==1:S('cloche')
        E("PJ.tps=.5;if(PJ.r>.5)PJ.r=.5");pris=0
        assert E("PJ.L.length===24&&PJ.L.filter(([a,b])=>a.famille===b.famille).length===11&&PJ.L.every(([a,b])=>a!==b)")
        for i in range(2400):
            if not E("!!PJ"):break
            if E("!!PJ&&!PJ.bloc&&PJ.r!==undefined&&PJ.c[0].famille===PJ.c[1].famille"):
                g.click('[data-frapper]');pris+=1
                if pris==1:att(200);S('sonne')
            att(40)
        print('cloche niveau',niv,E("[BILAN.gagne,BILAN.parfait,BILAN.brut,BILAN.net]"),'frappes',pris)
        assert E("BILAN.id==='cloche'&&BILAN.gagne&&BILAN.parfait") and pris==11
    lance('cloche',2);E("PJ.r=60;PJ.L=PJ.L.map(()=>PJ.L.find(([a,b])=>a.famille!==b.famille));PJ.c=PJ.L[0]");g.click('[data-loupe]');att(60);assert E("PJ.aide&&[...document.querySelectorAll('.cl-pile small')].every(s=>s.textContent)")
    g.click('[data-frapper]');att(80);assert E("PJ.vies")==2;E("jugerCl(true)");assert E("PJ.vies")==2;g.wait_for_selector('[data-suite]');att(450);S('fausse');g.click('[data-suite]');att(100);E("jugerCl(true)");assert E("PJ.vies")==2
    g.wait_for_function("!PJ.bloc");E("PJ.c=(f=>[f.l[0],f.l[1]])(PJ.Z.F[0]);PJ.r=.1");g.wait_for_selector('[data-suite]');assert E("PJ.vies")==1;S('manquee');att(1200);g.click('[data-suite]');g.wait_for_function("!PJ.bloc")
    E("Object.defineProperty(document,'hidden',{value:true,configurable:true});document.dispatchEvent(new Event('visibilitychange'))");r=E("PJ.r");att(500);assert E("PJ.pause&&PJ.r")==r;E("delete document.hidden");g.click('[data-reprendre]');att(200);assert E("PJ.r")<r
    g.click('[data-frapper]');g.wait_for_timeout(900);E("document.querySelector('[data-suite]')?.click()");att(1500);print('cloche perdue',E("[BILAN?.id,BILAN?.gagne,BILAN?.L.length]"))
    # tous les formats, puis un deck complet (en memoire seulement)
    for w,h in((320,560),(412,915),(740,360),(820,1180)):
        g.set_viewport_size({'width':w,'height':h})
        for k in('verriere','cloche'):
            lance(k);att(150);S(f'{k}-{w}');z=E("[...document.querySelectorAll('.vr-pied,.cl-cloche b,.cl-pile,.vr-toile')].map(e=>{const r=e.getBoundingClientRect();return[r.top,r.bottom,r.left,r.right].map(Math.round)})")
            assert all(t>=0 and bb<=h+1 and l>=0 and d<=w+1 and bb>t for t,bb,l,d in z),(k,w,h,z)
            if k=='verriere':assert E("PJ.d*7<=PJ.W+1&&PJ.ligne<PJ.cy-PJ.d*.4"),(w,h)
            E("PJ.brut=PJ.lot=0;stopJ()")
    g.set_viewport_size({'width':360,'height':740});E("C.plantes.forEach(p=>D.set(p.id,{id:p.id}))");
    lance('verriere',6);S('verriere-n6');E("PJ.brut=PJ.lot=0;stopJ()");lance('cloche',6);S('cloche-n6');E("PJ.brut=PJ.lot=0;stopJ()")
    b.close()
print('erreurs',err)
