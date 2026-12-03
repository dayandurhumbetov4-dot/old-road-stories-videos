// Old Road Stories — ümumi animasiya köməkçiləri. Hər səhifə window.seek(t) verir.
window.P = window.P || {};
window.setParams = p => { Object.assign(window.P, p); if (window.onParams) window.onParams(); };
const ORS = {
  W: 1280, H: 720,
  ease: x => x < 0 ? 0 : x > 1 ? 1 : 1 - Math.pow(1 - x, 3),
  clamp: (x, a = 0, b = 1) => Math.max(a, Math.min(b, x)),
  // köhnə film: dən, cızıq, vinyet
  film(ctx, t) {
    const W = 1280, H = 720;
    let s = Math.floor(t * 24) * 9301;
    const rnd = () => (s = (s * 9301 + 49297) % 233280) / 233280;
    ctx.save();
    for (let i = 0; i < 260; i++) { ctx.fillStyle = `rgba(255,245,220,${0.05 * rnd()})`; ctx.fillRect(rnd() * W, rnd() * H, 2, 2); }
    for (let i = 0; i < 260; i++) { ctx.fillStyle = `rgba(0,0,0,${0.08 * rnd()})`; ctx.fillRect(rnd() * W, rnd() * H, 2, 2); }
    if (rnd() > 0.6) { ctx.strokeStyle = 'rgba(255,240,210,0.10)'; ctx.lineWidth = 1; const x = rnd() * W; ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x + rnd() * 6 - 3, H); ctx.stroke(); }
    const g = ctx.createRadialGradient(W / 2, H / 2, H * 0.35, W / 2, H / 2, H * 0.95);
    g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(0,0,0,0.55)');
    ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
    ctx.restore();
  },
  paper(ctx) {
    const g = ctx.createLinearGradient(0, 0, 0, 720);
    g.addColorStop(0, '#231d15'); g.addColorStop(1, '#17130e');
    ctx.fillStyle = g; ctx.fillRect(0, 0, 1280, 720);
  },
  C: { cream: '#f1e4c7', gold: '#d9a441', red: '#b8432f', dim: '#8c7b5e', ink: '#17130e' },
  serif: '"DejaVu Serif", Georgia, serif',
  sans: '"DejaVu Sans Condensed", "DejaVu Sans", Arial, sans-serif',
};
