import bpy,bmesh,numpy as np,sys,math,os;sys.path.insert(0,'.');from insan import *
from mathutils import Vector,noise;from mathutils.bvhtree import BVHTree
from scipy.spatial import ConvexHull
R=np.random.default_rng(7);V,UV,G,J=kur(.60,-.20)
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;dg=lambda:bpy.context.evaluated_depsgraph_get()
import json;W=json.load(open(D+'rigs/standard/weights.default.json'))['weights'];kw=np.zeros(len(V))
for b in W:
    if re.match(r'(upperarm|lowerarm|wrist|finger|metacarpal)',b):
        for v,x in W[b]:kw[v]+=x
# ---------- malzeme ----------
class M:
    def __init__(s,n):
        s.m=bpy.data.materials.new(n);s.m.use_nodes=True;s.t=s.m.node_tree;s.n=s.t.nodes;s.l=s.t.links;s.b=s.n['Principled BSDF'];s.o=s.n['Material Output'];s.g=s.a('ShaderNodeNewGeometry');s.tc=s.a('ShaderNodeTexCoord').outputs['Object']
    def a(s,k,**i):
        n=s.n.new(k)
        for a,v in i.items():
            if a in n.inputs.keys():n.inputs[a].default_value=v
            else:setattr(n,a,v)
        return n
    def set(s,**k):
        for a,v in k.items():
            a=a.replace('_',' ');q=s.b.inputs[a]
            if hasattr(v,'is_output'):s.l.new(v,q)
            else:q.default_value=v
    def nz(s,sc=5,d=4,vec=None,sx=None):
        n=s.a('ShaderNodeTexNoise',Scale=sc,Detail=d);v=vec or s.tc
        if sx:
            m=s.a('ShaderNodeMapping');m.inputs['Scale'].default_value=sx;s.l.new(v,m.inputs[0]);v=m.outputs[0]
        s.l.new(v,n.inputs['Vector']);return n.outputs[0]
    def rmp(s,f,*st):
        n=s.a('ShaderNodeValToRGB');e=n.color_ramp.elements
        while len(e)<len(st):e.new(.5)
        for q,(p,c) in zip(e,st):q.position=p;q.color=(*c,1) if len(c)==3 else c
        s.l.new(f,n.inputs[0]);return n.outputs[0]
    def mix(s,f,a,b):
        n=s.a('ShaderNodeMix',data_type='RGBA')
        for q,v in ((n.inputs[0],f),(n.inputs[6],a),(n.inputs[7],b)):
            if hasattr(v,'is_output'):s.l.new(v,q)
            else:q.default_value=v if isinstance(v,float) else (*v,1)
        return n.outputs[2]
    def mat(s,op,a,b=0.):
        n=s.a('ShaderNodeMath',operation=op)
        for q,v in zip(n.inputs,(a,b)):
            if hasattr(v,'is_output'):s.l.new(v,q)
            else:q.default_value=v
        return n.outputs[0]
    def bump(s,h,d=.002,st=1.,prev=None):
        n=s.a('ShaderNodeBump',Strength=st,Distance=d);s.l.new(h,n.inputs['Height'])
        if prev:s.l.new(prev,n.inputs['Normal'])
        s.l.new(n.outputs[0],s.b.inputs['Normal']);return n.outputs[0]
    def yuk(s):
        n=s.a('ShaderNodeSeparateXYZ');s.l.new(s.g.outputs['Normal'],n.inputs[0]);return n.outputs[2]
    def attr(s,n):
        q=s.a('ShaderNodeAttribute',attribute_name=n);return q.outputs['Fac']
def kirag(m,base,g=.55,sc=9):  # üst yüzeylere tutunan kar/kırağı
    f=m.rmp(m.mat('ADD',m.mat('MULTIPLY',m.yuk(),.55),m.mat('MULTIPLY',m.nz(sc,8),.8)),(.62,(0,0,0)),(.86,(g,g,g)));return m.mix(f,base,(.82,.9,.96)),f
def yun(n,c1,c2,g=.6,hem=0):
    m=M(n);k=m.mix(m.nz(6,6),c1,c2);w=m.nz(420,2);k=m.mix(m.mat('MULTIPLY',w,.22),k,tuple(q*3 for q in c2));c,f=kirag(m,k,g)
    if hem:z=m.a('ShaderNodeSeparateXYZ');m.l.new(m.tc,z.inputs[0]);c=m.mix(m.rmp(m.mat('ADD',m.mat('MULTIPLY',m.mat('SUBTRACT',.72,z.outputs[2]),2.2),m.mat('MULTIPLY',m.mat('SUBTRACT',m.nz(13,9),.5),1.7)),(.30,(0,0,0)),(1.1,(.45,.45,.45))),c,(.78,.88,.95))
    m.set(Base_Color=c,Roughness=.92,Sheen_Weight=.10,Sheen_Roughness=.4,Specular_IOR_Level=.25);p=m.bump(m.nz(28,6),.006,.5);m.bump(w,.0016,.9,p);return m.m
def deri(n,c1,c2,g=.25,r=.42):
    m=M(n);k=m.mix(m.rmp(m.nz(14,8),(.35,(0,0,0)),(.7,(1,1,1))),c1,c2);c,f=kirag(m,k,g,22);m.set(Base_Color=c,Roughness=m.rmp(m.nz(40,6),(.3,(r-.1,)*3),(.7,(r+.2,)*3)));v=m.a('ShaderNodeTexVoronoi',Scale=190);m.l.new(m.tc,v.inputs['Vector']);p=m.bump(v.outputs[0],.0008,.6);m.bump(m.nz(30,8),.003,.5,p);return m.m
