"""Three-place livestock judging stand on the last night of the county fair."""
from math import cos, pi, sin
from struct import pack


def fair(canvas, rect, ellipse, polygon, tile_at, tiles_4bpp, palette):
    p = canvas(256, 256)
    # Separate inks for the illuminated marquee, midway and checkered banquet.
    inks = (
        "000000 121126 29214a 55316c 9c4063 db4358 ff7962 ffb150 fff399 fffae4 512235 832744 14619a 21a2be 80eff0 b9643c",
        "000000 121126 312747 55446d 815384 b76c88 e89075 ffb955 ffe482 fff4d0 512739 a63550 df5251 275280 378ca6 ad6145",
        "000000 121126 4b2539 763449 b5444c d95352 f4866d ffb251 ffe495 fffde7 502336 863e2e bb5e3b 45618a 759cb4 b7e1de",
    )

    def box(*args):
        rect(p, *args)

    def oval(*args):
        ellipse(p, *args)

    def star(x, y, c):
        box(x-2, y, 5, 1, c)
        box(x, y-2, 1, 5, c)

    box(0, 0, 256, 256, 1)
    box(0, 40, 256, 24, 2)
    box(0, 54, 256, 10, 3)
    # Draped flags frame the ticket booth. Two outside strings share the same tiles.
    for left in (0, 184):
        for i in range(72):
            y = 42 + i*(71-i)//155
            box(left+i, y, 1, 2, 15)
            box(left+i, y, 1, 1, 8)
        for i, c in enumerate((5, 13, 7, 5, 13, 7)):
            x = left + 6 + 12*i
            y = 43 + (x-left)*(71-x+left)//155
            polygon(p, [(x-5,y),(x+5,y),(x,y+10)], c)
            polygon(p, [(x-4,y),(x,y),(x,y+8)], c+1)
        for i in (3, 15, 32, 56, 66):
            box(left+i, 41+i%4, 1, 1, 9)
    # Gold fluted wings and individually lit letters on a two-tone enamel sign.
    for x in (72, 183):
        for j in range(3):
            box(x-10+j*2, 46+4*j, 21-j*4, 3, 15)
            box(x-10+j*2, 46+4*j, 21-j*4, 1, 8)
        oval(x, 52, 7, 10, 10)
        oval(x, 51, 6, 8, 7)
        oval(x, 51, 5, 7, 11)
        star(x, 51, 9)
    box(77, 40, 102, 24, 10)
    box(78, 40, 100, 23, 15)
    box(79, 41, 98, 21, 7)
    box(80, 43, 96, 17, 10)
    box(81, 44, 94, 14, 11)
    box(81, 44, 94, 6, 5)
    for x in range(80, 177, 5):
        for y in (41, 60):
            box(x, y, 2, 2, 9)
    font = {
        'B': (30,17,30,17,30), 'E': (31,16,30,16,31),
        'S': (15,16,14,1,30), 'T': (31,4,4,4,4),
        'H': (17,17,31,17,17), 'O': (14,17,17,17,14),
        'G': (15,16,23,17,15),
    }
    for shift in (1, 0):
        for k, ch in enumerate("BESTHOG"):
            x = 84+12*k+6*(k>=4)+shift
            for j, bits in enumerate(font[ch]):
                for i in range(5):
                    if bits & (16 >> i):
                        box(x+i*2, 46+j*2+shift, 2, 2, 10 if shift else 9 if j<3 else 8)

    # Twilight with three distant wheels above striped pavilion roofs.
    for y, c in ((64,3),(69,4),(76,5),(83,6)):
        box(0, y, 256, 94-y, c)
    for x in (39, 119, 199):
        for dx, dy in ((-24,4),(12,7),(20,2),(32,8),(-5,3)):
            box(x+dx,64+dy,1,1,9)
        for j in range(128):
            a = j*pi/64
            box(x+round(16*cos(a)),82+round(16*sin(a)),1,1,2)
        for j in range(10):
            a = j*pi/5
            for r in range(16):
                box(x+round(r*cos(a)),82+round(r*sin(a)),1,1,3)
            px, py = x+round(16*cos(a)),82+round(16*sin(a))
            box(px-2,py,5,3,2)
            box(px-1,py+1,3,1,7)
        oval(x,82,3,3,2)
        oval(x,82,2,2,8)
    for x in (8, 88, 168, 248):
        box(x,65,1,13,2)
        polygon(p, [(x,65),(x+7,67),(x,70)], 12)
        for i in range(-23,24):
            if 0 <= x+i < 256:
                y = 74+abs(i)//2
                box(x+i,y,1,88-y,12 if (i//5)%2 else 9)
                box(x+i,87,1,3,11 if (i//5)%2 else 15)
    # Stepped bleachers; alternate caps and faces against shadow.
    for row in range(3):
        y = 90+8*row
        box(0,y,256,8,2)
        for x in range(4+row%2*4,253,8):
            c = (x//8+row*3)%5
            box(x-3,y+5,7,3,(13,11,3,14,10)[c])
            box(x-2,y+1,5,4,15 if c%2 else 6)
            box(x-2,y,5,2,2 if c%2 else 10)
            if c in (1,3):
                box(x-3,y+1,7,1,7 if c==1 else 12)
            box(x-1,y+3,1,1,2)
            box(x+1,y+3,1,1,2)
    box(0,113,256,15,10)
    for x in range(0,256,8):
        box(x,116,7,12,15)
        box(x+1,117,2,11,11)
    box(0,113,256,3,7)
    box(0,113,256,1,8)
    # Satin prize ribbons hung between contestants.
    for x in (8,88,168,248):
        box(x-3,91,7,37,2)
        box(x-2,91,5,37,15)
        for dx in (-4,2):
            box(x+dx,107,3,15,13)
            box(x+dx,107,1,13,14)
        for i in range(8):
            oval(x+round(5*cos(i*pi/4)),103+round(5*sin(i*pi/4)),2,3,14)
        oval(x,103,5,6,13)
        oval(x,103,4,4,7)
        star(x,103,9)

    for y in range(128,160,8):
        for x in range(0,256,8):
            box(x,y,8,8,4+((x//8)%2)+((y//8)%2))
            box(x,y,8,1,4)
            box(x,y,1,8,4)
    for x in (48,128,208):
        for dy, rx, ry, c in ((153,31,6,3),(152,30,6,13),(151,30,6,14),
                              (150,30,6,9),(150,26,5,15),(150,23,4,13),(151,22,3,15)):
            oval(x,dy,rx,ry,c)
    for y, h, c in ((160,8,10),(160,2,7),(162,1,12),(164,3,11)):
        box(0,y,256,h,c)
    for x in range(8,256,16):
        box(x,164,2,2,7)
        box(x,164,1,1,9)

    # Marquee trim around the 28 moving meter cells, with brass end studs.
    for inset,c in enumerate((10,11,7,1)):
        box(8+inset,188+inset,240-2*inset,16-2*inset,c)
    for x in range(16,240,8):
        box(x,189,4,1,8)
        box(x,202,4,1,12)
    for x in (12,243):
        oval(x,196,3,4,11)
        oval(x,195,2,3,7)
        box(x-1,193,2,2,9)

    ids, tiles, tilemap = {}, bytearray(), bytearray()
    for y in range(0,256,8):
        bank = 4 if y < 64 else 5 if y < 128 else 6
        for x in range(0,256,8):
            tile = tile_at(p,x,y)
            if tile not in ids:
                ids[tile] = len(ids)
                tiles.extend(tiles_4bpp(tile))
            tilemap.extend(pack('<H',ids[tile] | bank << 10))
    assert len(ids) <= 384, len(ids)
    colors = palette([tuple(bytes.fromhex(c)) for row in inks for c in row.split()])
    return dict(hog_tiles=bytes(tiles), hog_map=bytes(tilemap), hog_colors=colors)
