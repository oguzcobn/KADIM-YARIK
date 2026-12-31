# Parça kesicisi (kahraman ve boss): kaynak çizim → eklem merkezli parça (4 px = 1 birim) → 1x atlas (gömülü) + 2x atlas (hd)
import numpy as np,cv2,json,base64,io,math
from PIL import Image
Z=4;N=320;C=N//2
def oku(f):return np.array(Image.open(f).convert('RGB'))
def yesil(f):
    a=oku(f).astype('f4');r,g,b=a[...,0],a[...,1],a[...,2];mx=np.maximum(r,b);k=g-mx;al=np.clip(1-(k-24)/70,0,1);al=np.where(cv2.erode((al>.6).astype('uint8'),np.ones((3,3)))>0,al,al*(al>.55));a[...,1]=np.where(k>0,mx*.85+np.minimum(r,b)*.15,g);return np.dstack([a,al*255]).astype('uint8')
def kes(T,poly,j,e=None,sx=4.,sy=None,yon='asagi'):
    """çokgeni kes; j merkeze, j→e aşağı (yon='sag' ise sağa) baksın; sx: enine, sy: boyuna kaynak pikseli/birim"""
    sy=sy or sx;T=T.copy();m=np.zeros(T.shape[:2],'uint8')
    if poly is not None:
        cv2.fillPoly(m,[np.array(np.array(poly)*16,int)],255,shift=4,lineType=cv2.LINE_AA);T[...,3]=np.minimum(T[...,3],m)
    v=np.array(e,float)-j if e is not None else np.array([0,1.]);v/=np.hypot(*v);u=np.array([v[1],-v[0]]) # u: enine (sağ), v: boyuna
    if yon=='asagi':A=np.array([u*Z/sx,v*Z/sy])
    else:A=np.array([v*Z/sy,-u*Z/sx])
    M=np.float32(np.c_[A,np.array([C*Z,C*Z])-A@np.array(j,float)]);k=Z/min(sx,sy);P=T.astype('f4');P[...,:3]*=P[...,3:]/255
    if k<.8:P=cv2.GaussianBlur(P,(0,0),.42/k)
    o=cv2.warpAffine(P,M,(N*Z,N*Z),flags=cv2.INTER_CUBIC if k>1 else cv2.INTER_LINEAR);a=o[...,3:];o[...,:3]=np.where(a>1,o[...,:3]*255/np.maximum(a,1),0);return o.clip(0,255)
def ust(alt,o):
    k=o[...,3:]/255.;c=alt.copy();A=alt[...,3:]/255.;aa=k+A*(1-k);c[...,:3]=np.where(aa>0,(o[...,:3]*k+alt[...,:3]*A*(1-k))/np.maximum(aa,1e-4),0);c[...,3:]=aa*255;return c
def bos():return np.zeros((N*Z,N*Z,4),'f4')
def boya(poly,c0,c1=None):
    o=bos();m=np.zeros((N*Z,N*Z),'uint8');cv2.fillPoly(m,[np.array([(x*Z+C*Z,y*Z+C*Z) for x,y in poly],int)],255,lineType=cv2.LINE_AA);d=cv2.distanceTransform((m>127).astype('uint8'),cv2.DIST_L2,5);t=np.clip(d/(d.max()+1e-3)*1.3,0,1)[...,None];o[...,:3]=np.array(c0)*(1-t)+np.array(c1 or c0)*t;o[...,3]=m;return o
def ton(o,f,g=1.):
    o=o.copy();o[...,:3]=255*(o[...,:3]/255)**g*np.array(f);return o.clip(0,255)
def temiz(o,oran=.02):
    m=(o[...,3]>30).astype('uint8');n,lab,st,_=cv2.connectedComponentsWithStats(m);b=st[1:,4].max() if n>1 else 0
    for i in range(1,n):
        if st[i,4]<b*oran:o[cv2.dilate((lab==i).astype('uint8'),np.ones((5,5)))>0,3]=0
    return o
