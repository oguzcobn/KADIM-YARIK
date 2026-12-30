from kes import *
from scipy.interpolate import CubicSpline
U='/mnt/user-data/uploads/';YZ=yesil(U+'b4cc7f38-image.jpg');KB=yesil(U+'bd81394a-image.jpg');GV=yesil(U+'184a072c-image.jpg');q=GV.shape[1]/2352;z=YZ.shape[1]/1932;P={};print(YZ.shape,KB.shape,GV.shape)
g=lambda *a:[(x*q,y*q) for x,y in a];g1=lambda x,y:(x*q,y*q);koyu=lambda o,f=.66:ton(o,(f,f,f*1.05))
P['nupper']=kes(KB,[(130,280),(430,280),(430,930),(130,930)],(298,415),(232,850),13.6,13.6)
kol=lambda dx:kes(KB,[(500+dx,430),(740+dx,430),(840+dx,1000),(840+dx,1240),(530+dx,1240)],(616+dx,490),(690+dx,1000),13.4,15.2)
P['nfore']=kol(0);P['acik']=kol(360)
P['thigh']=kes(KB,[(1270,280),(1640,280),(1640,930),(1560,960),(1440,972),(1330,960),(1270,930)],(1455,412),(1440,850),12.4,10.0)
ciz=kes(KB,[(1680,480),(2000,480),(2000,1130),(1680,1130)],(1850,500),(1838,1100),13.0,13.0);puf=kes(KB,[(1310,850),(1335,775),(1385,735),(1445,722),(1505,735),(1555,775),(1580,850),(1640,980),(1640,1180),(1270,1180),(1270,980)],(1440,850),(1425,1150),12.8,12.4)
P['shin']=ust(ciz,puf)
P['foot']=kes(KB,[(2020,860),(2500,860),(2500,1200),(2020,1200)],(2145,960),None,12.6)
P['chest']=kes(GV,g((920,150),(1400,150),(1400,720),(920,720)),g1(1185,590),None,11.7*q)
P['abdomen']=kes(GV,g((1690,246),(2080,246),(2080,500),(1690,500)),g1(1890,420),None,10.6*q)
P['onluk']=kes(GV,g((1670,476),(2100,476),(2100,850),(1670,850)),g1(1890,440),None,10.4*q)
P['core']=kes(GV,g((250,890),(650,890),(650,1130),(560,1260),(420,1290),(300,1260),(250,1130)),g1(450,985),None,12.0*q)
P['atki']=kes(GV,g((1060,850),(1310,850),(1310,1530),(1060,1530)),g1(1180,882),g1(1188,1500),9.4*q,yon='sag');P['f_atki']=koyu(P['atki'],.66)
P['canta']=kes(GV,g((1780,1040),(2000,1040),(2000,1300),(1780,1300)),g1(1900,1075),None,13.0*q)
for ad,(ox,oy) in dict(head=(0,0),h_kiz=(964,0),h_aci=(-3,964),h_gul=(963,964)).items():
    P[ad]=kes(YZ,[(max(0,(x+ox)*z),(y+oy)*z) for x,y in[(90,30),(800,30),(800,650),(760,940),(700,962),(480,962),(330,850),(90,800)]],((425+ox)*z,(735+oy)*z),None,15.4*z)
# --- HİLAL: çöl palası (uzun sap, geniş kavisli namlu)
S=12;H_=N*S;c0=C*S
def cizgi(f):
    m=np.zeros((H_,H_),'uint8');f(m);return m
