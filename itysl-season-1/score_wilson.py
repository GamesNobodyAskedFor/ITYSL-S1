"""An eight-bar cocktail party shuffle for the wig hunt."""


def wilson():
    # A furtive chromatic horn figure over F minor. The piano stays out
    # of the way for a pair of low, octave-jumping chest thumps each bar.
    # Each entry is a root, a piano voicing and a horn or mallet phrase.
    chart = [
        (41, (56, 63), ((2, 72), (3, 73), (5, 72), (8, 68), (11, 65))),
        (41, (56, 62), ((2, 67), (5, 68), (7, 72), (10, 74), (14, 72))),
        (46, (61, 68), ((2, 77), (3, 78), (5, 77), (8, 73), (11, 70))),
        (36, (58, 64), ((0, 67), (3, 70), (6, 73), (10, 72), (12, 70), (15, 64))),
        (41, (56, 63), ((2, 72), (3, 73), (5, 72), (8, 68), (11, 65), (14, 67))),
        (38, (56, 60), ((0, 68), (3, 72), (6, 74), (10, 72), (12, 68))),
        (36, (58, 64), ((0, 67), (3, 70), (6, 73), (8, 76), (11, 73), (14, 70))),
        (41, (56, 62), ((0, 68), (3, 67), (6, 65), (11, 60), (14, 64))),
    ]
    events = []
    for bar, (root, chord, phrase) in enumerate(chart):
        start = 16 * bar
        # Two big steps, two little ones and a slide into the next root.
        fifth = root + (6 if bar == 5 else 7)
        approach = chart[(bar + 1) % len(chart)][0] - 1
        for row, note, level in ((0, root, 47), (2, root+12, 36), (6, fifth, 32),
                                 (8, root, 45), (10, root+12, 34), (15, approach, 28)):
            events.append((start + row, 0, 'bass', note, level))
        for row, note in phrase:
            voice = 'pluck' if bar in (1, 5) else 'brass'
            events.append((start + row, 1, voice, note, 43 if voice == 'pluck' else 32))
        for row in ((3, 10) if bar % 2 == 0 else (1, 7, 12)):
            events.append((start + row, 2, 'keys', chord[0], 24))
            events.append((start + row, 3, 'keys', chord[1], 22))
        if bar in (0, 2, 4):
            events.append((start + 13, 3, 'bell', phrase[4][1] + 12, 16))
        if bar in (3, 7):
            events.append((start + 9, 2, 'brass', root + 12, 24))
            events.append((start + 11, 2, 'brass', root + 7, 21))
        for row, voice, volume in ((0, 'kick', 37), (3, 'hat', 17), (4, 'snare', 24),
                                   (7, 'hat', 13), (8, 'kick', 35), (11, 'hat', 19),
                                   (12, 'snare', 28), (15, 'hat', 13)):
            events.append((start + row, 4, voice, 60, volume))
    return 'Undercover Comb-Over', 116, 8, sorted(events)


songs = {'wilson': wilson()}

effects = {
    # Springy pop, sour falling squawk and a double hollow thud.
    'pluckwig': [(264, .038, 1.95, .28), (790, .044, -.23, .14), (1047, .066, .04, .08)],
    'realhair': [(746, .044, -.30, .71), (510, .064, -.48, .54), (257, .094, -.63, .78)],
    'chestbeat': [(172, .026, -.46, .92), (98, .066, -.38, .38),
                  (186, .028, -.48, .88), (105, .094, -.54, .41)],
}
