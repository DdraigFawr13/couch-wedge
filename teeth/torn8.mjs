import { sim, T } from './lib.mjs'; import { carpets } from './designs.mjs';
const mean = a => a.reduce((s, x) => s + x, 0) / a.length, J = [];
const W = { 'v5 300 N': 300, 'v5 550 N': 550, 'v5 800 N': 800, 'v8 front, 800 N, push .4': 673, 'v8 front, 800 N, no push': 1071, 'v8 back, 800 N, push .4': 834 };
for (const w in W) for (const c in carpets) for (const seed of [401, 402, 403, 404]) J.push({ w, c, seed });
const r = sim(J.map(j => ({ ...T('ribs p16'), ...carpets[j.c], bind: 13.3, drag: 2 * carpets[j.c].pile + 8, seed: j.seed, N: W[j.w] })));
for (const w in W) console.log(w.padEnd(26), Object.keys(carpets).map(c => { const q = r.filter((_, i) => J[i].w == w && J[i].c == c); return `${c}: grip ${mean(q.map(x => x.grip)).toFixed(2)}, torn ${(100 * mean(q.map(x => x.torn))).toFixed(0)}%`; }).join('   '));
