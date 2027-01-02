// Ten rooms of a giant house. Forward is -z. Each builder returns a finished Room (simulated).
import { Room, R, rng, qe, clamp, lerp, ss } from './core.mjs';
const PI = Math.PI, sin = Math.sin, cos = Math.cos, abs = Math.abs, hyp = Math.hypot;
// ---- the cat. v = [x,y,z, yaw,pitch,roll, mouth, gx,gy, lid, scale]
export function cat(room, pos, o = {}) { const e = room.ent('cat', { pose: o.pose || 'sit' }, [...pos, o.yaw || 0, o.pitch || 0, 0, 0, 0, 0, 0, o.s || 1]); return e; }
const look = (e, p, yaw0 = e.v[3]) => { const dx = p[0] - e.v[0], dy = p[1] - e.v[1] - 3 * e.v[10], dz = p[2] - e.v[2], a = Math.atan2(dx, dz), d = hyp(dx, dz); let g = a - e.v[3]; while (g > PI) g -= 2 * PI; while (g < -PI) g += 2 * PI; e.v[7] = lerp(e.v[7], clamp(g / .9, -1, 1), .05); e.v[8] = lerp(e.v[8], clamp(dy / d / .6, -1, 1), .05); };
const blink = (e, t) => { const u = ((t % 3.7) + 3.7) % 3.7; e.v[9] = u < .14 ? 1 : 0; };
const leader = r => { const l = r.live().sort((a, b) => r.m[b].prog - r.m[a].prog); return l.length ? r.pos(l[0]) : null; };
// arm from a shoulder to a paw: recorded as ent 'arm' v=[sx,sy,sz, px,py,pz, yaw, squash]
const arm = (room, sh, o = {}) => room.ent('arm', { r: o.r || 1.0, pr: o.pr || 1.9 }, [...sh, ...sh, 0, 0]);
const S = (...a) => a;

// 1. counter top: paw sweeps marbles off the open edge
function counter(al, k, seed) {
  const r = new Room('THE KITCHEN COUNTER', `CAT SWIPES ${k} OFF THE EDGE`, k, al, seed); r.theme = 'kitchen'; const a = .17, L = 104, at = r.track(0, 0, L, a, 11, { mat: 'marble', rep: [5, 40], walls: [-1, [1, 0, 24], [1, 86, L]], wcol: '#ff7a59' }); r.spawn(at, 9);
  const mug = (u, x, c, s = 1.15) => { r.add('cyl', [s, 2.4], at(u, x, 1.2), at.rot, c, { mat: 'gloss' }); r.add('tor', [.62, .17], at(u, x + s + .35, 1.25), [-a, 0, 0], c, { ghost: true, mat: 'gloss' }); r.add('cyl', [s * .86, .1], at(u, x, 2.42), at.rot, '#5a3118', { ghost: true }); };
  mug(17, -2.6, '#4dc9ff'); mug(20.5, 2.4, '#ffd23f'); mug(27, .2, '#ff6fa8'); for (const [u, x] of [[24, -4], [24, 3.9], [31, -3.2], [31.6, 3.2]]) { r.add('cyl', [.55, 1.7], at(u, x, .85), at.rot, '#ffffff', { mat: 'gloss' }); r.add('sph', [.56], at(u, x, 1.75), [0, 0, 0], '#c7d2e6', { ghost: true, mat: 'metal' }); }
  for (let i = 0; i < 4; i++) r.add('cap', [.42, 3.0], at(58 + i * 6.5, i % 2 ? 2.6 : -2.6, .42), [0, 0, PI / 2], '#ff9f1c', { mat: 'gloss' });               // sausages
  const c = cat(r, [-13.5, at(58)[1] - 7.5, at(58)[2] - 1], { yaw: .75, s: 2.2 }), sh = [-11, at(57)[1] + .5, at(57)[2]], ar = arm(r, sh, { r: 1.15, pr: 1.75 }), pw = r.add('sph', [1.55], [-9, sh[1], sh[2]], [0, 0, 0], '#ffffff', { kin: true, hide: true, fr: .2, re: .9 }); let st = { t0: -9, u: 42, n: 0 };
  return fin(r, t => {
    const ph = t - st.t0; if (ph > 4.0 && t > 2 && r.out.length < k) { const lv = r.live().map(i => r.pos(i)).filter(p => -p[2] / cos(a) > 27 && -p[2] / cos(a) < 82); if (lv.length) { st.t0 = t; const m = lv[Math.floor(r.r() * lv.length)]; st.u = clamp(-m[2] / cos(a) + 1.6, 29, 83); } }
    const q = t - st.t0, rest = at(st.u, -8.6, 2.4); let p; if (q < .45) p = at(st.u, lerp(-8.6, -6.2, ss(q / .45)), lerp(2.4, 4.4, ss(q / .45))); else if (q < .62) p = at(st.u, -6.2, lerp(4.4, 1.75, (q - .45) / .17)); else if (q < 1.05) p = at(st.u - 1.0 * (q - .62), lerp(-6.2, 6.6, ss((q - .62) / .43)), 1.75); else if (q < 1.9) p = at(st.u, lerp(6.6, -8.6, ss((q - 1.05) / .85)), 1.75 + 3.6 * sin(PI * (q - 1.05) / .85)); else p = rest;
    r.set(pw, p); ar.v.splice(0, 8, ...sh, ...p, PI / 2, q > .62 && q < 1.05 ? 1 : 0); look(c, leader(r) || p); blink(c, t); c.v[6] = lerp(c.v[6], q > .4 && q < 1.4 ? .55 : 0, .04); c.v[4] = .08 * sin(t * 2);
  }, at, L - 2, { fallY: p => at(-p[2] / cos(a))[1] - 4 });
}
function fin(r, tick, at, L, o = {}) { r.cam ??= {}; r.cam.a = at.a; const ca = cos(at.a); return r.run(tick, p => -p[2] / ca, L, { rescue: p => at(clamp(-p[2] / ca, 0, L), 0, 1.5), ...o }); }

