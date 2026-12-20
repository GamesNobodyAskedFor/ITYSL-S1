"""A four-on-the-floor dance spot with a two-note sales pitch."""


def tug():
    # Each row is one sixteenth. Kick on channel 4 is the timing reference.
    # Leave it isolated on that channel so the playtest can sample DSP ENVX.
    # Chord root, short keyboard voicing, and the brass call or synth answer.
    chart = [
        (40, (55, 62), ((0, 71), (3, 76), (6, 74), (10, 71), (12, 67))),
        (45, (55, 61), ((0, 69), (3, 73), (6, 76), (9, 73), (14, 69))),
        (40, (55, 62), ((0, 71), (3, 76), (6, 74), (10, 71), (12, 67))),
        (38, (54, 60), ((0, 69), (3, 72), (6, 74), (9, 72), (11, 69), (14, 66))),
        (36, (55, 59), ((0, 67), (3, 72), (6, 71), (10, 67), (12, 64))),
        (45, (55, 61), ((0, 69), (3, 73), (6, 76), (9, 79), (14, 76))),
        (35, (57, 63), ((0, 71), (3, 75), (6, 78), (10, 75), (12, 71))),
        (40, (55, 62), ((0, 76), (3, 71), (6, 67), (8, 64))),
    ]
    events = []
    for bar, (root, chord, hook) in enumerate(chart):
        start = bar * 16
        for beat in range(4):
            row = start + beat * 4
            events.append((row, 4, 'kick', 60, 60 if beat == 0 else 55))
            if beat % 2:
                events.append((row, 3, 'snare', 60, 53))
            events.append((row + 2, 3, 'hat', 60, 24))

        # Popped octaves and a chromatic slide up to the next root.
        bass = [(0, root), (3, root+12), (6, root+7), (7, root+10),
                (8, root+12), (11, root+7), (14, root)]
        if bar % 2 and bar != 7:
            bass.append((15, chart[bar+1][0]-1))
        for row, note in bass:
            if bar != 7 or row < 11:
                events.append((start+row, 0, 'bass', note, 46 if row % 4 == 0 else 39))
        for row, note in hook:
            events.append((start+row, 1, 'lead' if bar % 2 else 'brass', note,
                           37 if row % 4 == 0 else 31))
        for row, note in ((2, chord[1]), (5, chord[0]), (10, chord[1]), (13, chord[0])):
            if bar != 7 or row < 10:
                events.append((start+row, 2, 'keys', note, 29))
        # A little echo to punctuate the slogan, then a drums-only break
        # on beat 32 so the next downbeat lands cleanly.
        if not bar % 2:
            events.append((start+15, 2, 'pluck', hook[-1][1], 25))
    return 'Pull It Together', 153, 8, sorted(events)


songs = {'tug': tug()}

effects = {
    'tug': [(153, .036, 1.15, .76), (326, .050, .81, .38), (582, .036, -.53, .24)],
    'clap': [(704, .012, -.5, 1.25), (496, .016, -.59, 1.12),
             (891, .014, -.61, 1.45), (374, .046, -.73, .89)],
    'flub': [(235, .048, -.26, .51), (164, .088, -.54, .75)],
}
