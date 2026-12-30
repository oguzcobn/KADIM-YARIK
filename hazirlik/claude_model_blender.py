import re
s=open('/home/claude/zref/kur.py').read();n=open('/home/claude/zref/insan.py').read()
# yaşlı, sakalsız, ince beden; sağ kol göğüste, parmaklar kapalı
n=n.replace("def kur(kol=0.62,dirsek=0.12):","def kur(kol=0.62,dirsek=(0.12,0.12)):").replace("y,o=.62,.38","y,o=.12,.88").replace("('maxmuscle',.45),('averagemuscle',.55)","('minmuscle',.55),('averagemuscle',.45)")
n=n.replace("(alt,s+'-elbow',dirsek,(-1,0,0))","(alt,s+'-elbow',dirsek[s=='r'],(-1,0,0))")
n=n.replace("('head/head-rectangular',.5)","('head/head-oval',.4),('head/head-fat-decr',.7),('neck/neck-scale-horiz-decr',.5)").replace("('nose/nose-hump-incr',.45)","('nose/nose-hump-incr',.8)").replace("('chin/chin-width-incr',.3)","('chin/chin-width-decr',.3)")
n=n.replace("    J={n[6:]:jo(n[6:])","""    f1=[b for b in W if b.endswith('.R') and re.match(r'finger[2-5]-[1-3]',b)];f2=[b for b in f1 if b[8] in '23'];f3=[b for b in f1 if b[8]=='3'];th=[b for b in W if re.match(r'finger1-[2-3]\\.R',b)]
    for bs,k,ac in((f1,1,1.0),(f2,2,1.25),(f3,3,.8)):
        w=np.zeros(len(V))
        for b in bs:
            for v,x in W[b]:w[v]+=x
        w=np.clip(w,0,1)[:,None];a,b=jo(f'r-finger-2-{k}'),jo(f'r-finger-5-{k}');V=V*(1-w)+rot(V,(a+b)/2,a-b,PAR*ac)*w
    J={n[6:]:jo(n[6:])""").replace("def hedef","PAR=1.\ndef hedef",1)
open('insan.py','w').write(n)
def r(a,b,k=None):
    global s
    assert a in s,a[:60];s=s.replace(a,b)