// 2. stairs: the cat walks down behind and eats the slowest
function stairs(al, k, seed) {
  const r = new Room('THE STAIRS', `CAT EATS THE LAST ${k}`, k, al, seed); r.theme = 'hall'; r.cam = { front: true }; const n = 32, d = 4.2, h = 1.35, w = 11, sl = Math.atan2(h, d), at0 = r.track(26, 1.0, 26.2, .07, w, { mat: 'wood', rep: [3, 8], wcol: '#fff3d6' }); r.spawn(at0, 23.6); const y0 = at0(26)[1], cols = ['#ff5d73', '#ff7d5d'];
  for (let i = 0; i < n; i++) { r.add('box', [w, 1.4, d + .1], [0, y0 - .7 - h * (i + 1), -d * (i + .5)], [-.10, 0, 0], cols[i % 2], { mat: 'carpet', fr: .55, re: .45, rep: [3, 1] }); r.add('box', [w, .16, .3], [0, y0 - h * (i + 1) + .0 + .1 * -1 + .02, -d * (i + 1) + .05], [0, 0, 0], '#ffe9c7', { ghost: true }); for (const s of [-1, 1]) { r.add('box', [.5, 2.7, d + .05], [s * (w / 2 + .25), y0 - h * (i + 1) + .3, -d * (i + .5)], [0, 0, 0], '#fff3d6', { fr: .05, re: .5 }); if (i % 2) r.add('cyl', [.16, 3.2], [s * (w / 2 + .25), y0 - h * (i + 1) + 3.1, -d * (i + .5)], [0, 0, 0], '#ffffff', { ghost: true }); } }
  for (const s of [-1, 1]) r.add('box', [.55, .4, n * d + 2], [s * (w / 2 + .25), y0 - h * (n / 2 + .5) + 4.7, -d * n / 2], [-sl, 0, 0], '#8a4b2a', { ghost: true, mat: 'wood', r: .1 });
  const toy = (i, x, c) => { r.add('cyl', [.95, 1.1], [x, y0 - h * (i + 1) + .55, -d * (i + .5)], [0, 0, 0], c, { mat: 'gloss', re: .8 }); r.add('sph', [.75], [x, y0 - h * (i + 1) + 1.5, -d * (i + .5)], [0, 0, 0], '#ffffff', { ghost: true, mat: 'gloss' }); }; toy(3, -2.4, '#3fb6ff'); toy(5, 2.5, '#ffd23f'); toy(8, 0, '#5ce07b'); toy(10, -3, '#ff8ac4'); toy(12, 2.8, '#b28bff'); toy(15, -1.5, '#3fb6ff'); toy(18, 2.6, '#ff8ac4'); toy(21, -2.8, '#5ce07b'); toy(24, .5, '#ffd23f'); toy(27, 3, '#b28bff'); toy(29, -2.6, '#ff8a3d');
  const zE = -d * n, at1 = r.track(zE, y0 - h * n - .1, 18, .09, w, { mat: 'wood', rep: [3, 5], wcol: '#fff3d6' }); const y = z => z > 0 ? y0 + z * .07 : z > zE ? y0 + h * z / d : y0 - h * n + (z - zE) * .09;
  const c = cat(r, [0, 2, 24], { pose: 'prowl', yaw: PI, s: 1.3 }); let cz = 24;
  return fin(r, t => {
    const lv = r.live().map(i => r.pos(i)[2]).sort((a, b) => b - a), back = lv[0] ?? zE, v = t < 2.2 || r.out.length >= k ? 0 : r.t < (r.chew ?? 0) ? 1.2 : clamp(.9 * (cz - back - 2.0), 1.5, 8.5); cz -= v / 120; const bob = abs(sin(t * 5)) * .35 * (v > 0); c.v[0] = sin(t * 1.3) * 1.6; c.v[1] = y(cz) + bob; c.v[2] = cz; c.v[3] = PI; c.v[5] = .05 * sin(t * 5); c.v[6] = .35 + .35 * abs(sin(t * 5)); blink(c, t);
    for (const id of r.live()) { const p = r.pos(id); if (p[2] > cz - 4.6) r.bite(id, 'eaten', 4.4); }
  }, Object.assign(at1, { a: sl }), (15 - zE) / cos(sl), { lastHow: 'eaten', fallY: () => -1e9, rescue: () => null });
}

// 3. bathtub: swirl around and get down the drain before the paw arrives
function tub(al, k, seed) {
  const r = new Room('THE BATHTUB', `LAST ${k} IN THE TUB ARE OUT`, k, al, seed, {}); r.theme = 'bath'; const RR = 15, rd = 1.08, prof = x => { const u = (x - rd) / (RR - rd); return 6.2 * Math.pow(u, 1.55) + .9 * u; }, N = 72, M = 26, v = [], ix = [];
  for (let j = 0; j <= M; j++) { const q = rd + (RR - rd) * j / M; for (let i = 0; i < N; i++) { const b = i / N * 2 * PI; v.push(q * cos(b), prof(q), q * sin(b)); } } for (let i = 0; i < N; i++) { const b = i / N * 2 * PI; v.push((RR + .2) * cos(b), prof(RR) + 2.4, (RR + .2) * sin(b)); }
  for (let j = 0; j <= M; j++) for (let i = 0; i < N; i++) { const a = j * N + i, b = j * N + (i + 1) % N, c = a + N, d = b + N; ix.push(a, c, b, b, c, d); }
  r.add('mesh', { v, i: ix }, [0, 0, 0], [0, 0, 0], '#ffffff', { mat: 'porcelain', fr: .16, re: .3 }); const top = prof(RR); r.add('tor', [RR + .55, .6], [0, top + 2.4, 0], [PI / 2, 0, 0], '#ffffff', { ghost: true, mat: 'gloss' }); r.add('tor', [rd + .18, .2], [0, .12, 0], [PI / 2, 0, 0], '#c7d2e6', { ghost: true, mat: 'metal' });
  const at = r.track(20, top + 7.2, 15, .26, 10, { x: -9.5, mat: 'tile', rep: [5, 7], wcol: '#3fb6ff' }); r.spawn(at, 9.5);
  for (const [x, z, c] of [[4, 6.5, '#ffd23f'], [-5, -6, '#ffd23f'], [7.5, -4.5, '#ff8ac4']]) { const q = hyp(x, z), b = Math.atan2(z, x), e = r.add('sph', [1.05], [x, prof(q) + 1.0, z], [0, 0, 0], c, { mat: 'gloss', re: .9 }); r.add('sph', [.66], [x, prof(q) + 2.2, z], [0, 0, 0], c, { ghost: true, mat: 'gloss' }); r.add('cone', [.28, .5], [x, prof(q) + 2.15, z + .75], [PI / 2, 0, 0], '#ff8a1f', { ghost: true, mat: 'gloss' }); for (const s of [-1, 1]) r.add('sph', [.11], [x + s * .25, prof(q) + 2.4, z + .56], [0, 0, 0], '#111111', { ghost: true, mat: 'gloss' }); }
  const plug = r.add('cyl', [1.0, .5], [0, .35, 0], [0, 0, 0], '#ff5d73', { kin: true, mat: 'gloss', fr: .1 });
  const c = cat(r, [0, top - 7, -20], { yaw: 0, s: 2.3 }), sh = [3, top + 2, -15], ar = arm(r, sh, { r: 1.2, pr: 2 }); let pt = null; const ang = {};
  r.cam = { fixed: true }; const need = al.length - k; r.cam.a = .2;
  return r.run(t => {
    for (const id of r.live()) { const p = r.pos(id), q = hyp(p[0], p[2]); if (q < RR + 1 && p[1] < top + 2.5 && !ang[id]) { ang[id] = 1; const b = r.m[id].b, vv = b.linvel(); b.setLinvel({ x: vv.x * .3 - 1, y: vv.y * .5, z: -13.5 - r.r() * 3 }, true); b.setLinearDamping(.045); b.setAngularDamping(.02); } }
    const pu = ss((t - 11) / .5); r.set(plug, [0, .35 + 14 * pu, -8 * pu]);
    const lv = r.live(); let tg = t > 9.6 && t < 11.1 ? [0, 2.2, 0] : t >= 11.1 && t < 13 ? [sh[0], 15, sh[2] + 3] : [sh[0] + 2, sh[1] + 2.5 + .5 * sin(t * 2.2), sh[2] + 4]; if (r.done.length >= need - 0 && r.lateAt) tg = [0, 2, 0]; for (let i = 0; i < 3; i++) ar.v[3 + i] = lerp(ar.v[3 + i], tg[i], .05); const l = leader(r); if (l) look(c, l); blink(c, t); c.v[4] = .22;
  }, (p, id) => p[1] < -1.2 ? 100 : 30 - hyp(p[0], p[2]) - p[1] * .2, 99, { fallY: () => -1e9, maxT: 80 });
}

