from kes import *
from scipy.interpolate import CubicSpline
exec(open('ebren.py').read().split('# kıvrık')[1].split('# --- kol')[0].split('\n',1)[1])
U='/mnt/user-data/uploads/';YZ=yesil(U+'083f0804-image.jpg');KB=yesil(U+'2ece0cf8-image.jpg');GV=yesil(U+'21d9341a-image.jpg');q=2496/2352;z=2048/1932;P={}
g=lambda *a:[(x*q,y*q) for x,y in a];g1=lambda x,y:(x*q,y*q);koyu=lambda o,f=.64:ton(o,(f,f,f*1.06))
P['nupper']=kes(KB,[(80,180),(520,180),(520,960),(80,960)],(375,335),(235,850),12.7,14.9)
kol=lambda dx:kes(KB,[(480+dx,430),(810+dx,430),(810+dx,700),(890+dx,1000),(890+dx,1310),(480+dx,1310)],(670+dx,560),(690+dx,1010),12.5,14.0)
P['nfore']=kol(0);P['acik']=kol(377)
P['thigh']=kes(KB,[(1260,220),(1650,220),(1650,1040),(1260,1040)],(1455,375),(1430,920),11.8,12.4)
P['shin']=kes(KB,[(1660,470),(2010,470),(2010,1190),(1660,1190)],(1880,610),(1815,1105),12.0,12.4)
P['foot']=kes(KB,[(2030,830),(2500,830),(2500,1290),(2030,1290)],(2152,935),(2098,1180),13.0)
P['chest']=kes(GV,g((1085,75),(1335,75),(1345,200),(1420,240),(1470,300),(1455,400),(1420,440),(1420,740),(1010,740),(960,520),(1030,500),(1000,440),(900,400),(835,392),(840,300),(900,230),(980,180)),g1(1215,600),None,9.2*q)
P['abdomen']=kes(GV,g((1730,440),(2200,440),(2200,600),(2180,670),(1740,670)),g1(1965,560),None,9.7*q)
P['onluk']=kes(GV,g((185,925),(625,925),(700,1200),(700,1540),(100,1540),(100,1300)),g1(405,960),None,10.0*q)
P['core']=koyu(kes(GV,g((205,925),(610,925),(600,1130),(500,1210),(330,1210),(200,1130)),g1(405,1010),None,11.4*q),.62)
P['kuyruk']=ac(GV,g((1406,925),(1335,985),(1278,1080),(1246,1180),(1206,1270),(1135,1352),(1045,1408),(955,1385),(914,1325),(926,1262)),58*q,92,10.4*q)
P['yele']=kes(GV,g((335,190),(372,240),(345,330),(330,430),(335,520),(300,560),(232,505),(180,525),(135,600),(85,585),(85,430),(170,330),(230,215)),g1(338,290),g1(150,560),10.2*q,yon='sag')
# baş: omuzlar atılır, sol kenar yele parçasıyla örtülür
for ad,(ox,oy) in dict(head=(0,0),h_kiz=(966,0),h_aci=(0,966),h_gul=(966,966)).items():
    T=YZ.copy();x0=int(ox*z)+3;T[:,:x0,3]=0;w=int(70*z);T[:,x0:x0+w,3]=(T[:,x0:x0+w,3]*np.linspace(0,1,w)[None]**1.2).astype('u1')
    P[ad]=kes(T,[((x+ox)*z,(y+oy)*z) for x,y in[(4,330),(80,200),(200,100),(420,35),(640,60),(810,100),(930,240),(955,780),(860,870),(800,850),(745,800),(735,930),(690,930),(640,800),(560,860),(420,850),(395,955),(330,950),(290,860),(220,880),(190,760),(120,700),(4,640)]],((520+ox)*z,(800+oy)*z),None,16.6*z)
# --- omuzluk: kulüp arması yerine kendi hamsi nişanımız
def balik(m,cx,cy,L,a,ren,kal=.3):
    c,s=math.cos(a),math.sin(a);R=lambda p:[(cx+(x*c-y*s)*L,cy+(x*s+y*c)*L) for x,y in p];u=np.linspace(0,1,24);gv=[(x-.5,-kal*.5*math.sin(math.pi*x**.75)) for x in u]+[(x-.5,kal*.5*math.sin(math.pi*x**.75)) for x in u[::-1]]
    for p in(gv,[(-.46,0),(-.72,-.17),(-.64,0),(-.72,.17)],[(.0,-kal*.45),(-.12,-kal*.95),(-.18,-kal*.42)]):cv2.fillPoly(m,[np.array([(x*8,y*8) for x,y in R(p)],int)],ren,cv2.LINE_AA,3)