def paketle(P,klasor,ad,atlas='atlas.json',kalite=92):
    """P: {parça adı: görsel}. klasor: kahramanın/bossun kaynak klasörü. ad: hd dosya adı (karayel, karayel_fx...)"""
    for k in P:
        if not k.endswith('_d'):P[k]=temiz(P[k])
    for k in('loin','tasset','npaul','fpaul'):
        if k not in P:b=bos();b[C*Z:C*Z+Z,C*Z:C*Z+Z,3]=3;P[k]=b
    bb={}
    for k,o in P.items():
        ys,xs=np.where(o[...,3]>8 if k not in('loin','tasset','npaul','fpaul') else o[...,3]>0);bb[k]=(xs.min()//Z-1,ys.min()//Z-1,xs.max()//Z+2,ys.max()//Z+2)
    W=max(256,max(b[2]-b[0] for b in bb.values())+2);x=y=1;rh=0;meta={}
    for k,b in sorted(bb.items(),key=lambda t:-(t[1][3]-t[1][1])):
        w,h=b[2]-b[0],b[3]-b[1]
        if x+w+1>W:x=1;y+=rh+2;rh=0
        meta[k]=[int(v) for v in(x,y,w,h,b[0]-C,b[1]-C)];x+=w+2;rh=max(rh,h)
    H=y+rh+1;AT=np.zeros((H*2,W*2,4),'uint8')
    for k,(x,y,w,h,ox,oy) in meta.items():
        q=P[k][(oy+C)*Z:(oy+C+h)*Z,(ox+C)*Z:(ox+C+w)*Z].clip(0,255).astype('uint8');AT[y*2:(y+h)*2,x*2:(x+w)*2]=np.array(Image.fromarray(q).convert('RGBa').resize((w*2,h*2),Image.LANCZOS).convert('RGBA'))
    from ortak import PUBLIC,CIKTI
    im=Image.fromarray(AT);im.save(f'{PUBLIC}/assets/hd/{ad}.webp',quality=kalite,method=6);k1=im.convert('RGBa').resize((W,H),Image.LANCZOS).convert('RGBA');f=io.BytesIO();k1.save(f,'WEBP',quality=90,method=6)
    json.dump({'src':'data:image/webp;base64,'+base64.b64encode(f.getvalue()).decode(),'parts':meta},open(f'{klasor}/{atlas}','w'));bg=Image.new('RGBA',im.size,(120,140,170,255));bg.alpha_composite(im);bg.convert('RGB').save(f'{CIKTI}/kesim_{ad}.png');print(ad,W,H,sorted(meta),'→ bak:',f'{CIKTI}/kesim_{ad}.png')

def kutu(b,p=4):return [(b[0]-p,b[1]-p),(b[0]+b[2]+p,b[1]-p),(b[0]+b[2]+p,b[1]+b[3]+p),(b[0]-p,b[1]+b[3]+p)]
koyu=lambda o,f=.6:ton(o,(f,f,f*1.08)) # arka kol/bacak için koyu kopya
def buyuk_tuval(n=800):
    """efektler ve bosslar için: 320 birimden büyük parçalar kesilmesin"""
    global N,C;N=n;C=n//2
def kir(o,tur='genel'):
    """yeşil sızıntısını temizle"""
    r,g,b=o[...,0],o[...,1],o[...,2];o[...,1]=np.minimum(g,np.maximum(r,b)*.99);return o
def bitir_boss(P,yan):
    """yan listesindeki uzuvların koyu 'f_' kopyalarını üretir"""
    for k in yan:P['f_'+k]=koyu(P[k])
def webp_yaz(gorsel,yol,kutu_=None,boy=(420,420),q=90):
    im=Image.open(gorsel).convert('RGB');im=im.crop(kutu_) if kutu_ else im;im.resize(boy,Image.LANCZOS).save(yol,'WEBP',quality=q,method=6)
