import bpy,numpy as np,sys,math,os
from scipy.interpolate import CubicSpline
from scipy.spatial import cKDTree
R=np.random.default_rng(5);sm=lambda x,a,b:np.clip((x-a)/(b-a),0,1)**2*(3-2*np.clip((x-a)/(b-a),0,1))
A=np.array([(-1.2,.5,-3.2),(-1.3,.4,-1.6),(-1.35,-.1,.1),(-.7,-1.0,1.0),(.7,-1.05,1.5),(1.55,-.1,1.95),(.9,.95,2.5),(-.5,.95,3.15),(-1.35,.1,3.95),(-1.25,-.1,4.95),(-.35,0,5.75),(.15,0,6.45),(-.25,0,7.15),(-.05,0,7.75),(.75,0,7.95)],float)
Bv=A.copy();Bv[8:]=[(-1.25,.1,3.9),(-.85,0,4.85),(.1,0,5.45),(1.15,0,5.5),(2.15,0,5.05),(3.0,0,4.4),(3.75,0,3.75)]
Cv=A.copy();Cv[9:]=[(-1.45,-.1,4.9),(-1.0,0,5.8),(-.35,0,6.4),(-.75,0,7.1),(-1.0,0,7.75),(-.25,0,8.1)] # geri gerilme
def yol(P,L=None):
    d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];S=CubicSpline(d,P);u=np.linspace(0,d[-1],3000);q=S(u);s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))];return s,q
RG=(34,109,67);sr=lambda c:np.array([(v/255)**2.2 for v in c])
def renk(phi,al,s):  # phi: 0 sırt .. pi karın, al: hücre rastgelesi
    sirt=sr((58,84,44));yan=sr((44,98,62));kar=sr((176,168,112));koyu=sr((14,26,19));alt=sr((190,158,78))
    c=yan+(sirt-yan)*(1-sm(phi,.3,1.2))[:,None];z=np.abs(((s/1.35)%1)-.5)*2;w=1.15*z+.22;ic=1-sm(phi,w-.05,w+.05);kn=np.exp(-((phi-w)/.10)**2);c=c*(1-ic[:,None]*.86)+koyu*ic[:,None]*.86;c=c*(1-kn[:,None]*.75)+alt*kn[:,None]*.75
    c=c*(1-sm(phi,1.75,2.25)[:,None])+kar*sm(phi,1.75,2.25)[:,None];return c*(.72+.56*al)[:,None]
def yaricap(s,L,ince=1.):  # s: başa uzaklık
    return np.interp(s,[0,.5,1.4,3,7,11,14,17],[.33,.345,.42,.52,.58,.50,.32,.03])*ince
def govde(q,s,L,nu=1500,nv=176,boy=None,zmin=-.25):
    boy=boy or min(L,17);sb=np.linspace(0,boy,nu);u=L-sb;C=np.stack([np.interp(u,s,q[:,i]) for i in range(3)],1);T=-np.gradient(C,axis=0);T/=np.linalg.norm(T,axis=1)[:,None]+1e-9
    # paralel taşıma
    yy=np.interp(sb,[0,1.2,3],[.10,.16,.62]);ref=np.stack([-T[:,2],-yy,np.hypot(T[:,0],T[:,1])+.12],1)
    k_=np.ones(41)/41;ref=np.stack([np.convolve(np.pad(ref[:,i],20,'edge'),k_,'valid') for i in range(3)],1);N=ref-T*(ref*T).sum(1)[:,None];N/=np.linalg.norm(N,axis=1)[:,None]+1e-9
    Bn=np.cross(T,N);th=np.linspace(0,2*np.pi,nv,endpoint=False);r=yaricap(sb,L);ph=np.minimum(th,2*np.pi-th)
    M=26;SS,TH=np.meshgrid(sb,th,indexing='ij');PH=np.minimum(TH,2*np.pi-TH);RR=r[:,None]
    a=SS/.30+TH/(2*np.pi)*M;b=SS/.30-TH/(2*np.pi)*M;fa,fb=a%1,b%1;ed=np.minimum(np.minimum(fa,1-fa),np.minimum(fb,1-fb));pil=sm(ed,0,.26);eg=1-(fa+fb)/2;om=1-np.abs(fa-fb);h=.034*pil*(.45+.75*eg)+.010*pil*np.exp(-((fa-fb)/.13)**2)
    # karın plakaları
    kb=sm(PH,2.05,2.3);pl=(SS/.17)%1;hk=.03*sm(pl,0,.2)*(1-.5*pl);h=h*(1-kb)+hk*kb;kes=(np.cos(TH)*.94,np.sin(TH)*1.05);rad=RR*(1+.0*TH)+h*(RR/.5)
    P=C[:,None]+N[:,None]*(kes[0]*rad)[...,None]+Bn[:,None]*(kes[1]*rad)[...,None]
    ia,ib=np.floor(a).astype(int),np.floor(b).astype(int);al=(np.sin(ia*127.1+ib*311.7)*43758.5)%1;al=al*(1-kb)+.6*kb;c=renk(PH.ravel(),al.ravel(),SS.ravel());c*=(.34+.66*(pil*(1-kb)+sm(pl,0,.12)*kb)).ravel()[:,None]
    i=np.arange(nu-1)[:,None]*nv;j=np.arange(nv);F=np.stack([i+j,i+(j+1)%nv,i+nv+(j+1)%nv,i+nv+j],-1).reshape(-1,4);V=P.reshape(-1,3)
    if zmin is not None:F=F[(V[F][:,:,2]>zmin).any(1)]
    return V,F,c,C[0],T[0],N[0],Bn[0]
