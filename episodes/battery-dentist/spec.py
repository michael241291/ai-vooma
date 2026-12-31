SPEC = dict(
    file='introverts-at-the-dentist', label='SOCIAL BATTERY', label_size=86, nub=True, high_is_bad=False, seed=73,
    meter=[(0, 0, .60), (.15, .9, .43), (1.45, 1.0, .21), (2.82, .6, .05), (3.60, .25, .01), (4.9, 1.9, 1.0), (8.16, .45, .0)],
    bubbles=[dict(t=(-.3, 1.36), text=['SO, ANY', 'BIG PLANS?'], at=(450, 640), tail=(140, 930), size=92, rot=-.02),
             dict(t=(1.46, 2.72), text=["AND HOW'S", 'WORK?'], at=(610, 640), tail=(900, 890), size=92, rot=.02),
             dict(t=(2.84, 4.06), text=['TELL ME', 'EVERYTHING!'], at=(460, 640), tail=(140, 930), size=92, rot=-.02),
             dict(t=(4.95, 6.35), text=['NO QUESTIONS.'], at=(540, 600), tail=(540, 750), size=94),
             dict(t=(6.62, 8.06), text=['DINNER AT MY PLACE?'], at=(540, 640), tail=(230, 466), size=76, rot=-.01),
             dict(t=(8.20, 10.0), text=['YOU NODDED!', 'SEE YOU AT 7!'], at=(480, 630), tail=(140, 930), size=88, rot=-.02)],
    shake=[(3.6, 4.05, 6), (4.12, 4.25, 5), (8.12, 8.4, 11)],
    zoom=[(0, 2.80, 1.0, 1.06, .48, .64), (2.80, 4.60, 1.0, 1.07, .5, .64), (4.60, 8.12, 1.0, 1.06, .5, .62), (8.12, 10, 1.0, 1.07, .48, .64)])
CHAT = dict(mood='playful', seed=91, volume=1.4, gain=[(0, .9), (3.56, .9), (3.62, 0, 'step'), (10, 0)])
CALM = dict(mood='cozy', seed=52, volume=1.9, gain=[(0, 0), (4.4, 0), (4.7, 1), (8.06, 1), (8.10, 0, 'step'), (10, 0)])
AUDIO = dict(
    music=[CHAT, CALM],
    sfx=[[.05, 'mumble', .58, dict(f0=145, n=5, rate=5.6, seed=161, size=1.25, up=True)], [.7, 'slurp', .35], [1.48, 'mumble', .56, dict(f0=310, n=5, rate=5.8, seed=163, size=1.0, up=True)], [2.1, 'mumble', .34, dict(f0=260, n=2, rate=4, seed=5)],
         [2.82, 'buzz', .30, {'dur': 1.2}], [2.88, 'mumble', .58, dict(f0=145, n=6, rate=6.0, seed=165, size=1.25, up=True)], [3.62, 'mumble', .5, dict(f0=540, n=4, rate=8, seed=3, up=True)], [3.7, 'powerdown', .35], [4.10, 'pop', .8], [4.2, 'swoosh', .5, {'dur': .5}],
         [4.62, 'sparkle', .6], [5.0, 'mumble', .34, dict(f0=300, n=4, rate=3.8, seed=167)], [5.8, 'purr', .3, {'dur': 1.0}], [6.6, 'ding', .6], [6.66, 'mumble', .34, dict(f0=145, n=6, rate=5.4, seed=169, size=1.25, up=True)], [7.24, 'mumble', .4, dict(f0=300, n=2, rate=4.5, seed=171)],
         [8.10, 'whoosh', .5], [8.14, 'boom', .6], [8.24, 'mumble', .62, dict(f0=145, n=7, rate=6.0, seed=173, size=1.25, up=True)], [8.5, 'powerdown', .5], [9.3, 'heartbeat', .6]])
