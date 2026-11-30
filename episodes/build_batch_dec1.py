"""Timeline + comp.json builder for the 1-4 Dec narrated 3D batch. Timings follow the measured narration clips."""
import json, os, subprocess, sys
R = '/tmp/claude-0/r'
def D(ep): return json.load(open(f'episodes/{ep}/vo/durations.json'))
def V(ep, k): return f'episodes/{ep}/vo/{k}.wav'
TC = {"text": "TINY CHAOS", "t0": 0, "y": 1870, "size": 38, "fill": "#FFFFFF", "x": 160}
def comp(ep, dur, caps, voice, music, sfx, extra=None, bg_bright=-0.05):
    tc = dict(TC, t1=dur)
    c = {"id": ep, "dur": round(dur, 2), "fps": 25, "frames": f"{R}/{ep}/frames", "layout": f"{R}/{ep}/layout.json",
         "bg": f"episodes/{ep}/bg.mp4", "bg_crop_x": 0, "bg_crop_w": 720, "bg_crop_h": 1280, "bg_blur": 7, "bg_bright": bg_bright,
         "captions": caps + [tc], "audio": dict({"seed": 7, "bed_gain": 0.38, "music": music, "sfx": sfx, "voice": voice}, **(extra or {})),
         "out": f"episodes/{ep}/{ep}-v1.mp4"}
    json.dump(c, open(f'episodes/{ep}/comp.json', 'w'), indent=1)
    return c

def cup(ep, texts):
    d = D(ep); cfg = json.load(open(f'episodes/{ep}/shell.json'))
    t = 0.15; l1e = t + d['l1']
    sw0 = l1e + 0.3; sw1 = sw0 + 8.0
    cfg.update(drop=[max(0.8, l1e - 1.2), l1e], swaps_from=sw0, swaps_to=sw1)
    l2 = sw0 + 0.1; l3 = sw0 + 4.4; l4 = sw1 + 0.05; l5 = l4 + d['l4'] + 0.05
    rev = l5 + d['l5'] + 0.2; r = rev + 0.15; l7 = r + d['r'] + 0.25; dur = l7 + d['l7'] + 0.9
    cfg.update(reveal_t=round(rev, 2), dur=round(dur, 2))
    json.dump(cfg, open(f'episodes/{ep}/shell.json', 'w'))
    caps = [{"text": texts[0], "t0": 0, "t1": l1e, "y": 210, "size": 92, "fill": "#FFFFFF"},
            {"text": texts[1], "t0": l2, "t1": l3, "y": 240, "size": 100, "fill": "#FFD23F"},
            {"text": "FASTER...", "t0": l3, "t1": sw1, "y": 240, "size": 110, "fill": "#FF2E63"},
            {"text": "WHICH CUP?", "t0": l4, "t1": rev, "y": 220, "size": 112, "fill": "#FFFFFF"},
            {"text": "COMMENT 1, 2 OR 3", "t0": l4, "t1": rev, "y": 360, "size": 78, "fill": "#FFD23F"}]
    caps += [{"text": str(i), "t0": l4, "t1": rev, "slot": i, "y": 690, "size": 150, "fill": "#FF2E63"} for i in (1, 2, 3)]
    cd = rev - 3.0
    caps += [{"text": str(3 - k), "t0": cd + k, "t1": cd + k + 1, "y": 1500, "size": 170, "fill": "#FFFFFF"} for k in range(3)]
    caps += [{"text": "NUMBER {answer}!", "t0": rev, "t1": dur, "y": 220, "size": 120, "fill": "#3DDC84"},
             {"text": texts[2], "t0": l7, "t1": dur, "y": 360, "size": 80, "fill": "#FFFFFF"}]
    voice = [[0.15, V(ep, 'l1')], [l2, V(ep, 'l2')], [l3, V(ep, 'l3')], [l4, V(ep, 'l4')], [l5, V(ep, 'l5')], [r, V(ep, 'r')], [l7, V(ep, 'l7')]]
    sfx = [[l1e, "thud", 0.8], [cd, "tick", 0.9], [cd + 1, "tick", 0.9], [cd + 2, "tick", 0.9], [rev, "ding", 1.0], [rev + 0.1, "sparkle", 0.7]]
    comp(ep, dur, caps, voice, {"mood": "tense", "seed": hash(ep) % 9999, "gain": [[0, 0.6], [rev - 0.05, 0.6], [rev, 0.2, "step"]]}, sfx,
         {"swoosh_swaps": True, "swoosh_gain": 0.25})

