import json,re
s=open('kapak.py').read();on=s[:s.index("bg=np.array(Image")].replace("W,H=2560,1440","W,H=2160,2700");exec(on)
ara=s[s.index("Y,X=np.mgrid"):s.index("T=koy(T,'faaaced2'")]
D='/home/claude/kadim-yarik/public/assets/hd/';b=Image.open(D+'bg_castle.webp').convert('RGB');z=2000/b.height;b=b.resize((int(b.width*z),2000),Image.LANCZOS);x=int(b.width*.60-W/2);x=min(max(x,0),b.width-W);bg=np.zeros((H,W,3),'f4');bg[:2000]=np.array(b).astype('f4')[:,x:x+W];bg[2000:]=bg[1999:1998:-1]
b=Image.open(D+'bg_multiverse.webp').convert('RGB');bg2=np.array(b.resize((int(b.width*H/b.height),H),Image.LANCZOS)).astype('f4')[:,1300:1300+W]
ara=ara.replace("[0,240,620,1000,H],[215,190,140,80,30]","[0,400,1000,1500,H],[250,225,170,90,30]").replace("bg2[0:900,900:2300]","bg2[0:1900,300:1700]").replace("Y-430)+260","Y-800)+420")
ara=ara.replace("T=T*(1-icer","fd=np.clip((Y-900)/300,0,1)[...,None];icr=icr*(1-fd)+np.array([58,60,170],'f4')*(.6+.8*n2[...,None])*fd;T=T*(1-icer",1)
exec(ara)
T=koy(T,'faaaced2',1090,20,1330,kara=1.0,rim=.35,kes=lambda x,y:1.-((x<.42)&(x>.24)&(y>.16)&(y<.30))*1.)
T=koy(T,'2b71e81d',430,-30,1290,kara=.86,rim=.55,kes=lambda x,y:np.clip((1-x)/.16,0,1)**.8)
T=koy(T,'a1874059',1765,40,1220,kara=.92,rim=.6,isi=(.1,.5,1))
T+=np.array([40,46,104],'f4')*(gur(H,W,420,21)*np.clip((Y-700)/1100,0,1)*.4)[...,None]
T=koy(T,'23e81388',735,500,1400,kara=1.03,rim=.35,isi=(1,.45,0))
T=koy(T,'9fdee178',1445,720,1220,kara=.98,rim=.5,ayna=True)
T=koy(T,'098786be',330,760,1600,kara=1.0,rim=.6)
T=koy(T,'d4e82b7f',1850,740,1600,kara=.88,rim=.5,ayna=True,kes=lambda x,y:1.-((x<.40)&(y<.27))*1.)
son=s[s.index("# alt sis"):s.index("im=Image.fromarray(T")]
son=son.replace("(Y-900)/480","(Y-1430)/640").replace("*.86)","*.93)").replace("(Y-860)/420","(Y-1500)/600").replace("(Y-960)/400,0,1)*s*.5","(Y-1500)/500,0,1)*np.clip((2500-Y)/400,0,1)*s*.42").replace("(Y-1130)/330","(Y-1780)/430").replace("(X-W/2)/720","(X-W/2)/860").replace("math.atan2(y-560","math.atan2(y-1000").replace("W/2+r.normal(0,1)**3*330,0,W-1","r.uniform(0,W),0,W-1").replace("range(230)","range(300)").replace("Y-H*.46)/(H*.78)","Y-H*.42)/(H*.75)")
exec(son)
Image.fromarray(T.astype('u1')).save('/tmp/tan.png')
import base64;J=json.load(open('/home/claude/ky/mini.json'));sr='alaz zemheri zigana studyo tulpar ebren poyraz vakit samyeli valkyrie demonlord shinobi frostpriestess golem human katran carmina barut boru wallace yeniceri kedikral oguzhan tulga nuve deagle attila baskin firtina yunus tabutkemal chronowarlock sidra yanki gpt claude'.split();assert sorted(sr)==sorted(J)
sv=open('kadim-yarik-logo.svg').read()
html=f'''<style>*{{box-sizing:border-box}}body{{margin:0;width:2160px;height:2700px;background:url(data:image/png;base64,{base64.b64encode(open('/tmp/tan.png','rb').read()).decode()});position:relative;font-family:"Inter Display","Inter"}}
.l{{position:absolute;left:390px;top:1370px;width:1380px}}.l svg{{display:block;width:100%}}
.y{{position:absolute;left:0;right:0;top:2236px;text-align:center;color:#EAF0FF;font-weight:700;font-size:42px;letter-spacing:.14em}}.y i{{font-style:normal;color:#9B7BFF;margin:0 .55em}}
.g{{position:absolute;left:72px;right:72px;top:2322px;display:grid;grid-template-columns:repeat(12,1fr);gap:9px}}.g img{{width:100%;display:block;border-radius:5px;outline:1.5px solid #ffffff2e;outline-offset:-1.5px}}</style><div class=l>{sv}</div><div class=y>36 KAHRAMAN<i>◆</i>8 EVREN<i>◆</i>HİKÂYE VE BOSS SAVAŞLARI</div><div class=g>{''.join(f'<img src="{J[k]}">' for k in sr)}</div>'''
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':2160,'height':2700});g.set_content(html);g.wait_for_timeout(1500);g.screenshot(path='/tmp/tan2.png');b.close()
Image.open('/tmp/tan2.png').convert('RGB').save('/home/claude/refv/KADIM_YARIK_tanitim.jpg',quality=93)