// 4. robot vacuum with the cat riding on it
function vacuum(al, k, seed) {
  const r = new Room('THE LIVING ROOM', `THE ROBOT VACUUM EATS ${k}`, k, al, seed); r.theme = 'living'; const a = .125, L = 112, at = r.track(0, 0, L, a, 15, { mat: 'rug', rep: [3, 22], wcol: '#7a4a26', wmat: 'wood', fr: .5 }); r.spawn(at, 8, { per: 11 });
  const blk = (u, x, c, s = 1.9) => r.add('box', [s, s, s], at(u, x, s / 2), [-a, .5 * sin(u * 3), 0], c, { r: .1, mat: 'block' }); blk(18, -4.8, '#ff5d73'); blk(21, 3.6, '#3fb6ff'); blk(27, -1, '#ffd23f'); blk(50, 5, '#5ce07b'); blk(56, -4, '#b28bff'); blk(62, 1.5, '#ff8a3d'); blk(74, -5, '#3fb6ff'); blk(76, 4.6, '#ff5d73'); blk(86, 0, '#ffd23f'); blk(94, -4.4, '#5ce07b'); blk(97, 4, '#ff8a3d');
  for (const [u, x] of [[36, -5.2], [39, 4.8], [68, 0]]) { r.add('cap', [.55, 2.4], at(u, x, .55), [0, 0, PI / 2 + .3], '#ffffff', { mat: 'gloss' }); for (const s of [-1, 1]) r.add('sph', [.72], [at(u, x, .6)[0] + s * 1.35 * cos(.3), at(u, x, .62)[1] + s * 1.35 * sin(.3), at(u, x)[2]], [0, 0, 0], '#ffffff', { ghost: true, mat: 'gloss' }); }
  const V = r.add('cyl', [2.3, 1.1], at(60, 0, .6), at.rot, '#2b2f45', { kin: true, mat: 'gloss', fr: .1, re: .2 }), V2 = r.add('tor', [2.3, .2], at(60, 0, .7), [PI / 2 - a, 0, 0], '#ff4d4d', { kin: true, ghost: true, mat: 'gloss' }), c = cat(r, at(60, 0, 1.2), { pose: 'ride', s: .95 }); let x = 0, u = 64, vx = 5, vu = -4, gone = 0;
  return fin(r, (t, dt) => {
    if (t > 1) { const lv = r.live().map(i => r.pos(i)).filter(p => -p[2] / cos(a) < u + 1.5); if (r.out.length >= k || !lv.length) { gone += dt; vx = lerp(vx, 0, .02); vu = lerp(vu, r.out.length >= k ? 0 : 5, .02); } else { let b = lv[0], bd = 1e9; for (const p of lv) { const d = hyp(p[0] - x, -p[2] / cos(a) - u); if (d < bd) { bd = d; b = p; } } const du = -b[2] / cos(a) - u, dx = b[0] - x, d = hyp(du, dx) + .01; vx = lerp(vx, dx / d * 6.2, .012); vu = lerp(vu, clamp(du / d * 6.2, -6, 4.8), .012); } x = clamp(x + vx * dt, -5, 5); u = clamp(u + vu * dt, 24, 100); }
    const yaw = Math.atan2(vx, -vu), p = at(u, x, .6); r.set(V, p, qe(-a, 0, 0)); r.set(V2, at(u, x, .75)); const cp = at(u, x, 1.15); c.v[0] = cp[0]; c.v[1] = cp[1]; c.v[2] = cp[2]; c.v[3] = lerp(c.v[3], clamp(yaw, -1.1, 1.1), .03); c.v[5] = -.02 * vx; c.v[6] = r.out.length && t + r.holdT - r.m[r.out.at(-1)].tout < .5 ? .9 : .15; const l = leader(r); if (l) look(c, l); blink(c, t);
    if (r.out.length < k) for (const id of r.live()) { const m = r.pos(id); if (hyp(m[0] - x, -m[2] / cos(a) - u) < 2.95) r.bite(id, 'vacuumed', 6.2); }
  }, at, L - 3);
}

// 5. bridge over the fish tank, the tail swings across
function tail(al, k, seed) {
  const r = new Room('THE FISH TANK', `THE TAIL KNOCKS ${k} INTO THE WATER`, k, al, seed); r.theme = 'tank'; const a = .15, at1 = r.track(0, 0, 18, a, 10, { mat: 'wood', rep: [3, 5], wcol: '#22c3d6' }), at = at1; r.spawn(at, 9);
  const e = at(18), at2 = r.track(e[2], e[1], 46, a, 5.4, { mat: 'wood', rep: [2, 14], walls: [] }), f = at2(46), at3 = r.track(f[2], f[1], 14, a, 10, { mat: 'wood', rep: [3, 4], wcol: '#22c3d6' }); for (const s of [-1, 1]) { r.add('box', [4.2, 2, .6], at(17.3, s * 4.1, .8), [-a, -s * .5, 0], '#22c3d6', { r: .1, re: .5 }); }
  for (const s of [-1, 1]) for (let i = 0; i < 6; i++) r.add('box', [.35, .28, 6.6], at2(4 + i * 7.7, s * 2.6, .1), at2.rot, '#ffd23f', { r: .1, re: .2, fr: .1 });
  const wy = at2(23)[1] - 8; r.add('box', [60, .1, 90], [0, wy, -40], [0, 0, 0], '#25b7e8', { ghost: true, mat: 'water' });
  const ts = [12, 24, 36].map((u, i) => { const pv = at2(u, 0, 13); return { u, pv, ph: i * 2.1, sp: 1.75 + .25 * i, ent: r.ent('tail', { L: 12 }, [...pv, 0]), b: r.add('cap', [1.0, 5], pv, [0, 0, 0], '#ffffff', { kin: true, hide: true, fr: .1, re: 1.0 }) }; });
  const c = cat(r, [-24, wy + 2, at2(38)[2]], { yaw: .8, s: 2.2 });
  return fin(r, t => {
    for (const q of ts) { const full = r.out.length >= k ? .0 : 1; q.am = lerp(q.am ?? 1, full, .004); const th = (.95 * sin(t * q.sp + q.ph)) * q.am + (1 - q.am) * 1.35, L = 11.2; const p = [q.pv[0] + sin(th) * (L - 2.5), q.pv[1] - cos(th) * (L - 2.5), q.pv[2]]; r.set(q.b, p, [0, 0, th]); q.ent.v[3] = th; }
    const l = leader(r); if (l) look(c, l); blink(c, t); c.v[6] = lerp(c.v[6], r.out.length >= k ? .5 : .1, .02);
  }, Object.assign(at, { a }), 73, { fallY: p => at(-p[2] / cos(a))[1] - 3.5, rescue: p => at(clamp(-p[2] / cos(a), 0, 70), 0, 1.6) });
}

