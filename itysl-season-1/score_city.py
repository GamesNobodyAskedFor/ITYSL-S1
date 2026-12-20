"""Original five-voice arrangements for the coffee shop and the road test."""


def lounge():
    events = []
    # Two bars of invitation, two of very polite refusal. Let the bell
    # answer the horn in the pauses. Bass walks back to F on the loop.
    # Each bar supplies four bass notes, a piano shell and the horn line.
    chart = [
        ((41, 48, 44, 45), (56, 63), ((2, 72), (5, 75), (7, 77), (10, 79))),
        ((46, 41, 44, 40), (56, 62), ((0, 77), (3, 74), (6, 72), (10, 70))),
        ((39, 46, 43, 41), (55, 62), ((2, 67), (5, 70), (7, 72), (10, 74))),
        ((36, 43, 46, 40), (58, 64), ((0, 76), (3, 74), (6, 73), (9, 72))),
        ((41, 44, 48, 45), (56, 63), ((2, 72), (5, 75), (7, 77), (10, 79), (14, 80))),
        ((46, 41, 44, 40), (56, 62), ((0, 79), (3, 77), (6, 74), (10, 70), (13, 72))),
        ((39, 43, 46, 47), (55, 62), ((0, 75), (4, 74), (7, 70), (10, 67))),
        ((48, 43, 40, 36), (58, 64), ((0, 67), (3, 70), (6, 72), (10, 76), (14, 75))),
    ]
    for bar, (walk, shell, melody) in enumerate(chart):
        start = bar * 16
        for beat, note in enumerate(walk):
            events.append((start + 4 * beat, 0, 'bass', note, 39 if beat % 2 == 0 else 31))
        for row in ((0, 6, 11) if bar % 2 == 0 else (2, 8)):
            events.append((start + row, 1, 'keys', shell[0], 23))
            events.append((start + row, 2, 'keys', shell[1], 20))
        if bar in (1, 3, 6):
            events.append((start + 12, 2, 'bell', melody[-1][1] + 7, 18))
            events.append((start + 15, 2, 'bell', melody[-1][1] + 12, 14))
        for row, note in melody:
            events.append((start + row, 3, 'brass', note, 31 if row < 10 else 26))
        for row in (0, 3, 4, 7, 8, 10, 12, 15):
            drum, volume = {0: ('kick', 24), 4: ('snare', 17), 8: ('kick', 19),
                            12: ('snare', 21)}.get(row, ('hat', 11))
            events.append((start + row, 4, drum, 60, volume))
    return 'One More Question', 100, 8, sorted(events)


def road():
    events = []
    # E minor pedal riff. Clipped fifths answer the lead on the offbeats.
    # The second phrase climbs into a B dominant stop and a snare pickup.
    chart = [
        (40, ((0, 64), (3, 67), (6, 71), (10, 74), (12, 71), (14, 67))),
        (36, ((0, 64), (3, 67), (6, 72), (10, 71), (14, 67))),
        (43, ((0, 62), (3, 67), (6, 71), (10, 74), (12, 71), (14, 67))),
        (38, ((0, 69), (4, 66), (8, 62), (11, 64), (14, 66))),
        (40, ((0, 67), (3, 71), (6, 76), (10, 79), (12, 76), (14, 71))),
        (36, ((0, 72), (3, 76), (6, 79), (10, 76), (14, 72))),
        (38, ((0, 74), (3, 76), (6, 78), (8, 76), (11, 74), (14, 69))),
        (35, ((0, 71), (4, 75), (6, 71), (8, 66), (14, 63))),
    ]
    for bar, (root, melody) in enumerate(chart):
        start = bar * 16
        for row, interval in ((0, 0), (2, 0), (4, 12), (6, 0), (7, 7),
                              (8, 0), (10, 0), (12, 7), (14, 12)):
            if bar == 7 and row > 8:
                break
            events.append((start + row, 0, 'bass', root + interval, 46 if row % 4 == 0 else 37))
        for row in ((0, 4, 8) if bar == 7 else (0, 6, 10, 13)):
            events.append((start + row, 1, 'pluck', root + 12, 32))
            events.append((start + row, 2, 'brass', root + 19, 23))
        for row, note in melody:
            events.append((start + row, 3, 'lead', note, 41 if row % 2 == 0 else 34))
        rhythm = {0: ('kick', 46), 2: ('hat', 19), 4: ('snare', 42), 6: ('kick', 36),
                  8: ('kick', 44), 10: ('hat', 24), 12: ('snare', 42), 14: ('hat', 20)}
        if bar in (3, 7):
            rhythm.update({11: ('snare', 24), 14: ('snare', 31), 15: ('snare', 39)})
        for row, (drum, volume) in rhythm.items():
            events.append((start + row, 4, drum, 60, volume))
    return 'Optional Steering', 150, 8, sorted(events)


songs = {'cafe': lounge(), 'gp': road()}

effects = {
    # Register drawer, cup on saucer, reluctant hinge.
    'till': [(210, .022, -.6, 1.0), (784, .042, .03, .18), (1175, .142, -.02, .16)],
    'porcelain': [(1245, .038, -.03, .22), (1568, .138, -.01, .12)],
    'hinge': [(235, .044, .92, .66), (485, .096, -.43, .48), (118, .066, -.64, 1.1)],
    # Pulsed stink discharge, squealing tires, boost ignition.
    'vent': [(125, .052, -.49, .94), (107, .064, -.57, .88), (87, .108, -.56, 1.1)],
    'skid': [(635, .072, .54, .74), (960, .042, -.25, .53), (752, .106, -.74, .71)],
    'boost': [(106, .042, .94, .72), (207, .072, 1.08, .36), (440, .092, .93, .19)],
}
