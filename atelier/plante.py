"""Geometrie procedurale du sureau noir : feuilles pennees dentees, ombelles, grappes de baies."""
import numpy as np, math
S=3; W,H=360*S,620*S
def rot(v,a): c,s=math.cos(a),math.sin(a); return np.array([v[0]*c-v[1]*s, v[0]*s+v[1]*c])
def unit(a): return np.array([math.cos(a),math.sin(a)])
def bez(p0,p1,p2,t):
    t=np.asarray(t)[:,None]; return (1-t)**2*p0+2*(1-t)*t*p1+t**2*p2
def bez3(p0,p1,p2,p3,t):
    t=np.asarray(t)[:,None]; return (1-t)**3*p0+3*(1-t)**2*t*p1+3*(1-t)*t**2*p2+t**3*p3
def normals(P):
    d=np.gradient(P,axis=0); d/=np.linalg.norm(d,axis=1)[:,None]+1e-9
    return np.stack([-d[:,1],d[:,0]],1)
def leaflet(p0,p1,w,teeth=13,amp=.10,bend=.08,n=260,veins=7,acum=1.0):
    p0,p1=np.array(p0,float),np.array(p1,float); L=np.linalg.norm(p1-p0); ax=(p1-p0)/L; nr=np.array([-ax[1],ax[0]])
    c=(p0+p1)/2+nr*bend*L
    t=np.linspace(0,1,n); M=bez(p0,c,p1,t); N=normals(M)
    f=(t**.62)*(1-t)**(.92); f/=f.max(); f*=1-.28*acum*np.clip((t-.62)/.38,0,1)**1.5
    f*=w/2
    saw=(t*teeth)%1.0
    env=np.clip(t/.12,0,1)*np.clip((1-t)/.05,0,1)
    f2=f+amp*w/2*(saw-.5)*env
    R=M+N*f2[:,None]; Lf=M-N*f2[:,None]
    out=np.vstack([R,Lf[::-1]])
    vs=[]
    for k in range(1,veins+1):
        tk=.07+.80*(k-.5)/veins; te=min(tk+.16,.97)
        for s in (1,-1):
            a=M[int(tk*(n-1))]; ie=int(te*(n-1)); b=M[ie]+s*N[ie]*f[ie]*.86
            im=int((tk+.07)*(n-1)); m=M[im]+s*N[im]*f[im]*.52
            vs.append(bez(a,m+(m-(a+b)/2)*.6,b,np.linspace(0,1,14)))
    return dict(out=out,mid=M,veins=vs,R=np.vstack([M,R[::-1]]),L=np.vstack([M,Lf[::-1]]),len=L,w=w,p0=p0,p1=p1)
def leaf(base,ang,L,pairs=2,size=1.0,curve=0.0,ratio=.44,spread=62,teeth=13,tsize=1.0,start=.36,**k):
    base=np.array(base,float); d=unit(ang); tip=base+d*L; nr=np.array([-d[1],d[0]])
    c=(base+tip)/2+nr*curve*L
    t=np.linspace(0,1,80); R=bez(base,c,tip,t); D=np.gradient(R,axis=0); lf=[]
    ts=np.linspace(start,.86,pairs) if pairs>1 else [.6]
    ll=L*.62*size
    for i,tt in enumerate(ts):
        q=int(tt*79); a=math.atan2(D[q][1],D[q][0]); g=1-.10*abs(i-(pairs-1)/2)
        for s in (1,-1):
            aa=a+s*math.radians(spread-7*i); l=ll*g*.92
            st=R[q]+unit(aa)*l*.05
            lf.append(leaflet(st,st+unit(aa)*l,l*ratio,teeth=teeth,bend=-s*.09,**k))
    a=math.atan2(D[-1][1],D[-1][0]); l=ll*1.12*tsize
    lf.append(leaflet(R[-1],R[-1]+unit(a)*l,l*ratio,teeth=teeth+1,bend=.03,**k))
    return dict(rachis=R,leaflets=lf)
def poisson(rx,ry,r,rng,shape=None,tries=9000):
    P=[]
    for _ in range(tries):
        x,y=rng.uniform(-rx,rx),rng.uniform(-ry,ry)
        if (x/rx)**2+(y/ry)**2>1: continue
        if shape and not shape(x,y): continue
        if all((x-a)**2+(y-b)**2>r*r for a,b in P): P.append((x,y))
    return np.array(P)
def umbel(base,ang,h,rx,ry,r,rng,nsub=7,shape=None):
    """ombelle : base du pedoncule floral, direction, hauteur des rayons ; dome (rx,ry)"""
    base=np.array(base,float); d=unit(ang); nr=np.array([-d[1],d[0]])
    C=base+d*h
    P=poisson(rx,ry,r,rng,shape); pts=C+P[:,:1]*nr+P[:,1:]*d
    subs=[C+nr*rx*.74*math.sin(a)-d*(h*.40-ry*.15*math.cos(a)) for a in np.linspace(-1.35,1.35,nsub)]
    subs=np.array(subs)
    rays=[bez(base,base+(s-base)*.5+d*h*.10,s,np.linspace(0,1,16)) for s in subs]
    idx=np.array([np.argmin(((subs-p)**2).sum(1)) for p in pts])
    sec=[(subs[i],p) for i,p in zip(idx,pts)]
    return dict(base=base,center=C,flowers=pts,subs=subs,rays=rays,sec=sec,ang=ang)
def grape(base,ang,h,rx,ry,r,rng,nsub=6,shape=None):
    return umbel(base,ang,h,rx,ry,r,rng,nsub,shape)
def flower_pts(c,r,rot0=0,n=5):
    return [c+unit(rot0+2*math.pi*i/n)*r*.52 for i in range(n)]
def mirror(P,cx): Q=np.array(P,float).copy(); Q[...,0]=2*cx-Q[...,0]; return Q
def mleaf(l,cx):
    return dict(rachis=mirror(l['rachis'],cx),leaflets=[dict(out=mirror(x['out'],cx),mid=mirror(x['mid'],cx),veins=[mirror(v,cx) for v in x['veins']],R=mirror(x['R'],cx),L=mirror(x['L'],cx),len=x['len'],w=x['w'],p0=mirror(x['p0'],cx),p1=mirror(x['p1'],cx)) for x in l['leaflets']])
def mumb(u,cx):
    return dict(base=mirror(u['base'],cx),center=mirror(u['center'],cx),flowers=mirror(u['flowers'],cx),subs=mirror(u['subs'],cx),rays=[mirror(r,cx) for r in u['rays']],sec=[(mirror(a,cx),mirror(b,cx)) for a,b in u['sec']],ang=math.pi-u['ang'])
def taper(P,w0,w1):
    """ruban effile le long d'une polyligne"""
    P=np.asarray(P,float); N=normals(P); w=np.linspace(w0,w1,len(P))[:,None]/2
    return np.vstack([P+N*w,(P-N*w)[::-1]])
