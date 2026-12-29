SPEC = dict(
    file='introverts-at-the-hair-salon', label='SOCIAL BATTERY', label_size=86, nub=True, high_is_bad=False, seed=29,
    meter=[(0, 0, .64), (.15, .9, .47), (1.45, 1.0, .24), (2.85, .6, .09), (3.98, .3, .01), (5.30, 1.9, 1.0), (7.80, .3, .55), (8.55, .35, .0)],
    bubbles=[dict(t=(-.3, 1.36), text=['NO WORK', 'TODAY?'], at=(470, 620), tail=(215, 870), size=88, rot=-.02),
             dict(t=(1.45, 2.74), text=['ANY FUN', 'PLANS?'], at=(620, 620), tail=(880, 880), size=88, rot=.02),
             dict(t=(3.02, 3.96), text=['DO YOU LOVE IT?!'], at=(520, 560), tail=(170, 800), size=84, rot=-.02),
             dict(t=(4.02, 4.92), text=['I LOVE IT.'], at=(540, 560), tail=(560, 690), size=96),
             dict(t=(5.55, 7.15), text=['NOBODY SAW', 'THAT.'], at=(540, 640), tail=(550, 960), size=84),
             dict(t=(8.55, 10.0), text=['NEW HAIRCUT?!'], at=(560, 520), tail=(850, 1010), size=92, rot=.02)],
    shake=[(2.80, 3.1, 14), (3.98, 4.2, 6), (7.76, 8.1, 18)],
    zoom=[(0, 2.8, 1.0, 1.06, .48, .66), (2.8, 4.92, 1.0, 1.06, .48, .62), (4.92, 7.72, 1.0, 1.05, .5, .72), (8.75, 10, 1.0, 1.05, .5, .75)])
SALON = dict(mood='playful', seed=31, volume=1.4, gain=[(0, .9), (3.94, .9), (3.98, 0, 'step'), (8.52, 0), (8.56, .8, 'step'), (10, .9)])
CALM = dict(mood='cozy', seed=12, volume=1.7, gain=[(0, 0), (4.92, 0), (5.1, 1), (7.15, 1), (7.25, 0), (10, 0)])
AUDIO = dict(
    music=[SALON, CALM],
    sfx=[[.05, 'mumble', .56, dict(f0=170, n=4, rate=5.4, seed=61, size=1.15, up=True)], [.25, 'tick', .4], [.5, 'tick', .4], [.8, 'tick', .4], [1.05, 'tick', .4], [1.34, 'swoosh', .4, {'dur': .3}],
         [1.50, 'mumble', .53, dict(f0=320, n=4, rate=5.5, seed=63, size=1.0, up=True)], [1.80, 'vacuum', .22, {'dur': 1.0}], [2.80, 'boom', .8], [2.82, 'pop', .8], [2.86, 'boing', .6],
         [3.05, 'mumble', .59, dict(f0=170, n=5, rate=6.2, seed=65, size=1.15, up=True)], [3.98, 'powerdown', .5], [4.08, 'mumble', .5, dict(f0=430, n=3, rate=4.6, seed=67, size=.95)],
         [4.92, 'whoosh', .4], [5.6, 'mumble', .32, dict(f0=300, n=5, rate=4.6, seed=69)], [6.3, 'sparkle', .3], [7.22, 'wobble', .4], [7.76, 'pop', 1.0], [7.77, 'boom', .7], [7.80, 'slide_up', .45], [8.38, 'boing', .5],
         [8.58, 'mumble', .59, dict(f0=210, n=4, rate=5.6, seed=71, size=1.1, up=True)], [8.75, 'powerdown', .4], [9.5, 'tick', .5]])
