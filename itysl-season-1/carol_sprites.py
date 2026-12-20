"""The winter brigade and its phosphorescent adversaries."""


def brigade(canvas, rect, ellipse, polygon, tile_at, tiles_4bpp, palette):
    base,extra=canvas(128,128),canvas(128,64)
    colors=[
        '000000 0c1024 461e28 813d2e b75c3e e38c5d 262d43 464d60 818797 c7d2df 07448a 08a8de 88f7ff e93636 ffb938 fffff8',
        '000000 190e24 573854 9c7d80 dbbb97 fff3c6 2c1843 693277 b75085 ff94af 286751 6bc849 d2ff51 f6324e ffc537 fffff5',
        '000000 0d0a1d 42234d 985e83 cab199 fff1c2 211636 4d2568 9334a8 f876fa 007054 22dd78 c7ff49 ff3244 ffb53b fffff9',
        '000000 160f26 56213a ab2938 ff6025 ffad26 272456 2353b4 2197f4 8aecff 07664d 20ca53 bfff33 ff245d ffe44c ffffff',
        '000000 160f26 45232a 904338 dc825a ffc592 1e2537 404661 8493a5 d0ced2 68173a b92940 ff5450 be7528 ffda63 fffff2']
    def b(x,y,w,h,c): rect(p,x,y,w,h,c)
    def e(x,y,w,h,c): ellipse(p,x,y,w,h,c)
    def poly(c,*q): polygon(p,q,c)
    def line(x,y,u,v,c,r=0):
        n=max(1,abs(u-x),abs(v-y))
        for i in range(n+1):
            a=x+round((u-x)*i/n)
            z=y+round((v-y)*i/n)
            if r: e(a,z,r,r,c)
            else: p[z][a]=c
    def stamp(slot,dst=base):
        x=slot%4*32
        for y,row in enumerate(p):
            assert len(row)==32
            dst[slot//4*32+y][x:x+32]=row
    def star(x,y,c,r=3):
        b(x-r,y,2*r+1,1,c)
        b(x,y-r,1,r*2+1,c)
        b(x-1,y-1,3,3,15)

    # Heavy greaves alternate between extension, heel lift and foot plant.
    phases=[((9,24,4,29),(20,24,23,29)),((10,25,5,24),(19,24,17,29)),
            ((22,22,23,28),(12,24,5,29)),((20,24,19,29),(13,24,9,25)),
            ((9,24,4,23),(21,21,22,25)),((10,24,7,29),(20,25,21,29))]
    for i in range(6):
        p=canvas(32,32)
        for j,(kx,ky,x,y) in enumerate(phases[i]):
            for r,c in ((3,1),(2,7 if j else 6)):
                line(14,19,kx,ky,c,r)
                line(kx,ky,x,y-1,c,r)
            b(kx-2,ky-1,5,3,9 if j else 7)
            b(kx+1,ky-1,2,1,9)
            b(x-2,y-1,8,4,1)
            b(x-1,y-1,6,2,8)
            b(x,y,4,1,7)
        d=int(i in (1,3))
        # Reactor pack, raised metal collar and lamp above the exposed face.
        b(3,5+d,10,14,1)
        b(4,6+d,7,11,7)
        for y in (7,10,13): b(4,y+d,3,1,12)
        e(14,15,10,8,1)
        e(14,14,9,7,7)
        b(10,19,10,2,8)
        b(14,20,4,1,11)
        e(16,9+d,10,9,1)
        e(16,9+d,9,8,8)
        e(16,9+d,8,7,6)
        e(17,10+d,7,7,1)
        b(13,1+d,9,3,10)
        b(14,1+d,7,2,15)
        e(17,9+d,5,5,3)
        e(18,8+d,4,4,4)
        b(16,5+d,3,1,5)
        for x in (16,20):
            b(x-1,7+d,3,1,2)
            b(x-1,8+d,2,1,15)
            b(x,8+d,1,1,1)
        b(18,9+d,2,1,5)
        b(17,11+d,4,1,2)
        b(18,12+d,2,1,5)
        # Riveted shoulder and oversized forearm cannon.
        e(8,13+d,6,6,1)
        e(8,12+d,5,5,7)
        b(4,9+d,8,4,8)
        b(5,9+d,6,1,9)
        b(5,11+d,2,1,14)
        b(8,11+d,2,1,13)
        if i==5:
            for r,c in ((3,1),(2,8),(1,6)):
                line(16,19,28,3,c,r)
            line(15,17,27,2,9)
            line(19,15,25,7,11)
            line(26,1,30,5,1,1)
            line(27,1,30,4,12)
        else:
            b(10,14,17,7,1)
            b(11,15,14,4,7)
            b(11,15,12,1,9)
            b(22,14,10,5,1)
            b(22,15,9,2,8)
            b(30,15,2,3,12)
            for x in (13,16,19): b(x,17,2,1,11)
            b(26,14,2,5,6)
        stamp(i)

    for i in (6,7):
        p=canvas(32,32)
        for x in ((6,22) if i==6 else (10,17)):
            line(14,21,x,29,1,2)
            b(x,29,5,3,1)
        poly(1,(11,11),(20,12),(23,23),(4,27))
        poly(7,(12,11),(18,13),(21,22),(6,25))
        b(15,15,4,7,10)
        for y in (17,20):b(16,y,1,1,14)
        e(16,11,6,5,4)
        b(15,8,6,6,5)
        b(20,11,4,2,4)
        b(18,10,2,1,1)
        b(17,13,4,1,1)
        e(11,11,3,3,9)
        b(11,0,11,8,1)
        b(12,1,2,6,7)
        b(11,5,11,2,11)
        b(8,7,17,2,1)
        line(12,15,3,12 if i==6 else 16,11,1)
        x=27 if i==6 else 23
        line(x,16,x-2,30,13,1)
        line(x,16,x-2,29,14)
        e(x,16,2,2,14)
        line(13,16,19,19,1,2)
        line(18,19,x-1,17,7,2)
        e(x-2,17,2,2,5)
        stamp(i)

    def bone(x,y,u,v):
        line(x,y,u,v,1,1)
        line(x,y,u,v,5)
        for q,t in ((x,y),(u,v)): b(q-1,t,2,2,4)
    def skull(x,y):
        e(x,y,7,6,1)
        e(x,y,6,5,4)
        e(x-1,y-1,5,4,5)
        b(x-6,y+2,9,5,1)
        for dx in (-5,-2,1): b(x+dx,y+4,2,2,5)
        for dx in (-5,0):
            e(x+dx,y,2,2,1)
            b(x+dx-1,y,2,1,13)
        b(x-3,y+2,2,1,1)
        b(x+2,y-4,2,1,15)
    for i in range(8,13):
        p=canvas(32,32)
        if i==10:
            for x in (13,18,23):
                bone(x,21,x+5,17)
                bone(x+5,17,x+2,29)
                b(x-1,29,5,2,5)
            bone(8,22,25,18)
            skull(8,21)
        else:
            for x in ((6,25) if i==8 else (10,20)):
                bone(16,21,x-3,25)
                bone(x-3,25,x,29)
                b(x-4,29,5,2,5)
            bone(14,12,17,22)
            for y in (14,17,20):
                b(11,y,10,2,4)
                b(12,y,6,1,5)
            if i==11:
                bone(20,14,22,20)
                b(1,15,17,6,1)
                b(1,16,15,3,7)
                b(1,15,3,5,13)
                b(6,16,8,1,9)
            else:
                bone(12,14,5,16)
                bone(5,16,3,12)
                bone(20,14,25,18)
                bone(25,18,23,23)
            if i==12:
                poly(7,(11,12),(20,13),(27,27),(6,27))
                b(10,19,12,2,9)
                e(21,6,5,5,8)
            skull(13,7)
            if i==11:
                b(10,10,11,3,7)
                b(10,10,10,1,9)
                b(18,9,2,2,13)
            if i==12:
                b(8,1,12,2,8)
                b(11,0,5,4,9)
                b(15,11,3,1,13)
        stamp(i)
    p=canvas(32,32)
    for x,y,r,c in ((16,18,12,1),(16,18,11,7),(15,17,10,9)):
        e(x,y,r,r+1,c)
    e(16,12,8,10,9)
    e(14,13,6,8,5)
    for x,y in ((10,18),(18,23),(20,10)):e(x,y,2,3,7)
    b(14,6,2,3,15)
    stamp(13)

    for i in (14,15):
        p=canvas(32,32)
        for r,c in ((14,1),(13,14 if i==14 else 9),(11,1),(10,6)):
            e(16,16,r,r,c)
        if i==14:
            for y in (9,16,23):
                line(9,16,21,y,5,1)
                e(21,y,2,2,14)
        else:
            line(8,23,23,8,8,2)
            line(8,23,23,8,15)
            star(21,10,9)
        stamp(i)

    # The engine of the skeleton army, its furnace visible between the ribs.
    p=canvas(64,64)
    for x in (21,44):
        line(x,46,x-5,57,1,5)
        line(x,46,x-5,57,4,3)
        e(x-6,59,8,4,1)
        e(x-7,58,7,3,7)
        b(x-11,57,6,1,9)
    for x in (11,53):
        line(31,30,x,32,1,6)
        line(31,30,x,32,4,4)
        line(x,32,x-4,48,1,5)
        line(x,32,x-4,48,3,3)
        line(x,32,x-4,48,5)
        e(x,30,9,8,1)
        e(x,30,8,7,7)
        e(x,28,6,4,8)
        poly(5,(x-3,27),(x-6,15),(x+2,25))
        for j in (-3,0,3):
            b(x-5+j,46,3,8,1)
            b(x-5+j,47,2,6,5)
    e(31,38,16,15,1)
    e(31,37,12,13,10)
    e(31,37,8,11,11)
    for y in (31,36,41,46):
        for side in (-1,1):
            for r,c in ((2,2),(1,5)):
                line(31+side*4,y+2,31+side*13,y-1,c,r)
            b(31+side*4,y,2,2,15)
    e(31,37,3,6,12)
    b(30,34,2,6,15)
    # Horns, angled glowing sockets, cracked cheek plates and uneven teeth.
    for x,u in ((20,6),(41,55)):
        poly(7,(x,19),(u,10),(u,1),(x,10))
        poly(9,(x,15),(u,8),(u,2),(x,12))
    e(30,14,17,14,1)
    e(30,14,16,13,11)
    e(30,14,15,12,4)
    e(29,12,14,10,5)
    b(18,20,22,9,1)
    b(19,21,20,6,2)
    for x in (20,24,28,32,36):
        b(x,20,3,4,5)
        b(x,25,3,2,4)
    for x,side in ((21,-1),(34,1)):
        e(x,14,6,5,1)
        e(x,15,4,3,10)
        line(x-side*3,16,x+side*3,13,12,1)
        b(x-1,14,2,2,15)
        line(x-side*5,12,x+side*5,7,3,1)
        line(x-side*5,11,x+side*5,6,5)
    poly(1,(25,19),(28,14),(30,19))
    line(30,2,27,6,3)
    line(27,6,30,7,3)
    line(30,7,28,10,3)
    for y,row in enumerate(p): extra[y][:64]=row

    p=canvas(32,32)
    e(16,19,12,12,1)
    e(16,19,11,11,9)
    e(16,19,10,10,10)
    e(16,21,9,7,11)
    b(10,4,13,11,9)
    b(12,4,9,11,10)
    b(9,3,15,4,1)
    b(10,3,13,2,14)
    for x,y in ((10,18),(18,17),(15,24),(17,11)):
        e(x,y,2,2,12)
        b(x-1,y-1,2,1,15)
    star(24,11,14)
    stamp(2,extra)
    p=canvas(32,32)
    for r,c in ((15,13),(12,5),(9,14),(6,15)):
        for dx,dy in ((1,0),(0,1),(1,1),(-1,1)):
            poly(c,(16-r*dx,16-r*dy),(16+dy*4,16-dx*4),
                 (16+r*dx,16+r*dy),(16-dy*4,16+dx*4))
    stamp(3,extra)

    for i in range(8):
        p=canvas(8,8)
        if i==0:
            b(0,2,7,4,5); b(2,3,6,2,15)
        elif i==1:
            b(1,1,6,6,1); b(0,2,8,4,1); b(2,0,4,8,1)
            b(1,2,6,4,13); b(2,1,4,6,13); b(3,2,2,4,15); b(2,3,4,2,15)
        elif i==2:
            b(0,2,8,4,8); b(0,3,8,2,15)
        elif i==3:
            e(4,4,3,3,14); e(4,4,2,2,15)
        elif i==4:
            e(3,3,3,3,5); star(3,3,14)
        elif i==5:
            line(1,6,6,1,15,1); b(0,4,2,2,15); b(5,2,3,2,15)
        elif i==6:
            b(2,0,4,5,13); b(2,6,4,2,13); b(3,0,1,4,15)
        else: star(4,4,9)
        for y,row in enumerate(p):
            extra[32+y][64+i*8:72+i*8]=row

    def encode(sheet):
        return b''.join(tiles_4bpp(tile_at(sheet,x,y))
                        for y in range(0,len(sheet),8) for x in range(0,128,8))
    return {'carol_objs':encode(base),'carol_extra':encode(extra),
            'carol_paint':b''.join(palette([tuple(bytes.fromhex(c)) for c in row.split()])
                                  for row in colors)}
