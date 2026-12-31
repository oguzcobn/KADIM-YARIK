# Bütün oyunun kısa sağlığı: seçim ekranı, her kahramanın görseli/videosu, her boss sahnesi.  python3 kaynak/araclar/tam_test.py
import sys
from playwright.sync_api import sync_playwright
from ortak import ac
with sync_playwright() as p:
    b,g,er=ac(p);yok=[];g.on('response',lambda r:r.status>=400 and 'baba-sdk' not in r.url and yok.append(r.url[-70:]))
    g.evaluate("()=>document.querySelector('[data-mode=bossrush]').click()");g.wait_for_timeout(500);n=g.evaluate("()=>document.querySelectorAll('.kyList button').length")
    for i in range(n):g.evaluate("i=>document.querySelectorAll('.kyList button')[i].click()",i);g.wait_for_timeout(300)
    g.evaluate("()=>document.getElementById('btn-start-battle').click()");g.wait_for_timeout(1500)
    L=g.evaluate("""()=>{const G=KadimAnim.game,n=KadimAnim.yb.SIRA.length+4,o=[];G.loop=()=>{};for(let i=0;i<n;i++){G.state='PLAYING';G.spawnBossRushStage(i);const e=G.level.enemies[0];for(let k=0;k<420;k++){G.player.hp=G.player.maxHp;G.player.invulnTimer=9;G.update(1/60);if(k%6===0)G.renderGame()}o.push((e.name||e.oz||e.type)+(isFinite(e.x+e.y+e.hp)?'':' BOZUK'))}return o}""")
    print(n,'kahraman ·',len(L),'boss:',', '.join(L));k=er+yok+[x for x in L if 'BOZUK' in x];print('HATA' if k else 'TEMİZ',k[:6]);b.close();sys.exit(bool(k))
