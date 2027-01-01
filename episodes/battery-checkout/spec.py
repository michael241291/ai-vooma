SPEC = dict(
    file='introverts-at-the-self-checkout', label='SOCIAL BATTERY', label_size=86, nub=True, high_is_bad=False, seed=83,
    meter=[(0, 0, .60), (.15, .9, .43), (1.45, 1.0, .21), (2.82, .5, .05), (3.50, .25, .01), (4.9, 2.2, 1.0), (7.92, .5, .45), (8.60, .7, .0)],
    bubbles=[dict(t=(-.3, 1.34), text=['FIND EVERYTHING', 'OK?'], at=(520, 565), tail=(170, 800), size=88, rot=-.02),
             dict(t=(1.44, 2.72), text=["OOH, WHAT'S", 'FOR DINNER?'], at=(580, 575), tail=(985, 850), size=90, rot=.02),
             dict(t=(2.84, 4.10), text=['PHONE NUMBER?'], at=(510, 560), tail=(210, 730), size=100, rot=-.02),
             dict(t=(5.0, 7.2), text=['FINALLY. A ROBOT.'], at=(560, 590), tail=(720, 900), size=88),
             dict(t=(7.94, 8.66), text=['UNEXPECTED ITEM!'], at=(540, 590), tail=(250, 735), size=90, rot=-.01, fill=(.90, .10, .14), ink=(1, 1, 1)),
             dict(t=(8.74, 10.3), text=['NEED SOME HELP?'], at=(570, 560), tail=(1030, 800), size=92, rot=.01)],
    shake=[(3.50, 4.1, 6), (7.88, 8.3, 14)],
    zoom=[(0, 2.80, 1.0, 1.06, .48, .64), (2.80, 4.60, 1.0, 1.07, .45, .64), (4.60, 7.88, 1.0, 1.06, .5, .62), (7.88, 10, 1.0, 1.06, .55, .62)])
CHAT = dict(mood='playful', seed=99, volume=1.4, gain=[(0, .9), (3.46, .9), (3.52, 0, 'step'), (10, 0)])
CALM = dict(mood='cozy', seed=66, volume=1.9, gain=[(0, 0), (4.5, 0), (4.8, 1), (7.84, 1), (7.88, 0, 'step'), (10, 0)])
AUDIO = dict(
    music=[CHAT, CALM],
    sfx=[[.04, 'beep', .4], [.06, 'mumble', .58, dict(f0=300, n=6, rate=5.8, seed=191, size=1.05, up=True)], [.9, 'beep', .3], [1.46, 'mumble', .56, dict(f0=230, n=6, rate=5.6, seed=193, size=1.1, up=True)], [2.1, 'powerdown', .3], [2.3, 'beep', .3],
         [2.86, 'mumble', .60, dict(f0=310, n=5, rate=5.8, seed=195, size=1.05, up=True)], [3.52, 'mumble', .5, dict(f0=540, n=4, rate=8, seed=3, up=True)], [3.56, 'powerdown', .35], [4.28, 'swoosh', .7, {'dur': .35}],
         [4.62, 'sparkle', .5], [5.22, 'beep', .6], [5.05, 'mumble', .34, dict(f0=300, n=5, rate=4.2, seed=197)], [5.97, 'beep', .6], [6.72, 'beep', .6], [7.0, 'purr', .3, {'dur': .7}], [7.1, 'ding', .5],
         [7.86, 'boom', .7], [7.90, 'buzz', .55, {'dur': .45}], [8.0, 'mumble', .5, dict(f0=540, n=4, rate=8, seed=3, up=True)], [8.47, 'buzz', .45, {'dur': .35}], [8.26, 'pop', .6], [8.34, 'pop', .6], [8.46, 'pop', .7], [8.78, 'mumble', .62, dict(f0=300, n=4, rate=5.4, seed=199, size=1.05, up=True)], [9.06, 'buzz', .35, {'dur': .3}], [9.3, 'powerdown', .5]])
