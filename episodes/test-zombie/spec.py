SPEC = dict(
    file='introverts-would-join-the-zombies', seed=103,
    bubbles=[dict(t=(2.42, 3.92), text=['DO YOU HAVE', 'A MINUTE?'], at=(600, 1000), tail=(830, 1215), size=96, rot=.02),
             dict(t=(4.06, 5.58), text=["IT'S A SHORT", 'SURVEY!'], at=(600, 985), tail=(830, 1215), size=96, rot=.02),
             dict(t=(5.68, 6.94), text=['ONLY 58', 'QUESTIONS!'], at=(600, 985), tail=(830, 1215), size=96, rot=-.01),
             dict(t=(7.62, 8.34), text=['BRAINS...'], at=(330, 1060), tail=(300, 1250), size=84, rot=-.03),
             dict(t=(8.42, 9.62), text=['HOW ABOUT', 'YOU GUYS?'], at=(620, 1000), tail=(850, 1215), size=96, rot=.02)],
    shake=[(0.0, .5, 9), (.5, 1.0, 9), (1.0, 1.5, 11), (1.5, 2.1, 12), (9.14, 9.35, 8)],
    zoom=[(0, 2.1, 1.0, 1.12, .5, .62), (4.0, 7.0, 1.0, 1.05, .45, .62), (7.0, 8.3, 1.0, 1.06, .3, .68), (8.9, 10.4, 1.0, 1.05, .5, .45)])
RUN = dict(mood='sneaky', seed=9, volume=2.4, gain=[(0, 1), (2.16, 1), (2.20, 0, 'step'), (7.0, 0), (7.02, .5, 'step'), (8.35, .5), (8.38, 0, 'step')])
Z = lambda t, f, n, s, g=.5, r=3.2: [t, 'mumble', g, dict(f0=f, n=n, rate=r, seed=s, size=1.5)]
AUDIO = dict(
    music=[RUN],
    sfx=[[0.0, 'mumble', .6, dict(f0=560, n=9, rate=7, seed=3, up=True)], Z(0.0, 105, 5, 401, .8), Z(.25, 130, 5, 402, .55), Z(.9, 95, 4, 403, .6), [.02, 'boom', .7], [.5, 'boom', .6], [1.0, 'boom', .7], [1.5, 'boom', .8],
         [2.18, 'tick', .9], [2.20, 'boing', .5], [2.44, 'mumble', .62, dict(f0=340, n=5, rate=5.6, seed=405, size=.95, up=True)], [2.72, 'tick', .6],
         [4.10, 'mumble', .6, dict(f0=335, n=5, rate=5.6, seed=407, size=.95)], [4.95, 'tick', .5], [5.50, 'tick', .5], [5.72, 'mumble', .6, dict(f0=345, n=6, rate=6, seed=409, size=.95, up=True)], [6.05, 'tick', .5], [6.60, 'tick', .6],
         [7.08, 'pop', .45], [7.24, 'pop', .5], [7.40, 'pop', .55], Z(7.64, 250, 3, 411, .6, 4), Z(8.0, 120, 2, 412, .35),
         [8.44, 'mumble', .62, dict(f0=340, n=4, rate=5.4, seed=413, size=.95, up=True)], [8.90, 'powerdown', .5], [9.14, 'whoosh', .5], [9.18, 'pop', .6], [9.22, 'pop', .5], [9.26, 'pop', .5], [9.3, 'beep', .3],
         Z(9.45, 125, 4, 421, .5, 6.5), Z(9.55, 165, 4, 422, .4, 7), Z(9.75, 105, 3, 423, .45, 6)])
