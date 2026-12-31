# Kahramanı gerçek oyunda dener: poz tablosu + bütün saldırılar + üç modda otomatik oyun.  python3 kaynak/araclar/kahraman_kontrol.py <id>
import sys,base64
from playwright.sync_api import sync_playwright
from ortak import ac,CIKTI
ID=sys.argv[1];N=['idle','idleRelax','walk','run','atk1','atk2','atk3','atkClose','atkRun','atkDash','atkHeavy','charge','atkCharged','atkUp','airAtk1','airAtk2','airAtk3','throw','castSky','nova','ult','dash','block','victory','select']
POZ=r"""([hero,N])=>{N=N.filter(n=>KadimAnim.engine.clipsOf(hero)[n]);const E=KadimAnim.engine,H=KadimAnim.studio;H.hero=hero;H.reset();E.use(hero);const CL=E.clipsOf(hero);const cw=165,ch=170,cv=document.createElement('canvas');cv.width=cw*15;cv.height=ch*Math.ceil(N.length*5/15);const g=cv.getContext('2d');g.fillStyle='#55647d';g.fillRect(0,0,cv.width,cv.height);
        N.forEach((n,r)=>{const c=CL[n];for(let k=0;k<5;k++){const i=r*5+k,X=(i%15)*cw,Y=Math.floor(i/15)*ch;let t;if(c.act){t=E.tOf(c,[.08,.28,.5,.72,1.05][k])}else t=c.dur*[.05,.25,.45,.65,.85][k];const e={hero:H.ent.hero,x:0,y:0,vx:0,vy:0,facing:1,onGround:!c.air};e._ky=e;g.save();g.beginPath();g.rect(X,Y,cw,ch);g.clip();g.translate(X+cw*.42,Y+ch*.88);g.scale(1.25,1.25);g.fillStyle='#a9b6ca';g.fillRect(-80,0,160,.6);E.draw(g,e,0,false,{name:n,t,u:null,scrub:true});g.restore();g.fillStyle='#fff';g.font='11px sans-serif';if(!k)g.fillText(n,X+3,Y+11)}});return cv.toDataURL('image/jpeg',.88)}"""
KUR=r"""()=>{const {engine:E,game:G,input:I}=KadimAnim;window.HK=()=>{G.loop=()=>{};window._t=performance.now();performance.now=()=>window._t;setInterval(()=>{const q=document.querySelector('#hikaye.acik .gec');q&&q.click()},5);
 window.adim=(n)=>{for(let i=0;i<n;i++){window._t+=1000/60;G.update(1/60);G.renderGame();I.justPressed.clear()}}};HK();
 document.querySelector('[data-mode=story]').click();const i=[...document.querySelectorAll('.kyList button')].findIndex(b=>b.title===AD);document.querySelectorAll('.kyList button')[i].click();window._sec=document.querySelector('.kyCount').textContent;document.getElementById('btn-start-battle').click();adim(140);return [i,_sec,G.player.hero.id,G.state]}"""
