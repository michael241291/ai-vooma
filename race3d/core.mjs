// Shared physics core for the marble elimination races. Everything that is drawn is recorded here; scene.js only replays it.
import RAPIER from '@dimforge/rapier3d-compat';
await RAPIER.init();
export const FPS = 30, SUB = 4, R = 0.5;
export function rng(seed) { let a = seed >>> 0; return () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
export const qe = (x = 0, y = 0, z = 0) => { const c1 = Math.cos(x / 2), c2 = Math.cos(y / 2), c3 = Math.cos(z / 2), s1 = Math.sin(x / 2), s2 = Math.sin(y / 2), s3 = Math.sin(z / 2); return { x: s1 * c2 * c3 + c1 * s2 * s3, y: c1 * s2 * c3 - s1 * c2 * s3, z: c1 * c2 * s3 + s1 * s2 * c3, w: c1 * c2 * c3 - s1 * s2 * s3 }; };
export const clamp = (v, a, b) => Math.max(a, Math.min(b, v)), lerp = (a, b, t) => a + (b - a) * t, ss = t => { t = clamp(t, 0, 1); return t * t * (3 - 2 * t); };

export class Room {
  constructor(name, rule, k, alive, seed, o = {}) {
    Object.assign(this, { name, rule, k, alive: [...alive], seed, o }); this.r = rng(seed * 7919 + 13); this.w = new RAPIER.World({ x: 0, y: -14, z: 0 }); this.w.timestep = 1 / (FPS * SUB); this.ev = new RAPIER.EventQueue(true);
    this.prims = []; this.kin = []; this.ents = []; this.out = []; this.done = []; this.events = []; this.frames = { m: [], k: [], e: [], cam: [], rank: [] }; this.t = 0; this.holdT = o.hold ?? 2.6; this.ticks = []; this.dyn = [];
  }
  // ---- static / kinematic primitives. shape: box[w,h,d] cyl[r,h] sph[r] cone[r,h] cap[r,h] tor[R,r] mesh{v,i}
  add(shape, size, pos, rot = [0, 0, 0], col = '#ffffff', o = {}) {
    const q = Array.isArray(rot) ? qe(...rot) : rot, id = this.prims.length, p = { shape, size, pos, q: [q.x, q.y, q.z, q.w], col, mat: o.mat || 'plain', kin: !!o.kin || !!o.dyn, r: o.r, tag: o.tag, noShadow: o.noShadow, rep: o.rep, op: o.op }; this.prims.push(p);
    if (o.hide) p.hide = true;
    if (o.ghost) { if (o.kin) { const e = { id, body: null, pos: [...pos], q }; this.kin.push(e); return e; } return p; }
    let cd; const [a, b, c] = shape === 'mesh' ? [] : size;
    if (shape === 'box') cd = o.r ? RAPIER.ColliderDesc.roundCuboid(a / 2 - .06, b / 2 - .06, c / 2 - .06, .06) : RAPIER.ColliderDesc.cuboid(a / 2, b / 2, c / 2);
    else if (shape === 'cyl') cd = RAPIER.ColliderDesc.cylinder(b / 2, a); else if (shape === 'sph') cd = RAPIER.ColliderDesc.ball(a); else if (shape === 'cone') cd = RAPIER.ColliderDesc.cone(b / 2, a); else if (shape === 'cap') cd = RAPIER.ColliderDesc.capsule(b / 2, a);
    else if (shape === 'mesh') cd = RAPIER.ColliderDesc.trimesh(new Float32Array(size.v), new Uint32Array(size.i));
    cd.setFriction(o.fr ?? .5).setRestitution(o.re ?? .35); const bd = o.dyn ? RAPIER.RigidBodyDesc.dynamic().setLinearDamping(o.ld ?? .1) : o.kin ? RAPIER.RigidBodyDesc.kinematicPositionBased() : RAPIER.RigidBodyDesc.fixed(); if (o.dyn) cd.setDensity(o.den ?? .3);
    bd.setTranslation(...pos).setRotation(q); const body = this.w.createRigidBody(bd); this.w.createCollider(cd, body);
    if (o.kin || o.dyn) { const e = { id, body, pos: [...pos], q, dyn: !!o.dyn }; this.kin.push(e); return e; } return p;
  }
  set(e, pos, q) { e.pos = pos; if (q) e.q = Array.isArray(q) ? qe(...q) : q; if (e.body) { e.body.setNextKinematicTranslation({ x: pos[0], y: pos[1], z: pos[2] }); e.body.setNextKinematicRotation(e.q); } }
  ent(type, p, v) { const e = { type, p, v }; this.ents.push(e); return e; }           // v: array of floats recorded every frame
  // ---- sloped track running toward -z. returns f(u,x,h) -> world position on it
  track(z0, y0, len, a, w, o = {}) {
    const th = o.th ?? .6, ca = Math.cos(a), sa = Math.sin(a), at = (u, x = 0, h = 0) => [x + (o.x || 0), y0 - u * sa + h * ca, z0 - u * ca - h * sa * 1], rot = [-a, 0, 0], c = at(len / 2, 0, -th / 2);
    this.add('box', [w, th, len], c, rot, o.col || '#ffffff', { mat: o.mat, fr: o.fr ?? .45, re: o.re ?? .2, rep: o.rep });
    for (const s of o.walls ?? [-1, 1]) { const seg = Array.isArray(s) ? s : [s, 0, len], sl = seg[2] - seg[1], h = o.wh ?? 1.3; this.add('box', [.5, h + th, sl], at((seg[1] + seg[2]) / 2, seg[0] * (w / 2 + .25), (h - th) / 2), rot, o.wcol || '#ff8a3d', { r: .1, mat: o.wmat, fr: .1, re: .5 }); }
    at.rot = rot; at.len = len; at.a = a; at.w = w; at.q = (x = 0, y = 0, z = 0) => qe(-a + x, y, z); return at;
  }
  spawn(at, u0, o = {}) {                                                            // grid behind a gate
    const per = o.per ?? 8, n = this.alive.length, sp = o.sp ?? 1.12, order = [...this.alive]; for (let i = n - 1; i > 0; i--) { const j = Math.floor(this.r() * (i + 1)); [order[i], order[j]] = [order[j], order[i]]; }
    this.m = {}; order.forEach((id, i) => { const row = Math.floor(i / per), inRow = Math.min(per, n - row * per), c = i % per, p = at(u0 - row * sp, (c - (inRow - 1) / 2) * sp, R + .03); const b = this.w.createRigidBody(RAPIER.RigidBodyDesc.dynamic().setTranslation(...p).setLinearDamping(o.ld ?? this.o.ld ?? .6).setAngularDamping(.25).setCcdEnabled(true).setRotation(qe(0, Math.PI / 2 * 0, 0))); this.w.createCollider(RAPIER.ColliderDesc.ball(R).setRestitution(.42 + this.r() * .06).setFriction(.38 + this.r() * .1).setDensity(1), b); this.m[id] = { id, b, st: 0, slow: 0, prog: 0 }; });
    const gp = at(u0 + .75, 0, .9); this.gate = this.add('box', [at.w, 1.8, .25], gp, at.rot, '#ffffff', { kin: true, mat: 'stripe', r: .05 }); this.gate.home = gp;
  }
  spawnAt(ids, f, ld = .6) { this.m = {}; ids.forEach((id, i) => { const b = this.w.createRigidBody(RAPIER.RigidBodyDesc.dynamic().setTranslation(...f(i)).setLinearDamping(ld).setAngularDamping(.2).setCcdEnabled(true)); this.w.createCollider(RAPIER.ColliderDesc.ball(R).setRestitution(.4).setFriction(.8).setDensity(1), b); this.m[id] = { id, b, st: 0, slow: 0, prog: 0 }; }); }
  pos(id) { const t = this.m[id].b.translation(); return [t.x, t.y, t.z]; }
  live() { return this.alive.filter(i => this.m[i].st === 0); }
  eliminate(id, how, hide = .0) { const m = this.m[id]; if (m.st !== 0 || this.out.length >= this.k) return false; m.st = 2; m.how = how; m.tout = this.t; this.out.push(id); this.events.push({ t: this.t, type: 'out', id, how, n: this.out.length }); m.hideAt = this.t + hide; return true; }
  bite(id, how, chew = 2.0) { if (this.t < (this.chew ?? 0)) return false; if (this.eliminate(id, how)) { this.chew = this.t + chew; return true; } return false; }
  finish(id) { const m = this.m[id]; if (m.st !== 0) return; m.st = 1; m.tfin = this.t; this.done.push(id); this.events.push({ t: this.t, type: 'safe', id, n: this.done.length }); }
  park(m) { m.b.setEnabled(false); m.parked = true; }
  // ---- one simulation step; tick(t,dt) moves the hazards. prog(id) = race progress
  run(tick, prog, finishAt, o = {}) {
    const dt = 1 / (FPS * SUB), maxT = o.maxT ?? 75, need = this.alive.length - this.k; let endT = null, f = 0; this.prog = prog; this.fallY = o.fallY ?? (() => -1e9);
    for (; ;) {
      for (let s = 0; s < SUB; s++) {
        const t = this.t; if (t > this.holdT && this.gate) { const u = ss((t - this.holdT) / .35); this.set(this.gate, [this.gate.home[0], this.gate.home[1] - 3.2 * u, this.gate.home[2]]); if (u >= 1 && !this.gate.off) { this.gate.off = true; this.events.push({ t, type: 'go' }); } }
        tick(t - this.holdT, dt); this.w.step(this.ev); this.t += dt;
        for (const id of this.alive) {
          const m = this.m[id]; if (m.parked) continue; const p = this.pos(id); if (m.st === 2) { if (t > m.hideAt + 2.5 || p[1] < -200) this.park(m); continue; }
          if (m.st === 0) {
            m.prog = prog(p, id); if (p[1] < this.fallY(p)) { if (!this.eliminate(id, 'fell')) { if (this.out.length >= this.k) { const q = o.rescue ? o.rescue(p) : null; if (q) { m.b.setTranslation({ x: q[0], y: q[1], z: q[2] }, true); m.b.setLinvel({ x: 0, y: 0, z: -2 }, true); } } } }
            else if (m.prog >= finishAt) this.finish(id);
            if (t > this.holdT + 1 && !(this.cam && this.cam.disc)) { const v = m.b.linvel(), sp = Math.hypot(v.x, v.y, v.z); m.slow = sp < .5 ? m.slow + dt : 0; if (m.slow > 1.0) { m.b.applyImpulse({ x: (this.r() - .5) * 2.2, y: .9, z: -1.1 }, true); m.slow = 0; } }
          }
        }
        if (this.done.length >= need && endT === null) for (const id of this.live()) this.eliminate(id, o.lastHow || 'late');
        if (this.out.length >= this.k && endT === null) endT = this.t + (o.tail ?? 2.6);
      }
      this.rec(f++); if ((endT && this.t > endT) || this.t > maxT) break;
    }
    if (this.out.length < this.k) for (const id of this.live().sort((a, b) => this.m[a].prog - this.m[b].prog)) this.eliminate(id, 'late');
    this.stuck = this.t > maxT; return this;
  }
  rec(f) {
    const fr = []; for (const id of this.alive) { const m = this.m[id]; if (m.parked && m.st !== 1 || (m.st === 2 && this.t >= m.hideAt && m.how !== 'fell')) { fr.push(0, -999, 0, 0, 0, 0, 1); continue; } const t = m.b.translation(), q = m.b.rotation(); fr.push(t.x, t.y, t.z, q.x, q.y, q.z, q.w); } this.frames.m.push(fr);
    this.frames.k.push(this.kin.map(e => { if (e.dyn) { const t = e.body.translation(), q = e.body.rotation(); return [t.x, t.y, t.z, q.x, q.y, q.z, q.w]; } return [...e.pos, e.q.x, e.q.y, e.q.z, e.q.w]; })); this.frames.e.push(this.ents.map(e => [...e.v]));
    const rank = [...this.done, ...this.live().sort((a, b) => this.m[b].prog - this.m[a].prog)]; this.frames.rank.push(rank);
  }
  export() { const r4 = v => Math.round(v * 1e3) / 1e3; return { name: this.name, rule: this.rule, k: this.k, alive: this.alive, hold: this.holdT, theme: this.theme, decor: this.decor || [], prims: this.prims, kin: this.kin.map(e => e.id), ents: this.ents.map(e => ({ type: e.type, p: e.p })), events: this.events, out: this.out, done: this.done, n: this.frames.m.length, m: this.frames.m.map(a => a.map(r4)), k: this.frames.k.map(a => a.map(b => b.map(r4))), e: this.frames.e.map(a => a.map(b => b.map(r4))), rank: this.frames.rank, camcfg: this.cam, quota: this.k }; }
}