def metal(n,c,r=.28):
    m=M(n);m.set(Base_Color=(*c,1),Metallic=1.,Roughness=m.rmp(m.nz(50,8),(.3,(r-.12,)*3),(.75,(r+.22,)*3)));m.bump(m.nz(120,4),.0006,.5);return m.m
def buz(n,c=(.78,.92,1.),r=.06,bu=.004):
    m=M(n);m.set(Base_Color=(*c,1),Roughness=m.rmp(m.nz(16,8),(.45,(r,)*3),(.72,(r+.28,)*3)),IOR=1.31,Transmission_Weight=1.);p=m.bump(m.nz(22,5),bu,.6);v=m.a('ShaderNodeTexVoronoi',feature='DISTANCE_TO_EDGE',Scale=15);m.l.new(m.tc,v.inputs['Vector']);m.bump(m.rmp(v.outputs[0],(0,(0,0,0)),(.02,(1,1,1))),.0015,.5,p)
    t=m.a('ShaderNodeBsdfTransparent',Color=(.86,.95,1,1));x=m.a('ShaderNodeMixShader');lp=m.a('ShaderNodeLightPath');m.l.new(lp.outputs['Is Shadow Ray'],x.inputs[0]);m.l.new(m.b.outputs[0],x.inputs[1]);m.l.new(t.outputs[0],x.inputs[2]);m.l.new(x.outputs[0],m.o.inputs[0]);return m.m
LACI=yun('palto',(.022,.034,.066),(.05,.072,.118),.6,1);PANT=yun('pantolon',(.02,.021,.026),(.045,.047,.055),.25);KIR=yun('kirmizi',(.20,.006,.008),(.30,.010,.014),.25)
DERI=deri('deri',(.10,.045,.02),(.21,.10,.045));CIZ=deri('cizme',(.018,.012,.009),(.06,.035,.022),.4,.36);PIR=metal('pirinc',(.66,.43,.15));CEL=metal('celik',(.36,.40,.45),.2);BUZ=buz('buz');AHS=deri('ahsap',(.12,.06,.028),(.2,.11,.05),.3,.5)
def duzm(n,c,r=.6,**k):
    m=M(n);m.set(Base_Color=(*c,1),Roughness=r,**k);return m.m
KAG=M('kagit');KAG.set(Base_Color=KAG.mix(KAG.nz(30,8),(.62,.50,.32),(.86,.78,.60)),Roughness=.85,Emission_Color=(.95,.86,.68,1),Emission_Strength=.22);KAG=KAG.m
MUH=duzm('muhur',(.45,.015,.02),.28,Coat_Weight=.6,Emission_Color=(.5,.01,.02,1),Emission_Strength=.25);MUR=duzm('murekkep',(.05,.04,.05));IS=duzm('isik',(.02,.10,.22),.4,Emission_Color=(.05,.28,.75,1),Emission_Strength=.42)
BUZ2=buz('buz2',(.70,.88,1.),.05,.001);BIC=duzm('bicak',(.50,.78,.93),.15,Transmission_Weight=.5,IOR=1.31,Coat_Weight=.6)
KEM=duzm('kurk_dip',(.42,.40,.37),1.)
def kil(n,a,b,uc=(.9,.95,1.),u=.75):
    m=M(n);h=m.a('ShaderNodeHairInfo');k=m.mix(h.outputs['Random'],a,b);k=m.mix(m.rmp(h.outputs['Intercept'],(u-.25,(0,0,0)),(1,(.85,.85,.85))),k,uc);m.set(Base_Color=k,Roughness=.45,Sheen_Weight=.2);return m.m
SAC=kil('sac',(.16,.16,.16),(.48,.48,.48),u=.82);KURK=kil('kurk',(.50,.46,.40),(.78,.74,.67),u=.8);KAS=kil('kas',(.09,.08,.075),(.26,.25,.24),u=.9)
# ---------- geometri ----------
def yap(n,v,f,m,ss=0,sol=0):
    me=bpy.data.meshes.new(n);me.from_pydata(np.asarray(v).tolist(),[],[list(map(int,q)) for q in f]);o=bpy.data.objects.new(n,me);sc.collection.objects.link(o)
    if m:me.materials.append(m)
    me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    if sol:q=o.modifiers.new('s','SOLIDIFY');q.thickness=sol;q.offset=1
    if ss:q=o.modifiers.new('ss','SUBSURF');q.levels=ss;q.render_levels=ss
    return o
def alt(fs,kosul):
    ix=sorted({a-1 for f in fs for a,_ in f});F=[[a-1 for a,_ in f] for f in fs];F=[f for f in F if kosul(V[f].mean(0),kw[f].mean())];ix=sorted({a for f in F for a in f});m={a:i for i,a in enumerate(ix)};return V[ix].copy(),[[m[a] for a in f] for f in F],np.array(ix)
def bol(v,f,n):  # alt bölme uygulanmış köşe + yüz + normal
    o=yap('gec',v,f,None,n);me=o.evaluated_get(dg()).to_mesh();P=np.empty(len(me.vertices)*3);N=P.copy();me.vertices.foreach_get('co',P);me.vertices.foreach_get('normal',N);F=[list(p.vertices) for p in me.polygons];r=P.reshape(-1,3).copy(),F,N.reshape(-1,3).copy();bpy.data.objects.remove(o);return r
