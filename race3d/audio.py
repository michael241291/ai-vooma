"""Original music + sound effects for a race. python3 audio.py <race dir> <out.wav>"""
import sys, json, os, math, wave
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'engine'))
import sound as S
from scipy.signal import butter, sosfilt
SR = S.SR; R = np.random.default_rng(5)
DIR, OUT = sys.argv[1], sys.argv[2]
P = json.load(open(f'{DIR}/plan.json')); N = int((P['T'] + .5) * SR)
mus = np.zeros((N + SR * 4, 2), np.float32); sfx = np.zeros((N + SR * 4, 2), np.float32)
hz = lambda n: 440 * 2 ** ((n - 69) / 12)

def flt(x, f, kind='low', o=2): return sosfilt(butter(o, f, kind, fs=SR, output='sos'), x)
def put(bus, x, t, g=1., pan=0.):
    i = int(t * SR)
    if i < 0 or i >= len(bus): return
    x = np.asarray(x, np.float32)[:len(bus) - i]; a = (pan + 1) * math.pi / 4
    bus[i:i + len(x), 0] += x * g * math.cos(a) * 1.3; bus[i:i + len(x), 1] += x * g * math.sin(a) * 1.3
T_ = lambda d: np.arange(int(d * SR)) / SR
def adsr(n, a=.005, r=.05, k=3.):
    e = np.exp(-np.linspace(0, k, n)); m = max(1, int(a * SR)); e[:m] *= np.linspace(0, 1, m); q = min(n, int(r * SR)); e[-q:] *= np.linspace(1, 0, q); return e
saw = lambda f, t, ph=0: 2 * ((f * t + ph) % 1) - 1
# ---- instruments
def kick(): t = T_(.34); return np.sin(2 * np.pi * (48 * t + 26 * (1 - np.exp(-t * 32)) / 8)) * np.exp(-t * 11) + .25 * np.exp(-t * 400)
def snare(): t = T_(.2); return .55 * flt(R.uniform(-1, 1, len(t)), 1800, 'high') * np.exp(-t * 20) + .5 * np.sin(2 * np.pi * 190 * t) * np.exp(-t * 28)
def clap():
    t = T_(.24); x = np.zeros(len(t))
    for d in (0, .011, .022): i = int(d * SR); x[i:] += R.uniform(-1, 1, len(t) - i) * np.exp(-t[:len(t) - i] * (70 if d < .02 else 19))
    return flt(x, [900, 5500], 'band') * .8
def hat(o=False): t = T_(.25 if o else .06); return flt(R.uniform(-1, 1, len(t)), 7500, 'high') * np.exp(-t * (14 if o else 70)) * .5
def shaker(): t = T_(.09); return flt(R.uniform(-1, 1, len(t)), 5200, 'high') * np.sin(np.pi * t / .09) ** 2 * .35
def tom(f): t = T_(.3); return np.sin(2 * np.pi * (f * t + f * .09 * (1 - np.exp(-t * 20)))) * np.exp(-t * 12)
def wood(f): t = T_(.07); return np.sin(2 * np.pi * f * t) * np.exp(-t * 60)
def bass(n, d, kind):
    t = T_(d); f = hz(n)
    if kind == 'pluck': return np.tanh(2.2 * (np.sin(2 * np.pi * f * t + 1.6 * np.exp(-t * 16) * np.sin(2 * np.pi * f * t)) )) * adsr(len(t), .004, .03, 2.4)
    x = flt(saw(f, t) + saw(f * 1.006, t) + .7 * np.sin(np.pi * 2 * f * t), 620); return np.tanh(1.3 * x) * .6 * adsr(len(t), .004, .03, 1.5)
def stab(ns, d, cut=2400):
    t = T_(d); x = sum(saw(hz(n) * q, t, i * .31) for n in ns for i, q in enumerate((.996, 1, 1.004))) / len(ns); return flt(x, cut) * adsr(len(t), .004, .05, 3.5) * .33
