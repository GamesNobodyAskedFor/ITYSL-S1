"""Office sprint, prank props, and the family photo finish."""


def props(canvas, rect, ellipse, polygon, tile_at, tiles_4bpp, palette):
    objects, family = canvas(128,128), canvas(128,64)
    inks = [
        '000000 20152b 452635 8a4633 a85646 f29865 ffd39d 2b335a 40598b 719bce bbdff9 9f193d ea3041 ff7881 ffce49 fffff3',
        '000000 221527 451e28 763424 a54828 d86d36 ffba63 1e3b60 167696 40bad7 a7eff7 9f1850 e53178 ff8dab ffe173 fffff4',
        '000000 221328 4e2039 a63a36 a24135 e08461 ffc898 303068 604399 b275d8 94e5ff b71350 ff3f73 ff98aa ffd941 fffff4',
        '000000 181326 47242c a44b30 9c483b e58158 ffcb98 252540 445379 598bb9 a1dbef 81345a c83d49 ff8465 ffda62 fffff3',
        '000000 1d172e 482437 8f3e32 9a4746 eb865e ffd29e 1f4451 207878 54cda5 99ebe7 942854 e94a73 ff96a3 ffce53 fffff5',
    ]

    def box(x,y,w,h,c):
        rect(p,x,y,w,h,c)

    def oval(x,y,w,h,c):
        ellipse(p,x,y,w,h,c)

    def poly(c,*pts):
        polygon(p,pts,c)

    def stroke(a,z,r,c):
        dx,dy=z[0]-a[0],z[1]-a[1]
        steps=max(1,abs(dx),abs(dy))
        for i in range(steps+1):
            x,y=a[0]+round(dx*i/steps),a[1]+round(dy*i/steps)
            if r:
                oval(x,y,r,r,c)
            else:
                p[y][x]=c

    def stamp(i,n=32):
        dest=family if n==64 else objects
        left=i*n%128
        for y,row in enumerate(p):
            assert len(row)==n
            dest[i*n//128*n+y][left:left+n]=row

    def flash(x,y,r):
        box(x-r,y,2*r+1,1,14)
        box(x,y-r,1,r*2+1,14)
        box(x-1,y-1,3,3,15)

    def dad_face(x,y,red=False,smile=False):
        oval(x,y,6,6,1)
        oval(x,y,5,5,11 if red else 4)
        oval(x+1,y,4,5,12 if red else 5)
        oval(x+2,y,4,4,13 if red else 6)
        box(x+5,y+1,3,2,12 if red else 5)
        oval(x-4,y+1,1,2,13 if red else 5)
        box(x-5,y-4,4,4,2)
        box(x-3,y-5,8,2,2)
        box(x-2,y-5,4,1,3)
        for dx in (0,4):
            box(x+dx,y-1,3,2,15)
            box(x+dx+1,y-1,1,2,1)
            box(x+dx-1,y-2,3,1,2)
        if smile:
            box(x,y+3,5,2,1)
            box(x,y+3,4,1,15)
        elif red:
            oval(x+2,y+4,2,1,1)
        else:
            box(x+2,y+3,3,1,1)

    feet = [
        ((9,24,4,29),(21,24,24,30)),
        ((10,24,5,25),(20,24,18,30)),
        ((21,24,25,29),(11,24,5,30)),
        ((20,24,17,30),(15,26,9,25)),
        ((10,23,4,22),(24,21,23,26)),
        (),
        ((10,24,6,30),(20,24,24,27)),
        ((13,24,11,30),(19,24,20,30)),
    ]
    for i in range(8):
        p=canvas(32,32)
        if i==5:
            # The entire silhouette is confined to the bottom fourteen rows.
            box(10,26,20,5,1)
            box(13,27,15,3,8)
            box(28,24,3,7,1)
            box(29,24,1,3,3)
            poly(1,(5,29),(9,21),(20,25),(17,31),(3,31))
            poly(10,(6,28),(10,22),(19,26),(16,30),(5,30))
            box(15,26,8,2,12)
            box(1,29,10,2,5)
            dad_face(8,24)
            stamp(i)
            continue
        for j,(kx,ky,x,y) in enumerate(feet[i]):
            for w,c in ((2,1),(1,8 if j else 7)):
                stroke((15,20),(kx,ky),w,c)
                stroke((kx,ky),(x,y-1),w,c)
            box(x-1,y-1,6,3,1)
            box(x+1,y-1,3,1,3)
        dx=(2,1,2,1,2,0,-2,0)[i]
        near,far=[
            ((6,17),(25,12)),((10,20),(25,15)),
            ((25,12),(6,17)),((24,17),(9,20)),
            ((5,12),(27,8)),((),()),
            ((5,6),(26,10)),((9,21),(24,17))][i]
        for w,c in ((2,1),(1,9)):
            stroke((16,14),far,w,c)
        oval(*far,2,2,5)
        poly(1,(10+dx,10),(20+dx,10),(21,21),(9,21))
        poly(9,(11+dx,11),(19+dx,11),(20,20),(10,20))
        poly(10,(13+dx,11),(19+dx,11),(19,19),(12,19))
        box(11,20,9,2,1)
        box(17,20,2,1,14)
        # The red tie streams behind him until he stops to smile.
        if i==7:
            box(17,12,2,7,12)
        else:
            poly(11,(19+dx,12),(20,15),(11,16),(4,13),(2,10),(9,13))
            stroke((6,12),(15,14),0,12)
        box(18+dx,12,2,2,12)
        elbow=(11,18) if near[0]>15 else (9,16)
        for w,c in ((2,1),(1,10)):
            stroke((14,13),elbow,w,c)
            stroke(elbow,near,w,c)
        oval(*near,2,2,5)
        box(near[0]-1,near[1]-1,3,1,6)
        dad_face(16+dx,6+int(i in (1,3)),i==6,i==7)
        if i==6:
            flash(4,12,3)
            flash(24,4,3)
        if i==7:
            flash(26,8,3)
        stamp(i)

    p=canvas(32,32)
    oval(14,24,14,7,1)
    oval(14,24,13,6,11)
    oval(14,23,12,5,12)
    oval(12,22,9,3,13)
    oval(14,23,7,2,12)
    box(8,20,6,1,15)
    poly(1,(22,22),(27,20),(28,17),(31,18),(30,24),(22,26))
    box(24,22,5,2,12)
    box(28,18,2,5,13)
    box(27,18,4,1,11)
    stamp(8)

    p=canvas(32,32)
    for x,y,r in ((15,19,12),(8,14,6),(21,14,7),(17,22,9)):
        oval(x,y,r,r,1)
    oval(15,19,11,11,2)
    oval(15,17,11,9,3)
    for x,y,r in ((8,14,5),(14,11,5),(22,14,5),(16,18,5),(9,22,4),(22,23,4),(15,26,3)):
        oval(x,y,r,r,4)
        oval(x-1,y-1,r-2,2,5)
        box(x-1,y-2,2,1,6)
        box(x+1,y+1,2,2,2)
    stamp(9)

    p=canvas(32,32)
    oval(17,29,12,2,3)
    for x,y in ((11,13),(3,21)):
        box(x,y,10,8,1)
        oval(x+10,y+4,8,4,1)
        box(x,y+7,18,2,1)
        box(x+1,y+1,8,5,3)
        oval(x+10,y+4,7,3,2)
        box(x+8,y+2,7,2,4)
        box(x+2,y+1,6,1,14)
        box(x+5,y+2,4,1,6)
        box(x+11,y+2,3,1,6)
        box(x+13,y+5,2,5,3)
        box(x+1,y+7,11,1,5)
        box(x+3,y+3,6,1,5)
        box(x+5,y+5,6,1,5)
        box(x+16,y+4,2,7,3)
        box(x+16,y+5,1,4,4)
        box(x+11,y+4,2,4,4)
    stamp(10)

    p=canvas(32,32)
    poly(1,(1,11),(30,15),(23,27),(9,25))
    poly(8,(3,13),(28,16),(22,26),(10,24))
    poly(9,(4,14),(27,17),(23,21),(8,19))
    stroke((3,12),(28,16),1,10)
    for x,y in ((7,11),(12,11),(16,12),(21,13),(26,14)):
        oval(x,y,4,3,14)
        box(x-2,y-1,4,1,15)
    box(9,12,3,7,14)
    box(22,14,3,8,14)
    oval(3,5,2,2,14)
    oval(20,5,3,2,14)
    box(4,15,1,2,15)
    stamp(11)

    p=canvas(32,32)
    # Jane releases the prank with a theatrical follow-through.
    for x in (13,19):
        box(x,21,3,9,5)
        box(x-2,29,5,3,1)
    poly(1,(12,13),(20,13),(24,26),(9,26))
    poly(8,(13,13),(19,13),(22,25),(11,25))
    box(11,19,10,2,11)
    box(15,19,3,1,14)
    for end in ((4,11),(25,21)):
        stroke((16,15),end,2,1)
        stroke((16,15),end,1,9)
        oval(*end,2,2,6)
    oval(17,9,8,8,1)
    oval(18,8,7,7,2)
    oval(23,5,4,4,2)
    oval(15,9,5,6,5)
    oval(14,9,4,5,6)
    poly(2,(10,4),(17,3),(21,10),(15,7))
    box(11,8,6,1,1)
    box(12,9,1,1,1)
    box(16,9,1,1,1)
    box(12,12,4,1,12)
    box(19,11,2,2,14)
    flash(4,4,3)
    # A miniature cutaway in Dad's imagination, with Jane in a cloud.
    jane=p
    p=canvas(32,32)
    for ink,pad in ((1,1),(15,0)):
        for x,y,r in ((9,11,7),(16,8,7),(24,12,6),(21,18,7),(11,19,6),
                      (6,17,5),(6,26,2),(2,29,1)):
            oval(x,y,r+pad,r+pad,ink)
    for y in range(1,24):
        for x in range(1,31):
            if jane[y][x] and p[y][x]==15: p[y][x]=jane[y][x]
    stamp(12)

    p=canvas(32,32)
    for x,y in ((3,8),(9,4),(18,5),(26,3),(28,17),(23,27),(13,28),(4,25)):
        stroke((16,16),(x,y),1,13)
        oval(x,y,2,2,12)
    oval(15,16,11,9,12)
    oval(16,16,8,7,13)
    oval(14,14,5,4,15)
    stamp(13)
    p=canvas(32,32)
    poly(1,(4,11),(28,11),(16,30))
    poly(14,(7,13),(25,13),(16,27))
    box(14,2,5,14,1)
    box(15,3,3,12,12)
    box(15,18,3,3,1)
    stamp(14)
    p=canvas(32,32)
    for dx,dy in ((0,1),(1,0),(1,1),(1,-1)):
        poly(14,(16-15*dx,16-15*dy),(16-3*dy,16+3*dx),
             (16+15*dx,16+15*dy),(16+3*dy,16-3*dx))
    oval(16,16,7,7,15)
    flash(16,16,10)
    stamp(15)

    # All subjects share Dad's 32px scale and baseline. Place the photographer
    # and family in the first row of the extra OBJ sheet.
    p=canvas(64,64)
    for x in (18,28):
        stroke((22,20),(x,30),2,1)
        stroke((22,20),(x,30),1,7)
        box(x-3,30,5,2,1)
    oval(22,16,6,7,1)
    oval(22,16,5,6,8)
    poly(15,(17,13),(23,12),(20,19))
    box(19,13,2,5,12)
    oval(21,7,6,6,1)
    oval(21,7,5,5,5)
    oval(20,8,4,4,6)
    oval(22,5,5,3,2)
    box(24,5,3,5,2)
    box(15,7,6,2,1)
    box(16,7,3,1,15)
    for x in (2,10,16):
        stroke((10,15),(x,30),1,1)
        stroke((10,15),(x,30),0,9)
        box(x-1,31,3,1,1)
    box(6,7,10,9,1)
    box(7,8,8,6,8)
    box(1,8,8,7,1)
    for x in (2,4,6): box(x,9,1,5,9)
    oval(10,4,4,4,1)
    oval(10,4,3,3,9)
    oval(10,4,2,2,10)
    box(9,3,2,2,15)
    stroke((25,15),(22,19),2,7)
    stroke((22,19),(14,13),1,9)
    oval(14,13,2,2,6)
    stamp(0,64)

    p=canvas(64,64)
    def relative(x,y,r,cloth):
        neck=y+r
        for side in (-1,1):
            leg=x+side*3
            box(leg-1,24,3,7,7)
            box(leg-2,30,5,2,1)
            box(leg-1,30,2,1,9)
            stroke((x+side*3,neck+1),(x+side*(r+1),23),1,1)
            stroke((x+side*3,neck+1),(x+side*(r+1),23),0,cloth)
            oval(x+side*(r+1),24,1,1,6)
        poly(1,(x-r+1,neck-1),(x+r-1,neck-1),(x+r+1,26),(x-r-1,26))
        poly(cloth,(x-r+2,neck),(x+r-2,neck),(x+r,25),(x-r,25))
        poly(15,(x-3,neck),(x+3,neck),(x,neck+3))
        box(x,neck+3,1,2,14)
        oval(x,y,r+1,r+1,1)
        oval(x,y,r,r,2)
        oval(x,y+1,r-1,r-1,5)
        oval(x+1,y+1,r-2,r-1,6)
        for dx in (-2,2):
            box(x+dx-1,y,2,2,15)
            box(x+dx,y,1,2,1)
        box(x-1,y+3,3,1,1)
        if cloth==12:
            oval(x+3,y-5,3,2,2)
            box(x+2,y-5,3,1,14)
            box(x+r-1,y,2,6,2)
            box(x+r-1,y+3,1,1,14)
        elif cloth==13:
            oval(x+3,y-3,2,1,12)
            oval(x,y-4,1,1,12)
            box(x+1,y-4,1,2,14)
        else:
            box(x-3,y-3,6,1,3)
    relative(23,7,6,12)
    relative(8,13,4,8)
    relative(38,15,4,13)
    stamp(1,64)

    def encode(sheet):
        return b''.join(tiles_4bpp(tile_at(sheet,x,y))
                        for y in range(0,len(sheet),8) for x in range(0,128,8))
    return {'pink_blush':palette([(180,64,62),(252,112,94),(255,174,136),
                                   (172,35,67),(242,61,85),(255,121,115)]),
            'pink_objs':encode(objects),'pink_family':encode(family),
            'pink_paint':b''.join(palette([tuple(bytes.fromhex(c)) for c in row.split()])
                                  for row in inks)}
