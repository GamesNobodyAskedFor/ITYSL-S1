"""A little two-stroke surf tune for Biker Guy."""


def biker():
    # A minor, flat-II detour, then two bars of E7 to throttle into the loop.
    # Each line gives bass root, guitar double stop and the twangy hook.
    chart = [
        (45, (60, 64), ((0, 57), (2, 57), (3, 60), (6, 64), (8, 64), (9, 65), (11, 64))),
        (45, (60, 64), ((0, 60), (2, 59), (3, 57), (6, 52), (10, 55), (12, 56))),
        (46, (62, 65), ((0, 58), (2, 58), (3, 62), (6, 65), (8, 65), (9, 67), (11, 65))),
        (45, (60, 64), ((0, 64), (2, 60), (4, 57), (7, 52), (10, 57))),
        (38, (57, 65), ((0, 62), (2, 62), (3, 65), (6, 69), (8, 69), (9, 70), (11, 69))),
        (41, (57, 60), ((0, 65), (2, 64), (3, 60), (6, 57), (10, 60), (12, 62))),
        (40, (56, 62), ((0, 64), (2, 64), (4, 65), (6, 64), (8, 62), (10, 59), (12, 56))),
        (40, (56, 62), ((0, 52), (4, 52), (8, 52), (12, 54), (14, 55), (15, 56))),
    ]
    events = []
    for bar, (root, chord, riff) in enumerate(chart):
        start = 16 * bar
        for row, interval in ((0, 0), (3, 7), (6, 12), (8, 0), (12, 7)):
            events.append((start + row, 0, 'bass', root + interval, 40 if row % 8 == 0 else 32))
        for row, note in riff:
            events.append((start + row, 1, 'pluck', note, 49 if row % 2 == 0 else 39))
        for row in (2, 10):
            events.append((start + row, 2, 'keys', chord[0], 24))
            events.append((start + row, 3, 'keys', chord[1], 23))
        # The lead leaps into orbit, answered by high descending chimes.
        if bar in (0, 2, 4):
            events.append((start + 6, 3, 'lead', riff[3][1] + 12, 25))
            events.append((start + 13, 2, 'bell', chord[1] + 12, 25))
            events.append((start + 15, 3, 'bell', chord[0] + 12, 20))
        elif bar in (1, 3, 5):
            events.append((start + 7, 2, 'bell', chord[1] + 12, 22))
            events.append((start + 9, 3, 'bell', chord[0] + 12, 17))
        for row, drum, vol in ((0, 'kick', 41), (2, 'hat', 19), (4, 'snare', 39),
                               (8, 'kick', 39), (10, 'hat', 21), (12, 'snare', 40)):
            events.append((start + row, 4, drum, 60, vol))
        if bar in (3, 7):
            for row in (13, 14, 15):
                events.append((start + row, 4, 'snare', 60, 19 + (row - 13) * 9))
    return 'Motorbike From Mars', 138, 8, sorted(events)


songs = {'biker': biker()}

effects = {
    'ignition': [(106, .032, -.57, .94), (80, .042, .66, .86),
                 (108, .112, 1.45, .64), (240, .042, -.37, .48)],
    'discovery': [(659, .036, .02, .12), (988, .040, .01, .15),
                  (1245, .046, .02, .08), (1661, .104, .015, .1)],
}