def gur(p,s,k=0):return np.array([noise.noise(Vector((q[0]*s[0]+k,q[1]*s[1],q[2]*s[2]))) for q in p])
def kiv(p,s,k=0):return 1-np.abs(gur(p,s,k))*2.2
tg=G['helper-tights']
# palto üstü
acik=lambda z:np.interp(z,[1.27,1.40,1.55,1.70,1.80],[.018,.055,.088,.105,.10])
v,f,_=alt(tg,lambda c,k:c[2]>1.17 and (k>.5 or c[2]<1.80) and not(k>.5 and np.linalg.norm(c-J['l-hand' if c[0]>0 else 'r-hand'])<.035) or k>.5 and c[2]>1.2 and 0)
P,F,N=bol(v,f,2);kolmu=(np.abs(P[:,0])>.245)|((np.abs(P[:,0])>.19)&(P[:,1]<-.13)&(P[:,2]<1.45));kf=np.clip((np.abs(P[:,0])-.19)/.06,0,1)
P+=N*(.030-.004*kf)[:,None];P+=N*((kiv(P,(7,7,16))-.5)*(.004+.010*kf)*np.clip((1.72-P[:,2])/.15,.15,1)+gur(P,(3.2,3.2,3.2),9)*.012)[:,None]
P2=P;C=P[[q[0] for q in F]];ff=[q for q in F if not (P[q,1].mean()<-.02 and abs(P[q,0].mean())<acik(P[q,2].mean()) and P[q,2].mean()>1.27)]
yap('palto_ust',P,ff,LACI,1,.012);BV=BVHTree.FromPolygons(P.tolist(),F)
def on(x,z,y0=-1.):
    h=BV.ray_cast(Vector((x,y0,z)),Vector((0,1,0)));return np.array(h[0]) if h[0] else np.array([x,-.12,z])
gv=P[(~kolmu)]
# etek
def kes(pts,o,n,t=.012):
    n=np.array(n,float);n/=np.linalg.norm(n);q=pts[np.abs((pts-o)@n)<t];u=np.cross(n,[0,1,0]) if abs(n[1])<.9 else np.array([1,0,0]);u/=np.linalg.norm(u);w=np.cross(n,u);a=np.c_[(q-o)@u,(q-o)@w];h=a[ConvexHull(a).vertices];L=np.r_[h,h[:1]];d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(L,axis=0),axis=1))];s=np.linspace(0,d[-1],161)[:-1];h=np.c_[np.interp(s,d,L[:,0]),np.interp(s,d,L[:,1])]
    for _ in range(3):h=(np.roll(h,1,0)+h*2+np.roll(h,-1,0))/4
    m=h.mean(0);out=(h-m)/np.linalg.norm(h-m,axis=1)[:,None];return o+h[:,:1]*u+h[:,1:]*w,out[:,:1]*u+out[:,1:]*w,n
bel,bo,_=kes(gv,np.array([0,0,1.235]),(0,0,1));BEL=1;cy=bel[:,1].mean();rx=np.abs(bel[:,0]).max();ry=np.ptp(bel[:,1])/2
nt,nz=260,90;E=[];Q=[]
for i in range(nz):
    u=i/(nz-1);z=1.26-.80*u;g=.02+.10*u+.18*u**2
    for j in range(nt):
        t=g+(2*np.pi-2*g)*j/(nt-1);kat=(.55*math.sin(9*t+1.1)+.35*math.sin(15*t+.4*math.sin(3*u))+.25*math.sin(5*t+2))*(.004+.030*u**1.2);a=rx+.012+.04*min(1,u*4)+.115*u+kat;b=ry+.012+.045*min(1,u*4)+.13*u+kat;E.append([a*math.sin(t)*1.,cy-b*math.cos(t)+.02*u,z+.006*math.sin(11*t)*u])
for i in range(nz-1):
    for j in range(nt-1):a=i*nt+j;Q.append([a,a+1,a+nt+1,a+nt])
E=np.array(E);E[:,2]+=gur(E,(4,4,4))*.01;E+=np.c_[gur(E,(6,6,2.5),3),gur(E,(6,6,2.5),5),0*E[:,0]]*.014
yap('etek',E,Q,LACI,1,.012);EV=BVHTree.FromPolygons(E.tolist(),Q)
# şerit (kemer/askı)
def serit(n,p,o,ax,w,t,m,ac=.004):
    L=len(p);v=[];f=[]
    for a,b in ((-w/2,ac),(w/2,ac),(w/2,ac+t),(-w/2,ac+t)):v+=list(p+ax*a+o*b)
    for k in range(4):
        for i in range(L):j=(i+1)%L;f.append([k*L+i,k*L+j,((k+1)%4)*L+j,((k+1)%4)*L+i])
    q=yap(n,v,f,m);b=q.modifiers.new('b','BEVEL');b.width=.0015;b.segments=2;b.limit_method='ANGLE';return q
def boru(n,p,r,m,kap=False,c=8):
    cu=bpy.data.curves.new(n,'CURVE');cu.dimensions='3D';cu.bevel_depth=1;cu.bevel_resolution=c;cu.use_fill_caps=True;s=cu.splines.new('POLY');s.points.add(len(p)-1);r=np.broadcast_to(r,len(p))
    for q,a,b in zip(s.points,p,r):q.co=(*a,1);q.radius=float(b)
    s.use_cyclic_u=kap;s.use_smooth=True;cu.materials.append(m);o=bpy.data.objects.new(n,cu);sc.collection.objects.link(o);return o
bel,bo,_=kes(np.r_[gv,E],np.array([0,0,1.235]),(0,0,1),.02);serit('kemer',bel,bo,np.array([0,0,1.]),.052,.007,DERI,.016)
def kutu(n,c,b,m,bv=.004,seg=3,rot=None):
    x,y,z=np.array(b)/2;v=np.array([[a*x,d*y,e*z] for a in(-1,1) for d in(-1,1) for e in(-1,1)]);f=[[0,1,3,2],[4,6,7,5],[0,4,5,1],[2,3,7,6],[0,2,6,4],[1,5,7,3]];o=yap(n,v,f,m);o.location=c
    if rot:o.rotation_euler=rot
    q=o.modifiers.new('b','BEVEL');q.width=bv;q.segments=seg;return o
