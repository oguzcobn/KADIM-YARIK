# KADİM YARIK logosu: özgün harfler, tamamen vektör (SVG)
import math,random,sys
from shapely.geometry import Polygon,LineString,Point
from shapely.ops import unary_union
rn=random.Random(11);S=4.0
G={ # harf: (genişlik, dış, [delikler])  yükseklik 100
'K':(96,[(-8,0),(24,0),(24,35),(55,0),(90,0),(48,46),(97,100),(63,100),(33,63),(24,72),(24,90),(14,100),(0,100),(0,13)],[]),
'A':(101,[(36,0),(66,0),(104,100),(75,100),(67.5,80),(33.5,80),(26,100),(-3,100)],[[(50.5,30),(41,60),(60,60)]]),
'D':(91,[(-8,0),(60,0),(91,28),(91,72),(62,100),(0,100),(0,13)],[[(24,22),(24,78),(51,78),(66,64),(66,36),(51,22)]]),
'I':(34,[(-8,0),(34,0),(34,90),(24,100),(0,100),(0,13)],[]),
'M':(112,[(-8,0),(25,0),(56,47),(87,0),(112,0),(112,90),(102,100),(87,100),(87,42),(62,80),(50,80),(24,41),(24,90),(14,100),(0,100),(0,13)],[]),
'Y':(94,[(-6,0),(25,0),(47,37),(69,0),(100,0),(59.5,62),(59.5,90),(49.5,100),(35,100),(35,62)],[]),
'R':(92,[(-8,0),(64,0),(88,20),(88,49),(68,65),(95,100),(63,100),(40,69),(24,69),(24,90),(14,100),(0,100),(0,13)],[[(24,21),(24,49),(55,49),(64,42),(64,28),(55,21)]]),
'O':(90,[(28,0),(62,0),(90,28),(90,72),(62,100),(28,100),(0,72),(0,28)],[[(38,20),(22,36),(22,64),(38,80),(52,80),(68,64),(68,36),(52,20)]]),
'Ç':(80,[(28,0),(80,0),(72,21),(38,21),(22,37),(22,63),(38,79),(80,79),(72,100),(54,100),(44,122),(28,122),(35,100),(28,100),(0,72),(0,28)],[]),
'L':(70,[(-8,0),(22,0),(22,79),(72,79),(64,100),(0,100),(0,13)],[]),
'U':(88,[(-8,0),(22,0),(22,66),(34,79),(54,79),(66,66),(66,0),(88,0),(88,72),(62,100),(28,100),(0,72),(0,13)],[]),
'E':(74,[(-8,0),(76,0),(68,20),(22,20),(22,40),(66,40),(58,59),(22,59),(22,80),(76,80),(68,100),(0,100),(0,13)],[]),
'V':(94,[(-6,0),(22,0),(47,66),(72,0),(100,0),(61,100),(33,100)],[]),
'N':(92,[(-8,0),(22,0),(68,62),(68,0),(92,0),(92,100),(70,100),(22,36),(22,90),(12,100),(0,100),(0,13)],[]),
}
def yon(p):return sum(p[i][0]*p[(i+1)%len(p)][1]-p[(i+1)%len(p)][0]*p[i][1] for i in range(len(p)))
def duz(p,ccw):return p if (yon(p)>0)==ccw else p[::-1]
def ice(p,d): # gönyeli içe kaydırma (dış: pozitif yön)
    o=[];n=len(p)
    for i in range(n):
        a,b,c=p[i-1],p[i],p[(i+1)%n];u=(b[0]-a[0],b[1]-a[1]);v=(c[0]-b[0],c[1]-b[1]);lu=math.hypot(*u);lv=math.hypot(*v);nu=(-u[1]/lu,u[0]/lu);nv=(-v[1]/lv,v[0]/lv);k=1+nu[0]*nv[0]+nu[1]*nv[1];k=max(k,.32);o.append((b[0]+(nu[0]+nv[0])*d/k,b[1]+(nu[1]+nv[1])*d/k))
    return o
P=lambda p:'M'+'L'.join('%.2f %.2f'%q for q in p)+'Z'
def karis(a,b,t):return tuple(a[i]+(b[i]-a[i])*t for i in range(3))
hx=lambda c:'#%02x%02x%02x'%tuple(max(0,min(255,int(v))) for v in c)
# yerleşim
def satir(yazi,x,y,s,ara):
    o=[]
    for h in yazi:
        w,d,del_=G[h];o.append((h,x,y,s,[duz([(x+a*s,y+b*s) for a,b in q],i==0) for i,q in enumerate([d]+del_)]));x+=(w+ara)*s
    return o,x-ara*s
