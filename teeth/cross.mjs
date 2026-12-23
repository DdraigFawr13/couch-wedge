import fs from 'node:fs'; import { sim, T } from './lib.mjs'; import { carpets } from './designs.mjs';
const old = JSON.parse(fs.readFileSync('screen.json')), pick = ['flat', 'v4', 'ribs p16', 'v4 hooked', 'ribs p8'], J = []; for (const d of pick) for (const c in carpets) for (const seed of [1, 2, 3]) J.push({ d, c, seed });
const a = sim(J.map(j => ({ ...T(j.d), ...carpets[j.c], seed: j.seed })));
for (const d of pick) console.log(d.padEnd(12), Object.keys(carpets).map(c => { const m = (l) => l.reduce((s, x) => s + x, 0) / l.length; return `${c} js ${m(old.filter(o => o.d === d && o.c === c && !o.dir).map(o => o.grip)).toFixed(2)} rust ${m(a.filter((_, i) => J[i].d === d && J[i].c === c).map(o => o.grip)).toFixed(2)}`; }).join(' | '));
