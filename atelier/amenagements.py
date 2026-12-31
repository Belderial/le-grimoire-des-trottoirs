"""Accessoires de Petit Jardin, à lancer à la racine avec python3 atelier/amenagements.py."""
from math import cos, sin, pi
from jardin import compo, garde, arr, rec, feu
import numpy as np

def ovale(c, x, y, a, b, couleur):
    c.fill([(x+a*cos(t), y+b*sin(t)) for t in np.linspace(0,2*pi,64)], couleur)

def goutte(c,x,y,k):
    c.fill(arr([(x,y-23*k),(x+18*k,y+4*k),(x+10*k,y+19*k),(x-10*k,y+19*k),(x-18*k,y+4*k)],2),'#8fdaec')
    c.line([(x-6*k,y+6*k),(x-4*k,y+1*k)],'#eefbfa',3*k)

def tonneau(taille):
    bois=['#a65536','#c77643','#e69d57','#d88747','#c7713b','#af5939','#934035']
    cercles={'petit':['#35556a','#658ca0'],'moyen':['#1f535a','#55afa1'],'grand':['#925534','#efb453']}[taille]
    def base(c):
        ovale(c,105,245,73,18,'#743e36')
        for i,col in enumerate(bois):
            def bord(j,t):
                return (105+(j/3.5-1)*(73+12*sin(pi*t)),102+t*142+16*(1-(j/3.5-1)**2))
            c.fill([bord(i,t) for t in np.linspace(0,1,25)]+[bord(i+1,t) for t in np.linspace(1,0,25)],col)
    def fer(c):
        for y in (133,217):
            for d,ep,col in [(2,21,cercles[0]),(0,14,cercles[1])]:
                c.fill([(105+84*t,y+17*(1-t*t)+d+v) for v,s in [(0,1),(ep,-1)] for t in np.linspace(-s,s,42)],col)
            for x in (-65,0,65):
                c.circ((105+x,y+17*(1-(x/84)**2)+7),3,'#fff0c1')
    def eau(c):
        ovale(c,105,102,79,22,'#864232')
        ovale(c,105,98,79,21,'#efb476')
        ovale(c,105,98,69,15,'#623339')
        ovale(c,105,102,66,11,'#468ea6')
        ovale(c,93,100,47,7,'#79c9d6')
        c.line([(72,100),(99,100)],'#cbf7f0',3)
    def medaille(c):
        c.circ((105,190),24,'#814137')
        c.circ((105,188),21,'#21536a')
        goutte(c,105,189,.84)
    def pluie(c):
        for x,y,k in ((74,55,.74),(105,30,1),(143,62,.62)): goutte(c,x,y,k)
    def echelle(f):
        def dessiner(c):
            if taille!='grand':
                k=.78 if taille=='petit' else .89
                c.c.translate(105*(1-k),260*(1-k))
                c.c.scale(k,k)
            f(c)
        return dessiner
    return list(map(echelle,[base,fer,eau,medaille,pluie]))

def hotel():
    def bois(c):
        for x in (50,140): c.fill(rec(x,209,20,52),'#995937')
        c.fill([(26,106),(105,44),(184,106),(184,235),(26,235)],'#c07946')
        c.fill([(37,109),(105,60),(173,109),(173,221),(37,221)],'#623648')
    def loges(c):
        c.fill(rec(37,114,136,9),'#f5ba6b')
        c.fill(rec(37,170,136,9),'#f5ba6b')
        c.fill(rec(99,123,10,47),'#cd8b51')
        for x,y,r in [(56,145,17),(84,157,11),(85,132,9),(130,145,20),(161,133,10),(161,157,10)]:
            c.circ((x,y),r,'#e8aa66')
            c.circ((x,y),r*.57,'#482b40')
        for i in range(10):
            x=43+i*13
            c.line([(x,216),(x+6,186)],['#efb453','#e19049','#ffcf7e'][i%3],7)
        c.circ((105,92),16,'#efba70')
        c.circ((105,92),10,'#482b40')
    def toit(c):
        c.line([(13,110),(105,36),(197,110)],'#833a50',20)
        c.line([(13,101),(105,27),(197,101)],'#ca4c60',17)
        c.fill(arr(rec(16,223,178,15),1),'#e29052')
    def bete(c):
        feu(c,136,224,-150,60,18,'#559c6d','#a9ce69')
        c.circ((154,204),12,'#332743')
        c.circ((133,201),20,'#eb4840')
        c.line([(117,191),(148,212)],'#4b2d42',3)
        for x,y in [(124,206),(138,192),(134,212)]: c.circ((x,y),3.7,'#422338')
    return [bois,loges,toit,bete]

