from kes import *
U='/mnt/user-data/uploads/';YZ=yesil(U+'2ce613c5-image.jpg');KB=yesil(U+'2c6819f1-image.jpg');GV=yesil(U+'88040572-image.jpg');q=2496/2352;P={}
g=lambda *a:[(x*q,y*q) for x,y in a];g1=lambda x,y:(x*q,y*q)
def daire(cx,cy,r,ry=None,a0=0,a1=2*math.pi,n=30):return [(cx+r*math.cos(t),cy+(ry or r)*math.sin(t)) for t in np.linspace(a0,a1,n)]
koyu=lambda o,f=.72:ton(o,(f,f,f*1.05))
# --- kol
P['nupper']=kes(KB,[(150,470),(195,430),(200,300),(245,250),(300,228),(345,246),(385,300),(408,360),(417,440),(420,640),(385,700),(368,770),(350,815),(300,845),(240,840),(190,800),(160,720)],(322,352),(275,755),12.0,12.2)
kol=lambda dx,alt:kes(KB,[(520+dx,560),(560+dx,515),(640+dx,500),(720+dx,520),(760+dx,570),(790+dx,820),(800+dx,1040)]+[(x+dx,y) for x,y in alt]+[(540+dx,1040),(530+dx,820)],(640+dx,600),(690+dx,1040),12.6,12.2)
P['nfore']=kol(0,[(830,1060),(830,1120),(780,1180),(640,1180),(620,1070)]);P['acik']=kol(362,[(870,1060),(870,1150),(830,1280),(620,1280),(620,1070)])
P['f_nupper']=koyu(kes(KB,[(520,250),(800,250),(800,560),(745,700),(735,770),(690,805),(620,812),(560,780),(525,700)],(685,345),(632,735),12.0,12.0))
# --- bacak
P['thigh']=kes(KB,None if 0 else [(1255,320),(1595,320),(1595,1180),(1255,1180)],(1425,440),(1412,1080),13.4,13.4)
P['shin']=kes(KB,[(1665,445),(1965,445),(1965,1160),(1665,1160)],(1822,525),(1800,1090),12.6,12.1)
P['foot']=kes(KB,[(1945,800),(2455,800),(2455,1240),(1945,1240)],(2105,915),None,14.4)
# --- gövde: askı kemer dokusundan göğse işlenir
T=GV.copy();h,w=T.shape[:2];src=T[int(432*q):int(494*q),int(1775*q):int(1935*q),:3];src=np.concatenate([src,src[:,::-1]]*2,1).astype('f4');src*=np.clip(1.08-.35*np.abs(np.linspace(-1,1,src.shape[0]))**3,0,2)[:,None,None]
a=np.array(g1(1010,722));b=np.array(g1(1392,318));u=(b-a)/np.hypot(*(b-a));v=np.array([-u[1],u[0]])*15*q;H=cv2.getPerspectiveTransform(np.float32([[0,0],[src.shape[1],0],[src.shape[1],src.shape[0]],[0,src.shape[0]]]),np.float32([a-v,b-v,b+v,a+v]));sr=cv2.warpPerspective(src,H,(w,h),flags=cv2.INTER_AREA);m=cv2.warpPerspective(np.full(src.shape[:2],255,'f4'),H,(w,h))
go=cv2.GaussianBlur(np.roll(m,(9,5),(0,1)),(0,0),7)/255*.6;gmask=T[...,3:]/255.;T=T.astype('f4');T[...,:3]*=1-go[...,None];k=(m/255.)[...,None]*gmask;T[...,:3]=T[...,:3]*(1-k)+sr*k;T=T.clip(0,255).astype('uint8')
P['chest']=kes(T,g((885,330),(925,240),(1030,195),(1030,150),(1090,95),(1300,120),(1310,150),(1340,140),(1420,190),(1430,400),(1425,620),(1395,690),(1300,725),(1100,722),(1010,690),(950,600),(935,470),(890,420)),g1(1135,535),None,10*q)
P['abdomen']=kes(GV,g((1735,350),(1760,268),(1870,262),(2130,262),(2175,300),(2170,425),(2285,500),(2285,560),(2180,548),(2175,640),(2080,690),(1880,690),(1715,640)),g1(1950,475),None,11.4*q)
yy=(np.arange(N*Z)/Z-C)[:,None];P['abdomen'][...,3]*=np.clip((12-yy)/6,0,1)
P['core']=kes(GV,g((165,1040),(610,1040),(615,1470),(165,1470)),g1(392,1140),None,13.2*q)
P['kuyruk']=kes(GV,g((1035,905),(1075,890),(1310,895),(1310,1510),(965,1510)),g1(1185,905),g1(1140,1500),9.6*q,yon='sag')
P['f_kuyruk']=koyu(P['kuyruk'],.62)
P['canta']=kes(GV,g((1770,925),(1870,925),(1870,985),(2065,1015),(2065,1075),(2100,935),(2185,935),(2130,1420),(1730,1420),(1730,1100)),g1(1935,985),None,13.6*q)
# --- yüzler
gr=cv2.cvtColor(YZ[...,:3],cv2.COLOR_RGB2GRAY);kul=gr[605:785,165:285]
for ad,x0 in dict(head=0,h_kiz=640,h_aci=1260,h_gul=1880).items():
    r=cv2.matchTemplate(gr[540:860,x0+60:x0+420],kul,cv2.TM_CCOEFF_NORMED);_,s,_,lo=cv2.minMaxLoc(r);dx,dy=lo[0]+x0+60-165,lo[1]+540-605;print(ad,round(s,3),dx,dy)
    P[ad]=kes(YZ,[(x+dx,y+dy) for x,y in[(60,300),(640,300),(640,1090),(440,1090),(425,1000),(400,1040),(340,1055),(280,1040),(235,990),(205,900),(190,820),(60,700)]],(340+dx,975+dy),None,18.6)
# --- ton
for k in list(P):
    if k in('nupper','nfore','acik','f_nupper','chest','abdomen','kuyruk','f_kuyruk'):P[k]=ton(P[k],(1.16,1.16,1.20),.92)
    elif k in('thigh','core'):P[k]=ton(P[k],(1.35,1.35,1.42),.88)
    elif k in('shin','foot','canta'):P[k]=ton(P[k],(1.22,1.18,1.15),.93)
    else:P[k]=ton(P[k],(1.07,1.06,1.07),.96)
for a,b in(('nfore','f_nfore'),('acik','f_acik'),('thigh','f_thigh'),('shin','f_shin'),('foot','f_foot')):P[b]=koyu(P[a])
b=bos();b[C*Z:C*Z+Z,C*Z:C*Z+Z,3]=12;P['weapon']=b
paketle(P,'zemheri','/home/claude/kadim-yarik/public/assets/hd/zemheri.webp')