G2=GV.copy();cx,cy=1985*q,1062*q;ka=[(1938,1000),(2035,1008),(2040,1040),(2028,1092),(1996,1140),(1950,1130),(1922,1090),(1925,1040)];M=np.zeros(G2.shape[:2],'u1');cv2.fillPoly(M,[np.array(g(*ka),int)],255,cv2.LINE_AA);yl=np.zeros(G2.shape[:2],'u1');cv2.circle(yl,(int(2000*q),int(998*q)),int(20*q),255,-1)
G2[...,:3]=cv2.inpaint(G2[...,:3].copy(),cv2.dilate(cv2.bitwise_or(M,yl),np.ones((9,9))),7,cv2.INPAINT_TELEA);E_=G2[...,:3].copy();cv2.fillPoly(E_,[np.array(g(*ka),int)],(92,24,40),cv2.LINE_AA);cv2.polylines(E_,[np.array(g(*ka),int)],True,(206,160,84),int(5*q),cv2.LINE_AA);balik(E_,cx-2,cy+4,84*q,-.62,(120,186,222));cv2.circle(E_,(int(cx+22*q),int(cy-16*q)),int(3*q),(24,30,44),-1);b=cv2.GaussianBlur(cv2.cvtColor(GV[...,:3],cv2.COLOR_RGB2GRAY).astype('f4'),(0,0),18)[...,None]/95;k=(cv2.dilate(M,np.ones((7,7)))/255.)[...,None];G2[...,:3]=(G2[...,:3]*(1-k)+E_*np.clip(b,.7,1.25)*k).clip(0,255)
P['omuz']=kes(G2,g((1845,1090),(1870,1000),(1930,905),(1990,905),(2030,930),(2075,870),(2100,980),(2170,960),(2180,1080),(2260,1220),(2260,1400),(2060,1390),(2010,1300),(1995,1240),(1930,1215),(1905,1160)),g1(1985,1060),None,13.8*q)
# --- Sürmene palası: kapaktan
K0=np.array(Image.open(U+'098786be-image.jpg').convert('RGB'));c=1664/1568;dx,dy=170*c,1170*c;KP=np.dstack([K0,np.full(K0.shape[:2],255,'u1')]);h=lambda a:[(x+dx,y+dy) for x,y in a]
el=(205,160);uc=(1100,688)
ag=[(347,133),(340,152),(318,172),(312,192),(400,262),(500,345),(600,420),(700,484),(780,522),(868,547),(884,578),(925,622),(1000,652),(1090,676),(1191,690),(1150,712),(1090,734),(1020,746),(940,742),(860,718),(780,676),(700,606),(620,540),(540,478),(460,420),(400,366),(368,340),(335,336),(322,310),(285,286),(272,268),(262,300),(256,330),(238,330),(221,300),(232,262),(262,212),(290,168),(312,138)]
to=[(24,96),(34,46),(76,35),(92,58),(138,90),(128,140),(84,104),(48,110)]
kk=lambda p:kes(KP,h(p),(el[0]+dx,el[1]+dy),(uc[0]+dx,uc[1]+dy),11.8,yon='sag')
sap=boya([(-15,-3.2),(8,-1.7),(8,2.0),(-15,.4)],(36,20,12),(92,56,32))
for i in range(9):
    m=np.zeros(sap.shape[:2],'u1');x=-13+i*2.4;cv2.line(m,(int((C+x)*Z),int((C-4)*Z)),(int((C+x+1.6)*Z),int((C+3)*Z)),255,2,cv2.LINE_AA);k=(m/255.*(sap[...,3]/255))[...,None]*.7;sap[...,:3]=sap[...,:3]*(1-k)+np.array([20,11,7])*k
P['weapon']=ton(ust(ust(sap,kk(ag)),kk(to)),(1.12,1.2,1.42),.84)
for k in list(P):
    if k in('thigh','shin','nupper'):P[k]=ton(P[k],(1.08,1.06,1.06),.96)
for k in('nupper','nfore','acik','thigh','shin','foot'):P['f_'+k]=koyu(P[k])
paketle(P,'zigana','/home/claude/kadim-yarik/public/assets/hd/zigana.webp')
# dev ruh başı
T=YZ[:int(966*z),int(966*z):].copy();a=cv2.resize(T,(760,760),interpolation=cv2.INTER_AREA).astype('f4');y,x=np.mgrid[0:760,0:760]/760.;f=np.clip((.88-y)/.2,0,1)*np.clip(x/.16,0,1);a[...,3]*=f;Image.fromarray(a.clip(0,255).astype('u1')).save('/home/claude/kadim-yarik/public/assets/hd/zigana_ruh.webp',quality=88,method=6)