def vers():
    def motte(c):
        feu(c,116,132,-57,78,22,'#54854d','#91bd6c')
        feu(c,120,130,-25,64,16,'#407c58','#80b364')
        ovale(c,100,147,86,29,'#7c5046')
        ovale(c,100,140,83,27,'#56364a')
    def corps(c):
        def courbe(a,b,d,e):
            return [(1-t)**3*np.array(a)+3*t*(1-t)**2*np.array(b)+3*t*t*(1-t)*np.array(d)+t**3*np.array(e) for t in np.linspace(0,1,35)]
        corps=courbe((42,142),(114,155),(146,118),(86,100))+courbe((86,100),(30,83),(60,28),(104,48))
        c.line(corps,'#bc4e60',28)
        c.line(np.array(corps)-(1,3),'#f2877e',23)
        for i in (9,14,23,29,43,50,54):
            v=corps[i+1]-corps[i]
            n=np.array([-v[1],v[0]])*9/np.linalg.norm(v)
            c.line([corps[i]-n-(1,3),corps[i]+n-(1,3)],'#d56465',3)
        c.circ((104,45),19,'#f59685')
        for x,y in [(100,41),(113,43)]: c.circ((x,y),3.5,'#432944')
        c.line([(100,51),(104,54),(109,52)],'#9b3b57',2.4)
    def terre(c):
        for x,y,r in [(34,146,10),(57,153,9),(72,160,6),(137,149,10),(157,137,8)]:
            c.circ((x,y),r,'#ad7350')
    return [motte,corps,terre]

def machine():
    # Broyeur de branches sur châssis, vu de trois quarts. Les copeaux
    # sortent sous le tambour et tombent en tas au pied de la goulotte.
    def chassis(c):
        c.line([(42,116),(32,171),(103,171),(119,122)],'#384453',11)
        c.line([(42,117),(34,166),(100,166),(114,123)],'#758b88',5)
        c.circ((34,158),22,'#342c40')
        c.circ((34,158),10,'#747582')
        c.line([(98,131),(125,174),(138,174)],'#33374a',9)
        c.line([(37,88),(16,85),(12,64),(31,61)],'#344658',8)
        c.line([(12,62),(30,60)],'#dd8a38',9)
    def tremie(c):
        c.fill([(22,39),(109,36),(83,96),(55,96)],'#225755')
        c.fill([(22,39),(82,46),(71,91),(56,91)],'#418472')
        c.fill([(22,39),(52,43),(65,92),(52,88)],'#6eab7b')
        c.fill(arr([(13,33),(40,22),(117,31),(89,50)],1),'#234045')
        for x,y,a,l in [(52,43,-149,36),(63,41,-118,37),(65,38,-56,37),(83,38,-30,42)]:
            feu(c,x,y,a,l,10,'#699340','#bad868')
        c.line([(62,39),(75,9)],'#8d513a',7)
        c.line([(69,25),(93,13)],'#c38746',5)
        c.circ((75,8),3.7,'#f8d07d')
        c.fill([(14,32),(89,41),(116,28),(114,40),(88,55),(15,45)],'#295c54')
        c.fill([(14,32),(89,41),(88,53),(15,44)],'#92c484')
        c.line([(16,32),(89,41),(114,29)],'#dce297',3)
    def moteur(c):
        c.fill(arr([(28,84),(87,75),(131,86),(145,115),(132,143),(39,143),(27,128)],2),'#194953')
        c.fill(arr([(31,81),(103,75),(129,86),(127,126),(39,136),(28,120)],2),'#478c79')
        c.fill(arr(rec(23,86,52,45),2),'#e29036')
        c.fill(arr(rec(23,86,46,38),2),'#ffc350')
        for x in (33,42,51,60): c.line([(x,98),(x-3,114)],'#8e4934',4)
        c.circ((101,108),38,'#23474d')
        c.circ((99,104),35,'#87b882')
        c.circ((99,105),29,'#44796e')
        for a in np.arange(0,2*pi,pi/2):
            c.circ((99+24*cos(a),105+24*sin(a)),2.8,'#ecdfac')
        c.circ((99,105),14,'#214752')
        c.circ((99,105),9,'#eeb85f')
    def sortie(c):
        c.fill([(113,111),(146,108),(184,133),(164,152),(118,138)],'#21414a')
        c.fill([(114,110),(146,105),(184,130),(162,138)],'#80b584')
        c.fill([(114,110),(162,138),(162,151),(113,131)],'#40806f')
        c.fill([(157,137),(184,128),(187,143),(160,154)],'#d98537')
        c.fill([(162,139),(181,133),(183,140),(164,149)],'#55343a')
        c.circ((52,163),25,'#28293b')
        c.circ((48,163),23,'#444151')
        c.circ((48,163),15,'#252c3b')
        c.circ((48,163),10,'#eca339')
        c.circ((48,163),5,'#fff0ae')
    def paillis(c):
        c.fill(arr([(116,188),(146,173),(161,169),(193,186),(170,191)],1),'#9d573c')
        for i,(x,y) in enumerate([(171,147),(180,152),(169,159),(185,164),(157,169),(168,174),(147,176),(178,181),(157,182),(135,185),(171,187),(148,186)]):
            c.line([(x-4,y),(x+3,y+(-1)**i*4)],['#ffcc6d','#cb7439','#eaa945'][i%3],4)
    return [chassis,tremie,moteur,sortie,paillis]

if __name__=='__main__':
    for nom,calques in [('petit',tonneau('petit')),('moyen',tonneau('moyen')),('grand',tonneau('grand')),('hotel',hotel()),('vers',vers()),('broyeur',machine())]:
        garde(nom,compo(210,281,calques,None,.40,5,6) if nom in ('petit','moyen','grand','hotel') else compo(200,200,calques,None,.40,5,6),82)
