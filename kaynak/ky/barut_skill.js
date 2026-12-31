    // BARUT: zırh kırma, kafa ve diz, mahallenin gölgeleri, alev sargılar
    baZirh(e, dmg, opts) {
      const p = this.player; if (!p || !p.hero || p.hero.id !== 'barut' || (opts && opts.isDot)) return dmg;
      if (e.baKirik > 0) return Math.round(dmg * 1.35);
      if (this._baSay && !(e.baSayT > 0)) { e.baSayT = 0.12; e.baVur = (e.baVur || 0) + 1; e.baVurT = 4; if (e.baVur >= 5) { e.baVur = 0; e.baKirik = 5; e.aiGuardTimer = 0; e.stunTimer = Math.max(e.stunTimer || 0, e.isBoss ? 0.3 : 0.8); this.spawnFloatText(e.x, e.y - e.h - 26, 'ZIRH KIRILDI', '#FFB347', true); this.spawnVfx({ kind: 'baZirh', x: e.x, y: e.y - e.h * 0.55, life: 0.6 }); AudioEngine.sfxPropBreak(); this.addShake(6, 0.16); } }
      return dmg;
    },
    baCarp(p) { return p.baAlev > 0 ? 1.45 : 1; },
    barutTick(p, dt) {
      if (p.baAlev === undefined) { p.baAlev = 0; p.baG = null; }
      this._baSay = true; const at = p.attackTimer > 0 ? p.attackTimer : 0, yeni = at > (p.baAtE || 0) + 0.02; p.baAtE = at;
      for (const e of this.level.enemies) { if (e.baSayT > 0) e.baSayT -= dt; if (e.baKirik > 0) e.baKirik -= dt; if (e.baVurT > 0 && (e.baVurT -= dt) <= 0) e.baVur = 0; if (e.baYan > 0) { const o = e.baYan; e.baYan -= dt; if (e.hp > 0 && Math.floor(o * 2) !== Math.floor(e.baYan * 2)) { this._baSay = false; this.hitEnemy(e, Math.round(p.hero.baseDamage * 0.28), 0, 0, false, { isDot: true }); this._baSay = true; this.spawnBurst(e.x, e.y - e.h * 0.6, '#FF8A2A', 4, 70, -160, 'spark'); } } }
      if (p.baAlev > 0) { p.baAlev -= dt; if (yeni) { const d = p.facing, c3 = p.comboStep === 2; this.skillEvents.push({ delay: 0.11, fn: () => { this.spawnVfx({ kind: 'baAlevVur', x: p.x + d * 62, y: p.y - 58, d, k: c3 ? 1.5 : 1, life: 0.34 }); for (const e of this.level.enemies) if (e.hp > 0 && (e.x - p.x) * d > -10 && Math.abs(e.x - p.x) < (c3 ? 190 : 140) && Math.abs(e.y - p.y) < 90) e.baYan = 3; if (c3) this.projectiles.push({ kind: 'baDalga', owner: 'player', x: p.x + d * 50, y: p.y - 46, vx: d * 620, vy: 0, dmg: Math.round(p.hero.baseDamage * 1.2), color: '#FF8A2A', radius: 22, pierce: true, hitIds: new Set(), life: 0.55 }); } }); } if (p.baAlev <= 0) { p.baAlev = 0; this.spawnFloatText(p.x, p.y - 100, 'SARGILAR SÖNDÜ', '#C9A27A', false); } }
      if (p.baG) { // gölgeler: en yakın düşmana koşar, vurur; düşman yoksa yanında yürür
        p.baGT -= dt; const L = this.level.enemies; for (const g of p.baG) {
          g.t += dt; g.vur -= dt; if (g.saldir > 0) g.saldir -= dt; let h = null, m = 460; for (const e of L) if (e.hp > 0 && !e.gizli) { const u = Math.hypot(e.x - g.x, (e.y - g.y) * 1.4) + (p.baG.some((o) => o !== g && o.hedef === e) ? 90 : 0); if (u < m && Math.abs(e.x - p.x) < 620) { m = u; h = e; } } g.hedef = h;
          const hx = h ? h.x - (h.x >= g.x ? 1 : -1) * (h.w * 0.5 + 44) : p.x - p.facing * 58 * g.s, hy = h ? h.y : p.y, dx = hx - g.x, hiz = clamp(dx * 7, -430, 430); if (!(g.saldir > 0)) g.x += hiz * dt; g.y += (hy - g.y) * Math.min(1, dt * 9); g.vx = g.saldir > 0 ? 0 : hiz; if (h) g.facing = h.x >= g.x ? 1 : -1; else if (Math.abs(dx) > 14) g.facing = dx > 0 ? 1 : -1; else g.facing = p.facing;
          if (h && Math.abs(dx) < 26 && Math.abs(h.y - g.y) < 50 && g.vur <= 0) { g.vur = 0.62; g.saldir = 0.34; g.say = (g.say || 0) + 1; const son = g.say % 3 === 0; this.skillEvents.push({ delay: 0.13, fn: () => { if (h.hp > 0) this.hitEnemy(h, Math.round(p.hero.baseDamage * (son ? 1.1 : 0.7)), g.facing * (son ? 220 : 90), son ? -220 : -40, son, { stun: 0.2 }); } }); }
        }
        if (p.baGT <= 0) { for (const g of p.baG) this.spawnVfx({ kind: 'baDuman', x: g.x, y: g.y - 40, life: 0.6 }); p.baG = null; }
      }
    },
    barutSkill(p, k, m) {
      const base = p.hero.baseDamage * this.baCarp(p), d = p.facing, L = this.level, G = this, lim = (x) => clamp(x, L.arenaMinX + 30, L.arenaMaxX - 30), agir = (e) => e.isBoss || e.isHeroRival;
      if (k === 'ranged') this.projectiles.push({ kind: 'baTugla', owner: 'player', x: p.x + d * 44, y: p.y - 62, vx: d * 760, vy: -40, dmg: Math.round(m * 1.1 * this.baCarp(p)), color: '#B5523A', radius: 12, life: 0.9, stun: 0.6 });
      else if (k === 'q') {
        this.startCastPose(p, 'skyRaise', 0.8, false); p.invulnTimer = Math.max(p.invulnTimer, 0.75); p.vx = d * 420; let t = null;
        this.skillEvents.push({ delay: 0.1, fn: () => { const S = L.enemies.filter((e) => e.hp > 0 && (e.x - p.x) * d > -30 && Math.abs(e.x - p.x) < 190 && Math.abs(e.y - p.y) < 110).sort((a, b) => Math.abs(a.x - p.x) - Math.abs(b.x - p.x)); t = S[0] || null; if (t) { p.vx = 0; t.stunTimer = Math.max(t.stunTimer || 0, 0.9); t.vx = 0; if (!agir(t)) { t.x = lim(p.x + d * (t.w * 0.5 + 34)); t.y = Math.min(t.y, p.y); } } AudioEngine.sfxSwing(p.hero.id, 0); } });
        this.skillEvents.push({ delay: 0.3, fn: () => { if (!t || !(t.hp > 0)) return; AudioEngine.sfxHit(true, true); G.hitStop = 0.08; G.addShake(9, 0.18); G.hitEnemy(t, Math.round(base * 2.2 * m), 0, 0, true, { stun: 0.8 }); G.spawnVfx({ kind: 'baKafa', x: p.x + d * 40, y: p.y - 84, life: 0.36 }); } });
        this.skillEvents.push({ delay: 0.62, fn: () => { if (!t || !(t.hp > 0)) return; AudioEngine.sfxAirSlam(); G.hitStop = 0.1; G.addShake(12, 0.24); G.hitEnemy(t, Math.round(base * 2.8 * m), d * 120, agir(t) ? -60 : -620, true, { stun: 0.9 }); G.spawnVfx({ kind: 'baKafa', x: p.x + d * 46, y: p.y - 46, life: 0.42, k: 1.3 }); for (const e of L.enemies) if (e !== t && e.hp > 0 && Math.abs(e.x - p.x - d * 50) < 80 && Math.abs(e.y - p.y) < 70) G.hitEnemy(e, Math.round(base * 1.2 * m), d * 220, -160, false, { stun: 0.4 }); } });
      } else if (k === 'f') {
        p.kyOz = ['nova', 6]; p.invulnTimer = Math.max(p.invulnTimer, 0.5); AudioEngine.tone(1500, 0.16, 'sine', 0.14, 2100); AudioEngine.tone(2100, 0.26, 'sine', 0.14, 1300, 0.18);
        this.skillEvents.push({ delay: 0.55, fn: () => { p.baGT = 8; p.baG = [1, -1].map((s) => ({ hero: p.hero, golge: 1, s, x: lim(p.x - d * 58 * s), y: p.y, vx: 0, vy: 0, facing: d, onGround: true, t: s * 0.3, vur: 0.25 + (s < 0 ? 0.2 : 0), saldir: 0, w: 30, h: 60 })); for (const g of p.baG) { G.spawnVfx({ kind: 'baDuman', x: g.x, y: g.y - 40, life: 0.7 }); G.spawnVfx({ kind: 'baGolge', g, x: g.x, y: g.y, life: 8.2 }); } AudioEngine.sfxPortal(); G.spawnFloatText(p.x, p.y - 116, 'MAHALLE GELDİ', '#FFC36B', true); } });
      } else if (k === 'r') {
        this.startCastPose(p, 'skyRaise', 1.0, true); p.invulnTimer = Math.max(p.invulnTimer, 1.1); p.vx = 0;
        this.skillEvents.push({ delay: 0.5, fn: () => { p.baAlev = 10; AudioEngine.sfxExplosion(); G.triggerFlash('#FFB060', 0.22, 0.26); G.addShake(14, 0.36); G.spawnVfx({ kind: 'baPatla', x: p.x, y: p.y, life: 0.8, layer: 'back' }); G.spawnBurst(p.x, p.y - 50, '#FF9A2A', 26, 380, 120, 'spark'); for (const e of L.enemies) if (e.hp > 0 && Math.abs(e.x - p.x) < 260 && Math.abs(e.y - p.y) < 170) { e.baYan = 4; G.hitEnemy(e, Math.round(base * 3.4 * m), (e.x >= p.x ? 1 : -1) * 320, -260, true, { stun: 0.7 }); } } });
      }
    },
