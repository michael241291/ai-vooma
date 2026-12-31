SPEC = dict(
    file='introverts-when-the-restaurant-sings', label='SOCIAL BATTERY', label_size=86, nub=True, high_is_bad=False, seed=67,
    meter=[(0, 0, .60), (.15, .9, .43), (1.45, 1.0, .24), (2.82, .5, .05), (3.55, .25, .01), (5.0, 2.0, 1.0), (7.74, .35, .50), (9.1, .6, 1.0)],
    bubbles=[dict(t=(-.3, 1.36), text=['HAPPY', 'BIRTHDAY!'], at=(440, 640), tail=(150, 930), size=92, rot=-.02),
             dict(t=(1.46, 2.74), text=["IT'S NOT MY", 'BIRTHDAY...'], at=(560, 650), tail=(545, 930), size=80),
             dict(t=(2.86, 4.50), text=['EVERYBODY SING!'], at=(540, 497), tail=(550, 592), size=80, rot=-.01),
             dict(t=(5.25, 7.0), text=['I LIVE HERE NOW.'], at=(540, 620), tail=(390, 790), size=88),
             dict(t=(7.80, 10.0), text=["SHH. IT'S", 'MY BIRTHDAY.'], at=(590, 610), tail=(880, 860), size=90, rot=.01)],
    shake=[(2.84, 3.1, 8), (3.14, 3.3, 7), (3.55, 4.1, 6), (7.72, 7.9, 8)],
    zoom=[(0, 2.80, 1.0, 1.06, .48, .64), (2.80, 4.12, 1.0, 1.05, .5, .60), (4.12, 4.64, 1.05, 1.05, .5, .60), (4.64, 7.72, 1.0, 1.07, .34, .66), (7.72, 10, 1.0, 1.05, .5, .66)])
CHAT = dict(mood='playful', seed=83, volume=1.4, gain=[(0, .9), (2.74, .9), (2.8, 0, 'step'), (10, 0)])
SING = dict(mood='hoedown', seed=12, volume=1.7, gain=[(0, 0), (2.82, 0), (2.86, 1, 'step'), (4.50, 1), (4.62, .10), (7.6, .06), (7.7, 0, 'step'), (10, 0)])
CALM = dict(mood='cozy', seed=44, volume=1.8, gain=[(0, 0), (4.9, 0), (5.1, 1), (7.68, 1), (7.72, 0, 'step'), (8.9, 0), (9.1, 1), (10, 1)])
AUDIO = dict(
    music=[CHAT, SING, CALM],
    sfx=[[.03, 'sparkle', .45], [.05, 'mumble', .58, dict(f0=150, n=5, rate=5.6, seed=141, size=1.2, up=True)], [1.48, 'mumble', .5, dict(f0=330, n=6, rate=5.6, seed=143, size=.95)], [2.2, 'powerdown', .35],
         [2.82, 'boom', .5], [2.86, 'pop', .8], [2.90, 'mumble', .55, dict(f0=270, n=6, rate=6.4, seed=145, size=1.1, up=True)], [3.0, 'mumble', .4, dict(f0=140, n=6, rate=6.2, seed=146, size=1.2, up=True)], [3.14, 'thud', .6], [3.16, 'boing', .5],
         [3.58, 'mumble', .5, dict(f0=540, n=4, rate=8, seed=3, up=True)], [4.24, 'swoosh', .7, {'dur': .4}], [4.62, 'thud', .5],
         [5.3, 'mumble', .36, dict(f0=300, n=5, rate=4.0, seed=147)], [6.0, 'purr', .3, {'dur': 1.0}], [6.9, 'ding', .6],
         [7.70, 'tick', 1.0], [7.74, 'pop', .8], [7.76, 'mumble', .4, dict(f0=520, n=2, rate=8, seed=4, up=True)], [8.0, 'mumble', .5, dict(f0=360, n=6, rate=5.2, seed=149, size=.9)], [8.56, 'tick', .5], [9.15, 'sparkle', .5], [9.3, 'ding', .5]])
