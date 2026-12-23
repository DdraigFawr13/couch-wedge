import fs from 'node:fs'; import { pool } from './pool.mjs'; import { designs, carpets } from './designs.mjs';
const J = []; for (const d in designs) for (const c in carpets) for (const seed of [1, 2, 3]) J.push({ d, c, seed });
for (const c in carpets) J.push({ d: 'v4', c, seed: 1, dir: -1 });
const r = await pool(J.map(j => ({ teeth: designs[j.d], ...carpets[j.c], seed: j.seed, dir: j.dir || 1 })));
const all = J.map((j, i) => ({ ...j, ...r[i] })); fs.writeFileSync('screen.json', JSON.stringify(all, null, 0));
const m = (d, c, k, dir) => { const q = all.filter(a => a.d === d && a.c === c && (a.dir || 1) === (dir || 1)); return q.reduce((s, a) => s + a[k], 0) / q.length; };
const C = Object.keys(carpets), rows = Object.keys(designs).map(d => ({ d, ...Object.fromEntries(C.map(c => [c, m(d, c, 'grip').toFixed(2)])), ratio: (C.reduce((s, c) => s + m(d, c, 'grip') / m('v4', c, 'grip'), 0) / 3).toFixed(2), first: (C.reduce((s, c) => s + m(d, c, 'first3mm'), 0) / 3).toFixed(2), tuft: Math.max(...C.map(c => m(d, c, 'tuftPull'))).toFixed(1), squash: C.map(c => m(d, c, 'squash').toFixed(0)).join('/') }));
rows.sort((a, b) => b.ratio - a.ratio); console.table(rows); console.log('v4 backwards', C.map(c => m('v4', c, 'grip', -1).toFixed(2)), 'errors', all.filter(a => a.err).length);