k1,e1=satir('KADIM',0,0,S,13);k2,e2=satir('YARIK',0,0,S,13)
ix=k1[3][1]+17*S;ix2=k2[3][1]+17*S
k1,_=satir('KADIM',0,0,S,13);k2,_=satir('YARIK',ix-ix2,124*S,S,13);YX=ix;sx=(max(p[0] for p in k1[4][4][0])-k2[4][1])/(97*S);k2[4]=k2[4][:4]+([[(k2[4][1]+(a-k2[4][1])*sx,b) for a,b in q] for q in k2[4][4]],) # I ile İ aynı eksende
# yarık: tek çatlak, İ'nin noktasından YARIK'ın altına
def yarik():
    ys=[-46,-26,-10,8,26,44,62,80,98,112,126,142,160,178,196,212,226,232,238,243];w=[0,1.6,2.6,2.2,3.2,2.4,3.4,2.8,3.8,6,10.5,12.5,11.5,13.4,12,11.6,8.4,5,2.4,0];sap=[2,-2,3,-3,3.4,-3.6,3,-3.4,3,-3.2,1.4,-1.8,2,-2,1.8,-1.6,1,-1,.6,-1]
    L=[(YX+(sap[i]-w[i])*S+rn.uniform(-1,1)*S*.7,ys[i]*S) for i in range(len(ys))];R_=[(YX+(sap[i]+w[i])*S+rn.uniform(-1,1)*S*.7,(ys[i]+rn.uniform(-2.4,2.4)*(0<i<len(ys)-1))*S) for i in range(len(ys))];return L+R_[::-1][1:-1]
YR=yarik();YP=Polygon(YR).buffer(0)
def isik(x,y):# yarığın ışığı
    d=max(0,abs(x-YX)-6*S)/S;return math.exp(-d/52)
