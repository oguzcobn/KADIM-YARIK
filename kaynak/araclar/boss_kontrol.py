# Bossu dener: her saldırısından iki kare + üç otomatik dövüş.  python3 kaynak/araclar/boss_kontrol.py <id>
import sys,base64,io
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw
from ortak import ac,CIKTI
ID=sys.argv[1]
with sync_playwright() as p:
    b,g,er=ac(p);i=g.evaluate("id=>KadimAnim.yb.SIRA.indexOf(id)",ID);assert i>=0,ID+' YB.SIRA içinde yok';i+=4
    g.evaluate("()=>{document.querySelector('[data-mode=bossrush]').click();document.getElementById('btn-start-battle').click();const G=KadimAnim.game;G.loop=()=>{}}");g.evaluate("i=>{const G=KadimAnim.game;G.spawnBossRushStage(i);for(let k=0;k<10;k++)G.update(1/60)}",i);g.wait_for_timeout(1500)
    H=g.evaluate("id=>Object.entries(KadimAnim.yb.POZ[id]).map(([k,v])=>[k,v.filter(q=>q[2]==='h').map(q=>q[0]),v[v.length-1][0]])",ID);R=[]
    for h,vur,son in H:
        for t in([.25,.6,.9] if h=='giris' else [(vur[0]+.06) if vur else min(son*.4,1.2),min(son*.7,2.6)]):
            for F in((1,3) if h=='giris' and t==.25 else (3,) if h!='giris' else (1,)):
                u=g.evaluate("""([i,h,t,F])=>{const G=KadimAnim.game,Y=KadimAnim.yb;G.state='PLAYING';G.spawnBossRushStage(i);const p=G.player,e=G.level.enemies[0],S=n=>{for(let k=0;k<n;k++){p.hp=p.maxHp;p.invulnTimer=9;G.update(1/60)}};if(h==='giris'&&F<2)S(Math.round(t*e.introDur*60));else{e.introTimer=.01;S(4);if(F>1){e.phase2Triggered=true;e.phase=F;S(3)}e.atkCd=99;p.x=e.x-240;e.facing=-1;S(20);if(h!=='giris'){e.s.x0=e.x;e.s.x1=p.x;Y.gec(e,h);let n=0;while(e.hal===h&&e.ht<t&&n++<400){p.invulnTimer=9;p.hp=p.maxHp;G.update(1/60)}}}document.getElementById('boss-intro-banner')?.classList.remove('show');G.renderGame();return [G.canvas.toDataURL('image/jpeg',.85),(e.x*1.2+p.x*.8)/2-(G.camX||0),G.vw,e.hal]}""",[i,h,t,F])
                im=Image.open(io.BytesIO(base64.b64decode(u[0].split(',')[1])));w,hh=im.size;q=int(w*.27);cx=min(max(int(u[1]*w/u[2]),q),w-q);c=im.crop((cx-q,int(hh*.28),cx+q,int(hh*.92))).resize((480,int(480*hh*.64/(2*q))));ImageDraw.Draw(c).text((6,4),f'{h} {t:.2f}',fill='white');R.append(c)
    W=4;h0=R[0].height;o=Image.new('RGB',(480*W,h0*((len(R)+W-1)//W)));[o.paste(c,(k%W*480,k//W*h0)) for k,c in enumerate(R)];o.save(f'{CIKTI}/boss_{ID}.jpg',quality=88)
    for d in range(3):
        print('dövüş',d+1,g.evaluate("""i=>{const G=KadimAnim.game;G.state='PLAYING';G.spawnBossRushStage(i);const p=G.player,e=G.level.enemies[0],say={};let t=0,f2=0,f3=0,al=0,nan=0,o=p.hp;const can=e.hp;while(t<90*60&&e.hp>0){t++;G.update(1/60);if(t%20===0)G.renderGame();if(G.state!=='PLAYING')G.state='PLAYING';say[e.hal]=(say[e.hal]||0)+1;if(!isFinite(e.x+e.y+p.x+p.y))nan++;if(p.hp<o)al+=o-p.hp;if(p.hp<40)p.hp=p.maxHp;o=p.hp;if(e.phase>1&&!f2)f2=t/60;if(e.phase>2&&!f3)f3=t/60;if(e.introTimer<=0&&t%18===0)G.hitEnemy(e,Math.round(can/70),0,0,true);p.facing=Math.sign(e.x-p.x)||1}return JSON.stringify({can,sure:+(t/60).toFixed(1),oldu:e.hp<=0,asama2:+f2.toFixed(1),asama3:+f3.toFixed(1),oyuncununAldigi:Math.round(al),bozukSayi:nan,haller:say})}""",i))
    print('HATA' if er else 'TEMİZ',er[:5]);print('GÖZLE BAK:',f'{CIKTI}/boss_{ID}.jpg');b.close();sys.exit(bool(er))
