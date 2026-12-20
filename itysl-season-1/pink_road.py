"""A three-stop commute with three sets of scenery in one SNES tile bank."""
from struct import pack


def commute(canvas, rect, ellipse, polygon, tile_at, tiles_4bpp, palette):
    # Each destination has its own time of day. The same architectural details
    # can therefore be reused in sandstone, blue porcelain and clapboard.
    ramps = (
        "000000 101124 263354 465474 7b8ca2 49a5e4 94def5 3684a8 d59969 f5d9a0 b84748 ffc64f 1d5b50 409460 8ccc62 fff8df",
        "000000 101124 213051 3e607a 7ba5b4 628bc9 a0ceef 287594 9cc9c5 d8f1e9 e43853 feca56 1c5458 329570 85ca67 fffff7",
        "000000 101124 392d4d 675073 966887 f88276 ffc690 54638e d47452 ffcd92 ab3c4d ffdf66 254751 447a57 91af51 fff8df",
    )
    colors = palette([tuple(bytes.fromhex(c)) for line in ramps for c in line.split()])
    font = {
        'A':(14,17,31,17,17),'C':(15,16,16,16,15),'E':(31,16,30,16,31),
        'F':(31,16,30,16,16),'H':(17,17,31,17,17),'I':(31,4,4,4,31),
        'L':(16,16,16,16,31),'M':(17,27,21,17,17),'O':(14,17,17,17,14),
        'P':(30,17,30,16,16),'S':(15,16,14,1,30),'T':(31,4,4,4,4),
    }

    def box(*args):
        rect(p,*args)

    def oval(*args):
        ellipse(p,*args)

    def shape(c,*points):
        polygon(p,points,c)

    def cloud(x,y):
        for dx,dy,r in ((8,0,6),(16,-4,9),(28,-2,7),(37,0,5)):
            oval(x+dx,y+dy,r,r//2+1,15)
        box(x,y,48,3,15)
        box(x+8,y+3,32,2,6)

    def tree(x):
        box(x-4,112,8,48,2)
        box(x-3,112,3,48,8)
        box(x-6,156,12,4,2)
        for dx,dy,r in ((0,0,23),(-13,1,17),(13,1,17),(0,-14,18)):
            oval(x+dx,109+dy,r,r,12)
            oval(x+dx-1,105+dy,r-2,r-3,13)
            oval(x+dx-3,101+dy,r-5,r-6,14)
        for dx,dy in ((-21,98),(-9,83),(3,105),(12,96),(-13,107)):
            box(x+dx,dy,4,2,13)
            box(x+dx+4,dy-3,3,2,13)

    def pane(x,y):
        box(x,y,16,16,2)
        box(x+1,y+2,14,13,7)
        for j in range(9):
            box(x+10-j,y+2+j,4,1,6)
            box(x+14-j,y+4+j,1,1,6)
        box(x+7,y,2,15,3)
        box(x,y+6,16,2,3)
        box(x,y+15,16,1,15)

    def entrance(x,word):
        # Gold handles, transoms and a shallow striped entrance canopy.
        box(x-24,120,48,40,2)
        for u in (x-16,x):
            pane(u,120)
            box(u+1,136,14,22,3)
            box(u+2,137,12,17,7)
            box(u+3,138,2,14,6)
        for u in (x-4,x+2):
            box(u,141,2,9,11)
        box(x-56,96,112,18,2)
        box(x-55,97,110,1,11)
        for i,c in enumerate(word):
            for j,bits in enumerate(font[c]):
                for k in range(5):
                    if bits & (16>>k):
                        box(x-6*len(word)+12*i+2*k+1,100+2*j,2,2,15)
        for u in range(x-56,x+56,8):
            c=10 if u%16 else 15
            box(u,114,8,6,c)
            box(u+1,120,6,2,c)

    def building(x,half,top,word):
        box(x-half,top,half*2,160-top,8)
        for y in range(top,160,8):
            box(x-half,y,half*2,1,9)
        for u in range(x-half,x+half,24):
            box(u,top,3,160-top,9)
            box(u+3,top,1,160-top,4)
            for y in range(top+8,152,24):
                pane(u+6,y)
        box(x-half-2,top,half*2+4,4,3)
        box(x-half-2,top,half*2+4,1,15)
        if word:
            entrance(x,word)

    def yard(x):
        for u in range(x,x+64,8):
            box(u,144,8,16,12)
            oval(u+4,144,3,5,13)
            box(u+2,142,4,2,14)
            box(u,151,8,2,8)
            box(u+2,148,4,12,9)
            box(u+2,148,3,11,15)

    def district(n):
        nonlocal p
        p=canvas(512,256)
        box(0,0,512,256,1)
        box(0,32,512,128,5)
        box(0,80,512,80,6)
        for x in (0,256):
            if x:
                oval(x+196,58,15,15,11)
                oval(x+196,58,12,12,15)
            cloud(x+8,56)
            cloud(x+144,72)
            for i,h in enumerate((16,32,24,40,24,32,16,24)):
                u=x+i*32
                box(u,120-h,32,72,4)
                box(u+24,120-h,8,72,3)
                for y in range(124-h,120,8):
                    for j in (2,10,18):
                        box(u+j,y,4,3,6)
            box(x,120,256,40,12)
        # Leave open views between buildings, with the same street-level scale.
        for x in (128,384):
            if n==3:
                for u in (x-64,x,x+64):
                    tree(u)
            elif n==0:
                building(x,96,40 if x==128 else 64,'OFFICE')
            elif n==1:
                building(x,96,72,'HOSPITAL')
                box(x-24,48,48,48,9)
                box(x-24,48,48,2,15)
                box(x-6,54,12,36,10)
                box(x-18,66,36,12,10)
            else:
                building(x,72,88,None)
                shape(2,(x-88,88),(x,48),(x+88,88))
                shape(10,(x-78,86),(x,52),(x+78,86))
                shape(8,(x-54,86),(x,61),(x+54,86))
                box(x-16,122,32,38,9)
                for side in (x-14,x+10):
                    box(side,127,4,28,7)
                    box(side,127,2,26,6)
                box(x-8,126,16,34,2)
                box(x-7,127,14,33,10)
                pane(x-8,128)
                box(x+4,149,2,2,11)
                for left in (x-6,x+1):
                    box(left,152,5,6,8)
                chimney=x-48 if x==128 else x+40
                box(chimney,53,9,18,10)
                box(chimney-1,51,11,3,2)
                pane(x-8,68)
                box(x-88,86,176,3,15)
            yard(x-128)
            yard(x+64)
        if n==2:
            for x in (64,192,320,448):
                tree(x)
        for x in (32,224,288,480):
            tree(x)
        # Cool pavement behind the feet, with a bevel and gutter underneath.
        for y,h,c in ((160,16,4),(160,2,2),(162,1,9),(176,1,15),
                      (177,5,3),(182,2,2),(184,8,3)):
            box(0,y,512,h,c)
        for x in range(0,512,64):
            box(x,163,1,13,3)
            box(x+16,177,1,5,2)
            box(x+8,188,16,1,4)

    # Cache both orientations. The two screen maps must remain adjacent in ROM.
    p=None
    tiles, maps, ids = bytearray(), bytearray(), {}
    for index in range(4):
        district(index)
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
                    maps.extend(pack('<H',ids[t]|((4+(index if index<3 else 0))<<10)))
    assert len(tiles)<=12288, len(tiles)//32

    p=canvas(56,56)
    box(0,0,56,56,2)
    for x in range(4,52,8):
        shape(3,(28,29),(x,3),(x+4,3))
        shape(3,(28,29),(x,53),(x+4,53))
    oval(26,32,22,19,1)
    shape(1,(28,15),(42,10),(42,6),(51,12),(46,15),(43,26))
    shape(5,(29,16),(44,10),(44,9),(49,12),(44,14),(41,25))
    oval(26,31,20,17,5)
    oval(25,29,18,14,12)
    oval(25,29,16,12,5)
    oval(24,28,14,11,12)
    for j in range(5):
        box(13+j,25-j,3,2,9)
    box(19,19,6,2,9)
    for x,y in ((12,12),(45,42)):
        box(x-3,y,7,1,8)
        box(x,y-3,1,7,8)
        box(x,y,1,1,9)
    for offset,ink in ((0,1),(1,8),(2,1)):
        size=56-2*offset
        for edge in (offset,55-offset):
            box(offset,edge,size,1,ink)
            box(edge,offset,1,size,ink)
    assert all(len(row)==56 for row in p)
    # Two 80-line bands share the distant scenery offset. The pavement
    # tracks the runner from scanline 160 down. Each HDMA record ends in zero.
    scroll = b"".join(pack("<BHBHBHx",80,x//4,80,x//4,68,x%512)
                      for x in range(2048))
    return dict(pink_scroll=scroll,pink_tiles=bytes(tiles),pink_maps=bytes(maps),pink_colors=colors,pink_cover=p)