def yaz(harfler,alt=False):
    out=[];der=(0,11*S*.9)
    for h,x,y,s,yol in harfler:
        # derinlik
        for q in yol:
            n=len(q)
            for i in range(n):
                a,b=q[i],q[(i+1)%n];nx,ny=(b[1]-a[1]),-(b[0]-a[0]);l=math.hypot(nx,ny);nx/=l;ny/=l
                if ny>-.05: # aşağı ya da yana bakan yan yüz
                    t=isik((a[0]+b[0])/2,0);yk=1 if (YX-(a[0]+b[0])/2)*nx>0 else .25;c=karis((16,18,30),(96,56,210),.85*t*yk*(.35+.65*abs(nx)));c2=karis((7,8,15),(40,22,110),.7*t*yk);gid='d%d'%yaz.n;yaz.n+=1
                    yaz.defs.append(f'<linearGradient id="{gid}" gradientUnits="userSpaceOnUse" x1="0" y1="{min(a[1],b[1]):.1f}" x2="0" y2="{max(a[1],b[1])+der[1]:.1f}"><stop offset="0" stop-color="{hx(c)}"/><stop offset="1" stop-color="{hx(c2)}"/></linearGradient>')
                    out.append((max(a[1],b[1]),f'<path d="{P([a,b,(b[0],b[1]+der[1]),(a[0],a[1]+der[1])])}" fill="url(#{gid})" stroke="{hx(c2)}" stroke-width=".8"/>'))
    out=[o for _,o in sorted(out,key=lambda t:-t[0])]
    for h,x,y,s,yol in harfler:
        cid='c%d'%yaz.n;yaz.n+=1;yaz.defs.append(f'<clipPath id="{cid}"><path clip-rule="evenodd" d="{"".join(P(q) for q in yol)}"/></clipPath>')
        d0=''.join(P(q) for q in yol);out.append(f'<path d="{d0}" fill="#0b0d18" stroke="#05060c" stroke-width="{1.6*S:.1f}" stroke-linejoin="miter"/>');out.append(f'<g clip-path="url(#{cid})">')
        b1,b2=1.5*S,6.4*S
        for q in yol:
            i1,i2=ice(q,b1),ice(q,b2);n=len(q)
            for i in range(n):
                a,b=q[i],q[(i+1)%n];ex,ey=b[0]-a[0],b[1]-a[1];l=math.hypot(ex,ey);nx,ny=ey/l,-ex/l;mx=(a[0]+b[0])/2
                gun=max(0,(-nx*.5-ny*.86));t=isik(mx,0);yk=max(0,nx*(1 if YX>mx else -1));ort=.5+.5*(-ny)
                c=karis((30,33,46),(255,236,196),gun**.85*.95);c=karis(c,(86,92,116),.32*(1-gun)*abs(nx));vc=karis((120,70,255),(96,226,255),min(1,t*1.15));c=karis(c,vc,min(.95,t*yk*1.05+.16*t*(ny>0)))
                kc=karis(c,(255,255,255),.28+.35*gun);kd=karis(c,(6,7,14),.34)
                gid='f%d'%yaz.n;yaz.n+=1;yaz.defs.append(f'<linearGradient id="{gid}" gradientUnits="userSpaceOnUse" x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}"><stop offset="0" stop-color="{hx(karis(c,(255,255,255),.16))}"/><stop offset=".55" stop-color="{hx(c)}"/><stop offset="1" stop-color="{hx(kd)}"/></linearGradient>')
                out.append(f'<path d="{P([a,b,i1[(i+1)%n],i1[i]])}" fill="{hx(kc)}"/><path d="{P([i1[i],i1[(i+1)%n],i2[(i+1)%n],i2[i]])}" fill="url(#{gid})" stroke="{hx(c)}" stroke-width=".5"/>')
        yy=''.join(P(ice(q,b2)) for q in yol);out.append(f'<path fill-rule="evenodd" d="{yy}" fill="url(#yuz{2 if alt else 1})" stroke="#0a0c16" stroke-opacity=".55" stroke-width="1.6"/>')
        fid='y%d'%yaz.n;yaz.n+=1;yaz.defs.append(f'<clipPath id="{fid}"><path clip-rule="evenodd" d="{yy}"/></clipPath>');out.append(f'<g clip-path="url(#{fid})">')
        bb=Polygon(yol[0]).bounds
        for _ in range(int(34*(bb[2]-bb[0])/(90*S))+6): # fırça ve çizik
            X=rn.uniform(bb[0]-40,bb[2]);Y=rn.uniform(bb[1],bb[3]);L=rn.uniform(14,86);o=rn.uniform(.05,.2);out.append(f'<path d="M{X:.1f} {Y:.1f}l{L:.1f} {-L*.42+rn.uniform(-3,3):.1f}" stroke="{"#fff" if rn.random()<.6 else "#05060c"}" stroke-opacity="{o:.2f}" stroke-width="{rn.uniform(.5,2.2):.1f}"/>')
        out.append(f'<rect x="{bb[0]:.0f}" y="{bb[1]:.0f}" width="{bb[2]-bb[0]:.0f}" height="{bb[3]-bb[1]:.0f}" fill="url(#isikyuz)"/></g></g>')
        for q in yol[:1]:
            for _ in range(3 if h!='I' else 1):
                i=rn.randrange(len(q));a,b=q[i],q[(i+1)%len(q)];l=math.hypot(b[0]-a[0],b[1]-a[1])
                if l<30*S:continue
                t=rn.uniform(.2,.8);ux,uy=(b[0]-a[0])/l,(b[1]-a[1])/l;nx,ny=-uy,ux;g=rn.uniform(2.2,5)*S;de=rn.uniform(1.8,4.6)*S;c0=(a[0]+ux*l*t,a[1]+uy*l*t);p=[(c0[0]-ux*g-nx*2,c0[1]-uy*g-ny*2),(c0[0]-ux*g*.3+nx*de,c0[1]-uy*g*.3+ny*de),(c0[0]+ux*g*.35+nx*de*.55,c0[1]+uy*g*.35+ny*de*.55),(c0[0]+ux*g-nx*2,c0[1]+uy*g-ny*2)]
                out.append(f'<path d="{P(p)}" fill="#0c0e19"/><path d="M{p[1][0]:.1f} {p[1][1]:.1f}L{p[2][0]:.1f} {p[2][1]:.1f}L{p[3][0]:.1f} {p[3][1]:.1f}" fill="none" stroke="#e8e4da" stroke-opacity=".6" stroke-width="1.8"/>')
        # kenardan kopmuş kıymıklar
    return ''.join(out)
