"""The long night of Christmas Eve, from a snowy lane to the bone citadel."""
from struct import pack


def battlefield(canvas, rect, ellipse, polygon, tile_at, tiles_4bpp, palette):
    ramps = (
        '000000 101124 1c213f 36385a 52517a 637caa 8cb6d4 b7e3ee eefbff fff1af f7b74b db6145 a83543 19515c 267268 50b48d',
        '000000 101124 241d31 463043 713a45 9c4145 c84d39 f47b39 ffad49 ffe991 ffce65 fe722f eb3524 332e40 595169 978593',
        '000000 101124 301832 591939 891536 bb272b f44b20 ff8b26 ffcd42 fff395 ffd28b eca161 c56544 623442 965146 ffe6af',
    )
    colors = palette([tuple(bytes.fromhex(c)) for line in ramps for c in line.split()])
    p = None

    def box(*args):
        rect(p,*args)

    def oval(*args):
        ellipse(p,*args)

    def shape(c,*points):
        polygon(p,points,c)

    def street(snow):
        for y,h,c in ((160,2,8 if snow else 5),(162,14,5 if snow else 3),
                      (176,2,7 if snow else 14),(178,5,3 if snow else 2),(183,9,2)):
            box(0,y,512,h,c)
        for x in range(0,512,16):
            box(x,163,14,5,6 if snow else 13)
            box(x+2,163,9,1,7 if snow else 14)
            box(x+4,170,12,4,6 if snow else 13)
            box(x+1,178,1,5,2)
            box(x+2,184,12,1,3)

    def london():
        for y,c in ((32,2),(56,3),(72,4),(96,5)):
            box(0,y,512,160-y,c)
        for x in range(0,512,32):
            for j in range(32,72,32):
                for u,v in ((4,5),(11,20)):
                    box(x+u,j+v,1,1,7)
            box(x,120,28,40,3)
            box(x+9,103,6,17,3)
            shape(3,(x,120),(x+14,108),(x+28,120))
        oval(211,55,16,16,6)
        oval(211,55,14,14,8)
        oval(205,51,3,3,7)
        oval(214,63,4,2,7)
        # Clock faces glow over the rooftops.
        for x in (48,368):
            box(x-16,78,32,82,2)
            for i in range(-12,14,6):
                box(x+i,100,3,60,4)
            shape(2,(x-17,77),(x,42),(x+17,77))
            shape(4,(x,48),(x,77),(x+13,77))
            box(x,36,1,18,7)
            box(x-17,76,35,2,8)
            oval(x,92,14,14,4)
            oval(x,92,12,12,2)
            oval(x,92,10,10,9)
            for dx,dy in ((8,0),(-8,0),(0,8),(0,-8)):
                box(x+dx,92+dy,1,1,2)
            box(x,85,1,8,2)
            for i in range(5):
                box(x-i,92-i,2,1,2)
        for x,top in ((88,72),(152,72),(264,72),(408,72)):
            box(x+8,top-16,12,16,2)
            box(x+6,top-16,16,3,8)
            box(x,top,64,160-top,3)
            for i in range(top,160,8):
                box(x,i,64,1,4)
            box(x,top,64,14,2)
            box(x,top,64,4,8)
            box(x,top+12,64,2,6)
            for u in (x+8,x+40):
                for y in range(top+16,145,24):
                    box(u,y,16,18,2)
                    box(u+2,y+2,12,13,10)
                    box(u+3,y+2,10,8,9)
                    box(u+7,y,2,16,2)
                    box(u,y+7,16,2,2)
                    box(u-2,y+16,20,2,8)
            box(x+22,128,20,32,2)
            box(x+24,130,16,30,13)
            oval(x+32,139,7,7,15)
            oval(x+32,139,4,4,13)
            box(x+29,143,7,3,11)
            box(x+37,150,2,2,10)
        for x in (80,240,400):
            box(x-2,120,4,40,1)
            box(x-4,153,8,7,2)
            box(x-6,110,12,15,2)
            box(x-4,112,8,11,10)
            box(x-2,113,4,8,9)
            shape(8,(x-8,111),(x,103),(x+8,111))
            box(x-8,110,16,2,2)
        street(True)

    def fires():
        for x in range(0,512,32):
            shape(6,(x,160),(x,143),(x+5,150),(x+9,137),(x+10,145),
                  (x+21,126),(x+18,150),(x+28,138),(x+26,155),(x+32,147),(x+32,160))
            shape(8,(x,160),(x+8,147),(x+9,155),(x+16,142),(x+18,154),
                  (x+26,146),(x+23,159),(x+27,160))
            shape(9,(x+10,160),(x+15,150),(x+18,160))
        street(False)

    def ruins():
        for y,c in ((32,3),(48,4),(72,5),(96,6),(112,7),(128,8)):
            box(0,y,512,160-y,c)
        for x in (0,256):
            # Smoke columns catch the light on their windward edge.
            for u,v,r in ((131,109,28),(162,101,23),(117,85,21),(143,70,29),
                          (129,58,19),(105,74,17),(153,80,22)):
                for d,c in ((0,8),(2,7),(5,6),(9,5),(13,4)):
                    oval(x+u+d,v+d,r,r-4,c)
            for i,y in enumerate((96,112,80,96,120,104,112,120)):
                box(x+i*32,y,28,160-y,4)
            for i,y in ((32,56),(88,104),(168,104),(216,56)):
                u=x+i
                box(u+8,y-16,2,16,2)
                box(u+16,y-11,2,11,2)
                box(u+4,y-4,16,8,13)
                box(u,y,24,160-y,2)
                box(u,y,3,160-y,14)
                box(u,y,1,160-y,10)
                box(u,y,24,2,15)
                for j in range(y+4,157,8):
                    box(u+5,j,16,3,13)
                    box(u+6,j,3,2,6)
                    box(u+15,j,2,1,10)
                box(u-8,y+32,16,128-y,13)
                box(u-8,y+32,1,128-y,7)
            for i in (0,64,128,192):
                box(x+i,124,24,36,2)
                box(x+i+5,119,8,6,2)
        fires()

    def fortress():
        for y,c in ((32,3),(48,4),(72,5),(96,6),(120,7)):
            box(0,y,512,160-y,c)
        for x in range(0,512,64):
            shape(2,(x,128),(x+12,76),(x+19,105),(x+30,56),(x+48,112),(x+54,89),(x+64,128))
            box(x,120,64,40,2)
            for dx in (0,32):
                box(x+dx,94,16,26,2)
                box(x+dx,94,16,2,12)
                box(x+dx,122,30,2,13)
        for x in (128,384):
            # Portcullis under the skull's teeth; sharpened ribs on either side.
            box(x-48,72,96,88,2)
            for u in range(x-32,x+32,8):
                box(u,112,6,48,4)
                box(u+1,114,2,46,6)
            for side in (-1,1):
                for i in (48,80):
                    u=x+side*i
                    box(u-6,78,12,79,13)
                    box(u-3,78,6,79,11)
                    shape(10,(u-9,82),(u,43),(u+9,82))
                    box(u-9,80,18,6,12)
                    box(u-9,80,18,2,15)
            oval(x,80,42,36,2)
            oval(x,80,40,34,12)
            oval(x,77,38,32,10)
            oval(x,71,32,24,15)
            for side in (-1,1):
                u=x+side*18
                oval(u,83,14,12,2)
                oval(u,84,9,6,5)
                oval(u,84,4,5,8)
                shape(10,(u-15*side,82),(u-15*side,63),(u+15*side,66))
            shape(2,(x,88),(x-7,102),(x+7,102))
            for u in range(x-24,x+24,8):
                box(u,106,7,14,12)
                box(u,106,6,11,10)
        fires()

    tiles, maps, ids = bytearray(), bytearray(), {}
    for index, draw in enumerate((london, ruins, fortress)):
        p=canvas(512,256)
        box(0,0,512,256,1)
        draw()
        assert all(len(row)==512 for row in p)
        for left in (0,256):
            for y in range(0,256,8):
                for x in range(left,left+256,8):
                    t=tile_at(p,x,y)
                    if t not in ids:
                        k=len(tiles)//32
                        tiles.extend(tiles_4bpp(t))
                        flip=tuple(row[::-1] for row in t)
                        for variant,bits in ((t,0),(flip,0x4000),(t[::-1],0x8000),(flip[::-1],0xc000)):
                            ids.setdefault(variant,k|bits)
                    maps.extend(pack('<H',ids[t]|((index+4)<<10)))
    assert len(tiles)<=12288, len(tiles)//32

    # A grinning future skull in a festive cap.
    p=canvas(56,56)
    box(0,0,56,56,3)
    for x in range(3,52,6):
        shape(4,(27,25),(x,53),(x+5,53))
    oval(27,31,19,16,1)
    box(14,36,26,14,1)
    oval(27,31,17,14,12)
    oval(27,29,16,12,9)
    for x in (19,35):
        oval(x,30,6,6,1)
        oval(x,30,3,3,5)
        box(x-1,29,2,3,7)
    shape(1,(27,33),(24,39),(30,39))
    for x in range(16,40,4):
        box(x,41,3,7,12)
        box(x,41,3,5,9)
    shape(1,(8,24),(15,11),(36,5),(50,14),(47,21),(38,15),(43,25))
    shape(5,(11,22),(17,12),(36,7),(48,14),(46,18),(34,12),(41,23))
    box(8,18,36,7,1)
    box(9,19,34,5,9)
    oval(47,17,5,5,1)
    oval(47,17,4,4,9)
    for x,y in ((9,9),(46,41)):
        box(x-3,y,7,1,8)
        box(x,y-3,1,7,8)
    for offset,ink in ((0,1),(1,8),(2,1)):
        size=56-2*offset
        for edge in (offset,55-offset):
            box(offset,edge,size,1,ink)
            box(edge,offset,1,size,ink)
    return dict(carol_tiles=bytes(tiles),carol_maps=bytes(maps),carol_colors=colors,carol_cover=p)
