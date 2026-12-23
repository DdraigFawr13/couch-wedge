// Teeth pressed into carpet pile and dragged. Each tuft is a flexible beam rooted in the backing; tufts push on each other and on the teeth.
// Units mm, N, arbitrary time (quasi-static). One repeating patch of the wedge's underside. For RANKING designs, not for absolute force.
export function run(o) {
  const c = { pile: 10, sx: 3.2, sz: 2.8, yarn: 1.0, EI: 16, mu: 0.25, muBack: 0.3, kPad: 10, N: 400, area: 115 * 55, Lx: 32, Lz: 15, teeth: [], dir: 1, v: 0.04, dt: 0.03, settle: 14000, drag: 14, seg: 8, seed: 1, ...o };
  let s = c.seed * 7919 + 1; const rnd = () => ((s = (s * 16807) % 2147483647) / 2147483647) - 0.5;
  const { Lx, Lz } = c, nx = Math.max(3, Math.round(Lx / c.sx)), nz = Math.max(3, Math.round(Lz / c.sz)), T = nx * nz, M = c.seg, n = T * M, ds = c.pile / M;
  const P = new Float64Array(3 * n), V = new Float64Array(3 * n), F = new Float64Array(3 * n), root = new Float64Array(2 * T);
  for (let i = 0; i < T; i++) {
    root[2 * i] = ((i % nx) + 0.5 + 0.3 * rnd()) * Lx / nx; root[2 * i + 1] = (Math.floor(i / nx) + 0.5 + 0.3 * rnd()) * Lz / nz;
    const lx = 0.12 * rnd(), lz = 0.12 * rnd();
    for (let j = 0; j < M; j++) { const k = 3 * (i * M + j); P[k] = root[2 * i] + lx * (j + 1) * ds; P[k + 1] = (j + 1) * ds; P[k + 2] = root[2 * i + 1] + lz * (j + 1) * ds; }
  }
  const kb = c.EI / ds ** 3, ka = 40, kc = 10, kt = 20, dt = c.dt, damp = 0.1, R = 2 * c.yarn, load = c.N * Lx * Lz / c.area;
  const wrap = (d, L) => d - L * Math.round(d / L);
  let Y = c.pile + c.yarn + Math.max(0, ...c.teeth.map(t => t.d)), VY = 0, X = 0, VX = 0, pairs = [];
  const res = []; const settle = c.settle, steps = settle + Math.round(c.drag / c.v / dt);
  const D = c.teeth.map(t => { const q = t.d; return { ...t, sb: Math.hypot(1, ((t.bx - t.tx) + (t.rake || 0)) / q), sf: Math.hypot(1, (t.rake || 0) / q), sz: Math.hypot(1, (t.wz - t.tz) / q), full: t.wz >= Lz }; });
  let maxRoot = 0, fr = 0, capped = 0, upSum = 0, upN = 0;
  for (let st = 0; st < steps; st++) {
    const dragging = st >= settle; VX = dragging ? c.dir * c.v * Math.min(1, (st - settle) / 1000) : 0; X += VX * dt; F.fill(0);
    if (st % 15 === 0) {
      pairs = []; const g = R + 0.6, gx = Math.max(1, Math.floor(Lx / g)), gz = Math.max(1, Math.floor(Lz / g)), gy = Math.ceil((c.pile * 1.3) / g) + 1, cell = new Map();
      const id = k => [((Math.floor(P[k] / Lx * gx) % gx) + gx) % gx, Math.max(0, Math.min(gy - 1, Math.floor(P[k + 1] / g))), ((Math.floor(P[k + 2] / Lz * gz) % gz) + gz) % gz];
      const cid = []; for (let i = 0; i < n; i++) { const q = id(3 * i); cid.push(q); const h = q[0] + gx * (q[2] + gz * q[1]); let a = cell.get(h); if (!a) cell.set(h, a = []); a.push(i); }
      const uniq = (a, L) => [...new Set([-1, 0, 1].map(d => (a + d + L) % L))];
      for (let i = 0; i < n; i++) { const q = cid[i]; for (const x of uniq(q[0], gx)) for (const z of uniq(q[2], gz)) for (let y = Math.max(0, q[1] - 1); y <= Math.min(gy - 1, q[1] + 1); y++) for (const j of cell.get(x + gx * (z + gz * y)) || []) {
        if (j <= i || ((i / M) | 0) === ((j / M) | 0)) continue; const dx = wrap(P[3 * i] - P[3 * j], Lx), dy = P[3 * i + 1] - P[3 * j + 1], dz = wrap(P[3 * i + 2] - P[3 * j + 2], Lz); if (dx * dx + dy * dy + dz * dz < g * g) pairs.push(i, j); } }
    }
    for (let p = 0; p < pairs.length; p += 2) { const a = 3 * pairs[p], b = 3 * pairs[p + 1], dx = wrap(P[a] - P[b], Lx), dy = P[a + 1] - P[b + 1], dz = wrap(P[a + 2] - P[b + 2], Lz), r = Math.sqrt(dx * dx + dy * dy + dz * dz) + 1e-9;
      if (r < R) { const f = kc * (R - r) / r; F[a] += f * dx; F[a + 1] += f * dy; F[a + 2] += f * dz; F[b] -= f * dx; F[b + 1] -= f * dy; F[b + 2] -= f * dz; } }
    for (let i = 0; i < T; i++) { const rx = root[2 * i], rz = root[2 * i + 1], b = 3 * i * M;
      const g = (j, a) => j >= 0 ? P[b + 3 * j + a] : a === 1 ? (j + 1) * ds : a === 0 ? rx : rz;
      for (let j = -1; j < M - 1; j++) for (let a = 0; a < 3; a++) { const cu = kb * (g(j - 1, a) - 2 * g(j, a) + g(j + 1, a)); if (j > 0) F[b + 3 * (j - 1) + a] -= cu; if (j >= 0) F[b + 3 * j + a] += 2 * cu; F[b + 3 * (j + 1) + a] -= cu; }
      for (let j = 0; j < M; j++) { const dx = g(j, 0) - g(j - 1, 0), dy = g(j, 1) - g(j - 1, 1), dz = g(j, 2) - g(j - 1, 2), l = Math.sqrt(dx * dx + dy * dy + dz * dz), f = ka * (l - ds) / l, k = b + 3 * j;
        F[k] -= f * dx; F[k + 1] -= f * dy; F[k + 2] -= f * dz; if (j) { F[k - 3] += f * dx; F[k - 2] += f * dy; F[k - 1] += f * dz; } else if (dragging) maxRoot = Math.max(maxRoot, Math.abs(f * l)); } }
    let BX = 0, BY = 0;
    for (let i = 0; i < n; i++) { const k = 3 * i; if (P[k + 1] < c.yarn * 0.5) F[k + 1] += kc * (c.yarn * 0.5 - P[k + 1]);
      const hit = (pen, ax, ay, az) => { const fn = kt * pen; let tx = V[k] - VX, ty = V[k + 1] - VY, tz = V[k + 2]; const vn = tx * ax + ty * ay + tz * az; tx -= vn * ax; ty -= vn * ay; tz -= vn * az;
        const want = c.mu * fn / Math.max(Math.sqrt(tx * tx + ty * ty + tz * tz), 0.002), cf = Math.min(want, 0.8 / dt); if (dragging) { fr++; if (want > cf) capped++; } const fx = fn * ax - cf * tx, fy = fn * ay - cf * ty; F[k] += fx; F[k + 1] += fy; F[k + 2] += fn * az - cf * tz; BX -= fx; BY -= fy; };
      const pb = P[k + 1] + c.yarn - Y; let best = pb > 0 ? pb : 0, bx = 0, by = -1, bz = 0, any = pb > 0;
      if (any) hit(best, bx, by, bz);
      for (const t of D) { const dep = Y - P[k + 1]; if (dep < -0 || dep > t.d + c.yarn) continue; const u = Math.min(1, dep / t.d), xr = wrap(P[k] - X - t.x, Lx), front = (t.rake || 0) * u, back = front - (t.bx + (t.tx - t.bx) * u);
        const w = t.wz + (t.tz - t.wz) * u, zr = wrap(P[k + 2] - t.z + t.wz / 2, Lz) - t.wz / 2;   // z measured from the flat side
        const q = [[(xr - front) / t.sf, 1 / t.sf, (t.rake || 0) / t.d / t.sf, 0], [(back - xr) / t.sb, -1 / t.sb, -((t.bx - t.tx) + (t.rake || 0)) / t.d / t.sb, 0], [dep - t.d, 0, -1, 0]];
        if (!t.full) { q.push([zr, 0, 0, 1], [(-w - zr) / t.sz, 0, -(t.wz - t.tz) / t.d / t.sz, -1 / t.sz]); }
        let m = q[0]; for (const e of q) if (e[0] > m[0]) m = e; if (m[0] < c.yarn) hit(c.yarn - m[0], m[1], m[2], m[3]); } }
    for (const t of D) { const pen = t.d - Y; if (pen > 0) { const f = c.kPad * Math.max(1, Math.min(t.tz, Lz) / 4) * pen; BY += f; if (dragging) BX -= Math.sign(VX) * c.muBack * f; } }
    for (let k = 0; k < 3 * n; k++) { V[k] = (V[k] + F[k] * dt) / (1 + damp * dt); P[k] += V[k] * dt; }
    if (dragging) { upSum += BY; upN++; } const mass = 20; VY = (VY + (BY - load) / mass * dt) / (1 + 0.5 * dt); VY = Math.max(-0.05, Math.min(0.05, VY)); Y += VY * dt;
    if (st % 20 === 0) res.push([st - settle, X, -BX * c.dir / load, Y]);
  }
  const d = res.filter(r => r[0] > 0), at = (a, b) => { const q = d.filter(r => Math.abs(r[1]) >= a && Math.abs(r[1]) < b); return q.reduce((s, r) => s + r[2], 0) / q.length; };
  const y0 = res.filter(r => r[0] < 0).at(-1)[3];
  if (!Number.isFinite(at(8, 14))) throw new Error('unstable');
  let pk = 0; for (let q = 0; q + 1 < c.drag; q += 1) pk = Math.max(pk, at(q, q + 1));
  return { grip: +at(8, c.drag).toFixed(3), first3mm: +at(1, 3).toFixed(3), peak: +pk.toFixed(3), gapUnderBase: +y0.toFixed(2), tuftPull: +maxRoot.toFixed(1), squash: +((1 - (y0 - c.yarn) / c.pile) * 100).toFixed(0), liftBalance: +(upSum / upN / load).toFixed(3), capped: +(capped / fr).toFixed(3) };
}
