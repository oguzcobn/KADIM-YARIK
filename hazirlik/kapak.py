import sys,os,numpy as np,cv2,math
from PIL import Image
sys.argv=['x'];sys.path.insert(0,'/home/claude/ky7/yk')
import onnxruntime as ort
W,H=2560,1440;U='/mnt/user-data/uploads/%s-image.jpg';SS=ort.InferenceSession(os.path.expanduser('~/.u2net/isnet-general-use.onnx'),providers=['CPUExecutionProvider'])
def maske(a):
    f='/tmp/mn/km_%s.npy'%a[1]
    if os.path.exists(f):return np.load(f)
    a=a[0];x=cv2.resize(a,(1024,1024),interpolation=cv2.INTER_AREA).astype('f4')/255-.5;m=SS.run(None,{SS.get_inputs()[0].name:x.transpose(2,0,1)[None]})[0][0,0];m=(m-m.min())/(m.max()-m.min());m=cv2.resize(m,a.shape[1::-1],interpolation=cv2.INTER_CUBIC).clip(0,1);np.save(f,m);return m
def oku(k):
    a=np.array(Image.open(U%k).convert('RGB'));h,w=a.shape[:2];q=np.zeros((h,w),'u1');P=lambda *p:cv2.fillPoly(q,[np.array(p,int)],255)
    if k=='098786be':cv2.ellipse(q,(1090,690),(62,74),-20,0,360,255,-1)
    if k=='d4e82b7f':
        z=1752/1659;P(*[(x*z,y*z) for x,y in[(866,612),(968,570),(1010,640),(1002,690),(890,700)]]);P(*[(x*z,y*z) for x,y in[(1036,1112),(1062,1108),(1086,1248),(1060,1252)]])
    if q.any():
        q2=q
        if k=='d4e82b7f': # yalnız koyu yazı pikselleri
            g=cv2.cvtColor(a,cv2.COLOR_RGB2GRAY);q2=cv2.dilate(((g<cv2.medianBlur(g,41)-14)&(q>0)).astype('u1')*255,np.ones((7,7)))
        a=cv2.inpaint(a,q2,9,cv2.INPAINT_TELEA)
        if k=='098786be':
            e=a.copy();p=np.array([(1050,640),(1096,634),(1134,664),(1136,716),(1104,750),(1064,738),(1044,696)],int);cv2.fillPoly(e,[p],(82,22,36),cv2.LINE_AA);cv2.polylines(e,[p],True,(196,150,82),5,cv2.LINE_AA)
            u=np.linspace(0,1,30);an=-.5;R=lambda x,y:(1090+(x*math.cos(an)-y*math.sin(an))*66,692+(x*math.sin(an)+y*math.cos(an))*66);ka=.15*np.sin(np.pi*u**.75);cv2.fillPoly(e,[np.array([R(a_-.5,-b_) for a_,b_ in zip(u,ka)]+[R(a_-.5,b_) for a_,b_ in zip(u[::-1],ka[::-1])],int)],(122,184,214),cv2.LINE_AA);cv2.fillPoly(e,[np.array([R(-.45,0),R(-.7,-.17),R(-.62,0),R(-.7,.17)],int)],(122,184,214),cv2.LINE_AA);cv2.circle(e,tuple(int(v) for v in R(.36,-.03)),3,(20,26,40),-1);g_=cv2.GaussianBlur(cv2.cvtColor(a,cv2.COLOR_RGB2GRAY).astype('f4'),(0,0),9)[...,None]/95;k_=cv2.GaussianBlur((np.abs(e.astype(int)-a).sum(2)>0).astype('f4'),(0,0),.8)[...,None];a=(a*(1-k_)+e*np.clip(g_,.6,1.25)*k_).clip(0,255).astype('u1')
    return a