yaz.n=0;yaz.defs=[]
def catlak(x,y,yn,uz,k=3):
    p=[(x,y)];a=yn
    while uz>0:
        L=rn.uniform(7,17)*S*.8;a=yn+rn.uniform(-.75,.75);p.append((p[-1][0]+math.cos(a)*L,p[-1][1]+math.sin(a)*L));uz-=L
    n=len(p);L=[(q[0],q[1]-k*S*.32*(1-i/(n-1))) for i,q in enumerate(p)];R_=[(q[0],q[1]+k*S*.32*(1-i/(n-1))) for i,q in enumerate(p)];return L+R_[::-1][1:]
body1=yaz(k1);body2=yaz([k for i,k in enumerate(k2) if i!=3],True)
# çatlaklar yalnız harflerin içinde
hep=[Polygon(k[4][0],k[4][1:]).buffer(0) for k in k1+[k for i,k in enumerate(k2) if i!=3]];U=unary_union(hep);CT=[]
for y,yn,uz in((14,0.1,34),(58,-.2,52),(88,.2,60),(150,-.12,46),(196,.2,64),(30,math.pi+.1,44),(74,math.pi-.18,64),(142,math.pi+.2,44),(182,math.pi-.1,66),(214,math.pi+.1,40)):
    s_=1 if math.cos(yn)>0 else -1;c=Polygon(catlak(YX+s_*9*S,y*S,yn,uz*S,3.2)).buffer(0).intersection(U)
    for g in (c.geoms if hasattr(c,'geoms') else [c]):
        if g.geom_type=='Polygon' and g.area>6:CT.append(list(g.exterior.coords)[:-1])
cat=''.join(P(c) for c in CT)
# İ gövdesi ikiye yarılır; nokta: kandil ışığı
nokta=(YX,-27*S);r=11.5*S;yil=lambda r,k:'M'+' '.join(('' if i==0 else '')+(f'{nokta[0]+r*math.sin(i*math.pi/2):.1f} {nokta[1]-r*1.28*math.cos(i*math.pi/2):.1f}' if i==0 else f'Q{nokta[0]+r*k*math.sin((i-.5)*math.pi/2):.1f} {nokta[1]-r*k*math.cos((i-.5)*math.pi/2):.1f} {nokta[0]+r*math.sin(i*math.pi/2):.1f} {nokta[1]-r*1.28*math.cos(i*math.pi/2):.1f}') for i in range(5))+'Z'
el=lambda r:P([(nokta[0],nokta[1]-r*1.15),(nokta[0]+r*.8,nokta[1]),(nokta[0],nokta[1]+r*1.15),(nokta[0]-r*.8,nokta[1])])
# havada kıymıklar
ky=''
for i in range(46):
    s_=rn.choice((-1,1));u=rn.random();X=YX+s_*(5+rn.expovariate(1/15))*S*(1.0);Y=rn.uniform(-44,262)*S;z=rn.uniform(.7,3.4)*S*(1 if abs(X-YX)<30*S else .6);a=rn.uniform(0,6.28);q=[(X+math.cos(a+j*2.1+rn.uniform(-.4,.4))*z*rn.uniform(.5,1.2),Y+math.sin(a+j*2.1)*z*rn.uniform(.5,1.2)) for j in range(3)]
    if Polygon(q).intersects(U) and rn.random()<.75:continue
    t=isik(X,0);ky+=f'<path d="{P(q)}" fill="{hx(karis((40,40,66),(190,214,255),t*rn.uniform(.3,1)))}" stroke="#a98bff" stroke-opacity=".7" stroke-width="1"/>'
ic=YP.buffer(-3.4*S);icp=''.join(P(list(g.exterior.coords)[:-1]) for g in (ic.geoms if hasattr(ic,'geoms') else [ic]) if g.area>200)
dm=''
for _ in range(16):
    y=rn.uniform(120,214)*S;x=YX+rn.uniform(-7,7)*S;p=[(x,y)]
    for _ in range(rn.randint(3,6)):p.append((p[-1][0]+rn.uniform(-3.4,3.4)*S,p[-1][1]+rn.uniform(5,11)*S))
    dm+='<path d="M'+'L'.join('%.1f %.1f'%q for q in p)+f'" fill="none" stroke="{rn.choice(["#4a2bff","#2f9dff","#9a6bff"])}" stroke-opacity="{rn.uniform(.35,.8):.2f}" stroke-width="{rn.uniform(1.6,4.4):.1f}"/>'