def race(ep, title, win_text, win_color):
    d = D(ep); cfg = json.load(open(f'episodes/{ep}/race.json'))
    m2 = 0.15 + d['m1'] + 0.15; gate = m2 + d['m2'] + 0.05
    cfg.update(gate_t=round(gate, 2)); json.dump(cfg, open(f'episodes/{ep}/race.json', 'w'))
    return m2, gate

def race_comp(ep, title, win_text, win_color, m2, gate):
    lay = json.load(open(f'{R}/{ep}/layout.json')); fin = min(v for v in lay['finish'].values() if v is not None)
    d = D(ep); dur = max(lay['dur'], fin + d['m4'] + 1.2)
    legend = '\n'.join(f"{m['name']}" for m in json.load(open(f'episodes/{ep}/race.json'))['marbles'])
    cols = [m['color'] for m in json.load(open(f'episodes/{ep}/race.json'))['marbles']]
    names = [m['name'] for m in json.load(open(f'episodes/{ep}/race.json'))['marbles']]
    caps = [{"text": title, "t0": 0, "t1": gate, "y": 200, "size": 84, "fill": "#FFFFFF"}]
    caps += [{"text": n, "t0": 0.4, "t1": gate, "y": 1380 + 95 * i, "size": 76, "fill": c} for i, (n, c) in enumerate(zip(names, cols))]
    caps += [{"text": "GO!", "t0": gate, "t1": gate + 0.8, "y": 1600, "size": 170, "fill": "#3DDC84"},
             {"text": "WHO WINS?", "t0": gate + 0.8, "t1": fin, "y": 200, "size": 110, "fill": "#FFFFFF"},
             {"text": win_text, "t0": fin, "t1": dur, "y": 200, "size": 104, "fill": win_color},
             {"text": "DID YOU CALL IT?", "t0": fin + 0.8, "t1": dur, "y": 340, "size": 80, "fill": "#FFFFFF"}]
    voice = [[0.15, V(ep, 'm1')], [m2, V(ep, 'm2')], [gate - 0.05, V(ep, 'm3')], [fin + 0.1, V(ep, 'm4')]]
    sfx = [[gate, "pop", 1.0], [fin, "ding", 1.0], [fin + 0.1, "sparkle", 0.8]]
    c = comp(ep, dur, caps, voice, {"mood": "playful", "seed": hash(ep) % 9999, "gain": [[0, 0.5], [gate, 0.8], [fin, 0.35, "step"]]}, sfx)
    return c

def odd(ep, title, end_text):
    d = D(ep); cfg = json.load(open(f'episodes/{ep}/odd.json'))
    o2 = max(7.05, 0.1 + d['o1'] + 0.1); rev = o2 + d['o2'] + 0.3; o3 = rev + 0.4; dur = max(14.0, o3 + d['o3'] + 1.0)
    cfg.update(reveal_t=round(rev, 2), dur=round(dur, 2)); json.dump(cfg, open(f'episodes/{ep}/odd.json', 'w'))
    caps = [{"text": title, "t0": 0, "t1": rev, "y": 150, "size": 92, "fill": "#FFFFFF"}]
    caps += [{"text": str(7 - k), "t0": k, "t1": k + 1, "y": 1760, "size": 150, "fill": "#FF2E63"} for k in range(7)]
    caps += [{"text": "TIME'S UP", "t0": 7.0, "t1": rev, "y": 1760, "size": 110, "fill": "#FFD23F"},
             {"text": "THERE IT IS!", "t0": rev, "t1": dur, "y": 200, "size": 118, "fill": "#3DDC84"},
             {"text": end_text, "t0": o3, "t1": dur, "y": 1640, "size": 76, "fill": "#FFFFFF"}]
    voice = [[0.1, V(ep, 'o1')], [o2, V(ep, 'o2')], [o3, V(ep, 'o3')]]
    sfx = [[float(k), "tick", 0.7] for k in range(7)] + [[rev, "swoosh", 0.6, {"dur": 0.8}], [rev + 0.4, "ding", 1.0], [rev + 0.5, "sparkle", 0.7]]
    comp(ep, dur, caps, voice, {"mood": "sneaky", "seed": hash(ep) % 9999, "gain": [[0, 0.7], [rev - 0.05, 0.7], [rev, 0.3, "step"]]}, sfx)

