"""Sound design + final mux for Pip episodes (no dialogue, music + SFX only).
Usage: python3 engine/pip_post.py <frames_dir> <out.mp4> <sfx.json>
sfx.json: {"dur": 12.0, "seed": 5, "mood": "playful", "gain": [[t, g], ...], "sfx": [[t, name, gain, {opts}], ...]}"""
import json
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sound  # noqa: E402

frames, mp4, spec = sys.argv[1], sys.argv[2], json.load(open(sys.argv[3]))
dur = spec['dur']
wav = os.path.splitext(mp4)[0] + '_mix.wav'
music = {'mood': spec.get('mood', 'playful'), 'seed': spec.get('seed', 5), 'volume': 0.7, 'gain': spec.get('gain', [[0, 0.5], [dur, 0.5]])}
sound.mix({'music': music, 'sfx': spec['sfx']}, dur, wav, seed=spec.get('seed', 5))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', '25', '-i', f'{frames}/%04d.png', '-i', wav,
                '-vf', (spec['crop'] + ',' if spec.get('crop') else '') + 'scale=1080:1920:flags=lanczos', '-t', str(dur), '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18',
                '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11',
                '-movflags', '+faststart', mp4], check=True)
print(mp4)
