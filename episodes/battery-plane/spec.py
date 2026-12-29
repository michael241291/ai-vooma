SPEC = dict(
    file='introverts-in-the-middle-seat', label='SOCIAL BATTERY', label_size=86, nub=True, high_is_bad=False, seed=37,
    meter=[(0, 0, .61), (.15, .9, .45), (1.45, 1.0, .22), (2.85, .6, .08), (3.78, .3, .01), (5.0, 2.0, 1.0), (8.62, .45, .0)],
    bubbles=[dict(t=(-.3, 1.36), text=['FIRST TIME', 'FLYING?'], at=(450, 620), tail=(190, 900), size=88, rot=-.02),
             dict(t=(1.45, 2.72), text=['I TALK WHEN', "I'M NERVOUS!"], at=(600, 610), tail=(880, 850), size=82, rot=.02),
             dict(t=(2.86, 4.62), text=['MEET MY', '9 GRANDKIDS!'], at=(470, 610), tail=(190, 900), size=86, rot=-.02),
             dict(t=(5.10, 6.85), text=['WAKE ME UP', 'WHEN WE LAND.'], at=(540, 610), tail=(545, 890), size=80),
             dict(t=(7.55, 8.42), text=['ARE WE THERE?'], at=(540, 580), tail=(545, 850), size=90),
             dict(t=(8.55, 10.0), text=["WE HAVEN'T", 'TAKEN OFF YET!'], at=(500, 600), tail=(190, 900), size=84, rot=-.02)],
    shake=[(3.78, 4.05, 9), (9.0, 9.3, 14)],
    zoom=[(0, 4.64, 1.0, 1.07, .48, .66), (4.64, 7.28, 1.0, 1.06, .5, .66), (9.0, 10, 1.0, 1.07, .5, .66)])
CHAT = dict(mood='playful', seed=41, volume=1.4, gain=[(0, .9), (3.74, .9), (3.78, 0, 'step'), (10, 0)])
CALM = dict(mood='cozy', seed=14, volume=1.8, gain=[(0, 0), (4.9, 0), (5.1, 1), (8.5, 1), (8.55, 0, 'step'), (10, 0)])
AUDIO = dict(
    music=[CHAT, CALM],
    sfx=[[.05, 'mumble', .56, dict(f0=290, n=5, rate=5.4, seed=81, size=1.05, up=True)], [1.40, 'swoosh', .35, {'dur': .3}], [1.50, 'mumble', .58, dict(f0=150, n=7, rate=7.0, seed=83, size=1.2, up=True)], [2.80, 'boing', .45],
         [2.92, 'mumble', .56, dict(f0=290, n=6, rate=6.0, seed=85, size=1.05, up=True)], [3.78, 'mumble', .5, dict(f0=540, n=4, rate=8, seed=3, up=True)], [3.95, 'powerdown', .4],
         [4.66, 'swoosh', .5, {'dur': .3}], [4.88, 'pop', .6], [5.2, 'mumble', .30, dict(f0=300, n=6, rate=4.6, seed=87)], [6.2, 'purr', .35, {'dur': 1.0}],
         [7.24, 'ding', .9], [7.34, 'whoosh', .35], [7.58, 'mumble', .5, dict(f0=330, n=3, rate=5.0, seed=89, up=True)], [7.6, 'sparkle', .35],
         [8.60, 'mumble', .6, dict(f0=290, n=6, rate=6.0, seed=91, size=1.05, up=True)], [8.64, 'mumble', .5, dict(f0=150, n=6, rate=6.0, seed=93, size=1.2, up=True)], [9.0, 'boom', .7], [9.05, 'powerdown', .55], [9.6, 'heartbeat', .5]])
