"""Split a one-request narration (vo/full.wav) into per-line clips using Whisper word timestamps.
Usage: python3 engine/vo_split.py episodes/<id>   (needs faster-whisper; writes vo/<line>.wav + vo/durations.json + vo/words.json)
"""
import json, re, subprocess, sys
import numpy as np
from faster_whisper import WhisperModel

ep = sys.argv[1]
spec = json.load(open(f'{ep}/vo.json'))
keys = list(spec['lines'])
full = f'{ep}/vo/full.wav'
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', full, '-f', 's16le', '-ac', '1', '-ar', '16000', '-'], capture_output=True).stdout
audio = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
m = WhisperModel('base.en', device='cpu', compute_type='int8')
segs, _ = m.transcribe(audio, word_timestamps=True)
words = [(w.start, w.end, re.sub(r'[^a-z0-9]', '', w.word.lower())) for s in segs for w in s.words]
norm = lambda t: [re.sub(r'[^a-z0-9]', '', x.lower()) for x in t.split() if re.sub(r'[^a-z0-9]', '', x.lower())]
NUM = {'one': '1', 'two': '2', 'three': '3', 'four': '4', 'five': '5', 'six': '6', 'seven': '7', 'eight': '8', 'nine': '9',
       'ten': '10', 'twelve': '12', 'twenty': '20', 'twentyeight': '28'}
def same(a, b):
    # Whisper writes some numbers as digits ("6 packages"), the script spells them out
    return a == b or a == NUM.get(b) or (len(b) >= 4 and a.startswith(b[:4]))
starts, pos = [], 0
for k in keys:
    lw = norm(spec['lines'][k])
    j = next((i for i in range(pos, len(words)) if same(words[i][2], lw[0]) and
              (len(lw) < 2 or i + 1 >= len(words) or same(words[i + 1][2], lw[1]))), None)
    if j is None:
        j = next((i for i in range(pos, len(words)) if same(words[i][2], lw[0])), pos)
    starts.append(words[j][0] if j < len(words) else words[-1][1])
    pos = min(j + max(1, len(lw) - 1), len(words) - 1)
total = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', full], capture_output=True, text=True).stdout)
cuts = [max(0, s - 0.06) for s in starts] + [total]
durs = {}
for i, k in enumerate(keys):
    dst = f'{ep}/vo/{k}.wav'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', full, '-ss', f'{cuts[i]:.3f}', '-to', f'{cuts[i+1]:.3f}', '-af',
                    'areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse', dst], check=True)
    durs[k] = round(float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', dst],
                                         capture_output=True, text=True).stdout), 3)
json.dump(durs, open(f'{ep}/vo/durations.json', 'w'), indent=1)
json.dump([(round(a, 2), round(b, 2), w) for a, b, w in words], open(f'{ep}/vo/words.json', 'w'))
print(ep.split('/')[-1], durs)
