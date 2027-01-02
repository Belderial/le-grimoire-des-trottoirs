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

def moulin():
    # Moulin-tour de brique à toit conique, ailes à claire-voie garnies de toile.
    def tour(c):
        ovale(c,105,252,62,13,'#4a2f4c')
        c.fill([(66,118),(144,118),(160,246),(132,258),(78,258),(50,246)],'#a9543f')
        c.fill([(66,118),(122,118),(128,258),(78,258),(50,246)],'#cf7452')
        c.fill([(66,118),(86,118),(78,258),(50,246)],'#e39468')
        for y,d in ((138,0),(160,1),(184,0),(208,1),(230,0)):
            for i in range(4):
                x=72+i*20+d*9
                c.line([(x,y),(x+10,y)],'#f2b084' if i<2 else '#8c4236',3)
        c.fill([(64,116),(146,116),(147,127),(63,127)],'#fbe0b8'); c.fill([(104,116),(146,116),(147,127),(104,127)],'#e2b98c')
    def ouvertures(c):
        c.fill(arr([(90,258),(90,222),(105,206),(120,222),(120,258)],1),'#5b2b3a')
        c.fill([(94,256),(94,224),(105,212),(116,224),(116,256)],'#2f6b6b')
        c.line([(105,214),(105,256)],'#1f4d52',2.4); c.circ((112,238),2.4,'#f0c56b')
        c.fill(arr(rec(96,166,18,22),2),'#fbe0b8'); c.fill(rec(99,169,12,16),'#33234f')
    def toit(c):
        c.fill([(105,44),(156,112),(146,121),(64,121),(54,112)],'#254a5c')
        c.fill([(105,44),(122,121),(64,121),(54,112)],'#3a7480')
        c.fill([(105,44),(84,121),(64,121),(54,112)],'#5a9c9c')
        c.circ((105,44),5,'#f0c56b')
    def aile(a):
        def t(u,v): return (105+u*cos(a)-v*sin(a),98+u*sin(a)+v*cos(a))
        def dessiner(c):
            c.line([t(0,0),t(92,0)],'#8a4f31',6); c.line([t(2,-1),t(91,-1)],'#d99a5b',2.6)
            c.fill([t(24,3),t(90,3),t(90,25),t(24,21)],'#fff0d8')
            c.fill([t(24,14),t(90,16),t(90,25),t(24,21)],'#eed3b4')
            for u in (24,40,57,74,90): c.line([t(u,2),t(u,21+(u-24)*.06)],'#b87040',2.6)
            c.line([t(24,21),t(90,25)],'#b87040',2.6)
        return dessiner
    def moyeu(c):
        c.circ((105,98),10,'#7a4730'); c.circ((104,97),7,'#f0c56b'); c.circ((103,96),2.6,'#fff0d8')
    def herbes(c):
        for x,a,l in ((58,-118,20),(64,-84,24),(70,-56,16),(142,-124,18),(149,-92,25),(155,-62,18)): feu(c,x,257,a,l,5,'#4c8742','#8fc465')
    return [tour,ouvertures,toit]+[aile(.42+i*pi/2) for i in range(4)]+[moyeu,herbes]

def pepiniere():
    # Petite serre de jardin ; devant, une caissette de jeunes plants.
    def fond(c):
        ovale(c,100,186,88,10,'#4a2f4c')
        c.fill([(30,82),(100,26),(170,82),(170,180),(30,180)],'#8fc9c4')
        c.fill([(30,82),(100,26),(100,180),(30,180)],'#b8e4d8')
    def dedans(c):
        c.fill(rec(34,118,132,7),'#a9653f')
        for x,k in ((50,1),(76,1.15),(124,1.1),(150,.95)):
            for a in (-130,-90,-50): feu(c,x,104,a,26*k,7,'#3f7f4e','#7dbb6a')
            c.fill([(x-10,102),(x+10,102),(x+7,118),(x-7,118)],'#c9603f'); c.fill([(x-10,102),(x,102),(x-1,118),(x-7,118)],'#e78a5c')
    def reflets(c):
        c.line([(44,92),(70,70)],'#eefbf2',4); c.line([(50,100),(64,88)],'#eefbf2',3); c.line([(134,70),(152,86)],'#dff5ee',3.5)
    def cadre(c):
        for P in ([(30,180),(30,82),(100,26),(170,82),(170,180)],):
            c.line(P,'#9b5b37',9); c.line([(x-1,y-1) for x,y in P],'#f0b478',5)
        for x in (65,135): c.line([(x,55),(x,140)],'#d08a4e',4)
        c.line([(100,28),(100,140)],'#d08a4e',4); c.line([(30,84),(170,84)],'#d08a4e',4)
        c.circ((100,25),6,'#f0c56b')
    def terre(c):
        c.fill(arr([(20,154),(34,142),(66,137),(100,139),(138,136),(166,142),(180,154)],2),'#4f3038')
        for x,y in ((40,147),(74,145),(112,146),(150,146)): c.circ((x,y),2.6,'#85604a')
    def plants(c):
        for x,k in ((44,.9),(82,1.1),(120,1.05),(157,.9)):
            c.line([(x,148),(x,148-26*k)],'#5a9a48',4)
            feu(c,x,148-24*k,-152,24*k,9,'#4c8742','#8fc465'); feu(c,x,148-24*k,-28,24*k,9,'#5a9a48','#a6d878')
            feu(c,x,148-24*k,-90,17*k,6,'#6aab50','#c4e88c')
    def caisse(c):
        for y,a,b in ((152,'#c27a42','#e8ae70'),(171,'#b87040','#dd9f62')):
            c.fill(rec(17,y,166,17),a); c.fill(rec(22,y+2,156,3.5),b)
        for x in (17,172): c.fill(rec(x,150,12,42),'#9b5b37'); c.fill(rec(x,150,7,40),'#e0a264')
        for x in (23,178):
            for y in (160,180): c.circ((x,y),2.2,'#6b3a2c')
    return [fond,dedans,reflets,cadre,terre,plants,caisse]

