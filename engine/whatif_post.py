"""Timeline, HUD, audio and final mux for the "What if... doubled?" series.

Usage:
  python3 engine/whatif_post.py plan <ep_id>     -> episodes/<id>/whatif.json (for engine/whatif3d.py) + timeline.json
  python3 engine/whatif_post.py hud  <ep_id>     -> HUD PNG frames in /tmp/claude-0/whatif/<id>/hud
  python3 engine/whatif_post.py final <ep_id>    -> audio mix + episodes/<id>/<id>-v1.mp4
Episode text and numbers live in episodes/whatif_defs.py; narration clips in episodes/<id>/vo (durations.json).
"""
import json
import math
import os
import subprocess
import sys

import cairo

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'engine')); sys.path.insert(0, os.path.join(ROOT, 'episodes'))
import sound  # noqa: E402
from whatif_defs import EPS  # noqa: E402

W, H, FPS = 1080, 1920, 25
FONT = 'Luckiest Guy'
TMP = '/tmp/claude-0/whatif'


def fmt_len(m):
    if m < 1000:
        return f'{m:.2f} m' if m < 10 else (f'{m:.1f} m' if m < 100 else f'{m:,.0f} m')
    km = m / 1000
    return f'{km:.2f} km' if km < 10 else (f'{km:.1f} km' if km < 100 else f'{km:,.0f} km')


BIG = [(1e21, 'SEXTILLION'), (1e18, 'QUINTILLION'), (1e15, 'QUADRILLION'), (1e12, 'TRILLION'), (1e9, 'BILLION'),
       (1e6, 'MILLION')]


def fmt_mass(kg):
    if kg < 1000:
        return f'{kg:,.1f} KG' if kg < 100 else f'{kg:,.0f} KG'
    t = kg / 1000
    for v, name in BIG:
        if t >= v:
            return f'{t / v:,.1f} {name} TONS'
    return f'{t:,.0f} TONS'


def plan(ep_id):
    E = EPS[ep_id]; d = json.load(open(f'{ROOT}/episodes/{ep_id}/vo/durations.json'))
    t = 0.25 + d['hook'] * 0.92
    keys = [[0, E['h0']]]; pops = []; steps = []
    vstep = {v: k for k, v in E['voice_at'].items()}
    voice = [[0.25, 'hook']]
    for k in range(1, E['steps'] + 1):
        h_prev = E['h0'] * 2 ** (k - 1); h = E['h0'] * 2 ** k
        keys += [[round(t, 3), h_prev], [round(t + 0.28, 3), h]]
        pops.append(round(t, 3)); steps.append([round(t, 3), k])
        dt = max(0.74, 1.35 * 0.962 ** (k - 1))
        if k in vstep:
            voice.append([round(t + 0.3, 3), vstep[k]]); dt = max(dt, d[vstep[k]] * 0.55)
        if k == E['steps']:
            dt = 1.6
        t += dt
    t_gag = t; t_end = t_gag + 0.5
    voice.append([round(t_end, 3), 'end'])
    dur = round(t_end + d['end'] + 1.4, 2)
    keys.append([dur, E['h0'] * 2 ** E['steps']])
    tl = dict(id=ep_id, dur=dur, steps=steps, voice=voice, t_gag=round(t_gag, 3), t_end=round(t_end, 3), t_title_end=round(steps[0][0] + 0.35, 3))
    json.dump(tl, open(f'{ROOT}/episodes/{ep_id}/timeline.json', 'w'), indent=1)
    cfg = dict(fps=FPS, dur=dur, hero=E['hero'], keys=keys, pops=pops, out_dir=f'{TMP}/{ep_id}', res_pct=75, samples=8, seed=E['seed'])
    json.dump(cfg, open(f'{ROOT}/episodes/{ep_id}/whatif.json', 'w'), indent=1)
    print(ep_id, 'dur', dur, 'steps end', steps[-1])


# ---------------- HUD drawing ----------------
def hexrgb(h):
    h = h.lstrip('#'); return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


