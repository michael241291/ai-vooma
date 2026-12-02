"""Episode folders, engine configs and narration scripts for the 5-8 Dec narrated 3D batch.
Run from the repo root: python3 episodes/setup_dec5.py"""
import json, os, shutil

STYLE = ("Say this like a playful, slightly sarcastic American guy in his early thirties narrating a viral Short game, "
         "natural and fast")
WYR = "Say this like an energetic young American guy hosting a viral would-you-rather Short, punchy and a little smug"


def ep(i):
    os.makedirs(f'episodes/{i}/vo', exist_ok=True); return f'episodes/{i}'


def cp(src, dst):
    shutil.copy(src, dst)
    if os.path.exists(src + '.json'):
        shutil.copy(src + '.json', dst + '.json')


def vo(d, lines, style=STYLE):
    json.dump({"voice": "Puck", "style": style, "lines": lines}, open(f'{d}/vo.json', 'w'), indent=1)


def cup(i, seed, cols, prize, prize_cup, bg, lines):
    d = ep(i); cp('episodes/ring-shuffle-3d/wood.jpg', d + '/wood.jpg'); cp(bg, d + '/bg.mp4')
    json.dump({'fps': 25, 'dur': 20.8, 'seed': seed, 'cup_colors': cols, 'prize': prize, 'prize_cup': prize_cup, 'wood': d + '/wood.jpg',
               'drop': [2.2, 3.4], 'swaps_from': 3.6, 'swaps_to': 11.6, 'd0': 0.7, 'd1': 0.32, 'reveal_t': 16.0,
               'out_dir': f'/tmp/claude-0/r/{i}', 'res_pct': 50, 'samples': 12}, open(d + '/shell.json', 'w'))
    vo(d, lines)


def penny(i, cash_value, last_day, bg, lines):
    d = ep(i); cp('episodes/penny-vs-million-3d/marble.jpg', d + '/marble.jpg'); cp(bg, d + '/bg.mp4')
    json.dump({'fps': 25, 'dur': 28.0, 'cash_value': cash_value, 'last_day': last_day, 'table': d + '/marble.jpg',
               'out_dir': f'/tmp/claude-0/r/{i}', 'res_pct': 50, 'samples': 10, 'day_keys': [[0, 1]]}, open(d + '/penny.json', 'w'))
    vo(d, lines, WYR)


def mem(i, seed, cols, new, changed, bg, lines, style='gift'):
    d = ep(i); cp('episodes/gift-memory-3d/wood.jpg', d + '/wood.jpg'); cp(bg, d + '/bg.mp4')
    json.dump({'fps': 25, 'dur': 14.5, 'seed': seed, 'style': style, 'colors': cols, 'changed': changed, 'new_color': new,
               'table': d + '/wood.jpg', 't_dark0': 4.4, 't_dark1': 5.6, 'reveal_t': 12.0,
               'out_dir': f'/tmp/claude-0/r/{i}', 'res_pct': 50, 'samples': 10}, open(d + '/memory.json', 'w'))
    vo(d, lines)


def race(i, seed, marbles, rails, bg, lines):
    d = ep(i); cp('episodes/marble-race-3d/wood.jpg', d + '/wood.jpg'); cp(bg, d + '/bg.mp4')
    json.dump({'fps': 25, 'dur': 22.0, 'seed': seed, 'gate_t': 6.5, 'marbles': [{'name': n, 'color': c} for n, c in marbles],
               'rail_colors': rails, 'ramps': 7, 'tilt': 21, 'ramp_len': 3.0, 'ramp_gap': 1.5, 'radius': 0.27, 'cam_dist': 12.0,
               'wood': d + '/wood.jpg', 'out_dir': f'/tmp/claude-0/r/{i}', 'res_pct': 50, 'samples': 10}, open(d + '/race.json', 'w'))
    vo(d, lines)


def odd(i, seed, otype, icing, bg, lines):
    d = ep(i); cp('episodes/donut-no-hole-3d/marble.jpg', d + '/marble.jpg'); cp(bg, d + '/bg.mp4')
    json.dump({'fps': 25, 'dur': 14.0, 'seed': seed, 'cols': 4, 'rows': 7, 'odd': -1, 'odd_type': otype, 'mix_icing': True, 'icing': icing,
               'counter': d + '/marble.jpg', 'reveal_t': 10.0, 'cam': [0, -7.0, 12.8], 'out_dir': f'/tmp/claude-0/r/{i}',
               'res_pct': 50, 'samples': 10, 'lens': 30}, open(d + '/odd.json', 'w'))
    vo(d, lines)


BG = {k: f'episodes/{v}/bg.mp4' for k, v in dict(kitchen='donut-no-sprinkles-3d', citynight='penny-vs-million-3d',
      office='bills-race-3d', citylights='holiday-race-3d', citymorning='late-keys-3d', xmas='gift-memory-2-3d',
      cozy='last-dollar-3d', bakery='donut-hole-2-3d').items()}

