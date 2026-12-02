"""Timeline + comp.json builder for the 5-8 Dec narrated 3D batch (timings follow the measured narration clips).
Steps:  python3 episodes/build_batch_dec5.py timing
        python3 episodes/build_batch_dec5.py racecomp '{"sleepy-race-3d":[m2, gate]}'
Cup / race / odd / memory builders come from build_batch_dec1.py; the would-you-rather penny builder is here."""
import json, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_batch_dec1 import D, V, comp, cup, race, race_comp, odd, mem  # noqa: E402

R = '/tmp/claude-0/r'


def penny(ep, a_text, b_text, a_short, stages, result_text, penny_wins):
    """stages: [(day, vo_key), ...]; the last stage is the final day. The column holds at each stage while its line plays."""
    d = D(ep); cfg = json.load(open(f'episodes/{ep}/penny.json'))
    a0 = 0.15; b0 = a0 + d['a'] + 0.25; c0 = b0 + d['b'] + 0.3
    tick0 = c0 + d['c'] + 0.1; g = tick0 + 2.0  # 3-2-1 countdown, then growth
    keys = [[0, 1], [round(g, 2), 1]]; voice = [[a0, V(ep, 'a')], [b0, V(ep, 'b')], [c0, V(ep, 'c')]]
    t = g; pops = []
    for i, (day, k) in enumerate(stages):
        last = i == len(stages) - 1
        ramp = 1.0 if i == 0 else (0.9 if last else 1.2)
        if last:
            # quick final jump, then hold while the line plays, so "Day N" on screen matches the voice
            voice.append([round(t + 0.05, 2), V(ep, k)])
            t0 = t; t += ramp; keys.append([round(t, 2), day]); pops.append(t)
            fin = t; t = max(t, t0 + d[k])
        else:
            t += ramp; keys.append([round(t, 2), day]); pops.append(t)
            voice.append([round(t + 0.05, 2), V(ep, k)])
            t += d[k] + 0.3; keys.append([round(t, 2), day])
    end0 = t + 0.35; voice.append([round(end0, 2), V(ep, 'end')])
    dur = round(end0 + d['end'] + 1.3, 2)
    cfg.update(day_keys=keys, dur=dur); json.dump(cfg, open(f'episodes/{ep}/penny.json', 'w'))
    # captions; the day counter needs the per-frame day list, so it is computed here from the same keys
    fps = 25

    def day_at(tt):
        if tt <= keys[0][0]:
            return keys[0][1]
        for (t0, d0), (t1, d1) in zip(keys, keys[1:]):
            if tt <= t1:
                u = max(0.0, min(1.0, (tt - t0) / max(1e-6, t1 - t0))); u = u * u * (3 - 2 * u)
                return d0 + (d1 - d0) * u
        return keys[-1][1]
    caps = [{"text": "WOULD YOU RATHER...", "t0": 0, "t1": c0, "y": 200, "size": 100, "fill": "#FFFFFF"},
            {"text": "A", "t0": 0, "t1": g, "x": 300, "y": 820, "size": 150, "fill": "#3DDC84"},
            {"text": a_text, "t0": 0.4, "t1": g, "x": 300, "y": 1460, "size": 62, "fill": "#3DDC84"},
            {"text": "B", "t0": b0 - 0.1, "t1": g, "x": 840, "y": 820, "size": 150, "fill": "#FFB35C"},
            {"text": b_text, "t0": b0 + 0.1, "t1": g, "x": 800, "y": 1460, "size": 58, "fill": "#FFB35C"},
            {"text": "COMMENT A OR B", "t0": c0, "t1": g, "y": 200, "size": 104, "fill": "#FFD23F"}]
    caps += [{"text": str(3 - k), "t0": round(tick0 + 0.63 * k, 2), "t1": round(tick0 + 0.63 * (k + 1), 2), "y": 400, "size": 150,
              "fill": "#FFFFFF"} for k in range(3)]
    spans = []
    for f in range(int(g * fps), int(dur * fps)):
        dd = int(math.floor(day_at(f / fps) + 1e-6))
        if spans and spans[-1][0] == dd:
            spans[-1][2] = (f + 1) / fps
        else:
            spans.append([dd, f / fps, (f + 1) / fps])
    spans[-1][2] = dur
    final = stages[-1][0]
    for dd, t0, t1 in spans:
        v = 0.01 * 2 ** (dd - 1)
        col = "#FFB35C" if dd < final else ("#3DDC84" if penny_wins else "#FF4D4D")
        caps.append({"text": f"DAY {dd}", "t0": round(t0, 3), "t1": round(t1, 3), "y": 190, "size": 96, "fill": "#FFFFFF"})
        caps.append({"text": f"${v:,.2f}", "t0": round(t0, 3), "t1": round(t1, 3), "y": 330, "size": 110 if dd < final else 124, "fill": col})
    caps += [{"text": a_short, "t0": g, "t1": dur, "x": 300,
              "y": 1500, "size": 54, "fill": "#3DDC84"},
             {"text": result_text, "t0": round(end0 + 0.2, 2), "t1": dur, "y": 1640, "size": 74, "fill": "#3DDC84" if not penny_wins else "#FFD23F"},
             {"text": "DID YOU PICK RIGHT?", "t0": round(end0 + 1.4, 2), "t1": dur, "y": 1760, "size": 66, "fill": "#FFFFFF"}]
    sfx = [[round(tick0 + 0.63 * k, 2), "tick", 0.9] for k in range(3)] + [[round(p, 2), "pop", 0.7] for p in pops[:-1]]
    sfx += [[round(fin, 2), "ding", 1.0], [round(fin + 0.1, 2), "sparkle", 0.9]]
    c = comp(ep, dur, caps, voice, {"mood": "playful", "seed": sum(map(ord, ep)) % 9999,
                                    "gain": [[0, 0.55], [fin - 1.0, 0.55], [fin, 0.8], [dur, 0.8]]}, sfx, bg_bright=-0.08)
    c['captions'] = [x for x in c['captions'] if x['text'] != 'TINY CHAOS'] + [
        {"text": "TINY CHAOS", "t0": 0, "t1": dur, "y": 1870, "size": 38, "fill": "#FFFFFF", "x": 160}]
    json.dump(c, open(f'episodes/{ep}/comp.json', 'w'), indent=1)
    return keys, dur


