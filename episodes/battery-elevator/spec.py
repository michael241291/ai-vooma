SPEC = dict(
    file='introverts-in-every-elevator', label='SOCIAL BATTERY', label_size=86, nub=True, high_is_bad=False, seed=23,
    meter=[(0, 0, .58), (.15, .9, .42), (1.75, .7, .20), (3.12, .5, .08), (3.80, .3, .01), (5.10, 2.1, 1.0), (7.98, .5, .0)],
    bubbles=[dict(t=(-.3, 1.28), text=['CRAZY WEATHER,', 'HUH?'], at=(470, 640), tail=(190, 880), size=82, rot=-.02),
             dict(t=(1.60, 2.86), text=['ROOM FOR', 'ONE MORE?'], at=(620, 620), tail=(900, 850), size=84, rot=.02),
             dict(t=(3.14, 4.6), text=["GUESS WE'RE", 'STUCK!'], at=(450, 640), tail=(190, 880), size=88, rot=-.02),
             dict(t=(5.35, 7.05), text=['BLAH BLAH BLAH'], at=(420, 700), tail=(110, 900), size=62, fill=(.80, .82, .88), ink=(.45, .47, .55)),
             dict(t=(7.98, 10.0), text=["IT'S NOT", 'PLUGGED IN.'], at=(500, 620), tail=(260, 880), size=88, rot=-.02)],
    shake=[(1.86, 2.1, 7), (2.92, 3.3, 22), (3.80, 4.05, 9)],
    zoom=[(0, 2.88, 1.0, 1.06, .48, .64), (2.88, 4.6, 1.02, 1.09, .48, .64), (4.6, 7.4, 1.0, 1.06, .5, .64), (8.85, 10, 1.0, 1.08, .92, .66)])
LIFT = dict(mood='cozy', seed=17, volume=1.2, gain=[(0, .9), (2.88, .9), (2.92, 0, 'step'), (10, 0)])
CALM = dict(mood='playful', seed=9, volume=1.9, gain=[(0, 0), (5.02, 0), (5.06, 1, 'step'), (7.36, 1), (7.40, 0, 'step'), (10, 0)])
AUDIO = dict(
    music=[LIFT, CALM],
    sfx=[[.06, 'mumble', .56, dict(f0=150, n=5, rate=5.2, seed=41, size=1.2, up=True)], [1.28, 'ding', .7], [1.32, 'swoosh', .3, {'dur': .3}], [1.62, 'mumble', .53, dict(f0=300, n=4, rate=5.5, seed=43, size=1.05, up=True)], [1.86, 'boing', .5], [2.10, 'swoosh', .25, {'dur': .3}],
         [2.90, 'boom', .9], [2.94, 'powerdown', .7], [3.18, 'mumble', .59, dict(f0=150, n=4, rate=5.0, seed=45, size=1.2, up=True)], [3.82, 'mumble', .5, dict(f0=540, n=4, rate=8, seed=3, up=True)],
         [4.62, 'whoosh', .4], [5.06, 'pop', .7], [5.3, 'mumble', .10, dict(f0=150, n=7, rate=4.6, seed=47, size=1.2)], [5.6, 'mumble', .08, dict(f0=300, n=6, rate=4.6, seed=49, size=1.05)],
         [7.40, 'tick', .8], [7.55, 'whoosh', .35], [8.00, 'mumble', .59, dict(f0=150, n=5, rate=4.6, seed=51, size=1.2, up=True)], [8.12, 'powerdown', .45], [8.95, 'heartbeat', .7], [9.5, 'tick', .5]])
