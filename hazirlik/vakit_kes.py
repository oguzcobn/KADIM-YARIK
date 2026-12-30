from kes import *
from scipy.interpolate import CubicSpline
U='/mnt/user-data/uploads/';YZ=yesil(U+'eb07199f-image.jpg');KB=yesil(U+'5e776753-image.jpg');GV=yesil(U+'eed23881-image.jpg');q=2496/2352;z=2048/1932;P={}
g=lambda *a:[(x*q,y*q) for x,y in a];g1=lambda x,y:(x*q,y*q);koyu=lambda o,f=.64:ton(o,(f,f,f*1.06))
P['nupper']=kes(KB,[(90,120),(500,120),(500,480),(400,540),(340,920),(90,920)],(330,300),(228,800),14.2,15.2)
kol=lambda dx,x1:kes(KB,[(490+dx,430),(760+dx,430),(x1+dx,1000),(x1+dx,1340),(500+dx,1340)],(622+dx,555),(690+dx,1040),13.4,13.6)
P['nfore']=kol(0,860);P['acik']=kol(390,880)
P['thigh']=kes(KB,[(1290,280),(1660,280),(1660,1080),(1290,1080)],(1478,440),(1455,965),12.2,11.4)
P['shin']=kes(KB,[(1700,570),(2020,570),(2020,1250),(1700,1250)],(1868,690),(1856,1140),12.0,10.0)
P['foot']=kes(KB,[(2050,930),(2530,930),(2530,1320),(2050,1320)],(2184,1040),None,12.4)
P['chest']=kes(GV,g((970,100),(1380,100),(1380,710),(970,710)),g1(1195,560),None,10.4*q)
P['abdomen']=kes(GV,g((1770,215),(2140,215),(2140,670),(1770,670)),g1(1965,480),None,10.8*q)
P['core']=kes(GV,g((220,905),(545,905),(545,1200),(500,1340),(270,1340),(220,1200)),g1(385,1000),None,11.6*q)
P['kuyruk']=kes(GV,g((940,810),(1320,810),(1320,1515),(940,1515)),g1(1185,835),g1(1140,1490),7.8*q,yon='sag');P['f_kuyruk']=koyu(P['kuyruk'],.58)
P['balta']=kes(GV,g((1820,880),(2110,880),(2110,1430),(1820,1430)),g1(1965,925),g1(1960,1410),11.4*q,yon='sag')
# --- yüz: arkadaki rasta demeti ayrı (fizikli), öndeki iki tutam başta kalır
for ad,(ox,oy) in dict(head=(0,0),h_kiz=(968,0),h_aci=(0,966),h_gul=(968,966)).items():
    P[ad]=kes(YZ,[((x+ox)*z,(y+oy)*z) for x,y in[(262,255),(330,120),(480,60),(640,80),(720,170),(790,300),(790,640),(735,705),(640,690),(600,650),(578,700),(520,712),(560,790),(585,860),(550,882),(522,832),(500,795),(470,797),(425,725),(365,640),(335,560),(318,480),(300,345),(262,330),(236,300)]],((470+ox)*z,(690+oy)*z),None,15.0*z)
R_=[(236,262),(285,262),(292,330),(335,350),(338,470),(328,575),(272,640),(235,720),(190,870),(120,870),(95,740),(110,420)]
P['rasta']=kes(YZ,[(x*z,y*z) for x,y in R_],(262*z,300*z),(185*z,770*z),15.0*z,yon='sag')
# --- yelkovan: işlemeli pirinç saat ibresi
S=12;H_=N*S;m=np.zeros((H_,H_),'uint8');c0=C*S
def pl(a,v=255):cv2.fillPoly(m,[np.array([(x*S+c0,y*S+c0) for x,y in a],int)],v,lineType=cv2.LINE_AA)
def ay(f):return [(x,y) for x,y in f]+[(x,-y) for x,y in f[::-1]]
pl(ay([(-13,.0),(-11,1.6),(-8,1.3),(-5,1.1),(6,1.1),(8,3.2),(11,1.3),(26,1.25),(29,2.6),(32,1.3),(38,1.6)]))
for cx,r,r2 in((16,4.6,2.9),(-14.5,2.8,1.3)):cv2.circle(m,(int(cx*S+c0),c0),int(r*S),255,-1,cv2.LINE_AA);cv2.circle(m,(int(cx*S+c0),c0),int(r2*S),0,-1,cv2.LINE_AA)
u=np.linspace(0,1,60);pl(ay(list(zip(36+40*u,5.6*np.sin(np.pi*u**.62)*(1-u*.35)))));pl(ay(list(zip(41+17*u,2.3*np.sin(np.pi*u**.7)))),0)
pl(ay([(40,.55),(60,.55)]))
for s in(-1,1):
    t=np.linspace(-.4,3.9,50);a=[(35+3.6*math.cos(k)*(1-i/90),s*(4.2+3.0*math.sin(k)*(1-i/90))) for i,k in enumerate(t)];cv2.polylines(m,[np.array([(x*S+c0,y*S+c0) for x,y in a],int)],False,255,int(1.1*S),cv2.LINE_AA)
d=cv2.distanceTransform((m>127).astype('u1'),cv2.DIST_L2,5);d=np.minimum(d/(1.2*S),1);h=cv2.GaussianBlur(np.sqrt(1-(1-d)**2),(0,0),2.2)*13;gx,gy=np.gradient(h,axis=1),np.gradient(h,axis=0);nz=1/np.sqrt(1+gx**2+gy**2);li=np.clip((-gx*-.45-gy*-.72)*nz*-1*-1+nz*.55,0,1.4);sp=np.clip(li,0,1)**7;col=np.array([176,132,62])*(.28+.92*li)[...,None]+np.array([255,236,180])*sp[...,None]*.85;o=np.dstack([col.clip(0,255),m]).astype('f4');P['weapon']=cv2.resize(o,(N*Z,N*Z),interpolation=cv2.INTER_AREA)
for k in list(P):
    if k not in('weapon','balta') and not k.startswith('f_'):P[k]=ton(P[k],(1.12,1.1,1.1),.96)
for k in('thigh','shin','foot','core'):P[k]=ton(P[k],(1.25,1.22,1.2),.9)
for k in('nupper','nfore','acik','thigh','shin','foot'):P['f_'+k]=koyu(P[k])
paketle(P,'vakit','/home/claude/kadim-yarik/public/assets/hd/vakit.webp')
