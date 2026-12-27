import numpy as np, base64, json
from skimage.measure import marching_cubes
import fast_simplification as fs
from scipy.ndimage import map_coordinates
def sm(a,b,k):h=np.clip(.5+.5*(b-a)/k,0,1);return b+(a-b)*h-k*h*(1-h)
def cap(p,a,b,ra,rb,sq=(1,1,1)):
    a,b=np.array(a,float),np.array(b,float);s=np.array(sq);q=(p-a)/s;d=(b-a)/s;t=np.clip((q@d)/(d@d),0,1);return (np.linalg.norm(q-t[...,None]*d,axis=-1)-(ra+(rb-ra)*t))*min(sq)
def ell(p,c,r,rz=0,ry=0):
    q=p-np.array(c,float);C,S=np.cos(-rz),np.sin(-rz);q=np.stack([q[...,0]*C-q[...,1]*S,q[...,0]*S+q[...,1]*C,q[...,2]],-1)
    if ry:C,S=np.cos(ry),np.sin(ry);q=np.stack([q[...,0]*C-q[...,2]*S,q[...,1],q[...,0]*S+q[...,2]*C],-1)
    r=np.array(r,float);k=np.linalg.norm(q/r,axis=-1);k2=np.linalg.norm(q/r**2,axis=-1);return k*(k-1)/np.maximum(k2,1e-6)
def grid(lo,hi,h):ax=[np.arange(a,b+h,h) for a,b in zip(lo,hi)];return np.stack(np.meshgrid(*ax,indexing='ij'),-1).astype(np.float32)
def mesh(f,lo,h,tris,sd=None):
    v,t,_,_=marching_cubes(f,0.,spacing=(h,h,h));t=t[:,::-1] if False else t;v,t=fs.simplify(v.astype(np.float32),t.astype(np.int32),1-min(.999,tris/len(t))) if len(t)>tris else (v,t)
    g=np.gradient(f,h);n=np.stack([map_coordinates(q,(v/h).T,order=1) for q in g],-1);n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-9
    fn=np.cross(v[t[:,1]]-v[t[:,0]],v[t[:,2]]-v[t[:,0]]);fl=(fn*n[t].mean(1)).sum(1)<0;t[fl]=t[fl][:,::-1]
    S=f if sd is None else sd;ao=np.zeros(len(v))
    for i,d in enumerate((.04,.1,.2,.36)):
        d=d*(1 if h<.02 else 2);ao+=np.clip(d-map_coordinates(S,((v+n*d)/h).T,order=1,mode='nearest'),0,d)/d*(.32,.27,.22,.16)[i]
    return dict(v=v+np.array(lo),n=n,t=t,a=np.clip(1-ao,.25,1))
def pack(m):
    b=lambda a:base64.b64encode(a.tobytes()).decode()
    return dict(v=b(np.round(m['v']*4000).astype('<i2')),n=b(np.round(m['n']*127).astype('i1')),a=b(np.round(m['a']*255).astype('u1')),t=b(m['t'].astype('<u2')))
