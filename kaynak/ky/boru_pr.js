if (pr.kind === 'boMermi') { ctx.rotate(Math.atan2(pr.vy, pr.vx)); ctx.globalCompositeOperation = 'lighter'; const g = ctx.createLinearGradient(-62, 0, 8, 0); g.addColorStop(0, 'rgba(255,150,50,0)'); g.addColorStop(1, pr.color); ctx.fillStyle = g; ctx.fillRect(-62, -1.3, 68, 2.6); ctx.fillStyle = '#FFFFFF'; ctx.fillRect(-10, -0.9, 17, 1.8); ctx.globalCompositeOperation = 'source-over';
    }
