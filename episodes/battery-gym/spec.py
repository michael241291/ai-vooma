SPEC = dict(
    file='introverts-at-the-gym-in-january', label='SOCIAL BATTERY', label_size=86, nub=True, high_is_bad=False, seed=59,
    meter=[(0, 0, .60), (.15, .9, .43), (1.45, 1.0, .21), (2.85, .7, .05), (3.60, .25, .01), (5.3, 2.0, 1.0), (7.98, .45, .0)],
    bubbles=[dict(t=(-.3, 1.36), text=['IS THIS ONE', 'TAKEN?'], at=(450, 640), tail=(190, 990), size=90, rot=-.02),
             dict(t=(1.46, 2.74), text=['ARE YOU', 'ALMOST DONE?'], at=(610, 620), tail=(900, 960), size=86, rot=.02),
             dict(t=(2.84, 4.24), text=["LET'S BE", 'GYM BUDDIES!'], at=(460, 640), tail=(190, 990), size=88, rot=-.02),
             dict(t=(5.35, 7.40), text=['FINALLY.', 'SILENCE.'], at=(540, 660), tail=(545, 960), size=92),
             dict(t=(8.42, 10.0), text=['OK, CLASS!', 'FIND A PARTNER!'], at=(520, 610), tail=(170, 930), size=84, rot=-.02)],
    shake=[(3.62, 4.2, 6), (4.22, 4.6, 14), (7.96, 8.2, 12)],
    zoom=[(0, 3.60, 1.0, 1.06, .48, .66), (3.60, 4.18, 1.06, 1.09, .5, .64), (4.18, 4.68, 1.0, 1.0, .5, .6), (4.68, 7.96, 1.0, 1.07, .5, .66), (7.96, 8.42, 1.05, 1.0, .5, .64), (8.42, 10, 1.0, 1.06, .5, .64)])
CHAT = dict(mood='playful', seed=71, volume=1.4, gain=[(0, .9), (3.56, .9), (3.62, 0, 'step'), (10, 0)])
CALM = dict(mood='cozy', seed=31, volume=1.9, gain=[(0, 0), (5.1, 0), (5.35, 1), (7.90, 1), (7.94, 0, 'step'), (10, 0)])
AUDIO = dict(
    music=[CHAT, CALM],
    sfx=[[.05, 'mumble', .56, dict(f0=320, n=5, rate=5.8, seed=121, size=1.0, up=True)], [1.36, 'swoosh', .35, {'dur': .3}], [1.50, 'mumble', .58, dict(f0=140, n=6, rate=5.8, seed=123, size=1.25, up=True)], [1.62, 'thud', .5],
         [2.80, 'boing', .4], [2.88, 'mumble', .56, dict(f0=320, n=6, rate=6.0, seed=125, size=1.0, up=True)],
         [3.58, 'beep', .5], [3.66, 'whoosh', .45], [3.70, 'mumble', .5, dict(f0=540, n=5, rate=9, seed=3, up=True)], [3.75, 'powerdown', .35], [4.22, 'swoosh', .8, {'dur': .45}], [4.58, 'thud', .8],
         [5.0, 'pop', .5], [5.4, 'mumble', .32, dict(f0=300, n=5, rate=3.8, seed=127)], [6.1, 'purr', .35, {'dur': 1.2}], [7.1, 'ding', .6],
         [7.94, 'tick', 1.0], [7.98, 'boom', .8], [8.18, 'thud', .7], [8.44, 'mumble', .6, dict(f0=280, n=7, rate=6.2, seed=129, size=1.05, up=True)], [8.6, 'powerdown', .45], [9.4, 'heartbeat', .6]])
