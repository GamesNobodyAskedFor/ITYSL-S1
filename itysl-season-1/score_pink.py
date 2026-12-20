"""A clockwork chase punctuated by an undignified low brass section."""


def pink():
    # C minor, with the chase slipping up a semitone in the second half.
    # Each bar supplies a bass root and the quick upper-register figure.
    chart = [
        (36, ((0, 72), (2, 75), (3, 77), (5, 79), (8, 75), (10, 72))),
        (43, ((0, 71), (2, 74), (3, 75), (5, 77), (8, 74), (10, 71))),
        (36, ((0, 72), (2, 75), (3, 77), (5, 79), (8, 80), (10, 79))),
        (41, ((0, 77), (3, 75), (6, 72), (8, 68), (10, 72), (12, 77))),
        (37, ((0, 73), (2, 76), (3, 78), (5, 80), (8, 76), (10, 73))),
        (36, ((0, 72), (2, 75), (3, 77), (5, 79), (8, 75), (10, 72))),
        (43, ((0, 71), (2, 74), (4, 77), (6, 80), (8, 79), (10, 77), (12, 74))),
        (36, ((0, 75), (3, 74), (6, 72), (10, 67), (13, 68), (15, 71))),
    ]
    events = []
    for bar, (root, chase) in enumerate(chart):
        start = bar * 16
        for beat in range(4):
            row = start + beat * 4
            # Keep the tick and tock on a dedicated voice, one octave apart.
            events.append((row, 3, 'pluck', 96, 25))
            events.append((row + 2, 3, 'pluck', 84, 21))
            events.append((row, 4, 'snare' if beat % 2 else 'kick', 60, 31))
            events.append((row, 0, 'bass', root + (7 if beat % 2 else 0), 36))
        for row, pitch in chase:
            events.append((start + row, 1, 'lead' if bar in (3, 7) else 'keys', pitch, 36))
        # Short scoops into a descending chromatic raspberry. Alternate
        # the interjection with the tune to leave the punchline exposed.
        horn = root + 12
        if bar % 2 == 0:
            phrase = ((11, horn+2), (12, horn+1), (13, horn), (15, horn-5))
        else:
            phrase = ((1, horn-1), (2, horn), (7, horn+7), (11, horn), (13, horn-5))
        for row, pitch in phrase:
            events.append((start + row, 2, 'brass', pitch, 43 if row % 2 else 38))
    return 'A Very Short Fuse', 164, 8, sorted(events)


songs = {'pink': pink()}

effects = {
    'raspberry': [(161, .032, -.56, 1.02), (126, .046, -.38, 1.12),
                  (108, .056, -.44, .93), (94, .080, -.49, 1.18)],
    'shutter': [(892, .014, -.62, 1.2), (319, .026, -.67, .97),
                (221, .026, .96, .27), (1102, .016, -.71, 1.12), (377, .038, -.56, .72)],
    'whoosh': [(112, .048, 1.61, 1.05), (299, .062, 1.33, .88),
               (695, .040, -.54, .96), (308, .062, -.76, 1.12)],
}