# alt satır: ÇOKLU EVREN
def kucuk(t,y,s,ara,sol,sag):
    w=0
    for h in t:w+=(G[h][0]+ara)*s if h!=' ' else 60*s
    w-=ara*s;x=(sol+sag)/2-w/2;x0=x;d=''
    for h in t:
        if h==' ':x+=60*s;continue
        gw,o,de=G[h];d+=''.join(P([(x+a*s,y+b*s) for a,b in q]) for q in [o]+de);x+=(gw+ara)*s
    return d,x0,x-ara*s
bx=[g.bounds for g in hep];SOL=min(b[0] for b in bx);SAG=max(b[2] for b in bx);ALT=248*S
dk,ax,bx2=kucuk('ÇOKLU EVREN',ALT,.27*S,46,SOL,SAG);cy=ALT+13.5*S
cizgi=''.join(f'<path d="{P(p)}" fill="url(#{g})"/>' for p,g in(([(SOL,cy),(ax-14*S,cy-1.3*S),(ax-9*S,cy),(ax-14*S,cy+1.3*S)],'cz1'),([(SAG,cy),(bx2+14*S,cy-1.3*S),(bx2+9*S,cy),(bx2+14*S,cy+1.3*S)],'cz2')))
M_=34*S;VB=(SOL-M_,-62*S,SAG-SOL+2*M_,(248+27+62+10)*S)
def svg(alt=True,zemin=''):
    h=VB[3] if alt else VB[3]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="{VB[0]:.0f} {VB[1]:.0f} {VB[2]:.0f} {h:.0f}" role="img" aria-label="Kadim Yarık: Çoklu Evren"><title>Kadim Yarık: Çoklu Evren</title><defs>
