SPEC = dict(
    file='save-pip-from-small-talk', seed=21,
    meter=None,
    banners=[dict(t=(-.3, 2.92), text=['SAVE PIP FROM', 'SMALL TALK!'], y=185, size=82), dict(t=(8.35, 11.0), text=["CAN'T HEAR YOU"], y=300, size=92, fill=(.13, .65, .33))],
    touch=[dict(t=(1.0, 2.92), at=(850, 985), r=122, label=['HOLD', 'HERE!'])],
    shake=[(.62, .85, 9), (1.80, 2.05, 11), (3.75, 3.9, 5), (4.55, 4.7, 5), (5.35, 5.5, 5), (6.76, 7.4, 26)],
    zoom=[(0, 2.9, 1.0, 1.04, .5, .72), (2.9, 6.1, 1.04, 1.0, .5, .72)])
AUDIO = dict(
    music=[dict(mood='playful', seed=8, volume=2.0, gain=[(0, .8), (6.1, .8), (6.15, 0, 'step'), (8.0, 0), (8.05, 1.15, 'step'), (11, 1.15)])],
    sfx=[[.05, 'mumble', .4, dict(f0=300, n=3, rate=6, seed=2, up=True)], [.60, 'boing', .5], [.62, 'thud', .6], [1.35, 'mumble', .4, dict(f0=160, n=2, rate=5, seed=5, size=1.2, up=True)], [1.78, 'boing', .5], [1.80, 'thud', .7],
         [1.05, 'whoosh_up', .2], [2.93, 'ding', .6], [2.96, 'swoosh', .6, {'dur': .3}], [3.0, 'pop', .6], [3.45, 'mumble', .35, dict(f0=290, n=3, rate=6, seed=11, up=True)], [3.75, 'boing', .45], [4.3, 'mumble', .35, dict(f0=170, n=3, rate=6, seed=31, size=1.2, up=True)], [4.55, 'boing', .45],
         [5.1, 'mumble', .35, dict(f0=250, n=3, rate=6, seed=19, up=True)], [5.35, 'boing', .45], [6.12, 'slide_down', .5], [6.2, 'mumble', .5, dict(f0=115, n=5, rate=8, seed=12, size=1.35, up=True)], [6.76, 'boom', 1.0], [6.78, 'crunch', .6], [7.3, 'tick', .6], [7.6, 'tick', .6], [8.02, 'pop', .7], [8.1, 'sparkle', .5], [9.3, 'mumble', .3, dict(f0=320, n=3, rate=4, seed=14)]])