# ---------- baş (yerel: x ileri, y yan, z yukarı) ----------
H=np.array([-.12,.12,.35,.6,.85,1.08,1.3,1.5,1.66,1.77,1.82]);W=np.array([.235,.285,.43,.585,.555,.44,.345,.29,.235,.15,.03]);ZT=np.array([.19,.245,.335,.395,.41,.375,.31,.265,.215,.13,.04]);ZB=np.array([-.19,-.235,-.27,-.27,-.245,-.215,-.19,-.17,-.14,-.09,-.03])
def loft(ust,nu=520,nv=320):
    x=np.linspace(H[0],H[-1],nu);x=H[-1]-(H[-1]-H[0])*(np.linspace(1,0,nu)**1.0);w=CubicSpline(H,W)(x).clip(.01);z=CubicSpline(H,ZT if ust else ZB)(x);ag=.035*np.sin((x-.3)*2.2)*sm(x,.3,.5)
    t=np.linspace(0,np.pi,nv);Cx,S=np.cos(t),np.sin(t);y=w[:,None]*np.sign(Cx)*np.abs(Cx)**.86*(1. if ust else .95);zz=ag[:,None]+(z-ag)[:,None]*S**.80;V=np.stack([np.repeat(x[:,None],nv,1),y,zz],-1)
    # iç yüz
    t2=np.linspace(1,-1,nv//2);yi=w[:,None]*t2*(.97 if ust else .92);d=(.12 if ust else -.05)*(1-t2**2)*np.clip(w[:,None]*2,0,1)*sm(x,.3,.6)[:,None];Vi=np.stack([np.repeat(x[:,None],nv//2,1),yi,ag[:,None]+d],-1)
    return x,V,Vi
def bas(ac):
    out=[];x,V,Vi=loft(True)
    P=V.reshape(-1,3).copy()
    for s in(-1,1):
        g=lambda c,r:np.exp(-(((P-np.array(c))/np.array(r))**2).sum(1))
        P[:,2]+=.075*g((.98,s*.36,.33),(.24,.13,.13));P[:,1]+=s*.05*g((.98,s*.42,.33),(.24,.14,.10));P[:,1]-=s*.055*g((1.02,s*.44,.19),(.13,.12,.09)) # kaş ve göz çukuru
        P[:,1]-=s*.05*g((1.64,s*.23,.12),(.035,.09,.03));P[:,1]-=s*.05*g((1.30,s*.34,.10),(.045,.09,.035)) # burun ve ısı çukuru
        P[:,1]+=s*.03*g((.55,s*.58,.1),(.28,.1,.16))
    P[:,2]-=.03*np.exp(-(P[:,1]/.07)**2)*sm(P[:,0],.7,1.)*(P[:,2]>.2)
    def pul(P,x0):
        n=5200;i=R2.choice(len(P),n);Q=P[i];r=np.interp(Q[:,0],[-.1,.7,1.2,1.8],[.062,.052,.075,.085]);sec=[];tr=cKDTree(Q);ok=np.ones(n,bool)
        for k in range(n):
            if ok[k]:
                for m in tr.query_ball_point(Q[k],r[k]):
                    if m>k:ok[m]=False
        Q=Q[ok];d,j=cKDTree(Q).query(P,2);e=d[:,1]-d[:,0];return sm(e,0,.022),(np.sin(j[:,0]*12.9898)*43758.5)%1
    def nor(P,nu,nv):
        G=P.reshape(nu,nv,3);a=np.cross(np.gradient(G,axis=0),np.gradient(G,axis=1)).reshape(-1,3);a/=np.linalg.norm(a,axis=1)[:,None]+1e-9;return a
    R2=np.random.default_rng(9);nu,nv=V.shape[:2];h,al=pul(P,0);n=nor(P,nu,nv);n*=np.sign((n*(P-np.array([.8,0,0]))).sum(1))[:,None];Pd=P+n*(.016*h)[:,None]
    sirt,yan,koyu,alt,kr=sr((60,88,46)),sr((46,102,64)),sr((14,26,19)),sr((194,162,80)),sr((168,164,112));y=np.abs(P[:,1]);zz=P[:,2]
    c=yan+(sirt-yan)*sm(zz,.15,.33)[:,None];b=np.exp(-((zz-.17-.10*(P[:,0]-1.))/.055)**2)*(1-sm(P[:,0],1.05,1.25))*sm(P[:,0],-.1,.1);c=c*(1-.9*b[:,None])+koyu*.9*b[:,None];k=np.exp(-((zz-.075-.08*(P[:,0]-1.))/.03)**2)*(1-sm(P[:,0],1.3,1.6));c=c*(1-.7*k[:,None])+alt*.7*k[:,None];v_=np.abs(y-.30*sm(1.5-P[:,0],0,1.4));vv=np.exp(-(v_/.035)**2)*sm(zz,.24,.3);c=c*(1-.75*vv[:,None])+koyu*.75*vv[:,None];du=1-sm(zz,.0,.06);c=c*(1-.6*du[:,None])+kr*.6*du[:,None]
    c*=(.40+.60*h)[:,None]*(.75+.5*al)[:,None]
    gr=lambda nu,nv,o:(lambda i,j:np.stack([i+j,i+j+1,i+nv+j+1,i+nv+j],-1).reshape(-1,4)+o)(np.arange(nu-1)[:,None]*nv,np.arange(nv-1))
    et=sr((196,92,98));etk=sr((120,30,40))
    def ic(Vi):
        p=Vi.reshape(-1,3);m=sm(p[:,0],.3,1.1)[:,None];return p,(etk+(et-etk)*m)*(.85+.3*np.sin(p[:,0]*60)[:,None]*.2)
    pi_,ci=ic(Vi);up=(np.r_[Pd,pi_],np.r_[gr(nu,nv,0),gr(nu,nv//2,len(Pd))],np.r_[c,ci],np.r_[np.zeros(len(Pd)),np.ones(len(pi_))])
    x,V,Vi=loft(False);P=V.reshape(-1,3);h,al=pul(P,1);n=nor(P,nu,nv);n*=np.sign((n*(P-np.array([.8,0,0]))).sum(1))[:,None];Pd=P+n*(.012*h)[:,None];c=yan+(kr-yan)*sm(-P[:,2],.02,.16)[:,None];c=c*(.45+.55*h)[:,None]*(.8+.4*al)[:,None];pi_,ci=ic(Vi)
    lo=(np.r_[Pd,pi_],np.r_[gr(nu,nv,0),gr(nu,nv//2,len(Pd))],np.r_[c,ci],np.r_[np.zeros(len(Pd)),np.ones(len(pi_))])
    return up,lo
UST,ALT_=bas(0)
BO=np.array([1.02,1.22,1.42])
def ry(P,o,a):  # y ekseni çevresinde (yukarı +)
    q=P-np.array(o);c,s=math.cos(a),math.sin(a);return np.array(o)+np.stack([q[:,0]*c-q[:,2]*s,q[:,1],q[:,0]*s+q[:,2]*c],-1)
def tup(C,r,nv=20):
    C=np.array(C,float);T=np.gradient(C,axis=0);T/=np.linalg.norm(T,axis=1)[:,None];N=np.cross(T,[0,1,0]);N/=np.linalg.norm(N,axis=1)[:,None]+1e-9;B=np.cross(T,N);t=np.linspace(0,2*np.pi,nv,endpoint=False);V=(C[:,None]+(N[:,None]*np.cos(t)[None,:,None]+B[:,None]*np.sin(t)[None,:,None])*np.asarray(r)[:,None,None]).reshape(-1,3);n=len(C);i=np.arange(n-1)[:,None]*nv;j=np.arange(nv);return V,np.stack([i+j,i+(j+1)%nv,i+nv+(j+1)%nv,i+nv+j],-1).reshape(-1,4)
# ---------- sahne ----------
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
def mat(n,vc=True,**k):
    m=bpy.data.materials.new(n);m.use_nodes=True;t=m.node_tree;b=t.nodes['Principled BSDF']
    for a,v in k.items():b.inputs[a.replace('_',' ')].default_value=v
    if vc:q=t.nodes.new('ShaderNodeAttribute');q.attribute_name='renk';t.links.new(q.outputs['Color'],b.inputs['Base Color']);
    return m
DER=mat('deri',Roughness=.42,Coat_Weight=.25,Coat_Roughness=.18,Specular_IOR_Level=.55);IC=mat('ic',Roughness=.45,Coat_Weight=.15,Coat_Roughness=.3,Subsurface_Weight=.2,Subsurface_Scale=.05);DIS=mat('dis',False,Base_Color=(.86,.80,.64,1),Roughness=.18,Coat_Weight=.6);DIL=mat('dil',False,Base_Color=(.10,.012,.02,1),Roughness=.25,Coat_Weight=.5)
GOZ=mat('goz',False,Roughness=.06,Coat_Weight=1.);t=GOZ.node_tree;tc=t.nodes.new('ShaderNodeTexCoord');sp=t.nodes.new('ShaderNodeSeparateXYZ');t.links.new(tc.outputs['Object'],sp.inputs[0])
def mt(op,a,b=0.):
    n=t.nodes.new('ShaderNodeMath');n.operation=op
    for q,v in zip(n.inputs,(a,b)):
        if hasattr(v,'is_output'):t.links.new(v,q)
        else:q.default_value=v
    return n.outputs[0]
sl=mt('ADD',mt('POWER',mt('MULTIPLY',mt('ABSOLUTE',sp.outputs[0]),4.6),2.),mt('POWER',mt('MULTIPLY',mt('ABSOLUTE',sp.outputs[2]),1.25),2.));rr=t.nodes.new('ShaderNodeValToRGB');e=rr.color_ramp.elements;e[0].position=.60;e[0].color=(.002,.002,.002,1);e[1].position=.72;e[1].color=(.95,.62,.05,1);x=e.new(1.);x.color=(.75,.30,.02,1);t.links.new(sl,rr.inputs[0]);b=t.nodes['Principled BSDF'];t.links.new(rr.outputs[0],b.inputs['Base Color']);t.links.new(rr.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=.55
OB=[]
def koy(n,V,F,m,c=None,icm=None):
    me=bpy.data.meshes.new(n);V=np.asarray(V,np.float32);F=np.asarray(F,np.int32);me.vertices.add(len(V));me.vertices.foreach_set('co',V.ravel());me.loops.add(F.size);me.loops.foreach_set('vertex_index',F.ravel());me.polygons.add(len(F));me.polygons.foreach_set('loop_start',np.arange(0,F.size,4));me.polygons.foreach_set('loop_total',np.full(len(F),4));me.polygons.foreach_set('use_smooth',np.ones(len(F),bool))
    if c is not None:a=me.attributes.new('renk','FLOAT_COLOR','POINT');a.data.foreach_set('color',np.c_[c,np.ones(len(c))].astype(np.float32).ravel())
    me.materials.append(m)
    if icm is not None:me.materials.append(IC);me.polygons.foreach_set('material_index',(icm[F[:,0]]>.5).astype(np.int32))
    me.update(calc_edges=True);o=bpy.data.objects.new(n,me);sc.collection.objects.link(o);OB.append((o,me));return o
def temizle():
    for o,me in OB:
        bpy.data.objects.remove(o)
        if isinstance(me,bpy.types.Mesh):bpy.data.meshes.remove(me)
    OB.clear()
def basKoy(o,T,N,B,ac,dil=0.):
    M=np.stack([T,-B if np.dot(np.cross(T,-B),N)>0 else B,N],1);g=lambda P:o+(P*BO)@M.T;k=ac*.36;a2=-ac*.50;piv=(.22,0,-.02)
    koy('ust',g(ry(UST[0],piv,k*1.)),UST[1],DER,UST[2],UST[3]);w=sm(ALT_[0][:,0],.0,.34)[:,None];koy('alt',g(ALT_[0]*(1-w)+ry(ALT_[0],piv,a2)*w),ALT_[1],DER,ALT_[2],ALT_[3])
    if ac>.1:
        nx,nk=26,12;xs=np.linspace(.16,.92,nx);zr=[];ku=np.linspace(0,1,nk)
        for s in(-1,1):
            yw=np.interp(xs,H,W)*.93;U=ry(np.stack([xs,s*yw,.0*xs+.01],-1),piv,k);D=ry(np.stack([xs,s*yw*.95,.0*xs-.01],-1),piv,a2);V=U[:,None]*(1-ku)[None,:,None]+D[:,None]*ku[None,:,None];V[...,1]-=s*(np.sin(ku*np.pi)[None,:]*.10*ac);V[...,0]-=np.sin(ku*np.pi)[None,:]*(.55*ac*(np.linspace(0,1,nx)**1.5))[:,None]
            i=np.arange(nx-1)[:,None]*nk;j=np.arange(nk-1);F=np.stack([i+j,i+j+1,i+nk+j+1,i+nk+j],-1).reshape(-1,4);cc=sr((150,60,66))*(1-.35*np.abs(np.sin(np.tile(ku,nx)*14)))[:,None];koy('zar',g(V.reshape(-1,3)),F,IC,cc)
    for s in(-1,1):
        p=ry(np.array([[1.02,s*.395,.205]]),piv,k)[0];bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=48,ring_count=24);e_=bpy.context.object;e_.scale=(.088,)*3;from mathutils import Matrix;Mr=M@np.array([[math.cos(k),0,-math.sin(k)],[0,1,0],[math.sin(k),0,math.cos(k)]]);e_.matrix_world=Matrix([[*(Mr[i]*.10),g(p[None])[0][i]] for i in range(3)]+[[0,0,0,1]]);e_.data.materials.append(GOZ);e_.data.polygons.foreach_set('use_smooth',[True]*len(e_.data.polygons));OB.append((e_,e_.data))
        if ac>.12:
            u=np.linspace(0,1,16);d=min(1,ac*1.6);C=np.stack([1.42+.03*np.sin(u*3)-.16*u**1.7*1.0+(1-d)*-.3*u,np.full(16,s*.155),.05-.52*u*d],-1);koy('dis',g(ry(tup(C,.042*(1-u)**.8+.002)[0],piv,k)),tup(C,u*0+1)[1],DIS)
            for q in np.linspace(.8,1.5,6):C=np.stack([np.full(6,q)-.03*np.linspace(0,1,6),np.full(6,s*np.interp(q,H,W)*.8),np.linspace(0,.055,6)],-1);V,F=tup(C,.012*np.linspace(1,.08,6),8);koy('d',g(ry(V,piv,a2)),F,DIS)
    if dil>0:
        u=np.linspace(0,1,30);b0=1.2;L=.55+dil*1.0
        for s in(-1,1):C=np.stack([b0+L*u,s*(.006+.16*sm(u,.62,1.)**1.3),-.02+(.12*np.sin(u*3.4)-.16*u*u)*dil*.8-ac*.18],-1);V,F=tup(C,.026*(1-.8*u**1.5),10);koy('dil',g(V),F,DIL)
sc.render.engine='CYCLES';c=sc.cycles;c.use_denoising=True;c.max_bounces=5;c.use_adaptive_sampling=True;c.adaptive_threshold=.04;sc.render.film_transparent=True;sc.render.use_persistent_data=False;sc.view_settings.view_transform='AgX'
try:sc.view_settings.look='AgX - Medium High Contrast'
except:pass
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;bg=w.node_tree.nodes['Background'];bg.inputs[0].default_value=(.42,.62,.72,1);bg.inputs[1].default_value=.42
from mathutils import Vector
def isik(p,en,s,col,h=(0,0,4)):
    l=bpy.data.lights.new('l','AREA');l.energy=en;l.size=s;l.color=col;o=bpy.data.objects.new('l',l);o.location=p;o.rotation_euler=(Vector(h)-Vector(p)).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o);return o
isik((3,-9,11),1500,3,(1,.97,.9));isik((-7,5,9),2300,2.5,(.6,.85,1));isik((7,4,5),1300,2.5,(.7,1,.85));isik((0,-6,.2),420,4,(.25,1,.55),(0,0,3))
cm=bpy.data.cameras.new('c');cm.type='ORTHO';co=bpy.data.objects.new('c',cm);sc.collection.objects.link(co);sc.camera=co
def kamera(cx,cz,ol,X,Y,eg=.10):
    d=Vector((0,-20,20*eg));t=Vector((cx,0,cz));co.location=t+d;co.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler();cm.ortho_scale=ol;sc.render.resolution_x=X;sc.render.resolution_y=Y
def cek(ad,S):c.samples=S;sc.render.filepath=os.getcwd()+'/'+ad+'.png';bpy.ops.render.render(write_still=True)
def poz(tt):  # tt: 0..1 dev yılan zamanı → yol, L, ağız, dil
    lr=lambda a,b,k:a+(b-a)*k;P=A.copy()
    if tt<.40:P=lr(A,Cv,sm(tt,.26,.40))
    elif tt<.52:P=lr(Cv,Bv,sm(tt,.40,.50))
    elif tt<.60:P=Bv
    elif tt<.76:P=lr(Bv,A,sm(tt,.60,.76))
    P=P.copy();k=np.linspace(0,1,len(P))[:,None];P+=k**2*np.array([[.14*math.sin(tt*11),0,.05*math.sin(tt*17)]]);s,q=yol(P);L=s[-1]*(sm(tt,-.10,.28)*.86+.14) if tt<.3 else s[-1];
    if tt>.76:L=s[-1]*(1-.86*sm(tt,.76,1.03))
    ac=1.0*sm(tt,.36,.44)*(1-sm(tt,.56,.62))+.35*np.exp(-((tt-.20)/.05)**2);dl=.9*np.exp(-((tt-.30)/.025)**2)+.9*np.exp(-((tt-.71)/.03)**2)
    w=max(1-sm(tt,.24,.36),sm(tt,.72,.82));vb=sm(tt,.42,.50)*(1-sm(tt,.60,.70));w=max(w,vb*.8)
    if w>0:  # baş hep ileri baksın: son 2.8 birim yumuşak eğri
        K=min(2.8,L*.8);m=s<L;q,s=q[m],s[m];n0=np.searchsorted(s,L-K);p0=q[n0];t0=q[min(n0+8,len(q)-1)]-q[max(n0-8,0)];t0/=np.linalg.norm(t0);bk=(1-vb)*.95-vb*.10;p1=p0+t0*K*.42+np.array([.52,0,.30*(1-vb)])*K;u=((s[n0:]-s[n0])/(s[-1]-s[n0]))[:,None];t1=np.array([1.,0,.12 if vb<.5 else -.30]);h=(2*u**3-3*u*u+1)*p0+(u**3-2*u*u+u)*t0*K+(-2*u**3+3*u*u)*p1+(u**3-u*u)*t1*K;ww=w*sm(u,0,.25);q=np.r_[q[:n0],q[n0:]*(1-ww)+h*ww];s,q=yol(q[::12] if (len(q)-1)%12==0 else np.r_[q[::12],q[-1:]]);L=s[-1]
    return q,s,L,ac,(dl if dl>.15 else 0)
def dev(tt):
    temizle();q,s,L,ac,dl=poz(tt);V,F,cl,o,T,N,B=govde(q,s,L);koy('govde',V,F,DER,cl);basKoy(o,T,N,B,ac,dl)
a=sys.argv[sys.argv.index('--')+1:]
if a[0]=='dene':
    kamera(1.1,4.1,9.4,600,680);dev(.24);cek('d1',24);dev(.47);cek('d2',24);kamera(1.0,8.0,3.0,680,680);dev(.39);cek('d3',40)
elif a[0]=='hiz':
    kamera(2.05,4.55,10.4,270,300)
    for i in range(int(a[1]),28,2):dev((i+.5)/28);cek(f'h{i:02d}',3)
elif a[0]=='dev':
    n=int(a[1]);kamera(2.05,4.55,10.4,540,600)
    for i in range(int(a[2]),n,2):dev((i+.5)/n);cek(f'g{i:02d}',26)
elif a[0]=='serit':
    P=np.array([(x,0,0) for x in np.linspace(-17,0,18)],float);s,q=yol(P);V,F,cl,o,T,N,B=govde(q,s,17,2600,176,17,None);koy('g',V,F,DER,cl);kamera(-8.5,0,17,2048,150,.35);cek('serit',48);temizle()
    for ad,ac,dl in(('b0',0,.9),('b1',.95,0)):basKoy(np.zeros(3),np.array([1.,0,0]),np.array([0,0,1.]),np.array([0,1.,0]),ac,dl);kamera(1.1,0,3.2,420,420,.35);cek(ad,60);temizle()