def mem(ep, end_text):
    d = D(ep); cfg = json.load(open(f'episodes/{ep}/memory.json'))
    d0 = max(4.4, 0.1 + d['g1'] + 0.1); d1 = d0 + 1.2; g2 = d0; g3 = d1 + 0.2
    rev = g3 + d['g3'] + 2.0; g4 = rev + 0.1; dur = g4 + d['g4'] + 1.0
    cfg.update(t_dark0=round(d0, 2), t_dark1=round(d1, 2), reveal_t=round(rev, 2), dur=round(dur, 2))
    json.dump(cfg, open(f'episodes/{ep}/memory.json', 'w'))
    n = max(2, int(d0 // 1))
    caps = [{"text": "MEMORIZE THE GIFTS", "t0": 0, "t1": d0, "y": 200, "size": 100, "fill": "#FFFFFF"}]
    caps += [{"text": str(n - k), "t0": d0 - n + k, "t1": d0 - n + k + 1, "y": 1700, "size": 160, "fill": "#FF2E63"} for k in range(n)]
    caps += [{"text": "LIGHTS OUT...", "t0": d0, "t1": d1 + 0.1, "y": 960, "size": 110, "fill": "#FFFFFF"},
             {"text": "ONE GIFT CHANGED.", "t0": g3, "t1": rev, "y": 200, "size": 96, "fill": "#FFFFFF"},
             {"text": "COMMENT 1-6", "t0": g3, "t1": rev, "y": 330, "size": 80, "fill": "#FFD23F"}]
    caps += [{"text": str(i + 1), "t0": g3, "t1": rev, "slot": i + 1, "size": 110, "fill": "#FF2E63"} for i in range(6)]
    caps += [{"text": f"REVEAL IN {3 - k}", "t0": rev - 1.5 + 0.5 * k, "t1": rev - 1.0 + 0.5 * k, "y": 1700, "size": 96, "fill": "#FFD23F"} for k in range(3)]
    caps += [{"text": "IT WAS #{answer}!", "t0": rev, "t1": dur, "y": 220, "size": 120, "fill": "#3DDC84"},
             {"text": end_text, "t0": g4 + 0.6, "t1": dur, "y": 360, "size": 76, "fill": "#FFFFFF"}]
    voice = [[0.1, V(ep, 'g1')], [g2 + 0.05, V(ep, 'g2')], [g3, V(ep, 'g3')], [g4, V(ep, 'g4')]]
    sfx = [[d0 - n + k, "tick", 0.8] for k in range(n)] + [[d0, "thud", 0.9], [d1, "pop", 0.9], [rev, "ding", 1.0], [rev + 0.1, "sparkle", 0.8]]
    comp(ep, dur, caps, voice, {"mood": "sneaky", "seed": hash(ep) % 9999, "gain": [[0, 0.6], [d0, 0.6], [d0 + 0.1, 0.15, "step"], [d1, 0.15], [d1 + 0.1, 0.6, "step"], [rev - 0.05, 0.6], [rev, 0.3, "step"]]}, sfx)

if __name__ == '__main__':
    step = sys.argv[1]
    if step == 'timing':
        cup('last-twenty-3d', ["MY LAST $20\nUNTIL PAYDAY", "EYES ON IT", "...AND RENT IS DUE."])
        cup('wife-ring-3d', ["MY WIFE'S RING.\nSHE'S WATCHING.", "DON'T LOSE IT", "...SHE DID NOT."])
        odd('donut-hole-2-3d', "ONE DONUT\nHAS NO HOLE", "HOW FAST WERE YOU?\nBE HONEST")
        odd('donut-sprinkle-2-3d', "ONE DONUT HAS\nZERO SPRINKLES", "FOUND IT BEFORE\nTHE TIMER?")
        mem('gift-memory-2-3d', "SOMEBODY RE-GIFTED.")
        mem('gift-memory-3-3d', "WHO SWAPPED IT?")
        for ep in ('bills-race-3d', 'holiday-race-3d'):
            print(ep, race(ep, '', '', ''))
    elif step == 'racecomp':
        m2g = json.loads(sys.argv[2])
        race_comp('bills-race-3d', "WHICH BILL EATS\nMY PAYCHECK FIRST?", "CAR LOAN WINS.", "#2F7BFF", *m2g['bills-race-3d'])
        race_comp('holiday-race-3d', "WHICH EXPENSE DRAINS\nTHE BANK FIRST?", "DECOR WINS?!", "#2EC4B6", *m2g['holiday-race-3d'])