// 6. cardboard boxes: one of five hides the cat
function boxes(al, k, seed) {
  const r = new Room('THE CARDBOARD BOXES', `ONE BOX HIDES THE CAT`, k, al, seed); r.theme = 'attic'; const a = .165, L = 74, w = 16, at = r.track(0, 0, L, a, w, { mat: 'planks', rep: [4, 16], wcol: '#c98f55' }); r.spawn(at, 8, { per: 12 }); const n = 5, lw = w / n, hide = Math.floor(r.r() * n);
  for (let i = 0; i < 5; i++) for (let j = 0; j < 7 - i % 2; j++) r.add('cyl', [.42, 1.5], at(14 + i * 3.4, (j - (6 - i % 2) / 2) * 2.35, .75), at.rot, ['#ff5d73', '#ffd23f', '#3fb6ff', '#5ce07b', '#b28bff'][i], { mat: 'gloss', re: .75 });
  const U = 40, D = 11; for (let i = 1; i < n; i++) r.add('box', [.35, 2.2, 22], at(U + 1, -w / 2 + i * lw, 1.1), at.rot, '#d9a566', { mat: 'card' });
  const bx = []; for (let i = 0; i < n; i++) { const x = -w / 2 + (i + .5) * lw, c = '#d9a566'; r.add('box', [lw - .1, .3, D], at(U + 7, x, 4.6), at.rot, c, { ghost: true, mat: 'card' }); for (const s of [-1, 1]) r.add('box', [.2, 4.6, D], at(U + 7, x + s * (lw / 2 - .1), 2.3), at.rot, c, { ghost: true, mat: 'card' }); r.add('box', [lw - .2, 1.5, .15], [at(U + 1.3, x, 5)[0], at(U + 1.3, x, 5.1)[1], at(U + 1.3, x)[2]], [-.9, 0, 0], '#e8bd84', { ghost: true, mat: 'card' }); r.add('num', [1.5, i + 1], at(U + 1.35, x, 3.95), [0, 0, 0], '#2b2f45', { ghost: true }); r.add('box', [lw - .3, 4.3, .12], at(U + 1.75, x, 2.25), at.rot, '#33211a', { ghost: true }); bx.push(x); }
  r.cam = { high: 2.2, maxu: 35.5 }; const c = cat(r, at(U + 9, bx[hide], .0), { pose: 'head', s: .78 }), ey = r.ent('eyes', {}, [...at(U + 2.2, bx[hide], 2.2), 0]); let pop = null;
  return fin(r, t => {
    const inl = r.live().filter(id => { const p = r.pos(id), u = -p[2] / cos(a); return abs(p[0] - bx[hide]) < lw / 2 && u > U - 1.5 && u < U + 12; }); if (inl.length && pop === null) pop = t; const q = pop === null ? 0 : ss((t - pop) / .22), back = r.out.length >= k ? ss((t + r.holdT - r.m[r.out.at(-1)].tout - .7) / .6) : 0, g = q * (1 - back), p = at(U + 9 - 8.8 * g, bx[hide], .1 + .5 * g); c.v[0] = p[0]; c.v[1] = p[1]; c.v[2] = p[2]; c.v[6] = g * (.55 + .45 * abs(sin(t * 9))); blink(c, t); { const w = Math.floor(t / 1.7 + 9), e0 = at(U + 1.5, bx[(w * 7 + seed) % n], 2.4); ey.v.splice(0, 4, ...e0, pop === null && ((t + 17) % 1.7) > .5 ? 1 : 0); } if (pop === null) c.v[1] = -900;
    if (g > .8) for (const id of inl) { const m = r.pos(id); if (-m[2] / cos(a) > U - 1.8) r.bite(id, 'eaten', 1.6); }
  }, at, L - 2);
}