def koy(T,k,cx,y0,hh,dx=0,kara=1.,rim=1.,ayna=False,isi=(0,0,0),kes=None):
    a=oku(k);m=maske((a,k)).astype('f4');A=a.astype('f4')
    if kes is not None:m=m*kes(*np.meshgrid(np.linspace(0,1,a.shape[1]),np.linspace(0,1,a.shape[0]))).astype('f4')
    m=np.clip((m-.3)/.5,0,1)
    if ayna:A=A[:,::-1];m=m[:,::-1]
    z=hh/a.shape[0];w=int(a.shape[1]*z);inter=cv2.INTER_AREA if z<1 else cv2.INTER_CUBIC;A=cv2.resize(A,(w,hh),interpolation=inter);m=cv2.resize(m,(w,hh),interpolation=inter).clip(0,1);X0=int(cx-w/2)
    B=np.zeros((H,W,3),'f4');M=np.zeros((H,W),'f4');sx0,sy0=max(0,-X0),max(0,-y0);ex,ey=min(w,W-X0),min(hh,H-y0);B[y0+sy0:y0+ey,X0+sx0:X0+ex]=A[sy0:ey,sx0:ex];M[y0+sy0:y0+ey,X0+sx0:X0+ex]=m[sy0:ey,sx0:ex];M=cv2.GaussianBlur(M,(0,0),.8)
    if any(isi): # alev, şimşek, ışın: ışıyarak eklenir
        L=B.max(2)/255;yk=cv2.GaussianBlur(cv2.dilate(cv2.resize(M,(W//8,H//8)),np.ones((15,15))),(0,0),5);yk=cv2.resize(yk,(W,H));kn=(B/255*np.array(isi,'f4')).sum(2)-(B/255*(1-np.array(isi,'f4'))).sum(2)*.55;g=np.clip((L-.45)*2.2,0,1)*np.clip(kn*2.4,0,1)*yk*(1-M);T=T+B*g[...,None]
    T=T*(1-.42*np.clip(cv2.GaussianBlur(np.roll(M,14,0),(0,0),34)-M*.2,0,1))[...,None]
    s=1 if cx<W/2 else -1;ic=np.clip(M-np.roll(cv2.GaussianBlur(M,(0,0),7),-s*13,1),0,1)*(M>.4);lu=B.mean(2)/255
    B=B*kara;B=B*.94+B.mean(2,keepdims=True)*.06*np.array([.8,.9,1.3]);B=B+np.array([120,150,255],'f4')*(ic*rim*(.45+.8*lu))[...,None]
    return T*(1-M[...,None])+B*M[...,None]
def gur(h,w,s,t):
    r=np.random.default_rng(t);o=np.zeros((h,w),'f4');a=1.
    for k in range(5):o+=a*cv2.resize(r.random((max(2,h//s),max(2,w//s))).astype('f4'),(w,h),interpolation=cv2.INTER_CUBIC);a*=.5;s=max(2,s//2)
    return (o-o.min())/(o.max()-o.min())
bg=np.array(Image.open('/home/claude/kadim-yarik/public/assets/hd/bg_castle.webp').convert('RGB').resize((W+260,int((W+260)*1536/2752)),Image.LANCZOS)).astype('f4');bg=bg[60:60+H,130:130+W];bg2=np.array(Image.open('/home/claude/kadim-yarik/public/assets/hd/bg_multiverse.webp').convert('RGB').resize((W,int(W*1536/2752)),Image.LANCZOS)).astype('f4')[:H]
if bg2.shape[0]<H:bg2=cv2.resize(bg2,(W,H))
Y,X=np.mgrid[0:H,0:W].astype('f4');n=gur(H,W,300,3);n2=gur(H,W,160,8)
T=bg*np.array([.62,.68,.9],'f4')
# yarık: gökten inen büyük çatlak, içinden öbür evren görünür
r=np.random.default_rng(5);ys=np.linspace(-20,H+20,34);kx=W/2+np.cumsum(r.normal(0,1,34))*0+r.uniform(-1,1,34)*46;gn=np.interp(ys,[0,240,620,1000,H],[215,190,140,80,30])*r.uniform(.72,1.15,34)
sol=np.interp(Y[:,0],ys,kx-gn);sag=np.interp(Y[:,0],ys,kx+gn*r.uniform(.8,1.15,34));dl=X-sol[:,None];dr=sag[:,None]-X;d=np.minimum(dl,dr) # içte pozitif
icer=np.clip(d/3+.5,0,1);uz=np.maximum(-d,0)
icr=cv2.resize(bg2[0:900,900:2300],(W,H))*1.25+np.array([60,40,120],'f4');icr=icr*(.42+.5*n2[...,None])+np.array([120,110,255],'f4')*(np.exp(-np.maximum(d,0)/30)*.8)[...,None]
T=T*(1-icer[...,None])+icr*icer[...,None]
T+=np.array([96,74,235],'f4')*(np.exp(-uz/190)*.55*(1-icer)*(.55+.7*n))[...,None]+np.array([120,190,255],'f4')*(np.exp(-uz/34)*.55*(1-icer))[...,None];T+=255*np.exp(-np.abs(d)/5.5)[...,None]*np.array([.86,.95,1])
# ışık demetleri
a=np.arctan2(X-W/2,np.abs(Y-430)+260);dem=np.interp(a.ravel(),np.linspace(-1.6,1.6,90),np.convolve(r.random(90),[.25,.5,.25],'same')).reshape(H,W).astype('f4');T+=np.array([110,110,255],'f4')*(np.clip(dem-.52,0,1)*1.1*np.exp(-np.abs(X-W/2)/900)*.42)[...,None]
T=koy(T,'faaaced2',1300,-20,1120,kara=1.0,rim=.35,kes=lambda x,y:1.-((x<.42)&(x>.24)&(y>.16)&(y<.30))*1.)
T=koy(T,'2b71e81d',392,-64,1200,kara=.86,rim=.55,kes=lambda x,y:np.clip((1-x)/.16,0,1)**.8)
T=koy(T,'a1874059',2190,-36,1120,kara=.92,rim=.6,isi=(.1,.5,1))
T+=np.array([40,46,104],'f4')*(gur(H,W,420,21)*np.clip((Y-300)/900,0,1)*.4)[...,None]
T=koy(T,'23e81388',905,120,1260,kara=1.03,rim=.35,isi=(1,.45,0))
T=koy(T,'9fdee178',1700,352,1150,kara=.98,rim=.5,ayna=True)
T=koy(T,'098786be',330,330,1500,kara=1.0,rim=.6)
T=koy(T,'d4e82b7f',2262,300,1500,kara=.88,rim=.5,ayna=True,kes=lambda x,y:1.-((x<.40)&(y<.27))*1.)
# alt sis, logo zemini, kıvılcım, renk
s=gur(H,W,380,31);T=T*(1-(np.clip((Y-900)/480,0,1)**1.1*.86)[...,None])+np.array([12,12,34],'f4')*(np.clip((Y-860)/420,0,1)*.7)[...,None]+np.array([84,64,170],'f4')*(np.clip((Y-960)/400,0,1)*s*.5)[...,None]
el=np.exp(-(((X-W/2)/720)**2+((Y-1130)/330)**2)**1.6);T*=(1-.66*el)[...,None]
kv=np.zeros((H,W,3),'f4')
for i in range(230):
    x=float(np.clip(W/2+r.normal(0,1)**3*330,0,W-1));y=float(r.uniform(0,H));q=r.uniform(.7,3.4);c=[(255,190,110),(170,210,255),(190,150,255)][0 if x<1000 and r.random()<.7 else int(r.integers(1,3))];L_=r.uniform(1,5)*q;an=math.atan2(y-560,x-W/2);cv2.line(kv,(int(x*8),int(y*8)),(int((x+math.cos(an)*L_)*8),int((y+math.sin(an)*L_)*8)),tuple(v*r.uniform(.4,1) for v in c),max(1,int(q*.8)),cv2.LINE_AA,3)
T+=kv+cv2.GaussianBlur(kv,(0,0),7)*2.2
par=np.clip(T-205,0,None);T+=cv2.GaussianBlur(cv2.resize(par,(W//4,H//4)),(0,0),14).repeat(4,0).repeat(4,1)*.4
v=1-.5*np.clip(np.hypot((X-W/2)/(W*.62),(Y-H*.46)/(H*.78))-.45,0,1)**1.3;T*=v[...,None];T=255*(1-np.exp(-np.maximum(T,0)/255*1.28))/(1-math.exp(-1.55));T=255*np.clip(T/255,0,1)**1.16;g=T.mean(2,keepdims=True);T=(g+(T-g)*1.12).clip(0,255)
im=Image.fromarray(T.astype('u1')).convert('RGBA');im.convert('RGB').save('kapak_yalin.png');L=Image.open('logo_2400.png');lw=1090;L=L.resize((lw,int(L.height*lw/L.width)),Image.LANCZOS);im.alpha_composite(L,(int(W/2-lw*(( 0)+.5)),H-L.height-14));im.convert('RGB').save('kapak.png')
