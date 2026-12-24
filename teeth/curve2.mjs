// Pressure against squash for the ribbed base, from the tuft simulation. Pressure = N / (115 x 55).
import { sim } from './lib.mjs'; import { designs, carpets } from './designs.mjs'; import fs from 'fs';
const N = [6, 15, 40, 80, 160, 320, 640, 1280, 2560], J = [];
for (const d of ['flat', 'ribs p16', 'v4']) for (const c in carpets) for (const n of N) for (const pre of [0, 640]) for (const seed of [+process.argv[2], +process.argv[2]+1]) if (n <= 640 || !pre) J.push({ d, c, n, seed, pre });
const R = sim(J.map(j => ({ ...carpets[j.c], EI: carpets[j.c].EI * +process.argv[4], teeth: designs[j.d], N: j.n, seed: j.seed, drag: 1, settle: j.pre ? 1600 : 900, pre: j.pre })));
const o = {}; J.forEach((j, i) => { const key = j.d + (j.pre ? ' bedded' : ''), p = carpets[j.c].pile, y = p + 1 - R[i].squash / 100 * p; ((o[key] ??= {})[j.c] ??= {})[j.n] = (o[key][j.c][j.n] ?? 0) + y / 2; });
for (const k in o) if (k.endsWith('bedded')) for (const c in o[k]) for (const n of N) o[k][c][n] ??= Math.min(o[k.replace(' bedded', '')][c][n], o[k][c][640]);
fs.writeFileSync('curve_'+process.argv[3]+'.json', JSON.stringify(o));
for (const d in o) for (const c in o[d]) console.log(d.padEnd(16), c.padEnd(8), 'base height above backing at kPa:', N.map(n => `${(n / 6.325).toFixed(0)}:${o[d][c][n].toFixed(1)}`).join('  '));
