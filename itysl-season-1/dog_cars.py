"""Side-view chase vehicles, menswear and breakaway shop glass."""
def sprites(canvas, rect, ellipse, polygon, tile_at, tiles_4bpp, palette):
    sheet=canvas(128,128)
    colors=b''.join(palette([tuple(bytes.fromhex(c)) for c in row.split()]) for row in (
        '000000 110f20 29283e 495070 919fb9 e0e6f3 fffff5 8a2333 d92d32 ff6540 ffdd32 a34a29 e68a31 ffc76a 1778d1 76e5fc',
        '000000 131229 2a2646 41456e 7d89ad cddae9 fffdf2 a5233a f0522f ff9035 ffd960 0a5467 0e9699 58dfcc 9f4976 ec8094',
        '000000 161632 343452 535579 889abe bed2e4 fffdf4 81374a eb5953 ffaf49 ffe68a 154872 277baa 51c5dd 99ebf3 d8fdff'))
    def store(i):
        x,y=i%4*32,i//4*32
        # Keep the existing tile slots and tire baseline at three-quarter scale.
        if i in (0,2,4,6,10):
            width=len(p[0])*3//4
            x+=(len(p[0])-width)//2
            for j in range(24):
                row=p[(4*j+2)//3]
                sheet[y+8+j][x:x+width]=[row[(4*k+2)//3] for k in range(width)]
            return
        for j,row in enumerate(p):
            sheet[y+j][x:x+len(row)]=row
    def b(*args): rect(p,*args)
    def e(*args): ellipse(p,*args)
    def poly(c,*pts): polygon(p,list(pts),c)
    def line(x,y,u,v,c):
        n=max(abs(u-x),abs(v-y),1)
        for j in range(n+1):
            p[round(y+(v-y)*j/n)][round(x+(u-x)*j/n)]=c
    def wheel(x,spin):
        for r,c in ((6,1),(5,2),(4,1),(3,4),(2,2)): e(x,25,r,r,c)
        for d in (-1,1):
            line(x-2,25+2*d,x+2,25-2*d,4) if spin else line(x-2,25,x+2,25,4)
        if not spin: b(x,23,1,5,4)
        b(x,25,1,1,6)
        b(x-2,20,4,1,3)
    for spin in (0,1):
        p=canvas(64,32)
        # Curved frank with a raised nose, glazed highlights and mustard.
        b(7,16,50,12,1)
        for x in range(1,63):
            y=round(3-(x-31)**2/305)
            end=max(0,8-x,x-55)
            d=7-round((49-end*end)**.5)
            b(x,y+d+1,1,16-2*d,1)
            if d<6:
                b(x,y+d+2,1,14-2*d,7)
                b(x,y+d+2,1,10-d,8)
                b(x,y+d+3,1,2,9)
        for x in range(7,39,8):
            for j in range(8):
                y=7+min(j,8-j)
                b(x+j,y,1,3,11)
                b(x+j,y,1,2,10)
        b(6,3,6,1,13)
        # Sloped windscreen and side window.
        poly(1,(39,6),(49,6),(55,15),(38,15))
        poly(14,(40,7),(48,7),(53,14),(39,14))
        poly(15,(41,7),(48,7),(50,10),(40,10))
        line(43,7,40,11,6)
        b(46,7,1,7,2)
        for x in range(3,61):
            end=max(0,10-x,x-53)
            d=7-round((49-end*end)**.5)
            b(x,13+d,1,15-2*d,1)
            if d<6:
                b(x,14+d,1,13-2*d,11)
                b(x,14+d,1,10-d,12)
                b(x,14+d,1,5,13)
        b(12,14,38,1,10)
        for x in (9,15,23,31,37,47,54):
            b(x,15+(x%3),2,1,6)
        b(24,21,16,2,11)
        b(25,21,14,1,10)
        b(3,19,4,3,7); b(3,19,3,2,8)
        b(57,18,5,4,1); b(58,19,4,2,6)
        b(57,24,6,2,4); b(57,24,6,1,5)
        for x in (14,49): wheel(x,spin)
        store(spin*2)

        p=canvas(64,32)
        poly(1,(2,13),(13,12),(21,5),(37,5),(47,12),(60,13),(63,19),(62,27),(2,27))
        b(3,14,55,10,2)
        poly(3,(15,13),(22,6),(37,6),(46,13))
        poly(14,(18,12),(23,7),(36,7),(43,12))
        poly(15,(22,9),(23,7),(36,7),(39,9))
        b(28,7,2,6,1); line(35,7,32,11,6)
        b(4,13,54,1,4)
        b(19,14,24,11,5); b(20,15,22,5,6)
        b(19,24,24,1,4); b(28,14,1,10,4)
        for x in (21,30): b(x,15,4,1,2)
        for y,w in ((17,7),(18,7),(19,7),(20,5),(21,3),(22,1)):
            b(35-w//2,y,w,1,1); b(35-w//2,y,max(1,w-1),1,12)
        b(34,18,2,2,10)
        b(3,16,4,2,8); b(55,16,6,3,1); b(56,16,5,2,6)
        b(58,20,5,2,4); b(0,21,7,2,4)
        b(23,2,14,4,1)
        for j in (0,1):
            x=24+6*j
            b(x,2,6,3,14 if j else 8)
            if j==spin:
                b(x,1,6,2,15 if j else 9); b(x+1,2,4,1,6)
                b(x-3 if not j else x+7,2,2,1,15 if j else 9)
        for x in (13,50): wheel(x,spin)
        store(4+spin*2)

    # Gold coat hanger and navy dinner jacket.
    p=canvas(32,32)
    for x,y,w,h in ((13,1,6,2),(17,3,2,2),(15,4,2,4)):
        b(x,y,w,h,10)
    line(6,11,16,6,10); line(16,6,25,11,10)
    poly(1,(6,10),(12,8),(20,8),(26,10),(30,27),(24,28),(22,26),(22,31),(9,31),(9,26),(7,28),(2,27))
    for s in (-1,1):
        x=15 if s<0 else 16
        for j in range(8):
            line(x+s*j,10,x+s*min(j,6),28,3 if j<5 else 2)
        for j in range(4): line(x+s*(6+j),11,x+s*(9+j),25,4 if j==3 else 3)
        b(x+2 if s>0 else x-5,23,4,1,1)
        line(x+s*4,10,x,21,4)
        line(x+s*6,14,x,21,4)
    poly(6,(12,9),(20,9),(16,19))
    b(15,10,2,6,8); b(15,21,1,1,10); b(15,25,1,1,10)
    b(19,17,3,1,6)
    store(8)
    p=canvas(32,32)
    for x in (4,24):
        b(x,11,4,20,1); b(x+1,11,2,19,4); b(x-3,29,10,3,1)
        e(x+1,9,3,3,7); e(x+1,9,2,2,9); b(x,8,2,1,10)
    b(0,13,32,12,1); b(1,14,30,10,8); b(1,14,30,2,9)
    b(3,17,26,5,7)
    for x in (5,23):
        b(x,18,4,3,9)
    poly(10,(10,22),(15,12),(17,12),(22,22))
    b(15,15,2,4,1); b(15,20,2,1,1)
    store(9)
    p=canvas(32,32)
    poly(1,(1,17),(5,17),(10,11),(20,11),(25,17),(31,19),(32,28),(1,28))
    poly(11,(6,18),(10,12),(20,12),(25,18))
    poly(13,(8,17),(11,13),(19,13),(23,17))
    b(14,13,2,5,1); b(2,18,25,8,11); b(2,18,25,5,12)
    b(4,18,22,1,13); b(2,19,3,2,8); b(27,20,4,2,6)
    for x in (7,24):
        e(x,27,4,4,1); e(x,27,2,2,4); b(x,27,1,1,6)
    store(10)
    p=canvas(32,32)
    for j,c in enumerate((3,11,14,3)):
        y=26-j*5
        x=3+(j*3)%5
        b(x,y,23,6,1); b(x+1,y+1,21,4,c); b(x+2,y+1,19,1,c+1)
        poly(5,(x+7,y+1),(x+15,y+1),(x+11,y+5))
        b(x+10,y+1,2,2,8)
    for x in (9,23): b(x,11,2,21,9)
    store(11)
    p=canvas(64,32)
    b(0,0,64,32,1)
    for x in (2,33):
        b(x,3,29,26,11); b(x+1,4,27,22,12)
        b(x+1,5,27,1,13)
        for j in (8,20):
            u=x+j
            b(u,6,1,3,10)
            poly(2,(u-5,10),(u,8),(u+5,10),(u+6,21),(u+4,21),(u+4,24),(u-4,24),(u-4,21),(u-6,21))
            b(u-3,11,7,12,7 if j==8 else 3)
            poly(6,(u-3,10),(u+3,10),(u,17))
            b(u,11,1,3,8)
        for j in range(20):
            b(x+21-j,4+j,3,1,13)
            b(x+26-j,4+j,1,1,14)
        b(x,27,29,2,14)
    b(1,1,62,2,9); b(1,1,62,1,10); b(1,30,62,1,4)
    b(31,3,1,26,4)
    store(12)
    p=canvas(32,32)
    for x,y,dx,dy in ((1,3,8,10),(14,0,2,9),(29,2,-6,9),(31,17,-8,-3),
                      (2,27,9,-6),(24,30,-3,-9),(11,30,3,-6),(1,13,5,4)):
        poly(13,(x,y),(x+dx,y+dy),(x+dx-4,y+dy+2))
        line(x,y,x+dx,y+dy,6)
    for x,y in ((11,11),(21,18),(4,21),(19,4),(28,25)):
        b(x-2,y,5,1,14); b(x,y-2,1,5,6)
    store(14)
    p=canvas(32,32)
    for x,y,r in ((5,25,4),(14,18,7),(23,23,8),(12,25,6),(4,13,2),(22,9,3),(29,14,1)):
        e(x,y,r,r,3); e(x,y-1,r,r,4)
        if r>2: e(x-1,y-2,r-2,r-2,5)
    store(15)
    data=b''.join(tiles_4bpp(tile_at(sheet,x,y)) for y in range(0,128,8) for x in range(0,128,8))
    assert len(data)==8192 and len(colors)==96
    return dict(dog_objs=data,dog_paint=colors)
