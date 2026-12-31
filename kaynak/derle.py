import subprocess,os
import json,base64,sys
KOK=os.path.dirname(os.path.abspath(__file__));KY=KOK+'/ky/';R=lambda f:open(KY+f,encoding='utf8').read();D=os.path.dirname(KOK);VERI=KOK+'/veri/'
s=open(VERI+'taban.html',encoding='utf8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
def ek(a,b):rep(a,b+a)
ek("    for (const k in RIGS) { const im = new Image();","    RIGS.carmina = "+R('atlas_carmina.json').strip()+";\n")
ek("    /* ---------- AŞAMA 22 (V3.0 STAGE 02)",R('carmina.js'))
ek("        human: { k: 'agile', spd: 0.84,","        carmina: { k: 'agile', spd: 0.9, wDrop: 0, dip: 3, restStyle: 'crouch', lbl: 'Kurdele dansçısı' },\n")
rep("      const m = R.parts[name], c = o2, a = rot,","      if (Q.kafa && name === 'head' && R.parts[Q.kafa]) name = Q.kafa; // yüz ifadesi\n      const m = R.parts[name], c = o2, a = rot,")
rep("      part(R, 'loin', J.px + rx(Q.loinAt","      if (Q.etek) Q.etek(c, A, J, R); // ön etek kumaşı\n      part(R, 'loin', J.px + rx(Q.loinAt")
rep("ctx.scale(A.f * S0 * z * (A.sx || 1), S0 * z * (A.sy || 1)); root(ctx, A); stamp(ctx);","ctx.scale(A.f * S0 * z * (A.sx || 1) * (A.don || 1), S0 * z * (A.sy || 1)); root(ctx, A); stamp(ctx);")
i=s.index("      id: 'human',");i=s.rindex("    {\n",0,i);s=s[:i]+R('carmina_char.js')+s[i:]
ek("    human: 'data:image/webp","    carmina: '"+R('port_carmina.txt').strip()+"',\n")
rep("human: 'light', wallace","human: 'light', carmina: 'fire', wallace")
rep("'katran', 'human', 'wallace', 'yeniceri', 'kedikral'])","'katran', 'human', 'carmina', 'wallace', 'yeniceri', 'kedikral'])")
ek("    human:     { tr: 'Son İnsanın Hafızası',","    carmina:   { tr: 'Çalınan Şarkının Ritmi',    en: 'Rhythm of the Stolen Song' },\n")
ek("        human:    { tr: 'Sonun Başladığı Yer',","        carmina:  { tr: 'Müziği Çalınan Şehir',           en: 'The City Without Music' },\n")
ek("      human: {\n        videoUrl:","""      carmina: {
        videoUrl: './assets/char-videos/carmina.mp4',
        voiceover: 'Müziği çalınan şehrin dansçısı: Carmina! Ritmi yakala, kurdeleler savrulsun, sahne onun!',
        scene: 'adult anime dancer with flame-red bun, black leather jacket and red ruffled flamenco skirt, two long crimson ribbons with gold edges, street dance freezes, spotlight stage and a giant red rose climax'
      },
""")
i=s.index("    human: { ad: 'Human', gelis:");s=s[:i]+R('carmina_hikaye.txt').rstrip('\n')+"\n"+s[i:]
for k,m in(('ranged','dmg'),('q','dmgMult'),('r','dmgMult'),('f','1')):
    ek("if (hero.id === 'human') { this.humanSkill(p, '%s', %s); }"%(k,m),"if (hero.id === 'carmina') { this.carminaSkill(p, '%s', %s); } else "%(k,m))
ek("    // HUMAN: ışık gücü, geleceği görme",R('carmina_skill.js'))
ek("if (hero.id === 'human') this.humanTick(p, dt); else","if (hero.id === 'carmina') this.carminaTick(p, dt); else ")
rep("p.hero.id === 'human' ? this.huCarp(p) : 1)","p.hero.id === 'human' ? this.huCarp(p) : p.hero.id === 'carmina' ? this.caCarp(p) : 1)")
rep("const spdMult = (p.speedBuffTimer > 0 ? 1.24 : 1) *","const spdMult = (p.speedBuffTimer > 0 ? 1.24 : 1) * (1 + 0.03 * (p.caR || 0)) *")
rep("      } else if (v.kind === 'huKesik') {","      } else "+R('carmina_vfx.js').rstrip().rsplit('}',1)[0].rstrip()+"\n      } else if (v.kind === 'huKesik') {")
rep("    } else if (pr.kind === 'huHancer') {","    } else "+R('carmina_pr.js').strip().rsplit('}',1)[0].rstrip()+"\n    } else if (pr.kind === 'huHancer') {")
rep("const places={human:","const places={carmina:'Müziği Çalınan Şehir',human:")
# seçim ekranı: küçük portre yerine yüksek çözünürlüklü kare
rep("#kyCast .kyStage video.ready{opacity:1}","#kyCast .kyStage video.ready{opacity:1}\n#kyCast .kyPoster{position:absolute;width:100%;height:100%;inset:0;object-fit:cover;opacity:0;transition:opacity .18s}\n#kyCast .kyPoster.ready{opacity:1}\n#kyCast .kyPoster,#kyCast .kyStage canvas{image-rendering:auto!important}")
rep(" #kyCast .kyStage video{width:70%;left:30%;mask-image"," #kyCast .kyStage video,#kyCast .kyPoster{width:70%;left:30%;mask-image")
rep(" #kyCast .kyStage video,#kyCast .kyStage canvas{height:42%;"," #kyCast .kyStage video,#kyCast .kyPoster,#kyCast .kyStage canvas{height:42%;")
rep('<div class="kyStage"><video playsinline','<div class="kyStage"><img class="kyPoster" alt=""><video playsinline')
rep("canvas=find('canvas'),stage=find('.kyStage');","canvas=find('canvas'),stage=find('.kyStage'),poster=find('.kyPoster');\n const kare=id=>(window.KY_HD&&KY_HD['post_'+id])||CharVideoTheater.getVideoUrl(id).replace(/\\.mp4.*$/,'.webp');\n canvas._net=2.4;\n poster.onload=()=>poster.classList.add('ready');")
rep("""stage.style.backgroundImage='url("'+HERO_HD_PORTRAITS[h.id]+'")';""","""poster.classList.remove('ready');poster.src=kare(h.id);[1,-1].forEach(k=>{new Image().src=kare(CHARACTERS[(i+k+CHARACTERS.length)%CHARACTERS.length].id)});""")
rep("video.hidden=model;canvas.hidden=!model;","video.hidden=poster.hidden=model;canvas.hidden=!model;")
i=s.index("  function drawHeroPortrait(");j=s.index("const w = canvas._origW;",i);z=s[i:j]
assert "const factor = pScale <= 1 ? dpr : (1 / pScale);" in z and "ctx.imageSmoothingEnabled = (pScale <= 1);" in z
s=s[:i]+z.replace("const factor = pScale","const factor = canvas._net || pScale",1).replace("canvas._net || pScale <= 1 ? dpr : (1 / pScale)","canvas._net || (pScale <= 1 ? dpr : 1 / pScale)").replace("ctx.imageSmoothingEnabled = (pScale <= 1)","ctx.imageSmoothingEnabled = !!canvas._net || pScale <= 1")+s[j:]
# yüksek çözünürlük: 2 kat yoğun parçalar yalnız ekranda işe yarayacağı zaman yüklenir ve çizilir
rep("    const OX = 270, OY = 330, OW = 540, OH = 400; let oc = null, o2 = null, BX = null;","""    let HK = 1; const kyHd = window.kyHdYol;
    const hdOf = (R) => { if (HK < 2) return null; if (R.hd === undefined) { R.hd = null; const id = Object.keys(RIGS).find((k) => RIGS[k] === R), i = new Image(); i.onload = () => { R.hd = i; }; i.src = kyHd(id); } return R.hd; };
    const kyTuval = [], kyKat = (h) => { HK = h; let t = kyTuval[h]; if (!t) { const c = document.createElement('canvas'); c.width = OW * h; c.height = OH * h; const g = c.getContext('2d'); if (h > 1) { const st = g.setTransform; g.setTransform = function (a, b, d, e, x, y) { return st.call(g, a * h, b * h, d * h, e * h, x * h, y * h); }; g.setTransform(1, 0, 0, 1, 0, 0); } t = kyTuval[h] = [c, g]; } oc = t[0]; o2 = t[1]; };
    const OX = 270, OY = 330, OW = 540, OH = 400; let oc = null, o2 = null, BX = null;""")
rep("      if (!oc) { oc = document.createElement('canvas'); oc.width = OW; oc.height = OH; o2 = oc.getContext('2d'); }\n","      if (!oc) kyKat(1);\n")
rep("      c.drawImage(R.img, m[0], m[1], m[2], m[3], 0, 0, m[2], m[3]);\n    }\n    function drawCape","      const hd = hdOf(R); if (hd) c.drawImage(hd, m[0] * 2, m[1] * 2, m[2] * 2, m[3] * 2, 0, 0, m[2], m[3]); else c.drawImage(R.img, m[0], m[1], m[2], m[3], 0, 0, m[2], m[3]);\n    }\n    function drawCape")
rep("if (BX) ctx.drawImage(oc, BX[0], BX[1], BX[2], BX[3], BX[0] - OX, BX[1] - OY, BX[2], BX[3]); else ctx.drawImage(oc, -OX, -OY); }","if (BX) ctx.drawImage(oc, BX[0] * HK, BX[1] * HK, BX[2] * HK, BX[3] * HK, BX[0] - OX, BX[1] - OY, BX[2], BX[3]); else ctx.drawImage(oc, -OX, -OY, OW, OH); }")
rep("      render(A, R); if (KYAnim.isik","      { const t = ctx.getTransform(); kyKat(Math.hypot(t.a, t.b) * S0 > 0.62 ? 2 : 1); }\n      render(A, R); if (KYAnim.isik")
rep("for (const k in K) { const i = new Image(); i.src = K[k]; YAKIN[k] = i; }","const hd = (k) => window.kyHdYol('yakin_' + k); for (const k in K) { const i = new Image(); i.src = K[k]; YAKIN[k] = i; setTimeout(() => { const h = new Image(); h.onload = () => { YAKIN[k] = h; }; h.src = hd(k); }, 4000); }")
rep("      BIOME_HD_IMGS[bKey] = img;","      BIOME_HD_IMGS[bKey] = img;\n      { const h = new Image(); h.onload = () => { BIOME_HD_IMGS[bKey] = BIOME_ASCENSION_IMGS[bKey] = h; }; h.src = window.kyHdYol('bg_' + bKey); }")

# ---------- BARUT ----------
ek("    for (const k in RIGS) { const im = new Image();","    RIGS.barut = "+R('atlas_barut.json').strip()+";\n")
ek("    /* ---------- AŞAMA 22 (V3.0 STAGE 02)",R('barut.js'))
ek("        carmina: { k: 'agile', spd: 0.9,","        barut: { k: 'brawler', spd: 0.94, wDrop: 0, dip: 4, restStyle: 'crouch', lbl: 'Sokak dövüşçüsü' },\n")
i=s.index("      id: 'carmina',");i=s.rindex("    {\n",0,i);s=s[:i]+R('barut_char.js')+s[i:]
ek("    carmina: 'data:image/webp","    barut: '"+R('port_barut.txt').strip()+"',\n")
rep("carmina: 'fire', wallace","carmina: 'fire', barut: 'fire', wallace")
rep("'katran', 'human', 'carmina', 'wallace'","'katran', 'human', 'carmina', 'barut', 'wallace'")
ek("    carmina:   { tr: 'Çalınan Şarkının Ritmi',","    barut:     { tr: 'Çatlak Asfaltın Kanunu',    en: 'Law of the Cracked Asphalt' },\n")
ek("        carmina:  { tr: 'Müziği Çalınan Şehir',","        barut:    { tr: 'Yarığın Yuttuğu Mahalle',        en: 'The Block the Rift Took' },\n")
ek("      carmina: {\n        videoUrl:","""      barut: {
        videoUrl: './assets/char-videos/barut.mp4',
        voiceover: 'Mahallesi yarığın içinde kaldı. O geri almaya geldi. Barut!',
        scene: 'silent tattooed street brawler with off-white hand wraps in a run-down brick alley at night, purple rift in the sky, headbutt and knee strike, two smoky shadow allies with amber eyes, burning fists finale'
      },
""")
i=s.index("    carmina: { ad: 'Carmina', gelis:");s=s[:i]+R('barut_hikaye.txt').rstrip('\n')+"\n"+s[i:]
for k,m in(('ranged','dmg'),('q','dmgMult'),('r','dmgMult'),('f','1')):
    ek("if (hero.id === 'carmina') { this.carminaSkill(p, '%s', %s); }"%(k,m),"if (hero.id === 'barut') { this.barutSkill(p, '%s', %s); } else "%(k,m))
ek("    // CARMINA: ritim, kurdele kementi",R('barut_skill.js'))
ek("if (hero.id === 'carmina') this.carminaTick(p, dt); else","if (hero.id === 'barut') this.barutTick(p, dt); else ")
rep("p.hero.id === 'carmina' ? this.caCarp(p) : 1)","p.hero.id === 'carmina' ? this.caCarp(p) : p.hero.id === 'barut' ? this.baCarp(p) : 1)")
rep("    hitEnemy(e, rawDmg, kbX, kbY, heavy = false, opts = {}) {\n      if (e.hp <= 0) return;\n","    hitEnemy(e, rawDmg, kbX, kbY, heavy = false, opts = {}) {\n      if (e.hp <= 0) return;\n      rawDmg = this.baZirh(e, rawDmg, opts); // BARUT: kırılan zırh\n")
rep("      } else if (v.kind === 'caNota') {","      } else "+R('barut_vfx.js').rstrip().rsplit('}',1)[0].rstrip()+"\n      } else if (v.kind === 'caNota') {")
rep("    } else if (pr.kind === 'caGul') {","    } else "+R('barut_pr.js').strip().rsplit('}',1)[0].rstrip()+"\n    } else if (pr.kind === 'caGul') {")
rep("const places={carmina:","const places={barut:'Yarığın Yuttuğu Mahalle',carmina:")

# ---------- BÖRÜ ----------
rep("        case 'block': return k.has(this.bindOf('block')) || k.has('KeyC') || k.has('PadBlock')","        case 'ranged': return k.has(this.bindOf('ranged')) || k.has('KeyX') || k.has('MouseRight') || k.has('PadRanged') || k.has('Touch_ranged');\n        case 'block': return k.has(this.bindOf('block')) || k.has('KeyC') || k.has('PadBlock')")
ek("    for (const k in RIGS) { const im = new Image();","    RIGS.boru = "+R('atlas_boru.json').strip()+";\n")
ek("    /* ---------- AŞAMA 22 (V3.0 STAGE 02)",R('boru.js'))
ek("        barut: { k: 'brawler', spd: 0.94,","        boru: { k: 'agile', spd: 0.92, wDrop: 0, dip: 3, restStyle: 'crouch', lbl: 'Özel harekât' },\n")
rep("      solve(out, A.J, g && !c.air","      if (Q.ek) Q.ek(A, e, out, dt, forced && n.scrub, c); // kahramana özgü üst beden katmanı\n      solve(out, A.J, g && !c.air")
i=s.index("      id: 'barut',");i=s.rindex("    {\n",0,i);s=s[:i]+R('boru_char.js')+s[i:]
ek("    barut: 'data:image/webp","    boru: '"+R('port_boru.txt').strip()+"',\n")
rep("barut: 'fire', wallace","barut: 'fire', boru: 'ice', wallace")
rep("'carmina', 'barut', 'wallace'","'carmina', 'barut', 'boru', 'wallace'")
ek("    barut:     { tr: 'Çatlak Asfaltın Kanunu',","    boru:      { tr: 'Sınırın Son Nöbeti',        en: 'Last Watch of the Border' },\n")
ek("        barut:    { tr: 'Yarığın Yuttuğu Mahalle',","        boru:     { tr: 'Sessiz Kalan Telsiz',            en: 'The Silent Radio' },\n")
ek("      barut: {\n        videoUrl:","""      boru: {
        videoUrl: './assets/char-videos/boru.mp4',
        voiceover: 'Telsiz sustu, tim dönmedi. O geride kimseyi bırakmaz. Börü!',
        scene: 'elite special forces operator at a mountain outpost at night, classic battle rifle, smoke, slide under an armoured demon, flying kick, spirit of a grey wolf roaring behind him'
      },
""")
i=s.index("    barut: { ad: 'Barut', gelis:");s=s[:i]+R('boru_hikaye.txt').rstrip('\n')+"\n"+s[i:]
for k,m in(('q','dmgMult'),('r','dmgMult'),('f','1')):
    ek("if (hero.id === 'barut') { this.barutSkill(p, '%s', %s); }"%(k,m),"if (hero.id === 'boru') { this.boruSkill(p, '%s', %s); } else "%(k,m))
ek("    // BARUT: zırh kırma",R('boru_skill.js'))
rep("    triggerRanged(p, fromClone = false) {\n      const hero = p.hero;\n","    triggerRanged(p, fromClone = false) {\n      const hero = p.hero;\n      if (hero.id === 'boru' && !fromClone) { p.rangedCd = hero.rangedCd; this.boruBas(p); return; }\n")
ek("if (hero.id === 'barut') this.barutTick(p, dt); else","if (hero.id === 'boru') this.boruTick(p, dt); else ")
rep("      rawDmg = this.baZirh(e, rawDmg, opts);","      rawDmg = this.boSisCarp(e, this.baZirh(e, rawDmg, opts));")
rep("            } else if (pr.kind === 'royalBellRing') {\n              this.spawnBurst(pr.x, pr.y, '#F2A922', 4, 180","            } else if (pr.kind === 'boMermi') {\n              this.boDegdi(pr, wallHit);\n            } else if (pr.kind === 'royalBellRing') {\n              this.spawnBurst(pr.x, pr.y, '#F2A922', 4, 180")
rep("        if (Math.random() < 0.72) {\n          const trailShape","        if (pr.kind !== 'boMermi' && Math.random() < 0.72) {\n          const trailShape")
rep("      } else if (v.kind === 'baGolge') {","      } else "+R('boru_vfx.js').rstrip().rsplit('}',1)[0].rstrip()+"\n      } else if (v.kind === 'baGolge') {")
rep("    } else if (pr.kind === 'baTugla') {","    } else "+R('boru_pr.js').strip().rsplit('}',1)[0].rstrip()+"\n    } else if (pr.kind === 'baTugla') {")
rep("const places={barut:","const places={boru:'Sınır Karakolu',barut:")
rep("const k = w / m[2]; c.drawImage(R.img, m[0], m[1], m[2], m[3], -w / 2,","const k = w / m[2], h0 = HK; HK = 2; const hd = hdOf(R), z = hd ? 2 : 1; HK = h0; c.drawImage(hd || R.img, m[0] * z, m[1] * z, m[2] * z, m[3] * z, -w / 2,")
# ---------- YENİDEN: YENİÇERİ / WALLACE / KEDİ KRAL ----------
ek("    /* ---------- AŞAMA 22 (V3.0 STAGE 02)",R('uclu.js'))
rep("ctx.scale(A.f * S0 * z * (A.sx || 1) * (A.don || 1), S0 * z * (A.sy || 1)); root(ctx, A); stamp(ctx); }","const dv = A.dev || 1; ctx.scale(A.f * S0 * z * dv * (A.sx || 1) * (A.don || 1), S0 * z * dv * (A.sy || 1)); root(ctx, A); stamp(ctx); }")
rep("    return { stampPart, S0,","    return { stampPart, parcaEn: (id, n) => RIGS[id].parts[n][2] * S0, S0,")
rep("p.vx = p.facing * Math.max(d.lun, (p.kyCarry || 0) * 0.85);","p.vx = p.facing * (d.lun < 0 ? d.lun : Math.max(d.lun, (p.kyCarry || 0) * 0.85));")
for h in('kedikral','wallace','yeniceri'):
    for k,m in(('q','dmgMult'),('r','dmgMult'),('f','1')):
        ek("if (hero.id === 'boru') { this.boruSkill(p, '%s', %s); }"%(k,m),"if (hero.id === '%s') { this.%sSkill(p, '%s', %s); } else "%(h,h,k,m))
rep("p.rangedCd = hero.rangedCd; this.boruBas(p); return; }\n","p.rangedCd = hero.rangedCd; this.boruBas(p); return; }\n      if ((hero.id === 'wallace' || hero.id === 'kedikral') && !fromClone) { p.rangedCd = hero.rangedCd; p.kyOz = ['throw', 4]; this[hero.id + 'Skill'](p, 'e', 1); return; }\n")
a=s.index("    kedikralTick(p, dt) {");b=s.index("    registerYeniceriHit(p) {",a);c=s.index("\n    },\n",b)+8;s=s[:a]+R('uclu_skill.js')+s[c:]
i=s.index("      if (p.hero.id === 'wallace') {\n        return (p.wallaceClanWill");j=s.index("      return 1;\n    },",i)
s=s[:i]+"""      if (p.hero.id === 'wallace') return 1 + 0.4 * (p.walOfke || 0);
      if (p.hero.id === 'yeniceri') return 1 + 0.1 * (p.yeMeh || 0);
"""+s[j:]
rep("    hurtPlayer(dmg, sourceX, attacker = null, projectile = null) {\n      const p = this.player;\n      if (p.hp <= 0 || p.respawning) return;\n","    hurtPlayer(dmg, sourceX, attacker = null, projectile = null) {\n      const p = this.player;\n      if (p.hp <= 0 || p.respawning) return;\n      if (/^(wallace|kedikral)$/.test(p.hero.id) && !(p.perfectDodgeWindow > 0) && !p.blocking) { dmg = this.ucHasar(p, dmg); if (dmg < 0) return; }\n")
rep("      rawDmg = this.boSisCarp(e, this.baZirh(e, rawDmg, opts));","      rawDmg = this.boSisCarp(e, this.baZirh(e, rawDmg, opts)); if (e.kkEgil > 0 && this.player && this.player.hero.id === 'kedikral') rawDmg = Math.round(rawDmg * 1.35);")
rep("        if (p.hero.id === 'yeniceri') this.registerYeniceriHit(p);\n","        if (p.hero.id === 'yeniceri') this.registerYeniceriHit(p); else if (p.hero.id === 'wallace' && p.walDolu && d.sh >= 10) this.walOfkeAt(p);\n")
rep("      } else if (v.kind === 'boDunya') {","      } else "+R('uclu_vfx.js').rstrip().rsplit('}',1)[0].rstrip()+"\n      } else if (v.kind === 'boDunya') {")
rep("    } else if (pr.kind === 'boMermi') { ctx.rotate","    } else "+R('uclu_pr.js').strip().rsplit('}',1)[0].rstrip()+"\n    } else if (pr.kind === 'boMermi') { ctx.rotate")
import re
def kart(id,D,S):
    global s
    a=s.index("      id: '%s',\n      name:"%id);b=s.index("      quotes: [",a);t=s[a:b]
    for k,v in D.items():
        t,n=re.subn(r"(      %s: )'(?:[^'\\]|\\.)*'"%k,lambda m:m[1]+json.dumps(v,ensure_ascii=False),t,count=1);assert n==1,(id,k)
    i=t.index("      skills: [");cd=re.findall(r"cd: ([\d.]+)",t[i:]);ik=re.findall(r"icon: '(\w+)'",t[i:])
    t=t[:i]+"      skills: [\n"+",\n".join("        { key: '%s', name: %s, short: %s, desc: %s, icon: '%s', cd: %s }"%(k,json.dumps(n,ensure_ascii=False),json.dumps(x,ensure_ascii=False),json.dumps(x,ensure_ascii=False),ic,c) for (k,n,x,_),c,ic in zip(S,cd,ik))+"\n      ],\n"
    s=s[:a]+t+s[b:]
import json
kart('yeniceri',{'meleeDesc':'Mehter adımı: iki ileri kesik, bir geri piştov. Şarjda tüfeğini omuzlar, ağır vuruşta dipçikler.','rangedDesc':'Belindeki piştovu çekip ateşler, rakibi geri iter.','specialName':'Saf Düzeni','specialShort':'Üç yeniçeri saf tutar, komutla üç yaylım ateşi açar','passiveName':'Mehter Adımı','passiveDesc':'İki ileri bir geri kombosunu isabetle bitirdikçe mehter yükselir (+%10 hasar, en çok 3). Üçte Q kurşunu herkesi deler.'},[('Q','Kapıkulu Nişanı','Diz çöker, fitili ateşler, uzun tüfekle tek ağır kurşun atar. Mehter tamsa kurşun hepsini deler.','thousandCuts'),('F','Saf Düzeni','Arkasında üç yeniçeri saf tutar; kılıcı her indirdiğinde bir yaylım ateşi açılır.','coffinShield'),('R','Şahi Topu','Tunç şahi topu sahneye çekilir, tek gülle önündeki her şeyi delip geçer ve patlar.','valhallaCall')])
kart('wallace',{'meleeDesc':'Kılıcın ağırlığıyla dönen geniş savurmalar: tırpan, değirmen, Stirling. Yavaş ama durdurulamaz.','rangedDesc':'Targe kalkanını savurur; kalkan dört düşmana kadar seker ve koluna döner.','specialName':'Yayla Gaydası','specialShort':'Gayda çalar: düşmanlar kaçar, kendisi iyileşir','passiveName':'Yayla Öfkesi','passiveDesc':'Vuruldukça öfkesi birikir (+%40 hasara kadar). Dolunca ilk ağır vuruş yerden kaya sırtı kaldırır.'},[('Q','Dönen Claymore','Dev kılıcını fırlatır; kılıç döne döne gider, önüne geleni biçer ve eline geri döner.','tectonicCrush'),('F','Yayla Gaydası','Kılıcını toprağa saplayıp gayda çalar. Düşmanlar kaçışır, canı yenilenir, hasar yarıya iner.','titanFortress'),('R','Klanın Hücumu','Sisin içinden dokuz klan savaşçısı koşup önündeki her şeyi ezer geçer.','valhallaCall')])
kart('kedikral',{'meleeDesc':'Tembel tek pati, birden üç tırmık, sonra üstüne atlayıp takla. Koşarken dört ayağa iner.','rangedDesc':'Asasıyla yün yumağı vurur; yumak yuvarlanır, iki düşmanı ipe dolayıp kıpırdatmaz.','specialName':'Taht Molası','specialShort':'Tahtına oturur: düşmanlar eğilir, sonra tahtı tekmeler','passiveName':'Dokuz Can','passiveDesc':'Öldürücü darbede bir can harcayıp ayağa kalkar (%30 can). Dokuz canı vardır, iki can arası 20 saniye.'},[('Q','Pusu','Sıçrayıp gözden kaybolur, önündeki düşmanın tepesine dört pati iner.','thousandCuts'),('F','Taht Molası','Tahtına kurulup esner. Çevresindekiler eğilir ve %35 fazla hasar alır; sıkılınca tahtı üstlerine tekmeler.','titanFortress'),('R','Dev Kral','8 saniye dev bir kediye dönüşür: her adımı ezer, her pençesi ekranı keser, daha az hasar alır.','valhallaCall')])
# ---------- İLK KAHRAMANLAR ----------
ek("    /* ---------- AŞAMA 22 (V3.0 STAGE 02)",R('ilk.js'))
for h,k in(('valkyrie','q'),('demonlord','q'),('frostpriestess','q'),('valkyrie','r'),('demonlord','r')):
    ek("if (hero.id === 'kedikral') { this.kedikralSkill(p, '%s', dmgMult); }"%k,"if (hero.id === '%s') { this.ikSkill(p, '%s', dmgMult); } else "%(h,k))
ek("    // YENİÇERİ · WALLACE · KEDİ KRAL: birbirine",R('ilk_skill.js'))
ek("      if (hero.id === 'deagle') this.deagleTick(p, dt);\n","      this.ikTick(p, dt);\n")
rep("else if (p.hero.id === 'wallace' && p.walDolu && d.sh >= 10) this.walOfkeAt(p);","else if (p.hero.id === 'wallace' && p.walDolu && d.sh >= 10) this.walOfkeAt(p); else this.ikVurus(p, e, e.kyHit && e.kyHit.back);")
ek("      if (/^(wallace|kedikral)$/.test(p.hero.id)","      if (/^(golem|frostpriestess|chronowarlock)$/.test(p.hero.id) && !(p.perfectDodgeWindow > 0) && !p.blocking) { dmg = this.ikHasar(p, dmg, attacker); if (dmg < 0) return; }\n")
rep("      } else if (v.kind === 'ucDuman') {","      } else "+R('ilk_vfx.js').rstrip().rsplit('}',1)[0].rstrip()+"\n      } else if (v.kind === 'ucDuman') {") if s.count("      } else if (v.kind === 'ucDuman') {")==1 else 1/0
def pasif(id,ad,ac,D={},S={}):
    global s
    a=s.index("      id: '%s',\n      name:"%id);b=s.index("      quotes: [",a);t=s[a:b];assert 'passiveName' not in t
    i=t.index("      skills: [");t=t[:i]+"      passiveName: %s,\n      passiveDesc: %s,\n"%(json.dumps(ad,ensure_ascii=False),json.dumps(ac,ensure_ascii=False))+t[i:]
    for k,v in D.items():
        t,n=re.subn(r"(      %s: )'(?:[^'\\\\]|\\\\.)*'"%k,lambda m:m[1]+json.dumps(v,ensure_ascii=False),t,count=1);assert n==1,(id,k)
    for k,(n1,sh) in S.items():
        t,n=re.subn(r"(\{ key: '%s', name: )'(?:[^'\\\\]|\\\\.)*', short: '(?:[^'\\\\]|\\\\.)*'"%k,lambda m:m[1]+json.dumps(n1,ensure_ascii=False)+", short: "+json.dumps(sh,ensure_ascii=False),t,count=1);assert n==1,(id,k)
    s=s[:a]+t+s[b:]
pasif('valkyrie','Göğün Kızı','Havadayken her yakın vuruşu ek ışık hasarı verir ve onu havada tutar.',{},{'Q':('Şimşek Binişi','Mızrağıyla yatay uçar, önüne geleni sürükler, yıldırımla göğe fırlatır'),'R':('Valhalla Mızrağı','Işık kanatlarıyla yükselir; dev mızrak iner ve saplı kaldıkça çevresini vurur')})
pasif('demonlord','Köz','Vurdukça kılıcının közü kızar. Dolunca o vuruş büyük bir patlamaya döner.',{'meleeDesc':'Pençe → Boynuz → Zemin kıran Kıyamet İndirişi. Kılıcını sürükler, önce eliyle ve boynuzuyla döver.'},{'Q':('Hükmün Eli','Yerden çıkan magma el düşmanı yakalar, sıkar ve yere çarpar'),'R':('Cehennem Kapısı','Arkasında kapı açılır; içindeki yaratık önündeki her şeyi yakar')})
pasif('frostpriestess','Buz Kabuğu','Dokuz saniyede bir ilk darbeyi buzdan kabuğu karşılar, vuran donar.',{},{'Q':('Buz Aynası','Önüne buz duvar diker: düşmanı ve mermiyi durdurur; yanında vurunca kırılıp ileri saçılır')})
pasif('shinobi','Sırttan Vuruş','Arkası dönük düşmana vurduğunda ikinci bir gizli kesik atar.')
pasif('golem','Taş Kabuk','Bir saniye kıpırdamazsa kabuk bağlar: yüzde kırk beş daha az hasar alır, kabukla attığı ilk vuruş yeri sarsar.')
pasif('chronowarlock','Geri Sarma','Canı dörtte birin altına inecekken zaman üç saniye geri sarar; eski yerine ve canına döner. Yirmi saniyede bir.')
# ---------- CANLI SAHNE ----------
import json
rep("window.KadimAnim = { ozel: Ozel,","window.KadimAnim = { sd: SD, ozel: Ozel,")
rep("        if (Kale.on(biome)) { Kale.ucurum(ctx, pit, time); continue; }","        if (Kale.on(biome)) { Kale.ucurum(ctx, pit, time); continue; }\n        if (SD.on(biome)) { SD.ucurum(ctx, pit, biome.id, time); continue; }")
rep("        if (Kale.on(biome)) { Kale.s(ctx, 'dokuk',","        if (SD.on(biome)) { const q = cp._q || (cp._q = { oneWay: true, w: cp.w, h: 18 }); q.x = cp.x; q.y = cp.y; SD.platform(ctx, q, SD.on(biome), time, null); ctx.strokeStyle = cp.state === 'shaking' ? '#FFE0A0' : 'rgba(6,10,18,.8)'; ctx.lineWidth = 2.4; ctx.beginPath(); for (const u of [0.28, 0.6]) { ctx.moveTo(cp.x + cp.w * u, cp.y - 1); ctx.lineTo(cp.x + cp.w * u + 8, cp.y + 8); ctx.lineTo(cp.x + cp.w * u - 2, cp.y + 17); } ctx.stroke(); ctx.restore(); continue; }\n        if (Kale.on(biome)) { Kale.s(ctx, 'dokuk',")
ek("  const Olay = {\n",R('sahne.js').replace("'@@SD@@'",json.dumps(json.load(open(VERI+'sd.json')))))
rep("    if (Kale.on(biome)) { Kale.platform(ctx, plat, time, player); return; }\n","    if (Kale.on(biome)) { Kale.platform(ctx, plat, time, player); return; }\n    { const sa = SD.on(biome); if (sa) { SD.platform(ctx, plat, sa, time, player); return; } }\n")
rep("      drawSeamlessParallaxImage(ctx, vistaImg, camX, camY, vw, vh, 0.07, 0.03, 1.12, 0.34, 1);\n","      drawSeamlessParallaxImage(ctx, vistaImg, camX, camY, vw, vh, 0.07, 0.03, 1.12, 0.34, 1);\n      SD.canli(ctx, id, vistaImg, camX, camY, vw, vh, time);\n")
rep("    if (id === 'glacier' || id === 'multiverse') {\n      ctx.save();\n      ctx.globalCompositeOperation = 'lighter';\n      ctx.globalAlpha = (hasVista","    if ((id === 'glacier' || id === 'multiverse') && !(SD.var && hasVista)) {\n      ctx.save();\n      ctx.globalCompositeOperation = 'lighter';\n      ctx.globalAlpha = (hasVista")
rep("Olay.adim(this, simDt);","Olay.adim(this, simDt); SD.adim(this, simDt);")
rep("      Harita.arka(ctx, this, this.time);\n","      SD.arka(ctx, this, this.time); Harita.arka(ctx, this, this.time);\n")
rep("      drawProps(ctx, this.level.props, biome, this.time);\n","      SD.sus(ctx, this, this.time);\n      drawProps(ctx, this.level.props, biome, this.time);\n")
rep("    if (GFX.layers() < 8) return;\n    const id = biome.id;\n    const wind","    if (GFX.layers() < 8) return;\n    if (SD.on(biome)) { SD.onplan(ctx, biome.id, camX, camY, vw, vh, time); return; }\n    const id = biome.id;\n    const wind")
rep("    kabuk() { return this.doku(","    kabuk() { if (SD.T.kabuk1) return SD.T.kabuk1; return this.doku(")
rep("    kaya(ad, R) { return this.doku(","    kaya(ad, R) { const sd = { mag: 'buz', castle: 'evren', forest: 'orman', glacier: 'buz', evren: 'evren' }[ad]; if (SD.T[sd + '_dolgu1']) return SD.T[sd + '_dolgu1']; return this.doku(")
rep("    yaprak(R, n) { return this.doku(","    yaprak(R, n) { if (SD.T.yaprak0) return SD.T['yaprak' + n % 2] || SD.T.yaprak0; return this.doku(")
rep("const k = this.kabuk(); g.fillStyle = '#0C1A17';","const k = this.kabuk(); g.fillStyle = SD.T.kabuk1 ? (this._kp = this._kp || g.createPattern(k, 'repeat')) : '#0C1A17';")
rep("g.fillStyle = i % 2 ? '#2B6E94' : '#1E557A'; g.beginPath(); g.moveTo(x, y);","if (SD.T.kristal) { const kb = h / 200; this.isi(g, x + 18, y - h * 0.5, 70, 'rgba(90,200,255,.13)'); g.globalAlpha = 0.8; g.drawImage(SD.T.kristal, 0, 0, 240, 216, x + 18 - 120 * kb, y - 212 * kb, 240 * kb, 216 * kb); g.globalAlpha = 1; continue; } g.fillStyle = i % 2 ? '#2B6E94' : '#1E557A'; g.beginPath(); g.moveTo(x, y);")
rep("g.fillStyle = j & 1 ? '#2B6E94' : '#1E557A'; g.beginPath();","if (SD.T.kristal) { const kb = H / 180; g.globalAlpha = 0.85; g.drawImage(SD.T.kristal, 0, 0, 240, 216, x + 20 - 120 * kb, q.y - 210 * kb, 240 * kb, 216 * kb); g.globalAlpha = 1; continue; } g.fillStyle = j & 1 ? '#2B6E94' : '#1E557A'; g.beginPath();")
rep("      } else if (v.kind === 'ucDuman') {","      } else "+R('sahne_vfx.js').rstrip().rsplit('}',1)[0].rstrip()+"\n      } else if (v.kind === 'ucDuman') {")
# ---------- BOSS ZORLUĞU ----------
rep("const hp = Math.round(def.hp * (1 + stageIdx * 0.14) * diff.hpMult);","const hp = Math.round(def.hp * 2.2 * (1 + stageIdx * 0.14) * diff.hpMult);")
rep("    const hp = Math.round(def.hp * diff.hpMult);\n    const bossMeta","    const hp = Math.round(def.hp * 4 * diff.hpMult);\n    const bossMeta")
rep("      maxStagger: 100 + stageIdx * 24,","      maxStagger: 170 + stageIdx * 34,")
rep("      damage: 22 + stageIdx * 4,","      damage: 27 + stageIdx * 5,")
rep("      boss.brokenTimer = 3.5;","      boss.brokenTimer = boss.isHeroRival ? 3.5 : 2.5; boss.bsKir = 9;")
rep("      if (e.isBoss && e.hp > 0 && e.brokenTimer <= 0) {\n","      if (e.isBoss && e.hp > 0 && e.brokenTimer <= 0 && !(e.bsKir > 0 && !e.isHeroRival)) {\n")
rep("      } else {\n        e.hp -= dmg;\n      }\n","      } else {\n        if (e.isBoss && !e.isHeroRival) dmg = this.bossDiren(e, dmg);\n        e.hp -= dmg;\n      }\n")
rep("      const tempo = diff.bossTempo || 1.0;\n      b.atkCd = Math.max(0, b.atkCd - dt);","      const tempo = 0.86 / (diff.bossTempo || 1.0); // büyük bossTempo = daha hızlı boss\n      b.atkCd = Math.max(0, b.atkCd - dt);")
rep("          b.atkCd = (b.phase === 3 ? 0.88 : b.phase === 2 ? 1.08 : 1.55) * tempo;","          b.atkCd = (b.phase === 3 ? 0.88 : b.phase === 2 ? 1.08 : 1.55) * tempo; b.bsZin = b.phase >= 2 && !b.bsZin && Math.random() < (b.phase === 3 ? 0.55 : 0.35); if (b.bsZin) b.atkCd = 0.36; // art arda ikinci saldırı")
rep("        if (e.isBoss && e.phaseAnimTimer > 0) {\n","        if (e.isBoss && !e.isHeroRival) this.bossTik(e, dt);\n        if (e.isBoss && e.phaseAnimTimer > 0) {\n")
ek("    triggerBossStaggerBreak(boss) {","""    bossDiren(e, dmg) { // tek vuruşta erimeyi önler: vuruş tavanı, patlama direnci, faz kapısı
      const M = e.maxHp, T = this.time; if (e.phaseAnimTimer > 0) { if (!(e.bsYz > T)) { e.bsYz = T + 0.6; this.spawnFloatText(e.x, e.y - e.h - 40, 'ETKİLENMİYOR', '#FDE047', false); } return 0; }
      const kir = e.brokenTimer > 0 ? 1.6 : 1; dmg = Math.min(dmg, M * (e.isMiniBoss ? 0.12 : 0.08) * kir);
      if (!(e.bsPt > T)) { e.bsPt = T + 1.6; e.bsPn = 0; } const L = M * (e.isMiniBoss ? 0.2 : 0.1) * kir, ic = Math.max(0, Math.min(dmg, L - e.bsPn)); dmg = ic + (dmg - ic) * 0.12; e.bsPn += dmg;
      const K = e.isMiniBoss ? (e.phase2Triggered ? 0 : 0.5) : !e.phase2Triggered ? 0.6 : !e.phase3Triggered ? 0.28 : 0; if (K) dmg = Math.min(dmg, Math.max(0, e.hp - Math.floor(M * K)));
      return Math.max(1, Math.round(dmg));
    },
    bossTik(e, dt) { // sersemletme zinciri kurulamaz
      if (e.bsKir > 0) e.bsKir -= dt; if (e.bsBag > 0) { e.bsBag -= dt; e.stunTimer = 0; e.freezeTimer = 0; e.rootTimer = 0; return; } if (e.brokenTimer > 0) return;
      if (e.stunTimer > 0 || e.freezeTimer > 0) { e.bsS = (e.bsS || 0) + dt; if (e.bsS > 1.1) { e.bsS = 0; e.bsBag = 4; e.stunTimer = 0; e.freezeTimer = 0; this.spawnFloatText(e.x, e.y - e.h - 40, 'DİRENDİ', '#FDE047', true); } } else e.bsS = Math.max(0, (e.bsS || 0) - dt * 0.3);
    },

""")
# ---------- MOBİL: zıplama/eğilme/atılma sol çubukta ----------
rep("""Input.setTouch('left', this.on && x < -0.24); Input.setTouch('right', this.on && x > 0.24); Input.setTouch('down', this.on && y > 0.62 && Math.abs(x) < 0.72); },""",
"""const es = Math.abs(y) > 0.6 ? 0.34 : 0.24; Input.setTouch('left', this.on && x < -es); Input.setTouch('right', this.on && x > es); this.jest(x, y); },
    // Çubuk hareketleri: yukarı it = zıpla (merkeze dönmeden yeniden it = çift zıpla), aşağı = eğil / havada hızlı in, iki kez aşağı = platformdan in, yana iki kez = atıl
    ziA: 0, ziT: 0, ziBit: 0, ucY: 0, dipY: 0, asA: 0, asT: -9e9, asB: 0, yaD: 0, yaT: -9e9, ry: 0,
    jest(x, y) {
      const t = performance.now(), G = Game, p = G.player, r = this.on ? this.ry : 0, nisan = !!(p && p.bashState && p.bashState.active), isik = (k, v) => this.cb && this.cb.classList.toggle(k, !!v);
      if (nisan) { this.zipBirak(1); this.dipY = r; } // fenerde çubuk yalnızca nişan alır
      else if (this.ziA) { this.ucY = Math.min(this.ucY, r); if (r > -0.34 || r > this.ucY + 0.34) { this.ziA = 0; this.dipY = r; this.ziBit = Math.max(t, this.ziT + 90); isik('yuk', 0); } }
      else { this.dipY = Math.max(this.dipY, r); if (this.on && r < -0.5 && this.dipY - r > 0.24) { this.ziA = 1; this.ziBit = 0; this.ziT = t; this.ucY = r; Input.setTouch('jump', false); Input.setTouch('jump', true); isik('yuk', 1); this.titre(); } }
      const up = 'Touch_up'; if (this.on && r < -0.7 && Math.abs(x) < 0.45) Input.keys.add(up); else Input.keys.delete(up);
      const a = this.on && !nisan && (this.asA ? y > 0.42 : y > 0.6) && Math.abs(x) < 0.78;
      if (a && !this.asA) { const cift = t - this.asT < 430; this.asT = t; this.asB = t; if (p && G.state === 'PLAYING') { if (p.onGround) { if (cift) this.inis(p); } else if (p.dashTimer <= 0 && !p.climbing && !p.inDeepWater && !p.wallSlideDir && !(p.kyEagle > 0) && p.vy > -260 && p.vy < 560) p.vy = 560; } }
      this.asA = a ? 1 : 0; Input.setTouch('down', a); isik('asa', a);
      const d = this.on && Math.abs(x) > 0.72 && Math.abs(y) < 0.5 ? Math.sign(x) : 0;
      if (d && this.yaD === 0) { if (this.yaS === d && t - this.yaT < 380 && !nisan) { Input.justPressed.add('Touch_dash'); this.yaT = -9e9; this.titre(); } else { this.yaS = d; this.yaT = t; } this.yaD = d; } else if (Math.abs(x) < 0.34) this.yaD = 0;
    },
    titre() { try { navigator.vibrate && navigator.vibrate(8); } catch (_) {} },
    zipBirak(hemen) { this.ziA = 0; if (hemen) { this.ziBit = 0; Input.setTouch('jump', false); } if (this.cb) this.cb.classList.remove('yuk'); },
    inis(p) { const q = Game.level.platforms.find((q) => q.oneWay && Math.abs(p.y - q.y) < 6 && p.x > q.x - 12 && p.x < q.x + q.w + 12); if (q) { Input.setTouch('down', true); p.jumpBufferTimer = 0.1; this.asB = 9e15; } return !!q; },
    adim(p) { const t = performance.now(); if (this.ziBit && t >= this.ziBit) { this.ziBit = 0; if (!this.ziA) Input.setTouch('jump', false); } if (this.asA && p.onGround && t - this.asB > 520) this.inis(p); },""")
rep("tasi(e) { let x = (e.clientX - this.x0) / this.R, y = (e.clientY - this.y0) / this.R;","tasi(e) { let x = (e.clientX - this.x0) / this.R, y = (e.clientY - this.y0) / this.R; this.ry = clamp(y, -1.5, 1.5);")
rep("      if (!Game.touchVisible || !this.vur) return; const yaz","      if (!Game.touchVisible || !this.vur) return; this.adim(p); const yaz")
rep("window.addEventListener('blur', () => { son(); this.birak(); });","window.addEventListener('blur', () => { son(); this.zipBirak(1); this.birak(); });")
rep("cb.classList.add('on'); this.tasi(e); });","cb.classList.add('on'); this.dipY = 0; this.ziA = 0; this.tasi(e); this.ipucu(); });")
rep("    uygulama() { return !!navigator.standalone","""    ipucu() { if (this._ip) return; this._ip = 1; try { if (localStorage.getItem('kadim_cubuk_ipucu')) return; localStorage.setItem('kadim_cubuk_ipucu', '1'); } catch (_) {} this.not('Sol çubuk: yukarı it zıpla, tekrar it çift zıpla. Aşağı it eğil, iki kez aşağı it platformdan in. Yana iki kez it atıl.'); },
    zipDugme(ac, yaz) { document.getElementById('touch-controls').classList.toggle('zip-var', ac); if (yaz) try { localStorage.setItem('kadim_zip_dugme', ac ? '1' : '0'); } catch (_) {} },
    uygulama() { return !!navigator.standalone""")
rep("      // Duraklat menüsünde ses ve dokunmatik ayarı\n","""      let zd = false; try { zd = localStorage.getItem('kadim_zip_dugme') === '1'; } catch (_) {} this.zipDugme(zd);
      { const r = $('#btn-pause-restart'), b = document.createElement('button'), ad = () => { b.textContent = 'Zıplama Düğmesi: ' + (zd ? 'Açık' : 'Kapalı (sol çubuk)'); }; b.type = 'button'; b.id = 'dk-zip-ayar'; b.className = 'btn-secondary'; b.style.width = '100%'; ad(); b.addEventListener('click', () => { zd = !zd; this.zipDugme(zd, true); ad(); }); r.parentElement.insertBefore(b, r); }
      // Duraklat menüsünde ses ve dokunmatik ayarı
""")
rep("Input.keys.has('ArrowUp') || Input.keys.has('PadUp')) && st < 3 ? 'atkUp'","Input.keys.has('ArrowUp') || Input.keys.has('PadUp') || Input.keys.has('Touch_up')) && st < 3 ? 'atkUp'")
rep('aria-hidden="true"><i></i><b></b></div>','aria-hidden="true"><i></i><svg class="dk-ok y" viewBox="0 0 24 24"><path d="m5 15 7-7 7 7"/></svg><svg class="dk-ok a" viewBox="0 0 24 24"><path d="m5 9 7 7 7-7"/></svg><b></b></div>')
for _d,_e,_y in (('jump','--a:-3;--r:69;--d:48','--a:-4;--r:132;--d:46'),('dash','--a:43;--r:69;--d:44','--a:-2;--r:75;--d:54'),('ranged','--a:3;--r:124;--d:42','--a:44;--r:77;--d:50'),('block','--a:90;--r:69;--d:44','--a:91;--r:75;--d:52'),('bash','--a:19;--r:174;--d:46','--a:30;--r:190;--d:50')):
    rep('data-dok="%s" style="%s"'%(_d,_e),'data-dok="%s" style="%s"'%(_d,_y))
for _d,_e,_y in (('0','--a:30;--r:122;--d:42','--a:21;--r:134;--d:47'),('1','--a:57;--r:122;--d:42','--a:45;--r:134;--d:47'),('2','--a:85;--r:124;--d:46','--a:70;--r:136;--d:51')):
    rep('data-yet="%s" style="%s"'%(_d,_e),'data-yet="%s" style="%s"'%(_d,_y))
rep("#touch-controls .dk-cubuk i{width:calc(104px","""#touch-controls [data-dok=jump]{display:none}#touch-controls.zip-var [data-dok=jump]{display:block}
#touch-controls .dk-ok{position:absolute;width:calc(20px*var(--k));height:calc(20px*var(--k));left:calc(-10px*var(--k));color:rgba(255,255,255,.5);filter:drop-shadow(0 1px 2px rgba(0,0,0,.8));transition:color .08s,transform .08s}
#touch-controls .dk-ok.y{top:calc(-49px*var(--k))}#touch-controls .dk-ok.a{top:calc(29px*var(--k))}
#touch-controls .yuk .dk-ok.y,#touch-controls .asa .dk-ok.a{color:#ffd98a;transform:scale(1.45)}
#touch-controls .dk-cubuk i{width:calc(104px""")
rep("const by = this.player.y - 98;","const by = this.player.y - 140;")
# Kale ay ışığı figürleri griye yıkıyordu: açık kat yarıya, koyu kat hafif
rep("g.addColorStop(0, 'rgba(176,212,255,.26)'); g.addColorStop(0.36, 'rgba(120,150,196,.05)'); g.addColorStop(0.62, 'rgba(14,22,42,.12)'); g.addColorStop(1, 'rgba(8,13,28,.46)')","g.addColorStop(0, 'rgba(176,212,255,.11)'); g.addColorStop(0.36, 'rgba(120,150,196,.02)'); g.addColorStop(0.62, 'rgba(14,22,42,.06)'); g.addColorStop(1, 'rgba(8,13,28,.32)')")
# ---------- SİDRA · YANKI · GPT ----------
ZEM=True
ZR=lambda f:R(f) if ZEM else ''
ek("    /* ---------- AŞAMA 22 (V3.0 STAGE 02)",R('ortak.js')+R('sidra.js').replace('__SIDRA_POZ__',R('sidra_poz.json').strip())+R('yanki.js')+R('gpt.js')+R('claude.js').replace('__CLAUDE_POZ__',R('claude_poz.json').strip())+R('alaz.js')+ZR('zemheri.js')+R('poyraz.js')+R('tulpar.js')+R('ebren.js')+R('vakit.js')+R('samyeli.js')+R('zigana.js')+R('studyo.js')+R('anka.js'))
rep("J.pr = clamp(g('pr'), ...LIM.pr);","J.pr = clamp(g('pr'), ...(Q.limPr || LIM.pr));")
for h,prof,muz,un,un2,gb,gb2,vo,yer in(
 ('sidra',"k: 'vanguard', spd: 1.02, wDrop: 4, dip: 4, restStyle: 'plant', lbl: 'Kubbe ölçümcüsü'",'light','Kubbenin Son Ölçüsü','Last Measure of the Dome','Yıkılan Kubbenin Hesabı','Reckoning of the Dome','Kubbe çöktü. Hatayı bulmak için elinde yalnızca bir pergel kaldı. Sidra Kors!','Askıdaki Şehirler'),
 ('yanki',"k: 'agile', spd: 0.92, wDrop: 0, dip: 2, restStyle: 'plant', lbl: 'Son yankı'",'wind','Silinen Evrenin Sesi','Voice of the Erased World','Cevap Bekleyen Nota','The Note That Waits','Bir evren sustu, yalnızca sesi kaldı. Dinle. Yankı!','Silinen Evren'),
 ('gpt',"k: 'colossus', spd: 1.12, wDrop: 6, dip: 6, restStyle: 'kneel', lbl: 'Basınç ustası'",'wind','Son Vardiya','The Last Shift','Karanlık Akan Borular','Pipes That Ran Dark','Kırk yıl suyu o tuttu. Şimdi sızıntının kaynağına yürüyor. GPT!','Batık Pompa İstasyonu'),
 ('claude',"k: 'agile', spd: 0.96, wDrop: 0, dip: 2, restStyle: 'plant', lbl: 'Kantarcı'",'wind','Boş Kefenin Hesabı','Account of the Empty Pan','Terazan’ın Denk Kefesi','The Level Scales of Terazan','Ağırlığını şehrine bıraktı. Şimdi herkesi tek tek tartacak. Claude!','Asılı Çarşı'),
 ('alaz',"k: 'agile', spd: 0.94, wDrop: 0, dip: 4, restStyle: 'crouch', lbl: 'Yangın gözcüsü'",'fire','Kulenin Son Ateşi','Last Fire of the Tower','İçinde Yanan Şehir','The City Within','Bir şehrin yangınını içine çekti. Gökyüzü tutuşuyor. Alaz!','Kül Kulesi'))+((('zemheri',"k: 'agile', spd: 0.88, wDrop: 0, dip: 4, restStyle: 'crouch', lbl: 'Göl postacısı'",'ice','Teslim Edilmeyen Mektup','The Undelivered Letter','Buzun Altındaki Işık','Light Beneath the Ice','Göl onu aldı, sonra geri verdi. Çantasında hâlâ mektuplar var. Zemheri!','Kırık Göl'),
 ('poyraz',"k: 'vanguard', spd: 1.0, wDrop: 2, dip: 3, restStyle: 'plant', lbl: 'Gök korsanı'",'light','Kırk Kişilik Halat','The Rope of Forty','Seher Çanı','The Bell of Seher','Gemisini fırtınada yitirdi. Şimdi fırtınanın kendisi oldu. Kaptan Poyraz!','Yıldız Denizi'),
 ('tulpar',"k: 'agile', spd: 0.96, wDrop: 2, dip: 3, restStyle: 'crouch', lbl: 'Kanatlı alp'",'wind','Kuleden Atlayan','The One Who Leapt','İkinci Çift Kanat','The Second Pair of Wings','Kuleden atladı, düşmedi. Yanında üç ata uçuyor. Tulpar!','Kuleler Şehri'),
 ('ebren',"k: 'colossus', spd: 0.98, wDrop: 0, dip: 6, restStyle: 'crouch', lbl: 'Billur ejder'",'light','Bütün Dünyaların Ejderi','Dragon of All Worlds','Dökülen Pullar','The Fallen Scales','Gök onun sırtında dönerdi. Yarık onu uyandırdı. Evren!','Yıldızlar Arası Boşluk'),
 ('vakit',"k: 'vanguard', spd: 1.04, wDrop: 2, dip: 2, restStyle: 'plant', lbl: 'Vakit bekçisi'",'light','Durmuş Saatlerin Bekçisi','Keeper of Stopped Clocks','Yarım Kalan Hece','The Unfinished Word','Meydanın saati durdu. Yalnız o yürümeye devam etti. Muvakkit!','Durmuş Saatler Meydanı'),
 ('samyeli',"k: 'agile', spd: 0.9, wDrop: 0, dip: 5, restStyle: 'crouch', lbl: 'Çöl gezgini'",'fire','Fırtınadan Çıkan','Out of the Storm','Kumun Altındaki Sokak','The Street Beneath the Sand','Şehrini kum yuttu. O, fırtınanın içine geri döndü. Samyeli!','Batık Çöl Şehri'),
 ('zigana',"k: 'colossus', spd: 0.98, wDrop: 4, dip: 6, restStyle: 'crouch', lbl: 'Orman kaplanı'",'wind','Sisin Bekçisi','Warden of the Mist','Kükremeye Gelen Ses','The Answering Roar','Sis onun evi. Deniz onun yolu. Kaçacak yer yok. Zigana!','Sisli Orman Tapınağı'),
 ('studyo',"k: 'agile', spd: 1.04, wDrop: 0, dip: 5, restStyle: 'kneel', lbl: 'Koruma birimi'",'light','Son Koruma Birimi','The Last Guardian Unit','Haritadaki Işıklar','Lights on the Map','Şehir düştü. O ayakta kaldı. Emri hâlâ geçerli: koru. Studio sıfır bir!','Düşen Şehir 2050'),
 ('anka',"k: 'agile', spd: 1.08, wDrop: 0, dip: 5, restStyle: 'kneel', lbl: 'Kül muhafızı'",'fire','Kül Muhafızı','The Ash Guardian','Yanık Köyün Ninnisi','The Lullaby of the Burnt Village','Yandı, küle döndü, yine kalktı. Kanatlarını açtığında gece gündüz olur. Karşınızda Anka!','Küllenen Kaf Dağı')) if ZEM else ()):
    ek("    for (const k in RIGS) { const im = new Image();","    RIGS.%s = "%h+R('atlas_%s.json'%h).strip()+";\n")
    ek("        boru: { k: 'agile', spd: 0.92,","        %s: { %s },\n"%(h,prof))
    i=s.index("      id: 'boru',\n");i=s.rindex("    {\n",0,i);s=s[:i]+R(h+'_char.js')+s[i:]
    ek("    boru: 'data:image/webp","    %s: '"%h+R('port_%s.txt'%h).strip()+"',\n")
    ek("boru: 'ice', wallace","%s: '%s', "%(h,muz));ek("'boru', 'wallace', 'yeniceri'","'%s', "%h)
    ek("    boru:      { tr: 'Sınırın Son Nöbeti',","    %s: { tr: '%s', en: '%s' },\n"%(h,un,un2))
    ek("        boru:     { tr: 'Sessiz Kalan Telsiz',","        %s: { tr: '%s', en: '%s' },\n"%(h,gb,gb2))
    ek("      boru: {\n        videoUrl:","      %s: {\n        videoUrl: './assets/char-videos/%s.mp4',\n        voiceover: '%s',\n        scene: '%s'\n      },\n"%(h,h,vo,h))
    i=s.index("    boru: { ad: 'Börü', gelis:");s=s[:i]+R(h+'_hikaye.txt').rstrip('\n')+"\n"+s[i:]
    for k,m_ in(('q','dmgMult'),('r','dmgMult'),('f','1')):
        ek("if (hero.id === 'boru') { this.boruSkill(p, '%s', %s); }"%(k,m_),"if (hero.id === '%s') { this.%sSkill(p, '%s', %s); } else "%(h,h,k,m_))
    ek("if (hero.id === 'boru') this.boruTick(p, dt); else","if (hero.id === '%s') this.%sTick(p, dt); else "%(h,h))
    ek("boru:'Sınır Karakolu',","%s:'%s',"%(h,yer))
ek("    // BÖRÜ: G3 (mermi,",R('yeni_skill.js')+R('claude_skill.js')+R('alaz_skill.js')+ZR('zemheri_skill.js')+R('poyraz_skill.js')+R('tulpar_skill.js')+R('ebren_skill.js')+R('vakit_skill.js')+R('samyeli_skill.js')+R('zigana_skill.js')+R('studyo_skill.js')+R('anka_skill.js'))
ek("      if ((hero.id === 'wallace' || hero.id === 'kedikral') && !fromClone) { p.rangedCd","      if (/^(sidra|yanki|gpt|claude|alaz|zemheri|poyraz|tulpar|ebren|vakit|samyeli|zigana|studyo|anka)$/.test(hero.id) && !fromClone) { p.rangedCd = hero.rangedCd; if (!/^(alaz|zemheri|poyraz|tulpar|ebren|vakit|samyeli|zigana|studyo|anka)$/.test(hero.id)) p.kyOz = ['throw', 4]; this[hero.id + 'Skill'](p, 'e', 1); return; }\n")
ek("      if (p.hero.id === 'wallace') return 1 + 0.4","      if (p.hero.id === 'yanki') return p.yaRez >= 50 ? 1.12 : p.yaRez >= 25 ? 1 : 0.85;\n")
ek("      if (/^(wallace|kedikral)$/.test(p.hero.id) && !(p.perfectDodgeWindow","      if (/^(yanki|gpt|claude)$/.test(p.hero.id) && !(p.perfectDodgeWindow > 0) && !p.blocking) dmg = this.yeHasar(p, dmg);\n      if (p.hero.id === 'ebren' && !p.blocking) dmg = this.ejHasar(p, dmg);\n      if (p.hero.id === 'vakit' && !(p.perfectDodgeWindow > 0) && !p.blocking) { dmg = this.mvHasar(p, dmg); if (dmg < 0) return; }\n      if (p.hero.id === 'zigana' && !p.blocking) dmg = this.zgHasar(p, dmg);\n      if (p.hero.id === 'studyo' && !p.blocking) dmg = this.stHasar(p, dmg);\n      if (p.hero.id === 'anka' && !(p.perfectDodgeWindow > 0) && !p.blocking) { dmg = this.aqHasar(p, dmg); if (dmg < 0) return; }\n")
rep("        if (p.hero.id === 'yeniceri') this.registerYeniceriHit(p); else","        if (/^(sidra|yanki|gpt|claude)$/.test(p.hero.id)) this.yeVurus(p, e); else if (p.hero.id === 'yeniceri') this.registerYeniceriHit(p); else")
rep("      } else if (v.kind === 'boDunya') {","      } else "+R('yeni_vfx.js').rstrip().rsplit('}',1)[0].rstrip()+"\n      } else "+R('claude_vfx.js').rstrip().rsplit('}',1)[0].rstrip()+"\n      } else "+R('alaz_vfx.js').rstrip().rsplit('}',1)[0].rstrip()+("\n      } else "+R('zemheri_vfx.js').rstrip().rsplit('}',1)[0].rstrip()+"\n      } else "+R('poyraz_vfx.js').rstrip().rsplit('}',1)[0].rstrip()+"\n      } else "+R('tulpar_vfx.js').rstrip().rsplit('}',1)[0].rstrip()+"\n      } else "+R('ebren_vfx.js').rstrip().rsplit('}',1)[0].rstrip()+"\n      } else "+R('vakit_vfx.js').rstrip().rsplit('}',1)[0].rstrip()+"\n      } else "+R('samyeli_vfx.js').rstrip().rsplit('}',1)[0].rstrip()+"\n      } else "+R('zigana_vfx.js').rstrip().rsplit('}',1)[0].rstrip()+"\n      } else "+R('studyo_vfx.js').rstrip().rsplit('}',1)[0].rstrip()+"\n      } else "+R('anka_vfx.js').rstrip().rsplit('}',1)[0].rstrip())+"\n      } else if (v.kind === 'boDunya') {")
rep("pr.kind === 'fitilBomba' || pr.kind === 'capa'","pr.kind === 'fitilBomba' || pr.kind === 'capa' || pr.kind === 'gpSu' || pr.kind === 'clDirhem' || pr.kind === 'alTop' || pr.kind === 'zeMek' || pr.kind === 'zeKiy' || pr.kind === 'poTop' || pr.kind === 'poDalga' || pr.kind === 'tuYilan' || pr.kind === 'tuTuy' || pr.kind === 'ejIsin' || pr.kind === 'mvAkrep' || pr.kind === 'smHilal' || pr.kind === 'zgHamsi' || pr.kind === 'stMer' || pr.kind === 'aqTuy'")
rep("              if (p) this.registerYeniceriHit(p);\n              if (typeof pr.pierceLeft","              if (p) this.registerYeniceriHit(p);\n              if (pr.degdi) pr.degdi(e);\n              if (typeof pr.pierceLeft")
rep("    triggerSpecial(p) {\n      const hero = p.hero;\n","    triggerSpecial(p) {\n      const hero = p.hero;\n      if (hero.id === 'claude' && p.clT) { this.clTetik(p); return; }\n")
rep("    } else if (pr.kind === 'boMermi') { ctx.rotate","    } else "+R('yeni_pr.js').strip().rsplit('}',1)[0].rstrip()+"\n    } else "+R('alaz_pr.js').strip().rsplit('}',1)[0].rstrip()+("\n    } else "+R('zemheri_pr.js').strip().rsplit('}',1)[0].rstrip()+"\n    } else "+R('poyraz_pr.js').strip().rsplit('}',1)[0].rstrip()+"\n    } else "+R('tulpar_pr.js').strip().rsplit('}',1)[0].rstrip()+"\n    } else "+R('ebren_pr.js').strip().rsplit('}',1)[0].rstrip()+"\n    } else "+R('vakit_pr.js').strip().rsplit('}',1)[0].rstrip()+"\n    } else "+R('samyeli_pr.js').strip().rsplit('}',1)[0].rstrip()+"\n    } else "+R('zigana_pr.js').strip().rsplit('}',1)[0].rstrip()+"\n    } else "+R('studyo_pr.js').strip().rsplit('}',1)[0].rstrip()+"\n    } else "+R('anka_pr.js').strip().rsplit('}',1)[0].rstrip())+"\n    } else if (pr.kind === 'boMermi') { ctx.rotate")
# ALAZ: serbest uçuş
rep("name = Q.kafa; // yüz ifadesi","name = Q.kafa; // yüz ifadesi\n      if (Q.degis && Q.degis[name]) name = Q.degis[name]; // el hali")
rep("if (e.kyGlide && CLIPS.glide) { n.name = 'glide'; return n; }","if (e.kyGlide && CLIPS.glide) { n.name = e.alHiz && CLIPS.ucus ? 'ucus' : 'glide'; return n; }")
rep("p.mistTimer <= 0 && !(p.kyEagle > 0)) {\n        p.vy *= Math.pow(0.42","p.mistTimer <= 0 && !(p.kyEagle > 0) && !p.alG) {\n        p.vy *= Math.pow(0.42")
rep("if (p.dashTimer <= 0 && p.mistTimer <= 0 && !(p.kyEagle > 0) && !p.climbing &&","if (p.dashTimer <= 0 && p.mistTimer <= 0 && !(p.kyEagle > 0) && !p.alG && !p.climbing &&")
rep("(p.kyEagle > 0 ? 1.35 : p.kyGlide ? 1.1 : 1)","(p.kyEagle > 0 ? 1.35 : p.alUc ? 1.3 : p.kyGlide ? 1.1 : 1)")
rep("!p.wallSlideDir && !(p.kyEagle > 0) && p.vy > -260 && p.vy < 560) p.vy = 560;","!p.wallSlideDir && !(p.kyEagle > 0) && !p.alUc && p.vy > -260 && p.vy < 560) p.vy = 560;")
rep("        if (/^(sidra|yanki|gpt|claude)$/.test(p.hero.id)) this.yeVurus(p, e);","        if (p.hero.id === 'poyraz') this.poVurus(p, e); else if (p.hero.id === 'tulpar') this.tuVurus(p, e); else if (p.hero.id === 'ebren') this.ejVurus(p, e); else if (p.hero.id === 'vakit') this.mvVurus(p, e); else if (p.hero.id === 'samyeli') this.smVurus(p, e); else if (p.hero.id === 'zigana') this.zgVurus(p, e); else if (p.hero.id === 'studyo') this.stVurus(p, e); else if (p.hero.id === 'anka') this.aqVurus(p, e); if (/^(sidra|yanki|gpt|claude)$/.test(p.hero.id)) this.yeVurus(p, e);")
assert s.count("hero.id === 'deagle' ? 3 : 2")==2;s=s.replace("hero.id === 'deagle' ? 3 : 2","/^(deagle|tulpar)$/.test(hero.id) ? 3 : 2")
# ZEMHERİ: kayma, buz basamağı, keskin bıçak
rep("          if (pCount >= 6) break;\n","          if (pCount >= 6) break;\n          if (pr.kind === 'zeMek' || pr.kind === 'zeKiy') { if (!game._zeIsik || game._zeIsik !== game.time) { game._zeIsik = game.time; pushLight(pr.x, pr.y, 80, '120, 195, 250', 0.2); } continue; }\n")
rep("mult = (p.powerBuffTimer > 0 ? 1.35 : 1) * (p.hellfireBuffTimer > 0 ? 1.30 : 1) * (p.hero.id === 'attila'","mult = (p.powerBuffTimer > 0 ? 1.35 : 1) * (p.hellfireBuffTimer > 0 ? 1.30 : 1) * (p.zeKes ? 1.5 : 1) * (p.smE ? 1 + 0.06 * p.smE : 1) * (p.zgSis > 0 ? 1.4 : 1) * (p.zgAv ? 1.12 : 1) * (p.stN ? 1 + 0.05 * p.stN : 1) * (p.aqN ? 1 + 0.03 * p.aqN : 1) * (p.hero.id === 'attila'")
rep("(p.onGround ? (p.ustBuz ? (moveDir !== 0 ? 6 : 2.6) : 19) : 11)","(p.onGround ? (p.zeKay ? (moveDir !== 0 ? 5.2 : 3.4) : p.ustBuz ? (moveDir !== 0 ? 6 : 2.6) : 19) : 11)")
rep("p.chargeT > 0 ? 0.12 : p.crouch ? 0.36","p.chargeT > 0 ? 0.12 : p.crouch ? (p.zeHiz > 0.3 ? 0.9 : 0.36)")
rep("p.alUc ? 1.3 :","p.alUc ? 1.3 : p.zgAv ? 1.16 : p.smE && !p.zeKay ? 1 + 0.035 * p.smE : p.zeKay ? 1 + 0.5 * p.zeHiz :")
rep("      for (const plat of this.level.platforms) checkLanding(plat, false);","      for (const plat of this.level.platforms) checkLanding(plat, false); if (p.zeBuz) for (const q of p.zeBuz) checkLanding(q, false);")
import re,json
rep("  const HERO_HD_PORTRAITS = new Proxy(","  window.kyHdYol = (id) => (window.KY_HD && window.KY_HD[id]) || (location.protocol === 'file:' ? '' : './assets/hd/' + id + '.webp'); // keskin görseller; dosyadan açınca gömülü olanlar kalır\n  const HERO_HD_PORTRAITS = new Proxy(")
if os.path.exists(VERI+'portre.json'):
    for k,v in json.load(open(VERI+'portre.json')).items():
        if k in('carmina','barut','boru','sidra','yanki','gpt','claude','alaz','zemheri','poyraz','tulpar','ebren','vakit','samyeli','zigana','studyo','anka'):continue
        s,n=re.subn(r"(\n    %s: ')data:image/webp;base64,[^']+'"%k,lambda m:m[1]+"data:image/webp;base64,"+v+"'",s,count=1);assert n==1,k
# yeni logo (hazirlik/logo.py üretir): ana menü başlığı
import re as _re,base64 as _b
_svg=_b.b64encode(open(VERI+'kadim-yarik-logo.svg','rb').read()).decode()
s,_n=_re.subn(r'<h1 class="g-logo" aria-label="Kadim Yarık">.*?</h1>',lambda m:'<h1 class="g-logo yeniLogo" aria-label="Kadim Yarık: Çoklu Evren"><img alt="" src="data:image/svg+xml;base64,'+_svg+'"></h1>',s,count=1,flags=_re.S);assert _n==1
rep("#screen-title .g-logo span{display:block","#screen-title .yeniLogo img{display:block;width:clamp(230px,33vw,560px);height:auto;margin:-2.2vw 0 -.6vw -2.4vw;filter:drop-shadow(0 8px 18px #000a);animation:kyLogo .9s cubic-bezier(.2,1.2,.4,1) both}@keyframes kyLogo{from{opacity:0;transform:scale(1.12);filter:brightness(2.6) blur(6px)}}@media(prefers-reduced-motion:reduce){#screen-title .yeniLogo img{animation:none}}@media(max-height:520px) and (orientation:landscape){#screen-title .yeniLogo img{width:min(24vw,calc(36vh*1.62));margin:0 0 -2px -10px}#screen-title .g-alt{display:none}}@media(max-aspect-ratio:11/10){#screen-title .yeniLogo img{width:min(78vw,480px);margin:0 auto}}\n#screen-title .g-logo span{display:block")
# açılış animasyonu
rep("  window.KadimAnim = { sd:",open(KY+'acilis.js',encoding='utf8').read().replace('__KATMAN__',open(VERI+'katman.json').read())+"  window.KadimAnim = { sd:")
rep("#screen-title .g-logo span{display:block","html.kyAc,html.kyAc body{background:#04050C!important}html.kyAc #screen-title{visibility:hidden}#kyAcilis{position:fixed;inset:0;z-index:2147483000;touch-action:none;cursor:pointer}#kyAcilis canvas{width:100%;height:100%;display:block}#kyAcilis button{position:absolute;right:max(18px,env(safe-area-inset-right));bottom:max(16px,env(safe-area-inset-bottom));padding:9px 16px;border:1px solid #ffffff40;border-radius:999px;background:#0a0d1a99;color:#fff;font:600 14px system-ui,sans-serif;opacity:0}\n#screen-title .g-logo span{display:block")
s=s.replace("</title>","</title>\n<script>/* açılış oynayacaksa menü hiç görünüp kaybolmasın */try{if(!sessionStorage.getItem('ky_acilis_v1')&&!matchMedia('(prefers-reduced-motion: reduce)').matches){document.documentElement.classList.add('kyAc');setTimeout(function(){document.documentElement.classList.remove('kyAc')},15000)}}catch(e){}</script>",1)
# seçim ekranı mini görselleri: tek stil (yk/mini.py üretir)
rep("im.src=HERO_HD_PORTRAITS[hero.id]||'';name.textContent","im.src=KY_MINI[hero.id]||HERO_HD_PORTRAITS[hero.id]||'';if(KY_MINI[hero.id])im.className='kyMini';name.textContent")
rep("  window.kyHdYol = (id) =>","  const KY_MINI = window.KY_MINI = "+open(KY+'mini.json').read()+"; // seçim ekranı mini görselleri\n  window.kyHdYol = (id) =>")
rep("#kyCast .kyList img{width:100%;height:100%;object-fit:cover;object-position:center 23%}","#kyCast .kyList img{width:100%;height:100%;object-fit:cover;object-position:center 23%}\n#kyCast .kyList img.kyMini{object-position:center 30%}")
# görsel parçalı yeni düşmanlar
_yd=json.dumps({k:json.load(open(KY+f'atlas_{k}.json'))['parts'] for k in('zangoc','vitray','kuklaci','arici','suluk','heykeltiras','zipkinci','katip','miknatis','hokkabaz','jeod','kul','sol','lev','jeod_fx','kul_fx','sol_fx','lev_fx','urazgan','ece','kervan','akboynuz','terazi','bingoz','kara','gece','boyunsuz','cene','bingoz_fx','kara_fx','gece_fx','boyunsuz_fx','cene_fx','bent','bent_fx','gok','gok_fx','croc','croc_fx','goril','goril_fx')},separators=(',',':'))
rep("  const Hikaye = {",open(KY+'yeni_dusman.js',encoding='utf8').read().replace('__YD_ATLAS__',_yd)+open(KY+'boss_yeni.js',encoding='utf8').read()+open(KY+'boss_yeni2.js',encoding='utf8').read()+open(KY+'boss_yeni3.js',encoding='utf8').read()+open(KY+'boss_yeni4.js',encoding='utf8').read()+open(KY+'boss_yeni5.js',encoding='utf8').read()+open(KY+'boss_yeni6.js',encoding='utf8').read()+open(KY+'boss_yeni7.js',encoding='utf8').read()+'  YB.bagla();\n'+"  const Hikaye = {")
rep("  window.KadimAnim = { sd:","  window.KadimAnim = { yd: YD, ozel: Ozel, sd:")
rep("const ad = oz[(waveNum + i) % 2]","const ad = oz[(waveNum + i) % oz.length]")
# yeni bosslar
rep("function createBoss(stageIdx, x, y) {","function createBoss(stageIdx, x, y) {\n    if (stageIdx >= 4) return YB.yarat(stageIdx - 4, x, y);")
rep("  const BOSS_CINEMATICS = {","""  const BOSS_CINEMATICS = {
    jeod: { chapter: 'YARIĞIN DİBİ · AMETİST OCAĞI', kicker: 'DAĞIN KALBİ AYAĞA KALKTI', quote: '“Göğsümde bir dağ yanıyor. Gel, içinde yer var.”', style: 'yb', dur: 2.7, rgb: '110, 66, 160', accent: '#B66BFF' },
    kul: { chapter: 'KÜLDEN TİYATRO', kicker: 'PERDE AÇILDI, İPLER GERİLDİ', quote: '“Alkışlama. Ellerin artık bana ait.”', style: 'yb', dur: 2.7, rgb: '160, 78, 30', accent: '#FF7A2A' },
    sol: { chapter: 'BATIK GÜNEŞ İMPARATORLUĞU', kicker: 'KRAL İKİNCİ KEZ DOĞUYOR', quote: '“Güneş battığında halkım bana baktı. Ben de güneşi yaktım.”', style: 'yb', dur: 2.7, rgb: '150, 116, 46', accent: '#FFD25A' },
    lev: { chapter: 'IŞIĞIN İNMEDİĞİ DERİNLİK', kicker: 'KARANLIKTA BİR FENER YANDI', quote: '“Mürettebatım seni bekliyor. Dipte yer çok.”', style: 'yb', dur: 2.7, rgb: '140, 40, 72', accent: '#FF3E7A' },
    urazgan: { chapter: 'HİÇ GECE GÖRMEYEN ŞEHİR', kicker: 'TAHTTAN BİR GÖLGE KALKTI', quote: '“Bu şehirde gece yasaktır. Gölgeni kapıda bırak.”', style: 'yb', dur: 2.8, rgb: '60, 86, 160', accent: '#6C96FF' },
    ece: { chapter: 'BATIK KATEDRAL', kicker: 'DOKUZ BORU NEFES ALDI', quote: '“Sus ve dinle. Sıradaki nota sensin.”', style: 'yb', dur: 2.8, rgb: '150, 70, 70', accent: '#FF7F78' },
    kervan: { chapter: 'KAYIP KUM YOLU', kicker: 'FENERLER KUMUN ALTINDA YÜRÜYOR', quote: '“Binin, sizi eve götüreyim.”', style: 'yb', dur: 2.8, rgb: '160, 60, 30', accent: '#FF4B34' },
    akboynuz: { chapter: 'BAHARIN SON DALI', kicker: 'ORMAN AYAĞA KALKTI', quote: '“Bahar bende saklı. Onu almak için önce üşümelisin.”', style: 'yb', dur: 2.8, rgb: '80, 116, 146', accent: '#BFE8FF' },
    terazi: { chapter: 'SON MAHKEME', kicker: 'KEFELER SENİ BEKLİYOR', quote: '“Pişmanlığını tarttım. Yetmedi.”', style: 'yb', dur: 2.8, rgb: '130, 108, 72', accent: '#F0CF94' },
    goril: { chapter: 'DAĞIN KALP ATIŞI', kicker: 'YER ÜÇ KEZ TİTREDİ', quote: '“Dağ benim göğsüm. Dinle nasıl vuruyor.”', style: 'yb', dur: 2.8, rgb: '128, 106, 66', accent: '#FFD98A' },
    croc: { chapter: 'BATAKLIĞIN DİBİ', kicker: 'SUDA İKİ GÖZ PARLADI', quote: '“Zinciri taktınız. Dişleri unuttunuz.”', style: 'yb', dur: 2.8, rgb: '120, 46, 34', accent: '#FF4A3A' },
    gok: { chapter: 'YILDIZIN MEZARI', kicker: 'IŞIK İÇERİ DOĞRU BÜKÜLÜYOR', quote: '“Düşmüyorsun. Seni çağırıyorum.”', style: 'yb', dur: 2.8, rgb: '96, 100, 134', accent: '#E9ECFF' },
    bent: { chapter: 'YIKILAN BARAJ', kicker: 'TAHTALAR İÇERİDEN KEMİRİLİYOR', quote: '“Bu nehri ben durdurdum. Seni de durdururum.”', style: 'yb', dur: 2.8, rgb: '134, 88, 34', accent: '#E8A646' },
    bingoz: { chapter: 'GÖĞÜN BOŞ KAPISI', kicker: 'BÜTÜN GÖZLER SANA DÖNDÜ', quote: '“Bin yıl baktım. Kapının arkasında kimse yoktu.”', style: 'yb', dur: 2.8, rgb: '150, 134, 86', accent: '#FFF0B8' },
    kara: { chapter: 'DURAĞI OLMAYAN HAT', kicker: 'UZAKTAN BİR DÜDÜK DUYULDU', quote: '“Son durak sensin.”', style: 'yb', dur: 2.8, rgb: '160, 72, 22', accent: '#FF7A22' },
    gece: { chapter: 'YILDIZSIZ TERZİHANE', kicker: 'TAVANDAN BİR İP SARKTI', quote: '“Kıpırdama. Ölçünü alıyorum.”', style: 'yb', dur: 2.8, rgb: '106, 66, 160', accent: '#B07BFF' },
    boyunsuz: { chapter: 'KIRAĞI MEYDANI', kicker: 'SİSİN İÇİNDEN NAL SESLERİ', quote: '“Listemde adın var. Mürekkebi hâlâ ıslak.”', style: 'yb', dur: 2.8, rgb: '46, 112, 156', accent: '#4CC3FF' },
    cene: { chapter: 'KÖYÜN ALTINDAKİ KUYU', kicker: 'KUYU DİLEĞİNİ DUYDU', quote: '“Bir dilek at. Sonra kendini at.”', style: 'yb', dur: 2.8, rgb: '156, 40, 50', accent: '#FF4558' },""")
rep("const style = e.introStyle || 'meteorDrop';","const style = e.introStyle || 'meteorDrop';\n      if (style === 'yb') YB.giris(this, e, t, dt); else")
rep("    updateBossAI(b, dt, dx, d, speedMult) {","    updateBossAI(b, dt, dx, d, speedMult) {\n      if (b.oz) return YB.ai(this, b, dt, dx, d, speedMult);")
s=s.replace("BOSS RUSH · ${this.bossRushIndex + 1} / ${BIOMES.length}","BOSS RUSH · ${this.bossRushIndex + 1} / ${BIOMES.length + YB.SIRA.length}");rep("BOSS RUSH · ${idx + 1} / ${BIOMES.length}","BOSS RUSH · ${idx + 1} / ${BIOMES.length + YB.SIRA.length}")
rep("if (this.bossRushIndex < BIOMES.length - 1) {","if (this.bossRushIndex < BIOMES.length + YB.SIRA.length - 1) {");rep("'Dört kadim efendi de dize getirildi!'","'@@EFENDI@@ efendi de dize getirildi!'")
rep("const boss = createBoss(biomeIdx, 1160, GROUND_Y);","const boss = createBoss(waveNum % 6 === 0 ? 4 + (waveNum / 6 - 1) % YB.SIRA.length : biomeIdx, 1160, GROUND_Y);")
rep("[BOSS] ${b.boss.name}</option>`).join('');","[BOSS] ${b.boss.name}</option>`).join('') + YB.SIRA.map((q, i) => `<option value=\"boss:${4 + i}\">[BOSS] ${YB.B[q].ad}</option>`).join('');")
rep("this.storyStage = enc.stageIdx || 0;","this.storyStage = (enc.stageIdx || 0) % 4;")
for a,b,hp,idx in(("name: 'LORD MALAKOR', title: 'KÜL TAHTININ EFENDİSİ', hp: 780, color: '#F97316', accent: '#FDE047'","name: 'JEOD-TİTAN', title: 'KÜL DAĞININ KALBİ', hp: 2500, color: '#B66BFF', accent: '#B66BFF'",'malakor',4),("name: 'NEXUS OMEGA', title: 'SAAT ÇARKI MİMARI', hp: 860, color: '#F59E0B', accent: '#FEF08A'","name: 'KÜL KUKLACI', title: 'KÖZ KUKLA KRALİÇESİ', hp: 2500, color: '#FF7A2A', accent: '#FF7A2A'",'nexus',5),("name: 'MORVATH', title: 'KARANLIK LABİRENT EFENDİSİ', hp: 890, color: '#A855F7', accent: '#E9D5FF'","name: 'KAPTAN LEVİATHAN', title: 'BATIK KALYON İBLİSİ', hp: 2600, color: '#FF3E7A', accent: '#FF3E7A'",'morvath',7),("name: 'LORD MALAKOR', title: 'ÇAĞLARIN YIKICISI', hp: 960, color: '#F472B6', accent: '#FDE047'","name: 'SOL-KARUN', title: 'BATIK GÜNEŞ İMPARATORU', hp: 2800, color: '#FFD25A', accent: '#FFD25A'",'malakor',6),("name: 'KRAL SKALD', title: 'BUZUL İMPARATORU', hp: 820, color: '#38BDF8', accent: '#E0F2FE'","name: 'AKBOYNUZ', title: 'BOYNUZUNDA ORMAN TAŞIYAN', hp: 2700, color: '#BFE8FF', accent: '#BFE8FF'",'skald',11),("name: 'KRAL SKALD', title: 'BULUT DENİZİ HÜKÜMDARI', hp: 920, color: '#22D3EE', accent: '#FEF08A'","name: 'TERAZİ', title: 'ÜÇ YÜZLÜ SON YARGIÇ', hp: 2800, color: '#F0CF94', accent: '#F0CF94'",'skald',12),("name: 'NEXUS OMEGA', title: 'SONSUZ YARIĞIN TANRISI', hp: 1120, color: '#48D9C5', accent: '#FDE047'","name: 'URAZGAN', title: 'URVAN UYGARLIĞININ SON KRALI', hp: 3200, color: '#6C96FF', accent: '#6C96FF'",'nexus',8)):
    i=s.index(a);assert s.count(a)==1;yeni={4:'jeod',5:'kul',6:'sol',7:'lev',8:'urazgan',11:'akboynuz',12:'terazi'}[idx];s=s[:i]+b+s[i+len(a):];h="id: '"+hp+"', ";j=s.rindex(h,0,i+1);s=s[:j]+"id: '"+yeni+"', "+s[j+len(h):];j=s.index('bossStageIdx: ',i);s=s[:j]+'bossStageIdx: '+str(idx)+s[j+15:]
rep("yd: YD,","yd: YD, yb: YB,")
_c='''<style id="kyTelefon">
/* Telefonda (yatay) sade ekran: bilgiler kenara çekilir, orta alan oyuna kalır */
@media (max-height:480px) and (orientation:landscape){
 body.touch-active #screen-game .hud-hero{width:168px!important;padding:3px 7px 3px 4px!important;gap:6px!important;background:rgba(10,15,28,.42)!important;border-color:rgba(214,226,246,.2)!important;top:max(5px,env(safe-area-inset-top))!important}
 body.touch-active #screen-game .hud-portrait-box{width:30px!important;height:30px!important;flex-basis:30px!important}
 body.touch-active #screen-game .hud-hero-name,body.touch-active #screen-game .hud-ori-row,body.touch-active #screen-game .hud-bars>*:has(#hud-rpg-xp-text){display:none!important}
 body.touch-active #screen-game .hud-hero-row{height:0!important;margin:0!important;justify-content:flex-end!important;position:relative;z-index:2}
 body.touch-active #screen-game .hud-hp-text{position:absolute!important;right:3px;top:0;font-size:9px!important;text-shadow:0 1px 2px #000,0 0 3px #000}
 body.touch-active #screen-game .hud-bars{gap:2px!important}
 body.touch-active #screen-game .hud-center{top:max(5px,env(safe-area-inset-top))!important;padding:2px 10px!important;max-width:36vw!important;background:rgba(10,15,28,.36)!important}
 body.touch-active #screen-game .hud-stage-name,body.touch-active #screen-game .v7-quest-tracker{display:none!important}
 body.touch-active #screen-game:has(.boss-hud.visible) .hud-center{display:none!important}
 body.touch-active #screen-game .boss-hud{top:max(5px,env(safe-area-inset-top))!important;width:min(330px,38vw)!important;padding:2px 9px 4px!important;background:rgba(10,15,28,.45)!important}
 body.touch-active #screen-game .boss-hud .boss-name{font-size:10px!important;line-height:1.3!important;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;min-width:0}
 body.touch-active #screen-game .boss-hud .boss-phase-text{font-size:9px!important;white-space:nowrap;flex:none}
 body.touch-active #screen-game .boss-hp-track{height:7px!important}
 body.touch-active #screen-game .hud-right{top:calc(max(5px,env(safe-area-inset-top)) + 50px)!important}
 body.touch-active #screen-game .style-panel{margin-top:0!important;padding:1px 7px!important;background:none!important;display:flex!important;align-items:center;gap:7px;width:auto!important;min-width:0!important;opacity:.9}
 body.touch-active #screen-game .style-panel .style-rank{font-size:19px!important;line-height:1!important;width:auto!important}
 body.touch-active #screen-game .style-panel .style-hits{font-size:10px!important;white-space:nowrap}
 body.touch-active #screen-game .style-panel>*:not(.style-rank):not(.style-hits){display:none!important}
 body.touch-active #screen-game .ori-minimap-wrap{top:max(5px,env(safe-area-inset-top))!important;opacity:.85}
 body.touch-active #screen-game .vista-banner{top:calc(max(5px,env(safe-area-inset-top)) + 34px)!important;font-size:11px!important}
 body.touch-active .dk-not{top:auto!important;bottom:max(10px,env(safe-area-inset-bottom))!important;left:43%!important;width:min(300px,36vw)!important;padding:7px 11px!important;font-size:12px!important;line-height:1.35!important;background:rgba(9,13,24,.8)!important}
 body.touch-active #v7-toast-stack{top:calc(max(5px,env(safe-area-inset-top)) + 48px)!important;right:max(12px,env(safe-area-inset-right))!important;max-width:190px!important;gap:4px!important}
 body.touch-active #v7-toast-stack .v7-toast{padding:3px 8px!important;border-left-width:3px!important;background:rgba(9,13,24,.7)!important}
 body.touch-active #v7-toast-stack .v7-toast:nth-child(n+3),body.touch-active #v7-toast-stack .v7-toast-kicker,body.touch-active #v7-toast-stack .v7-toast-sub{display:none!important}
 body.touch-active #v7-toast-stack .v7-toast-title{font-size:11px!important;margin:0!important}
 #modal-relic>*{max-height:96vh!important;padding:10px 16px!important;overflow:auto;width:min(720px,94vw)!important;max-width:none!important;box-sizing:border-box}
 #modal-relic h2,#modal-relic h3{font-size:18px!important;margin:0 0 2px!important;line-height:1.15!important}
 #modal-relic p{margin:0 0 6px!important;font-size:12px!important;line-height:1.3!important}
 #modal-relic .relic-grid{grid-template-columns:repeat(3,1fr)!important;gap:8px!important;margin-top:6px!important}
 #modal-relic .relic-card{padding:8px!important;min-height:0!important;gap:4px!important}
 #modal-relic .relic-card *{line-height:1.25!important}
}
</style>
'''
i=s.rindex('</head>');s=s[:i]+_c+s[i:]
rep("""      this.vw = Math.max(320, window.innerWidth || 1280);
      this.vh = Math.max(240, window.innerHeight || 720);""","""      // telefonda oyun alanı daha geniş görünsün: kısa ekranda kamera biraz uzaklaşır
      const ih = window.innerHeight || 720, iw = window.innerWidth || 1280, uz = iw > ih && ih < 430 ? Math.min(1.25, 430 / ih) : 1;
      this.vw = Math.max(320, iw * uz);
      this.vh = Math.max(240, ih * uz);""")
rep('const factor = pScale <= 1 ? dpr : (1 / pScale);','const factor = (pScale <= 1 ? dpr : (1 / pScale)) / uz;')
# ================= KLASÖRDEN EKLENEN KAHRAMAN VE BOSSLAR =================
# Yeni kahraman: kaynak/kahramanlar/<id>/   Yeni boss: kaynak/bosslar/<id>/   (yönerge: kaynak/YONERGE.md). Buraya dokunmaya gerek yok.
def klasorler(ad):
    y=f'{KOK}/{ad}/';L=[]
    for d in sorted(os.listdir(y)):
        if d[0] not in '_.' and os.path.exists(y+d+'/bilgi.json'):
            b=json.load(open(y+d+'/bilgi.json',encoding='utf8'));assert b['id']==d,f'{ad}/{d}: bilgi.json id klasör adıyla aynı olmalı';b['y']=y+d+'/';L.append(b)
    return sorted(L,key=lambda b:b['sira'])
def bir(a,b,ad):
    global s
    assert s.count(a)==1,f'{ad}: bağlantı yeri {s.count(a)} kez bulundu: {a[:70]}';s=s.replace(a,b)
js=lambda v:json.dumps(v,ensure_ascii=False);webp=lambda f:'data:image/webp;base64,'+base64.b64encode(open(f,'rb').read()).decode()
def govde(t):return t.strip().rsplit('}',1)[0].rstrip()
KH=klasorler('kahramanlar')
for b in KH:
    h=b['id'];oku=lambda f:open(b['y']+f,encoding='utf8').read().rstrip('\n')+'\n';once=lambda a,x:bir(a,x+a,h)
    once("    for (const k in RIGS) { const im = new Image();",f"    RIGS.{h} = "+oku('atlas.json').strip()+";\n")
    once("    /* ---------- AŞAMA 22 (V3.0 STAGE 02)",oku('hareket.js').replace('/*ATLAS_FX*/{}',json.dumps(json.load(open(b['y']+'atlas_fx.json'))['parts'],separators=(',',':')) if os.path.exists(b['y']+'atlas_fx.json') else '{}'))
    once("        boru: { k: 'agile', spd: 0.92,","        %s: { %s },\n"%(h,', '.join(f'{k}: {js(v)}' for k,v in b['durus'].items())))
    i=s.index("      id: 'boru',\n");i=s.rindex("    {\n",0,i);s=s[:i]+oku('karakter.js')+s[i:]
    once("    boru: 'data:image/webp",f"    {h}: '{webp(b['y']+'portre.webp')}',\n")
    once('"anka": "data:image/webp',f'"{h}": "{webp(b["y"]+"mini.webp")}", ')
    once("boru: 'ice', wallace",f"{h}: '{b['muzik']}', ");once("'boru', 'wallace', 'yeniceri'",f"'{h}', ")
    for a,k in(("    boru:      { tr: 'Sınırın Son Nöbeti',",'unvan'),("        boru:     { tr: 'Sessiz Kalan Telsiz',",'gorevBaslik')):once(a,f"    {h}: {{ tr: {js(b[k][0])}, en: {js(b[k][1])} }},\n")
    once("      boru: {\n        videoUrl:",f"      {h}: {{\n        videoUrl: './assets/char-videos/{h}.mp4',\n        voiceover: {js(b['seslendirme'])},\n        scene: '{h}'\n      }},\n")
    once("    boru: { ad: 'Börü', gelis:",oku('hikaye.txt'))
    for k,m_ in(('q','dmgMult'),('r','dmgMult'),('f','1')):once(f"if (hero.id === 'boru') {{ this.boruSkill(p, '{k}', {m_}); }}",f"if (hero.id === '{h}') {{ this.{h}Skill(p, '{k}', {m_}); }} else ")
    once("if (hero.id === 'boru') this.boruTick(p, dt); else",f"if (hero.id === '{h}') this.{h}Tick(p, dt); else ")
    once("boru:'Sınır Karakolu',",f"{h}:{js(b['yer'])},");once("    // BÖRÜ: G3 (mermi,",oku('guc.js'))
    once("      if ((hero.id === 'wallace' || hero.id === 'kedikral') && !fromClone) { p.rangedCd",f"      if (hero.id === '{h}' && !fromClone) {{ p.rangedCd = hero.rangedCd; this.{h}Skill(p, 'e', 1); return; }}\n")
    if b.get('hasar'):once("      if (/^(wallace|kedikral)$/.test(p.hero.id) && !(p.perfectDodgeWindow",f"      if (p.hero.id === '{h}' && !(p.perfectDodgeWindow > 0) && !p.blocking) {{ dmg = this.{b['hasar']}(p, dmg); if (dmg < 0) return; }}\n")
    if b.get('vurus'):once("if (p.hero.id === 'poyraz') this.poVurus(p, e);",f"if (p.hero.id === '{h}') this.{b['vurus']}(p, e); else ")
    if b.get('hasarCarpani'):once("(p.aqN ? 1 + 0.03 * p.aqN : 1)",b['hasarCarpani']+" * ")
    once("      } else if (v.kind === 'boDunya') {","      } else "+govde(oku('efekt.js'))+"\n")
    if b.get('mermiler'):
        once("pr.kind === 'fitilBomba' || pr.kind === 'capa'",''.join(f"pr.kind === '{m}' || " for m in b['mermiler']));once("    } else if (pr.kind === 'boMermi') { ctx.rotate","    } else "+govde(oku('mermi.js'))+"\n")
BS=klasorler('bosslar')
for b in BS:
    h=b['id'];oku=lambda f:open(b['y']+f,encoding='utf8').read();once=lambda a,x:bir(a,x+a,h);p=lambda f:json.dumps(json.load(open(b['y']+f))['parts'],separators=(',',':'))
    once('"goril":{',f'"{h}":{p("atlas.json")},"{h}_fx":{p("atlas_fx.json")},');once("  YB.bagla();\n",oku('boss.js').rstrip('\n')+'\n')
    c=b['sahne'];once("    goril: { chapter:","    %s: { %s, style: 'yb' },\n"%(h,', '.join(f'{k}: {js(v)}' for k,v in c.items())))
    once("goril)$/.test(e.oz)) return",f"{h}|");once("goril)$/.test(e.oz) ? 0.45",f"{h}|")
s=s.replace('@@EFENDI@@',str(22+len(BS)))
print('klasörden:',len(KH),'kahraman',[b['id'] for b in KH],'·',len(BS),'boss',[b['id'] for b in BS])
cikti=D+'/public/kadim-yarik.html'
open(cikti,'w',encoding='utf8').write(s);print(cikti,len(s)//1024,'KB')
