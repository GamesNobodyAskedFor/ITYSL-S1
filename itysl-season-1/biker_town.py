"""Sunlit, looping boulevard for Biker Guy."""
from struct import pack


def town(canvas, rect, ellipse, polygon, tile_at, tiles_4bpp, palette):
    p = canvas(512, 256)
    # Shared trunk, leaf and highlight inks allow palms to cross palette seams.
    base = "000000 101128 563544 ab6644 145050 219564 8ed553 fff6db "
    palettes = [
        base + "389cef 56bafa 87dbff b6efff 808acb 5669ac ffd04b ff5976",
        base + "5669ac 3a385b 26688d 51b6cb b63a4a f65747 ffaf51 ffdb93",
        base + "5669ac 3a385b 26688d 51b6cb 503771 9f5096 ff91ac f3caa1",
        base + "242f52 303e66 435576 a6c4db 695978 b28788 fbd39c fff1c4",
    ]
    def box(*args):
        rect(p, *args)

    def oval(*args):
        ellipse(p, *args)

    box(0,0,512,256,1)
    for y,c in ((40,8),(50,9),(59,10),(67,11)):
        box(0,y,512,72-y,c)
    oval(102,56,13,13,11)
    oval(102,56,11,11,7)
    oval(102,56,9,9,14)
    for x,y in ((17,56),(78,62),(153,49),(204,60),(283,53),(384,58),(442,51)):
        for dx,dy,r in ((6,0,4),(16,-2,8),(25,0,5)):
            oval(x+dx,y+dy,r,r//2+1,7)
        box(x,y+1,34,2,7)
        box(x+7,y+3,29,1,11)
        box(x+25,y-6,13,1,11)
    # The extra visitor has a canopy, a ring of lamps and a tiny exhaust trail.
    oval(337,49,6,5,13)
    oval(337,49,5,4,11)
    box(334,47,3,1,7)
    oval(337,51,12,3,13)
    box(327,50,21,1,7)
    for i in range(329,347,4):
        box(i,51,2,1,15)
    for i in (314,321):
        box(i,51,4,1,11)
    polygon(p, [(0,69),(34,63),(82,70),(143,60),(198,69),(222,64),
                (287,69),(340,60),(371,66),(420,63),(457,68),(490,65),
                (512,69),(512,72),(0,72)],12)
    for x,h,w in ((42,9,9),(54,14,14),(69,7,16),(137,12,14),(152,8,9),
                  (220,16,10),(231,23,12),(244,12,9),(257,17,12),(271,10,10),
                  (359,9,12),(374,13,8),(449,8,11),(462,14,10),(478,10,9)):
        y = 72-h
        box(x,y,w,h,12)
        box(x+w-4,y,4,h,13)
        box(x+1,y-2,w-5,2,12)
        for i in range(y+2,71,3):
            box(x+1,i,w-6,1,11)
        if h>=14:
            box(x+3,y-6,1,5,13)
    box(0,72,512,40,8)
    for x in range(0,512,8):
        box(x,83+x%3,8,22,10)
        box(x,92,2,15,9)
        box(x,98,8,14,9)
    font = dict(zip("ABCDEFGHIKLMNOPRSTUVY",
                    ("25755","65656","34443","65556","74647","74644","34553","55755",
                     "72227","55655","44447","57755","57775","25552","65644","65655",
                     "34216","72222","55557","55552","55222")))

    def shop(x,w,y,name):
        box(x,y,w,112-y,9)
        box(x+1,y,w-4,111-y,15)
        box(x,y,w,1,7)
        box(x,y+2,w,2,12)
        box(x+3,y+4,w-7,10,12)
        box(x+4,y+4,w-9,8,13)
        for k,ch in enumerate(name):
            for j,row in enumerate(font[ch]):
                for i in range(3):
                    if int(row) & (4>>i):
                        box(x+w//2-2*len(name)+k*4+i,y+6+j,1,1,7)
        for i in range(x+4,x+w-11,12):
            box(i,y+14,12,111-y-14,9)
            box(i+1,y+15,10,108-y-15,10)
            box(i+1,y+19,10,5,11)
            for j in range(5):
                box(i+8-j,y+19+j,2,1,7)
            box(i+1,106,10,2,4)
        door = x+w-16
        box(door,94,12,18,9)
        box(door+2,96,8,15,10)
        box(door+3,97,6,6,11)
        box(door+8,104,1,2,7)
        for k in range(w//8):
            left=x+k*8
            box(left,y+13,8,4,15 if k%2 else 13)
            box(left,y+17,8,1,14 if k%2 else 12)
            box(left+1,y+18,6,1,14 if k%2 else 12)

    shop(32,64,74,"BIKES")
    shop(104,56,72,"CAFE")
    shop(192,48,78,"SURF")
    shop(280,72,74,"MOTEL")
    shop(368,48,76,"TACOS")
    shop(448,48,73,"VIDEO")
    for x in (0,8,16,84,96,158,166,174,182,236,244,252,260,268,348,356,416,424,432,488,496,504):
        box(x,102,8,10,4)
        for i in (1,4,6):
            y=97+(x+i)%6
            oval(x+i,y+4,4 if 0 < x < 504 else 1,5,5)
            oval(x+i,y+1,3 if 0 < x < 504 else 1,2,6)
            box(x+i,y+3,1,1,14)
    for x,y in ((21,54),(98,66),(172,52),(185,62),(259,58),(358,54),(428,60),(439,51),(495,59)):
        for j in range(y,112):
            k=x+(j-y)//12
            box(k,j,4,1,2)
            box(k,j,2,1,3 if j%5 else 2)
        for sign in (-1,1):
            for length,dy,rise in ((11,-4,5),(16,3,5),(12,10,2),(6,14,0)):
                for i in range(length):
                    j=y+int(dy*i/length - 4*rise*i*(length-i)/(length**2))
                    k=x+i*sign
                    box(k,j,1,3+i%3,4)
                    box(k,j,1,2,5)
                    if i%4:
                        box(k,j,1,1,6)
        oval(x,y+3,2,2,2)
    # Sidewalk and curb, then uninterrupted lane surfaces.
    for y,h,c in ((112,2,15),(114,2,14),(116,3,13),(119,1,12),
                  (120,2,1),(122,51,8),(173,2,9),(175,1,10)):
        box(0,y,512,h,c)
    # One subdued lane divider in place of white strobing dashes.
    box(0,124,512,1,9)
    box(0,148,512,2,9)
    # Uniform stripes also stay still when the background scroll wraps.
    ids, data, maps = {}, bytearray(), bytearray()
    for page in (0,256):
        for y in range(0,256,8):
            for x in range(page,page+256,8):
                bank = 3
                if 40 <= y < 72:
                    bank = 0
                elif 72 <= y < 112:
                    bank = 2 if 104 <= x < 176 or 272 <= x < 360 or x >= 448 else 1
                tile = tile_at(p,x,y)
                if tile not in ids:
                    ids[tile] = len(ids)
                    data.extend(tiles_4bpp(tile))
                maps.extend(pack('<H',ids[tile] | bank << 10))
    assert len(data) <= 24576
    colors = palette([tuple(bytes.fromhex(c)) for row in palettes for c in row.split()])
    return dict(biker_town_tiles=bytes(data), biker_town_map=bytes(maps), biker_town_colors=colors)
