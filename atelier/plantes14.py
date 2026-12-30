import plantes13
from plantes13 import *
def vipplantain():
    F=((180,140,1.2),(98,214,1),(264,204,1.02)); Q=[]; K=(('#4f9470','#7fbc90','#e6f8da'),('#438260','#6ca67c','#d6eecc'))
    def l1(c):
        rosette(c,B0,112,27,'ovale',K,(-172,-150,-30,-8),.10,veins=5); Q.extend(pieds(c,F,w=6,col='#8f9a72',k=.42)); [poils(c,q,24,6,'#fff6e8',1.3) for q in Q]
        for i,j in ((0,8),(0,14),(1,18),(2,18)): paires(c,Q[i],(j,),46,10,'lance',K,48,veins=0)
    def l2(c):
        for i,(x,y,k) in enumerate(F):
            for n,j in enumerate(range(20,40,4)):
                s_=1 if n%2 else -1; p=Q[i][j]; w=k*(1.08-.06*n); a=-90+s_*50; e=p+unit(r_(a))*20*w; petale(c,p,a-s_*8,20*w,5*w,'#7f9f72','#a8c494','lance')
                petale(c,p,a,34*w,13*w,'#5a3fa8','#8a68dc','petale'); [petale(c,e,a+z,19*w,8.5*w,'#6a48bc','#a684ee','petale') for z in (-44,44,0)]; [c.line(s3([e,e+unit(r_(a+z))*23*w]),'#f6b0cc',1.6) for z in (-15,12)]
            petale(c,Q[i][39],-90,18*k,8*k,'#a04a8c','#d080bc','petale')
    return 'canal','nuit',[l1,l2]
def pavotdouteux():
    F=((104,236,38),(194,166,48),(278,262,35)); b=(180,518)
    def l1(c): rosette(c,b,112,21,'senecon',(('#5f9484','#8cbaa8','#e4f4e8'),('#528676','#7aa896','#d4e8dc')),(-174,-152,-130,-112,-68,-48,-28,-6),.12,veins=0,k=5)
    def l2(c):
        for P in ((b,(130,420),F[0][:2]),(b,(188,360),F[1][:2]),(b,(244,420),F[2][:2])): poils(c,tige(c,P,3.6,2.6,'#8fae7e'),18,4,'#f6faea',1)
        for P,x,y in (((b,(80,430),(54,330)),54,330),((b,(290,430),(322,368)),322,368)):
            tige(c,P,3,2.2,'#8fae7e'); feuille(c,(x,y+10),-90,46,8,'ovale','#8fa878','#bcd0a0','#eef2c4',veins=0); c.fill(s3([(x-9,y-35),(x+9,y-35),(x+6,y-41),(x-6,y-41)]),'#7a8a52'); [c.line(s3([(x+i*3.4,y-34),(x+i*2.4,y+2)]),'#7a8a52',1.3) for i in (-1.5,-.5,.5,1.5)]
    def fl(c,x,y,r):
        for a,l,w in ((178,1,.74),(2,1,.74),(-90,.98,.90),(90,.86,.90)):
            petale(c,(x,y),a,r*l,r*w*.80,*(('#dc6a3e','#f08a58') if abs(abs(a)-90)>45 else ('#e87a4c','#fba274')),'petale'); [c.line(s3([V(x,y)+unit(r_(a+d))*r*.2,V(x,y)+unit(r_(a+d))*r*l*.8]),'#c4552e',1.1,.6) for d in (-26,-9,9,26)]
        for i in range(26): t=i*2.4; q=r*(.22+.1*(i%3)/2); c.circ(((x+q*math.cos(t))*S,(y+q*math.sin(t))*S),r*.036*S,'#3a2440')
        c.circ((x*S,y*S),r*.15*S,'#86ac6a')
    return 'ville','braise',[l1,l2,lambda c:[fl(c,*f) for f in F]]
