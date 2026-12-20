"""Draw the season gallery as little cartridge covers."""
from math import sin
from struct import pack


def gallery(canvas, rect, ellipse, polygon, tile_at, tiles_4bpp, palette, tug_cover, wig_cover, pink_cover,carol_cover):
    inks = (
        '000000 121126 20274f 264782 3589b3 e04738 ff832f ffca46 fff193 fffdf1 122048 647caa c0dfeb 6d263f 9d3843 73e2e6',
        '000000 121126 401c3b 813448 c55243 c43137 f4873c ffc754 fff3aa fffdf4 452331 804431 c57b42 195763 2e9490 7bdbc5',
        '000000 121126 342044 643470 a64976 ed4256 ff8469 ffb34a fff49e fffded 752743 ce506b ff92a0 245286 378fc6 8ae9ed',
        '000000 121126 30254f 7e426c ce5560 c93e35 f48039 ffb540 fff49e fffdef 562436 a34633 e79138 135344 4b9d47 b4df64',
    )
    colors = b''.join(palette([tuple(bytes.fromhex(v)) for v in line.split()]) for line in inks)
    tiles = {}
    table = [3 << 10] * 1024
    tiles[tile_at(canvas(8,8),0,0)] = 0
    dark = canvas(8,8)
    rect(dark,0,0,8,8,1)
    tiles[tile_at(dark,0,0)] = 1
    table[:] = [1 | (3 << 10)] * 1024

    def box(*args):
        rect(p,*args)

    def oval(*args):
        ellipse(p,*args)

    def shape(ink,*points):
        polygon(p,points,ink)

    def shine(x,y):
        box(x-2,y,5,1,8)
        box(x,y-2,1,5,8)
        box(x,y,1,1,9)

    def stroke(x,y,u,v,width,ink):
        n=max(1,abs(u-x),abs(v-y))
        for t in range(n+1):
            box(x+(u-x)*t//n,y+(v-y)*t//n,width,width,ink)

    def crown(x,y):
        shape(1,(x-14,y),(x-6,y+4),(x,y-3),(x+6,y+4),(x+14,y),(x+10,y+12),(x-10,y+12))
        shape(7,(x-12,y+2),(x-5,y+6),(x,y-1),(x+5,y+6),(x+12,y+2),(x+9,y+11),(x-9,y+11))
        box(x-9,y+9,19,1,8)
        oval(x,y+6,2,2,5)
        box(x-1,y+5,1,1,9)
        for i in (-12,0,12):
            oval(x+i,y-(2 if not i else 0),1,1,8)

    pages={'gallery_colors': colors}
    for index, ramp in enumerate((0,1,1,2,0,3,3,2,0,0,2,0,0)):
        if index==8:
            pages['gallery_tiles']=b''.join(tiles_4bpp(t) for t in tiles)
            pages['gallery_map']=pack('<1024H',*table)
            tiles=dict(list(tiles.items())[:2])
            table[:]=[1 | (3 << 10)] * 1024
        p=canvas(56,56)
        box(0,0,56,56,2)
        box(0,14,56,30,3)
        box(0,26,56,17,4)
        if index==0:
            # Rocket-powered porcelain and a chrome flush lever.
            for y in range(6,51,5):
                box(3,y,(y*11)%25+9,1,4)
            for c,d in ((5,0),(6,3),(7,6)):
                shape(c,(3+d,18+d),(25,23+d),(26,41-d),(3+d,43-d),
                      (11+d,37),(2+d,32),(14+d,30))
            box(18,10,14,26,1)
            box(20,12,11,21,11)
            box(21,12,8,18,9)
            box(17,10,16,4,1)
            box(18,11,14,2,12)
            box(25,16,5,2,4)
            shape(1,(19,28),(49,28),(48,36),(41,42),(43,47),(23,47),(24,40))
            shape(11,(22,29),(47,29),(46,35),(38,41),(41,45),(25,45),(27,40))
            shape(9,(25,30),(46,30),(44,35),(37,39),(30,39))
            box(25,43,13,2,12)
            oval(35,29,14,5,1)
            oval(35,29,13,4,9)
            oval(35,29,10,2,4)
            oval(35,30,8,1,15)
            shine(39,14)
            shine(46,20)
        elif index==1:
            # Coffee with a little panel door in the foam.
            for x in range(4,52,8):
                box(x,3,7,33,13)
                box(x+1,4,1,30,14)
            box(3,35,50,2,10)
            oval(27,44,21,5,10)
            oval(27,42,20,5,15)
            oval(27,41,17,4,9)
            oval(41,31,9,8,9)
            oval(42,31,5,5,13)
            oval(25,34,15,10,14)
            box(10,24,31,11,14)
            oval(23,33,12,9,15)
            box(12,25,21,10,15)
            box(14,30,3,7,9)
            oval(25,24,16,6,9)
            oval(25,24,13,4,11)
            oval(25,24,11,3,8)
            box(19,9,13,17,10)
            box(21,11,9,15,12)
            box(22,12,7,6,14)
            box(23,13,2,4,15)
            box(22,20,6,5,11)
            oval(28,20,1,1,8)
            for x in (13,36):
                for y in range(9,19):
                    box(x+int(2*sin(y*.65)),y,2,1,15)
            shine(45,13)
        elif index==2:
            # A beaming mudpie, with the all-important gift receipt.
            for x in range(4,54,7):
                box(x,4,3,44,2)
            box(4,39,48,9,13)
            box(4,39,48,2,15)
            shape(9,(32,7),(50,11),(44,36),(40,33),(37,34),(34,31),(26,30))
            for i in range(4):
                stroke(34-i,12+i*4,45-i,14+i*4,2,11 if not i else 12)
            box(9,13,16,14,5)
            box(8,12,18,3,6)
            box(15,12,4,16,7)
            for x in (13,21):
                oval(x,10,4,3,7)
                oval(x,10,2,1,2)
            shape(10,(22,25),(27,20),(26,14),(35,21),(35,26))
            for x,y,r in ((29,24,7),(27,31,13),(27,39,18)):
                oval(x,y,r+1,7,1)
                oval(x,y,r,6,10)
                oval(x,y-2,r-1,4,11)
                oval(x-4,y-3,max(2,r//3),1,12)
            for x in (21,33):
                oval(x,32,4,5,9)
                oval(x,33,2,3,1)
                box(x,31,1,1,9)
            shape(9,(21,39),(33,39),(30,42),(26,43),(23,42))
        elif index==3:
            # Drawn curtains and a rightward exit arrow.
            for x in (4,8,44,48):
                box(x,3,4,49,5 if x%8 else 10)
            oval(28,31,18,17,1)
            oval(28,31,17,16,6)
            oval(27,29,15,13,7)
            crown(28,8)
            oval(28,21,4,3,10)
            oval(27,22,2,2,7)
            for x in (21,35):
                oval(x,30,5,4,9)
                oval(x+(2 if x<28 else -2),30,2,3,1)
            stroke(16,24,24,27,3,1)
            stroke(29,27,37,24,3,1)
            oval(28,38,5,3,13)
            oval(28,38,3,2,15)
            oval(28,41,3,3,13)
            oval(28,41,1,1,7)
            for y in (33,39,45): box(4,y,y-27,2,9)
            shape(1,(31,39),(40,39),(40,32),(53,43),(40,53),(40,47),(31,47))
            shape(8,(32,41),(42,41),(42,36),(50,43),(42,49),(42,45),(32,45))
        elif index==4:
            # Wide racing grille and reflected sky under the chequered flag.
            for y in range(3):
                for x in range(12):
                    box(x*4+4,4+y*4,4,4,9 if (x+y)%2 else 1)
            shape(10,(3,53),(22,21),(34,21),(53,53))
            for x in (10,39):box(x,36,8,11,1)
            shape(1,(7,41),(8,31),(14,26),(18,18),(38,18),(42,26),(48,31),(49,41))
            shape(5,(8,38),(10,30),(15,27),(19,19),(37,19),(41,27),(46,30),(48,38))
            shape(2,(16,27),(20,20),(36,20),(40,27))
            shape(4,(18,26),(21,21),(34,21),(24,26))
            shape(6,(11,31),(16,27),(40,27),(45,31))
            box(26,19,4,1,8)
            box(26,27,4,6,8)
            box(9,33,38,6,13)
            box(10,34,10,3,8)
            box(36,34,10,3,8)
            for x in (12,17,38,43):oval(x,35,2,2,9)
            box(21,34,14,5,1)
            for x in range(22,35,3):box(x,35,1,3,11)
            box(8,40,40,2,12)
            box(24,40,8,4,7)
            shine(46,33)
        elif index==5:
            # A stack of chips with dripping cheese, salsa and pepper rings.
            for x in range(4,52,8):box(x,5,4,32,3)
            oval(28,42,24,8,1)
            oval(28,40,24,8,9)
            oval(28,39,21,6,11)
            for x,y in ((26,8),(15,17),(39,18),(27,24)):
                shape(10,(x-13,y+19),(x,y),(x+12,y+19))
                shape(7,(x-11,y+18),(x,y+2),(x+10,y+18))
                stroke(x-9,y+16,x,y+3,1,8)
                for dx,dy in ((0,8),(3,13),(-4,15)):box(x+dx,y+dy,2,1,12)
            for x,y in ((16,24),(28,18),(39,29),(23,35)):
                oval(x,y,8,3,6)
                oval(x,y-1,7,2,7)
                box(x+2,y,3,6,6)
                oval(x+3,y+6,1,2,7)
                box(x-3,y-4,5,4,5)
            for x,y in ((31,24),(14,34),(39,15)):
                oval(x,y,5,4,13)
                oval(x,y-1,4,3,14)
                oval(x,y-1,2,1,10)
                box(x-2,y-3,3,1,15)
            shine(10,12)
            shine(46,9)
        elif index==6:
            # Raked forks, high bars and chrome V-twin at sunset.
            oval(31,23,17,17,7)
            for y in (24,29,34):box(4,y,48,2,4)
            box(3,44,50,8,1)
            for x in (13,42):
                for r,c in ((10,1),(7,9),(6,2),(2,8)):oval(x,36,r,r,c)
            for x,y,u,v in ((13,35,26,35),(26,35,33,21),(33,21,42,36),
                            (33,21,28,12),(28,12,24,12),(13,34,20,27)):
                stroke(x-1,y-1,u-1,v-1,4,1)
                stroke(x,y,u,v,2,9)
            stroke(9,21,18,25,4,1)
            box(18,25,10,4,1)
            oval(27,23,7,4,10)
            oval(27,22,6,3,5)
            box(24,20,6,1,8)
            oval(36,20,3,3,1)
            oval(37,20,2,2,9)
            oval(24,34,5,5,1)
            oval(24,34,3,3,12)
            for y in (37,40):box(8,y,19,2,9)
            shine(45,13)
        elif index==7:
            # Prize pig and a blue ribbon at the midway.
            for x in range(3,49,6):
                y=5+(x-26)**2//90
                oval(x,y,1,1,8)
            for x in (12,44):
                oval(x,19,8,11,10)
                oval(x,18,7,9,12)
                oval(x,19,4,6,11)
            oval(28,30,21,18,10)
            oval(28,29,20,17,11)
            oval(27,27,18,14,12)
            for x in (19,36):
                oval(x,25,3,4,1)
                box(x,23,2,2,9)
            oval(27,35,11,8,10)
            oval(27,34,10,7,5)
            oval(27,32,9,5,6)
            for x in (23,31):oval(x,33,2,3,10)
            shape(13,(38,39),(48,38),(52,51),(45,48),(37,52))
            oval(44,40,8,8,13)
            oval(44,39,7,7,15)
            oval(44,39,6,6,14)
            box(43,35,3,9,8)
            box(41,37,2,2,8)
            box(41,43,7,1,8)
            shine(28,8)
        elif index==12:
            # A mustard stripe, windscreen and the cruiser's red-blue lights.
            for x,y in ((4,16),(12,10),(21,13),(36,9),(45,14)):
                box(x,y,8,25,10)
                for j in range(y+2,26,5): box(x+2,j,3,2,11)
            box(3,38,50,15,1)
            for x in (4,23,42): box(x,47,10,2,7)
            for x,c in ((7,5),(15,15)):
                box(x,18,7,5,c)
                box(x+1,18,5,1,9)
                shine(x+3,16)
            box(6,23,18,2,1)
            shape(1,(24,26),(28,16),(38,16),(44,26))
            shape(15,(26,26),(29,18),(37,18),(41,26))
            stroke(30,23,34,19,1,9)
            for r,c in ((8,1),(7,13),(6,5)):
                for x in (12,44): oval(x,30,r,r,c)
                box(12,30-r,32,2*r+1,c)
            for x in range(10,46):
                box(x,27+int(2*sin(x*.7)),1,2,8)
            for x in (16,40):
                oval(x,35,9,6,6)
                oval(x,34,9,5,7)
            box(16,31,24,10,6)
            box(16,30,24,9,7)
            box(13,31,29,2,8)
            box(44,34,4,2,9)
            for x in (16,39):
                for r,c in ((6,1),(4,11),(2,9)): oval(x,40,r,r,c)
        else:
            p=(tug_cover,wig_cover,pink_cover,carol_cover)[index-8]

        for offset,ink in ((0,1),(1,8),(2,1)):
            size=56-2*offset
            for edge in (offset,55-offset):
                box(offset,edge,size,1,ink)
                box(edge,offset,1,size,ink)
        assert all(len(row)==56 for row in p)
        for y in range(7):
            for x in range(7):
                tile=tile_at(p,8*x,8*y)
                pos=32*(4+8*((index%8)//4)+y)+1+8*(index%4)+x
                table[pos]=tiles.setdefault(tile,len(tiles)) | ((ramp+3)<<10)
    assert len(tiles)<=512
    pages['gallery_two_tiles']=b''.join(tiles_4bpp(t) for t in tiles)
    pages['gallery_two_map']=pack('<1024H',*table)
    return pages