if __name__ == '__main__':
    step = sys.argv[1]
    if step == 'timing':
        cup('laundry-quarter-3d', ["MY LAST QUARTER\nFOR LAUNDRY", "EYES ON IT", "...OUT OF CLEAN SOCKS."])
        cup('date-night-keys-3d', ["DATE NIGHT.\nWHERE ARE MY KEYS?", "EYES ON IT", "...PIZZA AT HOME AGAIN."])
        print(penny('penny-5m-3d', "$5,000,000\nRIGHT NOW", "1 PENNY\nDOUBLED DAILY\nFOR 30 DAYS", "A = $5,000,000",
                    [(20, 'd20'), (29, 'd29'), (30, 'd30')], "PENNY WINS BY $368,709", True))
        print(penny('thousand-a-day-3d', "$1,000 A DAY\nFOR 1 YEAR", "1 PENNY\nDOUBLED DAILY\nFOR 25 DAYS", "A = $365,000",
                    [(20, 'd20'), (24, 'd24'), (25, 'd25')], "A WINS BY $197,228", False))
        mem('secret-santa-memory-3d', "WHO TOOK THE GOOD ONE?")
        mem('porch-package-memory-3d', "CHECK THE DOORBELL CAM.")
        f = 'episodes/porch-package-memory-3d/comp.json'; c = json.load(open(f))
        for x in c['captions']:
            x['text'] = x['text'].replace('MEMORIZE THE GIFTS', 'MEMORIZE\nTHE PACKAGES').replace('ONE GIFT CHANGED.', 'ONE GOT SWAPPED.')
        json.dump(c, open(f, 'w'), indent=1)
        odd('office-donut-3d', "ONE DONUT\nHAS NO HOLE", "FASTER THAN\nYOUR BOSS?")
        print('sleepy-race-3d', race('sleepy-race-3d', '', '', ''))
    elif step == 'racecomp':
        m2g = json.loads(sys.argv[2])
        race_comp('sleepy-race-3d', "WHO FALLS ASLEEP\nON THE COUCH FIRST?", "GRANDPA. OUT COLD.", "#FF9500", *m2g['sleepy-race-3d'])
