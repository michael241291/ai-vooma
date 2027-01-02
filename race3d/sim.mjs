import fs from 'fs'; import { ROOMS, KS, lineup, podium } from './rooms.mjs'; import { rng } from './core.mjs';
const SEED = +(process.argv[2] || 1), only = process.argv[3]?.split(',').map(Number), OUT = process.argv[4] || '/home/claude/pr2/race'; fs.mkdirSync(OUT, { recursive: true });
export const C = 'us gb ca au ie fr de es pt it nl be ch se pl ua tr gr hr br ar mx co pe cl in pk bd id my ph vn th jp kr sa eg ng za ma'.split(' ');
let alive = [...C]; const sum = []; const sv = (n, r) => fs.writeFileSync(`${OUT}/room${n}.json`, JSON.stringify(r.export())); sv(0, lineup(C, SEED));
for (let i = 0; i < ROOMS.length; i++) { const k = KS[i]; if (only && !only.includes(i + 1)) { if (process.argv[5] !== 'chain') { const r = rng(SEED + i); for (let j = 0; j < k; j++) alive.splice(Math.floor(r() * alive.length), 1); } continue; } const t0 = Date.now(); let r = ROOMS[i](alive, k, SEED * 100 + i); const e = r.export(); fs.writeFileSync(`${OUT}/room${i + 1}.json`, JSON.stringify(e)); const hows = {}; r.out.forEach(x => hows[r.m[x].how] = (hows[r.m[x].how] || 0) + 1); console.log(i + 1, r.name, 'in', alive.length, 'out', r.out.map(x => x + ':' + r.m[x].how + '@' + (r.m[x].tout || 0).toFixed(1)).join(' '), 'safe', r.done.length, 'dur', (e.n / 30).toFixed(1), r.stuck ? 'STUCK' : '', ((Date.now() - t0) / 1000).toFixed(1) + 's'); alive = alive.filter(x => !r.out.includes(x)); }
console.log('left', alive);

if (alive.length === 1) sv(ROOMS.length + 1, podium(alive[0], SEED));
