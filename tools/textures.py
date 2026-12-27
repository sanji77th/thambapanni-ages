s=open('base_textures.py').read().replace("O='./'","O='../app/game/assets/'")
extra='''
# 12 short animal fur
t=np.full((n,n),.5,np.float32)
for i in range(14000):
    x,y=R.integers(0,n,2);q=int(R.integers(6,16));k=float(R.uniform(.3,.7));dx=int(R.integers(-3,4))
    for oy in(0,-n):cv2.line(t,(int(x),int(y+oy)),(int(x+dx),int(y+oy+q)),k,1,cv2.LINE_AA)
L.append(norm(g3(t*.8+.2*fb(n,1.4,2))))
# 13 woven palm leaf
cw=n/8;rw=n/16;r=(Y//rw).astype(int);cc=(X//cw).astype(int);ov=(r+cc)%2;u=(X%cw)/cw;v=(Y%rw)/rw
t=np.where(ov==0,.62*(1-.5*abs(v-.5)*2*.7),.5*(1-.5*abs(u-.5)*2*.8))+.25*(fb(n,1,4,1e9,.1,1)-.5)+.2*(fb(n,1.6,2)-.5);t=t*(1-.55*(np.minimum(v,1-v)<.07))*(1-.45*(np.minimum(u,1-u)<.03));L.append(norm(g3(np.clip(t,.04,1))))
# 14 wattle and daub
t=.55+.5*(fb(n,1.4,2)-.5);a,b,_=wor(n,90);t-=.22*(1-sm(0,3,b-a));st=np.zeros((n,n),np.float32)
for i in range(1500):
    x,y=R.integers(0,n,2);an=R.uniform(0,6.28);l=R.uniform(6,18);cv2.line(st,(int(x),int(y)),(int(x+np.cos(an)*l),int(y+np.sin(an)*l)),1.,1,cv2.LINE_AA)
t+=.16*st;L.append(norm(g3(np.clip(t,.04,1))))
# 15 ship planking with stitched seams
pl=n/8;k=(Y//pl).astype(int);pv=R.random(8)[k];e=np.minimum(Y%pl,pl-Y%pl);t=(.36+.22*pv+.6*(fb(n,1.1,3,1e9,.05,1).T*0+fb(n,1.1,3,1e9,1,.05)-.5))*(.25+.75*sm(0,5,e))
sx=((X%(n/20))<4)&(e<11);t=np.where(sx,.78,t);L.append(norm(g3(np.clip(t,.04,1))))
S=np.vstack'''
s=s.replace("S=np.vstack",extra.strip('\n'),1).replace("L[i*4:i*4+4]) for i in range(3)]","L[i*4:i*4+4]) for i in range(4)]")
i=s.index("Image.fromarray(np.clip(np.vstack([np.hstack([G,D])");j=s.index("# ---- noise (rgb)")
gr='''
DG=(np.array([112,96,46.])*(.6+.8*fb(N,1.3,2))[...,None]).astype(np.float32)
strokes(DG,15000,(14,34),C('#8a7a3a','#9c8a48','#77692f'),2);strokes(DG,30000,(9,28),C('#b8a55c','#a8944c','#c9b872','#8f8440','#7f8a3e'),1);strokes(DG,5000,(7,20),C('#ddcd8e','#cdbb78'),1);DG*=(.8+.4*fb(N,1.8,1))[...,None]
RD=(np.array([158,74,42.])*(.55+.9*fb(N,1.25,2))[...,None]).astype(np.float32);RD*=(1+.35*(fb(N,.5,60)-.5))[...,None].astype(np.float32);peb(RD,800,(1,3.4),C('#a85a38','#8a4428','#c07a52'));peb(RD,40,(4,9),C('#8d6a55','#7a4a35'))
rp=fb(N,1.2,6,40,.25,1.);SA=np.array([214,178,124.])*(.78+.34*fb(N,.45,50)+.3*(rp-.5)+.18*(fb(N,1.7,1)-.5))[...,None];SA=SA.astype(np.float32);peb(SA,160,(1,2.6),C('#f2e6d0','#c99a78','#a8785c'))
LT=(np.array([84,62,36.])*(.5+.9*fb(N,1.2,2))[...,None]).astype(np.float32)
for i in range(5200):
    x,y=R.integers(0,N,2);c=C('#8a6334','#a07a42','#6d4a28','#b5934f','#7a6a34','#5c4426')[R.integers(6)]*R.uniform(.65,1.2);a=float(R.uniform(0,360));w=R.uniform(5,13)
    for ox in(0,N,-N):
        for oy in(0,N,-N):
            if -20<x+ox<N+20 and -20<y+oy<N+20:
                cv2.ellipse(LT,(int(x+ox+2),int(y+oy+2)),(int(w),int(w*.42)),a,0,360,tuple(float(q) for q in c*.4),-1,cv2.LINE_AA);cv2.ellipse(LT,(int(x+ox),int(y+oy)),(int(w),int(w*.42)),a,0,360,tuple(float(q) for q in c),-1,cv2.LINE_AA)
a,b,i=wor(N,90,1.,2.6);k=R.random(90)[i];CL=np.array([150,64,38.])*(.5+.55*k*.5+.85*(fb(N,1.3,2,1e9,.4,1.2)-.2))[...,None]*(.55+.45*sm(0,12,b-a))[...,None]
Image.fromarray(np.clip(np.vstack([np.hstack([G,DG,RD,SA]),np.hstack([LT,U,CL,F])]),0,255).astype('u1')).save(O+'ground.jpg',quality=80)
'''
s=s[:i]+gr+s[j:]
s=s.replace("range(1000)","range(1000)")+'''
# ---- second foliage sheet: palmyra fan | fine dry leaves / tall illuk | mangrove spray
sf=cr.ImageSurface(cr.FORMAT_ARGB32,z,z);c=cr.Context(sf);cell(0,0)
for i in range(46):
    a=-1.57+ (i-22.5)/22.5*2.05;l=R.uniform(400,440)*(1-.16*abs(a+1.57)/2);p=np.array([.42,.5,.2])*R.uniform(.7,1.12)
    for sg,k in((1,1.),(-1,.72)):
        c.move_to(256,440);dx,dy=np.cos(a),np.sin(a);nx,ny=-dy,dx;w=19;c.line_to(256+dx*l*.55+nx*w*sg,440+dy*l*.55+ny*w*sg);c.line_to(256+dx*l,440+dy*l);c.close_path();g=cr.LinearGradient(256,440,256+dx*l,440+dy*l);q=np.clip(p*k,0,1);g.add_color_stop_rgb(0,*(q*.75));g.add_color_stop_rgb(.7,*q);g.add_color_stop_rgb(1,*np.clip(q*np.array([1.35,1.2,.9]),0,1));c.set_source(g);c.fill()
c.restore();cell(1,0)
for b in range(26):
    a=R.uniform(0,6.28);x=y=256.;c.set_line_width(2.4);c.set_source_rgb(.36,.29,.2);c.move_to(x,y);pts=[];L0=R.uniform(110,225)
    for q in range(12):x+=np.cos(a)*L0/12;y+=np.sin(a)*L0/12;a+=R.uniform(-.3,.3);pts.append((x,y,a));c.line_to(x,y)
    c.stroke()
    for x,y,a in pts[1:]:
        for s_ in(-1,1):
            d=R.uniform(.7,1.15);leaf(x,y,a+s_*R.uniform(.5,1.4),R.uniform(17,28),R.uniform(5,8),np.array([.40+R.uniform(-.05,.1),.45,.2])*d)
c.restore();cell(0,1)
for i in range(110):
    x=R.normal(256,62);le=R.uniform(260,490)*np.exp(-((x-256)/210)**2);dx=(x-256)*.8+R.normal(0,60);w=R.uniform(3,5.5);p=C('#9a8f4a','#b3a45c','#84853c','#c4b574','#74803a')[R.integers(5)]/255*R.uniform(.72,1.12);g=cr.LinearGradient(0,512,0,512-le);g.add_color_stop_rgb(0,*(p*.5));g.add_color_stop_rgb(1,*np.clip(p*1.2,0,1));c.set_source(g);c.move_to(x-w,512);c.curve_to(x-w*.6,512-le*.5,x+dx*.3,512-le*.85,x+dx,512-le);c.curve_to(x+dx*.3+w,512-le*.8,x+w,512-le*.45,x+w,512);c.fill()
    if i%3==0:
        for q in range(9):leaf(x+dx*(.86+q*.017),512-le*(.86+q*.017),-1.57+R.uniform(-.7,.7),14,2.6,np.array([.92,.88,.74]))
c.restore();cell(1,1)
for d in range(3):
    for b in range(12):
        a=R.uniform(0,6.28);L0=R.uniform(80,205);x=y=256.;pts=[]
        for q in range(6):x+=np.cos(a)*L0/6;y+=np.sin(a)*L0/6;a+=R.uniform(-.25,.25);pts.append((x,y,a))
        for x,y,a in pts[1:]:
            for k in range(5):leaf(x,y,a+(k-2)*.62+R.uniform(-.15,.15),R.uniform(46,60),R.uniform(12,15),np.array([.2,.4,.16])*(.62+.26*d+R.uniform(-.1,.12)))
c.restore();A=np.frombuffer(sf.get_data(),'u1').reshape(z,z,4).astype(float);al=A[...,3:]/255;rgb=np.where(al>0,A[...,:3]/np.maximum(al,1e-3),0)[...,::-1]
bl=rgb*al;wt=al.copy();out=rgb.copy();done=al>.6
for k in(5,17,61,201):
    b=cv2.blur(bl,(k,k));q=cv2.blur(wt,(k,k))[...,None];f=(~done)&(q>.004);out=np.where(f,b/np.maximum(q,1e-4),out);done|=f
Image.fromarray(np.dstack([np.clip(out,0,255),A[...,3]]).astype('u1')).save(O+'leaf2.webp',quality=86,exact=True,method=5)
'''
exec(compile(s,'t','exec'))