yb=bel[np.argmin(bel[:,1]),1]-.028
boru('toka',[(-.034,yb,1.268),(.034,yb,1.268),(.034,yb,1.202),(-.034,yb,1.202)],.005,PIR,True);boru('toka2',[(0,yb-.003,1.268),(0,yb-.003,1.202)],.004,PIR)
# askı: sol omuzdan sağ kalçaya
n=np.array([-.78,0,.62]);ap,ao,an=kes(np.r_[P2[(np.abs(P2[:,0])<.26)&~((np.abs(P2[:,0])>.19)&(P2[:,2]<1.55))],E[E[:,2]>1.05]],np.array([.0,0,1.43]),n,.02);serit('aski',ap,ao,an,.044,.006,DERI,.020)
# çanta
bc=np.array([-.335,.085,1.0]);kutu('canta',bc,(.095,.30,.235),DERI,.028,6);kp=[];
for i in range(9):
    a=i/8;kp.append((-.052-.012*math.sin(a*3.14)-.004,.118-.17*a if a<.9 else -.035-.01))
v=[];f=[]
for i,(x,z) in enumerate([(.04,.122),(0,.128),(-.03,.126),(-.05,.115),(-.058,.09),(-.062,.04),(-.063,-.01),(-.062,-.045)]):
    w=.158 if i<6 else .150
    for y in np.linspace(-w,w,12):v.append(bc+[x,y,z-(.018*(1-(y/w)**2) if i==7 else 0)])
for i in range(7):
    for j in range(11):a=i*12+j;f.append([a,a+1,a+13,a+12])
yap('kapak',v,f,DERI,2,.005)
for y in(-.075,.075):kutu('kay',bc+[-.07,y,-.005],(.006,.026,.13),CIZ,.002);boru('kt',[bc+[-.075,y-.018,-.03],bc+[-.075,y+.018,-.03],bc+[-.075,y+.018,-.065],bc+[-.075,y-.018,-.065]],.0028,PIR,True)
for i in range(3):kutu('mek',bc+[-.0+.018*i,-.02+.03*i,.135+.006*i],(.004,.17,.10),KAG,.0008,1,(.12*(i-1),.05*i,0))
# düğmeler
for z in(1.325,1.42,1.52):
    for s in(-1,1):
        x=s*(acik(z)+.062);p=on(x,z);bpy.ops.mesh.primitive_uv_sphere_add(radius=.0125,location=p+[0,-.016,0],segments=24,ring_count=12);o=bpy.context.object;o.scale=(1,.45,1);o.data.materials.append(PIR);o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons))
for z in(1.13,1.03,.93):
    for s in(-1,1):
        h=EV.ray_cast(Vector((s*(.075+.1*(1.2-z)),-1,z)),Vector((0,1,0)))
        if h[0]:
            bpy.ops.mesh.primitive_uv_sphere_add(radius=.0125,location=np.array(h[0])+[0,-.016,0],segments=24,ring_count=12);o=bpy.context.object;o.scale=(1,.45,1);o.data.materials.append(PIR)
# kürk yaka
yol=[]
for z in np.linspace(1.275,1.70,16):yol.append(on(acik(z)+.012,z)+[0,-.014,0])
bs=yol[-1];sag=[np.array(p) for p in yol];ark=[]
for a in np.linspace(0,1,18)[1:]:
    t=a*np.pi/2;ark.append(np.array([ .118*math.cos(t)+.0, bs[1]+(.092-bs[1])*math.sin(t), 1.70+.105*math.sin(t)**.8]))
yr=sag+ark;yl=[p*[-1,1,1] for p in yr[:-1]];yol=np.array(yr+yl[::-1]);
for _ in range(4):yol[1:-1]=(yol[:-2]+2*yol[1:-1]+yol[2:])/4
h=np.interp(yol[:,2],[1.27,1.5,1.70,1.80],[.014,.022,.034,.040]);kur_=boru('yaka',yol,h,KEM)
def killer(n,p,d,L,m,r=.00035,k=6,egri=.4,yer=(0,0,-1),kume=0,uc=.15):
    N=len(p);d=d/np.linalg.norm(d,axis=1)[:,None];L=np.broadcast_to(L,N)[:,None];g=np.array(yer,float);X=np.empty((N,k,3));ru=R.normal(0,1,(N,3))
    for i in range(k):t=i/(k-1);X[:,i]=p+d*L*t*(1-.35*egri*t)+g*L*egri*t*t+ru*L*.10*t*t
    if kume:
        c=R.choice(N,max(1,N//kume));from scipy.spatial import cKDTree as K;_,q=K(p[c]).query(p);T=X[c][q]
        for i in range(k):t=i/(k-1);X[:,i]=X[:,i]*(1-.75*t)+(T[:,i])*(.75*t)
    hc=bpy.data.hair_curves.new(n);hc.add_curves([k]*N);hc.position_data.foreach_set('vector',X.reshape(-1).astype(np.float32));at=hc.attributes.get('radius') or hc.attributes.new('radius','FLOAT','POINT');at.data.foreach_set('value',np.tile(r*np.linspace(1,uc,k),N).astype(np.float32));hc.materials.append(m);o=bpy.data.objects.new(n,hc);sc.collection.objects.link(o);return o
def tup(yol,h,N):
    s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(yol,axis=0),axis=1))];u=R.random(N)*s[-1];p=np.c_[[np.interp(u,s,yol[:,i]) for i in range(3)]].T;t=np.c_[[np.interp(u+.004,s,yol[:,i]) for i in range(3)]].T-np.c_[[np.interp(u-.004,s,yol[:,i]) for i in range(3)]].T;t/=np.linalg.norm(t,axis=1)[:,None]+1e-9;q=R.normal(size=(N,3));q-=(q*t).sum(1)[:,None]*t;q/=np.linalg.norm(q,axis=1)[:,None];return p+q*np.interp(u,s,h)[:,None],q
