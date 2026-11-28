"""Build comp.json for penny-vs-million-3d from the render layout (day per frame) and narration durations."""
import json, math, os, sys
ep = 'episodes/penny-vs-million-3d'
lay = json.load(open(sys.argv[1])); fps = lay['fps']; days = lay['days']
DUR = 28.4
caps = [
 {"text": "WOULD YOU RATHER...", "t0": 0, "t1": 8.6, "y": 200, "size": 100, "fill": "#FFFFFF"},
 {"text": "A", "t0": 0, "t1": 11.0, "x": 300, "y": 820, "size": 150, "fill": "#3DDC84"},
 {"text": "$1,000,000\nRIGHT NOW", "t0": 0.4, "t1": 11.0, "x": 300, "y": 1460, "size": 62, "fill": "#3DDC84"},
 {"text": "B", "t0": 3.7, "t1": 11.0, "x": 840, "y": 820, "size": 150, "fill": "#FFB35C"},
 {"text": "1 PENNY\nDOUBLED DAILY\nFOR 30 DAYS", "t0": 3.9, "t1": 11.0, "x": 800, "y": 1460, "size": 58, "fill": "#FFB35C"},
 {"text": "COMMENT A OR B", "t0": 8.6, "t1": 11.0, "y": 200, "size": 104, "fill": "#FFD23F"},
]
caps += [{"text": str(3 - k), "t0": 9.0 + 0.66 * k, "t1": 9.66 + 0.66 * k, "y": 400, "size": 150, "fill": "#FFFFFF"} for k in range(3)]
# day counter: one caption per integer day while it is showing (from 11.0 s)
start = int(11.0 * fps); spans = []
for f in range(start, len(days)):
    d = int(math.floor(days[f] + 1e-6))
    if spans and spans[-1][0] == d:
        spans[-1][2] = (f + 1) / fps
    else:
        spans.append([d, f / fps, (f + 1) / fps])
spans[-1][2] = DUR
for d, t0, t1 in spans:
    v = 0.01 * 2 ** (d - 1)
    caps.append({"text": f"DAY {d}", "t0": round(t0, 3), "t1": round(t1, 3), "y": 190, "size": 96, "fill": "#FFFFFF"})
    caps.append({"text": f"${v:,.2f}", "t0": round(t0, 3), "t1": round(t1, 3), "y": 330, "size": 110 if d < 30 else 128,
                 "fill": "#FFB35C" if d < 30 else "#3DDC84"})
caps += [{"text": "DID YOU PICK RIGHT?", "t0": 24.4, "t1": DUR, "y": 1560, "size": 80, "fill": "#FFFFFF"},
         {"text": "TINY CHAOS", "t0": 0, "t1": DUR, "y": 1860, "size": 40, "fill": "#FFFFFF", "x": 170}]
vo = lambda k: f"{ep}/vo/{k}.wav"
c = {"id": "penny-vs-million-3d", "dur": DUR, "fps": fps, "frames": "/tmp/claude-0/penny3d/frames2", "layout": sys.argv[1],
     "bg": f"{ep}/bg.mp4", "bg_crop_x": 0, "bg_crop_w": 720, "bg_crop_h": 1280, "bg_blur": 8, "bg_bright": -0.08, "captions": caps,
     "audio": {"seed": 31, "bed_gain": 0.35, "music": {"mood": "playful", "seed": 9931, "gain": [[0, 0.55], [21.6, 0.55], [22.6, 0.8], [DUR, 0.8]]},
               "sfx": [[9.0, "tick", 0.9], [9.66, "tick", 0.9], [10.32, "tick", 0.9], [11.6, "pop", 0.7], [16.6, "pop", 0.7],
                       [20.6, "pop", 0.8], [22.4, "ding", 1.0], [22.5, "sparkle", 0.9]],
               "voice": [[0.15, vo('a')], [3.8, vo('b')], [8.65, vo('c')], [11.2, vo('d10')], [16.2, vo('d20')], [20.2, vo('d25')],
                         [21.75, vo('d30')], [22.9, vo('end')]]},
     "out": f"{ep}/penny-vs-million-3d-v1.mp4"}
json.dump(c, open(f'{ep}/comp.json', 'w'), indent=1)
print(len(caps), 'captions; spans', [(d, round(a, 2)) for d, a, _ in spans][:12])
