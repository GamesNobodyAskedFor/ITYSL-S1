"""Daytime TV soundstage and matching cartridge art for the shirt commercial."""
from struct import pack


def studio(canvas, rect, ellipse, polygon, tile_at, tiles_4bpp, palette):
    inks = (
        '000000 101229 21205a 48238e 7843c7 dc1b77 ff418c ff91ae ffaf2f ffe156 1084c7 00ccd8 78faff e6faff ffffff bbcfed',
        '000000 101229 5a6196 8593be a6b8db bccded ccdbf5 d9e8fc e7f4ff f2faff 53cbdd b3f4f8 db95ca ffc8dc ffffff ffe28c',
        '000000 101229 201f42 282955 32346a 4a4480 7560be 9f80f6 ff4e98 ffa1bd 19bccf 74faff f2942d ffd850 ffffff 5e6897',
    )
    p = canvas(256, 256)

    def box(*args):
        rect(p, *args)

    def oval(*args):
        ellipse(p, *args)

    def shape(c, *points):
        polygon(p, points, c)

    def sparkle(x, y, light, core):
        box(x-3,y,7,1,light)
        box(x,y-3,1,7,light)
        box(x-1,y-1,3,3,light)
        box(x,y,1,1,core)

    def zigzag(x, y, c):
        for i in range(22):
            box(x+i, y+abs(i%10-5), 2, 3, c)

    box(0,0,256,256,1)
    box(0,24,256,120,14)
    # Bright photostudio sweep. The stripes soften as they approach the floor.
    for y, c in ((90,9),(96,8),(100,7),(104,6),(108,7),(113,8),(121,9)):
        box(0,y,256,144-y,c)
    for x in (0,245):
        shape(11,(x,64),(x+11,64),(x+11,111),(x,107))
    for x,y,c in ((15,74,10),(78,91,13),(171,73,11),(235,97,12)):
        for j in range(3):
            for i in range(4):
                box(x+i*4,y+j*4,2,2,c)
    shape(15,(2,88),(24,102),(3,106))
    shape(13,(251,65),(229,74),(249,87))
    zigzag(75,67,12)
    zigzag(157,92,10)
    # Studio riser and three flattened contact shadows.
    for i in range(3):
        x=44+84*i
        oval(x,130,36,6,7)
        oval(x,130,29,4,5)
        oval(x,130,19,2,3)
    box(0,140,256,4,4)
    box(0,141,256,2,6)
    for x in range(4,256,12):
        box(x,141,5,2,14)

    # Screen printed zigzags, confetti and a pair of striped wedges.
    for x,y,c in ((19,33,11),(237,46,6)):
        oval(x,y,8,8,c)
        oval(x,y,5,5,14)
    for i in range(6):
        box(0,45+3*i,19-3*i,2,6)
        box(237+3*i,24+3*i,19-3*i,2,11)
    zigzag(23,48,4)
    zigzag(205,31,5)
    for x,y in ((35,32),(201,54),(223,48)):
        shape(9,(x-5,y-5),(x+6,y),(x-2,y+6))
    # Sloped magenta extrusion and turquoise speed lines under the wordmark.
    shape(9,(48,26),(91,31),(61,63))
    shape(11,(54,42),(214,45),(189,60),(68,56))
    shape(5,(65,31),(211,32),(193,57),(59,54))
    shape(2,(66,30),(216,30),(202,54),(61,52))
    shape(3,(66,31),(214,31),(202,50),(62,50))
    box(84,57,94,1,14)
    box(85,59,73,1,11)
    for r,c in ((15,2),(14,10),(13,12),(12,11)):
        oval(68,41,r,r,c)
    font = {
        'T': (31,31,4,4,4,4,4),
        'C': (15,31,24,24,24,31,15),
        'U': (17,17,17,17,17,31,14),
        'G': (15,31,24,23,17,31,15),
        'E': (31,31,16,30,16,31,31),
        'R': (30,31,17,30,28,22,19),
        'S': (15,31,16,14,1,31,30),
    }

    def letters(word, left, top, pitch, width, shades):
        for i, ch in enumerate(word):
            for j, row in enumerate(font[ch]):
                for bit in range(5):
                    if row & (16 >> bit):
                        x = left + i*pitch + bit*width + (6-j)//2
                        box(x,top+j*2,width,2,shades[j])

    letters('TC',55,36,11,2,[10]*7)
    letters('TC',55,34,11,2,[2]*7)
    letters('TUGGERS',85,36,17,3,[5]*7)
    letters('TUGGERS',84,34,17,3,[14,14,14,13,9,9,8])
    sparkle(56,32,14,9)
    sparkle(208,31,14,9)

    # Beat highway. Keep the interior clear of patterns around the note centers.
    box(0,152,256,24,2)
    for y,c in ((152,5),(153,3),(174,3),(175,5)):
        box(0,y,256,1,c)
    for x in range(0,256,16):
        box(x,154,1,20,3)
        box(x,153,3,1,7)
        box(x,174,3,1,7)
    for x in (7,16,25):
        for j in range(-4,5):
            box(x-abs(j),164+j,3,1,10 if x==25 else 5)
    box(36,152,24,24,12)
    box(37,153,22,22,13)
    box(38,154,20,20,1)
    box(39,155,18,18,4)
    for x in (36,55):
        for y in (152,174):
            box(x,y,5,2,14)
    for x in (36,58):
        for y in (152,171):
            box(x,y,2,5,14)
    shape(13,(43,146),(53,146),(48,152))

    ids, tiles, tilemap = {}, bytearray(), bytearray()
    for y in range(0,256,8):
        bank = 4 if y<64 else 5 if y<144 else 6
        for x in range(0,256,8):
            tile = tile_at(p,x,y)
            if tile not in ids:
                ids[tile] = len(ids)
                tiles.extend(tiles_4bpp(tile))
            tilemap.extend(pack('<H',ids[tile] | bank << 10))
    assert len(ids) <= 384, len(ids)
    colors = palette([tuple(bytes.fromhex(c)) for row in inks for c in row.split()])

    # Cover uses the gallery's blue/orange ramp, with the same gold keyline.
    p=canvas(56,56)
    box(0,0,56,56,2)
    shape(5,(3,8),(53,26),(12,53))
    shape(6,(3,8),(53,26),(26,26))
    zigzag(29,43,15)
    shape(1,(18,9),(23,8),(33,8),(39,10),(52,21),(44,31),(39,28),
          (42,46),(14,46),(16,28),(11,31),(4,21))
    shape(4,(18,11),(22,10),(34,10),(38,12),(49,21),(43,28),(37,24),
          (39,44),(16,44),(18,24),(11,28),(7,21))
    shape(15,(18,11),(22,10),(36,11),(48,21),(42,25),(37,20),
          (36,41),(19,41),(19,21),(12,25),(8,21))
    oval(28,10,7,5,3)
    oval(28,9,6,4,1)
    shape(4,(19,33),(24,36),(31,32),(21,38))
    shape(4,(37,34),(36,40),(31,32))
    oval(28,30,8,8,3)
    oval(28,28,8,8,1)
    oval(28,28,6,6,6)
    oval(28,26,5,4,7)
    box(25,24,5,2,9)
    sparkle(44,12,8,9)
    sparkle(10,39,8,9)
    for offset,ink in ((0,1),(1,8),(2,1)):
        size=56-2*offset
        for edge in (offset,55-offset):
            box(offset,edge,size,1,ink)
            box(edge,offset,1,size,ink)
    assert all(len(row)==56 for row in p)
    return dict(tug_tiles=bytes(tiles), tug_map=bytes(tilemap), tug_colors=colors, tug_cover=p)