// 7. keyboard: laser dot warns, the paw slams
function keys(al, k, seed) {
  const r = new Room('THE KEYBOARD', `RED DOT = PAW! ${k} GET SQUASHED`, k, al, seed); r.theme = 'desk'; const a = .15, L = 96, w = 14, at = r.track(0, 0, L, a, w, { col: '#2b2f45', mat: 'plain', wcol: '#8f9bb8' }); r.spawn(at, 8, { per: 11 }); const rows = ['QWERTY', 'ASDFGH', 'ZXCVBN', 'TINYC', 'HAOS!?', 'UIOPJK', 'PIPCAT', 'MNBVGY'];
  for (let i = 0; i < 21; i++) for (let j = 0; j < 6; j++) { const u = 13.5 + i * 3.5, x = (j - 2.5) * 2.28; if (u > L - 12) continue; r.add('box', [2.0, .5, 3.1], at(u, x, -.15), at.rot, (i + j) % 5 ? '#f7f9ff' : ['#ff8ac4', '#ffd23f', '#5ce07b', '#3fb6ff'][(i + j) % 4], { r: .1, ghost: true, mat: 'key' }); r.add('key', [1.2, rows[i % 8][j % rows[i % 8].length]], at(u, x, .118), [-PI / 2 - a, 0, 0], '#2b2f45', { ghost: true }); }
  for (const [u, x] of [[22, -4.5], [30, 4], [47, -1], [60, 4.6], [66, -4.2], [74, 2], [80, -3]]) r.add('cyl', [.8, 1.9], at(u, x, .95), at.rot, '#ff5d73', { mat: 'gloss', re: .7 });
  const c = cat(r, [0, at(L)[1] + 1, at(L)[2] - 9], { yaw: 0, s: 2.7 }), dot = r.ent('dot', {}, [0, -99, 0, 0]), arms = [-1, 1].map(s => arm(r, [s * 6, 0, 0], { r: 1.3, pr: 2.5 })), pw = r.add('cyl', [2.4, 1.6], [0, 60, 0], at.rot, '#ffffff', { kin: true, hide: true, fr: .4, re: .6 }); let s0 = -2, tg = [0, 30], side = 0;
  return fin(r, t => {
    const q = t - s0; if (q > 5.0 && t > 4 && r.out.length < k) { const lv = r.live().map(i => [i, r.pos(i)]).filter(z => { const u = -z[1][2] / cos(a); return u > 12 && u < 80; }); if (lv.length) { const [i, p] = lv[Math.floor(r.r() * lv.length)], v = r.m[i].b.linvel(); s0 = t; side ^= 1; tg = [clamp(p[0] + v.x * .4, -5.4, 5.4), clamp(-p[2] / cos(a) - v.z * .82, 12, 82)]; } }
    const [x, u] = tg, on = q < 1.25 && q >= 0; const d = at(u, x, .42); dot.v.splice(0, 4, d[0] + .15 * sin(t * 31), on ? d[1] : -99, d[2] + .15 * cos(t * 27), on ? 1 : 0);
    let h = 26; if (q >= .55 && q < .85) h = lerp(26, 9, ss((q - .55) / .3)); else if (q >= .85 && q < .98) h = lerp(9, 1.2, (q - .85) / .13); else if (q >= .98 && q < 1.35) h = 1.2; else if (q >= 1.35) h = lerp(1.2, 26, ss((q - 1.35) / .5)); const p = at(u, x, h); r.set(pw, p, qe(-a, 0, 0)); arms.forEach((z, i) => { const act = i === side; const shp = [(i ? 1 : -1) * 7 + x * .3, p[1] + 9, p[2] - 15]; z.v.splice(0, 8, ...shp, ...(act ? [p[0], p[1] + .5, p[2]] : [shp[0], shp[1] + 12, shp[2]]), 0, act && q > .95 && q < 1.35 ? 1 : 0); });
    if (q >= .93 && q < 1.05 && r.out.length < k) for (const id of r.live()) { const m = r.pos(id); if (hyp(m[0] - x, -m[2] / cos(a) - u) < 2.3) { if (r.bite(id, 'squashed', .5)) r.park(r.m[id]); } }
    look(c, d); blink(c, t); c.v[6] = lerp(c.v[6], q > .8 && q < 1.5 ? .6 : 0, .05);
  }, at, L - 3);
}

// 8. plinko cat tree: the cat waits at the bottom
function tree(al, k, seed) {
  const r = new Room('THE CAT TREE', `DROP INTO HIS MOUTH = OUT (${k})`, k, al, seed); r.theme = 'tree'; const a = .95, L = 62, w = 20, at0 = r.track(9, 5.4, 9.2, .2, w, { mat: 'carpet', rep: [5, 3], wcol: '#b5713c' }); r.spawn(at0, 7, { per: 13 }); const e = at0(9), at = r.track(e[2] + .4, e[1] - .1, L, a, w, { mat: 'sisal', rep: [4, 9], wcol: '#b5713c', wh: 2.6, fr: .3 }); const cs = ['#ff5d73', '#ffd23f', '#3fb6ff', '#5ce07b', '#b28bff'];
  for (let i = 0; i < 16; i++) for (let j = 0; j < 8 - i % 2; j++) r.add('cyl', [.48, 1.7], at(4.5 + i * 3.1, (j - (7 - i % 2) / 2) * 2.62, .8), at.rot, cs[(i + j) % 5], { mat: 'gloss', re: .7 });
  const f = at(L), fl = r.track(f[2], f[1], 30, .16, w, { mat: 'carpet', rep: [5, 8], wcol: '#b5713c' }); const c = cat(r, [0, f[1] - .6, f[2] - 2.5], { pose: 'head', s: 1.25, yaw: PI }); let x = 0, x1 = 0, go = 0, full = 0;
  r.cam = { a: .75, plinko: true, yb: f[1], zb: f[2] };
  return r.run((t, dt) => {
    if (t > go) { go = t + .9 + r.r() * .9; const lv = r.live().map(i => r.pos(i)).filter(p => p[1] > f[1] + 1).sort((p, q) => p[1] - q[1]); x1 = lv.length ? clamp(lv[0][0] + (r.r() - .5) * 4.5, -7, 7) : 0; } if (r.out.length >= k) { full += dt; x1 = -14; } x += clamp(x1 - x, -1, 1) * 8 * dt; c.v[0] = x; c.v[1] = f[1] - .6 + .2 * abs(sin(t * 6)); c.v[4] = -.35; c.v[6] = r.out.length >= k ? .1 : .75 + .25 * sin(t * 7); blink(c, t); const l = leader(r); if (l) look(c, l);
    if (r.out.length < k) for (const id of r.live()) { const p = r.pos(id); if (abs(p[0] - x) < 2.2 && p[1] < f[1] + 3.6 && p[2] > f[2] - 4.5 && p[2] < f[2] + 2.6) r.bite(id, 'eaten', .9); }
  }, p => e[1] - p[1] + (p[2] < f[2] ? (f[2] - p[2]) * .5 : 0), e[1] - fl(13)[1] + 6.2, { fallY: () => -1e9 });
}

// 9. yarn: giant balls roll down from behind
function yarn(al, k, seed) {
  const r = new Room('THE YARN AVALANCHE', `YARN PUSHES ${k} OFF THE SHELF`, k, al, seed); r.theme = 'shelf'; r.cam = { front: true }; const a = .16, L = 118, w = 11.5, at = r.track(0, 0, L, a, w, { mat: 'wood', rep: [3, 24], walls: [[-1, 0, 14], [1, 0, 14], [-1, 102, L], [1, 102, L]], wcol: '#b28bff' }); r.spawn(at, 9); for (const [u, x, c] of [[20, 0, 0], [29, -2.7, 1], [29, 2.7, 2], [39, 0, 3], [49, -2.9, 4], [49, 2.9, 0], [59, 0, 1], [69, -2.5, 2], [69, 2.5, 3], [79, 0, 4], [89, -2.8, 0], [89, 2.8, 1]]) { r.add('cyl', [.95, 1.7], at(u, x, .85), at.rot, ['#ff5d73', '#ffd23f', '#3fb6ff', '#5ce07b', '#ff8ac4'][c], { mat: 'gloss', re: .7 }); r.add('cyl', [1.15, .22], at(u, x, 1.75), at.rot, '#ffffff', { ghost: true, mat: 'gloss' }); }
  const cs = ['#ff4fa3', '#22c3d6', '#ffb21f', '#8f6bff', '#5ce07b', '#ff6a4d'], ys = cs.map((c, i) => r.add('sph', [1.75 + .25 * (i % 3)], [(i - 2.5) * 5, 30 + 6 * i, 40], [0, 0, 0], c, { dyn: true, mat: 'yarn', den: .12, re: .6, fr: .9, ld: .05 })); ys.forEach(y => y.body.setEnabled(false)); const c = cat(r, at(-9, 0, -1.2), { yaw: PI, s: 1.9 }); let nx = 5, i = 0;
  return fin(r, t => {
    if (t > nx && i < 30 && r.out.length < k) { const y = ys[i % 6]; i++; nx = t + 3.3; const lv = r.live().map(z => r.pos(z)), bk = lv.length ? Math.min(...lv.map(p => -p[2] / cos(a))) : 0, p = at(Math.max(-1, bk - 9), (r.r() - .5) * 5, 3.2); y.body.setEnabled(true); y.body.setTranslation({ x: p[0], y: p[1], z: p[2] }, true); y.body.setLinvel({ x: (r.r() - .5) * 5, y: 0, z: -15 }, true); y.body.setAngvel({ x: -8, y: 0, z: 0 }, true); }
    c.v[6] = .3 + .2 * sin(t * 3); blink(c, t);
  }, at, L - 3, { fallY: p => at(-p[2] / cos(a))[1] - 4 });
}