p,q=tup(yol,h,60000);killer('kurk',p,q+R.normal(0,.25,q.shape),R.uniform(.018,.034,len(p)),KURK,.00042,6,.35,(0,0,-1),14)
# manşet kürkü ve çizme kürkü
def halka(c,ax,r,rr,N,ad):
    ax=ax/np.linalg.norm(ax);u=np.cross(ax,[0,.3,1]);u/=np.linalg.norm(u);w=np.cross(ax,u);t=np.linspace(0,2*np.pi,40);y=c+np.outer(np.cos(t),u)*r+np.outer(np.sin(t),w)*r;boru(ad,y,rr,KEM);p,q=tup(y,np.full(40,rr),N);killer(ad+'k',p,q+R.normal(0,.25,q.shape),R.uniform(.012,.024,N),KURK,.0004,6,.3,(0,0,-1),12)
for s in'lr':h_=J[s+'-hand'];a=J[s+'-elbow']-h_;a/=np.linalg.norm(a);halka(h_+a*.045,a,.047,.018,14000,'man'+s)
# pantolon
v,f,_=alt(tg,lambda c,k:k<.3 and .16<c[2]<1.24);P,F,N=bol(v,f,2);P+=N*(.012+(kiv(P,(5,5,17),4)-.5)*.012)[:,None];yap('pantolon',P,F,PANT,1)
# çizme
v,f,_=alt(tg,lambda c,k:k<.3 and c[2]<.44);P,F,N=bol(v,f,2);u=np.clip((P[:,2]-.12)/.3,0,1);P+=N*(.013+.016*u+(kiv(P,(6,6,20),7)-.5)*.007*np.clip((P[:,2]-.09)/.05,0,1)*(1-u*.5))[:,None];P[:,2]=np.maximum(P[:,2],-.004);yap('cizme',P,F,CIZ,1);cz=P
BLH=.105
for s,sg in(('l',1),('r',-1)):
    cc=cz[cz[:,0]*sg>0];k=cc[np.abs(cc[:,2]-.41)<.02];c=k.mean(0);halka(np.array([c[0],c[1],.425]),np.array([0,0,1.]),np.ptp(k[:,0])/2+.004,.020,16000,'ciz'+s)
    for z in(.10,.155,.21,.265,.32):
        p,o,a=kes(cc,np.array([sg*.2,0,z]),(0,.42 if z<.13 else .15,1),.01);serit('bag',p,o,a,.017,.004,DERI,.001);i=np.argmax(o[:,0]*sg);boru('bt',[p[i]+[sg*.009,-.012,.011],p[i]+[sg*.009,.012,.011],p[i]+[sg*.009,.012,-.011],p[i]+[sg*.009,-.012,-.011]],.0022,PIR,True)
    an,ft=J[s+'-ankle'],J[s+'-foot-2'];d=(ft-an)*[1,1,0];d/=np.linalg.norm(d);yan=np.array([-d[1],d[0],0]);sole=cc[cc[:,2]<.03];t=(sole-an)@d;w=(sole-an)@yan;a0,a1=t.min(),t.max();wm=w.mean()
    # ahşap taban
    v=[];f=[];K=30
    for zz in(-.006,-.024):
        for i in range(K):
            tt=a0+(a1-a0)*i/(K-1);m_=np.abs(t-tt)<.02;hw=max(.016,np.ptp(w[m_])/2 if m_.sum()>3 else .02)
            v+=[an*[1,1,0]+d*tt+yan*(w[m_].mean()-hw if m_.any() else wm-hw)+[0,0,zz],an*[1,1,0]+d*tt+yan*(w[m_].mean()+hw if m_.any() else wm+hw)+[0,0,zz]]
    B=2*K
    for i in range(K-1):a=2*i;f+=[[a,a+1,a+3,a+2],[a+B,a+B+2,a+B+3,a+B+1],[a,a+2,a+B+2,a+B],[a+1,a+B+1,a+B+3,a+3]]
    f+=[[0,B,B+1,1],[2*K-2,2*K-1,B+2*K-1,B+2*K-2]];yap('taban',v,f,AHS)
    # bıçak: kıvrık burunlu eski paten
    ust=[(a0+.02,-.055),(a0+.05,-.058),(0,-.062),(.1,-.062),(a1-.03,-.058),(a1+.03,-.048)];kiv_=[];
    for i in range(26):
        q=i/25*4.6-1.45;r=.052*(1-.62*i/25);kiv_.append((a1+.045+r*math.cos(q),-.105+.052+r*math.sin(q)))
    dis=[(a0-.005,-.07),(a0,-.092),(a0+.03,-.105)]+[(x,-.105) for x in np.linspace(a0+.06,a1+.03,14)]
    merkez=np.array(dis+kiv_);nrm=np.gradient(merkez,axis=0);nrm=np.c_[-nrm[:,1],nrm[:,0]];nrm/=np.linalg.norm(nrm,axis=1)[:,None]+1e-9;en=np.r_[np.full(len(dis),.030),np.linspace(.028,.007,len(kiv_))];ic=merkez+nrm*en[:,None];H=len(merkez);v=[];f=[]
    for yy in(-.0032,.0032):
        for q in(merkez,ic):v+=[an*[1,1,0]+d*x+yan*(wm+yy)+[0,0,z] for x,z in q]
    for i in range(H-1):f+=[[i,i+1,H+i+1,H+i],[2*H+i,3*H+i,3*H+i+1,2*H+i+1],[i,2*H+i,2*H+i+1,i+1],[H+i,H+i+1,3*H+i+1,3*H+i]]
    f+=[[0,H,3*H,2*H],[H-1,3*H-1,4*H-1,2*H-1]];o=yap('bicak',v,f,BIC);o.data.polygons.foreach_set('use_smooth',[False]*len(o.data.polygons))
    ro=math.atan2(d[1],d[0])
    for tt in(a0+.055,(a0+a1)/2+.02,a1-.035):kutu('ayak',an*[1,1,0]+d*tt+yan*wm+[0,0,-.048],(.016,.014,.055),CEL,.003,2,(0,0,ro));kutu('plaka',an*[1,1,0]+d*tt+yan*wm+[0,0,-.026],(.05,.04,.005),CEL,.0015,2,(0,0,ro))
