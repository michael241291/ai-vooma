SPEC = dict(
    file='introverts-trying-to-leave-a-party', label='SOCIAL BATTERY', label_size=86, nub=True, high_is_bad=False, seed=53,
    meter=[(0, 0, .55), (.15, .9, .40), (1.45, 1.0, .20), (3.02, .8, .06), (3.84, .25, .01), (5.0, 2.0, 1.0), (7.94, .35, .30), (8.6, .4, .0)],
    bubbles=[dict(t=(-.3, 1.36), text=['LEAVING', 'ALREADY?'], at=(440, 640), tail=(170, 960), size=92, rot=-.02),
             dict(t=(1.45, 2.74), text=['ONE MORE', 'THING...'], at=(440, 640), tail=(870, 960), size=92, rot=.02),
             dict(t=(2.82, 4.62), text=['TAKE SOME', 'LEFTOVERS!'], at=(395, 586), tail=(150, 910), size=84, rot=-.02),
             dict(t=(5.05, 6.85), text=['FREEDOM.'], at=(620, 640), tail=(780, 880), size=100),
             dict(t=(7.74, 8.52), text=['MY KEYS...'], at=(600, 640), tail=(780, 860), size=100),
             dict(t=(8.58, 10.0), text=['FORGOT', 'SOMETHING?'], at=(420, 620), tail=(170, 950), size=88, rot=-.02)],
    shake=[(3.02, 3.12, 5), (3.26, 3.36, 6), (3.48, 3.58, 8), (3.70, 3.95, 11), (8.56, 8.8, 10)],
    zoom=[(0, 2.80, 1.0, 1.06, .48, .66), (2.80, 4.64, 1.0, 1.07, .48, .62), (4.64, 7.74, 1.0, 1.06, .62, .68), (7.74, 8.56, 1.06, 1.14, .74, .68), (8.56, 10, 1.0, 1.07, .48, .66)])
CHAT = dict(mood='playful', seed=61, volume=1.4, gain=[(0, .9), (3.78, .9), (3.84, 0, 'step'), (10, 0)])
CALM = dict(mood='cozy', seed=22, volume=1.8, gain=[(0, 0), (4.9, 0), (5.1, 1), (7.70, 1), (7.74, 0, 'step'), (10, 0)])
AUDIO = dict(
    music=[CHAT, CALM],
    sfx=[[.05, 'mumble', .56, dict(f0=310, n=5, rate=5.4, seed=101, size=1.0, up=True)], [1.46, 'mumble', .58, dict(f0=145, n=4, rate=5.0, seed=103, size=1.2, up=True)], [1.6, 'tick', .5], [1.78, 'tick', .5], [1.96, 'tick', .5], [2.14, 'tick', .5], [2.32, 'tick', .5],
         [2.80, 'swoosh', .35, {'dur': .3}], [2.88, 'mumble', .56, dict(f0=310, n=5, rate=5.6, seed=105, size=1.0, up=True)], [3.02, 'thud', .6], [3.26, 'thud', .65], [3.48, 'thud', .7], [3.70, 'thud', .85], [3.72, 'boing', .4],
         [3.86, 'mumble', .5, dict(f0=540, n=4, rate=8, seed=3, up=True)], [3.95, 'powerdown', .4],
         [4.62, 'knock', .5], [4.64, 'thud', .8], [5.1, 'mumble', .36, dict(f0=300, n=3, rate=4.0, seed=107)], [6.0, 'purr', .3, {'dur': 1.0}], [7.0, 'ding', .6],
         [7.32, 'tick', .8], [7.62, 'tick', .8], [7.78, 'mumble', .5, dict(f0=300, n=3, rate=5.0, seed=109, up=True)], [7.94, 'powerdown', .55],
         [8.56, 'whoosh', .5], [8.60, 'mumble', .6, dict(f0=310, n=5, rate=5.4, seed=111, size=1.0, up=True)], [8.7, 'sparkle', .5], [9.05, 'boom', .6], [9.45, 'heartbeat', .5]])
