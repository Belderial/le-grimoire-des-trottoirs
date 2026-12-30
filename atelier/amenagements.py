"""Accessoires de Petit Jardin, à lancer à la racine avec python3 atelier/amenagements.py."""
from math import cos, sin, pi
from jardin import compo, garde, arr, rec, feu
import numpy as np

def ovale(c, x, y, a, b, couleur):
    c.fill([(x+a*cos(t), y+b*sin(t)) for t in np.linspace(0,2*pi,64)], couleur)

def goutte(c,x,y,k):
    c.fill(arr([(x,y-23*k),(x+18*k,y+4*k),(x+10*k,y+19*k),(x-10*k,y+19*k),(x-18*k,y+4*k)],2),'#8fdaec')
    c.line([(x-6*k,y+6*k),(x-4*k,y+1*k)],'#eefbfa',3*k)

def tonneau(grand):
    bois=['#a65536','#c77643','#e69d57','#d88747','#c7713b','#af5939','#934035']
    cercles=['#35556a','#658ca0'] if not grand else ['#925534','#efb453']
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
            if not grand:
                c.c.translate(23.1,57.2)
                c.c.scale(.78,.78)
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
    def pieds(c):
        for x in (50,133):
            c.fill(rec(x,105,17,68),'#814044')
            c.circ((x+8,164),20,'#49324c')
            c.circ((x+8,164),10,'#d78944')
        c.fill([(42,24),(158,24),(120,92),(81,92)],'#32636a')
    def feuilles(c):
        for a,l in [(-155,58),(-115,60),(-70,54),(-30,60)]:
            feu(c,99,66,a,l,12,'#639949','#b6ce64')
        c.line([(35,36),(165,36)],'#63aba0',13)
    def corps(c):
        c.fill(arr(rec(27,74,146,72),2),'#327775')
        c.fill(arr(rec(33,74,134,60),2),'#65b1a0')
        c.fill(arr(rec(115,106,65,21),1),'#773f41')
        c.fill(rec(148,119,30,23),'#dea055')
    def roue(c):
        c.circ((81,107),39,'#9b5335')
        c.circ((81,105),36,'#f2ae45')
        c.circ((81,105),27,'#ac5934')
        for a in np.arange(0,2*pi,pi/3):
            c.line([(81,105),(81+27*cos(a),105+27*sin(a))],'#ffc759',7)
        c.circ((81,105),11,'#f9d880')
        for x,y in [(173,155),(158,166),(185,174)]: c.line([(x-5,y),(x+4,y-6)],'#d98c41',6)
    return [pieds,feuilles,corps,roue]

if __name__=='__main__':
    for nom,calques in [('petit',tonneau(False)),('grand',tonneau(True)),('hotel',hotel()),('vers',vers()),('broyeur',machine())]:
        garde(nom,compo(210,281,calques,None,.40,5,6) if nom in ('petit','grand','hotel') else compo(200,200,calques,None,.40,5,6),82)