# kol bandı (sağ kol)
c0=J['r-shoulder']*.55+J['r-elbow']*.45;ax=J['r-shoulder']-J['r-elbow'];ax/=np.linalg.norm(ax);kl=P2[P2[:,0]<-.17];p,o,a=kes(kl,c0,ax,.012);serit('band',p,o,a,.075,.004,KIR,.012);i=np.argmin(o@np.array([1,.25,0]));b=bpy.ops.mesh.primitive_cylinder_add(radius=.024,depth=.006,location=p[i]+o[i]*.019,vertices=48);x=bpy.context.object;x.rotation_euler=Vector(o[i]).to_track_quat('Z','Y').to_euler();x.data.materials.append(PIR)
boru('zarf',[p[i]+o[i]*.0235+q for q in (np.array([0,-.013,.009]),np.array([0,.013,.009]),np.array([0,.013,-.009]),np.array([0,-.013,-.009]),np.array([0,-.013,.009]),np.array([0,0,-.001]),np.array([0,.013,.009]))],.0014,CEL)
# buz göğüs
v,f,_=alt(tg,lambda c,k:k<.2 and 1.2<c[2]<1.79 and c[1]<.0 and abs(c[0])<acik(c[2])+.055);P,F,N=bol(v,f,2);hu=P.copy()
cel=np.array([noise.cell(Vector((q[0]*17+.3*q[2],q[2]*15,2.))) for q in P]);P+=N*(.012+.020*cel+.008*gur(P,(20,20,20)))[:,None];L=len(P);A=P.copy();A[:,1]=np.maximum(P[:,1]+.095,-.02)
e={}
for q in F:
    for a,b in zip(q,q[1:]+q[:1]):e[(a,b)]=1
ke=[(a,b) for a,b in e if (b,a) not in e];o=yap('buzgogus',np.r_[P,A],F+[[a+L for a in q[::-1]] for q in F]+[[b,a,a+L,b+L] for a,b in ke],BUZ)
q=o.modifiers.new('r','REMESH');q.mode='VOXEL';q.voxel_size=.0045;q.use_smooth_shade=False;q=o.modifiers.new('d','DECIMATE');q.ratio=.035;
yap('arka',A+[0,.012,0],F,IS)
hb=BVHTree.FromPolygons(hu.tolist(),F)
def zarf(x,z,de,a,s=1.,eg=0,m=1):
    h=hb.ray_cast(Vector((x,-1,z)),Vector((0,1,0)));y=(h[0][1] if h[0] else -.13)+de;w,hh=.105*s,.068*s;o=kutu('zarf',(x,y,z),(w,.0035,hh),KAG,.0008,1,(eg,a,0));al=[]
    def ek(q,mt=0):q.parent=o;q.matrix_parent_inverse.identity()
    ek(boru('kt',[(-w/2,-.0025,hh/2),(0,-.0032,-.002*s),(w/2,-.0025,hh/2)],.0008,MUR))
    if m:
        bpy.ops.mesh.primitive_cylinder_add(radius=.0125*s,depth=.005,location=(0,-.0045,0),rotation=(np.pi/2,0,0),vertices=40);k=bpy.context.object;k.data.materials.append(MUH);b=k.modifiers.new('b','BEVEL');b.width=.002;b.segments=3;k.parent=o
for a in((.0,1.60,.020,.12,1.05,.1),(-.055,1.685,.034,-.5,.9,.2),(.06,1.70,.03,.55,.85,.1),(.05,1.515,.03,-.35,.9,0),(-.048,1.50,.022,.42,.85,0),(.0,1.425,.02,-.15,.8,0),(.012,1.345,.025,.6,.6,0)):zarf(*a)
# omuz kristalleri
def kristal(c,d,L,r,s):
    d=np.array(d,float);d/=np.linalg.norm(d);u=np.cross(d,[.3,1,.1]);u/=np.linalg.norm(u);w=np.cross(d,u);n_=6;v=[];rr=np.random.default_rng(s)
    for h,k in((-.15,.8),(.62,1.),(1.,.0)):
        for i in range(n_):t=i/n_*2*np.pi+.3;j=rr.uniform(.8,1.15);v.append(c+d*L*(h+(.06*rr.normal() if h==.62 else 0))+(u*math.cos(t)+w*math.sin(t))*r*k*j)
    f=[[i,(i+1)%n_,n_+(i+1)%n_,n_+i] for i in range(n_)]+[[n_+i,n_+(i+1)%n_,2*n_+(i+1)%n_,2*n_+i] for i in range(n_)]+[list(range(n_))[::-1]];o=yap('kr',v,f,BUZ2);o.data.polygons.foreach_set('use_smooth',[False]*len(o.data.polygons))