def epilobeh():
    F=((180,140),(96,210),(268,200)); Q=[]; K=(('#4a9068','#76b688','#e6f8d6'),('#3e7e5a','#64a274','#d4ecc6'))
    def l1(c): Q.extend(pieds(c,F,w=6,col='#94ac78',k=.4)); [poils(c,q,30,6,'#fbfdee',1.2) for q in Q]; [paires(c,Q[i],js,L,L*.20,'lance',K,56,veins=4) for i,js,L in ((0,(4,10,16,22),78),(1,(16,22),50),(2,(16,22),50))]
    def l2(c):
        for i,q in enumerate(Q):
            for s_,j,l in ((-1,27,40),(1,30,36)): p=q[j]; e=p+unit(r_(-90+s_*46))*l; c.line(s3([p,e]),'#b06a86',5); fl(c,e[0],e[1],19 if i==0 else 16,s_*12)
            petale(c,q[36]+V(-9,0),-120,20,5,'#b05a86','#d88ab0','goutte'); fl(c,q[39][0],q[39][1],25 if i==0 else 21,0)
    def fl(c,x,y,r,o):
        for z in range(4): a=-45+90*z+o; [petale(c,(x,y),a+d,r*1.08,r*.40,ca,cb,'petale') for d,ca,cb in ((-15,'#c0408c','#e070b2'),(15,'#cc4e98','#ec86c0'))]
        for t in np.linspace(0,5.5,8): c.circ(((x+r*.34*math.cos(t))*S,(y+r*.34*math.sin(t))*S),1.5*S,'#fff0c0')
        [c.line(s3([(x,y),V(x,y)+unit(r_(90*z+o))*r*.24]),'#fffbe6',3) for z in range(4)]
    return 'canal','aube',[l1,l2]
def saugepres():
    F=((180,104),(98,184),(266,174)); Q=[]; K=(('#4a8f5c','#76b67e','#e8f8cc'),('#3e7d4c','#649f6a','#d6ecbc'))
    def l1(c): rosette(c,B0,138,34,'ovale',K,(-172,-148,-32,-8),.12,veins=6,crn=.09,k=9); Q.extend(pieds(c,F,w=5.4,col='#8f9a72',k=.46)); paires(c,Q[0],(10,),50,15,'ovale',K,60,veins=3,crn=.08)
    def l2(c):
        for i,q in enumerate(Q):
            for n,j in enumerate((17,22,27,32,36)):
                p=q[j]; w=(1.2 if i==0 else 1)*(1.12-.11*n)
                for s_ in (-1,1):
                    e=p+V(s_*8*w,0); petale(c,p,-90+s_*70,14*w,5*w,'#6a4a7a','#9272a4','goutte')
                    P=[e,e+V(s_*13*w,-22*w),e+V(s_*31*w,-17*w)]; q_=bez(*P,np.linspace(0,1,20)); c.fill(s3(taper(q_,9*w,4*w)),'#3f48b8'); c.fill(s3(taper(q_[4:],4*w,1.5*w)),'#7680ee'); petale(c,e+V(s_*7*w,-3*w),90-s_*62,19*w,7*w,'#5a64d0','#98a2fa','petale')
            petale(c,q[39],-90,16,6,'#5a4a9a','#8a7acc','goutte')
    return 'colline','aube',[l1,l2]
def gesselarge():
    b=(180,522); K=(('#4a9070','#76b890','#e2f8d4'),('#3f805e','#62a27c','#d2eec6')); Q=[]; G=((182,164,1.2),(84,232,1),(284,224,1))
    def l1(c):
        for P in ((b,(140,400),(210,280),(182,176)),(b,(60,440),(96,330),(84,244)),(b,(300,440),(266,330),(284,236))): q=bez3(*[np.array(p,float) for p in P],np.linspace(0,1,40)); c.fill(s3(taper(q,13,9)),'#7fb48c'); c.fill(s3(taper(q,4,2.6)),'#4f8a66'); Q.append(q)
        for i,js in enumerate(((7,15,23,30),(14,22,30),(14,22,30))):
            for n,j in enumerate(js): s_=1 if (i+n)%2 else -1; p=Q[i][j]; a=di(Q[i],j)+s_*62; e=p+unit(r_(a))*14; c.fill(s3(taper(np.array([p,(p+e)/2,e]),7,6)),'#7fb48c'); vrille(c,e,a,40,s_,'#9ac49a',2); [feuille(c,e,a+d,60-n*3,13,'ovale',*K[(n+(d>0))%2],veins=3) for d in (-27,27)]
    def l2(c):
        for x,y,k in G: [pois(c,x+dx*k,y+dy*k,19*k,a,('#c0408a','#e87ab4'),('#a82f76','#d45a9e'),'#8a2460') for dx,dy,a in ((-27,16,-150),(27,16,-30),(-24,-10,-126),(24,-10,-54),(0,-26,-90),(0,6,-90))]
    return 'mur','nuit',[l1,l2]
