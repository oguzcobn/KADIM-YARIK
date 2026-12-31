    // CARMINA: ritim, kurdele kementi, dans daveti, son gösteri
    caCarp(p) { return 1 + 0.06 * (p.caR || 0); },
    carminaTick(p, dt) {
      const V = 0.517; if (p.caR === undefined) { p.caR = 0; p.caSaat = 0; p.caSon = 0; p.caRT = 0; }
      p.caSaat += dt; p.caFaz = (p.caSaat % V) / V; if (p.caRT > 0) p.caRT -= dt;
      const at = p.attackTimer > 0 ? p.attackTimer : 0;
      if (at > (p.caAtE || 0) + 0.02) { // yeni saldırı: vuruşa denk geldi mi
        const ok = p.caFaz > 0.72 || p.caFaz < 0.2; p.caRT = 2.6; p.caSon = 2.6;
        if (ok) { p.caR = Math.min(8, p.caR + 1); const N = [293.7, 329.6, 349.2, 440, 466.2, 554.4, 587.3, 698.5]; AudioEngine.tone(N[p.caR - 1], 0.16, 'triangle', 0.16); AudioEngine.tone(N[p.caR - 1] * 2, 0.09, 'sine', 0.06, null, 0.03); this.spawnVfx({ kind: 'caNota', x: p.x - p.facing * 18, y: p.y - 96, k: p.caR, life: 0.7 }); if (p.caR === 8 && !p.caTam) { p.caTam = true; this.spawnFloatText(p.x, p.y - 112, 'TAM RİTİM', '#FFD35C', true); this.spawnVfx({ kind: 'caYaprak', x: p.x, y: p.y - 50, n: 16, r: 90, life: 0.8 }); } }
        else if (p.caR > 0) { if (p.caR >= 3) this.spawnFloatText(p.x, p.y - 104, 'RİTİM KAÇTI', '#C98A8A', false); p.caR = 0; p.caTam = false; }
      }
      p.caAtE = at; if (p.caR > 0 && (p.caSon -= dt) <= 0) { p.caR = 0; p.caTam = false; }
      if (this.kyClipIs === undefined) this.kyClipIs = null;
      if (!p.onGround && p.vy > 0 && (KYAnim.get(p).clip || {}).name === 'doubleJump') p.vy = Math.min(p.vy, 150); // kurdeleyle süzülme
      for (const e of this.level.enemies) if (e.caDans > 0) { // dans eden düşman: vuruşta döner ve sıçrar
        e.caDans -= dt; if (!(e.hp > 0)) { e.caDans = 0; continue; } const b = Math.floor(p.caSaat / V * 2); if (e.caB !== b) { e.caB = b; e.facing = -(e.facing || 1); if (e.onGround && !e.isBoss && b % 2 === 0) { e.vy = -190; e.onGround = false; } if (b % 2) this.spawnVfx({ kind: 'caNota', x: e.x, y: e.y - e.h - 8, k: 1 + (b % 7), life: 0.8 }); } if (!e.isBoss) e.vx = Math.sin(p.caSaat * Math.PI / V) * 70;
      }
    },
    carminaSkill(p, k, m) {
      const base = p.hero.baseDamage * this.caCarp(p), d = p.facing, L = this.level, G = this, lim = (x) => clamp(x, L.arenaMinX + 30, L.arenaMaxX - 30), agir = (e) => e.isBoss || e.isHeroRival;
      if (k === 'ranged') this.projectiles.push({ kind: 'caGul', owner: 'player', x: p.x + d * 48, y: p.y - 58, vx: d * 860, vy: 0, dmg: Math.round(m * this.caCarp(p)), color: '#FF4A34', radius: 13, life: 0.9 });
      else if (k === 'q') {
        this.startCastPose(p, 'skyRaise', 1.05, false); p.invulnTimer = Math.max(p.invulnTimer, 0.5); let t = null;
        this.skillEvents.push({ delay: 0.16, fn: () => {
          const S = L.enemies.filter((e) => e.hp > 0 && (e.x - p.x) * d > -40 && Math.abs(e.x - p.x) < 330 && Math.abs(e.y - p.y) < 170).sort((a, b) => (agir(a) - agir(b)) || Math.abs(a.x - p.x) - Math.abs(b.x - p.x)); t = S[0] || null; AudioEngine.sfxSwing(p.hero.id, 1); G.spawnVfx({ kind: 'caKement', p, e: t, x: p.x, y: p.y, d, life: t ? (agir(t) ? 0.4 : 0.92) : 0.34 });
          if (!t) return; G.hitEnemy(t, Math.round(base * 1.2 * m), 0, 0, false, { stun: agir(t) ? 0.5 : 1.1 });
          if (agir(t)) { G.hitEnemy(t, Math.round(base * 2 * m), -d * 120, -80, true, { stun: 0.5 }); return; }
          const x0 = t.x, y0 = t.y, n = 26; for (let i = 1; i <= n; i++) G.skillEvents.push({ delay: i * 0.024, fn: () => { if (!(t.hp > 0)) return; const u = i / n, a = -u * Math.PI * 3, q = Math.min(1, u * 4), R = 118, X = p.x + d * Math.cos(a) * R, Y = p.y - 34 - Math.max(0, -Math.sin(a)) * 118 - (Math.sin(a) > 0 ? 6 : 0); t.x = lim(lerp(x0, X, q)); t.y = Math.min(lerp(y0, Y, q), p.y); t.vx = 0; t.vy = 0; t.onGround = false; t.stunTimer = Math.max(t.stunTimer || 0, 0.4); for (const e of L.enemies) if (e !== t && e.hp > 0 && !(e.caCarpti > 0) && Math.hypot(e.x - t.x, e.y - t.y) < 52) { e.caCarpti = 1; G.skillEvents.push({ delay: 0.3, fn: () => { e.caCarpti = 0; } }); G.hitEnemy(e, Math.round(base * 1.1 * m), Math.sign(e.x - p.x) * 220, -200, false, { stun: 0.4 }); } } });
          G.skillEvents.push({ delay: 0.66, fn: () => {
            if (!(t.hp > 0)) return; AudioEngine.sfxAirSlam(); G.addShake(8, 0.2); const H = new Set([t]); t.y = Math.min(t.y, p.y - 30); for (let i = 0; i < 16; i++) G.skillEvents.push({ delay: i * 0.025, fn: () => { if (!(t.hp > 0) || t.caDur) return; t.vx = d * 900; t.vy = Math.min(t.vy || 0, 60); t.onGround = false; for (const e of L.enemies) if (!H.has(e) && e.hp > 0 && Math.abs(e.x - t.x) < 48 && Math.abs(e.y - t.y) < 80) { H.add(e); G.hitEnemy(e, Math.round(base * 1.9 * m), d * 320, -240, true, { stun: 0.7 }); G.spawnVfx({ kind: 'caYaprak', x: e.x, y: e.y - e.h * 0.5, n: 9, r: 60, life: 0.5 }); } } });
            G.skillEvents.push({ delay: 0.42, fn: () => { if (t.hp > 0) { t.vx = 0; G.hitEnemy(t, Math.round(base * 1.6 * m), d * 90, -80, true, { stun: 0.7 }); } } });
          } });
        } });
      } else if (k === 'f') {
        p.kyOz = ['nova', 6]; p.invulnTimer = Math.max(p.invulnTimer, 0.9); const R = 280; this.spawnVfx({ kind: 'caPist', x: p.x, y: p.y, r: R, life: 3.4, layer: 'back' }); [293.7, 349.2, 440, 554.4, 587.3].forEach((f, i) => AudioEngine.tone(f, 0.18, 'triangle', 0.15, null, i * 0.1));
        this.skillEvents.push({ delay: 0.24, fn: () => { let n = 0; for (const e of L.enemies) if (e.hp > 0 && Math.abs(e.x - p.x) < R && Math.abs(e.y - p.y) < 190) { const s = e.isBoss ? 1.1 : e.isHeroRival ? 1.6 : 3; e.caDans = s; e.windup = 0; e.stunTimer = Math.max(e.stunTimer || 0, s); G.hitEnemy(e, Math.round(base * 0.5), 0, 0, false, { stun: s }); n++; } if (n) G.spawnFloatText(p.x, p.y - 118, 'DANS!', '#FFD35C', true); } });
        this.skillEvents.push({ delay: 1.25, fn: () => { AudioEngine.sfxAirSlam(); G.addShake(7, 0.2); p.caR = Math.min(8, (p.caR || 0) + 2); p.caSon = 2.6; p.caRT = 2.6; for (const e of L.enemies) if (e.caDans > 0 && e.hp > 0) G.hitEnemy(e, Math.round(base * 1.3), 0, 0, false, { stun: Math.max(0.2, e.caDans) }); } });
      } else if (k === 'r') {
        this.startCastPose(p, 'skyRaise', 1.95, true); p.invulnTimer = Math.max(p.invulnTimer, 2.4); p.vx = 0; const x0 = p.x, y0 = p.y, IC = (e) => e.hp > 0 && Math.abs(e.x - x0) < 440 && e.y > y0 - 420 && e.y < y0 + 220; this.spawnVfx({ kind: 'caSahne', x: x0, y: y0, on: false, life: 2.7, layer: 'back' }); this.spawnVfx({ kind: 'caSahne', x: x0, y: y0, on: true, life: 2.7 }); AudioEngine.sfxCast && AudioEngine.sfxCast();
        [220, 261.6, 293.7, 349.2, 440, 523.3, 587.3, 698.5].forEach((f, i) => AudioEngine.tone(f, 0.22, 'triangle', 0.15, null, 0.15 + i * 0.15));
        for (let i = 0; i < 9; i++) this.skillEvents.push({ delay: 0.3 + i * 0.15, fn: () => { for (const e of L.enemies) if (IC(e)) { if (!e.isBoss) e.vx = (x0 - e.x) * 0.6; G.hitEnemy(e, Math.round(base * 0.52 * m), 0, i % 3 ? 0 : -120, false, { stun: 0.4 }); } if (i % 2 === 0) AudioEngine.sfxSwing(p.hero.id, i % 3); } });
        this.skillEvents.push({ delay: 1.86, fn: () => { AudioEngine.sfxExplosion(); G.addShake(16, 0.5); G.triggerFlash('#FFB08A', 0.22, 0.3); G.spawnVfx({ kind: 'caYaprak', x: x0, y: y0 - 130, n: 46, r: 330, life: 1.7 }); for (const e of L.enemies) if (IC(e)) G.hitEnemy(e, Math.round(base * 3.6 * m), (e.x >= x0 ? 1 : -1) * 300, -300, true, { stun: 0.8 }); } });
      }
    },
