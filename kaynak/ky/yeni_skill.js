    // SİDRA · YANKI · GPT: dışarıda tasarlanan üç kahraman
    yeSes(k, i = 0) {
      const A = AudioEngine;
      if (k === 'tunc') { A.tone(740 + i * 90, 0.22, 'triangle', 0.12, 700 + i * 80); A.tone(1480 + i * 180, 0.12, 'sine', 0.06, null, 0.01); A.noise(0.03, 3200, 0.08, 'bandpass'); }
      else if (k === 'tik') { A.tone(2100, 0.03, 'square', 0.05, 1500); A.noise(0.02, 4200, 0.06, 'highpass'); }
      else if (k === 'cak') { A.noise(0.18, 420, 0.3, 'lowpass'); A.tone(110, 0.26, 'sine', 0.3, 48); A.tone(980, 0.3, 'triangle', 0.1, 940, 0.02); }
      else if (k === 'tel') { A.tone(420 + i * 60, 0.3, 'sawtooth', 0.05, 980); A.tone(1300, 0.08, 'sine', 0.06, 700, 0.1); }
      else if (k === 'cokus') { A.noise(0.9, 260, 0.36, 'lowpass'); A.tone(70, 0.9, 'sine', 0.36, 30); for (let j = 0; j < 5; j++) A.noise(0.09, 900 - j * 90, 0.12, 'bandpass', 0.08 + j * 0.09); }
      else if (k === 'nota') { const f = [440, 554.4, 659.3, 880][i % 4]; A.tone(f, 0.5, 'sine', 0.12); A.tone(f * 2.01, 0.34, 'sine', 0.05, null, 0.01); A.tone(f * 1.006, 0.5, 'sine', 0.07); }
      else if (k === 'dalga') { A.tone(220 + i * 40, 0.4, 'sine', 0.16, 660); A.tone(222 + i * 40, 0.5, 'triangle', 0.08, 440, 0.03); }
      else if (k === 'ciglik') { for (const f of [440, 443, 660, 881, 1320]) A.tone(f, 1.3, 'sine', 0.09, f * 0.5); A.noise(0.7, 1800, 0.1, 'bandpass'); A.tone(60, 0.9, 'sine', 0.3, 34); }
      else if (k === 'cek') { A.noise(0.42 + i * 0.3, 700, 0.13, 'bandpass'); A.tone(120, 0.4 + i * 0.3, 'sine', 0.06, 260); }
      else if (k === 'ufle') { A.noise(0.3, 1100 - i * 300, 0.24 + i * 0.08, 'bandpass'); A.noise(0.5, 300, 0.2, 'lowpass', 0.02); A.tone(140, 0.3, 'sine', 0.24, 46); }
      else if (k === 'su') { A.noise(0.16, 1500, 0.14, 'bandpass'); A.tone(320, 0.12, 'sine', 0.12, 120); }
      else if (k === 'sel') { A.noise(1.7, 520, 0.32, 'lowpass'); A.noise(1.5, 1700, 0.12, 'bandpass', 0.15); A.tone(54, 1.5, 'sine', 0.3, 38); }
      else if (k === 'kapak') { A.tone(180, 0.5, 'sawtooth', 0.08, 90); A.noise(0.25, 700, 0.2, 'bandpass'); A.tone(620, 0.3, 'triangle', 0.08, 560, 0.05); }
    },
    yeHasar(p, dmg) {
      if (p.invulnTimer > 0 || p.hp <= 0) return dmg;
      if (p.hero.id === 'yanki') { p.yaRez = Math.max(0, (p.yaRez || 0) - 20); if (dmg >= p.maxHp * 0.12) this.skillEvents.push({ delay: 0.02, fn: () => { p.vx *= 1.25; } }); this.spawnVfx({ kind: 'yaHalka', x: p.x, y: p.y - 40, r: 46, life: 0.35, c: '#5CE1E6' }); }
      else if (p.hero.id === 'gpt') this.gpBas(p, 0.14);
      else if (p.hero.id === 'claude') this.skillEvents.push({ delay: 0.02, fn: () => { p.vx *= p.clYuk > 0 || p.clAgir > 0 ? 0.1 : 1.5; } });
      return dmg;
    },
    yeVurus(p, e) { // yakın dövüş isabeti
      const nm = (KYAnim.get(p).clip || {}).name || '';
      if (p.hero.id === 'sidra') { const agir = /^(atk3|atkCharged|atkHeavy|atkCounter|airAtk3)$/.test(nm); if (agir && this.siKilit(p, e)) return; if (Math.abs(e.x - p.x) >= 42 + (e.w || 30) * 0.25) this.siCentik(p, e, 1); if (nm === 'atk2') this.yeSes('tik'); }
      else if (p.hero.id === 'yanki') this.yaKazan(p, 6);
      else if (p.hero.id === 'claude') { if (/^atk(Charged|Heavy)$/.test(nm)) { p.clNot = p.clYuk > 0 ? 3 : 1; this.clSes('tok'); } else { this.clNotAt(p, (p.clNot || 1) + 1); this.clSes(/^(atk3|airAtk)/.test(nm) ? 'tok' : 'metal'); if (/^airAtk/.test(nm)) p.vy = Math.min(p.vy, -300); } }
      else if (p.hero.id === 'gpt') { if (nm === 'atk2' && !e.isBoss) { e.vx = -p.facing * 300; } if (/^(atk3|atkCharged)$/.test(nm) && p.gpKul) { this.gpPatla(p, e.x, e.y - e.h * 0.5, 2.2); } else this.gpBas(p, 0.09); }
    },
    // ---- SİDRA
    siCentik(p, e, n) { e.siT = 5; const o = e.siOl || 0; e.siOl = Math.min(3, o + n); if (e.siOl === 3 && o < 3) { this.yeSes('tik', 1); this.spawnFloatText(e.x, e.y - e.h - 22, 'ÖLÇÜ TAMAM', '#9DBEFF', false); } },
    siKilit(p, e) { if (!(e.siOl >= 3)) return false; e.siOl = 0; p.dashCd = Math.max(0, p.dashCd - 1.5); p.rangedCd = Math.max(0, p.rangedCd - 1.5); e.stunTimer = Math.max(e.stunTimer || 0, e.isBoss ? 0.2 : 0.45); this.spawnVfx({ kind: 'siKir', x: e.x, y: e.y - e.h * 0.5, life: 0.45 }); this.spawnFloatText(e.x, e.y - e.h - 22, 'KİLİT KIRILDI', '#DCEBFF', true); this.yeSes('tunc', 3); this.addShake(6, 0.16); return true; },
    siVur(p, x, y, rx, ry, dmg, o) { for (const e of this.level.enemies) if (e.hp > 0 && Math.abs(e.x - x) <= rx + e.w * 0.4 && Math.abs(e.y - e.h * 0.5 - y) <= ry + e.h * 0.4) this.siKilit(p, e); return this.ucVur(x, y, rx, ry, dmg, o); },
    sidraTick(p, dt) {
      const L = this.level; if (!p._siV || !this.vfx.includes(p._siV)) { this.spawnVfx({ kind: 'siDunya', p, x: p.x, y: p.y, life: 1e6 }); p._siV = this.vfx[this.vfx.length - 1]; }
      for (const e of L.enemies) if (e.siT > 0 && (e.siT -= dt) <= 0) e.siOl = 0;
      if (p.siEks && (p.siEks.t -= dt) <= 0) p.siEks = null;
      if (p.siK > 0) { p.siK += dt; const bas = Input.down && Input.down('ranged'); if ((p.siK > 0.12 && !bas) || p.siK > 0.32) { const uz = p.siK > 0.32; p.siK = 0; if (uz) p.kyOz = ['gerili', 5]; p.siSk = { t: 0, uz, d: p.facing, m: uz ? 250 : 190, v: new Set(), x: p.x, y: p.y - 52 }; this.yeSes('tel', uz ? 2 : 0); } }
      const S = p.siSk; if (S) { S.t += dt; const a = S.t / 0.16, el = p.siEl || [p.x + p.facing * 30, p.y - 50], u = a < 1 ? 1 - (1 - a) * (1 - a) : 1 - Math.max(0, S.t - 0.2) / 0.16; S.x = el[0] + S.d * S.m * Math.max(0, u); S.y = el[1] + 6 * Math.sin(Math.min(1, a) * 3.1); if (a < 1.2) for (const e of L.enemies) if (e.hp > 0 && !S.v.has(e) && Math.abs(e.x - S.x) < 20 + e.w * 0.5 && Math.abs(e.y - e.h * 0.5 - S.y) < 26 + e.h * 0.5) { S.v.add(e); const c = this.heroPassiveDmgMult(p); this.hitEnemy(e, Math.round(p.hero.baseDamage * (S.uz ? 2.75 : 1.5) * c), S.uz ? -S.d * 340 : S.d * 90, -40, S.uz, { stun: S.uz ? 0.4 : 0.16 }); this.siCentik(p, e, S.uz ? 2 : 1); this.yeSes('tunc', 1); } if (S.t > 0.38) p.siSk = null; }
      if (p.siYay > 0) { p.siYay -= dt; p.vx = p.facing * 300; if (p.siYay <= 0) p.vx *= 0.3; }
    },
    sidraSkill(p, k, m) {
      const B = p.hero.baseDamage, d = p.facing, L = this.level, G = this, x0 = p.x, y0 = p.y;
      if (k === 'e') { p.siK = 0.001; return; }
      if (k === 'q') { // Sabit Eksen
        this.startCastPose(p, 'skyRaise', 0.62, false); p.vx = 0; const X = x0 + d * 46; p.invulnTimer = Math.max(p.invulnTimer, 0.3);
        this.skillEvents.push({ delay: 0.17, fn: () => { p.siEks = { x: X, y: y0, t: 4 }; G.yeSes('cak'); G.addShake(6, 0.16); G.siVur(p, X, y0 - 40, 34, 70, B * 3.1 * m, { kx: 20, ky: -30, st: 0.3 }); G.spawnVfx({ kind: 'siYay', x: X, y: y0, r: 135, d, life: 0.62 }); p.siYay = 0.26; p.vy = -230; p.onGround = false; } });
        this.skillEvents.push({ delay: 0.32, fn: () => { G.yeSes('tunc', 2); G.siVur(p, X, y0 - 60, 135, 84, B * 5.2 * m, { kx: 150, ky: -340, st: 0.4 }); G.addShake(8, 0.18); } });
      } else if (k === 'f') { // Altın Kesişim
        p.kyOz = ['nova', 6]; p.vx = 0; p.invulnTimer = Math.max(p.invulnTimer, 0.62); const X = x0 + d * 118; this.spawnVfx({ kind: 'siMakas', x: x0 + d * 8, y: y0 - 52, d, R: 230, life: 0.95 }); this.yeSes('tel', 1);
        this.skillEvents.push({ delay: 0.26, fn: () => { G.ucVur(X, y0 - 46, 112, 76, B * 4.3 * m, { kx: 0, ky: -20, st: 0.35 }); for (const e of L.enemies) if (e.hp > 0 && !e.isBoss && Math.abs(e.x - X) < 130 && Math.abs(e.y - y0) < 110) e.x += (X - e.x) * 0.45; } });
        this.skillEvents.push({ delay: 0.42, fn: () => { G.yeSes('tik'); G.ucVur(X, y0 - 46, 112, 70, B * 5.7 * m, { kx: 0, ky: -10, st: 0.35 }); } });
        this.skillEvents.push({ delay: 0.58, fn: () => { G.yeSes('tunc', 4); G.yeSes('cak'); G.hitStop = 0.07; G.addShake(13, 0.24); G.triggerFlash('#2D6BFF', 0.14, 0.18); const E = p.siEks && Math.abs(p.siEks.x - x0) < 240 ? p.siEks : null; G.siVur(p, X, y0 - 46, 116, 72, B * 9.5 * m, { d, kx: E ? 0 : 260, ky: E ? -60 : -120, st: E ? 0.6 : 0.35 }); if (E) { for (const e of L.enemies) if (e.hp > 0 && Math.abs(e.x - X) < 150 && Math.abs(e.y - y0) < 120) { if (!e.isBoss) { e.x = E.x + (Math.random() - 0.5) * 24; e.vx = 0; } e.stunTimer = Math.max(e.stunTimer || 0, e.isBoss ? 0.25 : 0.6); } G.spawnVfx({ kind: 'siKir', x: E.x, y: E.y - 50, life: 0.6, b: 2 }); G.spawnFloatText(E.x, E.y - 120, 'KESİŞİM', '#DCEBFF', true); p.siEks = null; } } });
      } else if (k === 'r') { // Çöken Kubbe Planı
        this.startCastPose(p, 'skyRaise', 1.7, true); p.vx = 0; p.invulnTimer = Math.max(p.invulnTimer, 1.85); const R = 250; this.spawnVfx({ kind: 'siKubbe', x: x0, y: y0, R, on: false, life: 2.25, layer: 'back' }); this.spawnVfx({ kind: 'siKubbe', x: x0, y: y0, R, on: true, life: 2.25 }); this.yeSes('tel', 0);
        [[0.34, 5.7], [0.7, 6.2], [1.0, 7.1]].forEach(([t, h], i) => this.skillEvents.push({ delay: t, fn: () => { G.yeSes('tunc', i); G.addShake(5, 0.14); for (const e of L.enemies) if (e.hp > 0 && Math.abs(e.x - x0) < R && e.y > y0 - 270 && e.y < y0 + 90) { if (!e.isBoss) { e.x += (x0 + d * 60 - e.x) * 0.3; e.vx = 0; } G.siKilit(p, e); G.hitEnemy(e, Math.round(B * h * m), 0, i === 1 ? -200 : -120, true, { stun: 0.45 }); } } }));
        this.skillEvents.push({ delay: 1.38, fn: () => { G.yeSes('cokus'); G.hitStop = 0.08; G.addShake(20, 0.5); G.triggerFlash('#DCEBFF', 0.26, 0.3); G.spawnBurst(x0, y0 - 10, '#8E9BB5', 26, 380, 420, 'rock'); G.ucVur(x0, y0 - 80, R, 190, B * 13.3 * m, { kx: 360, ky: -240, st: 0.8 }); } });
      }
    },
    // ---- YANKI
    yaKazan(p, n) { const t = this.time || 0, f = ((t % 0.5) + 0.5) % 0.5, r = f < 0.11 || f > 0.39; p.yaRez = Math.min(100, (p.yaRez || 0) + (r ? n * 1.5 : n) + (t - (p.yaSonV || -9) < 0.6 ? 2 : 0)); p.yaSonV = t; if (r) { p.yaRit = 0.3; this.yeSes('nota', p.yaNot = (p.yaNot || 0) + 1); } if (p.yaRez >= 100 && !p.yaDolu) { p.yaDolu = true; this.spawnFloatText(p.x, p.y - 112, 'ŞİMDİ DİNLE', '#F2C14E', true); } },
    yaYaz(p, ad) { p.yaKay = (p.yaKay || []).filter((q) => this.time - q.t < 3); p.yaKay.push({ t: this.time, ad }); },
    yankiTick(p, dt) {
      if (!p._yaV || !this.vfx.includes(p._yaV)) { this.spawnVfx({ kind: 'yaDunya', p, x: p.x, y: p.y, life: 1e6 }); p._yaV = this.vfx[this.vfx.length - 1]; if (p.yaRez === undefined) p.yaRez = 0; }
      if (p.yaRez < 100) p.yaDolu = false; if (p.yaRit > 0) p.yaRit -= dt;
      const at = p.attackTimer > 0 ? p.attackTimer : 0; if (at > (p.yaAtE || 0) + 0.02) { const nm = (KYAnim.get(p).clip || {}).name || 'atk1'; this.yaYaz(p, /^(atk|airAtk)/.test(nm) ? nm : 'atk1'); if (nm === 'atkCharged') { this.yeSes('dalga', 2); this.yaMermi(p, 2.4, 40); } } p.yaAtE = at;
      if (p.dashTimer > 0 && !(p.yaDsE > 0)) { p.yaSes = 0.4; p.yaDsV = new Set(); p.invulnTimer = Math.max(p.invulnTimer, 0.36); this.spawnVfx({ kind: 'yaHalka', x: p.x, y: p.y - 4, r: 60, life: 0.7, yas: 0.24, c: '#8FEAF2' }); AudioEngine.tone(1760, 0.3, 'sine', 0.05, 440); } p.yaDsE = p.dashTimer;
      if (p.yaSes > 0) { p.yaSes -= dt; for (const e of this.level.enemies) if (e.hp > 0 && p.yaDsV && !p.yaDsV.has(e) && Math.abs(e.x - p.x) < 24 + e.w * 0.4 && Math.abs(e.y - p.y) < 60) { if (!p.yaDsV.size) { p.yaRez = Math.min(100, p.yaRez + 10); this.spawnFloatText(p.x, p.y - 100, '+10 REZONANS', '#F2C14E', false); this.yeSes('nota', 3); } p.yaDsV.add(e); } }
    },
    yaMermi(p, c, dy) { const uz = p.yaRez >= 50, d = p.facing; this.projectiles.push({ kind: 'yaDalga', owner: 'player', x: p.x + d * 44, y: p.y - (dy || 48), vx: d * 560, vy: 0, dmg: Math.max(1, Math.round(p.hero.baseDamage * c * this.heroPassiveDmgMult(p) * (p.powerBuffTimer > 0 ? 1.35 : 1))), color: uz ? '#F2C14E' : '#5CE1E6', radius: 22, pierce: true, hitIds: new Set(), kbX: 150, life: uz ? 0.7 : 0.55, omur: uz ? 0.7 : 0.55 }); },
    yaYer(p, x, y, d, c, uz) { for (let i = 0; i < 2; i++) this.skillEvents.push({ delay: i * 0.14, fn: () => { this.yeSes('dalga', i * 2); this.projectiles.push({ kind: 'yaYer', owner: 'player', x: x + d * 30, y: y - 30, vx: d * 520, vy: 0, dmg: Math.max(1, Math.round(c)), color: '#8FEAF2', radius: 30, pierce: true, hitIds: new Set(), kbX: 280, heavy: true, life: uz ? 0.78 : 0.62, omur: uz ? 0.78 : 0.62 }); } }); },
    yankiSkill(p, k, m) {
      const B = p.hero.baseDamage * this.heroPassiveDmgMult(p), d = p.facing, L = this.level, G = this, x0 = p.x, y0 = p.y;
      if (k === 'e') { this.yaYaz(p, 'throw'); this.skillEvents.push({ delay: 0.12, fn: () => { G.yeSes('nota', p.yaNot = (p.yaNot || 0) + 1); G.yaMermi(p, 1.9); } }); return; }
      if (k === 'q') { // Rezonans Tokmağı
        this.startCastPose(p, 'skyRaise', 0.6, false); p.vx = 0; this.yaYaz(p, 'castSky'); p.invulnTimer = Math.max(p.invulnTimer, 0.35);
        this.skillEvents.push({ delay: 0.36, fn: () => { G.yeSes('cak'); G.addShake(9, 0.2); const X = p.x + p.facing * 44, n = G.ucVur(X, p.y - 34, 70, 60, B * 4.2 * m, { kx: 180, ky: -200, st: 0.4 }); if (n) G.yaKazan(p, 6); G.spawnVfx({ kind: 'yaHalka', x: X, y: p.y - 2, r: 110, life: 0.5, yas: 0.2, c: '#F2C14E' }); G.yaYer(p, X, p.y, p.facing, B * 3.3 * m, p.yaRez >= 50); } });
      } else if (k === 'f') { // Yankı Bırakma
        p.kyOz = ['nova', 6]; const rz = p.yaRez || 0, sure = 1.2 + 1.8 * rz / 100, K0 = (p.yaKay || []).filter((q) => this.time - q.t < 3), t0 = K0.length ? K0[0].t : 0, K = K0.length ? K0.map((q) => ({ t: 0.25 + q.t - t0, ad: q.ad })) : [{ t: 0.25, ad: 'atk1' }, { t: 0.6, ad: 'atk2' }, { t: 1, ad: 'atk3' }]; p.yaRez = 0; p.yaKay = [];
        const g = { hero: p.hero, golge: 1, x: x0, y: y0, vx: 0, vy: 0, facing: d, onGround: true, w: 30, h: 60 }; this.yeSes('dalga', 1); this.spawnVfx({ kind: 'yaKlon', g, K, p, x: x0, y: y0, sure, life: sure + 0.4 }); this.spawnFloatText(x0, y0 - 104, rz >= 100 ? 'TAM YANKI' : 'YANKI', '#8FEAF2', rz >= 100); const C = 0.5 * (0.7 + 0.6 * rz / 100);
        for (const q of K) if (q.t < sure) this.skillEvents.push({ delay: q.t + 0.12, fn: () => { let h = null, u = 260; for (const e of L.enemies) if (e.hp > 0 && Math.abs(e.y - g.y) < 100 && Math.abs(e.x - g.x) < u) { u = Math.abs(e.x - g.x); h = e; } if (h) g.facing = h.x >= g.x ? 1 : -1; if (q.ad === 'castSky') { G.ucVur(g.x + g.facing * 44, g.y - 34, 70, 60, B * 4.2 * C, { kx: 180, ky: -200 }); G.yaYer(p, g.x + g.facing * 40, g.y, g.facing, B * 3.3 * C, false); } else { G.ucVur(g.x + g.facing * 58, g.y - 42, 74, 56, B * (/3|Charged|Heavy/.test(q.ad) ? 3.4 : 2.4) * C * 1.6, { d: g.facing, kx: 130, ky: -90 }); G.spawnVfx({ kind: 'yaHalka', x: g.x + g.facing * 84, y: g.y - 46, r: 34, life: 0.3, c: '#F2C14E' }); G.yeSes('nota', 1); } } });
      } else if (k === 'r') { // Son Yankı
        this.startCastPose(p, 'skyRaise', 1.1, true); p.vx = 0; p.invulnTimer = Math.max(p.invulnTimer, 1.35); const rz = p.yaRez || 0; AudioEngine.tone(220, 0.4, 'sine', 0.1, 440);
        this.skillEvents.push({ delay: 0.42, fn: () => { G.yeSes('ciglik'); G.spawnVfx({ kind: 'yaCiglik', x: x0, y: y0 - 66, R: 620, life: 1.3 }); G.addShake(18, 0.7); G.triggerFlash('#5CE1E6', 0.3, 0.4); for (const pr of G.projectiles) if (pr.owner === 'enemy') pr.life = 0; } });
        [0.5, 0.72, 0.94].forEach((t, i) => this.skillEvents.push({ delay: t, fn: () => { for (const e of L.enemies) if (e.hp > 0 && Math.abs(e.x - x0) < 620 && Math.abs(e.y - y0) < 330) { G.hitEnemy(e, Math.round(B * [10, 7, 8][i] * (1 + rz / 250) * m), (e.x >= x0 ? 1 : -1) * (i === 2 ? 320 : 40), i === 2 ? -200 : -30, true, { stun: 1.5 }); } } })); p.yaRez = 0;
      }
    },
    // ---- GPT
    gpBas(p, n) { if (p.gpDol > 0) return; p.gpB = Math.min(1, (p.gpB || 0) + n); if (p.gpB >= 1) { p.gpDol = 4; this.spawnFloatText(p.x, p.y - 112, 'BASINÇ TAMAM', '#FFD26A', true); AudioEngine.noise(0.4, 3600, 0.1, 'highpass'); } },
    gpHarca(p) { if (!(p.gpDol > 0)) return false; p.gpDol = 0; p.gpB = 0; return true; },
    gpPatla(p, x, y, c) { p.gpKul = false; this.spawnVfx({ kind: 'gpBuhar', x, y, r: 130, life: 0.6 }); this.yeSes('ufle', 1); this.addShake(12, 0.26); this.ucVur(x, y, 120, 80, p.hero.baseDamage * c, { kx: 420, ky: -200, st: 0.5 }); },
    gptTick(p, dt) {
      if (!p._gpV || !this.vfx.includes(p._gpV)) { this.spawnVfx({ kind: 'gpDunya', p, x: p.x, y: p.y, life: 1e6 }); p._gpV = this.vfx[this.vfx.length - 1]; if (p.gpB === undefined) p.gpB = 0; }
      const L = this.level, nm = (KYAnim.get(p).clip || {}).name || '', at = p.attackTimer > 0 ? p.attackTimer : 0;
      if (at > (p.gpAtE || 0) + 0.02) { p.gpKul = false; if (/^(atk3|atkCharged)$/.test(nm)) { p.gpKul = this.gpHarca(p); const d = p.facing, kul = p.gpKul; this.skillEvents.push({ delay: nm === 'atk3' ? 0.24 : 0.2, fn: () => { this.yeSes('ufle', kul ? 1 : 0); this.spawnVfx({ kind: 'gpHava', x: p.x + d * 36, y: p.y - 46, d, r: kul ? 170 : 110, life: 0.42 }); } }); } else if (nm === 'atk2') this.yeSes('cek'); } p.gpAtE = at;
      if (p.gpDol > 0 && (p.gpDol -= dt) <= 0) { p.gpDol = 0; p.gpB = 0; this.spawnFloatText(p.x, p.y - 112, 'TAŞTI!', '#E9F6F4', true); this.gpPatla(p, p.x, p.y - 40, 2.6); }
      if (p.dashTimer > 0 && !(p.gpDsE > 0)) this.yeSes('su'); p.gpDsE = p.dashTimer; if (p.dashTimer > 0 && p.onGround && Math.random() < dt * 50) this.spawnBurst(p.x - p.facing * 14, p.y - 3, '#9FE0DB', 2, 130, 300, 'spark');
      const g = p.gpIzg; if (g) { g.t -= dt; g.v -= dt; const son = g.t <= 0; for (const e of L.enemies) if (e.hp > 0 && Math.abs(e.x - g.x) < 190 && Math.abs(e.y - g.y) < 130) { const u = g.x - e.x; if (!e.isBoss) { e.vx = clamp(u * 5, -260, 260); } if (g.v <= 0 && !son) this.hitEnemy(e, Math.round(p.hero.baseDamage * 0.62 * g.m), Math.sign(u) * 40, 0, false, { stun: 0.12 }); } if (g.v <= 0) { g.v = 0.3; this.yeSes('su'); } if (son) { this.yeSes('sel'); this.addShake(10, 0.26); this.spawnVfx({ kind: 'gpFiski', x: g.x, y: g.y, life: 0.7 }); this.ucVur(g.x, g.y - 70, 110, 120, p.hero.baseDamage * 4.2 * g.m, { kx: 90, ky: -460, st: 0.6 }); p.gpIzg = null; } }
    },
    gptSkill(p, k, m) {
      const B = p.hero.baseDamage, d = p.facing, L = this.level, G = this, x0 = p.x, y0 = p.y, lim = (x) => clamp(x, L.arenaMinX + 30, L.arenaMaxX - 30);
      if (k === 'e') { const kul = this.gpHarca(p), b = kul ? 1 : (p.gpB || 0) * 0.5; this.skillEvents.push({ delay: 0.12, fn: () => { const a = p.gpAgz || [p.x + d * 40, p.y - 40]; G.yeSes('su'); G.yeSes('ufle'); G.spawnVfx({ kind: 'gpHava', x: a[0], y: a[1], d: p.facing, r: 46, life: 0.24 }); G.projectiles.push({ kind: 'gpSu', owner: 'player', x: a[0], y: a[1], vx: p.facing * (620 + 120 * b), vy: -90, grav: 420, dmg: Math.round(B * (kul ? 3.6 : 1.6 + b)), color: '#7FE0DA', radius: kul ? 22 : 13 + 6 * b, destroyOnWall: true, kbX: kul ? 420 : 190, heavy: kul, pierce: kul, hitIds: kul ? new Set() : undefined, life: 1.1 }); if (p.onGround) p.vx -= p.facing * 70; } }); return; }
      if (k === 'q') { // Girdap Izgarası
        this.startCastPose(p, 'skyRaise', 0.62, false); p.vx = 0; const X = lim(x0 + d * 140);
        this.skillEvents.push({ delay: 0.34, fn: () => { G.yeSes('kapak'); G.addShake(8, 0.2); p.gpIzg = { x: X, y: y0, t: 3, v: 0.1, m }; G.spawnVfx({ kind: 'gpIzgara', x: X, y: y0, life: 3.3, layer: 'back' }); G.ucVur(X, y0 - 30, 90, 60, B * 1.4 * m, { kx: 0, ky: -80 }); } });
      } else if (k === 'f') { // Ters Akım
        p.kyOz = ['nova', 6]; p.vx = 0; p.invulnTimer = Math.max(p.invulnTimer, 0.9); let yut = 0; this.yeSes('cek', 1); this.spawnVfx({ kind: 'gpCek', x: x0 + d * 30, y: y0 - 44, d, r: 320, life: 0.78 });
        for (let i = 0; i < 12; i++) this.skillEvents.push({ delay: 0.14 + i * 0.05, fn: () => { p.vx = 0; for (const e of L.enemies) if (e.hp > 0 && (e.x - p.x) * d > 34 && (e.x - p.x) * d < 330 && Math.abs(e.y - y0) < 120) { if (!e.isBoss) e.vx = -d * 330; e.stunTimer = Math.max(e.stunTimer || 0, e.isBoss ? 0.05 : 0.2); } for (const pr of G.projectiles) if (pr.owner === 'enemy' && pr.life > 0 && (pr.x - p.x) * d > -20 && Math.abs(pr.x - p.x) < 340 && Math.abs(pr.y - (y0 - 44)) < 130) { pr.life = 0; yut++; G.spawnBurst(pr.x, pr.y, '#7FE0DA', 6, 160, 0, 'spark'); } } });
        this.skillEvents.push({ delay: 0.84, fn: () => { G.yeSes('ufle', 1); G.addShake(16, 0.36); G.hitStop = 0.05; G.spawnVfx({ kind: 'gpHava', x: p.x + d * 36, y: y0 - 46, d, r: 330, life: 0.6 }); if (yut) G.spawnFloatText(p.x, p.y - 108, yut + ' MERMİ YUTULDU', '#7FE0DA', true); G.ucVur(p.x + d * 170, y0 - 46, 175, 86, B * (11.5 + 1.6 * Math.min(8, yut)) * m, { d, kx: 620, ky: -240, st: 0.6 }); G.gpBas(p, 0.35); } });
      } else if (k === 'r') { // Baraj Kapağı
        this.startCastPose(p, 'skyRaise', 1.4, true); p.vx = 0; p.invulnTimer = Math.max(p.invulnTimer, 1.9); this.yeSes('kapak'); this.spawnVfx({ kind: 'gpSel', x: x0, y: y0, d, on: false, life: 2.5, layer: 'back' }); this.spawnVfx({ kind: 'gpSel', x: x0, y: y0, d, on: true, life: 2.5 });
        this.skillEvents.push({ delay: 0.62, fn: () => { G.yeSes('sel'); G.addShake(16, 1.2); G.triggerFlash('#3FB6B0', 0.18, 0.3); } });
        for (let i = 0; i < 10; i++) this.skillEvents.push({ delay: 0.7 + i * 0.13, fn: () => { const u = (0.7 + i * 0.13 - 0.62) / 1.35, X = x0 + d * (-260 + 1050 * u); for (const e of L.enemies) if (e.hp > 0 && (e.x - X) * d < 60 && (e.x - X) * d > -420 && Math.abs(e.y - y0) < 190) { if (!e.isBoss) e.vx = d * 420; G.hitEnemy(e, Math.round(B * (i === 9 ? 4.2 : 2.8) * m), d * (i === 9 ? 420 : 160), i % 3 === 0 ? -170 : -30, i % 3 === 0, { stun: 0.4 }); } } });
      }
    },