if __name__ == '__main__':
    # 5 Dec 07:00  cup game, last quarter for laundry (answer said in "r" is checked against the render before posting)
    cup('laundry-quarter-3d', 301, ['#3A86FF', '#FFBE0B', '#FB5607'], 'coin', 1, BG['kitchen'], {
        "l1": "This is my last quarter for laundry. It's under this cup.", "l2": "Eyes on it.", "l3": "Faster... faster...",
        "l4": "Okay, stop.", "l5": "Which cup? Comment one, two, or three. Three seconds.", "r": "Number three! Did you get it?",
        "l7": "...and I'm out of clean socks."})
    # 5 Dec 19:00  would you rather: $5M now vs a penny doubled for 30 days (penny wins by $368,709.12)
    penny('penny-5m-3d', 5_000_000, 30, BG['citynight'], {
        "a": "Would you rather get five million dollars, right now...",
        "b": "or one penny that doubles every day, for thirty days?",
        "c": "Comment A or B. Quick.",
        "d20": "Day twenty. Five thousand bucks.",
        "d29": "Day twenty-nine. Two point six eight million. Still losing...",
        "d30": "Day thirty.",
        "end": "Five point three seven million. The penny wins by three hundred sixty-eight grand. Did you pick right?"})
    # 6 Dec 07:00  memory test, office Secret Santa (box 5 changes)
    mem('secret-santa-memory-3d', 117, ['#C1121F', '#2A9D8F', '#FFB703', '#3A0CA3', '#F1FAEE', '#FB8500'], '#00B4D8', 4, BG['office'], {
        "g1": "Office Secret Santa. Memorize the gifts. Four seconds.", "g2": "Lights out.",
        "g3": "One gift changed. Which number? Comment one to six.", "g4": "Number five! Who took the good one?"})
    # 6 Dec 19:00  cup game, car keys on date night
    cup('date-night-keys-3d', 404, ['#7B2CBF', '#F72585', '#4CC9F0'], 'keys', 0, BG['citylights'], {
        "l1": "Date night. The babysitter's here. My car keys are under this cup.", "l2": "Eyes on it.", "l3": "Faster... faster...",
        "l4": "Okay, stop.", "l5": "Which cup? Comment one, two, or three. Three seconds.", "r": "Number two! Did you get it?",
        "l7": "...we're ordering pizza instead."})
    # 7 Dec 07:00  would you rather: $1,000 a day for a year ($365,000) vs a penny doubled for 25 days ($167,772.16)
    penny('thousand-a-day-3d', 365_000, 25, BG['citymorning'], {
        "a": "Would you rather get a thousand dollars a day, for a whole year...",
        "b": "or one penny that doubles every day, for twenty-five days?",
        "c": "Comment A or B. Quick.",
        "d20": "Day twenty. Five thousand bucks.",
        "d24": "Day twenty-four. Eighty-three thousand...",
        "d25": "Day twenty-five.",
        "end": "A hundred sixty-seven thousand. The thousand a day wins. Three hundred sixty-five K. Gotcha."})
    # 7 Dec 19:00  marble race, who falls asleep first after Christmas dinner (winner is picked by physics, "m4" is checked)
    race('sleepy-race-3d', 71, [('DAD', '#2F7BFF'), ('GRANDPA', '#FF9500'), ('UNCLE', '#34C759'), ('THE DOG', '#FF3B30')],
         ['#FFFFFF', '#FFE08A', '#9EE6FF', '#FF9EC4'], BG['xmas'], {
        "m1": "Christmas dinner is over. Who falls asleep on the couch first?", "m2": "Comment your pick. Three, two, one...",
        "m3": "Go!", "m4": "Grandpa! Out cold. Did you call it?"})
    # 8 Dec 07:00  memory test, packages on the porch (box 3 changes)
    mem('porch-package-memory-3d', 131, ['#E63946', '#2A9D8F', '#FFB703', '#3A86FF', '#9D4EDD', '#F4F1EA'], '#06D6A0', 2, BG['cozy'], {
        "g1": "Six packages on my porch. Memorize them. Four seconds.", "g2": "Lights out.",
        "g3": "A porch pirate swapped one. Which number? Comment one to six.", "g4": "Number three! Check the doorbell cam."},
        style='package')
    # 8 Dec 19:00  odd one out, office donut box
    odd('office-donut-3d', 55, 'nohole', ['#FF7FAF', '#6B3E26', '#FFD166'], BG['bakery'], {
        "o1": "Somebody brought donuts to the office. One has no hole. Seven seconds. Go.", "o2": "Time's up.",
        "o3": "There it is. Faster than your boss?"})
    print('ok')