OYUN=r"""()=>{const {engine:E,game:G,input:I}=KadimAnim,p=G.player,S=[],o={};const cek=(l,w=640)=>{const q=document.createElement('canvas');q.width=480;q.height=270;const h=q.getContext('2d'),c=G.canvas,k=c.width/G.vw;const W=w,H=w*270/480;h.drawImage(c,(p.x-G.camX-W/2)*k,Math.max(0,(p.y-G.camY-H*.78)*k),W*k,H*k,0,0,480,270);h.fillStyle='#fff';h.font='13px sans-serif';h.fillText(l+' '+(E.reg.get(p)?.clip?.name),6,16);S.push(q)};
     const can=()=>G.level.enemies.reduce((a,e)=>a+Math.max(0,e.hp),0);o.n=G.level.enemies.length;
     const yer=()=>{G.level.enemies.filter(e=>e.type!=='boss').slice(0,5).forEach((e,i)=>{e.x=(window._x0??p.x)+(80+i*60);e.hp=e.maxHp=9999;e.y=p.y;e.vx=0;e.atkCd=9;e.stunTimer=6});if(window._x0===undefined){window._x0=p.x;window._y0=p.y}p.x=_x0;p.y=_y0;p.vx=0;p.facing=1;G.floatTexts&&(G.floatTexts.length=0);p.hp=p.maxHp;p.skill1Cd=p.specialCd=p.ultCd=p.rangedCd=0};
     const bas=(k)=>{I.keys.add(k);I.justPressed.add(k);adim(1);I.keys.delete(k)};
     adim(60);cek('dur',360);I.keys.add('KeyD');adim(24);cek('koş',360);I.keys.clear();adim(50);
     yer();let c=can();for(let i=0;i<4;i++){bas('KeyJ');adim(8);cek('J'+i,480);adim(11)}adim(12);cek('J son',480);o.kombo=c-can();adim(40);
     yer();c=can();bas('KeyK');adim(14);cek('K',560);adim(8);cek('K',560);adim(40);o.mizrak=c-can();
     yer();c=can();I.keys.add('KeyK');I.justPressed.add('KeyK');adim(26);I.keys.delete('KeyK');adim(24);cek('K bas',560);adim(30);cek('K bas',560);adim(140);o.sopa=c-can();
     yer();c=can();bas('KeyQ');for(const n of[14,16,22,24]){adim(n);cek('Q',760)}adim(80);o.q=c-can();
     yer();c=can();bas('KeyF');for(const n of[24,20,40,90]){adim(n);cek('F',820)}adim(80);o.f=c-can();
     yer();c=can();bas('KeyR');for(const n of[40,20,30,40,20,20]){adim(n);cek('R',1160)}adim(50);o.r=c-can();cek('hâl',420);
     yer();c=can();for(let i=0;i<3;i++){bas('KeyJ');adim(10);i&&cek('hâl J',480);adim(10)}o.halkombo=c-can();adim(40);
     yer();c=can();I.keys.add('KeyJ');I.justPressed.add('KeyJ');adim(50);I.keys.delete('KeyJ');adim(12);cek('J bas',760);adim(8);cek('J bas',760);o.sarj=c-can();adim(60);
     I.keys.add('Space');I.justPressed.add('Space');adim(30);cek('süzül',480);adim(12);cek('süzül',480);I.keys.delete('Space');adim(60);o.glide=p.kyGlide;
     o.nan=[p.x,p.y,p.vx,p.vy,p.hp].some(v=>!isFinite(v));
     const Q=document.createElement('canvas');Q.width=1920;Q.height=Math.ceil(S.length/4)*270;const x=Q.getContext('2d');S.forEach((s,i)=>x.drawImage(s,i%4*480,(i>>2)*270));return [o,Q.toDataURL('image/jpeg',.85)]}"""
YAPAY="""()=>{const G=KadimAnim.game,I=KadimAnim.input,p=G.player,T=['KeyJ','KeyK','KeyQ','KeyF','KeyR','Space','KeyJ','KeyJ'];let nan=0;for(let i=0;i<1500;i++){const e=G.level.enemies.filter(e=>e.hp>0).sort((a,b)=>Math.abs(a.x-p.x)-Math.abs(b.x-p.x))[0];if(i%14===0){const k=T[(i/14|0)%8];I.keys.add(k);I.justPressed.add(k);window._k=k}if(i%14===5)I.keys.delete(window._k);if(e){I.keys.delete('KeyA');I.keys.delete('KeyD');if(Math.abs(e.x-p.x)>90)I.keys.add(e.x>p.x?'KeyD':'KeyA')}if(p.hp<30&&p.hp>0&&i%2)p.hp=p.maxHp;if(!isFinite(p.x+p.y+p.hp))nan++;adim(1)}return G.state+' | bozuk sayı: '+nan+' | seri: '+G.comboHits}"""
kotu=[]
with sync_playwright() as p:
    b,g,er=ac(p);yok=[];g.on('response',lambda r:r.status>=400 and 'baba-sdk' not in r.url and yok.append(r.url));r=g.evaluate(POZ,[ID,N]);open(f'{CIKTI}/poz_{ID}.jpg','wb').write(base64.b64decode(r.split(',')[1]))
    AD=g.evaluate("id=>KadimAnim.studio&&(()=>{const H=KadimAnim.studio;H.hero=id;H.reset();return H.ent.hero.name})()",ID);print('ad:',AD);b.close();kotu+=er
    for mod in('story','bossrush','training'):
        b,g,er=ac(p);yok=[];g.on('response',lambda r:r.status>=400 and 'baba-sdk' not in r.url and yok.append(r.url));u=g.evaluate(KUR.replace('()=>','()=>{const AD='+repr(AD)+';return (()=>',1).replace('data-mode=story','data-mode='+mod)+')()}');assert u[2]==ID,u;g.wait_for_timeout(1500)
        for _ in range(10):g.wait_for_timeout(100);g.evaluate("()=>adim(12)")
        if mod=='story':
            r=g.evaluate(OYUN);open(f'{CIKTI}/oyun_{ID}.jpg','wb').write(base64.b64decode(r[1].split(',')[1]));print('saldırı hasarları (0 olan çalışmıyor demektir):',r[0]);kotu+=['bozuk sayı'] if r[0]['nan'] else []
        print(mod,g.evaluate(YAPAY));kotu+=er+yok;b.close()
print('HATA:' if kotu else 'TEMİZ',kotu[:6]);print('GÖZLE BAK:',f'{CIKTI}/poz_{ID}.jpg',f'{CIKTI}/oyun_{ID}.jpg');sys.exit(bool(kotu))