// 10. final: race to the golden tuna
function final(al, k, seed) {
  const r = new Room('THE GOLDEN TUNA', 'FIRST TO THE TUNA WINS EVERYTHING', k, al, seed, { ld: .3 }); r.theme = 'gold'; const a = .23, L = 172, w = 11, at = r.track(0, 0, L, a, w, { mat: 'gold', rep: [3, 40], wcol: '#ffd23f' }); r.spawn(at, 8); const B = [], cs = ['#ff5d73', '#3fb6ff', '#5ce07b', '#b28bff'];
  for (let i = 0; i < 3; i++) for (let j = 0; j < 3 - i % 2; j++) r.add('cyl', [.6, 1.7], at(18 + i * 4, (j - (2 - i % 2) / 2) * 3.1, .85), at.rot, cs[(i + j) % 4], { mat: 'gloss', re: .75 });
  const bar = (u, x, l, sp) => { const p = at(u, x, .8); B.push({ u, x, sp, e: r.add('box', [l, .9, .55], p, at.rot, '#ffffff', { kin: true, r: .1, mat: 'bone', re: .7 }) }); r.add('cyl', [.5, 1.6], p, at.rot, '#ffd23f', { ghost: true, mat: 'gloss' }); }; bar(38, 0, 6, 1.3); bar(50, -2.8, 3.8, -1.6); bar(50, 2.8, 3.8, 1.6); bar(128, 0, 6, -1.3); bar(140, -2.8, 3.6, 1.6); bar(140, 2.8, 3.6, -1.6);
  for (let i = 0; i < 4; i++) { const s = i % 2 ? 1 : -1; r.add('box', [5.4, 1.4, .6], at(66 + i * 9, s * 3.0, .7), [-a, -s * .5, 0], cs[i % 4], { r: .1, fr: .05, re: .45 }); }
  const P = [106, 112, 118].map((u, i) => r.add('box', [3.2, 2, 1.2], at(u, 0, 1), at.rot, cs[i], { kin: true, r: .1, re: .7 })); for (const [u, x] of [[152, -3], [152, 3], [158, 0], [164, -3], [164, 3]]) r.add('cyl', [.8, 1.8], at(u, x, .9), at.rot, '#ff8ac4', { mat: 'gloss', re: .9 });
  const e = at(L + 3.5); r.add('cyl', [5.5, 3], [0, e[1] - 1.6, e[2] - 3], [0, 0, 0], '#ffcf3a', { mat: 'metal' }); r.add('cyl', [5.1, .2], [0, e[1] - .02, e[2] - 3], [0, 0, 0], '#ff9d7a', { mat: 'tuna' }); r.add('tor', [5.5, .28], [0, e[1] + .05, e[2] - 3], [PI / 2, 0, 0], '#ffe27a', { ghost: true, mat: 'metal' }); const c = cat(r, [0, e[1] - 9, e[2] - 15], { s: 3.0 });
  r.cam = { a, final: true, can: [0, e[1], e[2] - 3] };
  return fin(r, t => { for (const b of B) r.set(b.e, at(b.u, b.x, .8), at.q(0, t * b.sp, 0)); P.forEach((p, i) => r.set(p, at([106, 112, 118][i], 3.7 * sin(t * 1.35 + i * 2.1), 1))); const l = leader(r); if (l) look(c, l); blink(c, t); c.v[6] = .15 + .15 * sin(t * 2.2); const w = r.done[0]; if (w) { const m = r.m[w], q = clamp((r.t - m.tfin) / .7, 0, 1), p0 = m.p0 ??= r.pos(w), b = m.b; b.setTranslation({ x: lerp(p0[0], 0, q), y: lerp(p0[1], e[1] + .6, q) + 3.5 * sin(PI * q), z: lerp(p0[2], e[2] - 2, q) }, true); b.setLinvel({ x: 0, y: 0, z: 0 }, true); b.setAngvel({ x: 0, y: q < 1 ? 0 : 1.6, z: 0 }, true); c.v[6] = .1 + .5 * ss((r.t - m.tfin - .6) / .5); } }, at, L + 1.5, { tail: 7, fallY: p => at(Math.min(L, -p[2] / cos(a)))[1] - 6 });
}

