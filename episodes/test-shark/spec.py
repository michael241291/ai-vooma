SPEC = dict(
    file='introverts-would-pick-the-shark', seed=101,
    bubbles=[dict(t=(2.42, 3.92), text=['HEY, NEIGHBOR!'], at=(540, 640), tail=(700, 930), size=96, rot=.02),
             dict(t=(4.06, 5.62), text=["SO, HOW'S", 'WORK?'], at=(520, 640), tail=(740, 830), size=100, rot=.02),
             dict(t=(5.72, 6.94), text=['ANY WEEKEND', 'PLANS?'], at=(520, 640), tail=(740, 830), size=100, rot=-.01),
             dict(t=(8.40, 9.52), text=['SO... YOU FROM', 'AROUND HERE?'], at=(560, 360), tail=(850, 560), size=92, rot=.02)],
    shake=[(0.0, .5, 9), (.5, 1.0, 9), (1.0, 1.5, 11), (1.5, 2.0, 12), (7.96, 8.25, 16), (9.5, 10.4, 12)],
    zoom=[(0, 2.1, 1.0, 1.12, .5, .66), (4.0, 7.0, 1.0, 1.06, .45, .66), (7.0, 7.96, 1.0, 1.05, .4, .6), (8.9, 10.4, 1.0, 1.05, .5, .55)])
RUN = dict(mood='tense', seed=14, volume=2.6, gain=[(0, 1), (2.16, 1), (2.20, 0, 'step'), (9.46, 0), (9.5, 1, 'step'), (10.4, 1)])
AUDIO = dict(
    music=[RUN],
    sfx=[[0.0, 'sea', .28, {'dur': 10.4}], [0.0, 'mumble', .6, dict(f0=560, n=9, rate=7, seed=3, up=True)], [.20, 'boom', .6], [.70, 'boom', .65], [1.20, 'boom', .75], [1.70, 'boom', .85], [.05, 'splash', .5], [.9, 'splash', .5],
         [2.18, 'tick', .9], [2.20, 'boing', .5], [2.44, 'mumble', .62, dict(f0=330, n=4, rate=5.2, seed=203, size=1.05, up=True)], [2.72, 'tick', .6],
         [4.10, 'mumble', .6, dict(f0=320, n=4, rate=5.0, seed=205, size=1.05, up=True)], [4.95, 'tick', .5], [5.50, 'tick', .5], [5.76, 'mumble', .6, dict(f0=330, n=6, rate=5.6, seed=207, size=1.05, up=True)], [6.05, 'tick', .5], [6.60, 'tick', .6],
         [7.10, 'boing', .6], [7.24, 'whoosh', .6], [7.64, 'pop', .6], [7.70, 'mumble', .35, dict(f0=420, n=2, rate=5, seed=209)], [7.97, 'boom', 1.0], [8.0, 'splash', .5],
         [8.44, 'mumble', .62, dict(f0=320, n=6, rate=5.4, seed=211, size=1.05, up=True)], [8.95, 'powerdown', .5], [9.5, 'mumble', .6, dict(f0=180, n=5, rate=7, seed=213, size=1.4, up=True)], [9.52, 'mumble', .5, dict(f0=560, n=5, rate=7, seed=3, up=True)], [9.55, 'boom', .6]])
