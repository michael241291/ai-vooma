SPEC = dict(
    file='introverts-at-every-wedding', label='SOCIAL BATTERY', label_size=86, nub=True, high_is_bad=False, seed=79,
    meter=[(0, 0, .60), (.15, .9, .43), (1.45, 1.0, .22), (2.84, .4, .09), (3.40, .3, .04), (3.96, .25, .01), (4.9, 2.2, 1.0), (8.0, .25, .40), (8.5, .6, .0)],
    bubbles=[dict(t=(-.3, 1.34), text=["YOU'RE NEXT!"], at=(480, 620), tail=(160, 880), size=104, rot=-.02),
             dict(t=(1.44, 2.72), text=['STILL SINGLE?'], at=(600, 600), tail=(900, 790), size=100, rot=.02),
             dict(t=(2.86, 4.50), text=['HEY! HEY! HEY!'], at=(540, 530), tail=(170, 850), size=100, rot=-.02),
             dict(t=(5.0, 7.4), text=['HERE FOR THE CAKE.'], at=(540, 590), tail=(560, 920), size=86),
             dict(t=(8.50, 10.3), text=["YOU'RE NEXT!"], at=(560, 545), tail=(960, 800), size=110, rot=.02)],
    shake=[(2.84, 3.0, 8), (3.40, 3.55, 8), (3.96, 4.1, 10), (8.0, 8.3, 14)],
    zoom=[(0, 2.80, 1.0, 1.06, .48, .64), (2.80, 4.64, 1.0, 1.05, .5, .60), (4.64, 7.56, 1.0, 1.06, .5, .64), (7.56, 10, 1.0, 1.05, .54, .60)])
CHAT = dict(mood='playful', seed=95, volume=1.3, gain=[(0, .9), (2.74, .9), (2.8, 0, 'step'), (10, 0)])
PARTY = dict(mood='hoedown', seed=21, volume=1.7, gain=[(0, 0), (2.80, 0), (2.84, 1, 'step'), (4.56, 1), (4.66, .08), (7.5, .05), (7.55, 0, 'step'), (10, 0)])
CALM = dict(mood='cozy', seed=61, volume=1.8, gain=[(0, 0), (4.6, 0), (4.9, 1), (7.5, 1), (7.58, 0, 'step'), (10, 0)])
AUDIO = dict(
    music=[CHAT, PARTY, CALM],
    sfx=[[.03, 'sparkle', .45], [.05, 'mumble', .60, dict(f0=330, n=4, rate=5.2, seed=181, size=1.1, up=True)], [.36, 'boing', .25], [1.44, 'mumble', .56, dict(f0=150, n=4, rate=5.2, seed=183, size=1.2, up=True)], [2.0, 'powerdown', .35],
         [2.82, 'boom', .5], [2.88, 'mumble', .55, dict(f0=170, n=2, rate=5, seed=185, size=1.2, up=True)], [2.88, 'whoosh', .5], [3.34, 'thud', .6], [3.42, 'mumble', .55, dict(f0=190, n=2, rate=5, seed=186, size=1.2, up=True)], [3.42, 'whoosh', .5], [3.90, 'thud', .6], [3.98, 'mumble', .6, dict(f0=540, n=4, rate=8, seed=3, up=True)], [3.98, 'whoosh', .6], [4.50, 'swoosh', .5, {'dur': .3}],
         [5.29, 'crunch', .5], [5.99, 'crunch', .5], [6.69, 'crunch', .5], [5.4, 'mumble', .32, dict(f0=300, n=2, rate=4, seed=187)], [6.1, 'mumble', .32, dict(f0=310, n=2, rate=4, seed=188)], [7.0, 'ding', .6],
         [7.56, 'swoosh', .7, {'dur': .4}], [8.0, 'thud', 1.0], [8.02, 'boing', .7], [8.12, 'mumble', .4, dict(f0=520, n=2, rate=8, seed=4, up=True)], [8.50, 'pop', .8], [8.54, 'mumble', .62, dict(f0=380, n=4, rate=5.2, seed=189, size=.95, up=True)], [8.7, 'powerdown', .55], [9.3, 'heartbeat', .5]])
