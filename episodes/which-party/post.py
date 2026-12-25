"""Compose the four 2 s loops: grid -> each one zooms up with its label -> back to the grid ("COMMENT 1-4"). python3 post.py <render dir> [stills f,f]"""
import math, os, subprocess, sys
sys.path.insert(0, '/home/claude/ai-vooma/engine')
import cv2, cairocffi as cairo, numpy as np
import pip2_post as PP, sound
D = sys.argv[1]; only = [int(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 else None; W, H, FPS, DUR = 1080, 1920, 25, 11.0
Q = [[cv2.resize(cv2.imread(f'{D}/q{q}/{f:02d}.png'), (1000, 1200), interpolation=cv2.INTER_CUBIC) for f in range(50)] for q in (1, 2, 3, 4)]
CELL = [(35, 455, 495, 594), (550, 455, 495, 594), (35, 1070, 495, 594), (550, 1070, 495, 594)]; BIG = (90, 520, 900, 1080)
LAB = [('THE SNACK GUARD', (.90, .20, .26)), ('ONLY TALKS TO THE CAT', (.10, .55, .50)), ('LIVES IN THE BATHROOM', (.13, .50, .78)), ('LEFT AT 8:15', (.32, .25, .70))]
T0 = [1.7, 3.55, 5.4, 7.25]; L = 1.85
AUDIO = dict(music=[dict(mood='playful', seed=23, volume=1.9, gain=[(0, .9), (7.2, .9), (7.25, .12), (9.0, .12), (9.1, 1), (11, 1)])],
             sfx=[[.05, 'pop', .5]] + [x for t in T0 for x in ([t, 'swoosh', .45, {'dur': .3}], [t + .28, 'pop', .6], [t + L - .1, 'swoosh', .25, {'dur': .2}])] +
             [[2.1, 'crunch', .5], [2.5, 'gobble', .3], [2.9, 'crunch', .5], [3.95, 'meow', .4], [4.2, 'purr', .6, {'dur': 1.1, 'loop': True}], [5.8, 'mumble', .3, dict(f0=240, n=1, rate=1.5, seed=9)], [6.3, 'tick', .7], [6.45, 'tick', .7], [6.6, 'tick', .7], [7.7, 'mumble', .25, dict(f0=170, n=1, rate=1.0, seed=5)], [9.1, 'ding', .6]])


def rnd_mask(w, h, r):
    m = np.zeros((h, w), np.uint8); cv2.rectangle(m, (r, 0), (w - r, h), 255, -1); cv2.rectangle(m, (0, r), (w, h - r), 255, -1)
    for x in (r, w - r - 1):
        for y in (r, h - r - 1): cv2.circle(m, (x, y), r, 255, -1, cv2.LINE_AA)
    return cv2.GaussianBlur(m, (3, 3), 0).astype(np.float32) / 255


def paste(im, src, box, r=34, border=9):
    x, y, w, h = [int(round(v)) for v in box]
    for (a, b, c, d), s, rr in (((x - border, y - border, w + 2 * border, h + 2 * border), None, r + border), ((x, y, w, h), src, r)):
        m = rnd_mask(c, d, rr); fg = np.full((d, c, 3), 255, np.uint8) if s is None else cv2.resize(s, (c, d), interpolation=cv2.INTER_AREA)
        im[b:b + d, a:a + c] = cv2.blendLinear(fg, im[b:b + d, a:a + c].copy(), m, 1 - m)


bg = np.zeros((H, W, 3), np.uint8); yy = np.linspace(0, 1, H)[:, None]
for k, (a, b) in enumerate(((150, 90), (70, 30), (95, 45))): bg[..., k] = (a + (b - a) * yy).astype(np.uint8)


def frame(f):
    t = f / FPS; im = bg.copy(); act = next((i for i, a in enumerate(T0) if a <= t < a + L), None)
    for i in range(4):
        if i != act: paste(im, Q[i][f % 50], CELL[i])
    u = 0
    if act is not None:
        a = T0[act]; u = PP.back((t - a) / .30) if t < a + L - .22 else 1 - PP.ease((t - (a + L - .22)) / .22); u = max(0, u)
        im = cv2.convertScaleAbs(im, alpha=1 - .55 * min(1, u)); paste(im, Q[act][f % 50], [p + (q - p) * u for p, q in zip(CELL[act], BIG)], 44, 12)
    buf = cv2.cvtColor(im, cv2.COLOR_BGR2BGRA); sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H, data=memoryview(buf).cast('B'), stride=W * 4); c = cairo.Context(sf)
    if t < 9.1 or t > 10.85:
        PP.text(c, 'WHICH ONE ARE YOU', 540, 232, 84, stroke=(0, 0, 0), sw=9); PP.text(c, 'AT A PARTY?', 540, 338, 100, fill=(1, .84, .2), stroke=(0, 0, 0), sw=9)
    else:
        k = 1 + .03 * math.sin(t * 9); PP.text(c, 'BE HONEST...', 540, 232, 84, stroke=(0, 0, 0), sw=9); PP.text(c, '1, 2, 3 OR 4?', 540, 342, 118 * k, fill=(1, .84, .2), stroke=(0, 0, 0), sw=10)
    for i, (x, y, w, h) in enumerate(CELL):
        if i == act: x, y = x + (BIG[0] - x) * u, y + (BIG[1] - y) * u
        elif act is not None: continue
        r = 46 * (1.35 if i == act else 1); c.new_path(); c.arc(x + 58, y + 58, r, 0, 7); c.set_source_rgb(*LAB[i][1]); c.fill_preserve(); c.set_source_rgb(1, 1, 1); c.set_line_width(8); c.stroke(); PP.text(c, str(i + 1), x + 58, y + 58, 60 * (1.35 if i == act else 1))
    if act is not None: PP.banner(c, dict(t=(T0[act] + .2, T0[act] + L - .15), text=[LAB[act][0]], y=1530, size=66, fill=LAB[act][1]), t)
    sf.flush(); return cv2.cvtColor(buf, cv2.COLOR_BGRA2BGR)


if only:
    for f in only: cv2.imwrite(f'{D}/still_{f:04d}.png', frame(f))
else:
    out = f'{D}/which-one-are-you-at-a-party.mp4'; sound.mix(AUDIO, DUR, D + '/a_mix.wav', 7)
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '25', '-i', '-', '-i', D + '/a_mix.wav', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', '-shortest', out], stdin=subprocess.PIPE)
    for f in range(int(DUR * FPS)): ff.stdin.write(cv2.cvtColor(frame(f), cv2.COLOR_BGR2RGB).tobytes())
    ff.stdin.close(); ff.wait(); print(out)
