SPEC = dict(
    file='send-this-broke-after-christmas', label='BANK ACCOUNT', label_size=88, high_is_bad=False, seed=15, fmt='${:.2f}', max=212.0,
    meter=[(0, 0, .37 / 212), (3.1, 1.2, 1.0), (5.10, .35, 83 / 212), (5.95, .35, 23 / 212), (6.80, .35, .37 / 212)],
    banners=[dict(t=(-.3, 3.0), text=['SEND THIS TO A FRIEND WHO\'S', 'BROKE AFTER CHRISTMAS'], y=560, size=57), dict(t=(3.5, 4.9), text=['THANK YOU!!'], y=560, size=80, fill=(.13, .65, .33)),
             dict(t=(5.10, 5.90), text=['-$129  GIFTS'], y=560, size=78, fill=(.88, .15, .2)), dict(t=(5.95, 6.75), text=['-$60  PHONE BILL'], y=560, size=78, fill=(.88, .15, .2)),
             dict(t=(6.80, 7.75), text=['-$22.63  ???'], y=560, size=78, fill=(.88, .15, .2)), dict(t=(8.35, 10.0), text=['WORTH IT.'], y=560, size=92, fill=(.13, .65, .33))],
    touch=[dict(t=(-.2, 3.0), at=(850, 1330), r=122, label=['HOLD TO', 'DONATE'])],
    shake=[(5.1, 5.35, 8), (5.95, 6.2, 11), (6.8, 7.1, 14)], zoom=[(0, 3.0, 1.0, 1.05, .42, .62), (3.0, 5.1, 1.05, 1.0, .42, .62), (6.9, 8.2, 1.0, 1.07, .42, .58)])
AUDIO = dict(
    music=[dict(mood='playful', seed=14, volume=2.0, gain=[(0, .6), (3.0, .8), (5.05, .8), (5.1, 0, 'step'), (8.2, 0), (8.25, 1, 'step'), (10, 1)])],
    sfx=[[t, 'tick', .7] for t in (.08, .3, .52, .74, .96, 1.18)] + [[1.5, 'mumble', .35, dict(f0=240, n=2, rate=2.4, seed=9)], [2.95, 'ding', .6]] + [[3.1 + i * .11, 'ding', .16, {'rate': 1.5 + .05 * i}] for i in range(11)] +
        [[3.6, 'mumble', .45, dict(f0=400, n=3, rate=6, seed=17, up=True)], [5.10, 'cash', .8], [5.15, 'swoosh', .4, {'dur': .3}], [5.25, 'mumble', .35, dict(f0=330, n=1, rate=3, seed=6, up=True)], [5.95, 'cash', .8], [6.0, 'swoosh', .4, {'dur': .3}],
         [6.1, 'mumble', .4, dict(f0=390, n=1, rate=3, seed=8, up=True)], [6.80, 'cash', .9], [6.85, 'swoosh', .5, {'dur': .3}], [7.2, 'powerdown', .45], [8.25, 'pop', .6], [8.3, 'sparkle', .5], [8.7, 'crunch', .4], [9.0, 'mumble', .4, dict(f0=310, n=2, rate=4, seed=14)]])
