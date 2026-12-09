"""Expressive 2D cartoon faces (drawn with cairo) for blocky 3D characters.
face_png(path, expr, size=1024): expr in neutral, smug, panic, sleepy, angry, happy, shock."""
import math

import cairo


def _eye(ctx, x, y, r, look=(0, 0), lid=0.0, white=True, lid_col=(0.95, 0.55, 0.15)):
    if white:
        ctx.save(); ctx.translate(x, y); ctx.scale(1, 1.18); ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.restore()
        ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); ctx.set_source_rgb(0.08, 0.06, 0.1); ctx.set_line_width(r * 0.16); ctx.stroke()
    px, py = x + look[0] * r * 0.35, y + look[1] * r * 0.35
    ctx.arc(px, py, r * 0.52, 0, 2 * math.pi); ctx.set_source_rgb(0.08, 0.06, 0.1); ctx.fill()
    ctx.arc(px - r * 0.18, py - r * 0.22, r * 0.17, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    if lid > 0:  # heavy eyelid from the top
        ctx.save(); ctx.translate(x, y); ctx.scale(1, 1.18)
        ctx.arc(0, 0, r * 1.08, math.pi, 2 * math.pi); ctx.restore()
        ctx.rectangle(x - r * 1.1, y - r * 1.3, r * 2.2, r * 1.3 * lid * 1.6); ctx.clip()
        ctx.save(); ctx.translate(x, y); ctx.scale(1, 1.18); ctx.arc(0, 0, r * 1.05, 0, 2 * math.pi); ctx.restore()
        ctx.set_source_rgb(*lid_col); ctx.fill(); ctx.reset_clip()
        ctx.move_to(x - r * 1.05, y - r * 1.25 + r * 2.4 * lid * 0.8); ctx.line_to(x + r * 1.05, y - r * 1.25 + r * 2.4 * lid * 0.8)
        ctx.set_source_rgb(0.08, 0.06, 0.1); ctx.set_line_width(r * 0.18); ctx.stroke()


def _brow(ctx, x0, y0, x1, y1, w):
    ctx.move_to(x0, y0); ctx.line_to(x1, y1); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_source_rgb(0.08, 0.06, 0.1); ctx.set_line_width(w); ctx.stroke()


def face_png(path, expr='neutral', size=1024, lid_col=None):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, size, size); ctx = cairo.Context(s)
    k = size / 1024; ctx.scale(k, k)
    L, R, EY, ER = 330, 694, 470, 120
    look = {'smug': (0.3, 0.1), 'panic': (0, -0.2), 'sleepy': (0, 0.3), 'shock': (0, 0), 'angry': (0, 0.1)}.get(expr, (0, 0))
    lid = {'smug': 0.38, 'sleepy': 0.62, 'angry': 0.25}.get(expr, 0.0)
    er = {'shock': 150, 'panic': 140}.get(expr, ER)
    lc = lid_col or (0.95, 0.55, 0.15)
    _eye(ctx, L, EY, er, look, lid, lid_col=lc); _eye(ctx, R, EY, er, look, lid, lid_col=lc)
    bw = 46
    if expr == 'smug':
        _brow(ctx, 210, 300, 420, 340, bw); _brow(ctx, 600, 300, 820, 250, bw)
    elif expr in ('panic', 'shock'):
        _brow(ctx, 200, 260, 430, 220, bw); _brow(ctx, 594, 220, 824, 260, bw)
    elif expr == 'angry':
        _brow(ctx, 200, 270, 440, 350, bw); _brow(ctx, 584, 350, 824, 270, bw)
    elif expr == 'sleepy':
        _brow(ctx, 220, 330, 430, 335, bw * 0.8); _brow(ctx, 594, 335, 804, 330, bw * 0.8)
    else:
        _brow(ctx, 220, 300, 430, 290, bw); _brow(ctx, 594, 290, 804, 300, bw)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    dark = (0.08, 0.06, 0.1)
    if expr == 'smug':  # lopsided grin with teeth
        ctx.move_to(380, 700); ctx.curve_to(470, 790, 640, 780, 720, 650); ctx.curve_to(640, 720, 480, 730, 380, 700)
        ctx.set_source_rgb(*dark); ctx.fill_preserve(); ctx.set_line_width(14); ctx.stroke()
        ctx.move_to(420, 712); ctx.curve_to(500, 750, 620, 745, 690, 680); ctx.line_to(680, 700); ctx.curve_to(600, 735, 500, 738, 430, 722)
        ctx.close_path(); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    elif expr in ('panic', 'shock'):  # open wobbly mouth
        ctx.save(); ctx.translate(512, 735); ctx.scale(1.0, 1.25 if expr == 'shock' else 0.9)
        ctx.arc(0, 0, 85, 0, 2 * math.pi); ctx.restore(); ctx.set_source_rgb(*dark); ctx.fill()
        ctx.save(); ctx.translate(512, 770); ctx.scale(1, 0.45); ctx.arc(0, 0, 50, 0, 2 * math.pi); ctx.restore()
        ctx.set_source_rgb(0.9, 0.35, 0.45); ctx.fill()
        if expr == 'panic':  # sweat drop
            ctx.move_to(860, 250); ctx.curve_to(830, 320, 840, 360, 870, 360); ctx.curve_to(900, 360, 905, 320, 860, 250)
            ctx.set_source_rgb(0.55, 0.85, 1); ctx.fill_preserve(); ctx.set_source_rgb(*dark); ctx.set_line_width(8); ctx.stroke()
    elif expr == 'sleepy':
        ctx.move_to(450, 730); ctx.line_to(580, 725); ctx.set_source_rgb(*dark); ctx.set_line_width(22); ctx.stroke()
    elif expr == 'angry':
        ctx.move_to(420, 760); ctx.curve_to(480, 700, 560, 700, 610, 760); ctx.set_source_rgb(*dark); ctx.set_line_width(26); ctx.stroke()
    else:
        ctx.move_to(420, 700); ctx.curve_to(470, 770, 560, 770, 610, 700); ctx.set_source_rgb(*dark); ctx.set_line_width(26); ctx.stroke()
    # blush
    for x in (250, 774):
        ctx.save(); ctx.translate(x, 660); ctx.scale(1, 0.55); ctx.arc(0, 0, 62, 0, 2 * math.pi); ctx.restore()
        ctx.set_source_rgba(1, 0.45, 0.55, 0.45); ctx.fill()
    s.write_to_png(path)
