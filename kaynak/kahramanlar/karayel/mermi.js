if (pr.kind === 'tkMiz') { ctx.rotate(Math.atan2(pr.vy, pr.vx)); const t = pr.life * 22; kyFirtina.ciz(ctx, 'mizrak', 12, 0, 0.36, { is: 0.35, sy: 0.36 + 0.03 * Math.sin(t) }); for (const s of [-1, 1]) kyFirtina.simsek(ctx, -96, s * 7, -14, s * 2, 1, Math.floor(t) + s, 0.8); kyAlev.sar(ctx, -30, 2, Math.PI, 46, 9, t * 0.05, 0.7);
    }