def cuisine():
    # Fourneau de brique en plein air, marmite fumante et planche à herbes.
    def cheminee(c):
        c.fill(rec(134,26,30,80),'#a9543f'); c.fill(rec(134,26,15,80),'#cf7452')
        for y in (44,60,76,92): c.line([(137,y),(146,y)],'#f2b084',3); c.line([(152,y+7),(160,y+7)],'#8c4236',3)
        c.fill(arr(rec(129,18,40,11),2),'#fbe0b8')
    def four(c):
        ovale(c,100,187,88,9,'#4a2f4c')
        c.fill(rec(20,106,160,78),'#a9543f'); c.fill(rec(20,106,112,78),'#cf7452'); c.fill(rec(20,106,26,78),'#e39468')
        for y,d in ((120,0),(138,1),(156,0),(174,1)):
            for x in (28,148): c.line([(x+d*8,y),(x+d*8+13,y)],'#f2b084' if x<100 else '#8c4236',3)
    def plan_(c):
        c.fill(rec(12,92,176,16),'#e2b98c'); c.fill(rec(12,92,176,9),'#fff0d8')
    def feu_(c):
        c.fill(arr([(64,186),(64,142),(78,124),(100,118),(122,124),(136,142),(136,186)],2),'#fbe0b8')
        c.fill(arr([(72,186),(72,144),(83,131),(100,126),(117,131),(128,144),(128,186)],2),'#33203a')
        for x,l,w,a,b in ((84,26,9,'#d8492f','#ef7a3c'),(116,28,9,'#d8492f','#ef7a3c'),(100,42,13,'#ef7a3c','#f9a848'),(100,27,8,'#f9c650','#ffe89a')): feu(c,x,181,-90,l,w,a,b)
        c.line([(78,180),(122,184)],'#8a4f31',8); c.line([(80,185),(122,178)],'#c38746',6)
    def marmite(c):
        c.line([(42,64),(32,70),(42,79)],'#274650',5); c.line([(110,64),(120,70),(110,79)],'#274650',5)
        c.fill(arr([(40,54),(112,54),(110,82),(98,95),(54,95),(42,82)],3),'#1f4d52')
        c.fill(arr([(41,54),(84,54),(80,94),(56,94),(44,82)],3),'#3a7f7c')
        c.line([(50,64),(53,80)],'#8fc9b8',4)
        ovale(c,76,54,38,9,'#16393f'); ovale(c,76,53,32,6,'#9cc455')
        for x,y in ((60,52),(76,55),(92,52)): c.circ((x,y),3,'#d8f08c')
        feu(c,88,53,-60,20,6,'#4c8742','#8fc465'); feu(c,66,53,-118,16,5,'#5a9a48','#a6d878')
    def vapeur(c):
        for x,y,r in ((62,34,7),(70,24,9),(84,30,7),(90,18,6),(76,10,5)): c.circ((x,y),r,'#fff6e6')
    def herbes(c):
        c.fill(arr(rec(130,84,46,8),2),'#9b5b37'); c.fill(arr(rec(130,83,46,5),2),'#e0a264')
        for a in (-165,-140,-115): feu(c,158,84,a,22,6,'#4c8742','#8fc465')
        c.circ((168,76),7.5,'#c9404a'); c.circ((166,74),2.4,'#f29a92')
    return [cheminee,four,plan_,feu_,marmite,vapeur,herbes]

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
    garde('pepiniere',compo(200,200,pepiniere(),None,.40,5,6),82)
    garde('cuisine',compo(200,200,cuisine(),None,.40,5,6),82)
    garde('moulin',compo(210,281,moulin(),None,.40,5,6),82)
    garde('cloture-h',compo(160,60,cloture_h(),None,.30,2,3),84)
    garde('cloture-v',compo(24,172,cloture_v(),None,.30,2,3),84)
    for nom,calques in [('petit',tonneau('petit')),('moyen',tonneau('moyen')),('grand',tonneau('grand')),('hotel',hotel()),('vers',vers()),('broyeur',machine())]:
        garde(nom,compo(210,281,calques,None,.40,5,6) if nom in ('petit','moyen','grand','hotel') else compo(200,200,calques,None,.40,5,6),82)
