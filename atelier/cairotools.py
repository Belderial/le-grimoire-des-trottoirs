import cairocffi as cairo, numpy as np, cv2, math
def hexc(h,a=1.0): h=h.lstrip('#'); return tuple(int(h[i:i+2],16)/255 for i in (0,2,4))+(a,)
class C:
    def __init__(s,w,h,bg=None):
        s.w,s.h=w,h; s.surf=cairo.ImageSurface(cairo.FORMAT_ARGB32,w,h); s.c=cairo.Context(s.surf); s.c.set_antialias(cairo.ANTIALIAS_BEST)
        s.c.set_line_cap(cairo.LINE_CAP_ROUND); s.c.set_line_join(cairo.LINE_JOIN_ROUND)
        if bg: s.c.set_source_rgba(*hexc(bg)); s.c.paint()
    def src(s,col,a=1.0):
        if isinstance(col,str): s.c.set_source_rgba(*hexc(col,a))
        elif isinstance(col,(tuple,list)): s.c.set_source_rgba(*(tuple(col)+((a,) if len(col)==3 else ())))
        else: s.c.set_source(col)
        return s
    def path(s,P,close=True):
        c=s.c; c.move_to(*P[0])
        for p in P[1:]: c.line_to(*p)
        if close: c.close_path()
        return s
    def fill(s,P,col,a=1.0): s.path(P); s.src(col,a); s.c.fill(); return s
    def line(s,P,col,w,a=1.0,close=False): s.path(P,close); s.src(col,a); s.c.set_line_width(w); s.c.stroke(); return s
    def circ(s,p,r,col=None,a=1.0,lw=None):
        s.c.new_sub_path(); s.c.arc(p[0],p[1],r,0,2*math.pi)
        if col is not None:
            s.src(col,a)
            if lw: s.c.set_line_width(lw); s.c.stroke()
            else: s.c.fill()
        return s
    def np(s):
        s.surf.flush(); a=np.frombuffer(s.surf.get_data(),np.uint8).reshape(s.h,s.surf.get_stride()//4,4)[:,:s.w].copy(); return a  # BGRA premult
def over(dst,srcp):
    """dst BGR uint8, src BGRA premultiplie"""
    a=srcp[...,3:].astype(np.uint16); d=dst.astype(np.uint16)
    return np.clip(srcp[...,:3].astype(np.uint16)+(d*(255-a)+127)//255,0,255).astype(np.uint8)
def lin(x0,y0,x1,y1,stops):
    g=cairo.LinearGradient(x0,y0,x1,y1)
    for t,c,*a in stops: g.add_color_stop_rgba(t,*hexc(c,*(a or [1.0])))
    return g
def rad(x0,y0,r0,x1,y1,r1,stops):
    g=cairo.RadialGradient(x0,y0,r0,x1,y1,r1)
    for t,c,*a in stops: g.add_color_stop_rgba(t,*hexc(c,*(a or [1.0])))
    return g
def noise(w,h,scale,seed=0,oct=4,pers=.5):
    rng=np.random.default_rng(seed); out=np.zeros((h,w),np.float32); amp=1; tot=0
    for o in range(oct):
        sw,sh=max(2,int(w/scale*(2**o))+2),max(2,int(h/scale*(2**o))+2)
        g=rng.random((sh,sw),np.float32); out+=amp*cv2.resize(g,(w,h),interpolation=cv2.INTER_CUBIC); tot+=amp; amp*=pers
    out/=tot; return (out-out.min())/(out.max()-out.min()+1e-6)
def blur(a,s):
    if s>12:
        k=4; h,w=a.shape[:2]; sm=cv2.resize(a,(w//k,h//k),interpolation=cv2.INTER_AREA); return cv2.resize(cv2.GaussianBlur(sm,(0,0),s/k),(w,h),interpolation=cv2.INTER_LINEAR)
    return cv2.GaussianBlur(a,(0,0),s)
def shadow(dst,alpha,dx,dy,s,op,col=(20,10,20)):
    sh=np.roll(np.roll(alpha,dy,0),dx,1); sh=blur(sh,s).astype(np.float32)/255*op
    return np.clip(dst*(1-sh[...,None])+np.array(col,np.float32)*sh[...,None],0,255).astype(np.uint8)
def save(p,im,q=88):
    from PIL import Image
    if im.shape[2]==4: im=im[...,[2,1,0,3]]
    else: im=im[...,::-1]
    Image.fromarray(im).save(p,quality=q,method=6) if p.endswith('webp') else Image.fromarray(im).save(p,quality=q)
def readrgba(p): return cv2.imread(p,cv2.IMREAD_UNCHANGED)
def paste(dst,rgba,x,y,scale=1.0,op=1.0,flip=False,angle=0):
    """colle un RGBA droit (non premultiplie) sur dst BGR"""
    im=rgba[:,::-1] if flip else rgba
    im=im.astype(np.float32); im[...,:3]*=im[...,3:]/255
    if angle:
        h,w=im.shape[:2]; M=cv2.getRotationMatrix2D((w/2,h/2),angle,1); c,s=abs(M[0,0]),abs(M[0,1]); nw,nh=int(h*s+w*c),int(h*c+w*s); M[0,2]+=nw/2-w/2; M[1,2]+=nh/2-h/2
        im=cv2.warpAffine(im,M,(nw,nh),flags=cv2.INTER_AREA)
    if scale!=1: im=cv2.resize(im,None,fx=scale,fy=scale,interpolation=cv2.INTER_AREA if scale<1 else cv2.INTER_CUBIC)
    im=np.clip(im,0,255); h,w=im.shape[:2]; H,W=dst.shape[:2]; x,y=int(x),int(y)
    x0,y0,x1,y1=max(x,0),max(y,0),min(x+w,W),min(y+h,H)
    s=im[y0-y:y1-y,x0-x:x1-x]*op; d=dst[y0:y1,x0:x1].astype(np.float32)
    dst[y0:y1,x0:x1]=np.clip(s[...,:3]+d*(1-s[...,3:]/255),0,255).astype(np.uint8); return dst
def place(rgba,W,H,x,y,scale=1.0,flip=False,angle=0):
    """place un RGBA droit sur un calque WxH, renvoie BGRA premultiplie"""
    im=rgba[:,::-1] if flip else rgba
    im=im.astype(np.float32); im[...,:3]*=im[...,3:]/255
    if angle:
        h,w=im.shape[:2]; M=cv2.getRotationMatrix2D((w/2,h/2),angle,1); c,s=abs(M[0,0]),abs(M[0,1]); nw,nh=int(h*s+w*c),int(h*c+w*s); M[0,2]+=nw/2-w/2; M[1,2]+=nh/2-h/2
        im=cv2.warpAffine(im,M,(nw,nh),flags=cv2.INTER_LINEAR)
    if scale!=1: im=cv2.resize(im,None,fx=scale,fy=scale,interpolation=cv2.INTER_AREA if scale<1 else cv2.INTER_CUBIC)
    im=np.clip(im,0,255); h,w=im.shape[:2]; out=np.zeros((H,W,4),np.uint8); x,y=int(x),int(y)
    x0,y0,x1,y1=max(x,0),max(y,0),min(x+w,W),min(y+h,H)
    out[y0:y1,x0:x1]=im[y0-y:y1-y,x0-x:x1-x].astype(np.uint8); return out