r("J=kur(.60,-.20)","J=kur(.60,(-.15,1.15))")
r("yun('palto',(.022,.034,.066),(.05,.072,.118),.6,1)","yun('palto',(.018,.024,.045),(.045,.055,.088),0.)");r("(.045,.047,.055),.25)","(.045,.047,.055),0.)");r("(.20,.006,.008),(.30,.010,.014),.25","(.36,.008,.055),(.52,.018,.10),0.")
s=re.sub(r"def deri\(n,c1,c2,g=.25","def deri(n,c1,c2,g=0.",s);s=s.replace(",.4,.36);PIR",",0.,.36);PIR")
r("BUZ=buz('buz')","BUZ=buz('buz');KET=yun('keten',(.42,.37,.28),(.66,.60,.48),0.);KUR=metal('kursun',(.13,.13,.15),.42);DEM=metal('demir',(.07,.07,.08),.36);KRS=metal('kiris',(.20,.13,.05),.45);MOR=yun('mor',(.09,.075,.10),(.17,.15,.19),0.)")
r("SAC=kil('sac',(.16,.16,.16),(.48,.48,.48),u=.82)","SAC=kil('sac',(.42,.41,.40),(.78,.77,.75),uc=(.9,.9,.9),u=.95)");r("KAS=kil('kas',(.09,.08,.075),(.26,.25,.24),u=.9)","KAS=kil('kas',(.6,.59,.57),(.85,.84,.82),uc=(.95,.95,.95),u=.95)")
r("[.018,.055,.088,.105,.10]","[-1,-1,-1,-1,-1]")
# etek: dört ayrı, yukarı kıvrılan dilim
i=s.index("nt,nz=260,90;");j=s.index("# şerit (kemer/askı)")
ETEK="""E=[];
for d,(t0,t1) in enumerate(((.10,1.42),(1.60,3.05),(3.23,4.68),(4.86,6.18))):
    nt,nz=90,80;e=[];Q=[]
    for i in range(nz):
        u=i/(nz-1);z=1.26-.62*u+.30*max(0,u-.62)**1.6+.02*math.sin(d*2.1+u*3)
        for j in range(nt):
            k=j/(nt-1);t=t0+(t1-t0)*(k*(1-.10*u)+.05*u);kat=(.6*math.sin(8*t+d)+.4*math.sin(15*t))*(.004+.020*u);ac_=.05+.30*u**1.15+.10*max(0,u-.6)*(1+.5*math.sin(d*1.7));a=rx+.004+ac_*.9+kat;b=ry+.004+ac_+kat;e.append([a*math.sin(t),cy-b*math.cos(t),z+.03*math.sin(k*3.1)*u])
    for i in range(nz-1):
        for j in range(nt-1):a=i*nt+j;Q.append([a,a+1,a+nt+1,a+nt])
    e=np.array(e);e+=np.c_[gur(e,(6,6,2.5),3),gur(e,(6,6,2.5),5),0*e[:,0]]*.016;yap('etek',e,Q,LACI,1,.010);kn=np.r_[e[(nz-1)*nt:],];boru('sirma',kn+[0,0,-.004],.0065,PIR);E.append(e)
E=np.concatenate(E);EV=None
""";s=s[:i]+s[j:]
# kemer yerine kırmız kuşak, askıda dört dirhem; çanta, düğme, kürk yok
i=s.index("bel,bo,_=kes(np.r_[gv,E]");j=s.index("# askı:")
s=s[:i]+ETEK+"""bel,bo,_=kes(gv,np.array([0,0,1.245]),(0,0,1),.02)
for k_,(z_,w_) in enumerate(((.036,.05),(.0,.05),(-.034,.045))):serit('kusak',bel+[0,0,z_],bo,np.array([0,.0,1.]),w_,.010,KIR,.014+.003*k_)
q_=np.array([[-.02,bel[:,1].max()+.03,1.24],[-.05,.24,1.20],[-.07,.36,1.23],[-.06,.47,1.32],[-.09,.56,1.36]]);from scipy.interpolate import CubicSpline as CS_;q_=CS_(np.linspace(0,1,5),q_)(np.linspace(0,1,50));v=[];f=[]
for i,p_ in enumerate(q_):
    for k_ in range(6):v.append(p_+[(k_/5-.5)*.09,0,.012*math.sin(i*.3+k_)])
for i in range(49):
    for k_ in range(5):a=i*6+k_;f.append([a,a+1,a+7,a+6])
yap('kusakuc',v,f,KIR,2,.004)
"""+s[j:]
i=s.index("# çanta");j=s.index("def killer(")
s=s[:i]+"""for k_ in np.argsort(ap[:,1])[:46][::11]:
    bpy.ops.mesh.primitive_cylinder_add(radius=.019,depth=.012,location=ap[k_]+ao[k_]*.030,vertices=32);o=bpy.context.object;o.rotation_euler=Vector(ao[k_]).to_track_quat('Z','Y').to_euler();o.data.materials.append(PIR);b=o.modifiers.new('b','BEVEL');b.width=.003;b.segments=3
yk=kes(P2[(np.abs(P2[:,0])<.16)],np.array([0,.0,1.765]),(0,.25,1),.012);serit('yaka',yk[0],yk[1],np.array([0,.0,1.]),.034,.010,KET,.004)
"""+s[j:]
s=re.sub(r"for s in'lr':h_=J\[s\+'-hand'\].*\n","",s)
i=s.index("# çizme\n");j=s.index("# kol bandı")
s=s[:i]+"""# ayaklar: sağda kurşun çarık ve kösele tozluk, solda keten sargı
v,f,_=alt(tg,lambda c,k:k<.3 and c[2]<.46 and c[0]<0);P,F,N=bol(v,f,2);P+=N*(.026+(kiv(P,(6,6,20),7)-.5)*.006)[:,None];yap('tozluk',P,F,DERI,1);cz=P
v,f,_=alt(tg,lambda c,k:k<.3 and c[2]<.40 and c[0]>0);P,F,N=bol(v,f,3);a_=np.arctan2(P[:,1]-J['l-ankle'][1],P[:,0]-J['l-ankle'][0]);w_=((P[:,2]+.02*np.sin(a_*2))/.030+a_/6.2832+P[:,1]*2)%1;P+=N*(.022*np.clip((P[:,2]-.10)/.06,0,1)+.008+.007*np.clip(np.minimum(w_/.8,(1-w_)/.2),0,1))[:,None];yap('sargi',P,F,KET,0)
for z in(.16,.30):
    p,o,a=kes(cz,np.array([-.2,0,z]),(0,.1,1),.01);serit('bag',p,o,a,.022,.004,CIZ,.001);i=np.argmin(o[:,0]);boru('bt',[p[i]+[-.010,-.014,.013],p[i]+[-.010,.014,.013],p[i]+[-.010,.014,-.013],p[i]+[-.010,-.014,-.013]],.0025,PIR,True)
an,ft=J['r-ankle'],J['r-foot-2'];d=(ft-an)*[1,1,0];d/=np.linalg.norm(d);yan=np.array([-d[1],d[0],0]);v=[];f=[];K=26;M_=28
for i in range(K):
    u=i/(K-1);x=-.115+.42*u;hh=np.interp(u,[0,.1,.35,.6,.85,1],[.13,.165,.17,.125,.10,.045]);hw=np.interp(u,[0,.1,.4,.7,.9,1],[.055,.075,.082,.092,.082,.045])
    for k_ in range(M_):
        t=2*np.pi*k_/M_;cx_,sz=np.cos(t),np.sin(t);v.append(an*[1,1,0]+d*x+yan*hw*np.sign(cx_)*abs(cx_)**.6+[0,0,-.055+hh*(.5+.5*np.sign(sz)*abs(sz)**.7)])
for i in range(K-1):
    for k_ in range(M_):f.append([i*M_+k_,i*M_+(k_+1)%M_,(i+1)*M_+(k_+1)%M_,(i+1)*M_+k_])
f+=[list(range(M_))[::-1],[(K-1)*M_+k_ for k_ in range(M_)]];yap('carik',v,f,KUR,1)
for x_ in(.03,.10):
    pts=np.array([an*[1,1,0]+d*x_+yan*.094*math.cos(t)+[0,0,-.05+.165*max(0,math.sin(t))**.6] for t in np.linspace(0,np.pi,30)]);boru('serit',pts,.011,KIR)
"""+s[j:]
i=s.index("# kol bandı");j=s.index("# ---------- baş, eller")
s=s[:i]+"""# kolluklar
v,f,_=alt(tg,lambda c,k:k>.5 and c[0]<0 and np.linalg.norm(c-J['r-elbow'])>.05 and np.linalg.norm(c-J['r-hand'])<np.linalg.norm(J['r-hand']-J['r-elbow'])*.92 and c[1]<J['r-elbow'][1]+.02);P,F,N=bol(v,f,2);P+=N*.052;yap('kolluk',P,F,DERI,1,.004)
v,f,_=alt(tg,lambda c,k:k>.5 and c[0]>0 and np.linalg.norm(c-J['l-hand'])<np.linalg.norm(J['l-hand']-J['l-elbow'])*.9 and c[2]<J['l-elbow'][2]-.02);P,F,N=bol(v,f,3);w_=(P[:,2]/.022+np.arctan2(P[:,1],P[:,0]-.28)/6.28)%1;P+=N*(.047+.006*np.minimum(w_/.8,(1-w_)/.2))[:,None];yap('bez',P,F,MOR)
# kantar: sağ el + sağ omuz üstünden arkaya
E1=(J['r-finger-2-2']+J['r-finger-5-1'])/2;S1=J['r-shoulder']+[.03,.01,.135];dr=S1-E1;dr/=np.linalg.norm(dr);A0=E1-dr*.30;A1=S1+dr*.62;boru('kiris',[A0+(A1-A0)*u for u in np.linspace(0,1,12)],np.linspace(.019,.013,12),KRS)
for u in np.linspace(.02,.98,15):c_=A0+(A1-A0)*u;boru('hlk',[c_-dr*.006,c_+dr*.006],.0225-.007*u,PIR)
for u in(.62,.78,.93):c_=A0+(A1-A0)*u;boru('cen',[c_-dr*.012,c_+dr*.012],.0215-.004*u,MUH)
yu=np.cross(dr,[1,0,0]);yu/=np.linalg.norm(yu);boru('kanca',[A0-dr*.05*0+(-dr*(.085*math.sin(t))+yu*(.085-.085*math.cos(t)))*1. for t in np.linspace(0,4.3,40)],np.linspace(.019,.007,40),PIR)
for k_ in range(7):
    c_=A1+[0,0,-.02-.028*k_];boru('zin',[c_+np.array([(.009*math.cos(t) if k_%2 else 0),(0 if k_%2 else .009*math.cos(t)),.017*math.sin(t)]) for t in np.linspace(0,6.28,20)[:-1]],.0035,DEM,True)
T0=A1+[0,0,-.20];pr_=[(0,.0),(.016,.0),(.022,-.012),(.04,-.035),(.075,-.09),(.092,-.15),(.090,-.20),(.062,-.245),(.0,-.262)];pr_=np.array(pr_);from scipy.interpolate import PchipInterpolator as PC;z_=np.linspace(0,1,60);sx=PC(np.linspace(0,1,9),pr_[:,0])(z_);sz=PC(np.linspace(0,1,9),pr_[:,1])(z_);v=[];f=[]
for a,b in zip(sx,sz):
    for k_ in range(48):v.append(T0+[a*math.cos(k_*.1309),a*math.sin(k_*.1309),b])
for i in range(59):
    for k_ in range(48):f.append([i*48+k_,i*48+(k_+1)%48,(i+1)*48+(k_+1)%48,(i+1)*48+k_])
yap('topuz',v,f,DEM);boru('kus',[T0+[.0905*math.cos(t),.0905*math.sin(t),-.135] for t in np.linspace(0,6.28,60)[:-1]],.006,PIR,True)
bpy.ops.mesh.primitive_cylinder_add(radius=.026,depth=.014,location=T0+[-.090,-.02,-.185],rotation=(0,-1.45,.2),vertices=40);bpy.context.object.data.materials.append(MUH)
def kutu(n,c,b,m,bv=.003,seg=3,rot_=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(size=1,location=c,rotation=rot_);o=bpy.context.object;o.scale=b;bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);o.data.materials.append(m);q=o.modifiers.new('b','BEVEL');q.width=bv;q.segments=seg;return o
boru('kupe0',[J['head']*0+[-.088,-.045,1.885],[-.088,-.045,1.862]],.0015,PIR);kutu('kupe',(-.088,-.045,1.848),(.012,.018,.026),PIR,.002,2)
"""+s[j:]
r("np.where(el,np.clip((np.linalg.norm(v-hd,axis=1)-.05)/.13,0,1),0)","0*v[:,0]");r("np.clip(1.25*gs([-.06,-.11,1.955],[.035,.07,.05]),0,1)","0*v[:,0]");r("(.50,.30,.235),(.66,.45,.37)","(.27,.135,.075),(.41,.235,.145)");r("(.40,.20,.15)","(.19,.09,.055)")
r("(.0,(0,0,0)),(.18,(1,1,1)));k=m.mix(bz","(.95,(0,0,0)),(1.,(1,1,1)));k=m.mix(bz");r("kirag(m,k,.18,60)","kirag(m,k,0.,60)");r("m.bump(m.nz(75,8),.0014,.5,p)","m.bump(m.nz(60,9),.0032,.7,p)")
r("(.90,(.22,.52,.72)),(.955,(.60,.86,.98)),(.976,(.10,.25,.36))","(.90,(.16,.09,.04)),(.955,(.30,.18,.08)),(.976,(.06,.03,.02))");r("Emission_Strength=.06)\n    bpy","Emission_Strength=0.)\n    bpy")
# saç: başa yapışık, geriye; örgü yukarı süzülür
i=s.index("p,n_=ser(sacm,42000)");j=s.index("def sakm(")
s=s[:i]+"""p,n_=ser(sacm,52000);h_=np.array([0,.125,1.925]);d=(h_-p);d/=np.linalg.norm(d,axis=1)[:,None];d=d-n_*(d*n_).sum(1)[:,None]*.85+n_*.10;d+=R.normal(0,.05,d.shape);killer('sac',p-n_*.001,d,R.uniform(.03,.055,len(p)),SAC,.00034,8,.12,(0,.6,-.5),90)
from scipy.interpolate import CubicSpline as CS2;ck=CS2([0,.12,.35,.6,.8,1.],np.array([[0,.088,1.925],[.0,.150,1.975],[.03,.235,2.12],[-.02,.22,2.32],[.03,.27,2.48],[.05,.25,2.62]]));u=np.linspace(0,1,150);C=ck(u);T_=np.gradient(C,axis=0);T_/=np.linalg.norm(T_,axis=1)[:,None];X_=np.tile([1.,0,0],(150,1));X_-=T_*(X_*T_).sum(1)[:,None];X_/=np.linalg.norm(X_,axis=1)[:,None];Y_=np.cross(T_,X_);kal=np.interp(u,[0,.08,.9,1],[.036,.034,.020,.012]);PT=[]
for s_ in range(3):
    f_=u*2*np.pi*7+s_*2*np.pi/3;cc=C+X_*(np.sin(f_)*kal*.85)[:,None]+Y_*(np.sin(2*f_)*kal*.42)[:,None]
    boru('orguic',cc,kal*.50,SACD)
    for _ in range(1500):
        a,rr=R.uniform(0,6.28),np.sqrt(R.uniform(.45,1));PT.append(cc+(X_*math.cos(a)+Y_*math.sin(a))*(kal*.60*rr)[:,None]+R.normal(0,.0006,3))
PT=np.array(PT,np.float32)[:,::2];hc=bpy.data.hair_curves.new('orgu');hc.add_curves([PT.shape[1]]*len(PT));hc.position_data.foreach_set('vector',PT.ravel());at_=hc.attributes.get('radius') or hc.attributes.new('radius','FLOAT','POINT');at_.data.foreach_set('value',np.full(PT.shape[0]*PT.shape[1],.00042,np.float32));hc.materials.append(SAC);sc.collection.objects.link(bpy.data.objects.new('orgu',hc))
bpy.ops.mesh.primitive_uv_sphere_add(radius=.026,location=C[-1],segments=40,ring_count=20);o=bpy.context.object;o.scale=(1,1,.8);o.data.materials.append(MUH);o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons));t_=np.tile(C[-1]+[0,0,.012],(1400,1))+R.normal(0,.006,(1400,3));killer('uc',t_,np.c_[R.normal(0,.55,(1400,2)),np.ones(1400)],R.uniform(.06,.11,1400),SAC,.0004,8,.3,(0,0,1),10)
"""+s[j:]
s=re.sub(r"p,n_=ser\(sakm,30000\).*\n","",s);s=s.replace("KEM=duzm(","SACD=duzm('sacd',(.42,.41,.40),.7)\nKEM=duzm(",1)
s=s.replace("'/zem.blend'","'/dara.blend'")
s=re.sub(r"p,q=tup\(yol,h,60000\).*\n","",s)
s=re.sub(r"ser\(kasm,2600\)","ser(kasm,900)",s);s=s.replace("R.uniform(.007,.013,len(p)),KAS","R.uniform(.006,.010,len(p)),KAS")
open('kur2.py','w').write(s)
c=open('/home/claude/zref/cek.py').read().replace("'/zem.blend'","'/dara.blend'").replace("(-6,-.106)","(-6,-.056)").replace("-.106+1.4","-.056+1.4").replace("(.20,.23,.28))","(.30,.27,.30))").replace("(.62,.72,.86,1)","(.80,.74,.80,1)").replace(".22\n",".3\n");open('cek.py','w').write(c)