def vescecraque():
    b=(180,522); K=(('#5a9a6a','#84c08a','#eafad2'),('#4c885a','#70a874','#daf0c2')); Q=[]; G=((150,182,-84,1.1),(74,262,-100,.92),(292,232,-76,1))
    def l1(c):
        for P in ((b,(130,400),(210,300),(196,196)),(b,(60,440),(130,350),(104,266)),(b,(300,440),(240,340),(268,246))): q=bez3(*[np.array(p,float) for p in P],np.linspace(0,1,40)); c.fill(s3(taper(q,4.4,2.6)),'#84ac74'); Q.append(q)
        for i,js in enumerate(((5,13,21,30),(13,22,31),(13,22,31))):
            for n,j in enumerate(js):
                s_=1 if (i+n)%2 else -1; p=Q[i][j]; a=di(Q[i],j)+s_*66; L=78-n*7; e=p+unit(r_(a))*L; c.line(s3([p,e]),'#84ac74',2); vrille(c,e,a,24,s_,'#9ac47e',1.8)
                for m in range(7): u=p+(e-p)*(.12+m*.135); [feuille(c,u,a+z,20-m*1.2,3.8,'ovale',*K[(m+(z>0))%2],veins=0) for z in (-62,62)]
    def l2(c):
        for n,(x,y,a,k) in enumerate(G):
            q0=Q[n][33]; p=V(x,y); t=unit(r_(a)); c.line(s3([q0,p]),'#84ac74',2.6); c.line(s3([p,p+t*86*k]),'#8a7a9a',2.4); s_=-1 if x<200 else 1
            for m in range(9): u=p+t*(4+m*10)*k; w=k*(1-.05*m); [petale(c,u+V(sd*3,d),90-sd*(62-d*4),21*w,5.4*w,*(('#5a48b4','#8a78e4') if (m+d)%2 else ('#6a52c4','#a08cf4')),'petale') for sd in (-1,1) for d in (0,4)]
    return 'canal','crepuscule',[l1,l2]
def scelerate():
    F=((180,150),(108,196),(252,190),(66,262),(298,254),(146,248),(216,244)); Q=[]; K=(('#6aa84e','#9ccc78','#f4fcd0'),('#5a9642','#88b866','#e4f0be'))
    def l1(c):
        Q.extend(pieds(c,F,w=9,col='#a4c47c',k=.4)); [ronde(c,x,y,r,a,K[n%2],(180+(x-180)*.3,520),5,.40) for n,(x,y,r,a) in enumerate(((70,446,40,-155),(290,446,40,-25),(116,404,34,-125),(246,404,34,-55)))]
        [feuille(c,Q[i][j],-90+s_*50,46,7,'lance',*K[j%2],veins=1) for i,j in ((0,20),(1,24),(2,24),(0,30)) for s_ in (-1,1)]
    def l2(c):
        for n,(x,y) in enumerate(F):
            r=13 if n<3 else 11; [petale(c,(x,y+6),-90+72*i+n*20,r*1.35,r*.42,'#e0b428','#ffe468','petale') for i in range(5)]; h=(34,30,30,24,24,20,20)[n]
            feuille(c,(x,y+9),-90,h,h*.32,'ovale','#7a9a3e','#a8c462','#d8e89a',veins=0); [c.circ(((x+h*.24*math.cos(m*2.4)*math.sin(math.pi*(m+1)/24))*S,(y+7-h*.88*(m+.5)/22)*S),1.5*S,'#e8f4b0') for m in range(22)]
    return 'canal','nuit',[l1,l2]