// 11. mouse holes: paws shoot up through the floor
function holes(al, k, seed) {
  const r = new Room('THE MOUSE HOLES', `PAWS GRAB ${k} FROM BELOW`, k, al, seed); r.theme = 'cellar'; const a = .15, L = 104, w = 14, at = r.track(0, 0, L, a, w, { mat: 'planks', rep: [3, 24], wcol: '#5c6bc0' }); r.spawn(at, 8, { per: 11 }); const H = [];
  for (let i = 0; i < 9; i++) for (let j = 0; j < 3 - i % 2; j++) { const u = 18 + i * 8.6, x = (j - (2 - i % 2) / 2) * 4.6; H.push([u, x]); r.add('cyl', [1.75, .06], at(u, x, .01), at.rot, '#15121f', { ghost: true, mat: 'plain' }); r.add('tor', [1.75, .16], at(u, x, .03), [PI / 2 - a, 0, 0], '#8a4b2a', { ghost: true, mat: 'gloss' }); }
  for (let i = 0; i < 8; i++) { const u = 22.3 + i * 8.6, x = (i % 2 ? 1 : -1) * (2 + (i * 5 % 4)); r.add('cone', [1.15, 1.6], at(u, x, .8), at.rot, '#ffd23f', { mat: 'gloss', re: .6 }); r.add('cone', [1.15, 1.6], at(u, -x * .9, .8), at.rot, '#ffd23f', { mat: 'gloss', re: .6 }); }
  const A = [0, 1].map(() => ({ ar: arm(r, [0, -99, 0], { r: 1.0, pr: 1.5 }), pw: r.add('sph', [1.35], [0, -99, 0], [0, 0, 0], '#ffffff', { kin: true, hide: true, re: .9 }), t0: -9, h: H[0] })), c = cat(r, [0, at(L)[1] - 2, at(L)[2] - 12], { s: 2.4 });
  return fin(r, t => {
    A.forEach((q, i) => {
      if (t - q.t0 > 4.2 + i * .9 && t > 3 + i * 1.3 && r.out.length < k) { const lv = r.live().map(z => { const p = r.pos(z), v = r.m[z].b.linvel(); return [p[0] + v.x * .5, (-p[2] - v.z * .5) / cos(a)]; }); let b = null, bd = 9; for (const h of H) for (const p of lv) { const d = hyp(h[0] - p[1], h[1] - p[0]) + r.r() * 1.2; if (d < bd && A[1 - i].h !== h) { bd = d; b = h; } } if (b && bd < 4) { q.h = b; q.t0 = t; } }
      const u = t - q.t0, y = u < .5 ? -2.4 + .9 * ss(u / .2) : u < .62 ? lerp(-1.5, 1.9, (u - .5) / .12) : u < 1.0 ? 1.9 : lerp(1.9, -3.2, ss((u - 1.0) / .35)), p = at(q.h[0], q.h[1], y), s = at(q.h[0], q.h[1], -7); r.set(q.pw, u > 2 ? [0, -99, 0] : p); q.ar.v.splice(0, 8, ...(u > 2 ? [0, -99, 0, 0, -98, 0] : [...s, ...p]), 0, 0);
      if (u > .5 && u < .95) for (const id of r.live()) { const m = r.pos(id); if (hyp(m[0] - q.h[1], -m[2] / cos(a) - q.h[0]) < 1.95) r.bite(id, 'grabbed', 3.6); }
    }); for (const id of r.live()) { const p = r.pos(id), b = r.m[id].b, v = b.linvel(); if (abs(p[0]) > 6.1 && p[0] * v.x > 0) b.setLinvel({ x: -v.x * .5, y: v.y, z: v.z }, true); if (abs(p[0]) > 6.6) b.setTranslation({ x: Math.sign(p[0]) * 6.4, y: p[1], z: p[2] }, true); } const l = leader(r); if (l) look(c, l); blink(c, t); c.v[6] = .1 + .1 * sin(t * 3);
  }, at, L - 3);
}

// 12. lazy susan: hang on to the spinning plate
function susan(al, k, seed) {
  const r = new Room('THE SPINNING TABLE', `FIRST ${k} TO FALL OFF ARE OUT`, k, al, seed, { hold: 2.4 }); r.theme = 'dining'; const RR = 13; const d = r.add('cyl', [RR, 1.2], [0, -.6, 0], [0, 0, 0], '#ffffff', { kin: true, mat: 'plate', fr: 1.1, re: .1 }); r.add('cyl', [2.2, 20], [0, -11.4, 0], [0, 0, 0], '#8a4b2a', { ghost: true, mat: 'wood' });
  const ring = [[6.2, 0, '#ff5d73'], [6.2, 2.1, '#ffd23f'], [6.2, 4.2, '#5ce07b'], [10.2, 1, '#3fb6ff'], [10.2, 3.1, '#ff8ac4'], [10.2, 5.2, '#ff8a3d']].map(([q, b, c]) => ({ q, b, e: r.add('cyl', [.95, 1.5], [q * cos(b), .75, q * sin(b)], [0, 0, 0], c, { kin: true, mat: 'gloss', re: .6 }) }));
  const at = (u, x = 0, h = 0) => [x, h, -u]; at.a = 0; at.rot = [0, 0, 0]; at.w = 9; at.q = (x, y, z) => qe(x, y, z); r.m = {}; const ids = [...al]; for (let i = ids.length - 1; i > 0; i--) { const j = Math.floor(r.r() * (i + 1));[ids[i], ids[j]] = [ids[j], ids[i]]; } r.spawnAt(ids, i => { const g = i * 2.39996, q = .92 * Math.sqrt(i + .5); return [q * cos(g) * 1.12, .56, q * sin(g) * 1.12]; }, .1);
  const c = cat(r, [0, -12, -25], { s: 2.6 }), sh = [6, 3, -20], ar = arm(r, sh, { r: 1.3, pr: 2.1 }); let an = 0; r.cam = { fixed: true, disc: true, a: 0 };
  return r.run((t, dt) => {
    const w = t < 1.2 ? 0 : Math.min(2.6, .5 + .05 * (t - 1.2)) * ss((t - 1.2) / 2) * (1 + .25 * sin(t * .9)); an += w * dt; r.set(d, [0, -.6, 0], [0, -an, 0]); for (const z of ring) { const b = z.b + an; r.set(z.e, [z.q * cos(b), .75, z.q * sin(b)], [0, -an, 0]); }
    const sw = (t * .55) % 1, px = sw < .6 ? lerp(-9, 9, sw / .6) : lerp(9, -9, (sw - .6) / .4), zz = -Math.sqrt(Math.max(1, RR * RR - px * px)) - .6; const tg = [px, sw < .6 ? .3 : 3.5, zz]; for (let i = 0; i < 3; i++) ar.v[3 + i] = lerp(ar.v[3 + i], tg[i], .12); ar.v[0] = px * .4 + 3; const l = leader(r); if (l) look(c, l); blink(c, t); c.v[4] = .2; c.v[6] = .25 + .2 * sin(t * 4);
  }, p => 50 - hyp(p[0], p[2]), 1e9, { fallY: () => -3.2, maxT: 70 });
}