BUZ2=buz('buz2',(.70,.88,1.),.05,.001);om=J['l-shoulder']
KR=[(0,0,.17,.021,.35,.05),(-.35,.25,.12,.017,-.05,.3),(.45,-.2,.125,.016,.75,-.25),(.3,.5,.10,.015,.5,.55),(-.2,-.5,.085,.014,.0,-.55),(.85,.2,.085,.013,1.1,.1),(.7,-.65,.06,.011,.9,-.7),(-.75,-.1,.06,.011,-.35,-.1),(.05,.95,.06,.011,.2,.9),(1.25,-.2,.06,.011,1.5,-.3),(1.2,.45,.05,.010,1.4,.5),(-.5,.8,.045,.009,-.2,.9),(.4,-.95,.04,.008,.5,-1.1),(1.6,.1,.04,.008,1.9,.1)]
for i,(a,b,L_,r_,dx_,dy_) in enumerate(KR):
    h=BV.ray_cast(Vector((.20+.05*a,.01+.055*b,2.2)),Vector((0,0,-1)));kristal(np.array(h[0])+[0,0,.006],[dx_*.75+.1,dy_*.75,1.],L_,r_,i)
# ---------- baş, eller ----------
bf=G['body'];v,f,ix=alt(bf,lambda c,k:(c[2]>1.755 and abs(c[0])<.15 and k<.2) or (k>.5 and np.linalg.norm(c-J['l-hand' if c[0]>0 else 'r-hand'])<.3 and c[1]<J['l-hand'][1]+.06 and abs(c[0])>.2))
o=yap('ten',v,f,None,3);me=o.data
def at(n,x):a=me.attributes.new(n,'FLOAT','POINT');a.data.foreach_set('value',np.asarray(x,np.float32))
el=v[:,2]<1.6;hd=np.array([J['l-hand'] if q[0]>0 else J['r-hand'] for q in v]);at('buzel',np.where(el,np.clip((np.linalg.norm(v-hd,axis=1)-.05)/.13,0,1),0));gs=lambda c,s:np.exp(-(((v-c)/s)**2).sum(1))
at('kizil',np.clip(gs([0,-.20,1.905],[.018,.03,.016])+.55*gs([.045,-.15,1.905],[.025,.05,.02])+.55*gs([-.045,-.15,1.905],[.025,.05,.02])+.6*(np.abs(v[:,0])>.078)*(v[:,2]>1.85),0,1));at('dudak',np.clip(1.3*gs([0,-.18,1.864],[.024,.05,.0075]),0,1));at('cat',np.clip(1.25*gs([-.06,-.11,1.955],[.035,.07,.05]),0,1));at('goz',np.clip(gs([.034,-.155,1.932],[.022,.05,.013])+gs([-.034,-.155,1.932],[.022,.05,.013]),0,1))
m=M('ten');k=m.mix(m.nz(26,8),(.50,.30,.235),(.66,.45,.37));k=m.mix(m.rmp(m.nz(140,3),(.55,(0,0,0)),(.75,(.35,)*3)),k,(.40,.20,.15));k=m.mix(m.mat('MULTIPLY',m.attr('kizil'),.6),k,(.60,.17,.13));k=m.mix(m.mat('MULTIPLY',m.attr('dudak'),.65),k,(.36,.20,.24));k=m.mix(m.mat('MULTIPLY',m.attr('goz'),.45),k,(.26,.15,.17))
vo=m.a('ShaderNodeTexVoronoi',feature='DISTANCE_TO_EDGE',Scale=34);wm_=m.a('ShaderNodeVectorMath',operation='ADD');nn=m.a('ShaderNodeTexNoise',Scale=30);m.l.new(m.tc,nn.inputs['Vector']);sc_=m.a('ShaderNodeVectorMath',operation='SCALE');m.l.new(nn.outputs[1],sc_.inputs[0]);sc_.inputs['Scale'].default_value=.018;m.l.new(m.tc,wm_.inputs[0]);m.l.new(sc_.outputs[0],wm_.inputs[1]);m.l.new(wm_.outputs[0],vo.inputs['Vector']);cz_=m.rmp(vo.outputs[0],(0,(1,1,1)),(.045,(0,0,0)))
cf=m.mat('MULTIPLY',m.rmp(m.attr('cat'),(.35,(0,0,0)),(.7,(1,1,1))),m.mat('ADD',m.mat('MULTIPLY',cz_,.85),.22));k=m.mix(cf,k,(.42,.74,.95));bz=m.rmp(m.mat('ADD',m.attr('buzel'),m.mat('MULTIPLY',m.mat('SUBTRACT',m.nz(22,6),.5),.7)),(.0,(0,0,0)),(.18,(1,1,1)));k=m.mix(bz,k,m.mix(m.nz(40,6),(.16,.42,.66),(.62,.85,.97)));c,_=kirag(m,k,.18,60)
m.set(Base_Color=c,Roughness=m.rmp(m.nz(90,4),(.3,(.36,)*3),(.7,(.55,)*3)),Subsurface_Weight=.22,Subsurface_Radius=(.012,.005,.003),Subsurface_Scale=1.,Coat_Weight=m.mat('MULTIPLY',bz,.7),Coat_Roughness=.08);v1=m.a('ShaderNodeTexVoronoi',Scale=700);m.l.new(m.tc,v1.inputs['Vector']);p=m.bump(v1.outputs[0],.0005,.55);p=m.bump(m.nz(75,8),.0014,.5,p);m.bump(m.mat('MULTIPLY',cz_,m.attr('cat')),.0015,.6,p);me.materials.append(m.m)
# gözler
for s in(-1,1):
    a='helper-l-eye' if s>0 else 'helper-r-eye';q=V[[i-1 for fc in G[a] for i,_ in fc]];c=(q.min(0)+q.max(0))/2;r=np.ptp(q,axis=0).max()/2
    m=M('goz');d=m.a('ShaderNodeVectorMath',operation='DOT_PRODUCT');nr=m.a('ShaderNodeVectorMath',operation='NORMALIZE');m.l.new(m.tc,nr.inputs[0]);m.l.new(nr.outputs[0],d.inputs[0]);d.inputs[1].default_value=(0,-1,0);k=m.rmp(d.outputs['Value'],(.0,(.62,.55,.53)),(.86,(.78,.77,.76)),(.888,(.04,.10,.16)),(.90,(.22,.52,.72)),(.955,(.60,.86,.98)),(.976,(.10,.25,.36)),(.98,(.003,.003,.004)));m.set(Base_Color=k,Roughness=.12,Coat_Weight=1.,Coat_Roughness=.0,Emission_Color=(.35,.75,1,1),Emission_Strength=.06)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r*.99,location=c,segments=64,ring_count=32);o2=bpy.context.object;o2.data.materials.append(m.m);o2.data.polygons.foreach_set('use_smooth',[True]*len(o2.data.polygons))
