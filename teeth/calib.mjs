import { Worker, isMainThread, workerData, parentPort } from 'node:worker_threads'; import { run } from './pile.mjs';
if (!isMainThread) { let r; try { r = run(workerData); } catch (e) { r = { err: e.message }; } parentPort.postMessage(r); }
else {
  const cur = [{ x: 0, z: 9, bx: 8, tx: 1.2, wz: 8, tz: 1.2, d: 7 }, { x: 16, z: 1.5, bx: 8, tx: 1.2, wz: 8, tz: 1.2, d: 7 }];
  const J = [];
  for (const mu of [.15, .25, .35]) J.push([`flat mu${mu}`, { mu }]);
  for (const EI of [2, 4, 8, 16]) J.push([`flat EI${EI}`, { EI }]);
  const B = { teeth: cur, EI: 4 };
  J.push(['v4', B], ['v4 half speed', { ...B, v: .02 }], ['v4 half dt', { ...B, dt: .015, settle: 28000 }], ['v4 seg11', { ...B, seg: 11, dt: .02, settle: 21000 }], ['v4 seed2', { ...B, seed: 2 }], ['v4 seed3', { ...B, seed: 3 }], ['v4 backwards', { ...B, dir: -1 }]);
  await Promise.all(J.map(([n, o]) => new Promise(r => new Worker(new URL(import.meta.url), { workerData: o }).on('message', m => { console.log(n.padEnd(18), JSON.stringify(m)); r(); }))));
}
