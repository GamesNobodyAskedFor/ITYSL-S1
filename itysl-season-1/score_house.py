"""Original eight-bar loops and short action cues for the house and pageant."""


def _chase():
    # D dominant funk. The bass pulls ahead of the beat, then the brass
    # stops short and a little plucked answer sneaks through the gap.
    events = []
    phrases = [
        [(0,74),(3,69),(6,72),(7,73),(8,74),(11,78)],
        [(2,76),(5,74),(8,72),(10,69),(14,65),(15,66)],
        [(0,74),(3,69),(6,72),(7,73),(8,74),(11,81)],
        [(2,79),(4,78),(7,76),(10,72),(12,74)],
        [(0,79),(3,74),(6,77),(7,78),(8,79),(11,83)],
        [(2,81),(5,79),(8,77),(10,74),(14,71),(15,72)],
        [(0,77),(3,74),(6,72),(8,70),(11,69),(14,65)],
        [(0,64),(3,69),(6,73),(8,76),(12,69),(14,72),(15,73)],
    ]
    # Root, fifth, two notes of the offbeat keyboard stab, bass pickup.
    voicings = [(38,45,60,66,37)]*3 + [(38,45,60,66,42),
                (43,50,59,65,42),(43,50,59,65,47),
                (46,41,57,62,46),(45,40,55,61,37)]
    for bar, (root,fifth,lo,hi,pickup) in enumerate(voicings):
        def play(channel, sound, row, key, volume):
            events.append((bar*16+row,channel,sound,key,volume))

        for row, key in phrases[bar]:
            play(0,'lead' if bar in (1,3,5) else 'brass',row,key,
                 38 if row%4==0 else 31 if row in (7,15) else 35)
        for row, key, volume in [(0,root,42),(3,root+12,31),(6,fifth,37),
                                 (8,root,40),(10,root+12,32),(15,pickup,30)]:
            play(1,'bass',row,key,volume)
        if bar%2==0:
            play(1,'bass',13,fifth,32)
        for row in ((2,7,10) if bar%2==0 else (1,6,11)):
            play(2,'keys',row,lo,23)
            play(3,'keys',row,hi,22)
        if bar in (0,2,4):
            play(3,'pluck',12,hi+3,26)
            play(3,'pluck',14,hi+6,23)
        kicks = (0,6,9) if bar%2==0 else (0,3,8,10)
        for row in range(16):
            if row in (4,12) or (bar in (3,7) and row in (13,15)):
                play(4,'snare',row,60,32 if row%4==0 else 21)
            elif row in kicks:
                play(4,'kick',row,60,39)
            elif row%2==0 or row in (7,11):
                play(4,'hat',row,60,21 if row%2==0 else 13)
    return sorted(events)


def _pageant():
    # A pompous F major entrance march. Music-box chimes take over the
    # fanfare halfway through, over a double-time parade snare.
    events = []
    phrases = [
        [(0,65),(2,65),(4,69),(6,72),(8,77),(14,76)],
        [(0,74),(4,70),(6,74),(8,77),(12,74),(14,70)],
        [(0,72),(2,72),(4,69),(6,65),(8,69),(12,72)],
        [(0,67),(3,69),(4,70),(8,67),(12,64),(14,67)],
        [(0,69),(2,69),(4,72),(6,76),(8,77),(12,76),(14,72)],
        [(0,74),(4,70),(6,74),(8,77),(10,79),(12,81)],
        [(0,79),(2,77),(4,76),(8,74),(10,72),(12,70)],
        [(0,69),(4,65),(8,72),(12,67),(14,64)],
    ]
    # F, Bb, F, C7, Dm9, Bb, C7, F/C to C7.
    harmony = [(41,48,57,60),(46,41,58,62),(41,48,57,60),(36,43,58,64),
               (38,45,57,65),(46,41,58,62),(36,43,58,64),(36,43,57,65)]
    for bar, (root,fifth,lo,hi) in enumerate(harmony):
        def play(channel, sound, row, key, volume):
            events.append((bar*16+row,channel,sound,key,volume))

        for row,key in phrases[bar]:
            play(0,'bell' if bar in (4,5) else 'brass',row,key,39 if row%4==0 else 34)
        for row,key in ((0,root),(4,root+12),(8,fifth),(12,root+12)):
            play(1,'bass',row,key,38 if row%8==0 else 30)
        for row in (2,6,10,14):
            if bar==7 and row>=10:
                lo,hi = 58,64
            play(2,'pluck',row,lo,23)
            play(3,'brass' if bar in (4,5) else 'keys',row,hi,21)
        if bar in (0,2,3):
            play(2,'bell',9,hi+12,25)
            play(2,'bell',12,lo+12,22)
        for row in range(0,16,2):
            if row%8==0:
                play(4,'kick',row,60,39)
            elif row%4==0:
                play(4,'snare',row,60,34)
            else:
                play(4,'snare' if bar in (4,5,7) else 'hat',row,60,18)
        if bar in (1,3,5,7):
            for row in (11,13,15):
                play(4,'snare',row,60,15 if row==11 else 22)
    return sorted(events)


songs = {
    'turbo': ('No Running in the Hall',144,8,_chase()),
    'baby': ('March of the Finalists',120,8,_pageant()),
}

effects = {
    # A double whistle, a descending rubber skid, and the all-clear.
    'whistle': [(1240,.048,.23,.04),(1500,.042,-.07,.04),(1390,.092,.16,.08)],
    'brake': [(870,.05,-.39,.50),(570,.06,-.42,.60),(174,.095,-.68,.78)],
    'sprint': [(523,.045,.03,.10),(659,.05,.02,.10),(784,.098,.14,.12)],
    # A winding spring, a padded thump with a squeak, and a judge's point.
    'windup': [(145,.058,.55,.55),(226,.052,.52,.40),(354,.080,.68,.29)],
    'parry': [(225,.038,-.66,1.35),(810,.026,.32,.40),(905,.062,-.43,.23)],
    'vote': [(698,.038,0,.10),(880,.040,0,.12),(1047,.042,0,.14),(1397,.102,0,.18)],
}