def text(ctx, s, x, y, size, fill='#FFFFFF', align='center', stroke=0.2, alpha=1.0, maxw=None):
    ctx.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(size)
    if maxw:
        while ctx.text_extents(s).width > maxw and size > 20:
            size -= 2; ctx.set_font_size(size)
    for i, ln in enumerate(s.split('\n')):
        e = ctx.text_extents(ln)
        xx = x - e.width / 2 - e.x_bearing if align == 'center' else (x - e.x_bearing if align == 'left' else x - e.width - e.x_bearing)
        yy = y + i * size * 1.08
        ctx.move_to(xx, yy); ctx.text_path(ln); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        ctx.set_source_rgba(0.05, 0.04, 0.1, 0.95 * alpha); ctx.set_line_width(size * stroke); ctx.stroke_preserve()
        ctx.set_source_rgba(*hexrgb(fill), alpha); ctx.fill()
    return size


def card(ctx, x, y, w, h, r=26, a=0.55):
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0); ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi); ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); ctx.close_path()
    ctx.set_source_rgba(0.04, 0.05, 0.12, a); ctx.fill()


def pop_scale(t, t0, d=0.25):
    u = (t - t0) / d
    return 1.0 if u >= 1 or u < 0 else 1 + 0.18 * math.sin(u * math.pi) * (1 - u)


def hud(ep_id):
    E = EPS[ep_id]; tl = json.load(open(f'{ROOT}/episodes/{ep_id}/timeline.json'))
    out = f'{TMP}/{ep_id}/hud'; os.makedirs(out, exist_ok=True)
    dur = tl['dur']; n = int(round(dur * FPS)); steps = tl['steps']
    cap_times = {k: t for t, k in steps}
    for f in range(n):
        t = f / FPS
        k = 0
        for ts, kk in steps:
            if t >= ts:
                k = kk
        t_k = cap_times.get(k, 0.0)
        # value rolls in log space during the 0.28 s growth
        u = min(1.0, max(0.0, (t - t_k) / 0.28)) if k else 1.0
        kk_cont = (k - 1 + u) if k else 0
        h = E['h0'] * 2 ** kk_cont
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s)
        # badge
        card(ctx, 330, 42, 420, 66, r=33, a=0.6)
        text(ctx, f"TINY CHAOS  -  EP. {E['ep']}", 540, 90, 38, '#FFD23F', stroke=0.12)
        # left telemetry card
        card(ctx, 30, 130, 600, 270)
        text(ctx, E['label'], 62, 186, 40, '#9FD8FF', 'left', 0.1)
        sc = pop_scale(t, t_k) if k else 1.0
        if E.get('money0'):
            val = f"${E['money0'] * 2 ** kk_cont:,.0f}"
            sub = f"{E['step_word']} {k}   STACK {fmt_len(h).upper()}"
            kg = E['kg0'] * 2 ** kk_cont
        else:
            val = fmt_len(h)
            sub = f"{E['step_word']} {k}   x{2 ** k:,}"
            kg = E['kg0'] * (2 ** kk_cont) ** E['kg_pow']
        text(ctx, val, 62, 282, int(92 * sc), '#FFFFFF', 'left', 0.16, maxw=550)
        text(ctx, sub, 62, 336, 36, '#FFD23F', 'left', 0.12, maxw=550)
        text(ctx, f"WEIGHT: {fmt_mass(kg)}", 62, 382, 32, '#C8F7C5', 'left', 0.12, maxw=550)
        # running gag card
        q, st0, st1 = E['gag']
        card(ctx, 650, 130, 400, 230)
        text(ctx, q, 850, 186, 40, '#FFFFFF', stroke=0.12)
        final = t >= tl['t_gag']
        gs = pop_scale(t, tl['t_gag'], 0.35) if final else 1.0
        text(ctx, st1 if final else st0, 850, 322, int((60 if final else 84) * gs), '#3DDC84' if final else '#FF4D4D',
             stroke=0.16, maxw=370)
        # hook title
        if t < tl['t_title_end']:
            a = 1.0 if t < tl['t_title_end'] - 0.25 else (tl['t_title_end'] - t) / 0.25
            text(ctx, E['title'], 540, 500, 92, '#FFFFFF', stroke=0.2, alpha=a)
            if E.get('sub0'):
                text(ctx, E['sub0'], 540, 900, 50, '#FFD23F', stroke=0.16, alpha=a)
        # caption for the current step (until the next step, at most 1.8 s)
        if k and k in E['caps'] and t - t_k < 1.8 and t < tl['t_end']:
            c = E['caps'][k]
            cmp_ = c.startswith(('Taller', 'Almost', 'As tall', 'Officially'))
            a = min(1.0, (t - t_k) / 0.08)
            text(ctx, c, 540, 1440, 64, '#FFFFFF' if cmp_ else '#FFD23F', stroke=0.2, alpha=a, maxw=980)
        # end CTA + arrow to the comment button
        if t >= tl['t_end']:
            a = min(1.0, (t - tl['t_end']) / 0.2)
            text(ctx, "WHAT SHOULD\nDOUBLE NEXT?", 500, 1000, 104, '#FFD23F', stroke=0.2, alpha=a)
            bob = 14 * math.sin((t - tl['t_end']) * 7)
            ctx.save(); ctx.translate(930 + bob * 0.5, 1290 + bob); ctx.rotate(math.radians(-28))
            ctx.move_to(-22, -120); ctx.line_to(22, -120); ctx.line_to(22, 0); ctx.line_to(55, 0); ctx.line_to(0, 70)
            ctx.line_to(-55, 0); ctx.line_to(-22, 0); ctx.close_path()
            ctx.set_source_rgba(0.05, 0.04, 0.1, a); ctx.set_line_width(14); ctx.stroke_preserve()
            ctx.set_source_rgba(*hexrgb('#FFD23F'), a); ctx.fill(); ctx.restore()
            text(ctx, "COMMENT", 820, 1200, 44, '#FFFFFF', stroke=0.16, alpha=a)
        s.write_to_png(f'{out}/{f:04d}.png')
    print('hud', n)


