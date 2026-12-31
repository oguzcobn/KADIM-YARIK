if (pr.kind === 'aqTuy') { const a = Math.atan2(pr.vy, pr.vx); ctx.rotate(a); kyAnka.kurdele(ctx, (u) => [-54 * (1 - u), 2.4 * Math.sin(u * 7 + pr.life * 30)], 9, 5, 0.75); kyAnka.tuy(ctx, 0, 0, 0, 34, 1, pr.life * 9);
    }
