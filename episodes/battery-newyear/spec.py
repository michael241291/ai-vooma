SPEC = dict(
    file='introvert-new-years-eve', label='SOCIAL BATTERY', label_size=86, nub=True, high_is_bad=False, seed=21,
    meter=[(0, 0, .72), (.15, .9, .52), (1.45, 1.1, .26), (2.80, .7, .10), (3.72, .3, .01), (4.65, 2.4, 1.0), (7.36, .25, .86), (7.82, .25, .70), (8.42, .3, .35), (8.82, .30, .0)],
    bubbles=[dict(t=(-.3, 1.36), text=["WHAT'S YOUR", 'RESOLUTION?'], at=(420, 625), tail=(170, 860), size=82, rot=-.02),
             dict(t=(1.45, 2.68), text=["LET'S DANCE!"], at=(620, 600), tail=(930, 800), size=88, rot=.02),
             dict(t=(2.84, 4.6), text=['ONLY 3 MORE', 'HOURS!'], at=(560, 600), tail=(860, 800), size=86),
             dict(t=(5.05, 6.9), text=['HAPPY NEW YEAR', 'TO ME.'], at=(540, 590), tail=(590, 800), size=76),
             dict(t=(8.55, 10.0), text=['WE BROUGHT', 'THE PARTY!'], at=(540, 572), tail=(235, 850), size=80, rot=-.02)],
    shake=[(3.72, 4.0, 9), (7.36, 7.6, 14), (7.82, 8.0, 10), (8.82, 9.3, 14)],
    zoom=[(0, 4.6, 1.0, 1.08, .48, .66), (4.6, 7.36, 1.0, 1.06, .5, .58), (8.82, 10, 1.0, 1.05, .5, .6)])
PARTY = dict(mood='hoedown', seed=11, volume=1.5, gain=[(0, .8), (4.55, .9), (4.6, 0, 'step'), (8.55, 0), (8.58, 1, 'step'), (10, 1)])
CALM = dict(mood='cozy', seed=8, volume=1.7, gain=[(0, 0), (4.6, 0), (4.8, 1), (7.2, 1), (7.34, 0), (10, 0)])
AUDIO = dict(
    music=[PARTY, CALM],
    sfx=[[.0, 'slide_up', .35], [.08, 'mumble', .53, dict(f0=310, n=5, rate=5.5, seed=31, size=1.05, up=True)], [1.42, 'whoosh', .5], [1.5, 'mumble', .59, dict(f0=140, n=3, rate=4.8, seed=33, size=1.25, up=True)]] +
        [[1.74 + .26 * i, 'pop', .3] for i in range(4)] + [[2.0, 'slide_up', .3],
         [2.82, 'boing', .5], [2.88, 'mumble', .5, dict(f0=480, n=5, rate=6.5, seed=35, size=.85, up=True)], [3.72, 'mumble', .5, dict(f0=540, n=4, rate=8, seed=3, up=True)], [3.74, 'slide_up', .35], [3.95, 'powerdown', .4],
         [4.6, 'swoosh', .6, {'dur': .35}], [4.75, 'rustle', .35, {'dur': .5}], [5.15, 'mumble', .32, dict(f0=300, n=5, rate=4.6, seed=37)], [6.4, 'sparkle', .3], [6.2, 'purr', .3, {'dur': 1.0}],
         [7.2, 'tick', .8], [7.36, 'boom', .95], [7.42, 'sparkle', .4], [7.82, 'boom', .8], [8.30, 'boom', .6], [8.38, 'boing', .5], [8.56, 'boing', .5], [8.64, 'slide_up', .4],
         [8.60, 'mumble', .6, dict(f0=310, n=5, rate=6, seed=39, size=1.05, up=True)], [8.85, 'mumble', .5, dict(f0=540, n=4, rate=8, seed=3, up=True)], [8.85, 'boom', .5], [9.4, 'boom', .45]])
