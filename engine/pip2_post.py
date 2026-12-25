"""Finish a pip2 render: plate + cropped frames -> 1080x1920, meter, speech bubbles, camera shake/punch, sound.
Usage: python3 pip2_post.py <render dir> <episode dir>   (episode dir holds spec.py with SPEC and AUDIO)"""
import json, math, os, subprocess, sys
import cairocffi as cairo, cv2, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sound
W, H, FPS = 1080, 1920, 25


def ease(x): x = max(0, min(1, x)); return x * x * (3 - 2 * x)
def back(x): x = max(0, min(1, x)); return 1 + 2.4 * (x - 1) ** 3 + 1.4 * (x - 1) ** 2


def keyval(keys, t):
    """keys: (t_start, seconds, value)."""
    v = keys[0][2]
    for a, d, to in keys:
        if t >= a:
            v = v + (to - v) * (ease((t - a) / d) if d > 0 else 1)
    return v


def rrect(c, x, y, w, h, r):
    c.new_path(); c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2); c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); c.close_path()


def text(c, s, x, y, size, fill=(1, 1, 1), stroke=None, sw=0):
    c.select_font_face('Poppins', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
    xb, yb, tw, th, _, _ = c.text_extents(s); fa, fd = c.font_extents()[:2]
    c.move_to(x - tw / 2 - xb, y + size * 0.35); c.text_path(s)
    if stroke:
        c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(*stroke); c.set_line_width(sw * 2); c.stroke_preserve()
    c.set_source_rgb(*fill); c.fill()


def meter(c, S, t):
    v = keyval(S['meter'], t); bad = v if S.get('high_is_bad', True) else 1 - v
    col = (.20, .78, .35) if bad < .45 else (1, .80, 0) if bad < .78 else (1, .23, .19)
    jx = 5 * math.sin(t * 70) if bad > .9 else 0; jy = 4 * math.cos(t * 83) if bad > .9 else 0
    c.save(); c.translate(jx, jy); text(c, S['label'], 540, 238, S.get('label_size', 92), stroke=(0, 0, 0), sw=9)
    rrect(c, 130, 310, 820, 110, 55); c.set_source_rgb(.06, .07, .14); c.fill_preserve(); c.set_source_rgb(1, 1, 1); c.set_line_width(7); c.stroke()
    if S.get('nub'):
        rrect(c, 957, 340, 24, 50, 10); c.set_source_rgb(1, 1, 1); c.fill()
    w = max(88, 798 * v); rrect(c, 141, 321, w, 88, 44); c.set_source_rgb(*col); c.fill()
    rrect(c, 165, 332, max(30, w - 48), 18, 9); c.set_source_rgba(1, 1, 1, .35); c.fill()
    text(c, S['fmt'].format(v * S.get('max', 100)) if S.get('fmt') else f'{int(round(v * 100))}%', 540, 365, 62, stroke=(0, 0, 0), sw=6); c.restore()


def bubble(c, b, t):
    a, z = b['t']
    if not a <= t < z:
        return
    s = back((t - a) / .22) * (1 if t < z - .1 else max(.01, (z - t) / .1)); L = b['text']; size = b.get('size', 74)
    c.save(); c.select_font_face('Poppins', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
    w = max(c.text_extents(l)[4] for l in L) + 84; h = len(L) * size * 1.14 + 56; x, y = b['at']; tx, ty = b['tail']
    c.translate(tx, ty); c.scale(max(.01, s), max(.01, s)); c.rotate(b.get('rot', 0) + .012 * math.sin(t * 9)); c.translate(-tx, -ty)
    bx = max(x - 60, min(x + 60, x + (tx - x) * .35)); side = 1 if ty > y else -1; ey = y + side * (h / 2 - 12)

    def shape():
        rrect(c, x - w / 2, y - h / 2, w, h, min(58, h / 2))

    def tail():
        c.move_to(bx - 36, ey); c.line_to(tx, ty); c.line_to(bx + 36, ey); c.close_path()
    c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(.05, .05, .09); c.set_line_width(18); shape(); c.stroke(); tail(); c.stroke()
    c.set_source_rgb(*b.get('fill', (1, 1, 1))); shape(); c.fill(); tail(); c.fill()
    for i, l in enumerate(L):
        text(c, l, x, y + (i - (len(L) - 1) / 2) * size * 1.14, size, fill=b.get('ink', (.05, .05, .09)))
    c.restore()


def banner(c, b, t):
    """Black pill caption: dict(t=(a, z), text=[lines], y=centre, size=)"""
    a, z = b['t']
    if not a <= t < z:
        return
    s = back((t - a) / .2) * (1 if t < z - .1 else max(.01, (z - t) / .1)); L = b['text']; size = b.get('size', 60); y = b.get('y', 545); lh = size * 1.18
    c.save(); c.translate(540, y); c.scale(max(.01, s), max(.01, s)); c.translate(-540, -y)
    c.select_font_face('Poppins', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
    w = max(c.text_extents(l)[4] for l in L) + 76; h = lh * len(L) + 40
    rrect(c, 540 - w / 2, y - h / 2, w, h, 34); c.set_source_rgb(*b.get('fill', (.05, .05, .09))); c.fill()
    for i, l in enumerate(L):
        text(c, l, 540, y + (i - (len(L) - 1) / 2) * lh, size, fill=b.get('ink', (1, 1, 1)))
    c.restore()


def touch(c, b, t):
    """Pulsing finger target: dict(t=(a, z), at=(x, y), r=, label=[lines]); a ring fills until z."""
    a, z = b['t']
    if not a <= t < z + .35:
        return
    x, y = b['at']; r = b.get('r', 110); f = min(1, (t - a) / (z - a)); al = 1 if t < z else 1 - (t - z) / .35; p = r * (1 + .05 * math.sin(t * 9)) * (1 + (0 if t < z else (t - z) * 1.6))
    for k in range(2):
        q = (t * .9 + k * .5) % 1; c.new_path(); c.arc(x, y, p * (1 + .45 * q), 0, 7); c.set_source_rgba(1, .84, .2, .55 * (1 - q) * al); c.set_line_width(10); c.stroke()
    c.new_path(); c.arc(x, y, p, 0, 7); c.set_source_rgba(1, .30, .43, .92 * al); c.fill_preserve(); c.set_source_rgba(1, 1, 1, al); c.set_line_width(12); c.stroke()
    c.new_path(); c.arc(x, y, p, -math.pi / 2, -math.pi / 2 + 2 * math.pi * f); c.set_source_rgba(1, .84, .2, al); c.set_line_width(20); c.stroke()
    if t < z:
        for i, l in enumerate(b['label']):
            text(c, l, x, y + (i - (len(b['label']) - 1) / 2) * 52, 46)


def main(rd, ep, only=None):
    ns = {}; exec(open(ep + '/spec.py').read(), ns); S, AU = ns['SPEC'], ns['AUDIO']; J = json.load(open(rd + '/shots.json')); dur = J['dur']; n = round(dur * FPS)
    shots = J['shots']; plates = [cv2.imread(f'{rd}/plate_{i}.png', cv2.IMREAD_COLOR) for i in range(len(shots))]; cache = {}; EX = {d: json.load(open(f'{rd}/{d}.json')) for d in ('f2', 'f3', 'f4') if os.path.exists(f'{rd}/{d}.json')}
    out = f"{rd}/{S['file']}.mp4"; ff = None
    if only is None:
        sound.mix(AU, dur, rd + '/audio_mix.wav', S.get('seed', 3))
        ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', rd + '/audio_mix.wav', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11',
                               '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', '-shortest', out], stdin=subprocess.PIPE)
    for f in (only if only is not None else range(n)):
        t = f / FPS; i = max(k for k, s in enumerate(shots) if t >= s['t0'] - 1e-6); im = plates[i].copy(); h, w = im.shape[:2]; cr = cv2.imread(f'{rd}/f/{f:04d}.png', cv2.IMREAD_COLOR)
        layers = [(cr, shots[i]['box'], (i, 0))]
        for d, ex in EX.items():
            if str(i) in ex and os.path.exists(f'{rd}/{d}/{f:04d}.png'):
                layers.append((cv2.imread(f'{rd}/{d}/{f:04d}.png', cv2.IMREAD_COLOR), ex[str(i)], (i, d)))
        for cr, (l, r, b, u), key in layers:
            ch, cw = cr.shape[:2]; x0 = min(round(l * w), w - cw); y0 = max(0, min(h - round(u * h), h - ch))
            if key not in cache:                                 # feathered edge, except where the crop touches the frame
                m = np.ones((ch, cw), np.float32); k = 14; ramp = np.linspace(0, 1, k + 2)[1:-1].astype(np.float32)
                if x0 > 0: m[:, :k] *= ramp
                if x0 + cw < w: m[:, -k:] *= ramp[::-1]
                if y0 > 0: m[:k] *= ramp[:, None]
                if y0 + ch < h: m[-k:] *= ramp[::-1][:, None]
                cache[key] = m
            m = cache[key]; roi = im[y0:y0 + ch, x0:x0 + cw]; im[y0:y0 + ch, x0:x0 + cw] = cv2.blendLinear(cr, roi, m, 1 - m)
        z, cx, cy, dx, dy = 1.0, .5, .55, 0, 0
        for a, e, z0, z1, px, py in S.get('zoom', []):
            if a <= t < e:
                z = z0 + (z1 - z0) * ease((t - a) / (e - a)); cx, cy = px, py
        for a, e, amp in S.get('shake', []):
            if a <= t < e:
                q = amp * (1 - (t - a) / (e - a)) ** .7; dx += q * math.sin(t * 91); dy += q * math.cos(t * 77); z = max(z, 1 + amp / 400)
        k = W / w * z; tx = W * cx - cx * w * k + dx; ty = H * cy - cy * h * k + dy
        tx = min(0, max(W - w * k, tx)); ty = min(0, max(H - h * k, ty))
        im = cv2.warpAffine(im, np.float32([[k, 0, tx], [0, k, ty]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
        g = cv2.GaussianBlur(im, (0, 0), 1.6); im = cv2.addWeighted(im, 1.35, g, -.35, 0)
        buf = cv2.cvtColor(im, cv2.COLOR_BGR2BGRA); sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H, data=memoryview(buf).cast('B') if buf.flags['C_CONTIGUOUS'] else None, stride=W * 4); c = cairo.Context(sf)
        for bb in S.get('bubbles', []):
            bubble(c, bb, t)
        for bb in S.get('banners', []):
            banner(c, bb, t)
        for bb in S.get('touch', []):
            touch(c, bb, t)
        if S.get('meter'):
            meter(c, S, t)
        sf.flush(); im = cv2.cvtColor(buf, cv2.COLOR_BGRA2BGR)
        if ff:
            ff.stdin.write(im.tobytes())
        else:
            cv2.imwrite(f'{rd}/still_{f:04d}.png', im)
    if ff:
        ff.stdin.close(); ff.wait(); print(out)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2], [int(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else None)