def ep(n, d): t = T_(d); f = hz(n); return np.sin(2 * np.pi * f * t + 1.1 * np.exp(-t * 5) * np.sin(2 * np.pi * f * 2 * t)) * adsr(len(t), .004, .08, 3.5)
def mar(n, d=.45): t = T_(d); f = hz(n); return (np.sin(2 * np.pi * f * t) + .32 * np.sin(2 * np.pi * f * 3.93 * t) * np.exp(-t * 32)) * np.exp(-t * 9)
def lead(n, d): t = T_(d); f = hz(n); v = 1 + .004 * np.sin(2 * np.pi * 5.5 * t) * np.minimum(t * 5, 1); p = np.cumsum(f * v) / SR; x = np.sign(np.sin(2 * np.pi * p)) * .45 + .55 * np.sin(2 * np.pi * p); return flt(x, 3200) * adsr(len(t), .01, .05, 1.2)
def pizz(n, d=.3): t = T_(d); f = hz(n); return sum(np.sin(2 * np.pi * f * k * t) * np.exp(-t * (9 + 6 * k)) / k for k in (1, 2, 3, 4)) * .8
# ---- styles: (bpm, root, minor?, chord degrees, drum grids, bass grid, comp, arp instrument, lead instrument, swing)
MAJ, MIN = [0, 2, 4, 5, 7, 9, 11], [0, 2, 3, 5, 7, 8, 10]
ST = {
 'funk':  dict(bpm=112, root=45, sc=MAJ, ch=[0, 3, 4, 3, 0, 5, 3, 4], k='x.....x.x..x....', s='....x.......x..x', h='x.xxx.xxx.xxx.xx', b='x..x..x.x..x.xx.', bk='pluck', comp='..x...x...x..x..', ld=mar, sw=.12, clap=False),
 'sneak': dict(bpm=102, root=45, sc=MIN, ch=[0, 0, 5, 4, 0, 3, 5, 4], k='x.......x.x.....', s='....x.......x...', h='..x...x...x...x.', b='x...x..xx...x.x.', bk='pluck', comp='....x.......x...', ld=pizz, sw=.18, clap=True),
 'samba': dict(bpm=120, root=43, sc=MAJ, ch=[0, 5, 1, 4, 0, 5, 3, 4], k='x..xx..xx..xx..x', s='..x..x.x..x.x..x', h='xxxxxxxxxxxxxxxx', b='x..xx..xx..xx..x', bk='pluck', comp='x..x..x...x.x...', ld=ep, sw=.0, clap=True),
 'drive': dict(bpm=126, root=42, sc=MIN, ch=[0, 5, 2, 6, 0, 5, 3, 4], k='x...x...x...x...', s='....x.......x...', h='..x...x...x...x.', b='..xx..xx..xx..xx', bk='saw', comp='x..x..x.....x...', ld=lead, sw=.0, clap=True),
 'final': dict(bpm=138, root=41, sc=MIN, ch=[0, 0, 5, 6, 3, 5, 6, 4], k='x...x...x...x.x.', s='....x.......x...', h='x.xxx.xxx.xxx.xx', b='x.xxx.xxx.xxx.xx', bk='saw', comp='x..x..x...x..x..', ld=lead, sw=.0, clap=True)}
def deg(st, d): o, i = divmod(d, 7); return st['root'] + st['sc'][i] + 12 * o
def melody(seed):
    r = np.random.default_rng(seed); rh = [[0, 3, 6, 8, 11, 14], [0, 2, 4, 7, 10, 12], [0, 4, 6, 8, 12, 14], [2, 4, 6, 10, 12]]; A = []
    for b in range(4):
        pos = rh[r.integers(4)] if b % 2 == 0 else A[b - 1][0]; cur = int(r.integers(0, 3)) * 2; ns = []
        for p in pos: ns.append(cur); cur = int(np.clip(cur + r.choice([-2, -1, -1, 1, 1, 2, 3]), -2, 8))
        ns[-1] = [0, 4, 2, 0][b]; A.append((pos, ns))
    return A
