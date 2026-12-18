"""Final mux for narrated Pip explainers: VO (sped up by timeline tempo) + ducked music/SFX + burned captions.
Usage: python3 engine/explainer_post.py <episode_dir> <frames_dir> <out.mp4>
Needs in episode_dir: vo.json, vo/<id>.wav, timeline.json (tempo, starts, dur), optional sfx.json (mood, seed, sfx)."""
import json
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sound  # noqa: E402
from compose3d import add_voice  # noqa: E402

ep, frames, mp4 = sys.argv[1], sys.argv[2], sys.argv[3]
V = json.load(open(os.path.join(ep, 'vo.json')))
TL = json.load(open(os.path.join(ep, 'timeline.json')))
SFX = json.load(open(os.path.join(ep, 'sfx.json'))) if os.path.exists(os.path.join(ep, 'sfx.json')) else {}
tempo, dur = TL['tempo'], TL['dur']
work = os.path.join('/tmp', 'xp_' + os.path.basename(os.path.normpath(ep))); os.makedirs(work, exist_ok=True)

clips = []; lens = {}
for k, t0 in TL['starts'].items():
    src = os.path.join(ep, 'vo', f'{k}.wav'); dst = os.path.join(work, f'{k}.wav')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-af', f'atempo={tempo}', '-ar', '44100', '-ac', '1', dst], check=True)
    d = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', dst],
                             capture_output=True, text=True).stdout)
    clips.append([t0, dst, 1.0]); lens[k] = d

bed = os.path.join(work, 'bed.wav')
music = {'mood': SFX.get('mood', 'curious'), 'seed': SFX.get('seed', 7), 'volume': 0.7,
         'gain': SFX.get('gain', [[0, 0.55], [dur, 0.55]])}
sound.mix({'music': music, 'sfx': SFX.get('sfx', [])}, dur, bed, seed=SFX.get('seed', 7))
mix = add_voice(bed, clips, 0.35)


def ts(x):
    h = int(x // 3600); m = int(x % 3600 // 60); s = x % 60
    return f'{h}:{m:02d}:{s:05.2f}'


ev = []
for k, t0 in TL['starts'].items():
    words = V['lines'][k].split()
    chunks, cur = [], []
    for w in words:
        cur.append(w)
        if len(cur) >= 4 or re.search(r'[.,?!]$', w) and len(cur) >= 2:
            chunks.append(' '.join(cur)); cur = []
    if cur:
        chunks.append(' '.join(cur))
    total = sum(len(c) for c in chunks); t = t0
    for c in chunks:
        d = lens[k] * len(c) / total
        ev.append(f'Dialogue: 0,{ts(t)},{ts(t + d)},Cap,,0,0,0,,{c}')
        t += d
ass = os.path.join(work, 'caps.ass')
open(ass, 'w').write(f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Poppins,92,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,1,0,0,0,100,100,0,0,1,8,2,2,60,60,250,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
""" + '\n'.join(ev) + '\n')
seq = os.path.join(work, 'seq'); subprocess.run(['rm', '-rf', seq]); os.makedirs(seq)
src = sorted(f for f in os.listdir(frames) if re.match(r'^\d{4}\.png$', f))
step = int(src[1][:4]) - int(src[0][:4]) if len(src) > 1 else 1
for i, f in enumerate(src):
    if int(f[:4]) % step == 0:
        os.symlink(os.path.join(os.path.abspath(frames), f), os.path.join(seq, f'{int(f[:4]) // step:04d}.png'))
fps_in = 25 / step
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(fps_in), '-i', f'{seq}/%04d.png', '-i', mix, '-r', '25',
                '-vf', f"scale=1080:1920:flags=lanczos,ass={ass}:fontsdir=/usr/share/fonts/truetype/google-fonts",
                '-t', str(dur), '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p',
                '-c:a', 'aac', '-b:a', '160k', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-movflags', '+faststart', mp4], check=True)
print(mp4)
