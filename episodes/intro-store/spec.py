SPEC = dict(
    file='when-you-see-someone-you-know', label='SMALL TALK RISK', label_size=84, seed=6,
    meter=[(0, 0, .48), (0, 1.2, .62), (2.2, 1.0, .82), (3.4, .2, .99), (4.8, 1.2, .25), (6.8, .5, .03), (7.86, .14, 1.0)],
    bubbles=[dict(t=(3.62, 4.62), text=['HMM...'], at=(330, 560), tail=(330, 740), size=80, rot=-.03),
             dict(t=(8.02, 10.0), text=['OH HEYYY!!!'], at=(690, 560), tail=(800, 760), size=92, rot=.02)],
    shake=[(3.42, 3.7, 7), (7.95, 8.6, 18)],
    zoom=[(0, 3.4, 1.0, 1.06, .6, .7), (3.4, 6.04, 1.06, 1.10, .6, .7), (6.04, 7.95, 1.0, 1.04, .4, .7)])
ST = [[t, 'thud', .22, {'rate': 1.7}] for t in (1.42, 1.77, 2.12, 2.47, 2.82, 3.17)] + [[t, 'thud', g, {'rate': 1.7}] for t, g in ((4.92, .22), (5.27, .17), (5.62, .12), (5.97, .07))]
AUDIO = dict(
    music=dict(mood='tense', seed=9, volume=1.25, gain=[(0, .9), (3.38, .9), (3.4, 0, 'step'), (4.7, 0), (4.72, .8), (6.5, .5), (7.8, .6), (7.94, 0, 'step'), (10, 0)]),
    sfx=ST + [[.55, 'swoosh', .25, {'dur': .2}], [1.0, 'swoosh', .35, {'dur': .2}], [3.42, 'boom', .6], [3.6, 'heartbeat', .9], [3.66, 'mumble', .45, dict(f0=170, n=1, rate=2.2, seed=8, size=1.2, up=True)], [4.4, 'heartbeat', .9],
              [6.1, 'pop', .4], [6.6, 'swoosh', .25, {'dur': .2}], [7.0, 'thud', .3, {'rate': 1.6}], [7.15, 'mumble', .32, dict(f0=310, n=2, rate=4, seed=14)],
              [7.86, 'whoosh_up', .5], [7.95, 'crash', .35, {'dur': .7}], [7.98, 'mumble', .62, dict(f0=175, n=4, rate=5, seed=12, size=1.2, up=True)], [7.98, 'mumble', .5, dict(f0=530, n=5, rate=9, seed=3, up=True)],
              [8.75, 'rustle', .4, {'dur': .6}], [9.0, 'mumble', .5, dict(f0=180, n=5, rate=6, seed=31, size=1.2, up=True)]])
