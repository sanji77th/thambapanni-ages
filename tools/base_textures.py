import numpy as np, cv2
from PIL import Image
from scipy.spatial import cKDTree
R=np.random.default_rng(5);O='./'
def fb(n,beta=1.8,lo=1,hi=1e9,ax=1.,ay=1.):          # tileable spectral noise 0..1
    f=np.fft.fftfreq(n)*n;fx,fy=np.meshgrid(f*ax,f*ay);r=np.hypot(fx,fy);r[0,0]=1
    a=np.where((r>=lo)&(r<=hi),r**(-beta/1.0),0);a[0,0]=0
    x=np.fft.ifft2(np.fft.fft2(R.normal(size=(n,n)))*a).real;x=(x-x.mean())/x.std();return np.clip(.5+x*.2,0,1)
def wor(n,c,sx=1.,sy=1.):                              # tileable cells: F1,F2,id
    p=R.random((c,2))*[n/sx,n/sy];g=np.stack(np.meshgrid(np.arange(n)/sx,np.arange(n)/sy),-1).reshape(-1,2)
    d,i=cKDTree(p,boxsize=[n/sx+1e-6,n/sy+1e-6]).query(g,k=2);return d[:,0].reshape(n,n),d[:,1].reshape(n,n),i[:,0].reshape(n,n)
sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
g3=lambda x:np.repeat(np.asarray(x)[...,None],3,2)
def norm(t,m=.5):return np.clip(t*(m/t.mean()),0,1)
n=512;Y,X=np.mgrid[0:n,0:n];L=[]
# 0 cloth
w=.5+.09*np.sin(X*np.pi/4)*np.sign(np.sin(Y*np.pi/4))+.12*(fb(n,1.4,2)-.5)*2+.1*(fb(n,1.5,2,60,1,.15)-.5)*2;L.append(g3(w))
# 1 skin
L.append(g3(.5+.12*(fb(n,1.3,2)-.5)+.05*(fb(n,.4,40)-.5)))
# 2 elephant hide: two scales of folded wrinkles
a,b,_=wor(n,420,1.,.55);c1=sm(0,5,b-a);a,b,_=wor(n,2600);c2=sm(0,2.6,b-a)
e=.36+.11*c1+.09*c2+.35*(fb(n,1.5,2)-.5);t=g3(e);t[...,0]*=1+.18*(fb(n,2,1)-.5);t[...,2]*=1-.1*(fb(n,2,1)-.5);L.append(norm(t))
# 3 brick
rows,cols=16,8;h=n/rows;bw=n/cols;ro=(Y//h).astype(int);xo=(X+(ro%2)*bw/2+3*(fb(n,1.5,4)-.5))%n;co=(xo//bw).astype(int)
dx=np.minimum(xo%bw,bw-xo%bw);dy=np.minimum(Y%h,h-Y%h)+3*(fb(n,1.2,8)-.5);m=sm(1.2,4.2,np.minimum(dx,dy))
idv=R.random((rows,cols))[ro,co];hue=R.random((rows,cols))[ro,co]
v=(.36+.3*idv+.42*(fb(n,1.1,3)-.5));br=np.stack([v*(1.05+.1*hue),v*(.93+.16*hue),v*(.82+.25*hue)],-1);mo=g3(.36+.2*(fb(n,1,6)-.5))
t=br*m[...,None]+mo*(1-m[...,None]);t*=(1-.35*sm(.55,.75,fb(n,2,1)))[...,None];L.append(norm(t))
# 4 plaster
s=fb(n,1.8,1);st=fb(n,1.5,2,1e9,.12,1.);t=g3(.55-.28*sm(.52,.8,s)-.2*sm(.5,.85,st)+.12*(fb(n,.8,20)-.5));a,b,_=wor(n,40);t-=g3(.12*(1-sm(0,1.8,b-a))*(s>.5));L.append(norm(t))
# 5 roof tiles
rw=n/10;cw=n/16;r=(Y//rw).astype(int);x=(X+(r%2)*cw/2)%n;c=(x//cw).astype(int);u=(x%cw)/cw-.5;v=(Y%rw)/rw
idv=R.random((10,16))[r,c];ed=v-(.78+.2*np.sqrt(np.clip(1-4*u*u,0,1)));t=(.32+.3*idv)*(1-1.6*u*u)*(.62+.5*v);t=np.where(ed>0,t*.35,t)*(1-.5*sm(.42,.5,abs(u)));t*=.75+.5*fb(n,1.4,2);L.append(norm(g3(t)))
# 6 wood
gr=fb(n,1.1,3,1e9,.05,1);pl=(X//(n/6)).astype(int);pv=R.random(6)[pl];e=np.minimum(X%(n/6),n/6-X%(n/6));t=(.3+.35*pv*.6+.7*(gr-.5)+.2*np.sin((X+14*fb(n,2,1,20,.2,1)*6)*.35)*.25)*(.35+.65*sm(0,4,e));L.append(norm(g3(np.clip(t,0.03,1))))
# 7 hammered metal
a,b,_=wor(n,900);L.append(norm(g3(.5+.12*sm(0,12,a)-.1+.18*(fb(n,1.2,2)-.5)+.08*(fb(n,.5,20,1e9,1,.1)-.5))))
# 8 bark
a,b,_=wor(n,260,.6,1.8);t=.2+.3*sm(0,9,(b-a))+.5*(fb(n,1.1,3,1e9,.2,1)-.5)+.2*(fb(n,1.5,2)-.5);t=g3(np.clip(t,.04,1));t[...,1]*=1+.25*sm(.55,.75,fb(n,2,1));L.append(norm(t))
# 9 rock
a,b,_=wor(n,60);t=.48+.55*(fb(n,1.35,2)-.5)-.16*(1-sm(0,4,b-a));t=g3(np.clip(t,.05,1));l=sm(.6,.72,fb(n,1.6,3));t=t*(1-.5*l[...,None])+np.array([.38,.45,.22])*.5*l[...,None];L.append(norm(t))
# 10 paint / thatch straw
t=np.full((n,n),.2,np.float32);
for i in range(9000):
    x,y=R.integers(0,n,2);q=int(R.integers(20,60));k=float(R.uniform(.2,.8));dx=int(R.integers(-4,5))
    for oy in(0,-n):cv2.line(t,(int(x),int(y+oy)),(int(x+dx),int(y+oy+q)),k,1,cv2.LINE_AA)
L.append(norm(g3(t)))
# 11 distant canopy
a,b,i=wor(n,700);k=R.random(700)[i];t=(.25+.35*k)*(1.25-a/a.max()*1.5)+.3*(fb(n,1,4)-.5);t=g3(np.clip(t,.02,1));t[...,0]*=.8+.5*k;L.append(norm(t))
S=np.vstack([np.hstack(L[i*4:i*4+4]) for i in range(3)]);Image.fromarray((np.clip(S,0,1)*255).astype('u1')).save(O+'mat.jpg',quality=88)
# ---- ground: grass, dirt, flagstones, mud with pebbles
N=1024
def strokes(img,cnt,ln,cols,wd=1,ang=None):
    for i in range(cnt):
        x,y=R.integers(0,N,2);l=R.uniform(*ln);a=R.uniform(0,6.28);dx,dy=np.cos(a)*l,np.sin(a)*l;c=cols[R.integers(len(cols))]*R.uniform(.62,1.25);c=tuple(float(q) for q in c)
        for ox in((0,-N) if x+l>N else (0,N) if x<l else (0,)):
            for oy in((0,-N) if y+l>N else (0,N) if y<l else (0,)):cv2.line(img,(int(x+ox),int(y+oy)),(int(x+dx+ox),int(y+dy+oy)),c,wd,cv2.LINE_AA)
C=lambda *h:[np.array([int(q[i:i+2],16) for i in(1,3,5)],float) for q in h]
G=(np.array([52,62,24.])*(.7+.8*fb(N,1.3,2))[...,None]).astype(np.float32)
strokes(G,16000,(14,34),C('#47591f','#566a25','#3f511c'),2);strokes(G,30000,(9,26),C('#6b8030','#7d9038','#5d742a','#8f9a45','#a39c55'),1);strokes(G,4500,(7,18),C('#a9ad58','#c0b56c','#93a848'),1)
G*=(.82+.36*fb(N,1.8,1))[...,None]
def peb(img,cnt,rr,cols):
    for i in range(cnt):
        x,y=R.integers(0,N,2);r=R.uniform(*rr);c=cols[R.integers(len(cols))]*R.uniform(.7,1.15);a=float(R.uniform(0,180));ax=(int(r*8),int(r*R.uniform(5,8)))
        for ox in(0,N,-N):
            for oy in(0,N,-N):
                if -r-6<x+ox<N+r+6 and -r-6<y+oy<N+r+6:
                    P=lambda d,e:(int((x+ox+d)*8),int((y+oy+e)*8))
                    cv2.ellipse(img,P(r*.3,r*.35),ax,a,0,360,tuple(float(q) for q in c*.35),-1,cv2.LINE_AA,3);cv2.ellipse(img,P(0,0),ax,a,0,360,tuple(float(q) for q in c),-1,cv2.LINE_AA,3);cv2.ellipse(img,P(-r*.2,-r*.25),(int(ax[0]*.6),int(ax[1]*.55)),a,0,360,tuple(float(q) for q in np.minimum(c*1.22,255)),-1,cv2.LINE_AA,3)
f=fb(N,1.25,2);D=(np.array([150,98,58.])*(.55+.9*f)[...,None]).astype(np.float32);D*=(1+.35*(fb(N,.5,60)-.5))[...,None].astype(np.float32);peb(D,900,(1,3.2),C('#a9774c','#8d5f3a','#b88c60'));peb(D,60,(4,9),C('#a98a68','#93765a'))
a,b,i=wor(N,64);ed=(b-a)+6*(fb(N,1.3,4)-.5);m=sm(3,9,ed);k=R.random(64)[i];st=np.stack([196-40*k,166-38*k,122-34*k],-1)*(.68+.6*fb(N,1.2,2))[...,None];F=st*m[...,None]+np.array([112,82,50.])*(.6+.6*fb(N,1,4))[...,None]*(1-m[...,None]);F*=(.8+.2*sm(5,22,ed))[...,None]
U=(np.array([96,74,46.])*(.6+.8*fb(N,1.3,2))[...,None]).astype(np.float32);peb(U,1500,(2,6),C('#8b7a62','#a3937a','#6d5e4a','#7a6b50'));peb(U,120,(8,17),C('#938670','#7d725f','#a69a84'))
Image.fromarray(np.clip(np.vstack([np.hstack([G,D]),np.hstack([F,U])]),0,255).astype('u1')).save(O+'ground.jpg',quality=84)
# ---- noise (rgb) and water normals
Image.fromarray((np.stack([fb(256,1.5,1),fb(256,1.2,2),fb(256,1.9,1)],-1)*255).astype('u1')).save(O+'noise.png')
h=fb(512,1.5,3,90)*60;nx=np.roll(h,1,1)-np.roll(h,-1,1);ny=np.roll(h,1,0)-np.roll(h,-1,0);q=np.stack([nx,ny,np.full_like(nx,1.6)],-1);q/=np.linalg.norm(q,axis=-1,keepdims=True);Image.fromarray(((q*.5+.5)*255).astype('u1')).save(O+'wave.jpg',quality=90)
# ---- foliage atlas: leaf spray | palm frond / grass tuft | bush with flowers
import cairocffi as cr
z=1024;h=512;sf=cr.ImageSurface(cr.FORMAT_ARGB32,z,z);c=cr.Context(sf)
def leaf(x,y,a,l,w,col):
    c.save();c.translate(x,y);c.rotate(a)
    for sgn,k in((1,1.),(-1,.76)):
        c.move_to(0,0);c.curve_to(l*.25,sgn*w,l*.7,sgn*w*.8,l,0);c.close_path();g=cr.LinearGradient(0,0,l,0);p=np.clip(col*k,0,1);g.add_color_stop_rgb(0,*(p*.65));g.add_color_stop_rgb(1,*np.clip(p*1.12,0,1));c.set_source(g);c.fill()
    c.set_source_rgba(*np.clip(col*1.4,0,1),.55);c.set_line_width(max(.8,l*.022));c.move_to(0,0);c.line_to(l*.92,0);c.stroke();c.restore()
def cell(i,j):c.save();c.rectangle(i*h+3,j*h+3,h-6,h-6);c.clip();c.translate(i*h,j*h)
def gcol(d):return np.array([.30+R.uniform(-.06,.1),.43+R.uniform(-.06,.08),.13+R.uniform(-.03,.05)])*d
cell(0,0)
for d in range(3):
    for b in range(13):
        a=R.uniform(0,6.28);L0=R.uniform(90,215)*(1-.1*d);x=y=256.;c.set_line_width(4-d);c.set_source_rgb(.25,.17,.09);c.move_to(x,y);pts=[]
        for s in range(9):x+=np.cos(a)*L0/9;y+=np.sin(a)*L0/9;a+=R.uniform(-.2,.2);pts.append((x,y,a));c.line_to(x,y)
        c.stroke()
        for x,y,a in pts[1:]:
            for s in(-1,1):leaf(x,y,a+s*R.uniform(.5,1.2),R.uniform(32,52),R.uniform(8,13),gcol(.58+.24*d+R.uniform(-.08,.08)))
        leaf(x,y,a,44,11,gcol(.7+.2*d))
c.restore();cell(1,0)                                  # frond: base at left middle, tip right
for i in range(74):
    t=i/74;x=14+t*470;y=256+18*np.sin(t*3);l=(70+165*np.sin(min(1,t*1.25+.12)*np.pi)**.8)*R.uniform(.88,1.06)
    for s in(-1,1):leaf(x,y,s*(1.12-.75*t)+R.uniform(-.06,.06),l,6.2,np.array([.36,.47,.13])*R.uniform(.62,1.12))
c.set_source_rgb(.55,.5,.22);c.set_line_width(7);c.move_to(0,256);[c.line_to(14+t*470,256+18*np.sin(t*3)) for t in np.linspace(0,1,30)];c.stroke();c.restore();cell(0,1)
for i in range(120):
    x=R.normal(256,70);le=R.uniform(150,440)*np.exp(-((x-256)/190)**2);dx=(x-256)*.9+R.normal(0,55);w=R.uniform(4,8);p=C('#6f8433','#87983e','#5a7029','#a7a357','#94a34a')[R.integers(5)]/255*R.uniform(.7,1.15);g=cr.LinearGradient(0,512,0,512-le);g.add_color_stop_rgb(0,*(p*.5));g.add_color_stop_rgb(1,*np.clip(p*1.15,0,1));c.set_source(g);c.move_to(x-w,512);c.curve_to(x-w*.6,512-le*.5,x+dx*.4,512-le*.85,x+dx,512-le);c.curve_to(x+dx*.4+w,512-le*.8,x+w,512-le*.45,x+w,512);c.fill()
c.restore();cell(1,1)
for i in range(1000):
    a=R.uniform(3.14,6.28);r=235*R.random()**.5;x=256+np.cos(a)*r;y=500+np.sin(a)*r*1.75*.98;d=.5+.55*(500-y)/420*.8+R.uniform(-.1,.1)
    leaf(x,y,a+R.uniform(-.9,.9),R.uniform(28,46),R.uniform(8,12),gcol(d))
for i in range(26):
    a=R.uniform(3.3,6.1);r=215*R.random()**.4;x=256+np.cos(a)*r;y=490+np.sin(a)*r*1.7
    for k in range(5):leaf(x,y,k*1.257+i,15,6,np.array([.95,.42,.2]) if i%2 else np.array([.98,.9,.72]))
c.restore();A=np.frombuffer(sf.get_data(),'u1').reshape(z,z,4).astype(float);al=A[...,3:]/255;rgb=np.where(al>0,A[...,:3]/np.maximum(al,1e-3),0)[...,::-1]
bl=rgb*al;wt=al.copy();out=rgb.copy();done=al>.6
for k in(5,17,61,201):
    b=cv2.blur(bl,(k,k));q=cv2.blur(wt,(k,k))[...,None];f=(~done)&(q>.004);out=np.where(f,b/np.maximum(q,1e-4),out);done|=f
Image.fromarray(np.dstack([np.clip(out,0,255),A[...,3]]).astype('u1')).save(O+'leaf.webp',quality=86,exact=True,method=5)
