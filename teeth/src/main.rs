// Teeth pressed into carpet pile and dragged. Reads one job per line (key=value ... teeth=x,z,bx,tx,wz,tz,d,rake|...), prints one JSON line per job, in order.
// Units mm, N, quasi-static. For RANKING designs. Tufts are bead chains rooted in the backing; a tuft whose root pull passes `bind` tears out.
use std::io::Read; use std::sync::{atomic::{AtomicUsize, Ordering}, Mutex};
#[derive(Clone, Copy)] struct Tooth { x: f64, z: f64, bx: f64, tx: f64, wz: f64, tz: f64, d: f64, rake: f64 }
fn wrap(d: f64, l: f64) -> f64 { d - l * (d / l).round() }
fn run(line: &str) -> String {
    let kv: std::collections::HashMap<&str, &str> = line.split_whitespace().filter_map(|p| p.split_once('=')).collect();
    let g = |k: &str, d: f64| kv.get(k).map_or(d, |v| v.parse().unwrap());
    let teeth: Vec<Tooth> = kv.get("teeth").unwrap_or(&"").split('|').filter(|s| !s.is_empty()).map(|s| { let v: Vec<f64> = s.split(',').map(|q| q.parse().unwrap()).collect(); Tooth { x: v[0], z: v[1], bx: v[2], tx: v[3], wz: v[4], tz: v[5], d: v[6], rake: v[7] } }).collect();
    let (pile, ei, yarn, mu, mub, bind) = (g("pile", 10.), g("EI", 4.), g("yarn", 1.), g("mu", 0.25), g("muBack", 0.3), g("bind", 1e9));
    let (lx, lz, dir, v0, dt, m) = (g("Lx", 32.), g("Lz", 15.), g("dir", 1.), g("v", 0.04), g("dt", 0.03), g("seg", 8.) as usize);
    let load1 = g("N", 400.) * lx * lz / (115. * 55.); let pre = g("pre", 0.) * lx * lz / (115. * 55.); let drag = g("drag", 14.); let settle = g("settle", 420.);
    let (nx, nz) = ((lx / g("sx", 3.2)).round().max(3.) as usize, (lz / g("sz", 2.8)).round().max(3.) as usize);
    let (t, ds) = (nx * nz, pile / m as f64); let n = t * m;
    let mut s: i64 = (g("seed", 1.) as i64) * 7919 + 1; let mut rnd = || { s = (s * 16807) % 2147483647; s as f64 / 2147483647. - 0.5 };
    let (mut p, mut v, mut root) = (vec![[0f64; 3]; n], vec![[0f64; 3]; n], vec![[0f64; 3]; t]);
    for i in 0..t { let rx = ((i % nx) as f64 + 0.5 + 0.3 * rnd()) * lx / nx as f64; let rz = ((i / nx) as f64 + 0.5 + 0.3 * rnd()) * lz / nz as f64; root[i] = [rx, 0., rz];
        let (a, b) = (0.12 * rnd(), 0.12 * rnd()); for j in 0..m { let h = (j + 1) as f64 * ds; p[i * m + j] = [rx + a * h, h, rz + b * h]; } }
    let (kb, ka, kc, kt, r2) = (ei / ds.powi(3), 40., 10., 20., 2. * yarn); let mut dead = vec![false; t]; let mut ten = vec![0f64; t];
    let dmax = teeth.iter().fold(0f64, |a, q| a.max(q.d)); let (mut y, mut vy, mut x) = (pile + yarn + dmax, 0f64, 0f64);
    let mut pairs: Vec<(u32, u32)> = vec![]; let steps = ((settle + drag / v0) / dt) as usize; let ns = (settle / dt) as usize;
    let (mut sum, mut cnt, mut fs, mut fc, mut up, mut un, mut y0, mut tmax) = (0., 0., 0., 0., 0., 0., 0., 0f64); let win = drag - 8.;
    let mut bins = vec![(0f64, 0f64); drag.ceil() as usize + 1];
    for st in 0..steps {
        let load = if pre > 0. && st < ns / 2 { pre } else { load1 }; let dg = st >= ns; if st == ns { y0 = y; } let vx = if dg { dir * v0 * ((st - ns) as f64 * dt / 25.).min(1.) } else { 0. }; x += vx * dt;
        let mut f = vec![[0f64; 3]; n];
        if st % 15 == 0 { pairs.clear(); let gg = (r2 + 0.6) * (r2 + 0.6);
            for i in 0..n { if dead[i / m] { continue; } for j in ((i / m + 1) * m)..n { let dy = p[i][1] - p[j][1]; if dy * dy >= gg || dead[j / m] { continue; } let dx = wrap(p[i][0] - p[j][0], lx); if dx * dx >= gg { continue; } let dz = wrap(p[i][2] - p[j][2], lz); if dx * dx + dy * dy + dz * dz < gg { pairs.push((i as u32, j as u32)); } } } }
        for &(a, b) in &pairs { let (a, b) = (a as usize, b as usize); let e = [wrap(p[a][0] - p[b][0], lx), p[a][1] - p[b][1], wrap(p[a][2] - p[b][2], lz)]; let r = (e[0] * e[0] + e[1] * e[1] + e[2] * e[2]).sqrt() + 1e-9;
            if r < r2 { let k = kc * (r2 - r) / r; for q in 0..3 { f[a][q] += k * e[q]; f[b][q] -= k * e[q]; } } }
        for i in 0..t { if dead[i] { continue; } let b = i * m; let at = |j: isize| -> [f64; 3] { if j >= 0 { p[b + j as usize] } else { [root[i][0], (j + 1) as f64 * ds, root[i][2]] } };
            for j in -1..(m as isize - 1) { let (a0, a1, a2) = (at(j - 1), at(j), at(j + 1)); for q in 0..3 { let c = kb * (a0[q] - 2. * a1[q] + a2[q]); if j > 0 { f[b + j as usize - 1][q] -= c; } if j >= 0 { f[b + j as usize][q] += 2. * c; } f[b + (j + 1) as usize][q] -= c; } }
            for j in 0..m { let (a0, a1) = (at(j as isize - 1), at(j as isize)); let e = [a1[0] - a0[0], a1[1] - a0[1], a1[2] - a0[2]]; let l = (e[0] * e[0] + e[1] * e[1] + e[2] * e[2]).sqrt(); let k = ka * (l - ds) / l;
                for q in 0..3 { f[b + j][q] -= k * e[q]; if j > 0 { f[b + j - 1][q] += k * e[q]; } }
                if j == 0 && dg { ten[i] += (k * l - ten[i]) * dt / 5.; tmax = tmax.max(ten[i]); if ten[i] > bind { dead[i] = true; } } } }
        let (mut bx, mut by) = (0., 0.);
        for i in 0..n { if dead[i / m] { continue; } if p[i][1] < yarn * 0.5 { f[i][1] += kc * (yarn * 0.5 - p[i][1]); }
            let (vi, mut fi) = (v[i], f[i]);
            let mut hit = |pen: f64, a: [f64; 3]| { let fnn = kt * pen; let mut w = [vi[0] - vx, vi[1] - vy, vi[2]]; let vn = w[0] * a[0] + w[1] * a[1] + w[2] * a[2]; for q in 0..3 { w[q] -= vn * a[q]; }
                let cf = (mu * fnn / (w[0] * w[0] + w[1] * w[1] + w[2] * w[2]).sqrt().max(0.002)).min(0.8 / dt); let h = [fnn * a[0] - cf * w[0], fnn * a[1] - cf * w[1], fnn * a[2] - cf * w[2]]; for q in 0..3 { fi[q] += h[q]; } bx -= h[0]; by -= h[1]; };
            let pb = p[i][1] + yarn - y; if pb > 0. { hit(pb, [0., -1., 0.]); }
            let dep = y - p[i][1]; if dep >= 0. { for q in &teeth { if dep > q.d + yarn { continue; } let u = (dep / q.d).min(1.); let xr = wrap(p[i][0] - x - q.x, lx); let front = q.rake * u; let back = front - (q.bx + (q.tx - q.bx) * u);
                let sf = (1. + (q.rake / q.d).powi(2)).sqrt(); let bs = (q.bx - q.tx + q.rake) / q.d; let sb = (1. + bs * bs).sqrt();
                let mut best = ((xr - front) / sf, [1. / sf, q.rake / q.d / sf, 0.]); let mut tryp = |d: f64, a: [f64; 3]| if d > best.0 { best = (d, a); };
                tryp((back - xr) / sb, [-1. / sb, -bs / sb, 0.]); tryp(dep - q.d, [0., -1., 0.]);
                if q.wz < lz { let zs = (q.wz - q.tz) / q.d; let sz = (1. + zs * zs).sqrt(); let w = q.wz + (q.tz - q.wz) * u; let zr = wrap(p[i][2] - q.z + q.wz / 2., lz) - q.wz / 2.; tryp(zr, [0., 0., 1.]); tryp((-w - zr) / sz, [0., -zs / sz, -1. / sz]); }
                if best.0 < yarn { hit(yarn - best.0, best.1); } } }
            f[i] = fi; }
        for q in &teeth { let pen = q.d - y; if pen > 0. { let k = 10. * (q.tz.min(lz) / 4.).max(1.) * pen; by += k; if dg { bx -= dir * mub * k; } } }
        for i in 0..n { if dead[i / m] { continue; } for q in 0..3 { v[i][q] = (v[i][q] + f[i][q] * dt) / (1. + 0.1 * dt); p[i][q] += v[i][q] * dt; } }
        vy = ((vy + (by - load) / 20. * dt) / (1. + 0.5 * dt)).clamp(-0.05, 0.05); y += vy * dt;
        if dg { let (gr, ax) = (-bx * dir / load, x.abs()); up += by; un += 1.; if ax >= win { sum += gr; cnt += 1.; } if (1. ..3.).contains(&ax) { fs += gr; fc += 1.; } let b = &mut bins[ax as usize]; b.0 += gr; b.1 += 1.; }
    }
    let pk = bins.iter().filter(|b| b.1 > 10.).map(|b| b.0 / b.1).fold(f64::MIN, f64::max);
    format!("{{\"grip\":{:.3},\"first3mm\":{:.3},\"peak\":{:.3},\"squash\":{:.2},\"tuftPull\":{:.1},\"torn\":{:.3},\"liftBalance\":{:.3},\"curve\":[{}]}}", sum / cnt, fs / fc, pk, (1. - (y0 - yarn) / pile) * 100., tmax, dead.iter().filter(|d| **d).count() as f64 / t as f64, up / un / load1, bins.iter().filter(|b| b.1 > 10.).map(|b| format!("{:.2}", b.0 / b.1)).collect::<Vec<_>>().join(","))
}
fn main() {
    let mut s = String::new(); std::io::stdin().read_to_string(&mut s).unwrap(); let jobs: Vec<&str> = s.lines().filter(|l| !l.trim().is_empty()).collect();
    let (next, out) = (AtomicUsize::new(0), Mutex::new(vec![String::new(); jobs.len()])); let k = std::thread::available_parallelism().map_or(4, |c| c.get().saturating_sub(2).max(1));
    std::thread::scope(|sc| for _ in 0..k { sc.spawn(|| loop { let i = next.fetch_add(1, Ordering::Relaxed); if i >= jobs.len() { break; } let r = run(jobs[i]); out.lock().unwrap()[i] = r; }); });
    for l in out.into_inner().unwrap() { println!("{l}"); }
}
