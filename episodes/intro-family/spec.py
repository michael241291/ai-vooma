SPEC = dict(
    file='introvert-at-family-christmas', label='SOCIAL BATTERY', label_size=86, nub=True, high_is_bad=False, seed=8,
    meter=[(0, 0, .74), (.15, .9, .55), (1.45, .9, .27), (2.85, .8, .08), (3.95, .3, .01), (4.75, 2.9, 1.0), (8.85, .30, .0)],
    bubbles=[dict(t=(-.3, 1.38), text=['SO... STILL', 'SINGLE?'], at=(400, 640), tail=(180, 850), size=82, rot=-.02),
             dict(t=(1.5, 2.72), text=['REMEMBER ME?'], at=(610, 590), tail=(900, 800), size=82, rot=.02),
             dict(t=(2.88, 4.6), text=['WHY ARE YOU', 'SO QUIET?'], at=(470, 610), tail=(210, 820), size=82),
             dict(t=(8.8, 10.0), text=['THERE YOU ARE!'], at=(560, 530), tail=(640, 720), size=86, rot=-.02)],
    shake=[(8.8, 9.3, 14)],
    zoom=[(0, 4.72, 1.0, 1.09, .48, .66), (4.72, 7.52, 1.0, 1.05, .5, .6), (9.1, 10, 1.0, 1.07, .45, .5)])
PARTY = dict(mood='hoedown', seed=6, volume=1.5, gain=[(0, .8), (4.7, .9), (4.72, 0, 'step'), (8.78, 0), (8.8, 1, 'step'), (10, 1)])
CALM = dict(mood='cozy', seed=3, volume=1.7, gain=[(0, 0), (4.72, 0), (4.9, 1), (8.0, 1), (8.4, 0), (10, 0)])
AUDIO = dict(
    music=[PARTY, CALM],
    sfx=[[.05, 'mumble', 0.53, dict(f0=290, n=5, rate=5.5, seed=2, size=1.05, up=True)], [1.28, 'whoosh', .5], [1.5, 'mumble', 0.59, dict(f0=135, n=4, rate=4.8, seed=5, size=1.25, up=True)],
         [2.55, 'boing', .5], [2.9, 'mumble', 0.50, dict(f0=295, n=6, rate=6, seed=11, size=1.05, up=True)], [3.35, 'mumble', .4, dict(f0=480, n=3, rate=7, seed=19, size=.85, up=True)], [3.05, 'pop', .4], [3.6, 'pop', .4], [3.95, 'powerdown', .4],
         [4.72, 'swoosh', .6, {'dur': .35}], [4.9, 'purr', .9, {'dur': 3.4, 'loop': True}], [5.4, 'rustle', .3, {'dur': .5}], [6.5, 'mumble', 0.25, dict(f0=300, n=2, rate=3, seed=14)], [7.65, 'sparkle', .5], [7.6, 'slide_up', .22],
         [8.15, 'tick', .8], [8.4, 'heartbeat', .8], [8.82, 'mumble', 0.62, dict(f0=310, n=4, rate=5.5, seed=21, size=1.05, up=True)], [9.1, 'mumble', 0.46, dict(f0=540, n=4, rate=8, seed=3, up=True)], [9.1, 'boing', .5]])
