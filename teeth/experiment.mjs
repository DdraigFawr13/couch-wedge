import fs from 'node:fs'; import { sim, T } from './lib.mjs'; import { designs, carpets } from './designs.mjs';
const C = Object.keys(carpets), mean = a => a.reduce((s, x) => s + x, 0) / a.length, sd = a => Math.sqrt(a.reduce((s, x) => s + (x - mean(a)) ** 2, 0) / (a.length - 1));
export function stage(ds, seeds, o = {}) { const J = []; for (const d of ds) for (const c of C) for (const seed of seeds) J.push({ d, c, seed });
  const r = sim(J.map(j => ({ ...T(j.d), ...carpets[j.c], bind: 13.3, drag: 2 * carpets[j.c].pile + 8, seed: j.seed, ...o }))); return J.map((j, i) => ({ ...j, ...r[i] })); }
const q = (a, d, c, k = 'grip') => a.filter(x => x.d === d && x.c === c).map(x => x[k]);
const ratio = (a, d) => mean(C.map(c => mean(q(a, d, c)) / mean(q(a, 'v4', c)))), torn = (a, d) => mean(C.map(c => mean(q(a, d, c, 'torn'))));
const table = a => console.table([...new Set(a.map(x => x.d))].map(d => ({ d, ...Object.fromEntries(C.map(c => [c, `${mean(q(a, d, c)).toFixed(2)} ±${sd(q(a, d, c)).toFixed(2)}`])), ratio: ratio(a, d).toFixed(2), first3: mean(C.map(c => mean(q(a, d, c, 'first3mm')))).toFixed(2), torn: (100 * torn(a, d)).toFixed(0) + '%' })).sort((x, y) => y.ratio - x.ratio));
const seq = (a, n) => Array.from({ length: n }, (_, i) => a + i);
// controls first: stop if they fail
const flat = stage(['flat'], seq(1, 6)), cv = C.map(c => mean(q(flat, 'flat', c))); console.log('NEGATIVE CONTROL flat (want 0.25 +-5%)', cv.map(x => x.toFixed(3)));
const s1 = stage(Object.keys(designs), seq(1, 6)); console.log('STAGE 1 screening'); table(s1);
const back = stage(['v4'], seq(1, 6), { dir: -1 }); console.log('direction control: v4 backwards', C.map(c => mean(q(back, 'v4', c)).toFixed(2)));
const fin = Object.keys(designs).filter(d => !['v4', 'flat'].includes(d) && torn(s1, d) <= torn(s1, 'v4') + .05).sort((a, b) => ratio(s1, b) - ratio(s1, a)).slice(0, 2); console.log('finalists by rule:', fin);
const s2 = stage([...fin, 'v4', 'flat'], seq(101, 20)); console.log('STAGE 2 confirmation, new carpets'); table(s2);
const pass = {}; for (const d of fin) { // paired by seed: average over carpets of the relative gain
  const g = seq(101, 20).map(s => mean(C.map(c => { const f = n => s2.find(x => x.d === n && x.c === c && x.seed === s).grip; return (f(d) - f('v4')) / mean(q(s2, 'v4', c)); }))), se = sd(g) / Math.sqrt(20), lo = mean(g) - 2.433 * se, hi = mean(g) + 2.433 * se; // t(19), 97.5% two-sided
  const worst = Math.min(...C.map(c => mean(q(s2, d, c)) / mean(q(s2, 'v4', c)))); pass[d] = mean(g) >= .1 && lo > 0 && worst >= .95 && torn(s2, d) <= torn(s2, 'v4') + .05;
  console.log(`${d}: gain ${(100 * mean(g)).toFixed(0)}%, 97.5% CI ${(100 * lo).toFixed(0)}..${(100 * hi).toFixed(0)}%, wins ${g.filter(x => x > 0).length}/20, worst carpet ratio ${worst.toFixed(2)} -> ${pass[d] ? 'PASS' : 'FAIL'}`); }
fs.writeFileSync('results.json', JSON.stringify({ s1, s2, back, fin, pass })); console.log('controls ok:', cv.every(x => Math.abs(x / .25 - 1) <= .05));
const w = fin.filter(d => pass[d]); if (w.length) { console.log('STAGE 3 robustness: ratio to v4 [low, med, plush], 8 new seeds');
  for (const [n, o] of Object.entries({ 'friction .15': { mu: .15 }, 'friction .35': { mu: .35 }, '150 N': { N: 150 }, '800 N': { N: 800 }, 'backing friction .6': { muBack: .6 }, 'tuft 27 N': { bind: 27 }, 'half speed': { v: .02 }, 'half step': { dt: .015 } })) { const a = stage([...w, 'v4'], seq(201, 8), o); console.log(n.padEnd(20), w.map(d => d + ' ' + C.map(c => (mean(q(a, d, c)) / mean(q(a, 'v4', c))).toFixed(2)).join('/')).join('   ')); } }
