"""Side-on stunt bike, traffic souvenirs, and road effects."""

def sprites(canvas, rect, ellipse, polygon, tile_at, tiles_4bpp, palette):
    sheet = canvas(128,128)
    colors = b''.join(palette([tuple(bytes.fromhex(c)) for c in row.split()]) for row in (
        '000000 0b0a17 212337 37517d 8ea6c8 fff8de ea2548 941633 ffdd57 f98930 ffc797 c97963 50ceff 475571 6f8097 fffefe',
        '000000 100e20 25293a 395580 8badcb fff7d1 ff5048 b52b47 ffe364 ff9c32 ff96bf db477c 53dcef 187ba3 61e9ac ffffff',
        '000000 100f21 3d4461 667596 9cb6dc fff4d6 ff4f41 982435 ffdb40 ff8829 ffc298 bf765d 4ae3ff a1afc9 d7e3ff ffffff'))
    def put(i):
        for y,row in enumerate(p):
            x=32*(i%4)
            sheet[32*(i//4)+y][x:x+32]=row

    def line(x,y,u,v,c):
        n=max(abs(x-u),abs(y-v),1)
        for j in range(n+1):
            p[round(y+(v-y)*j/n)][round(x+(u-x)*j/n)]=c

    def box(x,y,w,h,c):
        rect(p,x,y,w,h,c)

    def disk(x,y,r,c):
        ellipse(p,x,y,r,r,c)

    def wheel(x,y,r,spin=False):
        disk(x,y,r,1)
        disk(x,y,r-1,2)
        disk(x,y,r-2,4)
        if r>3:
            disk(x,y,r-3,1)
            if spin:
                line(x-1,y-1,x+1,y+1,4)
                line(x-1,y+1,x+1,y-1,4)
            else:
                line(x-2,y,x+2,y,4)
                line(x,y-2,x,y+2,4)
        box(x-1,y-r+1,3,1,13)
        box(x,y,1,1,15)
        box(x-1,y+r-1,3,1,3)

    # Leave the tire circles undistorted when changing fork angle.
    for pose in range(7):
        p=canvas(32,32)
        spin=pose in (1,3)
        for x in (6,25):
            wheel(x,26,5,spin)
        for dy,c in [(1,1),(0,4)]:
            line(6,26+dy,16,24+dy,c)
            line(25,26+dy,21,14+dy,c)
            line(14,25+dy,21,17+dy,c)
        line(24,22,22,18,15)
        line(22,14,19,13,4)
        box(18,13,4,1,1)
        box(22,15,4,4,1)
        box(23,16,3,2,8)
        box(25,16,1,2,15)
        polygon(p,[(0,22),(3,18),(8,18),(12,22),(9,21),(3,21)],7)
        box(2,19,7,1,6)
        box(0,19,3,1,9)
        box(6,17,9,3,1)
        box(6,17,8,1,13)
        ellipse(p,17,18,5,3,7)
        ellipse(p,18,17,3,2,6)
        box(17,16,3,1,15)
        line(16,18,20,17,8)
        for x in (12,17):
            box(x,21,4,5,1)
            for y in (21,23,25):
                box(x,y,3,1,4)
        disk(15,25,3,2)
        disk(15,25,2,4)
        box(14,24,2,1,15)
        box(2,27,13,2,13)
        box(2,27,12,1,15)
        box(1,27,2,2,1)
        if pose==6:
            put(pose)
            continue
        # Bent denim knee and boot on the peg.
        polygon(p,[(8,17),(12,16),(18,19),(17,25),(14,25),(14,21),(9,20)],1)
        line(10,18,16,20,3)
        line(11,17,16,19,13)
        box(15,20,2,4,3)
        box(14,24,6,2,1)
        box(15,25,5,1,4)
        box(15,23,2,1,14)
        bob=3 if pose==3 else 0
        polygon(p,[(7,18),(8,10),(13,9),(16,13),(14,18)],2)
        box(12,12,2,5,13)
        box(14,13,1,4,4)
        # Long flowing hair, red paisley, and little pointed goatee.
        for y,row in enumerate((
                '....1666661..','...165666561.','..1766656661.',
                '..166667aaa1.','..11711ba111.','..1211babfc1.',
                '.11211bbaaaa1','.12111bbaab1.','1121111baa61.',
                '1211121b1111.','21112111b11..','1112111111...',
                '12111111.....','1112111......','11.111.......')):
            offset=5 if y<7 else (4 if spin else 5)
            for x,k in enumerate(row):
                if k!='.':
                    p[y+bob+2][x+offset]=int(k,16)
        line(7,5+bob,3,4+2*bob,6)
        line(7,5+bob,4,7-bob,7)
        line(8,10,2,11+2*bob,1)
        line(6,13,1,14-bob,1)
        if pose==5:
            line(12,13,19,10,1)
            box(18,5,3,7,2)
            box(18,6,1,5,4)
            box(18,3,4,3,10)
            box(17,3,1,2,11)
            box(18,1,1,3,10)
            box(21,1,1,3,10)
        else:
            for dy,c in ((0,13),(1,2),(2,1)):
                line(10,12+dy+bob,15,14+dy+bob,c)
                line(15,14+dy+bob,19,12+dy,c)
            box(18,12,3,2,10)
            box(18,14,3,1,11)
        if pose in (2,3,4):
            src=p
            p=canvas(32,32)
            # Inverse sample around the chassis. The rear wheel stays planted on takeoff.
            co,si,tx,ty={2:(.906,-.423,15,20),3:(.966,.259,16,21),
                         4:(-.819,.574,16,11)}[pose]
            for y in range(32):
                for x in range(32):
                    u=round(16+(x-tx)*co+(y-ty)*si)
                    v=round(24-(x-tx)*si+(y-ty)*co)
                    if 0<=u<32 and 0<=v<32:
                        p[y][x]=src[v][u]
            if pose!=4:
                for cx in (6,25):
                    wheel(round(tx+(cx-16)*co-2*si),round(ty+(cx-16)*si+2*co),5,spin)
        put(pose)

    p=canvas(32,32)
    for x in (7,24):
        disk(x,24,7,1)
        disk(x,24,6,5)
        disk(x,24,5,0)
        for a,b in ((4,4),(4,-4),(0,5),(5,0)):
            line(x-a,24-b,x+a,24+b,13)
    for x,y,u,v in ((7,24,12,15),(12,15,15,25),(15,25,7,24),(15,25,21,15),
                    (12,15,21,15),(20,11,24,24),(20,11,24,10)):
        line(x,y+1,u,v+1,1)
        line(x,y,u,v,8)
    line(11,12,12,15,5)
    box(8,11,7,2,1)
    box(9,11,5,1,14)
    box(23,9,3,2,6)
    disk(15,25,2,4)
    line(15,25,17,28,5)
    put(7)

    for i in (8,9):
        p=canvas(32,32)
        if i==8:
            polygon(p,[(1,22),(3,18),(7,17),(11,12),(20,12),(25,18),
                       (30,20),(31,27),(1,27)],7)
            box(2,20,28,4,6)
            polygon(p,[(8,18),(12,13),(19,13),(24,18)],12)
            line(9,17,22,17,13)
            box(15,13,2,6,7)
            box(11,12,9,1,5)
            box(3,19,21,1,9)
            box(15,20,3,1,5)
        else:
            box(1,8,30,19,9)
            box(2,9,28,15,8)
            box(2,8,28,1,5)
            for x in range(3,29,7):
                box(x,11,6,7,1)
                box(x+1,12,5,5,13)
                box(x+1,12,5,3,12)
                line(x+1,14,x+3,12,5)
            box(2,20,28,2,2)
            box(18,12,4,14,2)
            box(19,13,2,11,13)
        box(1,26,30,2,1)
        box(0,25,32,1,4)
        box(28,21,3,2,5)
        box(1,21,2,2,7)
        for x in (7,24):
            wheel(x,27,4)
        put(i)
    p=canvas(32,32)
    for x in (9,24):
        wheel(x,28,3)
    for dy,c in ((1,1),(0,5)):
        line(8,27+dy,25,18+dy,c)
        line(23,27+dy,5,12+dy,c)
        line(2,12+dy,6,12+dy,c)
    polygon(p,[(6,15),(29,15),(25,22),(11,22)],11)
    box(9,17,18,2,10)
    for x in (12,18,24):
        box(x,17,2,2,5)
    polygon(p,[(16,15),(18,9),(22,6),(26,7),(29,10),(30,15)],11)
    for x,y in ((19,9),(22,7),(26,8)):
        line(18,15,x,y,10)
    box(6,14,24,2,5)
    disk(17,15,2,8)
    put(10)
    p=canvas(32,32)
    # One warm panel and a single warning mark. Narrow white stripes
    # alternated light/dark every frame as the fence crossed the road.
    for x in (5,24):
        box(x,15,3,16,1)
        box(x,17,2,13,4)
        box(x-3,29,9,3,2)
        box(x-3,29,9,1,3)
        disk(x+1,15,3,7)
        disk(x+1,15,2,9)
    box(0,17,32,11,1)
    box(1,18,30,9,7)
    box(1,18,30,7,6)
    box(2,18,28,1,9)
    for x in (4,26):
        box(x,21,2,2,7)
    polygon(p,[(15,12),(17,12),(24,26),(8,26)],1)
    polygon(p,[(16,14),(22,25),(10,25)],8)
    box(15,18,2,4,1)
    box(15,23,2,1,1)
    put(11)

    for i,rows in enumerate((
        ('........','........','........','...33...','..3443..','.344443.','..3333..','........'),
        ('........','...43...','..4dd4..','..44443.','.3444443','34444433','.333333.','........'),
        ('...dd...','..d44d..','.d44443.','34433443','443..343','.33..33.','...33...','........'),
        ('..4..4..','.3....3.','........','3......3','........','..3..3..','........','........'),
        ('..1111..','..1881..','..1581..','11158111','18888881','.188881.','..1991..','...11...'),
        ('...88...','...85...','..8888..','885ff588','985ff589','..8888..','...89...','...99...'),
        ('...f..8.','.8...8..','..f.8...','...f....','..8.f...','.8...8..','8......9','........'),
        ('..1111..','..1551..','..1581..','..1881..','..1991..','..1111..','..1881..','..1111..'))):
        for y,row in enumerate(rows):
            for x,c in enumerate(row):
                if c!='.':
                    sheet[96+y][i*8+x]=int(c,16)
    # Yellow takeoff chevrons on a steel wedge.
    p=canvas(32,32)
    polygon(p,[(0,31),(30,12),(31,12),(31,31)],1)
    polygon(p,[(4,30),(29,15),(29,30)],3)
    for x in (10,18,26):
        box(x,29-(x-8)//2,2,1+(x-8)//2,1)
    line(0,30,30,11,8)
    line(0,31,30,12,9)
    for x in (18,24):
        line(x,6,x+5,2,8)
        line(x+5,2,x+5,6,8)
        line(x+5,2,x+1,2,8)
    put(14)
    # Left half of the welcoming saucer. Reflect to meet at the dome.
    p=canvas(32,32)
    p=canvas(64,36)
    ellipse(p,31,18,16,15,1)
    ellipse(p,31,18,14,13,13)
    ellipse(p,31,18,12,11,12)
    ellipse(p,25,10,4,2,15)
    ellipse(p,31,21,31,10,1)
    ellipse(p,31,20,29,8,3)
    ellipse(p,31,18,27,5,4)
    box(5,19,27,2,5)
    for x in (9,18,27):
        disk(x,23,3,1)
        disk(x,23,2,8)
    p=[row[:32] for row in p[:32]]
    put(15)
    data=b''.join(tiles_4bpp(tile_at(sheet,x,y)) for y in range(0,128,8) for x in range(0,128,8))
    return {'biker_objs':data,'biker_colors':colors}
