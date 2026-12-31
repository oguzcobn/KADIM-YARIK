if (pr.kind === 'zeMek') { const a = Math.atan2(pr.vy, pr.vx); ctx.globalAlpha = 0.5; ctx.strokeStyle = '#BFE6FF'; ctx.lineWidth = 3; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(-Math.cos(a) * 46, -Math.sin(a) * 46); ctx.lineTo(0, 0); ctx.stroke(); ctx.globalAlpha = 1; kyBuz.mektup(ctx, 0, 0, a, 0.92, 1);
    } else if (pr.kind === 'zeKiy') { kyBuz.kiymik(ctx, 0, 0, Math.atan2(pr.vy, pr.vx), 30, 11, pr.k, 1);
    }