# saç / sakal / kaş
Pv,Fv,Nv=bol(*[x for x in alt(bf,lambda c,k:c[2]>1.78 and k<.2)[:2]],2);T=np.array([[q[0],q[1],q[2]] for q in Fv]+[[q[0],q[2],q[3]] for q in Fv if len(q)>3]);ar=np.linalg.norm(np.cross(Pv[T[:,1]]-Pv[T[:,0]],Pv[T[:,2]]-Pv[T[:,0]]),axis=1)
def ser(fn,N):
    w=ar*np.clip(fn(Pv[T].mean(1),Nv[T[:,0]]),0,1);i=R.choice(len(T),N,p=w/w.sum());a=R.random((N,2));a=np.where(a.sum(1)[:,None]>1,1-a,a);t=T[i];return Pv[t[:,0]]+(Pv[t[:,1]]-Pv[t[:,0]])*a[:,:1]+(Pv[t[:,2]]-Pv[t[:,0]])*a[:,1:],Nv[t[:,0]]
kulak=lambda c:(np.abs(c[:,0])>.074)&(c[:,1]>-.085)&(c[:,1]<-.0)&(c[:,2]>1.875)&(c[:,2]<1.968)
def sm(x,a,b):return np.clip((x-a)/(b-a),0,1)
def sacm(c,n):
    sinir=np.interp(c[:,1],[-.19,-.13,-.09,-.07,-.04,.0,.05],[2.004,1.996,1.976,1.925,1.925,1.858,1.832]);return sm(c[:,2],sinir-.003,sinir+.006)*~kulak(c)
p,n_=ser(sacm,42000);d=n_*.55+np.array([0,.95,.10])+np.c_[p[:,0]*3,0*p[:,0],0*p[:,0]];d+=R.normal(0,.12,d.shape);killer('sac',p-n_*.001,d,np.interp(p[:,2],[1.84,1.93,2.0,2.07],[.012,.022,.045,.055])*R.uniform(.6,1.25,len(p)),SAC,.0003,9,.45,(0,.35,-.9),60)
def sakm(c,n):
    ust=np.interp(np.abs(c[:,0]),[0,.02,.035,.05,.065,.08],[1.892,1.891,1.882,1.878,1.892,1.935]);alt_=1.80;b=sm(ust-c[:,2],-.001,.006)*sm(c[:,2],alt_,alt_+.012)*sm(-c[:,1],.055,.075);d=(np.abs(c[:,0])/.027)**2+((c[:,2]-1.864)/.0085)**2;b=b*(d>1)*~((np.abs(c[:,0])<.018)&(c[:,2]>1.885));return b*~kulak(c)
p,n_=ser(sakm,30000);d=n_*.7+np.array([0,-.25,-.9])+R.normal(0,.16,n_.shape);killer('sakal',p-n_*.0005,d,np.interp(p[:,2],[1.80,1.845,1.875,1.90,1.93],[.024,.034,.017,.010,.006])*R.uniform(.7,1.2,len(p)),SAC,.0003,7,.35,(0,.1,-1),16)
def kasm(c,n):x=np.abs(c[:,0]);y=np.interp(x,[.012,.03,.045,.058],[1.951,1.957,1.958,1.950]);return (np.abs(c[:,2]-y)<np.interp(x,[.012,.03,.058],[.0055,.005,.0025]))*(x>.011)*(x<.058)*(c[:,1]<-.1)
p,n_=ser(kasm,2600);killer('kas',p,n_*.35+np.c_[np.sign(p[:,0])*.9,0*p[:,0],.25+0*p[:,0]]+R.normal(0,.15,n_.shape),R.uniform(.007,.013,len(p)),KAS,.00028,5,.2)
for s in'lr':
  for k in(1,2):
    q=V[sorted({i-1 for fc in G[f'helper-{s}-eyelashes-{k}'] for i,_ in fc})];q=q[R.integers(0,len(q),160)]+R.normal(0,.0008,(160,3));c=J[s+'-eye'];killer('kir',q*.7+(.3)*c*[1,1,1]+[0,-.004,0],(q-c)*[.6,1,.5]+R.normal(0,.001,(160,3)),.007,KAS,.0002,4,-.2) if 0 else None
bpy.ops.wm.save_as_mainfile(filepath=os.getcwd()+'/zem.blend')
