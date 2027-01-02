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

def composteur():
    # Bac en lattes vu de face, un peu de haut comme les tonneaux. Le tas d'épluchures
    # dépasse en haut ; en bas, une trappe ouverte laisse sortir le compost mûr.
    def fond(c):
        for x in (38,150): c.fill(rec(x,52,12,40),'#7a4730')
        c.fill([(44,62),(156,62),(176,90),(24,90)],'#4a2a2e')
        for y,h in ((58,8),(69,8)): c.fill(rec(44,y,112,h),'#8f5635')
        c.fill(rec(24,88,152,98),'#3a2230')
    def fourche(c):
        c.line([(132,76),(163,12)],'#8a4f31',8)
        c.line([(131,74),(161,11)],'#d99a5b',4.5)
        c.line([(153,8),(173,17)],'#8a4f31',9)
        c.line([(153,7),(172,15)],'#e0a264',5)
    def tas(c):
        c.fill(arr([(30,94),(36,74),(58,58),(84,45),(112,44),(140,56),(162,72),(170,94)],3),'#55362f')
        c.fill(arr([(40,92),(48,76),(66,64),(88,53),(110,52),(132,62),(148,76),(156,92)],3),'#75503d')
        for x,y,r in ((58,80,4),(76,62,3.5),(104,59,4),(128,70,3.5),(146,82,4),(92,74,3.5)): c.circ((x,y),r,'#96694c')
    def restes(c):
        # fanes, feuilles, carotte, coquille d'œuf, trognon de pomme : ce qu'on jette vraiment
        for x,y,a,l,w in ((52,76,-160,24,9),(60,68,-122,27,10),(96,52,-112,25,9),(104,52,-64,27,10),(150,80,-20,22,9)): feu(c,x,y,a,l,w,'#4c8742','#8fc465')
        for a in (-150,-125,-100): feu(c,70,66,a,17,4,'#5a9a48','#9ad070')
        c.fill(arr([(66,62),(76,61),(95,80),(91,83),(69,72)],2),'#d8692f')
        c.fill(arr([(68,62),(76,61),(92,79),(80,70)],2),'#f2924c')
        c.fill(arr([(106,82),(105,70),(113,64),(122,67),(125,80),(116,86)],2),'#efe0c4')
        c.fill([(105,72),(109,67),(112,71),(116,64),(119,69),(124,68),(125,75),(106,77)],'#fff6e2')
        c.circ((140,70),7.5,'#c9404a'); c.circ((140,84),7.5,'#c9404a')
        c.fill(arr(rec(135,67,10,20),2),'#f6e3b0'); c.circ((140,77),2,'#6b3a2c')
        c.line([(140,64),(143,57)],'#6b3a2c',3)
    def lattes(c):
        for i,y in enumerate((88,108,128,148,168)):
            c.fill(rec(22,y,156,16),['#c27a42','#d08a4e','#b87040','#cb8449','#bd7541'][i])
            c.fill(rec(28,y+2,144,3),['#dd9f62','#e8ae70','#d39359','#e4a869','#d8995c'][i])
            a=(i*37)%60
            c.line([(40+a,y+9),(78+a,y+9)],'#9c5d37',1.8); c.line([(104+a*.4,y+12),(132+a*.4,y+12)],'#9c5d37',1.6)
    def trappe(c):
        c.fill(rec(66,142,68,46),'#7a4730')
        c.fill(rec(71,147,58,41),'#2e1b28')
        c.fill([(62,138),(138,138),(138,146),(62,146)],'#e0a264')
        c.fill([(62,138),(138,138),(138,141),(62,141)],'#f3c78d')
    def poteaux(c):
        for x in (20,164):
            c.fill(rec(x,80,17,110),'#9b5b37'); c.fill(rec(x,80,11,108),'#e0a264')
            for y in (96,116,136,156,176): c.circ((x+7,y),2.3,'#6b3a2c')
    def terreau(c):
        c.fill(arr([(46,192),(62,182),(76,166),(100,159),(124,166),(138,181),(156,192),(100,196)],3),'#3b2428')
        c.fill(arr([(58,189),(72,180),(84,169),(101,164),(118,171),(130,184),(138,189)],3),'#5d3d34')
        for x,y,r in ((84,178,3),(100,171,3.4),(114,180,3),(70,187,2.6),(98,186,3),(128,188,2.6)): c.circ((x,y),r,'#85604a')
        feu(c,146,190,-62,15,5,'#5a9a48','#9ad070'); feu(c,146,190,-122,15,5,'#4c8742','#8fc465')
    return [fond,fourche,tas,restes,lattes,trappe,poteaux,terreau]

def cloture_h():
    # 160 de large comme un sol : huit planches, pour que deux morceaux se suivent sans couture.
    def lisses(c):
        for y in (20,38): c.fill(rec(0,y,160,7),'#8f5232'); c.fill(rec(0,y,160,4),'#b87040')
    def planches(c):
        for i in range(8):
            x=i*20+3; y=5+(i%3)*1.5; col=['#e0a264','#d08a4e','#d99a5b'][i%3]
            c.fill([(x,y+8),(x+7,y),(x+14,y+8),(x+14,54),(x,54)],col)
            c.line([(x+3.5,y+11),(x+3.5,48)],'#f3c78d',1.6)
            for v in (24,42): c.circ((x+7,v),1.7,'#6b3a2c')
    return [lisses,planches]

def cloture_v():
    # Vue de bout : les piquets se suivent du fond vers le devant.
    def lisse(c):
        for x in (9,15): c.line([(x,22),(x,158)],'#9b5b37',4)
    def piquets(c):
        for i in range(7):
            y=3+i*20.6
            c.fill([(5,y+7),(12,y),(19,y+7),(19,y+44),(5,y+44)],'#8f5232')
            c.fill([(5,y+7),(12,y),(15,y+4),(15,y+44),(5,y+44)],['#e0a264','#d08a4e','#d99a5b'][i%3])
    return [lisse,piquets]

if __name__=='__main__':
    garde('composteur',compo(200,200,composteur(),None,.40,5,6),82)
    garde('cloture-h',compo(160,60,cloture_h(),None,.30,2,3),84)
    garde('cloture-v',compo(24,172,cloture_v(),None,.30,2,3),84)
    for nom,calques in [('petit',tonneau('petit')),('moyen',tonneau('moyen')),('grand',tonneau('grand')),('hotel',hotel()),('vers',vers()),('broyeur',machine())]:
        garde(nom,compo(210,281,calques,None,.40,5,6) if nom in ('petit','moyen','grand','hotel') else compo(200,200,calques,None,.40,5,6),82)
