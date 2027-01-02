SPEC = dict(
    file='introverts-would-pick-the-ufo', seed=102,
    bubbles=[dict(t=(2.42, 3.92), text=['GOT A SEC?'], at=(660, 985), tail=(860, 1285), size=100, rot=.02),
             dict(t=(4.06, 5.58), text=['QUICK', 'QUESTION...'], at=(640, 945), tail=(860, 1275), size=98, rot=.02),
             dict(t=(5.68, 6.94), text=['CAN YOU HOP', 'ON A CALL?'], at=(640, 945), tail=(860, 1275), size=98, rot=-.01),
             dict(t=(8.40, 9.52), text=['ARE YOU THE', 'NEW GUY?'], at=(620, 1000), tail=(850, 1270), size=100, rot=.02)],
    shake=[(0.0, .6, 10), (.6, 1.2, 10), (1.2, 2.1, 12), (7.98, 8.2, 12), (9.5, 10.4, 12)],
    zoom=[(0, 2.1, 1.0, 1.10, .45, .55), (4.0, 7.0, 1.0, 1.05, .45, .62), (7.0, 8.0, 1.0, 1.05, .45, .5), (8.9, 10.4, 1.0, 1.05, .5, .35)])
RUN = dict(mood='tense', seed=21, volume=2.5, gain=[(0, 1), (2.16, 1), (2.20, 0, 'step'), (9.46, 0), (9.5, 1, 'step'), (10.4, 1)])
AUDIO = dict(
    music=[RUN],
    sfx=[[0.0, 'mumble', .62, dict(f0=560, n=9, rate=7, seed=3, up=True)], [0.0, 'wobble', .55, {'dur': 2.2}], [.02, 'zap', .45], [.55, 'whoosh', .5], [1.1, 'zap', .35], [1.45, 'whoosh', .6], [1.74, 'pop', .8], [.9, 'boom', .5],
         [2.18, 'tick', .9], [2.20, 'boing', .5], [2.44, 'mumble', .62, dict(f0=250, n=3, rate=5.4, seed=303, size=1.05, up=True)], [2.72, 'tick', .6], [2.9, 'wobble', .10, {'dur': 4.0}],
         [4.10, 'mumble', .6, dict(f0=245, n=4, rate=5.2, seed=305, size=1.05, up=True)], [4.95, 'tick', .5], [5.50, 'tick', .5], [5.72, 'mumble', .6, dict(f0=255, n=6, rate=5.8, seed=307, size=1.05, up=True)], [6.05, 'tick', .5], [6.60, 'tick', .6],
         [7.10, 'pop', .6], [7.22, 'boing', .45], [7.50, 'whoosh', .7], [7.45, 'mumble', .35, dict(f0=420, n=2, rate=5, seed=309)], [8.0, 'gobble', .6], [8.18, 'ding', .5],
         [8.44, 'mumble', .62, dict(f0=250, n=6, rate=5.6, seed=311, size=1.05, up=True)], [8.95, 'powerdown', .5], [9.5, 'mumble', .55, dict(f0=330, n=6, rate=8, seed=313, size=1.2, up=True)], [9.52, 'mumble', .5, dict(f0=560, n=5, rate=7, seed=3, up=True)], [9.5, 'wobble', .5, {'dur': .9}], [9.55, 'zap', .45]])
