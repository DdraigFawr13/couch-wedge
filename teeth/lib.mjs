import { spawnSync } from 'node:child_process'; import { designs } from './designs.mjs';
const enc = o => Object.entries(o).filter(([k]) => k !== 'teeth').map(([k, v]) => `${k}=${v}`).join(' ') + (o.teeth?.length ? ' teeth=' + o.teeth.map(t => [t.x, t.z, t.bx, t.tx, t.wz, t.tz, t.d, t.rake || 0].join(',')).join('|') : '');
export const sim = jobs => { const r = spawnSync('./target/release/pile.exe', { input: jobs.map(enc).join('\n'), encoding: 'utf8', maxBuffer: 1e9 }); if (r.status) throw new Error(r.stderr); return r.stdout.trim().split(/\r?\n/).map(l => JSON.parse(l.replace(/NaN|-?inf/g, 'null'))); };
export const T = d => ({ teeth: designs[d] });
