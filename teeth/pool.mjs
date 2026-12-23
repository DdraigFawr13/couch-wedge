import { Worker, isMainThread, workerData, parentPort } from 'node:worker_threads'; import { run } from './pile.mjs';
if (!isMainThread) parentPort.on('message', o => { let r; try { r = run(o); } catch (e) { r = { err: e.message }; } parentPort.postMessage(r); });
export async function pool(jobs, k = 14) { const out = Array(jobs.length); let i = 0;
  await Promise.all(Array.from({ length: k }, async () => { const w = new Worker(new URL('./pool.mjs', import.meta.url)); while (i < jobs.length) { const j = i++; out[j] = await new Promise((r, x) => { w.once('message', r); w.once('error', x); w.postMessage(jobs[j]); }); } await w.terminate(); })); return out; }