<linearGradient id="yuz1" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="{16*S}" y2="{100*S}"><stop offset="0" stop-color="#f4f1ea"/><stop offset=".3" stop-color="#b9bccb"/><stop offset=".49" stop-color="#6b7088"/><stop offset=".53" stop-color="#2c3045"/><stop offset=".74" stop-color="#5a6079"/><stop offset="1" stop-color="#aeb3c6"/></linearGradient>
<linearGradient id="yuz2" gradientUnits="userSpaceOnUse" x1="0" y1="{124*S}" x2="{16*S}" y2="{224*S}"><stop offset="0" stop-color="#e9e8ee"/><stop offset=".28" stop-color="#a7abbf"/><stop offset=".47" stop-color="#5a5f78"/><stop offset=".52" stop-color="#23273b"/><stop offset=".76" stop-color="#4d526d"/><stop offset="1" stop-color="#9ea4bd"/></linearGradient>
<linearGradient id="isikyuz" gradientUnits="userSpaceOnUse" x1="{YX-120*S}" y1="0" x2="{YX+120*S}" y2="0"><stop offset="0" stop-color="#7a4dff" stop-opacity="0"/><stop offset=".3" stop-color="#7a4dff" stop-opacity=".2"/><stop offset=".46" stop-color="#58b8ff" stop-opacity=".4"/><stop offset=".54" stop-color="#58b8ff" stop-opacity=".4"/><stop offset=".7" stop-color="#7a4dff" stop-opacity=".2"/><stop offset="1" stop-color="#7a4dff" stop-opacity="0"/></linearGradient>
<linearGradient id="yr" gradientUnits="userSpaceOnUse" x1="0" y1="{-46*S}" x2="0" y2="{292*S}"><stop offset="0" stop-color="#fff"/><stop offset=".3" stop-color="#c9f6ff"/><stop offset=".62" stop-color="#fff"/><stop offset=".85" stop-color="#b79bff"/><stop offset="1" stop-color="#6d3bff"/></linearGradient>
<radialGradient id="hl" gradientUnits="userSpaceOnUse" cx="0" cy="0" r="1" gradientTransform="translate({YX:.1f} {128*S}) scale({92*S} {176*S})"><stop offset="0" stop-color="#8f7bff" stop-opacity=".78"/><stop offset=".35" stop-color="#6a3dff" stop-opacity=".38"/><stop offset="1" stop-color="#3a1bd0" stop-opacity="0"/></radialGradient>
<radialGradient id="nk" gradientUnits="userSpaceOnUse" cx="{nokta[0]:.1f}" cy="{nokta[1]:.1f}" r="{30*S}"><stop offset="0" stop-color="#ffe9b0" stop-opacity=".95"/><stop offset=".25" stop-color="#ffb347" stop-opacity=".5"/><stop offset="1" stop-color="#ff7a1a" stop-opacity="0"/></radialGradient>
<linearGradient id="alt" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff6df"/><stop offset=".55" stop-color="#e6c48a"/><stop offset="1" stop-color="#a97c45"/></linearGradient>
<linearGradient id="cz1" gradientUnits="userSpaceOnUse" x1="{SOL:.0f}" y1="0" x2="{ax:.0f}" y2="0"><stop offset="0" stop-color="#e6c48a" stop-opacity="0"/><stop offset="1" stop-color="#f7dfae"/></linearGradient><linearGradient id="cz2" gradientUnits="userSpaceOnUse" x1="{SAG:.0f}" y1="0" x2="{bx2:.0f}" y2="0"><stop offset="0" stop-color="#e6c48a" stop-opacity="0"/><stop offset="1" stop-color="#f7dfae"/></linearGradient>
<filter id="b1" x="-200%" y="-20%" width="500%" height="140%"><feGaussianBlur stdDeviation="{7*S}"/></filter><filter id="b2" x="-200%" y="-20%" width="500%" height="140%"><feGaussianBlur stdDeviation="{2.4*S}"/></filter><filter id="b3" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="{.9*S}"/></filter><filter id="b4"><feGaussianBlur stdDeviation="1.1"/></filter><filter id="go" x="-10%" y="-10%" width="120%" height="130%"><feGaussianBlur stdDeviation="{3.4*S}"/></filter>
{"".join(yaz.defs)}</defs>{zemin}
<ellipse cx="{YX:.0f}" cy="{128*S}" rx="{92*S}" ry="{176*S}" fill="url(#hl)"/>
<g filter="url(#go)" opacity=".75"><path d="{"".join(P([(a,b+13*S) for a,b in q]) for k in k1+[k for i,k in enumerate(k2) if i!=3] for q in k[4])}" fill="#020309" fill-rule="evenodd"/></g>
<path d="{P(YR)}" fill="#7b46ff" stroke="#7b46ff" stroke-width="{8*S}" filter="url(#b1)" opacity=".9"/>
{body2}{body1}
<path d="{cat}" fill="#7a5cff" stroke="#8d6bff" stroke-width="{1.6*S:.1f}" filter="url(#b3)" opacity=".95"/><path d="{cat}" fill="#e6fbff"/>
<path d="{P(YR)}" fill="#56ccff" stroke="#6a8bff" stroke-width="{3.6*S}" filter="url(#b2)"/><path d="{P(YR)}" fill="#1a0d52" stroke="#7b4dff" stroke-width="{2.6*S}" stroke-linejoin="miter"/><path d="{P(YR)}" fill="url(#yr)" stroke="#a6ecff" stroke-width="{.9*S}"/>
<clipPath id="yc"><path d="{P(list(YP.intersection(Polygon([(-9e3,104*S),(9e3,104*S),(9e3,9e3),(-9e3,9e3)])).exterior.coords)[:-1])}"/></clipPath><linearGradient id="ygm" gradientUnits="userSpaceOnUse" x1="0" y1="{100*S}" x2="0" y2="{136*S}"><stop offset="0" stop-color="#000"/><stop offset="1" stop-color="#fff"/></linearGradient><mask id="ym" maskUnits="userSpaceOnUse" x="-500" y="-500" width="4000" height="4000"><rect x="-500" y="-500" width="4000" height="4000" fill="url(#ygm)"/></mask><g clip-path="url(#yc)" mask="url(#ym)"><path d="{P(YR)}" fill="none" stroke="#3f7dff" stroke-width="{7*S}" filter="url(#b2)" opacity=".85"/><g filter="url(#b4)">{dm}</g><path d="{icp}" fill="#fff" filter="url(#b2)" opacity=".55"/></g><path d="{P(YR)}" fill="none" stroke="#d9f8ff" stroke-width="{.8*S}"/>
{ky}
<circle cx="{nokta[0]:.1f}" cy="{nokta[1]:.1f}" r="{30*S}" fill="url(#nk)"/><path d="{el(13*S)}" fill="#1b0f06" stroke="#ffcf7a" stroke-width="{1.5*S}"/><path d="{el(9.2*S)}" fill="#ffb84d"/><path d="{yil(20*S,.12)}" fill="#fff3cf"/><path d="{el(4.6*S)}" fill="#fff"/>
<path d="{dk}" fill="#04050b" fill-rule="evenodd" transform="translate(0 {1.5*S})" opacity=".8"/><path d="{dk}" fill="url(#alt)" fill-rule="evenodd"/>{cizgi}
</svg>'''
open('kadim-yarik-logo.svg','w').write(svg());print(VB,len(svg())//1024,'KB')
