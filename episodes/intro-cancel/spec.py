SPEC = dict(
    file='when-your-plans-get-cancelled-v2', label='HAPPINESS', high_is_bad=False, seed=7,
    meter=[(0, 0, .09), (0, .9, .04), (1.6, .8, .55), (2.4, 1.5, .78), (4.2, .3, 1.0), (8.1, .30, .0), (9.1, .8, .09)],
    bubbles=[dict(t=(-.3, 1.0), text=['DO I HAVE', 'TO GO?'], at=(800, 545), tail=(715, 775), size=70, rot=.03)],
    shake=[(4.55, 4.75, 7), (5.05, 5.25, 6), (5.5, 5.7, 6), (6.12, 6.32, 7), (6.55, 6.7, 5), (6.95, 7.1, 5), (8.13, 8.5, 12)],
    zoom=[(0, 1.6, 1.04, 1.0, .5, .6), (1.6, 4.18, 1.0, 1.05, .5, .6), (8.15, 10, 1.07, 1.04, .5, .6)])
AUDIO = dict(
    music=[dict(mood='night', seed=4, volume=1.3, gain=[(0, .7), (1.0, .7), (1.05, 0, 'step'), (8.7, 0), (9.0, .7), (10, .7)]),
           dict(mood='triumph', seed=5, volume=1.7, gain=[(0, 0), (4.15, 0), (4.2, 1, 'step'), (7.5, 1), (7.55, 0, 'step'), (10, 0)])],
    sfx=[[.02, 'mumble', .5, dict(f0=260, n=4, rate=5, seed=9, up=True)], [1.0, 'buzz', .6, {'dur': .3}], [1.03, 'ding', .7], [1.7, 'slide_up', .4], [2.4, 'pop', .4]] +
        [[t, 'tick', .8] for t in (3.0, 3.1, 3.2, 3.31, 3.42, 3.5)] + [[3.56, 'whoosh_up', .5], [3.75, 'mumble', .3, dict(f0=330, n=2, rate=4.5, seed=14)],
         [4.2, 'boom', .5], [4.22, 'sparkle', .6], [4.25, 'mumble', .5, dict(f0=450, n=3, rate=5, seed=17, up=True)], [4.55, 'boing', .35], [5.05, 'boing', .3], [5.5, 'boing', .3], [5.72, 'whoosh', .4], [6.12, 'boing', .35], [6.4, 'mumble', .42, dict(f0=430, n=4, rate=6, seed=23, up=True)],
         [7.55, 'buzz', .7, {'dur': .3}], [7.58, 'ding', .9], [8.13, 'powerdown', .5], [8.15, 'boom', .5], [9.0, 'mumble', .32, dict(f0=240, n=1, rate=1.3, seed=9)]])
