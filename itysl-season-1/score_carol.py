"""A galloping E-minor arrangement of the traditional God Rest Ye Merry, Gentlemen."""


def carol():
    # Two halves of the old tune, then an octave answer and a double-kick
    # turnaround. Each bar lists the two half-bar power chords and the lead.
    chart = [
        ((40, 40), ((0, 64), (2, 64), (4, 71), (6, 71), (8, 69), (10, 67), (12, 66), (14, 64))),
        ((38, 35), ((0, 62), (2, 64), (4, 66), (6, 67), (8, 69), (12, 71))),
        ((36, 43), ((0, 64), (2, 64), (4, 71), (6, 71), (8, 69), (10, 67), (12, 66), (14, 64))),
        ((38, 35), ((0, 62), (2, 64), (4, 66), (6, 67), (8, 69), (12, 71))),
        ((40, 36), ((0, 76), (2, 76), (4, 83), (6, 83), (8, 81), (10, 79), (12, 78), (14, 76))),
        ((38, 35), ((0, 74), (2, 76), (4, 78), (6, 79), (8, 81), (12, 83))),
        ((36, 38), ((0, 84), (2, 83), (4, 81), (6, 79), (8, 78), (10, 76), (12, 74), (14, 71))),
        ((40, 35), ((0, 76), (4, 71), (6, 67), (8, 66), (10, 63), (14, 59))),
    ]
    events = []
    for bar, (roots, melody) in enumerate(chart):
        start = 16 * bar
        for half, root in enumerate(roots):
            base = start + 8 * half
            for row in (0, 3, 4, 6):
                events.append((base + row, 0, 'bass', root, 46 if row == 0 else 37))
            # Hard-picked fifths, with a short muted stroke on the upbeats.
            for row in (0, 4, 6):
                events.append((base + row, 2, 'lead', root + 7, 35 if row == 0 else 29))
            events.append((base + 3, 2, 'pluck', root + 12, 36))
            events.append((base, 3, 'brass', root + 12, 28))
            events.append((base + 4, 3, 'bell', root + 31, 18))
            for row, drum, volume in ((0, 'kick', 54), (2, 'kick', 42), (3, 'kick', 43),
                                      (4, 'snare', 51), (6, 'hat', 24)):
                events.append((base + row, 4, drum, 60, volume))
        for row, note in melody:
            events.append((start + row, 1, 'lead', note, 43 if row % 4 == 0 else 37))
        if bar in (3, 7):
            for row in (9, 13, 15):
                events.append((start + row, 4, 'kick' if row == 9 else 'snare', 60, 42))
    return 'Sleigh of Judgment', 160, 8, sorted(events)


songs = {'carol': carol()}

effects = {
    'zap': [(1010, .012, -.74, 1.05), (342, .024, -.75, .82),
            (853, .012, -.72, 1.13), (266, .026, -.78, .92)],
    'bones': [(550, .022, -.46, .67), (372, .032, -.21, .41),
              (621, .024, -.39, .74), (304, .048, -.36, .48)],
    'cheer': [(659, .036, .02, .11), (830, .040, .01, .12),
              (988, .048, .01, .09), (1319, .088, -.01, .09)],
    'loot': [(494, .034, .12, .18), (988, .074, .05, .12)],
    'quake': [(196, .034, -.72, 1.12), (91, .062, -.47, 1.08),
              (114, .042, -.61, 1.27), (76, .076, -.52, .93)],
}
