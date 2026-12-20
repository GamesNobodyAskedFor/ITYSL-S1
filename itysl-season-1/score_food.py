"""Original five-voice scores for the gift party and the restaurant."""


def phrase(events, bar, channel, voice, volume, notes):
    for step, pitch in notes:
        events.append((16 * bar + step, channel, voice, pitch, volume))


def mudpies():
    # C minor. The tiptoe figure keeps missing the downbeat. A tiny bell
    # answers the plucked tune until the brass takes over at the staircase.
    events = []
    tune = [
        [(2,67),(5,68),(6,67),(8,63),(11,60),(14,62)],
        [(2,63),(5,65),(6,63),(8,60)],
        [(2,68),(5,70),(6,68),(8,65),(11,63),(14,62)],
        [(0,63),(3,62),(6,59),(8,55),(14,59)],
        [(0,60),(3,63),(6,67),(9,68),(10,67),(12,63)],
        [(0,65),(3,68),(6,72),(9,73),(10,72),(12,68)],
        [(0,70),(3,68),(6,67),(8,65),(11,62),(14,59)],
        [(0,60),(3,63),(6,67),(8,72)],
    ]
    # Bass root, fifth, chromatic lead-in and two-note offbeat chord.
    changes = [
        (36,43,35,51,55),(36,43,40,51,55),
        (41,48,42,56,60),(43,38,35,53,59),
        (36,43,40,51,55),(41,48,42,56,60),
        (43,38,35,53,59),(36,43,35,51,55),
    ]
    for bar, (root, fifth, pickup, low, high) in enumerate(changes):
        phrase(events, bar, 0, 'bass', 39, [(0,root),(8,fifth),(14,pickup)])
        stabs = (4,12) if bar < 4 else (4,7,12)
        phrase(events, bar, 1, 'keys', 22, [(s,low) for s in stabs])
        phrase(events, bar, 2, 'pluck', 23, [(s,high) for s in stabs])
        phrase(events, bar, 3, 'pluck' if bar < 4 else 'brass', 43 if bar < 4 else 36, tune[bar])
        if bar in (1,3,7):
            phrase(events, bar, 2, 'bell', 27, [(10,72 if bar != 3 else 71),(13,79)])
        phrase(events, bar, 4, 'kick', 27, [(0,60),(8,60)])
        phrase(events, bar, 4, 'hat', 16, [(3,60),(7,60),(11,60)])
        phrase(events, bar, 4, 'snare', 21, [(12,60)])
        if bar in (3,7):
            phrase(events, bar, 4, 'snare', 15, [(14,60),(15,60)])
    return 'The Paper Trail', 116, 8, sorted(events)


def nachos():
    # A minor. A syncopated piano ostinato and anticipated bass under a
    # two-bar horn call. Keep the 3-2 clave intact across the turnaround.
    events = []
    tune = [
        [(0,76),(3,76),(6,72),(8,69),(10,72),(14,74)],
        [(2,77),(4,76),(7,74),(10,72),(12,69)],
        [(0,71),(3,71),(6,68),(8,64),(10,68),(14,71)],
        [(2,72),(4,71),(7,69),(12,76),(14,79)],
        [(0,81),(3,79),(6,76),(10,72),(12,76)],
        [(0,77),(3,76),(6,74),(8,69),(11,72),(14,74)],
        [(0,76),(3,74),(6,71),(8,68),(10,71),(14,72)],
        [(2,71),(4,69),(8,64),(11,68),(14,71)],
    ]
    changes = [
        (45,52,60,64),(38,45,60,65),(40,47,56,62),(45,52,60,64),
        (41,48,57,64),(38,45,57,65),(40,47,56,62),(45,52,60,64),
    ]
    for bar, (root, fifth, low, high) in enumerate(changes):
        target = 40 if bar == 7 else changes[(bar + 1) % 8][0]
        phrase(events, bar, 0, 'bass', 40, [(0,root),(6,fifth),(10,root),(12,target)])
        phrase(events, bar, 1, 'keys', 27, [(0,low),(3,high),(6,low),(10,high),(12,low),(14,high)])
        phrase(events, bar, 2, 'pluck', 24, [(0,high),(3,low+12),(6,high),(10,low+12),(12,high)])
        phrase(events, bar, 3, 'lead' if bar in (1,3,5,7) else 'brass', 37, tune[bar])
        clave = (4,8) if bar % 2 else (0,6,12)
        phrase(events, bar, 4, 'snare', 26, [(s,60) for s in clave])
        phrase(events, bar, 4, 'kick', 32, [(s,60) for s in ((0,12) if bar % 2 else (4,8))])
        phrase(events, bar, 4, 'hat', 17, [(2,60),(10,60),(14,60)])
        if bar in (3,7):
            phrase(events, bar, 4, 'snare', 19, [(13,60),(15,60)])
    return 'The Last Jalapeno', 144, 8, sorted(events)


songs = {'mud': mudpies(), 'nachos': nachos()}

effects = {
    'splat': [(286,.032,-.71,1.2),(138,.096,-.65,.87),(176,.068,-.69,.46)],
    'receipt': [(742,.026,.24,1.0),(1047,.044,.02,.12),(1568,.090,-.04,.07)],
    'gulp': [(383,.036,-.58,1.1),(140,.056,1.20,.23),(304,.092,-.76,.15)],
    'snap': [(846,.024,-.62,1.35),(511,.026,-.63,1.2),(380,.106,-.78,.14)],
    'plate': [(176,.028,-.44,.63),(1319,.038,.01,.33),(1760,.092,-.02,.17)],
    'chomp': [(702,.026,-.71,1.4),(340,.032,-.64,1.2),(543,.036,-.63,1.3),(197,.060,-.52,.83)],
}
