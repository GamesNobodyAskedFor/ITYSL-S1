"""Sunday best, three matching sets of pearls, and five sizes of dessert."""


def pigs(canvas, rect, ellipse, polygon, tile_at, tiles_4bpp, palette):
    cast = canvas(128, 128)
    treats = canvas(128, 64)
    # Keep chocolate, white porcelain and gold identical for all three diners.
    paints = [
        '000000 29162a 502426 873e26 c46d3b ad4560 e87285 ff9ca5 ffd4bc cf2050 703475 c14f9a ff97ec fbb132 ffe38a fffbf0',
        '000000 29162a 502426 873e26 c46d3b a14156 da6777 ff9292 ffc5a6 c92a4b 154565 168892 6bedd8 fbb132 ffe38a fffbf0',
        '000000 29162a 502426 873e26 c46d3b b35075 e983a5 ffb1c0 ffdac9 df286a 383b8c 6174c3 97ceff fbb132 ffe38a fffbf0',
    ]

    def sprite(sheet, slot, size):
        left, top = slot*size % 128, slot*size//128*size
        for y,row in enumerate(p):
            assert len(row) == size
            sheet[top+y][left:left+size] = row

    def oval(x,y,w,h,c):
        ellipse(p,x,y,w,h,c)

    def box(x,y,w,h,c):
        rect(p,x,y,w,h,c)

    def shape(c,*pts):
        polygon(p,pts,c)

    def shine(x,y,r):
        box(x-r,y,r*2+1,1,15)
        box(x,y-r,1,r*2+1,15)

    for pose in range(4):
        p = canvas(64,64)
        down, puff, happy = pose==1, pose==2, pose==3
        y = (30,39,32,26)[pose]
        # Lifting her chin reveals the neck and the raised shoulders.
        oval(31,48,13,9,1)
        oval(31,48,11,7,6)
        if happy:
            for x in (10,52):
                oval(x,53,8,7,1)
                oval(x,53,7,6,10)
                oval(x,50,5,3,12)
        # A scalloped satin collar behind the jowls.
        oval(31,56,26,7,1)
        box(6,56,51,8,1)
        box(8,56,47,8,10)
        oval(31,56,24,6,11)
        for x in range(12,54,6):
            box(x,58,2,6,12)
        for x in range(15,49,4):
            h = 60 - (x-31)**2//36
            oval(x,h,2,2,10)
            oval(x,h,1,1,15)
        oval(31,60,3,3,13)
        oval(31,59,2,2,14)
        box(30,58,2,1,15)

        for side in (-1,1):
            def xx(distance):
                return 31+side*distance

            # Long folded ears, a pearl stud and a hanging gold hoop.
            shape(1,(xx(13),y-13),(xx(21),y-21),(xx(28),y-21),
                  (xx(29),y-11),(xx(24),y),(xx(14),y-3))
            shape(7,(xx(14),y-12),(xx(22),y-19),(xx(27),y-19),
                  (xx(27),y-11),(xx(23),y-2),(xx(14),y-4))
            shape(5,(xx(16),y-9),(xx(25),y-17),(xx(25),y-10),(xx(21),y-3))
            oval(xx(25),y+1,3,5,1)
            oval(xx(25),y+1,2,4,13)
            oval(xx(25),y+1,1,2,1)
            oval(xx(25),y-4,2,2,15)
            box(xx(26),y+2,1,2,14)

        # The upper face remains fairly stationary when the cheeks balloon.
        oval(31,y,23,21,1)
        oval(31,y,22,20,5)
        oval(31,y-1,21,19,7)
        oval(31,y-6,17,11,8)
        oval(31,y-4,18,11,7)
        for side in (-1,1):
            cx = 31+side*(17 if puff else 12)
            radius = 13 if puff else 11
            oval(cx,y+9,radius,12 if puff else 10,1)
            oval(cx,y+9,radius-1,11 if puff else 9,6)
            oval(cx,y+8,radius-1,9 if puff else 8,7)
            oval(cx+side*5,y+7,4,3,6)
            box(cx+side*5-1,y+5,3,1,8)
            if puff:
                box(cx+side*7,y+9,2,1,5)
        oval(31,y+12,15,10,1)
        oval(31,y+11,15,10,6)
        oval(31,y+10,16,9,7)

        # Coiffure, curled fringe and oversized satin bow.
        for x,dy,r in ((17,-12,6),(23,-17,7),(32,-19,7),(41,-16,7),(46,-12,5)):
            oval(x,y+dy,r,r,1)
            oval(x,y+dy,r-1,r-1,2)
            oval(x-1,y+dy-1,r-2,r-3,3)
            box(x-2,y+dy-3,4,1,4)
        by = y-20
        for side in (-1,1):
            cx = 42+6*side
            oval(cx,by-side,6,5,1)
            oval(cx,by-side,5,4,11)
            box(cx-2,by-side-3,5,2,12)
            box(cx-1,by-side+1,3,2,10)
        oval(42,by,3,3,10)
        oval(42,by-1,2,2,13)
        box(41,by-2,2,1,15)

        for side in (-1,1):
            x = 31+10*side
            # A thick cat-eye line and two outer lashes.
            ly = y-3 if down or happy else y-6
            box(x+side*6-1,ly-2,3,2,1)
            box(x+side*7-1,ly,3,1,1)
            if down or happy:
                oval(x,y-2,6,4,11 if happy else 6)
                oval(x,y-1,6,3,1)
                oval(x,y+(1 if happy else -3),5,3,7)
                if down:
                    box(x-3,y-2,7,1,12)
            else:
                oval(x,y-2,6,7,1)
                oval(x,y-1,5,6,15)
                oval(x-side,y+(0 if puff else 1),3,4,1)
                box(x-side-1,y-2,2,2,15)
                box(x-side,y+2,2,1,11)
                box(x-3,y-8,7,1,12)
                box(x-3,y-10,5,1,2)

        # Bright lipstick, a big toothy grin and one stray bit of chocolate.
        if puff:
            oval(31,y+15,5,3,9)
            box(28,y+14,7,2,1)
            box(30,y+17,3,1,8)
        elif down:
            oval(31,y+15,9,3,9)
            box(23,y+14,17,2,1)
            box(26,y+14,11,1,15)
            oval(38,y+17,3,2,3)
            box(41,y+19,2,2,2)
        else:
            w = 12 if happy else 8
            oval(31,y+13,w,8,9)
            oval(31,y+13,w-1,7,1)
            oval(31,y+17,w-3,2,6)
            box(33-w,y+11,2*w-3,2 if happy else 1,15)
            if happy:
                box(23,y+13,16,2,15)
                box(30,y+12,1,2,1)
        oval(31,y+5,10,7,5)
        oval(31,y+4,9,6,8)
        oval(31,y+5,9,5,6)
        box(27,y,9,1,8)
        for x in (27,35):
            oval(x,y+5,2,3,5)
            oval(x,y+5,1,2,1)

        # Cloven hooves on the counter or flung up in triumph.
        for side in (-1,1):
            hx = 31 + side*(26 if happy else 16 if down else 22)
            hy = 19 if happy else 57
            if happy:
                box(hx-3,20,7,34,1)
                box(hx-2,21,5,32,6)
                box(hx-1,24,2,23,8)
                box(hx-3,35,7,4,13)
                box(hx-3,36,7,1,14)
            else:
                oval(hx,56,7,7,1)
                oval(hx,56,6,6,8)
            for dx in (-2,2):
                oval(hx+dx,hy,3,5,1)
                oval(hx+dx,hy,2,4,2)
                box(hx+dx-1,hy-2,2,2,4)
        if happy:
            shine(11,6,3)
            shine(55,43,3)
        sprite(cast,pose,64)

    for i in range(8):
        p = canvas(32,32)
        if i<5:
            oval(16,27,15,4,1)
            oval(16,26,15,4,15)
            oval(16,26,13,3,13)
            oval(16,26,12,2,14)
            # Each upgrade adds a tier, but the same curled peak stays on top.
            for tier in range(i+1):
                w = 6+2*(i-tier)
                y = 23-4*tier
                x = 16+(tier%2)
                oval(x,y,w,4,1)
                oval(x,y,w-1,3,2)
                oval(x,y-1,w-2,2,3)
                box(x-w+3,y-1,3,1,4)
            shape(1,(11,y),(15,y-4),(14,y-7),(20,y-4),(21,y))
            shape(3,(13,y),(16,y-3),(16,y-5),(19,y-3),(20,y))
            box(17,y-3,2,1,4)
            for x in (14,19):
                oval(x,22,2,2 if i==0 else 3,15)
                box(x,21,2,3,1)
            box(15,25,4,1,15)
        elif i==5:
            for x in (7,17):
                shape(9,(x+2,14),(x+10,14),(x+7,31),(x+3,27),(x-1,30))
            for r,c in ((12,1),(11,13),(9,14),(8,11),(7,10)):
                oval(16,12,r,r,c)
            box(15,7,3,10,15)
            box(13,8,3,2,15)
            box(13,16,7,2,15)
            shine(24,5,3)
        elif i==6:
            for x,y in ((8,8),(23,16),(11,25)):
                shape(13,(x,y-6),(x+2,y-2),(x+6,y),(x+2,y+2),
                      (x,y+6),(x-2,y+2),(x-6,y),(x-2,y-2))
                shine(x,y,3)
        else:
            shape(1,(1,6),(10,13),(16,3),(22,13),(31,6),(28,27),(4,27))
            shape(13,(3,9),(11,16),(16,6),(21,16),(29,9),(26,25),(6,25))
            box(6,21,21,2,14)
            for x,y in ((3,7),(16,4),(28,7)):
                oval(x,y,3,3,13)
                oval(x,y,2,2,14)
            oval(16,17,3,4,9)
            box(15,15,2,2,15)
            shine(24,22,3)
        sprite(treats,i,32)

    def encode(sheet):
        return b''.join(tiles_4bpp(tile_at(sheet,x,y))
                        for y in range(0,len(sheet),8) for x in range(0,128,8))
    return {'hog_objs':encode(cast),'hog_food':encode(treats),
            'hog_paint':b''.join(palette([tuple(bytes.fromhex(c)) for c in row.split()])
                                 for row in paints)}
