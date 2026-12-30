# Seçim ekranı mini görselleri: hepsi aynı kadraj, aynı arka plan, aynı çizim dili
import sys,os,re,json,base64,io,numpy as np,cv2,onnxruntime as ort
from PIL import Image
sys.path.insert(0,'/home/claude/ky7/yk');from kes import yesil
U='/mnt/user-data/uploads/%s-image.jpg';V='/home/claude/ky7/assets/char-videos/%s.webp';R='/tmp/mn/%s_p.png'
S=dict(anka=('9166e6a9',.52,.135,.145),attila=(V,.5,.34,.72),barut=('2110b81d',.585,.375,.40),baskin=(V,.5,.40,.78),boru=(V,.49,.42,.88),carmina=(V,.5,.32,.64),chronowarlock=(V,.5,.42,.72),claude=(R,.53,.31,.50),deagle=(V,.46,.40,.66),demonlord=(V,.5,.33,.70),
 ebren=('1295b901',.60,.19,.205),firtina=(V,.5,.44,.72),frostpriestess=(V,.5,.38,.72),golem=(V,.5,.35,.68),gpt=(R,.56,.26,.50),human=(V,.5,.48,.82),katran=(V,.49,.32,.56),kedikral=(V,.47,.35,.70),nuve=(V,.5,.42,.82),oguzhan=(V,.5,.38,.76),
 poyraz=('070fa927',.51,.139,.145),shinobi=(V,.47,.38,.74),sidra=(V,.5,.22,.42),tabutkemal=(V,.5,.44,.76),tulga=(V,.5,.47,.78),tulpar=('58d28228',.55,.155,.19),vakit=('37ae0880',.515,.135,.135),valkyrie=(V,.43,.44,.68),wallace=(V,.52,.31,.64),
 yanki=(V,.5,.36,.44),yeniceri=(V,.55,.45,.86),yunus=(V,.49,.40,.80),zemheri=('12c7c35f',.525,.135,.15),alaz=(R,.52,.47,.84),samyeli=('408bfbbc',.525,.128,.15),studyo=('a7ff2d69',.53,.148,.155),zigana=('4a3157c7',.55,.182,.165))
S.update(json.load(open('mini_ayar.json')) if os.path.exists('mini_ayar.json') else {})
W,H=880,592;SS=ort.InferenceSession(os.path.expanduser('~/.u2net/isnet-general-use.onnx'),providers=['CPUExecutionProvider'])
def maske(a):
    x=cv2.resize(a,(1024,1024),interpolation=cv2.INTER_AREA).astype('f4');x=x/max(x.max(),1e-6)-.5;m=SS.run(None,{SS.get_inputs()[0].name:x.transpose(2,0,1)[None]})[0][0,0];m=(m-m.min())/(m.max()-m.min()+1e-6);return cv2.resize(m,a.shape[1::-1],interpolation=cv2.INTER_CUBIC).clip(0,1)
src=open('/home/claude/ky7/kadim.html',encoding='utf8').read()
AN=ort.InferenceSession(os.path.expanduser('~/.u2net/isnet-anime.onnx'),providers=['CPUExecutionProvider'])
def maske2(a):
    x=cv2.resize(a,(1024,1024),interpolation=cv2.INTER_AREA).astype('f4')/255-np.array([.485,.456,.406],'f4');m=AN.run(None,{AN.get_inputs()[0].name:x.transpose(2,0,1)[None]})[0][0,0];return cv2.resize(m,a.shape[1::-1],interpolation=cv2.INTER_CUBIC).clip(0,1)
ANIME='frostpriestess human nuve baskin chronowarlock yeniceri'.split();KOYU=dict(demonlord=(.62,.5),golem=(.62,.5),tabutkemal=(.5,.52),alaz=(.52,.56),boru=(.5,.52),nuve=(.5,.5))
EK=dict(yeniceri=[(.36,0),(.80,0),(.93,.3),(1,1),(.95,.97),(.82,.75),(.78,.45),(.76,.22),(.37,.3)])
def vurgu(k):
    i=max(m.start() for m in re.finditer(r"\n\s+id: '%s',"%k,src));return np.array([int(re.search(r"accent: '#([0-9A-Fa-f]{6})'",src[i:i+1500])[1][j:j+2],16) for j in(0,2,4)],'f4')
def silme(a):
    q=np.zeros((H,W),'u1');cv2.ellipse(q,SIM[0],SIM[1],0,0,360,255,-1);return cv2.inpaint(a.astype('u1'),q,7,cv2.INPAINT_TELEA).astype('f4')
