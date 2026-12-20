"""The party rental, dinner jackets, and detachable formal hair."""


def costumes(canvas, rect, ellipse, polygon, tile_at, tiles_4bpp, palette):
    suit, guests = canvas(128,128), canvas(128,64)
    # The hair ramp is shared by the guests, the prop and the victory pose.
    schemes = [
        '000000 110e20 391d26 7e3e26 cc783d 211e37 353456 565584 827ea5 654457 9d6866 df9a72 ffcca2 e03c50 ffcb44 fffff2',
        '000000 130e21 391d26 7e3e26 cc783d 162039 233b60 3b6594 76a3c4 81453d cc7855 ffad73 ffd5a6 db334e ffcb44 fffff2',
        '000000 160d23 391d26 7e3e26 cc783d 3c1532 702345 a84065 db7894 6b3439 964735 d3784e fda06d e23648 ffcb44 fffff2',
        '000000 160f1f 391d26 7e3e26 cc783d 13273c 15555c 238485 53c2b3 923f4c d4755f ffa37d ffd4aa d7263c ffcb44 fffff2',
        '000000 130d21 391d26 7e3e26 cc783d 3b1648 842665 e74877 fe8ba6 603044 b74b37 ff7b31 ffa05c f83342 ffcb44 fffff2',
    ]

    def b(x,y,w,h,c):
        rect(p,x,y,w,h,c)

    def e(x,y,w,h,c):
        ellipse(p,x,y,w,h,c)

    def poly(c,*pts):
        polygon(p,pts,c)

    def rod(a,z,r,c):
        dx,dy=z[0]-a[0],z[1]-a[1]
        n=max(1,abs(dx),abs(dy))
        for i in range(n+1):
            x,y=a[0]+round(dx*i/n),a[1]+round(dy*i/n)
            if r:
                e(x,y,r,r,c)
            else:
                p[y][x]=c

    def stamp(sheet,frame,n):
        x=frame*n%128
        for y,row in enumerate(p):
            assert len(row)==n
            sheet[frame*n//128*n+y][x:x+n]=row

    def glint(x,y,r):
        b(x-r,y,2*r+1,1,14)
        b(x,y-r,1,2*r+1,14)
        b(x-1,y-1,3,3,15)

    def hair(x,y):
        # Swoop at the front, the telltale comb lines and a curled sideburn.
        poly(1,(x-8,y+1),(x-6,y-3),(x-2,y-4),(x+4,y-4),(x+8,y-2),
             (x+7,y+2),(x+2,y+2),(x-3,y+1),(x-6,y+5),(x-8,y+4))
        poly(2,(x-7,y+1),(x-5,y-2),(x+4,y-3),(x+7,y-2),(x+6,y+1),
             (x-3,y),(x-6,y+3))
        poly(3,(x-6,y),(x-2,y-3),(x+5,y-3),(x+3,y-1))
        b(x-2,y-3,4,1,4)
        b(x+3,y-2,2,1,4)
        b(x-6,y,2,1,3)

    def furry_arm(a,k,h,near):
        for radius,c in ((7,1),(6,5),(4,6 if near else 5)):
            rod(a,k,radius,c)
            rod(k,h,radius,c)
        if near:
            rod((a[0]-2,a[1]-3),(k[0]-2,k[1]-3),1,7)
            for i in (-3,1,5):
                poly(5,(k[0]+i-2,k[1]),(k[0]+i+1,k[1]+1),(k[0]+i-2,k[1]+6))
        x,y=h
        e(x,y,6,6,1)
        e(x,y,5,5,9)
        for dx in (-3,0,3):
            b(x+dx-1,y-1,3,5,1)
            b(x+dx-1,y-1,2,4,10)
            b(x+dx-1,y-1,2,1,11)

    for frame in range(4):
        p=canvas(64,64)
        stride,grab,win=frame==1,frame==2,frame==3
        cx,cy=[(29,32),(31,31),(29,35),(27,31)][frame]
        face_x,face_y=[(36,16),(39,15),(40,21),(28,15)][frame]
        # Deep knee bend, with a lifted rear foot in the passing stride.
        legs=[((38,50,40,59),(20,51,18,59)),
              ((44,48,48,59),(19,50,12,55)),
              ((43,49,42,59),(19,52,11,59)),
              ((39,50,44,59),(17,49,13,59))][frame]
        for i,(kx,ky,x,y) in enumerate(legs):
            hip=(cx+(6 if not i else -6),43)
            for r,c in ((7,1),(6,5),(4,6)):
                rod(hip,(kx,ky),r,c)
                rod((kx,ky),(x,y-4),r,c)
            e(x+2,y,9,4,1)
            e(x+2,y-1,8,3,6)
            for j in (1,4,7):
                b(x+j,y,3,3,1)
                b(x+j,y,2,2,10)
        far=[((39,29),(48,37),(46,46)),((40,27),(47,36),(55,32)),
             ((39,30),(48,34),(56,36)),((38,27),(47,23),(52,12))][frame]
        furry_arm(*far,False)
        e(cx,cy,18,17,1)
        e(cx,cy,17,16,5)
        e(cx-3,cy-4,14,12,6)
        # A stitched vinyl chest with a conspicuous zipper and brass tag.
        x=cx+(2 if win else 5)
        e(x,cy+4,11,12,1)
        e(x,cy+4,10,11,7)
        e(x,cy,10,7,8)
        for i in (-6,5):
            e(x+i,cy+2,4,3,7)
        b(x,cy-2,2,16,5)
        for y in range(cy+1,cy+14,3):
            b(x,y,2,1,8)
        b(x-1,cy+1,4,5,1)
        b(x,cy+2,2,3,14)
        for j in (-12,-7,-2):
            poly(6,(cx+j,cy+8),(cx+j+4,cy+7),(cx+j+2,cy+14))
        near=[((18,28),(12,39),(14,50)),((19,28),(10,34),(8,42)),
              ((18,31),(28,40),(48,36)),((15,27),(8,22),(7,11))][frame]
        furry_arm(*near,True)

        # Rubber mask with round ears, a swept cowlick and an enormous grin.
        x,y=face_x,face_y
        e(x,y,13,13,1)
        e(x,y,12,12,5)
        e(x-2,y-4,10,8,6)
        poly(1,(x-8,y-9),(x-9,y-14),(x-4,y-12),(x,y-15),(x+4,y-10))
        poly(7,(x-9,y-6),(x-6,y-11),(x-2,y-10),(x,y-12),(x-1,y-8))
        for dx in (-12,12):
            e(x+dx,y,4,5,1)
            e(x+dx,y,3,4,10)
            e(x+dx,y+1,2,2,9)
        x+=0 if win else 3
        e(x,y-1,9,7,9)
        for side in (-1,1):
            u=x+4*side
            e(u,y-2,4,4,1)
            e(u,y-2,3,3,15)
            b(u+(0 if win else 1),y-4 if win else y-2,2,3,1)
            rod((u-3*side,y-5),(u+3*side,y-8 if grab else y-6),1,1)
        e(x,y+7,10,7,1)
        e(x,y+7,9,6,11)
        e(x,y+8,7,4,2)
        b(x-6,y+6,13,2,15)
        for dx in (-3,1,4): b(x+dx,y+6,1,1,9)
        if win or grab:
            b(x-3,y+10,7,2,13)
        else:
            b(x-5,y+9,11,1,15)
        e(x,y+3,6,3,10)
        b(x-3,y+1,6,1,12)
        for dx in (-3,2):
            b(x+dx,y+2,2,2,1)
        if grab:
            # Reach across the guest's hairline, 30 pixels right of the anchor.
            e(56,36,6,5,1)
            e(56,35,5,4,10)
            for dx,dy in ((0,-4),(2,-1),(2,2),(0,5)):
                b(55,35+dy,7+dx,3,1)
                b(55,35+dy,6+dx,2,11)
            b(53,30,3,6,11)
            b(53,30,2,2,12)
        if win:
            hair(52,5)
            glint(42,7,3)
            glint(60,14,3)
        stamp(suit,frame,64)

    for frame in range(8):
        p=canvas(32,32)
        if frame in (0,1,2,3,4):
            angry=frame==4
            lifted=frame==2
            for x,foot in ((13,7 if frame==1 else 12),(18,23 if frame==1 else 19)):
                rod((x,22),(foot,29),2,1)
                rod((x,22),(foot,29),1,6)
                b(foot-2,29,6,3,1)
                b(foot+1,29,2,1,9)
            b(9,13,14,11,1)
            b(10,14,12,9,6)
            poly(8,(10,14),(15,16),(18,21),(12,18))
            poly(15,(14,14),(21,14),(18,21))
            b(16,15,5,2,13)
            b(18,15,1,1,1)
            b(18,21,1,1,14)
            b(11,17,2,1,15)
            for a,z in [((10,16),(6 if angry else 9,22)),
                        ((22,16),(26,12 if angry else 22))]:
                rod(a,z,2,1)
                rod(a,z,1,7)
                e(*z,2,2,10)
                b(z[0]-1,z[1]-1,3,2,11)
            y=13 if lifted else 9
            e(16,y,7,6,1)
            e(16,y,6,5,10)
            e(17,y-1,5,4,11)
            e(10,y+1,2,2,10)
            b(20,y,4,2,11)
            b(14,y-3,4,1,12)
            for x in (15,20):
                b(x,y-1,3,2,15)
                b(x+1,y-1,1,2,1)
            b(17,y+3,4,1,1)
            if lifted or frame==3:
                b(14,y-4,3,1,15)
                b(13,y-3,1,1,15)
                b(18,y+2,2,3,1)
                b(10,y-1,2,2,2)
            if lifted:
                hair(16,4)
                # Tilt the toupee and separate it from the scalp with daylight.
                for u in range(8,24):
                    column=[p[v][u] for v in range(9)]
                    shift=(u-16)//4
                    for v in range(9):
                        p[v][u]=column[v-shift] if 0<=v-shift<9 else 0
            elif angry:
                for x in (10,14,18,21):
                    e(x,4,3,3,1)
                    e(x,4,2,2,8)
                b(10,5,3,4,7)
                rod((14,6),(17,8),0,1)
                rod((22,6),(19,8),0,1)
                b(16,11,6,2,13)
                b(17,12,4,1,15)
                b(26,2,2,6,13)
                b(26,9,2,2,13)
            elif frame!=3:
                hair(16,4)
        elif frame==5:
            hair(16,15)
            glint(24,9,3)
            glint(7,21,2)
        elif frame==6:
            for radius,col in ((15,13),(11,14),(7,15)):
                for x,y in ((0,-1),(1,-1),(1,0),(1,1),(0,1),(-1,1),(-1,0),(-1,-1)):
                    poly(col,(16+x*radius,16+y*radius),
                         (16-y*5,16+x*5),(16+y*5,16-x*5))
        else:
            for r,c in ((13,1),(12,14),(10,11),(8,14)):
                e(16,16,r,r,c)
            poly(13,(16,7),(19,13),(25,13),(20,18),(22,24),
                 (16,20),(10,24),(12,18),(7,13),(13,13))
            glint(24,6,4)
            glint(6,23,3)
        stamp(guests,frame,32)

    def encode(sheet):
        return b''.join(tiles_4bpp(tile_at(sheet,x,y))
                        for y in range(0,len(sheet),8) for x in range(0,128,8))
    return {'wig_objs':encode(suit),'wig_extra':encode(guests),
            'wig_paint':b''.join(palette([tuple(bytes.fromhex(c)) for c in row.split()])
                                for row in schemes)}