# ---- human, 1.8 m, faces +x
lo=(-.32,-.03,-.6);h=.0125;p=grid(lo,(.42,1.92,.6),h);q=p.copy();q[...,2]=abs(q[...,2])
f=ell(p,(0,1.32,0),(.135,.2,.19));f=sm(f,ell(p,(.005,1.08,0),(.112,.19,.145)),.07);f=sm(f,ell(p,(-.01,.94,0),(.125,.12,.165)),.06)
f=sm(f,ell(q,(.085,1.37,.085),(.06,.075,.09)),.035);f=sm(f,ell(q,(-.09,1.33,.09),(.05,.13,.08)),.04);f=sm(f,cap(q,(-.02,1.5,.06),(-.01,1.47,.17),.05,.06),.05);f=sm(f,cap(q,(-.075,.95,.075),(-.07,.9,.08),.085,.08),.05)
f=sm(f,cap(p,(-.015,1.46,0),(.012,1.62,0),.062,.055),.045)
hd=ell(p,(.005,1.735,0),(.1,.115,.08));hd=sm(hd,ell(p,(.035,1.665,0),(.068,.07,.056)),.04);hd=sm(hd,cap(p,(.1,1.735,0),(.122,1.69,0),.009,.017),.018);hd=sm(hd,cap(q,(.088,1.752,.012),(.078,1.752,.055),.013,.01),.018);hd=sm(hd,ell(q,(-.005,1.71,.083),(.02,.032,.01)),.012);hd=sm(hd,cap(q,(.092,1.655,.0),(.088,1.655,.02),.012,.007),.014)
f=sm(f,hd,.03)
f=sm(f,ell(q,(0,1.465,.205),(.07,.075,.068)),.05);f=sm(f,cap(q,(0,1.45,.215),(-.005,1.2,.33),.05,.04),.04);f=sm(f,cap(q,(.02,1.36,.255),(.018,1.28,.29),.034,.03),.03);f=sm(f,cap(q,(-.005,1.2,.33),(.03,.98,.415),.042,.026),.03);f=sm(f,ell(q,(.045,.915,.437),(.036,.058,.032)),.025);f=sm(f,cap(q,(.075,.93,.42),(.09,.89,.42),.014,.011),.015)
f=sm(f,cap(q,(0,.92,.095),(.015,.5,.115),.088,.052),.05);f=sm(f,cap(q,(.015,.5,.115),(-.02,.09,.125),.054,.034),.04);f=sm(f,ell(q,(-.03,.37,.122),(.045,.11,.044)),.04);f=sm(f,cap(q,(-.045,.04,.125),(.13,.022,.14),.04,.03),.04)
H=mesh(f,lo,h,3400)
# ---- Asian elephant, faces +x
lo=(-2.6,-.06,-1.5);h=.034;p=grid(lo,(3.7,3.9,1.5),h);q=p.copy();q[...,2]=abs(q[...,2])
b=ell(p,(-.05,2.2,0),(1.45,1.02,.9));b=sm(b,ell(p,(-.35,2.55,0),(1.05,.72,.66)),.3);b=sm(b,ell(p,(-1.05,2.1,0),(.75,.9,.78)),.3);b=sm(b,ell(p,(.85,2.15,0),(.7,.92,.76)),.3);b=sm(b,ell(p,(.1,1.75,0),(1.2,.72,.82)),.3);b=sm(b,cap(p,(1.0,2.5,0),(1.75,2.72,0),.68,.55),.3)
body=b.copy()
g=sm(b,ell(p,(1.98,2.78,0),(.6,.68,.54)),.2);g=sm(g,ell(q,(1.95,3.22,.21),(.36,.3,.27)),.14);g=sm(g,ell(p,(2.3,2.42,0),(.4,.46,.36)),.18);g=sm(g,cap(q,(2.2,2.35,.2),(2.6,2.08,.24),.17,.13),.12);g=sm(g,ell(q,(2.2,2.86,.42),(.2,.12,.1)),.1);g=sm(g,cap(p,(1.95,2.15,0),(2.35,1.92,0),.22,.09),.12)
T=[(2.42,2.5,0),(2.74,2.02,0),(2.86,1.52,0),(2.9,1.05,0),(3.0,.62,0),(3.24,.38,0),(3.42,.44,0)];rr=[.35,.255,.205,.165,.13,.1,.085]
for i in range(6):g=sm(g,cap(p,T[i],T[i+1],rr[i],rr[i+1]),.07)
g=sm(g,cap(q,(.92,2.0,.5),(.98,1.15,.54),.42,.27),.22);g=sm(g,cap(q,(.98,1.15,.54),(.95,.24,.54),.27,.225),.12);g=sm(g,cap(q,(.97,.13,.54),(.99,.1,.54),.265,.27),.1)
g=sm(g,cap(q,(-1.12,2.0,.46),(-.92,1.12,.52),.55,.29),.24);g=sm(g,cap(q,(-.92,1.12,.52),(-1.1,.26,.52),.28,.215),.14);g=sm(g,cap(q,(-1.09,.13,.52),(-1.06,.1,.52),.25,.255),.1)
g=np.maximum(g,-(p[...,1]-.0));g=sm(g,cap(p,(-1.75,2.45,0),(-1.98,1.75,0),.1,.05),.12);g=sm(g,cap(p,(-1.98,1.75,0),(-2.05,1.05,0),.045,.035),.04)
e=ell(q,(1.6,2.5,.86),(.5,.64,.07),.15,.5);e=sm(e,ell(q,(1.46,2.16,.92),(.3,.42,.065),.2,.55),.1);e=np.maximum(e,-(p[...,1]-1.6));E0=sm(g,e,.09)
E=mesh(E0,lo,h,9500)
x,y=p[...,0],p[...,1];cl=np.maximum(body-.075,np.maximum(np.maximum(abs(x+.12)-.86,1.62-y),-(body+.06)));K=mesh(cl,lo,h,4200,sd=np.minimum(E0,cl))
open('./models.js','w').write('window.MODELS='+json.dumps(dict(human=pack(H),ele=pack(E),cloth=pack(K)))+';')
print({k:(len(m['v']),len(m['t'])) for k,m in dict(H=H,E=E,K=K).items()})