def track(name, t0, t1, seed, lift=False):
    st = ST[name]; b = 60 / st['bpm']; s = b / 4; bars = int(np.ceil((t1 - t0) / (4 * b))); M, M2 = melody(seed), melody(seed + 50); L = int((t1 - t0 + 1.5) * SR); D, H = np.zeros((L, 2), np.float32), np.zeros((L, 2), np.float32); K = kick(); SN, CL, HC, HO, SH = snare(), clap(), hat(), hat(True), shaker(); duck = np.ones(L, np.float32); dk = 1 - .5 * np.exp(-T_(.28) * 13)
    for bar in range(bars):
        sec = (bar // 4) % 4; full = bar >= 2; brk = sec == 2 and bar % 4 < 2 and not lift; fill = bar % 8 == 7; tr = 2 * (bar // 12) if lift else 0; c = st['ch'][bar % 8]; B = bar * 4 * b; tt = lambda i: B + i * s + (st['sw'] * s if i % 2 else 0); ns = [deg(st, c + k) + tr + 12 for k in (0, 2, 4)] + [deg(st, c + 6) + tr + 12]; ns = [n - 12 if n > 68 else n for n in ns]
        for i in range(16):
            x = tt(i)
            if x > t1 - t0: continue
            if st['k'][i] == 'x' and not brk and not (fill and i > 11): put(D, K, x, .95); q = int(x * SR); e = max(0, min(len(dk), L - q)); duck[q:q + e] = np.minimum(duck[q:q + e], dk[:e])
            if st['s'][i] == 'x' and full and not brk: put(D, SN, x, .5 if i in (4, 12) else .2); st['clap'] and i in (4, 12) and put(D, CL, x, .5, .15)
            if st['h'][i] == 'x': put(D, HO if i % 8 == 6 and full else HC, x, (.34 if i % 4 == 2 else .2), .3)
            if full and i % 2: put(D, SH, x, .28, -.4)
            if fill and i > 11: put(D, tom([210, 180, 150, 120][i - 12]), x, .55, (i - 13.5) * .3)
            if name == 'samba' and i in (0, 3, 6, 10, 12): put(D, wood(880 if i in (0, 6, 12) else 660), x, .28, .5)
            if name == 'sneak' and i in (3, 11): put(D, wood(1250), x, .25, -.5)
            if st['b'][i] == 'x' and (full or i == 0):
                n = deg(st, c) + tr - 12 + (12 if (i in (6, 14) and name != 'final') else 0); put(H, bass(n if n > 27 else n + 12, s * (1.7 if st['bk'] == 'pluck' else .95), st['bk']), x, .5)
            if st['comp'][i] == 'x' and full:
                if st['bk'] == 'saw': put(H, stab(ns[:3], s * 2, 1500 + 900 * (bar % 8) / 7), x, .5, -.1)
                else: [put(H, ep(n, s * 2.4), x, .12, -.35 + .2 * j) for j, n in enumerate(ns)]
            if (st['bk'] == 'saw' and full) or sec == 3: n = ns[[0, 2, 1, 2, 3, 2, 1, 2][i % 8]] + 12; put(H, mar(n, .25), x, .13, .5 * math.sin(i))
        if bar >= 2 and not (sec == 1 and bar % 4 == 3) and not brk:
            pos, nt = (M if sec != 1 else M2)[bar % 4]
            for j, (p, d) in enumerate(zip(pos, nt)):
                nx = pos[j + 1] if j + 1 < len(pos) else 16; du = min((nx - p) * s * .95, .5); n = deg(st, d + (c if d % 2 == 0 and j == 0 else 0)) + tr + 24; n = n - 12 if n > 84 else n; w = st['ld'](n, du) if st['ld'] is not mar and st['ld'] is not pizz else st['ld'](n); put(H, w, tt(p), {mar: .42, pizz: .42, ep: .26}.get(st['ld'], .2), .12); put(H, w, tt(p) + 3 * s, {mar: .1, pizz: .1}.get(st['ld'], .05), -.55)
    X = D + H * duck[:, None]; n = int((t1 - t0) * SR); X = X[:n + int(.25 * SR)]; f = int(.25 * SR); X[-f:] *= np.linspace(1, 0, f)[:, None]; X[:200] *= np.linspace(0, 1, 200)[:, None]; i = int(t0 * SR); e = min(len(X), len(mus) - i); mus[i:i + e] += X[:e] / np.sqrt(np.mean(X ** 2)) * .115
# ---- music plan
seg = {s['i']: s for s in P['segs']}; W = [s['T'] for s in P['segs']]
end = lambda i: seg[i]['T'] + seg[i]['len']
for a, b, st, sd in [(1, 2, 'funk', 3), (3, 3, 'sneak', 11), (4, 5, 'samba', 7), (6, 7, 'drive', 21), (8, 8, 'sneak', 15), (9, 9, 'drive', 33), (10, 10, 'funk', 9), (11, 11, 'samba', 19), (12, 12, 'drive', 27)]: track(st, seg[a]['T'] + .15, end(b) + .1, sd)
win = [e for e in P['ev'] if e['n'] == 13 and e['type'] == 'safe'][0]['T']; track('final', seg[13]['T'] + .15, win, 41, True); track('funk', win + 1.9, P['T'] + .3, 3)
for i, n in enumerate([45, 52, 48, 51, 45, 52, 48, 50, 45, 52, 48, 51, 57, 56, 55, 54, 53]): put(mus, pizz(n + 12), .15 + i * .3, .3, -.3 + .04 * i); i % 2 == 0 and put(mus, wood(1100), .15 + i * .3, .12, .4)
for i in range(18): put(mus, tom(70 + i * 4), 3.6 + i * .1, .08 + .018 * i)
for i, ch in enumerate([(53, 57, 60), (55, 59, 62), (57, 61, 64, 69)]): [put(mus, stab((n, n + 12), .32 if i < 2 else 1.3, 4200), win + .1 + i * .27 + (.12 if i == 2 else 0), .3, (n - 60) * .03) for n in ch]
# ---- effects
g = lambda f, *a, **k: np.asarray(f(*a, **k), np.float32); DING, THUD, BOOM, POP, GOB, CRU, SPL, WHO = g(S.syn_ding), g(S.syn_thud), g(S.syn_boom), g(S.syn_pop), g(S.syn_gobble), g(S.syn_crunch), g(S.syn_splash), g(S.syn_swoosh)
def sting(): t = T_(.55); return (flt(saw(330 * np.exp(-t * .9), t), 1500) * .35 + np.sin(2 * np.pi * np.cumsum(330 * np.exp(-t * 1.6)) / SR) * .5) * np.exp(-t * 5)
ST_ = sting(); CRU = flt(CRU, 6000) * .55; GOB = flt(GOB, 7000) * .8
put(sfx, BOOM, 5.35, 1.); put(sfx, THUD, 5.35, .9); put(sfx, g(S.syn_meow), 2.75, .5); put(sfx, g(S.syn_meow), 5.5, .55, .2)
for s in P['segs'][1:]: put(sfx, WHO, s['T'] - .3, .6, -.3); put(sfx, POP, s['T'] + .42, .35); put(sfx, DING, s['T'] + .5, .16)
hits = {'eaten': GOB, 'vacuumed': g(S.syn_vacuum, .9) * .8, 'grabbed': WHO, 'squashed': BOOM, 'fell': WHO, 'late': ST_}
last = -9
for e in P['ev']:
    t = e['T']
    if e['type'] == 'go': put(sfx, g(S.syn_whoosh_up), t - .3, .3); put(sfx, CRU, t, .22); [put(sfx, mar(n), t + j * .07, .3) for j, n in enumerate((72, 76, 79, 84))]
    elif e['type'] == 'pounce': put(sfx, THUD, t, .6)
    elif e['type'] == 'safe' and e['n'] < 13 and t - last > .12: put(sfx, mar(84 + (int(t * 30) % 3) * 2, .3), t, .16, .4); last = t
    elif e['type'] == 'out' and e['n'] < 13:
        put(sfx, hits[e['how']], t - (.05 if e['how'] != 'fell' else .3), {'late': .0}.get(e['how'], .62)); put(sfx, ST_, t + .05, .42)
        if e['n'] == 7: put(sfx, SPL, t + .1, .7)
        if e['how'] == 'eaten': put(sfx, CRU, t + .35, .5)
        if e['how'] == 'fell' and e['n'] in (1, 12, 10): put(sfx, THUD, t + .3, .4)
put(sfx, g(S.syn_sparkle), win + .3, .5); put(sfx, g(S.syn_sparkle), win + 1.6, .4)
# crowd cheer for the winner: filtered noise swell
t = T_(4.5); put(sfx, flt(R.uniform(-1, 1, len(t)), [600, 3200], 'band') * np.minimum(t * 5, 1) * np.exp(-np.maximum(t - 1.4, 0) * 1.1) * (1 + .25 * np.sin(2 * np.pi * 3.1 * t) * np.sin(2 * np.pi * 1.3 * t)), win + .1, .22)
# marbles: clicks from sudden velocity changes, a soft roll from speed
ck = [np.sin(2 * np.pi * f * T_(.035)) * np.exp(-T_(.035) * 170) + .5 * np.sin(2 * np.pi * f * 1.62 * T_(.035)) * np.exp(-T_(.035) * 240) for f in (1900, 2250, 2600, 3000, 3500)]; roll = np.zeros(len(sfx), np.float32); nc = 0
for s in P['segs']:
    d = json.load(open(f"{DIR}/room{s['i']}.json")); m = np.array([f for f in d['m']], np.float32).reshape(d['n'], -1, 7)[:, :, :3]; n = min(d['n'], int(s['len'] * 30)); ok = m[:, :, 1] > -900; v = np.diff(m, axis=0) * 30; v[~(ok[1:] & ok[:-1])] = 0; sp = np.linalg.norm(v, axis=2); ac = np.linalg.norm(np.diff(v, axis=0), axis=2); rk = d['rank']
    for f in range(4, n - 3):
        a = ac[f]; idx = np.argsort(-a)[:3]
        for i in idx:
            if 3 < a[i] < 60: put(sfx, ck[R.integers(5)], s['T'] + (f + 1 + R.random()) / 30, min(.02 + a[i] * .008, .17), float(R.uniform(-.6, .6))); nc += 1
    e = np.interp(np.arange(int(s['len'] * SR)) / SR * 30, np.arange(len(sp)), np.minimum(np.sort(sp, axis=1)[:, -6:].mean(1), 16)); i = int(s['T'] * SR); roll[i:i + len(e)] = e[:len(roll) - i]
nz = flt(R.uniform(-1, 1, len(roll)), [140, 620], 'band'); put(sfx, nz * roll / 16, 0, .14)
# Pip: a small mumble for each speech bubble
for j, l in enumerate(P['lines']):
    k = l['mood']; nsyl = int(np.clip(len(l['text'].split()) + 1, 2, 7)); x = g(S.syn_mumble, {'shock': 360, 'cheer': 380, 'worry': 300, 'flat': 235}.get(k, 285), nsyl, 8.5 if k in ('shock', 'cheer') else 7.2, seed=j + 1, size=.8, up=k in ('shock', 'cheer') or '?' in l['text']); put(sfx, POP, l['t'], .16, .5); put(sfx, x / (np.abs(x).max() + 1e-6), l['t'] + .06, .34, .35)
# ---- mix: music ducks a little under effects and Pip
env = np.abs(sfx).max(1); k = int(.05 * SR); env = np.convolve(env, np.ones(k) / k, 'same')[::100]; a = np.zeros_like(env); c = 0
for i, x in enumerate(env): c = x if x > c else c * .992; a[i] = c
dk = 1 - .42 * np.clip(np.interp(np.arange(len(mus)), np.arange(len(a)) * 100, a) * 3.2, 0, 1); M = mus * dk[:, None].astype(np.float32); X = (M * 1. + sfx * .95)[:N]; X = np.stack([X[:, c] + .75 * flt(X[:, c], 1800, 'high', 1) - .3 * flt(X[:, c], 110, 'low', 1) for c in (0, 1)], 1); X = np.tanh(X * 1.25) / 1.05; X[-int(.4 * SR):] *= np.linspace(1, 0, int(.4 * SR))[:, None]; X *= .93 / np.abs(X).max()
with wave.open(OUT, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((X * 32767).astype('<i2').tobytes())
r = lambda a: 20 * math.log10(np.sqrt(np.mean(a ** 2)) + 1e-9); print('ok', round(len(X) / SR, 1), 's clicks', nc, 'rms', round(r(X), 1), 'music', round(r(M[:N]), 1), 'sfx', round(r(sfx[:N]), 1))
