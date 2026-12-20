"""Wilson's ballroom at cocktail hour, midnight and the afterparty."""
from struct import pack


def party(canvas, rect, ellipse, polygon, tile_at, tiles_4bpp, palette):
    # The walls, bar and floor each have a separate ramp. Brass and glass
    # highlights retain their values as the house lights change between rounds.
    schemes = (
        ("000000 101124 2a182c 50203b 8d2845 ba4154 111c43 253370 4d60a1 7796cb 884637 b97345 eeb85b ffe394 fffce8 a05262",
         "000000 101124 2a182c 50203b 8d2845 ba4154 193541 2f7276 64bda3 b9ebd8 884637 b97345 eeb85b ffe394 fffce8 a05262",
         "000000 101124 392539 4a2f42 603a4d 754653 855462 955e61 4b2c46 502f47 553248 60374a 996250 c38b5f e8b971 ffe297"),
        ("000000 101124 1a1c39 2e325c 404796 5766bc 101635 282655 724b9e b485c5 7b4e48 ad7650 f4bd64 ffe394 fffce8 815d9a",
         "000000 101124 1a1c39 2e325c 404796 5766bc 3a183f 903c5f d96979 ffa198 7b4e48 ad7650 f4bd64 ffe394 fffce8 815d9a",
         "000000 101124 201f39 2f2d51 423960 554775 685987 736497 302946 352e51 393356 3e385e 816181 bc8d78 e8b971 ffe297"),
        ("000000 101124 132438 173852 166765 238f80 242044 5c3462 b96074 f79672 954438 bd7044 f4b764 ffe394 fffce8 51ada3",
         "000000 101124 132438 173852 166765 238f80 431f49 972b55 da4c6c ff95ac 954438 bd7044 f4b764 ffe394 fffce8 51ada3",
         "000000 101124 152938 213945 2c4a58 31596a 41687a 547781 1b3849 1f3b4d 233f51 274656 827060 bc9766 e8b971 ffe297"),
    )
    colors = b''.join(palette([tuple(bytes.fromhex(c)) for row in ramps for c in row.split()])
                      for ramps in schemes)
    p = canvas(256,256)

    def box(*args):
        rect(p,*args)

    def oval(*args):
        ellipse(p,*args)

    def shape(c,*points):
        polygon(p,points,c)

    def glint(x,y):
        box(x-2,y,5,1,13)
        box(x,y-2,1,5,13)
        box(x,y,1,1,14)

    box(0,0,256,256,1)
    box(0,24,256,72,3)
    for x in range(0,256,8):
        box(x,24,5,72,4)
        for y in range(30,90,10):
            box(x+2,y,1,3,5)
            box(x+1,y+1,3,1,5)
    for y,c in ((24,12),(25,10),(27,11),(91,12),(92,10),(94,2),(95,11)):
        box(0,y,256,1,c)

    # Tall arched windows, city lights, pelmets and velvet tie-backs.
    for x in (32,224):
        for r,c in ((24,2),(22,11),(21,13),(20,6)):
            oval(x,57,r,r,c)
            box(x-r,57,2*r+1,32,c)
        box(x-19,57,39,22,7)
        box(x-19,64,39,12,8)
        if x==224:
            oval(x+8,48,5,5,13)
            oval(x+10,47,4,4,6)
        for dx,dy in ((-13,54),(-7,46),(-3,51),(5,55),(13,50)):
            box(x+dx,dy,1,1,14)
        for i,h in enumerate((9,15,11,6,13,17,10,8)):
            left=x-19+5*i
            box(left,85-h,5,h,6)
            for y in range(87-h,84,4):
                box(left+1,y,1,2,12)
                box(left+3,y,1,2,9)
        for dx in (-10,0,10):
            box(x+dx-1,42 if dx else 37,2,44 if dx else 49,2)
            box(x+dx-1,42 if dx else 37,1,44 if dx else 49,11)
        for y in (57,77,85):
            box(x-20,y,41,2,2)
            box(x-20,y,41,1,11)
        for side in (-1,1):
            edge=x+side*26
            for j in range(58):
                w=8+abs(34-j)**2//84
                left=edge if side==-1 else edge-w+1
                box(left,31+j,w,1,2)
                box(left+1,31+j,w-2,1,4)
                box(left+3,31+j,2,1,5)
            box(edge-7 if side==1 else edge,63,8,3,12)
        box(x-27,88,55,2,11)
        box(x-26,88,53,1,13)

    # Champagne bar. Bottles and stacked coupes sit in the mirrored back bar.
    box(80,47,96,44,2)
    for x in range(82,175,16):
        box(x,48,13,30,6)
        shape(7,(x,70),(x+12,51),(x+12,57),(x,76))
    for x in (86,94,103,109,146,154,162,169):
        y=61+x%5
        box(x-1,y-4,2,6,8)
        box(x-1,y-4,2,1,12)
        box(x-2,y,5,73-y,7)
        box(x-1,y+1,1,72-y,9)
        box(x-2,68,5,3,13 if x%2 else 5)
    for tier in range(3):
        for i in range(tier+1):
            x=128-tier*5+i*10
            y=52+tier*7
            shape(9,(x-5,y),(x+5,y),(x,y+5))
            box(x-3,y+1,6,1,13)
            box(x,y+3,1,4,14)
            box(x-2,y+6,5,1,9)
    box(76,73,104,23,2)
    box(76,73,104,2,12)
    box(78,75,100,2,10)
    for x in range(80,176,16):
        box(x,78,15,15,10)
        box(x+1,79,13,13,3)
        box(x+2,80,11,11,4)
        box(x+6,81,3,2,12)
    box(77,94,102,1,12)

    # Swag of satin flags behind a pair of crystal chandeliers.
    for x in (0,176):
        for i in range(80):
            box(x+i,27+i*(79-i)//170,1,1,12)
        for i in range(5,80,10):
            y=28+i*(79-i)//170
            shape((5,12,8)[(i//10)%3],(x+i-4,y),(x+i+4,y),(x+i,y+6))
    for x in (64,192):
        box(x,24,1,30,12)
        for y in (29,33,37,41,45,52):
            oval(x,y,2,2,11)
            box(x-1,y-1,2,2,13)
        for dx in (-12,-6,0,6,12):
            y=51-abs(dx)//2
            box(x+dx-1,y-2,3,6,13)
            oval(x+dx,y-4,1,2,14)
            box(x+dx-2,y+4,5,2,11)
            box(x+dx,y+6,1,4,12)
            oval(x+dx,y+10,1,2,14)
        for i in range(-12,13):
            box(x+i,56-i*i//24,1,2,12)
        glint(x,65)
    # A split-tail satin banner mounted on the brass rail.
    shape(5,(76,34),(180,34),(176,41),(180,48),(76,48),(80,41))
    box(82,29,92,20,2)
    box(83,30,90,18,12)
    box(84,31,88,16,3)
    box(85,32,86,14,4)
    font = {
        'W':(17,17,21,21,10), 'I':(31,4,4,4,31), 'L':(16,16,16,16,31),
        'S':(15,16,14,1,30), 'O':(14,17,17,17,14), 'N':(17,25,21,19,17),
        "'":(4,4,8,0,0),
    }
    for k,ch in enumerate("WILSON'S"):
        for j,bits in enumerate(font[ch]):
            for i in range(5):
                if bits & (16>>i):
                    box(96+k*9+i-(3 if k==7 else 0),34+j*2,1,2,14 if j<3 else 13)
    for x in (89,166):
        glint(x,39)

    # Quiet parquet runners, separated by brass inlays and matching edge diamonds.
    box(0,96,256,96,3)
    for y in (96,130,166,190):
        box(0,y,256,2,12)
        box(0,y,256,1,5)
    for y in (112,148,184):
        top=max(98,y-16)
        bottom=min(190,y+16)
        for j in range(top,bottom):
            for i in range(256):
                p[j][i]=8+((i+(j-y if (i//16)%2 else y-j))//8)%3
        for x in (8,247):
            for r,c in ((6,3),(5,13),(3,4),(1,14)):
                shape(c,(x-r,y),(x,y-r),(x+r,y),(x,y+r))
        for x in range(20,240,16):
            box(x,y,9,1,11)
    for x in range(8,256,16):
        box(x,130,3,1,13)
        box(x,166,3,1,13)

    ids, tiles, tilemap = {}, bytearray(), bytearray()
    def screen():
        for y in range(0,256,8):
            for x in range(0,256,8):
                bank = 6 if y>=96 else 5 if 80<=x<176 else 4
                tile=tile_at(p,x,y)
                if tile not in ids:
                    ids[tile]=len(ids)
                    tiles.extend(tiles_4bpp(tile))
                tilemap.extend(pack('<H',ids[tile] | bank<<10))
    screen()
    # The east end of the ballroom has a tiered cake instead of a bar.
    box(76,47,104,48,3)
    for x in range(80,180,8):
        box(x,47,4,46,4)
    box(76,80,104,14,2)
    box(76,80,104,3,12)
    for x in range(78,176,8):
        box(x,83,6,10,5)
        box(x,83,2,10,4)
    for y,w in ((72,62),(63,42),(54,24)):
        x=128-w//2
        box(x-2,y-1,w+4,10,2)
        box(x,y,w,8,13)
        box(x,y,w,3,14)
        box(x,y+6,w,2,11)
        for u in range(x+2,x+w-1,6):
            box(u,y+2,2,3,14)
            box(u,y-1,2,2,5)
    for x in (92,164):
        oval(x,66,6,6,6)
        oval(x,65,4,5,8)
        box(x-1,70,3,9,11)
        glint(x,64)
    glint(128,51)
    screen()
    assert len(ids)<=384, len(ids)

    # Cartridge cover: a startled gorilla showing off a freshly acquired toupee.
    p=canvas(56,56)
    box(0,0,56,56,3)
    for x in range(4,54,7):
        shape(4,(24,30),(x,3),(x+4,3))
    for x in (7,39):
        oval(x,24,5,7,1)
        oval(x,24,3,4,11)
    oval(23,25,17,19,1)
    oval(23,22,15,15,2)
    shape(1,(9,16),(10,9),(15,11),(18,5),(23,8),(28,4),(34,11),(37,9),(37,19))
    oval(23,23,14,9,11)
    for x in (17,29):
        oval(x,22,5,5,1)
        oval(x,22,4,3,9)
        oval(x+1,22,2,2,1)
        box(x+1,21,1,1,9)
    oval(23,33,14,11,1)
    oval(23,33,12,10,11)
    oval(23,28,8,4,2)
    for x in (20,26):
        oval(x,28,2,1,1)
    oval(23,37,6,4,1)
    box(19,34,9,2,9)
    box(21,39,5,1,5)
    # Knuckles beneath a swept brown forelock.
    oval(42,46,10,9,1)
    for x in (35,39,43,47):
        oval(x,45,2,4,11)
    shape(1,(29,44),(27,37),(31,32),(39,30),(49,24),(52,32),(49,41),(44,44))
    shape(13,(30,42),(29,37),(33,33),(42,31),(48,27),(51,33),(48,40),(43,42))
    shape(6,(31,40),(32,35),(43,32),(48,28),(46,34),(38,36))
    shape(14,(35,41),(41,37),(49,33),(47,38),(43,40))
    box(34,35,5,1,7)
    for x,y in ((44,11),(49,18),(7,43)):
        box(x-2,y,5,1,8)
        box(x,y-2,1,5,8)
        box(x,y,1,1,9)
    for offset,ink in ((0,1),(1,8),(2,1)):
        size=56-2*offset
        for edge in (offset,55-offset):
            box(offset,edge,size,1,ink)
            box(edge,offset,1,size,ink)
    assert all(len(row)==56 for row in p)
    return dict(wig_tiles=bytes(tiles), wig_map=bytes(tilemap), wig_colors=colors, wig_cover=p)
