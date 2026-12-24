SPEC = dict(
    file='send-this-survived-family-christmas', label='SOCIAL BATTERY', label_size=86, nub=True, high_is_bad=False, seed=12,
    meter=[(0, 0, .01), (.35, 2.6, .20), (3.5, .7, .45), (4.75, .6, .70), (6.2, .7, .90), (7.45, .35, 1.0)],
    banners=[dict(t=(-.3, 3.0), text=['SEND THIS TO A FRIEND WHO', 'SURVIVED FAMILY CHRISTMAS'], y=560, size=57),
             dict(t=(3.45, 4.58), text=['+1 CAT'], y=560, size=84), dict(t=(4.72, 6.02), text=['+1 BLANKET'], y=560, size=84),
             dict(t=(6.12, 7.36), text=['NO SMALL TALK', 'FOR 24 HOURS'], y=560, size=76), dict(t=(8.0, 10.0), text=['YOU SURVIVED. NOW REST.'], y=500, size=60, fill=(.13, .65, .33))],
    touch=[dict(t=(-.2, 3.0), at=(845, 1215), r=118, label=['HOLD TO', 'CHARGE'])],
    zoom=[(0, 3.0, 1.0, 1.05, .5, .62), (3.0, 7.5, 1.05, 1.0, .5, .62), (7.5, 8.2, 1.0, 1.05, .45, .6), (8.2, 10, 1.05, 1.0, .45, .6)], shake=[(7.5, 7.85, 8)])
AUDIO = dict(
    music=[dict(mood='cozy', seed=11, volume=2.4, gain=[(0, .35), (2.9, .45), (3.1, 1), (10, 1)])],
    sfx=[[.1, 'powerdown', .22], [.15, 'mumble', .25, dict(f0=230, n=1, rate=1.3, seed=9)], [.4, 'heartbeat', .5], [1.3, 'heartbeat', .55], [2.1, 'heartbeat', .6], [.4, 'whoosh_up', .15], [2.95, 'ding', .7], [3.0, 'boing', .3], [3.5, 'pop', .5], [3.6, 'meow', .45],
         [4.0, 'purr', .6, {'dur': 5.8, 'loop': True}], [4.62, 'swoosh', .5, {'dur': .25}], [4.74, 'pop', .5], [5.0, 'mumble', .3, dict(f0=320, n=2, rate=4, seed=14)],
         [6.12, 'pop', .5], [6.5, 'mumble', .34, dict(f0=360, n=3, rate=5.5, seed=17, up=True)], [7.35, 'pop', .5], [7.5, 'sparkle', .7], [7.55, 'mumble', .4, dict(f0=430, n=3, rate=6, seed=23, up=True)], [8.0, 'ding', .4], [9.0, 'mumble', .22, dict(f0=250, n=1, rate=1.4, seed=5)]])