def scabieuse():
    F=((180,150,42),(92,216,34),(270,206,34)); Q=[]; K=(('#5a9470','#86bc92','#e8f8da'),('#4c8260','#72a67e','#d8eecc'))
    def l1(c):
        rosette(c,B0,100,20,'spatule',K,(-170,-146,-34,-10),.10,veins=3,crn=.12,k=6); Q.extend(pieds(c,F,w=4,col='#93ac78',k=.5))
        for i,j,L in ((0,7,62),(0,14,52),(1,18,40),(2,18,40)):
            for s_ in (-1,1): pinnee(c,Q[i][j],-90+s_*58,L,5,L*.30,'#5a9470','#86bc92','#e8f8da',kind='lance')
    def l2(c):
        for x,y,r in F:
            for i in range(11): a=360*i/11; [feuille(c,(x,y),a+d,r*l,r*.15,'petale',ca,cb,'#e4e4ff',veins=0) for d,l,ca,cb in ((-9,.86,'#7a84d0','#a8b2f0'),(9,.86,'#7a84d0','#a8b2f0'),(0,1,'#8a94e0','#c0c8fc'))]
            for m in range(30): t=m*2.4; q=r*.50*math.sqrt((m+.5)/30); X,Y=x+q*math.cos(t),y+q*math.sin(t); c.circ((X*S,Y*S),r*.085*S,('#8a8ed4','#b4b8f0')[m%2]); c.circ(((X-1)*S,(Y-1)*S),r*.03*S,'#ffffff')
    return 'colline','ete',[l1,l2]
def gailletvrai():
    F=((180,130),(94,206),(268,196),(136,170),(228,166)); Q=[]
    def l1(c):
        Q.extend(pieds(c,F,w=3.8,col='#8fa866',k=.5))
        for i,q in enumerate(Q):
            for j in range(4,30,6):
                if i>2 and j<14: continue
                p=q[j]; l=34-j*.5
                for m in range(9): t=2*math.pi*m/9+.2; e=np.array([math.cos(t),math.sin(t)*.5-.14]); feuille(c,p,math.degrees(math.atan2(e[1],e[0])),l*np.linalg.norm(e),2.3,'lance','#4a8a4a','#74b06a','#d8f0b0',veins=0)
    def l2(c):
        for i,q in enumerate(Q):
            g=np.random.default_rng(i+3); N=46 if i<3 else 34; h=96 if i<3 else 74; x,y=q[39]
            for m in range(N): u=(m+.5)/N; w=(8+22*math.sin(math.pi*min(1,u*1.05+.08)))*(1 if i<3 else .8); X,Y=x+g.uniform(-w,w),y+h*.72-h*(1-u)*1.0; croix(c,X,Y,5.6,'#e8b41e','#ffe04a','#fff6b0',m*37)
    return 'colline','ete',[l1,l2]
def epiairemarais():
    F=((180,116),(100,196),(262,186)); Q=[]; K=(('#4a8c60','#74b480','#e4f6d0'),('#3e7a50','#60a06c','#d2eac0'))
    def l1(c): Q.extend(pieds(c,F,w=6,col='#94a474',k=.42)); [poils(c,q,24,5,'#fbfdee',1.2) for q in Q]; [paires(c,Q[i],js,L,L*.19,'lance',K,60,veins=5,crn=.07,k=10) for i,js,L in ((0,(3,8,13,18),84),(1,(13,18),52),(2,(13,18),52))]
    def l2(c):
        for i,q in enumerate(Q):
            for n,j in enumerate((22,26,30,34,37)):
                p=q[j]; w=(1.15 if i==0 else .98)*(1.1-.1*n); [petale(c,p,-90+s_*78,15*w,5*w,'#5a7a5a','#8aaa7a','goutte') for s_ in (-1,1)]
                for s_,d in ((-1,68),(1,68),(-1,30),(1,30)): flam(c,p[0]+s_*(8 if d>40 else 3)*w,p[1]+(2 if d>40 else -5)*w,s_,.56*w)
            petale(c,q[39],-90,13,6,'#8a4a80','#b87aac','goutte')
    return 'canal','crepuscule',[l1,l2]
RECETTES=plantes13.RECETTES; RECETTES.clear(); RECETTES.update({'echium-plantagineum':vipplantain,'papaver-dubium':pavotdouteux,'epilobium-hirsutum':epilobeh,'salvia-pratensis':saugepres,'lathyrus-latifolius':gesselarge,'vicia-cracca':vescecraque,'ranunculus-sceleratus':scelerate,'scabiosa-columbaria':scabieuse,'galium-verum':gailletvrai,'stachys-palustris':epiairemarais})
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(2) as p: print(p.map(rendre,sys.argv[1:] or list(RECETTES),chunksize=1))