def final(ep_id):
    E = EPS[ep_id]; tl = json.load(open(f'{ROOT}/episodes/{ep_id}/timeline.json')); dur = tl['dur']
    work = f'{TMP}/{ep_id}'; os.makedirs(work, exist_ok=True)
    sfx = []
    milestones = {k for k, c in E['caps'].items() if c.startswith(('Taller', 'Officially', 'Almost', 'As tall'))}
    for ts, k in tl['steps']:
        rate = max(0.55, 1.25 - 0.03 * k)
        sfx.append([ts - 0.05, 'whoosh_up', 0.45, {'rate': rate}])
        if E['sfx'] == 'meow' and k <= 6:
            sfx.append([ts - 0.3, 'meow', 0.55, {'rate': max(0.55, 1.15 - 0.1 * k)}])
        elif E['sfx'] == 'slurp' and k <= 5:
            sfx.append([ts - 0.3, 'slurp', 0.6, {}])
        elif E['sfx'] == 'cash' and k <= 6:
            sfx.append([ts - 0.05, 'cash', 0.45, {}])
        if k in milestones:
            sfx.append([ts + 0.26, 'boom', 0.75 if k > 8 else 0.45, {}])
        else:
            sfx.append([ts + 0.26, 'pop', 0.35, {}])
    sfx += [[tl['t_gag'], 'ding', 0.9, {}], [tl['t_gag'] + 0.08, 'sparkle', 0.7, {}], [tl['t_end'], 'pop', 0.6, {}]]
    music = {'mood': E['mood'], 'seed': E['seed'], 'volume': 0.8,
             'gain': [[0, 0.45], [tl['steps'][0][0], 0.55], [tl['t_gag'] - 1, 0.8], [dur, 0.8]]}
    bed = sound.mix({'music': music, 'sfx': sfx}, dur, f'{work}/mix.wav', seed=E['seed'])
    from compose3d import add_voice
    clips = [[t, f'episodes/{ep_id}/vo/{k}.wav', 1.0] for t, k in tl['voice']]
    wav = add_voice(bed, clips, 0.4)
    mp4 = f'{ROOT}/episodes/{ep_id}/{ep_id}-v1.mp4'
    cmd = ['ffmpeg', '-v', 'error', '-y', '-framerate', str(FPS), '-i', f'{work}/frames/%04d.png',
           '-framerate', str(FPS), '-i', f'{work}/hud/%04d.png', '-i', wav,
           '-filter_complex', f'[0:v]scale={W}:{H}:flags=lanczos,format=rgba[b];[1:v]format=rgba[h];[b][h]overlay=0:0[v]',
           '-map', '[v]', '-map', '2:a', '-t', str(dur), '-r', str(FPS), '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18',
           '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', mp4]
    subprocess.run(cmd, check=True)
    print(mp4)


if __name__ == '__main__':
    {'plan': plan, 'hud': hud, 'final': final}[sys.argv[1]](sys.argv[2])