pt=lambda a:[np.array([(x*S+c0,y*S+c0) for x,y in a],int)]
u=np.linspace(0,1,90);om=CubicSpline([0,.3,.65,1],[[14,0],[34,-1.5],[58,-9],[80,-25]]);cc=om(u);T_=om(u,1);T_/=np.hypot(*T_.T)[:,None];nn=np.c_[-T_[:,1],T_[:,0]];gen=np.interp(u,[0,.15,.55,.8,.93,1],[2.0,2.3,4.3,4.6,2.6,.1]);sirt=cc-nn*gen[:,None]*.62;ag=cc+nn*gen[:,None]*1.05
bl=cizgi(lambda m:cv2.fillPoly(m,pt(np.r_[sirt,ag[::-1]]),255,cv2.LINE_AA));ol=cizgi(lambda m:cv2.polylines(m,pt(cc[8:70]-nn[8:70]*.4),False,255,int(.9*S),cv2.LINE_AA))
def isle(m,c0_,c1_,bev,h_=12,sp_=.7,do=None):
    d=np.minimum(cv2.distanceTransform((m>127).astype('u1'),cv2.DIST_L2,5)/(bev*S),1);h=cv2.GaussianBlur(np.sqrt(1-(1-d)**2),(0,0),2)*h_
    if do is not None:h=h-cv2.GaussianBlur(do.astype('f4')/255,(0,0),2.5)*3
    gx,gy=np.gradient(h,axis=1),np.gradient(h,axis=0);nz=1/np.sqrt(1+gx**2+gy**2);li=np.clip((gx*.35+gy*.75)*nz+nz*.62,0,1.4);sp=np.clip(li,0,1)**8;t=np.clip(li,0,1)[...,None];return np.dstack([(np.array(c0_)*(1-t)+np.array(c1_)*t+np.array([255,244,214])*sp[...,None]*sp_).clip(0,255),m]).astype('f4')
B_=isle(bl,(44,40,38),(158,148,132),1.7,16,.55,ol);yy=np.random.default_rng(3).normal(0,1,(H_//6,H_//6)).astype('f4');yy=cv2.GaussianBlur(cv2.resize(yy,(H_,H_)),(0,0),7);B_[...,:3]*=(1+.16*yy)[...,None]
kz=cizgi(lambda m:cv2.polylines(m,pt(ag[3:88]-nn[3:88]*.25),False,255,int(.7*S),cv2.LINE_AA)).astype('f4')/255;B_[...,:3]=B_[...,:3]*(1-kz[...,None]*.7)+np.array([250,236,206])*kz[...,None]*.7
sp_=cizgi(lambda m:cv2.polylines(m,pt([(-24,3.4),(-14,1.6),(0,0),(15,0)]),False,255,int(3.1*S),cv2.LINE_AA));SA=isle(sp_,(36,20,12),(112,66,38),1.5,12,.25)
for i in range(14):
    x=-20+i*2.4;y=np.interp(x,[-24,-14,0,15],[3.4,1.6,0,0]);m=cizgi(lambda m:cv2.line(m,(int((x-.9)*S+c0),int((y-1.7)*S+c0)),(int((x+1.1)*S+c0),int((y+1.7)*S+c0)),255,int(.45*S),cv2.LINE_AA));k=(m/255.*(sp_/255.))[...,None];SA[...,:3]=SA[...,:3]*(1-.75*k)+np.array([24,13,8])*.75*k
ba=cizgi(lambda m:(cv2.ellipse(m,(int(15*S+c0),c0),(int(1.7*S),int(4.4*S)),0,0,360,255,-1,cv2.LINE_AA),cv2.circle(m,(int(-25*S+c0),int(3.6*S+c0)),int(2.4*S),255,-1,cv2.LINE_AA),cv2.rectangle(m,(int(17*S+c0),int(-2.1*S+c0)),(int(20*S+c0),int(2.3*S+c0)),255,-1)));BA=isle(ba,(84,52,16),(214,166,84),1.3,14,.8)
o=ust(ust(B_,SA),BA);A_=o[...,3:]/255;o[...,:3]*=A_;o=cv2.resize(o,(N*Z,N*Z),interpolation=cv2.INTER_AREA);a=o[...,3:];o[...,:3]=np.where(a>1,o[...,:3]*255/np.maximum(a,1),0);P['weapon']=o.clip(0,255)
for k in('thigh','shin','core'):P[k]=ton(P[k],(1.22,1.18,1.14),.92)
for k in('nupper','nfore','acik','thigh','shin','foot'):P['f_'+k]=koyu(P[k])
paketle(P,'samyeli','/home/claude/kadim-yarik/public/assets/hd/samyeli.webp')
