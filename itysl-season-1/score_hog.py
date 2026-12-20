"""Five-voice county fair two-step for the eating contest."""


def hog():
    # Alternating upright bass, an offbeat mandolin chop, and a banjo
    # picking out the tune. The fairground horn takes the second strain.
    tonic = (43, 38, 59, 62)
    fourth = (36, 43, 60, 64)
    fifth = (38, 45, 60, 66)
    chart = [
        (tonic,  ((0, 67), (2, 71), (3, 74), (6, 71), (8, 67), (10, 69), (12, 71), (14, 67))),
        (fourth, ((0, 72), (3, 76), (6, 72), (8, 67), (10, 64), (12, 67))),
        (tonic,  ((0, 67), (2, 71), (3, 74), (6, 71), (8, 67), (10, 69), (12, 71), (14, 74))),
        (fifth,  ((0, 69), (3, 66), (6, 62), (8, 69), (12, 66), (14, 65), (15, 66))),
        (tonic,  ((0, 67), (3, 71), (6, 74), (8, 79), (12, 74), (14, 71))),
        (fourth, ((0, 72), (3, 76), (6, 79), (8, 76), (10, 74), (12, 72), (14, 67))),
        (fifth,  ((0, 69), (2, 72), (3, 74), (6, 78), (8, 74), (10, 72), (12, 69), (14, 66))),
        (tonic,  ((0, 67), (2, 71), (3, 74), (6, 71), (8, 67), (12, 62), (14, 64), (15, 66))),
    ]
    events = []
    for bar, ((root, bottom, third, top), tune) in enumerate(chart):
        start = 16 * bar
        for beat, note in enumerate((root, bottom)):
            row = start + beat * 8
            events.extend([
                (row, 0, 'bass', note, 43),
                (row, 4, 'kick', 60, 32),
                (row + 4, 2, 'pluck', third, 31),
                (row + 4, 3, 'pluck', top, 29),
                (row + 4, 4, 'snare', 60, 28),
                (row + 6, 4, 'hat', 60, 14),
            ])
        for row, note in tune:
            if bar in (4, 5):
                events.append((start + row, 1, 'brass', note - 12, 36))
            else:
                events.append((start + row, 1, 'pluck', note, 51 if row % 4 == 0 else 42))
        if bar in (4, 5):
            # A rolling banjo answer beneath the horn.
            for row, note in ((1, third), (3, top), (5, 67), (9, top), (11, third), (13, 67)):
                events.append((start + row, 2, 'pluck', note, 33))
        elif bar in (1, 3, 7):
            # A pair of deliberately undignified low honks at the cadence.
            events.append((start + 9, 3, 'brass', top - 12, 23))
            events.append((start + 14, 3, 'brass', third - 12, 26))
    return 'The Trough Trot', 144, 8, sorted(events)


songs = {'hog': hog()}

effects = {
    'snarf': [(495, .028, -.70, 1.0), (183, .050, .84, .81), (228, .062, -.7, .49)],
    'burp': [(90, .050, .59, .86), (135, .064, -.18, .70),
             (118, .044, .18, .83), (129, .058, -.62, .63)],
    'ribbon': [(587, .034, .01, .15), (784, .040, .01, .1),
               (988, .038, .02, .14), (1175, .104, .01, .15)],
}
