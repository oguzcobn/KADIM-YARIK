# logo katmanları (açılış animasyonu için)
import re,json,base64,io
from PIL import Image
from playwright.sync_api import sync_playwright
src=open('logo.py').read()
src=src.replace("body1=yaz(k1);body2=yaz([k for i,k in enumerate(k2) if i!=3],True)","HR=[yaz([k]) for k in k1]+[yaz([k],True) for i,k in enumerate(k2) if i!=3];body1=''.join(HR[:5]);body2=''.join(HR[5:])")
exec(src)
s=svg();i=s.index('<ellipse');bas=s[:i];go=s[i:]
def par(a,b):x=go.index(a);y=go.index(b,x) if b else len(go);return go[x:y]
yarik_=par(f'<path d="{P(YR)}" fill="#56ccff"',ky[:60]);hale=par('<ellipse','<g filter="url(#go)"')+par(f'<path d="{P(YR)}" fill="#7b46ff"',HR[5][:40]);cat_=par(f'<path d="{cat}" fill="#7a5cff"',f'<path d="{P(YR)}" fill="#56ccff"')
yildiz=par(f'<circle cx="{nokta[0]:.1f}"',f'<path d="{dk}" fill="#04050b"');altyazi=par(f'<path d="{dk}" fill="#04050b"','</svg>')
KT={f'h{n}':x for n,x in enumerate(HR)};KT.update(yarik=yarik_,hale=hale,catlak=cat_,kiymik=ky,yildiz=yildiz,alt=altyazi)
W=1300;H_=round(W*VB[3]/VB[2]);J={'w':W,'h':H_,'yx':(YX-VB[0])/VB[2]*W,'k':{}}
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':W,'height':H_})
    for k,x in KT.items():
        g.set_content(f'<style>body{{margin:0}}svg{{display:block;width:{W}px;height:{H_}px}}</style>'+bas+x+'</svg>');im=Image.open(io.BytesIO(g.screenshot(omit_background=True)));bb=im.getchannel('A').point(lambda v:255 if v>2 else 0).getbbox();im=im.crop(bb);f=io.BytesIO()
        if k=='hale':im=im.resize((im.width//3,im.height//3))
        im.save(f,'WEBP',quality=86,method=6);J['k'][k]=[*bb,'data:image/webp;base64,'+base64.b64encode(f.getvalue()).decode()]
    b.close()
f=io.BytesIO();Image.open('kapak_yalin.png').resize((1600,900),Image.LANCZOS).save(f,'WEBP',quality=80,method=6);J['kapak']='data:image/webp;base64,'+base64.b64encode(f.getvalue()).decode()
json.dump(J,open('katman.json','w'));print({k:(v[:4],len(v[4])//1024) for k,v in J['k'].items()},len(J['kapak'])//1024,sum(len(v[4]) for v in J['k'].values())//1024)