SIM=((440,203),(48,27))
def yap(k):
    f,cx,cy,hh=S[k];yol=(U%f if len(f)==8 else f%k);gr=len(f)==8 and k!='barut'
    im=Image.open(yol).convert('RGB');w,h=im.size;olc=H*.74/(hh*h);bw,bh=W/olc,H/olc;x0,y0=cx*w-bw/2,cy*h-bh*.46
    ar=np.array(im).max(2).mean(1);ic_=np.where(ar>9)[0];t0,t1=ic_[0]+(3 if ic_[0] else 0),ic_[-1]-(3 if ic_[-1]<h-1 else 0)
    if not gr:
        if bh>t1-t0:olc=H/(t1-t0);bw,bh=W/olc,H/olc;x0=cx*w-bw/2
        y0=min(max(y0,t0),t1-bh);x0=min(max(x0,0),w-bw) if bw<w else x0
    if gr:T=yesil(yol);a=T[...,:3].astype('f4');m=T[...,3]/255.
    else:a=np.array(im).astype('f4');m=(maske2 if k in ANIME else maske)(np.array(im))
    if gr: # yüz sayfasında komşu hücreyi at
        n=1;m=m.copy();m[:,int(w/n)-(2 if n>1 else 0):]=0
    if k in EK:q=np.zeros((h,w),'f4');cv2.fillPoly(q,[np.array([(x*w,y*h) for x,y in EK[k]],int)],1.,cv2.LINE_AA);m=np.maximum(m,cv2.GaussianBlur(q,(0,0),2))
    M=np.float32([[olc,0,-x0*olc],[0,olc,-y0*olc]]);p=lambda q,b=0:cv2.warpAffine(q,M,(W,H),flags=cv2.INTER_AREA if olc<1 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE if b else cv2.BORDER_CONSTANT)
    if olc<.8:s=.42/olc;a=cv2.GaussianBlur(a*m[...,None],(0,0),s)/np.maximum(cv2.GaussianBlur(m.astype('f4'),(0,0),s),1e-3)[...,None];m=cv2.GaussianBlur(m.astype('f4'),(0,0),s)
    a=p(a.astype('f4'),1).clip(0,255);m=p(m.astype('f4')).clip(0,1);m=np.clip((m-.35)/.4,0,1);m=cv2.GaussianBlur(m,(0,0),1.1)
    if k=='demonlord':m=m*np.clip((W*.86-np.mgrid[0:H,0:W][1])/50,0,1).astype('f4')
    if k in KOYU:
        rx,ry=KOYU[k];Y,X=np.mgrid[0:H,0:W].astype('f4');e=np.hypot((X-W/2)/(W*rx*.62),(Y-H*.44)/(H*ry*1.12));e2=np.hypot((X-W/2)/(W*rx*.98),(Y-H*1.1)/(H*.5));m=np.maximum(m,cv2.GaussianBlur((np.minimum(e,e2)<.82).astype('f4'),(0,0),34))
    # ortak çizim dili: boya düzleştirme + yumuşak gölge basamakları + mürekkep çizgisi
    if k=='shinobi':a=silme(a)
    b=a.astype('u1');b=cv2.medianBlur(b,5)
    for _ in range(3):b=cv2.bilateralFilter(b,9,34,7)
    L=cv2.cvtColor(b,cv2.COLOR_RGB2LAB).astype('f4');l=L[...,0]/255;w2=m>.6;lo,hi=np.percentile(l[w2],[3,97]);l=np.clip((l-lo)/(hi-lo+1e-3),0,1);g=np.log(.44)/np.log(np.clip(l[w2].mean(),.12,.9));l=l**np.clip(g,.62,1.6);N=7;q=l*N;fr=q-np.floor(q);l=.45*l+.55*(np.floor(q)+1/(1+np.exp(-(fr-.5)*11)))/N
    ab=L[...,1:]-128;c=np.hypot(ab[...,0],ab[...,1]);kc=np.clip(25/(c[w2].mean()+1),.8,1.5);ab=ab*kc;L[...,0]=(.05+.9*l)*255;L[...,1:]=ab+128;b=cv2.cvtColor(L.clip(0,255).astype('u1'),cv2.COLOR_LAB2RGB).astype('f4')
    y=cv2.cvtColor(cv2.medianBlur(a.astype('u1'),5),cv2.COLOR_RGB2GRAY).astype('f4')/255;d=cv2.GaussianBlur(y,(0,0),1.9)-.985*cv2.GaussianBlur(y,(0,0),3.4);ink=np.clip(1+np.tanh((d-.0-.002)*46),0,1);ink=cv2.GaussianBlur(ink,(0,0),.8);b*=(.3+.7*ink)[...,None]
    # aynı sahne: koyu lacivert zemin, kahramanın renginde hale ve kenar ışığı
    v=vurgu(k);v=v/v.max()*255;Y,X=np.mgrid[0:H,0:W].astype('f4');r=np.hypot((X-W*.5)/(W*.52),(Y-H*.42)/(H*.72));bg=np.array([13,18,32],'f4')*(1.15-.5*np.clip(r,0,1.4))[...,None]+v*(np.clip(1-r,0,1)**1.5*.62)[...,None]
    rn=np.random.default_rng(7);fz=np.zeros((H,W),'f4')
    for _ in range(26):
        px,py,ln,al=rn.uniform(0,W),rn.uniform(0,H),rn.uniform(60,260),rn.uniform(.03,.11);cv2.line(fz,(int(px),int(py)),(int(px+ln),int(py-ln*.62)),float(al),int(rn.integers(4,26)),cv2.LINE_AA)
    bg+=v*cv2.GaussianBlur(fz,(0,0),2)[...,None]
    dis=np.clip(cv2.GaussianBlur(cv2.dilate(m,np.ones((9,9))),(0,0),1.2)-m,0,1);bg*=(1-.85*dis)[...,None]
    ic=np.clip(m-cv2.GaussianBlur(m,(0,0),13),0,1);b=b+(v*.75+60)*(ic*1.05*np.clip((X/W-.2)*1.6,0,1))[...,None]
    o=bg*(1-m[...,None])+b*m[...,None];o*=(1-.42*np.clip((Y/H-.62)/.38,0,1)**1.2)[...,None]
    return Image.fromarray(o.clip(0,255).astype('u1'))
if __name__=='__main__':
    ks=sys.argv[1:] or list(S);J=json.load(open('/home/claude/ky/mini.json')) if os.path.exists('/home/claude/ky/mini.json') else {}
    for k in ks:
        o=yap(k).resize((330,222),Image.LANCZOS);f=io.BytesIO();o.save(f,'WEBP',quality=84,method=6);J[k]='data:image/webp;base64,'+base64.b64encode(f.getvalue()).decode();o.save(f'/tmp/mn/m_{k}.png')
    json.dump(J,open('/home/claude/ky/mini.json','w'));print(len(J),sum(map(len,J.values()))//1024,'KB')
