SPEC = dict(
    file='when-an-unknown-number-calls', label='PANIC', seed=5,
    meter=[(0, 0, .42), (0, 2.2, .72), (2.3, 1.0, .90), (3.5, .7, .30), (4.4, .6, .08), (5.56, .16, 1.0), (6.85, .45, .05), (8.3, .22, 1.0)],
    bubbles=[dict(t=(8.42, 9.24), text=['*KNOCK KNOCK*'], at=(660, 560), tail=(1030, 760), size=76, rot=.03),
             dict(t=(9.30, 10.0), text=['HELLOOO?'], at=(660, 600), tail=(1040, 790), size=88, rot=.04)],
    shake=[(5.56, 6.3, 16), (6.8, 7.15, 20), (8.3, 8.75, 9)],
    zoom=[(0, 2.3, 1.0, 1.05, .5, .6), (2.3, 3.4, 1.05, 1.10, .5, .6), (3.4, 5.56, 1.0, 1.03, .5, .6), (9.24, 10, 1.0, 1.10, .5, .5)])
RING = [[t, 'ring', .55, {'dur': 1.0}] for t in (0.0, 1.15, 2.3)] + [[t, 'buzz', .5, {'dur': .55}] for t in (0.0, .75, 1.5, 2.25, 2.9)]
AUDIO = dict(
    music=dict(mood='sneaky', seed=4, volume=1.3, gain=[(0, .35), (3.4, .35), (3.6, .9), (5.5, .9), (5.55, 0, 'step'), (6.9, 0), (7.1, 1), (8.25, 1), (8.3, 0, 'step'), (10, 0)]),
    sfx=RING + [[.75, 'swoosh', .25, {'dur': .2}], [1.35, 'swoosh', .25, {'dur': .2}], [2.35, 'slide_down', .3], [3.85, 'tick', .8], [4.1, 'pop', .6], [4.5, 'mumble', 0.31, dict(f0=330, n=3, rate=4.5, seed=9)],
                [5.5, 'ring', .85, {'dur': 1.0}], [5.5, 'buzz', .8, {'dur': 1.2}], [5.58, 'boing', .5], [5.62, 'mumble', 0.50, dict(f0=520, n=5, rate=9, seed=3, up=True)],
                [6.6, 'whoosh_up', .6], [6.82, 'thud', 1.0], [6.86, 'crunch', .4], [7.25, 'sparkle', .45], [7.45, 'mumble', 0.31, dict(f0=310, n=2, rate=4, seed=14)],
                [8.3, 'knock', 1.0], [8.75, 'heartbeat', .8], [9.24, 'knock', 1.1], [9.4, 'mumble', 0.46, dict(f0=480, n=1, rate=3, seed=6, up=True)]])
