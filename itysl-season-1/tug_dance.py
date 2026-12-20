"""Six poses for the studio chorus line. Each palette carries a full costume."""


def dance(canvas, rect, ellipse, polygon, tile_at, tiles_4bpp, palette):
    # Ink, hair, skin, denim, cotton, then glints and shoe soles.
    swatches = [
        '000000 161930 281c29 563442 7a3b35 ba6042 ed9c67 1e315a 476da1 83accf 152d78 194bc3 247bf6 76c1ff ffce40 fffbee',
        '000000 1e162c 55282d 9c4e34 ab5343 ec9469 ffd6a2 1d3053 426792 82accd 371763 5d2ca4 8552e8 b795ff ffd940 fffbee',
        '000000 211726 5e484d ac8471 a54a43 ee8b68 ffc598 192440 293c62 5e7f9e 6e122c a31833 e62c38 ff7761 ffd940 fffbee',
        '000000 1b1728 2c2032 694236 914641 d27550 ffab74 182f48 2c5474 648da8 0a4447 0b7659 21af69 72ee98 ffd940 fffbee',
    ]
    base, extra = canvas(128,128), canvas(128,64)

    def box(x,y,w,h,c):
        rect(p,x,y,w,h,c)

    def oval(x,y,w,h,c):
        ellipse(p,x,y,w,h,c)

    def shape(c,*pts):
        polygon(p,pts,c)

    def stroke(a,b,r,c):
        dx,dy = b[0]-a[0],b[1]-a[1]
        steps = max(1,abs(dx),abs(dy))
        for k in range(steps+1):
            x = a[0]+round(dx*k/steps)
            y = a[1]+round(dy*k/steps)
            if r:
                oval(x,y,r,r,c)
            else:
                p[y][x] = c

    def gleam(x,y):
        box(x-3,y,7,1,14)
        box(x,y-3,1,7,14)
        box(x-1,y-1,3,3,15)

    def glove(x,y,spread=False):
        if spread:
            for i in (-2,0,2):
                box(x+i,y-5+(i!=0),1,5,6)
            box(x+(3 if x<32 else -4),y-2,2,2,5)
        oval(x,y,4,3,1)
        oval(x,y,3,2,5)
        box(x-2,y-2,5,2,6)
        box(x-1,y+1,3,1,4)
        if spread:
            box(x-2,y-3,5,2,6)
        else:
            box(x-2,y,1,2,6)
            box(x,y,1,2,6)

    # The far arm is inked first. The pulling arm overlaps the shirt folds.
    def arm(a,b,c,front=False,spread=False):
        if not front:
            cuff = ((a[0]+b[0])//2,(a[1]+b[1])//2)
            for width,col in ((4,1),(3,4),(2,5)):
                stroke(a,b,width,col)
            for width,col in ((5,1),(4,11),(3,12)):
                stroke(a,cuff,width,col)
            stroke((a[0],a[1]-2),(cuff[0],cuff[1]-2),1,13)
        for width,col in ((3,1),(2,5)):
            stroke(b,c,width,col)
        stroke((b[0],b[1]-1),(c[0],c[1]-1),0,6)
        glove(*c,spread=spread)

    for pose in range(6):
        p=canvas(64,64)
        lean=(0,-1,1,0,0,0)[pose]
        up,tug,flub=pose==3,pose==4,pose==5
        # Place the shoulders and hips on opposite sides of the planted foot.
        sx=(31,23,40,31,26,36)[pose]
        hx=(31,34,29,31,30,28)[pose]
        sy=(22,23,23,20,22,26)[pose]
        face_x=(31,20,43,31,24,39)[pose]
        face_y=sy-12
        knees=[((22,49),(42,49)),((19,48),(42,50)),((21,50),(44,48)),
               ((20,49),(43,49)),((17,49),(43,49)),((30,49),(43,51))][pose]
        feet=[((18,59),(45,59)),((12,59),(46,59)),((17,59),(51,59)),
              ((12,59),(51,59)),((10,59),(49,59)),((17,59),(29,59))][pose]
        for side,knee,foot in zip((-1,1),knees,feet):
            hip=(hx+side*6,39)
            for w,col in ((5,1),(4,7),(3,8)):
                stroke(hip,knee,w,col)
                stroke(knee,(foot[0],57),w,col)
            stroke((hip[0]-2,hip[1]),(knee[0]-2,knee[1]),0,9)
            stroke((knee[0]-2,knee[1]+2),(foot[0]-2,56),0,9)
            box(knee[0]-2,knee[1]+1,4,1,7)
            x=foot[0]
            box(x-4,56,9,2,7)
            box(x-3,57,6,1,9)
            oval(x+side*2,60,6,3,1)
            box(x+side*2-4,59,8,2,2)
            box(x+side*2-4,59,4,1,3)
            box(x+side*2-5,62,11,1,15)
        box(hx-8,37,17,7,7)
        box(hx-8,38,17,3,1)
        box(hx-2,39,5,2,9)
        box(hx,41,1,3,1)

        # Disco points, surrender, cloth pull, and the off-balance windmill.
        arms=[(((12,30),(23,32)),((51,30),(46,37))),
              (((8,19),(5,8)),((51,27),(45,37))),
              (((12,27),(18,37)),((55,19),(58,8))),
              (((13,17),(10,6)),((50,17),(53,6))),
              (((10,31),(15,40)),((49,24),(55,33))),
              (((17,23),(11,13)),((51,31),(58,25)))][pose]
        for side,(b,c) in zip((-1,1),arms):
            arm((sx+side*10,sy),b,c,spread=up or flub or lean==side)

        # Loose cotton tee with a ribbed collar and a hanging hem.
        shape(1,(sx-12,sy-4),(sx-5,sy-7),(sx+5,sy-7),(sx+13,sy-4),
              (hx+12,38),(hx+10,41),(hx-11,40),(hx-13,38))
        shape(11,(sx-11,sy-3),(sx-5,sy-6),(sx+5,sy-6),(sx+12,sy-3),
              (hx+11,38),(hx+9,40),(hx-10,39),(hx-12,38))
        shape(12,(sx-10,sy-3),(sx-5,sy-6),(sx+5,sy-6),(sx+10,sy-3),
              (hx+8,36),(hx-8,38),(hx-11,36))
        shape(13,(sx-10,sy-2),(sx-6,sy-4),(sx-7,sy+2),(sx-10,sy+5))
        oval(sx,sy-5,6,4,10)
        oval(sx,sy-6,5,4,4)
        kx=(sx+hx)//2
        ky=32 if not flub else 34
        if tug:
            # Exaggerated cone of stretched jersey between belly and fist.
            shape(1,(hx-7,40),(sx+5,21),(55,29),(56,36),(hx+7,41))
            shape(11,(hx-7,39),(sx+6,22),(54,30),(55,35),(hx+7,40))
            shape(12,(hx-6,38),(sx,22),(54,31),(54,34),(hx+3,40))
            for x,y,col in ((28,23,13),(23,29,11),(23,38,10),(31,39,13),(37,39,10)):
                shape(col,(x,y),(x+3,y),(52,32))
            glove(54,32)
            gleam(59,23)
            gleam(57,41)
        else:
            for dx,col in ((-11,10),(-6,13),(7,11),(11,10)):
                shape(col,(kx,ky),(hx+dx,38),(hx+dx+2,38))
            oval(kx,ky,5,4,10)
            oval(kx,ky-1,4,3,11)
            oval(kx-1,ky-1,3,2,13)
            box(kx-2,ky-2,3,1,15)
            if pose==0:
                arm(None,(12,30),(23,32),front=True)

        # Cropped curls, prominent brow and a different mouth for each beat.
        x,y=face_x,face_y
        for dx in (-8,8):
            oval(x+dx,y+1,2,3,1)
            oval(x+dx,y+1,1,2,5)
        oval(x,y,8,9 if y>=9 else 8,1)
        oval(x,y,7,8 if y>=8 else 7,4)
        oval(x,y-1,7,7,5)
        oval(x-1,y-1,6,6,6)
        for dx in (-5,-2,1,4):
            top=max(3,y-6-(dx in (-2,1)))
            oval(x+dx,top,3,3,1)
            oval(x+dx,top,2,2,2)
            box(x+dx-1,top-1,2,1,3)
        box(x-7,y-4,2,4,2)
        box(x+6,y-4,2,4,2)
        box(x-5,y+4,11,3,4)
        box(x-3,y+7,7,1,2)
        for side in (-1,1):
            u=x+side*3
            if flub:
                stroke((u-1,y-1),(u+1,y+1),0,1)
                stroke((u-1,y+1),(u+1,y-1),0,1)
            else:
                box(u-2,y-1,4,3,15)
                box(u-1+lean+int(tug),y,2,2,1)
                stroke((u-2,y-2+side*int(tug)),(u+1,y-2-side*int(tug)),0,2)
        box(x-1,y+1,2,2,5)
        box(x,y+2,2,1,4)
        if up or flub:
            oval(x,y+5,3,2,1)
            box(x-1,y+6,3,1,4)
        elif tug:
            box(x-4,y+4,9,3,1)
            box(x-3,y+5,7,1,15)
        else:
            oval(x,y+5,4,2,1)
            box(x-3,y+4,7,2,15)
        if flub:
            for u,v in ((24,10),(35,4),(53,11)):
                gleam(u,v)
        dst=base if pose<4 else extra
        for iy,row in enumerate(p):
            left=(pose%2)*64
            assert len(row)==64
            dst[64*((pose//2)%2)+iy][left:left+64]=row

    def encode(sheet):
        return b''.join(tiles_4bpp(tile_at(sheet,x,y))
                        for y in range(0,len(sheet),8) for x in range(0,128,8))
    return {'tug_objs':encode(base),'tug_extra':encode(extra),
            'tug_paint':b''.join(palette([tuple(bytes.fromhex(c)) for c in row.split()])
                                for row in swatches)}
