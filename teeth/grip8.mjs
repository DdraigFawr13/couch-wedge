// Grip of v8's five ribs (80 wide, 2 front + 3 back, uneven load) against v5's seven (55 wide, even load). Same tufts and seeds, new carpets 301-310.
// Rule set beforehand: v8 holds at least 95% of v5 per unit weight on average, and at least 90% on every carpet.
import { sim, T } from './lib.mjs'; import { carpets } from './designs.mjs';
const L = 385, seeds = Array.from({ length: 10 }, (_, i) => 301 + i), J = [], mean = a => a.reduce((s, x) => s + x, 0) / a.length;
const foot = (N, f) => { const t = (15 + f * 64 + 40) / 124; return { front: (1 - t) * N / 160 * L, back: t * N / 240 * L, wf: 1 - t }; };
for (const N of [300, 800]) for (const f of [0, .4]) for (const c in carpets) for (const seed of seeds) for (const w of ['v5', 'front', 'back']) J.push({ N, f, c, seed, w, load: w == 'v5' ? N : foot(N, f)[w] });
const r = sim(J.map(j => ({ ...T('ribs p16'), ...carpets[j.c], bind: 13.3, drag: 2 * carpets[j.c].pile + 8, seed: j.seed, N: j.load })));
const all = []; for (const N of [300, 800]) for (const f of [0, .4]) { const o = []; for (const c in carpets) { const g = w => mean(J.flatMap((j, i) => j.N == N && j.f == f && j.c == c && j.w == w ? [r[i].grip] : [])), k = foot(N, f).wf, v8 = k * g('front') + (1 - k) * g('back'); o.push(v8 / g('v5')); all.push(v8 / g('v5')); }
  console.log(`${N} N, push ${f}: v8 / v5 on low, medium, plush`, o.map(x => x.toFixed(2)).join('  ')); }
console.log('mean', mean(all).toFixed(3), 'worst', Math.min(...all).toFixed(3), 'most torn', Math.max(...r.map(x => x.torn)).toFixed(2), all.length && mean(all) >= .95 && Math.min(...all) >= .9 ? 'PASS' : 'FAIL');
