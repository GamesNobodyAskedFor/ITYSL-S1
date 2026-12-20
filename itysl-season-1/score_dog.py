"""Syncopated getaway brass, interrupted by the occasional siren."""
def chase():
    notes=[]
    for bar,root in enumerate((38,38,41,43,38,45,46,45)):
        def add(row,ch,name,pitch,vol):
            notes.append((bar*16+row,ch,name,pitch,vol))
        for row,delta in ((0,0),(3,12),(6,7),(8,0),(11,10),(14,7)):
            add(row,0,'bass',root+delta,41)
        for row,delta in ((0,12),(3,15),(5,17),(6,19),(10,22),(12,19),(14,15)):
            add(row,1,'brass',root+delta+(5 if bar%2 else 0),38)
        # Leave a rest between answers so repeated chords don't drone.
        for row,low,high in ((2,15,22),(6,19,24),(12,17,22)):
            add(row,2,'keys',root+low,21)
            add(row,3,'keys',root+high,19)
        for row,name in enumerate(('kick','hat','snare','hat','kick','kick','snare','hat')):
            add(row*2,4,name,60,20 if name=='hat' else 39)
    return 'Random Getaway',151,8,sorted(notes)
songs={'hotdog':chase()}
effects={
    'siren':[(575,.12,.62,.13),(930,.12,-.4,.13)],
    'shatter':[(2390,.03,-.25,.95),(1280,.044,.42,.97),(3210,.026,-.48,.81),(1870,.05,-.44,.74),(2930,.044,-.2,.56)]
}