// 13. bed: every pounce shakes the mattress
function bed(al, k, seed) {
  const r = new Room('THE BED', `EVERY POUNCE SHAKES ${k} OFF`, k, al, seed); r.theme = 'bedroom'; const a = .14, L = 96, w = 13, at = r.track(0, 0, L, a, w, { mat: 'quilt', rep: [2, 15], th: 3.2, fr: .55, walls: [[-1, 0, 16], [1, 0, 16], [-1, 86, L], [1, 86, L]], wcol: '#ffffff' }); r.spawn(at, 9, { per: 10 });
  for (const [u, x, c] of [[22, -3.5, 0], [30, 3.2, 1], [41, -1, 2], [52, 4, 3], [62, -3.6, 1], [73, 1.5, 0]]) { r.add('cap', [1.1, 3.2], at(u, x, .5), [0, 0, PI / 2], ['#ff8ac4', '#8fd6ee', '#ffd23f', '#b28bff'][c], { mat: 'carpet', re: .5, fr: .3 }); }
  const c = cat(r, [0, 40, -40], { pose: 'head', s: 1.7 }); let t0 = -1.5, u = 34, x = 0, hit = true, n = 0;
  return fin(r, t => {
    let q = t - t0; if (q > 5.0 && r.out.length < k) { const lv = r.live().map(i => r.pos(i)), md = lv.length ? lv.map(p => -p[2] / cos(a)).sort((p, z) => z - p)[Math.floor(lv.length * .3)] : 40; t0 = t; q = 0; hit = false; u = clamp(md + 9, 26, 88); x = (n++ % 2 ? 1 : -1) * 1.6; }
    let h; if (q < .9) h = lerp(0, 17, Math.sin(ss(q / .9) * PI / 2)); else if (q < 1.25) h = lerp(17, .2, ((q - .9) / .35) ** 2); else h = .2 - .5 * Math.exp(-(q - 1.25) * 4) * sin((q - 1.25) * 16); const side = q > 2.6 ? ss((q - 2.6) / 1.2) : q < .9 ? 1 - ss(q / .9) : 0; const p = at(u, x + 17 * side * (n % 2 ? 1 : -1), h - 3 * side); c.v[0] = p[0]; c.v[1] = p[1]; c.v[2] = p[2];
    if (!hit && q >= 1.25) { hit = true; r.events.push({ t: r.t, type: 'pounce' }); for (const id of r.live()) { const m = r.pos(id), d = hyp(m[0] - p[0], m[2] - p[2]), f = clamp(1 - d / 26, 0, 1); if (f > 0) r.m[id].b.applyImpulse({ x: ((m[0] - p[0]) / (d + 1) * 1.0 + (r.r() - .5) * 2.0) * f, y: 3.1 * f + .2, z: .5 * f }, true); } }
    const l = leader(r); if (l) look(c, l); blink(c, t); c.v[6] = q > .6 && q < 2 ? .8 : .15;
  }, at, L - 3, { fallY: p => at(-p[2] / cos(a))[1] - 4 });
}

// lineup before the race and the winner's podium: short physics scenes without eliminations
export function lineup(al, seed) {
  const r = new Room('LINEUP', '', 0, al, seed); r.theme = 'living'; r.cam = { lineup: true, a: 0 }; r.add('box', [60, 1, 60], [0, -.5, 0], [0, 0, 0], '#ffffff', { mat: 'rug', rep: [8, 8], fr: 1 }); const cs = ['#ff5d73', '#ff8a3d', '#ffd23f', '#5ce07b', '#3fb6ff']; for (let i = 0; i < 5; i++) r.add('box', [14, 1.1 * (i + 1), 1.7], [0, .55 * (i + 1), 3.4 - i * 1.7], [0, 0, 0], cs[i], { r: .1, mat: 'gloss', fr: 1 });
  r.spawnAt(al, i => { const row = Math.floor(i / 8), c = i % 8; return [(c - 3.5) * 1.55, 1.1 * (row + 1) + .5, 3.4 - row * 1.7 + .05]; }, 1.5); for (const id of al) { const b = r.m[id].b; b.setAngularDamping(3); b.setRotation(qe(.25, 0, 0)); } const c = cat(r, [0, -9, -9], { s: 2.0 }), ar = arm(r, [9, 4, -9], { r: 1.3, pr: 2.2 }); const N = 30 * 8.4;
  for (let f = 0; f < N; f++) { for (let s = 0; s < 4; s++) { const t = r.t; if (!r.hit && t > 5.35) { r.hit = true; r.events.push({ t, type: 'pounce' }); for (const id of al) { const b = r.m[id].b; b.setLinearDamping(.1); b.applyImpulse({ x: (r.r() - .5) * 1.5, y: 2.6 + r.r() * 1.4, z: .6 + r.r() }, true); } } r.w.step(r.ev); r.t += 1 / 120; } const t = r.t, u = ss((t - 2.6) / 1.1); c.v[1] = lerp(-14, 1.5, u); c.v[4] = .18 * u; c.v[7] = clamp(1.1 * sin((t - 3.4) * 2.2), -1, 1) * (t > 3.4 && t < 5 ? 1 : .0); c.v[8] = -.6; c.v[6] = t > 5.2 ? .95 : t > 4.6 ? .2 : 0; c.v[9] = (t > 4.2 && t < 4.32) ? 1 : 0; const q = t - 5.0; const p = q < 0 ? [lerp(16, 11, u), lerp(-8, 10, u), lerp(-9, 2, u)] : q < .35 ? [11, lerp(10, 1.6, ss(q / .35) ** 2), lerp(2, 4, q / .35)] : [11, 1.6, 4]; ar.v.splice(0, 8, 15, 5 * u - 8 * (1 - u), -7, ...p, 0, q > .35 && q < .6 ? 1 : 0); r.rec(f); }
  return r;
}
export function podium(win, seed) {
  const r = new Room('PODIUM', '', 0, [win], seed); r.theme = 'gold'; r.cam = { podium: true, a: 0 }; r.add('cyl', [14, 1], [0, -.5, 0], [0, 0, 0], '#8a5be0', { mat: 'carpet', rep: [4, 4] }); r.add('cyl', [4, 1.6], [0, .8, 0], [0, 0, 0], '#ffcf3a', { mat: 'metal' }); r.add('cyl', [3, 1.6], [0, 2.4, 0], [0, 0, 0], '#ffdf6a', { mat: 'metal' }); r.spawnAt([win], () => [0, 3.72, 0]); const c = cat(r, [0, -4, -9], { s: 2.0 }); for (let f = 0; f < 30 * 13; f++) { const t = f / 30; r.t = t; r.m[win].b.setRotation(qe(.12, t * .9 - .6, 0)); c.v[8] = -.5; c.v[6] = .25 + .2 * abs(sin(t * 3)); blink(c, t); c.v[5] = .05 * sin(t * 3); c.v[1] = -4 + .4 * abs(sin(t * 3)); r.rec(f); } return r;
}
export const ROOMS = [counter, stairs, boxes, tub, susan, vacuum, tail, holes, keys, bed, tree, yarn, final];
export const KS = [4, 4, 3, 3, 3, 3, 3, 3, 3, 3, 2, 2, 3];
export function thumb(o) {
  const r = new Room('THUMB', '', 0, o.ids, 1); r.theme = o.theme || 'living'; r.cam = { lineup: true, a: 0 }; r.add('box', [90, 1, 60], [0, -.5, 0], [0, 0, 0], '#ffffff', { mat: 'rug', rep: [10, 8], fr: 1 });
  r.spawnAt(o.ids, i => o.pos[i]); const c = cat(r, o.cat, { s: o.s }); c.v[6] = 1; c.v[4] = o.pitch ?? .2; c.v[8] = -.55; c.v[7] = o.look ?? 0; const A = o.arms.map(q => { const e = arm(r, q.slice(0, 3), { r: 1.5, pr: 2.9 }); e.v.splice(0, 8, ...q, 0); return e; }); o.ids.forEach((id, i) => r.m[id].b.setRotation(qe(...o.rot[i]))); for (let f = 0; f < 3; f++) r.rec(f); return r;
}
