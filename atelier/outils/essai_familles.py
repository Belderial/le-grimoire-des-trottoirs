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
    # tirages : toujours assez de familles, chaque famille assez fournie, sans rien ecrire dans les trouvailles
    V="""()=>{for(let n=1;n<=6;n++)for(let i=0;i<40;i++)for(const k of['verriere','cloche']){const Z=preparerF(k,n,bassin()),v=k==='verriere',N=v?[4,4,5,5,6,6][n-1]:[3,4,5,5,6,7][n-1];if(Z.F.length!==N||new Set(Z.F.map(f=>f.nom)).size!==N||Z.F.some(f=>f.l.length<(v?1:2)||f.l.some(p=>p.famille!==f.nom)||new Set(f.l).size!==f.l.length))return k+n}return D.size}"""
    assert E(V)==0,E(V)
    g.goto(B+'#/jeu/verriere');att(400);S('prep-verriere')
    # un vrai geste de doigt, ricochet compris ; relacher sous le canon annule
    lance('verriere');S('verriere');n=E("PJ.G.size");q=g.locator('.vr-toile').bounding_box();cx=q['x']+q['width']/2;cy=q['y']+E("PJ.cy")
    g.mouse.move(cx,cy-60);g.mouse.down();g.mouse.move(cx+150,cy-95);att(80);assert E("PJ.vise&&PJ.traj.P.length>2"),'pas de ricochet';S('ricochet');g.mouse.move(cx,cy+30);g.mouse.up();att(200);assert E("!PJ.vol&&PJ.G.size")==n
    av=E("[PJ.a.id,PJ.b.id]");g.click('[data-echange]');assert E("[PJ.b.id,PJ.a.id]")==av
    g.click('[data-loupe]');att(80);assert E("PJ.aide&&PJ.loupes")==2;S('loupe')
    g.mouse.move(cx,cy-60);g.mouse.down();g.mouse.move(cx+150,cy-95);g.mouse.up();g.wait_for_function("!PJ.vol");assert E("PJ.G.size")!=n and not E("PJ.aide")
    # tirs perdus : le toit descend, les coeurs partent, la partie finit. Le chemin annonce est toujours tenu.
    mini=9;vu=0
    for i in range(120):
        if not E("!!PJ"):break
        r=E("()=>{const S=PJ;if(S.bloc||S.vol)return null;let m=null;for(let i=5;i<=85;i++){const a=Math.PI*i/90,t=vrTrajet(a);if(!t.but)continue;S.G.set(t.but,S.a);const n=vrGroupe(t.but,p=>p.famille===S.a.famille).size;S.G.delete(t.but);if(!m||n<m.n)m={n,a}}vrTirer(m.a);return 1}");att(60)
        if r:g.wait_for_function("!PJ||!PJ.vol")
        if i==3:S('rate')
        if E("PJ?.desc")and not vu:vu=1;S('toit')
    att(1300);print('verriere perdue',E("[BILAN.id,BILAN.gagne,BILAN.L.length>0,location.hash]"),'toit',vu);S('bilan-verriere')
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
        for i in range(900):
            if not E("!!PJ"):break
            if E("!PJ.bloc&&PJ.r!==undefined&&PJ.c[0].famille===PJ.c[1].famille"):
                g.click('[data-frapper]');pris+=1
                if pris==1:att(200);S('sonne')
            att(40)
        print('cloche niveau',niv,E("[BILAN.gagne,BILAN.parfait,BILAN.brut,BILAN.net]"),'frappes',pris)
        assert E("BILAN.id==='cloche'&&BILAN.gagne&&BILAN.parfait") and pris==11
    lance('cloche',2);E("PJ.L=PJ.L.map(()=>PJ.L.find(([a,b])=>a.famille!==b.famille));PJ.c=PJ.L[0]");g.click('[data-loupe]');att(60);assert E("PJ.aide&&[...document.querySelectorAll('.cl-pile small')].every(s=>s.textContent)")
    g.click('[data-frapper]');att(80);assert E("PJ.vies")==2;E("jugerCl(true)");assert E("PJ.vies")==2;g.wait_for_selector('[data-suite]');att(450);S('fausse');g.click('[data-suite]');att(100);E("jugerCl(true)");assert E("PJ.vies")==2
    g.wait_for_function("!PJ.bloc");E("PJ.c=(f=>[f.l[0],f.l[1]])(PJ.Z.F[0]);PJ.r=.1");g.wait_for_selector('[data-suite]');assert E("PJ.vies")==1;S('manquee');att(450);g.click('[data-suite]');g.wait_for_function("!PJ.bloc")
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
    g.set_viewport_size({'width':360,'height':740});E("C.plantes.forEach(p=>D.set(p.id,{id:p.id}))");n=E("D.size");assert E(V)==n
    lance('verriere',6);S('verriere-n6');E("PJ.brut=PJ.lot=0;stopJ()");lance('cloche',6);S('cloche-n6');E("PJ.brut=PJ.lot=0;stopJ()")
    b.close()
print('erreurs',err)
